#!/usr/bin/env bash
# Puts the native libraries of the last alphaSkia release into the dist folder, laid out like the output of the native
# build. They come from the NuGet packages, which contain all systems, and must match the checksums below.
set -euo pipefail

VERSION=4.1.157
CHECKSUMS="\
14cf9b5343457d865479b40700ebd3cebdff1db9bbf8ea5657a4ddb4f8b99727  linux.nupkg
371349116deeeff55e993e448d108aa36f0b135524eee7b6a3e48ee0441b9c00  macos.nupkg
572d88f95dcbc5b2766943620069d2fcd9d8da8b0c1a50222270ca9410ad7911  windows.nupkg"

dist="$(cd "$(dirname "$0")/../.." && pwd)/dist"
downloads="$(mktemp -d)"
trap 'rm -rf "$downloads"' EXIT
cd "$downloads"

for system in linux macos windows; do
    package="alphaskia.native.$system"
    curl -fsSL --retry 3 --max-time 300 -o "$system.nupkg" \
        "https://api.nuget.org/v3-flatcontainer/$package/$VERSION/$package.$VERSION.nupkg"
done
sha256sum --strict --check <<< "$CHECKSUMS"

for system in linux macos windows; do
    unzip -q "$system.nupkg" 'runtimes/*'
done
for folder in runtimes/*; do
    target="$(basename "$folder")"
    mkdir -p "$dist/libalphaskia-${target/osx/macos}-shared"
    cp "$folder"/native/* "$dist/libalphaskia-${target/osx/macos}-shared/"
done
