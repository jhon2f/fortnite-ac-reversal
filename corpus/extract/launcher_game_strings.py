#!/usr/bin/env python3
"""Hunt launcher for game-specific identifiers."""
LAUNCHER = r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe"
b = open(LAUNCHER, "rb").read()

keywords = ["Fortnite", "FortniteGame", "FortniteClient", "EpicGamesLauncher", "Unreal", "UE4", "UE5",
            "Rocket League", "Fall Guys", "EpicOnlineServices", "FortniteBR", "FortniteGMS",
            "Settings", "Config", "Modules/", "eac_version", "module_version", "anti_cheat_module",
            "productid", "deploymentid", "sandbox", "cache", "update", "SelfUpdate"]

for kw in keywords:
    needle = kw.encode("ascii")
    cnt = b.count(needle)
    if cnt > 0:
        p = b.find(needle)
        ctx = b[max(0, p-24):p+80]
        printable = "".join(chr(x) if 0x20 <= x < 0x7f else "." for x in ctx)
        print(f"{kw:<30}  {cnt:>3}  ctx@0x{p:x}: {printable[:100]}")
