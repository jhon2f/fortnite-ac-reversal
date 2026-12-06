# Devirtualized pseudocode — chain driver_140401e19

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140401e19` |
| seed | `0x7e2c0d073e07c4ee` |
| insns_emulated | `4000` |
| expected_insns | `2154` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x80f8cce9a3afdea6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2042 |
| raw mem_writes | 5282 |
| stmts after lifting | 3910 |
| constant-only writes before fold | 2268 |
| constant-only writes after fold  | 2268 |
| byte-stores coalesced | 175 |
| stmts killed by DCE | 1582 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.43 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1909c90cf47d8094
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x80f8cce9a3afdea8
```

## CSE common sub-expressions

```
    t1 = (v2826 * v2805)
    t2 = zext<?>(v2834)
    t3 = zext<?>(v2837)
    t4 = zext<?>(v2845)
    t5 = zext<?>(v2848)
    t6 = (v2878 >> 0x18)
    t7 = zext<?>(v2900)
    t8 = zext<?>(v2903)
    t9 = concat(0x0, (((~(v2920) & ~(v2924)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v2928)
   t11 = zext<?>(v2937)
   t12 = (v2938 << 0x18)
   t13 = (v2849 | v2948)
   t14 = (v2962 >> 0x30)
   t15 = zext<?>(v2980)
   t16 = zext<?>(v2989)
   t17 = concat(0x0, (((~(v3006) & ~(v3010)) == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, ((v3026 == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3032)
   t20 = zext<?>(v3040)
   t21 = zext<?>(v3048)
   t22 = (v3049 << 0x30)
   t23 = (v2955 & v3064)
   t24 = (v3066 | v3057)
   t25 = (v3165 - v3073)
   t26 = (v3183 ^ v3181)
   t27 = (v3185 * v3181)
   t28 = (v3196 >> 0x3c)
   t29 = (v3205 >> 0x20)
   t30 = (v3207 >> (zext<64>(extract<7:0>(v3198)) & 0x3f))
   t31 = (v3214 ^ v3192)
   t32 = (v3238 * v3181)
   t33 = (v3251 ^ v3249)
   t34 = (v3253 * v3249)
   t35 = (v3264 >> 0x3c)
   t36 = (v3273 >> 0x20)
   t37 = (v3275 >> (zext<64>(extract<7:0>(v3266)) & 0x3f))
   t38 = (v3282 ^ v3260)
   t39 = (v3289 * v3249)
   t40 = (v3296 ^ v3245)
   t41 = (v3307 ^ v3300)
   t42 = (v3318 ^ v3316)
   t43 = (v3320 * v3316)
   t44 = (v3331 >> 0x3c)
   t45 = (v3340 >> 0x20)
   t46 = (v3342 >> (zext<64>(extract<7:0>(v3333)) & 0x3f))
   t47 = (v3349 ^ v3327)
   t48 = (v3356 * v3316)
   t49 = (v3363 ^ v3245)
   t50 = (v3374 ^ v3367)
   t51 = (v3376 | v3309)
   t52 = concat(0x0, ((v3395 == 1) ? 0x1 : 0x0))
   t53 = (v3401 ^ v3399)
   t54 = (v3403 * v3399)
   t55 = (v3414 >> 0x3c)
   t56 = (v3423 >> 0x20)
   t57 = (v3425 >> (zext<64>(extract<7:0>(v3416)) & 0x3f))
   t58 = (v3432 ^ v3410)
   t59 = (v3439 * v3399)
   t60 = (v3446 ^ v3245)
   t61 = concat(0x0, ((v3465 == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v3471)
   t63 = (v3555 * v3568)
   t64 = (v3570 + v2059)
   t65 = (v3593 * v3479)
   t66 = (v3595 + v2390)
   t67 = (v3179 ^ v3868)
   t68 = (v3870 * v3868)
   t69 = (v3881 >> 0x3c)
   t70 = (v3890 >> 0x20)
   t71 = (v3892 >> (zext<64>(extract<7:0>(v3883)) & 0x3f))
   t72 = (v3899 ^ v3877)
   t73 = (v3924 * v3868)
   t74 = (v3931 ^ v3245)
   t75 = (v3942 + v3935)
   t76 = (v3944 * v3599)
   t77 = (v3978 - v3952)
   t78 = (v4392 - v4000)
   t79 = (v4413 + v4405)
   t80 = (v5139 - v5189)
   t81 = (v5191 + v5174)
   t82 = (v5255 + v5207)
   t83 = (v5654 - v5189)
   t84 = (v5682 + v5674)
   t85 = (v6097 - v5189)
   t86 = (v6137 + v6129)
   t87 = (v6507 - v6099)
   t88 = (v6624 + v6574)
   t89 = (v6856 - v6837)
   t90 = (v7054 - v6811)
   t91 = (v7112 + v7104)
   t92 = (v7122 + v5002)
   t93 = (v7165 * v7167)
   t94 = concat(extract<63:8>(v7144), 0x0)
   t95 = concat(extract<63:8>(v7144), 0x1)
   t96 = (v7278 * v7272)
   t97 = (v7285 + v7169)
   t98 = (v7272 * v7163)
   t99 = (v7301 * v7167)
  t100 = (v7307 + v7297)
  t101 = (v7303 + v7297)
  t102 = (v7379 * v7381)
  t103 = (0x918f6 + (v9041 + v9043))
  t104 = (v9208 * v2805)
  t105 = (v9214 + v2828)
  t106 = (v9541 * v3479)
  t107 = (v9041 + v9543)
  t108 = (v9559 + v9567)
  t109 = (v9575 + v9583)
  t110 = (v9567 + v9591)
  t111 = (v9611 + v9583)
  t112 = (v9633 + v9625)
  t113 = (v9655 + v9647)
  t114 = (v9669 + v9583)
  t115 = (v9753 + v9745)
  t116 = (v9755 + v9045)
  t117 = zext<?>(v10298)
  t118 = zext<?>(v10301)
  t119 = (v10302 + v10302)
  t120 = (v10285 + v10317)
  t121 = (v10319 & v10321)
  t122 = -(v10309)
  t123 = (v10330 + v10285)
  t124 = (v10338 + 0x5b6f9ff7)
  t125 = (v10346 & v10321)
  t126 = (v10363 >> 0x21)
  t127 = (v10372 >> 0x20)
  t128 = zext<?>(v10381)
  t129 = concat(0x0, (((~(v10398) & ~(v10402)) == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v10406)
  t131 = zext<?>(v10422)
  t132 = zext<?>(v10431)
  t133 = zext<?>(v10440)
  t134 = (v10441 << 0x21)
  t135 = (v10449 | v10354)
  t136 = -(v10456)
  t137 = (v10532 + v10513)
  t138 = (v11468 ^ v11466)
  t139 = (v11470 * v11466)
  t140 = (v11481 >> 0x3c)
  t141 = (v11490 >> 0x20)
  t142 = (v11492 >> (zext<64>(extract<7:0>(v11483)) & 0x3f))
  t143 = (v11499 ^ v11477)
  t144 = (v11514 * v11466)
  t145 = (v11527 ^ v11525)
  t146 = (v11529 * v11525)
  t147 = (v11540 >> 0x3c)
  t148 = (v11549 >> 0x20)
  t149 = (v11551 >> (zext<64>(extract<7:0>(v11542)) & 0x3f))
  t150 = (v11558 ^ v11536)
  t151 = (v11565 * v11525)
  t152 = (v11572 ^ v11521)
  t153 = (v11585 ^ v11583)
  t154 = (v11587 * v11583)
  t155 = (v11598 >> 0x3c)
  t156 = (v11607 >> 0x20)
  t157 = (v11609 >> (zext<64>(extract<7:0>(v11600)) & 0x3f))
  t158 = (v11623 ^ v11576)
  t159 = (v11616 ^ v11594)
  t160 = (v11643 * v11583)
  t161 = (v11650 ^ v11521)
  t162 = (v11661 ^ v11654)
  t163 = (v11717 | v11663)
  t164 = concat(extract<63:8>(v11719), ((v11724 == 1) ? 0x1 : 0x0))
  t165 = (v11730 ^ v11728)
  t166 = (v11732 * v11728)
  t167 = (v11743 >> 0x3c)
  t168 = (v11752 >> 0x20)
  t169 = (v11754 >> (zext<64>(extract<7:0>(v11745)) & 0x3f))
  t170 = (v11761 ^ v11739)
  t171 = (v11783 * v11728)
  t172 = concat(extract<63:8>(v11719), (((v11724 == 1) ? 0x1 : 0x0) & 0x1))
  t173 = (v11790 ^ v11521)
  t174 = (v11808 ^ v11801)
  t175 = concat(0x0, ((v11822 == 1) ? 0x1 : 0x0))
  t176 = (v10654 ^ v11839)
  t177 = (v11841 * v11839)
  t178 = (v11852 >> 0x3c)
  t179 = (v11861 >> 0x20)
  t180 = (v11863 >> (zext<64>(extract<7:0>(v11854)) & 0x3f))
  t181 = zext<?>(v11878)
  t182 = zext<?>(v11881)
  t183 = (v11870 ^ v11848)
  t184 = (v11902 * v11839)
  t185 = (v11909 ^ v11521)
  t186 = (v11913 - v11506)
  t187 = (v11920 - v11713)
  t188 = (v11978 + v11928)
  t189 = (v11980 * v11889)
  t190 = (v11713 + v12135)
  t191 = (v12150 + v11506)
  t192 = (v12160 - v12152)
  t193 = (v12355 - v12135)
  t194 = (v12363 - v12183)
  t195 = (v12379 + v12371)
  t196 = (v12152 + v10585)
  t197 = (v12389 + v12183)
  t198 = (v12405 + v12397)
  t199 = (v12517 | v12490)
  t200 = (v12526 * v12528)
  t201 = (v12444 + v12530)
  t202 = (v12480 - v12530)
  t203 = (v12528 - v12530)
  t204 = (v12534 + v12558)
  t205 = (v12550 - v12558)
  t206 = (v12636 & v12638)
  t207 = (v12640 + v12640)
  t208 = (v12655 + v12638)
  t209 = (v12657 - v12647)
  t210 = (v12687 - v12679)
  t211 = (v12697 + v12705)
  t212 = (v12715 * v12707)
  t213 = (v12723 & v12721)
  t214 = (v12665 & v12721)
  t215 = (v12739 >> 0x26)
  t216 = (v12748 >> 0x25)
  t217 = zext<?>(v12757)
  t218 = zext<?>(v12773)
  t219 = (v12667 & v12721)
  t220 = zext<?>(v12797)
  t221 = zext<?>(v12806)
  t222 = (v12807 << 0x26)
  t223 = (v12815 | v12782)
  t224 = concat(extract<63:8>(v12782), 0x0)
  t225 = concat(extract<63:8>(v12782), 0x40)
  t226 = (v12638 - v12822)
  t227 = (v12822 - v12679)
  t228 = (v12893 - v12717)
  t229 = (v12901 + v12909)
  t230 = (v12707 - v12717)
  t231 = (v12919 + v12717)
  t232 = (v12927 - v12945)
  t233 = (v12935 + v12945)
  t234 = (v12965 + v12957)
  t235 = (v13030 | v12510)
  t236 = (v13044 * v13037)
  t237 = (v13050 + v13046)
  t238 = (v13052 * v10626)
  t239 = (v13161 | v12510)
  t240 = (v13298 | v11663)
  t241 = (v13307 - v13309)
  t242 = (v13300 | v11625)
  t243 = concat(extract<63:8>(v13387), ((v13346 == 0) ? 0x1 : 0x0))
  t244 = concat(extract<63:8>(v13387), (((v13346 == 0) ? 0x1 : 0x0) & 0x40))
  t245 = zext<?>(v13450)
  t246 = (v13451 | v13321)
  t247 = (v13453 * v13311)
  t248 = (v13460 + v13309)
  t249 = (v13483 - v13485)
  t250 = (v12519 * v13487)
  t251 = -(v13485)
  t252 = (v13501 - v13495)
  t253 = (v13485 + v13495)
  t254 = (v13487 - v13495)
  t255 = (v13521 + v13517)
  t256 = (v13529 - v13517)
  t257 = (v13594 + v10585)
  t258 = (v13650 + v13616)
  t259 = (v13666 + v13658)
  t260 = (v13743 | v11700)
  t261 = (v13762 * v13745)
  t262 = (v13752 - v13770)
  t263 = (v13782 + v13774)
  t264 = (v13804 + v13770)
  t265 = (v13812 + v13792)
  t266 = (v13828 + v13820)
  t267 = (v13830 + v12419)
  t268 = (v14012 * v14010)
  t269 = (v14018 >> 0x20)
  t270 = (v14027 >> 0x3c)
  t271 = (v14020 >> (zext<64>(extract<7:0>(v14029)) & 0x3f))
  t272 = (v14036 ^ v14014)
  t273 = (v14045 * v14010)
  t274 = (v14052 ^ v14006)
  t275 = (v14008 << 0x30)
  t276 = (v14077 * v14056)
  t277 = -(v14079)
  t278 = (v14095 * v14056)
  t279 = (v14101 ^ v14006)
  t280 = (v14103 ^ v14097)
  t281 = (v14117 * v14056)
  t282 = (v14123 - v14119)
  t283 = extract<63:56>(v2048)
  t284 = extract<55:48>(v2048)
  t285 = extract<47:40>(v2048)
  t286 = extract<39:32>(v2048)
  t287 = extract<31:24>(v2048)
  t288 = extract<23:16>(v2048)
  t289 = extract<15:8>(v2048)
  t290 = extract<63:56>(v2050)
  t291 = extract<55:48>(v2050)
  t292 = extract<47:40>(v2050)
  t293 = extract<39:32>(v2050)
  t294 = extract<31:24>(v2050)
  t295 = extract<23:16>(v2050)
  t296 = extract<15:8>(v2050)
  t297 = extract<63:56>(v2054)
  t298 = extract<55:48>(v2054)
  t299 = extract<47:40>(v2054)
  t300 = extract<39:32>(v2054)
  t301 = extract<31:24>(v2054)
  t302 = extract<23:16>(v2054)
  t303 = extract<15:8>(v2054)
  t304 = extract<63:56>(v2058)
  t305 = extract<55:48>(v2058)
  t306 = extract<47:40>(v2058)
  t307 = extract<39:32>(v2058)
  t308 = extract<31:24>(v2058)
  t309 = extract<23:16>(v2058)
  t310 = extract<15:8>(v2058)
  t311 = extract<63:56>(v2056)
  t312 = extract<55:48>(v2056)
  t313 = extract<47:40>(v2056)
  t314 = extract<39:32>(v2056)
  t315 = extract<31:24>(v2056)
  t316 = extract<23:16>(v2056)
  t317 = extract<15:8>(v2056)
  t318 = extract<63:56>(v2051)
  t319 = extract<55:48>(v2051)
  t320 = extract<47:40>(v2051)
  t321 = extract<39:32>(v2051)
  t322 = extract<31:24>(v2051)
  t323 = extract<23:16>(v2051)
  t324 = extract<15:8>(v2051)
  t325 = extract<63:56>(v2053)
  t326 = extract<55:48>(v2053)
  t327 = extract<47:40>(v2053)
  t328 = extract<39:32>(v2053)
  t329 = extract<31:24>(v2053)
  t330 = extract<23:16>(v2053)
  t331 = extract<15:8>(v2053)
  t332 = extract<63:56>(v2055)
  t333 = extract<55:48>(v2055)
  t334 = extract<47:40>(v2055)
  t335 = extract<39:32>(v2055)
  t336 = extract<31:24>(v2055)
  t337 = extract<23:16>(v2055)
  t338 = extract<15:8>(v2055)
  t339 = extract<63:56>(v2057)
  t340 = extract<55:48>(v2057)
  t341 = extract<47:40>(v2057)
  t342 = extract<39:32>(v2057)
  t343 = extract<31:24>(v2057)
  t344 = extract<23:16>(v2057)
  t345 = extract<15:8>(v2057)
  t346 = extract<63:56>(v2403)
  t347 = extract<55:48>(v2403)
  t348 = extract<47:40>(v2403)
  t349 = extract<39:32>(v2403)
  t350 = extract<31:24>(v2403)
  t351 = extract<23:16>(v2403)
  t352 = extract<15:8>(v2403)
  t353 = extract<63:56>(v2059)
  t354 = extract<55:48>(v2059)
  t355 = extract<47:40>(v2059)
  t356 = extract<39:32>(v2059)
  t357 = extract<31:24>(v2059)
  t358 = extract<23:16>(v2059)
  t359 = extract<15:8>(v2059)
  t360 = extract<63:56>(v2049)
  t361 = extract<55:48>(v2049)
  t362 = extract<47:40>(v2049)
  t363 = extract<39:32>(v2049)
  t364 = extract<31:24>(v2049)
  t365 = extract<23:16>(v2049)
  t366 = extract<15:8>(v2049)
  t367 = extract<63:56>(v2805)
  t368 = extract<55:48>(v2805)
  t369 = extract<47:40>(v2805)
  t370 = extract<39:32>(v2805)
  t371 = extract<31:24>(v2805)
  t372 = extract<23:16>(v2805)
  t373 = extract<15:8>(v2805)
  t374 = extract<31:0>(v2828)
  t375 = (v2834 & 0xffffff)
  t376 = extract<31:0>((v2828 + v2822))
  t377 = (v2845 & 0xffffff)
  t378 = extract<63:56>(v2828)
  t379 = extract<55:48>(v2828)
  t380 = extract<47:40>(v2828)
  t381 = extract<39:32>(v2828)
  t382 = extract<31:24>(v2828)
  t383 = extract<23:16>(v2828)
  t384 = extract<15:8>(v2828)
  t385 = extract<31:0>(v2893)
  t386 = (v2900 & 0xffffff)
  t387 = (v2837 - v2848)
  t388 = (0xf101c878 + extract<31:0>(v2926))
  t389 = (extract<31:0>(v2893) + v2928)
  t390 = (0x50f1 + extract<31:0>(v2964))
  t391 = (v2937 & 0xffffff)
  t392 = (v2903 - v2989)
  t393 = (v2928 & 0xffffff)
  t394 = (extract<31:0>(v3030) & extract<31:0>(v2926))
  t395 = (v3032 | extract<31:0>(v3012))
  t396 = (v3040 + v2980)
  t397 = extract<63:56>(v3223)
  t398 = extract<55:48>(v3223)
  t399 = extract<47:40>(v3223)
  t400 = extract<39:32>(v3223)
  t401 = extract<31:24>(v3223)
  t402 = extract<23:16>(v3223)
  t403 = extract<15:8>(v3223)
  t404 = (v3450 - v3457)
  t405 = (extract<31:0>(v3469) & extract<31:0>(v3397))
  t406 = extract<63:56>(v3555)
  t407 = extract<55:48>(v3555)
  t408 = extract<47:40>(v3555)
  t409 = extract<39:32>(v3555)
  t410 = extract<31:24>(v3555)
  t411 = extract<23:16>(v3555)
  t412 = extract<15:8>(v3555)
  t413 = extract<63:56>(v3574)
  t414 = extract<55:48>(v3574)
  t415 = extract<47:40>(v3574)
  t416 = extract<39:32>(v3574)
  t417 = extract<31:24>(v3574)
  t418 = extract<23:16>(v3574)
  t419 = extract<15:8>(v3574)
  t420 = extract<63:56>(v3479)
  t421 = extract<55:48>(v3479)
  t422 = extract<47:40>(v3479)
  t423 = extract<39:32>(v3479)
  t424 = extract<31:24>(v3471)
  t425 = extract<23:16>(v3471)
  t426 = extract<15:8>(v3471)
  t427 = extract<63:56>(v3612)
  t428 = extract<55:48>(v3612)
  t429 = extract<47:40>(v3612)
  t430 = extract<39:32>(v3612)
  t431 = extract<31:24>(v3612)
  t432 = extract<23:16>(v3612)
  t433 = extract<15:8>(v3612)
  t434 = extract<63:56>(v3992)
  t435 = extract<55:48>(v3992)
  t436 = extract<47:40>(v3992)
  t437 = extract<39:32>(v3992)
  t438 = extract<31:24>(v3992)
  t439 = extract<23:16>(v3992)
  t440 = extract<15:8>(v3992)
  t441 = extract<63:56>(v5015)
  t442 = extract<55:48>(v5015)
  t443 = extract<47:40>(v5015)
  t444 = extract<39:32>(v5015)
  t445 = extract<31:24>(v5015)
  t446 = extract<23:16>(v5015)
  t447 = extract<15:8>(v5015)
  t448 = extract<63:56>(v6837)
  t449 = extract<55:48>(v6837)
  t450 = extract<47:40>(v6837)
  t451 = extract<39:32>(v6837)
  t452 = extract<31:24>(v6837)
  t453 = extract<23:16>(v6837)
  t454 = extract<15:8>(v6837)
  t455 = extract<63:56>(v7144)
  t456 = extract<55:48>(v7144)
  t457 = extract<47:40>(v7144)
  t458 = extract<39:32>(v7144)
  t459 = extract<31:24>(v7144)
  t460 = extract<23:16>(v7144)
  t461 = extract<15:8>(v7144)
  t462 = extract<63:56>(v7360)
  t463 = extract<55:48>(v7360)
  t464 = extract<47:40>(v7360)
  t465 = extract<39:32>(v7360)
  t466 = extract<31:24>(v7360)
  t467 = extract<23:16>(v7360)
  t468 = extract<15:8>(v7360)
  t469 = extract<63:56>(v7391)
  t470 = extract<55:48>(v7391)
  t471 = extract<47:40>(v7391)
  t472 = extract<39:32>(v7391)
  t473 = extract<31:24>(v7391)
  t474 = extract<23:16>(v7391)
  t475 = extract<15:8>(v7391)
  t476 = extract<63:56>(v9045)
  t477 = extract<55:48>(v9045)
  t478 = extract<47:40>(v9045)
  t479 = extract<39:32>(v9045)
  t480 = extract<31:24>(v9045)
  t481 = extract<23:16>(v9045)
  t482 = extract<15:8>(v9045)
  t483 = extract<63:56>(v9071)
  t484 = extract<55:48>(v9071)
  t485 = extract<47:40>(v9071)
  t486 = extract<39:32>(v9071)
  t487 = extract<31:24>(v9071)
  t488 = extract<23:16>(v9071)
  t489 = extract<15:8>(v9071)
  t490 = extract<63:56>(v9084)
  t491 = extract<55:48>(v9084)
  t492 = extract<47:40>(v9084)
  t493 = extract<39:32>(v9084)
  t494 = extract<31:24>(v9084)
  t495 = extract<23:16>(v9084)
  t496 = extract<15:8>(v9084)
  t497 = extract<63:56>(v9218)
  t498 = extract<55:48>(v9218)
  t499 = extract<47:40>(v9218)
  t500 = extract<39:32>(v9218)
  t501 = extract<31:24>(v9218)
  t502 = extract<23:16>(v9218)
  t503 = extract<15:8>(v9218)
  t504 = extract<63:56>(v9781)
  t505 = extract<55:48>(v9781)
  t506 = extract<47:40>(v9781)
  t507 = extract<39:32>(v9781)
  t508 = extract<31:24>(v9781)
  t509 = extract<23:16>(v9781)
  t510 = extract<15:8>(v9781)
  t511 = extract<63:56>(v10285)
  t512 = extract<55:48>(v10285)
  t513 = extract<47:40>(v10285)
  t514 = extract<39:32>(v10285)
  t515 = extract<31:24>(v10285)
  t516 = extract<23:16>(v10285)
  t517 = extract<15:8>(v10285)
  t518 = extract<31:0>(v10285)
  t519 = (v10298 & 0x5b6f9ff7)
  t520 = (extract<31:0>(v10374) & 0x4ca49012)
  t521 = (v10354 - v10323)
  t522 = (extract<31:0>(v10404) | v10381)
  t523 = (v10323 - v10317)
  t524 = (extract<31:0>(v10365) + zext<?>(v10416))
  t525 = (v10422 - v10406)
  t526 = (v10431 + 0x66524809)
  t527 = extract<63:56>(v10513)
  t528 = extract<55:48>(v10513)
  t529 = extract<47:40>(v10513)
  t530 = extract<39:32>(v10513)
  t531 = extract<31:24>(v10513)
  t532 = extract<23:16>(v10513)
  t533 = extract<15:8>(v10513)
  t534 = extract<63:56>(v10534)
  t535 = extract<55:48>(v10534)
  t536 = extract<47:40>(v10534)
  t537 = extract<39:32>(v10534)
  t538 = extract<31:24>(v10534)
  t539 = extract<23:16>(v10534)
  t540 = extract<15:8>(v10534)
  t541 = extract<63:56>(v10585)
  t542 = extract<55:48>(v10585)
  t543 = extract<47:40>(v10585)
  t544 = extract<39:32>(v10585)
  t545 = extract<31:24>(v10585)
  t546 = extract<23:16>(v10585)
  t547 = extract<15:8>(v10585)
  t548 = extract<63:56>(v10611)
  t549 = extract<55:48>(v10611)
  t550 = extract<47:40>(v10611)
  t551 = extract<39:32>(v10611)
  t552 = extract<31:24>(v10611)
  t553 = extract<23:16>(v10611)
  t554 = extract<15:8>(v10611)
  t555 = extract<63:56>(v10628)
  t556 = extract<55:48>(v10628)
  t557 = extract<47:40>(v10628)
  t558 = extract<39:32>(v10628)
  t559 = extract<31:24>(v10628)
  t560 = extract<23:16>(v10628)
  t561 = extract<15:8>(v10628)
  t562 = extract<63:56>(v10641)
  t563 = extract<55:48>(v10641)
  t564 = extract<47:40>(v10641)
  t565 = extract<39:32>(v10641)
  t566 = extract<31:24>(v10641)
  t567 = extract<23:16>(v10641)
  t568 = extract<15:8>(v10641)
  t569 = extract<63:56>(v10656)
  t570 = extract<55:48>(v10656)
  t571 = extract<47:40>(v10656)
  t572 = extract<39:32>(v10656)
  t573 = extract<31:24>(v10656)
  t574 = extract<23:16>(v10656)
  t575 = extract<15:8>(v10656)
  t576 = extract<63:56>(v10669)
  t577 = extract<55:48>(v10669)
  t578 = extract<47:40>(v10669)
  t579 = extract<39:32>(v10669)
  t580 = extract<31:24>(v10669)
  t581 = extract<23:16>(v10669)
  t582 = extract<15:8>(v10669)
  t583 = extract<63:56>(v11625)
  t584 = extract<55:48>(v11625)
  t585 = extract<47:40>(v11625)
  t586 = extract<39:32>(v11625)
  t587 = extract<31:24>(v11625)
  t588 = extract<23:16>(v11625)
  t589 = extract<15:8>(v11625)
  t590 = extract<63:56>(v11663)
  t591 = extract<55:48>(v11663)
  t592 = extract<47:40>(v11663)
  t593 = extract<39:32>(v11663)
  t594 = extract<31:24>(v11663)
  t595 = extract<23:16>(v11663)
  t596 = extract<15:8>(v11663)
  t597 = extract<63:56>(v11817)
  t598 = extract<55:48>(v11817)
  t599 = extract<47:40>(v11817)
  t600 = extract<39:32>(v11817)
  t601 = extract<31:24>(v11817)
  t602 = extract<23:16>(v11817)
  t603 = extract<15:8>(v11817)
  t604 = (((v11724 == 1) ? 0x1 : 0x0) & 0x1)
  t605 = zext<?>(v11877)
  t606 = (extract<31:0>(v11837) & v11878)
  t607 = extract<63:56>(v11882)
  t608 = extract<55:48>(v11882)
  t609 = extract<47:40>(v11882)
  t610 = extract<39:32>(v11882)
  t611 = extract<31:24>(v11881)
  t612 = extract<23:16>(v11881)
  t613 = extract<15:8>(v11881)
  t614 = extract<63:56>(v12419)
  t615 = extract<55:48>(v12419)
  t616 = extract<47:40>(v12419)
  t617 = extract<39:32>(v12419)
  t618 = extract<31:24>(v12419)
  t619 = extract<23:16>(v12419)
  t620 = extract<15:8>(v12419)
  t621 = extract<63:56>(v12582)
  t622 = extract<55:48>(v12582)
  t623 = extract<47:40>(v12582)
  t624 = extract<39:32>(v12582)
  t625 = extract<31:24>(v12582)
  t626 = extract<23:16>(v12582)
  t627 = extract<15:8>(v12582)
  t628 = (extract<31:0>(v12750) & 0x2c7ca37)
  t629 = (v12732 - v12725)
  t630 = (extract<31:0>(v12741) + zext<?>(v12767))
  t631 = (v12732 - v12782)
  t632 = (v12773 - (v12757 + zext<?>(v12791)))
  t633 = (v12797 + 0x363e51b)
  t634 = extract<63:56>(v12866)
  t635 = extract<55:48>(v12866)
  t636 = extract<47:40>(v12866)
  t637 = extract<39:32>(v12866)
  t638 = extract<31:24>(v12866)
  t639 = extract<23:16>(v12866)
  t640 = extract<15:8>(v12866)
  t641 = extract<63:56>(v13350)
  t642 = extract<55:48>(v13350)
  t643 = extract<47:40>(v13350)
  t644 = extract<39:32>(v13350)
  t645 = extract<31:24>(v13350)
  t646 = extract<23:16>(v13350)
  t647 = extract<15:8>(v13350)
  t648 = extract<63:56>(v13363)
  t649 = extract<55:48>(v13363)
  t650 = extract<47:40>(v13363)
  t651 = extract<39:32>(v13363)
  t652 = extract<31:24>(v13363)
  t653 = extract<23:16>(v13363)
  t654 = extract<15:8>(v13363)
  t655 = extract<63:56>(v12979)
  t656 = extract<55:48>(v12979)
  t657 = extract<47:40>(v12979)
  t658 = extract<39:32>(v12979)
  t659 = extract<31:24>(v12979)
  t660 = extract<23:16>(v12979)
  t661 = extract<15:8>(v12979)
  t662 = extract<63:56>(v13387)
  t663 = extract<55:48>(v13387)
  t664 = extract<47:40>(v13387)
  t665 = extract<39:32>(v13387)
  t666 = extract<31:24>(v13387)
  t667 = extract<23:16>(v13387)
  t668 = extract<15:8>(v13387)
  t669 = extract<63:56>(v13060)
  t670 = extract<55:48>(v13060)
  t671 = extract<47:40>(v13060)
  t672 = extract<39:32>(v13060)
  t673 = extract<31:24>(v13060)
  t674 = extract<23:16>(v13060)
  t675 = extract<15:8>(v13060)
  t676 = (((v13346 == 0) ? 0x1 : 0x0) & 0x40)
  t677 = zext<?>(v13449)
  t678 = extract<63:56>(v13464)
  t679 = extract<55:48>(v13464)
  t680 = extract<47:40>(v13464)
  t681 = extract<39:32>(v13464)
  t682 = extract<31:24>(v13464)
  t683 = extract<23:16>(v13464)
  t684 = extract<15:8>(v13464)
  t685 = extract<63:56>(v13557)
  t686 = extract<55:48>(v13557)
  t687 = extract<47:40>(v13557)
  t688 = extract<39:32>(v13557)
  t689 = extract<31:24>(v13557)
  t690 = extract<23:16>(v13557)
  t691 = extract<15:8>(v13557)
  t692 = extract<63:56>(v13682)
  t693 = extract<55:48>(v13682)
  t694 = extract<47:40>(v13682)
  t695 = extract<39:32>(v13682)
  t696 = extract<31:24>(v13682)
  t697 = extract<23:16>(v13682)
  t698 = extract<15:8>(v13682)
  t699 = extract<63:56>(v13884)
  t700 = extract<55:48>(v13884)
  t701 = extract<47:40>(v13884)
  t702 = extract<39:32>(v13884)
  t703 = extract<31:24>(v13884)
  t704 = extract<23:16>(v13884)
  t705 = extract<15:8>(v13884)
  t706 = extract<63:56>(v13892)
  t707 = extract<55:48>(v13892)
  t708 = extract<47:40>(v13892)
  t709 = extract<39:32>(v13892)
  t710 = extract<31:24>(v13892)
  t711 = extract<23:16>(v13892)
  t712 = extract<15:8>(v13892)
  t713 = extract<63:56>(v13924)
  t714 = extract<55:48>(v13924)
  t715 = extract<47:40>(v13924)
  t716 = extract<39:32>(v13924)
  t717 = extract<31:24>(v13924)
  t718 = extract<23:16>(v13924)
  t719 = extract<15:8>(v13924)
  t720 = extract<63:56>(v13922)
  t721 = extract<55:48>(v13922)
  t722 = extract<47:40>(v13922)
  t723 = extract<39:32>(v13922)
  t724 = extract<31:24>(v13922)
  t725 = extract<23:16>(v13922)
  t726 = extract<15:8>(v13922)
  t727 = extract<7:0>(v14070)
  t728 = (0x2 * extract<7:0>(v14070))
  t729 = (0x3 * extract<7:0>(v14070))
  t730 = (0x4 * extract<7:0>(v14070))
  t731 = (0x5 * extract<7:0>(v14070))
  t732 = (0x6 * extract<7:0>(v14070))
  t733 = (0x7 * extract<7:0>(v14070))
  t734 = (0x8 * extract<7:0>(v14070))
  t735 = (0x9 * extract<7:0>(v14070))
  t736 = (0xa * extract<7:0>(v14070))
  t737 = (0xb * extract<7:0>(v14070))
  t738 = (0xc * extract<7:0>(v14070))
  t739 = (0xd * extract<7:0>(v14070))
  t740 = (0xe * extract<7:0>(v14070))
  t741 = (0xf * extract<7:0>(v14070))
  t742 = (0x10 * extract<7:0>(v14070))
  t743 = (0x11 * extract<7:0>(v14070))
  t744 = (0x12 * extract<7:0>(v14070))
  t745 = (0x13 * extract<7:0>(v14070))
  t746 = (0x14 * extract<7:0>(v14070))
  t747 = (0x15 * extract<7:0>(v14070))
  t748 = (0x16 * extract<7:0>(v14070))
  t749 = (0x17 * extract<7:0>(v14070))
  t750 = (0x18 * extract<7:0>(v14070))
  t751 = (0x19 * extract<7:0>(v14070))
  t752 = (0x1a * extract<7:0>(v14070))
  t753 = (0x1b * extract<7:0>(v14070))
  t754 = (0x1c * extract<7:0>(v14070))
  t755 = (0x1d * extract<7:0>(v14070))
  t756 = (0x1e * extract<7:0>(v14070))
  t757 = (0x1f * extract<7:0>(v14070))
  t758 = (0x20 * extract<7:0>(v14070))
  t759 = (0x21 * extract<7:0>(v14070))
  t760 = (0x22 * extract<7:0>(v14070))
  t761 = (0x23 * extract<7:0>(v14070))
  t762 = (0x24 * extract<7:0>(v14070))
  t763 = (0x25 * extract<7:0>(v14070))
  t764 = (0x26 * extract<7:0>(v14070))
  t765 = (0x27 * extract<7:0>(v14070))
  t766 = (0x28 * extract<7:0>(v14070))
  t767 = (0x29 * extract<7:0>(v14070))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14114e3fa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14157005d: mov rbp, rsp
    rbp = v2770;

    // 0x141570070: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14157009b: imul rcx, rax
    rcx = t1;

    // 0x1415700a4: mov esi, ecx
    rsi = t2;

    // 0x1415700a6: and esi, ebx
    rsi = t3;

    // 0x1415700a8: lea edi, [rcx + rdx]
    rdi = t4;

    // 0x1415700ab: and edi, ebx
    rdi = t5;

    // 0x1415700ad: mov rax, rdx
    rax = v2822;

    // 0x1415700b0: mov r10, rdx
    r10 = v2822;

    // 0x1415700be: mov r8, rcx
    r8 = v2828;

    // 0x1415700c1: mov r9, rcx
    r9 = v2828;

    // 0x1415700cb: shr r8, 0x18
    r8 = t6;

    // 0x1415700cf: mov edx, r8d
    rdx = t7;

    // 0x1415700d2: and edx, ebx
    rdx = t8;

    // 0x1415700d8: seta cl
    rcx = t9;

    // 0x1415700db: add eax, ecx
    rax = t10;

    // 0x1415700dd: add r8d, eax
    r8 = t11;

    // 0x1415700e0: mov esi, r8d
    rsi = t11;

    // 0x1415700e3: shl r8, 0x18
    r8 = t12;

    // 0x1415700e7: or rdi, r8
    rdi = t13;

    // 0x1415700ea: mov r8, r9
    r8 = v2880;

    // 0x1415700ed: shr r8, 0x30
    r8 = t14;

    // 0x1415700f1: mov r9, r10
    r9 = v2858;

    // 0x1415700f8: add r9d, r8d
    r9 = t15;

    // 0x1415700fb: and esi, ebx
    rsi = t16;

    // 0x141570101: seta bl
    rbx = t17;

    // 0x14157010b: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x141570113: sete dl
    rdx = t18;

    // 0x141570116: and edx, ecx
    rdx = t19;

    // 0x141570118: or edx, ebx
    rdx = t20;

    // 0x14157011a: add edx, r9d
    rdx = t21;

    // 0x14157011d: shl rdx, 0x30
    rdx = t22;

    // 0x14157012b: and rdi, rax
    rdi = t23;

    // 0x14157012e: or rdi, rdx
    rdi = t24;

    // 0x141570165: mov rbx, rsi
    rbx = v3028;

    // 0x141570170: mov r15, rcx
    r15 = v3097;

    // 0x14157017e: mov rdx, rcx
    rdx = v3163;

    // 0x141570181: mov r8, rcx
    r8 = v3163;

    // 0x141570184: sub rdx, rdi
    rdx = t25;

    // 0x141570187: mov r10, rdx
    r10 = v3169;

    // 0x14157018a: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x141570199: mov rsi, r9
    rsi = v3179;

    // 0x14157019c: xor rsi, rdx
    rsi = t26;

    // 0x14157019f: imul rsi, rdx
    rsi = t27;

    // 0x1415701a3: mov rcx, rsi
    rcx = v3192;

    // 0x1415701a6: shr rcx, 0x3c
    rcx = t28;

    // 0x1415701aa: mov r11, rsi
    r11 = v3192;

    // 0x1415701ad: shr r11, 0x20
    r11 = t29;

    // 0x1415701b1: shr r11, cl
    r11 = t30;

    // 0x1415701b7: imul r10, rax
    r10 = v3177;

    // 0x1415701bf: xor r11, rsi
    r11 = t31;

    // 0x1415701c2: imul r11, rdx
    r11 = t32;

    // 0x1415701d0: mov rdx, r9
    rdx = v3179;

    // 0x1415701d3: xor rdx, rax
    rdx = t33;

    // 0x1415701d6: imul rdx, rax
    rdx = t34;

    // 0x1415701da: mov rcx, rdx
    rcx = v3260;

    // 0x1415701dd: shr rcx, 0x3c
    rcx = t35;

    // 0x1415701e1: mov rsi, rdx
    rsi = v3260;

    // 0x1415701e4: shr rsi, 0x20
    rsi = t36;

    // 0x1415701e8: shr rsi, cl
    rsi = t37;

    // 0x1415701eb: xor rsi, rdx
    rsi = t38;

    // 0x1415701ee: imul rsi, rax
    rsi = t39;

    // 0x1415701f2: xor rsi, r11
    rsi = t40;

    // 0x1415701ff: xor rdx, rsi
    rdx = t41;

    // 0x14157020c: mov rsi, r9
    rsi = v3179;

    // 0x14157020f: xor rsi, rax
    rsi = t42;

    // 0x141570212: imul rsi, rax
    rsi = t43;

    // 0x141570216: mov rcx, rsi
    rcx = v3327;

    // 0x141570219: shr rcx, 0x3c
    rcx = t44;

    // 0x14157021d: mov r10, rsi
    r10 = v3327;

    // 0x141570220: shr r10, 0x20
    r10 = t45;

    // 0x141570224: shr r10, cl
    r10 = t46;

    // 0x141570227: xor r10, rsi
    r10 = t47;

    // 0x14157022a: imul r10, rax
    r10 = t48;

    // 0x14157022e: xor r10, r11
    r10 = t49;

    // 0x14157023b: xor rcx, r10
    rcx = t50;

    // 0x141570240: or rcx, rdx
    rcx = t51;

    // 0x141570243: sete al
    rax = t52;

    // 0x141570250: mov rsi, r9
    rsi = v3179;

    // 0x141570253: xor rsi, rdx
    rsi = t53;

    // 0x141570256: imul rsi, rdx
    rsi = t54;

    // 0x14157025a: mov rcx, rsi
    rcx = v3410;

    // 0x14157025d: shr rcx, 0x3c
    rcx = t55;

    // 0x141570261: mov r10, rsi
    r10 = v3410;

    // 0x141570264: shr r10, 0x20
    r10 = t56;

    // 0x141570268: shr r10, cl
    r10 = t57;

    // 0x14157026b: xor r10, rsi
    r10 = t58;

    // 0x14157026e: imul r10, rdx
    r10 = t59;

    // 0x141570272: xor r10, r11
    r10 = t60;

    // 0x141570287: sete cl
    rcx = t61;

    // 0x14157028a: and ecx, eax
    rcx = t62;

    // 0x14157028c: mov rdx, rcx
    rdx = v3472;

    // 0x14157029c: mov r13, rbx
    r13 = v3135;

    // 0x1415702a3: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1415702c5: mov r14, rax
    r14 = v3534;

    // 0x1415702cc: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1415702df: imul rcx, rsi
    rcx = t63;

    // 0x1415702e3: add rcx, qword ptr [r12 + 0x158]
    rcx = t64;

    // 0x1415702f9: imul rax, rdx
    rax = t65;

    // 0x1415702fd: mov rbx, rdx
    rbx = v3479;

    // 0x141570307: add rax, qword ptr [r12 + 0xc0]
    rax = t66;

    // 0x141570316: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x14157031e: mov rcx, r10
    rcx = v3631;

    // 0x14157032f: mov rax, rcx
    rax = v3635;

    // 0x141570335: mov rsi, rax
    rsi = v3646;

    // 0x141570348: mov r8, r10
    r8 = v3631;

    // 0x14157036a: add rax, rsi
    rax = v3651;

    // 0x14157037c: add rcx, rcx
    rcx = v3717;

    // 0x141570389: add rsi, rax
    rsi = v3732;

    // 0x14157038c: mov r10, rsi
    r10 = v3734;

    // 0x14157038f: sub rsi, rcx
    rsi = v3734;

    // 0x141570398: mov r14, rax
    r14 = v3699;

    // 0x1415703ac: mov rdx, rax
    rdx = v3699;

    // 0x1415703e3: xor r9, rax
    r9 = t67;

    // 0x1415703e6: imul r9, rax
    r9 = t68;

    // 0x1415703ea: mov rcx, r9
    rcx = v3877;

    // 0x1415703ed: shr rcx, 0x3c
    rcx = t69;

    // 0x1415703f1: mov rdx, r9
    rdx = v3877;

    // 0x1415703f4: shr rdx, 0x20
    rdx = t70;

    // 0x1415703f8: shr rdx, cl
    rdx = t71;

    // 0x141570405: xor rdx, r9
    rdx = t72;

    // 0x141570408: imul rdx, rax
    rdx = t73;

    // 0x14157040c: xor rdx, r11
    rdx = t74;

    // 0x141570419: add rax, rdx
    rax = t75;

    // 0x14157041c: imul rax, rbx
    rax = t76;

    // 0x14157043b: sub rdx, rax
    rdx = t77;

    // 0x141570442: add rdx, rax
    rdx = v3952;

    // 0x141570445: mov r15, rdx
    r15 = v3992;

    // 0x141570482: mov rdx, rcx
    rdx = v4015;

    // 0x141570489: mov r8, r9
    r8 = v4023;

    // 0x14157048c: mov r12, r9
    r12 = v4023;

    // 0x141570496: mov r10, r8
    r10 = v4069;

    // 0x1415704cf: mov r8, r12
    r8 = v4067;

    // 0x141570522: mov rsi, rax
    rsi = v4276;

    // 0x14157052c: mov rcx, rsi
    rcx = v4294;

    // 0x141570533: mov r8, rsi
    r8 = v4294;

    // 0x14157054e: mov rsi, rax
    rsi = v4276;

    // 0x141570558: mov rcx, rsi
    rcx = v4345;

    // 0x14157055f: mov r9, rsi
    r9 = v4345;

    // 0x141570573: mov rcx, r8
    rcx = v4385;

    // 0x14157057d: sub rcx, r15
    rcx = t78;

    // 0x14157058a: add rdx, rcx
    rdx = t79;

    // 0x14157058d: mov r15, rdx
    r15 = v4415;

    // 0x14157059a: mov rsi, rax
    rsi = v4276;

    // 0x1415705a4: mov rcx, rsi
    rcx = v4436;

    // 0x1415705ab: mov r10, rsi
    r10 = v4436;

    // 0x1415705df: mov r10, rax
    r10 = v4276;

    // 0x1415705e9: mov rcx, r10
    rcx = v4517;

    // 0x1415705f0: mov r11, r10
    r11 = v4517;

    // 0x14157062f: mov rcx, rax
    rcx = v4603;

    // 0x141570636: mov r11, rax
    r11 = v4603;

    // 0x14157066f: mov r11, rcx
    r11 = v4673;

    // 0x141570672: mov rbx, rcx
    rbx = v4673;

    // 0x141570675: xor r11, rax
    r11 = v4675;

    // 0x14157067c: mov rcx, r11
    rcx = v4688;

    // 0x141570683: mov r10, r11
    r10 = v4688;

    // 0x14157069e: mov r11, rbx
    r11 = v4679;

    // 0x1415706a1: xor r11, rax
    r11 = v4728;

    // 0x1415706a8: mov rcx, r11
    rcx = v4739;

    // 0x1415706af: mov r14, r11
    r14 = v4739;

    // 0x1415706f7: mov r14, rbx
    r14 = v4679;

    // 0x1415706fa: xor r14, rax
    r14 = v4840;

    // 0x141570701: mov rcx, r14
    rcx = v4851;

    // 0x141570708: mov r13, r14
    r13 = v4851;

    // 0x14157073e: mov r12, rbx
    r12 = v4679;

    // 0x141570748: xor r12, rax
    r12 = v4921;

    // 0x14157074f: mov rcx, r12
    rcx = v4943;

    // 0x141570756: mov r13, r12
    r13 = v4943;

    // 0x14157075d: shr r13, cl
    r13 = v4958;

    // 0x141570777: mov rax, qword ptr [rbp - 0x50]
    rax = v2673;

    // 0x14157077b: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x141570785: mov rax, qword ptr [rax + 0x30]
    rax = v2050;

    // 0x14157078d: mov rax, qword ptr [rbp - 0x18]
    rax = v3223;

    // 0x1415707ae: mov r11, rcx
    r11 = v5068;

    // 0x1415707bf: mov rsi, rbx
    rsi = v4679;

    // 0x1415707c2: xor rsi, rdx
    rsi = v5088;

    // 0x1415707c9: mov rcx, rsi
    rcx = v5099;

    // 0x1415707d0: mov rdi, rsi
    rdi = v5099;

    // 0x1415707eb: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3135;

    // 0x141570802: mov r12, qword ptr [rbp - 0x20]
    r12 = v3992;

    // 0x141570806: sub rdi, r12
    rdi = t80;

    // 0x141570809: add rdi, r8
    rdi = t81;

    // 0x14157080c: sub rdi, r15
    rdi = v5199;

    // 0x141570819: mov r9, rax
    r9 = v5030;

    // 0x14157081c: xor r9, r8
    r9 = v5215;

    // 0x141570823: mov rcx, r9
    rcx = v5226;

    // 0x14157082a: mov rsi, r9
    rsi = v5226;

    // 0x14157083e: add rcx, rdi
    rcx = t82;

    // 0x141570841: mov rdx, rcx
    rdx = v5257;

    // 0x141570855: mov r8, rax
    r8 = v5030;

    // 0x141570858: xor r8, rdi
    r8 = v5278;

    // 0x14157085f: mov rcx, r8
    rcx = v5289;

    // 0x141570866: mov r9, r8
    r9 = v5289;

    // 0x141570891: mov r9, rax
    r9 = v5030;

    // 0x141570894: xor r9, r8
    r9 = v5345;

    // 0x14157089b: mov rcx, r9
    rcx = v5356;

    // 0x1415708a2: mov r10, r9
    r10 = v5356;

    // 0x1415708c7: mov r11, rdx
    r11 = v5412;

    // 0x1415708d1: or rcx, rdi
    rcx = v5338;

    // 0x1415708e6: mov r9, rax
    r9 = v5030;

    // 0x1415708e9: xor r9, r8
    r9 = v5449;

    // 0x1415708f0: mov rcx, r9
    rcx = v5460;

    // 0x1415708f7: mov r10, r9
    r10 = v5460;

    // 0x141570949: or rdi, rax
    rdi = v5573;

    // 0x141570956: xor rax, r8
    rax = v5587;

    // 0x14157095d: mov rcx, rax
    rcx = v5596;

    // 0x141570964: mov rdx, rax
    rdx = v5596;

    // 0x14157096b: shr rdx, cl
    rdx = v5611;

    // 0x14157097f: mov rcx, rdx
    rcx = v5636;

    // 0x141570982: sub rcx, r12
    rcx = t83;

    // 0x141570985: mov rdx, r15
    rdx = v4806;

    // 0x141570988: sub rcx, r15
    rcx = v5656;

    // 0x14157098b: sub rcx, r11
    rcx = v5666;

    // 0x141570998: add rax, rcx
    rax = t84;

    // 0x14157099b: mov r15, rax
    r15 = v5684;

    // 0x1415709a8: mov r9, rdi
    r9 = v5580;

    // 0x1415709b2: mov rcx, r9
    rcx = v5705;

    // 0x1415709b9: mov rsi, r9
    rsi = v5705;

    // 0x1415709c0: shr rsi, cl
    rsi = v5720;

    // 0x1415709cd: mov r11, rdi
    r11 = v5580;

    // 0x1415709d7: mov rcx, r11
    rcx = v5745;

    // 0x1415709de: mov r14, r11
    r14 = v5745;

    // 0x1415709e5: shr r14, cl
    r14 = v5760;

    // 0x141570a17: mov r9, rdi
    r9 = v5580;

    // 0x141570a21: mov rcx, r9
    rcx = v5834;

    // 0x141570a28: mov r10, r9
    r10 = v5834;

    // 0x141570a54: mov rcx, rax
    rcx = v5805;

    // 0x141570a68: mov r10, rdi
    r10 = v5580;

    // 0x141570a72: mov rcx, r10
    rcx = v5927;

    // 0x141570a79: mov r11, r10
    r11 = v5927;

    // 0x141570aba: mov rcx, rdi
    rcx = v6019;

    // 0x141570ac1: mov r10, rdi
    r10 = v6019;

    // 0x141570ae9: mov rcx, r10
    rcx = v6079;

    // 0x141570aec: mov rbx, r12
    rbx = v5189;

    // 0x141570aef: sub rcx, r12
    rcx = t85;

    // 0x141570af2: sub rcx, rdx
    rcx = v6101;

    // 0x141570af5: mov r12, rdx
    r12 = v5664;

    // 0x141570af8: mov r13, qword ptr [rbp - 0xe8]
    r13 = v5412;

    // 0x141570aff: sub rcx, r13
    rcx = v6109;

    // 0x141570b02: sub rcx, r15
    rcx = v6121;

    // 0x141570b0f: add rsi, rcx
    rsi = t86;

    // 0x141570b1c: mov r14, qword ptr [rbp - 0x48]
    r14 = v4067;

    // 0x141570b20: mov r9, r14
    r9 = v6149;

    // 0x141570b23: xor r9, r8
    r9 = v6147;

    // 0x141570b2a: mov rcx, r9
    rcx = v6160;

    // 0x141570b31: mov rdi, r9
    rdi = v6160;

    // 0x141570b48: mov r11, r14
    r11 = v6149;

    // 0x141570b4b: xor r11, r10
    r11 = v6196;

    // 0x141570b52: mov rcx, r11
    rcx = v6207;

    // 0x141570b59: mov r9, r11
    r9 = v6207;

    // 0x141570b7b: mov r10, r14
    r10 = v6149;

    // 0x141570b7e: xor r10, r8
    r10 = v6258;

    // 0x141570b85: mov rcx, r10
    rcx = v6269;

    // 0x141570b8c: mov r11, r10
    r11 = v6269;

    // 0x141570bda: mov r10, r14
    r10 = v6149;

    // 0x141570bdd: xor r10, r9
    r10 = v6365;

    // 0x141570be4: mov rcx, r10
    rcx = v6376;

    // 0x141570beb: mov r11, r10
    r11 = v6376;

    // 0x141570c2b: mov r10, r14
    r10 = v6149;

    // 0x141570c2e: xor r10, r9
    r10 = v6456;

    // 0x141570c35: mov rcx, r10
    rcx = v6467;

    // 0x141570c3c: mov r8, r10
    r8 = v6467;

    // 0x141570c50: sub r8, rbx
    r8 = t87;

    // 0x141570c53: sub r8, r12
    r8 = v6514;

    // 0x141570c56: mov rdx, r12
    rdx = v6117;

    // 0x141570c60: mov rbx, r13
    rbx = v6119;

    // 0x141570c63: sub r8, r13
    r8 = v6522;

    // 0x141570c66: mov r12, r15
    r12 = v5901;

    // 0x141570c70: sub r8, r15
    r8 = v6545;

    // 0x141570c73: sub r8, rsi
    r8 = v6566;

    // 0x141570c80: mov r13, qword ptr [rbp - 0x30]
    r13 = v2792;

    // 0x141570c84: mov r11, r13
    r11 = v6584;

    // 0x141570c8e: mov rcx, r11
    rcx = v6595;

    // 0x141570c95: mov r9, r11
    r9 = v6595;

    // 0x141570ca9: add rdi, r8
    rdi = t88;

    // 0x141570cbd: mov r11, r13
    r11 = v6584;

    // 0x141570cc7: mov rcx, r11
    rcx = v6656;

    // 0x141570cce: mov r8, r11
    r8 = v6656;

    // 0x141570cec: mov r11, r13
    r11 = v6584;

    // 0x141570cf6: mov rcx, r11
    rcx = v6714;

    // 0x141570cfd: mov r14, r11
    r14 = v6714;

    // 0x141570d2f: mov r15, rax
    r15 = v6449;

    // 0x141570d39: mov rax, qword ptr [rbp - 0x80]
    rax = v3135;

    // 0x141570d40: mov rax, qword ptr [rbp - 0x40]
    rax = v3097;

    // 0x141570d4b: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3992;

    // 0x141570d4f: add r14, rdx
    r14 = v6811;

    // 0x141570d52: add r14, r12
    r14 = v6813;

    // 0x141570d55: add r14, rsi
    r14 = v6821;

    // 0x141570d58: add r14, rdi
    r14 = v6829;

    // 0x141570d6c: sub r9, r14
    r9 = t89;

    // 0x141570d8c: mov r14, r13
    r14 = v6584;

    // 0x141570d96: mov rcx, r14
    rcx = v6903;

    // 0x141570d9d: mov r12, r14
    r12 = v6903;

    // 0x141570dd2: mov r14, r13
    r14 = v6584;

    // 0x141570ddc: mov rcx, r14
    rcx = v6987;

    // 0x141570de3: mov r12, r14
    r12 = v6987;

    // 0x141570e05: mov rcx, r12
    rcx = v7036;

    // 0x141570e08: sub rcx, rdx
    rcx = t90;

    // 0x141570e0b: sub rcx, qword ptr [rbp - 0xd8]
    rcx = v7056;

    // 0x141570e12: sub rcx, rbx
    rcx = v7064;

    // 0x141570e15: sub rcx, qword ptr [rbp - 0xe0]
    rcx = v7072;

    // 0x141570e1c: sub rcx, rsi
    rcx = v7080;

    // 0x141570e1f: sub rcx, rdi
    rcx = v7088;

    // 0x141570e22: sub rcx, r9
    rcx = v7096;

    // 0x141570e2f: add rax, rcx
    rax = t91;

    // 0x141570e32: mov rbx, qword ptr [rbp - 0x88]
    rbx = v6837;

    // 0x141570e39: add rbx, qword ptr [rbp - 0xc0]
    rbx = t92;

    // 0x141570e40: add rbx, r9
    rbx = v7124;

    // 0x141570e47: add rbx, rax
    rbx = v7132;

    // 0x141570e5f: mov r8, qword ptr [rbp - 0x70]
    r8 = v3555;

    // 0x141570e63: imul rcx, r8
    rcx = t93;

    // 0x141570e67: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6050;

    // 0x141570e6e: or rsi, r15
    rsi = v6783;

    // 0x141570e71: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5518;

    // 0x141570e75: or rdx, qword ptr [rbp - 0x60]
    rdx = v5429;

    // 0x141570e79: setne bl
    rbx = t94;

    // 0x141570e7f: or bl, dl
    rbx = t95;

    // 0x141570e9b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5068;

    // 0x141570ea9: or rdx, rsi
    rdx = v7258;

    // 0x141570eac: imul rdx, r8
    rdx = v7167;

    // 0x141570ebd: imul rsi, rdx
    rsi = t96;

    // 0x141570ec1: add rsi, rcx
    rsi = t97;

    // 0x141570ec4: imul rdx, rax
    rdx = t98;

    // 0x141570ed2: imul rcx, r8
    rcx = t99;

    // 0x141570ed6: mov rax, qword ptr [rbp - 0x78]
    rax = v3574;

    // 0x141570eda: add rax, rdx
    rax = t100;

    // 0x141570edd: add rcx, rdx
    rcx = t101;

    // 0x141570ee5: add rsi, rax
    rsi = v7289;

    // 0x141570ee8: sub rcx, rax
    rcx = v7317;

    // 0x141570ef3: add rcx, rsi
    rcx = v7329;

    // 0x141570f04: mov rax, qword ptr [rbp - 0x68]
    rax = v5015;

    // 0x141570f08: imul rcx, rax
    rcx = t102;

    // 0x141570f10: add rcx, rax
    rcx = v7381;

    // 0x141570f21: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3960;

    // 0x141570f2c: mov rax, r13
    rax = v6584;

    // 0x141570f2f: add rdx, r13
    rdx = v6584;

    // 0x141570f44: mov r11, r13
    r11 = v7441;

    // 0x141570f4f: mov r14, qword ptr [rbp - 0x28]
    r14 = v4069;

    // 0x141570f58: mov r12, qword ptr [rbp - 0x48]
    r12 = v4067;

    // 0x141570f7b: mov r15, r14
    r15 = v7457;

    // 0x141570f9c: or r9, r10
    r9 = v7541;

    // 0x141570ffe: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4679;

    // 0x141571005: mov rsi, rdi
    rsi = v7716;

    // 0x141571008: xor rsi, r8
    rsi = v7714;

    // 0x14157100f: mov rcx, rsi
    rcx = v7727;

    // 0x141571016: mov rax, rsi
    rax = v7727;

    // 0x141571020: or r9, rdx
    r9 = v7698;

    // 0x14157102d: mov rdx, rdi
    rdx = v7716;

    // 0x141571030: xor rdx, rcx
    rdx = v7763;

    // 0x141571037: mov rdi, rcx
    rdi = v7763;

    // 0x14157103a: mov rcx, rdx
    rcx = v7774;

    // 0x141571041: mov r10, rdx
    r10 = v7774;

    // 0x141571079: mov rdx, r12
    rdx = v7468;

    // 0x141571099: add r9, r11
    r9 = v7447;

    // 0x1415710a8: sub r11, r9
    r11 = v7447;

    // 0x1415710bf: mov rdx, rcx
    rdx = v7845;

    // 0x1415710c6: mov rsi, r15
    rsi = v7517;

    // 0x1415710f8: or r12, rax
    r12 = v8064;

    // 0x141571102: mov r15, qword ptr [rbp - 0x140]
    r15 = v4179;

    // 0x141571131: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3906;

    // 0x14157113f: mov rbx, qword ptr [rbp - 0x160]
    rbx = v3684;

    // 0x14157114a: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7972;

    // 0x141571153: mov rdi, rsi
    rdi = v8195;

    // 0x141571182: or r12, rcx
    r12 = v8276;

    // 0x141571193: add r12, qword ptr [rbp - 0x48]
    r12 = v7922;

    // 0x1415711a1: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3135;

    // 0x1415711b5: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2822;

    // 0x1415711d2: add r9, r12
    r9 = v8340;

    // 0x1415711d5: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2792;

    // 0x1415711d9: sub rdx, r9
    rdx = v8336;

    // 0x1415711df: mov r11, qword ptr [rbp - 0x110]
    r11 = v5560;

    // 0x1415711e6: mov rax, r11
    rax = v8370;

    // 0x1415711fa: mov rcx, rax
    rcx = v8383;

    // 0x141571201: mov rsi, rax
    rsi = v8383;

    // 0x141571212: mov rax, r11
    rax = v8370;

    // 0x141571226: mov rcx, rax
    rcx = v8434;

    // 0x141571229: mov r11, rax
    r11 = v8434;

    // 0x141571262: mov r8, qword ptr [rbp - 0x68]
    r8 = v7447;

    // 0x141571266: sub r8, r9
    r8 = v8511;

    // 0x141571276: mov rsi, rbx
    rsi = v8352;

    // 0x14157127d: add rdx, r13
    rdx = v8362;

    // 0x141571280: sub r13, r9
    r13 = v7441;

    // 0x141571283: add r12, qword ptr [rbp - 0x20]
    r12 = v7420;

    // 0x141571287: mov r15, qword ptr [rbp - 0xb0]
    r15 = v5542;

    // 0x141571292: mov rcx, r8
    rcx = v8521;

    // 0x141571295: sub rcx, rdx
    rcx = v8567;

    // 0x141571298: sub r13, rdx
    r13 = v8545;

    // 0x14157129b: add r12, rdx
    r12 = v8553;

    // 0x14157129e: mov r14, qword ptr [rbp - 0x90]
    r14 = v6050;

    // 0x1415712a9: sub r13, rcx
    r13 = v8577;

    // 0x1415712ac: add r12, rcx
    r12 = v8585;

    // 0x1415712af: mov rcx, rsi
    rcx = v8533;

    // 0x1415712b2: add rcx, r13
    rcx = v8615;

    // 0x1415712bd: sub r13, rcx
    r13 = v8599;

    // 0x1415712c0: add r12, rcx
    r12 = v8607;

    // 0x1415712c3: mov r8, qword ptr [rbp - 0x40]
    r8 = v7018;

    // 0x1415712c7: mov rcx, r8
    rcx = v8645;

    // 0x1415712ca: or rcx, qword ptr [rbp - 0x10]
    rcx = v6866;

    // 0x1415712d6: add r12, r13
    r12 = v8637;

    // 0x1415712e3: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3503;

    // 0x1415712f2: mov r13, r8
    r13 = v8645;

    // 0x1415712f5: add rsi, rcx
    rsi = v8681;

    // 0x141571305: mov rbx, qword ptr [rbp - 0x168]
    rbx = v3631;

    // 0x14157130c: sub rcx, rbx
    rcx = v8703;

    // 0x14157131c: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4788;

    // 0x141571339: sub r10, rdx
    r10 = v8738;

    // 0x14157134e: add rdx, r10
    rdx = v8762;

    // 0x141571351: add r10, rdi
    r10 = v8732;

    // 0x141571358: sub r8, r10
    r8 = v8722;

    // 0x141571363: sub rax, rdi
    rax = v8782;

    // 0x141571366: sub rax, r8
    rax = v8800;

    // 0x14157136c: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3906;

    // 0x141571373: sub r11, rdi
    r11 = v8824;

    // 0x141571392: sub rdi, r10
    rdi = v8836;

    // 0x141571395: sub r9, r10
    r9 = v8842;

    // 0x141571398: add rdx, r8
    rdx = v8794;

    // 0x14157139b: sub rdi, r8
    rdi = v8846;

    // 0x14157139e: mov r10, rdi
    r10 = v8870;

    // 0x1415713a1: mov rdi, r11
    rdi = v8826;

    // 0x1415713a4: sub rdi, r8
    rdi = v8880;

    // 0x1415713a7: sub r9, r8
    r9 = v8854;

    // 0x1415713ae: add rdx, rax
    rdx = v8898;

    // 0x1415713b1: mov r8, r10
    r8 = v8878;

    // 0x1415713b4: sub r8, rax
    r8 = v8910;

    // 0x1415713b7: sub rdi, rax
    rdi = v8882;

    // 0x1415713ba: sub r9, rax
    r9 = v8890;

    // 0x1415713c5: add rdx, r8
    rdx = v8936;

    // 0x1415713c8: sub rdi, r8
    rdi = v8920;

    // 0x1415713cb: sub r9, r8
    r9 = v8928;

    // 0x1415713d3: add rdx, rdi
    rdx = v8964;

    // 0x1415713d6: sub r9, rdi
    r9 = v8956;

    // 0x1415713dd: add r9, rdx
    r9 = v8968;

    // 0x1415713e0: mov rax, qword ptr [rbp - 0xf8]
    rax = v6425;

    // 0x1415713fc: mov rax, qword ptr [rbp - 0x118]
    rax = v5990;

    // 0x14157141b: mov rax, qword ptr [rbp - 0x88]
    rax = v7144;

    // 0x141571422: lea rax, [rcx + rax + 0x918f6]
    rax = t103;

    // 0x14157142e: mov r8, qword ptr [rbp - 0x50]
    r8 = v2673;

    // 0x141571435: mov rax, qword ptr [rbp - 0x78]
    rax = v7360;

    // 0x14157143d: mov rax, qword ptr [rbp - 0x70]
    rax = v7391;

    // 0x14157147b: or rdi, qword ptr [rbp - 0x28]
    rdi = v9194;

    // 0x141571489: imul rdx, qword ptr [rbp - 0x190]
    rdx = t104;

    // 0x141571491: imul rdx, rdi
    rdx = v9210;

    // 0x141571495: add rdx, qword ptr [rbp - 0x188]
    rdx = t105;

    // 0x1415714ad: mov r8, qword ptr [rbp - 0xc0]
    r8 = v5002;

    // 0x1415714b7: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3960;

    // 0x1415714cf: sub r8, rdx
    r8 = v9239;

    // 0x1415714e6: mov r10, qword ptr [rbp - 0x148]
    r10 = v5174;

    // 0x141571501: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4788;

    // 0x14157150c: sub r8, rdi
    r8 = v9265;

    // 0x141571512: mov r15, qword ptr [rbp - 0x18]
    r15 = v5068;

    // 0x14157151a: mov r10, qword ptr [rbp - 0x138]
    r10 = v5636;

    // 0x141571524: sub r10, r9
    r10 = v9341;

    // 0x141571527: mov r11, r10
    r11 = v9349;

    // 0x141571537: mov rax, qword ptr [rbp - 0xb0]
    rax = v5542;

    // 0x141571542: mov r11, qword ptr [rbp - 0x130]
    r11 = v6079;

    // 0x14157154c: sub r11, r9
    r11 = v9377;

    // 0x14157154f: sub r11, r10
    r11 = v9385;

    // 0x141571552: mov rbx, r11
    rbx = v9393;

    // 0x141571569: mov r13, qword ptr [rbp - 0x90]
    r13 = v6050;

    // 0x141571574: sub r8, r9
    r8 = v9413;

    // 0x141571577: sub r8, r10
    r8 = v9427;

    // 0x14157157a: sub r8, r11
    r8 = v9435;

    // 0x14157158a: add rdi, rdx
    rdi = v9251;

    // 0x14157158d: add rdi, r9
    rdi = v9335;

    // 0x141571590: add rdi, r10
    rdi = v9371;

    // 0x141571593: add rdi, r11
    rdi = v9423;

    // 0x1415715a0: add rdx, rdi
    rdx = v9493;

    // 0x1415715a3: mov r9, qword ptr [rbp - 0x40]
    r9 = v7018;

    // 0x1415715ab: add rdx, rbx
    rdx = v9495;

    // 0x1415715ae: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2673;

    // 0x1415715ca: imul rdx, qword ptr [rbp - 0x178]
    rdx = t106;

    // 0x1415715d2: add rcx, rdx
    rcx = t107;

    // 0x1415715d9: sub rdx, rcx
    rdx = v9543;

    // 0x1415715e6: lea rdi, [rdx + rsi]
    rdi = t108;

    // 0x1415715ee: sub rdx, rdi
    rdx = v9559;

    // 0x1415715fb: lea r8, [rdx + r14]
    r8 = t109;

    // 0x141571603: sub rdx, r8
    rdx = v9575;

    // 0x141571606: add rsi, rdx
    rsi = t110;

    // 0x14157160d: sub rdx, rsi
    rdx = v9591;

    // 0x141571610: lea r10, [rdx + r14]
    r10 = t111;

    // 0x141571618: sub rdx, r10
    rdx = v9611;

    // 0x141571625: add r11, rdx
    r11 = t112;

    // 0x141571630: sub rdx, r11
    rdx = v9625;

    // 0x14157163d: add rbx, rdx
    rbx = t113;

    // 0x141571645: sub rdx, rbx
    rdx = v9647;

    // 0x141571648: add rdx, r14
    rdx = t114;

    // 0x14157164f: add rcx, qword ptr [rbp - 0x180]
    rcx = v3612;

    // 0x141571656: add rcx, rdi
    rcx = v9689;

    // 0x141571659: add rcx, r8
    rcx = v9697;

    // 0x14157165c: add rcx, rsi
    rcx = v9705;

    // 0x14157165f: add rcx, r10
    rcx = v9713;

    // 0x141571662: add rcx, r11
    rcx = v9721;

    // 0x141571665: add rcx, rbx
    rcx = v9729;

    // 0x141571668: add rcx, rdx
    rcx = v9737;

    // 0x141571675: add rdx, rcx
    rdx = t115;

    // 0x141571678: add rdx, qword ptr [rbp - 0x30]
    rdx = t116;

    // 0x14157167c: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x141571687: pop rbp
    rbp = v2057;

    // 0x142baaf7f: mov rbp, rsp
    rbp = v9786;

    // 0x142baaf89: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x142baaf98: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v9257;

    // 0x142baafc3: mov r15, rcx
    r15 = v9854;

    // 0x142baafca: mov rax, qword ptr [r12 + 0xf0]
    rax = v8988;

    // 0x142baaff6: mov r9, rax
    r9 = v9869;

    // 0x142baaff9: mov r10, rax
    r10 = v9869;

    // 0x142baaffc: xor r9, rdi
    r9 = v9898;

    // 0x142bab003: mov rcx, r9
    rcx = v9911;

    // 0x142bab00a: mov rax, r9
    rax = v9911;

    // 0x142bab032: mov rdi, r10
    rdi = v9902;

    // 0x142bab035: mov rbx, r10
    rbx = v9902;

    // 0x142bab038: xor rdi, r9
    rdi = v9961;

    // 0x142bab03f: mov rcx, rdi
    rcx = v9974;

    // 0x142bab046: mov rsi, rdi
    rsi = v9974;

    // 0x142bab05d: mov r11, rbx
    r11 = v9965;

    // 0x142bab064: xor r11, r10
    r11 = v10010;

    // 0x142bab06b: mov rcx, r11
    rcx = v10032;

    // 0x142bab072: mov rdi, r11
    rdi = v10032;

    // 0x142bab091: mov r10, rbx
    r10 = v9965;

    // 0x142bab094: xor r10, r9
    r10 = v10076;

    // 0x142bab09b: mov rcx, r10
    rcx = v10087;

    // 0x142bab0a2: mov r11, r10
    r11 = v10087;

    // 0x142bab0b3: imul r14, r15
    r14 = v9942;

    // 0x142bab124: mov r10, r9
    r10 = v10265;

    // 0x142bab12b: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x142bab137: mov ecx, r11d
    rcx = t117;

    // 0x142bab13a: and ecx, 0x5b6f9ff7
    rcx = t118;

    // 0x142bab140: add rcx, rcx
    rcx = t119;

    // 0x142bab148: lea rdi, [r11 + rsi]
    rdi = t120;

    // 0x142bab156: and rdi, r9
    rdi = t121;

    // 0x142bab159: neg rcx
    rcx = t122;

    // 0x142bab15c: add rcx, r11
    rcx = t123;

    // 0x142bab15f: add rcx, 0x5b6f9ff7
    rcx = t124;

    // 0x142bab166: and rcx, r9
    rcx = t125;

    // 0x142bab169: mov r15, r12
    r15 = v9771;

    // 0x142bab16c: mov r12, r11
    r12 = v10285;

    // 0x142bab16f: shr r12, 0x21
    r12 = t126;

    // 0x142bab173: mov r9, r11
    r9 = v10285;

    // 0x142bab176: shr r9, 0x20
    r9 = t127;

    // 0x142bab17a: and r9d, 0x4ca49012
    r9 = t128;

    // 0x142bab186: seta bl
    rbx = t129;

    // 0x142bab189: or ebx, r9d
    rbx = t130;

    // 0x142bab18f: adc r12d, 0
    r12 = t131;

    // 0x142bab193: sub r12d, ebx
    r12 = t132;

    // 0x142bab196: add r12d, 0x66524809
    r12 = t133;

    // 0x142bab19d: shl r12, 0x21
    r12 = t134;

    // 0x142bab1a1: or r12, rcx
    r12 = t135;

    // 0x142bab1c1: mov rdx, r10
    rdx = v10272;

    // 0x142bab1dd: sub rsi, r12
    rsi = t136;

    // 0x142bab1e4: mov rdx, qword ptr [r15 + 8]
    rdx = v9071;

    // 0x142bab1e8: add rdx, rsi
    rdx = t137;

    // 0x142bab1ef: mov r10, qword ptr [rbp - 0x10]
    r10 = v9854;

    // 0x142bab1f3: imul rcx, r10
    rcx = v10482;

    // 0x142bab214: mov rdx, qword ptr [r15]
    rdx = v9045;

    // 0x142bab21b: mov rdx, r15
    rdx = v10361;

    // 0x142bab225: mov rsi, qword ptr [r15 + 0x30]
    rsi = v9084;

    // 0x142bab230: mov rsi, qword ptr [r15 + 0x48]
    rsi = v8671;

    // 0x142bab234: mov r9, qword ptr [r15 + 0xa8]
    r9 = v8693;

    // 0x142bab23b: mov rdi, qword ptr [r15 + 0xe8]
    rdi = v2051;

    // 0x142bab249: mov rdi, qword ptr [r15 + 0x100]
    rdi = v9218;

    // 0x142bab257: mov r15, qword ptr [r15 + 0x150]
    r15 = v2403;

    // 0x142bab25e: mov rdi, qword ptr [rdx + 0x158]
    rdi = v2059;

    // 0x142bab26c: mov rdi, qword ptr [rdx + 0x170]
    rdi = v2049;

    // 0x142bab27a: mov rdx, qword ptr [rdx + 0x198]
    rdx = v9509;

    // 0x142bab2b6: imul rcx, r11
    rcx = v10752;

    // 0x142bab2e0: imul r8, r10
    r8 = v10791;

    // 0x142bab325: mov r14, rdx
    r14 = v10873;

    // 0x142bab332: mov r9, qword ptr [rbp - 0x30]
    r9 = v9965;

    // 0x142bab336: xor r9, rdx
    r9 = v10883;

    // 0x142bab33d: mov rcx, r9
    rcx = v10894;

    // 0x142bab344: mov rdi, r9
    rdi = v10894;

    // 0x142bab34e: imul r8, r10
    r8 = v10855;

    // 0x142bab360: mov r10, rdi
    r10 = v10953;

    // 0x142bab36d: mov r9, rsi
    r9 = v10624;

    // 0x142bab377: mov rcx, r9
    rcx = v10970;

    // 0x142bab37e: mov r8, r9
    r8 = v10970;

    // 0x142bab3a3: mov r9, rsi
    r9 = v10624;

    // 0x142bab3ad: mov rcx, r9
    rcx = v11039;

    // 0x142bab3b4: mov rax, r9
    rax = v11039;

    // 0x142bab3df: mov r14, rsi
    r14 = v10624;

    // 0x142bab3e9: mov rcx, r14
    rcx = v11106;

    // 0x142bab3f0: mov r8, r14
    r8 = v11106;

    // 0x142bab40e: mov rdi, rsi
    rdi = v10624;

    // 0x142bab418: mov rcx, rdi
    rcx = v11164;

    // 0x142bab41f: mov r14, rdi
    r14 = v11164;

    // 0x142bab46e: mov r9, rdx
    r9 = v11263;

    // 0x142bab482: sub rdx, r8
    rdx = v11285;

    // 0x142bab485: imul rdx, r9
    rdx = v11287;

    // 0x142bab497: mov r9, rcx
    r9 = v11310;

    // 0x142bab4af: mov rcx, rsi
    rcx = v11339;

    // 0x142bab4b6: mov r10, rsi
    r10 = v11339;

    // 0x142bab4d1: add rdx, r8
    rdx = v11295;

    // 0x142bab4d4: mov rax, r10
    rax = v11379;

    // 0x142bab51b: mov r9, r15
    r9 = v10654;

    // 0x142bab51e: xor r9, rax
    r9 = t138;

    // 0x142bab521: imul r9, rax
    r9 = t139;

    // 0x142bab525: mov rcx, r9
    rcx = v11477;

    // 0x142bab528: shr rcx, 0x3c
    rcx = t140;

    // 0x142bab52c: mov rsi, r9
    rsi = v11477;

    // 0x142bab52f: shr rsi, 0x20
    rsi = t141;

    // 0x142bab533: shr rsi, cl
    rsi = t142;

    // 0x142bab536: add rdi, rdx
    rdi = v11397;

    // 0x142bab539: xor rsi, r9
    rsi = t143;

    // 0x142bab53c: imul rsi, rax
    rsi = t144;

    // 0x142bab54a: mov r9, r15
    r9 = v10654;

    // 0x142bab54d: xor r9, rdx
    r9 = t145;

    // 0x142bab550: imul r9, rdx
    r9 = t146;

    // 0x142bab554: mov rcx, r9
    rcx = v11536;

    // 0x142bab557: shr rcx, 0x3c
    rcx = t147;

    // 0x142bab55b: mov rax, r9
    rax = v11536;

    // 0x142bab55e: shr rax, 0x20
    rax = t148;

    // 0x142bab562: shr rax, cl
    rax = t149;

    // 0x142bab565: xor rax, r9
    rax = t150;

    // 0x142bab568: imul rax, rdx
    rax = t151;

    // 0x142bab56c: xor rax, rsi
    rax = t152;

    // 0x142bab579: mov r9, r15
    r9 = v10654;

    // 0x142bab57c: xor r9, rdx
    r9 = t153;

    // 0x142bab57f: imul r9, rdx
    r9 = t154;

    // 0x142bab583: mov rcx, r9
    rcx = v11594;

    // 0x142bab586: shr rcx, 0x3c
    rcx = t155;

    // 0x142bab58a: mov r11, r9
    r11 = v11594;

    // 0x142bab58d: shr r11, 0x20
    r11 = t156;

    // 0x142bab591: shr r11, cl
    r11 = t157;

    // 0x142bab59e: xor rcx, rax
    rcx = t158;

    // 0x142bab5a8: xor r11, r9
    r11 = t159;

    // 0x142bab5ab: imul r11, rdx
    r11 = t160;

    // 0x142bab5af: xor r11, rsi
    r11 = t161;

    // 0x142bab5bc: xor rdx, r11
    rdx = t162;

    // 0x142bab5e0: imul r9, rax
    r9 = v11692;

    // 0x142bab5e4: mov rax, rcx
    rax = v11625;

    // 0x142bab5e7: or rax, rdx
    rax = t163;

    // 0x142bab5ea: sete al
    rax = t164;

    // 0x142bab5f7: mov r10, r15
    r10 = v10654;

    // 0x142bab5fa: xor r10, rdx
    r10 = t165;

    // 0x142bab5fd: imul r10, rdx
    r10 = t166;

    // 0x142bab601: mov rcx, r10
    rcx = v11739;

    // 0x142bab604: shr rcx, 0x3c
    rcx = t167;

    // 0x142bab608: mov r11, r10
    r11 = v11739;

    // 0x142bab60b: shr r11, 0x20
    r11 = t168;

    // 0x142bab60f: shr r11, cl
    r11 = t169;

    // 0x142bab61c: mov r14, qword ptr [rbp - 0x18]
    r14 = v10927;

    // 0x142bab624: xor r11, r10
    r11 = t170;

    // 0x142bab627: imul r11, rdx
    r11 = t171;

    // 0x142bab62b: and al, r8b
    rax = t172;

    // 0x142bab62e: xor r11, rsi
    r11 = t173;

    // 0x142bab63d: xor rdx, r11
    rdx = t174;

    // 0x142bab647: sete cl
    rcx = t175;

    // 0x142bab64a: mov r10, rcx
    r10 = v11835;

    // 0x142bab657: xor r15, r8
    r15 = t176;

    // 0x142bab65a: imul r15, r8
    r15 = t177;

    // 0x142bab65e: mov rcx, r15
    rcx = v11848;

    // 0x142bab661: shr rcx, 0x3c
    rcx = t178;

    // 0x142bab665: mov rdx, r15
    rdx = v11848;

    // 0x142bab668: shr rdx, 0x20
    rdx = t179;

    // 0x142bab66c: shr rdx, cl
    rdx = t180;

    // 0x142bab66f: movzx eax, al
    rax = t181;

    // 0x142bab672: and r10d, eax
    r10 = t182;

    // 0x142bab675: mov r11, r10
    r11 = v11882;

    // 0x142bab67c: xor rdx, r15
    rdx = t183;

    // 0x142bab67f: imul rdx, r8
    rdx = t184;

    // 0x142bab683: xor rdx, rsi
    rdx = t185;

    // 0x142bab686: sub rdx, rdi
    rdx = t186;

    // 0x142bab689: sub rdx, r9
    rdx = t187;

    // 0x142bab696: mov r10, qword ptr [rbp - 0x30]
    r10 = v9965;

    // 0x142bab69a: mov r8, r10
    r8 = v11938;

    // 0x142bab69d: xor r8, rax
    r8 = v11936;

    // 0x142bab6a4: mov rcx, r8
    rcx = v11949;

    // 0x142bab6ab: mov r13, r8
    r13 = v11949;

    // 0x142bab6bf: add rsi, rdx
    rsi = t188;

    // 0x142bab6d3: mov rdx, r10
    rdx = v11938;

    // 0x142bab6d6: xor rdx, rax
    rdx = v11999;

    // 0x142bab6dd: mov rcx, rdx
    rcx = v12010;

    // 0x142bab6e4: mov r8, rdx
    r8 = v12010;

    // 0x142bab70f: mov r8, r10
    r8 = v11938;

    // 0x142bab712: mov r15, r10
    r15 = v11938;

    // 0x142bab715: xor r8, rdx
    r8 = v12066;

    // 0x142bab71c: mov rcx, r8
    rcx = v12079;

    // 0x142bab723: mov r10, r8
    r10 = v12079;

    // 0x142bab744: imul rsi, r11
    rsi = t189;

    // 0x142bab748: mov r14, qword ptr [rbp - 0x10]
    r14 = v9854;

    // 0x142bab752: lea r8, [r9 + rsi]
    r8 = t190;

    // 0x142bab756: add r8, rdi
    r8 = t191;

    // 0x142bab763: sub rbx, r8
    rbx = t192;

    // 0x142bab76d: imul rbx, rdx
    rbx = v12162;

    // 0x142bab781: mov r10, r15
    r10 = v12070;

    // 0x142bab784: xor r10, rdx
    r10 = v12196;

    // 0x142bab78b: mov rcx, r10
    rcx = v12207;

    // 0x142bab792: mov r11, r10
    r11 = v12207;

    // 0x142bab7c7: mov r11, r15
    r11 = v12070;

    // 0x142bab7ca: xor r11, r10
    r11 = v12280;

    // 0x142bab7d1: mov rcx, r11
    rcx = v12291;

    // 0x142bab7d8: mov r15, r11
    r15 = v12291;

    // 0x142bab7f8: sub r15, rsi
    r15 = t193;

    // 0x142bab7fb: sub r15, rbx
    r15 = t194;

    // 0x142bab808: add rax, r15
    rax = t195;

    // 0x142bab80b: add r8, qword ptr [rbp - 0x80]
    r8 = t196;

    // 0x142bab80f: add r8, rbx
    r8 = t197;

    // 0x142bab81c: add rcx, r8
    rcx = t198;

    // 0x142bab823: add rcx, rax
    rcx = v12407;

    // 0x142bab83c: add rax, r12
    rax = v10456;

    // 0x142bab83f: mov r8, qword ptr [rbp - 0x28]
    r8 = v9821;

    // 0x142bab84c: mov rsi, qword ptr [rbp - 0x78]
    rsi = v10695;

    // 0x142bab853: add rsi, qword ptr [rbp - 0x20]
    rsi = v10513;

    // 0x142bab857: mov rcx, qword ptr [rbp - 0x58]
    rcx = v11267;

    // 0x142bab863: mov rbx, qword ptr [rbp - 0x60]
    rbx = v11882;

    // 0x142bab867: or rbx, qword ptr [rbp - 0x70]
    rbx = v12508;

    // 0x142bab86b: mov r13, rbx
    r13 = v12510;

    // 0x142bab86e: or r13, rcx
    r13 = t199;

    // 0x142bab871: mov rcx, r13
    rcx = v12519;

    // 0x142bab874: mov rdx, qword ptr [rbp - 0x38]
    rdx = v10534;

    // 0x142bab878: imul rcx, rdx
    rcx = t200;

    // 0x142bab87c: add rax, rcx
    rax = t201;

    // 0x142bab87f: sub rsi, rcx
    rsi = t202;

    // 0x142bab882: sub rdx, rcx
    rdx = t203;

    // 0x142bab885: imul rsi, qword ptr [rbp - 0x18]
    rsi = v12542;

    // 0x142bab88a: add rax, rsi
    rax = t204;

    // 0x142bab88d: sub rdx, rsi
    rdx = t205;

    // 0x142bab894: add rdx, rax
    rdx = v12562;

    // 0x142bab8b2: mov rsi, qword ptr [rbp - 0x68]
    rsi = v10626;

    // 0x142bab8d4: mov rdx, qword ptr [rbp - 0x48]
    rdx = v10285;

    // 0x142bab8d8: and r8, rdx
    r8 = t206;

    // 0x142bab8db: add r8, r8
    r8 = t207;

    // 0x142bab8e8: add rcx, rdx
    rcx = t208;

    // 0x142bab8eb: mov r11, rcx
    r11 = v12657;

    // 0x142bab8ee: sub rcx, r8
    rcx = t209;

    // 0x142bab8f9: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v10611;

    // 0x142bab900: sub rsi, rax
    rsi = t210;

    // 0x142bab903: sub rsi, r9
    rsi = v12689;

    // 0x142bab910: add rsi, rdi
    rsi = t211;

    // 0x142bab913: mov r8, r13
    r8 = v12519;

    // 0x142bab916: imul r8, rsi
    r8 = t212;

    // 0x142bab924: mov r15, rdx
    r15 = v12638;

    // 0x142bab927: and r15, rdi
    r15 = t213;

    // 0x142bab92a: and r11, rdi
    r11 = t214;

    // 0x142bab92d: mov r10, rdx
    r10 = v12638;

    // 0x142bab930: shr r10, 0x26
    r10 = t215;

    // 0x142bab934: mov r12, rdx
    r12 = v12638;

    // 0x142bab937: shr r12, 0x25
    r12 = t216;

    // 0x142bab93b: and r12d, 0x2c7ca37
    r12 = t217;

    // 0x142bab945: adc r10d, 0
    r10 = t218;

    // 0x142bab949: and rcx, rdi
    rcx = t219;

    // 0x142bab94f: sbb r10d, r12d
    r10 = t220;

    // 0x142bab952: add r10d, 0x363e51b
    r10 = t221;

    // 0x142bab959: shl r10, 0x26
    r10 = t222;

    // 0x142bab95d: or r10, rcx
    r10 = t223;

    // 0x142bab960: mov cl, byte ptr [rbp - 3]
    rcx = t224;

    // 0x142bab963: or cl, byte ptr [rbp - 1]
    rcx = t225;

    // 0x142bab96c: or rcx, r14
    rcx = v12322;

    // 0x142bab96f: sub rdx, r10
    rdx = t226;

    // 0x142bab976: add rdx, r10
    rdx = v12822;

    // 0x142bab97d: sub r10, rax
    r10 = t227;

    // 0x142bab980: sub r10, r9
    r10 = v12885;

    // 0x142bab983: sub r10, r8
    r10 = t228;

    // 0x142bab990: add r10, rdx
    r10 = t229;

    // 0x142bab993: add rax, r9
    rax = v12679;

    // 0x142bab996: sub rsi, r8
    rsi = t230;

    // 0x142bab999: add rax, r8
    rax = t231;

    // 0x142bab99c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v12170;

    // 0x142bab9a0: imul r10, rdx
    r10 = v12911;

    // 0x142bab9a4: sub rsi, r10
    rsi = t232;

    // 0x142bab9a7: add rax, r10
    rax = t233;

    // 0x142bab9b4: add r9, rax
    r9 = t234;

    // 0x142bab9bb: add r9, rsi
    r9 = v12967;

    // 0x142bab9be: mov rax, rdx
    rax = v12943;

    // 0x142bab9c5: or rax, qword ptr [rbp - 0x58]
    rax = v12989;

    // 0x142bab9c9: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v10236;

    // 0x142bab9d0: or rax, rsi
    rax = v12996;

    // 0x142bab9d3: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v10207;

    // 0x142bab9dd: mov r12, qword ptr [rbp - 0xf8]
    r12 = v10176;

    // 0x142bab9e7: or rax, r14
    rax = v13023;

    // 0x142bab9ea: or rax, rbx
    rax = t235;

    // 0x142bab9f7: imul r10, rax
    r10 = t236;

    // 0x142baba05: add r8, r10
    r8 = t237;

    // 0x142baba08: imul r8, qword ptr [rbp - 0x68]
    r8 = t238;

    // 0x142baba0d: mov r15, qword ptr [rbp - 0x78]
    r15 = v10695;

    // 0x142baba11: mov rax, r15
    rax = v13064;

    // 0x142baba2a: mov r10, r15
    r10 = v13064;

    // 0x142baba34: or r10, rax
    r10 = v13111;

    // 0x142baba37: mov r15, qword ptr [rbp - 0xc8]
    r15 = v10628;

    // 0x142baba3e: sub r15, r10
    r15 = v13125;

    // 0x142baba45: add r15, r10
    r15 = v13118;

    // 0x142baba48: or rsi, rdx
    rsi = v13003;

    // 0x142baba4e: or rsi, qword ptr [rbp - 0x20]
    rsi = v13154;

    // 0x142baba52: or rsi, rbx
    rsi = t239;

    // 0x142baba63: mov rbx, qword ptr [rbp - 0x30]
    rbx = v9965;

    // 0x142baba79: mov rax, rsi
    rax = v13185;

    // 0x142baba80: add rax, rdi
    rax = v13181;

    // 0x142baba99: add rdi, r11
    rdi = v13207;

    // 0x142babaad: mov rdi, rbx
    rdi = v13179;

    // 0x142babab4: add rcx, rsi
    rcx = v13234;

    // 0x142babab7: add rdi, rsi
    rdi = v13228;

    // 0x142bababa: mov r10, qword ptr [rbp - 0x18]
    r10 = v12170;

    // 0x142bababe: imul rcx, r10
    rcx = v13248;

    // 0x142babac2: add rax, rcx
    rax = v13266;

    // 0x142babacc: add rdi, rax
    rdi = v13270;

    // 0x142babacf: mov rcx, qword ptr [rbp - 0x90]
    rcx = v11817;

    // 0x142babad6: or rcx, qword ptr [rbp - 0x98]
    rcx = t240;

    // 0x142babadd: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v10641;

    // 0x142babae4: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v10682;

    // 0x142babaeb: sub rdx, rsi
    rdx = t241;

    // 0x142babaee: mov r11, r14
    r11 = v12322;

    // 0x142babaf1: or r11, r10
    r11 = v13264;

    // 0x142babaf4: mov rax, r10
    rax = v13264;

    // 0x142babb01: or rcx, qword ptr [rbp - 0xa0]
    rcx = t242;

    // 0x142babb08: mov r12, qword ptr [rbp - 0xf0]
    r12 = v10361;

    // 0x142babb0f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12419;

    // 0x142babb17: mov rcx, qword ptr [rbp - 0x38]
    rcx = v12582;

    // 0x142babb25: mov rcx, qword ptr [rbp - 0x48]
    rcx = v12866;

    // 0x142babb49: setne cl
    rcx = t243;

    // 0x142babb4c: or cl, r10b
    rcx = t243;

    // 0x142babb4f: and cl, bl
    rcx = t244;

    // 0x142babb51: movzx ecx, cl
    rcx = t245;

    // 0x142babb54: or rcx, r11
    rcx = t246;

    // 0x142babb57: imul rcx, rdx
    rcx = t247;

    // 0x142babb5b: add rcx, rsi
    rcx = t248;

    // 0x142babb66: mov rsi, qword ptr [rbp - 0x100]
    rsi = v10669;

    // 0x142babb6d: mov rcx, qword ptr [rbp - 0x108]
    rcx = v10656;

    // 0x142babb74: sub rsi, rcx
    rsi = t249;

    // 0x142babb77: imul r13, rsi
    r13 = t250;

    // 0x142babb7b: mov rdx, qword ptr [rbp - 0x110]
    rdx = v10708;

    // 0x142babb82: sub rdx, rcx
    rdx = t251;

    // 0x142babb85: sub rdx, r13
    rdx = t252;

    // 0x142babb88: imul rdx, rax
    rdx = v13509;

    // 0x142babb8c: add rcx, r13
    rcx = t253;

    // 0x142babb8f: sub rsi, r13
    rsi = t254;

    // 0x142babb92: add rcx, rdx
    rcx = t255;

    // 0x142babb95: sub rsi, rdx
    rsi = t256;

    // 0x142babb9c: add rsi, rcx
    rsi = v13537;

    // 0x142babbb1: mov rdi, qword ptr [rbp - 0x50]
    rdi = v10265;

    // 0x142babbb9: mov rdx, qword ptr [rbp - 0x88]
    rdx = v9808;

    // 0x142babbc0: add rcx, rdx
    rcx = v13584;

    // 0x142babbc3: mov r8, qword ptr [rbp - 0xc0]
    r8 = v10999;

    // 0x142babbda: mov r9, qword ptr [rbp - 0x58]
    r9 = v11267;

    // 0x142babbde: imul rsi, r9
    rsi = v13606;

    // 0x142babbe2: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v11379;

    // 0x142babbef: mov r10, rdx
    r10 = v13630;

    // 0x142babbff: add r8, qword ptr [rbp - 0x80]
    r8 = t257;

    // 0x142babc03: add r8, rsi
    r8 = t258;

    // 0x142babc10: add rsi, r8
    rsi = t259;

    // 0x142babc13: mov r8, qword ptr [rbp - 0x70]
    r8 = v11310;

    // 0x142babc1b: add rsi, rdx
    rsi = v13668;

    // 0x142babc3e: add rsi, rdx
    rsi = v13707;

    // 0x142babc41: imul rsi, r9
    rsi = v13709;

    // 0x142babc59: mov r9, qword ptr [rbp - 0x60]
    r9 = v11882;

    // 0x142babc5d: or r9, qword ptr [rbp - 0x40]
    r9 = t260;

    // 0x142babc61: sub rdx, rdi
    rdx = v13721;

    // 0x142babc71: imul r8, r9
    r8 = t261;

    // 0x142babc75: sub rdx, r8
    rdx = t262;

    // 0x142babc82: add r9, rdx
    r9 = t263;

    // 0x142babc85: imul r9, r11
    r9 = v13784;

    // 0x142babc8c: add rcx, rdi
    rcx = v13796;

    // 0x142babc8f: add rcx, r8
    rcx = t264;

    // 0x142babc92: add rcx, r9
    rcx = t265;

    // 0x142babc9f: add rax, rcx
    rax = t266;

    // 0x142babca2: add rax, qword ptr [rbp - 0x10]
    rax = t267;

    // 0x142babcad: pop rbp
    rbp = v9781;

    // 0x14043f85b: mov rsp, r12
    rsp = v13348;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13363;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12979;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8671;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v13387;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13139;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13290;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13464;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13557;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13878;

    // 0x14014ff7b: mov rax, rcx
    rax = v13872;

    // 0x14014ff88: mov r10, rsi
    r10 = v14006;

    // 0x14014ff8b: imul r10, r8
    r10 = t268;

    // 0x14014ff8f: mov rbx, r10
    rbx = v14014;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t269;

    // 0x14014ff96: mov rcx, r10
    rcx = v14014;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t270;

    // 0x14014ff9d: shr rbx, cl
    rbx = t271;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13928;

    // 0x14014ffa3: xor rbx, r10
    rbx = t272;

    // 0x14014ffa6: imul rbx, r8
    rbx = t273;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t274;

    // 0x14014ffad: shl rax, 0x30
    rax = t275;

    // 0x14014ffb1: or rax, r9
    rax = v14063;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t276;

    // 0x14014ffc9: neg rcx
    rcx = t277;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t278;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t279;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t280;

    // 0x14014fff8: imul rdx, rbx
    rdx = t281;

    // 0x140150003: sub r9, rdx
    r9 = t282;

    // 0x140150006: mov rdx, rax
    rdx = v14070;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t283;
    *(uint8_t*)0x7fff001fee4e = t284;
    *(uint8_t*)0x7fff001fee4d = t285;
    *(uint8_t*)0x7fff001fee4c = t286;
    *(uint8_t*)0x7fff001fee4b = t287;
    *(uint8_t*)0x7fff001fee4a = t288;
    *(uint8_t*)0x7fff001fee49 = t289;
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
    *(uint8_t*)0x7fff001fee77 = t290;
    *(uint8_t*)0x7fff001fee76 = t291;
    *(uint8_t*)0x7fff001fee75 = t292;
    *(uint8_t*)0x7fff001fee74 = t293;
    *(uint8_t*)0x7fff001fee73 = t294;
    *(uint8_t*)0x7fff001fee72 = t295;
    *(uint8_t*)0x7fff001fee71 = t296;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t297;
    *(uint8_t*)0x7fff001fee96 = t298;
    *(uint8_t*)0x7fff001fee95 = t299;
    *(uint8_t*)0x7fff001fee94 = t300;
    *(uint8_t*)0x7fff001fee93 = t301;
    *(uint8_t*)0x7fff001fee92 = t302;
    *(uint8_t*)0x7fff001fee91 = t303;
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
    *(uint8_t*)0x7fff001feecf = t304;
    *(uint8_t*)0x7fff001feece = t305;
    *(uint8_t*)0x7fff001feecd = t306;
    *(uint8_t*)0x7fff001feecc = t307;
    *(uint8_t*)0x7fff001feecb = t308;
    *(uint8_t*)0x7fff001feeca = t309;
    *(uint8_t*)0x7fff001feec9 = t310;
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
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t311;
    *(uint8_t*)0x7fff001fee26 = t312;
    *(uint8_t*)0x7fff001fee25 = t313;
    *(uint8_t*)0x7fff001fee24 = t314;
    *(uint8_t*)0x7fff001fee23 = t315;
    *(uint8_t*)0x7fff001fee22 = t316;
    *(uint8_t*)0x7fff001fee21 = t317;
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
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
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
    *(uint8_t*)0x7fff001fef2f = t318;
    *(uint8_t*)0x7fff001fef2e = t319;
    *(uint8_t*)0x7fff001fef2d = t320;
    *(uint8_t*)0x7fff001fef2c = t321;
    *(uint8_t*)0x7fff001fef2b = t322;
    *(uint8_t*)0x7fff001fef2a = t323;
    *(uint8_t*)0x7fff001fef29 = t324;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t325;
    *(uint8_t*)0x7fff001fef3e = t326;
    *(uint8_t*)0x7fff001fef3d = t327;
    *(uint8_t*)0x7fff001fef3c = t328;
    *(uint8_t*)0x7fff001fef3b = t329;
    *(uint8_t*)0x7fff001fef3a = t330;
    *(uint8_t*)0x7fff001fef39 = t331;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t332;
    *(uint8_t*)0x7fff001fef46 = t333;
    *(uint8_t*)0x7fff001fef45 = t334;
    *(uint8_t*)0x7fff001fef44 = t335;
    *(uint8_t*)0x7fff001fef43 = t336;
    *(uint8_t*)0x7fff001fef42 = t337;
    *(uint8_t*)0x7fff001fef41 = t338;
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
    *(uint8_t*)0x7fff001fef67 = t339;
    *(uint8_t*)0x7fff001fef66 = t340;
    *(uint8_t*)0x7fff001fef65 = t341;
    *(uint8_t*)0x7fff001fef64 = t342;
    *(uint8_t*)0x7fff001fef63 = t343;
    *(uint8_t*)0x7fff001fef62 = t344;
    *(uint8_t*)0x7fff001fef61 = t345;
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
    *(uint8_t*)0x7fff001fef97 = t346;
    *(uint8_t*)0x7fff001fef96 = t347;
    *(uint8_t*)0x7fff001fef95 = t348;
    *(uint8_t*)0x7fff001fef94 = t349;
    *(uint8_t*)0x7fff001fef93 = t350;
    *(uint8_t*)0x7fff001fef92 = t351;
    *(uint8_t*)0x7fff001fef91 = t352;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t353;
    *(uint8_t*)0x7fff001fef9e = t354;
    *(uint8_t*)0x7fff001fef9d = t355;
    *(uint8_t*)0x7fff001fef9c = t356;
    *(uint8_t*)0x7fff001fef9b = t357;
    *(uint8_t*)0x7fff001fef9a = t358;
    *(uint8_t*)0x7fff001fef99 = t359;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t360;
    *(uint8_t*)0x7fff001fefb6 = t361;
    *(uint8_t*)0x7fff001fefb5 = t362;
    *(uint8_t*)0x7fff001fefb4 = t363;
    *(uint8_t*)0x7fff001fefb3 = t364;
    *(uint8_t*)0x7fff001fefb2 = t365;
    *(uint8_t*)0x7fff001fefb1 = t366;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140401e30: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14114e40b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14114e41c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14157005c: push rbp
    *(uint8_t*)0x7fff001fee37 = t339;
    *(uint8_t*)0x7fff001fee36 = t340;
    *(uint8_t*)0x7fff001fee35 = t341;
    *(uint8_t*)0x7fff001fee34 = t342;
    *(uint8_t*)0x7fff001fee33 = t343;
    *(uint8_t*)0x7fff001fee32 = t344;
    *(uint8_t*)0x7fff001fee31 = t345;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14157006c: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x141570078: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t367;
    *(uint8_t*)0x7fff001feca6 = t368;
    *(uint8_t*)0x7fff001feca5 = t369;
    *(uint8_t*)0x7fff001feca4 = t370;
    *(uint8_t*)0x7fff001feca3 = t371;
    *(uint8_t*)0x7fff001feca2 = t372;
    *(uint8_t*)0x7fff001feca1 = t373;
    *(uint64_t*)0x7fff001feca0 = v2805;

    // 0x1415700a4: mov esi, ecx
    *(bytes<0>*)<sym> = t374;

    // 0x1415700a6: and esi, ebx
    *(bytes<0>*)<sym> = t375;

    // 0x1415700a8: lea edi, [rcx + rdx]
    *(bytes<0>*)<sym> = t376;

    // 0x1415700ab: and edi, ebx
    *(bytes<0>*)<sym> = t377;

    // 0x1415700b3: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v2822;

    // 0x1415700c4: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t378;
    *(uint8_t*)0x7fff001fecae = t379;
    *(uint8_t*)0x7fff001fecad = t380;
    *(uint8_t*)0x7fff001fecac = t381;
    *(uint8_t*)0x7fff001fecab = t382;
    *(uint8_t*)0x7fff001fecaa = t383;
    *(uint8_t*)0x7fff001feca9 = t384;
    *(uint64_t*)0x7fff001feca8 = v2828;

    // 0x1415700cf: mov edx, r8d
    *(bytes<0>*)<sym> = t385;

    // 0x1415700d2: and edx, ebx
    *(bytes<0>*)<sym> = t386;

    // 0x1415700d6: cmp esi, edi
    *(bytes<0>*)<sym> = t387;

    // 0x1415700db: add eax, ecx
    *(bytes<0>*)<sym> = t388;

    // 0x1415700dd: add r8d, eax
    *(bytes<0>*)<sym> = t389;

    // 0x1415700f8: add r9d, r8d
    *(bytes<0>*)<sym> = t390;

    // 0x1415700fb: and esi, ebx
    *(bytes<0>*)<sym> = t391;

    // 0x1415700ff: cmp edx, esi
    *(bytes<0>*)<sym> = t392;

    // 0x141570106: test eax, 0xffffff
    *(bytes<0>*)<sym> = t393;

    // 0x141570116: and edx, ecx
    *(bytes<0>*)<sym> = t394;

    // 0x141570118: or edx, ebx
    *(bytes<0>*)<sym> = t395;

    // 0x14157011a: add edx, r9d
    *(bytes<0>*)<sym> = t396;

    // 0x14157013d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x989a340e86d510fc;

    // 0x14157014f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xe080fa299090078e;

    // 0x141570155: mov dword ptr [rbp - 0x10], edx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x141570162: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xe080fa299090078d;

    // 0x141570173: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3097;

    // 0x1415701bb: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t397;
    *(uint8_t*)0x7fff001fee1e = t398;
    *(uint8_t*)0x7fff001fee1d = t399;
    *(uint8_t*)0x7fff001fee1c = t400;
    *(uint8_t*)0x7fff001fee1b = t401;
    *(uint8_t*)0x7fff001fee1a = t402;
    *(uint8_t*)0x7fff001fee19 = t403;
    *(uint64_t*)0x7fff001fee18 = v3223;

    // 0x14157027f: cmp r10, rcx
    *(bytes<0>*)<sym> = t404;

    // 0x14157028a: and ecx, eax
    *(bytes<0>*)<sym> = t405;

    // 0x14157029f: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v3135;

    // 0x1415702ab: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xf0;
    *(uint64_t*)0x7fff001fecc0 = v3503;

    // 0x1415702c8: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x1415702d1: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t406;
    *(uint8_t*)0x7fff001fedc6 = t407;
    *(uint8_t*)0x7fff001fedc5 = t408;
    *(uint8_t*)0x7fff001fedc4 = t409;
    *(uint8_t*)0x7fff001fedc3 = t410;
    *(uint8_t*)0x7fff001fedc2 = t411;
    *(uint8_t*)0x7fff001fedc1 = t412;
    *(uint64_t*)0x7fff001fedc0 = v3555;

    // 0x1415702eb: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t413;
    *(uint8_t*)0x7fff001fedbe = t414;
    *(uint8_t*)0x7fff001fedbd = t415;
    *(uint8_t*)0x7fff001fedbc = t416;
    *(uint8_t*)0x7fff001fedbb = t417;
    *(uint8_t*)0x7fff001fedba = t418;
    *(uint8_t*)0x7fff001fedb9 = t419;
    *(uint64_t*)0x7fff001fedb8 = v3574;

    // 0x141570300: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t420;
    *(uint8_t*)0x7fff001fecbe = t421;
    *(uint8_t*)0x7fff001fecbd = t422;
    *(uint8_t*)0x7fff001fecbc = t423;
    *(uint8_t*)0x7fff001fecbb = t424;
    *(uint8_t*)0x7fff001fecba = t425;
    *(uint8_t*)0x7fff001fecb9 = t426;
    *(uint64_t*)0x7fff001fecb8 = v3479;

    // 0x14157030f: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t427;
    *(uint8_t*)0x7fff001fecb6 = t428;
    *(uint8_t*)0x7fff001fecb5 = t429;
    *(uint8_t*)0x7fff001fecb4 = t430;
    *(uint8_t*)0x7fff001fecb3 = t431;
    *(uint8_t*)0x7fff001fecb2 = t432;
    *(uint8_t*)0x7fff001fecb1 = t433;
    *(uint64_t*)0x7fff001fecb0 = v3612;

    // 0x14157034b: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3631;

    // 0x141570363: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3684;

    // 0x1415703be: cmp r10, rdx
    *(bytes<0>*)<sym> = v3793;

    // 0x1415703c8: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415703fe: mov qword ptr [rbp - 0xc8], r14
    *(uint64_t*)0x7fff001fed68 = v3906;

    // 0x14157042a: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3960;

    // 0x141570448: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t434;
    *(uint8_t*)0x7fff001fee16 = t435;
    *(uint8_t*)0x7fff001fee15 = t436;
    *(uint8_t*)0x7fff001fee14 = t437;
    *(uint8_t*)0x7fff001fee13 = t438;
    *(uint8_t*)0x7fff001fee12 = t439;
    *(uint8_t*)0x7fff001fee11 = t440;
    *(uint64_t*)0x7fff001fee10 = v3992;

    // 0x141570479: mov dword ptr [rbp - 0x34], eax
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x141570499: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4069;

    // 0x1415704a3: mov dword ptr [rbp - 0xa4], r9d
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x1415704b2: cmp ebx, eax
    *(bytes<0>*)<sym> = 0xffe38400;

    // 0x1415704d2: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v4067;

    // 0x1415704da: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4179;

    // 0x1415704e7: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0xff01c879;

    // 0x1415704f1: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0xfe3787;

    // 0x141570576: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0xbe;
    *(uint8_t*)0x7fff001fecde = 0x66;
    *(uint8_t*)0x7fff001fecdd = 0xcd;
    *(uint8_t*)0x7fff001fecdc = 0xeb;
    *(uint8_t*)0x7fff001fecdb = 0x5b;
    *(uint8_t*)0x7fff001fecda = 0xd8;
    *(uint8_t*)0x7fff001fecd9 = 0x81;
    *(uint64_t*)0x7fff001fecd8 = v4385;

    // 0x1415705cb: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xdfb58d739801cfe4;

    // 0x141570613: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2bbf70c5548fdc10;

    // 0x14157061a: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x141570657: cmp r11, rax
    *(bytes<0>*)<sym> = 0x8222f1a872cdbf27;

    // 0x1415706c7: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4788;

    // 0x1415706e2: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415706e9: setne byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x141570729: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141570730: setne byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x141570741: mov qword ptr [rbp - 0x108], rbx
    *(uint64_t*)0x7fff001fed28 = v4679;

    // 0x141570774: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14157077e: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v5002;

    // 0x141570789: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t441;
    *(uint8_t*)0x7fff001fedce = t442;
    *(uint8_t*)0x7fff001fedcd = t443;
    *(uint8_t*)0x7fff001fedcc = t444;
    *(uint8_t*)0x7fff001fedcb = t445;
    *(uint8_t*)0x7fff001fedca = t446;
    *(uint8_t*)0x7fff001fedc9 = t447;
    *(uint64_t*)0x7fff001fedc8 = v5015;

    // 0x14157079d: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1415707b1: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5068;

    // 0x1415707e4: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x27;
    *(uint8_t*)0x7fff001fece6 = 0xfd;
    *(uint8_t*)0x7fff001fece5 = 0x54;
    *(uint8_t*)0x7fff001fece4 = 0xac;
    *(uint8_t*)0x7fff001fece3 = 0x19;
    *(uint8_t*)0x7fff001fece2 = 0xe5;
    *(uint8_t*)0x7fff001fece1 = 0x5a;
    *(uint64_t*)0x7fff001fece0 = v5139;

    // 0x1415707fb: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x9b;
    *(uint8_t*)0x7fff001fecee = 0xd6;
    *(uint8_t*)0x7fff001feced = 0xb7;
    *(uint8_t*)0x7fff001fecec = 0xb1;
    *(uint8_t*)0x7fff001feceb = 0x2;
    *(uint8_t*)0x7fff001fecea = 0xeb;
    *(uint8_t*)0x7fff001fece9 = 0x7c;
    *(uint64_t*)0x7fff001fece8 = v5174;

    // 0x1415708ca: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v5412;

    // 0x1415708d4: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5429;

    // 0x14157091f: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5518;

    // 0x141570931: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v5542;

    // 0x14157093e: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v5560;

    // 0x141570978: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0xaa;
    *(uint8_t*)0x7fff001fecfe = 0x51;
    *(uint8_t*)0x7fff001fecfd = 0x86;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0xb9;
    *(uint8_t*)0x7fff001fecfa = 0xcd;
    *(uint8_t*)0x7fff001fecf9 = 0xdb;
    *(uint64_t*)0x7fff001fecf8 = v5636;

    // 0x141570a06: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x35;
    *(uint8_t*)0x7fff001fed16 = 0xb2;
    *(uint8_t*)0x7fff001fed15 = 0x31;
    *(uint8_t*)0x7fff001fed14 = 0x7a;
    *(uint8_t*)0x7fff001fed13 = 0x55;
    *(uint8_t*)0x7fff001fed12 = 0x8b;
    *(uint8_t*)0x7fff001fed11 = 0x10;
    *(uint64_t*)0x7fff001fed10 = v5805;

    // 0x141570a49: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x44;
    *(uint8_t*)0x7fff001fed0e = 0xd5;
    *(uint8_t*)0x7fff001fed0d = 0xed;
    *(uint8_t*)0x7fff001fed0c = 0x4e;
    *(uint8_t*)0x7fff001fed0b = 0x8b;
    *(uint8_t*)0x7fff001fed0a = 0x5e;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v5883;

    // 0x141570a9f: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x85;
    *(uint8_t*)0x7fff001fed1e = 0x6e;
    *(uint8_t*)0x7fff001fed1d = 0xbf;
    *(uint8_t*)0x7fff001fed1c = 0x8;
    *(uint8_t*)0x7fff001fed1b = 0x4a;
    *(uint8_t*)0x7fff001fed1a = 0x4;
    *(uint8_t*)0x7fff001fed19 = 0x47;
    *(uint64_t*)0x7fff001fed18 = v5990;

    // 0x141570ad1: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v6050;

    // 0x141570ae2: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x82;
    *(uint8_t*)0x7fff001fed06 = 0x24;
    *(uint8_t*)0x7fff001fed05 = 0x6a;
    *(uint8_t*)0x7fff001fed04 = 0xd1;
    *(uint8_t*)0x7fff001fed03 = 0x41;
    *(uint8_t*)0x7fff001fed02 = 0xb1;
    *(uint8_t*)0x7fff001fed01 = 0x3b;
    *(uint64_t*)0x7fff001fed00 = v6079;

    // 0x141570bc1: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v6338;

    // 0x141570c0c: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v6425;

    // 0x141570c59: mov qword ptr [rbp - 0xd8], r12
    *(uint64_t*)0x7fff001fed58 = v6117;

    // 0x141570c69: mov qword ptr [rbp - 0xe0], r15
    *(uint64_t*)0x7fff001fed50 = v5901;

    // 0x141570d32: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v6449;

    // 0x141570d5b: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t448;
    *(uint8_t*)0x7fff001fedae = t449;
    *(uint8_t*)0x7fff001fedad = t450;
    *(uint8_t*)0x7fff001fedac = t451;
    *(uint8_t*)0x7fff001fedab = t452;
    *(uint8_t*)0x7fff001fedaa = t453;
    *(uint8_t*)0x7fff001feda9 = t454;
    *(uint64_t*)0x7fff001feda8 = v6837;

    // 0x141570d73: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v6866;

    // 0x141570dc1: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x78ae56da3bf2e919;

    // 0x141570dfe: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v7036;

    // 0x141570e4a: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t455;
    *(uint8_t*)0x7fff001fedae = t456;
    *(uint8_t*)0x7fff001fedad = t457;
    *(uint8_t*)0x7fff001fedac = t458;
    *(uint8_t*)0x7fff001fedab = t459;
    *(uint8_t*)0x7fff001fedaa = t460;
    *(uint8_t*)0x7fff001feda9 = t461;
    *(uint64_t*)0x7fff001feda8 = v7144;

    // 0x141570e98: mov dword ptr [rbp - 0x60], edi
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x141570ea4: mov dword ptr [rbp - 0x58], edi
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x141570eeb: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v7018;

    // 0x141570ef6: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t462;
    *(uint8_t*)0x7fff001fedbe = t463;
    *(uint8_t*)0x7fff001fedbd = t464;
    *(uint8_t*)0x7fff001fedbc = t465;
    *(uint8_t*)0x7fff001fedbb = t466;
    *(uint8_t*)0x7fff001fedba = t467;
    *(uint8_t*)0x7fff001fedb9 = t468;
    *(uint64_t*)0x7fff001fedb8 = v7360;

    // 0x141570f13: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t469;
    *(uint8_t*)0x7fff001fedc6 = t470;
    *(uint8_t*)0x7fff001fedc5 = t471;
    *(uint8_t*)0x7fff001fedc4 = t472;
    *(uint8_t*)0x7fff001fedc3 = t473;
    *(uint8_t*)0x7fff001fedc2 = t474;
    *(uint8_t*)0x7fff001fedc1 = t475;
    *(uint64_t*)0x7fff001fedc0 = v7391;

    // 0x141570f32: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7420;

    // 0x141570f6a: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141570f71: cmp dword ptr [rbp - 0x34], edi
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x141570fae: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141570fbe: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141570fc8: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xffffff01;

    // 0x141570fd4: test eax, 0xffff01
    *(bytes<0>*)<sym> = 0xffff01;

    // 0x141571095: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v7447;

    // 0x1415710a4: add qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v7420;

    // 0x1415710ab: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v7922;

    // 0x1415710cf: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v7972;

    // 0x1415710d5: cmp dword ptr [rbp - 0x34], edi
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x1415710de: cmp r12d, edi
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x14157110e: cmp dword ptr [rbp - 0xa4], edi
    *(bytes<0>*)<sym> = 0xffffff01;

    // 0x14157111c: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0xff;

    // 0x14157112b: cmp r14d, edi
    *(bytes<0>*)<sym> = 0xffffff01;

    // 0x141571146: mov qword ptr [rbx + rdi], rsi
    *(uint8_t*)0x7fff001fec9f = 0xb4;
    *(uint8_t*)0x7fff001fec9e = 0x73;
    *(uint8_t*)0x7fff001fec9d = 0xee;
    *(uint8_t*)0x7fff001fec9c = 0x7a;
    *(uint8_t*)0x7fff001fec9b = 0xc7;
    *(uint8_t*)0x7fff001fec9a = 0xc8;
    *(uint8_t*)0x7fff001fec99 = 0xba;
    *(uint64_t*)0x7fff001fec98 = v8168;

    // 0x141571158: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0xffff01;

    // 0x1415712ce: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8649;

    // 0x14157142a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t476;
    *(uint8_t*)0x7fff001fee06 = t477;
    *(uint8_t*)0x7fff001fee05 = t478;
    *(uint8_t*)0x7fff001fee04 = t479;
    *(uint8_t*)0x7fff001fee03 = t480;
    *(uint8_t*)0x7fff001fee02 = t481;
    *(uint8_t*)0x7fff001fee01 = t482;
    *(uint64_t*)0x7fff001fee00 = v9045;

    // 0x141571432: mov qword ptr [r8], rax
    *(uint8_t*)0x7fff001fee47 = t476;
    *(uint8_t*)0x7fff001fee46 = t477;
    *(uint8_t*)0x7fff001fee45 = t478;
    *(uint8_t*)0x7fff001fee44 = t479;
    *(uint8_t*)0x7fff001fee43 = t480;
    *(uint8_t*)0x7fff001fee42 = t481;
    *(uint8_t*)0x7fff001fee41 = t482;
    *(uint64_t*)0x7fff001fee40 = v9045;

    // 0x141571439: mov qword ptr [r8 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t483;
    *(uint8_t*)0x7fff001fee4e = t484;
    *(uint8_t*)0x7fff001fee4d = t485;
    *(uint8_t*)0x7fff001fee4c = t486;
    *(uint8_t*)0x7fff001fee4b = t487;
    *(uint8_t*)0x7fff001fee4a = t488;
    *(uint8_t*)0x7fff001fee49 = t489;
    *(uint64_t*)0x7fff001fee48 = v9071;

    // 0x141571441: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t490;
    *(uint8_t*)0x7fff001fee76 = t491;
    *(uint8_t*)0x7fff001fee75 = t492;
    *(uint8_t*)0x7fff001fee74 = t493;
    *(uint8_t*)0x7fff001fee73 = t494;
    *(uint8_t*)0x7fff001fee72 = t495;
    *(uint8_t*)0x7fff001fee71 = t496;
    *(uint64_t*)0x7fff001fee70 = v9084;

    // 0x141571445: mov qword ptr [r8 + 0x48], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8671;

    // 0x141571449: mov qword ptr [r8 + 0xa8], rsi
    *(uint64_t*)0x7fff001feee8 = v8693;

    // 0x141571450: mov qword ptr [r8 + 0xf0], r9
    *(uint64_t*)0x7fff001fef30 = v8988;

    // 0x14157149c: mov qword ptr [r8 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t497;
    *(uint8_t*)0x7fff001fef46 = t498;
    *(uint8_t*)0x7fff001fef45 = t499;
    *(uint8_t*)0x7fff001fef44 = t500;
    *(uint8_t*)0x7fff001fef43 = t501;
    *(uint8_t*)0x7fff001fef42 = t502;
    *(uint8_t*)0x7fff001fef41 = t503;
    *(uint64_t*)0x7fff001fef40 = v9218;

    // 0x1415715b2: mov qword ptr [rdi + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9509;

    // 0x1415715b9: mov qword ptr [rdi + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v9257;

    // 0x142baaf7e: push rbp
    *(uint8_t*)0x7fff001fee37 = t504;
    *(uint8_t*)0x7fff001fee36 = t505;
    *(uint8_t*)0x7fff001fee35 = t506;
    *(uint8_t*)0x7fff001fee34 = t507;
    *(uint8_t*)0x7fff001fee33 = t508;
    *(uint8_t*)0x7fff001fee32 = t509;
    *(uint8_t*)0x7fff001fee31 = t510;
    *(uint64_t*)0x7fff001fee30 = v9781;

    // 0x142baaf91: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v9808;

    // 0x142baafaa: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1f524fae368253d9;

    // 0x142baafad: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x142baafbd: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1f524fae368253da;

    // 0x142baafc6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9854;

    // 0x142bab060: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9965;

    // 0x142bab0d0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x920e2e47c640c890;

    // 0x142bab0d7: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v10176;

    // 0x142bab0f6: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v10207;

    // 0x142bab111: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10236;

    // 0x142bab127: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10265;

    // 0x142bab133: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t511;
    *(uint8_t*)0x7fff001fedee = t512;
    *(uint8_t*)0x7fff001feded = t513;
    *(uint8_t*)0x7fff001fedec = t514;
    *(uint8_t*)0x7fff001fedeb = t515;
    *(uint8_t*)0x7fff001fedea = t516;
    *(uint8_t*)0x7fff001fede9 = t517;
    *(uint64_t*)0x7fff001fede8 = v10285;

    // 0x142bab137: mov ecx, r11d
    *(bytes<0>*)<sym> = t518;

    // 0x142bab13a: and ecx, 0x5b6f9ff7
    *(bytes<0>*)<sym> = t519;

    // 0x142bab17a: and r9d, 0x4ca49012
    *(bytes<0>*)<sym> = t520;

    // 0x142bab183: cmp rcx, rdi
    *(bytes<0>*)<sym> = t521;

    // 0x142bab189: or ebx, r9d
    *(bytes<0>*)<sym> = t522;

    // 0x142bab18c: cmp rdi, rsi
    *(bytes<0>*)<sym> = t523;

    // 0x142bab18f: adc r12d, 0
    *(bytes<0>*)<sym> = t524;

    // 0x142bab193: sub r12d, ebx
    *(bytes<0>*)<sym> = t525;

    // 0x142bab196: add r12d, 0x66524809
    *(bytes<0>*)<sym> = t526;

    // 0x142bab1c8: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10492;

    // 0x142bab1e0: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t527;
    *(uint8_t*)0x7fff001fee16 = t528;
    *(uint8_t*)0x7fff001fee15 = t529;
    *(uint8_t*)0x7fff001fee14 = t530;
    *(uint8_t*)0x7fff001fee13 = t531;
    *(uint8_t*)0x7fff001fee12 = t532;
    *(uint8_t*)0x7fff001fee11 = t533;
    *(uint64_t*)0x7fff001fee10 = v10513;

    // 0x142bab1eb: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t534;
    *(uint8_t*)0x7fff001fedfe = t535;
    *(uint8_t*)0x7fff001fedfd = t536;
    *(uint8_t*)0x7fff001fedfc = t537;
    *(uint8_t*)0x7fff001fedfb = t538;
    *(uint8_t*)0x7fff001fedfa = t539;
    *(uint8_t*)0x7fff001fedf9 = t540;
    *(uint64_t*)0x7fff001fedf8 = v10534;

    // 0x142bab211: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x921a9f91d9ab0068;

    // 0x142bab217: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t541;
    *(uint8_t*)0x7fff001fedb6 = t542;
    *(uint8_t*)0x7fff001fedb5 = t543;
    *(uint8_t*)0x7fff001fedb4 = t544;
    *(uint8_t*)0x7fff001fedb3 = t545;
    *(uint8_t*)0x7fff001fedb2 = t546;
    *(uint8_t*)0x7fff001fedb1 = t547;
    *(uint64_t*)0x7fff001fedb0 = v10585;

    // 0x142bab21e: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v10361;

    // 0x142bab229: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t548;
    *(uint8_t*)0x7fff001fed86 = t549;
    *(uint8_t*)0x7fff001fed85 = t550;
    *(uint8_t*)0x7fff001fed84 = t551;
    *(uint8_t*)0x7fff001fed83 = t552;
    *(uint8_t*)0x7fff001fed82 = t553;
    *(uint8_t*)0x7fff001fed81 = t554;
    *(uint64_t*)0x7fff001fed80 = v10611;

    // 0x142bab242: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t555;
    *(uint8_t*)0x7fff001fed6e = t556;
    *(uint8_t*)0x7fff001fed6d = t557;
    *(uint8_t*)0x7fff001fed6c = t558;
    *(uint8_t*)0x7fff001fed6b = t559;
    *(uint8_t*)0x7fff001fed6a = t560;
    *(uint8_t*)0x7fff001fed69 = t561;
    *(uint64_t*)0x7fff001fed68 = v10628;

    // 0x142bab250: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t562;
    *(uint8_t*)0x7fff001fed4e = t563;
    *(uint8_t*)0x7fff001fed4d = t564;
    *(uint8_t*)0x7fff001fed4c = t565;
    *(uint8_t*)0x7fff001fed4b = t566;
    *(uint8_t*)0x7fff001fed4a = t567;
    *(uint8_t*)0x7fff001fed49 = t568;
    *(uint64_t*)0x7fff001fed48 = v10641;

    // 0x142bab265: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t569;
    *(uint8_t*)0x7fff001fed2e = t570;
    *(uint8_t*)0x7fff001fed2d = t571;
    *(uint8_t*)0x7fff001fed2c = t572;
    *(uint8_t*)0x7fff001fed2b = t573;
    *(uint8_t*)0x7fff001fed2a = t574;
    *(uint8_t*)0x7fff001fed29 = t575;
    *(uint64_t*)0x7fff001fed28 = v10656;

    // 0x142bab273: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t576;
    *(uint8_t*)0x7fff001fed36 = t577;
    *(uint8_t*)0x7fff001fed35 = t578;
    *(uint8_t*)0x7fff001fed34 = t579;
    *(uint8_t*)0x7fff001fed33 = t580;
    *(uint8_t*)0x7fff001fed32 = t581;
    *(uint8_t*)0x7fff001fed31 = t582;
    *(uint64_t*)0x7fff001fed30 = v10669;

    // 0x142bab281: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0xab;
    *(uint8_t*)0x7fff001fed5e = 0x3b;
    *(uint8_t*)0x7fff001fed5d = 0x49;
    *(uint8_t*)0x7fff001fed5c = 0xd7;
    *(uint8_t*)0x7fff001fed5b = 0x5a;
    *(uint8_t*)0x7fff001fed5a = 0xde;
    *(uint8_t*)0x7fff001fed59 = 0x56;
    *(uint64_t*)0x7fff001fed58 = v10682;

    // 0x142bab28c: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10695;

    // 0x142bab294: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v10708;

    // 0x142bab29f: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v10626;

    // 0x142bab355: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v10927;

    // 0x142bab38b: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x28;
    *(uint8_t*)0x7fff001fed76 = 0xae;
    *(uint8_t*)0x7fff001fed75 = 0x4f;
    *(uint8_t*)0x7fff001fed74 = 0xb3;
    *(uint8_t*)0x7fff001fed73 = 0xb4;
    *(uint8_t*)0x7fff001fed72 = 0x9b;
    *(uint8_t*)0x7fff001fed71 = 0x12;
    *(uint64_t*)0x7fff001fed70 = v10999;

    // 0x142bab468: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x40;

    // 0x142bab474: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11267;

    // 0x142bab49a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11310;

    // 0x142bab4ca: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0xe3;
    *(uint8_t*)0x7fff001fed7e = 0xc5;
    *(uint8_t*)0x7fff001fed7d = 0x4e;
    *(uint8_t*)0x7fff001fed7c = 0x9e;
    *(uint8_t*)0x7fff001fed7b = 0x61;
    *(uint8_t*)0x7fff001fed7a = 0x75;
    *(uint8_t*)0x7fff001fed79 = 0x18;
    *(uint64_t*)0x7fff001fed78 = v11379;

    // 0x142bab4f5: cmp r13, rax
    *(bytes<0>*)<sym> = 0x728f9a8aa756670f;

    // 0x142bab4f8: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142bab506: cmp r13, rax
    *(bytes<0>*)<sym> = 0x728f9a8aa7566710;

    // 0x142bab509: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0xef;
    *(uint8_t*)0x7fff001fee0e = 0x2f;
    *(uint8_t*)0x7fff001fee0d = 0x6e;
    *(uint8_t*)0x7fff001fee0c = 0xee;
    *(uint8_t*)0x7fff001fee0b = 0x2e;
    *(uint8_t*)0x7fff001fee0a = 0x2b;
    *(uint8_t*)0x7fff001fee09 = 0x71;
    *(uint64_t*)0x7fff001fee08 = v9821;

    // 0x142bab5a1: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t583;
    *(uint8_t*)0x7fff001fed96 = t584;
    *(uint8_t*)0x7fff001fed95 = t585;
    *(uint8_t*)0x7fff001fed94 = t586;
    *(uint8_t*)0x7fff001fed93 = t587;
    *(uint8_t*)0x7fff001fed92 = t588;
    *(uint8_t*)0x7fff001fed91 = t589;
    *(uint64_t*)0x7fff001fed90 = v11625;

    // 0x142bab5bf: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t590;
    *(uint8_t*)0x7fff001fed9e = t591;
    *(uint8_t*)0x7fff001fed9d = t592;
    *(uint8_t*)0x7fff001fed9c = t593;
    *(uint8_t*)0x7fff001fed9b = t594;
    *(uint8_t*)0x7fff001fed9a = t595;
    *(uint8_t*)0x7fff001fed99 = t596;
    *(uint64_t*)0x7fff001fed98 = v11663;

    // 0x142bab5dc: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11700;

    // 0x142bab620: mov qword ptr [rcx + rbx], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v11770;

    // 0x142bab640: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t597;
    *(uint8_t*)0x7fff001feda6 = t598;
    *(uint8_t*)0x7fff001feda5 = t599;
    *(uint8_t*)0x7fff001feda4 = t600;
    *(uint8_t*)0x7fff001feda3 = t601;
    *(uint8_t*)0x7fff001feda2 = t602;
    *(uint8_t*)0x7fff001feda1 = t603;
    *(uint64_t*)0x7fff001feda0 = v11817;

    // 0x142bab66f: movzx eax, al
    *(bytes<0>*)<sym> = t604;
    *(bytes<0>*)<sym> = t605;

    // 0x142bab672: and r10d, eax
    *(bytes<0>*)<sym> = t606;

    // 0x142bab678: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t607;
    *(uint8_t*)0x7fff001fedd6 = t608;
    *(uint8_t*)0x7fff001fedd5 = t609;
    *(uint8_t*)0x7fff001fedd4 = t610;
    *(uint8_t*)0x7fff001fedd3 = t611;
    *(uint8_t*)0x7fff001fedd2 = t612;
    *(uint8_t*)0x7fff001fedd1 = t613;
    *(uint64_t*)0x7fff001fedd0 = v11882;

    // 0x142bab769: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12170;

    // 0x142bab7b6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4044479150238d74;

    // 0x142bab826: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t614;
    *(uint8_t*)0x7fff001fee26 = t615;
    *(uint8_t*)0x7fff001fee25 = t616;
    *(uint8_t*)0x7fff001fee24 = t617;
    *(uint8_t*)0x7fff001fee23 = t618;
    *(uint8_t*)0x7fff001fee22 = t619;
    *(uint8_t*)0x7fff001fee21 = t620;
    *(uint64_t*)0x7fff001fee20 = v12419;

    // 0x142bab85f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12490;

    // 0x142bab897: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t621;
    *(uint8_t*)0x7fff001fedfe = t622;
    *(uint8_t*)0x7fff001fedfd = t623;
    *(uint8_t*)0x7fff001fedfc = t624;
    *(uint8_t*)0x7fff001fedfb = t625;
    *(uint8_t*)0x7fff001fedfa = t626;
    *(uint8_t*)0x7fff001fedf9 = t627;
    *(uint64_t*)0x7fff001fedf8 = v12582;

    // 0x142bab93b: and r12d, 0x2c7ca37
    *(bytes<0>*)<sym> = t628;

    // 0x142bab942: cmp r11, r15
    *(bytes<0>*)<sym> = t629;

    // 0x142bab945: adc r10d, 0
    *(bytes<0>*)<sym> = t630;

    // 0x142bab94c: cmp r11, rcx
    *(bytes<0>*)<sym> = t631;

    // 0x142bab94f: sbb r10d, r12d
    *(bytes<0>*)<sym> = t632;

    // 0x142bab952: add r10d, 0x363e51b
    *(bytes<0>*)<sym> = t633;

    // 0x142bab979: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t634;
    *(uint8_t*)0x7fff001fedee = t635;
    *(uint8_t*)0x7fff001feded = t636;
    *(uint8_t*)0x7fff001fedec = t637;
    *(uint8_t*)0x7fff001fedeb = t638;
    *(uint8_t*)0x7fff001fedea = t639;
    *(uint8_t*)0x7fff001fede9 = t640;
    *(uint64_t*)0x7fff001fede8 = v12866;

    // 0x142babb13: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t641;
    *(uint8_t*)0x7fff001fee46 = t642;
    *(uint8_t*)0x7fff001fee45 = t643;
    *(uint8_t*)0x7fff001fee44 = t644;
    *(uint8_t*)0x7fff001fee43 = t645;
    *(uint8_t*)0x7fff001fee42 = t646;
    *(uint8_t*)0x7fff001fee41 = t647;
    *(uint64_t*)0x7fff001fee40 = v13350;

    // 0x142babb1b: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t648;
    *(uint8_t*)0x7fff001fee4e = t649;
    *(uint8_t*)0x7fff001fee4d = t650;
    *(uint8_t*)0x7fff001fee4c = t651;
    *(uint8_t*)0x7fff001fee4b = t652;
    *(uint8_t*)0x7fff001fee4a = t653;
    *(uint8_t*)0x7fff001fee49 = t654;
    *(uint64_t*)0x7fff001fee48 = v13363;

    // 0x142babb20: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t655;
    *(uint8_t*)0x7fff001fee76 = t656;
    *(uint8_t*)0x7fff001fee75 = t657;
    *(uint8_t*)0x7fff001fee74 = t658;
    *(uint8_t*)0x7fff001fee73 = t659;
    *(uint8_t*)0x7fff001fee72 = t660;
    *(uint8_t*)0x7fff001fee71 = t661;
    *(uint64_t*)0x7fff001fee70 = v12979;

    // 0x142babb29: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t662;
    *(uint8_t*)0x7fff001feece = t663;
    *(uint8_t*)0x7fff001feecd = t664;
    *(uint8_t*)0x7fff001feecc = t665;
    *(uint8_t*)0x7fff001feecb = t666;
    *(uint8_t*)0x7fff001feeca = t667;
    *(uint8_t*)0x7fff001feec9 = t668;
    *(uint64_t*)0x7fff001feec8 = v13387;

    // 0x142babb31: mov qword ptr [r12 + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = t669;
    *(uint8_t*)0x7fff001feeee = t670;
    *(uint8_t*)0x7fff001feeed = t671;
    *(uint8_t*)0x7fff001feeec = t672;
    *(uint8_t*)0x7fff001feeeb = t673;
    *(uint8_t*)0x7fff001feeea = t674;
    *(uint8_t*)0x7fff001feee9 = t675;
    *(uint64_t*)0x7fff001feee8 = v13060;

    // 0x142babb39: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v13139;

    // 0x142babb41: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0xd8;
    *(uint8_t*)0x7fff001fef36 = 0xf9;
    *(uint8_t*)0x7fff001fef35 = 0x46;
    *(uint8_t*)0x7fff001fef34 = 0xf8;
    *(uint8_t*)0x7fff001fef33 = 0xd;
    *(uint8_t*)0x7fff001fef32 = 0x44;
    *(uint8_t*)0x7fff001fef31 = 0xce;
    *(uint64_t*)0x7fff001fef30 = v13290;

    // 0x142babb51: movzx ecx, cl
    *(bytes<0>*)<sym> = t676;
    *(bytes<0>*)<sym> = t677;

    // 0x142babb5e: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t678;
    *(uint8_t*)0x7fff001fef46 = t679;
    *(uint8_t*)0x7fff001fef45 = t680;
    *(uint8_t*)0x7fff001fef44 = t681;
    *(uint8_t*)0x7fff001fef43 = t682;
    *(uint8_t*)0x7fff001fef42 = t683;
    *(uint8_t*)0x7fff001fef41 = t684;
    *(uint64_t*)0x7fff001fef40 = v13464;

    // 0x142babb9f: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t685;
    *(uint8_t*)0x7fff001fefb6 = t686;
    *(uint8_t*)0x7fff001fefb5 = t687;
    *(uint8_t*)0x7fff001fefb4 = t688;
    *(uint8_t*)0x7fff001fefb3 = t689;
    *(uint8_t*)0x7fff001fefb2 = t690;
    *(uint8_t*)0x7fff001fefb1 = t691;
    *(uint64_t*)0x7fff001fefb0 = v13557;

    // 0x142babc1e: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t692;
    *(uint8_t*)0x7fff001fefde = t693;
    *(uint8_t*)0x7fff001fefdd = t694;
    *(uint8_t*)0x7fff001fefdc = t695;
    *(uint8_t*)0x7fff001fefdb = t696;
    *(uint8_t*)0x7fff001fefda = t697;
    *(uint8_t*)0x7fff001fefd9 = t698;
    *(uint64_t*)0x7fff001fefd8 = v13682;

    // 0x14043f85e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xf8;
    *(uint64_t*)0x7fff001fee38 = 0x14043f863;

    // 0x14043f86b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xf8;
    *(uint64_t*)0x7fff001feff8 = 0x14043f86f;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t699;
    *(uint8_t*)0x7fff001feff6 = t700;
    *(uint8_t*)0x7fff001feff5 = t701;
    *(uint8_t*)0x7fff001feff4 = t702;
    *(uint8_t*)0x7fff001feff3 = t703;
    *(uint8_t*)0x7fff001feff2 = t704;
    *(uint8_t*)0x7fff001feff1 = t705;
    *(uint64_t*)0x7fff001feff0 = v13884;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t706;
    *(uint8_t*)0x7fff001fefee = t707;
    *(uint8_t*)0x7fff001fefed = t708;
    *(uint8_t*)0x7fff001fefec = t709;
    *(uint8_t*)0x7fff001fefeb = t710;
    *(uint8_t*)0x7fff001fefea = t711;
    *(uint8_t*)0x7fff001fefe9 = t712;
    *(uint64_t*)0x7fff001fefe8 = v13892;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t713;
    *(uint8_t*)0x7fff001fefe6 = t714;
    *(uint8_t*)0x7fff001fefe5 = t715;
    *(uint8_t*)0x7fff001fefe4 = t716;
    *(uint8_t*)0x7fff001fefe3 = t717;
    *(uint8_t*)0x7fff001fefe2 = t718;
    *(uint8_t*)0x7fff001fefe1 = t719;
    *(uint64_t*)0x7fff001fefe0 = v13924;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t720;
    *(uint8_t*)0x7fff001fefde = t721;
    *(uint8_t*)0x7fff001fefdd = t722;
    *(uint8_t*)0x7fff001fefdc = t723;
    *(uint8_t*)0x7fff001fefdb = t724;
    *(uint8_t*)0x7fff001fefda = t725;
    *(uint8_t*)0x7fff001fefd9 = t726;
    *(uint64_t*)0x7fff001fefd8 = v13922;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x80f8cce9a3afd100: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x80f8cce9a3afd102: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x80f8cce9a3afd104: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x80f8cce9a3afd106: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x80f8cce9a3afd108: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x80f8cce9a3afd10a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x80f8cce9a3afd10c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x80f8cce9a3afd10e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x80f8cce9a3afd110: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x80f8cce9a3afd112: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x80f8cce9a3afd114: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x80f8cce9a3afd116: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x80f8cce9a3afd118: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x80f8cce9a3afd11a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x80f8cce9a3afd11c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x80f8cce9a3afd11e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x80f8cce9a3afd120: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x80f8cce9a3afd122: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x80f8cce9a3afd124: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x80f8cce9a3afd126: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x80f8cce9a3afd128: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x80f8cce9a3afd12a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x80f8cce9a3afd12c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x80f8cce9a3afd12e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x80f8cce9a3afd130: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x80f8cce9a3afd132: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x80f8cce9a3afd134: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x80f8cce9a3afd136: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x80f8cce9a3afd138: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x80f8cce9a3afd13a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x80f8cce9a3afd13c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x80f8cce9a3afd13e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x80f8cce9a3afd140: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x80f8cce9a3afd142: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x80f8cce9a3afd144: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x80f8cce9a3afd146: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x80f8cce9a3afd148: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x80f8cce9a3afd14a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x80f8cce9a3afd14c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x80f8cce9a3afd14e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x80f8cce9a3afd150: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;
```
