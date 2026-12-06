# Devirtualized pseudocode — chain bdll_1803b30e6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b30e6` |
| seed | `0xfac30878101eb9e4` |
| insns_emulated | `1850` |
| expected_insns | `1706` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1672 |
| raw mem_writes | 1769 |
| stmts after lifting | 3441 |
| constant-only writes before fold | 1784 |
| constant-only writes after fold  | 1784 |
| byte-stores coalesced | 180 |
| stmts killed by DCE | 1271 |
| CSE duplicate RHS avoided | 39 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xb136be8887cf9bc6
   r13 = 0x276253ba043cb028
   rsp = 0x7fff001fef60
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v3788 * v3786)
    t2 = (v3446 + v3790)
    t3 = (v4399 ^ v4395)
    t4 = (v4401 * v4395)
    t5 = (v4412 >> 0x3c)
    t6 = (v4421 >> 0x20)
    t7 = (v4423 >> (zext<64>(extract<7:0>(v4414)) & 0x3f))
    t8 = (v4430 ^ v4408)
    t9 = (v4457 * v4395)
   t10 = (v4470 ^ v4468)
   t11 = (v4472 * v4468)
   t12 = (v4483 >> 0x3c)
   t13 = (v4492 >> 0x20)
   t14 = (v4494 >> (zext<64>(extract<7:0>(v4485)) & 0x3f))
   t15 = (v4501 ^ v4479)
   t16 = (v4508 * v4468)
   t17 = (v4464 ^ v4515)
   t18 = (v4526 ^ v4519)
   t19 = (v4537 ^ v4535)
   t20 = (v4539 * v4535)
   t21 = (v4550 >> 0x3c)
   t22 = (v4559 >> 0x20)
   t23 = (v4561 >> (zext<64>(extract<7:0>(v4552)) & 0x3f))
   t24 = (v4568 ^ v4546)
   t25 = (v4575 * v4535)
   t26 = (v4582 ^ v4515)
   t27 = (v4595 ^ v4593)
   t28 = (v4597 * v4593)
   t29 = (v4608 >> 0x3c)
   t30 = (v4617 >> 0x20)
   t31 = (v4619 >> (zext<64>(extract<7:0>(v4610)) & 0x3f))
   t32 = (v4633 ^ v4586)
   t33 = (v4635 | v4528)
   t34 = (v4626 ^ v4604)
   t35 = (v4649 * v4593)
   t36 = (v4656 ^ v4515)
   t37 = (v4667 ^ v4660)
   t38 = (v4669 | v4642)
   t39 = concat(0x0, ((v4739 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v4745)
   t41 = (v4397 ^ v4766)
   t42 = (v4768 * v4766)
   t43 = (v4779 >> 0x3c)
   t44 = (v4788 >> 0x20)
   t45 = (v4790 >> (zext<64>(extract<7:0>(v4781)) & 0x3f))
   t46 = (v4797 ^ v4775)
   t47 = (v4804 * v4766)
   t48 = (v4811 ^ v4515)
   t49 = (v4841 - v4833)
   t50 = (v4851 + v4843)
   t51 = (v4853 * v4753)
   t52 = (v4861 + v4833)
   t53 = (v4718 - v4903)
   t54 = (v4922 - v4903)
   t55 = (v4965 - v4950)
   t56 = (v5023 + v4973)
   t57 = (v5384 - v4903)
   t58 = (v5386 - v4950)
   t59 = (v5410 + v5402)
   t60 = (v4903 + v3362)
   t61 = (v5420 + v4950)
   t62 = (v5444 + v5436)
   t63 = (v5486 - v5479)
   t64 = (v5496 + v5488)
   t65 = (v5518 | v4746)
   t66 = (v5498 * v5543)
   t67 = (v5508 + v5550)
   t68 = (v5623 * v3429)
   t69 = (v5525 * v5629)
   t70 = (v5752 - v5631)
   t71 = (v5754 + v5698)
   t72 = (v5762 + v5745)
   t73 = (v5629 - v5631)
   t74 = (v5631 + v5625)
   t75 = (v5831 * v3414)
   t76 = zext<?>(v5839)
   t77 = zext<?>(v5842)
   t78 = zext<?>(v5850)
   t79 = zext<?>(v5853)
   t80 = (v5861 >> 0x16)
   t81 = zext<?>(v5870)
   t82 = zext<?>(v5873)
   t83 = zext<?>(v5889)
   t84 = zext<?>(v5898)
   t85 = (v5890 << 0x16)
   t86 = (v5854 | v5906)
   t87 = (v5920 >> 0x2c)
   t88 = zext<?>(v5937)
   t89 = (v5956 & v5913)
   t90 = (v5938 << 0x2c)
   t91 = (v5958 | v5965)
   t92 = (v5979 - v5972)
   t93 = (v5981 * v5543)
   t94 = (v5989 + v5972)
   t95 = (v6001 * v3414)
   t96 = (v6003 * v5543)
   t97 = (v6007 + v5833)
   t98 = (v6021 * v3429)
   t99 = (v6028 * v5543)
  t100 = (v6032 + v5625)
  t101 = (v6055 * v5543)
  t102 = (v6059 + v3314)
  t103 = (v6368 - v6360)
  t104 = (v6378 + v6370)
  t105 = (v6380 * v6388)
  t106 = -(v6390)
  t107 = (v6416 - v6390)
  t108 = (v6424 - v6412)
  t109 = (v6440 + v6432)
  t110 = (v6450 + v6390)
  t111 = (v6458 + v6412)
  t112 = (v6478 + v6470)
  t113 = (v6531 * v6388)
  t114 = (v6521 - v6533)
  t115 = (v6513 + v6537)
  t116 = (v6537 - v6553)
  t117 = (v6565 + v6557)
  t118 = (v6579 + v6529)
  t119 = (v6599 + v6533)
  t120 = (v6607 + v6553)
  t121 = (v6639 + v6631)
  t122 = (v6641 + v6150)
  t123 = concat(0x0, (((~(v6736) & ~(v6740)) == 1) ? 0x1 : 0x0))
  t124 = (v6757 ^ v6709)
  t125 = (v6779 + v6759)
  t126 = (v6795 + v6787)
  t127 = (v6805 ^ v6709)
  t128 = (v6854 + v6807)
  t129 = (v6856 * v2055)
  t130 = (v6797 * v6744)
  t131 = (v7198 + v7185)
  t132 = (v7210 ^ v7208)
  t133 = (v7212 * v7208)
  t134 = (v7223 >> 0x3c)
  t135 = (v7232 >> 0x20)
  t136 = (v7234 >> (zext<64>(extract<7:0>(v7225)) & 0x3f))
  t137 = (v7241 ^ v7219)
  t138 = (v7264 * v7208)
  t139 = (v7279 ^ v7277)
  t140 = (v7281 * v7277)
  t141 = (v7292 >> 0x3c)
  t142 = (v7301 >> 0x20)
  t143 = (v7303 >> (zext<64>(extract<7:0>(v7294)) & 0x3f))
  t144 = (v7310 ^ v7288)
  t145 = (v7326 ^ v7324)
  t146 = (v7328 * v7324)
  t147 = (v7339 >> 0x3c)
  t148 = (v7348 >> 0x20)
  t149 = (v7350 >> (zext<64>(extract<7:0>(v7341)) & 0x3f))
  t150 = (v7317 * v7277)
  t151 = (v7357 ^ v7335)
  t152 = (v7368 * v7324)
  t153 = (v7375 ^ v7364)
  t154 = (v7388 ^ v7386)
  t155 = (v7401 * v7386)
  t156 = (v7412 >> 0x3c)
  t157 = (v7421 >> 0x20)
  t158 = (v7423 >> (zext<64>(extract<7:0>(v7414)) & 0x3f))
  t159 = (v7437 ^ v7379)
  t160 = (v7430 ^ v7408)
  t161 = (v7446 * v7386)
  t162 = (v7453 ^ v7364)
  t163 = (v7464 ^ v7457)
  t164 = -(v7482)
  t165 = (v7542 + v2059)
  t166 = (v7275 ^ v7364)
  t167 = (v7587 + v7569)
  t168 = (v7466 | v7439)
  t169 = concat(0x0, ((v7609 == 1) ? 0x1 : 0x0))
  t170 = (v7200 ^ v7613)
  t171 = (v7615 * v7613)
  t172 = (v7626 >> 0x3c)
  t173 = (v7635 >> 0x20)
  t174 = (v7637 >> (zext<64>(extract<7:0>(v7628)) & 0x3f))
  t175 = (v7644 ^ v7622)
  t176 = (v7651 * v7613)
  t177 = (v7658 ^ v7364)
  t178 = concat(0x0, ((v7684 == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v7823)
  t180 = (v7589 * v7824)
  t181 = (v7875 - v7871)
  t182 = (v7885 + v7877)
  t183 = concat(0x0, (((~(v7926) & ~(v7930)) == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v8151)
  t185 = zext<?>(v8154)
  t186 = (v8173 - v7934)
  t187 = (v8175 * v8155)
  t188 = (v8378 - v7934)
  t189 = (v8385 - v8187)
  t190 = (v8454 + v8406)
  t191 = (v8468 + v7934)
  t192 = (v8489 - v8481)
  t193 = zext<?>(v8648)
  t194 = concat(extract<63:8>(v8649), ((((~(v6736) & ~(v6740)) == 1) ? 0x1 : 0x0) & extract<7:0>(v7901)))
  t195 = zext<?>(v8659)
  t196 = (v8491 * v8660)
  t197 = concat(extract<63:8>(v8649), 0x0)
  t198 = (v8848 - v7934)
  t199 = (v8850 - v8858)
  t200 = (v8868 - v8673)
  t201 = (v8884 + v8876)
  t202 = (v9287 - v7934)
  t203 = (v9289 - v8858)
  t204 = (v9305 - v8673)
  t205 = (v9329 + v9321)
  t206 = (v7934 + v7728)
  t207 = (v9339 + v8468)
  t208 = (v9347 + v8673)
  t209 = (v9371 + v9363)
  t210 = (v9415 ^ v9417)
  t211 = (v9426 - v9428)
  t212 = concat(extract<63:8>(v9417), (extract<7:0>(v9417) ^ 0x1))
  t213 = concat(extract<63:8>(v9417), ((extract<7:0>(v9417) ^ 0x1) | ((v7905 == 1) ? 0x1 : 0x0)))
  t214 = zext<?>(v9457)
  t215 = zext<?>(v9471)
  t216 = (v9499 | v9501)
  t217 = (v9519 * v9430)
  t218 = (v9526 + v9428)
  t219 = (v9568 * v8155)
  t220 = -(v9570)
  t221 = (v9549 * v9597)
  t222 = (v9599 + v9587)
  t223 = (v9611 - v9597)
  t224 = (v9419 + v9617)
  t225 = (v9683 + v9633)
  t226 = (v9771 + v9617)
  t227 = (v9685 * v9501)
  t228 = (v9787 - v9783)
  t229 = (v9803 + v9795)
  t230 = (v9815 + v9570)
  t231 = (v9831 - v9783)
  t232 = (v9839 + v9783)
  t233 = (v9906 - v7780)
  t234 = (v9927 * v9908)
  t235 = (v9934 + v10435)
  t236 = (v10235 - v10437)
  t237 = (v10439 + v10428)
  t238 = (v10455 - v9934)
  t239 = (v10447 * v10465)
  t240 = (v10437 + v10467)
  t241 = (v10457 - v10467)
  t242 = (v10507 ^ v10503)
  t243 = (v10509 * v10503)
  t244 = (v10520 >> 0x3c)
  t245 = (v10529 >> 0x20)
  t246 = (v10531 >> (zext<64>(extract<7:0>(v10522)) & 0x3f))
  t247 = (v10538 ^ v10516)
  t248 = (v10545 * v10503)
  t249 = (v10558 ^ v10556)
  t250 = (v10560 * v10556)
  t251 = (v10571 >> 0x3c)
  t252 = (v10567 >> 0x20)
  t253 = (v10582 >> (zext<64>(extract<7:0>(v10575)) & 0x3f))
  t254 = (v10589 ^ v10573)
  t255 = (v10596 * v10556)
  t256 = (v10603 ^ v10552)
  t257 = (v10614 ^ v10607)
  t258 = (v10623 * v10616)
  t259 = (v10629 * v10631)
  t260 = (v10637 + v10633)
  t261 = (v10639 + v10625)
  t262 = (v10655 * v10631)
  t263 = (v10661 * v10631)
  t264 = (v10647 * v10667)
  t265 = (v10663 - v10669)
  t266 = (v10681 + v10673)
  t267 = (v10669 + v10657)
  t268 = (v10699 + v10691)
  t269 = (v10711 | v10465)
  t270 = (v10683 * v10738)
  t271 = (v10701 + v10745)
  t272 = concat(0x0, (extract<7:0>(v9417) ^ 0x1))
  t273 = concat(0x0, ((extract<7:0>(v9417) ^ 0x1) | ((v6715 == 1) ? 0x1 : 0x0)))
  t274 = concat(extract<63:8>(v10749), 0x1)
  t275 = zext<?>(v10850)
  t276 = zext<?>(v10853)
  t277 = concat(extract<63:8>(v10749), (0x1 | ((v7905 == 1) ? 0x1 : 0x0)))
  t278 = zext<?>(v10883)
  t279 = (v10738 | v10667)
  t280 = (v10938 * v10931)
  t281 = (v10944 + v10940)
  t282 = (v10946 * v10435)
  t283 = (v10969 * v10931)
  t284 = (v10975 + v10971)
  t285 = (v10977 * v7793)
  t286 = (v11000 | v10709)
  t287 = (v11002 | v7081)
  t288 = (v11011 | v7129)
  t289 = (v11104 * v11126)
  t290 = -(v11128)
  t291 = (v11203 - v11205)
  t292 = (v11207 * v10667)
  t293 = (v11219 - v11215)
  t294 = (v11229 + v11221)
  t295 = (v11251 - v11243)
  t296 = (v11261 + v11253)
  t297 = (v11275 - v11243)
  t298 = (v11295 + v11293)
  t299 = (v11243 + v11205)
  t300 = (v11325 + v11317)
  t301 = (v11354 + v11205)
  t302 = (v11356 + v7569)
  t303 = (v11383 * v10667)
  t304 = (v11385 + v7754)
  t305 = (v11397 * v10667)
  t306 = (v11399 + v11403)
  t307 = (v11419 + v11411)
  t308 = (v11421 * v11009)
  t309 = (v11411 - v11429)
  t310 = (v11441 + v11433)
  t311 = (v11463 + v11455)
  t312 = (v11465 * v11126)
  t313 = (v11455 - v11473)
  t314 = (v11477 + v11403)
  t315 = (v11497 + v11429)
  t316 = (v11513 + v11473)
  t317 = (v11537 + v11529)
  t318 = (v11539 + v9396)
  t319 = (v11784 * v11782)
  t320 = (v11790 >> 0x20)
  t321 = (v11799 >> 0x3c)
  t322 = (v11792 >> (zext<64>(extract<7:0>(v11801)) & 0x3f))
  t323 = (v11808 ^ v11786)
  t324 = (v11815 * v11782)
  t325 = (v11822 ^ v11774)
  t326 = (v11833 * v11826)
  t327 = -(v11835)
  t328 = (v11851 * v11826)
  t329 = -(v11853)
  t330 = (v11780 * v11826)
  t331 = -(v11869)
  t332 = (v11885 * v11826)
  t333 = (v11891 ^ v11774)
  t334 = (v11893 ^ v11887)
  t335 = (v11778 * v11826)
  t336 = (v11911 - v11907)
  t337 = (v11988 * v11986)
  t338 = (v11994 >> 0x20)
  t339 = (v12003 >> 0x3c)
  t340 = (v11996 >> (zext<64>(extract<7:0>(v12005)) & 0x3f))
  t341 = (v12012 ^ v11990)
  t342 = (v12019 * v11986)
  t343 = (v12026 ^ v11932)
  t344 = (v12037 * v12030)
  t345 = (v12043 ^ v12039)
  t346 = (v12052 * v12030)
  t347 = (v12058 ^ v12054)
  t348 = (v12067 * v12030)
  t349 = (v12073 ^ v12069)
  t350 = extract<63:56>(v2059)
  t351 = extract<55:48>(v2059)
  t352 = extract<47:40>(v2059)
  t353 = extract<39:32>(v2059)
  t354 = extract<31:24>(v2059)
  t355 = extract<23:16>(v2059)
  t356 = extract<15:8>(v2059)
  t357 = extract<63:56>(v2050)
  t358 = extract<55:48>(v2050)
  t359 = extract<47:40>(v2050)
  t360 = extract<39:32>(v2050)
  t361 = extract<31:24>(v2050)
  t362 = extract<23:16>(v2050)
  t363 = extract<15:8>(v2050)
  t364 = extract<63:56>(v2056)
  t365 = extract<55:48>(v2056)
  t366 = extract<47:40>(v2056)
  t367 = extract<39:32>(v2056)
  t368 = extract<31:24>(v2056)
  t369 = extract<23:16>(v2056)
  t370 = extract<15:8>(v2056)
  t371 = extract<63:56>(v2048)
  t372 = extract<55:48>(v2048)
  t373 = extract<47:40>(v2048)
  t374 = extract<39:32>(v2048)
  t375 = extract<31:24>(v2048)
  t376 = extract<23:16>(v2048)
  t377 = extract<15:8>(v2048)
  t378 = extract<63:56>(v2049)
  t379 = extract<55:48>(v2049)
  t380 = extract<47:40>(v2049)
  t381 = extract<39:32>(v2049)
  t382 = extract<31:24>(v2049)
  t383 = extract<23:16>(v2049)
  t384 = extract<15:8>(v2049)
  t385 = extract<63:56>(v2055)
  t386 = extract<55:48>(v2055)
  t387 = extract<47:40>(v2055)
  t388 = extract<39:32>(v2055)
  t389 = extract<31:24>(v2055)
  t390 = extract<23:16>(v2055)
  t391 = extract<15:8>(v2055)
  t392 = extract<63:56>(v2054)
  t393 = extract<55:48>(v2054)
  t394 = extract<47:40>(v2054)
  t395 = extract<39:32>(v2054)
  t396 = extract<31:24>(v2054)
  t397 = extract<23:16>(v2054)
  t398 = extract<15:8>(v2054)
  t399 = extract<63:56>(v2051)
  t400 = extract<55:48>(v2051)
  t401 = extract<47:40>(v2051)
  t402 = extract<39:32>(v2051)
  t403 = extract<31:24>(v2051)
  t404 = extract<23:16>(v2051)
  t405 = extract<15:8>(v2051)
  t406 = extract<63:56>(v2247)
  t407 = extract<55:48>(v2247)
  t408 = extract<47:40>(v2247)
  t409 = extract<39:32>(v2247)
  t410 = extract<31:24>(v2247)
  t411 = extract<23:16>(v2247)
  t412 = extract<15:8>(v2247)
  t413 = extract<63:56>(v2058)
  t414 = extract<55:48>(v2058)
  t415 = extract<47:40>(v2058)
  t416 = extract<39:32>(v2058)
  t417 = extract<31:24>(v2058)
  t418 = extract<23:16>(v2058)
  t419 = extract<15:8>(v2058)
  t420 = extract<63:56>(v2053)
  t421 = extract<55:48>(v2053)
  t422 = extract<47:40>(v2053)
  t423 = extract<39:32>(v2053)
  t424 = extract<31:24>(v2053)
  t425 = extract<23:16>(v2053)
  t426 = extract<15:8>(v2053)
  t427 = extract<63:56>(v2057)
  t428 = extract<55:48>(v2057)
  t429 = extract<47:40>(v2057)
  t430 = extract<39:32>(v2057)
  t431 = extract<31:24>(v2057)
  t432 = extract<23:16>(v2057)
  t433 = extract<15:8>(v2057)
  t434 = extract<63:56>(v3375)
  t435 = extract<55:48>(v3375)
  t436 = extract<47:40>(v3375)
  t437 = extract<39:32>(v3375)
  t438 = extract<31:24>(v3375)
  t439 = extract<23:16>(v3375)
  t440 = extract<15:8>(v3375)
  t441 = extract<63:56>(v3388)
  t442 = extract<55:48>(v3388)
  t443 = extract<47:40>(v3388)
  t444 = extract<39:32>(v3388)
  t445 = extract<31:24>(v3388)
  t446 = extract<23:16>(v3388)
  t447 = extract<15:8>(v3388)
  t448 = extract<63:56>(v3401)
  t449 = extract<55:48>(v3401)
  t450 = extract<47:40>(v3401)
  t451 = extract<39:32>(v3401)
  t452 = extract<31:24>(v3401)
  t453 = extract<23:16>(v3401)
  t454 = extract<15:8>(v3401)
  t455 = extract<63:56>(v3414)
  t456 = extract<55:48>(v3414)
  t457 = extract<47:40>(v3414)
  t458 = extract<39:32>(v3414)
  t459 = extract<31:24>(v3414)
  t460 = extract<23:16>(v3414)
  t461 = extract<15:8>(v3414)
  t462 = extract<63:56>(v3429)
  t463 = extract<55:48>(v3429)
  t464 = extract<47:40>(v3429)
  t465 = extract<39:32>(v3429)
  t466 = extract<31:24>(v3429)
  t467 = extract<23:16>(v3429)
  t468 = extract<15:8>(v3429)
  t469 = extract<63:56>(v3442)
  t470 = extract<55:48>(v3442)
  t471 = extract<47:40>(v3442)
  t472 = extract<39:32>(v3442)
  t473 = extract<31:24>(v3442)
  t474 = extract<23:16>(v3442)
  t475 = extract<15:8>(v3442)
  t476 = extract<63:56>(v3444)
  t477 = extract<55:48>(v3444)
  t478 = extract<47:40>(v3444)
  t479 = extract<39:32>(v3444)
  t480 = extract<31:24>(v3444)
  t481 = extract<23:16>(v3444)
  t482 = extract<15:8>(v3444)
  t483 = extract<63:56>(v3790)
  t484 = extract<55:48>(v3790)
  t485 = extract<47:40>(v3790)
  t486 = extract<39:32>(v3790)
  t487 = extract<31:24>(v3790)
  t488 = extract<23:16>(v3790)
  t489 = extract<15:8>(v3790)
  t490 = extract<63:56>(v3805)
  t491 = extract<55:48>(v3805)
  t492 = extract<47:40>(v3805)
  t493 = extract<39:32>(v3805)
  t494 = extract<31:24>(v3805)
  t495 = extract<23:16>(v3805)
  t496 = extract<15:8>(v3805)
  t497 = (extract<31:0>(v4743) & 0x1)
  t498 = extract<63:56>(v4746)
  t499 = extract<55:48>(v4746)
  t500 = extract<47:40>(v4746)
  t501 = extract<39:32>(v4746)
  t502 = extract<31:24>(v4745)
  t503 = extract<23:16>(v4745)
  t504 = extract<15:8>(v4745)
  t505 = extract<63:56>(v4815)
  t506 = extract<55:48>(v4815)
  t507 = extract<47:40>(v4815)
  t508 = extract<39:32>(v4815)
  t509 = extract<31:24>(v4815)
  t510 = extract<23:16>(v4815)
  t511 = extract<15:8>(v4815)
  t512 = extract<63:56>(v5458)
  t513 = extract<55:48>(v5458)
  t514 = extract<47:40>(v5458)
  t515 = extract<39:32>(v5458)
  t516 = extract<31:24>(v5458)
  t517 = extract<23:16>(v5458)
  t518 = extract<15:8>(v5458)
  t519 = extract<63:56>(v5554)
  t520 = extract<55:48>(v5554)
  t521 = extract<47:40>(v5554)
  t522 = extract<39:32>(v5554)
  t523 = extract<31:24>(v5554)
  t524 = extract<23:16>(v5554)
  t525 = extract<15:8>(v5554)
  t526 = extract<63:56>(v5812)
  t527 = extract<55:48>(v5812)
  t528 = extract<47:40>(v5812)
  t529 = extract<39:32>(v5812)
  t530 = extract<31:24>(v5812)
  t531 = extract<23:16>(v5812)
  t532 = extract<15:8>(v5812)
  t533 = extract<31:0>(v5833)
  t534 = (v5839 & 0x3fffff)
  t535 = extract<31:0>((0x10 + v5833))
  t536 = (v5850 & 0x3fffff)
  t537 = extract<31:0>(v5863)
  t538 = (v5870 & 0x3fffff)
  t539 = (v5853 - v5842)
  t540 = (extract<31:0>(v5863) + zext<?>(v5883))
  t541 = (0x3fffff & v5889)
  t542 = (v5898 - v5873)
  t543 = (extract<31:0>(v5922) + zext<?>(v5931))
  t544 = extract<63:56>(v6150)
  t545 = extract<55:48>(v6150)
  t546 = extract<47:40>(v6150)
  t547 = extract<39:32>(v6150)
  t548 = extract<31:24>(v6150)
  t549 = extract<23:16>(v6150)
  t550 = extract<15:8>(v6150)
  t551 = extract<63:56>(v6163)
  t552 = extract<55:48>(v6163)
  t553 = extract<47:40>(v6163)
  t554 = extract<39:32>(v6163)
  t555 = extract<31:24>(v6163)
  t556 = extract<23:16>(v6163)
  t557 = extract<15:8>(v6163)
  t558 = extract<63:56>(v6176)
  t559 = extract<55:48>(v6176)
  t560 = extract<47:40>(v6176)
  t561 = extract<39:32>(v6176)
  t562 = extract<31:24>(v6176)
  t563 = extract<23:16>(v6176)
  t564 = extract<15:8>(v6176)
  t565 = extract<63:56>(v5993)
  t566 = extract<55:48>(v5993)
  t567 = extract<47:40>(v5993)
  t568 = extract<39:32>(v5993)
  t569 = extract<31:24>(v5993)
  t570 = extract<23:16>(v5993)
  t571 = extract<15:8>(v5993)
  t572 = extract<63:56>(v6011)
  t573 = extract<55:48>(v6011)
  t574 = extract<47:40>(v6011)
  t575 = extract<39:32>(v6011)
  t576 = extract<31:24>(v6011)
  t577 = extract<23:16>(v6011)
  t578 = extract<15:8>(v6011)
  t579 = extract<63:56>(v6044)
  t580 = extract<55:48>(v6044)
  t581 = extract<47:40>(v6044)
  t582 = extract<39:32>(v6044)
  t583 = extract<31:24>(v6044)
  t584 = extract<23:16>(v6044)
  t585 = extract<15:8>(v6044)
  t586 = extract<63:56>(v6071)
  t587 = extract<55:48>(v6071)
  t588 = extract<47:40>(v6071)
  t589 = extract<39:32>(v6071)
  t590 = extract<31:24>(v6071)
  t591 = extract<23:16>(v6071)
  t592 = extract<15:8>(v6071)
  t593 = extract<63:56>(v6488)
  t594 = extract<55:48>(v6488)
  t595 = extract<47:40>(v6488)
  t596 = extract<39:32>(v6488)
  t597 = extract<31:24>(v6488)
  t598 = extract<23:16>(v6488)
  t599 = extract<15:8>(v6488)
  t600 = extract<63:56>(v6667)
  t601 = extract<55:48>(v6667)
  t602 = extract<47:40>(v6667)
  t603 = extract<39:32>(v6667)
  t604 = extract<31:24>(v6667)
  t605 = extract<23:16>(v6667)
  t606 = extract<15:8>(v6667)
  t607 = (v6709 - v6711)
  t608 = ((v6715 == 1) ? 0x1 : 0x0)
  t609 = (v6709 - v6725)
  t610 = extract<63:56>(v6709)
  t611 = extract<55:48>(v6709)
  t612 = extract<47:40>(v6709)
  t613 = extract<39:32>(v6709)
  t614 = extract<31:24>(v6709)
  t615 = extract<23:16>(v6709)
  t616 = extract<15:8>(v6709)
  t617 = extract<63:56>(v7185)
  t618 = extract<55:48>(v7185)
  t619 = extract<47:40>(v7185)
  t620 = extract<39:32>(v7185)
  t621 = extract<31:24>(v7185)
  t622 = extract<23:16>(v7185)
  t623 = extract<15:8>(v7185)
  t624 = extract<63:56>(v7200)
  t625 = extract<55:48>(v7200)
  t626 = extract<47:40>(v7200)
  t627 = extract<39:32>(v7200)
  t628 = extract<31:24>(v7200)
  t629 = extract<23:16>(v7200)
  t630 = extract<15:8>(v7200)
  t631 = extract<63:56>(v7482)
  t632 = extract<55:48>(v7482)
  t633 = extract<47:40>(v7482)
  t634 = extract<39:32>(v7482)
  t635 = extract<31:24>(v7482)
  t636 = extract<23:16>(v7482)
  t637 = extract<15:8>(v7482)
  t638 = extract<63:56>(v7550)
  t639 = extract<55:48>(v7550)
  t640 = extract<47:40>(v7550)
  t641 = extract<39:32>(v7550)
  t642 = extract<31:24>(v7550)
  t643 = extract<23:16>(v7550)
  t644 = extract<15:8>(v7550)
  t645 = extract<63:56>(v7569)
  t646 = extract<55:48>(v7569)
  t647 = extract<47:40>(v7569)
  t648 = extract<39:32>(v7569)
  t649 = extract<31:24>(v7569)
  t650 = extract<23:16>(v7569)
  t651 = extract<15:8>(v7569)
  t652 = (v7662 - v7669)
  t653 = extract<63:56>(v7728)
  t654 = extract<55:48>(v7728)
  t655 = extract<47:40>(v7728)
  t656 = extract<39:32>(v7728)
  t657 = extract<31:24>(v7728)
  t658 = extract<23:16>(v7728)
  t659 = extract<15:8>(v7728)
  t660 = extract<63:56>(v7741)
  t661 = extract<55:48>(v7741)
  t662 = extract<47:40>(v7741)
  t663 = extract<39:32>(v7741)
  t664 = extract<31:24>(v7741)
  t665 = extract<23:16>(v7741)
  t666 = extract<15:8>(v7741)
  t667 = extract<63:56>(v7767)
  t668 = extract<55:48>(v7767)
  t669 = extract<47:40>(v7767)
  t670 = extract<39:32>(v7767)
  t671 = extract<31:24>(v7767)
  t672 = extract<23:16>(v7767)
  t673 = extract<15:8>(v7767)
  t674 = extract<63:56>(v7780)
  t675 = extract<55:48>(v7780)
  t676 = extract<47:40>(v7780)
  t677 = extract<39:32>(v7780)
  t678 = extract<31:24>(v7780)
  t679 = extract<23:16>(v7780)
  t680 = extract<15:8>(v7780)
  t681 = extract<63:56>(v7793)
  t682 = extract<55:48>(v7793)
  t683 = extract<47:40>(v7793)
  t684 = extract<39:32>(v7793)
  t685 = extract<31:24>(v7793)
  t686 = extract<23:16>(v7793)
  t687 = extract<15:8>(v7793)
  t688 = extract<63:56>(v7806)
  t689 = extract<55:48>(v7806)
  t690 = extract<47:40>(v7806)
  t691 = extract<39:32>(v7806)
  t692 = extract<31:24>(v7806)
  t693 = extract<23:16>(v7806)
  t694 = extract<15:8>(v7806)
  t695 = (extract<31:0>(v7686) & extract<31:0>(v7611))
  t696 = extract<63:56>(v7824)
  t697 = extract<55:48>(v7824)
  t698 = extract<47:40>(v7824)
  t699 = extract<39:32>(v7824)
  t700 = extract<31:24>(v7823)
  t701 = extract<23:16>(v7823)
  t702 = extract<15:8>(v7823)
  t703 = (v7901 - v7899)
  t704 = ((v7905 == 1) ? 0x1 : 0x0)
  t705 = (v7901 - v7915)
  t706 = extract<31:0>(v7901)
  t707 = (v8151 & extract<31:0>(v7932))
  t708 = extract<63:56>(v8155)
  t709 = extract<55:48>(v8155)
  t710 = extract<47:40>(v8155)
  t711 = extract<39:32>(v8155)
  t712 = extract<31:24>(v8154)
  t713 = extract<23:16>(v8154)
  t714 = extract<15:8>(v8154)
  t715 = extract<63:56>(v8187)
  t716 = extract<55:48>(v8187)
  t717 = extract<47:40>(v8187)
  t718 = extract<39:32>(v8187)
  t719 = extract<31:24>(v8187)
  t720 = extract<23:16>(v8187)
  t721 = extract<15:8>(v8187)
  t722 = extract<63:56>(v8468)
  t723 = extract<55:48>(v8468)
  t724 = extract<47:40>(v8468)
  t725 = extract<39:32>(v8468)
  t726 = extract<31:24>(v8468)
  t727 = extract<23:16>(v8468)
  t728 = extract<15:8>(v8468)
  t729 = extract<31:0>(v8646)
  t730 = ((((~(v6736) & ~(v6740)) == 1) ? 0x1 : 0x0) & extract<7:0>(v7901))
  t731 = zext<?>(v8658)
  t732 = extract<63:56>(v8660)
  t733 = extract<55:48>(v8660)
  t734 = extract<47:40>(v8660)
  t735 = extract<39:32>(v8660)
  t736 = extract<31:24>(v8659)
  t737 = extract<23:16>(v8659)
  t738 = extract<15:8>(v8659)
  t739 = extract<63:56>(v9396)
  t740 = extract<55:48>(v9396)
  t741 = extract<47:40>(v9396)
  t742 = extract<39:32>(v9396)
  t743 = extract<31:24>(v9396)
  t744 = extract<23:16>(v9396)
  t745 = extract<15:8>(v9396)
  t746 = ((extract<7:0>(v9417) ^ 0x1) | ((v7905 == 1) ? 0x1 : 0x0))
  t747 = zext<?>(v9456)
  t748 = extract<63:56>(v9458)
  t749 = extract<55:48>(v9458)
  t750 = extract<47:40>(v9458)
  t751 = extract<39:32>(v9458)
  t752 = extract<31:24>(v9457)
  t753 = extract<23:16>(v9457)
  t754 = extract<15:8>(v9457)
  t755 = (v9457 & 0x1)
  t756 = extract<63:56>(v9530)
  t757 = extract<55:48>(v9530)
  t758 = extract<47:40>(v9530)
  t759 = extract<39:32>(v9530)
  t760 = extract<31:24>(v9530)
  t761 = extract<23:16>(v9530)
  t762 = extract<15:8>(v9530)
  t763 = extract<63:56>(v9570)
  t764 = extract<55:48>(v9570)
  t765 = extract<47:40>(v9570)
  t766 = extract<39:32>(v9570)
  t767 = extract<31:24>(v9570)
  t768 = extract<23:16>(v9570)
  t769 = extract<15:8>(v9570)
  t770 = extract<63:56>(v9887)
  t771 = extract<55:48>(v9887)
  t772 = extract<47:40>(v9887)
  t773 = extract<39:32>(v9887)
  t774 = extract<31:24>(v9887)
  t775 = extract<23:16>(v9887)
  t776 = extract<15:8>(v9887)
  t777 = extract<63:56>(v9908)
  t778 = extract<55:48>(v9908)
  t779 = extract<47:40>(v9908)
  t780 = extract<39:32>(v9908)
  t781 = extract<31:24>(v9908)
  t782 = extract<23:16>(v9908)
  t783 = extract<15:8>(v9908)
  t784 = extract<63:56>(v10784)
  t785 = extract<55:48>(v10784)
  t786 = extract<47:40>(v10784)
  t787 = extract<39:32>(v10784)
  t788 = extract<31:24>(v10784)
  t789 = extract<23:16>(v10784)
  t790 = extract<15:8>(v10784)
  t791 = extract<63:56>(v10797)
  t792 = extract<55:48>(v10797)
  t793 = extract<47:40>(v10797)
  t794 = extract<39:32>(v10797)
  t795 = extract<31:24>(v10797)
  t796 = extract<23:16>(v10797)
  t797 = extract<15:8>(v10797)
  t798 = extract<63:56>(v10810)
  t799 = extract<55:48>(v10810)
  t800 = extract<47:40>(v10810)
  t801 = extract<39:32>(v10810)
  t802 = extract<31:24>(v10810)
  t803 = extract<23:16>(v10810)
  t804 = extract<15:8>(v10810)
  t805 = extract<63:56>(v10501)
  t806 = extract<55:48>(v10501)
  t807 = extract<47:40>(v10501)
  t808 = extract<39:32>(v10501)
  t809 = extract<31:24>(v10501)
  t810 = extract<23:16>(v10501)
  t811 = extract<15:8>(v10501)
  t812 = extract<63:56>(v10749)
  t813 = extract<55:48>(v10749)
  t814 = extract<47:40>(v10749)
  t815 = extract<39:32>(v10749)
  t816 = extract<31:24>(v10749)
  t817 = extract<23:16>(v10749)
  t818 = extract<15:8>(v10749)
  t819 = ((extract<7:0>(v9417) ^ 0x1) | ((v6715 == 1) ? 0x1 : 0x0))
  t820 = zext<?>(v10849)
  t821 = (v10850 & concat(v9465, v9466, v9467, v9468))
  t822 = (0x1 | ((v7905 == 1) ? 0x1 : 0x0))
  t823 = zext<?>(v10882)
  t824 = extract<63:56>(v10954)
  t825 = extract<55:48>(v10954)
  t826 = extract<47:40>(v10954)
  t827 = extract<39:32>(v10954)
  t828 = extract<31:24>(v10954)
  t829 = extract<23:16>(v10954)
  t830 = extract<15:8>(v10954)
  t831 = extract<63:56>(v10985)
  t832 = extract<55:48>(v10985)
  t833 = extract<47:40>(v10985)
  t834 = extract<39:32>(v10985)
  t835 = extract<31:24>(v10985)
  t836 = extract<23:16>(v10985)
  t837 = extract<15:8>(v10985)
  t838 = extract<63:56>(v11184)
  t839 = extract<55:48>(v11184)
  t840 = extract<47:40>(v11184)
  t841 = extract<39:32>(v11184)
  t842 = extract<31:24>(v11184)
  t843 = extract<23:16>(v11184)
  t844 = extract<15:8>(v11184)
  t845 = extract<63:56>(v11335)
  t846 = extract<55:48>(v11335)
  t847 = extract<47:40>(v11335)
  t848 = extract<39:32>(v11335)
  t849 = extract<31:24>(v11335)
  t850 = extract<23:16>(v11335)
  t851 = extract<15:8>(v11335)
  t852 = extract<63:56>(v11364)
  t853 = extract<55:48>(v11364)
  t854 = extract<47:40>(v11364)
  t855 = extract<39:32>(v11364)
  t856 = extract<31:24>(v11364)
  t857 = extract<23:16>(v11364)
  t858 = extract<15:8>(v11364)
  t859 = extract<63:56>(v11603)
  t860 = extract<55:48>(v11603)
  t861 = extract<47:40>(v11603)
  t862 = extract<39:32>(v11603)
  t863 = extract<31:24>(v11603)
  t864 = extract<23:16>(v11603)
  t865 = extract<15:8>(v11603)
  t866 = extract<63:56>(v11607)
  t867 = extract<55:48>(v11607)
  t868 = extract<47:40>(v11607)
  t869 = extract<39:32>(v11607)
  t870 = extract<31:24>(v11607)
  t871 = extract<23:16>(v11607)
  t872 = extract<15:8>(v11607)
  t873 = extract<63:56>(v11627)
  t874 = extract<55:48>(v11627)
  t875 = extract<47:40>(v11627)
  t876 = extract<39:32>(v11627)
  t877 = extract<31:24>(v11627)
  t878 = extract<23:16>(v11627)
  t879 = extract<15:8>(v11627)
  t880 = extract<63:56>(v11617)
  t881 = extract<55:48>(v11617)
  t882 = extract<47:40>(v11617)
  t883 = extract<39:32>(v11617)
  t884 = extract<31:24>(v11617)
  t885 = extract<23:16>(v11617)
  t886 = extract<15:8>(v11617)
  t887 = extract<63:56>(v11623)
  t888 = extract<55:48>(v11623)
  t889 = extract<47:40>(v11623)
  t890 = extract<39:32>(v11623)
  t891 = extract<31:24>(v11623)
  t892 = extract<23:16>(v11623)
  t893 = extract<15:8>(v11623)
  t894 = extract<63:56>(v11581)
  t895 = extract<55:48>(v11581)
  t896 = extract<47:40>(v11581)
  t897 = extract<39:32>(v11581)
  t898 = extract<31:24>(v11581)
  t899 = extract<23:16>(v11581)
  t900 = extract<15:8>(v11581)
  t901 = extract<63:56>(v11637)
  t902 = extract<55:48>(v11637)
  t903 = extract<47:40>(v11637)
  t904 = extract<39:32>(v11637)
  t905 = extract<31:24>(v11637)
  t906 = extract<23:16>(v11637)
  t907 = extract<15:8>(v11637)
  t908 = extract<63:56>(v11615)
  t909 = extract<55:48>(v11615)
  t910 = extract<47:40>(v11615)
  t911 = extract<39:32>(v11615)
  t912 = extract<31:24>(v11615)
  t913 = extract<23:16>(v11615)
  t914 = extract<15:8>(v11615)
  t915 = extract<63:56>(v11597)
  t916 = extract<55:48>(v11597)
  t917 = extract<47:40>(v11597)
  t918 = extract<39:32>(v11597)
  t919 = extract<31:24>(v11597)
  t920 = extract<23:16>(v11597)
  t921 = extract<15:8>(v11597)
  t922 = extract<63:56>(v11907)
  t923 = extract<55:48>(v11907)
  t924 = extract<47:40>(v11907)
  t925 = extract<39:32>(v11907)
  t926 = extract<31:24>(v11907)
  t927 = extract<23:16>(v11907)
  t928 = extract<15:8>(v11907)
  t929 = extract<63:56>(v11900)
  t930 = extract<55:48>(v11900)
  t931 = extract<47:40>(v11900)
  t932 = extract<39:32>(v11900)
  t933 = extract<31:24>(v11900)
  t934 = extract<23:16>(v11900)
  t935 = extract<15:8>(v11900)
  t936 = (v12060 & v12045)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f24cd1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18157999e: mov rbp, rsp
    rbp = v2770;

    // 0x1815799b0: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1815799c6: mov rbx, rcx
    rbx = v2798;

    // 0x1815799ef: mov r14, rax
    r14 = v2841;

    // 0x1815799f2: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x181579a12: mov rcx, rdx
    rcx = v2855;

    // 0x181579a25: imul rsi, r14
    rsi = v2875;

    // 0x181579a36: mov rax, r8
    rax = v2845;

    // 0x181579a3d: xor r8, rdi
    r8 = v2895;

    // 0x181579a44: mov rcx, r8
    rcx = v2917;

    // 0x181579a4b: mov r9, r8
    r9 = v2917;

    // 0x181579a69: mov rdi, rax
    rdi = v2897;

    // 0x181579a6c: xor rdi, rsi
    rdi = v2965;

    // 0x181579a73: mov rcx, rdi
    rcx = v2976;

    // 0x181579a7a: mov r8, rdi
    r8 = v2976;

    // 0x181579aa5: mov r8, rax
    r8 = v2897;

    // 0x181579aa8: xor r8, rsi
    r8 = v3032;

    // 0x181579aaf: mov rcx, r8
    rcx = v3043;

    // 0x181579ab6: mov r10, r8
    r10 = v3043;

    // 0x181579aee: mov r8, rax
    r8 = v2897;

    // 0x181579af1: xor r8, rdi
    r8 = v3126;

    // 0x181579af8: mov rcx, r8
    rcx = v3137;

    // 0x181579aff: mov r10, r8
    r10 = v3137;

    // 0x181579b2a: mov r8, rax
    r8 = v3198;

    // 0x181579b3b: mov r9, r11
    r9 = v2794;

    // 0x181579b41: mov rsi, rdx
    rsi = v2855;

    // 0x181579b54: imul rdi, r14
    rdi = v3241;

    // 0x181579b5e: mov rax, r12
    rax = v2673;

    // 0x181579b6e: mov rsi, rdx
    rsi = v2855;

    // 0x181579b81: imul rdi, r14
    rdi = v3292;

    // 0x181579b85: mov r11, r14
    r11 = v2843;

    // 0x181579b8b: mov r14, rbx
    r14 = v2802;

    // 0x181579baa: add rsi, qword ptr [rax + 0x50]
    rsi = v2234;

    // 0x181579bb5: mov rsi, qword ptr [rax]
    rsi = v2710;

    // 0x181579bbc: mov rsi, qword ptr [rax + 8]
    rsi = v2059;

    // 0x181579bc4: mov rsi, qword ptr [rax + 0x38]
    rsi = v2050;

    // 0x181579bcc: mov rsi, qword ptr [rax + 0x80]
    rsi = v2049;

    // 0x181579bda: mov rsi, qword ptr [rax + 0xb8]
    rsi = v2054;

    // 0x181579be5: mov rdi, qword ptr [rax + 0xc0]
    rdi = v2398;

    // 0x181579bec: mov rsi, qword ptr [rax + 0xf0]
    rsi = v2247;

    // 0x181579bf7: mov r10, qword ptr [rax + 0x138]
    r10 = v2053;

    // 0x181579bfe: mov rbx, qword ptr [rax + 0x178]
    rbx = v2057;

    // 0x181579c05: mov r8, qword ptr [rax + 0x78]
    r8 = v2048;

    // 0x181579c36: mov r12, r11
    r12 = v3304;

    // 0x181579c39: imul r12, rdx
    r12 = v2855;

    // 0x181579c66: imul r13, r11
    r13 = v3566;

    // 0x181579c92: mov r12, r14
    r12 = v3616;

    // 0x181579c98: mov r13, r12
    r13 = v3620;

    // 0x181579caf: imul rax, r11
    rax = v3640;

    // 0x181579d00: imul rcx, r11
    rcx = v3745;

    // 0x181579d22: mov r11, qword ptr [rbp - 0x48]
    r11 = v3429;

    // 0x181579d26: imul r11, rax
    r11 = t1;

    // 0x181579d31: add r8, r11
    r8 = t2;

    // 0x181579d63: mov r8, rcx
    r8 = v3871;

    // 0x181579d77: mov rcx, rdi
    rcx = v3427;

    // 0x181579da7: imul rdx, r8
    rdx = v3915;

    // 0x181579dab: mov r15, r8
    r15 = v3873;

    // 0x181579dc1: mov r9, r10
    r9 = v3967;

    // 0x181579dc4: xor r9, rdx
    r9 = v3969;

    // 0x181579dcb: mov rcx, r9
    rcx = v3980;

    // 0x181579dd2: mov r8, r9
    r8 = v3980;

    // 0x181579dfa: mov rdi, r10
    rdi = v3967;

    // 0x181579dfd: xor rdi, rdx
    rdi = v4030;

    // 0x181579e04: mov rcx, rdi
    rcx = v4041;

    // 0x181579e0b: mov r9, rdi
    r9 = v4041;

    // 0x181579e45: mov r9, r10
    r9 = v3967;

    // 0x181579e48: xor r9, rdx
    r9 = v4125;

    // 0x181579e4f: mov rcx, r9
    rcx = v4136;

    // 0x181579e56: mov r12, r9
    r12 = v4136;

    // 0x181579e5d: shr r12, cl
    r12 = v4151;

    // 0x181579e95: mov r9, r10
    r9 = v3967;

    // 0x181579e98: xor r9, rdi
    r9 = v4228;

    // 0x181579e9f: mov rcx, r9
    rcx = v4239;

    // 0x181579ea6: mov r12, r9
    r12 = v4239;

    // 0x181579ee8: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2845;

    // 0x181579eec: xor rdi, rdx
    rdi = v4332;

    // 0x181579ef3: mov rcx, rdi
    rcx = v4343;

    // 0x181579efa: mov r9, rdi
    r9 = v4343;

    // 0x181579f08: add r13, rax
    r13 = v4081;

    // 0x181579f1c: mov rsi, qword ptr [rbp - 8]
    rsi = v3375;

    // 0x181579f20: mov rdx, rsi
    rdx = v4397;

    // 0x181579f23: xor rdx, rax
    rdx = t3;

    // 0x181579f26: imul rdx, rax
    rdx = t4;

    // 0x181579f2a: mov rcx, rdx
    rcx = v4408;

    // 0x181579f2d: shr rcx, 0x3c
    rcx = t5;

    // 0x181579f31: mov rdi, rdx
    rdi = v4408;

    // 0x181579f34: shr rdi, 0x20
    rdi = t6;

    // 0x181579f38: shr rdi, cl
    rdi = t7;

    // 0x181579f3f: mov rbx, r9
    rbx = v4437;

    // 0x181579f46: xor rdi, rdx
    rdi = t8;

    // 0x181579f49: imul rdi, rax
    rdi = t9;

    // 0x181579f57: mov r9, rsi
    r9 = v4397;

    // 0x181579f5a: xor r9, rdx
    r9 = t10;

    // 0x181579f5d: imul r9, rdx
    r9 = t11;

    // 0x181579f61: mov rcx, r9
    rcx = v4479;

    // 0x181579f64: shr rcx, 0x3c
    rcx = t12;

    // 0x181579f68: mov rax, r9
    rax = v4479;

    // 0x181579f6b: shr rax, 0x20
    rax = t13;

    // 0x181579f6f: shr rax, cl
    rax = t14;

    // 0x181579f72: xor rax, r9
    rax = t15;

    // 0x181579f75: imul rax, rdx
    rax = t16;

    // 0x181579f79: xor rdi, rax
    rdi = t17;

    // 0x181579f86: xor rdx, rdi
    rdx = t18;

    // 0x181579f93: mov r11, rsi
    r11 = v4397;

    // 0x181579f96: xor r11, r9
    r11 = t19;

    // 0x181579f99: imul r11, r9
    r11 = t20;

    // 0x181579f9d: mov rcx, r11
    rcx = v4546;

    // 0x181579fa0: shr rcx, 0x3c
    rcx = t21;

    // 0x181579fa4: mov rdi, r11
    rdi = v4546;

    // 0x181579fa7: shr rdi, 0x20
    rdi = t22;

    // 0x181579fab: shr rdi, cl
    rdi = t23;

    // 0x181579fae: xor rdi, r11
    rdi = t24;

    // 0x181579fb1: imul rdi, r9
    rdi = t25;

    // 0x181579fb5: xor rdi, rax
    rdi = t26;

    // 0x181579fc2: mov r11, rsi
    r11 = v4397;

    // 0x181579fc5: xor r11, r9
    r11 = t27;

    // 0x181579fc8: imul r11, r9
    r11 = t28;

    // 0x181579fcc: mov rcx, r11
    rcx = v4604;

    // 0x181579fcf: shr rcx, 0x3c
    rcx = t29;

    // 0x181579fd3: mov r12, r11
    r12 = v4604;

    // 0x181579fd6: shr r12, 0x20
    r12 = t30;

    // 0x181579fda: shr r12, cl
    r12 = t31;

    // 0x181579fe7: xor rcx, rdi
    rcx = t32;

    // 0x181579fea: or rcx, rdx
    rcx = t33;

    // 0x181579fed: xor r12, r11
    r12 = t34;

    // 0x181579ff0: imul r12, r9
    r12 = t35;

    // 0x181579ff4: xor r12, rax
    r12 = t36;

    // 0x18157a001: xor r9, r12
    r9 = t37;

    // 0x18157a004: imul r13, r15
    r13 = v4376;

    // 0x18157a01a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3220;

    // 0x18157a020: mov r15, qword ptr [rbp - 0x18]
    r15 = v3304;

    // 0x18157a035: mov r11, r12
    r11 = v4718;

    // 0x18157a038: sub r11, rdx
    r11 = v4720;

    // 0x18157a03b: imul r11, rbx
    r11 = v4722;

    // 0x18157a03f: or r9, rcx
    r9 = t38;

    // 0x18157a047: sete cl
    rcx = t39;

    // 0x18157a04a: and ecx, r15d
    rcx = t40;

    // 0x18157a04d: mov r9, rcx
    r9 = v4746;

    // 0x18157a05e: xor rsi, r15
    rsi = t41;

    // 0x18157a061: imul rsi, r15
    rsi = t42;

    // 0x18157a065: mov rcx, rsi
    rcx = v4775;

    // 0x18157a068: shr rcx, 0x3c
    rcx = t43;

    // 0x18157a06c: mov rbx, rsi
    rbx = v4775;

    // 0x18157a06f: shr rbx, 0x20
    rbx = t44;

    // 0x18157a073: shr rbx, cl
    rbx = t45;

    // 0x18157a076: xor rbx, rsi
    rbx = t46;

    // 0x18157a079: imul rbx, r15
    rbx = t47;

    // 0x18157a07d: xor rbx, rax
    rbx = t48;

    // 0x18157a084: add r11, rdx
    r11 = v4730;

    // 0x18157a087: mov rax, rbx
    rax = v4815;

    // 0x18157a08a: sub rax, r11
    rax = t49;

    // 0x18157a097: add rdx, rax
    rdx = t50;

    // 0x18157a09a: imul rdx, r9
    rdx = t51;

    // 0x18157a0a8: xor r10, rbx
    r10 = v4865;

    // 0x18157a0af: mov rcx, r10
    rcx = v4874;

    // 0x18157a0b6: mov rax, r10
    rax = v4874;

    // 0x18157a0c0: add rdx, r11
    rdx = t52;

    // 0x18157a0cd: mov r15, qword ptr [rbp - 0x28]
    r15 = v3873;

    // 0x18157a0d7: sub r12, rdx
    r12 = t53;

    // 0x18157a0dd: imul r12, rdi
    r12 = v4940;

    // 0x18157a0e5: sub rax, rdx
    rax = t54;

    // 0x18157a0e8: sub rax, r12
    rax = t55;

    // 0x18157a0f5: mov r8, qword ptr [rbp - 0x38]
    r8 = v2845;

    // 0x18157a0f9: mov rbx, r8
    rbx = v4983;

    // 0x18157a0fc: xor rbx, rsi
    rbx = v4981;

    // 0x18157a103: mov rcx, rbx
    rcx = v4994;

    // 0x18157a10a: mov r11, rbx
    r11 = v4994;

    // 0x18157a11e: add r9, rax
    r9 = t56;

    // 0x18157a132: mov rbx, r8
    rbx = v4983;

    // 0x18157a135: xor rbx, rsi
    rbx = v5044;

    // 0x18157a13c: mov rcx, rbx
    rcx = v5055;

    // 0x18157a143: mov rax, rbx
    rax = v5055;

    // 0x18157a154: mov rcx, r14
    rcx = v4325;

    // 0x18157a15e: mov r14, r15
    r14 = v4929;

    // 0x18157a185: mov rbx, r8
    rbx = v4983;

    // 0x18157a188: xor rbx, r11
    rbx = v5147;

    // 0x18157a18f: mov rcx, rbx
    rcx = v5158;

    // 0x18157a196: mov r15, rbx
    r15 = v5158;

    // 0x18157a1c9: mov r14, r8
    r14 = v4983;

    // 0x18157a1cc: xor r14, r11
    r14 = v5231;

    // 0x18157a1d3: mov rcx, r14
    rcx = v5242;

    // 0x18157a1da: mov r15, r14
    r15 = v5242;

    // 0x18157a21e: mov r14, r8
    r14 = v4983;

    // 0x18157a221: xor r14, rbx
    r14 = v5326;

    // 0x18157a228: mov rcx, r14
    rcx = v5337;

    // 0x18157a22f: mov r8, r14
    r8 = v5337;

    // 0x18157a243: mov rax, r8
    rax = v5377;

    // 0x18157a246: sub rax, rdx
    rax = t57;

    // 0x18157a249: sub rax, r12
    rax = t58;

    // 0x18157a24c: sub rax, r9
    rax = v5394;

    // 0x18157a259: add rcx, rax
    rcx = t59;

    // 0x18157a25c: add rdx, qword ptr [rbp - 0x58]
    rdx = t60;

    // 0x18157a260: add rdx, r12
    rdx = t61;

    // 0x18157a263: add rdx, r9
    rdx = v5428;

    // 0x18157a270: add rax, rdx
    rax = t62;

    // 0x18157a277: add rax, rcx
    rax = v5446;

    // 0x18157a28c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3388;

    // 0x18157a290: sub rdx, rax
    rdx = t63;

    // 0x18157a29d: add rcx, rdx
    rcx = t64;

    // 0x18157a2ad: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4700;

    // 0x18157a2b4: or rbx, qword ptr [rbp - 0x18]
    rbx = t65;

    // 0x18157a2b8: mov r14, r11
    r14 = v5319;

    // 0x18157a2bb: or r14, rbx
    r14 = v5525;

    // 0x18157a2be: mov rsi, qword ptr [rbp - 8]
    rsi = v5097;

    // 0x18157a2c2: or r14, rsi
    r14 = v5534;

    // 0x18157a2c5: imul rcx, r14
    rcx = t66;

    // 0x18157a2c9: add rdx, rcx
    rdx = t67;

    // 0x18157a2d0: mov rcx, r10
    rcx = v5308;

    // 0x18157a2e1: mov rax, rcx
    rax = v5575;

    // 0x18157a2e7: mov r15, rax
    r15 = v5586;

    // 0x18157a30b: mov r10, rax
    r10 = v5608;

    // 0x18157a31a: imul rdi, qword ptr [rbp - 0x48]
    rdi = t68;

    // 0x18157a31f: mov rax, qword ptr [rbp - 0x40]
    rax = v3805;

    // 0x18157a323: imul rbx, rax
    rbx = t69;

    // 0x18157a327: add r10, r15
    r10 = v5591;

    // 0x18157a332: mov r9, r10
    r9 = v5635;

    // 0x18157a346: lea r15, [r10 + rdx]
    r15 = v5681;

    // 0x18157a372: mov rdx, r12
    rdx = v5735;

    // 0x18157a379: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3790;

    // 0x18157a380: sub rcx, rbx
    rcx = t70;

    // 0x18157a383: add rcx, r15
    rcx = t71;

    // 0x18157a386: add rcx, rdx
    rcx = t72;

    // 0x18157a389: sub rax, rbx
    rax = t73;

    // 0x18157a38c: lea rdx, [rbx + rdi]
    rdx = t74;

    // 0x18157a394: add rdx, rcx
    rdx = v5786;

    // 0x18157a397: sub rax, rcx
    rax = v5778;

    // 0x18157a39e: add rax, rdx
    rax = v5792;

    // 0x18157a3af: imul rsi, qword ptr [rbp - 0x50]
    rsi = t75;

    // 0x18157a3b9: mov ebx, esi
    rbx = t76;

    // 0x18157a3bb: and ebx, eax
    rbx = t77;

    // 0x18157a3bd: lea r13d, [rsi + 0x10]
    r13 = t78;

    // 0x18157a3c1: and r13d, eax
    r13 = t79;

    // 0x18157a3c4: mov rdx, rsi
    rdx = v5833;

    // 0x18157a3c7: shr rdx, 0x16
    rdx = t80;

    // 0x18157a3cb: mov ecx, edx
    rcx = t81;

    // 0x18157a3cd: and ecx, eax
    rcx = t82;

    // 0x18157a3d2: adc edx, 0
    rdx = t83;

    // 0x18157a3d5: and eax, edx
    rax = t84;

    // 0x18157a3d7: shl rdx, 0x16
    rdx = t85;

    // 0x18157a3db: or r13, rdx
    r13 = t86;

    // 0x18157a3de: mov rbx, rsi
    rbx = v5833;

    // 0x18157a3e1: shr rbx, 0x2c
    rbx = t87;

    // 0x18157a3e7: adc ebx, 0
    rbx = t88;

    // 0x18157a3f4: add rax, r10
    rax = v5946;

    // 0x18157a401: and rcx, r13
    rcx = t89;

    // 0x18157a404: shl rbx, 0x2c
    rbx = t90;

    // 0x18157a408: or rcx, rbx
    rcx = t91;

    // 0x18157a40b: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3401;

    // 0x18157a412: sub r13, rcx
    r13 = t92;

    // 0x18157a415: imul r13, r14
    r13 = t93;

    // 0x18157a419: add r13, rcx
    r13 = t94;

    // 0x18157a426: imul rbx, qword ptr [rbp - 0x50]
    rbx = t95;

    // 0x18157a42b: imul rbx, r14
    rbx = t96;

    // 0x18157a42f: add rbx, rsi
    rbx = t97;

    // 0x18157a43f: imul rcx, qword ptr [rbp - 0x48]
    rcx = t98;

    // 0x18157a444: imul rcx, r14
    rcx = t99;

    // 0x18157a448: add rcx, rdi
    rcx = t100;

    // 0x18157a44b: mov rdi, rcx
    rdi = v6036;

    // 0x18157a463: imul rcx, r14
    rcx = t101;

    // 0x18157a467: add rcx, qword ptr [rbp - 0xa8]
    rcx = t102;

    // 0x18157a46e: mov rsi, rcx
    rsi = v6063;

    // 0x18157a482: mov rdx, rax
    rdx = v5948;

    // 0x18157a4aa: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3269;

    // 0x18157a4b1: mov r14, qword ptr [rbp - 0x28]
    r14 = v5458;

    // 0x18157a4b8: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5554;

    // 0x18157a4c0: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5812;

    // 0x18157a4fd: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4199;

    // 0x18157a50b: mov rax, qword ptr [rbp - 0xb0]
    rax = v3841;

    // 0x18157a512: or rax, r11
    rax = v5319;

    // 0x18157a515: or rax, qword ptr [rbp - 0x90]
    rax = v4310;

    // 0x18157a51f: mov rcx, rax
    rcx = v6298;

    // 0x18157a522: mov rax, qword ptr [rbp - 0x38]
    rax = v2845;

    // 0x18157a529: imul rax, rcx
    rax = v6309;

    // 0x18157a541: mov rax, rcx
    rax = v6340;

    // 0x18157a544: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4437;

    // 0x18157a54b: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4700;

    // 0x18157a54f: imul rax, rdi
    rax = v6346;

    // 0x18157a556: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4815;

    // 0x18157a55a: sub rsi, rax
    rsi = t103;

    // 0x18157a567: add rdx, rsi
    rdx = t104;

    // 0x18157a56a: mov r9, qword ptr [rbp - 0x18]
    r9 = v4746;

    // 0x18157a56e: imul rdx, r9
    rdx = t105;

    // 0x18157a575: sub rcx, rdx
    rcx = t106;

    // 0x18157a578: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4948;

    // 0x18157a57c: imul rcx, rbx
    rcx = v6402;

    // 0x18157a583: sub r8, rdx
    r8 = t107;

    // 0x18157a586: sub r8, rcx
    r8 = t108;

    // 0x18157a593: add rsi, r8
    rsi = t109;

    // 0x18157a59a: add rax, rdx
    rax = t110;

    // 0x18157a5a1: add rax, rcx
    rax = t111;

    // 0x18157a5ae: add rcx, rax
    rcx = t112;

    // 0x18157a5b1: add rcx, rsi
    rcx = v6480;

    // 0x18157a5d4: lea rcx, [rax + rdx]
    rcx = v6513;

    // 0x18157a5d8: imul rcx, rdi
    rcx = v6515;

    // 0x18157a5ed: imul rdi, r9
    rdi = t113;

    // 0x18157a5f1: sub rax, rdi
    rax = t114;

    // 0x18157a5f4: add rdx, rax
    rdx = t115;

    // 0x18157a5f7: imul rdx, rbx
    rdx = v6545;

    // 0x18157a5fb: sub rax, rdx
    rax = t116;

    // 0x18157a608: add r8, rax
    r8 = t117;

    // 0x18157a610: sub rax, r8
    rax = v6557;

    // 0x18157a613: add rax, rsi
    rax = t118;

    // 0x18157a621: add rcx, rdi
    rcx = t119;

    // 0x18157a624: add rcx, rdx
    rcx = t120;

    // 0x18157a627: add rcx, r8
    rcx = v6615;

    // 0x18157a62a: add rcx, rax
    rcx = v6623;

    // 0x18157a637: add rax, rcx
    rax = t121;

    // 0x18157a63a: add rax, r14
    rax = t122;

    // 0x18157a63d: mov r12, r10
    r12 = v6148;

    // 0x18157a647: pop rbp
    rbp = v2057;

    // 0x180a086e9: mov rbp, rsp
    rbp = v6672;

    // 0x180a086f3: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180a08702: mov r14, qword ptr [r12 + 0x170]
    r14 = v6321;

    // 0x180a0870a: mov r8, qword ptr [r12 + 0x198]
    r8 = v6488;

    // 0x180a08732: seta cl
    rcx = t123;

    // 0x180a08735: mov rax, rcx
    rax = v6742;

    // 0x180a08746: xor rcx, r8
    rcx = t124;

    // 0x180a08757: add rsi, rcx
    rsi = t125;

    // 0x180a08764: add rdx, rsi
    rdx = t126;

    // 0x180a08771: xor rdi, r8
    rdi = t127;

    // 0x180a0877e: mov r9, r14
    r9 = v6707;

    // 0x180a08781: xor r9, r8
    r9 = v6814;

    // 0x180a08788: mov rcx, r9
    rcx = v6825;

    // 0x180a0878f: mov rsi, r9
    rsi = v6825;

    // 0x180a08796: shr rsi, cl
    rsi = v6840;

    // 0x180a087a3: add r13, rdi
    r13 = t128;

    // 0x180a087b7: mov r10, r14
    r10 = v6707;

    // 0x180a087ba: xor r10, r9
    r10 = v6875;

    // 0x180a087c1: mov rcx, r10
    rcx = v6886;

    // 0x180a087c8: mov rdi, r10
    rdi = v6886;

    // 0x180a087dc: mov rbx, r14
    rbx = v6707;

    // 0x180a087df: xor rbx, r11
    rbx = v6915;

    // 0x180a087e6: mov rcx, rbx
    rcx = v6926;

    // 0x180a087ed: mov r8, rbx
    r8 = v6926;

    // 0x180a0880f: mov r10, r14
    r10 = v6707;

    // 0x180a08812: xor r10, r9
    r10 = v6977;

    // 0x180a08819: mov rcx, r10
    rcx = v6988;

    // 0x180a08820: mov r11, r10
    r11 = v6988;

    // 0x180a08831: imul r13, qword ptr [r12 + 0xa0]
    r13 = t129;

    // 0x180a0883a: imul rdx, rax
    rdx = t130;

    // 0x180a088b2: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v6011;

    // 0x180a088c1: mov rax, r13
    rax = v7028;

    // 0x180a088c4: add rax, rdi
    rax = t131;

    // 0x180a088d1: mov r8, rax
    r8 = v7200;

    // 0x180a088d4: xor r8, rdi
    r8 = t132;

    // 0x180a088d7: imul r8, rdi
    r8 = t133;

    // 0x180a088db: mov rcx, r8
    rcx = v7219;

    // 0x180a088de: shr rcx, 0x3c
    rcx = t134;

    // 0x180a088e2: mov r9, r8
    r9 = v7219;

    // 0x180a088e5: shr r9, 0x20
    r9 = t135;

    // 0x180a088e9: shr r9, cl
    r9 = t136;

    // 0x180a088f6: xor r9, r8
    r9 = t137;

    // 0x180a088f9: imul r9, rdi
    r9 = t138;

    // 0x180a088fd: mov rbx, r9
    rbx = v7271;

    // 0x180a0890a: mov r9, rax
    r9 = v7200;

    // 0x180a0890d: xor r9, r8
    r9 = t139;

    // 0x180a08910: imul r9, r8
    r9 = t140;

    // 0x180a08914: mov rcx, r9
    rcx = v7288;

    // 0x180a08917: shr rcx, 0x3c
    rcx = t141;

    // 0x180a0891b: mov rdi, r9
    rdi = v7288;

    // 0x180a0891e: shr rdi, 0x20
    rdi = t142;

    // 0x180a08922: shr rdi, cl
    rdi = t143;

    // 0x180a08925: xor rdi, r9
    rdi = t144;

    // 0x180a08932: mov r11, rax
    r11 = v7200;

    // 0x180a08935: xor r11, r10
    r11 = t145;

    // 0x180a08938: imul r11, r10
    r11 = t146;

    // 0x180a0893c: mov rcx, r11
    rcx = v7335;

    // 0x180a0893f: shr rcx, 0x3c
    rcx = t147;

    // 0x180a08943: mov r9, r11
    r9 = v7335;

    // 0x180a08946: shr r9, 0x20
    r9 = t148;

    // 0x180a0894a: shr r9, cl
    r9 = t149;

    // 0x180a0894d: imul rdi, r8
    rdi = t150;

    // 0x180a08951: xor r9, r11
    r9 = t151;

    // 0x180a08954: imul r9, r10
    r9 = t152;

    // 0x180a08958: xor r9, rdi
    r9 = t153;

    // 0x180a08965: mov r10, rax
    r10 = v7200;

    // 0x180a0896f: xor r10, r8
    r10 = t154;

    // 0x180a08972: imul r10, r8
    r10 = t155;

    // 0x180a08976: mov rcx, r10
    rcx = v7408;

    // 0x180a08979: shr rcx, 0x3c
    rcx = t156;

    // 0x180a0897d: mov r11, r10
    r11 = v7408;

    // 0x180a08980: shr r11, 0x20
    r11 = t157;

    // 0x180a08984: shr r11, cl
    r11 = t158;

    // 0x180a08991: xor rcx, r9
    rcx = t159;

    // 0x180a08994: xor r11, r10
    r11 = t160;

    // 0x180a08997: imul r11, r8
    r11 = t161;

    // 0x180a0899b: xor r11, rdi
    r11 = t162;

    // 0x180a089a8: xor r9, r11
    r9 = t163;

    // 0x180a089b1: mov r10, qword ptr [r12 + 0x78]
    r10 = v6176;

    // 0x180a089b6: mov r11, r8
    r11 = v7475;

    // 0x180a089b9: mov r15, r8
    r15 = v7475;

    // 0x180a089e4: sub r8, r10
    r8 = t164;

    // 0x180a089e7: add r8, qword ptr [r12 + 8]
    r8 = t165;

    // 0x180a089f0: xor rbx, rdi
    rbx = t166;

    // 0x180a08a04: add r8, rbx
    r8 = t167;

    // 0x180a08a09: or r9, rcx
    r9 = t168;

    // 0x180a08a0c: sete bl
    rbx = t169;

    // 0x180a08a19: xor rax, r9
    rax = t170;

    // 0x180a08a1c: imul rax, r9
    rax = t171;

    // 0x180a08a20: mov rcx, rax
    rcx = v7622;

    // 0x180a08a23: shr rcx, 0x3c
    rcx = t172;

    // 0x180a08a27: mov r11, rax
    r11 = v7622;

    // 0x180a08a2a: shr r11, 0x20
    r11 = t173;

    // 0x180a08a2e: shr r11, cl
    r11 = t174;

    // 0x180a08a31: xor r11, rax
    r11 = t175;

    // 0x180a08a34: imul r11, r9
    r11 = t176;

    // 0x180a08a38: xor r11, rdi
    r11 = t177;

    // 0x180a08a4b: sete r10b
    r10 = t178;

    // 0x180a08a59: mov r9, r14
    r9 = v6707;

    // 0x180a08a5c: xor r9, rdi
    r9 = v7688;

    // 0x180a08a63: mov rcx, r9
    rcx = v7699;

    // 0x180a08a6a: mov r11, r9
    r11 = v7699;

    // 0x180a08a74: mov rcx, qword ptr [r12]
    rcx = v6150;

    // 0x180a08a7f: mov rax, qword ptr [r12 + 0x38]
    rax = v6163;

    // 0x180a08a88: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180a08a94: mov rax, qword ptr [r12 + 0x80]
    rax = v5993;

    // 0x180a08aa0: mov rax, qword ptr [r12 + 0xf0]
    rax = v6044;

    // 0x180a08aaf: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v6071;

    // 0x180a08abe: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180a08ad5: and r10d, ebx
    r10 = t179;

    // 0x180a08af0: imul r8, r10
    r8 = t180;

    // 0x180a08af4: mov rcx, r11
    rcx = v7853;

    // 0x180a08af7: sub rcx, r8
    rcx = t181;

    // 0x180a08b04: add rax, rcx
    rax = t182;

    // 0x180a08b15: mov r15, qword ptr [rbp - 0x10]
    r15 = v6709;

    // 0x180a08b2f: seta dl
    rdx = t183;

    // 0x180a08b32: add rax, r8
    rax = v7871;

    // 0x180a08b3f: mov r8, r14
    r8 = v6707;

    // 0x180a08b42: xor r8, rdi
    r8 = v7942;

    // 0x180a08b49: mov rcx, r8
    rcx = v7953;

    // 0x180a08b50: mov rsi, r8
    rsi = v7953;

    // 0x180a08b64: mov r11, r14
    r11 = v6707;

    // 0x180a08b67: xor r11, r9
    r11 = v7982;

    // 0x180a08b6e: mov rcx, r11
    rcx = v7993;

    // 0x180a08b75: mov rbx, r11
    rbx = v7993;

    // 0x180a08b9d: mov r11, rcx
    r11 = v8053;

    // 0x180a08bb1: mov r8, r14
    r8 = v6707;

    // 0x180a08bb4: xor r8, rdi
    r8 = v8073;

    // 0x180a08bbb: mov rcx, r8
    rcx = v8084;

    // 0x180a08bc2: mov r9, r8
    r9 = v8084;

    // 0x180a08bea: mov ecx, r15d
    rcx = t184;

    // 0x180a08bed: and ecx, edx
    rcx = t185;

    // 0x180a08c00: sub r8, rax
    r8 = t186;

    // 0x180a08c03: imul r8, rcx
    r8 = t187;

    // 0x180a08c07: mov r9, r8
    r9 = v8183;

    // 0x180a08c0a: mov rcx, r11
    rcx = v8060;

    // 0x180a08c1d: mov r8, r14
    r8 = v6707;

    // 0x180a08c27: xor r8, rdi
    r8 = v8200;

    // 0x180a08c2e: mov rcx, r8
    rcx = v8222;

    // 0x180a08c35: mov r11, r8
    r11 = v8222;

    // 0x180a08c64: mov r10, rcx
    r10 = v8303;

    // 0x180a08c71: mov r11, r14
    r11 = v6707;

    // 0x180a08c74: xor r11, r8
    r11 = v8307;

    // 0x180a08c7b: mov rcx, r11
    rcx = v8318;

    // 0x180a08c82: mov rdi, r11
    rdi = v8318;

    // 0x180a08ca0: sub rdi, rax
    rdi = t188;

    // 0x180a08ca3: mov rsi, r9
    rsi = v8187;

    // 0x180a08cad: sub rdi, r9
    rdi = t189;

    // 0x180a08cba: mov r11, r13
    r11 = v7821;

    // 0x180a08cbd: xor r11, r8
    r11 = v8414;

    // 0x180a08cc4: mov rcx, r11
    rcx = v8425;

    // 0x180a08ccb: mov rdx, r11
    rdx = v8425;

    // 0x180a08cd2: shr rdx, cl
    rdx = v8440;

    // 0x180a08cdf: add r9, rdi
    r9 = t190;

    // 0x180a08ce6: lea rcx, [rsi + r9]
    rcx = v8393;

    // 0x180a08cee: add rcx, rax
    rcx = t191;

    // 0x180a08cfb: sub rdi, rcx
    rdi = t192;

    // 0x180a08d0f: mov rbx, r13
    rbx = v7821;

    // 0x180a08d12: mov rsi, r13
    rsi = v7821;

    // 0x180a08d15: xor rbx, r11
    rbx = v8510;

    // 0x180a08d1c: mov rcx, rbx
    rcx = v8523;

    // 0x180a08d23: mov r8, rbx
    r8 = v8523;

    // 0x180a08d41: mov rbx, r13
    rbx = v7821;

    // 0x180a08d44: xor rbx, r11
    rbx = v8570;

    // 0x180a08d4b: mov rcx, rbx
    rcx = v8581;

    // 0x180a08d52: mov r14, rbx
    r14 = v8581;

    // 0x180a08d80: mov r13, qword ptr [rbp - 0x18]
    r13 = v6742;

    // 0x180a08d84: mov ebx, r13d
    rbx = t193;

    // 0x180a08d87: and bl, r15b
    rbx = t194;

    // 0x180a08d8a: movzx r10d, bl
    r10 = t195;

    // 0x180a08d92: imul rdi, r10
    rdi = t196;

    // 0x180a08d99: sete bl
    rbx = t197;

    // 0x180a08da6: mov r11, rsi
    r11 = v8514;

    // 0x180a08da9: xor r11, r8
    r11 = v8686;

    // 0x180a08db0: mov rcx, r11
    rcx = v8697;

    // 0x180a08db7: mov r14, r11
    r14 = v8697;

    // 0x180a08dc8: and bl, r13b
    rbx = t197;

    // 0x180a08dec: mov r11, rsi
    r11 = v8514;

    // 0x180a08def: xor r11, r8
    r11 = v8770;

    // 0x180a08df6: mov rcx, r11
    rcx = v8781;

    // 0x180a08dfd: mov r15, r11
    r15 = v8781;

    // 0x180a08e1e: mov rcx, r15
    rcx = v8830;

    // 0x180a08e21: sub rcx, rax
    rcx = t198;

    // 0x180a08e24: mov r13, qword ptr [rbp - 0xa0]
    r13 = v8187;

    // 0x180a08e2b: sub rcx, r13
    rcx = t199;

    // 0x180a08e2e: sub rcx, r9
    rcx = v8860;

    // 0x180a08e31: sub rcx, rdi
    rcx = t200;

    // 0x180a08e3e: add rdx, rcx
    rdx = t201;

    // 0x180a08e4b: mov r14, rsi
    r14 = v8514;

    // 0x180a08e4e: xor r14, rbx
    r14 = v8894;

    // 0x180a08e55: mov rcx, r14
    rcx = v8905;

    // 0x180a08e5c: mov r11, r14
    r11 = v8905;

    // 0x180a08e77: mov r12, rsi
    r12 = v8514;

    // 0x180a08e7a: xor r12, r15
    r12 = v8934;

    // 0x180a08e81: mov rcx, r12
    rcx = v8956;

    // 0x180a08e88: mov r8, r12
    r8 = v8956;

    // 0x180a08eba: mov r14, rsi
    r14 = v8514;

    // 0x180a08ebd: xor r14, r11
    r14 = v9023;

    // 0x180a08ec4: mov rcx, r14
    rcx = v9034;

    // 0x180a08ecb: mov r15, r14
    r15 = v9034;

    // 0x180a08f07: mov r14, rsi
    r14 = v8514;

    // 0x180a08f0e: xor r14, r11
    r14 = v9121;

    // 0x180a08f15: mov rcx, r14
    rcx = v9143;

    // 0x180a08f1c: mov r15, r14
    r15 = v9143;

    // 0x180a08f44: mov r15, r11
    r15 = v9207;

    // 0x180a08f51: xor rsi, r11
    rsi = v9211;

    // 0x180a08f58: mov rcx, rsi
    rcx = v9220;

    // 0x180a08f5f: mov r12, rsi
    r12 = v9220;

    // 0x180a08f80: mov rcx, r12
    rcx = v9269;

    // 0x180a08f83: sub rcx, rax
    rcx = t202;

    // 0x180a08f86: sub rcx, r13
    rcx = t203;

    // 0x180a08f89: sub rcx, r9
    rcx = v9297;

    // 0x180a08f8c: sub rcx, rdi
    rcx = t204;

    // 0x180a08f8f: sub rcx, rdx
    rcx = v9313;

    // 0x180a08f9c: add rsi, rcx
    rsi = t205;

    // 0x180a08f9f: add rax, qword ptr [rbp - 0x98]
    rax = t206;

    // 0x180a08fa6: add rax, qword ptr [rbp - 0x28]
    rax = t207;

    // 0x180a08faa: add rax, rdi
    rax = t208;

    // 0x180a08fad: add rax, rdx
    rax = v9355;

    // 0x180a08fba: add rcx, rax
    rcx = t209;

    // 0x180a08fc5: add rcx, rsi
    rcx = v9373;

    // 0x180a08fd6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6709;

    // 0x180a08fda: xor rax, rcx
    rax = t210;

    // 0x180a08fdd: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7741;

    // 0x180a08fe1: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7806;

    // 0x180a08fe5: sub rdx, rsi
    rdx = t211;

    // 0x180a08fe8: xor cl, 1
    rcx = t212;

    // 0x180a08fee: or cl, byte ptr [rbp - 1]
    rcx = t213;

    // 0x180a08ff1: movzx r12d, cl
    r12 = t214;

    // 0x180a08ff9: and r12d, 1
    r12 = t215;

    // 0x180a08ffd: mov rcx, r10
    rcx = v8812;

    // 0x180a09000: or rcx, r15
    rcx = v9251;

    // 0x180a09007: mov rdi, r12
    rdi = v9472;

    // 0x180a0900a: mov r15, qword ptr [rbp - 0x40]
    r15 = v8660;

    // 0x180a0900e: or rdi, r15
    rdi = t216;

    // 0x180a09011: mov r10, qword ptr [rbp - 0x68]
    r10 = v8349;

    // 0x180a09015: or rdi, r10
    rdi = v9503;

    // 0x180a09018: or rdi, rcx
    rdi = v9512;

    // 0x180a0901b: imul rdi, rdx
    rdi = t217;

    // 0x180a0901f: add rdi, rsi
    rdi = t218;

    // 0x180a09030: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7510;

    // 0x180a0903c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7550;

    // 0x180a09040: imul rcx, qword ptr [rbp - 0x88]
    rcx = t219;

    // 0x180a0904c: mov r13, qword ptr [rbp - 0xa8]
    r13 = v7527;

    // 0x180a09053: sub r13, rcx
    r13 = t220;

    // 0x180a0905a: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7482;

    // 0x180a0905e: imul rdx, rcx
    rdx = t221;

    // 0x180a09062: add rdx, r13
    rdx = t222;

    // 0x180a09065: mov r8, r13
    r8 = v9587;

    // 0x180a0906c: sub r8, rcx
    r8 = t223;

    // 0x180a0906f: add rax, r8
    rax = t224;

    // 0x180a09072: sub rax, r13
    rax = v9625;

    // 0x180a0907f: mov r11, qword ptr [rbp - 0x60]
    r11 = v8514;

    // 0x180a09083: mov rbx, r11
    rbx = v9643;

    // 0x180a09086: xor rbx, r9
    rbx = v9641;

    // 0x180a0908d: mov rcx, rbx
    rcx = v9654;

    // 0x180a09094: mov r14, rbx
    r14 = v9654;

    // 0x180a090a8: add rdi, rax
    rdi = t225;

    // 0x180a090bc: mov r9, r11
    r9 = v9643;

    // 0x180a090bf: xor r9, rax
    r9 = v9704;

    // 0x180a090c6: mov rcx, r9
    rcx = v9715;

    // 0x180a090cd: mov rbx, r9
    rbx = v9715;

    // 0x180a090f2: add rsi, r8
    rsi = t226;

    // 0x180a090f5: imul rdi, r15
    rdi = t227;

    // 0x180a090f9: sub rsi, r13
    rsi = v9775;

    // 0x180a090fc: sub rsi, rdi
    rsi = t228;

    // 0x180a09109: add rax, rsi
    rax = t229;

    // 0x180a0910c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9553;

    // 0x180a09110: add rcx, qword ptr [rbp - 0x80]
    rcx = v7482;

    // 0x180a09114: add rcx, qword ptr [rbp - 0x48]
    rcx = t230;

    // 0x180a09118: sub rdx, r13
    rdx = v9603;

    // 0x180a0911b: add rcx, r13
    rcx = v9823;

    // 0x180a0911e: sub rdx, rdi
    rdx = t231;

    // 0x180a09121: add rcx, rdi
    rcx = t232;

    // 0x180a09129: sub rdx, rax
    rdx = v9847;

    // 0x180a0912c: add rcx, rax
    rcx = v9855;

    // 0x180a09134: add rcx, rdx
    rcx = v9875;

    // 0x180a0913b: mov rax, qword ptr [rbp - 0x50]
    rax = v7767;

    // 0x180a0913f: sub rax, qword ptr [rbp - 0x90]
    rax = t233;

    // 0x180a0914a: or r12, r10
    r12 = v9472;

    // 0x180a0914d: imul r12, rax
    r12 = t234;

    // 0x180a09181: mov r10, r11
    r10 = v9643;

    // 0x180a09193: mov r8, r11
    r8 = v9643;

    // 0x180a09196: mov r15, r11
    r15 = v9643;

    // 0x180a091e9: mov rcx, rax
    rcx = v10150;

    // 0x180a091f9: mov rdx, r9
    rdx = v10171;

    // 0x180a09241: mov rax, r15
    rax = v10024;

    // 0x180a09244: mov rdx, r15
    rdx = v10024;

    // 0x180a09294: mov r9, qword ptr [rbp - 0x90]
    r9 = v7780;

    // 0x180a0929b: lea rax, [r12 + r9]
    rax = t235;

    // 0x180a0929f: sub rcx, rax
    rcx = t236;

    // 0x180a092a2: add rcx, rsi
    rcx = t237;

    // 0x180a092a5: mov rbx, qword ptr [rbp - 0x50]
    rbx = v9908;

    // 0x180a092a9: sub rbx, r12
    rbx = t238;

    // 0x180a092ac: mov r14, qword ptr [rbp - 0x40]
    r14 = v8660;

    // 0x180a092b0: imul rcx, r14
    rcx = t239;

    // 0x180a092b4: add rax, rcx
    rax = t240;

    // 0x180a092b7: sub rbx, rcx
    rbx = t241;

    // 0x180a092ba: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9481;

    // 0x180a092c2: add rbx, rax
    rbx = v10471;

    // 0x180a092c5: mov r12, rbx
    r12 = v10493;

    // 0x180a092d2: mov r8, qword ptr [rbp - 0xe8]
    r8 = v7200;

    // 0x180a092d9: mov rsi, r8
    rsi = v10505;

    // 0x180a092dc: xor rsi, rax
    rsi = t242;

    // 0x180a092df: imul rsi, rax
    rsi = t243;

    // 0x180a092e3: mov rcx, rsi
    rcx = v10516;

    // 0x180a092e6: shr rcx, 0x3c
    rcx = t244;

    // 0x180a092ea: mov rdi, rsi
    rdi = v10516;

    // 0x180a092ed: shr rdi, 0x20
    rdi = t245;

    // 0x180a092f1: shr rdi, cl
    rdi = t246;

    // 0x180a092f4: xor rdi, rsi
    rdi = t247;

    // 0x180a092f7: imul rdi, rax
    rdi = t248;

    // 0x180a09305: mov rsi, r8
    rsi = v10505;

    // 0x180a09308: xor rsi, rax
    rsi = t249;

    // 0x180a0930b: imul rsi, rax
    rsi = t250;

    // 0x180a0930f: mov rcx, rsi
    rcx = v10567;

    // 0x180a09312: mov r8, rsi
    r8 = v10567;

    // 0x180a09315: shr rcx, 0x3c
    rcx = t251;

    // 0x180a09319: shr rsi, 0x20
    rsi = t252;

    // 0x180a0931d: shr rsi, cl
    rsi = t253;

    // 0x180a09320: xor rsi, r8
    rsi = t254;

    // 0x180a09323: imul rsi, rax
    rsi = t255;

    // 0x180a09327: xor rsi, rdi
    rsi = t256;

    // 0x180a09334: xor rax, rsi
    rax = t257;

    // 0x180a09341: imul rcx, rax
    rcx = t258;

    // 0x180a0934f: mov rdi, qword ptr [rbp - 0x108]
    rdi = v7185;

    // 0x180a09356: imul rsi, rdi
    rsi = t259;

    // 0x180a09364: add rax, rsi
    rax = t260;

    // 0x180a09367: add rax, rcx
    rax = t261;

    // 0x180a09374: imul rcx, rdi
    rcx = t262;

    // 0x180a09382: imul rsi, rdi
    rsi = t263;

    // 0x180a09386: mov r10, qword ptr [rbp - 0xf0]
    r10 = v7824;

    // 0x180a0938d: imul rax, r10
    rax = t264;

    // 0x180a09391: sub rsi, rax
    rsi = t265;

    // 0x180a0939e: add rdi, rsi
    rdi = t266;

    // 0x180a093a1: add rax, rcx
    rax = t267;

    // 0x180a093ae: add rcx, rax
    rcx = t268;

    // 0x180a093b1: mov r8, qword ptr [rbp - 0x88]
    r8 = v8155;

    // 0x180a093b8: mov rax, r8
    rax = v10709;

    // 0x180a093bb: or rax, r14
    rax = t269;

    // 0x180a093be: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v7475;

    // 0x180a093c5: or rax, rbx
    rax = v10713;

    // 0x180a093c8: mov r14, qword ptr [rbp - 0x68]
    r14 = v8349;

    // 0x180a093cc: or rax, r14
    rax = v10722;

    // 0x180a093cf: or rax, rdx
    rax = v10731;

    // 0x180a093d2: imul rdi, rax
    rdi = t270;

    // 0x180a093d6: add rcx, rdi
    rcx = t271;

    // 0x180a093d9: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v8285;

    // 0x180a093e7: mov r15b, byte ptr [rbp - 0x28]
    r15 = t272;

    // 0x180a093eb: or r15b, byte ptr [rbp - 2]
    r15 = t273;

    // 0x180a093f6: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v6657;

    // 0x180a093fd: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9396;

    // 0x180a09404: mov rdi, qword ptr [rbp - 0x30]
    rdi = v9530;

    // 0x180a0940c: mov rdi, qword ptr [rbp - 0x20]
    rdi = v9887;

    // 0x180a09422: mov r12, rsi
    r12 = v10782;

    // 0x180a09425: setne cl
    rcx = t274;

    // 0x180a09428: movzx esi, r15b
    rsi = t275;

    // 0x180a0942c: and esi, dword ptr [rbp - 0x38]
    rsi = t276;

    // 0x180a09435: or cl, byte ptr [rbp - 1]
    rcx = t277;

    // 0x180a09438: movzx ecx, cl
    rcx = t278;

    // 0x180a0943d: or rcx, rdx
    rcx = v10487;

    // 0x180a0944a: mov rdi, qword ptr [rbp - 0x140]
    rdi = v6694;

    // 0x180a09459: add rsi, rdi
    rsi = v10902;

    // 0x180a09464: or rax, r10
    rax = t279;

    // 0x180a09471: imul rcx, rax
    rcx = t280;

    // 0x180a0947f: add rsi, rcx
    rsi = t281;

    // 0x180a09482: imul rsi, r9
    rsi = t282;

    // 0x180a09498: imul rcx, rax
    rcx = t283;

    // 0x180a094a6: add rax, rcx
    rax = t284;

    // 0x180a094a9: imul rax, qword ptr [rbp - 0x100]
    rax = t285;

    // 0x180a094b9: mov r9, qword ptr [rbp - 0x128]
    r9 = v7168;

    // 0x180a094c0: or r9, r8
    r9 = t286;

    // 0x180a094c3: mov r15, r8
    r15 = v10709;

    // 0x180a094c6: or r9, qword ptr [rbp - 0x138]
    r9 = t287;

    // 0x180a094cd: or r9, qword ptr [rbp - 0x130]
    r9 = t288;

    // 0x180a094de: mov r8, qword ptr [rbp - 0xe0]
    r8 = v6707;

    // 0x180a094e5: mov rcx, r8
    rcx = v11027;

    // 0x180a094ec: or r9, r14
    r9 = v11018;

    // 0x180a09505: add rax, rcx
    rax = v11031;

    // 0x180a09525: add r8, rcx
    r8 = v11068;

    // 0x180a09528: add r13, r8
    r13 = v11074;

    // 0x180a0952e: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8514;

    // 0x180a09536: add rdx, r8
    rdx = v11088;

    // 0x180a09539: mov r11, qword ptr [rbp - 0x40]
    r11 = v8660;

    // 0x180a0953d: imul r13, r11
    r13 = t289;

    // 0x180a09541: add rax, r13
    rax = v11128;

    // 0x180a09544: sub rdx, r13
    rdx = t290;

    // 0x180a09547: sub rcx, r13
    rcx = t290;

    // 0x180a0954a: mov r8, qword ptr [rbp - 0x70]
    r8 = v8812;

    // 0x180a09552: add rax, rdx
    rax = v11132;

    // 0x180a09555: sub rcx, rdx
    rcx = v11148;

    // 0x180a09558: mov r9, qword ptr [rbp - 0x78]
    r9 = v9251;

    // 0x180a09560: add rcx, rax
    rcx = v11162;

    // 0x180a09575: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7728;

    // 0x180a0957c: sub rcx, rsi
    rcx = t291;

    // 0x180a0957f: imul rcx, r10
    rcx = t292;

    // 0x180a09583: mov rdx, qword ptr [rbp - 0x110]
    rdx = v7853;

    // 0x180a0958a: sub rdx, rcx
    rdx = t293;

    // 0x180a09597: add rax, rdx
    rax = t294;

    // 0x180a0959e: add rax, rcx
    rax = v11215;

    // 0x180a095a1: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8830;

    // 0x180a095a8: sub rdx, rax
    rdx = t295;

    // 0x180a095b5: add rcx, rdx
    rcx = t296;

    // 0x180a095bc: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v9269;

    // 0x180a095c3: sub rdx, rax
    rdx = t297;

    // 0x180a095c6: sub rdx, rcx
    rdx = v11277;

    // 0x180a095c9: mov r8, rdx
    r8 = v11285;

    // 0x180a095d6: add rdx, r8
    rdx = t298;

    // 0x180a095dd: add rax, rsi
    rax = t299;

    // 0x180a095e0: add rax, rcx
    rax = v11309;

    // 0x180a095ed: add rcx, rax
    rcx = t300;

    // 0x180a095f0: add rcx, rdx
    rcx = v11327;

    // 0x180a09605: add rax, rsi
    rax = t301;

    // 0x180a09608: add rax, qword ptr [rbp - 0x120]
    rax = t302;

    // 0x180a09621: imul rdx, r10
    rdx = t303;

    // 0x180a09625: add rdx, qword ptr [rbp - 0x118]
    rdx = t304;

    // 0x180a09636: imul rax, r10
    rax = t305;

    // 0x180a09644: lea rcx, [rax + rsi]
    rcx = t306;

    // 0x180a0964c: sub rax, rcx
    rax = v11399;

    // 0x180a09659: add rdi, rax
    rdi = t307;

    // 0x180a0965c: imul rdi, r15
    rdi = t308;

    // 0x180a09660: sub rax, rdi
    rax = t309;

    // 0x180a0966d: add r8, rax
    r8 = t310;

    // 0x180a09674: sub rax, r8
    rax = v11433;

    // 0x180a09681: add r9, rax
    r9 = t311;

    // 0x180a09684: imul r9, r11
    r9 = t312;

    // 0x180a09688: sub rax, r9
    rax = t313;

    // 0x180a0968b: add rax, rsi
    rax = t314;

    // 0x180a09693: add rcx, rdx
    rcx = v11389;

    // 0x180a09696: add rcx, rdi
    rcx = t315;

    // 0x180a09699: add rcx, r8
    rcx = v11505;

    // 0x180a0969c: add rcx, r9
    rcx = t316;

    // 0x180a0969f: add rcx, rax
    rcx = v11521;

    // 0x180a096ac: add rax, rcx
    rax = t317;

    // 0x180a096af: add rax, qword ptr [rbp - 0x18]
    rax = t318;

    // 0x180a096ba: pop rbp
    rbp = v6667;

    // 0x180391a2d: mov rsp, r12
    rsp = v10845;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10797;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10810;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10501;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10749;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10954;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v10985;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11184;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18019956d: mov r14, rcx
    r14 = v11595;

    // 0x180199570: movabs rbp, 0xf57e61d515101e84
    rbp = 0xf57e61d515101e84;

    // 0x180199598: mov rdx, rcx
    rdx = v11595;

    // 0x18019959b: imul rdx, rax
    rdx = t319;

    // 0x18019959f: mov r12, rdx
    r12 = v11786;

    // 0x1801995a2: shr r12, 0x20
    r12 = t320;

    // 0x1801995a6: mov rcx, rdx
    rcx = v11786;

    // 0x1801995a9: shr rcx, 0x3c
    rcx = t321;

    // 0x1801995ad: shr r12, cl
    r12 = t322;

    // 0x1801995b0: xor r12, rdx
    r12 = t323;

    // 0x1801995b3: imul r12, rax
    r12 = t324;

    // 0x1801995b7: xor r12, r14
    r12 = t325;

    // 0x1801995c4: imul rax, r12
    rax = t326;

    // 0x1801995cf: neg rax
    rax = t327;

    // 0x1801995e0: imul rax, r12
    rax = t328;

    // 0x1801995eb: neg rax
    rax = t329;

    // 0x1801995ee: mov r15, qword ptr [rdx + rax]
    r15 = 0x0;

    // 0x1801995f2: imul r13, r12
    r13 = t330;

    // 0x1801995fd: neg r13
    r13 = t331;

    // 0x18019960e: imul rax, r12
    rax = t332;

    // 0x18019961c: xor rdi, r14
    rdi = t333;

    // 0x18019961f: xor rdi, rax
    rdi = t334;

    // 0x180199622: imul r8, r12
    r8 = t335;

    // 0x180199632: sub rax, r8
    rax = t336;

    // 0x180199635: mov r8, rdi
    r8 = v11900;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fef60;

    // 0x18000fb79: mov r11, rdx
    r11 = v11883;

    // 0x18000fb7c: mov r9, rcx
    r9 = v11849;

    // 0x18000fb89: mov rdx, r8
    rdx = v11932;

    // 0x18000fb8c: imul rdx, rax
    rdx = t337;

    // 0x18000fb90: mov r10, rdx
    r10 = v11990;

    // 0x18000fb93: shr r10, 0x20
    r10 = t338;

    // 0x18000fb97: mov rcx, rdx
    rcx = v11990;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t339;

    // 0x18000fb9e: shr r10, cl
    r10 = t340;

    // 0x18000fba1: xor r10, rdx
    r10 = t341;

    // 0x18000fba4: imul r10, rax
    r10 = t342;

    // 0x18000fba8: xor r10, r8
    r10 = t343;

    // 0x18000fbb5: imul rax, r10
    rax = t344;

    // 0x18000fbc3: xor rcx, rax
    rcx = t345;

    // 0x18000fbd0: imul rax, r10
    rax = t346;

    // 0x18000fbde: xor r8, rax
    r8 = t347;

    // 0x18000fbeb: imul rax, r10
    rax = t348;

    // 0x18000fbf9: xor rsi, rax
    rsi = t349;

    // 0x18000fbfc: mov r10, rcx
    r10 = v12045;

    // 0x18000fc04: mov rax, r10
    rax = v12082;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t350;
    *(uint8_t*)0x7fff001fee4e = t351;
    *(uint8_t*)0x7fff001fee4d = t352;
    *(uint8_t*)0x7fff001fee4c = t353;
    *(uint8_t*)0x7fff001fee4b = t354;
    *(uint8_t*)0x7fff001fee4a = t355;
    *(uint8_t*)0x7fff001fee49 = t356;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t357;
    *(uint8_t*)0x7fff001fee7e = t358;
    *(uint8_t*)0x7fff001fee7d = t359;
    *(uint8_t*)0x7fff001fee7c = t360;
    *(uint8_t*)0x7fff001fee7b = t361;
    *(uint8_t*)0x7fff001fee7a = t362;
    *(uint8_t*)0x7fff001fee79 = t363;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t364;
    *(uint8_t*)0x7fff001fee26 = t365;
    *(uint8_t*)0x7fff001fee25 = t366;
    *(uint8_t*)0x7fff001fee24 = t367;
    *(uint8_t*)0x7fff001fee23 = t368;
    *(uint8_t*)0x7fff001fee22 = t369;
    *(uint8_t*)0x7fff001fee21 = t370;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t371;
    *(uint8_t*)0x7fff001feebe = t372;
    *(uint8_t*)0x7fff001feebd = t373;
    *(uint8_t*)0x7fff001feebc = t374;
    *(uint8_t*)0x7fff001feebb = t375;
    *(uint8_t*)0x7fff001feeba = t376;
    *(uint8_t*)0x7fff001feeb9 = t377;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t378;
    *(uint8_t*)0x7fff001feec6 = t379;
    *(uint8_t*)0x7fff001feec5 = t380;
    *(uint8_t*)0x7fff001feec4 = t381;
    *(uint8_t*)0x7fff001feec3 = t382;
    *(uint8_t*)0x7fff001feec2 = t383;
    *(uint8_t*)0x7fff001feec1 = t384;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t385;
    *(uint8_t*)0x7fff001feee6 = t386;
    *(uint8_t*)0x7fff001feee5 = t387;
    *(uint8_t*)0x7fff001feee4 = t388;
    *(uint8_t*)0x7fff001feee3 = t389;
    *(uint8_t*)0x7fff001feee2 = t390;
    *(uint8_t*)0x7fff001feee1 = t391;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t392;
    *(uint8_t*)0x7fff001feefe = t393;
    *(uint8_t*)0x7fff001feefd = t394;
    *(uint8_t*)0x7fff001feefc = t395;
    *(uint8_t*)0x7fff001feefb = t396;
    *(uint8_t*)0x7fff001feefa = t397;
    *(uint8_t*)0x7fff001feef9 = t398;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t399;
    *(uint8_t*)0x7fff001fef0e = t400;
    *(uint8_t*)0x7fff001fef0d = t401;
    *(uint8_t*)0x7fff001fef0c = t402;
    *(uint8_t*)0x7fff001fef0b = t403;
    *(uint8_t*)0x7fff001fef0a = t404;
    *(uint8_t*)0x7fff001fef09 = t405;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t406;
    *(uint8_t*)0x7fff001fef36 = t407;
    *(uint8_t*)0x7fff001fef35 = t408;
    *(uint8_t*)0x7fff001fef34 = t409;
    *(uint8_t*)0x7fff001fef33 = t410;
    *(uint8_t*)0x7fff001fef32 = t411;
    *(uint8_t*)0x7fff001fef31 = t412;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t413;
    *(uint8_t*)0x7fff001fef66 = t414;
    *(uint8_t*)0x7fff001fef65 = t415;
    *(uint8_t*)0x7fff001fef64 = t416;
    *(uint8_t*)0x7fff001fef63 = t417;
    *(uint8_t*)0x7fff001fef62 = t418;
    *(uint8_t*)0x7fff001fef61 = t419;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t420;
    *(uint8_t*)0x7fff001fef7e = t421;
    *(uint8_t*)0x7fff001fef7d = t422;
    *(uint8_t*)0x7fff001fef7c = t423;
    *(uint8_t*)0x7fff001fef7b = t424;
    *(uint8_t*)0x7fff001fef7a = t425;
    *(uint8_t*)0x7fff001fef79 = t426;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t427;
    *(uint8_t*)0x7fff001fefbe = t428;
    *(uint8_t*)0x7fff001fefbd = t429;
    *(uint8_t*)0x7fff001fefbc = t430;
    *(uint8_t*)0x7fff001fefbb = t431;
    *(uint8_t*)0x7fff001fefba = t432;
    *(uint8_t*)0x7fff001fefb9 = t433;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b30fd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f24ce2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f24cf3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18157999d: push rbp
    *(uint8_t*)0x7fff001fee37 = t427;
    *(uint8_t*)0x7fff001fee36 = t428;
    *(uint8_t*)0x7fff001fee35 = t429;
    *(uint8_t*)0x7fff001fee34 = t430;
    *(uint8_t*)0x7fff001fee33 = t431;
    *(uint8_t*)0x7fff001fee32 = t432;
    *(uint8_t*)0x7fff001fee31 = t433;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1815799c9: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x1815799e9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6ab9b9e97e3a1bca;

    // 0x181579a39: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2845;

    // 0x181579aca: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2961;

    // 0x181579b1d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xde1285912487e2;

    // 0x181579b2d: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3198;

    // 0x181579b91: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3269;

    // 0x181579bae: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v3343;

    // 0x181579bb8: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3362;

    // 0x181579bc0: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t434;
    *(uint8_t*)0x7fff001fee2e = t435;
    *(uint8_t*)0x7fff001fee2d = t436;
    *(uint8_t*)0x7fff001fee2c = t437;
    *(uint8_t*)0x7fff001fee2b = t438;
    *(uint8_t*)0x7fff001fee2a = t439;
    *(uint8_t*)0x7fff001fee29 = t440;
    *(uint64_t*)0x7fff001fee28 = v3375;

    // 0x181579bc8: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t441;
    *(uint8_t*)0x7fff001fee06 = t442;
    *(uint8_t*)0x7fff001fee05 = t443;
    *(uint8_t*)0x7fff001fee04 = t444;
    *(uint8_t*)0x7fff001fee03 = t445;
    *(uint8_t*)0x7fff001fee02 = t446;
    *(uint8_t*)0x7fff001fee01 = t447;
    *(uint64_t*)0x7fff001fee00 = v3388;

    // 0x181579bd3: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t448;
    *(uint8_t*)0x7fff001fed7e = t449;
    *(uint8_t*)0x7fff001fed7d = t450;
    *(uint8_t*)0x7fff001fed7c = t451;
    *(uint8_t*)0x7fff001fed7b = t452;
    *(uint8_t*)0x7fff001fed7a = t453;
    *(uint8_t*)0x7fff001fed79 = t454;
    *(uint64_t*)0x7fff001fed78 = v3401;

    // 0x181579be1: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t455;
    *(uint8_t*)0x7fff001fede6 = t456;
    *(uint8_t*)0x7fff001fede5 = t457;
    *(uint8_t*)0x7fff001fede4 = t458;
    *(uint8_t*)0x7fff001fede3 = t459;
    *(uint8_t*)0x7fff001fede2 = t460;
    *(uint8_t*)0x7fff001fede1 = t461;
    *(uint64_t*)0x7fff001fede0 = v3414;

    // 0x181579bf3: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t462;
    *(uint8_t*)0x7fff001fedee = t463;
    *(uint8_t*)0x7fff001feded = t464;
    *(uint8_t*)0x7fff001fedec = t465;
    *(uint8_t*)0x7fff001fedeb = t466;
    *(uint8_t*)0x7fff001fedea = t467;
    *(uint8_t*)0x7fff001fede9 = t468;
    *(uint64_t*)0x7fff001fede8 = v3429;

    // 0x181579c3d: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v3314;

    // 0x181579c7a: mov qword ptr [rdx + r12], r10
    *(uint8_t*)0x7fff001fed57 = t469;
    *(uint8_t*)0x7fff001fed56 = t470;
    *(uint8_t*)0x7fff001fed55 = t471;
    *(uint8_t*)0x7fff001fed54 = t472;
    *(uint8_t*)0x7fff001fed53 = t473;
    *(uint8_t*)0x7fff001fed52 = t474;
    *(uint8_t*)0x7fff001fed51 = t475;
    *(uint64_t*)0x7fff001fed50 = v3442;

    // 0x181579cab: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3304;

    // 0x181579cc3: mov qword ptr [rax + rdx], rbx
    *(uint8_t*)0x7fff001fed57 = t476;
    *(uint8_t*)0x7fff001fed56 = t477;
    *(uint8_t*)0x7fff001fed55 = t478;
    *(uint8_t*)0x7fff001fed54 = t479;
    *(uint8_t*)0x7fff001fed53 = t480;
    *(uint8_t*)0x7fff001fed52 = t481;
    *(uint8_t*)0x7fff001fed51 = t482;
    *(uint64_t*)0x7fff001fed50 = v3444;

    // 0x181579cd1: mov qword ptr [rax + r15], r10
    *(uint8_t*)0x7fff001fed57 = t469;
    *(uint8_t*)0x7fff001fed56 = t470;
    *(uint8_t*)0x7fff001fed55 = t471;
    *(uint8_t*)0x7fff001fed54 = t472;
    *(uint8_t*)0x7fff001fed53 = t473;
    *(uint8_t*)0x7fff001fed52 = t474;
    *(uint8_t*)0x7fff001fed51 = t475;
    *(uint64_t*)0x7fff001fed50 = v3442;

    // 0x181579cdf: movups xmmword ptr [rax + rcx], xmm0
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x181579d14: mov qword ptr [rcx + rax], rbx
    *(uint8_t*)0x7fff001fed57 = t476;
    *(uint8_t*)0x7fff001fed56 = t477;
    *(uint8_t*)0x7fff001fed55 = t478;
    *(uint8_t*)0x7fff001fed54 = t479;
    *(uint8_t*)0x7fff001fed53 = t480;
    *(uint8_t*)0x7fff001fed52 = t481;
    *(uint8_t*)0x7fff001fed51 = t482;
    *(uint64_t*)0x7fff001fed50 = v3444;

    // 0x181579d2a: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t483;
    *(uint8_t*)0x7fff001fedae = t484;
    *(uint8_t*)0x7fff001fedad = t485;
    *(uint8_t*)0x7fff001fedac = t486;
    *(uint8_t*)0x7fff001fedab = t487;
    *(uint8_t*)0x7fff001fedaa = t488;
    *(uint8_t*)0x7fff001feda9 = t489;
    *(uint64_t*)0x7fff001feda8 = v3790;

    // 0x181579d34: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t490;
    *(uint8_t*)0x7fff001fedf6 = t491;
    *(uint8_t*)0x7fff001fedf5 = t492;
    *(uint8_t*)0x7fff001fedf4 = t493;
    *(uint8_t*)0x7fff001fedf3 = t494;
    *(uint8_t*)0x7fff001fedf2 = t495;
    *(uint8_t*)0x7fff001fedf1 = t496;
    *(uint64_t*)0x7fff001fedf0 = v3805;

    // 0x181579d44: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb3aabfbcd6930e1;

    // 0x181579d4a: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3841;

    // 0x181579d5d: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb3aabfbcd6930e2;

    // 0x181579d73: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3220;

    // 0x181579dae: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3873;

    // 0x181579e34: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4112;

    // 0x181579e7c: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v4199;

    // 0x181579ec9: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc8cc97079e17d736;

    // 0x181579ed0: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4310;

    // 0x181579f42: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v4437;

    // 0x18157a027: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v4700;

    // 0x18157a04a: and ecx, r15d
    *(bytes<0>*)<sym> = t497;

    // 0x18157a050: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t498;
    *(uint8_t*)0x7fff001fee1e = t499;
    *(uint8_t*)0x7fff001fee1d = t500;
    *(uint8_t*)0x7fff001fee1c = t501;
    *(uint8_t*)0x7fff001fee1b = t502;
    *(uint8_t*)0x7fff001fee1a = t503;
    *(uint8_t*)0x7fff001fee19 = t504;
    *(uint64_t*)0x7fff001fee18 = v4746;

    // 0x18157a080: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t505;
    *(uint8_t*)0x7fff001fedbe = t506;
    *(uint8_t*)0x7fff001fedbd = t507;
    *(uint8_t*)0x7fff001fedbc = t508;
    *(uint8_t*)0x7fff001fedbb = t509;
    *(uint8_t*)0x7fff001fedba = t510;
    *(uint8_t*)0x7fff001fedb9 = t511;
    *(uint64_t*)0x7fff001fedb8 = v4815;

    // 0x18157a0e1: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v4948;

    // 0x18157a15a: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5097;

    // 0x18157a174: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8da8f9a87f5aa085;

    // 0x18157a1b9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9b93e689ca3bbd5e;

    // 0x18157a1fb: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x21a978696034aee1;

    // 0x18157a27a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t512;
    *(uint8_t*)0x7fff001fee0e = t513;
    *(uint8_t*)0x7fff001fee0d = t514;
    *(uint8_t*)0x7fff001fee0c = t515;
    *(uint8_t*)0x7fff001fee0b = t516;
    *(uint8_t*)0x7fff001fee0a = t517;
    *(uint8_t*)0x7fff001fee09 = t518;
    *(uint64_t*)0x7fff001fee08 = v5458;

    // 0x18157a2cc: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t519;
    *(uint8_t*)0x7fff001fee26 = t520;
    *(uint8_t*)0x7fff001fee25 = t521;
    *(uint8_t*)0x7fff001fee24 = t522;
    *(uint8_t*)0x7fff001fee23 = t523;
    *(uint8_t*)0x7fff001fee22 = t524;
    *(uint8_t*)0x7fff001fee21 = t525;
    *(uint64_t*)0x7fff001fee20 = v5554;

    // 0x18157a34a: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v5683;

    // 0x18157a35d: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18157a363: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5720;

    // 0x18157a3a1: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t526;
    *(uint8_t*)0x7fff001fedf6 = t527;
    *(uint8_t*)0x7fff001fedf5 = t528;
    *(uint8_t*)0x7fff001fedf4 = t529;
    *(uint8_t*)0x7fff001fedf3 = t530;
    *(uint8_t*)0x7fff001fedf2 = t531;
    *(uint8_t*)0x7fff001fedf1 = t532;
    *(uint64_t*)0x7fff001fedf0 = v5812;

    // 0x18157a3b9: mov ebx, esi
    *(bytes<0>*)<sym> = t533;

    // 0x18157a3bb: and ebx, eax
    *(bytes<0>*)<sym> = t534;

    // 0x18157a3bd: lea r13d, [rsi + 0x10]
    *(bytes<0>*)<sym> = t535;

    // 0x18157a3c1: and r13d, eax
    *(bytes<0>*)<sym> = t536;

    // 0x18157a3cb: mov ecx, edx
    *(bytes<0>*)<sym> = t537;

    // 0x18157a3cd: and ecx, eax
    *(bytes<0>*)<sym> = t538;

    // 0x18157a3cf: cmp r13d, ebx
    *(bytes<0>*)<sym> = t539;

    // 0x18157a3d2: adc edx, 0
    *(bytes<0>*)<sym> = t540;

    // 0x18157a3d5: and eax, edx
    *(bytes<0>*)<sym> = t541;

    // 0x18157a3e5: cmp eax, ecx
    *(bytes<0>*)<sym> = t542;

    // 0x18157a3e7: adc ebx, 0
    *(bytes<0>*)<sym> = t543;

    // 0x18157a4a1: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x3fdf7ffaf6;

    // 0x18157a4a7: cmp rdx, r15
    *(bytes<0>*)<sym> = 0xffffffb6114293c5;

    // 0x18157a4b5: mov qword ptr [r10], r14
    *(uint8_t*)0x7fff001fee47 = t544;
    *(uint8_t*)0x7fff001fee46 = t545;
    *(uint8_t*)0x7fff001fee45 = t546;
    *(uint8_t*)0x7fff001fee44 = t547;
    *(uint8_t*)0x7fff001fee43 = t548;
    *(uint8_t*)0x7fff001fee42 = t549;
    *(uint8_t*)0x7fff001fee41 = t550;
    *(uint64_t*)0x7fff001fee40 = v6150;

    // 0x18157a4bc: mov qword ptr [r10 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t551;
    *(uint8_t*)0x7fff001fee7e = t552;
    *(uint8_t*)0x7fff001fee7d = t553;
    *(uint8_t*)0x7fff001fee7c = t554;
    *(uint8_t*)0x7fff001fee7b = t555;
    *(uint8_t*)0x7fff001fee7a = t556;
    *(uint8_t*)0x7fff001fee79 = t557;
    *(uint64_t*)0x7fff001fee78 = v6163;

    // 0x18157a4c4: mov qword ptr [r10 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t558;
    *(uint8_t*)0x7fff001feebe = t559;
    *(uint8_t*)0x7fff001feebd = t560;
    *(uint8_t*)0x7fff001feebc = t561;
    *(uint8_t*)0x7fff001feebb = t562;
    *(uint8_t*)0x7fff001feeba = t563;
    *(uint8_t*)0x7fff001feeb9 = t564;
    *(uint64_t*)0x7fff001feeb8 = v6176;

    // 0x18157a4c8: mov qword ptr [r10 + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t565;
    *(uint8_t*)0x7fff001feec6 = t566;
    *(uint8_t*)0x7fff001feec5 = t567;
    *(uint8_t*)0x7fff001feec4 = t568;
    *(uint8_t*)0x7fff001feec3 = t569;
    *(uint8_t*)0x7fff001feec2 = t570;
    *(uint8_t*)0x7fff001feec1 = t571;
    *(uint64_t*)0x7fff001feec0 = v5993;

    // 0x18157a4cf: mov qword ptr [r10 + 0xb8], rbx
    *(uint8_t*)0x7fff001feeff = t572;
    *(uint8_t*)0x7fff001feefe = t573;
    *(uint8_t*)0x7fff001feefd = t574;
    *(uint8_t*)0x7fff001feefc = t575;
    *(uint8_t*)0x7fff001feefb = t576;
    *(uint8_t*)0x7fff001feefa = t577;
    *(uint8_t*)0x7fff001feef9 = t578;
    *(uint64_t*)0x7fff001feef8 = v6011;

    // 0x18157a4d6: mov qword ptr [r10 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t579;
    *(uint8_t*)0x7fff001fef36 = t580;
    *(uint8_t*)0x7fff001fef35 = t581;
    *(uint8_t*)0x7fff001fef34 = t582;
    *(uint8_t*)0x7fff001fef33 = t583;
    *(uint8_t*)0x7fff001fef32 = t584;
    *(uint8_t*)0x7fff001fef31 = t585;
    *(uint64_t*)0x7fff001fef30 = v6044;

    // 0x18157a4dd: mov qword ptr [r10 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t586;
    *(uint8_t*)0x7fff001fef3e = t587;
    *(uint8_t*)0x7fff001fef3d = t588;
    *(uint8_t*)0x7fff001fef3c = t589;
    *(uint8_t*)0x7fff001fef3b = t590;
    *(uint8_t*)0x7fff001fef3a = t591;
    *(uint8_t*)0x7fff001fef39 = t592;
    *(uint64_t*)0x7fff001fef38 = v6071;

    // 0x18157a530: mov qword ptr [r10 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v6321;

    // 0x18157a5b4: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t593;
    *(uint8_t*)0x7fff001fefde = t594;
    *(uint8_t*)0x7fff001fefdd = t595;
    *(uint8_t*)0x7fff001fefdc = t596;
    *(uint8_t*)0x7fff001fefdb = t597;
    *(uint8_t*)0x7fff001fefda = t598;
    *(uint8_t*)0x7fff001fefd9 = t599;
    *(uint64_t*)0x7fff001fefd8 = v6488;

    // 0x180a086e8: push rbp
    *(uint8_t*)0x7fff001fee37 = t600;
    *(uint8_t*)0x7fff001fee36 = t601;
    *(uint8_t*)0x7fff001fee35 = t602;
    *(uint8_t*)0x7fff001fee34 = t603;
    *(uint8_t*)0x7fff001fee33 = t604;
    *(uint8_t*)0x7fff001fee32 = t605;
    *(uint8_t*)0x7fff001fee31 = t606;
    *(uint64_t*)0x7fff001fee30 = v6667;

    // 0x180a086fb: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xf0;
    *(uint64_t*)0x7fff001fecf0 = v6694;

    // 0x180a0871c: cmp r8, rax
    *(bytes<0>*)<sym> = t607;

    // 0x180a0871f: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t608;
    *(uint8_t*)0x7fff001fee2e = t608;

    // 0x180a0872f: cmp r8, rax
    *(bytes<0>*)<sym> = t609;

    // 0x180a08738: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6742;

    // 0x180a08749: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t610;
    *(uint8_t*)0x7fff001fee26 = t611;
    *(uint8_t*)0x7fff001fee25 = t612;
    *(uint8_t*)0x7fff001fee24 = t613;
    *(uint8_t*)0x7fff001fee23 = t614;
    *(uint8_t*)0x7fff001fee22 = t615;
    *(uint8_t*)0x7fff001fee21 = t616;
    *(uint64_t*)0x7fff001fee20 = v6709;

    // 0x180a08856: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd68cb6503d3fbe94;

    // 0x180a0885d: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v7081;

    // 0x180a0886a: mov dword ptr [rbp - 0x54], ebx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x180a0887c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x28fdaeb5fd74a9b5;

    // 0x180a08883: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7129;

    // 0x180a0889d: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x92d6ca3b82eb063;

    // 0x180a088a4: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7168;

    // 0x180a088ba: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t617;
    *(uint8_t*)0x7fff001fed2e = t618;
    *(uint8_t*)0x7fff001fed2d = t619;
    *(uint8_t*)0x7fff001fed2c = t620;
    *(uint8_t*)0x7fff001fed2b = t621;
    *(uint8_t*)0x7fff001fed2a = t622;
    *(uint8_t*)0x7fff001fed29 = t623;
    *(uint64_t*)0x7fff001fed28 = v7185;

    // 0x180a088f2: mov dword ptr [rbp - 0x58], r10d
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x180a08968: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t624;
    *(uint8_t*)0x7fff001fed4e = t625;
    *(uint8_t*)0x7fff001fed4d = t626;
    *(uint8_t*)0x7fff001fed4c = t627;
    *(uint8_t*)0x7fff001fed4b = t628;
    *(uint8_t*)0x7fff001fed4a = t629;
    *(uint8_t*)0x7fff001fed49 = t630;
    *(uint64_t*)0x7fff001fed48 = v7200;

    // 0x180a089bc: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7475;

    // 0x180a089c3: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t631;
    *(uint8_t*)0x7fff001fedb6 = t632;
    *(uint8_t*)0x7fff001fedb5 = t633;
    *(uint8_t*)0x7fff001fedb4 = t634;
    *(uint8_t*)0x7fff001fedb3 = t635;
    *(uint8_t*)0x7fff001fedb2 = t636;
    *(uint8_t*)0x7fff001fedb1 = t637;
    *(uint64_t*)0x7fff001fedb0 = v7482;

    // 0x180a089cb: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v7510;

    // 0x180a089dd: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7527;

    // 0x180a089ec: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t638;
    *(uint8_t*)0x7fff001fedee = t639;
    *(uint8_t*)0x7fff001feded = t640;
    *(uint8_t*)0x7fff001fedec = t641;
    *(uint8_t*)0x7fff001fedeb = t642;
    *(uint8_t*)0x7fff001fedea = t643;
    *(uint8_t*)0x7fff001fede9 = t644;
    *(uint64_t*)0x7fff001fede8 = v7550;

    // 0x180a089f3: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = t645;
    *(uint8_t*)0x7fff001fed16 = t646;
    *(uint8_t*)0x7fff001fed15 = t647;
    *(uint8_t*)0x7fff001fed14 = t648;
    *(uint8_t*)0x7fff001fed13 = t649;
    *(uint8_t*)0x7fff001fed12 = t650;
    *(uint8_t*)0x7fff001fed11 = t651;
    *(uint64_t*)0x7fff001fed10 = v7569;

    // 0x180a08a48: cmp r11, rcx
    *(bytes<0>*)<sym> = t652;

    // 0x180a08a78: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t653;
    *(uint8_t*)0x7fff001fed9e = t654;
    *(uint8_t*)0x7fff001fed9d = t655;
    *(uint8_t*)0x7fff001fed9c = t656;
    *(uint8_t*)0x7fff001fed9b = t657;
    *(uint8_t*)0x7fff001fed9a = t658;
    *(uint8_t*)0x7fff001fed99 = t659;
    *(uint64_t*)0x7fff001fed98 = v7728;

    // 0x180a08a84: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t660;
    *(uint8_t*)0x7fff001fedfe = t661;
    *(uint8_t*)0x7fff001fedfd = t662;
    *(uint8_t*)0x7fff001fedfc = t663;
    *(uint8_t*)0x7fff001fedfb = t664;
    *(uint8_t*)0x7fff001fedfa = t665;
    *(uint8_t*)0x7fff001fedf9 = t666;
    *(uint64_t*)0x7fff001fedf8 = v7741;

    // 0x180a08a8d: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x7f;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xb6;
    *(uint64_t*)0x7fff001fed18 = v7754;

    // 0x180a08a9c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t667;
    *(uint8_t*)0x7fff001fede6 = t668;
    *(uint8_t*)0x7fff001fede5 = t669;
    *(uint8_t*)0x7fff001fede4 = t670;
    *(uint8_t*)0x7fff001fede3 = t671;
    *(uint8_t*)0x7fff001fede2 = t672;
    *(uint8_t*)0x7fff001fede1 = t673;
    *(uint64_t*)0x7fff001fede0 = v7767;

    // 0x180a08aa8: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t674;
    *(uint8_t*)0x7fff001feda6 = t675;
    *(uint8_t*)0x7fff001feda5 = t676;
    *(uint8_t*)0x7fff001feda4 = t677;
    *(uint8_t*)0x7fff001feda3 = t678;
    *(uint8_t*)0x7fff001feda2 = t679;
    *(uint8_t*)0x7fff001feda1 = t680;
    *(uint64_t*)0x7fff001feda0 = v7780;

    // 0x180a08ab7: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t681;
    *(uint8_t*)0x7fff001fed36 = t682;
    *(uint8_t*)0x7fff001fed35 = t683;
    *(uint8_t*)0x7fff001fed34 = t684;
    *(uint8_t*)0x7fff001fed33 = t685;
    *(uint8_t*)0x7fff001fed32 = t686;
    *(uint8_t*)0x7fff001fed31 = t687;
    *(uint64_t*)0x7fff001fed30 = v7793;

    // 0x180a08ac6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t688;
    *(uint8_t*)0x7fff001fee06 = t689;
    *(uint8_t*)0x7fff001fee05 = t690;
    *(uint8_t*)0x7fff001fee04 = t691;
    *(uint8_t*)0x7fff001fee03 = t692;
    *(uint8_t*)0x7fff001fee02 = t693;
    *(uint8_t*)0x7fff001fee01 = t694;
    *(uint64_t*)0x7fff001fee00 = v7806;

    // 0x180a08ad5: and r10d, ebx
    *(bytes<0>*)<sym> = t695;

    // 0x180a08ad8: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t696;
    *(uint8_t*)0x7fff001fed46 = t697;
    *(uint8_t*)0x7fff001fed45 = t698;
    *(uint8_t*)0x7fff001fed44 = t699;
    *(uint8_t*)0x7fff001fed43 = t700;
    *(uint8_t*)0x7fff001fed42 = t701;
    *(uint8_t*)0x7fff001fed41 = t702;
    *(uint64_t*)0x7fff001fed40 = v7824;

    // 0x180a08ae9: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x44;
    *(uint8_t*)0x7fff001fed26 = 0xf0;
    *(uint8_t*)0x7fff001fed25 = 0xb9;
    *(uint8_t*)0x7fff001fed24 = 0xa0;
    *(uint8_t*)0x7fff001fed23 = 0xc3;
    *(uint8_t*)0x7fff001fed22 = 0xe;
    *(uint8_t*)0x7fff001fed21 = 0x10;
    *(uint64_t*)0x7fff001fed20 = v7853;

    // 0x180a08b19: cmp r15, rcx
    *(bytes<0>*)<sym> = t703;

    // 0x180a08b1c: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t704;
    *(uint8_t*)0x7fff001fee2f = t704;

    // 0x180a08b2c: cmp r15, rcx
    *(bytes<0>*)<sym> = t705;

    // 0x180a08ba0: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x7e;
    *(uint8_t*)0x7fff001fed66 = 0x5c;
    *(uint8_t*)0x7fff001fed65 = 0x17;
    *(uint8_t*)0x7fff001fed64 = 0x6f;
    *(uint8_t*)0x7fff001fed63 = 0x79;
    *(uint8_t*)0x7fff001fed62 = 0xb7;
    *(uint8_t*)0x7fff001fed61 = 0x6e;
    *(uint64_t*)0x7fff001fed60 = v8053;

    // 0x180a08be3: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x4e;
    *(uint8_t*)0x7fff001fed5e = 0xe7;
    *(uint8_t*)0x7fff001fed5d = 0x9b;
    *(uint8_t*)0x7fff001fed5c = 0x2e;
    *(uint8_t*)0x7fff001fed5b = 0x13;
    *(uint8_t*)0x7fff001fed5a = 0xb1;
    *(uint8_t*)0x7fff001fed59 = 0x37;
    *(uint64_t*)0x7fff001fed58 = v8133;

    // 0x180a08bea: mov ecx, r15d
    *(bytes<0>*)<sym> = t706;

    // 0x180a08bed: and ecx, edx
    *(bytes<0>*)<sym> = t707;

    // 0x180a08bef: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t708;
    *(uint8_t*)0x7fff001fedae = t709;
    *(uint8_t*)0x7fff001fedad = t710;
    *(uint8_t*)0x7fff001fedac = t711;
    *(uint8_t*)0x7fff001fedab = t712;
    *(uint8_t*)0x7fff001fedaa = t713;
    *(uint8_t*)0x7fff001feda9 = t714;
    *(uint64_t*)0x7fff001feda8 = v8155;

    // 0x180a08c20: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6707;

    // 0x180a08c5a: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x8e;
    *(uint8_t*)0x7fff001fed6e = 0xc8;
    *(uint8_t*)0x7fff001fed6d = 0x95;
    *(uint8_t*)0x7fff001fed6c = 0x26;
    *(uint8_t*)0x7fff001fed6b = 0x98;
    *(uint8_t*)0x7fff001fed6a = 0x62;
    *(uint8_t*)0x7fff001fed69 = 0x85;
    *(uint64_t*)0x7fff001fed68 = v8285;

    // 0x180a08c92: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8349;

    // 0x180a08ca6: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t715;
    *(uint8_t*)0x7fff001fed96 = t716;
    *(uint8_t*)0x7fff001fed95 = t717;
    *(uint8_t*)0x7fff001fed94 = t718;
    *(uint8_t*)0x7fff001fed93 = t719;
    *(uint8_t*)0x7fff001fed92 = t720;
    *(uint8_t*)0x7fff001fed91 = t721;
    *(uint64_t*)0x7fff001fed90 = v8187;

    // 0x180a08cea: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t722;
    *(uint8_t*)0x7fff001fee0e = t723;
    *(uint8_t*)0x7fff001fee0d = t724;
    *(uint8_t*)0x7fff001fee0c = t725;
    *(uint8_t*)0x7fff001fee0b = t726;
    *(uint8_t*)0x7fff001fee0a = t727;
    *(uint8_t*)0x7fff001fee09 = t728;
    *(uint64_t*)0x7fff001fee08 = v8468;

    // 0x180a08d84: mov ebx, r13d
    *(bytes<0>*)<sym> = t729;

    // 0x180a08d8a: movzx r10d, bl
    *(bytes<0>*)<sym> = t730;
    *(bytes<0>*)<sym> = t731;

    // 0x180a08d8e: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t732;
    *(uint8_t*)0x7fff001fedf6 = t733;
    *(uint8_t*)0x7fff001fedf5 = t734;
    *(uint8_t*)0x7fff001fedf4 = t735;
    *(uint8_t*)0x7fff001fedf3 = t736;
    *(uint8_t*)0x7fff001fedf2 = t737;
    *(uint8_t*)0x7fff001fedf1 = t738;
    *(uint64_t*)0x7fff001fedf0 = v8660;

    // 0x180a08ddb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6b09e5b946d57631;

    // 0x180a08e17: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0xbc;
    *(uint8_t*)0x7fff001fed76 = 0x24;
    *(uint8_t*)0x7fff001fed75 = 0x99;
    *(uint8_t*)0x7fff001fed74 = 0x12;
    *(uint8_t*)0x7fff001fed73 = 0x85;
    *(uint8_t*)0x7fff001fed72 = 0xfc;
    *(uint8_t*)0x7fff001fed71 = 0x86;
    *(uint64_t*)0x7fff001fed70 = v8830;

    // 0x180a08e70: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v6657;

    // 0x180a08eec: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8812;

    // 0x180a08f0a: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8514;

    // 0x180a08f3d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1c2d17c8f23901d3;

    // 0x180a08f79: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0xd;
    *(uint8_t*)0x7fff001fed7e = 0x13;
    *(uint8_t*)0x7fff001fed7d = 0x56;
    *(uint8_t*)0x7fff001fed7c = 0xb;
    *(uint8_t*)0x7fff001fed7b = 0xea;
    *(uint8_t*)0x7fff001fed7a = 0x83;
    *(uint8_t*)0x7fff001fed79 = 0x6b;
    *(uint64_t*)0x7fff001fed78 = v9269;

    // 0x180a08fc1: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9251;

    // 0x180a08fc8: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t739;
    *(uint8_t*)0x7fff001fee1e = t740;
    *(uint8_t*)0x7fff001fee1d = t741;
    *(uint8_t*)0x7fff001fee1c = t742;
    *(uint8_t*)0x7fff001fee1b = t743;
    *(uint8_t*)0x7fff001fee1a = t744;
    *(uint8_t*)0x7fff001fee19 = t745;
    *(uint64_t*)0x7fff001fee18 = v9396;

    // 0x180a08ff1: movzx r12d, cl
    *(bytes<0>*)<sym> = t746;
    *(bytes<0>*)<sym> = t747;

    // 0x180a08ff5: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = t748;
    *(uint8_t*)0x7fff001fedfe = t749;
    *(uint8_t*)0x7fff001fedfd = t750;
    *(uint8_t*)0x7fff001fedfc = t751;
    *(uint8_t*)0x7fff001fedfb = t752;
    *(uint8_t*)0x7fff001fedfa = t753;
    *(uint8_t*)0x7fff001fedf9 = t754;
    *(uint64_t*)0x7fff001fedf8 = v9458;

    // 0x180a08ff9: and r12d, 1
    *(bytes<0>*)<sym> = t755;

    // 0x180a09003: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9481;

    // 0x180a09022: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t756;
    *(uint8_t*)0x7fff001fee06 = t757;
    *(uint8_t*)0x7fff001fee05 = t758;
    *(uint8_t*)0x7fff001fee04 = t759;
    *(uint8_t*)0x7fff001fee03 = t760;
    *(uint8_t*)0x7fff001fee02 = t761;
    *(uint8_t*)0x7fff001fee01 = t762;
    *(uint64_t*)0x7fff001fee00 = v9530;

    // 0x180a09038: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v9553;

    // 0x180a09048: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t763;
    *(uint8_t*)0x7fff001fedee = t764;
    *(uint8_t*)0x7fff001feded = t765;
    *(uint8_t*)0x7fff001fedec = t766;
    *(uint8_t*)0x7fff001fedeb = t767;
    *(uint8_t*)0x7fff001fedea = t768;
    *(uint8_t*)0x7fff001fede9 = t769;
    *(uint64_t*)0x7fff001fede8 = v9570;

    // 0x180a09137: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t770;
    *(uint8_t*)0x7fff001fee16 = t771;
    *(uint8_t*)0x7fff001fee15 = t772;
    *(uint8_t*)0x7fff001fee14 = t773;
    *(uint8_t*)0x7fff001fee13 = t774;
    *(uint8_t*)0x7fff001fee12 = t775;
    *(uint8_t*)0x7fff001fee11 = t776;
    *(uint64_t*)0x7fff001fee10 = v9887;

    // 0x180a09146: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t777;
    *(uint8_t*)0x7fff001fede6 = t778;
    *(uint8_t*)0x7fff001fede5 = t779;
    *(uint8_t*)0x7fff001fede4 = t780;
    *(uint8_t*)0x7fff001fede3 = t781;
    *(uint8_t*)0x7fff001fede2 = t782;
    *(uint8_t*)0x7fff001fede1 = t783;
    *(uint64_t*)0x7fff001fede0 = v9908;

    // 0x180a091a6: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a091ad: cmp esi, eax
    *(bytes<0>*)<sym> = 0x37941455;

    // 0x180a0922a: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x49fdf5e00000000;

    // 0x180a09232: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf9a40c0740000000;

    // 0x180a09251: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a0925e: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a09272: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x1c6f15b1;

    // 0x180a09401: mov qword ptr [rsi], rdi
    *(uint8_t*)0x7fff001fee47 = t784;
    *(uint8_t*)0x7fff001fee46 = t785;
    *(uint8_t*)0x7fff001fee45 = t786;
    *(uint8_t*)0x7fff001fee44 = t787;
    *(uint8_t*)0x7fff001fee43 = t788;
    *(uint8_t*)0x7fff001fee42 = t789;
    *(uint8_t*)0x7fff001fee41 = t790;
    *(uint64_t*)0x7fff001fee40 = v10784;

    // 0x180a09408: mov qword ptr [rsi + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t791;
    *(uint8_t*)0x7fff001fee7e = t792;
    *(uint8_t*)0x7fff001fee7d = t793;
    *(uint8_t*)0x7fff001fee7c = t794;
    *(uint8_t*)0x7fff001fee7b = t795;
    *(uint8_t*)0x7fff001fee7a = t796;
    *(uint8_t*)0x7fff001fee79 = t797;
    *(uint64_t*)0x7fff001fee78 = v10797;

    // 0x180a09410: mov qword ptr [rsi + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t798;
    *(uint8_t*)0x7fff001feebe = t799;
    *(uint8_t*)0x7fff001feebd = t800;
    *(uint8_t*)0x7fff001feebc = t801;
    *(uint8_t*)0x7fff001feebb = t802;
    *(uint8_t*)0x7fff001feeba = t803;
    *(uint8_t*)0x7fff001feeb9 = t804;
    *(uint64_t*)0x7fff001feeb8 = v10810;

    // 0x180a09414: mov qword ptr [rsi + 0x80], r12
    *(uint8_t*)0x7fff001feec7 = t805;
    *(uint8_t*)0x7fff001feec6 = t806;
    *(uint8_t*)0x7fff001feec5 = t807;
    *(uint8_t*)0x7fff001feec4 = t808;
    *(uint8_t*)0x7fff001feec3 = t809;
    *(uint8_t*)0x7fff001feec2 = t810;
    *(uint8_t*)0x7fff001feec1 = t811;
    *(uint64_t*)0x7fff001feec0 = v10501;

    // 0x180a0941b: mov qword ptr [rsi + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t812;
    *(uint8_t*)0x7fff001feefe = t813;
    *(uint8_t*)0x7fff001feefd = t814;
    *(uint8_t*)0x7fff001feefc = t815;
    *(uint8_t*)0x7fff001feefb = t816;
    *(uint8_t*)0x7fff001feefa = t817;
    *(uint8_t*)0x7fff001feef9 = t818;
    *(uint64_t*)0x7fff001feef8 = v10749;

    // 0x180a09428: movzx esi, r15b
    *(bytes<0>*)<sym> = t819;
    *(bytes<0>*)<sym> = t820;

    // 0x180a0942c: and esi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t821;

    // 0x180a09438: movzx ecx, cl
    *(bytes<0>*)<sym> = t822;
    *(bytes<0>*)<sym> = t823;

    // 0x180a0945c: mov qword ptr [r12 + 0xc0], rsi
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v10912;

    // 0x180a09486: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t824;
    *(uint8_t*)0x7fff001fef36 = t825;
    *(uint8_t*)0x7fff001fef35 = t826;
    *(uint8_t*)0x7fff001fef34 = t827;
    *(uint8_t*)0x7fff001fef33 = t828;
    *(uint8_t*)0x7fff001fef32 = t829;
    *(uint8_t*)0x7fff001fef31 = t830;
    *(uint64_t*)0x7fff001fef30 = v10954;

    // 0x180a094b1: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t831;
    *(uint8_t*)0x7fff001fef3e = t832;
    *(uint8_t*)0x7fff001fef3d = t833;
    *(uint8_t*)0x7fff001fef3c = t834;
    *(uint8_t*)0x7fff001fef3b = t835;
    *(uint8_t*)0x7fff001fef3a = t836;
    *(uint8_t*)0x7fff001fef39 = t837;
    *(uint64_t*)0x7fff001fef38 = v10985;

    // 0x180a09563: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t838;
    *(uint8_t*)0x7fff001fefb6 = t839;
    *(uint8_t*)0x7fff001fefb5 = t840;
    *(uint8_t*)0x7fff001fefb4 = t841;
    *(uint8_t*)0x7fff001fefb3 = t842;
    *(uint8_t*)0x7fff001fefb2 = t843;
    *(uint8_t*)0x7fff001fefb1 = t844;
    *(uint64_t*)0x7fff001fefb0 = v11184;

    // 0x180a095f3: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t845;
    *(uint8_t*)0x7fff001fefde = t846;
    *(uint8_t*)0x7fff001fefdd = t847;
    *(uint8_t*)0x7fff001fefdc = t848;
    *(uint8_t*)0x7fff001fefdb = t849;
    *(uint8_t*)0x7fff001fefda = t850;
    *(uint8_t*)0x7fff001fefd9 = t851;
    *(uint64_t*)0x7fff001fefd8 = v11335;

    // 0x180a0960f: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t852;
    *(uint8_t*)0x7fff001fefe6 = t853;
    *(uint8_t*)0x7fff001fefe5 = t854;
    *(uint8_t*)0x7fff001fefe4 = t855;
    *(uint8_t*)0x7fff001fefe3 = t856;
    *(uint8_t*)0x7fff001fefe2 = t857;
    *(uint8_t*)0x7fff001fefe1 = t858;
    *(uint64_t*)0x7fff001fefe0 = v11364;

    // 0x180391a30: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x1a;
    *(uint64_t*)0x7fff001fee38 = 0x180391a35;

    // 0x180391a3d: call 0x180199558
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x1a;
    *(uint64_t*)0x7fff001feff8 = 0x180391a42;

    // 0x180199558: push r15
    *(uint8_t*)0x7fff001feff7 = t859;
    *(uint8_t*)0x7fff001feff6 = t860;
    *(uint8_t*)0x7fff001feff5 = t861;
    *(uint8_t*)0x7fff001feff4 = t862;
    *(uint8_t*)0x7fff001feff3 = t863;
    *(uint8_t*)0x7fff001feff2 = t864;
    *(uint8_t*)0x7fff001feff1 = t865;
    *(uint64_t*)0x7fff001feff0 = v11603;

    // 0x18019955a: push r14
    *(uint8_t*)0x7fff001fefef = t866;
    *(uint8_t*)0x7fff001fefee = t867;
    *(uint8_t*)0x7fff001fefed = t868;
    *(uint8_t*)0x7fff001fefec = t869;
    *(uint8_t*)0x7fff001fefeb = t870;
    *(uint8_t*)0x7fff001fefea = t871;
    *(uint8_t*)0x7fff001fefe9 = t872;
    *(uint64_t*)0x7fff001fefe8 = v11607;

    // 0x18019955c: push r13
    *(uint8_t*)0x7fff001fefe7 = t873;
    *(uint8_t*)0x7fff001fefe6 = t874;
    *(uint8_t*)0x7fff001fefe5 = t875;
    *(uint8_t*)0x7fff001fefe4 = t876;
    *(uint8_t*)0x7fff001fefe3 = t877;
    *(uint8_t*)0x7fff001fefe2 = t878;
    *(uint8_t*)0x7fff001fefe1 = t879;
    *(uint64_t*)0x7fff001fefe0 = v11627;

    // 0x18019955e: push r12
    *(uint8_t*)0x7fff001fefdf = t880;
    *(uint8_t*)0x7fff001fefde = t881;
    *(uint8_t*)0x7fff001fefdd = t882;
    *(uint8_t*)0x7fff001fefdc = t883;
    *(uint8_t*)0x7fff001fefdb = t884;
    *(uint8_t*)0x7fff001fefda = t885;
    *(uint8_t*)0x7fff001fefd9 = t886;
    *(uint64_t*)0x7fff001fefd8 = v11617;

    // 0x180199560: push rsi
    *(uint8_t*)0x7fff001fefd7 = t887;
    *(uint8_t*)0x7fff001fefd6 = t888;
    *(uint8_t*)0x7fff001fefd5 = t889;
    *(uint8_t*)0x7fff001fefd4 = t890;
    *(uint8_t*)0x7fff001fefd3 = t891;
    *(uint8_t*)0x7fff001fefd2 = t892;
    *(uint8_t*)0x7fff001fefd1 = t893;
    *(uint64_t*)0x7fff001fefd0 = v11623;

    // 0x180199561: push rdi
    *(uint8_t*)0x7fff001fefcf = t894;
    *(uint8_t*)0x7fff001fefce = t895;
    *(uint8_t*)0x7fff001fefcd = t896;
    *(uint8_t*)0x7fff001fefcc = t897;
    *(uint8_t*)0x7fff001fefcb = t898;
    *(uint8_t*)0x7fff001fefca = t899;
    *(uint8_t*)0x7fff001fefc9 = t900;
    *(uint64_t*)0x7fff001fefc8 = v11581;

    // 0x180199562: push rbp
    *(uint8_t*)0x7fff001fefc7 = t901;
    *(uint8_t*)0x7fff001fefc6 = t902;
    *(uint8_t*)0x7fff001fefc5 = t903;
    *(uint8_t*)0x7fff001fefc4 = t904;
    *(uint8_t*)0x7fff001fefc3 = t905;
    *(uint8_t*)0x7fff001fefc2 = t906;
    *(uint8_t*)0x7fff001fefc1 = t907;
    *(uint64_t*)0x7fff001fefc0 = v11637;

    // 0x180199563: push rbx
    *(uint8_t*)0x7fff001fefbf = t908;
    *(uint8_t*)0x7fff001fefbe = t909;
    *(uint8_t*)0x7fff001fefbd = t910;
    *(uint8_t*)0x7fff001fefbc = t911;
    *(uint8_t*)0x7fff001fefbb = t912;
    *(uint8_t*)0x7fff001fefba = t913;
    *(uint8_t*)0x7fff001fefb9 = t914;
    *(uint64_t*)0x7fff001fefb8 = v11615;

    // 0x180199568: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fefb7 = t915;
    *(uint8_t*)0x7fff001fefb6 = t916;
    *(uint8_t*)0x7fff001fefb5 = t917;
    *(uint8_t*)0x7fff001fefb4 = t918;
    *(uint8_t*)0x7fff001fefb3 = t919;
    *(uint8_t*)0x7fff001fefb2 = t920;
    *(uint8_t*)0x7fff001fefb1 = t921;
    *(uint64_t*)0x7fff001fefb0 = v11597;

    // 0x18019962d: mov qword ptr [rsp + 0x20], r8
    *(uint8_t*)0x7fff001fefa7 = t922;
    *(uint8_t*)0x7fff001fefa6 = t923;
    *(uint8_t*)0x7fff001fefa5 = t924;
    *(uint8_t*)0x7fff001fefa4 = t925;
    *(uint8_t*)0x7fff001fefa3 = t926;
    *(uint8_t*)0x7fff001fefa2 = t927;
    *(uint8_t*)0x7fff001fefa1 = t928;
    *(uint64_t*)0x7fff001fefa0 = v11907;

    // 0x180199638: call rax
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x80;
    *(uint8_t*)0x7fff001fef7a = 0x19;
    *(uint8_t*)0x7fff001fef79 = 0x96;
    *(uint64_t*)0x7fff001fef78 = 0x18019963a;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fef77 = t887;
    *(uint8_t*)0x7fff001fef76 = t888;
    *(uint8_t*)0x7fff001fef75 = t889;
    *(uint8_t*)0x7fff001fef74 = t890;
    *(uint8_t*)0x7fff001fef73 = t891;
    *(uint8_t*)0x7fff001fef72 = t892;
    *(uint8_t*)0x7fff001fef71 = t893;
    *(uint64_t*)0x7fff001fef70 = v11623;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fef6f = t929;
    *(uint8_t*)0x7fff001fef6e = t930;
    *(uint8_t*)0x7fff001fef6d = t931;
    *(uint8_t*)0x7fff001fef6c = t932;
    *(uint8_t*)0x7fff001fef6b = t933;
    *(uint8_t*)0x7fff001fef6a = t934;
    *(uint8_t*)0x7fff001fef69 = t935;
    *(uint64_t*)0x7fff001fef68 = v11900;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fef67 = t908;
    *(uint8_t*)0x7fff001fef66 = t909;
    *(uint8_t*)0x7fff001fef65 = t910;
    *(uint8_t*)0x7fff001fef64 = t911;
    *(uint8_t*)0x7fff001fef63 = t912;
    *(uint8_t*)0x7fff001fef62 = t913;
    *(uint8_t*)0x7fff001fef61 = t914;
    *(uint64_t*)0x7fff001fef60 = v11615;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t936;
```
