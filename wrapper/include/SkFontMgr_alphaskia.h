#pragma once

#include "../../externals/skia/include/core/SkFontMgr.h"
#include "../../externals/skia/include/core/SkTypeface.h"
#include "../../externals/skia/src/core/SkTHash.h"

#include <atomic>
#include <cstdint>
#include <mutex>
#include <set>
#include <vector>

class SkFontStyleSet_Custom;
class SkFontStyleSet_AlphaSkiaSystem;

// Thread-safe: font registration, lookups and switching the font manager may happen concurrently.
// In FreeType mode, families which are not registered are looked up among the operating system fonts and
// rendered with FreeType from the font files.
class SK_API SkFontMgr_AlphaSkia : public SkFontMgr
{
public:
    explicit SkFontMgr_AlphaSkia();

    void switch_to_operating_system_fonts();
    void switch_to_freetype_fonts();

    // Releases the operating system families found so far, their fonts loaded for FreeType mode and Skia's glyph cache.
    // Registered fonts stay.
    // Holders of a FontCollection must clear its caches when font_generation() changes.
    void purge_font_caches();
    uint64_t font_generation() const;

    static sk_sp<SkFontMgr_AlphaSkia> instance();

protected:
    int onCountFamilies() const override;
    void onGetFamilyName(int index, SkString *familyName) const override;
    sk_sp<SkFontStyleSet> onCreateStyleSet(int index) const override;
    sk_sp<SkFontStyleSet> onMatchFamily(const char familyName[]) const override;
    sk_sp<SkTypeface> onMatchFamilyStyle(const char familyName[],
                                         const SkFontStyle &fontStyle) const override;
    sk_sp<SkTypeface> onMatchFamilyStyleCharacter(const char familyName[], const SkFontStyle &,
                                                  const char *bcp47[], int bcp47Count,
                                                  SkUnichar character) const override;
    sk_sp<SkTypeface> onMakeFromData(sk_sp<SkData> data, int ttcIndex) const override;
    sk_sp<SkTypeface> onMakeFromStreamIndex(std::unique_ptr<SkStreamAsset>, int ttcIndex) const override;
    sk_sp<SkTypeface> onMakeFromStreamArgs(std::unique_ptr<SkStreamAsset>, const SkFontArguments &) const override;
    sk_sp<SkTypeface> onMakeFromFile(const char path[], int ttcIndex) const override;
    sk_sp<SkTypeface> onLegacyMakeTypeface(const char familyName[], SkFontStyle style) const override;


private:
    friend class SkFontStyleSet_AlphaSkiaSystem;

    using FontStyleSets = skia_private::THashMap<SkString, sk_sp<SkFontStyleSet_Custom>>;
    using SystemFamilies = skia_private::THashMap<SkString, sk_sp<SkFontStyleSet>>;
    using SystemTypefaces = skia_private::THashMap<SkTypefaceID, sk_sp<SkTypeface>>;

    struct Current
    {
        sk_sp<SkFontMgr> fontMgr;
        FontStyleSets *styleSets;
        // the operating system font manager in FreeType mode, otherwise null
        sk_sp<SkFontMgr> systemFontMgr;
    };

    Current current() const;
    sk_sp<SkFontStyleSet_Custom> findRegisteredFamily(const Current &current, const char familyName[]) const;
    sk_sp<SkFontStyleSet> findSystemFamily(const char familyName[]) const;
    void registerTypeface(const Current &current, const sk_sp<SkTypeface> &typeface) const;
    // nullptr if the font data of the typeface cannot be loaded by FreeType
    sk_sp<SkTypeface> toFreeTypeTypeface(const sk_sp<SkTypeface> &systemTypeface) const;

    std::atomic<uint64_t> fontGeneration_{0};

    // guards the members below and the registered style sets
    mutable std::mutex mutex_;

    // Finding a family can take many milliseconds: fontconfig goes through all installed fonts and reads the matching
    // files. Missing families are not kept, the application can still register them with the operating system.
    mutable SystemFamilies systemFamilies_;

    // FreeType typefaces by the ID of the operating system typeface they were loaded from
    mutable SystemTypefaces systemTypefaces_;

    sk_sp<SkFontMgr> currentFontMgr_;
    FontStyleSets *currentFontMgrFontStyleSets_;

    sk_sp<SkFontMgr> freeTypeFontMgr_;
    FontStyleSets freeTypeFontStyleSets_;

    sk_sp<SkFontMgr> operatingSystemTypeFontMgr_;
    FontStyleSets operatingSystemFontStyleSets_;
};
