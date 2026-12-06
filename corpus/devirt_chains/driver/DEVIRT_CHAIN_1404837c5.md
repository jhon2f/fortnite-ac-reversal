# Devirtualized pseudocode — chain driver_1404837c5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404837c5` |
| seed | `0x8d1ffea121a5a7c1` |
| insns_emulated | `3509` |
| expected_insns | `783` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048c89` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 809 |
| raw mem_writes | 6256 |
| stmts after lifting | 1933 |
| constant-only writes before fold | 1076 |
| constant-only writes after fold  | 1076 |
| byte-stores coalesced | 98 |
| stmts killed by DCE | 538 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.36 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048c8b
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v3658 ^ v3654)
    t3 = (v3660 * v3654)
    t4 = (v3671 >> 0x3c)
    t5 = (v3680 >> 0x20)
    t6 = (v3682 >> (zext<64>(extract<7:0>(v3673)) & 0x3f))
    t7 = (v3689 ^ v3667)
    t8 = (v3705 ^ v3703)
    t9 = (v3709 * v3703)
   t10 = (v3720 >> 0x3c)
   t11 = (v3729 >> 0x20)
   t12 = (v3731 >> (zext<64>(extract<7:0>(v3722)) & 0x3f))
   t13 = (v3696 * v3654)
   t14 = (v3738 ^ v3716)
   t15 = (v3749 * v3703)
   t16 = (v3762 ^ v3760)
   t17 = (v3764 * v3760)
   t18 = (v3775 >> 0x3c)
   t19 = (v3784 >> 0x20)
   t20 = (v3786 >> (zext<64>(extract<7:0>(v3777)) & 0x3f))
   t21 = (v3793 ^ v3771)
   t22 = (v3800 * v3760)
   t23 = (v3807 ^ v3745)
   t24 = (v3818 ^ v3811)
   t25 = (v3829 ^ v3827)
   t26 = (v3833 * v3827)
   t27 = (v3844 >> 0x3c)
   t28 = (v3853 >> 0x20)
   t29 = (v3855 >> (zext<64>(extract<7:0>(v3846)) & 0x3f))
   t30 = (v3862 ^ v3840)
   t31 = (v3869 * v3827)
   t32 = (v3876 ^ v3745)
   t33 = (v3887 ^ v3880)
   t34 = (v3756 ^ v3745)
   t35 = (v3914 + v3896)
   t36 = (v3889 | v3820)
   t37 = concat(0x0, ((v3936 == 1) ? 0x1 : 0x0))
   t38 = (v3942 ^ v3940)
   t39 = (v3944 * v3940)
   t40 = (v3955 >> 0x3c)
   t41 = (v3964 >> 0x20)
   t42 = (v3966 >> (zext<64>(extract<7:0>(v3957)) & 0x3f))
   t43 = (v3973 ^ v3951)
   t44 = (v3980 * v3940)
   t45 = (v3987 ^ v3745)
   t46 = concat(0x0, ((v4006 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4012)
   t48 = (v3916 * v4013)
   t49 = (v4231 - v4218)
   t50 = (v4254 + v4218)
   t51 = (v4454 - v4461)
   t52 = (v4477 + v4469)
   t53 = (v4708 - v4491)
   t54 = (v4903 - v4491)
   t55 = (v4926 + v4918)
   t56 = (v5146 - v5138)
   t57 = (v5346 - v4491)
   t58 = (v5380 + v5372)
   t59 = (v5138 + v2792)
   t60 = (v5406 + v5398)
   t61 = (v5439 & v5441)
   t62 = (v5443 + v5443)
   t63 = (v5458 + v5441)
   t64 = (v5460 - v5450)
   t65 = (v5480 & v5478)
   t66 = (v5468 & v5478)
   t67 = (v5496 >> 0x28)
   t68 = (v5505 >> 0x27)
   t69 = zext<?>(v5514)
   t70 = zext<?>(v5530)
   t71 = (v5470 & v5478)
   t72 = zext<?>(v5554)
   t73 = zext<?>(v5563)
   t74 = (v5564 << 0x28)
   t75 = (v5572 | v5539)
   t76 = -(v5579)
   t77 = (v5605 + v5579)
   t78 = zext<?>(v5626)
   t79 = zext<?>(v5629)
   t80 = zext<?>(v5637)
   t81 = zext<?>(v5648)
   t82 = zext<?>(v5653)
   t83 = zext<?>(v5661)
   t84 = zext<?>(v5670)
   t85 = zext<?>(v5673)
   t86 = zext<?>(v5682)
   t87 = (v5690 >> 0x19)
   t88 = (v5699 >> 0x18)
   t89 = zext<?>(v5708)
   t90 = concat(0x0, ((v5725 == 1) ? 0x1 : 0x0))
   t91 = concat(0x0, (((~(v5742) & ~(v5746)) == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v5750)
   t93 = zext<?>(v5761)
   t94 = zext<?>(v5766)
   t95 = zext<?>(v5774)
   t96 = zext<?>(v5783)
   t97 = zext<?>(v5792)
   t98 = (v5784 << 0x19)
   t99 = (v5683 | v5800)
  t100 = (v5814 >> 0x32)
  t101 = (v5441 >> 0x31)
  t102 = zext<?>(v5830)
  t103 = concat(0x0, ((v5847 == 1) ? 0x1 : 0x0))
  t104 = concat(0x0, ((v5867 == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v5871)
  t106 = zext<?>(v5879)
  t107 = zext<?>(v5887)
  t108 = zext<?>(v5896)
  t109 = concat(0x0, ((v5917 == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v5921)
  t111 = concat(0x0, (((~(v5938) & ~(v5942)) == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v5946)
  t113 = zext<?>(v5954)
  t114 = zext<?>(v5962)
  t115 = zext<?>(v5971)
  t116 = (v5980 & v5807)
  t117 = zext<?>(v5989)
  t118 = (v5990 << 0x32)
  t119 = (v5982 - v5609)
  t120 = (v6005 + v5998)
  t121 = (v6025 - v5609)
  t122 = (v6091 + v6099)
  t123 = (v6101 - v6080)
  t124 = concat(extract<63:8>(v5816), 0x0)
  t125 = concat(extract<63:8>(v6064), 0x1)
  t126 = concat(extract<63:8>(v6064), 0x0)
  t127 = (v6186 * v6099)
  t128 = (v6188 + v6091)
  t129 = (v6192 - v6080)
  t130 = (v6274 - v6267)
  t131 = (v6284 + v6276)
  t132 = (v6376 * v6378)
  t133 = (v6430 - v6432)
  t134 = (v5339 - v6432)
  t135 = (v6462 + v6454)
  t136 = (v6432 + v2792)
  t137 = (v6492 + v6484)
  t138 = (v6521 * v6523)
  t139 = (v6529 * v6523)
  t140 = (v6535 + v6531)
  t141 = (v6531 - v6545)
  t142 = (v6557 + v6549)
  t143 = (v6579 + v6571)
  t144 = (v6601 + v6593)
  t145 = (v6623 + v6615)
  t146 = (v6525 + v6089)
  t147 = (v6637 + v6545)
  t148 = (v6685 + v6677)
  t149 = (v6687 + v5420)
  t150 = zext<?>(v6930)
  t151 = (v6941 * v6939)
  t152 = (v6947 >> 0x20)
  t153 = (v6956 >> 0x3c)
  t154 = (v6949 >> (zext<64>(extract<7:0>(v6958)) & 0x3f))
  t155 = (v6965 ^ v6943)
  t156 = (v6972 * v6939)
  t157 = (v6979 ^ v6933)
  t158 = (v6990 * v6983)
  t159 = (v6996 ^ v6992)
  t160 = (v6998 * v6931)
  t161 = (v7009 * v6983)
  t162 = -(v7011)
  t163 = (v7027 * v6983)
  t164 = -(v7029)
  t165 = (v7045 * v6983)
  t166 = (v7051 ^ v6933)
  t167 = (v7053 ^ v7047)
  t168 = (v6935 * v6983)
  t169 = (v7087 - v7083)
  t170 = extract<63:56>(v2048)
  t171 = extract<55:48>(v2048)
  t172 = extract<47:40>(v2048)
  t173 = extract<39:32>(v2048)
  t174 = extract<31:24>(v2048)
  t175 = extract<23:16>(v2048)
  t176 = extract<15:8>(v2048)
  t177 = extract<63:56>(v2050)
  t178 = extract<55:48>(v2050)
  t179 = extract<47:40>(v2050)
  t180 = extract<39:32>(v2050)
  t181 = extract<31:24>(v2050)
  t182 = extract<23:16>(v2050)
  t183 = extract<15:8>(v2050)
  t184 = extract<63:56>(v2054)
  t185 = extract<55:48>(v2054)
  t186 = extract<47:40>(v2054)
  t187 = extract<39:32>(v2054)
  t188 = extract<31:24>(v2054)
  t189 = extract<23:16>(v2054)
  t190 = extract<15:8>(v2054)
  t191 = extract<63:56>(v2058)
  t192 = extract<55:48>(v2058)
  t193 = extract<47:40>(v2058)
  t194 = extract<39:32>(v2058)
  t195 = extract<31:24>(v2058)
  t196 = extract<23:16>(v2058)
  t197 = extract<15:8>(v2058)
  t198 = extract<63:56>(v2056)
  t199 = extract<55:48>(v2056)
  t200 = extract<47:40>(v2056)
  t201 = extract<39:32>(v2056)
  t202 = extract<31:24>(v2056)
  t203 = extract<23:16>(v2056)
  t204 = extract<15:8>(v2056)
  t205 = extract<63:56>(v2051)
  t206 = extract<55:48>(v2051)
  t207 = extract<47:40>(v2051)
  t208 = extract<39:32>(v2051)
  t209 = extract<31:24>(v2051)
  t210 = extract<23:16>(v2051)
  t211 = extract<15:8>(v2051)
  t212 = extract<63:56>(v2053)
  t213 = extract<55:48>(v2053)
  t214 = extract<47:40>(v2053)
  t215 = extract<39:32>(v2053)
  t216 = extract<31:24>(v2053)
  t217 = extract<23:16>(v2053)
  t218 = extract<15:8>(v2053)
  t219 = extract<63:56>(v2055)
  t220 = extract<55:48>(v2055)
  t221 = extract<47:40>(v2055)
  t222 = extract<39:32>(v2055)
  t223 = extract<31:24>(v2055)
  t224 = extract<23:16>(v2055)
  t225 = extract<15:8>(v2055)
  t226 = extract<63:56>(v2057)
  t227 = extract<55:48>(v2057)
  t228 = extract<47:40>(v2057)
  t229 = extract<39:32>(v2057)
  t230 = extract<31:24>(v2057)
  t231 = extract<23:16>(v2057)
  t232 = extract<15:8>(v2057)
  t233 = extract<63:56>(v2403)
  t234 = extract<55:48>(v2403)
  t235 = extract<47:40>(v2403)
  t236 = extract<39:32>(v2403)
  t237 = extract<31:24>(v2403)
  t238 = extract<23:16>(v2403)
  t239 = extract<15:8>(v2403)
  t240 = extract<63:56>(v2059)
  t241 = extract<55:48>(v2059)
  t242 = extract<47:40>(v2059)
  t243 = extract<39:32>(v2059)
  t244 = extract<31:24>(v2059)
  t245 = extract<23:16>(v2059)
  t246 = extract<15:8>(v2059)
  t247 = extract<63:56>(v2049)
  t248 = extract<55:48>(v2049)
  t249 = extract<47:40>(v2049)
  t250 = extract<39:32>(v2049)
  t251 = extract<31:24>(v2049)
  t252 = extract<23:16>(v2049)
  t253 = extract<15:8>(v2049)
  t254 = extract<63:56>(v2805)
  t255 = extract<55:48>(v2805)
  t256 = extract<47:40>(v2805)
  t257 = extract<39:32>(v2805)
  t258 = extract<31:24>(v2805)
  t259 = extract<23:16>(v2805)
  t260 = extract<15:8>(v2805)
  t261 = extract<63:56>(v2818)
  t262 = extract<55:48>(v2818)
  t263 = extract<47:40>(v2818)
  t264 = extract<39:32>(v2818)
  t265 = extract<31:24>(v2818)
  t266 = extract<23:16>(v2818)
  t267 = extract<15:8>(v2818)
  t268 = extract<63:56>(v2968)
  t269 = extract<55:48>(v2968)
  t270 = extract<47:40>(v2968)
  t271 = extract<39:32>(v2968)
  t272 = extract<31:24>(v2968)
  t273 = extract<23:16>(v2968)
  t274 = extract<15:8>(v2968)
  t275 = extract<63:56>(v2983)
  t276 = extract<55:48>(v2983)
  t277 = extract<47:40>(v2983)
  t278 = extract<39:32>(v2983)
  t279 = extract<31:24>(v2983)
  t280 = extract<23:16>(v2983)
  t281 = extract<15:8>(v2983)
  t282 = extract<63:56>(v3011)
  t283 = extract<55:48>(v3011)
  t284 = extract<47:40>(v3011)
  t285 = extract<39:32>(v3011)
  t286 = extract<31:24>(v3011)
  t287 = extract<23:16>(v3011)
  t288 = extract<15:8>(v3011)
  t289 = extract<63:56>(v3009)
  t290 = extract<55:48>(v3009)
  t291 = extract<47:40>(v3009)
  t292 = extract<39:32>(v3009)
  t293 = extract<31:24>(v3009)
  t294 = extract<23:16>(v3009)
  t295 = extract<15:8>(v3009)
  t296 = extract<63:56>(v3410)
  t297 = extract<55:48>(v3410)
  t298 = extract<47:40>(v3410)
  t299 = extract<39:32>(v3410)
  t300 = extract<31:24>(v3410)
  t301 = extract<23:16>(v3410)
  t302 = extract<15:8>(v3410)
  t303 = extract<7:0>(v3011)
  t304 = extract<31:0>(v3011)
  t305 = extract<63:56>(v3896)
  t306 = extract<55:48>(v3896)
  t307 = extract<47:40>(v3896)
  t308 = extract<39:32>(v3896)
  t309 = extract<31:24>(v3896)
  t310 = extract<23:16>(v3896)
  t311 = extract<15:8>(v3896)
  t312 = (v3991 - v3998)
  t313 = (extract<31:0>(v4010) & extract<31:0>(v3938))
  t314 = extract<63:56>(v4013)
  t315 = extract<55:48>(v4013)
  t316 = extract<47:40>(v4013)
  t317 = extract<39:32>(v4013)
  t318 = extract<31:24>(v4012)
  t319 = extract<23:16>(v4012)
  t320 = extract<15:8>(v4012)
  t321 = extract<63:56>(v5420)
  t322 = extract<55:48>(v5420)
  t323 = extract<47:40>(v5420)
  t324 = extract<39:32>(v5420)
  t325 = extract<31:24>(v5420)
  t326 = extract<23:16>(v5420)
  t327 = extract<15:8>(v5420)
  t328 = (extract<31:0>(v5507) & 0x5c94b3)
  t329 = (v5489 - v5482)
  t330 = (extract<31:0>(v5498) + zext<?>(v5524))
  t331 = (v5489 - v5539)
  t332 = (v5530 - (v5514 + zext<?>(v5548)))
  t333 = (v5554 + 0x2e4a59)
  t334 = extract<31:0>(v5441)
  t335 = (v5626 & 0x883bd0)
  t336 = (v5629 + v5629)
  t337 = extract<31:0>((v5441 + v5646))
  t338 = (v5648 & 0x1ffffff)
  t339 = -(v5637)
  t340 = extract<31:0>((v5441 + v5662))
  t341 = (v5670 + 0x1883bd0)
  t342 = (v5673 & 0x1ffffff)
  t343 = (extract<31:0>(v5701) & 0x14d29a9)
  t344 = (v5653 - 0x1883bd0)
  t345 = (v5682 - v5653)
  t346 = (extract<31:0>(v5692) + extract<31:0>(v5731))
  t347 = extract<31:0>((v5751 + v5759))
  t348 = (v5761 & 0x1ffffff)
  t349 = (v5761 - v5708)
  t350 = (v5774 - extract<31:0>(v5748))
  t351 = (0x1ffffff & v5783)
  t352 = (extract<31:0>(v5823) & 0x1386)
  t353 = (v5766 - 0xa694d4)
  t354 = (v5750 & 0x1ffffff)
  t355 = (extract<31:0>(v5869) & extract<31:0>(v5731))
  t356 = (v5871 | extract<31:0>(v5853))
  t357 = (v5708 + extract<31:0>(v5748))
  t358 = -(v5887)
  t359 = (v5896 & 0x1ffffff)
  t360 = (extract<31:0>(v5919) & extract<31:0>(v5748))
  t361 = (v5792 - v5766)
  t362 = (extract<31:0>(v5944) | v5921)
  t363 = (v5946 | v5830)
  t364 = (v5879 + extract<31:0>(v5816))
  t365 = (v5962 - v5954)
  t366 = (v5971 + 0x9c3)
  t367 = extract<63:56>(v6131)
  t368 = extract<55:48>(v6131)
  t369 = extract<47:40>(v6131)
  t370 = extract<39:32>(v6131)
  t371 = extract<31:24>(v6131)
  t372 = extract<23:16>(v6131)
  t373 = extract<15:8>(v6131)
  t374 = extract<63:56>(v6064)
  t375 = extract<55:48>(v6064)
  t376 = extract<47:40>(v6064)
  t377 = extract<39:32>(v6064)
  t378 = extract<31:24>(v6064)
  t379 = extract<23:16>(v6064)
  t380 = extract<15:8>(v6064)
  t381 = extract<63:56>(v6388)
  t382 = extract<55:48>(v6388)
  t383 = extract<47:40>(v6388)
  t384 = extract<39:32>(v6388)
  t385 = extract<31:24>(v6388)
  t386 = extract<23:16>(v6388)
  t387 = extract<15:8>(v6388)
  t388 = extract<63:56>(v6502)
  t389 = extract<55:48>(v6502)
  t390 = extract<47:40>(v6502)
  t391 = extract<39:32>(v6502)
  t392 = extract<31:24>(v6502)
  t393 = extract<23:16>(v6502)
  t394 = extract<15:8>(v6502)
  t395 = extract<63:56>(v6767)
  t396 = extract<55:48>(v6767)
  t397 = extract<47:40>(v6767)
  t398 = extract<39:32>(v6767)
  t399 = extract<31:24>(v6767)
  t400 = extract<23:16>(v6767)
  t401 = extract<15:8>(v6767)
  t402 = extract<63:56>(v6743)
  t403 = extract<55:48>(v6743)
  t404 = extract<47:40>(v6743)
  t405 = extract<39:32>(v6743)
  t406 = extract<31:24>(v6743)
  t407 = extract<23:16>(v6743)
  t408 = extract<15:8>(v6743)
  t409 = extract<63:56>(v6765)
  t410 = extract<55:48>(v6765)
  t411 = extract<47:40>(v6765)
  t412 = extract<39:32>(v6765)
  t413 = extract<31:24>(v6765)
  t414 = extract<23:16>(v6765)
  t415 = extract<15:8>(v6765)
  t416 = extract<63:56>(v6751)
  t417 = extract<55:48>(v6751)
  t418 = extract<47:40>(v6751)
  t419 = extract<39:32>(v6751)
  t420 = extract<31:24>(v6751)
  t421 = extract<23:16>(v6751)
  t422 = extract<15:8>(v6751)
  t423 = extract<63:56>(v6783)
  t424 = extract<55:48>(v6783)
  t425 = extract<47:40>(v6783)
  t426 = extract<39:32>(v6783)
  t427 = extract<31:24>(v6783)
  t428 = extract<23:16>(v6783)
  t429 = extract<15:8>(v6783)
  t430 = extract<63:56>(v6773)
  t431 = extract<55:48>(v6773)
  t432 = extract<47:40>(v6773)
  t433 = extract<39:32>(v6773)
  t434 = extract<31:24>(v6773)
  t435 = extract<23:16>(v6773)
  t436 = extract<15:8>(v6773)
  t437 = extract<63:56>(v6781)
  t438 = extract<55:48>(v6781)
  t439 = extract<47:40>(v6781)
  t440 = extract<39:32>(v6781)
  t441 = extract<31:24>(v6781)
  t442 = extract<23:16>(v6781)
  t443 = extract<15:8>(v6781)
  t444 = extract<7:0>(v7089)
  t445 = (0x2 * extract<7:0>(v7089))
  t446 = (0x3 * extract<7:0>(v7089))
  t447 = (0x4 * extract<7:0>(v7089))
  t448 = (0x5 * extract<7:0>(v7089))
  t449 = (0x6 * extract<7:0>(v7089))
  t450 = (0x7 * extract<7:0>(v7089))
  t451 = (0x8 * extract<7:0>(v7089))
  t452 = (0x9 * extract<7:0>(v7089))
  t453 = (0xa * extract<7:0>(v7089))
  t454 = (0xb * extract<7:0>(v7089))
  t455 = (0xc * extract<7:0>(v7089))
  t456 = (0xd * extract<7:0>(v7089))
  t457 = (0xe * extract<7:0>(v7089))
  t458 = (0xf * extract<7:0>(v7089))
  t459 = (0x10 * extract<7:0>(v7089))
  t460 = (0x11 * extract<7:0>(v7089))
  t461 = (0x12 * extract<7:0>(v7089))
  t462 = (0x13 * extract<7:0>(v7089))
  t463 = (0x14 * extract<7:0>(v7089))
  t464 = (0x15 * extract<7:0>(v7089))
  t465 = (0x16 * extract<7:0>(v7089))
  t466 = (0x17 * extract<7:0>(v7089))
  t467 = (0x18 * extract<7:0>(v7089))
  t468 = (0x19 * extract<7:0>(v7089))
  t469 = (0x1a * extract<7:0>(v7089))
  t470 = (0x1b * extract<7:0>(v7089))
  t471 = (0x1c * extract<7:0>(v7089))
  t472 = (0x1d * extract<7:0>(v7089))
  t473 = (0x1e * extract<7:0>(v7089))
  t474 = (0x1f * extract<7:0>(v7089))
  t475 = (0x20 * extract<7:0>(v7089))
  t476 = (0x21 * extract<7:0>(v7089))
  t477 = (0x22 * extract<7:0>(v7089))
  t478 = (0x23 * extract<7:0>(v7089))
  t479 = (0x24 * extract<7:0>(v7089))
  t480 = (0x25 * extract<7:0>(v7089))
  t481 = (0x26 * extract<7:0>(v7089))
  t482 = (0x27 * extract<7:0>(v7089))
  t483 = (0x28 * extract<7:0>(v7089))
  t484 = (0x29 * extract<7:0>(v7089))
  t485 = (0x2a * extract<7:0>(v7089))
  t486 = (0x2b * extract<7:0>(v7089))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401a77ad: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141496e11: mov rbp, rsp
    rbp = v2770;

    // 0x141496e1b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141496e23: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141496e2f: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141496e3b: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x141496e43: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141496e5f: mov rax, rcx
    rax = v2844;

    // 0x141496eac: setb bl
    rbx = t1;

    // 0x141496eb2: or bl, r15b
    rbx = t1;

    // 0x141496ebf: add r8, rsi
    r8 = v2952;

    // 0x141496ec2: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141496ece: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141496ed6: mov r9, qword ptr [r12 + 0xe8]
    r9 = v2051;

    // 0x141496ee5: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141496ef1: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x141496ef9: mov r13, qword ptr [r12 + 0x158]
    r13 = v2059;

    // 0x141496f08: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2049;

    // 0x141496f32: mov r10, rcx
    r10 = v3050;

    // 0x141496f4c: add r8, r11
    r8 = v3082;

    // 0x141496f6a: mov r9, rcx
    r9 = v3050;

    // 0x141496f84: add r8, r10
    r8 = v3144;

    // 0x141496fc3: mov r10, rcx
    r10 = v3050;

    // 0x141496fdd: add r8, r11
    r8 = v3236;

    // 0x14149700f: mov r8, rcx
    r8 = v3050;

    // 0x141497029: add r9, r10
    r9 = v3319;

    // 0x141497056: imul rdi, rdx
    rdi = v3363;

    // 0x14149707a: add rbx, rax
    rbx = v3024;

    // 0x1414970af: sub rcx, r10
    rcx = v3472;

    // 0x1414970c2: add rdi, r10
    rdi = v3498;

    // 0x1414970c9: add rdi, r9
    rdi = v3506;

    // 0x1414970f6: imul r9, rdx
    r9 = v3554;

    // 0x141497107: mov r13, r14
    r13 = v2833;

    // 0x141497135: add rsi, r10
    rsi = v3621;

    // 0x141497150: mov rax, qword ptr [rbp - 0x38]
    rax = v2968;

    // 0x141497154: mov r9, rax
    r9 = v3656;

    // 0x141497157: xor r9, rsi
    r9 = t2;

    // 0x14149715a: imul r9, rsi
    r9 = t3;

    // 0x14149715e: mov rcx, r9
    rcx = v3667;

    // 0x141497161: shr rcx, 0x3c
    rcx = t4;

    // 0x141497165: mov rdi, r9
    rdi = v3667;

    // 0x141497168: shr rdi, 0x20
    rdi = t5;

    // 0x14149716c: shr rdi, cl
    rdi = t6;

    // 0x14149716f: xor rdi, r9
    rdi = t7;

    // 0x14149717c: mov r10, rax
    r10 = v3656;

    // 0x14149717f: mov r11, rax
    r11 = v3656;

    // 0x141497182: xor r10, r9
    r10 = t8;

    // 0x141497185: imul r10, r9
    r10 = t9;

    // 0x141497189: mov rcx, r10
    rcx = v3716;

    // 0x14149718c: shr rcx, 0x3c
    rcx = t10;

    // 0x141497190: mov rax, r10
    rax = v3716;

    // 0x141497193: shr rax, 0x20
    rax = t11;

    // 0x141497197: shr rax, cl
    rax = t12;

    // 0x14149719a: imul rdi, rsi
    rdi = t13;

    // 0x14149719e: xor rax, r10
    rax = t14;

    // 0x1414971a1: imul rax, r9
    rax = t15;

    // 0x1414971af: mov r9, r11
    r9 = v3707;

    // 0x1414971b2: xor r9, rsi
    r9 = t16;

    // 0x1414971b5: imul r9, rsi
    r9 = t17;

    // 0x1414971b9: mov rcx, r9
    rcx = v3771;

    // 0x1414971bc: shr rcx, 0x3c
    rcx = t18;

    // 0x1414971c0: mov r10, r9
    r10 = v3771;

    // 0x1414971c3: shr r10, 0x20
    r10 = t19;

    // 0x1414971c7: shr r10, cl
    r10 = t20;

    // 0x1414971ca: xor r10, r9
    r10 = t21;

    // 0x1414971cd: imul r10, rsi
    r10 = t22;

    // 0x1414971d1: xor r10, rdi
    r10 = t23;

    // 0x1414971de: xor r9, r10
    r9 = t24;

    // 0x1414971eb: mov r10, r11
    r10 = v3707;

    // 0x1414971ee: mov r14, r11
    r14 = v3707;

    // 0x1414971f1: xor r10, rsi
    r10 = t25;

    // 0x1414971f4: imul r10, rsi
    r10 = t26;

    // 0x1414971f8: mov rcx, r10
    rcx = v3840;

    // 0x1414971fb: shr rcx, 0x3c
    rcx = t27;

    // 0x1414971ff: mov r11, r10
    r11 = v3840;

    // 0x141497202: shr r11, 0x20
    r11 = t28;

    // 0x141497206: shr r11, cl
    r11 = t29;

    // 0x141497209: xor r11, r10
    r11 = t30;

    // 0x14149720c: imul r11, rsi
    r11 = t31;

    // 0x141497210: xor r11, rdi
    r11 = t32;

    // 0x14149721d: xor rcx, r11
    rcx = t33;

    // 0x141497220: xor rax, rdi
    rax = t34;

    // 0x141497234: add rsi, rax
    rsi = t35;

    // 0x141497239: or rcx, r9
    rcx = t36;

    // 0x14149723c: sete bl
    rbx = t37;

    // 0x141497249: mov r10, r14
    r10 = v3831;

    // 0x14149724c: xor r10, r9
    r10 = t38;

    // 0x14149724f: imul r10, r9
    r10 = t39;

    // 0x141497253: mov rcx, r10
    rcx = v3951;

    // 0x141497256: shr rcx, 0x3c
    rcx = t40;

    // 0x14149725a: mov r11, r10
    r11 = v3951;

    // 0x14149725d: shr r11, 0x20
    r11 = t41;

    // 0x141497261: shr r11, cl
    r11 = t42;

    // 0x141497264: xor r11, r10
    r11 = t43;

    // 0x141497267: imul r11, r9
    r11 = t44;

    // 0x14149726b: xor r11, rdi
    r11 = t45;

    // 0x141497280: sete al
    rax = t46;

    // 0x141497283: and eax, ebx
    rax = t47;

    // 0x141497296: mov r14, qword ptr [rbp - 0x70]
    r14 = v3028;

    // 0x14149729a: mov rdi, r14
    rdi = v4033;

    // 0x14149729d: xor rdi, r10
    rdi = v4031;

    // 0x1414972a4: mov rcx, rdi
    rcx = v4044;

    // 0x1414972ab: mov r9, rdi
    r9 = v4044;

    // 0x1414972c2: mov rbx, r14
    rbx = v4033;

    // 0x1414972c5: xor rbx, r11
    rbx = v4080;

    // 0x1414972cc: mov rcx, rbx
    rcx = v4091;

    // 0x1414972d3: mov rdi, rbx
    rdi = v4091;

    // 0x1414972f5: mov r11, r14
    r11 = v4033;

    // 0x1414972f8: xor r11, r10
    r11 = v4142;

    // 0x1414972ff: mov rcx, r11
    rcx = v4153;

    // 0x141497306: mov rbx, r11
    rbx = v4153;

    // 0x14149730d: shr rbx, cl
    rbx = v4168;

    // 0x141497334: imul rsi, rax
    rsi = t48;

    // 0x141497347: sub r9, rsi
    r9 = t49;

    // 0x141497351: imul r9, rax
    r9 = v4233;

    // 0x14149736d: mov rbx, r14
    rbx = v4033;

    // 0x141497370: xor rbx, r11
    rbx = v4278;

    // 0x141497377: mov rcx, rbx
    rcx = v4289;

    // 0x141497382: mov r12, rbx
    r12 = v4289;

    // 0x1414973b9: mov r11, r14
    r11 = v4033;

    // 0x1414973bc: xor r11, rdx
    r11 = v4383;

    // 0x1414973c3: mov rcx, r11
    rcx = v4394;

    // 0x1414973ca: mov rbx, r11
    rbx = v4394;

    // 0x1414973e8: add r9, rsi
    r9 = t50;

    // 0x1414973eb: sub rbx, r9
    rbx = t51;

    // 0x1414973f8: add r10, rbx
    r10 = t52;

    // 0x1414973ff: add r10, r9
    r10 = v4461;

    // 0x14149740c: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2996;

    // 0x141497410: mov rdx, rbx
    rdx = v4501;

    // 0x141497413: xor rdx, rdi
    rdx = v4499;

    // 0x14149741a: mov rcx, rdx
    rcx = v4512;

    // 0x141497421: mov rsi, rdx
    rsi = v4512;

    // 0x141497438: mov r11, rbx
    r11 = v4501;

    // 0x14149743b: mov r12, rbx
    r12 = v4501;

    // 0x14149743e: xor r11, r9
    r11 = v4548;

    // 0x141497445: mov rcx, r11
    rcx = v4561;

    // 0x14149744c: mov rdx, r11
    rdx = v4561;

    // 0x141497453: shr rdx, cl
    rdx = v4576;

    // 0x14149746e: mov r9, rbx
    r9 = v4501;

    // 0x141497471: xor r9, rdi
    r9 = v4612;

    // 0x141497478: mov rcx, r9
    rcx = v4623;

    // 0x14149747f: mov r11, r9
    r11 = v4623;

    // 0x1414974c1: sub r9, r10
    r9 = t53;

    // 0x1414974e3: mov rdi, r12
    rdi = v4552;

    // 0x1414974e6: xor rdi, rax
    rdi = v4751;

    // 0x1414974ed: mov rcx, rdi
    rcx = v4762;

    // 0x1414974f4: mov r11, rdi
    r11 = v4762;

    // 0x14149751a: mov rbx, rcx
    rbx = v4826;

    // 0x141497527: mov rdi, r12
    rdi = v4552;

    // 0x14149752a: xor rdi, rax
    rdi = v4830;

    // 0x141497531: mov rcx, rdi
    rcx = v4841;

    // 0x141497538: mov r11, rdi
    r11 = v4841;

    // 0x141497548: mov r15, rbx
    r15 = v4872;

    // 0x141497559: sub r11, r10
    r11 = t54;

    // 0x14149755c: sub r11, r9
    r11 = v4910;

    // 0x141497569: add rdi, r11
    rdi = t55;

    // 0x141497576: mov rsi, r12
    rsi = v4552;

    // 0x141497579: mov r11, r12
    r11 = v4552;

    // 0x14149757c: xor r11, r8
    r11 = v4936;

    // 0x141497583: mov rcx, r11
    rcx = v4949;

    // 0x14149758a: mov rdx, r11
    rdx = v4949;

    // 0x14149759e: xor r12, rbx
    r12 = v4978;

    // 0x1414975a5: mov rcx, r12
    rcx = v4987;

    // 0x1414975ac: mov rax, r12
    rax = v4987;

    // 0x1414975de: mov r12, rsi
    r12 = v4938;

    // 0x1414975e1: xor rsi, rdx
    rsi = v5054;

    // 0x1414975e8: mov rcx, rsi
    rcx = v5065;

    // 0x1414975ef: mov rbx, rsi
    rbx = v5065;

    // 0x141497617: mov r8, qword ptr [rbp - 0x10]
    r8 = v3450;

    // 0x141497622: add rdx, r10
    rdx = v4491;

    // 0x14149762f: sub rsi, rdx
    rsi = t56;

    // 0x141497651: mov r11, r12
    r11 = v5056;

    // 0x141497654: xor r11, r8
    r11 = v5189;

    // 0x14149765b: mov rcx, r11
    rcx = v5200;

    // 0x141497662: mov rbx, r11
    rbx = v5200;

    // 0x14149768a: mov r11, r8
    r11 = v5264;

    // 0x141497697: mov rbx, r12
    rbx = v5056;

    // 0x14149769a: xor rbx, r8
    rbx = v5268;

    // 0x1414976a1: mov rcx, rbx
    rcx = v5279;

    // 0x1414976a8: mov r12, rbx
    r12 = v5279;

    // 0x1414976c7: mov rax, r12
    rax = v5339;

    // 0x1414976ca: sub rax, r10
    rax = t57;

    // 0x1414976cd: sub rax, r9
    rax = v5348;

    // 0x1414976d0: sub rax, rdi
    rax = v5356;

    // 0x1414976d3: sub rax, rsi
    rax = v5364;

    // 0x1414976e0: add rcx, rax
    rcx = t58;

    // 0x1414976e3: add rdx, qword ptr [rbp - 0x60]
    rdx = t59;

    // 0x1414976e7: add rdx, rsi
    rdx = v5390;

    // 0x1414976f4: add rax, rdx
    rax = t60;

    // 0x1414976fb: add rax, rcx
    rax = v5408;

    // 0x14149770c: mov r9, qword ptr [rbp - 0x38]
    r9 = v2968;

    // 0x141497710: and rcx, r9
    rcx = t61;

    // 0x141497713: add rcx, rcx
    rcx = t62;

    // 0x141497720: add rax, r9
    rax = t63;

    // 0x141497723: mov rdx, rax
    rdx = v5460;

    // 0x141497726: sub rax, rcx
    rax = t64;

    // 0x141497733: mov rdi, r9
    rdi = v5441;

    // 0x141497736: and rdi, rsi
    rdi = t65;

    // 0x141497739: and rdx, rsi
    rdx = t66;

    // 0x14149773c: mov rcx, r9
    rcx = v5441;

    // 0x14149773f: shr rcx, 0x28
    rcx = t67;

    // 0x141497743: mov r8, r9
    r8 = v5441;

    // 0x141497746: shr r8, 0x27
    r8 = t68;

    // 0x14149774a: and r8d, 0x5c94b3
    r8 = t69;

    // 0x141497754: adc ecx, 0
    rcx = t70;

    // 0x141497757: and rax, rsi
    rax = t71;

    // 0x14149775d: sbb ecx, r8d
    rcx = t72;

    // 0x141497760: add ecx, 0x2e4a59
    rcx = t73;

    // 0x141497766: shl rcx, 0x28
    rcx = t74;

    // 0x14149776a: or rcx, rax
    rcx = t75;

    // 0x14149776d: mov rax, qword ptr [rbp - 0x48]
    rax = v4425;

    // 0x141497771: or rax, qword ptr [rbp - 0x50]
    rax = v4241;

    // 0x141497775: mov r15, r14
    r15 = v4033;

    // 0x141497778: sub r15, rcx
    r15 = t76;

    // 0x14149777b: imul r15, rax
    r15 = v5597;

    // 0x14149777f: add r15, rcx
    r15 = t77;

    // 0x141497782: mov r14, qword ptr [rbp - 0x28]
    r14 = v4872;

    // 0x141497786: or r14, qword ptr [rbp - 0x40]
    r14 = v4718;

    // 0x14149778a: mov eax, r9d
    rax = t78;

    // 0x14149778d: and eax, 0x883bd0
    rax = t79;

    // 0x141497792: add eax, eax
    rax = t80;

    // 0x141497799: lea ebx, [r9 + rcx]
    rbx = t81;

    // 0x1414977a3: and ebx, r8d
    rbx = t82;

    // 0x1414977a6: neg eax
    rax = t83;

    // 0x1414977a8: lea r11d, [r9 + rax]
    r11 = t84;

    // 0x1414977ac: add r11d, 0x1883bd0
    r11 = t85;

    // 0x1414977b3: and r11d, r8d
    r11 = t86;

    // 0x1414977b6: mov r10, r9
    r10 = v5441;

    // 0x1414977b9: shr r10, 0x19
    r10 = t87;

    // 0x1414977bd: mov rsi, r9
    rsi = v5441;

    // 0x1414977c0: shr rsi, 0x18
    rsi = t88;

    // 0x1414977c4: and esi, 0x14d29a9
    rsi = t89;

    // 0x1414977ce: setb dl
    rdx = t90;

    // 0x1414977d6: seta cl
    rcx = t91;

    // 0x1414977d9: add r10d, edx
    r10 = t92;

    // 0x1414977e2: lea ebx, [r10 + r13]
    rbx = t93;

    // 0x1414977e6: mov edi, ebx
    rdi = t93;

    // 0x1414977e8: and edi, r8d
    rdi = t94;

    // 0x1414977eb: sub ebx, esi
    rbx = t95;

    // 0x1414977ed: sub ebx, ecx
    rbx = t96;

    // 0x1414977ef: and r8d, ebx
    r8 = t97;

    // 0x1414977f2: shl rbx, 0x19
    rbx = t98;

    // 0x1414977f6: or r11, rbx
    r11 = t99;

    // 0x1414977f9: mov rbx, r9
    rbx = v5441;

    // 0x1414977fc: shr rbx, 0x32
    rbx = t100;

    // 0x141497800: shr r9, 0x31
    r9 = t101;

    // 0x141497804: and r9d, 0x1386
    r9 = t102;

    // 0x141497810: setb al
    rax = t103;

    // 0x14149781d: sete r13b
    r13 = t104;

    // 0x141497821: and r13d, edx
    r13 = t105;

    // 0x141497824: or r13d, eax
    r13 = t106;

    // 0x141497827: add esi, ecx
    rsi = t107;

    // 0x141497829: neg esi
    rsi = t108;

    // 0x141497833: sete al
    rax = t109;

    // 0x141497836: and eax, ecx
    rax = t110;

    // 0x14149783d: seta dl
    rdx = t111;

    // 0x141497840: or edx, eax
    rdx = t112;

    // 0x141497842: or edx, r9d
    rdx = t113;

    // 0x141497845: add r13d, ebx
    r13 = t114;

    // 0x141497848: sub r13d, edx
    r13 = t115;

    // 0x141497855: and rcx, r11
    rcx = t116;

    // 0x141497858: add r13d, 0x9c3
    r13 = t117;

    // 0x14149785f: shl r13, 0x32
    r13 = t118;

    // 0x141497863: sub rcx, r15
    rcx = t119;

    // 0x141497866: add rcx, r13
    rcx = t120;

    // 0x14149786d: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2805;

    // 0x141497874: sub rdx, r15
    rdx = t121;

    // 0x141497877: sub rdx, rcx
    rdx = v6027;

    // 0x14149787a: add rcx, r15
    rcx = v5609;

    // 0x14149787d: mov rax, qword ptr [rbp - 0x18]
    rax = v5310;

    // 0x141497881: or rax, qword ptr [rbp - 0x20]
    rax = v5156;

    // 0x141497889: add rcx, rdx
    rcx = v6043;

    // 0x14149788c: mov r8, qword ptr [rbp - 0x68]
    r8 = v3575;

    // 0x1414978ac: mov r11, qword ptr [rbp - 0x58]
    r11 = v2831;

    // 0x1414978b3: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2818;

    // 0x1414978ba: lea r9, [rdi + r10]
    r9 = t122;

    // 0x1414978be: sub r9, rsi
    r9 = t123;

    // 0x1414978c1: mov bl, byte ptr [rbp - 1]
    rbx = t124;

    // 0x1414978c6: mov r15, qword ptr [rbp - 0x78]
    r15 = v4363;

    // 0x1414978d1: mov r15, qword ptr [rbp - 0x80]
    r15 = v2673;

    // 0x1414978d5: mov r13, qword ptr [rbp - 0x10]
    r13 = v5420;

    // 0x1414978e0: setne cl
    rcx = t125;

    // 0x1414978e3: or cl, bl
    rcx = t125;

    // 0x1414978e5: and cl, dl
    rcx = t126;

    // 0x1414978ea: mov rdx, rcx
    rdx = v6171;

    // 0x1414978ed: or rdx, r14
    rdx = v5619;

    // 0x1414978fe: imul r9, r10
    r9 = t127;

    // 0x141497902: add r9, rdi
    r9 = t128;

    // 0x141497905: sub r9, rsi
    r9 = t129;

    // 0x141497908: sub r9, rdx
    r9 = v6200;

    // 0x14149790e: add rsi, rdx
    rsi = v6216;

    // 0x141497922: add rdx, r9
    rdx = v6234;

    // 0x141497936: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2983;

    // 0x14149793d: sub rdi, rdx
    rdi = t130;

    // 0x14149794a: add rsi, rdi
    rsi = t131;

    // 0x14149794d: or r14, rax
    r14 = v6053;

    // 0x141497950: or r14, rcx
    r14 = v6171;

    // 0x141497964: add rcx, rsi
    rcx = v6310;

    // 0x14149796e: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3267;

    // 0x141497975: add rcx, qword ptr [rbp - 0x30]
    rcx = v2996;

    // 0x14149797d: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3171;

    // 0x141497984: add rcx, rsi
    rcx = v6355;

    // 0x141497998: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3011;

    // 0x14149799f: imul rcx, rdx
    rcx = t132;

    // 0x1414979a7: add rcx, rdx
    rcx = v6378;

    // 0x1414979b9: add r14, rsi
    r14 = v6355;

    // 0x1414979cd: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3896;

    // 0x1414979d4: sub rcx, rsi
    rcx = t133;

    // 0x1414979dc: sub r12, rsi
    r12 = t134;

    // 0x1414979df: sub r12, rcx
    r12 = v6446;

    // 0x1414979ec: add rdx, r12
    rdx = t135;

    // 0x1414979f4: add rsi, qword ptr [rbp - 0x60]
    rsi = t136;

    // 0x1414979f8: add rsi, rcx
    rsi = v6476;

    // 0x141497a05: add rcx, rsi
    rcx = t137;

    // 0x141497a08: add rcx, rdx
    rcx = v6494;

    // 0x141497a1c: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4013;

    // 0x141497a23: imul rdx, rcx
    rdx = t138;

    // 0x141497a31: imul rsi, rcx
    rsi = t139;

    // 0x141497a3f: add rcx, rsi
    rcx = t140;

    // 0x141497a42: imul rcx, qword ptr [rbp - 0x50]
    rcx = v6537;

    // 0x141497a47: sub rsi, rcx
    rsi = t141;

    // 0x141497a54: add rdi, rsi
    rdi = t142;

    // 0x141497a5c: sub rsi, rdi
    rsi = v6549;

    // 0x141497a69: add r8, rsi
    r8 = t143;

    // 0x141497a71: sub rsi, r8
    rsi = v6571;

    // 0x141497a7e: add r9, rsi
    r9 = t144;

    // 0x141497a86: sub rsi, r9
    rsi = v6593;

    // 0x141497a93: add r10, rsi
    r10 = t145;

    // 0x141497a9a: add rdx, r11
    rdx = t146;

    // 0x141497a9d: add rdx, rcx
    rdx = t147;

    // 0x141497aa0: add rdx, rdi
    rdx = v6645;

    // 0x141497aa3: add rdx, r8
    rdx = v6653;

    // 0x141497aa6: add rdx, r9
    rdx = v6661;

    // 0x141497aa9: add rdx, r10
    rdx = v6669;

    // 0x141497ab6: add rax, rdx
    rax = t148;

    // 0x141497ab9: add rax, qword ptr [rbp - 0x10]
    rax = t149;

    // 0x141497abd: mov r12, r15
    r12 = v6129;

    // 0x141497ac7: pop rbp
    rbp = v2057;

    // 0x1404267cd: mov rsp, r12
    rsp = v6703;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6064;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6246;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6322;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6357;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6388;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6411;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v6761;

    // 0x1401c07ec: mov rsi, r8
    rsi = v6737;

    // 0x1401c07f4: mov r15, rcx
    r15 = v6731;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t150;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3009;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v6933;

    // 0x1401c0827: imul r8, rdx
    r8 = t151;

    // 0x1401c082b: mov r13, r8
    r13 = v6943;

    // 0x1401c082e: shr r13, 0x20
    r13 = t152;

    // 0x1401c0832: mov rcx, r8
    rcx = v6943;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t153;

    // 0x1401c0839: shr r13, cl
    r13 = t154;

    // 0x1401c083c: xor r13, r8
    r13 = t155;

    // 0x1401c083f: imul r13, rdx
    r13 = t156;

    // 0x1401c0843: xor r13, rbx
    r13 = t157;

    // 0x1401c0850: imul rcx, r13
    rcx = t158;

    // 0x1401c085e: xor r14, rcx
    r14 = t159;

    // 0x1401c0861: imul r14, rax
    r14 = t160;

    // 0x1401c086f: imul rax, r13
    rax = t161;

    // 0x1401c087a: neg rax
    rax = t162;

    // 0x1401c088b: imul rax, r13
    rax = t163;

    // 0x1401c0896: neg rax
    rax = t164;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t165;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t166;

    // 0x1401c08b8: xor rbp, rax
    rbp = t167;

    // 0x1401c08bb: mov r9, rcx
    r9 = v7025;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t168;

    // 0x1401c08d0: sub rax, r12
    rax = t169;

    // 0x1401c08d3: mov r8, rbp
    r8 = v7060;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t170;
    *(uint8_t*)0x7fff001fee4e = t171;
    *(uint8_t*)0x7fff001fee4d = t172;
    *(uint8_t*)0x7fff001fee4c = t173;
    *(uint8_t*)0x7fff001fee4b = t174;
    *(uint8_t*)0x7fff001fee4a = t175;
    *(uint8_t*)0x7fff001fee49 = t176;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t177;
    *(uint8_t*)0x7fff001fee76 = t178;
    *(uint8_t*)0x7fff001fee75 = t179;
    *(uint8_t*)0x7fff001fee74 = t180;
    *(uint8_t*)0x7fff001fee73 = t181;
    *(uint8_t*)0x7fff001fee72 = t182;
    *(uint8_t*)0x7fff001fee71 = t183;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t184;
    *(uint8_t*)0x7fff001fee96 = t185;
    *(uint8_t*)0x7fff001fee95 = t186;
    *(uint8_t*)0x7fff001fee94 = t187;
    *(uint8_t*)0x7fff001fee93 = t188;
    *(uint8_t*)0x7fff001fee92 = t189;
    *(uint8_t*)0x7fff001fee91 = t190;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t191;
    *(uint8_t*)0x7fff001feece = t192;
    *(uint8_t*)0x7fff001feecd = t193;
    *(uint8_t*)0x7fff001feecc = t194;
    *(uint8_t*)0x7fff001feecb = t195;
    *(uint8_t*)0x7fff001feeca = t196;
    *(uint8_t*)0x7fff001feec9 = t197;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t198;
    *(uint8_t*)0x7fff001fee26 = t199;
    *(uint8_t*)0x7fff001fee25 = t200;
    *(uint8_t*)0x7fff001fee24 = t201;
    *(uint8_t*)0x7fff001fee23 = t202;
    *(uint8_t*)0x7fff001fee22 = t203;
    *(uint8_t*)0x7fff001fee21 = t204;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t205;
    *(uint8_t*)0x7fff001fef2e = t206;
    *(uint8_t*)0x7fff001fef2d = t207;
    *(uint8_t*)0x7fff001fef2c = t208;
    *(uint8_t*)0x7fff001fef2b = t209;
    *(uint8_t*)0x7fff001fef2a = t210;
    *(uint8_t*)0x7fff001fef29 = t211;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t212;
    *(uint8_t*)0x7fff001fef3e = t213;
    *(uint8_t*)0x7fff001fef3d = t214;
    *(uint8_t*)0x7fff001fef3c = t215;
    *(uint8_t*)0x7fff001fef3b = t216;
    *(uint8_t*)0x7fff001fef3a = t217;
    *(uint8_t*)0x7fff001fef39 = t218;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t219;
    *(uint8_t*)0x7fff001fef46 = t220;
    *(uint8_t*)0x7fff001fef45 = t221;
    *(uint8_t*)0x7fff001fef44 = t222;
    *(uint8_t*)0x7fff001fef43 = t223;
    *(uint8_t*)0x7fff001fef42 = t224;
    *(uint8_t*)0x7fff001fef41 = t225;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t226;
    *(uint8_t*)0x7fff001fef66 = t227;
    *(uint8_t*)0x7fff001fef65 = t228;
    *(uint8_t*)0x7fff001fef64 = t229;
    *(uint8_t*)0x7fff001fef63 = t230;
    *(uint8_t*)0x7fff001fef62 = t231;
    *(uint8_t*)0x7fff001fef61 = t232;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t233;
    *(uint8_t*)0x7fff001fef96 = t234;
    *(uint8_t*)0x7fff001fef95 = t235;
    *(uint8_t*)0x7fff001fef94 = t236;
    *(uint8_t*)0x7fff001fef93 = t237;
    *(uint8_t*)0x7fff001fef92 = t238;
    *(uint8_t*)0x7fff001fef91 = t239;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t240;
    *(uint8_t*)0x7fff001fef9e = t241;
    *(uint8_t*)0x7fff001fef9d = t242;
    *(uint8_t*)0x7fff001fef9c = t243;
    *(uint8_t*)0x7fff001fef9b = t244;
    *(uint8_t*)0x7fff001fef9a = t245;
    *(uint8_t*)0x7fff001fef99 = t246;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t247;
    *(uint8_t*)0x7fff001fefb6 = t248;
    *(uint8_t*)0x7fff001fefb5 = t249;
    *(uint8_t*)0x7fff001fefb4 = t250;
    *(uint8_t*)0x7fff001fefb3 = t251;
    *(uint8_t*)0x7fff001fefb2 = t252;
    *(uint8_t*)0x7fff001fefb1 = t253;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404837dc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401a77be: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401a77cf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141496e10: push rbp
    *(uint8_t*)0x7fff001fee37 = t226;
    *(uint8_t*)0x7fff001fee36 = t227;
    *(uint8_t*)0x7fff001fee35 = t228;
    *(uint8_t*)0x7fff001fee34 = t229;
    *(uint8_t*)0x7fff001fee33 = t230;
    *(uint8_t*)0x7fff001fee32 = t231;
    *(uint8_t*)0x7fff001fee31 = t232;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141496e1f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x3d;
    *(uint8_t*)0x7fff001fedd6 = 0x29;
    *(uint8_t*)0x7fff001fedd5 = 0x5;
    *(uint8_t*)0x7fff001fedd4 = 0x2d;
    *(uint8_t*)0x7fff001fedd3 = 0xc1;
    *(uint8_t*)0x7fff001fedd2 = 0xba;
    *(uint8_t*)0x7fff001fedd1 = 0x31;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x141496e28: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t254;
    *(uint8_t*)0x7fff001fed76 = t255;
    *(uint8_t*)0x7fff001fed75 = t256;
    *(uint8_t*)0x7fff001fed74 = t257;
    *(uint8_t*)0x7fff001fed73 = t258;
    *(uint8_t*)0x7fff001fed72 = t259;
    *(uint8_t*)0x7fff001fed71 = t260;
    *(uint64_t*)0x7fff001fed70 = v2805;

    // 0x141496e34: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t261;
    *(uint8_t*)0x7fff001fed66 = t262;
    *(uint8_t*)0x7fff001fed65 = t263;
    *(uint8_t*)0x7fff001fed64 = t264;
    *(uint8_t*)0x7fff001fed63 = t265;
    *(uint8_t*)0x7fff001fed62 = t266;
    *(uint8_t*)0x7fff001fed61 = t267;
    *(uint64_t*)0x7fff001fed60 = v2818;

    // 0x141496e65: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v2831;

    // 0x141496e86: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xb702a2a1234cc2ea;

    // 0x141496e99: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x3473e4396d9b138;

    // 0x141496ea9: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x3473e4396d9b137;

    // 0x141496eaf: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141496eca: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t268;
    *(uint8_t*)0x7fff001fedfe = t269;
    *(uint8_t*)0x7fff001fedfd = t270;
    *(uint8_t*)0x7fff001fedfc = t271;
    *(uint8_t*)0x7fff001fedfb = t272;
    *(uint8_t*)0x7fff001fedfa = t273;
    *(uint8_t*)0x7fff001fedf9 = t274;
    *(uint64_t*)0x7fff001fedf8 = v2968;

    // 0x141496ede: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t275;
    *(uint8_t*)0x7fff001fed6e = t276;
    *(uint8_t*)0x7fff001fed6d = t277;
    *(uint8_t*)0x7fff001fed6c = t278;
    *(uint8_t*)0x7fff001fed6b = t279;
    *(uint8_t*)0x7fff001fed6a = t280;
    *(uint8_t*)0x7fff001fed69 = t281;
    *(uint64_t*)0x7fff001fed68 = v2983;

    // 0x141496eed: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2996;

    // 0x141496f01: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t282;
    *(uint8_t*)0x7fff001fed96 = t283;
    *(uint8_t*)0x7fff001fed95 = t284;
    *(uint8_t*)0x7fff001fed94 = t285;
    *(uint8_t*)0x7fff001fed93 = t286;
    *(uint8_t*)0x7fff001fed92 = t287;
    *(uint8_t*)0x7fff001fed91 = t288;
    *(uint64_t*)0x7fff001fed90 = v3011;

    // 0x141496f1e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3028;

    // 0x141496f59: mov qword ptr [r10 + r8], r9
    *(uint8_t*)0x7fff001ff03f = t289;
    *(uint8_t*)0x7fff001ff03e = t290;
    *(uint8_t*)0x7fff001ff03d = t291;
    *(uint8_t*)0x7fff001ff03c = t292;
    *(uint8_t*)0x7fff001ff03b = t293;
    *(uint8_t*)0x7fff001ff03a = t294;
    *(uint8_t*)0x7fff001ff039 = t295;
    *(uint64_t*)0x7fff001ff038 = v3009;

    // 0x141496fab: mov qword ptr [r10 + r8], rax
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v3171;

    // 0x141496faf: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3171;

    // 0x141496fea: mov qword ptr [r10 + r8], rax
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v3171;

    // 0x141496ffb: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3267;

    // 0x14149707d: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t296;
    *(uint8_t*)0x7fff001fed86 = t297;
    *(uint8_t*)0x7fff001fed85 = t298;
    *(uint8_t*)0x7fff001fed84 = t299;
    *(uint8_t*)0x7fff001fed83 = t300;
    *(uint8_t*)0x7fff001fed82 = t301;
    *(uint8_t*)0x7fff001fed81 = t302;
    *(uint64_t*)0x7fff001fed80 = v3410;

    // 0x141497094: cmp r14, r11
    *(bytes<0>*)<sym> = 0xa47b469622127efe;

    // 0x14149709a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3450;

    // 0x1414970a8: mov dword ptr [r11 + r9], r13d
    *(uint8_t*)0x7fff001ff023 = t286;
    *(uint8_t*)0x7fff001ff022 = t287;
    *(uint8_t*)0x7fff001ff021 = t288;
    *(uint8_t*)0x7fff001ff020 = t303;
    *(uint32_t*)0x7fff001ff020 = t304;

    // 0x141497142: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v3633;

    // 0x141497223: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t305;
    *(uint8_t*)0x7fff001fed9e = t306;
    *(uint8_t*)0x7fff001fed9d = t307;
    *(uint8_t*)0x7fff001fed9c = t308;
    *(uint8_t*)0x7fff001fed9b = t309;
    *(uint8_t*)0x7fff001fed9a = t310;
    *(uint8_t*)0x7fff001fed99 = t311;
    *(uint64_t*)0x7fff001fed98 = v3896;

    // 0x141497278: cmp r11, rcx
    *(bytes<0>*)<sym> = t312;

    // 0x141497283: and eax, ebx
    *(bytes<0>*)<sym> = t313;

    // 0x141497285: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t314;
    *(uint8_t*)0x7fff001feda6 = t315;
    *(uint8_t*)0x7fff001feda5 = t316;
    *(uint8_t*)0x7fff001feda4 = t317;
    *(uint8_t*)0x7fff001feda3 = t318;
    *(uint8_t*)0x7fff001feda2 = t319;
    *(uint8_t*)0x7fff001feda1 = t320;
    *(uint64_t*)0x7fff001feda0 = v4013;

    // 0x14149734d: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4241;

    // 0x141497358: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0xff;
    *(uint8_t*)0x7fff001fedae = 0xfd;
    *(uint8_t*)0x7fff001fedad = 0xfd;
    *(uint8_t*)0x7fff001fedac = 0xea;
    *(uint8_t*)0x7fff001fedab = 0x75;
    *(uint8_t*)0x7fff001fedaa = 0xb6;
    *(uint8_t*)0x7fff001feda9 = 0xff;
    *(uint64_t*)0x7fff001feda8 = v4258;

    // 0x14149737e: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x1414973a8: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xc;
    *(uint8_t*)0x7fff001fedbe = 0x91;
    *(uint8_t*)0x7fff001fedbd = 0x32;
    *(uint8_t*)0x7fff001fedbc = 0x1b;
    *(uint8_t*)0x7fff001fedbb = 0x96;
    *(uint8_t*)0x7fff001fedba = 0xd9;
    *(uint8_t*)0x7fff001fedb9 = 0xc1;
    *(uint64_t*)0x7fff001fedb8 = v4363;

    // 0x1414973da: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4425;

    // 0x1414974b3: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x52;
    *(uint8_t*)0x7fff001fedce = 0xde;
    *(uint8_t*)0x7fff001fedcd = 0x2f;
    *(uint8_t*)0x7fff001fedcc = 0x8;
    *(uint8_t*)0x7fff001fedcb = 0xe3;
    *(uint8_t*)0x7fff001fedca = 0x14;
    *(uint8_t*)0x7fff001fedc9 = 0x8e;
    *(uint64_t*)0x7fff001fedc8 = v3575;

    // 0x1414974c7: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4718;

    // 0x141497514: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2383ff9bf92c8d39;

    // 0x14149754b: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4872;

    // 0x141497635: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5156;

    // 0x141497683: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf3da568f7321586e;

    // 0x1414976b9: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5310;

    // 0x1414976fe: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t321;
    *(uint8_t*)0x7fff001fee26 = t322;
    *(uint8_t*)0x7fff001fee25 = t323;
    *(uint8_t*)0x7fff001fee24 = t324;
    *(uint8_t*)0x7fff001fee23 = t325;
    *(uint8_t*)0x7fff001fee22 = t326;
    *(uint8_t*)0x7fff001fee21 = t327;
    *(uint64_t*)0x7fff001fee20 = v5420;

    // 0x14149774a: and r8d, 0x5c94b3
    *(bytes<0>*)<sym> = t328;

    // 0x141497751: cmp rdx, rdi
    *(bytes<0>*)<sym> = t329;

    // 0x141497754: adc ecx, 0
    *(bytes<0>*)<sym> = t330;

    // 0x14149775a: cmp rdx, rax
    *(bytes<0>*)<sym> = t331;

    // 0x14149775d: sbb ecx, r8d
    *(bytes<0>*)<sym> = t332;

    // 0x141497760: add ecx, 0x2e4a59
    *(bytes<0>*)<sym> = t333;

    // 0x14149778a: mov eax, r9d
    *(bytes<0>*)<sym> = t334;

    // 0x14149778d: and eax, 0x883bd0
    *(bytes<0>*)<sym> = t335;

    // 0x141497792: add eax, eax
    *(bytes<0>*)<sym> = t336;

    // 0x141497799: lea ebx, [r9 + rcx]
    *(bytes<0>*)<sym> = t337;

    // 0x1414977a3: and ebx, r8d
    *(bytes<0>*)<sym> = t338;

    // 0x1414977a6: neg eax
    *(bytes<0>*)<sym> = t339;

    // 0x1414977a8: lea r11d, [r9 + rax]
    *(bytes<0>*)<sym> = t340;

    // 0x1414977ac: add r11d, 0x1883bd0
    *(bytes<0>*)<sym> = t341;

    // 0x1414977b3: and r11d, r8d
    *(bytes<0>*)<sym> = t342;

    // 0x1414977c4: and esi, 0x14d29a9
    *(bytes<0>*)<sym> = t343;

    // 0x1414977cc: cmp ebx, ecx
    *(bytes<0>*)<sym> = t344;

    // 0x1414977d3: cmp r11d, ebx
    *(bytes<0>*)<sym> = t345;

    // 0x1414977d9: add r10d, edx
    *(bytes<0>*)<sym> = t346;

    // 0x1414977e2: lea ebx, [r10 + r13]
    *(bytes<0>*)<sym> = t347;

    // 0x1414977e8: and edi, r8d
    *(bytes<0>*)<sym> = t348;

    // 0x1414977eb: sub ebx, esi
    *(bytes<0>*)<sym> = t349;

    // 0x1414977ed: sub ebx, ecx
    *(bytes<0>*)<sym> = t350;

    // 0x1414977ef: and r8d, ebx
    *(bytes<0>*)<sym> = t351;

    // 0x141497804: and r9d, 0x1386
    *(bytes<0>*)<sym> = t352;

    // 0x14149780d: cmp edi, r13d
    *(bytes<0>*)<sym> = t353;

    // 0x141497816: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = t354;

    // 0x141497821: and r13d, edx
    *(bytes<0>*)<sym> = t355;

    // 0x141497824: or r13d, eax
    *(bytes<0>*)<sym> = t356;

    // 0x141497827: add esi, ecx
    *(bytes<0>*)<sym> = t357;

    // 0x141497829: neg esi
    *(bytes<0>*)<sym> = t358;

    // 0x14149782d: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t359;

    // 0x141497836: and eax, ecx
    *(bytes<0>*)<sym> = t360;

    // 0x14149783a: cmp r8d, edi
    *(bytes<0>*)<sym> = t361;

    // 0x141497840: or edx, eax
    *(bytes<0>*)<sym> = t362;

    // 0x141497842: or edx, r9d
    *(bytes<0>*)<sym> = t363;

    // 0x141497845: add r13d, ebx
    *(bytes<0>*)<sym> = t364;

    // 0x141497848: sub r13d, edx
    *(bytes<0>*)<sym> = t365;

    // 0x141497858: add r13d, 0x9c3
    *(bytes<0>*)<sym> = t366;

    // 0x1414978d9: mov qword ptr [r15], r13
    *(uint8_t*)0x7fff001fee47 = t367;
    *(uint8_t*)0x7fff001fee46 = t368;
    *(uint8_t*)0x7fff001fee45 = t369;
    *(uint8_t*)0x7fff001fee44 = t370;
    *(uint8_t*)0x7fff001fee43 = t371;
    *(uint8_t*)0x7fff001fee42 = t372;
    *(uint8_t*)0x7fff001fee41 = t373;
    *(uint64_t*)0x7fff001fee40 = v6131;

    // 0x1414978dc: mov qword ptr [r15 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t374;
    *(uint8_t*)0x7fff001fee4e = t375;
    *(uint8_t*)0x7fff001fee4d = t376;
    *(uint8_t*)0x7fff001fee4c = t377;
    *(uint8_t*)0x7fff001fee4b = t378;
    *(uint8_t*)0x7fff001fee4a = t379;
    *(uint8_t*)0x7fff001fee49 = t380;
    *(uint64_t*)0x7fff001fee48 = v6064;

    // 0x141497925: mov qword ptr [r15 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x40;
    *(uint8_t*)0x7fff001fee72 = 0x16;
    *(uint8_t*)0x7fff001fee71 = 0x80;
    *(uint64_t*)0x7fff001fee70 = v6246;

    // 0x141497967: mov qword ptr [r15 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = 0xf7;
    *(uint8_t*)0x7fff001fef2e = 0x7a;
    *(uint8_t*)0x7fff001fef2d = 0xd5;
    *(uint8_t*)0x7fff001fef2c = 0x4;
    *(uint8_t*)0x7fff001fef2b = 0x6;
    *(uint8_t*)0x7fff001fef2a = 0x9e;
    *(uint8_t*)0x7fff001fef29 = 0x48;
    *(uint64_t*)0x7fff001fef28 = v6322;

    // 0x141497987: mov qword ptr [r15 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6357;

    // 0x1414979aa: mov qword ptr [r15 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t381;
    *(uint8_t*)0x7fff001fef9e = t382;
    *(uint8_t*)0x7fff001fef9d = t383;
    *(uint8_t*)0x7fff001fef9c = t384;
    *(uint8_t*)0x7fff001fef9b = t385;
    *(uint8_t*)0x7fff001fef9a = t386;
    *(uint8_t*)0x7fff001fef99 = t387;
    *(uint64_t*)0x7fff001fef98 = v6388;

    // 0x1414979bc: mov qword ptr [r15 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6411;

    // 0x141497a0b: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t388;
    *(uint8_t*)0x7fff001fefde = t389;
    *(uint8_t*)0x7fff001fefdd = t390;
    *(uint8_t*)0x7fff001fefdc = t391;
    *(uint8_t*)0x7fff001fefdb = t392;
    *(uint8_t*)0x7fff001fefda = t393;
    *(uint8_t*)0x7fff001fefd9 = t394;
    *(uint64_t*)0x7fff001fefd8 = v6502;

    // 0x1404267d0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x67;
    *(uint64_t*)0x7fff001fee38 = 0x1404267d5;

    // 0x1404267dd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x67;
    *(uint64_t*)0x7fff001feff8 = 0x1404267e1;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t395;
    *(uint8_t*)0x7fff001feff6 = t396;
    *(uint8_t*)0x7fff001feff5 = t397;
    *(uint8_t*)0x7fff001feff4 = t398;
    *(uint8_t*)0x7fff001feff3 = t399;
    *(uint8_t*)0x7fff001feff2 = t400;
    *(uint8_t*)0x7fff001feff1 = t401;
    *(uint64_t*)0x7fff001feff0 = v6767;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t402;
    *(uint8_t*)0x7fff001fefee = t403;
    *(uint8_t*)0x7fff001fefed = t404;
    *(uint8_t*)0x7fff001fefec = t405;
    *(uint8_t*)0x7fff001fefeb = t406;
    *(uint8_t*)0x7fff001fefea = t407;
    *(uint8_t*)0x7fff001fefe9 = t408;
    *(uint64_t*)0x7fff001fefe8 = v6743;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t409;
    *(uint8_t*)0x7fff001fefe6 = t410;
    *(uint8_t*)0x7fff001fefe5 = t411;
    *(uint8_t*)0x7fff001fefe4 = t412;
    *(uint8_t*)0x7fff001fefe3 = t413;
    *(uint8_t*)0x7fff001fefe2 = t414;
    *(uint8_t*)0x7fff001fefe1 = t415;
    *(uint64_t*)0x7fff001fefe0 = v6765;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6741;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t416;
    *(uint8_t*)0x7fff001fefd6 = t417;
    *(uint8_t*)0x7fff001fefd5 = t418;
    *(uint8_t*)0x7fff001fefd4 = t419;
    *(uint8_t*)0x7fff001fefd3 = t420;
    *(uint8_t*)0x7fff001fefd2 = t421;
    *(uint8_t*)0x7fff001fefd1 = t422;
    *(uint64_t*)0x7fff001fefd0 = v6751;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t423;
    *(uint8_t*)0x7fff001fefce = t424;
    *(uint8_t*)0x7fff001fefcd = t425;
    *(uint8_t*)0x7fff001fefcc = t426;
    *(uint8_t*)0x7fff001fefcb = t427;
    *(uint8_t*)0x7fff001fefca = t428;
    *(uint8_t*)0x7fff001fefc9 = t429;
    *(uint64_t*)0x7fff001fefc8 = v6783;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t430;
    *(uint8_t*)0x7fff001fefc6 = t431;
    *(uint8_t*)0x7fff001fefc5 = t432;
    *(uint8_t*)0x7fff001fefc4 = t433;
    *(uint8_t*)0x7fff001fefc3 = t434;
    *(uint8_t*)0x7fff001fefc2 = t435;
    *(uint8_t*)0x7fff001fefc1 = t436;
    *(uint64_t*)0x7fff001fefc0 = v6773;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t437;
    *(uint8_t*)0x7fff001fefbe = t438;
    *(uint8_t*)0x7fff001fefbd = t439;
    *(uint8_t*)0x7fff001fefbc = t440;
    *(uint8_t*)0x7fff001fefbb = t441;
    *(uint8_t*)0x7fff001fefba = t442;
    *(uint8_t*)0x7fff001fefb9 = t443;
    *(uint64_t*)0x7fff001fefb8 = v6781;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v6787;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    *(bytes<0>*)<sym> = t304;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t444;
    *(uint8_t*)0xc7ac146427047829 = t444;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t445;
    *(uint8_t*)0xc7ac146427047829 = t445;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t446;
    *(uint8_t*)0xc7ac146427047829 = t446;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t447;
    *(uint8_t*)0xc7ac146427047829 = t447;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t448;
    *(uint8_t*)0xc7ac146427047829 = t448;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t449;
    *(uint8_t*)0xc7ac146427047829 = t449;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t450;
    *(uint8_t*)0xc7ac146427047829 = t450;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t451;
    *(uint8_t*)0xc7ac146427047829 = t451;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t452;
    *(uint8_t*)0xc7ac146427047829 = t452;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t453;
    *(uint8_t*)0xc7ac146427047829 = t453;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t454;
    *(uint8_t*)0xc7ac146427047829 = t454;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t455;
    *(uint8_t*)0xc7ac146427047829 = t455;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t456;
    *(uint8_t*)0xc7ac146427047829 = t456;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t457;
    *(uint8_t*)0xc7ac146427047829 = t457;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t458;
    *(uint8_t*)0xc7ac146427047829 = t458;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t459;
    *(uint8_t*)0xc7ac146427047829 = t459;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t460;
    *(uint8_t*)0xc7ac146427047829 = t460;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t461;
    *(uint8_t*)0xc7ac146427047829 = t461;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t462;
    *(uint8_t*)0xc7ac146427047829 = t462;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t463;
    *(uint8_t*)0xc7ac146427047829 = t463;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t464;
    *(uint8_t*)0xc7ac146427047829 = t464;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t465;
    *(uint8_t*)0xc7ac146427047829 = t465;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t466;
    *(uint8_t*)0xc7ac146427047829 = t466;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t467;
    *(uint8_t*)0xc7ac146427047829 = t467;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t468;
    *(uint8_t*)0xc7ac146427047829 = t468;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t469;
    *(uint8_t*)0xc7ac146427047829 = t469;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t470;
    *(uint8_t*)0xc7ac146427047829 = t470;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t471;
    *(uint8_t*)0xc7ac146427047829 = t471;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t472;
    *(uint8_t*)0xc7ac146427047829 = t472;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t473;
    *(uint8_t*)0xc7ac146427047829 = t473;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t474;
    *(uint8_t*)0xc7ac146427047829 = t474;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t475;
    *(uint8_t*)0xc7ac146427047829 = t475;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t476;
    *(uint8_t*)0xc7ac146427047829 = t476;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t477;
    *(uint8_t*)0xc7ac146427047829 = t477;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t478;
    *(uint8_t*)0xc7ac146427047829 = t478;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t479;
    *(uint8_t*)0xc7ac146427047829 = t479;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t480;
    *(uint8_t*)0xc7ac146427047829 = t480;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t481;
    *(uint8_t*)0xc7ac146427047829 = t481;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t482;
    *(uint8_t*)0xc7ac146427047829 = t482;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t483;
    *(uint8_t*)0xc7ac146427047829 = t483;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t484;
    *(uint8_t*)0xc7ac146427047829 = t484;

    // 0xc7ac14642704787b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t485;
    *(uint8_t*)0xc7ac146427047829 = t485;

    // 0xc7ac14642704787d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t486;
    *(uint8_t*)0xc7ac146427047829 = t486;
```
