using System.Collections.Generic;
using Fallout.Common.IO;

partial class Build
{
    void SetClangMacOs(Dictionary<string, string> gnArgs)
    {
        AppendToFlagList(gnArgs, "extra_cflags", "'-DHAVE_ARC4RANDOM_BUF', '-stdlib=libc++', '-fstack-protector-strong'");
        AppendToFlagList(gnArgs, "extra_ldflags", "'-stdlib=libc++'");
    }


}