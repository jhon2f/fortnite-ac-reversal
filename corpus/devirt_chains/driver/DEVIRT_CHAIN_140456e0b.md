# Devirtualized pseudocode — chain driver_140456e0b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140456e0b` |
| seed | `0x715493a7b31bf172` |
| insns_emulated | `4000` |
| expected_insns | `1991` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac1464270486ef` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1924 |
| raw mem_writes | 5581 |
| stmts after lifting | 3803 |
| constant-only writes before fold | 2172 |
| constant-only writes after fold  | 2172 |
| byte-stores coalesced | 189 |
| stmts killed by DCE | 1585 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.46 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac1464270486f1
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3131)
    t2 = zext<?>(v3931)
    t3 = zext<?>(v3940)
    t4 = (v4226 ^ v4224)
    t5 = (v4228 * v4224)
    t6 = (v4239 >> 0x3c)
    t7 = (v4248 >> 0x20)
    t8 = (v4250 >> (zext<64>(extract<7:0>(v4241)) & 0x3f))
    t9 = (v4257 ^ v4235)
   t10 = (v4289 * v4224)
   t11 = (v4302 ^ v4300)
   t12 = (v4304 * v4300)
   t13 = (v4315 >> 0x3c)
   t14 = (v4324 >> 0x20)
   t15 = (v4326 >> (zext<64>(extract<7:0>(v4317)) & 0x3f))
   t16 = (v4333 ^ v4311)
   t17 = (v4340 * v4300)
   t18 = (v4296 ^ v4347)
   t19 = (v4360 ^ v4358)
   t20 = (v4362 * v4358)
   t21 = (v4373 >> 0x3c)
   t22 = (v4382 >> 0x20)
   t23 = (v4384 >> (zext<64>(extract<7:0>(v4375)) & 0x3f))
   t24 = (v4398 + v4351)
   t25 = (v4391 ^ v4369)
   t26 = (v4408 * v4358)
   t27 = (v4415 ^ v4347)
   t28 = (v4428 ^ v4426)
   t29 = (v4430 * v4426)
   t30 = (v4441 >> 0x3c)
   t31 = (v4450 >> 0x20)
   t32 = (v4452 >> (zext<64>(extract<7:0>(v4443)) & 0x3f))
   t33 = (v4466 ^ v4419)
   t34 = (v4459 ^ v4437)
   t35 = (v4475 * v4426)
   t36 = (v4482 ^ v4347)
   t37 = (v4493 ^ v4486)
   t38 = (v4495 | v4468)
   t39 = concat(0x0, ((v4550 == 1) ? 0x1 : 0x0))
   t40 = (v3088 ^ v4554)
   t41 = (v4556 * v4554)
   t42 = (v4567 >> 0x3c)
   t43 = (v4576 >> 0x20)
   t44 = (v4578 >> (zext<64>(extract<7:0>(v4569)) & 0x3f))
   t45 = (v4585 ^ v4563)
   t46 = (v4605 * v4554)
   t47 = (v4612 ^ v4347)
   t48 = concat(0x0, ((v4638 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v4695)
   t50 = (v4400 * v4696)
   t51 = (v4900 - v4859)
   t52 = concat(extract<63:8>(v4563), 0x0)
   t53 = (v5106 - v5098)
   t54 = (v5116 + v5108)
   t55 = (v5347 - v5130)
   t56 = (v5560 - v5130)
   t57 = (v5625 + v5575)
   t58 = (v5722 - v5714)
   t59 = (v5996 - v5130)
   t60 = (v6035 + v6027)
   t61 = (v5714 + v3027)
   t62 = (v6061 + v6053)
   t63 = concat(extract<63:8>(v6075), 0x1)
   t64 = concat(extract<63:8>(v6027), 0xda)
   t65 = concat(extract<63:8>(v6075), 0xdb)
   t66 = zext<?>(v6107)
   t67 = concat(extract<63:8>(v6108), 0xdb)
   t68 = concat(extract<63:8>(v6027), 0xdb)
   t69 = (v6262 - v2792)
   t70 = (v6264 - v6255)
   t71 = (v6280 + v6272)
   t72 = (v6315 * v6317)
   t73 = (v6323 + v6319)
   t74 = (v6417 + v6409)
   t75 = (v6452 + v6444)
   t76 = (v6255 + v6488)
   t77 = (v6494 - v6501)
   t78 = (v6517 + v6509)
   t79 = (v6533 - v6501)
   t80 = (v6556 + v6548)
   t81 = (v6282 - v6488)
   t82 = (v6501 + v2792)
   t83 = (v6618 + v6610)
   t84 = (v6660 - v6653)
   t85 = (v6670 + v6662)
   t86 = (v6653 + v6682)
   t87 = (v6688 - v6695)
   t88 = (v6711 + v6703)
   t89 = (v6723 - v6695)
   t90 = (v6750 + v6742)
   t91 = (v6672 - v6682)
   t92 = (v6804 + v6796)
   t93 = (v6987 * v6980)
   t94 = (v6993 + v6989)
   t95 = (v6995 * v3118)
   t96 = (v7018 - v6839)
   t97 = (v7020 + v7028)
   t98 = (v6865 - v7038)
   t99 = (v6881 - v7038)
  t100 = (v7030 - v7038)
  t101 = (v7038 + v6917)
  t102 = (v7174 * v4696)
  t103 = (v7190 + v7182)
  t104 = (v7212 + v7204)
  t105 = (v7176 + v2792)
  t106 = (v7282 + v7274)
  t107 = (v7284 + v6075)
  t108 = concat(extract<63:8>(v7126), 0x0)
  t109 = (v7896 * v7682)
  t110 = (v7913 * v7682)
  t111 = zext<?>(v7930)
  t112 = concat(extract<63:8>(v7931), 0x0)
  t113 = zext<?>(v8761)
  t114 = zext<?>(v8770)
  t115 = zext<?>(v8785)
  t116 = zext<?>(v8794)
  t117 = zext<?>(v8803)
  t118 = (v10823 ^ v10825)
  t119 = (v10827 * v10825)
  t120 = (v10838 >> 0x3c)
  t121 = (v10847 >> 0x20)
  t122 = (v10849 >> (zext<64>(extract<7:0>(v10840)) & 0x3f))
  t123 = (v10856 ^ v10834)
  t124 = (v10873 * v10825)
  t125 = (v10886 ^ v10884)
  t126 = (v10888 * v10884)
  t127 = (v10899 >> 0x3c)
  t128 = (v10908 >> 0x20)
  t129 = (v10910 >> (zext<64>(extract<7:0>(v10901)) & 0x3f))
  t130 = (v10917 ^ v10895)
  t131 = (v10924 * v10884)
  t132 = (v10931 ^ v10880)
  t133 = (v10944 ^ v10942)
  t134 = (v10946 * v10942)
  t135 = (v10957 >> 0x3c)
  t136 = (v10966 >> 0x20)
  t137 = (v10968 >> (zext<64>(extract<7:0>(v10959)) & 0x3f))
  t138 = (v10982 ^ v10935)
  t139 = (v10975 ^ v10953)
  t140 = (v10991 * v10942)
  t141 = (v10998 ^ v10880)
  t142 = (v11009 ^ v11002)
  t143 = (v11011 | v10984)
  t144 = (v11027 ^ v11025)
  t145 = (v11029 * v11025)
  t146 = (v11040 >> 0x3c)
  t147 = (v11049 >> 0x20)
  t148 = (v11051 >> (zext<64>(extract<7:0>(v11042)) & 0x3f))
  t149 = (v11058 ^ v11036)
  t150 = (v11065 * v11025)
  t151 = (v11072 ^ v10880)
  t152 = (v11083 ^ v11076)
  t153 = (v11085 | v11018)
  t154 = concat(0x0, ((v11156 == 1) ? 0x1 : 0x0))
  t155 = (v10821 ^ v11160)
  t156 = (v11162 * v11160)
  t157 = (v11173 >> 0x3c)
  t158 = (v11182 >> 0x20)
  t159 = (v11184 >> (zext<64>(extract<7:0>(v11175)) & 0x3f))
  t160 = (v11191 ^ v11169)
  t161 = (v11222 * v11160)
  t162 = (v11229 ^ v10880)
  t163 = (v11233 - v10361)
  t164 = (v11251 - v10476)
  t165 = (v11283 + v11275)
  t166 = (v11109 + v7337)
  t167 = (v11309 + v11301)
  t168 = (v11346 - v11386)
  t169 = (v11394 + v11414)
  t170 = (v11386 + v11414)
  t171 = (v11402 - v11414)
  t172 = -(v11426)
  t173 = (v11418 + v11454)
  t174 = (v11434 - v11454)
  t175 = (v11442 - v11454)
  t176 = (v11570 * v11572)
  t177 = (v11572 - v11580)
  t178 = (v11582 + v11597)
  t179 = (v11563 + v11601)
  t180 = (v11574 - v11605)
  t181 = (v11613 - v11578)
  t182 = (v11621 + v11597)
  t183 = (v11645 - v11605)
  t184 = (v11652 - v11637)
  t185 = (v11668 + v11660)
  t186 = (v11582 - v11601)
  t187 = (v11678 - v11637)
  t188 = (v11686 - v11694)
  t189 = (v11698 + v11597)
  t190 = (v11716 - v11605)
  t191 = (v11723 - v11637)
  t192 = (v11737 - v11694)
  t193 = (v11761 + v11753)
  t194 = (v11601 + v11580)
  t195 = (v11771 + v11637)
  t196 = (v11779 + v11694)
  t197 = (v11833 + v11825)
  t198 = (v12050 - v12043)
  t199 = (v12060 + v12052)
  t200 = (v12043 + v12079)
  t201 = (v12085 - v12092)
  t202 = (v12108 + v12100)
  t203 = (v12079 + v12120)
  t204 = (v12062 - v12124)
  t205 = (v12150 - v12092)
  t206 = (v12157 - v12120)
  t207 = (v12181 + v12173)
  t208 = (v12120 + v12092)
  t209 = (v12237 + v12229)
  t210 = (v12430 - v12432)
  t211 = (v12434 + v12442)
  t212 = (v12452 - v12560)
  t213 = (v12599 - v12585)
  t214 = (v12585 + v12617)
  t215 = (v12573 - v12632)
  t216 = (v12777 * v12773)
  t217 = (v12783 * v12773)
  t218 = (v12779 + v12771)
  t219 = (v12799 - v12797)
  t220 = (v12809 + v12801)
  t221 = (v12811 + v12785)
  t222 = (v12789 + v12827)
  t223 = (v12785 - v12827)
  t224 = (v12882 - v12585)
  t225 = (v12890 - v12617)
  t226 = (v12908 + v12632)
  t227 = (v12999 + v12997)
  t228 = (v13017 - v13009)
  t229 = (v13029 + v13027)
  t230 = (v13062 + v12997)
  t231 = (v13064 + v11233)
  t232 = (v13193 + v11323)
  t233 = (v13444 * v13442)
  t234 = (v13450 >> 0x20)
  t235 = (v13459 >> 0x3c)
  t236 = (v13452 >> (zext<64>(extract<7:0>(v13461)) & 0x3f))
  t237 = (v13468 ^ v13446)
  t238 = (v13475 * v13442)
  t239 = (v13482 ^ v13436)
  t240 = (v13493 * v13486)
  t241 = (v13499 ^ v13495)
  t242 = (v13501 * v13434)
  t243 = (v13512 * v13486)
  t244 = -(v13514)
  t245 = (v13530 * v13486)
  t246 = -(v13532)
  t247 = (v13548 * v13486)
  t248 = (v13554 ^ v13436)
  t249 = (v13556 ^ v13550)
  t250 = (v13438 * v13486)
  t251 = (v13590 - v13586)
  t252 = extract<63:56>(v2048)
  t253 = extract<55:48>(v2048)
  t254 = extract<47:40>(v2048)
  t255 = extract<39:32>(v2048)
  t256 = extract<31:24>(v2048)
  t257 = extract<23:16>(v2048)
  t258 = extract<15:8>(v2048)
  t259 = extract<63:56>(v2050)
  t260 = extract<55:48>(v2050)
  t261 = extract<47:40>(v2050)
  t262 = extract<39:32>(v2050)
  t263 = extract<31:24>(v2050)
  t264 = extract<23:16>(v2050)
  t265 = extract<15:8>(v2050)
  t266 = extract<63:56>(v2054)
  t267 = extract<55:48>(v2054)
  t268 = extract<47:40>(v2054)
  t269 = extract<39:32>(v2054)
  t270 = extract<31:24>(v2054)
  t271 = extract<23:16>(v2054)
  t272 = extract<15:8>(v2054)
  t273 = extract<63:56>(v2058)
  t274 = extract<55:48>(v2058)
  t275 = extract<47:40>(v2058)
  t276 = extract<39:32>(v2058)
  t277 = extract<31:24>(v2058)
  t278 = extract<23:16>(v2058)
  t279 = extract<15:8>(v2058)
  t280 = extract<63:56>(v2056)
  t281 = extract<55:48>(v2056)
  t282 = extract<47:40>(v2056)
  t283 = extract<39:32>(v2056)
  t284 = extract<31:24>(v2056)
  t285 = extract<23:16>(v2056)
  t286 = extract<15:8>(v2056)
  t287 = extract<63:56>(v2051)
  t288 = extract<55:48>(v2051)
  t289 = extract<47:40>(v2051)
  t290 = extract<39:32>(v2051)
  t291 = extract<31:24>(v2051)
  t292 = extract<23:16>(v2051)
  t293 = extract<15:8>(v2051)
  t294 = extract<63:56>(v2053)
  t295 = extract<55:48>(v2053)
  t296 = extract<47:40>(v2053)
  t297 = extract<39:32>(v2053)
  t298 = extract<31:24>(v2053)
  t299 = extract<23:16>(v2053)
  t300 = extract<15:8>(v2053)
  t301 = extract<63:56>(v2055)
  t302 = extract<55:48>(v2055)
  t303 = extract<47:40>(v2055)
  t304 = extract<39:32>(v2055)
  t305 = extract<31:24>(v2055)
  t306 = extract<23:16>(v2055)
  t307 = extract<15:8>(v2055)
  t308 = extract<63:56>(v2057)
  t309 = extract<55:48>(v2057)
  t310 = extract<47:40>(v2057)
  t311 = extract<39:32>(v2057)
  t312 = extract<31:24>(v2057)
  t313 = extract<23:16>(v2057)
  t314 = extract<15:8>(v2057)
  t315 = extract<63:56>(v2403)
  t316 = extract<55:48>(v2403)
  t317 = extract<47:40>(v2403)
  t318 = extract<39:32>(v2403)
  t319 = extract<31:24>(v2403)
  t320 = extract<23:16>(v2403)
  t321 = extract<15:8>(v2403)
  t322 = extract<63:56>(v2059)
  t323 = extract<55:48>(v2059)
  t324 = extract<47:40>(v2059)
  t325 = extract<39:32>(v2059)
  t326 = extract<31:24>(v2059)
  t327 = extract<23:16>(v2059)
  t328 = extract<15:8>(v2059)
  t329 = extract<63:56>(v2049)
  t330 = extract<55:48>(v2049)
  t331 = extract<47:40>(v2049)
  t332 = extract<39:32>(v2049)
  t333 = extract<31:24>(v2049)
  t334 = extract<23:16>(v2049)
  t335 = extract<15:8>(v2049)
  t336 = extract<63:56>(v3058)
  t337 = extract<55:48>(v3058)
  t338 = extract<47:40>(v3058)
  t339 = extract<39:32>(v3058)
  t340 = extract<31:24>(v3058)
  t341 = extract<23:16>(v3058)
  t342 = extract<15:8>(v3058)
  t343 = extract<63:56>(v3075)
  t344 = extract<55:48>(v3075)
  t345 = extract<47:40>(v3075)
  t346 = extract<39:32>(v3075)
  t347 = extract<31:24>(v3075)
  t348 = extract<23:16>(v3075)
  t349 = extract<15:8>(v3075)
  t350 = extract<63:56>(v3092)
  t351 = extract<55:48>(v3092)
  t352 = extract<47:40>(v3092)
  t353 = extract<39:32>(v3092)
  t354 = extract<31:24>(v3092)
  t355 = extract<23:16>(v3092)
  t356 = extract<15:8>(v3092)
  t357 = extract<63:56>(v3118)
  t358 = extract<55:48>(v3118)
  t359 = extract<47:40>(v3118)
  t360 = extract<39:32>(v3118)
  t361 = extract<31:24>(v3118)
  t362 = extract<23:16>(v3118)
  t363 = extract<15:8>(v3118)
  t364 = extract<31:0>(v2059)
  t365 = extract<63:56>(v3152)
  t366 = extract<55:48>(v3152)
  t367 = extract<47:40>(v3152)
  t368 = extract<39:32>(v3152)
  t369 = extract<31:24>(v3152)
  t370 = extract<23:16>(v3152)
  t371 = extract<15:8>(v3152)
  t372 = (0xf63d2073 - v3131)
  t373 = (v3931 + 0x7f7eda31)
  t374 = (v4616 - v4623)
  t375 = (extract<31:0>(v4642) & extract<31:0>(v4552))
  t376 = extract<63:56>(v4696)
  t377 = extract<55:48>(v4696)
  t378 = extract<47:40>(v4696)
  t379 = extract<39:32>(v4696)
  t380 = extract<31:24>(v4695)
  t381 = extract<23:16>(v4695)
  t382 = extract<15:8>(v4695)
  t383 = extract<63:56>(v6075)
  t384 = extract<55:48>(v6075)
  t385 = extract<47:40>(v6075)
  t386 = extract<39:32>(v6075)
  t387 = extract<31:24>(v6075)
  t388 = extract<23:16>(v6075)
  t389 = extract<15:8>(v6075)
  t390 = extract<31:0>(v6098)
  t391 = extract<63:56>(v6083)
  t392 = extract<55:48>(v6083)
  t393 = extract<47:40>(v6083)
  t394 = extract<39:32>(v6083)
  t395 = extract<31:24>(v6083)
  t396 = extract<23:16>(v6083)
  t397 = extract<15:8>(v6083)
  t398 = extract<63:56>(v6219)
  t399 = extract<55:48>(v6219)
  t400 = extract<47:40>(v6219)
  t401 = extract<39:32>(v6219)
  t402 = extract<31:24>(v6219)
  t403 = extract<23:16>(v6219)
  t404 = extract<15:8>(v6219)
  t405 = extract<63:56>(v6632)
  t406 = extract<55:48>(v6632)
  t407 = extract<47:40>(v6632)
  t408 = extract<39:32>(v6632)
  t409 = extract<31:24>(v6632)
  t410 = extract<23:16>(v6632)
  t411 = extract<15:8>(v6632)
  t412 = extract<63:56>(v6818)
  t413 = extract<55:48>(v6818)
  t414 = extract<47:40>(v6818)
  t415 = extract<39:32>(v6818)
  t416 = extract<31:24>(v6818)
  t417 = extract<23:16>(v6818)
  t418 = extract<15:8>(v6818)
  t419 = extract<63:56>(v7003)
  t420 = extract<55:48>(v7003)
  t421 = extract<47:40>(v7003)
  t422 = extract<39:32>(v7003)
  t423 = extract<31:24>(v7003)
  t424 = extract<23:16>(v7003)
  t425 = extract<15:8>(v7003)
  t426 = extract<63:56>(v7126)
  t427 = extract<55:48>(v7126)
  t428 = extract<47:40>(v7126)
  t429 = extract<39:32>(v7126)
  t430 = extract<31:24>(v7126)
  t431 = extract<23:16>(v7126)
  t432 = extract<15:8>(v7126)
  t433 = extract<63:56>(v7310)
  t434 = extract<55:48>(v7310)
  t435 = extract<47:40>(v7310)
  t436 = extract<39:32>(v7310)
  t437 = extract<31:24>(v7310)
  t438 = extract<23:16>(v7310)
  t439 = extract<15:8>(v7310)
  t440 = extract<63:56>(v7337)
  t441 = extract<55:48>(v7337)
  t442 = extract<47:40>(v7337)
  t443 = extract<39:32>(v7337)
  t444 = extract<31:24>(v7337)
  t445 = extract<23:16>(v7337)
  t446 = extract<15:8>(v7337)
  t447 = extract<63:56>(v7563)
  t448 = extract<55:48>(v7563)
  t449 = extract<47:40>(v7563)
  t450 = extract<39:32>(v7563)
  t451 = extract<31:24>(v7563)
  t452 = extract<23:16>(v7563)
  t453 = extract<15:8>(v7563)
  t454 = extract<63:56>(v7592)
  t455 = extract<55:48>(v7592)
  t456 = extract<47:40>(v7592)
  t457 = extract<39:32>(v7592)
  t458 = extract<31:24>(v7592)
  t459 = extract<23:16>(v7592)
  t460 = extract<15:8>(v7592)
  t461 = extract<63:56>(v7630)
  t462 = extract<55:48>(v7630)
  t463 = extract<47:40>(v7630)
  t464 = extract<39:32>(v7630)
  t465 = extract<31:24>(v7630)
  t466 = extract<23:16>(v7630)
  t467 = extract<15:8>(v7630)
  t468 = extract<63:56>(v7645)
  t469 = extract<55:48>(v7645)
  t470 = extract<47:40>(v7645)
  t471 = extract<39:32>(v7645)
  t472 = extract<31:24>(v7645)
  t473 = extract<23:16>(v7645)
  t474 = extract<15:8>(v7645)
  t475 = extract<63:56>(v7684)
  t476 = extract<55:48>(v7684)
  t477 = extract<47:40>(v7684)
  t478 = extract<39:32>(v7684)
  t479 = extract<31:24>(v7684)
  t480 = extract<23:16>(v7684)
  t481 = extract<15:8>(v7684)
  t482 = extract<63:56>(v7697)
  t483 = extract<55:48>(v7697)
  t484 = extract<47:40>(v7697)
  t485 = extract<39:32>(v7697)
  t486 = extract<31:24>(v7697)
  t487 = extract<23:16>(v7697)
  t488 = extract<15:8>(v7697)
  t489 = extract<63:56>(v7710)
  t490 = extract<55:48>(v7710)
  t491 = extract<47:40>(v7710)
  t492 = extract<39:32>(v7710)
  t493 = extract<31:24>(v7710)
  t494 = extract<23:16>(v7710)
  t495 = extract<15:8>(v7710)
  t496 = extract<63:56>(v7898)
  t497 = extract<55:48>(v7898)
  t498 = extract<47:40>(v7898)
  t499 = extract<39:32>(v7898)
  t500 = extract<31:24>(v7898)
  t501 = extract<23:16>(v7898)
  t502 = extract<15:8>(v7898)
  t503 = extract<63:56>(v7915)
  t504 = extract<55:48>(v7915)
  t505 = extract<47:40>(v7915)
  t506 = extract<39:32>(v7915)
  t507 = extract<31:24>(v7915)
  t508 = extract<23:16>(v7915)
  t509 = extract<15:8>(v7915)
  t510 = extract<31:0>(v7441)
  t511 = extract<63:56>(v7946)
  t512 = extract<55:48>(v7946)
  t513 = extract<47:40>(v7946)
  t514 = extract<39:32>(v7946)
  t515 = extract<31:24>(v7946)
  t516 = extract<23:16>(v7946)
  t517 = extract<15:8>(v7946)
  t518 = (0xe3424d14 - extract<31:0>(v8759))
  t519 = (v8761 + 0x1cbdb2ec)
  t520 = (extract<31:0>(v8783) - extract<31:0>(v8759))
  t521 = (v8785 - v8770)
  t522 = (v8770 + extract<31:0>(v8759))
  t523 = extract<31:24>(v8803)
  t524 = extract<23:16>(v8803)
  t525 = extract<15:8>(v8803)
  t526 = extract<7:0>(v8803)
  t527 = extract<63:56>(v11233)
  t528 = extract<55:48>(v11233)
  t529 = extract<47:40>(v11233)
  t530 = extract<39:32>(v11233)
  t531 = extract<31:24>(v11233)
  t532 = extract<23:16>(v11233)
  t533 = extract<15:8>(v11233)
  t534 = extract<63:56>(v11323)
  t535 = extract<55:48>(v11323)
  t536 = extract<47:40>(v11323)
  t537 = extract<39:32>(v11323)
  t538 = extract<31:24>(v11323)
  t539 = extract<23:16>(v11323)
  t540 = extract<15:8>(v11323)
  t541 = extract<63:56>(v11540)
  t542 = extract<55:48>(v11540)
  t543 = extract<47:40>(v11540)
  t544 = extract<39:32>(v11540)
  t545 = extract<31:24>(v11540)
  t546 = extract<23:16>(v11540)
  t547 = extract<15:8>(v11540)
  t548 = extract<63:56>(v11946)
  t549 = extract<55:48>(v11946)
  t550 = extract<47:40>(v11946)
  t551 = extract<39:32>(v11946)
  t552 = extract<31:24>(v11946)
  t553 = extract<23:16>(v11946)
  t554 = extract<15:8>(v11946)
  t555 = extract<63:56>(v11959)
  t556 = extract<55:48>(v11959)
  t557 = extract<47:40>(v11959)
  t558 = extract<39:32>(v11959)
  t559 = extract<31:24>(v11959)
  t560 = extract<23:16>(v11959)
  t561 = extract<15:8>(v11959)
  t562 = extract<63:56>(v11858)
  t563 = extract<55:48>(v11858)
  t564 = extract<47:40>(v11858)
  t565 = extract<39:32>(v11858)
  t566 = extract<31:24>(v11858)
  t567 = extract<23:16>(v11858)
  t568 = extract<15:8>(v11858)
  t569 = extract<63:56>(v12253)
  t570 = extract<55:48>(v12253)
  t571 = extract<47:40>(v12253)
  t572 = extract<39:32>(v12253)
  t573 = extract<31:24>(v12253)
  t574 = extract<23:16>(v12253)
  t575 = extract<15:8>(v12253)
  t576 = extract<63:56>(v12411)
  t577 = extract<55:48>(v12411)
  t578 = extract<47:40>(v12411)
  t579 = extract<39:32>(v12411)
  t580 = extract<31:24>(v12411)
  t581 = extract<23:16>(v12411)
  t582 = extract<15:8>(v12411)
  t583 = extract<63:56>(v12617)
  t584 = extract<55:48>(v12617)
  t585 = extract<47:40>(v12617)
  t586 = extract<39:32>(v12617)
  t587 = extract<31:24>(v12617)
  t588 = extract<23:16>(v12617)
  t589 = extract<15:8>(v12617)
  t590 = extract<63:56>(v12632)
  t591 = extract<55:48>(v12632)
  t592 = extract<47:40>(v12632)
  t593 = extract<39:32>(v12632)
  t594 = extract<31:24>(v12632)
  t595 = extract<23:16>(v12632)
  t596 = extract<15:8>(v12632)
  t597 = extract<63:56>(v12645)
  t598 = extract<55:48>(v12645)
  t599 = extract<47:40>(v12645)
  t600 = extract<39:32>(v12645)
  t601 = extract<31:24>(v12645)
  t602 = extract<23:16>(v12645)
  t603 = extract<15:8>(v12645)
  t604 = extract<63:56>(v12851)
  t605 = extract<55:48>(v12851)
  t606 = extract<47:40>(v12851)
  t607 = extract<39:32>(v12851)
  t608 = extract<31:24>(v12851)
  t609 = extract<23:16>(v12851)
  t610 = extract<15:8>(v12851)
  t611 = extract<63:56>(v12978)
  t612 = extract<55:48>(v12978)
  t613 = extract<47:40>(v12978)
  t614 = extract<39:32>(v12978)
  t615 = extract<31:24>(v12978)
  t616 = extract<23:16>(v12978)
  t617 = extract<15:8>(v12978)
  t618 = extract<63:56>(v13043)
  t619 = extract<55:48>(v13043)
  t620 = extract<47:40>(v13043)
  t621 = extract<39:32>(v13043)
  t622 = extract<31:24>(v13043)
  t623 = extract<23:16>(v13043)
  t624 = extract<15:8>(v13043)
  t625 = extract<63:56>(v13072)
  t626 = extract<55:48>(v13072)
  t627 = extract<47:40>(v13072)
  t628 = extract<39:32>(v13072)
  t629 = extract<31:24>(v13072)
  t630 = extract<23:16>(v13072)
  t631 = extract<15:8>(v13072)
  t632 = extract<63:56>(v13271)
  t633 = extract<55:48>(v13271)
  t634 = extract<47:40>(v13271)
  t635 = extract<39:32>(v13271)
  t636 = extract<31:24>(v13271)
  t637 = extract<23:16>(v13271)
  t638 = extract<15:8>(v13271)
  t639 = extract<63:56>(v13247)
  t640 = extract<55:48>(v13247)
  t641 = extract<47:40>(v13247)
  t642 = extract<39:32>(v13247)
  t643 = extract<31:24>(v13247)
  t644 = extract<23:16>(v13247)
  t645 = extract<15:8>(v13247)
  t646 = extract<63:56>(v13269)
  t647 = extract<55:48>(v13269)
  t648 = extract<47:40>(v13269)
  t649 = extract<39:32>(v13269)
  t650 = extract<31:24>(v13269)
  t651 = extract<23:16>(v13269)
  t652 = extract<15:8>(v13269)
  t653 = extract<63:56>(v13255)
  t654 = extract<55:48>(v13255)
  t655 = extract<47:40>(v13255)
  t656 = extract<39:32>(v13255)
  t657 = extract<31:24>(v13255)
  t658 = extract<23:16>(v13255)
  t659 = extract<15:8>(v13255)
  t660 = extract<63:56>(v13287)
  t661 = extract<55:48>(v13287)
  t662 = extract<47:40>(v13287)
  t663 = extract<39:32>(v13287)
  t664 = extract<31:24>(v13287)
  t665 = extract<23:16>(v13287)
  t666 = extract<15:8>(v13287)
  t667 = extract<63:56>(v13277)
  t668 = extract<55:48>(v13277)
  t669 = extract<47:40>(v13277)
  t670 = extract<39:32>(v13277)
  t671 = extract<31:24>(v13277)
  t672 = extract<23:16>(v13277)
  t673 = extract<15:8>(v13277)
  t674 = extract<63:56>(v13285)
  t675 = extract<55:48>(v13285)
  t676 = extract<47:40>(v13285)
  t677 = extract<39:32>(v13285)
  t678 = extract<31:24>(v13285)
  t679 = extract<23:16>(v13285)
  t680 = extract<15:8>(v13285)
  t681 = extract<63:56>(v13291)
  t682 = extract<55:48>(v13291)
  t683 = extract<47:40>(v13291)
  t684 = extract<39:32>(v13291)
  t685 = extract<31:24>(v13291)
  t686 = extract<23:16>(v13291)
  t687 = extract<15:8>(v13291)
  t688 = extract<7:0>(v13592)
  t689 = (0x2 * extract<7:0>(v13592))
  t690 = (0x3 * extract<7:0>(v13592))
  t691 = (0x4 * extract<7:0>(v13592))
  t692 = (0x5 * extract<7:0>(v13592))
  t693 = (0x6 * extract<7:0>(v13592))
  t694 = (0x7 * extract<7:0>(v13592))
  t695 = (0x8 * extract<7:0>(v13592))
  t696 = (0x9 * extract<7:0>(v13592))
  t697 = (0xa * extract<7:0>(v13592))
  t698 = (0xb * extract<7:0>(v13592))
  t699 = (0xc * extract<7:0>(v13592))
  t700 = (0xd * extract<7:0>(v13592))
  t701 = (0xe * extract<7:0>(v13592))
  t702 = (0xf * extract<7:0>(v13592))
  t703 = (0x10 * extract<7:0>(v13592))
  t704 = (0x11 * extract<7:0>(v13592))
  t705 = (0x12 * extract<7:0>(v13592))
  t706 = (0x13 * extract<7:0>(v13592))
  t707 = (0x14 * extract<7:0>(v13592))
  t708 = (0x15 * extract<7:0>(v13592))
  t709 = (0x16 * extract<7:0>(v13592))
  t710 = (0x17 * extract<7:0>(v13592))
  t711 = (0x18 * extract<7:0>(v13592))
  t712 = (0x19 * extract<7:0>(v13592))
  t713 = (0x1a * extract<7:0>(v13592))
  t714 = (0x1b * extract<7:0>(v13592))
  t715 = (0x1c * extract<7:0>(v13592))
  t716 = (0x1d * extract<7:0>(v13592))
  t717 = (0x1e * extract<7:0>(v13592))
  t718 = (0x1f * extract<7:0>(v13592))
  t719 = (0x20 * extract<7:0>(v13592))
  t720 = (0x21 * extract<7:0>(v13592))
  t721 = (0x22 * extract<7:0>(v13592))
  t722 = (0x23 * extract<7:0>(v13592))
  t723 = (0x24 * extract<7:0>(v13592))
  t724 = (0x25 * extract<7:0>(v13592))
  t725 = (0x26 * extract<7:0>(v13592))
  t726 = (0x27 * extract<7:0>(v13592))
  t727 = (0x28 * extract<7:0>(v13592))
  t728 = (0x29 * extract<7:0>(v13592))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14163b969: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f7bafe: mov rbp, rsp
    rbp = v2770;

    // 0x140f7bb08: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140f7bb14: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x140f7bb3f: mov rsi, rcx
    rsi = v2838;

    // 0x140f7bb56: mov rcx, rdx
    rcx = v2792;

    // 0x140f7bb70: mov r9, rsi
    r9 = v2840;

    // 0x140f7bb73: lea rax, [rdx + r13]
    rax = v2851;

    // 0x140f7bbac: sub rsi, rdx
    rsi = v2931;

    // 0x140f7bbc0: add rax, rdi
    rax = v2887;

    // 0x140f7bbf8: sub rsi, rdx
    rsi = v3011;

    // 0x140f7bbfb: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140f7bc03: sub rsi, rdi
    rsi = v3019;

    // 0x140f7bc13: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140f7bc23: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140f7bc2c: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x140f7bc34: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140f7bc3c: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x140f7bc4b: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140f7bc57: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x140f7bc66: mov edi, dword ptr [r12 + 0x158]
    rdi = t1;

    // 0x140f7bc78: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x140f7bcc3: sub rax, rdx
    rax = v3226;

    // 0x140f7bce3: sub rax, rdx
    rax = v3261;

    // 0x140f7bce6: add rdx, r13
    rdx = v2851;

    // 0x140f7bced: add rdx, rdi
    rdx = v3277;

    // 0x140f7bcf0: sub rax, rdi
    rax = v3269;

    // 0x140f7bd29: mov r12, r9
    r12 = v2885;

    // 0x140f7bd3c: sub rax, rdx
    rax = v3372;

    // 0x140f7bd5c: sub r8, rdx
    r8 = v3407;

    // 0x140f7bd5f: lea rax, [rdx + r13]
    rax = v2851;

    // 0x140f7bd67: add rax, rdi
    rax = v3423;

    // 0x140f7bd6a: sub r8, rdi
    r8 = v3415;

    // 0x140f7bd97: mov r8, rsi
    r8 = v3457;

    // 0x140f7bda7: mov r9, rsi
    r9 = v3485;

    // 0x140f7bde0: mov rdi, r11
    rdi = v3536;

    // 0x140f7bde3: sub rdi, r9
    rdi = v3559;

    // 0x140f7bdfe: add r9, rsi
    r9 = v3575;

    // 0x140f7be01: add r9, rdi
    r9 = v3594;

    // 0x140f7be08: mov rsi, r14
    rsi = v3000;

    // 0x140f7be2c: mov r14, r12
    r14 = v3361;

    // 0x140f7be43: sub rax, rdx
    rax = v3669;

    // 0x140f7be63: sub rax, rdx
    rax = v3704;

    // 0x140f7be66: add rdx, r13
    rdx = v2851;

    // 0x140f7be6d: add rdx, rdi
    rdx = v3720;

    // 0x140f7be74: sub rax, rdi
    rax = v3712;

    // 0x140f7beb9: sub rax, rdx
    rax = v3820;

    // 0x140f7bed9: sub rax, rdx
    rax = v3855;

    // 0x140f7bedc: add rdx, r13
    rdx = v2851;

    // 0x140f7bee3: add rdx, r8
    rdx = v3871;

    // 0x140f7beea: sub rax, r8
    rax = v3863;

    // 0x140f7bf03: mov eax, dword ptr [rbp - 0x10]
    rax = t1;

    // 0x140f7bf06: sub edi, eax
    rdi = t2;

    // 0x140f7bf08: add edi, 0x7f7eda31
    rdi = t3;

    // 0x140f7bf11: add edi, eax
    rdi = t1;

    // 0x140f7bf44: sub rax, r11
    rax = v4001;

    // 0x140f7bf64: add r13, r11
    r13 = v2851;

    // 0x140f7bf67: sub rax, r11
    rax = v4036;

    // 0x140f7bf72: add r13, r14
    r13 = v4044;

    // 0x140f7bf79: sub rax, r14
    rax = v4052;

    // 0x140f7bfcb: sub r14, r11
    r14 = v4172;

    // 0x140f7bfdf: add rcx, r11
    rcx = v4198;

    // 0x140f7bff9: mov r13, rbx
    r13 = v3088;

    // 0x140f7bffc: xor r13, r11
    r13 = t4;

    // 0x140f7bfff: imul r13, r11
    r13 = t5;

    // 0x140f7c003: mov rcx, r13
    rcx = v4235;

    // 0x140f7c006: shr rcx, 0x3c
    rcx = t6;

    // 0x140f7c00a: mov r14, r13
    r14 = v4235;

    // 0x140f7c00d: shr r14, 0x20
    r14 = t7;

    // 0x140f7c011: shr r14, cl
    r14 = t8;

    // 0x140f7c014: mov r15, rsi
    r15 = v3614;

    // 0x140f7c01b: add rdx, rax
    rdx = v4216;

    // 0x140f7c022: xor r14, r13
    r14 = t9;

    // 0x140f7c025: imul r14, r11
    r14 = t10;

    // 0x140f7c033: mov r13, rbx
    r13 = v3088;

    // 0x140f7c036: xor r13, rax
    r13 = t11;

    // 0x140f7c039: imul r13, rax
    r13 = t12;

    // 0x140f7c03d: mov rcx, r13
    rcx = v4311;

    // 0x140f7c040: shr rcx, 0x3c
    rcx = t13;

    // 0x140f7c044: mov r11, r13
    r11 = v4311;

    // 0x140f7c047: shr r11, 0x20
    r11 = t14;

    // 0x140f7c04b: shr r11, cl
    r11 = t15;

    // 0x140f7c04e: xor r11, r13
    r11 = t16;

    // 0x140f7c051: imul r11, rax
    r11 = t17;

    // 0x140f7c055: xor r14, r11
    r14 = t18;

    // 0x140f7c062: mov rsi, rbx
    rsi = v3088;

    // 0x140f7c065: xor rsi, rdx
    rsi = t19;

    // 0x140f7c068: imul rsi, rdx
    rsi = t20;

    // 0x140f7c06c: mov rcx, rsi
    rcx = v4369;

    // 0x140f7c06f: shr rcx, 0x3c
    rcx = t21;

    // 0x140f7c073: mov rax, rsi
    rax = v4369;

    // 0x140f7c076: shr rax, 0x20
    rax = t22;

    // 0x140f7c07a: shr rax, cl
    rax = t23;

    // 0x140f7c087: add r13, r14
    r13 = t24;

    // 0x140f7c08a: xor rax, rsi
    rax = t25;

    // 0x140f7c08d: imul rax, rdx
    rax = t26;

    // 0x140f7c091: xor rax, r11
    rax = t27;

    // 0x140f7c09e: mov rsi, rbx
    rsi = v3088;

    // 0x140f7c0a1: xor rsi, rdx
    rsi = t28;

    // 0x140f7c0a4: imul rsi, rdx
    rsi = t29;

    // 0x140f7c0a8: mov rcx, rsi
    rcx = v4437;

    // 0x140f7c0ab: shr rcx, 0x3c
    rcx = t30;

    // 0x140f7c0af: mov r14, rsi
    r14 = v4437;

    // 0x140f7c0b2: shr r14, 0x20
    r14 = t31;

    // 0x140f7c0b6: shr r14, cl
    r14 = t32;

    // 0x140f7c0c3: xor rcx, rax
    rcx = t33;

    // 0x140f7c0c6: xor r14, rsi
    r14 = t34;

    // 0x140f7c0c9: imul r14, rdx
    r14 = t35;

    // 0x140f7c0cd: xor r14, r11
    r14 = t36;

    // 0x140f7c0da: xor rax, r14
    rax = t37;

    // 0x140f7c0ec: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4104;

    // 0x140f7c0fb: or rax, rcx
    rax = t38;

    // 0x140f7c0fe: sete r14b
    r14 = t39;

    // 0x140f7c10c: xor rbx, rax
    rbx = t40;

    // 0x140f7c10f: imul rbx, rax
    rbx = t41;

    // 0x140f7c113: mov rcx, rbx
    rcx = v4563;

    // 0x140f7c116: shr rcx, 0x3c
    rcx = t42;

    // 0x140f7c11a: mov rdx, rbx
    rdx = v4563;

    // 0x140f7c11d: shr rdx, 0x20
    rdx = t43;

    // 0x140f7c121: shr rdx, cl
    rdx = t44;

    // 0x140f7c124: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3732;

    // 0x140f7c12c: xor rdx, rbx
    rdx = t45;

    // 0x140f7c12f: imul rdx, rax
    rdx = t46;

    // 0x140f7c133: xor rdx, r11
    rdx = t47;

    // 0x140f7c145: sete cl
    rcx = t48;

    // 0x140f7c148: mov r9, rcx
    r9 = v4640;

    // 0x140f7c155: mov r12, qword ptr [rbp - 0x20]
    r12 = v3165;

    // 0x140f7c159: mov rdx, r12
    rdx = v4646;

    // 0x140f7c15c: xor rdx, rax
    rdx = v4644;

    // 0x140f7c163: mov rcx, rdx
    rcx = v4657;

    // 0x140f7c16a: mov rsi, rdx
    rsi = v4657;

    // 0x140f7c174: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3883;

    // 0x140f7c17c: and r9d, r14d
    r9 = t49;

    // 0x140f7c194: mov rdi, r12
    rdi = v4646;

    // 0x140f7c197: xor rdi, rdx
    rdi = v4725;

    // 0x140f7c19e: mov rcx, rdi
    rcx = v4736;

    // 0x140f7c1a5: mov rax, rdi
    rax = v4736;

    // 0x140f7c1c3: mov rdi, r12
    rdi = v4646;

    // 0x140f7c1c6: xor rdi, rdx
    rdi = v4783;

    // 0x140f7c1cd: mov rcx, rdi
    rcx = v4794;

    // 0x140f7c1d4: mov r8, rdi
    r8 = v4794;

    // 0x140f7c202: imul r13, r9
    r13 = t50;

    // 0x140f7c206: mov r15, r10
    r15 = v2805;

    // 0x140f7c215: mov r10, qword ptr [rbp - 0x18]
    r10 = v3654;

    // 0x140f7c22a: sub rdx, r13
    rdx = t51;

    // 0x140f7c234: sete bl
    rbx = t52;

    // 0x140f7c241: mov rdi, r12
    rdi = v4646;

    // 0x140f7c244: xor rdi, rsi
    rdi = v4923;

    // 0x140f7c24b: mov rcx, rdi
    rcx = v4934;

    // 0x140f7c252: mov r8, rdi
    r8 = v4934;

    // 0x140f7c27c: mov r8, rsi
    r8 = v5005;

    // 0x140f7c289: mov rdi, r12
    rdi = v4646;

    // 0x140f7c28c: xor rdi, rsi
    rdi = v5009;

    // 0x140f7c293: mov rcx, rdi
    rcx = v5020;

    // 0x140f7c29a: mov r11, rdi
    r11 = v5020;

    // 0x140f7c2c0: add rdx, r13
    rdx = v4859;

    // 0x140f7c2c3: mov rax, r11
    rax = v5080;

    // 0x140f7c2c6: sub rax, rdx
    rax = t53;

    // 0x140f7c2d3: add r14, rax
    r14 = t54;

    // 0x140f7c2da: add r14, rdx
    r14 = v5098;

    // 0x140f7c2e7: mov r8, r12
    r8 = v4646;

    // 0x140f7c2ea: mov rdi, r12
    rdi = v4646;

    // 0x140f7c2ed: xor rdi, rsi
    rdi = v5138;

    // 0x140f7c2f4: mov rcx, rdi
    rcx = v5151;

    // 0x140f7c2fb: mov rdx, rdi
    rdx = v5151;

    // 0x140f7c30f: mov rbx, r12
    rbx = v4646;

    // 0x140f7c312: xor rbx, r11
    rbx = v5180;

    // 0x140f7c319: mov rcx, rbx
    rcx = v5191;

    // 0x140f7c320: mov rax, rbx
    rax = v5191;

    // 0x140f7c352: mov rdi, r12
    rdi = v4646;

    // 0x140f7c355: xor rdi, rdx
    rdi = v5258;

    // 0x140f7c35c: mov rcx, rdi
    rcx = v5269;

    // 0x140f7c363: mov r11, rdi
    r11 = v5269;

    // 0x140f7c38b: mov r10, qword ptr [rbp - 0x40]
    r10 = v2920;

    // 0x140f7c39c: sub r13, r14
    r13 = t55;

    // 0x140f7c3bd: mov rdi, r8
    rdi = v5140;

    // 0x140f7c3c0: xor rdi, rsi
    rdi = v5383;

    // 0x140f7c3c7: mov rcx, rdi
    rcx = v5394;

    // 0x140f7c3ce: mov r11, rdi
    r11 = v5394;

    // 0x140f7c3d8: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4075;

    // 0x140f7c3dc: mov r9, qword ptr [rbp - 0x10]
    r9 = v4523;

    // 0x140f7c3e0: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4270;

    // 0x140f7c414: mov r9, rsi
    r9 = v5491;

    // 0x140f7c425: xor r8, rsi
    r8 = v5511;

    // 0x140f7c42c: mov rcx, r8
    rcx = v5520;

    // 0x140f7c433: mov rdx, r8
    rdx = v5520;

    // 0x140f7c447: sub rdx, r14
    rdx = t56;

    // 0x140f7c44a: sub rdx, r13
    rdx = v5567;

    // 0x140f7c457: mov r8, qword ptr [rbp - 0x70]
    r8 = v3105;

    // 0x140f7c45b: mov r11, r8
    r11 = v5585;

    // 0x140f7c45e: xor r11, rsi
    r11 = v5583;

    // 0x140f7c465: mov rcx, r11
    rcx = v5596;

    // 0x140f7c46c: mov rdi, r11
    rdi = v5596;

    // 0x140f7c480: add r10, rdx
    r10 = t57;

    // 0x140f7c494: mov rsi, r8
    rsi = v5585;

    // 0x140f7c497: xor rsi, rdx
    rsi = v5646;

    // 0x140f7c49e: mov rcx, rsi
    rcx = v5657;

    // 0x140f7c4a5: mov r11, rsi
    r11 = v5657;

    // 0x140f7c4ba: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4264;

    // 0x140f7c4ca: add rsi, r14
    rsi = v5130;

    // 0x140f7c4d7: sub r15, rsi
    r15 = t58;

    // 0x140f7c506: mov rax, r8
    rax = v5585;

    // 0x140f7c509: xor rax, r11
    rax = v5775;

    // 0x140f7c510: mov rcx, rax
    rcx = v5786;

    // 0x140f7c517: mov rbx, rax
    rbx = v5786;

    // 0x140f7c54a: mov rax, r8
    rax = v5585;

    // 0x140f7c54d: xor rax, r11
    rax = v5859;

    // 0x140f7c554: mov rcx, rax
    rcx = v5870;

    // 0x140f7c55b: mov rbx, rax
    rbx = v5870;

    // 0x140f7c586: mov r11, rax
    r11 = v5931;

    // 0x140f7c593: xor r8, rax
    r8 = v5940;

    // 0x140f7c59a: mov rcx, r8
    rcx = v5949;

    // 0x140f7c5a1: mov rbx, r8
    rbx = v5949;

    // 0x140f7c5b8: sub rbx, r14
    rbx = t59;

    // 0x140f7c5bb: sub rbx, r13
    rbx = v6003;

    // 0x140f7c5be: sub rbx, r10
    rbx = v6011;

    // 0x140f7c5c1: sub rbx, r15
    rbx = v6019;

    // 0x140f7c5ce: add rax, rbx
    rax = t60;

    // 0x140f7c5d1: add rsi, qword ptr [rbp - 0x78]
    rsi = t61;

    // 0x140f7c5d5: add rsi, r15
    rsi = v6045;

    // 0x140f7c5e2: add rcx, rsi
    rcx = t62;

    // 0x140f7c5e9: add rcx, rax
    rcx = v6063;

    // 0x140f7c5ec: mov rdi, rcx
    rdi = v6075;

    // 0x140f7c5f3: mov cl, byte ptr [rbp - 2]
    rcx = t63;

    // 0x140f7c5f6: mov bl, byte ptr [rbp - 1]
    rbx = t64;

    // 0x140f7c5f9: or cl, bl
    rcx = t65;

    // 0x140f7c5fb: mov eax, ebx
    rax = t66;

    // 0x140f7c600: or al, dl
    rax = t67;

    // 0x140f7c602: and al, cl
    rax = t67;

    // 0x140f7c604: or bl, byte ptr [rbp - 0x68]
    rbx = t68;

    // 0x140f7c607: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3058;

    // 0x140f7c60e: mov r9, qword ptr [rbp - 0x20]
    r9 = v3165;

    // 0x140f7c612: sub rsi, r9
    rsi = v6133;

    // 0x140f7c61b: mov r8, qword ptr [rbp - 0x18]
    r8 = v5051;

    // 0x140f7c61f: or rbx, r8
    rbx = v6147;

    // 0x140f7c626: setne cl
    rcx = t63;

    // 0x140f7c629: or cl, dl
    rcx = t63;

    // 0x140f7c62b: and cl, al
    rcx = t63;

    // 0x140f7c637: mov r12, r11
    r12 = v5978;

    // 0x140f7c63a: imul rcx, rsi
    rcx = v6137;

    // 0x140f7c63e: add rcx, r9
    rcx = v6215;

    // 0x140f7c641: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2673;

    // 0x140f7c65a: mov r14, qword ptr [rbp - 0x80]
    r14 = v4863;

    // 0x140f7c661: mov rax, qword ptr [rbp - 0x58]
    rax = v3075;

    // 0x140f7c665: sub rax, qword ptr [rbp - 0x30]
    rax = t69;

    // 0x140f7c669: sub rax, rsi
    rax = t70;

    // 0x140f7c676: add rdi, rax
    rdi = t71;

    // 0x140f7c68a: mov r10, rax
    r10 = v6292;

    // 0x140f7c68d: mov r11, qword ptr [rbp - 0x10]
    r11 = v5732;

    // 0x140f7c691: mov rdx, r11
    rdx = v6302;

    // 0x140f7c694: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4882;

    // 0x140f7c698: or rdx, rcx
    rdx = v6306;

    // 0x140f7c6a5: mov rax, qword ptr [rbp - 0x28]
    rax = v4696;

    // 0x140f7c6a9: imul r15, rax
    r15 = t72;

    // 0x140f7c6b7: add r9, r15
    r9 = t73;

    // 0x140f7c6c2: or rdx, rax
    rdx = v6317;

    // 0x140f7c6c5: or rdx, r12
    rdx = v6348;

    // 0x140f7c6c8: mov rax, r8
    rax = v6154;

    // 0x140f7c6cb: or rdx, r8
    rdx = v6355;

    // 0x140f7c6d6: sub r15, r9
    r15 = v6319;

    // 0x140f7c6e1: sub r15, rax
    r15 = v6386;

    // 0x140f7c6ee: add rcx, r15
    rcx = t74;

    // 0x140f7c6f1: mov rax, qword ptr [rbp - 0x90]
    rax = v5357;

    // 0x140f7c700: sub r15, rcx
    r15 = v6409;

    // 0x140f7c70d: add rcx, r15
    rcx = t75;

    // 0x140f7c710: mov r9, qword ptr [rbp - 0x48]
    r9 = v5491;

    // 0x140f7c71c: or r9, rax
    r9 = v6427;

    // 0x140f7c71f: mov r8, rbx
    r8 = v6156;

    // 0x140f7c722: imul r8, rdi
    r8 = v6282;

    // 0x140f7c733: add rsi, r8
    rsi = t76;

    // 0x140f7c736: sub r10, rsi
    r10 = t77;

    // 0x140f7c743: add rax, r10
    rax = t78;

    // 0x140f7c757: sub r10, rsi
    r10 = t79;

    // 0x140f7c75a: sub r10, rax
    r10 = v6540;

    // 0x140f7c767: add rcx, r10
    rcx = t80;

    // 0x140f7c76a: sub rdi, r8
    rdi = t81;

    // 0x140f7c76d: sub rdi, rax
    rdi = v6566;

    // 0x140f7c770: add rsi, qword ptr [rbp - 0x30]
    rsi = t82;

    // 0x140f7c774: add rsi, rax
    rsi = v6582;

    // 0x140f7c77b: sub rdi, rcx
    rdi = v6574;

    // 0x140f7c77e: add rsi, rcx
    rsi = v6590;

    // 0x140f7c78b: add rax, rsi
    rax = t83;

    // 0x140f7c792: add rax, rdi
    rax = v6620;

    // 0x140f7c7a6: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3092;

    // 0x140f7c7ad: sub rsi, rax
    rsi = t84;

    // 0x140f7c7ba: add rcx, rsi
    rcx = t85;

    // 0x140f7c7bd: mov rsi, rbx
    rsi = v6156;

    // 0x140f7c7c0: imul rsi, rcx
    rsi = v6672;

    // 0x140f7c7d1: add rax, rsi
    rax = t86;

    // 0x140f7c7d4: sub rdi, rax
    rdi = t87;

    // 0x140f7c7e1: add r8, rdi
    r8 = t88;

    // 0x140f7c7f5: sub rdi, rax
    rdi = t89;

    // 0x140f7c7f8: sub rdi, r8
    rdi = v6734;

    // 0x140f7c805: add r10, rdi
    r10 = t90;

    // 0x140f7c808: sub rcx, rsi
    rcx = t91;

    // 0x140f7c80b: sub rcx, r8
    rcx = v6760;

    // 0x140f7c80e: add r8, rax
    r8 = v6695;

    // 0x140f7c815: sub rcx, r10
    rcx = v6768;

    // 0x140f7c818: add r8, r10
    r8 = v6776;

    // 0x140f7c825: add rax, r8
    rax = t92;

    // 0x140f7c82c: add rax, rcx
    rax = v6806;

    // 0x140f7c836: mov r8, qword ptr [rbp - 0x70]
    r8 = v3105;

    // 0x140f7c83a: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3481;

    // 0x140f7c851: mov rcx, rbx
    rcx = v6156;

    // 0x140f7c854: imul rcx, r8
    rcx = v6851;

    // 0x140f7c858: mov rax, qword ptr [rbp - 0xc0]
    rax = v3485;

    // 0x140f7c85f: mov rsi, rax
    rsi = v6865;

    // 0x140f7c869: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3536;

    // 0x140f7c870: mov rdi, r11
    rdi = v6881;

    // 0x140f7c876: sub rdi, rsi
    rdi = v6885;

    // 0x140f7c87c: sub r8, rsi
    r8 = v6901;

    // 0x140f7c87f: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3575;

    // 0x140f7c889: add rcx, rsi
    rcx = v6877;

    // 0x140f7c88c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5732;

    // 0x140f7c894: sub r8, rdi
    r8 = v6909;

    // 0x140f7c897: add rcx, rdi
    rcx = v6937;

    // 0x140f7c89e: add rcx, r8
    rcx = v6957;

    // 0x140f7c8a8: or rdx, r9
    rdx = v6364;

    // 0x140f7c8b5: imul rcx, rdx
    rcx = t93;

    // 0x140f7c8c3: add rdx, rcx
    rdx = t94;

    // 0x140f7c8c6: imul rdx, qword ptr [rbp - 0xd8]
    rdx = t95;

    // 0x140f7c8d5: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3152;

    // 0x140f7c8dc: sub rcx, r14
    rcx = t96;

    // 0x140f7c8e9: add rcx, rdx
    rcx = t97;

    // 0x140f7c8ec: imul rbx, rcx
    rbx = v7030;

    // 0x140f7c8f0: sub rax, rbx
    rax = t98;

    // 0x140f7c8f7: sub r11, rbx
    r11 = t99;

    // 0x140f7c8fa: sub rcx, rbx
    rcx = t100;

    // 0x140f7c8fd: add rbx, r10
    rbx = t101;

    // 0x140f7c900: sub r11, rax
    r11 = v7054;

    // 0x140f7c903: sub rcx, rax
    rcx = v7062;

    // 0x140f7c906: add rbx, rax
    rbx = v7070;

    // 0x140f7c90d: sub rcx, r11
    rcx = v7086;

    // 0x140f7c910: add rbx, r11
    rbx = v7094;

    // 0x140f7c917: add rbx, rcx
    rbx = v7114;

    // 0x140f7c92f: add rax, qword ptr [rbp - 0x60]
    rax = v7147;

    // 0x140f7c944: imul rax, qword ptr [rbp - 0x28]
    rax = t102;

    // 0x140f7c949: mov r8, qword ptr [rbp - 0x58]
    r8 = v6464;

    // 0x140f7c94d: sub r15, r8
    r15 = v6444;

    // 0x140f7c95a: add rcx, r15
    rcx = t103;

    // 0x140f7c961: sub r15, rcx
    r15 = v7182;

    // 0x140f7c96e: add rdx, r15
    rdx = t104;

    // 0x140f7c975: add rax, qword ptr [rbp - 0x30]
    rax = t105;

    // 0x140f7c979: add rax, qword ptr [rbp - 0x20]
    rax = v7226;

    // 0x140f7c97d: add rax, qword ptr [rbp - 0x18]
    rax = v7234;

    // 0x140f7c981: add rax, qword ptr [rbp - 0x68]
    rax = v7242;

    // 0x140f7c985: add rax, r8
    rax = v7250;

    // 0x140f7c988: add rax, rcx
    rax = v7258;

    // 0x140f7c98b: add rax, rdx
    rax = v7266;

    // 0x140f7c998: add rcx, rax
    rcx = t106;

    // 0x140f7c99b: add rcx, qword ptr [rbp - 0x40]
    rcx = t107;

    // 0x140f7c99f: mov r12, r13
    r12 = v6227;

    // 0x140f7c9a9: pop rbp
    rbp = v2057;

    // 0x14217adb3: mov rbp, rsp
    rbp = v7315;

    // 0x14217adbd: mov rax, qword ptr [r12]
    rax = v6083;

    // 0x14217adc8: mov r11, qword ptr [r12 + 0x198]
    r11 = v7155;

    // 0x14217adef: mov rdi, rcx
    rdi = v7378;

    // 0x14217adf2: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x14217ae01: mov rsi, rcx
    rsi = v7384;

    // 0x14217ae1b: imul rax, rdi
    rax = v7417;

    // 0x14217ae1f: mov r10, rdi
    r10 = v7380;

    // 0x14217ae2f: setb bl
    rbx = t108;

    // 0x14217ae68: imul rdx, rdi
    rdx = v7493;

    // 0x14217ae6c: mov r13, rdi
    r13 = v7464;

    // 0x14217ae82: mov r9, rdi
    r9 = v7524;

    // 0x14217aea5: mov rsi, qword ptr [r12 + 8]
    rsi = v6219;

    // 0x14217aeb4: mov rdx, qword ptr [r12 + 0x30]
    rdx = v6632;

    // 0x14217aec4: add rax, rdi
    rax = v7584;

    // 0x14217aed3: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x14217aedf: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x14217aee7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v6818;

    // 0x14217aefd: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v6961;

    // 0x14217af09: mov rdx, qword ptr [r12 + 0x100]
    rdx = v7003;

    // 0x14217af11: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x14217af1d: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x14217af2c: mov rdi, qword ptr [r12 + 0x170]
    rdi = v7126;

    // 0x14217af5d: mov rdi, rcx
    rdi = v7747;

    // 0x14217af74: mov r12, r10
    r12 = v7429;

    // 0x14217af77: imul rax, r10
    rax = v7778;

    // 0x14217af9b: imul rdi, r13
    rdi = v7819;

    // 0x14217afc2: mov r10, r15
    r10 = v7643;

    // 0x14217afcc: add rax, r8
    rax = v7876;

    // 0x14217afd9: imul rsi, rdx
    rsi = t109;

    // 0x14217afee: imul rdi, rdx
    rdi = t110;

    // 0x14217aff9: mov edx, ebx
    rdx = t111;

    // 0x14217affb: or dl, r9b
    rdx = t112;

    // 0x14217b005: add rdx, rsi
    rdx = v7898;

    // 0x14217b023: mov rdx, rcx
    rdx = v7747;

    // 0x14217b036: imul rbx, r12
    rbx = v7988;

    // 0x14217b05a: mov rcx, r13
    rcx = v7505;

    // 0x14217b05d: imul rdx, r13
    rdx = v8027;

    // 0x14217b08b: mov r8, r9
    r8 = v7526;

    // 0x14217b092: add rbx, rsi
    rbx = v8084;

    // 0x14217b0b9: mov r9, rdx
    r9 = v8119;

    // 0x14217b0c9: mov rsi, rdx
    rsi = v8158;

    // 0x14217b0e9: mov r14, rsi
    r14 = v8166;

    // 0x14217b0ec: mov r15, rsi
    r15 = v8166;

    // 0x14217b0f6: imul r14, r13
    r14 = v8195;

    // 0x14217b0fa: mov rax, rdx
    rax = v8187;

    // 0x14217b0fd: mov rdi, rdx
    rdi = v8187;

    // 0x14217b11b: mov r13, r9
    r13 = v8154;

    // 0x14217b128: mov r8, rdx
    r8 = v8243;

    // 0x14217b132: add r14, rax
    r14 = v8237;

    // 0x14217b142: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7382;

    // 0x14217b16d: imul r9, r12
    r9 = v8350;

    // 0x14217b191: imul rdx, rcx
    rdx = v8389;

    // 0x14217b1bb: mov r10, qword ptr [rbp - 0x28]
    r10 = v7526;

    // 0x14217b1c3: add r9, rsi
    r9 = v8444;

    // 0x14217b1c6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7669;

    // 0x14217b1e1: mov r13, rdx
    r13 = v8478;

    // 0x14217b1e4: imul r13, r12
    r13 = v8497;

    // 0x14217b1ec: mov rax, r15
    rax = v8197;

    // 0x14217b1f2: mov rsi, rcx
    rsi = v8035;

    // 0x14217b1f9: mov rdx, rdi
    rdx = v8216;

    // 0x14217b1ff: sub rdx, rax
    rdx = v8532;

    // 0x14217b205: add r13, rax
    r13 = v8526;

    // 0x14217b20c: add r13, rdx
    r13 = v8564;

    // 0x14217b220: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7747;

    // 0x14217b234: imul rdi, r12
    rdi = v8608;

    // 0x14217b258: imul rcx, rsi
    rcx = v8647;

    // 0x14217b25c: mov r8, rsi
    r8 = v8524;

    // 0x14217b283: mov r15, qword ptr [rbp - 0x20]
    r15 = v7874;

    // 0x14217b291: mov rsi, r10
    rsi = v8452;

    // 0x14217b294: add rdi, rdx
    rdi = v8717;

    // 0x14217b2a3: mov r10, qword ptr [rbp - 0xb0]
    r10 = v7697;

    // 0x14217b2aa: sub eax, r10d
    rax = t113;

    // 0x14217b2ad: add eax, 0x1cbdb2ec
    rax = t114;

    // 0x14217b2b2: imul eax, r8d
    rax = t114;

    // 0x14217b2b6: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7684;

    // 0x14217b2ba: sub ecx, r10d
    rcx = t115;

    // 0x14217b2bd: sub ecx, eax
    rcx = t116;

    // 0x14217b2bf: add eax, r10d
    rax = t117;

    // 0x14217b2c5: add ecx, eax
    rcx = t117;

    // 0x14217b2ee: mov r12, qword ptr [rbp - 0x10]
    r12 = v7669;

    // 0x14217b2f2: mov rax, r12
    rax = v8860;

    // 0x14217b2f5: xor rax, rdi
    rax = v8858;

    // 0x14217b2fc: mov rcx, rax
    rcx = v8871;

    // 0x14217b303: mov rdx, rax
    rdx = v8871;

    // 0x14217b327: mov r10, r12
    r10 = v8860;

    // 0x14217b32a: xor r10, rax
    r10 = v8917;

    // 0x14217b331: mov rcx, r10
    rcx = v8928;

    // 0x14217b338: mov r13, r10
    r13 = v8928;

    // 0x14217b35a: mov r15, r12
    r15 = v8860;

    // 0x14217b35d: xor r15, rax
    r15 = v8979;

    // 0x14217b364: mov rcx, r15
    rcx = v8990;

    // 0x14217b36b: mov r10, r15
    r10 = v8990;

    // 0x14217b3a8: or rdx, rcx
    rdx = v9021;

    // 0x14217b3b8: mov r10, r12
    r10 = v8860;

    // 0x14217b3bb: xor r10, rdx
    r10 = v9080;

    // 0x14217b3c2: mov rcx, r10
    rcx = v9091;

    // 0x14217b3c9: mov r15, r10
    r15 = v9091;

    // 0x14217b416: imul rsi, rcx
    rsi = v8902;

    // 0x14217b41d: mov r15, qword ptr [rbp - 0x60]
    r15 = v7786;

    // 0x14217b421: imul rax, r15
    rax = v9205;

    // 0x14217b456: mov rbx, qword ptr [rbp - 0x78]
    rbx = v8524;

    // 0x14217b45a: imul rsi, rbx
    rsi = v9240;

    // 0x14217b46e: mov rcx, rdi
    rcx = v9057;

    // 0x14217b47b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7526;

    // 0x14217b483: add rcx, rdx
    rcx = v9307;

    // 0x14217b4b7: imul rax, r15
    rax = v9368;

    // 0x14217b4db: imul rdx, rbx
    rdx = v9407;

    // 0x14217b4ec: mov r14, r11
    r14 = v7350;

    // 0x14217b51a: add rcx, rsi
    rcx = v9474;

    // 0x14217b52e: mov rsi, r12
    rsi = v8860;

    // 0x14217b531: xor rsi, rax
    rsi = v9505;

    // 0x14217b538: mov rcx, rsi
    rcx = v9516;

    // 0x14217b53f: mov rdx, rsi
    rdx = v9516;

    // 0x14217b553: mov r8, r12
    r8 = v8860;

    // 0x14217b556: mov r11, r12
    r11 = v8860;

    // 0x14217b559: xor r8, rdi
    r8 = v9545;

    // 0x14217b560: mov rcx, r8
    rcx = v9558;

    // 0x14217b567: mov r10, r8
    r10 = v9558;

    // 0x14217b599: mov rdi, r12
    rdi = v8860;

    // 0x14217b59c: xor rdi, rsi
    rdi = v9626;

    // 0x14217b5a3: mov rcx, rdi
    rcx = v9637;

    // 0x14217b5aa: mov r8, rdi
    r8 = v9637;

    // 0x14217b5d5: mov r8, r12
    r8 = v8860;

    // 0x14217b5d8: xor r8, rsi
    r8 = v9693;

    // 0x14217b5df: mov rcx, r8
    rcx = v9704;

    // 0x14217b5e6: mov r10, r8
    r10 = v9704;

    // 0x14217b61a: mov r8, r12
    r8 = v8860;

    // 0x14217b61d: xor r8, rdi
    r8 = v9776;

    // 0x14217b624: mov rcx, r8
    rcx = v9787;

    // 0x14217b62b: mov r10, r8
    r10 = v9787;

    // 0x14217b651: mov r10, rdx
    r10 = v9851;

    // 0x14217b65e: mov r8, r12
    r8 = v8860;

    // 0x14217b661: xor r8, rdi
    r8 = v9855;

    // 0x14217b668: mov rcx, r8
    rcx = v9866;

    // 0x14217b66f: mov rdx, r8
    rdx = v9866;

    // 0x14217b676: shr rdx, cl
    rdx = v9881;

    // 0x14217b683: mov r12, qword ptr [rbp - 0x18]
    r12 = v8568;

    // 0x14217b6a3: mov r8, r11
    r8 = v9549;

    // 0x14217b6a6: xor r8, rdi
    r8 = v9939;

    // 0x14217b6ad: mov rcx, r8
    rcx = v9950;

    // 0x14217b6b4: mov rsi, r8
    rsi = v9950;

    // 0x14217b6bb: shr rsi, cl
    rsi = v9965;

    // 0x14217b6d2: mov r8, r11
    r8 = v9549;

    // 0x14217b6d5: xor r8, rdi
    r8 = v9997;

    // 0x14217b6dc: mov rcx, r8
    rcx = v10008;

    // 0x14217b6e3: mov r9, r8
    r9 = v10008;

    // 0x14217b71e: mov r8, r11
    r8 = v9549;

    // 0x14217b721: xor r8, rdi
    r8 = v10080;

    // 0x14217b728: mov rcx, r8
    rcx = v10091;

    // 0x14217b72f: mov r9, r8
    r9 = v10091;

    // 0x14217b75f: mov r8, r15
    r8 = v9213;

    // 0x14217b765: mov rdi, rcx
    rdi = v10164;

    // 0x14217b776: mov r9, r11
    r9 = v9549;

    // 0x14217b779: xor r9, rdx
    r9 = v10184;

    // 0x14217b780: mov rcx, r9
    rcx = v10195;

    // 0x14217b787: mov rsi, r9
    rsi = v10195;

    // 0x14217b791: mov r10, qword ptr [rbp - 0x30]
    r10 = v9165;

    // 0x14217b7b4: sub rdx, rax
    rdx = v10273;

    // 0x14217b7b7: imul rdx, rdi
    rdx = v10275;

    // 0x14217b7bb: add rdx, rax
    rdx = v10283;

    // 0x14217b7be: mov rax, rsi
    rax = v10255;

    // 0x14217b7db: mov r15, qword ptr [rbp - 0x58]
    r15 = v7725;

    // 0x14217b7df: mov rsi, r15
    rsi = v10317;

    // 0x14217b7e2: xor rsi, rax
    rsi = v10315;

    // 0x14217b7e9: mov rcx, rsi
    rcx = v10328;

    // 0x14217b7f0: mov rdi, rsi
    rdi = v10328;

    // 0x14217b7fa: imul r13, r10
    r13 = v10307;

    // 0x14217b812: mov rsi, r15
    rsi = v10317;

    // 0x14217b815: mov r8, r15
    r8 = v10317;

    // 0x14217b818: xor rsi, rdx
    rsi = v10380;

    // 0x14217b81f: mov rcx, rsi
    rcx = v10393;

    // 0x14217b826: mov rax, rsi
    rax = v10393;

    // 0x14217b83a: mov r15, r14
    r15 = v9428;

    // 0x14217b857: imul r14, rcx
    r14 = v10468;

    // 0x14217b882: mov rdx, r8
    rdx = v10384;

    // 0x14217b885: xor r8, rdi
    r8 = v10516;

    // 0x14217b88c: mov rcx, r8
    rcx = v10527;

    // 0x14217b893: mov r9, r8
    r9 = v10527;

    // 0x14217b8ca: mov r9, rdx
    r9 = v10518;

    // 0x14217b8cd: mov rbx, rdx
    rbx = v10518;

    // 0x14217b8d0: xor r9, r8
    r9 = v10610;

    // 0x14217b8d7: mov rcx, r9
    rcx = v10623;

    // 0x14217b8de: mov r10, r9
    r10 = v10623;

    // 0x14217b8f2: mov r11, qword ptr [rbp - 0x40]
    r11 = v8731;

    // 0x14217b8f6: mov edx, dword ptr [rbp - 0x80]
    rdx = t117;

    // 0x14217b927: mov r10, rcx
    r10 = v10714;

    // 0x14217b938: mov rdi, rbx
    rdi = v10614;

    // 0x14217b93b: xor rdi, rsi
    rdi = v10734;

    // 0x14217b942: mov rcx, rdi
    rcx = v10745;

    // 0x14217b949: mov rdx, rdi
    rdx = v10745;

    // 0x14217b961: mov rsi, rdx
    rsi = v10785;

    // 0x14217b96a: mov r8, qword ptr [rbp - 0x48]
    r8 = v7630;

    // 0x14217b96e: mov rdi, r8
    rdi = v10821;

    // 0x14217b97b: xor rdi, r9
    rdi = t118;

    // 0x14217b97e: imul rdi, r9
    rdi = t119;

    // 0x14217b982: mov rcx, rdi
    rcx = v10834;

    // 0x14217b985: shr rcx, 0x3c
    rcx = t120;

    // 0x14217b989: mov rdx, rdi
    rdx = v10834;

    // 0x14217b98c: shr rdx, 0x20
    rdx = t121;

    // 0x14217b990: shr rdx, cl
    rdx = t122;

    // 0x14217b9a0: xor rdx, rdi
    rdx = t123;

    // 0x14217b9a3: imul rdx, r9
    rdx = t124;

    // 0x14217b9b1: mov r9, r8
    r9 = v10821;

    // 0x14217b9b4: xor r9, rdi
    r9 = t125;

    // 0x14217b9b7: imul r9, rdi
    r9 = t126;

    // 0x14217b9bb: mov rcx, r9
    rcx = v10895;

    // 0x14217b9be: shr rcx, 0x3c
    rcx = t127;

    // 0x14217b9c2: mov rsi, r9
    rsi = v10895;

    // 0x14217b9c5: shr rsi, 0x20
    rsi = t128;

    // 0x14217b9c9: shr rsi, cl
    rsi = t129;

    // 0x14217b9cc: xor rsi, r9
    rsi = t130;

    // 0x14217b9cf: imul rsi, rdi
    rsi = t131;

    // 0x14217b9d3: xor rsi, rdx
    rsi = t132;

    // 0x14217b9e0: mov r9, r8
    r9 = v10821;

    // 0x14217b9e3: xor r9, rdi
    r9 = t133;

    // 0x14217b9e6: imul r9, rdi
    r9 = t134;

    // 0x14217b9ea: mov rcx, r9
    rcx = v10953;

    // 0x14217b9ed: shr rcx, 0x3c
    rcx = t135;

    // 0x14217b9f1: mov rbx, r9
    rbx = v10953;

    // 0x14217b9f4: shr rbx, 0x20
    rbx = t136;

    // 0x14217b9f8: shr rbx, cl
    rbx = t137;

    // 0x14217ba05: xor rcx, rsi
    rcx = t138;

    // 0x14217ba08: xor rbx, r9
    rbx = t139;

    // 0x14217ba0b: imul rbx, rdi
    rbx = t140;

    // 0x14217ba0f: xor rbx, rdx
    rbx = t141;

    // 0x14217ba1c: xor rdi, rbx
    rdi = t142;

    // 0x14217ba1f: or rdi, rcx
    rdi = t143;

    // 0x14217ba2c: mov r9, r8
    r9 = v10821;

    // 0x14217ba2f: xor r9, rsi
    r9 = t144;

    // 0x14217ba32: imul r9, rsi
    r9 = t145;

    // 0x14217ba36: mov rcx, r9
    rcx = v11036;

    // 0x14217ba39: shr rcx, 0x3c
    rcx = t146;

    // 0x14217ba3d: mov rbx, r9
    rbx = v11036;

    // 0x14217ba40: shr rbx, 0x20
    rbx = t147;

    // 0x14217ba44: shr rbx, cl
    rbx = t148;

    // 0x14217ba47: xor rbx, r9
    rbx = t149;

    // 0x14217ba4a: imul rbx, rsi
    rbx = t150;

    // 0x14217ba4e: xor rbx, rdx
    rbx = t151;

    // 0x14217ba5b: xor rcx, rbx
    rcx = t152;

    // 0x14217ba65: mov r10, qword ptr [rbp - 0x28]
    r10 = v7526;

    // 0x14217ba6c: lea r9, [r14 + r11]
    r9 = v10476;

    // 0x14217ba8e: or rcx, rdi
    rcx = t153;

    // 0x14217ba91: sete r12b
    r12 = t154;

    // 0x14217ba9f: xor r8, rdi
    r8 = t155;

    // 0x14217baa2: imul r8, rdi
    r8 = t156;

    // 0x14217baa6: mov rcx, r8
    rcx = v11169;

    // 0x14217baa9: shr rcx, 0x3c
    rcx = t157;

    // 0x14217baad: mov rax, r8
    rax = v11169;

    // 0x14217bab0: shr rax, 0x20
    rax = t158;

    // 0x14217bab4: shr rax, cl
    rax = t159;

    // 0x14217bac1: mov rbx, qword ptr [rbp - 0x88]
    rbx = v9321;

    // 0x14217bac8: mov r15, qword ptr [rbp - 0xe8]
    r15 = v9486;

    // 0x14217bad6: xor rax, r8
    rax = t160;

    // 0x14217bad9: imul rax, rdi
    rax = t161;

    // 0x14217badd: xor rax, rdx
    rax = t162;

    // 0x14217bae7: sub rax, r13
    rax = t163;

    // 0x14217baea: sub rax, r14
    rax = t164;

    // 0x14217baed: sub rax, r11
    rax = v11259;

    // 0x14217baf0: sub rax, rsi
    rax = v11267;

    // 0x14217bafd: add rcx, rax
    rcx = t165;

    // 0x14217bb00: add r9, qword ptr [rbp - 0xc8]
    r9 = t166;

    // 0x14217bb07: add r9, rsi
    r9 = v11293;

    // 0x14217bb14: add rax, r9
    rax = t167;

    // 0x14217bb1b: add rax, rcx
    rax = v11311;

    // 0x14217bb22: mov r13, qword ptr [rbp - 0x38]
    r13 = v7563;

    // 0x14217bb26: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7725;

    // 0x14217bb2a: sub r13, rdx
    r13 = v11342;

    // 0x14217bb2d: mov rdi, qword ptr [rbp - 0x50]
    rdi = v9910;

    // 0x14217bb31: mov rax, rdi
    rax = v11354;

    // 0x14217bb38: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7684;

    // 0x14217bb3c: sub rcx, rdx
    rcx = v11362;

    // 0x14217bb3f: sub rcx, rax
    rcx = v11364;

    // 0x14217bb42: mov r10, qword ptr [rbp - 0x18]
    r10 = v10164;

    // 0x14217bb46: imul rcx, r10
    rcx = v11372;

    // 0x14217bb4a: add rcx, rax
    rcx = v11382;

    // 0x14217bb4d: add rdx, rcx
    rdx = v11386;

    // 0x14217bb50: sub r13, rcx
    r13 = t168;

    // 0x14217bb53: mov rax, r13
    rax = v11402;

    // 0x14217bb56: mov rbx, qword ptr [rbp - 0x30]
    rbx = v10226;

    // 0x14217bb5a: imul rax, rbx
    rax = v11410;

    // 0x14217bb5e: add rdx, rax
    rdx = t169;

    // 0x14217bb61: add rcx, rax
    rcx = t170;

    // 0x14217bb64: sub r13, rax
    r13 = t171;

    // 0x14217bb67: neg rcx
    rcx = t172;

    // 0x14217bb6a: mov rax, rcx
    rax = v11442;

    // 0x14217bb6d: mov r11, qword ptr [rbp - 0x20]
    r11 = v10448;

    // 0x14217bb71: imul rax, r11
    rax = v11450;

    // 0x14217bb75: add rdx, rax
    rdx = t173;

    // 0x14217bb78: sub r13, rax
    r13 = t174;

    // 0x14217bb7b: sub rcx, rax
    rcx = t175;

    // 0x14217bb7e: mov rax, r13
    rax = v11466;

    // 0x14217bb81: mov r8, qword ptr [rbp - 0x40]
    r8 = v10714;

    // 0x14217bb89: add rdx, rax
    rdx = v11458;

    // 0x14217bb8c: sub rcx, rax
    rcx = v11474;

    // 0x14217bb8f: sub r13, rax
    r13 = v11466;

    // 0x14217bb97: add rdx, rcx
    rdx = v11490;

    // 0x14217bb9a: mov rax, r13
    rax = v11506;

    // 0x14217bb9d: sub rax, rcx
    rax = v11526;

    // 0x14217bba4: add rax, rdx
    rax = v11518;

    // 0x14217bbb5: mov r14, qword ptr [rbp - 0xd0]
    r14 = v9428;

    // 0x14217bbc9: mov rax, qword ptr [rbp - 0xf8]
    rax = v7592;

    // 0x14217bbd0: imul r9, rax
    r9 = t176;

    // 0x14217bbd4: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7382;

    // 0x14217bbdc: sub rax, rcx
    rax = t177;

    // 0x14217bbdf: or r10, rdi
    r10 = v11380;

    // 0x14217bbec: lea rdx, [rax + rdi]
    rdx = t178;

    // 0x14217bbf0: imul rdx, r10
    rdx = v11599;

    // 0x14217bbf4: add r15, rdx
    r15 = t179;

    // 0x14217bbf7: sub r9, r15
    r9 = t180;

    // 0x14217bbfa: sub r9, rsi
    r9 = t181;

    // 0x14217bbfd: add r9, rdi
    r9 = t182;

    // 0x14217bc00: imul r9, rbx
    r9 = v11629;

    // 0x14217bc04: mov r13, rbx
    r13 = v11412;

    // 0x14217bc14: sub rbx, r15
    rbx = t183;

    // 0x14217bc17: sub rbx, r9
    rbx = t184;

    // 0x14217bc24: add rsi, rbx
    rsi = t185;

    // 0x14217bc27: sub rax, rdx
    rax = t186;

    // 0x14217bc2a: sub rax, r9
    rax = t187;

    // 0x14217bc2d: imul rsi, r11
    rsi = v11670;

    // 0x14217bc31: sub rax, rsi
    rax = t188;

    // 0x14217bc34: add rax, rdi
    rax = t189;

    // 0x14217bc44: sub rdi, r15
    rdi = t190;

    // 0x14217bc47: mov rbx, rax
    rbx = v11706;

    // 0x14217bc4e: sub rdi, r9
    rdi = t191;

    // 0x14217bc51: sub rdi, rsi
    rdi = t192;

    // 0x14217bc54: sub rdi, rbx
    rdi = v11745;

    // 0x14217bc61: add r15, rdi
    r15 = t193;

    // 0x14217bc64: add rdx, rcx
    rdx = t194;

    // 0x14217bc67: add rdx, r9
    rdx = t195;

    // 0x14217bc6a: add rdx, rsi
    rdx = t196;

    // 0x14217bc6d: sub rax, rbx
    rax = v11706;

    // 0x14217bc70: add rdx, rbx
    rdx = v11787;

    // 0x14217bc73: mov rdi, qword ptr [rbp - 0x10]
    rdi = v11127;

    // 0x14217bc7b: sub rax, r15
    rax = v11795;

    // 0x14217bc7e: add rdx, r15
    rdx = v11803;

    // 0x14217bc8b: add rsi, rdx
    rsi = t197;

    // 0x14217bc96: add rsi, rax
    rsi = v11835;

    // 0x14217bca6: mov rdx, qword ptr [rbp - 0x108]
    rdx = v7617;

    // 0x14217bcbd: mov r9, qword ptr [rbp - 0xd8]
    r9 = v10685;

    // 0x14217bccb: or r12, rdi
    r12 = v11811;

    // 0x14217bcce: mov r11, r12
    r11 = v11904;

    // 0x14217bce5: mov r12, qword ptr [rbp - 0xa8]
    r12 = v7300;

    // 0x14217bcec: mov r9, qword ptr [rbp - 0x28]
    r9 = v11323;

    // 0x14217bcf4: mov r9, qword ptr [rbp - 0x38]
    r9 = v11540;

    // 0x14217bd1a: or rdx, r11
    rdx = v11911;

    // 0x14217bd21: add rsi, rax
    rsi = v11987;

    // 0x14217bd36: mov rsi, qword ptr [rbp - 0x110]
    rsi = v7645;

    // 0x14217bd3d: sub rsi, rcx
    rsi = t198;

    // 0x14217bd4a: add rax, rsi
    rax = t199;

    // 0x14217bd4d: or r10, r13
    r10 = v11590;

    // 0x14217bd50: mov rdi, r10
    rdi = v12070;

    // 0x14217bd53: imul rdi, rax
    rdi = v12062;

    // 0x14217bd64: add rcx, rdi
    rcx = t200;

    // 0x14217bd67: sub r9, rcx
    r9 = t201;

    // 0x14217bd74: add rsi, r9
    rsi = t202;

    // 0x14217bd77: mov r15, qword ptr [rbp - 0x20]
    r15 = v10448;

    // 0x14217bd7b: imul rsi, r15
    rsi = v12110;

    // 0x14217bd7f: add rdi, rsi
    rdi = t203;

    // 0x14217bd82: sub rax, rdi
    rax = t204;

    // 0x14217bd85: mov rdi, rax
    rdi = v12132;

    // 0x14217bd88: mov r8, qword ptr [rbp - 0x40]
    r8 = v10714;

    // 0x14217bd9d: sub r9, rcx
    r9 = t205;

    // 0x14217bda0: sub r9, rsi
    r9 = t206;

    // 0x14217bda3: sub r9, rdi
    r9 = v12165;

    // 0x14217bdb0: add r11, r9
    r11 = t207;

    // 0x14217bdb3: add rsi, rcx
    rsi = t208;

    // 0x14217bdb6: sub rax, rdi
    rax = v12132;

    // 0x14217bdb9: add rsi, rdi
    rsi = v12191;

    // 0x14217bdbc: mov r13, qword ptr [rbp - 0x10]
    r13 = v11127;

    // 0x14217bdc4: sub rax, r11
    rax = v12199;

    // 0x14217bdc7: add rsi, r11
    rsi = v12207;

    // 0x14217bdd4: add rcx, rsi
    rcx = t209;

    // 0x14217bdd7: mov r9, qword ptr [rbp - 0x48]
    r9 = v11215;

    // 0x14217bddf: add rcx, rax
    rcx = v12239;

    // 0x14217bdea: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v8478;

    // 0x14217bdf1: imul r10, rdi
    r10 = v12272;

    // 0x14217bdf5: mov r11, qword ptr [rbp - 0x98]
    r11 = v8166;

    // 0x14217bdfc: mov rax, r11
    rax = v12278;

    // 0x14217be06: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v8187;

    // 0x14217be10: lea rsi, [r10 + rax]
    rsi = v12274;

    // 0x14217be14: sub rcx, rax
    rcx = v12296;

    // 0x14217be1a: mov rax, rdi
    rax = v12314;

    // 0x14217be21: mov r15, r8
    r15 = v12142;

    // 0x14217be24: sub rcx, rax
    rcx = v12306;

    // 0x14217be27: sub rdi, rax
    rdi = v12314;

    // 0x14217be31: add rsi, rax
    rsi = v12324;

    // 0x14217be38: mov rax, rdi
    rax = v12338;

    // 0x14217be3b: sub rax, rcx
    rax = v12366;

    // 0x14217be3e: add rsi, rcx
    rsi = v12362;

    // 0x14217be45: add rsi, rax
    rsi = v12384;

    // 0x14217be58: add rdx, qword ptr [rbp - 0x90]
    rdx = v7898;

    // 0x14217be67: mov rax, qword ptr [rbp - 0xa0]
    rax = v7710;

    // 0x14217be6e: mov rcx, qword ptr [rbp - 0x100]
    rcx = v8154;

    // 0x14217be75: sub rax, rcx
    rax = t210;

    // 0x14217be82: add rax, rdx
    rax = t211;

    // 0x14217be85: mov rsi, rax
    rsi = v12444;

    // 0x14217bea2: mov r13, qword ptr [rbp - 0x50]
    r13 = v9910;

    // 0x14217bebc: sub rax, r13
    rax = v12463;

    // 0x14217becc: mov rax, qword ptr [rbp - 0x80]
    rax = v10785;

    // 0x14217bee1: mov rax, qword ptr [rbp - 0x18]
    rax = v10164;

    // 0x14217bee5: imul r10, rax
    r10 = v12499;

    // 0x14217bef3: add rcx, r9
    rcx = v12533;

    // 0x14217bef6: imul rcx, rax
    rcx = v12535;

    // 0x14217befa: mov r14, rcx
    r14 = v12543;

    // 0x14217bf01: lea rax, [r10 + r13]
    rax = v12529;

    // 0x14217bf09: sub rsi, rax
    rsi = t212;

    // 0x14217bf0c: mov rbx, rsi
    rbx = v12573;

    // 0x14217bf0f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v10226;

    // 0x14217bf13: imul rbx, rdx
    rbx = v12581;

    // 0x14217bf17: mov rax, r11
    rax = v12278;

    // 0x14217bf1a: sub rax, r13
    rax = v12589;

    // 0x14217bf20: sub rax, rbx
    rax = t213;

    // 0x14217bf23: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10448;

    // 0x14217bf27: imul rax, rcx
    rax = v12607;

    // 0x14217bf32: lea r11, [rbx + rax]
    r11 = t214;

    // 0x14217bf3d: sub rsi, r11
    rsi = t215;

    // 0x14217bf47: mov r11, rsi
    r11 = v12645;

    // 0x14217bf56: mov r12, r15
    r12 = v12328;

    // 0x14217bf69: imul rax, rdx
    rax = v12697;

    // 0x14217bf81: imul r14, rcx
    r14 = v12730;

    // 0x14217bf99: or r12, rcx
    r12 = v12615;

    // 0x14217bf9c: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7697;

    // 0x14217bfa3: imul rdx, rsi
    rdx = v12771;

    // 0x14217bfb1: imul rcx, rdx
    rcx = t216;

    // 0x14217bfbf: imul rax, rdx
    rax = t217;

    // 0x14217bfc3: add rcx, rsi
    rcx = t218;

    // 0x14217bfc6: mov rdx, rsi
    rdx = v12771;

    // 0x14217bfc9: mov rsi, qword ptr [rbp - 0x120]
    rsi = v8128;

    // 0x14217bfd0: sub rsi, rdx
    rsi = t219;

    // 0x14217bfdd: add rdx, rsi
    rdx = t220;

    // 0x14217bfe0: add rdx, rax
    rdx = t221;

    // 0x14217bfe3: imul rdx, r12
    rdx = v12819;

    // 0x14217bfe7: add rcx, rdx
    rcx = t222;

    // 0x14217bfea: sub rax, rdx
    rax = t223;

    // 0x14217bff2: add rax, rcx
    rax = v12831;

    // 0x14217bff5: mov r12, qword ptr [rbp - 0xa8]
    r12 = v7300;

    // 0x14217c004: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v8187;

    // 0x14217c00b: sub rcx, r13
    rcx = v12872;

    // 0x14217c011: sub rcx, rbx
    rcx = t224;

    // 0x14217c014: sub rcx, qword ptr [rbp - 0x98]
    rcx = t225;

    // 0x14217c01b: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v8243;

    // 0x14217c026: add rdx, qword ptr [rbp - 0x90]
    rdx = t226;

    // 0x14217c02d: sub rcx, r11
    rcx = v12898;

    // 0x14217c030: mov rax, qword ptr [rbp - 0xa0]
    rax = v12645;

    // 0x14217c037: sub rax, r11
    rax = v12932;

    // 0x14217c03a: add rdx, r11
    rdx = v12916;

    // 0x14217c03d: mov r10, qword ptr [rbp - 0x10]
    r10 = v11127;

    // 0x14217c045: sub rax, rcx
    rax = v12934;

    // 0x14217c048: add rdx, rcx
    rdx = v12942;

    // 0x14217c04b: mov r8, qword ptr [rbp - 0x48]
    r8 = v11215;

    // 0x14217c053: add rdx, rax
    rdx = v12964;

    // 0x14217c05e: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7337;

    // 0x14217c065: mov rcx, qword ptr [rbp - 0x60]
    rcx = v10255;

    // 0x14217c069: add rcx, rdx
    rcx = t227;

    // 0x14217c06c: add rcx, qword ptr [rbp - 0x18]
    rcx = v13001;

    // 0x14217c07a: sub rax, rcx
    rax = t228;

    // 0x14217c07d: mov rsi, rcx
    rsi = v13009;

    // 0x14217c08a: add rcx, rsi
    rcx = t229;

    // 0x14217c091: add rcx, rax
    rcx = v13031;

    // 0x14217c0a6: add rax, rdx
    rax = t230;

    // 0x14217c0a9: add rax, qword ptr [rbp - 0x88]
    rax = t231;

    // 0x14217c0b8: sub r9, r15
    r9 = v12742;

    // 0x14217c0cc: sub r9, rax
    r9 = v13091;

    // 0x14217c0e0: add rdi, qword ptr [rbp - 0x70]
    rdi = v7382;

    // 0x14217c0ef: add rdi, r15
    rdi = v13159;

    // 0x14217c0f2: add rdi, rax
    rdi = v13167;

    // 0x14217c0f5: add rdi, rcx
    rdi = v13175;

    // 0x14217c105: add rax, qword ptr [rbp - 0x28]
    rax = t232;

    // 0x14217c110: pop rbp
    rbp = v7310;

    // 0x1404367d1: mov rsp, r12
    rsp = v12859;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11959;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11858;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12022;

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
    r9 = v12253;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12388;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v12411;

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
    rdi = v12851;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12978;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v13265;

    // 0x1401c07ec: mov rsi, r8
    rsi = v13241;

    // 0x1401c07f4: mov r15, rcx
    r15 = v13235;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t117;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7946;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v13436;

    // 0x1401c0827: imul r8, rdx
    r8 = t233;

    // 0x1401c082b: mov r13, r8
    r13 = v13446;

    // 0x1401c082e: shr r13, 0x20
    r13 = t234;

    // 0x1401c0832: mov rcx, r8
    rcx = v13446;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t235;

    // 0x1401c0839: shr r13, cl
    r13 = t236;

    // 0x1401c083c: xor r13, r8
    r13 = t237;

    // 0x1401c083f: imul r13, rdx
    r13 = t238;

    // 0x1401c0843: xor r13, rbx
    r13 = t239;

    // 0x1401c0850: imul rcx, r13
    rcx = t240;

    // 0x1401c085e: xor r14, rcx
    r14 = t241;

    // 0x1401c0861: imul r14, rax
    r14 = t242;

    // 0x1401c086f: imul rax, r13
    rax = t243;

    // 0x1401c087a: neg rax
    rax = t244;

    // 0x1401c088b: imul rax, r13
    rax = t245;

    // 0x1401c0896: neg rax
    rax = t246;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t247;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t248;

    // 0x1401c08b8: xor rbp, rax
    rbp = t249;

    // 0x1401c08bb: mov r9, rcx
    r9 = v13528;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t250;

    // 0x1401c08d0: sub rax, r12
    rax = t251;

    // 0x1401c08d3: mov r8, rbp
    r8 = v13563;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t252;
    *(uint8_t*)0x7fff001fee4e = t253;
    *(uint8_t*)0x7fff001fee4d = t254;
    *(uint8_t*)0x7fff001fee4c = t255;
    *(uint8_t*)0x7fff001fee4b = t256;
    *(uint8_t*)0x7fff001fee4a = t257;
    *(uint8_t*)0x7fff001fee49 = t258;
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
    *(uint8_t*)0x7fff001fee77 = t259;
    *(uint8_t*)0x7fff001fee76 = t260;
    *(uint8_t*)0x7fff001fee75 = t261;
    *(uint8_t*)0x7fff001fee74 = t262;
    *(uint8_t*)0x7fff001fee73 = t263;
    *(uint8_t*)0x7fff001fee72 = t264;
    *(uint8_t*)0x7fff001fee71 = t265;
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
    *(uint8_t*)0x7fff001fee97 = t266;
    *(uint8_t*)0x7fff001fee96 = t267;
    *(uint8_t*)0x7fff001fee95 = t268;
    *(uint8_t*)0x7fff001fee94 = t269;
    *(uint8_t*)0x7fff001fee93 = t270;
    *(uint8_t*)0x7fff001fee92 = t271;
    *(uint8_t*)0x7fff001fee91 = t272;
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
    *(uint8_t*)0x7fff001feecf = t273;
    *(uint8_t*)0x7fff001feece = t274;
    *(uint8_t*)0x7fff001feecd = t275;
    *(uint8_t*)0x7fff001feecc = t276;
    *(uint8_t*)0x7fff001feecb = t277;
    *(uint8_t*)0x7fff001feeca = t278;
    *(uint8_t*)0x7fff001feec9 = t279;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t280;
    *(uint8_t*)0x7fff001fee26 = t281;
    *(uint8_t*)0x7fff001fee25 = t282;
    *(uint8_t*)0x7fff001fee24 = t283;
    *(uint8_t*)0x7fff001fee23 = t284;
    *(uint8_t*)0x7fff001fee22 = t285;
    *(uint8_t*)0x7fff001fee21 = t286;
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
    *(uint8_t*)0x7fff001fef2f = t287;
    *(uint8_t*)0x7fff001fef2e = t288;
    *(uint8_t*)0x7fff001fef2d = t289;
    *(uint8_t*)0x7fff001fef2c = t290;
    *(uint8_t*)0x7fff001fef2b = t291;
    *(uint8_t*)0x7fff001fef2a = t292;
    *(uint8_t*)0x7fff001fef29 = t293;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t294;
    *(uint8_t*)0x7fff001fef3e = t295;
    *(uint8_t*)0x7fff001fef3d = t296;
    *(uint8_t*)0x7fff001fef3c = t297;
    *(uint8_t*)0x7fff001fef3b = t298;
    *(uint8_t*)0x7fff001fef3a = t299;
    *(uint8_t*)0x7fff001fef39 = t300;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t301;
    *(uint8_t*)0x7fff001fef46 = t302;
    *(uint8_t*)0x7fff001fef45 = t303;
    *(uint8_t*)0x7fff001fef44 = t304;
    *(uint8_t*)0x7fff001fef43 = t305;
    *(uint8_t*)0x7fff001fef42 = t306;
    *(uint8_t*)0x7fff001fef41 = t307;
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
    *(uint8_t*)0x7fff001fef67 = t308;
    *(uint8_t*)0x7fff001fef66 = t309;
    *(uint8_t*)0x7fff001fef65 = t310;
    *(uint8_t*)0x7fff001fef64 = t311;
    *(uint8_t*)0x7fff001fef63 = t312;
    *(uint8_t*)0x7fff001fef62 = t313;
    *(uint8_t*)0x7fff001fef61 = t314;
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
    *(uint8_t*)0x7fff001fef97 = t315;
    *(uint8_t*)0x7fff001fef96 = t316;
    *(uint8_t*)0x7fff001fef95 = t317;
    *(uint8_t*)0x7fff001fef94 = t318;
    *(uint8_t*)0x7fff001fef93 = t319;
    *(uint8_t*)0x7fff001fef92 = t320;
    *(uint8_t*)0x7fff001fef91 = t321;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t322;
    *(uint8_t*)0x7fff001fef9e = t323;
    *(uint8_t*)0x7fff001fef9d = t324;
    *(uint8_t*)0x7fff001fef9c = t325;
    *(uint8_t*)0x7fff001fef9b = t326;
    *(uint8_t*)0x7fff001fef9a = t327;
    *(uint8_t*)0x7fff001fef99 = t328;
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
    *(uint8_t*)0x7fff001fefb7 = t329;
    *(uint8_t*)0x7fff001fefb6 = t330;
    *(uint8_t*)0x7fff001fefb5 = t331;
    *(uint8_t*)0x7fff001fefb4 = t332;
    *(uint8_t*)0x7fff001fefb3 = t333;
    *(uint8_t*)0x7fff001fefb2 = t334;
    *(uint8_t*)0x7fff001fefb1 = t335;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140456e22: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14163b97a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14163b98b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140f7bafd: push rbp
    *(uint8_t*)0x7fff001fee37 = t308;
    *(uint8_t*)0x7fff001fee36 = t309;
    *(uint8_t*)0x7fff001fee35 = t310;
    *(uint8_t*)0x7fff001fee34 = t311;
    *(uint8_t*)0x7fff001fee33 = t312;
    *(uint8_t*)0x7fff001fee32 = t313;
    *(uint8_t*)0x7fff001fee31 = t314;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f7bb10: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x140f7bb26: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc385d3e0c093399b;

    // 0x140f7bb39: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc385d3e0c093399c;

    // 0x140f7bb81: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x8eb91f1af6799895;

    // 0x140f7bb95: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x8eb91f1af6799896;

    // 0x140f7bbcd: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x5cc62e5cf20776f3;

    // 0x140f7bbd0: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140f7bbe1: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x5cc62e5cf20776f4;

    // 0x140f7bbff: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3027;

    // 0x140f7bc18: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t336;
    *(uint8_t*)0x7fff001fed96 = t337;
    *(uint8_t*)0x7fff001fed95 = t338;
    *(uint8_t*)0x7fff001fed94 = t339;
    *(uint8_t*)0x7fff001fed93 = t340;
    *(uint8_t*)0x7fff001fed92 = t341;
    *(uint8_t*)0x7fff001fed91 = t342;
    *(uint64_t*)0x7fff001fed90 = v3058;

    // 0x140f7bc28: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t343;
    *(uint8_t*)0x7fff001fedde = t344;
    *(uint8_t*)0x7fff001feddd = t345;
    *(uint8_t*)0x7fff001feddc = t346;
    *(uint8_t*)0x7fff001feddb = t347;
    *(uint8_t*)0x7fff001fedda = t348;
    *(uint8_t*)0x7fff001fedd9 = t349;
    *(uint64_t*)0x7fff001fedd8 = v3075;

    // 0x140f7bc44: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t350;
    *(uint8_t*)0x7fff001fed66 = t351;
    *(uint8_t*)0x7fff001fed65 = t352;
    *(uint8_t*)0x7fff001fed64 = t353;
    *(uint8_t*)0x7fff001fed63 = t354;
    *(uint8_t*)0x7fff001fed62 = t355;
    *(uint8_t*)0x7fff001fed61 = t356;
    *(uint64_t*)0x7fff001fed60 = v3092;

    // 0x140f7bc53: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3105;

    // 0x140f7bc5f: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t357;
    *(uint8_t*)0x7fff001fed5e = t358;
    *(uint8_t*)0x7fff001fed5d = t359;
    *(uint8_t*)0x7fff001fed5c = t360;
    *(uint8_t*)0x7fff001fed5b = t361;
    *(uint8_t*)0x7fff001fed5a = t362;
    *(uint8_t*)0x7fff001fed59 = t363;
    *(uint64_t*)0x7fff001fed58 = v3118;

    // 0x140f7bc66: mov edi, dword ptr [r12 + 0x158]
    *(bytes<0>*)<sym> = t364;

    // 0x140f7bc6e: mov dword ptr [rbp - 0x10], edi
    *(uint8_t*)0x7fff001fee23 = t326;
    *(uint8_t*)0x7fff001fee22 = t327;
    *(uint8_t*)0x7fff001fee21 = t328;
    *(uint32_t*)0x7fff001fee20 = v3131;

    // 0x140f7bc71: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x140f7bc80: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t365;
    *(uint8_t*)0x7fff001fed56 = t366;
    *(uint8_t*)0x7fff001fed55 = t367;
    *(uint8_t*)0x7fff001fed54 = t368;
    *(uint8_t*)0x7fff001fed53 = t369;
    *(uint8_t*)0x7fff001fed52 = t370;
    *(uint8_t*)0x7fff001fed51 = t371;
    *(uint64_t*)0x7fff001fed50 = v3152;

    // 0x140f7bc8b: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3165;

    // 0x140f7bd04: mov qword ptr [rdi + rdx], rsi
    *(uint8_t*)0x7fff001fed4f = t357;
    *(uint8_t*)0x7fff001fed4e = t358;
    *(uint8_t*)0x7fff001fed4d = t359;
    *(uint8_t*)0x7fff001fed4c = t360;
    *(uint8_t*)0x7fff001fed4b = t361;
    *(uint8_t*)0x7fff001fed4a = t362;
    *(uint8_t*)0x7fff001fed49 = t363;
    *(uint64_t*)0x7fff001fed48 = v3118;

    // 0x140f7bdaa: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v3485;

    // 0x140f7bdbe: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v3481;

    // 0x140f7bdd5: mov qword ptr [rbp - 0xc8], r11
    *(uint64_t*)0x7fff001fed68 = v3536;

    // 0x140f7bdf7: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3575;

    // 0x140f7be0b: mov qword ptr [rdx + rax], r9
    *(uint64_t*)0x7fff001fed48 = v3602;

    // 0x140f7be70: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3732;

    // 0x140f7bea5: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3654;

    // 0x140f7bee6: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3883;

    // 0x140f7bf06: sub edi, eax
    *(bytes<0>*)<sym> = t372;

    // 0x140f7bf08: add edi, 0x7f7eda31
    *(bytes<0>*)<sym> = t373;

    // 0x140f7bf6a: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v2920;

    // 0x140f7bf75: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v4075;

    // 0x140f7bf89: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4104;

    // 0x140f7c01e: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4270;

    // 0x140f7c0dd: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v4264;

    // 0x140f7c0f4: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4523;

    // 0x140f7c128: mov qword ptr [r12 + rcx], r9
    *(uint64_t*)0x7fff001fed48 = v3602;

    // 0x140f7c142: cmp rdx, rax
    *(bytes<0>*)<sym> = t374;

    // 0x140f7c178: mov dword ptr [r8 + rcx], edi
    *(uint8_t*)0x7fff001fed4b = t326;
    *(uint8_t*)0x7fff001fed4a = t327;
    *(uint8_t*)0x7fff001fed49 = t328;
    *(uint32_t*)0x7fff001fed48 = v3131;

    // 0x140f7c17c: and r9d, r14d
    *(bytes<0>*)<sym> = t375;

    // 0x140f7c17f: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t376;
    *(uint8_t*)0x7fff001fee0e = t377;
    *(uint8_t*)0x7fff001fee0d = t378;
    *(uint8_t*)0x7fff001fee0c = t379;
    *(uint8_t*)0x7fff001fee0b = t380;
    *(uint8_t*)0x7fff001fee0a = t381;
    *(uint8_t*)0x7fff001fee09 = t382;
    *(uint64_t*)0x7fff001fee08 = v4696;

    // 0x140f7c21c: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4882;

    // 0x140f7c275: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x9978eefdbd81c534;

    // 0x140f7c2ab: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v5051;

    // 0x140f7c2b9: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v5080;

    // 0x140f7c384: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v4863;

    // 0x140f7c3a2: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v5357;

    // 0x140f7c3e4: mov qword ptr [r9 + rcx], rbx
    *(uint64_t*)0x7fff001fed48 = v5427;

    // 0x140f7c402: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5467;

    // 0x140f7c417: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v5491;

    // 0x140f7c4dd: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5732;

    // 0x140f7c4f5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6379d8759a7b5210;

    // 0x140f7c53a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x70e593bfe9e634db;

    // 0x140f7c579: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x45b800b5748e81a3;

    // 0x140f7c5ef: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t383;
    *(uint8_t*)0x7fff001fedf6 = t384;
    *(uint8_t*)0x7fff001fedf5 = t385;
    *(uint8_t*)0x7fff001fedf4 = t386;
    *(uint8_t*)0x7fff001fedf3 = t387;
    *(uint8_t*)0x7fff001fedf2 = t388;
    *(uint8_t*)0x7fff001fedf1 = t389;
    *(uint64_t*)0x7fff001fedf0 = v6075;

    // 0x140f7c5fb: mov eax, ebx
    *(bytes<0>*)<sym> = t390;

    // 0x140f7c648: mov qword ptr [r13], rdi
    *(uint8_t*)0x7fff001fee47 = t391;
    *(uint8_t*)0x7fff001fee46 = t392;
    *(uint8_t*)0x7fff001fee45 = t393;
    *(uint8_t*)0x7fff001fee44 = t394;
    *(uint8_t*)0x7fff001fee43 = t395;
    *(uint8_t*)0x7fff001fee42 = t396;
    *(uint8_t*)0x7fff001fee41 = t397;
    *(uint64_t*)0x7fff001fee40 = v6083;

    // 0x140f7c64c: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t398;
    *(uint8_t*)0x7fff001fee4e = t399;
    *(uint8_t*)0x7fff001fee4d = t400;
    *(uint8_t*)0x7fff001fee4c = t401;
    *(uint8_t*)0x7fff001fee4b = t402;
    *(uint8_t*)0x7fff001fee4a = t403;
    *(uint8_t*)0x7fff001fee49 = t404;
    *(uint64_t*)0x7fff001fee48 = v6219;

    // 0x140f7c6be: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v6333;

    // 0x140f7c6d2: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v6371;

    // 0x140f7c6dd: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6394;

    // 0x140f7c6fc: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v6429;

    // 0x140f7c718: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v6464;

    // 0x140f7c795: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t405;
    *(uint8_t*)0x7fff001fee76 = t406;
    *(uint8_t*)0x7fff001fee75 = t407;
    *(uint8_t*)0x7fff001fee74 = t408;
    *(uint8_t*)0x7fff001fee73 = t409;
    *(uint8_t*)0x7fff001fee72 = t410;
    *(uint8_t*)0x7fff001fee71 = t411;
    *(uint64_t*)0x7fff001fee70 = v6632;

    // 0x140f7c82f: mov qword ptr [r13 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t412;
    *(uint8_t*)0x7fff001fef2e = t413;
    *(uint8_t*)0x7fff001fef2d = t414;
    *(uint8_t*)0x7fff001fef2c = t415;
    *(uint8_t*)0x7fff001fef2b = t416;
    *(uint8_t*)0x7fff001fef2a = t417;
    *(uint8_t*)0x7fff001fef29 = t418;
    *(uint64_t*)0x7fff001fef28 = v6818;

    // 0x140f7c8a1: mov qword ptr [r13 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v6961;

    // 0x140f7c8ce: mov qword ptr [r13 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t419;
    *(uint8_t*)0x7fff001fef46 = t420;
    *(uint8_t*)0x7fff001fef45 = t421;
    *(uint8_t*)0x7fff001fef44 = t422;
    *(uint8_t*)0x7fff001fef43 = t423;
    *(uint8_t*)0x7fff001fef42 = t424;
    *(uint8_t*)0x7fff001fef41 = t425;
    *(uint64_t*)0x7fff001fef40 = v7003;

    // 0x140f7c91a: mov qword ptr [r13 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t426;
    *(uint8_t*)0x7fff001fefb6 = t427;
    *(uint8_t*)0x7fff001fefb5 = t428;
    *(uint8_t*)0x7fff001fefb4 = t429;
    *(uint8_t*)0x7fff001fefb3 = t430;
    *(uint8_t*)0x7fff001fefb2 = t431;
    *(uint8_t*)0x7fff001fefb1 = t432;
    *(uint64_t*)0x7fff001fefb0 = v7126;

    // 0x140f7c933: mov qword ptr [r13 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7155;

    // 0x14217adb2: push rbp
    *(uint8_t*)0x7fff001fee37 = t433;
    *(uint8_t*)0x7fff001fee36 = t434;
    *(uint8_t*)0x7fff001fee35 = t435;
    *(uint8_t*)0x7fff001fee34 = t436;
    *(uint8_t*)0x7fff001fee33 = t437;
    *(uint8_t*)0x7fff001fee32 = t438;
    *(uint8_t*)0x7fff001fee31 = t439;
    *(uint64_t*)0x7fff001fee30 = v7310;

    // 0x14217adc1: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t440;
    *(uint8_t*)0x7fff001fed6e = t441;
    *(uint8_t*)0x7fff001fed6d = t442;
    *(uint8_t*)0x7fff001fed6c = t443;
    *(uint8_t*)0x7fff001fed6b = t444;
    *(uint8_t*)0x7fff001fed6a = t445;
    *(uint8_t*)0x7fff001fed69 = t446;
    *(uint64_t*)0x7fff001fed68 = v7337;

    // 0x14217ade9: cmp r11, rax
    *(bytes<0>*)<sym> = 0x304e43e9f89842c0;

    // 0x14217ae07: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v7382;

    // 0x14217ae2c: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x13ec9f3e086df19b;

    // 0x14217ae32: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14217ae41: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x13ec9f3e086df19c;

    // 0x14217ae7b: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xecc4c4cd19566ff0;

    // 0x14217aeaa: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t447;
    *(uint8_t*)0x7fff001fedfe = t448;
    *(uint8_t*)0x7fff001fedfd = t449;
    *(uint8_t*)0x7fff001fedfc = t450;
    *(uint8_t*)0x7fff001fedfb = t451;
    *(uint8_t*)0x7fff001fedfa = t452;
    *(uint8_t*)0x7fff001fedf9 = t453;
    *(uint64_t*)0x7fff001fedf8 = v7563;

    // 0x14217aeb9: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t454;
    *(uint8_t*)0x7fff001fed3e = t455;
    *(uint8_t*)0x7fff001fed3d = t456;
    *(uint8_t*)0x7fff001fed3c = t457;
    *(uint8_t*)0x7fff001fed3b = t458;
    *(uint8_t*)0x7fff001fed3a = t459;
    *(uint8_t*)0x7fff001fed39 = t460;
    *(uint64_t*)0x7fff001fed38 = v7592;

    // 0x14217aecc: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v7617;

    // 0x14217aedb: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t461;
    *(uint8_t*)0x7fff001fedee = t462;
    *(uint8_t*)0x7fff001feded = t463;
    *(uint8_t*)0x7fff001fedec = t464;
    *(uint8_t*)0x7fff001fedeb = t465;
    *(uint8_t*)0x7fff001fedea = t466;
    *(uint8_t*)0x7fff001fede9 = t467;
    *(uint64_t*)0x7fff001fede8 = v7630;

    // 0x14217aeef: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t468;
    *(uint8_t*)0x7fff001fed26 = t469;
    *(uint8_t*)0x7fff001fed25 = t470;
    *(uint8_t*)0x7fff001fed24 = t471;
    *(uint8_t*)0x7fff001fed23 = t472;
    *(uint8_t*)0x7fff001fed22 = t473;
    *(uint8_t*)0x7fff001fed21 = t474;
    *(uint64_t*)0x7fff001fed20 = v7645;

    // 0x14217aef6: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v7300;

    // 0x14217af05: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7669;

    // 0x14217af19: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t475;
    *(uint8_t*)0x7fff001fedce = t476;
    *(uint8_t*)0x7fff001fedcd = t477;
    *(uint8_t*)0x7fff001fedcc = t478;
    *(uint8_t*)0x7fff001fedcb = t479;
    *(uint8_t*)0x7fff001fedca = t480;
    *(uint8_t*)0x7fff001fedc9 = t481;
    *(uint64_t*)0x7fff001fedc8 = v7684;

    // 0x14217af25: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t482;
    *(uint8_t*)0x7fff001fed86 = t483;
    *(uint8_t*)0x7fff001fed85 = t484;
    *(uint8_t*)0x7fff001fed84 = t485;
    *(uint8_t*)0x7fff001fed83 = t486;
    *(uint8_t*)0x7fff001fed82 = t487;
    *(uint8_t*)0x7fff001fed81 = t488;
    *(uint64_t*)0x7fff001fed80 = v7697;

    // 0x14217af34: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t489;
    *(uint8_t*)0x7fff001fed96 = t490;
    *(uint8_t*)0x7fff001fed95 = t491;
    *(uint8_t*)0x7fff001fed94 = t492;
    *(uint8_t*)0x7fff001fed93 = t493;
    *(uint8_t*)0x7fff001fed92 = t494;
    *(uint8_t*)0x7fff001fed91 = t495;
    *(uint64_t*)0x7fff001fed90 = v7710;

    // 0x14217af49: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v7725;

    // 0x14217af60: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7747;

    // 0x14217afdd: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t496;
    *(uint8_t*)0x7fff001feda6 = t497;
    *(uint8_t*)0x7fff001feda5 = t498;
    *(uint8_t*)0x7fff001feda4 = t499;
    *(uint8_t*)0x7fff001feda3 = t500;
    *(uint8_t*)0x7fff001feda2 = t501;
    *(uint8_t*)0x7fff001feda1 = t502;
    *(uint64_t*)0x7fff001feda0 = v7898;

    // 0x14217aff2: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t503;
    *(uint8_t*)0x7fff001fed1e = t504;
    *(uint8_t*)0x7fff001fed1d = t505;
    *(uint8_t*)0x7fff001fed1c = t506;
    *(uint8_t*)0x7fff001fed1b = t507;
    *(uint8_t*)0x7fff001fed1a = t508;
    *(uint8_t*)0x7fff001fed19 = t509;
    *(uint64_t*)0x7fff001fed18 = v7915;

    // 0x14217aff9: mov edx, ebx
    *(bytes<0>*)<sym> = t510;

    // 0x14217b012: mov qword ptr [rsi + rax], rdx
    *(uint8_t*)0x7fff001ff03f = t511;
    *(uint8_t*)0x7fff001ff03e = t512;
    *(uint8_t*)0x7fff001ff03d = t513;
    *(uint8_t*)0x7fff001ff03c = t514;
    *(uint8_t*)0x7fff001ff03b = t515;
    *(uint8_t*)0x7fff001ff03a = t516;
    *(uint8_t*)0x7fff001ff039 = t517;
    *(uint64_t*)0x7fff001ff038 = v7946;

    // 0x14217b08e: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v7526;

    // 0x14217b0af: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x5e;
    *(uint8_t*)0x7fff001fed16 = 0x13;
    *(uint8_t*)0x7fff001fed15 = 0x5d;
    *(uint8_t*)0x7fff001fed14 = 0xd7;
    *(uint8_t*)0x7fff001fed13 = 0x2a;
    *(uint8_t*)0x7fff001fed12 = 0x4;
    *(uint8_t*)0x7fff001fed11 = 0x58;
    *(uint64_t*)0x7fff001fed10 = v8128;

    // 0x14217b0ef: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v8166;

    // 0x14217b100: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x8c;
    *(uint8_t*)0x7fff001fed76 = 0x52;
    *(uint8_t*)0x7fff001fed75 = 0x7e;
    *(uint8_t*)0x7fff001fed74 = 0xa1;
    *(uint8_t*)0x7fff001fed73 = 0xbd;
    *(uint8_t*)0x7fff001fed72 = 0xdd;
    *(uint8_t*)0x7fff001fed71 = 0xd2;
    *(uint64_t*)0x7fff001fed70 = v8187;

    // 0x14217b11e: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0xc4;
    *(uint8_t*)0x7fff001fed36 = 0x82;
    *(uint8_t*)0x7fff001fed35 = 0x28;
    *(uint8_t*)0x7fff001fed34 = 0x74;
    *(uint8_t*)0x7fff001fed33 = 0x2;
    *(uint8_t*)0x7fff001fed32 = 0xe3;
    *(uint8_t*)0x7fff001fed31 = 0x2c;
    *(uint64_t*)0x7fff001fed30 = v8154;

    // 0x14217b12b: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x4c;
    *(uint8_t*)0x7fff001fed7e = 0xfa;
    *(uint8_t*)0x7fff001fed7d = 0xc8;
    *(uint8_t*)0x7fff001fed7c = 0x54;
    *(uint8_t*)0x7fff001fed7b = 0xac;
    *(uint8_t*)0x7fff001fed7a = 0x12;
    *(uint8_t*)0x7fff001fed79 = 0x7f;
    *(uint64_t*)0x7fff001fed78 = v8243;

    // 0x14217b146: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v7874;

    // 0x14217b1da: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xb3;
    *(uint8_t*)0x7fff001fed46 = 0x5;
    *(uint8_t*)0x7fff001fed45 = 0x37;
    *(uint8_t*)0x7fff001fed44 = 0xab;
    *(uint8_t*)0x7fff001fed43 = 0x53;
    *(uint8_t*)0x7fff001fed42 = 0xed;
    *(uint8_t*)0x7fff001fed41 = 0x80;
    *(uint64_t*)0x7fff001fed40 = v8478;

    // 0x14217b1e8: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v7786;

    // 0x14217b20f: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v8568;

    // 0x14217b25f: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v8524;

    // 0x14217b297: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v8731;

    // 0x14217b2aa: sub eax, r10d
    *(bytes<0>*)<sym> = t518;

    // 0x14217b2ad: add eax, 0x1cbdb2ec
    *(bytes<0>*)<sym> = t519;

    // 0x14217b2ba: sub ecx, r10d
    *(bytes<0>*)<sym> = t520;

    // 0x14217b2bd: sub ecx, eax
    *(bytes<0>*)<sym> = t521;

    // 0x14217b2bf: add eax, r10d
    *(bytes<0>*)<sym> = t522;

    // 0x14217b2c7: mov dword ptr [rbp - 0x80], ecx
    *(uint8_t*)0x7fff001fedb3 = t523;
    *(uint8_t*)0x7fff001fedb2 = t524;
    *(uint8_t*)0x7fff001fedb1 = t525;
    *(uint32_t*)0x7fff001fedb0 = v8803;

    // 0x14217b3dd: mov qword ptr [rcx + rbx], r14
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v8285;

    // 0x14217b3f5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217b402: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v9165;

    // 0x14217b486: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v9321;

    // 0x14217b51d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x1c;
    *(uint8_t*)0x7fff001fed49 = 0x7;
    *(uint64_t*)0x7fff001fed48 = v9486;

    // 0x14217b64b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x67f1ed626f7e935c;

    // 0x14217b687: mov qword ptr [rcx + r9], r12
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v9897;

    // 0x14217b68e: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v9910;

    // 0x14217b768: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v10164;

    // 0x14217b798: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10226;

    // 0x14217b7a6: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x1b;
    *(uint8_t*)0x7fff001fedd6 = 0xec;
    *(uint8_t*)0x7fff001fedd5 = 0x42;
    *(uint8_t*)0x7fff001fedd4 = 0x3c;
    *(uint8_t*)0x7fff001fedd3 = 0x81;
    *(uint8_t*)0x7fff001fedd2 = 0x53;
    *(uint8_t*)0x7fff001fedd1 = 0x5f;
    *(uint64_t*)0x7fff001fedd0 = v10255;

    // 0x14217b83d: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0xc6;
    *(uint8_t*)0x7fff001fed66 = 0x28;
    *(uint8_t*)0x7fff001fed65 = 0x5f;
    *(uint8_t*)0x7fff001fed64 = 0x16;
    *(uint8_t*)0x7fff001fed63 = 0x62;
    *(uint8_t*)0x7fff001fed62 = 0x41;
    *(uint8_t*)0x7fff001fed61 = 0xd1;
    *(uint64_t*)0x7fff001fed60 = v9428;

    // 0x14217b846: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10448;

    // 0x14217b86d: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xcd;
    *(uint8_t*)0x7fff001fed56 = 0xa1;
    *(uint8_t*)0x7fff001fed55 = 0x3;
    *(uint8_t*)0x7fff001fed54 = 0x31;
    *(uint8_t*)0x7fff001fed53 = 0x77;
    *(uint8_t*)0x7fff001fed52 = 0x88;
    *(uint8_t*)0x7fff001fed51 = 0x81;
    *(uint64_t*)0x7fff001fed50 = v10496;

    // 0x14217b8b8: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xa9;
    *(uint8_t*)0x7fff001fedbe = 0x64;
    *(uint8_t*)0x7fff001fedbd = 0x13;
    *(uint8_t*)0x7fff001fedbc = 0xaa;
    *(uint8_t*)0x7fff001fedbb = 0xdd;
    *(uint8_t*)0x7fff001fedba = 0xc9;
    *(uint8_t*)0x7fff001fedb9 = 0xf;
    *(uint64_t*)0x7fff001fedb8 = v10590;

    // 0x14217b8f9: mov dword ptr [rcx + r11], edx
    *(uint8_t*)0x7fff001ff023 = t523;
    *(uint8_t*)0x7fff001ff022 = t524;
    *(uint8_t*)0x7fff001ff021 = t525;
    *(uint8_t*)0x7fff001ff020 = t526;
    *(uint32_t*)0x7fff001ff020 = v8803;

    // 0x14217b914: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x6f;
    *(uint8_t*)0x7fff001fed5e = 0x46;
    *(uint8_t*)0x7fff001fed5d = 0x1c;
    *(uint8_t*)0x7fff001fed5c = 0x31;
    *(uint8_t*)0x7fff001fed5b = 0xe5;
    *(uint8_t*)0x7fff001fed5a = 0xc0;
    *(uint8_t*)0x7fff001fed59 = 0x6c;
    *(uint64_t*)0x7fff001fed58 = v10685;

    // 0x14217b92a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10714;

    // 0x14217b95d: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x72;
    *(uint8_t*)0x7fff001fedb6 = 0x22;
    *(uint8_t*)0x7fff001fedb5 = 0xfd;
    *(uint8_t*)0x7fff001fedb4 = 0x5;
    *(uint8_t*)0x7fff001fedb3 = 0x92;
    *(uint8_t*)0x7fff001fedb2 = 0x11;
    *(uint8_t*)0x7fff001fedb1 = 0xf2;
    *(uint64_t*)0x7fff001fedb0 = v10785;

    // 0x14217ba83: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11127;

    // 0x14217bacf: mov qword ptr [rcx + rbx], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v11202;

    // 0x14217bae0: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t527;
    *(uint8_t*)0x7fff001fedae = t528;
    *(uint8_t*)0x7fff001fedad = t529;
    *(uint8_t*)0x7fff001fedac = t530;
    *(uint8_t*)0x7fff001fedab = t531;
    *(uint8_t*)0x7fff001fedaa = t532;
    *(uint8_t*)0x7fff001feda9 = t533;
    *(uint64_t*)0x7fff001feda8 = v11233;

    // 0x14217bb1e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t534;
    *(uint8_t*)0x7fff001fee0e = t535;
    *(uint8_t*)0x7fff001fee0d = t536;
    *(uint8_t*)0x7fff001fee0c = t537;
    *(uint8_t*)0x7fff001fee0b = t538;
    *(uint8_t*)0x7fff001fee0a = t539;
    *(uint8_t*)0x7fff001fee09 = t540;
    *(uint64_t*)0x7fff001fee08 = v11323;

    // 0x14217bba7: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t541;
    *(uint8_t*)0x7fff001fedfe = t542;
    *(uint8_t*)0x7fff001fedfd = t543;
    *(uint8_t*)0x7fff001fedfc = t544;
    *(uint8_t*)0x7fff001fedfb = t545;
    *(uint8_t*)0x7fff001fedfa = t546;
    *(uint8_t*)0x7fff001fedf9 = t547;
    *(uint64_t*)0x7fff001fedf8 = v11540;

    // 0x14217bc8e: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11215;

    // 0x14217bcd1: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11904;

    // 0x14217bcf0: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t548;
    *(uint8_t*)0x7fff001fee46 = t549;
    *(uint8_t*)0x7fff001fee45 = t550;
    *(uint8_t*)0x7fff001fee44 = t551;
    *(uint8_t*)0x7fff001fee43 = t552;
    *(uint8_t*)0x7fff001fee42 = t553;
    *(uint8_t*)0x7fff001fee41 = t554;
    *(uint64_t*)0x7fff001fee40 = v11946;

    // 0x14217bcf8: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t555;
    *(uint8_t*)0x7fff001fee4e = t556;
    *(uint8_t*)0x7fff001fee4d = t557;
    *(uint8_t*)0x7fff001fee4c = t558;
    *(uint8_t*)0x7fff001fee4b = t559;
    *(uint8_t*)0x7fff001fee4a = t560;
    *(uint8_t*)0x7fff001fee49 = t561;
    *(uint64_t*)0x7fff001fee48 = v11959;

    // 0x14217bcfd: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t562;
    *(uint8_t*)0x7fff001fee76 = t563;
    *(uint8_t*)0x7fff001fee75 = t564;
    *(uint8_t*)0x7fff001fee74 = t565;
    *(uint8_t*)0x7fff001fee73 = t566;
    *(uint8_t*)0x7fff001fee72 = t567;
    *(uint8_t*)0x7fff001fee71 = t568;
    *(uint64_t*)0x7fff001fee70 = v11858;

    // 0x14217bd24: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x7;
    *(uint64_t*)0x7fff001fee88 = v12022;

    // 0x14217bde2: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t569;
    *(uint8_t*)0x7fff001fef2e = t570;
    *(uint8_t*)0x7fff001fef2d = t571;
    *(uint8_t*)0x7fff001fef2c = t572;
    *(uint8_t*)0x7fff001fef2b = t573;
    *(uint8_t*)0x7fff001fef2a = t574;
    *(uint8_t*)0x7fff001fef29 = t575;
    *(uint64_t*)0x7fff001fef28 = v12253;

    // 0x14217be48: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12388;

    // 0x14217be5f: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t576;
    *(uint8_t*)0x7fff001fef46 = t577;
    *(uint8_t*)0x7fff001fef45 = t578;
    *(uint8_t*)0x7fff001fef44 = t579;
    *(uint8_t*)0x7fff001fef43 = t580;
    *(uint8_t*)0x7fff001fef42 = t581;
    *(uint8_t*)0x7fff001fef41 = t582;
    *(uint64_t*)0x7fff001fef40 = v12411;

    // 0x14217befd: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x58;
    *(uint8_t*)0x7fff001fedfe = 0xf;
    *(uint8_t*)0x7fff001fedfd = 0xb7;
    *(uint8_t*)0x7fff001fedfc = 0x6f;
    *(uint8_t*)0x7fff001fedfb = 0x99;
    *(uint8_t*)0x7fff001fedfa = 0x64;
    *(uint8_t*)0x7fff001fedf9 = 0xf2;
    *(uint64_t*)0x7fff001fedf8 = v12543;

    // 0x14217bf05: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x52;
    *(uint8_t*)0x7fff001fede6 = 0xd3;
    *(uint8_t*)0x7fff001fede5 = 0xf0;
    *(uint8_t*)0x7fff001fede4 = 0x30;
    *(uint8_t*)0x7fff001fede3 = 0x85;
    *(uint8_t*)0x7fff001fede2 = 0xe4;
    *(uint8_t*)0x7fff001fede1 = 0x1c;
    *(uint64_t*)0x7fff001fede0 = v12560;

    // 0x14217bf2b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t583;
    *(uint8_t*)0x7fff001fed9e = t584;
    *(uint8_t*)0x7fff001fed9d = t585;
    *(uint8_t*)0x7fff001fed9c = t586;
    *(uint8_t*)0x7fff001fed9b = t587;
    *(uint8_t*)0x7fff001fed9a = t588;
    *(uint8_t*)0x7fff001fed99 = t589;
    *(uint64_t*)0x7fff001fed98 = v12617;

    // 0x14217bf36: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t590;
    *(uint8_t*)0x7fff001feda6 = t591;
    *(uint8_t*)0x7fff001feda5 = t592;
    *(uint8_t*)0x7fff001feda4 = t593;
    *(uint8_t*)0x7fff001feda3 = t594;
    *(uint8_t*)0x7fff001feda2 = t595;
    *(uint8_t*)0x7fff001feda1 = t596;
    *(uint64_t*)0x7fff001feda0 = v12632;

    // 0x14217bf40: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t597;
    *(uint8_t*)0x7fff001fed96 = t598;
    *(uint8_t*)0x7fff001fed95 = t599;
    *(uint8_t*)0x7fff001fed94 = t600;
    *(uint8_t*)0x7fff001fed93 = t601;
    *(uint8_t*)0x7fff001fed92 = t602;
    *(uint8_t*)0x7fff001fed91 = t603;
    *(uint64_t*)0x7fff001fed90 = v12645;

    // 0x14217bf52: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12670;

    // 0x14217bf6d: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xc7;
    *(uint8_t*)0x7fff001fedde = 0x24;
    *(uint8_t*)0x7fff001feddd = 0xdf;
    *(uint8_t*)0x7fff001feddc = 0xa0;
    *(uint8_t*)0x7fff001feddb = 0xee;
    *(uint8_t*)0x7fff001fedda = 0xef;
    *(uint8_t*)0x7fff001fedd9 = 0xd2;
    *(uint64_t*)0x7fff001fedd8 = v12705;

    // 0x14217bffc: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t604;
    *(uint8_t*)0x7fff001fef9e = t605;
    *(uint8_t*)0x7fff001fef9d = t606;
    *(uint8_t*)0x7fff001fef9c = t607;
    *(uint8_t*)0x7fff001fef9b = t608;
    *(uint8_t*)0x7fff001fef9a = t609;
    *(uint8_t*)0x7fff001fef99 = t610;
    *(uint64_t*)0x7fff001fef98 = v12851;

    // 0x14217c056: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t611;
    *(uint8_t*)0x7fff001fefb6 = t612;
    *(uint8_t*)0x7fff001fefb5 = t613;
    *(uint8_t*)0x7fff001fefb4 = t614;
    *(uint8_t*)0x7fff001fefb3 = t615;
    *(uint8_t*)0x7fff001fefb2 = t616;
    *(uint8_t*)0x7fff001fefb1 = t617;
    *(uint64_t*)0x7fff001fefb0 = v12978;

    // 0x14217c094: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t618;
    *(uint8_t*)0x7fff001fefde = t619;
    *(uint8_t*)0x7fff001fefdd = t620;
    *(uint8_t*)0x7fff001fefdc = t621;
    *(uint8_t*)0x7fff001fefdb = t622;
    *(uint8_t*)0x7fff001fefda = t623;
    *(uint8_t*)0x7fff001fefd9 = t624;
    *(uint64_t*)0x7fff001fefd8 = v13043;

    // 0x14217c0b0: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t625;
    *(uint8_t*)0x7fff001fefe6 = t626;
    *(uint8_t*)0x7fff001fefe5 = t627;
    *(uint8_t*)0x7fff001fefe4 = t628;
    *(uint8_t*)0x7fff001fefe3 = t629;
    *(uint8_t*)0x7fff001fefe2 = t630;
    *(uint8_t*)0x7fff001fefe1 = t631;
    *(uint64_t*)0x7fff001fefe0 = v13072;

    // 0x1404367d4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x67;
    *(uint64_t*)0x7fff001fee38 = 0x1404367d9;

    // 0x1404367e1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x67;
    *(uint64_t*)0x7fff001feff8 = 0x1404367e5;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t632;
    *(uint8_t*)0x7fff001feff6 = t633;
    *(uint8_t*)0x7fff001feff5 = t634;
    *(uint8_t*)0x7fff001feff4 = t635;
    *(uint8_t*)0x7fff001feff3 = t636;
    *(uint8_t*)0x7fff001feff2 = t637;
    *(uint8_t*)0x7fff001feff1 = t638;
    *(uint64_t*)0x7fff001feff0 = v13271;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t639;
    *(uint8_t*)0x7fff001fefee = t640;
    *(uint8_t*)0x7fff001fefed = t641;
    *(uint8_t*)0x7fff001fefec = t642;
    *(uint8_t*)0x7fff001fefeb = t643;
    *(uint8_t*)0x7fff001fefea = t644;
    *(uint8_t*)0x7fff001fefe9 = t645;
    *(uint64_t*)0x7fff001fefe8 = v13247;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t646;
    *(uint8_t*)0x7fff001fefe6 = t647;
    *(uint8_t*)0x7fff001fefe5 = t648;
    *(uint8_t*)0x7fff001fefe4 = t649;
    *(uint8_t*)0x7fff001fefe3 = t650;
    *(uint8_t*)0x7fff001fefe2 = t651;
    *(uint8_t*)0x7fff001fefe1 = t652;
    *(uint64_t*)0x7fff001fefe0 = v13269;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x7;
    *(uint64_t*)0x7fff001fefd8 = v13245;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t653;
    *(uint8_t*)0x7fff001fefd6 = t654;
    *(uint8_t*)0x7fff001fefd5 = t655;
    *(uint8_t*)0x7fff001fefd4 = t656;
    *(uint8_t*)0x7fff001fefd3 = t657;
    *(uint8_t*)0x7fff001fefd2 = t658;
    *(uint8_t*)0x7fff001fefd1 = t659;
    *(uint64_t*)0x7fff001fefd0 = v13255;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t660;
    *(uint8_t*)0x7fff001fefce = t661;
    *(uint8_t*)0x7fff001fefcd = t662;
    *(uint8_t*)0x7fff001fefcc = t663;
    *(uint8_t*)0x7fff001fefcb = t664;
    *(uint8_t*)0x7fff001fefca = t665;
    *(uint8_t*)0x7fff001fefc9 = t666;
    *(uint64_t*)0x7fff001fefc8 = v13287;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t667;
    *(uint8_t*)0x7fff001fefc6 = t668;
    *(uint8_t*)0x7fff001fefc5 = t669;
    *(uint8_t*)0x7fff001fefc4 = t670;
    *(uint8_t*)0x7fff001fefc3 = t671;
    *(uint8_t*)0x7fff001fefc2 = t672;
    *(uint8_t*)0x7fff001fefc1 = t673;
    *(uint64_t*)0x7fff001fefc0 = v13277;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t674;
    *(uint8_t*)0x7fff001fefbe = t675;
    *(uint8_t*)0x7fff001fefbd = t676;
    *(uint8_t*)0x7fff001fefbc = t677;
    *(uint8_t*)0x7fff001fefbb = t678;
    *(uint8_t*)0x7fff001fefba = t679;
    *(uint8_t*)0x7fff001fefb9 = t680;
    *(uint64_t*)0x7fff001fefb8 = v13285;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t681;
    *(uint8_t*)0x7fff001fef16 = t682;
    *(uint8_t*)0x7fff001fef15 = t683;
    *(uint8_t*)0x7fff001fef14 = t684;
    *(uint8_t*)0x7fff001fef13 = t685;
    *(uint8_t*)0x7fff001fef12 = t686;
    *(uint8_t*)0x7fff001fef11 = t687;
    *(uint64_t*)0x7fff001fef10 = v13291;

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
    *(uint8_t*)0xc7ac146427047829 = t688;
    *(uint8_t*)0xc7ac146427047829 = t688;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t689;
    *(uint8_t*)0xc7ac146427047829 = t689;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t690;
    *(uint8_t*)0xc7ac146427047829 = t690;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t691;
    *(uint8_t*)0xc7ac146427047829 = t691;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t692;
    *(uint8_t*)0xc7ac146427047829 = t692;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t693;
    *(uint8_t*)0xc7ac146427047829 = t693;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t694;
    *(uint8_t*)0xc7ac146427047829 = t694;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t695;
    *(uint8_t*)0xc7ac146427047829 = t695;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t696;
    *(uint8_t*)0xc7ac146427047829 = t696;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t697;
    *(uint8_t*)0xc7ac146427047829 = t697;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t698;
    *(uint8_t*)0xc7ac146427047829 = t698;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t699;
    *(uint8_t*)0xc7ac146427047829 = t699;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t700;
    *(uint8_t*)0xc7ac146427047829 = t700;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t701;
    *(uint8_t*)0xc7ac146427047829 = t701;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t702;
    *(uint8_t*)0xc7ac146427047829 = t702;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t703;
    *(uint8_t*)0xc7ac146427047829 = t703;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t704;
    *(uint8_t*)0xc7ac146427047829 = t704;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t705;
    *(uint8_t*)0xc7ac146427047829 = t705;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t706;
    *(uint8_t*)0xc7ac146427047829 = t706;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t707;
    *(uint8_t*)0xc7ac146427047829 = t707;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t708;
    *(uint8_t*)0xc7ac146427047829 = t708;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t709;
    *(uint8_t*)0xc7ac146427047829 = t709;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t710;
    *(uint8_t*)0xc7ac146427047829 = t710;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t711;
    *(uint8_t*)0xc7ac146427047829 = t711;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t712;
    *(uint8_t*)0xc7ac146427047829 = t712;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t713;
    *(uint8_t*)0xc7ac146427047829 = t713;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t714;
    *(uint8_t*)0xc7ac146427047829 = t714;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t715;
    *(uint8_t*)0xc7ac146427047829 = t715;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t716;
    *(uint8_t*)0xc7ac146427047829 = t716;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t717;
    *(uint8_t*)0xc7ac146427047829 = t717;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t718;
    *(uint8_t*)0xc7ac146427047829 = t718;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t719;
    *(uint8_t*)0xc7ac146427047829 = t719;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t720;
    *(uint8_t*)0xc7ac146427047829 = t720;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t721;
    *(uint8_t*)0xc7ac146427047829 = t721;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t722;
    *(uint8_t*)0xc7ac146427047829 = t722;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t723;
    *(uint8_t*)0xc7ac146427047829 = t723;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t724;
    *(uint8_t*)0xc7ac146427047829 = t724;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t725;
    *(uint8_t*)0xc7ac146427047829 = t725;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t726;
    *(uint8_t*)0xc7ac146427047829 = t726;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t727;
    *(uint8_t*)0xc7ac146427047829 = t727;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t728;
    *(uint8_t*)0xc7ac146427047829 = t728;
```
