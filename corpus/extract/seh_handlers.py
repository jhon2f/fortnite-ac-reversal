#!/usr/bin/env python3
"""
seh_handlers.py - byte-grep every known SEH / CRT / linker-intrinsic handler
name across every PE. These are hard linker/compiler fingerprints.
"""

from __future__ import annotations

import os, sys, time
from typing import Dict, List

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
PE_PATHS = {
    "driver":   r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys",
    "bdll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll",
    "adll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll",
    "eossdk":   r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll",
    "launcher": r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe",
    "svc":      r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe",
}
OUT_MD = os.path.join(EACDIR, "SEH_HANDLERS.md")

HANDLER_NAMES = [
    # MSVC SEH
    "__C_specific_handler",
    "__CxxFrameHandler",
    "__CxxFrameHandler3",
    "__CxxFrameHandler4",
    "__GSHandlerCheck",
    "__GSHandlerCheck_SEH",
    "__GSHandlerCheck_EH",
    "__GSHandlerCheck_EH4",
    "_except_handler3",
    "_except_handler4",
    "__NLG_Return2",
    # MSVC CRT startup
    "__scrt_common_main",
    "__scrt_common_main_seh",
    "__scrt_dllmain_crt_thread_attach",
    "__scrt_dllmain_crt_thread_detach",
    "__scrt_fastfail",
    "__scrt_get_show_window_mode",
    "__scrt_initialize_crt",
    "__scrt_initialize_default_local_stdio_options",
    "__scrt_initialize_onexit_tables",
    "__scrt_initialize_type_info",
    "__scrt_is_managed_app",
    "__scrt_narrow_argv_policy",
    "__scrt_release_crt",
    "__scrt_stub_for_acrt_initialize",
    "__scrt_stub_for_acrt_thread_attach",
    "__scrt_stub_for_acrt_thread_detach",
    "__scrt_stub_for_acrt_uninitialize",
    "__scrt_stub_for_is_c_termination_complete",
    "__scrt_uninitialize_crt",
    # Stack cookie / security
    "__security_cookie",
    "__security_check_cookie",
    "__report_rangecheckfailure",
    "__report_gsfailure",
    "__guard_check_icall_fptr",
    "__guard_dispatch_icall_fptr",
    "__guard_xfg_check_icall_fptr",
    "__guard_xfg_dispatch_icall_fptr",
    "__guard_xfg_table_dispatch_icall_fptr",
    # LLD linker artifacts
    "lld-link",
    "LLD ",
    "__llvm_",
    # MSVC linker artifacts
    "Microsoft (R) Optimizing Compiler",
    "Microsoft (R) LINK",
    # PDB stub names
    "RSDS",
    "NB10",
    # Rust / Go fingerprints (negative control)
    "rust_begin_unwind",
    "runtime.goexit",
    # DLL init
    "DllMain",
    "_DllMainCRTStartup",
    # SEH tables
    "GSHandlerData",
    "__xl_a", "__xl_z", "__xi_a", "__xi_z",  # CRT init segments
    "__tls_used",
    "_tls_used",
    "_tls_index",
]


def main() -> int:
    t0 = time.time()
    per_bin: Dict[str, Dict[str, int]] = {}
    for b, p in PE_PATHS.items():
        raw = open(p, "rb").read()
        counts = {}
        for name in HANDLER_NAMES:
            needle = name.encode("ascii")
            c = 0
            start = 0
            while True:
                pos = raw.find(needle, start)
                if pos < 0: break
                c += 1
                start = pos + 1
            if c > 0:
                counts[name] = c
        per_bin[b] = counts
        print(f"[seh] {b}: {len(counts)} handler-strings present", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC SEH / CRT / Linker-Intrinsic Handler-Name Byte-Grep\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Byte-grep hard linker/compiler fingerprint names.\n\n")
        fh.write("| binary | unique handler names present |\n|---|---:|\n")
        for b in PE_PATHS:
            fh.write(f"| {b} | {len(per_bin[b])} |\n")
        fh.write("\n")
        for b in PE_PATHS:
            if not per_bin[b]: continue
            fh.write(f"## {b} - {len(per_bin[b])} handler names\n\n")
            fh.write("| name | hits |\n|---|---:|\n")
            for name, c in sorted(per_bin[b].items(), key=lambda kv: (-kv[1], kv[0])):
                fh.write(f"| `{name}` | {c} |\n")
            fh.write("\n")

    print(f"[seh] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
