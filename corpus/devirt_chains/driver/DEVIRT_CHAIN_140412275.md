# Devirtualized pseudocode — chain driver_140412275

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140412275` |
| seed | `0x5cffe578118f95ef` |
| insns_emulated | `4000` |
| expected_insns | `2289` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60ce7d4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2160 |
| raw mem_writes | 5170 |
| stmts after lifting | 7330 |
| constant-only writes before fold | 5774 |
| constant-only writes after fold  | 5774 |
| byte-stores coalesced | 200 |
| stmts killed by DCE | 5103 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60ce7d6
```

## CSE common sub-expressions

```
    t1 = (v2907 - v2861)
    t2 = (v2909 - v2822)
    t3 = (v2936 + v2928)
    t4 = (v2822 + v2861)
    t5 = (v2861 - v3153)
    t6 = (v3189 + v3155)
    t7 = (v3204 + v3196)
    t8 = (v3996 + v4003)
    t9 = (v4013 + v4005)
   t10 = (v4025 + v4003)
   t11 = (v4040 + v4032)
   t12 = (v4245 - v2861)
   t13 = (v4272 - v4265)
   t14 = (v4280 + v4288)
   t15 = (v4616 + v3155)
   t16 = (v4631 + v4623)
   t17 = (v4690 - v4265)
   t18 = (v4698 - v4684)
   t19 = (v4706 + v4714)
   t20 = (v4265 + v2861)
   t21 = (v4732 + v4684)
   t22 = (v5596 ^ v5592)
   t23 = (v5598 * v5592)
   t24 = (v5609 >> 0x3c)
   t25 = (v5618 >> 0x20)
   t26 = zext<?>(v5631)
   t27 = (v5624 >> (zext<64>(extract<7:0>(v5611)) & 0x3f))
   t28 = (v5634 ^ v5605)
   t29 = (v5653 * v5592)
   t30 = (v5666 ^ v5664)
   t31 = (v5668 * v5664)
   t32 = (v5679 >> 0x3c)
   t33 = (v5688 >> 0x20)
   t34 = zext<?>(v5699)
   t35 = (v5692 >> (zext<64>(extract<7:0>(v5681)) & 0x3f))
   t36 = (v5702 ^ v5675)
   t37 = (v5709 * v5664)
   t38 = (v5660 ^ v5716)
   t39 = (v5727 ^ v5720)
   t40 = (v5738 ^ v5736)
   t41 = (v5740 * v5736)
   t42 = (v5751 >> 0x3c)
   t43 = (v5760 >> 0x20)
   t44 = zext<?>(v5771)
   t45 = (v5764 >> (zext<64>(extract<7:0>(v5753)) & 0x3f))
   t46 = (v5774 ^ v5747)
   t47 = (v5781 * v5736)
   t48 = (v5788 ^ v5716)
   t49 = (v5799 ^ v5792)
   t50 = (v5801 | v5729)
   t51 = (v5817 ^ v5815)
   t52 = (v5819 * v5815)
   t53 = (v5830 >> 0x3c)
   t54 = (v5839 >> 0x20)
   t55 = zext<?>(v5852)
   t56 = (v5845 >> (zext<64>(extract<7:0>(v5832)) & 0x3f))
   t57 = (v5855 ^ v5841)
   t58 = (v5862 * v5815)
   t59 = (v5869 ^ v5716)
   t60 = (v5880 ^ v5873)
   t61 = (v5882 | v5808)
   t62 = concat(0x0, ((v5943 == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v5947)
   t64 = zext<?>(v6111)
   t65 = (v6083 * v6112)
   t66 = (v6153 - v6130)
   t67 = (v6182 + v6161)
   t68 = (v5929 + v6169)
   t69 = (v6245 - v6237)
   t70 = (v6757 - v6130)
   t71 = (v6789 + v6781)
   t72 = (v6799 + v6216)
   t73 = (v6833 + v6825)
   t74 = (v7029 - v7017)
   t75 = (v7044 + v7036)
   t76 = (v7063 * v7065)
   t77 = (v7065 - v7017)
   t78 = (v7071 + v7056)
   t79 = (v7140 | v7147)
   t80 = (v7166 * v7147)
   t81 = (v7046 * v7180)
   t82 = (v7079 - v7187)
   t83 = (v7199 + v7191)
   t84 = (v7067 - v7017)
   t85 = (v7017 + v7187)
   t86 = (v7209 - v7187)
   t87 = (v7249 + v7241)
   t88 = (v7299 - v7306)
   t89 = (v7316 + v7308)
   t90 = (v7318 * v7180)
   t91 = (v7326 + v7306)
   t92 = (v7338 * v7340)
   t93 = (v7340 - v7330)
   t94 = (v7342 - v7330)
   t95 = (v7407 - v7414)
   t96 = (v7424 + v7416)
   t97 = (v7446 - v7438)
   t98 = (v7479 * v7149)
   t99 = (v7485 + v7481)
  t100 = (v7602 & 0xffffffffffffff00)
  t101 = (v7611 | v7604)
  t102 = (v7600 - v7613)
  t103 = (v7628 + v7613)
  t104 = -(v7632)
  t105 = (v7642 * v7180)
  t106 = (v7156 - v7178)
  t107 = (v7668 + v7658)
  t108 = (v7690 + v7682)
  t109 = (v7712 + v7704)
  t110 = (v7733 - v7650)
  t111 = (v7650 + v7656)
  t112 = (v7735 - v7656)
  t113 = (v8234 + v7666)
  t114 = (v8274 + v8266)
  t115 = (v8276 + v6847)
  t116 = (v8445 - v8443)
  t117 = (v8436 + v8447)
  t118 = (v8463 + v8455)
  t119 = (v8713 + v8447)
  t120 = (v8728 + v8720)
  t121 = (v8755 + v8447)
  t122 = (v8770 + v8762)
  t123 = (v8816 + v8447)
  t124 = (v8831 + v8823)
  t125 = (v8901 + v8381)
  t126 = (v8985 + v8975)
  t127 = (v8992 - v8971)
  t128 = (v9008 + v9000)
  t129 = (v8381 + v9207)
  t130 = -(v9225)
  t131 = (v9233 + v8319)
  t132 = (v9241 + 0xfffffffffffffea8)
  t133 = (v9251 + v9243)
  t134 = (v9207 + v8975)
  t135 = (v9619 - v9180)
  t136 = (v9627 - v9518)
  t137 = (v9643 + v9635)
  t138 = (v9686 + v9696)
  t139 = (v10813 ^ v10809)
  t140 = (v10815 * v10809)
  t141 = (v10826 >> 0x3c)
  t142 = (v10835 >> 0x26)
  t143 = zext<?>(v10846)
  t144 = (v10839 >> (zext<64>(extract<7:0>(v10828)) & 0x3f))
  t145 = (v10849 ^ v10822)
  t146 = (v10856 * v10809)
  t147 = (v10869 ^ v10867)
  t148 = (v10871 * v10867)
  t149 = (v10882 >> 0x3c)
  t150 = (v10891 >> 0x26)
  t151 = zext<?>(v10902)
  t152 = (v10895 >> (zext<64>(extract<7:0>(v10884)) & 0x3f))
  t153 = (v10905 ^ v10878)
  t154 = (v10912 * v10867)
  t155 = (v10919 ^ v10863)
  t156 = (v10930 ^ v10923)
  t157 = (v10941 ^ v10939)
  t158 = (v10943 * v10939)
  t159 = (v10954 >> 0x3c)
  t160 = (v10963 >> 0x26)
  t161 = zext<?>(v10974)
  t162 = (v10967 >> (zext<64>(extract<7:0>(v10956)) & 0x3f))
  t163 = (v10977 ^ v10950)
  t164 = (v10984 * v10939)
  t165 = (v10991 ^ v10863)
  t166 = (v11002 ^ v10995)
  t167 = (v11004 | v10932)
  t168 = concat(extract<63:8>(v10932), ((v11033 == 1) ? 0x1 : 0x0))
  t169 = concat(extract<63:8>(v10932), (((v11033 == 1) ? 0x1 : 0x0) & v8962))
  t170 = (v11046 ^ v11044)
  t171 = (v11048 * v11044)
  t172 = (v11059 >> 0x3c)
  t173 = (v11068 >> 0x26)
  t174 = zext<?>(v11079)
  t175 = (v11072 >> (zext<64>(extract<7:0>(v11061)) & 0x3f))
  t176 = (v11082 ^ v11055)
  t177 = (v11089 * v11044)
  t178 = (v11096 ^ v10863)
  t179 = concat(0x0, ((v11115 == 1) ? 0x1 : 0x0))
  t180 = zext<?>(v11122)
  t181 = zext<?>(v11125)
  t182 = (v11148 ^ v11146)
  t183 = (v11150 * v11146)
  t184 = (v11161 >> 0x3c)
  t185 = (v11170 >> 0x26)
  t186 = zext<?>(v11181)
  t187 = (v11174 >> (zext<64>(extract<7:0>(v11163)) & 0x3f))
  t188 = (v11184 ^ v11157)
  t189 = (v11191 * v11146)
  t190 = (v11198 ^ v10863)
  t191 = (v11228 - v11220)
  t192 = (v11238 + v11230)
  t193 = (v11240 * v11133)
  t194 = (v11265 - v11248)
  t195 = concat(extract<63:8>(v11202), 0x20)
  t196 = zext<?>(v11309)
  t197 = (v11398 - v11248)
  t198 = (v11406 - v11381)
  t199 = (v11422 + v11414)
  t200 = zext<?>(v11460)
  t201 = zext<?>(v11463)
  t202 = zext<?>(v11519)
  t203 = (v11867 - v11248)
  t204 = (v11875 - v11883)
  t205 = (v11901 + v11893)
  t206 = (v10447 + v11915)
  t207 = (v11942 + v11248)
  t208 = (v11950 + v11883)
  t209 = (v11974 + v11966)
  t210 = (v12111 - v12102)
  t211 = (v12121 + v12113)
  t212 = (v12142 | v11126)
  t213 = (v12163 * v12123)
  t214 = (v12176 + v12170)
  t215 = (v12458 - v12465)
  t216 = (v12521 + v12467)
  t217 = (v12523 + v12612)
  t218 = (v12465 + v12627)
  t219 = concat(extract<63:8>(v12899), 0x0)
  t220 = concat(extract<63:8>(v12899), 0x1)
  t221 = (v13003 - v13007)
  t222 = (v13017 + v13009)
  t223 = -(v13039)
  t224 = (v13084 | v13091)
  t225 = (v13125 * v13109)
  t226 = (v13129 + v8884)
  t227 = (v13214 | v13196)
  t228 = (v13216 * v13186)
  t229 = (v13174 + v13223)
  t230 = (v13237 - v13223)
  t231 = (v13186 - v13223)
  t232 = (v13227 + v13261)
  t233 = (v13253 - v13261)
  t234 = (v13308 * v13109)
  t235 = (v13394 & 0xffffffffffffff00)
  t236 = (v13418 | v13396)
  t237 = (v13396 - v13392)
  t238 = (v13427 + v13437)
  t239 = (v13447 * v13420)
  t240 = (v13457 + v13453)
  t241 = (v13449 - v13459)
  t242 = -(v13489)
  t243 = (v13548 - v13546)
  t244 = (v13539 * v13550)
  t245 = (v13550 - v13558)
  t246 = (v13558 + v13546)
  t247 = (v12612 - v13570)
  t248 = (v13570 + v13586)
  t249 = (v13562 - v13586)
  t250 = (v13683 - v13663)
  t251 = (v13673 + v13685)
  t252 = (v13685 + v11339)
  t253 = (v13731 * v13747)
  t254 = (v13723 + v13749)
  t255 = (v13739 - v13749)
  t256 = (v13769 + v13761)
  t257 = (v13858 * v13747)
  t258 = (v13876 + v13884)
  t259 = (v13929 + v13681)
  t260 = (v13804 + v13681)
  t261 = (v13939 + v13941)
  t262 = (v13921 - v13945)
  t263 = (v13961 + v13953)
  t264 = (v13971 + v13804)
  t265 = (v13973 + v13941)
  t266 = (v13989 + v13981)
  t267 = (v13963 * v13747)
  t268 = (v13991 + v13999)
  t269 = (v13931 + v11202)
  t270 = (v14079 * v13747)
  t271 = (v14069 - v14087)
  t272 = (v14099 + v14091)
  t273 = (v14091 - v14109)
  t274 = (v14123 + v14121)
  t275 = (v14145 + v14137)
  t276 = (v14167 + v14087)
  t277 = (v14175 + v14109)
  t278 = (v14207 + v14199)
  t279 = (v14209 + v12001)
  t280 = extract<63:56>(v2048)
  t281 = extract<55:48>(v2048)
  t282 = extract<47:40>(v2048)
  t283 = extract<39:32>(v2048)
  t284 = extract<31:24>(v2048)
  t285 = extract<23:16>(v2048)
  t286 = extract<15:8>(v2048)
  t287 = extract<63:56>(v2050)
  t288 = extract<55:48>(v2050)
  t289 = extract<47:40>(v2050)
  t290 = extract<39:32>(v2050)
  t291 = extract<31:24>(v2050)
  t292 = extract<23:16>(v2050)
  t293 = extract<15:8>(v2050)
  t294 = extract<63:56>(v2054)
  t295 = extract<55:48>(v2054)
  t296 = extract<47:40>(v2054)
  t297 = extract<39:32>(v2054)
  t298 = extract<31:24>(v2054)
  t299 = extract<23:16>(v2054)
  t300 = extract<15:8>(v2054)
  t301 = extract<63:56>(v2058)
  t302 = extract<55:48>(v2058)
  t303 = extract<47:40>(v2058)
  t304 = extract<39:32>(v2058)
  t305 = extract<31:24>(v2058)
  t306 = extract<23:16>(v2058)
  t307 = extract<15:8>(v2058)
  t308 = extract<63:56>(v2056)
  t309 = extract<55:48>(v2056)
  t310 = extract<47:40>(v2056)
  t311 = extract<39:32>(v2056)
  t312 = extract<31:24>(v2056)
  t313 = extract<23:16>(v2056)
  t314 = extract<15:8>(v2056)
  t315 = extract<63:56>(v2051)
  t316 = extract<55:48>(v2051)
  t317 = extract<47:40>(v2051)
  t318 = extract<39:32>(v2051)
  t319 = extract<31:24>(v2051)
  t320 = extract<23:16>(v2051)
  t321 = extract<15:8>(v2051)
  t322 = extract<63:56>(v2053)
  t323 = extract<55:48>(v2053)
  t324 = extract<47:40>(v2053)
  t325 = extract<39:32>(v2053)
  t326 = extract<31:24>(v2053)
  t327 = extract<23:16>(v2053)
  t328 = extract<15:8>(v2053)
  t329 = extract<63:56>(v2055)
  t330 = extract<55:48>(v2055)
  t331 = extract<47:40>(v2055)
  t332 = extract<39:32>(v2055)
  t333 = extract<31:24>(v2055)
  t334 = extract<23:16>(v2055)
  t335 = extract<15:8>(v2055)
  t336 = extract<63:56>(v2057)
  t337 = extract<55:48>(v2057)
  t338 = extract<47:40>(v2057)
  t339 = extract<39:32>(v2057)
  t340 = extract<31:24>(v2057)
  t341 = extract<23:16>(v2057)
  t342 = extract<15:8>(v2057)
  t343 = extract<63:56>(v2403)
  t344 = extract<55:48>(v2403)
  t345 = extract<47:40>(v2403)
  t346 = extract<39:32>(v2403)
  t347 = extract<31:24>(v2403)
  t348 = extract<23:16>(v2403)
  t349 = extract<15:8>(v2403)
  t350 = extract<63:56>(v2059)
  t351 = extract<55:48>(v2059)
  t352 = extract<47:40>(v2059)
  t353 = extract<39:32>(v2059)
  t354 = extract<31:24>(v2059)
  t355 = extract<23:16>(v2059)
  t356 = extract<15:8>(v2059)
  t357 = extract<63:56>(v2049)
  t358 = extract<55:48>(v2049)
  t359 = extract<47:40>(v2049)
  t360 = extract<39:32>(v2049)
  t361 = extract<31:24>(v2049)
  t362 = extract<23:16>(v2049)
  t363 = extract<15:8>(v2049)
  t364 = extract<63:56>(v2805)
  t365 = extract<55:48>(v2805)
  t366 = extract<47:40>(v2805)
  t367 = extract<39:32>(v2805)
  t368 = extract<31:24>(v2805)
  t369 = extract<23:16>(v2805)
  t370 = extract<15:8>(v2805)
  t371 = extract<63:56>(v2909)
  t372 = extract<55:48>(v2909)
  t373 = extract<47:40>(v2909)
  t374 = extract<39:32>(v2909)
  t375 = extract<31:24>(v2909)
  t376 = extract<23:16>(v2909)
  t377 = extract<15:8>(v2909)
  t378 = extract<63:56>(v2946)
  t379 = extract<55:48>(v2946)
  t380 = extract<47:40>(v2946)
  t381 = extract<39:32>(v2946)
  t382 = extract<31:24>(v2946)
  t383 = extract<23:16>(v2946)
  t384 = extract<15:8>(v2946)
  t385 = extract<63:56>(v2861)
  t386 = extract<55:48>(v2861)
  t387 = extract<47:40>(v2861)
  t388 = extract<39:32>(v2861)
  t389 = extract<31:24>(v2861)
  t390 = extract<23:16>(v2861)
  t391 = extract<15:8>(v2861)
  t392 = extract<63:56>(v3025)
  t393 = extract<55:48>(v3025)
  t394 = extract<47:40>(v3025)
  t395 = extract<39:32>(v3025)
  t396 = extract<31:24>(v3025)
  t397 = extract<23:16>(v3025)
  t398 = extract<15:8>(v3025)
  t399 = extract<63:56>(v3064)
  t400 = extract<55:48>(v3064)
  t401 = extract<47:40>(v3064)
  t402 = extract<39:32>(v3064)
  t403 = extract<31:24>(v3064)
  t404 = extract<23:16>(v3064)
  t405 = extract<15:8>(v3064)
  t406 = extract<63:56>(v3105)
  t407 = extract<55:48>(v3105)
  t408 = extract<47:40>(v3105)
  t409 = extract<39:32>(v3105)
  t410 = extract<31:24>(v3105)
  t411 = extract<23:16>(v3105)
  t412 = extract<15:8>(v3105)
  t413 = extract<63:56>(v3118)
  t414 = extract<55:48>(v3118)
  t415 = extract<47:40>(v3118)
  t416 = extract<39:32>(v3118)
  t417 = extract<31:24>(v3118)
  t418 = extract<23:16>(v3118)
  t419 = extract<15:8>(v3118)
  t420 = extract<63:56>(v3131)
  t421 = extract<55:48>(v3131)
  t422 = extract<47:40>(v3131)
  t423 = extract<39:32>(v3131)
  t424 = extract<31:24>(v3131)
  t425 = extract<23:16>(v3131)
  t426 = extract<15:8>(v3131)
  t427 = extract<63:56>(v3155)
  t428 = extract<55:48>(v3155)
  t429 = extract<47:40>(v3155)
  t430 = extract<39:32>(v3155)
  t431 = extract<31:24>(v3155)
  t432 = extract<23:16>(v3155)
  t433 = extract<15:8>(v3155)
  t434 = extract<31:0>(v5611)
  t435 = extract<31:0>(v5681)
  t436 = extract<31:0>(v5753)
  t437 = extract<31:0>(v5832)
  t438 = extract<31:0>(v5945)
  t439 = (v5947 & 0x1)
  t440 = extract<63:56>(v6112)
  t441 = extract<55:48>(v6112)
  t442 = extract<47:40>(v6112)
  t443 = extract<39:32>(v6112)
  t444 = extract<31:24>(v6111)
  t445 = extract<23:16>(v6111)
  t446 = extract<15:8>(v6111)
  t447 = extract<63:56>(v6130)
  t448 = extract<55:48>(v6130)
  t449 = extract<47:40>(v6130)
  t450 = extract<39:32>(v6130)
  t451 = extract<31:24>(v6130)
  t452 = extract<23:16>(v6130)
  t453 = extract<15:8>(v6130)
  t454 = extract<63:56>(v6216)
  t455 = extract<55:48>(v6216)
  t456 = extract<47:40>(v6216)
  t457 = extract<39:32>(v6216)
  t458 = extract<31:24>(v6216)
  t459 = extract<23:16>(v6216)
  t460 = extract<15:8>(v6216)
  t461 = extract<63:56>(v6847)
  t462 = extract<55:48>(v6847)
  t463 = extract<47:40>(v6847)
  t464 = extract<39:32>(v6847)
  t465 = extract<31:24>(v6847)
  t466 = extract<23:16>(v6847)
  t467 = extract<15:8>(v6847)
  t468 = extract<63:56>(v7273)
  t469 = extract<55:48>(v7273)
  t470 = extract<47:40>(v7273)
  t471 = extract<39:32>(v7273)
  t472 = extract<31:24>(v7273)
  t473 = extract<23:16>(v7273)
  t474 = extract<15:8>(v7273)
  t475 = extract<63:56>(v7263)
  t476 = extract<55:48>(v7263)
  t477 = extract<47:40>(v7263)
  t478 = extract<39:32>(v7263)
  t479 = extract<31:24>(v7263)
  t480 = extract<23:16>(v7263)
  t481 = extract<15:8>(v7263)
  t482 = extract<63:56>(v7386)
  t483 = extract<55:48>(v7386)
  t484 = extract<47:40>(v7386)
  t485 = extract<39:32>(v7386)
  t486 = extract<31:24>(v7386)
  t487 = extract<23:16>(v7386)
  t488 = extract<15:8>(v7386)
  t489 = extract<63:56>(v7460)
  t490 = extract<55:48>(v7460)
  t491 = extract<47:40>(v7460)
  t492 = extract<39:32>(v7460)
  t493 = extract<31:24>(v7460)
  t494 = extract<23:16>(v7460)
  t495 = extract<15:8>(v7460)
  t496 = extract<63:56>(v7763)
  t497 = extract<55:48>(v7763)
  t498 = extract<47:40>(v7763)
  t499 = extract<39:32>(v7763)
  t500 = extract<31:24>(v7763)
  t501 = extract<23:16>(v7763)
  t502 = extract<15:8>(v7763)
  t503 = extract<63:56>(v8302)
  t504 = extract<55:48>(v8302)
  t505 = extract<47:40>(v8302)
  t506 = extract<39:32>(v8302)
  t507 = extract<31:24>(v8302)
  t508 = extract<23:16>(v8302)
  t509 = extract<15:8>(v8302)
  t510 = extract<63:56>(v8329)
  t511 = extract<55:48>(v8329)
  t512 = extract<47:40>(v8329)
  t513 = extract<39:32>(v8329)
  t514 = extract<31:24>(v8329)
  t515 = extract<23:16>(v8329)
  t516 = extract<15:8>(v8329)
  t517 = extract<63:56>(v8342)
  t518 = extract<55:48>(v8342)
  t519 = extract<47:40>(v8342)
  t520 = extract<39:32>(v8342)
  t521 = extract<31:24>(v8342)
  t522 = extract<23:16>(v8342)
  t523 = extract<15:8>(v8342)
  t524 = extract<63:56>(v8355)
  t525 = extract<55:48>(v8355)
  t526 = extract<47:40>(v8355)
  t527 = extract<39:32>(v8355)
  t528 = extract<31:24>(v8355)
  t529 = extract<23:16>(v8355)
  t530 = extract<15:8>(v8355)
  t531 = extract<63:56>(v8368)
  t532 = extract<55:48>(v8368)
  t533 = extract<47:40>(v8368)
  t534 = extract<39:32>(v8368)
  t535 = extract<31:24>(v8368)
  t536 = extract<23:16>(v8368)
  t537 = extract<15:8>(v8368)
  t538 = extract<63:56>(v8505)
  t539 = extract<55:48>(v8505)
  t540 = extract<47:40>(v8505)
  t541 = extract<39:32>(v8505)
  t542 = extract<31:24>(v8505)
  t543 = extract<23:16>(v8505)
  t544 = extract<15:8>(v8505)
  t545 = extract<63:56>(v8518)
  t546 = extract<55:48>(v8518)
  t547 = extract<47:40>(v8518)
  t548 = extract<39:32>(v8518)
  t549 = extract<31:24>(v8518)
  t550 = extract<23:16>(v8518)
  t551 = extract<15:8>(v8518)
  t552 = extract<63:56>(v8531)
  t553 = extract<55:48>(v8531)
  t554 = extract<47:40>(v8531)
  t555 = extract<39:32>(v8531)
  t556 = extract<31:24>(v8531)
  t557 = extract<23:16>(v8531)
  t558 = extract<15:8>(v8531)
  t559 = extract<31:0>(v10828)
  t560 = extract<31:0>(v10884)
  t561 = extract<31:0>(v10956)
  t562 = extract<31:0>(v11061)
  t563 = (v11100 - v11107)
  t564 = (((v11033 == 1) ? 0x1 : 0x0) & v8962)
  t565 = zext<?>(v11121)
  t566 = (extract<31:0>(v11119) & v11122)
  t567 = extract<63:56>(v11126)
  t568 = extract<55:48>(v11126)
  t569 = extract<47:40>(v11126)
  t570 = extract<39:32>(v11126)
  t571 = extract<31:24>(v11125)
  t572 = extract<23:16>(v11125)
  t573 = extract<15:8>(v11125)
  t574 = extract<31:0>(v11163)
  t575 = extract<63:56>(v11202)
  t576 = extract<55:48>(v11202)
  t577 = extract<47:40>(v11202)
  t578 = extract<39:32>(v11202)
  t579 = extract<31:24>(v11202)
  t580 = extract<23:16>(v11202)
  t581 = extract<15:8>(v11202)
  t582 = extract<31:0>(v11307)
  t583 = extract<63:56>(v11381)
  t584 = extract<55:48>(v11381)
  t585 = extract<47:40>(v11381)
  t586 = extract<39:32>(v11381)
  t587 = extract<31:24>(v11381)
  t588 = extract<23:16>(v11381)
  t589 = extract<15:8>(v11381)
  t590 = extract<63:56>(v11915)
  t591 = extract<55:48>(v11915)
  t592 = extract<47:40>(v11915)
  t593 = extract<39:32>(v11915)
  t594 = extract<31:24>(v11915)
  t595 = extract<23:16>(v11915)
  t596 = extract<15:8>(v11915)
  t597 = extract<63:56>(v12001)
  t598 = extract<55:48>(v12001)
  t599 = extract<47:40>(v12001)
  t600 = extract<39:32>(v12001)
  t601 = extract<31:24>(v12001)
  t602 = extract<23:16>(v12001)
  t603 = extract<15:8>(v12001)
  t604 = extract<63:56>(v12184)
  t605 = extract<55:48>(v12184)
  t606 = extract<47:40>(v12184)
  t607 = extract<39:32>(v12184)
  t608 = extract<31:24>(v12184)
  t609 = extract<23:16>(v12184)
  t610 = extract<15:8>(v12184)
  t611 = extract<63:56>(v12631)
  t612 = extract<55:48>(v12631)
  t613 = extract<47:40>(v12631)
  t614 = extract<39:32>(v12631)
  t615 = extract<31:24>(v12631)
  t616 = extract<23:16>(v12631)
  t617 = extract<15:8>(v12631)
  t618 = extract<63:56>(v12873)
  t619 = extract<55:48>(v12873)
  t620 = extract<47:40>(v12873)
  t621 = extract<39:32>(v12873)
  t622 = extract<31:24>(v12873)
  t623 = extract<23:16>(v12873)
  t624 = extract<15:8>(v12873)
  t625 = extract<63:56>(v12899)
  t626 = extract<55:48>(v12899)
  t627 = extract<47:40>(v12899)
  t628 = extract<39:32>(v12899)
  t629 = extract<31:24>(v12899)
  t630 = extract<23:16>(v12899)
  t631 = extract<15:8>(v12899)
  t632 = extract<63:56>(v13061)
  t633 = extract<55:48>(v13061)
  t634 = extract<47:40>(v13061)
  t635 = extract<39:32>(v13061)
  t636 = extract<31:24>(v13061)
  t637 = extract<23:16>(v13061)
  t638 = extract<15:8>(v13061)
  t639 = extract<63:56>(v13133)
  t640 = extract<55:48>(v13133)
  t641 = extract<47:40>(v13133)
  t642 = extract<39:32>(v13133)
  t643 = extract<31:24>(v13133)
  t644 = extract<23:16>(v13133)
  t645 = extract<15:8>(v13133)
  t646 = extract<63:56>(v13196)
  t647 = extract<55:48>(v13196)
  t648 = extract<47:40>(v13196)
  t649 = extract<39:32>(v13196)
  t650 = extract<63:56>(v13287)
  t651 = extract<55:48>(v13287)
  t652 = extract<47:40>(v13287)
  t653 = extract<39:32>(v13287)
  t654 = extract<31:24>(v13287)
  t655 = extract<23:16>(v13287)
  t656 = extract<15:8>(v13287)
  t657 = extract<63:56>(v13320)
  t658 = extract<55:48>(v13320)
  t659 = extract<47:40>(v13320)
  t660 = extract<39:32>(v13320)
  t661 = extract<31:24>(v13320)
  t662 = extract<23:16>(v13320)
  t663 = extract<15:8>(v13320)
  t664 = extract<63:56>(v13509)
  t665 = extract<55:48>(v13509)
  t666 = extract<47:40>(v13509)
  t667 = extract<39:32>(v13509)
  t668 = extract<31:24>(v13509)
  t669 = extract<23:16>(v13509)
  t670 = extract<15:8>(v13509)
  t671 = extract<63:56>(v13610)
  t672 = extract<55:48>(v13610)
  t673 = extract<47:40>(v13610)
  t674 = extract<39:32>(v13610)
  t675 = extract<31:24>(v13610)
  t676 = extract<23:16>(v13610)
  t677 = extract<15:8>(v13610)
  t678 = extract<63:56>(v13785)
  t679 = extract<55:48>(v13785)
  t680 = extract<47:40>(v13785)
  t681 = extract<39:32>(v13785)
  t682 = extract<31:24>(v13785)
  t683 = extract<23:16>(v13785)
  t684 = extract<15:8>(v13785)
  t685 = extract<63:56>(v13888)
  t686 = extract<55:48>(v13888)
  t687 = extract<47:40>(v13888)
  t688 = extract<39:32>(v13888)
  t689 = extract<31:24>(v13888)
  t690 = extract<23:16>(v13888)
  t691 = extract<15:8>(v13888)
  t692 = extract<63:56>(v14003)
  t693 = extract<55:48>(v14003)
  t694 = extract<47:40>(v14003)
  t695 = extract<39:32>(v14003)
  t696 = extract<31:24>(v14003)
  t697 = extract<23:16>(v14003)
  t698 = extract<15:8>(v14003)
  t699 = extract<63:56>(v14022)
  t700 = extract<55:48>(v14022)
  t701 = extract<47:40>(v14022)
  t702 = extract<39:32>(v14022)
  t703 = extract<31:24>(v14022)
  t704 = extract<23:16>(v14022)
  t705 = extract<15:8>(v14022)
  t706 = extract<63:56>(v14273)
  t707 = extract<55:48>(v14273)
  t708 = extract<47:40>(v14273)
  t709 = extract<39:32>(v14273)
  t710 = extract<31:24>(v14273)
  t711 = extract<23:16>(v14273)
  t712 = extract<15:8>(v14273)
  t713 = extract<63:56>(v14305)
  t714 = extract<55:48>(v14305)
  t715 = extract<47:40>(v14305)
  t716 = extract<39:32>(v14305)
  t717 = extract<31:24>(v14305)
  t718 = extract<23:16>(v14305)
  t719 = extract<15:8>(v14305)
  t720 = extract<63:56>(v14303)
  t721 = extract<55:48>(v14303)
  t722 = extract<47:40>(v14303)
  t723 = extract<39:32>(v14303)
  t724 = extract<31:24>(v14303)
  t725 = extract<23:16>(v14303)
  t726 = extract<15:8>(v14303)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14244c372: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d8b780: mov rbp, rsp
    rbp = v2770;

    // 0x140d8b78a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140d8b795: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140d8b7a1: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x140d8b7c8: mov r9, rdx
    r9 = v2846;

    // 0x140d8b7d2: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x140d8b80a: mov rdx, r14
    rdx = v2905;

    // 0x140d8b80d: sub rdx, r8
    rdx = t1;

    // 0x140d8b814: sub rdx, rax
    rdx = t2;

    // 0x140d8b821: add rdi, rdx
    rdi = t3;

    // 0x140d8b824: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x140d8b83e: add rax, r8
    rax = t4;

    // 0x140d8b845: add rax, rdi
    rax = v2983;

    // 0x140d8b85a: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140d8b866: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140d8b875: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140d8b884: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140d8b893: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140d8b8b9: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140d8b8c8: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140d8b8d7: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140d8b8fa: sub r8, rax
    r8 = t5;

    // 0x140d8b90b: mov rax, rsi
    rax = v2818;

    // 0x140d8b915: add rcx, r8
    rcx = t6;

    // 0x140d8b922: add rdi, rcx
    rdi = t7;

    // 0x140d8b928: mov rsi, rdx
    rsi = v3077;

    // 0x140d8b93c: mov r10, rcx
    r10 = v3214;

    // 0x140d8b93f: mov r11, rcx
    r11 = v3214;

    // 0x140d8b942: xor r10, r9
    r10 = v3229;

    // 0x140d8b949: mov rdx, r10
    rdx = v3242;

    // 0x140d8b95b: mov r8, r10
    r8 = v3242;

    // 0x140d8b97a: mov rax, r11
    rax = v3233;

    // 0x140d8b97d: mov r10, r11
    r10 = v3233;

    // 0x140d8b980: xor r10, r9
    r10 = v3303;

    // 0x140d8b987: mov rdx, r10
    rdx = v3316;

    // 0x140d8b98e: mov r11, r10
    r11 = v3316;

    // 0x140d8b9a6: mov rbx, r11
    rbx = v3356;

    // 0x140d8b9c0: mov r10, rax
    r10 = v3305;

    // 0x140d8b9c3: mov r15, rax
    r15 = v3305;

    // 0x140d8b9ca: xor r10, r8
    r10 = v3378;

    // 0x140d8b9d1: mov rdx, r10
    rdx = v3402;

    // 0x140d8b9d8: mov r11, r10
    r11 = v3402;

    // 0x140d8b9f0: mov rax, rbx
    rax = v3367;

    // 0x140d8ba19: mov r9, r15
    r9 = v3382;

    // 0x140d8ba1c: xor r9, r8
    r9 = v3491;

    // 0x140d8ba23: mov rdx, r9
    rdx = v3502;

    // 0x140d8ba2a: mov r10, r9
    r10 = v3502;

    // 0x140d8ba6c: mov r10, rcx
    r10 = v3585;

    // 0x140d8ba6f: mov rsi, rcx
    rsi = v3585;

    // 0x140d8ba72: xor r10, r9
    r10 = v3587;

    // 0x140d8ba79: mov rdx, r10
    rdx = v3600;

    // 0x140d8ba80: mov r8, r10
    r8 = v3600;

    // 0x140d8ba9f: mov r10, rsi
    r10 = v3591;

    // 0x140d8baa2: xor r10, r9
    r10 = v3644;

    // 0x140d8baa9: mov rdx, r10
    rdx = v3655;

    // 0x140d8bab0: mov r11, r10
    r11 = v3655;

    // 0x140d8bac8: mov rbx, r11
    rbx = v3695;

    // 0x140d8bae6: mov r10, rsi
    r10 = v3591;

    // 0x140d8bae9: xor r10, rax
    r10 = v3717;

    // 0x140d8baf0: mov rdx, r10
    rdx = v3739;

    // 0x140d8baf7: mov r11, r10
    r11 = v3739;

    // 0x140d8bb16: mov r13, rbx
    r13 = v3706;

    // 0x140d8bb3c: mov r9, rsi
    r9 = v3591;

    // 0x140d8bb3f: xor r9, rax
    r9 = v3834;

    // 0x140d8bb46: mov rdx, r9
    rdx = v3845;

    // 0x140d8bb4d: mov r10, r9
    r10 = v3845;

    // 0x140d8bb88: mov r8, rax
    r8 = v3926;

    // 0x140d8bb95: mov rcx, r14
    rcx = v3941;

    // 0x140d8bb98: sub rcx, rdi
    rcx = v3949;

    // 0x140d8bb9b: add rdi, rax
    rdi = v3939;

    // 0x140d8bb9e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2966;

    // 0x140d8bbb4: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2818;

    // 0x140d8bbbb: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3155;

    // 0x140d8bbbf: add rcx, rdx
    rcx = t8;

    // 0x140d8bbcc: add r10, rcx
    r10 = t9;

    // 0x140d8bbdc: add rcx, rdx
    rcx = t10;

    // 0x140d8bbe9: add r11, rcx
    r11 = t11;

    // 0x140d8bbf4: mov rcx, r14
    rcx = v3941;

    // 0x140d8bbf7: sub r14, r10
    r14 = v3941;

    // 0x140d8bc02: sub rcx, r11
    rcx = v4065;

    // 0x140d8bc17: mov rax, qword ptr [rbp - 8]
    rax = v3305;

    // 0x140d8bc1b: mov r15, rax
    r15 = v4108;

    // 0x140d8bc1e: xor r15, r8
    r15 = v4106;

    // 0x140d8bc25: mov rsi, r15
    rsi = v4119;

    // 0x140d8bc2e: mov r9, rdi
    r9 = v3994;

    // 0x140d8bc37: mov rdx, r15
    rdx = v4119;

    // 0x140d8bc4e: mov rbx, rdx
    rbx = v4182;

    // 0x140d8bc5b: mov r15, rax
    r15 = v4108;

    // 0x140d8bc5e: mov rdx, rax
    rdx = v4108;

    // 0x140d8bc61: xor r15, r8
    r15 = v4188;

    // 0x140d8bc68: mov rsi, r15
    rsi = v4201;

    // 0x140d8bc6f: mov r13, r15
    r13 = v4201;

    // 0x140d8bc8a: add r10, r8
    r10 = v4245;

    // 0x140d8bc8d: add r11, r8
    r11 = v4245;

    // 0x140d8bc9d: sub r8, qword ptr [rbp - 0x28]
    r8 = t12;

    // 0x140d8bca1: sub r8, r15
    r8 = t13;

    // 0x140d8bcae: add r8, rax
    r8 = t14;

    // 0x140d8bcb4: mov rdi, rbx
    rdi = v4186;

    // 0x140d8bce1: mov rax, rdx
    rax = v4192;

    // 0x140d8bce4: mov r9, rdx
    r9 = v4192;

    // 0x140d8bce7: xor rax, r13
    rax = v4347;

    // 0x140d8bcee: mov rdx, rax
    rdx = v4360;

    // 0x140d8bcf5: mov rsi, rax
    rsi = v4360;

    // 0x140d8bd40: xor r9, rax
    r9 = v4469;

    // 0x140d8bd47: mov rsi, r9
    rsi = v4478;

    // 0x140d8bd4e: mov r12, r9
    r12 = v4478;

    // 0x140d8bd60: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4091;

    // 0x140d8bd97: mov rdx, rax
    rdx = v4603;

    // 0x140d8bda4: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2818;

    // 0x140d8bdab: add rax, qword ptr [rbp - 0x20]
    rax = t15;

    // 0x140d8bdb9: add rcx, rax
    rcx = t16;

    // 0x140d8bdbc: mov rax, rdx
    rax = v4610;

    // 0x140d8bdbf: mov rsi, rdx
    rsi = v4610;

    // 0x140d8bdca: mov r9, qword ptr [rbp - 0x40]
    r9 = v3937;

    // 0x140d8bdd2: sub r8, rax
    r8 = v4290;

    // 0x140d8bdd5: add r8, rcx
    r8 = v4666;

    // 0x140d8bdd8: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2880;

    // 0x140d8bddf: imul r8, r11
    r8 = v4674;

    // 0x140d8bde3: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2909;

    // 0x140d8bde7: sub rcx, rax
    rcx = v4688;

    // 0x140d8bdea: sub rcx, r15
    rcx = t17;

    // 0x140d8bded: sub rcx, r8
    rcx = t18;

    // 0x140d8bdfa: add rcx, rdx
    rcx = t19;

    // 0x140d8bdfd: add r15, qword ptr [rbp - 0x28]
    r15 = t20;

    // 0x140d8be01: add r15, rax
    r15 = v4724;

    // 0x140d8be04: add r15, r8
    r15 = t21;

    // 0x140d8be07: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2846;

    // 0x140d8be12: add r15, rcx
    r15 = v4740;

    // 0x140d8be22: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3038;

    // 0x140d8be29: mov rax, rcx
    rax = v4771;

    // 0x140d8be39: mov rdi, rcx
    rdi = v4771;

    // 0x140d8be6d: mov rdx, rsi
    rdx = v4643;

    // 0x140d8be74: sub rcx, rdx
    rcx = v4805;

    // 0x140d8be77: add rcx, rax
    rcx = v4850;

    // 0x140d8be7a: imul rcx, r11
    rcx = v4858;

    // 0x140d8be8e: sub rax, rdx
    rax = v4879;

    // 0x140d8bea4: add r10, rdx
    r10 = v4913;

    // 0x140d8beae: mov rdi, r8
    rdi = v4748;

    // 0x140d8beb1: add r10, rsi
    r10 = v4929;

    // 0x140d8bede: imul rdx, r11
    rdx = v4979;

    // 0x140d8bf23: mov r11, qword ptr [rbp - 8]
    r11 = v3305;

    // 0x140d8bf27: xor r11, r8
    r11 = v5052;

    // 0x140d8bf2e: mov rsi, r11
    rsi = v5063;

    // 0x140d8bf35: mov rbx, r11
    rbx = v5063;

    // 0x140d8bf4b: add rdx, rax
    rdx = v5044;

    // 0x140d8bf59: mov r12, rbx
    r12 = v5121;

    // 0x140d8bf6d: mov r13, qword ptr [rbp - 0x58]
    r13 = v3010;

    // 0x140d8bf71: mov rax, r13
    rax = v5143;

    // 0x140d8bf7b: mov rsi, rax
    rsi = v5154;

    // 0x140d8bf82: mov rdi, rax
    rdi = v5154;

    // 0x140d8bf9d: mov rbx, r13
    rbx = v5143;

    // 0x140d8bfa7: mov rsi, rbx
    rsi = v5205;

    // 0x140d8bfae: mov rax, rbx
    rax = v5205;

    // 0x140d8bfd4: mov r14, r13
    r14 = v5143;

    // 0x140d8bfde: mov rsi, r14
    rsi = v5271;

    // 0x140d8bfe5: mov r11, r14
    r11 = v5271;

    // 0x140d8c014: mov rbx, r13
    rbx = v5143;

    // 0x140d8c01e: mov rsi, rbx
    rsi = v5342;

    // 0x140d8c025: mov r14, rbx
    r14 = v5342;

    // 0x140d8c070: mov r12, r11
    r12 = v5433;

    // 0x140d8c097: mov r14, r13
    r14 = v5143;

    // 0x140d8c0a1: mov rsi, r14
    rsi = v5479;

    // 0x140d8c0a8: mov r8, r14
    r8 = v5479;

    // 0x140d8c0d9: mov rax, r8
    rax = v5554;

    // 0x140d8c0dc: sub rax, rdi
    rax = v5572;

    // 0x140d8c0f6: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3025;

    // 0x140d8c0fa: mov r10, rsi
    r10 = v5594;

    // 0x140d8c0fd: xor r10, rax
    r10 = t22;

    // 0x140d8c100: imul r10, rax
    r10 = t23;

    // 0x140d8c104: mov rdx, r10
    rdx = v5605;

    // 0x140d8c107: shr rdx, 0x3c
    rdx = t24;

    // 0x140d8c10b: mov r9, r10
    r9 = v5605;

    // 0x140d8c113: shr r9, cl
    r9 = t25;

    // 0x140d8c116: mov ecx, edx
    rcx = t26;

    // 0x140d8c118: shr r9, cl
    r9 = t27;

    // 0x140d8c11f: add r14, rdi
    r14 = v5405;

    // 0x140d8c122: xor r9, r10
    r9 = t28;

    // 0x140d8c125: imul r9, rax
    r9 = t29;

    // 0x140d8c133: mov r10, rsi
    r10 = v5594;

    // 0x140d8c136: xor r10, rdi
    r10 = t30;

    // 0x140d8c139: imul r10, rdi
    r10 = t31;

    // 0x140d8c13d: mov rdx, r10
    rdx = v5675;

    // 0x140d8c140: shr rdx, 0x3c
    rdx = t32;

    // 0x140d8c144: mov rax, r10
    rax = v5675;

    // 0x140d8c149: shr rax, cl
    rax = t33;

    // 0x140d8c14c: mov ecx, edx
    rcx = t34;

    // 0x140d8c14e: shr rax, cl
    rax = t35;

    // 0x140d8c151: xor rax, r10
    rax = t36;

    // 0x140d8c154: imul rax, rdi
    rax = t37;

    // 0x140d8c158: xor r9, rax
    r9 = t38;

    // 0x140d8c165: xor r10, r9
    r10 = t39;

    // 0x140d8c172: mov r9, rsi
    r9 = v5594;

    // 0x140d8c175: xor r9, rdi
    r9 = t40;

    // 0x140d8c178: imul r9, rdi
    r9 = t41;

    // 0x140d8c17c: mov rdx, r9
    rdx = v5747;

    // 0x140d8c17f: shr rdx, 0x3c
    rdx = t42;

    // 0x140d8c183: mov r11, r9
    r11 = v5747;

    // 0x140d8c188: shr r11, cl
    r11 = t43;

    // 0x140d8c18b: mov ecx, edx
    rcx = t44;

    // 0x140d8c18d: shr r11, cl
    r11 = t45;

    // 0x140d8c190: xor r11, r9
    r11 = t46;

    // 0x140d8c193: imul r11, rdi
    r11 = t47;

    // 0x140d8c197: xor r11, rax
    r11 = t48;

    // 0x140d8c1a4: xor rdi, r11
    rdi = t49;

    // 0x140d8c1a7: or rdi, r10
    rdi = t50;

    // 0x140d8c1b4: mov rcx, rsi
    rcx = v5594;

    // 0x140d8c1b7: xor rcx, r9
    rcx = t51;

    // 0x140d8c1ba: imul rcx, r9
    rcx = t52;

    // 0x140d8c1be: mov rdx, rcx
    rdx = v5826;

    // 0x140d8c1c1: shr rdx, 0x3c
    rdx = t53;

    // 0x140d8c1c5: mov r10, rcx
    r10 = v5826;

    // 0x140d8c1c8: mov rsi, rcx
    rsi = v5826;

    // 0x140d8c1cd: shr r10, cl
    r10 = t54;

    // 0x140d8c1d0: mov ecx, edx
    rcx = t55;

    // 0x140d8c1d2: shr r10, cl
    r10 = t56;

    // 0x140d8c1d5: xor r10, rsi
    r10 = t57;

    // 0x140d8c1d8: imul r10, r9
    r10 = t58;

    // 0x140d8c1dc: xor r10, rax
    r10 = t59;

    // 0x140d8c1e9: xor rax, r10
    rax = t60;

    // 0x140d8c1ec: mov r10, qword ptr [rbp - 0xb0]
    r10 = v2880;

    // 0x140d8c1f6: mov r15, qword ptr [rbp - 0x30]
    r15 = v2818;

    // 0x140d8c207: sub rdx, r14
    rdx = v5902;

    // 0x140d8c211: imul rdx, rcx
    rdx = v5904;

    // 0x140d8c215: mov r8, rdx
    r8 = v5925;

    // 0x140d8c21b: or rax, rdi
    rax = t61;

    // 0x140d8c21e: sete r9b
    r9 = t62;

    // 0x140d8c222: or r9d, dword ptr [rbp - 0x60]
    r9 = t63;

    // 0x140d8c230: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3591;

    // 0x140d8c234: xor rcx, rdi
    rcx = v5955;

    // 0x140d8c23b: mov rdx, rcx
    rdx = v5966;

    // 0x140d8c242: mov rax, rcx
    rax = v5966;

    // 0x140d8c245: mov rsi, rcx
    rsi = v5966;

    // 0x140d8c25d: sub rax, r14
    rax = v6012;

    // 0x140d8c26d: mov rcx, qword ptr [rbp - 8]
    rcx = v3305;

    // 0x140d8c271: xor rcx, rdi
    rcx = v6035;

    // 0x140d8c278: mov rdx, rcx
    rdx = v6046;

    // 0x140d8c27f: mov r11, rcx
    r11 = v6046;

    // 0x140d8c282: mov rsi, rcx
    rsi = v6046;

    // 0x140d8c2aa: mov rax, r10
    rax = v5889;

    // 0x140d8c2ad: and r9d, eax
    r9 = t64;

    // 0x140d8c2b4: imul rcx, r9
    rcx = t65;

    // 0x140d8c2b8: sub r11, r14
    r11 = v6102;

    // 0x140d8c2c2: sub r11, rcx
    r11 = t66;

    // 0x140d8c2c5: mov rdx, rcx
    rdx = v6130;

    // 0x140d8c2d6: add r9, r11
    r9 = t67;

    // 0x140d8c2d9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3567;

    // 0x140d8c2e7: lea rax, [r8 + rdx]
    rax = t68;

    // 0x140d8c2ef: add rax, r14
    rax = v6216;

    // 0x140d8c2f2: add rax, r9
    rax = v6229;

    // 0x140d8c2ff: sub r10, rax
    r10 = t69;

    // 0x140d8c30c: mov rbx, r13
    rbx = v5143;

    // 0x140d8c316: mov rdx, rbx
    rdx = v6266;

    // 0x140d8c31d: mov r8, r15
    r8 = v5893;

    // 0x140d8c327: mov r11, rbx
    r11 = v6266;

    // 0x140d8c334: xor r11, rbx
    r11 = v6266;

    // 0x140d8c341: mov r15, r13
    r15 = v5143;

    // 0x140d8c34b: mov rdx, r15
    rdx = v6336;

    // 0x140d8c352: mov r12, r15
    r12 = v6336;

    // 0x140d8c363: xor r12, r15
    r12 = v6336;

    // 0x140d8c36a: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2846;

    // 0x140d8c37d: mov r8, rcx
    r8 = v6395;

    // 0x140d8c3ac: mov rbx, r13
    rbx = v5143;

    // 0x140d8c3b6: mov rdx, rbx
    rdx = v6460;

    // 0x140d8c3bd: mov r12, rbx
    r12 = v6460;

    // 0x140d8c3f8: mov rbx, r13
    rbx = v5143;

    // 0x140d8c402: mov rdx, rbx
    rdx = v6557;

    // 0x140d8c409: mov r12, rbx
    r12 = v6557;

    // 0x140d8c43f: mov rdi, rdx
    rdi = v6638;

    // 0x140d8c45a: mov rdx, r13
    rdx = v6667;

    // 0x140d8c461: mov r15, r13
    r15 = v6667;

    // 0x140d8c46e: xor r15, r13
    r15 = v6667;

    // 0x140d8c482: mov rax, qword ptr [rbp - 0xb8]
    rax = v2792;

    // 0x140d8c493: sub r15, r14
    r15 = v6711;

    // 0x140d8c49a: sub r15, qword ptr [rbp - 0x50]
    r15 = t70;

    // 0x140d8c49e: sub r15, r9
    r15 = v6765;

    // 0x140d8c4a1: sub r15, r10
    r15 = v6773;

    // 0x140d8c4ae: add rdx, r15
    rdx = t71;

    // 0x140d8c4b1: add r14, rax
    r14 = v6720;

    // 0x140d8c4b4: mov rcx, rax
    rcx = v6720;

    // 0x140d8c4b7: add r14, qword ptr [rbp - 8]
    r14 = t72;

    // 0x140d8c4bb: add r14, r9
    r14 = v6809;

    // 0x140d8c4be: add r14, r10
    r14 = v6817;

    // 0x140d8c4cb: add rax, r14
    rax = t73;

    // 0x140d8c4d2: add rax, rdx
    rax = v6835;

    // 0x140d8c4d9: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4440;

    // 0x140d8c4e0: or r10, r8
    r10 = v6866;

    // 0x140d8c4fb: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2805;

    // 0x140d8c502: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5453;

    // 0x140d8c506: sub rdx, rcx
    rdx = v6900;

    // 0x140d8c510: mov r15, qword ptr [rbp - 0x68]
    r15 = v5525;

    // 0x140d8c534: mov rax, qword ptr [rbp - 0x10]
    rax = v4610;

    // 0x140d8c546: add rsi, r11
    rsi = v6954;

    // 0x140d8c554: mov r8, qword ptr [rbp - 0x80]
    r8 = v5912;

    // 0x140d8c558: or r15, r8
    r15 = v6979;

    // 0x140d8c55e: or r15, rax
    r15 = v6981;

    // 0x140d8c568: imul rdx, r15
    rdx = v6904;

    // 0x140d8c56c: add rdx, rcx
    rdx = v7013;

    // 0x140d8c579: mov r15, qword ptr [rbp - 0x30]
    r15 = v2818;

    // 0x140d8c580: sub r9, rdx
    r9 = t74;

    // 0x140d8c58d: add r13, r9
    r13 = t75;

    // 0x140d8c5a7: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2861;

    // 0x140d8c5ab: imul r12, rcx
    r12 = t76;

    // 0x140d8c5af: sub rcx, rdx
    rcx = t77;

    // 0x140d8c5b2: add rcx, r9
    rcx = t78;

    // 0x140d8c5b5: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4586;

    // 0x140d8c5bc: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v6638;

    // 0x140d8c5c3: or rdi, rbx
    rdi = v7087;

    // 0x140d8c5c9: sub r11, rsi
    r11 = v6950;

    // 0x140d8c5d6: add rsi, r11
    rsi = v7113;

    // 0x140d8c5d9: imul rsi, r8
    rsi = v7115;

    // 0x140d8c5e1: mov rax, qword ptr [rbp - 0x38]
    rax = v6194;

    // 0x140d8c5e5: or rdi, rax
    rdi = v7098;

    // 0x140d8c5e8: mov r10, qword ptr [rbp - 0x60]
    r10 = v6112;

    // 0x140d8c5ec: or rdi, r10
    rdi = t79;

    // 0x140d8c5ff: imul rsi, r10
    rsi = t80;

    // 0x140d8c603: mov r8, rsi
    r8 = v7174;

    // 0x140d8c606: or r10, rax
    r10 = v7147;

    // 0x140d8c609: imul r13, r10
    r13 = t81;

    // 0x140d8c60d: sub rcx, r13
    rcx = t82;

    // 0x140d8c61a: add rax, rcx
    rax = t83;

    // 0x140d8c61d: sub r12, rdx
    r12 = t84;

    // 0x140d8c620: lea rcx, [rdx + r13]
    rcx = t85;

    // 0x140d8c624: sub r12, r13
    r12 = t86;

    // 0x140d8c627: mov r9, qword ptr [rbp - 0x40]
    r9 = v6395;

    // 0x140d8c62f: add rcx, rax
    rcx = v7217;

    // 0x140d8c632: sub r12, rax
    r12 = v7219;

    // 0x140d8c63f: add rax, r12
    rax = t87;

    // 0x140d8c646: add rax, rcx
    rax = v7233;

    // 0x140d8c649: mov r13, qword ptr [rbp - 0xf0]
    r13 = v2673;

    // 0x140d8c650: mov rcx, qword ptr [rbp - 8]
    rcx = v6847;

    // 0x140d8c669: mov rdx, qword ptr [rbp - 0x108]
    rdx = v2946;

    // 0x140d8c670: sub rax, rdx
    rax = t88;

    // 0x140d8c67d: add rcx, rax
    rcx = t89;

    // 0x140d8c680: imul rcx, r10
    rcx = t90;

    // 0x140d8c684: add rcx, rdx
    rcx = t91;

    // 0x140d8c691: mov r12, qword ptr [rbp - 0x100]
    r12 = v3105;

    // 0x140d8c698: imul rax, r12
    rax = t92;

    // 0x140d8c69c: sub r12, rcx
    r12 = t93;

    // 0x140d8c6a3: sub rax, rcx
    rax = t94;

    // 0x140d8c6a6: sub rax, r12
    rax = v7358;

    // 0x140d8c6a9: add r12, rcx
    r12 = v7330;

    // 0x140d8c6b0: add r12, rax
    r12 = v7374;

    // 0x140d8c6c4: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3064;

    // 0x140d8c6cb: sub rax, rdx
    rax = t95;

    // 0x140d8c6d8: add rcx, rax
    rcx = t96;

    // 0x140d8c6df: add rcx, rdx
    rcx = v7414;

    // 0x140d8c6ec: sub rax, rcx
    rax = t97;

    // 0x140d8c6f3: add rax, rcx
    rax = v7438;

    // 0x140d8c707: imul rax, rdi
    rax = t98;

    // 0x140d8c715: add rcx, rax
    rcx = t99;

    // 0x140d8c731: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3079;

    // 0x140d8c740: add rax, rcx
    rax = v7512;

    // 0x140d8c754: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3092;

    // 0x140d8c763: mov rdi, rbx
    rdi = v7089;

    // 0x140d8c766: add rax, rcx
    rax = v7543;

    // 0x140d8c770: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2880;

    // 0x140d8c781: mov r12, qword ptr [rbp - 0x128]
    r12 = v3131;

    // 0x140d8c788: mov rcx, r12
    rcx = v7600;

    // 0x140d8c78b: and rcx, 0xffffffffffffff00
    rcx = t100;

    // 0x140d8c795: or rax, rcx
    rax = t101;

    // 0x140d8c798: sub r12, rax
    r12 = t102;

    // 0x140d8c79b: imul r12, qword ptr [rbp - 0x98]
    r12 = v7620;

    // 0x140d8c7a3: add r12, rax
    r12 = t103;

    // 0x140d8c7a6: mov rax, qword ptr [rbp - 0x20]
    rax = v5453;

    // 0x140d8c7aa: sub rax, r12
    rax = t104;

    // 0x140d8c7ad: mov rcx, r12
    rcx = v7632;

    // 0x140d8c7b0: imul rax, r10
    rax = t105;

    // 0x140d8c7b4: mov rdx, rax
    rdx = v7652;

    // 0x140d8c7b7: sub r11, r8
    r11 = t106;

    // 0x140d8c7ba: mov rbx, r8
    rbx = v7178;

    // 0x140d8c7c7: add r10, r11
    r10 = t107;

    // 0x140d8c7cf: sub r11, r10
    r11 = v7658;

    // 0x140d8c7dc: add r15, r11
    r15 = t108;

    // 0x140d8c7e3: sub r11, r15
    r11 = v7682;

    // 0x140d8c7f0: add r12, r11
    r12 = t109;

    // 0x140d8c7f7: or rdi, r9
    rdi = v7227;

    // 0x140d8c7fa: mov rax, qword ptr [rbp - 0x130]
    rax = v3118;

    // 0x140d8c801: sub rax, rcx
    rax = t110;

    // 0x140d8c804: add rcx, rdx
    rcx = t111;

    // 0x140d8c807: sub rax, rdx
    rax = t112;

    // 0x140d8c80e: add rax, rcx
    rax = v7743;

    // 0x140d8c836: mov rdi, rsi
    rdi = v7576;

    // 0x140d8c8c6: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6730;

    // 0x140d8c8f2: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2792;

    // 0x140d8c95e: add rax, qword ptr [rbp - 0xc0]
    rax = v3051;

    // 0x140d8c965: add rax, qword ptr [rbp - 0xa0]
    rax = v8218;

    // 0x140d8c970: add rax, rbx
    rax = t113;

    // 0x140d8c973: add rax, r10
    rax = v8242;

    // 0x140d8c976: add rax, r15
    rax = v8250;

    // 0x140d8c979: add rax, r12
    rax = v8258;

    // 0x140d8c986: add rcx, rax
    rcx = t114;

    // 0x140d8c989: add rcx, qword ptr [rbp - 8]
    rcx = t115;

    // 0x140d8c98d: mov r12, r13
    r12 = v7271;

    // 0x140d8c997: pop rbp
    rbp = v2057;

    // 0x141a5498c: mov rbp, rsp
    rbp = v8307;

    // 0x141a54996: mov rax, qword ptr [r12]
    rax = v7273;

    // 0x141a549a1: mov rax, qword ptr [r12 + 8]
    rax = v7263;

    // 0x141a549aa: mov rax, qword ptr [r12 + 0x30]
    rax = v7386;

    // 0x141a549b3: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141a549c2: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x141a54a14: mov rsi, rax
    rsi = v8381;

    // 0x141a54a17: sub rsi, r8
    rsi = t116;

    // 0x141a54a1a: add rcx, rsi
    rcx = t117;

    // 0x141a54a27: add rdx, rcx
    rdx = t118;

    // 0x141a54a2a: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x141a54a32: imul rdx, r15
    rdx = v8465;

    // 0x141a54a36: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141a54a45: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v7495;

    // 0x141a54a54: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141a54a63: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141a54a72: mov rcx, qword ptr [r12 + 0x170]
    rcx = v7763;

    // 0x141a54abc: mov r9, rdx
    r9 = v8583;

    // 0x141a54ace: mov r10, r9
    r10 = v8622;

    // 0x141a54ad5: or rdi, r10
    rdi = v8589;

    // 0x141a54b04: add rdi, r9
    rdi = v8695;

    // 0x141a54b14: add r9, rsi
    r9 = t119;

    // 0x141a54b21: add r10, r9
    r10 = t120;

    // 0x141a54b24: imul rdi, r15
    rdi = v8703;

    // 0x141a54b2d: imul r10, r15
    r10 = v8730;

    // 0x141a54b43: add rdi, rsi
    rdi = t121;

    // 0x141a54b50: add r9, rdi
    r9 = t122;

    // 0x141a54b6d: imul r9, r15
    r9 = v8772;

    // 0x141a54b82: add rdi, rsi
    rdi = t123;

    // 0x141a54b8f: add rsi, rdi
    rsi = t124;

    // 0x141a54b92: imul rsi, r15
    rsi = v8833;

    // 0x141a54b96: mov r13, r15
    r13 = v8432;

    // 0x141a54ba8: mov r9, r8
    r9 = v8443;

    // 0x141a54c0b: mov r15, r9
    r15 = v8864;

    // 0x141a54c0e: mov rdi, r8
    rdi = v8952;

    // 0x141a54c11: imul rdi, r10
    rdi = v8965;

    // 0x141a54c15: add r11, rax
    r11 = t125;

    // 0x141a54c25: add r9, r11
    r9 = t126;

    // 0x141a54c28: sub r9, rdi
    r9 = t127;

    // 0x141a54c35: add rbx, r9
    rbx = t128;

    // 0x141a54c3b: imul rbx, r13
    rbx = v9010;

    // 0x141a54c4d: mov rdi, r8
    rdi = v9041;

    // 0x141a54c65: mov r9, rdi
    r9 = v9089;

    // 0x141a54c6c: or rbx, r9
    rbx = v9045;

    // 0x141a54c6f: mov r9, r8
    r9 = v9041;

    // 0x141a54c93: add rbx, rcx
    rbx = v9162;

    // 0x141a54cc4: add rax, r10
    rax = t129;

    // 0x141a54cc7: neg rax
    rax = t130;

    // 0x141a54cca: lea rcx, [rax + rbp]
    rcx = t131;

    // 0x141a54cce: add rcx, -0x158
    rcx = t132;

    // 0x141a54cdf: add r8, rcx
    r8 = t133;

    // 0x141a54ce2: imul rbx, r13
    rbx = v9170;

    // 0x141a54cf5: mov r15, rax
    r15 = v9265;

    // 0x141a54cf8: xor r15, rbx
    r15 = v9267;

    // 0x141a54cff: mov rdx, r15
    rdx = v9278;

    // 0x141a54d11: mov r14, r15
    r14 = v9278;

    // 0x141a54d36: mov r12, rax
    r12 = v9265;

    // 0x141a54d39: xor r12, r15
    r12 = v9339;

    // 0x141a54d40: mov rdx, r12
    rdx = v9361;

    // 0x141a54d47: mov rbx, r12
    rbx = v9361;

    // 0x141a54d51: shr rbx, cl
    rbx = v9378;

    // 0x141a54d75: mov r12, rax
    r12 = v9265;

    // 0x141a54d7f: xor r12, r14
    r12 = v9421;

    // 0x141a54d86: mov rdx, r12
    rdx = v9443;

    // 0x141a54d8d: mov r13, r12
    r13 = v9443;

    // 0x141a54db9: imul r9, qword ptr [rbp - 0x10]
    r9 = v9197;

    // 0x141a54dd2: xor rax, r15
    rax = v9538;

    // 0x141a54dd9: mov rdx, rax
    rdx = v9547;

    // 0x141a54de0: mov r13, rax
    r13 = v9547;

    // 0x141a54e0f: add r10, r11
    r10 = t134;

    // 0x141a54e12: sub r10, rdi
    r10 = t135;

    // 0x141a54e15: sub r10, r9
    r10 = t136;

    // 0x141a54e22: add rcx, r10
    rcx = t137;

    // 0x141a54e29: mov r10, rax
    r10 = v9612;

    // 0x141a54e30: add rcx, r8
    rcx = v9645;

    // 0x141a54e3d: mov r11, qword ptr [rbp - 0x18]
    r11 = v8845;

    // 0x141a54e41: imul rcx, r11
    rcx = v9670;

    // 0x141a54e45: add rdi, rcx
    rdi = t138;

    // 0x141a54e60: mov r8, qword ptr [rbp - 0x48]
    r8 = v8383;

    // 0x141a54e67: mov rsi, qword ptr [rbp - 0x80]
    rsi = v8473;

    // 0x141a54e89: mov rcx, rsi
    rcx = v9723;

    // 0x141a54eaa: add rax, rdx
    rax = v9783;

    // 0x141a54ead: mov r12, rax
    r12 = v9795;

    // 0x141a54ec7: mov r10, r14
    r10 = v9710;

    // 0x141a54eca: xor r10, rdi
    r10 = v9814;

    // 0x141a54ed1: mov rsi, r10
    rsi = v9825;

    // 0x141a54edb: mov rbx, r8
    rbx = v9714;

    // 0x141a54ee4: mov r9, r10
    r9 = v9825;

    // 0x141a54f1a: mov r10, r14
    r10 = v9710;

    // 0x141a54f1d: xor r10, rax
    r10 = v9917;

    // 0x141a54f24: mov rsi, r10
    rsi = v9928;

    // 0x141a54f2b: mov rdi, r10
    rdi = v9928;

    // 0x141a54f59: mov r10, r14
    r10 = v9710;

    // 0x141a54f5c: mov r8, r14
    r8 = v9710;

    // 0x141a54f5f: xor r10, r9
    r10 = v9989;

    // 0x141a54f66: mov rsi, r10
    rsi = v10002;

    // 0x141a54f6d: mov r14, r10
    r14 = v10002;

    // 0x141a54f9b: mov r14, r8
    r14 = v9993;

    // 0x141a54fa5: xor r14, r9
    r14 = v10062;

    // 0x141a54fac: mov rsi, r14
    rsi = v10084;

    // 0x141a54fb3: mov r15, r14
    r15 = v10084;

    // 0x141a54fd7: imul r12, r11
    r12 = v9803;

    // 0x141a54ff3: mov r14, r8
    r14 = v9993;

    // 0x141a54ff6: xor r14, r10
    r14 = v10175;

    // 0x141a54ffd: mov rsi, r14
    rsi = v10186;

    // 0x141a55004: mov r15, r14
    r15 = v10186;

    // 0x141a55039: mov r15, qword ptr [rbp - 0xc0]
    r15 = v8570;

    // 0x141a55040: mov r14, r15
    r14 = v10258;

    // 0x141a5504a: mov rsi, r14
    rsi = v10269;

    // 0x141a55059: mov rdi, r14
    rdi = v10269;

    // 0x141a55063: shr rdi, cl
    rdi = v10303;

    // 0x141a5507e: mov r10, r15
    r10 = v10258;

    // 0x141a55088: mov rsi, r10
    rsi = v10352;

    // 0x141a5508f: mov rax, r10
    rax = v10352;

    // 0x141a550a5: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8952;

    // 0x141a550bc: sub r14, r8
    r14 = v10418;

    // 0x141a550cd: imul r14, rcx
    r14 = v10439;

    // 0x141a550f7: mov r10, r15
    r10 = v10258;

    // 0x141a550fa: mov r11, r15
    r11 = v10258;

    // 0x141a55104: mov rsi, r10
    rsi = v10500;

    // 0x141a5510b: mov r15, r10
    r15 = v10500;

    // 0x141a5514d: mov r10, r11
    r10 = v10491;

    // 0x141a55157: mov rsi, r10
    rsi = v10600;

    // 0x141a5515e: mov r15, r10
    r15 = v10600;

    // 0x141a551ae: mov r9, r11
    r9 = v10491;

    // 0x141a551b8: mov rsi, r9
    rsi = v10723;

    // 0x141a551bf: mov r10, r9
    r10 = v10723;

    // 0x141a551dd: lea r13, [r8 + r14]
    r13 = v10447;

    // 0x141a551e1: mov rax, r10
    rax = v10767;

    // 0x141a551f4: mov rdi, rcx
    rdi = v10799;

    // 0x141a55201: mov r8, qword ptr [rbp - 0x40]
    r8 = v8355;

    // 0x141a55205: mov r10, r8
    r10 = v10811;

    // 0x141a55208: xor r10, r9
    r10 = t139;

    // 0x141a5520b: imul r10, r9
    r10 = t140;

    // 0x141a5520f: mov rsi, r10
    rsi = v10822;

    // 0x141a55212: shr rsi, 0x3c
    rsi = t141;

    // 0x141a55216: mov rax, r10
    rax = v10822;

    // 0x141a5521b: shr rax, cl
    rax = t142;

    // 0x141a5521e: mov ecx, esi
    rcx = t143;

    // 0x141a55220: shr rax, cl
    rax = t144;

    // 0x141a55223: xor rax, r10
    rax = t145;

    // 0x141a55226: imul rax, r9
    rax = t146;

    // 0x141a55234: mov r10, r8
    r10 = v10811;

    // 0x141a55237: xor r10, r9
    r10 = t147;

    // 0x141a5523a: imul r10, r9
    r10 = t148;

    // 0x141a5523e: mov rsi, r10
    rsi = v10878;

    // 0x141a55241: shr rsi, 0x3c
    rsi = t149;

    // 0x141a55245: mov r15, r10
    r15 = v10878;

    // 0x141a5524a: shr r15, cl
    r15 = t150;

    // 0x141a5524d: mov ecx, esi
    rcx = t151;

    // 0x141a5524f: shr r15, cl
    r15 = t152;

    // 0x141a55252: xor r15, r10
    r15 = t153;

    // 0x141a55255: imul r15, r9
    r15 = t154;

    // 0x141a55259: xor r15, rax
    r15 = t155;

    // 0x141a55266: xor r9, r15
    r9 = t156;

    // 0x141a55273: mov r15, r8
    r15 = v10811;

    // 0x141a55276: xor r15, r10
    r15 = t157;

    // 0x141a55279: imul r15, r10
    r15 = t158;

    // 0x141a5527d: mov rsi, r15
    rsi = v10950;

    // 0x141a55280: shr rsi, 0x3c
    rsi = t159;

    // 0x141a55284: mov r12, r15
    r12 = v10950;

    // 0x141a55289: shr r12, cl
    r12 = t160;

    // 0x141a5528c: mov ecx, esi
    rcx = t161;

    // 0x141a5528e: shr r12, cl
    r12 = t162;

    // 0x141a55291: xor r12, r15
    r12 = t163;

    // 0x141a55294: imul r12, r10
    r12 = t164;

    // 0x141a55298: xor r12, rax
    r12 = t165;

    // 0x141a552a5: xor rcx, r12
    rcx = t166;

    // 0x141a552a8: mov r12, rdi
    r12 = v10807;

    // 0x141a552b3: or rcx, r9
    rcx = t167;

    // 0x141a552b6: sete r9b
    r9 = t168;

    // 0x141a552ba: and r9b, byte ptr [rbp - 0x10]
    r9 = t169;

    // 0x141a552c8: mov r11, r8
    r11 = v10811;

    // 0x141a552cb: xor r11, r10
    r11 = t170;

    // 0x141a552ce: imul r11, r10
    r11 = t171;

    // 0x141a552d2: mov rsi, r11
    rsi = v11055;

    // 0x141a552d5: shr rsi, 0x3c
    rsi = t172;

    // 0x141a552d9: mov r15, r11
    r15 = v11055;

    // 0x141a552de: shr r15, cl
    r15 = t173;

    // 0x141a552e1: mov ecx, esi
    rcx = t174;

    // 0x141a552e3: shr r15, cl
    r15 = t175;

    // 0x141a552e6: xor r15, r11
    r15 = t176;

    // 0x141a552e9: imul r15, r10
    r15 = t177;

    // 0x141a552ed: xor r15, rax
    r15 = t178;

    // 0x141a55302: sete sil
    rsi = t179;

    // 0x141a55306: movzx ecx, r9b
    rcx = t180;

    // 0x141a5530a: and esi, ecx
    rsi = t181;

    // 0x141a5530c: mov rdi, rsi
    rdi = v11126;

    // 0x141a5531d: mov r10, r8
    r10 = v10811;

    // 0x141a55320: xor r10, r9
    r10 = t182;

    // 0x141a55323: imul r10, r9
    r10 = t183;

    // 0x141a55327: mov rsi, r10
    rsi = v11157;

    // 0x141a5532a: shr rsi, 0x3c
    rsi = t184;

    // 0x141a5532e: mov r8, r10
    r8 = v11157;

    // 0x141a55333: shr r8, cl
    r8 = t185;

    // 0x141a55336: mov ecx, esi
    rcx = t186;

    // 0x141a55338: shr r8, cl
    r8 = t187;

    // 0x141a5533b: xor r8, r10
    r8 = t188;

    // 0x141a5533e: imul r8, r9
    r8 = t189;

    // 0x141a55342: xor r8, rax
    r8 = t190;

    // 0x141a5534c: add r13, r12
    r13 = v10785;

    // 0x141a5534f: mov rax, r8
    rax = v11202;

    // 0x141a55352: sub rax, r13
    rax = t191;

    // 0x141a5535f: add r11, rax
    r11 = t192;

    // 0x141a55362: imul r11, rdi
    r11 = t193;

    // 0x141a55377: sub r9, r11
    r9 = t194;

    // 0x141a55384: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v9265;

    // 0x141a5538b: xor rsi, rax
    rsi = v11281;

    // 0x141a55392: mov rdx, rsi
    rdx = v11292;

    // 0x141a55399: mov rdi, rsi
    rdi = v11292;

    // 0x141a5539c: mov r8b, byte ptr [rbp - 1]
    r8 = t195;

    // 0x141a553a0: mov ecx, r8d
    rcx = t196;

    // 0x141a553bd: mov r10, qword ptr [rbp - 0x18]
    r10 = v8845;

    // 0x141a553ce: imul r9, rax
    r9 = v11273;

    // 0x141a553d6: mov rcx, rdi
    rcx = v11339;

    // 0x141a553dc: sub rcx, r11
    rcx = t197;

    // 0x141a553df: sub rcx, r9
    rcx = t198;

    // 0x141a553ec: add r13, rcx
    r13 = t199;

    // 0x141a553f9: mov r12, qword ptr [rbp - 0xb0]
    r12 = v8492;

    // 0x141a55400: mov rbx, r12
    rbx = v11434;

    // 0x141a55403: xor rbx, rsi
    rbx = v11432;

    // 0x141a5540a: mov rdx, rbx
    rdx = v11445;

    // 0x141a55411: mov r9, rbx
    r9 = v11445;

    // 0x141a55414: mov ecx, r8d
    rcx = t200;

    // 0x141a55417: mov edi, r8d
    rdi = t201;

    // 0x141a55433: mov r15, r12
    r15 = v11434;

    // 0x141a55436: xor r15, rbx
    r15 = v11493;

    // 0x141a5543d: mov rdx, r15
    rdx = v11504;

    // 0x141a55444: mov rsi, r15
    rsi = v11504;

    // 0x141a55447: mov ecx, r8d
    rcx = t202;

    // 0x141a55459: mov rax, qword ptr [rbp - 0x28]
    rax = v9612;

    // 0x141a5545d: mov r8, r10
    r8 = v11357;

    // 0x141a5548a: mov rax, r12
    rax = v11434;

    // 0x141a5548d: mov r15, r12
    r15 = v11434;

    // 0x141a55490: xor r15, r9
    r15 = v11601;

    // 0x141a55497: mov rdx, r15
    rdx = v11614;

    // 0x141a5549e: mov r12, r15
    r12 = v11614;

    // 0x141a554a1: mov ecx, edi
    rcx = t201;

    // 0x141a554a3: mov r10d, edi
    r10 = t201;

    // 0x141a554d9: mov r15, rax
    r15 = v11603;

    // 0x141a554dc: mov rdi, rax
    rdi = v11603;

    // 0x141a554df: xor r15, r9
    r15 = v11693;

    // 0x141a554e6: mov rdx, r15
    rdx = v11706;

    // 0x141a554ed: mov r12, r15
    r12 = v11706;

    // 0x141a554f0: mov ecx, r10d
    rcx = t201;

    // 0x141a55502: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9887;

    // 0x141a55506: mov rdx, qword ptr [rbp - 0x70]
    rdx = v10144;

    // 0x141a55534: xor rdi, r9
    rdi = v11793;

    // 0x141a5553b: mov rdx, rdi
    rdx = v11802;

    // 0x141a55542: mov r12, rdi
    r12 = v11802;

    // 0x141a55545: mov ecx, r10d
    rcx = t201;

    // 0x141a55563: sub r12, r11
    r12 = t203;

    // 0x141a55566: mov rdi, qword ptr [rbp - 0x58]
    rdi = v11381;

    // 0x141a5556a: sub r12, rdi
    r12 = t204;

    // 0x141a5556d: sub r12, r13
    r12 = v11885;

    // 0x141a5557a: add rcx, r12
    rcx = t205;

    // 0x141a5557d: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v8329;

    // 0x141a55584: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v10326;

    // 0x141a5558b: add rdx, rsi
    rdx = v11911;

    // 0x141a55592: add r14, rdx
    r14 = t206;

    // 0x141a55595: add r14, qword ptr [rbp - 0x68]
    r14 = v11934;

    // 0x141a55599: add r14, r11
    r14 = t207;

    // 0x141a5559c: add r14, rdi
    r14 = t208;

    // 0x141a5559f: add r14, r13
    r14 = v11958;

    // 0x141a555ac: add rdx, r14
    rdx = t209;

    // 0x141a555af: mov rdi, rax
    rdi = v11842;

    // 0x141a555ba: add rdx, rcx
    rdx = v11976;

    // 0x141a555c1: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8383;

    // 0x141a555c9: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v9993;

    // 0x141a555d0: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8342;

    // 0x141a555d4: sub rdx, rsi
    rdx = v12028;

    // 0x141a555df: mov r8, qword ptr [rbp - 0x28]
    r8 = v11553;

    // 0x141a555e3: or r8, rdi
    r8 = v11984;

    // 0x141a555e6: mov rax, qword ptr [rbp - 0x88]
    rax = v8402;

    // 0x141a555ed: or rax, r9
    rax = v12040;

    // 0x141a555f4: or rax, r8
    rax = v12049;

    // 0x141a555ff: mov rdi, rax
    rdi = v12094;

    // 0x141a5560f: mov rbx, rcx
    rbx = v12020;

    // 0x141a55612: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8355;

    // 0x141a55616: sub rdx, rax
    rdx = t210;

    // 0x141a55623: add rcx, rdx
    rcx = t211;

    // 0x141a55626: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8922;

    // 0x141a5562a: or rdx, r9
    rdx = v12040;

    // 0x141a5562d: mov r12, qword ptr [rbp - 0x20]
    r12 = v11368;

    // 0x141a55631: or rdx, r12
    rdx = v12140;

    // 0x141a55634: or rdx, qword ptr [rbp - 0x10]
    rdx = t212;

    // 0x141a55638: or rdx, qword ptr [rbp - 0x78]
    rdx = v12149;

    // 0x141a5563c: or rdx, r8
    rdx = v12156;

    // 0x141a5563f: imul rdx, rcx
    rdx = t213;

    // 0x141a55650: add rcx, rdx
    rcx = t214;

    // 0x141a55657: add rdi, rsi
    rdi = v12026;

    // 0x141a55661: mov r11, qword ptr [rbp - 0xa8]
    r11 = v9265;

    // 0x141a55708: mov r14, qword ptr [rbp - 0x90]
    r14 = v8368;

    // 0x141a5570f: sub rax, r14
    rax = t215;

    // 0x141a5571c: mov rbx, r11
    rbx = v12222;

    // 0x141a5571f: xor rbx, rdi
    rbx = v12475;

    // 0x141a55726: mov rdx, rbx
    rdx = v12486;

    // 0x141a5572d: mov r15, rbx
    r15 = v12486;

    // 0x141a55748: add r9, rax
    r9 = t216;

    // 0x141a55752: mov rdi, r15
    rdi = v12538;

    // 0x141a55763: mov rbx, r11
    rbx = v12222;

    // 0x141a55766: xor rbx, rax
    rbx = v12555;

    // 0x141a5576d: mov rdx, rbx
    rdx = v12566;

    // 0x141a55774: mov r15, rbx
    r15 = v12566;

    // 0x141a55790: add r9, r13
    r9 = t217;

    // 0x141a55793: imul r9, r12
    r9 = v12619;

    // 0x141a55797: add r14, r9
    r14 = t218;

    // 0x141a557a1: mov r14, rdi
    r14 = v12542;

    // 0x141a55825: mov r11, qword ptr [rbp - 0x128]
    r11 = v8292;

    // 0x141a5582c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v12001;

    // 0x141a55833: mov rsi, qword ptr [rbp - 0x88]
    rsi = v12203;

    // 0x141a5583e: mov rsi, qword ptr [rbp - 0x60]
    rsi = v12184;

    // 0x141a5584d: sete sil
    rsi = t219;

    // 0x141a55851: and sil, dl
    rsi = t219;

    // 0x141a55854: or sil, bl
    rsi = t219;

    // 0x141a55857: xor sil, cl
    rsi = t220;

    // 0x141a55893: mov rdx, qword ptr [rbp - 0x90]
    rdx = v12631;

    // 0x141a5589a: sub rcx, rdx
    rcx = t221;

    // 0x141a558a7: add rax, rcx
    rax = t222;

    // 0x141a558af: add rdx, rax
    rdx = v13007;

    // 0x141a558b2: add rax, r9
    rax = v12627;

    // 0x141a558b5: neg rax
    rax = t223;

    // 0x141a558b8: mov r12, qword ptr [rbp - 0x38]
    r12 = v11842;

    // 0x141a558c0: add rax, rdx
    rax = v13031;

    // 0x141a558ca: mov r9, qword ptr [rbp - 0x20]
    r9 = v11368;

    // 0x141a558ce: mov rax, r9
    rax = v13080;

    // 0x141a558d8: mov r8, qword ptr [rbp - 0x10]
    r8 = v11126;

    // 0x141a558dc: or rax, r8
    rax = t224;

    // 0x141a558df: or rax, qword ptr [rbp - 0x78]
    rax = v13093;

    // 0x141a558e3: mov rdi, qword ptr [rbp - 0x30]
    rdi = v12049;

    // 0x141a558e7: or rax, rdi
    rax = v13100;

    // 0x141a558fc: imul rcx, rax
    rcx = t225;

    // 0x141a55900: add rcx, qword ptr [rbp - 0xd0]
    rcx = t226;

    // 0x141a5590e: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v10675;

    // 0x141a5591c: mov rbx, qword ptr [rbp - 0x108]
    rbx = v10567;

    // 0x141a55930: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v8557;

    // 0x141a55949: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8492;

    // 0x141a55950: add rsi, rdx
    rsi = v13180;

    // 0x141a55953: mov r14, qword ptr [rbp - 0x50]
    r14 = v8922;

    // 0x141a55957: or r14, r8
    r14 = v13091;

    // 0x141a5595e: mov r10, rbx
    r10 = v13163;

    // 0x141a55961: or r10, r14
    r10 = t227;

    // 0x141a55964: imul r10, rsi
    r10 = t228;

    // 0x141a55968: add rcx, r10
    rcx = t229;

    // 0x141a5596b: mov r8, qword ptr [rbp - 0x130]
    r8 = v9041;

    // 0x141a55972: add rdx, r8
    rdx = v13180;

    // 0x141a55975: sub rdx, r10
    rdx = t230;

    // 0x141a55978: sub rsi, r10
    rsi = t231;

    // 0x141a5597b: imul rdx, r9
    rdx = v13245;

    // 0x141a5597f: mov r14, r9
    r14 = v13080;

    // 0x141a55982: add rcx, rdx
    rcx = t232;

    // 0x141a55985: sub rsi, rdx
    rsi = t233;

    // 0x141a5598c: add rsi, rcx
    rsi = v13267;

    // 0x141a55996: mov rcx, qword ptr [rbp - 0x138]
    rcx = v8505;

    // 0x141a5599d: sub rcx, r8
    rcx = v13306;

    // 0x141a559a0: imul rcx, rax
    rcx = t234;

    // 0x141a559a4: add rcx, r8
    rcx = v13316;

    // 0x141a559bc: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8383;

    // 0x141a559e5: mov r8, qword ptr [rbp - 0x140]
    r8 = v8518;

    // 0x141a559ec: mov rsi, r8
    rsi = v13392;

    // 0x141a559ef: and rsi, 0xffffffffffffff00
    rsi = t235;

    // 0x141a55a02: or rdi, rsi
    rdi = t236;

    // 0x141a55a05: sub rsi, r8
    rsi = t237;

    // 0x141a55a08: mov r9, r8
    r9 = v13392;

    // 0x141a55a0f: add rsi, r8
    rsi = t238;

    // 0x141a55a1c: imul r8, rdi
    r8 = t239;

    // 0x141a55a20: imul rsi, r14
    rsi = v13439;

    // 0x141a55a24: mov rdi, r9
    rdi = v13435;

    // 0x141a55a27: add rdi, rsi
    rdi = t240;

    // 0x141a55a2a: sub r8, rdi
    r8 = t241;

    // 0x141a55a2d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11553;

    // 0x141a55a35: add rdi, r8
    rdi = v13459;

    // 0x141a55a38: add r8, rsi
    r8 = v13453;

    // 0x141a55a3b: neg r8
    r8 = t242;

    // 0x141a55a42: add r8, rdi
    r8 = v13481;

    // 0x141a55a4c: mov r12, qword ptr [rbp - 0x78]
    r12 = v10694;

    // 0x141a55a50: mov rsi, qword ptr [rbp - 0x68]
    rsi = v12040;

    // 0x141a55a54: or rsi, r12
    rsi = v13528;

    // 0x141a55a57: or rsi, qword ptr [rbp - 0x50]
    rsi = v13196;

    // 0x141a55a5b: mov r9, qword ptr [rbp - 0x148]
    r9 = v8544;

    // 0x141a55a62: mov rdi, qword ptr [rbp - 0x150]
    rdi = v8531;

    // 0x141a55a69: sub rdi, r9
    rdi = t243;

    // 0x141a55a6c: imul rsi, rdi
    rsi = t244;

    // 0x141a55a70: sub rdi, rsi
    rdi = t245;

    // 0x141a55a73: add rsi, r9
    rsi = t246;

    // 0x141a55a76: sub r13, rsi
    r13 = t247;

    // 0x141a55a79: imul r13, r14
    r13 = v13578;

    // 0x141a55a7d: add rsi, r13
    rsi = t248;

    // 0x141a55a80: sub rdi, r13
    rdi = t249;

    // 0x141a55a88: add rdi, rsi
    rdi = v13590;

    // 0x141a55a96: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v9993;

    // 0x141a55a9d: sub rax, rdi
    rax = v13629;

    // 0x141a55aad: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v10400;

    // 0x141a55ab4: imul rsi, rbx
    rsi = v13649;

    // 0x141a55ab8: add rsi, rdi
    rsi = v13659;

    // 0x141a55acc: mov r8, qword ptr [rbp - 0xe8]
    r8 = v8329;

    // 0x141a55ad3: mov rdi, r8
    rdi = v13681;

    // 0x141a55ad6: sub rdi, rsi
    rdi = t250;

    // 0x141a55ad9: add rax, rdi
    rax = t251;

    // 0x141a55adc: add rdi, qword ptr [rbp - 0x100]
    rdi = t252;

    // 0x141a55ae7: mov r14, r12
    r14 = v13528;

    // 0x141a55aed: add rsi, rax
    rsi = v13663;

    // 0x141a55af0: sub r9, rax
    r9 = v13715;

    // 0x141a55af3: sub rdi, rax
    rdi = v13701;

    // 0x141a55af6: mov r15, qword ptr [rbp - 0x10]
    r15 = v11126;

    // 0x141a55afa: imul r9, r15
    r9 = t253;

    // 0x141a55afe: add rsi, r9
    rsi = t254;

    // 0x141a55b01: sub rdi, r9
    rdi = t255;

    // 0x141a55b0e: add rax, rdi
    rax = t256;

    // 0x141a55b15: mov r12, rcx
    r12 = v13475;

    // 0x141a55b18: add rax, rsi
    rax = v13753;

    // 0x141a55b22: mov r9, qword ptr [rbp - 0xe0]
    r9 = v8479;

    // 0x141a55b3c: imul rax, rbx
    rax = v13824;

    // 0x141a55b40: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8557;

    // 0x141a55b4d: mov rdi, rdx
    rdi = v13846;

    // 0x141a55b6d: imul rdx, r15
    rdx = t257;

    // 0x141a55b71: add rcx, rdx
    rcx = t258;

    // 0x141a55b80: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v10326;

    // 0x141a55b87: sub rax, rcx
    rax = v13907;

    // 0x141a55b8a: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v8570;

    // 0x141a55b91: sub rdi, rcx
    rdi = v13919;

    // 0x141a55b9e: add rcx, r8
    rcx = t259;

    // 0x141a55ba1: lea rdx, [r9 + r8]
    rdx = t260;

    // 0x141a55ba5: imul rax, rbx
    rax = v13911;

    // 0x141a55ba9: add rdx, rax
    rdx = t261;

    // 0x141a55bac: sub rdi, rdx
    rdi = t262;

    // 0x141a55bb9: add rdx, rdi
    rdx = t263;

    // 0x141a55bbc: mov rdi, qword ptr [rbp - 0x70]
    rdi = v11915;

    // 0x141a55bc0: add rdi, r9
    rdi = t264;

    // 0x141a55bc3: add rdi, rax
    rdi = t265;

    // 0x141a55bd0: add rax, rdi
    rax = t266;

    // 0x141a55bd3: imul rdx, r15
    rdx = t267;

    // 0x141a55bd7: add rax, rdx
    rax = t268;

    // 0x141a55be1: add rcx, qword ptr [rbp - 0x118]
    rcx = t269;

    // 0x141a55bf9: mov rdi, rbx
    rdi = v13657;

    // 0x141a55bfc: imul rax, rbx
    rax = v14041;

    // 0x141a55c0a: imul rdi, rcx
    rdi = v14049;

    // 0x141a55c1f: sub rdi, rcx
    rdi = v14051;

    // 0x141a55c2f: imul rdx, r15
    rdx = t270;

    // 0x141a55c33: sub rdi, rdx
    rdi = t271;

    // 0x141a55c40: add rsi, rdi
    rsi = t272;

    // 0x141a55c43: imul rsi, qword ptr [rbp - 0x20]
    rsi = v14101;

    // 0x141a55c48: sub rdi, rsi
    rdi = t273;

    // 0x141a55c4b: mov r10, rdi
    r10 = v14113;

    // 0x141a55c58: add rdi, r10
    rdi = t274;

    // 0x141a55c5f: sub r10, rdi
    r10 = v14121;

    // 0x141a55c6c: add r8, r10
    r8 = t275;

    // 0x141a55c77: add rax, rcx
    rax = v14159;

    // 0x141a55c7a: add rax, rdx
    rax = t276;

    // 0x141a55c7d: add rax, rsi
    rax = t277;

    // 0x141a55c80: add rax, rdi
    rax = v14183;

    // 0x141a55c83: add rax, r8
    rax = v14191;

    // 0x141a55c90: add rcx, rax
    rcx = t278;

    // 0x141a55c93: add rcx, qword ptr [rbp - 0x18]
    rcx = t279;

    // 0x141a55c97: mov r12, r11
    r12 = v12871;

    // 0x141a55ca1: pop rbp
    rbp = v8302;

    // 0x14042a09c: mov rsp, r12
    rsp = v14225;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12886;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12899;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v13061;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7460;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13287;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13320;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7522;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7555;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13509;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13610;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v14309;

    // 0x1401b0888: mov rdi, rcx
    rdi = v14253;

    // 0x1401b0895: mov rdx, rcx
    rdx = v14253;

    // 0x1401b089c: mov rbx, rdx
    rbx = v14383;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v14383;

    // 0x1401b08ad: xor rbx, rdx
    rbx = v14405;

    // 0x1401b08b4: xor rbx, rdi
    rbx = v14419;

    // 0x1401b08cf: xor rcx, rdi
    rcx = v14436;

    // 0x1401b08d2: xor rcx, rax
    rcx = v14438;

    // 0x1401b08ed: xor r8, rax
    r8 = v14458;

    // 0x1401b08fa: imul rax, rbx
    rax = 0x0;

    // 0x1401b0905: sub r9, rax
    r9 = v14473;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t280;
    *(uint8_t*)0x7fff001fee4e = t281;
    *(uint8_t*)0x7fff001fee4d = t282;
    *(uint8_t*)0x7fff001fee4c = t283;
    *(uint8_t*)0x7fff001fee4b = t284;
    *(uint8_t*)0x7fff001fee4a = t285;
    *(uint8_t*)0x7fff001fee49 = t286;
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
    *(uint8_t*)0x7fff001fee77 = t287;
    *(uint8_t*)0x7fff001fee76 = t288;
    *(uint8_t*)0x7fff001fee75 = t289;
    *(uint8_t*)0x7fff001fee74 = t290;
    *(uint8_t*)0x7fff001fee73 = t291;
    *(uint8_t*)0x7fff001fee72 = t292;
    *(uint8_t*)0x7fff001fee71 = t293;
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
    *(uint8_t*)0x7fff001fee97 = t294;
    *(uint8_t*)0x7fff001fee96 = t295;
    *(uint8_t*)0x7fff001fee95 = t296;
    *(uint8_t*)0x7fff001fee94 = t297;
    *(uint8_t*)0x7fff001fee93 = t298;
    *(uint8_t*)0x7fff001fee92 = t299;
    *(uint8_t*)0x7fff001fee91 = t300;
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
    *(uint8_t*)0x7fff001feecf = t301;
    *(uint8_t*)0x7fff001feece = t302;
    *(uint8_t*)0x7fff001feecd = t303;
    *(uint8_t*)0x7fff001feecc = t304;
    *(uint8_t*)0x7fff001feecb = t305;
    *(uint8_t*)0x7fff001feeca = t306;
    *(uint8_t*)0x7fff001feec9 = t307;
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
    *(uint8_t*)0x7fff001fee27 = t308;
    *(uint8_t*)0x7fff001fee26 = t309;
    *(uint8_t*)0x7fff001fee25 = t310;
    *(uint8_t*)0x7fff001fee24 = t311;
    *(uint8_t*)0x7fff001fee23 = t312;
    *(uint8_t*)0x7fff001fee22 = t313;
    *(uint8_t*)0x7fff001fee21 = t314;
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
    *(uint8_t*)0x7fff001fef2f = t315;
    *(uint8_t*)0x7fff001fef2e = t316;
    *(uint8_t*)0x7fff001fef2d = t317;
    *(uint8_t*)0x7fff001fef2c = t318;
    *(uint8_t*)0x7fff001fef2b = t319;
    *(uint8_t*)0x7fff001fef2a = t320;
    *(uint8_t*)0x7fff001fef29 = t321;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t322;
    *(uint8_t*)0x7fff001fef3e = t323;
    *(uint8_t*)0x7fff001fef3d = t324;
    *(uint8_t*)0x7fff001fef3c = t325;
    *(uint8_t*)0x7fff001fef3b = t326;
    *(uint8_t*)0x7fff001fef3a = t327;
    *(uint8_t*)0x7fff001fef39 = t328;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t329;
    *(uint8_t*)0x7fff001fef46 = t330;
    *(uint8_t*)0x7fff001fef45 = t331;
    *(uint8_t*)0x7fff001fef44 = t332;
    *(uint8_t*)0x7fff001fef43 = t333;
    *(uint8_t*)0x7fff001fef42 = t334;
    *(uint8_t*)0x7fff001fef41 = t335;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t336;
    *(uint8_t*)0x7fff001fef66 = t337;
    *(uint8_t*)0x7fff001fef65 = t338;
    *(uint8_t*)0x7fff001fef64 = t339;
    *(uint8_t*)0x7fff001fef63 = t340;
    *(uint8_t*)0x7fff001fef62 = t341;
    *(uint8_t*)0x7fff001fef61 = t342;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t343;
    *(uint8_t*)0x7fff001fef96 = t344;
    *(uint8_t*)0x7fff001fef95 = t345;
    *(uint8_t*)0x7fff001fef94 = t346;
    *(uint8_t*)0x7fff001fef93 = t347;
    *(uint8_t*)0x7fff001fef92 = t348;
    *(uint8_t*)0x7fff001fef91 = t349;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t350;
    *(uint8_t*)0x7fff001fef9e = t351;
    *(uint8_t*)0x7fff001fef9d = t352;
    *(uint8_t*)0x7fff001fef9c = t353;
    *(uint8_t*)0x7fff001fef9b = t354;
    *(uint8_t*)0x7fff001fef9a = t355;
    *(uint8_t*)0x7fff001fef99 = t356;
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
    *(uint8_t*)0x7fff001fefb7 = t357;
    *(uint8_t*)0x7fff001fefb6 = t358;
    *(uint8_t*)0x7fff001fefb5 = t359;
    *(uint8_t*)0x7fff001fefb4 = t360;
    *(uint8_t*)0x7fff001fefb3 = t361;
    *(uint8_t*)0x7fff001fefb2 = t362;
    *(uint8_t*)0x7fff001fefb1 = t363;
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

    // 0x14041228c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14244c383: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14244c394: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140d8b77f: push rbp
    *(uint8_t*)0x7fff001fee37 = t336;
    *(uint8_t*)0x7fff001fee36 = t337;
    *(uint8_t*)0x7fff001fee35 = t338;
    *(uint8_t*)0x7fff001fee34 = t339;
    *(uint8_t*)0x7fff001fee33 = t340;
    *(uint8_t*)0x7fff001fee32 = t341;
    *(uint8_t*)0x7fff001fee31 = t342;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d8b78e: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x140d8b79a: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t364;
    *(uint8_t*)0x7fff001fed96 = t365;
    *(uint8_t*)0x7fff001fed95 = t366;
    *(uint8_t*)0x7fff001fed94 = t367;
    *(uint8_t*)0x7fff001fed93 = t368;
    *(uint8_t*)0x7fff001fed92 = t369;
    *(uint8_t*)0x7fff001fed91 = t370;
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x140d8b7c2: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xb94ae9ca57f84022;

    // 0x140d8b7cb: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v2846;

    // 0x140d8b7e6: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x30876e81c94d767a;

    // 0x140d8b7ec: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v2880;

    // 0x140d8b7fd: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x30876e81c94d7679;

    // 0x140d8b810: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t371;
    *(uint8_t*)0x7fff001fedce = t372;
    *(uint8_t*)0x7fff001fedcd = t373;
    *(uint8_t*)0x7fff001fedcc = t374;
    *(uint8_t*)0x7fff001fedcb = t375;
    *(uint8_t*)0x7fff001fedca = t376;
    *(uint8_t*)0x7fff001fedc9 = t377;
    *(uint64_t*)0x7fff001fedc8 = v2909;

    // 0x140d8b829: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t378;
    *(uint8_t*)0x7fff001fed2e = t379;
    *(uint8_t*)0x7fff001fed2d = t380;
    *(uint8_t*)0x7fff001fed2c = t381;
    *(uint8_t*)0x7fff001fed2b = t382;
    *(uint8_t*)0x7fff001fed2a = t383;
    *(uint8_t*)0x7fff001fed29 = t384;
    *(uint64_t*)0x7fff001fed28 = v2946;

    // 0x140d8b836: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2966;

    // 0x140d8b841: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t385;
    *(uint8_t*)0x7fff001fee0e = t386;
    *(uint8_t*)0x7fff001fee0d = t387;
    *(uint8_t*)0x7fff001fee0c = t388;
    *(uint8_t*)0x7fff001fee0b = t389;
    *(uint8_t*)0x7fff001fee0a = t390;
    *(uint8_t*)0x7fff001fee09 = t391;
    *(uint64_t*)0x7fff001fee08 = v2861;

    // 0x140d8b84d: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3010;

    // 0x140d8b862: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t392;
    *(uint8_t*)0x7fff001fedb6 = t393;
    *(uint8_t*)0x7fff001fedb5 = t394;
    *(uint8_t*)0x7fff001fedb4 = t395;
    *(uint8_t*)0x7fff001fedb3 = t396;
    *(uint8_t*)0x7fff001fedb2 = t397;
    *(uint8_t*)0x7fff001fedb1 = t398;
    *(uint64_t*)0x7fff001fedb0 = v3025;

    // 0x140d8b86e: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3038;

    // 0x140d8b87d: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3051;

    // 0x140d8b88c: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t399;
    *(uint8_t*)0x7fff001fed26 = t400;
    *(uint8_t*)0x7fff001fed25 = t401;
    *(uint8_t*)0x7fff001fed24 = t402;
    *(uint8_t*)0x7fff001fed23 = t403;
    *(uint8_t*)0x7fff001fed22 = t404;
    *(uint8_t*)0x7fff001fed21 = t405;
    *(uint64_t*)0x7fff001fed20 = v3064;

    // 0x140d8b8a3: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v3079;

    // 0x140d8b8b2: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v3092;

    // 0x140d8b8c1: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t406;
    *(uint8_t*)0x7fff001fed36 = t407;
    *(uint8_t*)0x7fff001fed35 = t408;
    *(uint8_t*)0x7fff001fed34 = t409;
    *(uint8_t*)0x7fff001fed33 = t410;
    *(uint8_t*)0x7fff001fed32 = t411;
    *(uint8_t*)0x7fff001fed31 = t412;
    *(uint64_t*)0x7fff001fed30 = v3105;

    // 0x140d8b8d0: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t413;
    *(uint8_t*)0x7fff001fed06 = t414;
    *(uint8_t*)0x7fff001fed05 = t415;
    *(uint8_t*)0x7fff001fed04 = t416;
    *(uint8_t*)0x7fff001fed03 = t417;
    *(uint8_t*)0x7fff001fed02 = t418;
    *(uint8_t*)0x7fff001fed01 = t419;
    *(uint64_t*)0x7fff001fed00 = v3118;

    // 0x140d8b8df: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t420;
    *(uint8_t*)0x7fff001fed0e = t421;
    *(uint8_t*)0x7fff001fed0d = t422;
    *(uint8_t*)0x7fff001fed0c = t423;
    *(uint8_t*)0x7fff001fed0b = t424;
    *(uint8_t*)0x7fff001fed0a = t425;
    *(uint8_t*)0x7fff001fed09 = t426;
    *(uint64_t*)0x7fff001fed08 = v3131;

    // 0x140d8b8f0: mov dword ptr [rcx + rax], edx
    *(uint8_t*)0x40f = 0x0;
    *(uint8_t*)0x40e = 0x0;
    *(uint8_t*)0x40d = 0x0;
    *(uint8_t*)0x40c = 0x0;
    *(uint32_t*)0x40c = 0x0;

    // 0x140d8b8fd: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t427;
    *(uint8_t*)0x7fff001fee16 = t428;
    *(uint8_t*)0x7fff001fee15 = t429;
    *(uint8_t*)0x7fff001fee14 = t430;
    *(uint8_t*)0x7fff001fee13 = t431;
    *(uint8_t*)0x7fff001fee12 = t432;
    *(uint8_t*)0x7fff001fee11 = t433;
    *(uint64_t*)0x7fff001fee10 = v3155;

    // 0x140d8b90e: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x140d8b92b: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v3077;

    // 0x140d8b9c6: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3305;

    // 0x140d8b9f3: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v3367;

    // 0x140d8ba4c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xba99a0d83eebce6e;

    // 0x140d8ba5c: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v3567;

    // 0x140d8bae2: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3591;

    // 0x140d8bb19: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v3706;

    // 0x140d8bb6f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x864d2fe6404f5c12;

    // 0x140d8bb7c: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x140d8bbec: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3937;

    // 0x140d8bc09: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4091;

    // 0x140d8bcb7: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x140d8bcd0: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4334;

    // 0x140d8bd0f: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v4305;

    // 0x140d8bd25: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v4440;

    // 0x140d8bd64: movups xmmword ptr [rcx + r11], xmm0
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x140d8bd7f: cmp r12, rax
    *(bytes<0>*)<sym> = 0xdb1107f2bd7f8646;

    // 0x140d8bd85: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v4586;

    // 0x140d8bdc2: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4610;

    // 0x140d8bf5c: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v5121;

    // 0x140d8c069: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x58948d884b5a27ad;

    // 0x140d8c086: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5453;

    // 0x140d8c0c0: mov qword ptr [rcx + r10], rdx
    *(uint64_t*)0x7fff001fed60 = v5102;

    // 0x140d8c0c7: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v5525;

    // 0x140d8c0d5: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v5554;

    // 0x140d8c116: mov ecx, edx
    *(bytes<0>*)<sym> = t434;

    // 0x140d8c14c: mov ecx, edx
    *(bytes<0>*)<sym> = t435;

    // 0x140d8c18b: mov ecx, edx
    *(bytes<0>*)<sym> = t436;

    // 0x140d8c1d0: mov ecx, edx
    *(bytes<0>*)<sym> = t437;

    // 0x140d8c20d: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v5912;

    // 0x140d8c222: or r9d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t438;

    // 0x140d8c2ad: and r9d, eax
    *(bytes<0>*)<sym> = t439;

    // 0x140d8c2b0: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t440;
    *(uint8_t*)0x7fff001fedd6 = t441;
    *(uint8_t*)0x7fff001fedd5 = t442;
    *(uint8_t*)0x7fff001fedd4 = t443;
    *(uint8_t*)0x7fff001fedd3 = t444;
    *(uint8_t*)0x7fff001fedd2 = t445;
    *(uint8_t*)0x7fff001fedd1 = t446;
    *(uint64_t*)0x7fff001fedd0 = v6112;

    // 0x140d8c2bb: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v5929;

    // 0x140d8c2c8: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t447;
    *(uint8_t*)0x7fff001fede6 = t448;
    *(uint8_t*)0x7fff001fede5 = t449;
    *(uint8_t*)0x7fff001fede4 = t450;
    *(uint8_t*)0x7fff001fede3 = t451;
    *(uint8_t*)0x7fff001fede2 = t452;
    *(uint8_t*)0x7fff001fede1 = t453;
    *(uint64_t*)0x7fff001fede0 = v6130;

    // 0x140d8c2df: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v6194;

    // 0x140d8c2eb: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t454;
    *(uint8_t*)0x7fff001fee2e = t455;
    *(uint8_t*)0x7fff001fee2d = t456;
    *(uint8_t*)0x7fff001fee2c = t457;
    *(uint8_t*)0x7fff001fee2b = t458;
    *(uint8_t*)0x7fff001fee2a = t459;
    *(uint8_t*)0x7fff001fee29 = t460;
    *(uint64_t*)0x7fff001fee28 = v6216;

    // 0x140d8c380: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v6395;

    // 0x140d8c393: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x863a77347dfa9a03;

    // 0x140d8c39c: mov dword ptr [rbp - 0x88], edx
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x140d8c3e3: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x21967bfac89a7cb6;

    // 0x140d8c3eb: mov dword ptr [rbp - 0x78], edx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x140d8c42a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x24354ed8161c6116;

    // 0x140d8c435: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x140d8c442: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v6638;

    // 0x140d8c48f: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v6730;

    // 0x140d8c4d5: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t461;
    *(uint8_t*)0x7fff001fee2e = t462;
    *(uint8_t*)0x7fff001fee2d = t463;
    *(uint8_t*)0x7fff001fee2c = t464;
    *(uint8_t*)0x7fff001fee2b = t465;
    *(uint8_t*)0x7fff001fee2a = t466;
    *(uint8_t*)0x7fff001fee29 = t467;
    *(uint64_t*)0x7fff001fee28 = v6847;

    // 0x140d8c518: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x140d8c54d: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v6964;

    // 0x140d8c561: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6995;

    // 0x140d8c5dd: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v7123;

    // 0x140d8c654: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = t468;
    *(uint8_t*)0x7fff001fee46 = t469;
    *(uint8_t*)0x7fff001fee45 = t470;
    *(uint8_t*)0x7fff001fee44 = t471;
    *(uint8_t*)0x7fff001fee43 = t472;
    *(uint8_t*)0x7fff001fee42 = t473;
    *(uint8_t*)0x7fff001fee41 = t474;
    *(uint64_t*)0x7fff001fee40 = v7273;

    // 0x140d8c658: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t475;
    *(uint8_t*)0x7fff001fee4e = t476;
    *(uint8_t*)0x7fff001fee4d = t477;
    *(uint8_t*)0x7fff001fee4c = t478;
    *(uint8_t*)0x7fff001fee4b = t479;
    *(uint8_t*)0x7fff001fee4a = t480;
    *(uint8_t*)0x7fff001fee49 = t481;
    *(uint64_t*)0x7fff001fee48 = v7263;

    // 0x140d8c6b3: mov qword ptr [r13 + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t482;
    *(uint8_t*)0x7fff001fee76 = t483;
    *(uint8_t*)0x7fff001fee75 = t484;
    *(uint8_t*)0x7fff001fee74 = t485;
    *(uint8_t*)0x7fff001fee73 = t486;
    *(uint8_t*)0x7fff001fee72 = t487;
    *(uint8_t*)0x7fff001fee71 = t488;
    *(uint64_t*)0x7fff001fee70 = v7386;

    // 0x140d8c6f6: mov qword ptr [r13 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t489;
    *(uint8_t*)0x7fff001fef2e = t490;
    *(uint8_t*)0x7fff001fef2d = t491;
    *(uint8_t*)0x7fff001fef2c = t492;
    *(uint8_t*)0x7fff001fef2b = t493;
    *(uint8_t*)0x7fff001fef2a = t494;
    *(uint8_t*)0x7fff001fef29 = t495;
    *(uint64_t*)0x7fff001fef28 = v7460;

    // 0x140d8c720: mov qword ptr [r13 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v7495;

    // 0x140d8c743: mov qword ptr [r13 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7522;

    // 0x140d8c769: mov qword ptr [r13 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7555;

    // 0x140d8c811: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t496;
    *(uint8_t*)0x7fff001fefb6 = t497;
    *(uint8_t*)0x7fff001fefb5 = t498;
    *(uint8_t*)0x7fff001fefb4 = t499;
    *(uint8_t*)0x7fff001fefb3 = t500;
    *(uint8_t*)0x7fff001fefb2 = t501;
    *(uint8_t*)0x7fff001fefb1 = t502;
    *(uint64_t*)0x7fff001fefb0 = v7763;

    // 0x140d8c84f: mov dword ptr [r13 + 0x198], eax
    *(uint32_t*)0x7fff001fefd8 = 0xc96fd46d;

    // 0x140d8c875: mov dword ptr [r13 + 0x19c], eax
    *(uint32_t*)0x7fff001fefdc = 0x33d6838f;

    // 0x140d8c897: mov dword ptr [r13 + 0x1a0], eax
    *(uint32_t*)0x7fff001fefe0 = 0x5deba2de;

    // 0x140d8c8b9: mov dword ptr [r13 + 0x1a4], eax
    *(uint32_t*)0x7fff001fefe4 = 0xe5530e7b;

    // 0x140d8c8e1: mov dword ptr [r13 + 0x1a8], eax
    *(uint32_t*)0x7fff001fefe8 = 0x391a41e6;

    // 0x140d8c91c: mov dword ptr [r13 + 0x1ac], esi
    *(uint32_t*)0x7fff001fefec = 0xda721d42;

    // 0x140d8c93d: mov dword ptr [r13 + 0x1b0], edx
    *(uint32_t*)0x7fff001feff0 = 0x5b78380b;

    // 0x140d8c948: mov dword ptr [r13 + 0x1b4], ecx
    *(uint32_t*)0x7fff001feff4 = 0xc3156036;

    // 0x141a5498b: push rbp
    *(uint8_t*)0x7fff001fee37 = t503;
    *(uint8_t*)0x7fff001fee36 = t504;
    *(uint8_t*)0x7fff001fee35 = t505;
    *(uint8_t*)0x7fff001fee34 = t506;
    *(uint8_t*)0x7fff001fee33 = t507;
    *(uint8_t*)0x7fff001fee32 = t508;
    *(uint8_t*)0x7fff001fee31 = t509;
    *(uint64_t*)0x7fff001fee30 = v8302;

    // 0x141a5499a: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t510;
    *(uint8_t*)0x7fff001fed4e = t511;
    *(uint8_t*)0x7fff001fed4d = t512;
    *(uint8_t*)0x7fff001fed4c = t513;
    *(uint8_t*)0x7fff001fed4b = t514;
    *(uint8_t*)0x7fff001fed4a = t515;
    *(uint8_t*)0x7fff001fed49 = t516;
    *(uint64_t*)0x7fff001fed48 = v8329;

    // 0x141a549a6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t517;
    *(uint8_t*)0x7fff001fee06 = t518;
    *(uint8_t*)0x7fff001fee05 = t519;
    *(uint8_t*)0x7fff001fee04 = t520;
    *(uint8_t*)0x7fff001fee03 = t521;
    *(uint8_t*)0x7fff001fee02 = t522;
    *(uint8_t*)0x7fff001fee01 = t523;
    *(uint64_t*)0x7fff001fee00 = v8342;

    // 0x141a549af: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t524;
    *(uint8_t*)0x7fff001fedf6 = t525;
    *(uint8_t*)0x7fff001fedf5 = t526;
    *(uint8_t*)0x7fff001fedf4 = t527;
    *(uint8_t*)0x7fff001fedf3 = t528;
    *(uint8_t*)0x7fff001fedf2 = t529;
    *(uint8_t*)0x7fff001fedf1 = t530;
    *(uint64_t*)0x7fff001fedf0 = v8355;

    // 0x141a549bb: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t531;
    *(uint8_t*)0x7fff001feda6 = t532;
    *(uint8_t*)0x7fff001feda5 = t533;
    *(uint8_t*)0x7fff001feda4 = t534;
    *(uint8_t*)0x7fff001feda3 = t535;
    *(uint8_t*)0x7fff001feda2 = t536;
    *(uint8_t*)0x7fff001feda1 = t537;
    *(uint64_t*)0x7fff001feda0 = v8368;

    // 0x141a549de: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2218ab257d4c2eb7;

    // 0x141a549e5: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v8402;

    // 0x141a549f9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2218ab257d4c2eb8;

    // 0x141a54a3e: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v8479;

    // 0x141a54a4d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8492;

    // 0x141a54a5c: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t538;
    *(uint8_t*)0x7fff001fecfe = t539;
    *(uint8_t*)0x7fff001fecfd = t540;
    *(uint8_t*)0x7fff001fecfc = t541;
    *(uint8_t*)0x7fff001fecfb = t542;
    *(uint8_t*)0x7fff001fecfa = t543;
    *(uint8_t*)0x7fff001fecf9 = t544;
    *(uint64_t*)0x7fff001fecf8 = v8505;

    // 0x141a54a6b: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t545;
    *(uint8_t*)0x7fff001fecf6 = t546;
    *(uint8_t*)0x7fff001fecf5 = t547;
    *(uint8_t*)0x7fff001fecf4 = t548;
    *(uint8_t*)0x7fff001fecf3 = t549;
    *(uint8_t*)0x7fff001fecf2 = t550;
    *(uint8_t*)0x7fff001fecf1 = t551;
    *(uint64_t*)0x7fff001fecf0 = v8518;

    // 0x141a54a7a: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t552;
    *(uint8_t*)0x7fff001fece6 = t553;
    *(uint8_t*)0x7fff001fece5 = t554;
    *(uint8_t*)0x7fff001fece4 = t555;
    *(uint8_t*)0x7fff001fece3 = t556;
    *(uint8_t*)0x7fff001fece2 = t557;
    *(uint8_t*)0x7fff001fece1 = t558;
    *(uint64_t*)0x7fff001fece0 = v8531;

    // 0x141a54a89: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x33;
    *(uint8_t*)0x7fff001fecee = 0xd6;
    *(uint8_t*)0x7fff001feced = 0x83;
    *(uint8_t*)0x7fff001fecec = 0x8f;
    *(uint8_t*)0x7fff001feceb = 0xc9;
    *(uint8_t*)0x7fff001fecea = 0x6f;
    *(uint8_t*)0x7fff001fece9 = 0xd4;
    *(uint64_t*)0x7fff001fece8 = v8544;

    // 0x141a54a98: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xe5;
    *(uint8_t*)0x7fff001fed5e = 0x53;
    *(uint8_t*)0x7fff001fed5d = 0xe;
    *(uint8_t*)0x7fff001fed5c = 0x7b;
    *(uint8_t*)0x7fff001fed5b = 0x5d;
    *(uint8_t*)0x7fff001fed5a = 0xeb;
    *(uint8_t*)0x7fff001fed59 = 0xa2;
    *(uint64_t*)0x7fff001fed58 = v8557;

    // 0x141a54aa7: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xda;
    *(uint8_t*)0x7fff001fed76 = 0x72;
    *(uint8_t*)0x7fff001fed75 = 0x1d;
    *(uint8_t*)0x7fff001fed74 = 0x42;
    *(uint8_t*)0x7fff001fed73 = 0x39;
    *(uint8_t*)0x7fff001fed72 = 0x1a;
    *(uint8_t*)0x7fff001fed71 = 0x41;
    *(uint64_t*)0x7fff001fed70 = v8570;

    // 0x141a54ac5: cmp edi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a54adc: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a54b31: mov word ptr [r10 + r8], di
    *(uint8_t*)0x3d1 = 0x0;
    *(uint8_t*)0x3d0 = 0x0;
    *(uint16_t*)0x3d0 = 0x0;

    // 0x141a54b71: mov qword ptr [r9 + r8], r10
    *(uint8_t*)0x257 = 0x0;
    *(uint8_t*)0x256 = 0x5c;
    *(uint8_t*)0x255 = 0x0;
    *(uint8_t*)0x254 = 0x3f;
    *(uint8_t*)0x253 = 0x0;
    *(uint8_t*)0x252 = 0x3f;
    *(uint8_t*)0x251 = 0x0;
    *(uint64_t*)0x250 = v8791;

    // 0x141a54bab: mov word ptr [rsi + r8], di
    *(uint8_t*)0x259 = 0x0;
    *(uint8_t*)0x258 = 0x0;
    *(uint16_t*)0x258 = 0x0;

    // 0x141a54bba: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v8473;

    // 0x141a54bc2: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x49;
    *(uint8_t*)0x7fff001fed66 = 0xee;
    *(uint8_t*)0x7fff001fed65 = 0x9c;
    *(uint8_t*)0x7fff001fed64 = 0xa7;
    *(uint8_t*)0x7fff001fed63 = 0xb2;
    *(uint8_t*)0x7fff001fed62 = 0x56;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v8884;

    // 0x141a54be4: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x4d77a026a1e60819;

    // 0x141a54beb: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v8922;

    // 0x141a54bfc: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x4d77a026a1e6081a;

    // 0x141a54c03: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v8952;

    // 0x141a54c3f: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v8845;

    // 0x141a54c50: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v9041;

    // 0x141a54c5d: cmp ebx, 0x1a
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a54c76: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a54cc0: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0xc3;
    *(uint8_t*)0x7fff001fedee = 0x15;
    *(uint8_t*)0x7fff001feded = 0x60;
    *(uint8_t*)0x7fff001fedec = 0x36;
    *(uint8_t*)0x7fff001fedeb = 0x5b;
    *(uint8_t*)0x7fff001fedea = 0x78;
    *(uint8_t*)0x7fff001fede9 = 0x38;
    *(uint64_t*)0x7fff001fede8 = v8383;

    // 0x141a54d2f: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v8292;

    // 0x141a54d78: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9265;

    // 0x141a54d92: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x20;

    // 0x141a54da8: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v9401;

    // 0x141a54e01: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4f415bca0193e8f4;

    // 0x141a54e2c: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v9612;

    // 0x141a54f05: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v9887;

    // 0x141a54f9e: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9993;

    // 0x141a54fdb: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v10144;

    // 0x141a55028: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xcd84037ad8d6fd06;

    // 0x141a550ab: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10400;

    // 0x141a550bf: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10326;

    // 0x141a550e6: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v10474;

    // 0x141a55135: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v10567;

    // 0x141a55184: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4ad405c23b34aab8;

    // 0x141a5518b: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v10675;

    // 0x141a551a0: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10694;

    // 0x141a551d6: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0xae;
    *(uint8_t*)0x7fff001fed16 = 0x98;
    *(uint8_t*)0x7fff001fed15 = 0x8c;
    *(uint8_t*)0x7fff001fed14 = 0xe8;
    *(uint8_t*)0x7fff001fed13 = 0x91;
    *(uint8_t*)0x7fff001fed12 = 0xa1;
    *(uint8_t*)0x7fff001fed11 = 0x13;
    *(uint64_t*)0x7fff001fed10 = v10767;

    // 0x141a5521e: mov ecx, esi
    *(bytes<0>*)<sym> = t559;

    // 0x141a5524d: mov ecx, esi
    *(bytes<0>*)<sym> = t560;

    // 0x141a5528c: mov ecx, esi
    *(bytes<0>*)<sym> = t561;

    // 0x141a552af: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v11013;

    // 0x141a552e1: mov ecx, esi
    *(bytes<0>*)<sym> = t562;

    // 0x141a552fa: cmp r15, rcx
    *(bytes<0>*)<sym> = t563;

    // 0x141a55306: movzx ecx, r9b
    *(bytes<0>*)<sym> = t564;
    *(bytes<0>*)<sym> = t565;

    // 0x141a5530a: and esi, ecx
    *(bytes<0>*)<sym> = t566;

    // 0x141a5530f: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t567;
    *(uint8_t*)0x7fff001fee26 = t568;
    *(uint8_t*)0x7fff001fee25 = t569;
    *(uint8_t*)0x7fff001fee24 = t570;
    *(uint8_t*)0x7fff001fee23 = t571;
    *(uint8_t*)0x7fff001fee22 = t572;
    *(uint8_t*)0x7fff001fee21 = t573;
    *(uint64_t*)0x7fff001fee20 = v11126;

    // 0x141a55336: mov ecx, esi
    *(bytes<0>*)<sym> = t574;

    // 0x141a55345: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t575;
    *(uint8_t*)0x7fff001fed1e = t576;
    *(uint8_t*)0x7fff001fed1d = t577;
    *(uint8_t*)0x7fff001fed1c = t578;
    *(uint8_t*)0x7fff001fed1b = t579;
    *(uint8_t*)0x7fff001fed1a = t580;
    *(uint8_t*)0x7fff001fed19 = t581;
    *(uint64_t*)0x7fff001fed18 = v11202;

    // 0x141a55366: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v11220;

    // 0x141a553a0: mov ecx, r8d
    *(bytes<0>*)<sym> = t582;

    // 0x141a553b6: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0xcf;
    *(uint8_t*)0x7fff001fed36 = 0x45;
    *(uint8_t*)0x7fff001fed35 = 0xae;
    *(uint8_t*)0x7fff001fed34 = 0xde;
    *(uint8_t*)0x7fff001fed33 = 0x96;
    *(uint8_t*)0x7fff001fed32 = 0x9b;
    *(uint8_t*)0x7fff001fed31 = 0xa0;
    *(uint64_t*)0x7fff001fed30 = v11339;

    // 0x141a553ca: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11368;

    // 0x141a553d2: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t583;
    *(uint8_t*)0x7fff001fedde = t584;
    *(uint8_t*)0x7fff001feddd = t585;
    *(uint8_t*)0x7fff001feddc = t586;
    *(uint8_t*)0x7fff001feddb = t587;
    *(uint8_t*)0x7fff001fedda = t588;
    *(uint8_t*)0x7fff001fedd9 = t589;
    *(uint64_t*)0x7fff001fedd8 = v11381;

    // 0x141a55414: mov ecx, r8d
    *(bytes<0>*)<sym> = t582;

    // 0x141a55417: mov edi, r8d
    *(bytes<0>*)<sym> = t582;

    // 0x141a55447: mov ecx, r8d
    *(bytes<0>*)<sym> = t582;

    // 0x141a55463: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11553;

    // 0x141a5547a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1d4c424764d153f4;

    // 0x141a554c8: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xfd3f6717f32a89c6;

    // 0x141a5550a: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v11741;

    // 0x141a55524: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x4f157168081299b8;

    // 0x141a5558e: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t590;
    *(uint8_t*)0x7fff001fedc6 = t591;
    *(uint8_t*)0x7fff001fedc5 = t592;
    *(uint8_t*)0x7fff001fedc4 = t593;
    *(uint8_t*)0x7fff001fedc3 = t594;
    *(uint8_t*)0x7fff001fedc2 = t595;
    *(uint8_t*)0x7fff001fedc1 = t596;
    *(uint64_t*)0x7fff001fedc0 = v11915;

    // 0x141a555b2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11842;

    // 0x141a555bd: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t597;
    *(uint8_t*)0x7fff001fee1e = t598;
    *(uint8_t*)0x7fff001fee1d = t599;
    *(uint8_t*)0x7fff001fee1c = t600;
    *(uint8_t*)0x7fff001fee1b = t601;
    *(uint8_t*)0x7fff001fee1a = t602;
    *(uint8_t*)0x7fff001fee19 = t603;
    *(uint64_t*)0x7fff001fee18 = v12001;

    // 0x141a555f0: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v12040;

    // 0x141a555f7: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12049;

    // 0x141a55653: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t604;
    *(uint8_t*)0x7fff001fedd6 = t605;
    *(uint8_t*)0x7fff001fedd5 = t606;
    *(uint8_t*)0x7fff001fedd4 = t607;
    *(uint8_t*)0x7fff001fedd3 = t608;
    *(uint8_t*)0x7fff001fedd2 = t609;
    *(uint8_t*)0x7fff001fedd1 = t610;
    *(uint64_t*)0x7fff001fedd0 = v12184;

    // 0x141a5565a: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v12203;

    // 0x141a5566d: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141a55687: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141a5568a: cmp al, 0xa
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a556b2: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a556d6: mov dword ptr [rbp - 0x94], edx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x141a556dc: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a55755: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x6d;
    *(uint8_t*)0x7fff001fedf6 = 0x4a;
    *(uint8_t*)0x7fff001fedf5 = 0x2d;
    *(uint8_t*)0x7fff001fedf4 = 0xe5;
    *(uint8_t*)0x7fff001fedf3 = 0x6a;
    *(uint8_t*)0x7fff001fedf2 = 0x2c;
    *(uint8_t*)0x7fff001fedf1 = 0xec;
    *(uint64_t*)0x7fff001fedf0 = v12538;

    // 0x141a5579a: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t611;
    *(uint8_t*)0x7fff001feda6 = t612;
    *(uint8_t*)0x7fff001feda5 = t613;
    *(uint8_t*)0x7fff001feda4 = t614;
    *(uint8_t*)0x7fff001feda3 = t615;
    *(uint8_t*)0x7fff001feda2 = t616;
    *(uint8_t*)0x7fff001feda1 = t617;
    *(uint64_t*)0x7fff001feda0 = v12631;

    // 0x141a557c7: cmp byte ptr [rbp - 2], bl
    *(bytes<0>*)<sym> = 0xec;

    // 0x141a557eb: cmp byte ptr [rbp - 3], r8b
    *(bytes<0>*)<sym> = 0xf5;

    // 0x141a557f3: test dl, 0x1f
    *(bytes<0>*)<sym> = 0xb;

    // 0x141a55821: cmp byte ptr [rbp - 0x58], r10b
    *(bytes<0>*)<sym> = 0xe9;

    // 0x141a55830: mov qword ptr [r11], rsi
    *(uint8_t*)0x7fff001fee47 = t618;
    *(uint8_t*)0x7fff001fee46 = t619;
    *(uint8_t*)0x7fff001fee45 = t620;
    *(uint8_t*)0x7fff001fee44 = t621;
    *(uint8_t*)0x7fff001fee43 = t622;
    *(uint8_t*)0x7fff001fee42 = t623;
    *(uint8_t*)0x7fff001fee41 = t624;
    *(uint64_t*)0x7fff001fee40 = v12873;

    // 0x141a5583a: mov qword ptr [r11 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v12886;

    // 0x141a55842: mov qword ptr [r11 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t625;
    *(uint8_t*)0x7fff001fee76 = t626;
    *(uint8_t*)0x7fff001fee75 = t627;
    *(uint8_t*)0x7fff001fee74 = t628;
    *(uint8_t*)0x7fff001fee73 = t629;
    *(uint8_t*)0x7fff001fee72 = t630;
    *(uint8_t*)0x7fff001fee71 = t631;
    *(uint64_t*)0x7fff001fee70 = v12899;

    // 0x141a55849: test r12b, 0x1f
    *(bytes<0>*)<sym> = 0x17;

    // 0x141a558c3: mov qword ptr [r11 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t632;
    *(uint8_t*)0x7fff001feece = t633;
    *(uint8_t*)0x7fff001feecd = t634;
    *(uint8_t*)0x7fff001feecc = t635;
    *(uint8_t*)0x7fff001feecb = t636;
    *(uint8_t*)0x7fff001feeca = t637;
    *(uint8_t*)0x7fff001feec9 = t638;
    *(uint64_t*)0x7fff001feec8 = v13061;

    // 0x141a55907: mov qword ptr [r11 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t639;
    *(uint8_t*)0x7fff001feeee = t640;
    *(uint8_t*)0x7fff001feeed = t641;
    *(uint8_t*)0x7fff001feeec = t642;
    *(uint8_t*)0x7fff001feeeb = t643;
    *(uint8_t*)0x7fff001feeea = t644;
    *(uint8_t*)0x7fff001feee9 = t645;
    *(uint64_t*)0x7fff001feee8 = v13133;

    // 0x141a5595a: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t646;
    *(uint8_t*)0x7fff001fede6 = t647;
    *(uint8_t*)0x7fff001fede5 = t648;
    *(uint8_t*)0x7fff001fede4 = t649;
    *(uint8_t*)0x7fff001fede3 = t571;
    *(uint8_t*)0x7fff001fede2 = t572;
    *(uint8_t*)0x7fff001fede1 = t573;
    *(uint64_t*)0x7fff001fede0 = v13196;

    // 0x141a5598f: mov qword ptr [r11 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t650;
    *(uint8_t*)0x7fff001fef36 = t651;
    *(uint8_t*)0x7fff001fef35 = t652;
    *(uint8_t*)0x7fff001fef34 = t653;
    *(uint8_t*)0x7fff001fef33 = t654;
    *(uint8_t*)0x7fff001fef32 = t655;
    *(uint8_t*)0x7fff001fef31 = t656;
    *(uint64_t*)0x7fff001fef30 = v13287;

    // 0x141a559a7: mov qword ptr [r11 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t657;
    *(uint8_t*)0x7fff001fef46 = t658;
    *(uint8_t*)0x7fff001fef45 = t659;
    *(uint8_t*)0x7fff001fef44 = t660;
    *(uint8_t*)0x7fff001fef43 = t661;
    *(uint8_t*)0x7fff001fef42 = t662;
    *(uint8_t*)0x7fff001fef41 = t663;
    *(uint64_t*)0x7fff001fef40 = v13320;

    // 0x141a55a45: mov qword ptr [r11 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t664;
    *(uint8_t*)0x7fff001fef96 = t665;
    *(uint8_t*)0x7fff001fef95 = t666;
    *(uint8_t*)0x7fff001fef94 = t667;
    *(uint8_t*)0x7fff001fef93 = t668;
    *(uint8_t*)0x7fff001fef92 = t669;
    *(uint8_t*)0x7fff001fef91 = t670;
    *(uint64_t*)0x7fff001fef90 = v13509;

    // 0x141a55a8b: mov qword ptr [r11 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t671;
    *(uint8_t*)0x7fff001fefb6 = t672;
    *(uint8_t*)0x7fff001fefb5 = t673;
    *(uint8_t*)0x7fff001fefb4 = t674;
    *(uint8_t*)0x7fff001fefb3 = t675;
    *(uint8_t*)0x7fff001fefb2 = t676;
    *(uint8_t*)0x7fff001fefb1 = t677;
    *(uint64_t*)0x7fff001fefb0 = v13610;

    // 0x141a55b1b: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t678;
    *(uint8_t*)0x7fff001fefde = t679;
    *(uint8_t*)0x7fff001fefdd = t680;
    *(uint8_t*)0x7fff001fefdc = t681;
    *(uint8_t*)0x7fff001fefdb = t682;
    *(uint8_t*)0x7fff001fefda = t683;
    *(uint8_t*)0x7fff001fefd9 = t684;
    *(uint64_t*)0x7fff001fefd8 = v13785;

    // 0x141a55b74: mov qword ptr [r11 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t685;
    *(uint8_t*)0x7fff001fefe6 = t686;
    *(uint8_t*)0x7fff001fefe5 = t687;
    *(uint8_t*)0x7fff001fefe4 = t688;
    *(uint8_t*)0x7fff001fefe3 = t689;
    *(uint8_t*)0x7fff001fefe2 = t690;
    *(uint8_t*)0x7fff001fefe1 = t691;
    *(uint64_t*)0x7fff001fefe0 = v13888;

    // 0x141a55bda: mov qword ptr [r11 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t692;
    *(uint8_t*)0x7fff001fefee = t693;
    *(uint8_t*)0x7fff001fefed = t694;
    *(uint8_t*)0x7fff001fefec = t695;
    *(uint8_t*)0x7fff001fefeb = t696;
    *(uint8_t*)0x7fff001fefea = t697;
    *(uint8_t*)0x7fff001fefe9 = t698;
    *(uint64_t*)0x7fff001fefe8 = v14003;

    // 0x141a55be8: mov qword ptr [r11 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t699;
    *(uint8_t*)0x7fff001feff6 = t700;
    *(uint8_t*)0x7fff001feff5 = t701;
    *(uint8_t*)0x7fff001feff4 = t702;
    *(uint8_t*)0x7fff001feff3 = t703;
    *(uint8_t*)0x7fff001feff2 = t704;
    *(uint8_t*)0x7fff001feff1 = t705;
    *(uint64_t*)0x7fff001feff0 = v14022;

    // 0x14042a09f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xa0;
    *(uint64_t*)0x7fff001fee38 = 0x14042a0a4;

    // 0x14042a0ac: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xa0;
    *(uint64_t*)0x7fff001feff8 = 0x14042a0b0;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t706;
    *(uint8_t*)0x7fff001feff6 = t707;
    *(uint8_t*)0x7fff001feff5 = t708;
    *(uint8_t*)0x7fff001feff4 = t709;
    *(uint8_t*)0x7fff001feff3 = t710;
    *(uint8_t*)0x7fff001feff2 = t711;
    *(uint8_t*)0x7fff001feff1 = t712;
    *(uint64_t*)0x7fff001feff0 = v14273;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t713;
    *(uint8_t*)0x7fff001fefee = t714;
    *(uint8_t*)0x7fff001fefed = t715;
    *(uint8_t*)0x7fff001fefec = t716;
    *(uint8_t*)0x7fff001fefeb = t717;
    *(uint8_t*)0x7fff001fefea = t718;
    *(uint8_t*)0x7fff001fefe9 = t719;
    *(uint64_t*)0x7fff001fefe8 = v14305;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t720;
    *(uint8_t*)0x7fff001fefe6 = t721;
    *(uint8_t*)0x7fff001fefe5 = t722;
    *(uint8_t*)0x7fff001fefe4 = t723;
    *(uint8_t*)0x7fff001fefe3 = t724;
    *(uint8_t*)0x7fff001fefe2 = t725;
    *(uint8_t*)0x7fff001fefe1 = t726;
    *(uint64_t*)0x7fff001fefe0 = v14303;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60ce7d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
