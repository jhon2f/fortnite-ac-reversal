# Devirtualized pseudocode — chain driver_1403e59cb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e59cb` |
| seed | `0xb525d0504088bed5` |
| insns_emulated | `2487` |
| expected_insns | `2426` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14040040b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2200 |
| raw mem_writes | 2498 |
| stmts after lifting | 4698 |
| constant-only writes before fold | 3053 |
| constant-only writes after fold  | 3053 |
| byte-stores coalesced | 263 |
| stmts killed by DCE | 2313 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff080
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v5322 ^ v5318)
    t2 = (v5324 * v5318)
    t3 = (v5335 >> 0x3c)
    t4 = (v5344 >> 0x20)
    t5 = (v5346 >> (zext<64>(extract<7:0>(v5337)) & 0x3f))
    t6 = (v5362 ^ v5360)
    t7 = (v5366 * v5360)
    t8 = (v5377 >> 0x3c)
    t9 = (v5386 >> 0x20)
   t10 = (v5388 >> (zext<64>(extract<7:0>(v5379)) & 0x3f))
   t11 = (v5353 ^ v5331)
   t12 = (v5402 * v5318)
   t13 = (v5395 ^ v5373)
   t14 = (v5413 * v5360)
   t15 = (v5409 ^ v5420)
   t16 = (v5431 ^ v5424)
   t17 = (v5442 ^ v5440)
   t18 = (v5444 * v5440)
   t19 = (v5455 >> 0x3c)
   t20 = (v5464 >> 0x20)
   t21 = (v5466 >> (zext<64>(extract<7:0>(v5457)) & 0x3f))
   t22 = (v5473 ^ v5451)
   t23 = (v5480 * v5440)
   t24 = (v5487 ^ v5420)
   t25 = (v5498 ^ v5491)
   t26 = (v5509 ^ v5507)
   t27 = (v5522 * v5507)
   t28 = (v5533 >> 0x3c)
   t29 = (v5542 >> 0x20)
   t30 = (v5544 >> (zext<64>(extract<7:0>(v5535)) & 0x3f))
   t31 = (v5500 | v5433)
   t32 = (v5551 ^ v5529)
   t33 = (v5565 * v5507)
   t34 = (v5572 ^ v5420)
   t35 = (v5583 ^ v5576)
   t36 = (v5585 | v5558)
   t37 = concat(0x0, ((v5634 == 1) ? 0x1 : 0x0))
   t38 = (v5661 ^ v5659)
   t39 = (v5663 * v5659)
   t40 = (v5674 >> 0x3c)
   t41 = (v5683 >> 0x20)
   t42 = (v5685 >> (zext<64>(extract<7:0>(v5676)) & 0x3f))
   t43 = (v5692 ^ v5670)
   t44 = (v5714 * v5659)
   t45 = (v5721 ^ v5420)
   t46 = (v5732 - v4794)
   t47 = (v5766 + v5758)
   t48 = (v5983 - v5976)
   t49 = (v5993 + v5985)
   t50 = (v6054 - v6041)
   t51 = (v6070 + v6062)
   t52 = (v5995 - v6041)
   t53 = (v6041 + v5976)
   t54 = (v6125 + v6117)
   t55 = (v6158 - v6151)
   t56 = (v6168 + v6160)
   t57 = (v6193 - v6180)
   t58 = (v6209 + v6201)
   t59 = (v6170 - v6180)
   t60 = (v6180 + v6151)
   t61 = (v6255 + v6247)
   t62 = concat(extract<63:8>(v6139), 0x1)
   t63 = concat(extract<63:8>(v6280), 0x1)
   t64 = concat(0x0, ((v5634 == 0) ? 0x1 : 0x0))
   t65 = concat(0x0, (((v5634 == 0) ? 0x1 : 0x0) | 0x1))
   t66 = concat(0x0, ((((v5634 == 0) ? 0x1 : 0x0) | 0x1) & 0x1d))
   t67 = zext<?>(v6473)
   t68 = zext<?>(v6476)
   t69 = (v6484 - v6486)
   t70 = (v6488 * v6498)
   t71 = (v6505 + v6486)
   t72 = (v6637 - v6635)
   t73 = (v6639 * v6498)
   t74 = (v6647 + v6635)
   t75 = (v5725 + v6724)
   t76 = (v6748 + v6740)
   t77 = (v9715 ^ v9711)
   t78 = (v9717 * v9711)
   t79 = (v9728 >> 0x3c)
   t80 = (v9737 >> 0x20)
   t81 = (v9739 >> (zext<64>(extract<7:0>(v9730)) & 0x3f))
   t82 = (v9755 ^ v9753)
   t83 = (v9759 * v9753)
   t84 = (v9770 >> 0x3c)
   t85 = (v9779 >> 0x20)
   t86 = (v9781 >> (zext<64>(extract<7:0>(v9772)) & 0x3f))
   t87 = (v9746 ^ v9724)
   t88 = (v9795 * v9711)
   t89 = (v9788 ^ v9766)
   t90 = (v9806 * v9753)
   t91 = (v9802 ^ v9813)
   t92 = (v9824 ^ v9817)
   t93 = (v9835 ^ v9833)
   t94 = (v9837 * v9833)
   t95 = (v9848 >> 0x3c)
   t96 = (v9857 >> 0x20)
   t97 = (v9859 >> (zext<64>(extract<7:0>(v9850)) & 0x3f))
   t98 = (v9866 ^ v9844)
   t99 = (v9873 * v9833)
  t100 = (v9880 ^ v9813)
  t101 = (v9891 ^ v9884)
  t102 = (v9902 ^ v9900)
  t103 = (v9915 * v9900)
  t104 = (v9926 >> 0x3c)
  t105 = (v9935 >> 0x20)
  t106 = (v9937 >> (zext<64>(extract<7:0>(v9928)) & 0x3f))
  t107 = (v9893 | v9826)
  t108 = (v9944 ^ v9922)
  t109 = (v9958 * v9900)
  t110 = (v9965 ^ v9813)
  t111 = (v9976 ^ v9969)
  t112 = (v9978 | v9951)
  t113 = concat(0x0, ((v10027 == 1) ? 0x1 : 0x0))
  t114 = (v10054 ^ v10052)
  t115 = (v10056 * v10052)
  t116 = (v10067 >> 0x3c)
  t117 = (v10076 >> 0x20)
  t118 = (v10078 >> (zext<64>(extract<7:0>(v10069)) & 0x3f))
  t119 = (v10085 ^ v10063)
  t120 = (v10107 * v10052)
  t121 = (v10114 ^ v9813)
  t122 = (v10125 - v9187)
  t123 = (v10127 - v9440)
  t124 = (v10159 + v10151)
  t125 = (v10376 - v10369)
  t126 = (v10386 + v10378)
  t127 = (v10447 - v10434)
  t128 = (v10463 + v10455)
  t129 = (v10388 - v10434)
  t130 = (v10434 + v10369)
  t131 = (v10518 + v10510)
  t132 = (v10551 - v10544)
  t133 = (v10561 + v10553)
  t134 = (v10586 - v10573)
  t135 = (v10602 + v10594)
  t136 = (v10563 - v10573)
  t137 = (v10573 + v10544)
  t138 = (v10648 + v10640)
  t139 = concat(extract<63:8>(v10532), 0x1)
  t140 = concat(extract<63:8>(v10532), 0x0)
  t141 = concat(extract<63:8>(v10673), 0x1)
  t142 = concat(0x0, ((v10027 == 0) ? 0x1 : 0x0))
  t143 = concat(0x0, (((v10027 == 0) ? 0x1 : 0x0) | 0x1))
  t144 = concat(0x0, ((((v10027 == 0) ? 0x1 : 0x0) | 0x1) & 0xc7))
  t145 = zext<?>(v10866)
  t146 = zext<?>(v10869)
  t147 = (v10877 - v10879)
  t148 = (v10881 * v10891)
  t149 = (v10898 + v10879)
  t150 = (v11030 - v11028)
  t151 = (v11032 * v10891)
  t152 = (v11040 + v11028)
  t153 = (v10118 + v11117)
  t154 = (v11125 - v11109)
  t155 = (v11141 + v11133)
  t156 = zext<?>(v11641)
  t157 = zext<?>(v11792)
  t158 = zext<?>(v11853)
  t159 = zext<?>(v11884)
  t160 = zext<?>(v11915)
  t161 = zext<?>(v12246)
  t162 = zext<?>(v12337)
  t163 = (v14163 ^ v14161)
  t164 = (v14165 * v14161)
  t165 = (v14176 >> 0x3c)
  t166 = (v14185 >> 0x20)
  t167 = (v14187 >> (zext<64>(extract<7:0>(v14178)) & 0x3f))
  t168 = (v14203 ^ v14201)
  t169 = (v14205 * v14201)
  t170 = (v14216 >> 0x3c)
  t171 = (v14225 >> 0x20)
  t172 = (v14227 >> (zext<64>(extract<7:0>(v14218)) & 0x3f))
  t173 = (v14194 ^ v14172)
  t174 = (v14241 * v14161)
  t175 = (v14234 ^ v14212)
  t176 = (v14252 * v14201)
  t177 = (v14259 ^ v14248)
  t178 = (v14270 ^ v14263)
  t179 = (v14281 ^ v14279)
  t180 = (v14283 * v14279)
  t181 = (v14294 >> 0x3c)
  t182 = (v14303 >> 0x20)
  t183 = (v14305 >> (zext<64>(extract<7:0>(v14296)) & 0x3f))
  t184 = (v14312 ^ v14290)
  t185 = (v14319 * v14279)
  t186 = (v14326 ^ v14248)
  t187 = (v14337 ^ v14330)
  t188 = (v14348 ^ v14346)
  t189 = (v14350 * v14346)
  t190 = (v14361 >> 0x3c)
  t191 = (v14370 >> 0x20)
  t192 = (v14372 >> (zext<64>(extract<7:0>(v14363)) & 0x3f))
  t193 = (v14339 | v14272)
  t194 = (v14379 ^ v14357)
  t195 = (v14393 * v14346)
  t196 = (v14400 ^ v14248)
  t197 = (v14411 ^ v14404)
  t198 = (v14413 | v14386)
  t199 = concat(0x0, ((v14471 == 1) ? 0x1 : 0x0))
  t200 = (v14159 ^ v14475)
  t201 = (v14477 * v14475)
  t202 = (v14488 >> 0x3c)
  t203 = (v14497 >> 0x20)
  t204 = (v14499 >> (zext<64>(extract<7:0>(v14490)) & 0x3f))
  t205 = (v14506 ^ v14484)
  t206 = (v14615 * v14475)
  t207 = (v14622 ^ v14248)
  t208 = (v14635 - v13838)
  t209 = (v14669 + v14661)
  t210 = (v14819 - v14812)
  t211 = (v14886 + v14812)
  t212 = (v15177 - v14941)
  t213 = (v15187 + v14941)
  t214 = (v15304 + v14626)
  t215 = extract<63:56>(v2048)
  t216 = extract<55:48>(v2048)
  t217 = extract<47:40>(v2048)
  t218 = extract<39:32>(v2048)
  t219 = extract<31:24>(v2048)
  t220 = extract<23:16>(v2048)
  t221 = extract<15:8>(v2048)
  t222 = extract<63:56>(v2050)
  t223 = extract<55:48>(v2050)
  t224 = extract<47:40>(v2050)
  t225 = extract<39:32>(v2050)
  t226 = extract<31:24>(v2050)
  t227 = extract<23:16>(v2050)
  t228 = extract<15:8>(v2050)
  t229 = extract<63:56>(v2054)
  t230 = extract<55:48>(v2054)
  t231 = extract<47:40>(v2054)
  t232 = extract<39:32>(v2054)
  t233 = extract<31:24>(v2054)
  t234 = extract<23:16>(v2054)
  t235 = extract<15:8>(v2054)
  t236 = extract<63:56>(v2058)
  t237 = extract<55:48>(v2058)
  t238 = extract<47:40>(v2058)
  t239 = extract<39:32>(v2058)
  t240 = extract<31:24>(v2058)
  t241 = extract<23:16>(v2058)
  t242 = extract<15:8>(v2058)
  t243 = extract<63:56>(v2056)
  t244 = extract<55:48>(v2056)
  t245 = extract<47:40>(v2056)
  t246 = extract<39:32>(v2056)
  t247 = extract<31:24>(v2056)
  t248 = extract<23:16>(v2056)
  t249 = extract<15:8>(v2056)
  t250 = extract<63:56>(v2051)
  t251 = extract<55:48>(v2051)
  t252 = extract<47:40>(v2051)
  t253 = extract<39:32>(v2051)
  t254 = extract<31:24>(v2051)
  t255 = extract<23:16>(v2051)
  t256 = extract<15:8>(v2051)
  t257 = extract<63:56>(v2053)
  t258 = extract<55:48>(v2053)
  t259 = extract<47:40>(v2053)
  t260 = extract<39:32>(v2053)
  t261 = extract<31:24>(v2053)
  t262 = extract<23:16>(v2053)
  t263 = extract<15:8>(v2053)
  t264 = extract<63:56>(v2055)
  t265 = extract<55:48>(v2055)
  t266 = extract<47:40>(v2055)
  t267 = extract<39:32>(v2055)
  t268 = extract<31:24>(v2055)
  t269 = extract<23:16>(v2055)
  t270 = extract<15:8>(v2055)
  t271 = extract<63:56>(v2057)
  t272 = extract<55:48>(v2057)
  t273 = extract<47:40>(v2057)
  t274 = extract<39:32>(v2057)
  t275 = extract<31:24>(v2057)
  t276 = extract<23:16>(v2057)
  t277 = extract<15:8>(v2057)
  t278 = extract<63:56>(v2403)
  t279 = extract<55:48>(v2403)
  t280 = extract<47:40>(v2403)
  t281 = extract<39:32>(v2403)
  t282 = extract<31:24>(v2403)
  t283 = extract<23:16>(v2403)
  t284 = extract<15:8>(v2403)
  t285 = extract<63:56>(v2059)
  t286 = extract<55:48>(v2059)
  t287 = extract<47:40>(v2059)
  t288 = extract<39:32>(v2059)
  t289 = extract<31:24>(v2059)
  t290 = extract<23:16>(v2059)
  t291 = extract<15:8>(v2059)
  t292 = extract<63:56>(v2049)
  t293 = extract<55:48>(v2049)
  t294 = extract<47:40>(v2049)
  t295 = extract<39:32>(v2049)
  t296 = extract<31:24>(v2049)
  t297 = extract<23:16>(v2049)
  t298 = extract<15:8>(v2049)
  t299 = extract<63:56>(v4502)
  t300 = extract<55:48>(v4502)
  t301 = extract<47:40>(v4502)
  t302 = extract<39:32>(v4502)
  t303 = extract<31:24>(v4502)
  t304 = extract<23:16>(v4502)
  t305 = extract<15:8>(v4502)
  t306 = extract<63:56>(v4515)
  t307 = extract<55:48>(v4515)
  t308 = extract<47:40>(v4515)
  t309 = extract<39:32>(v4515)
  t310 = extract<31:24>(v4515)
  t311 = extract<23:16>(v4515)
  t312 = extract<15:8>(v4515)
  t313 = extract<63:56>(v4528)
  t314 = extract<55:48>(v4528)
  t315 = extract<47:40>(v4528)
  t316 = extract<39:32>(v4528)
  t317 = extract<31:24>(v4528)
  t318 = extract<23:16>(v4528)
  t319 = extract<15:8>(v4528)
  t320 = extract<63:56>(v4543)
  t321 = extract<55:48>(v4543)
  t322 = extract<47:40>(v4543)
  t323 = extract<39:32>(v4543)
  t324 = extract<31:24>(v4543)
  t325 = extract<23:16>(v4543)
  t326 = extract<15:8>(v4543)
  t327 = extract<63:56>(v4556)
  t328 = extract<55:48>(v4556)
  t329 = extract<47:40>(v4556)
  t330 = extract<39:32>(v4556)
  t331 = extract<31:24>(v4556)
  t332 = extract<23:16>(v4556)
  t333 = extract<15:8>(v4556)
  t334 = extract<63:56>(v4569)
  t335 = extract<55:48>(v4569)
  t336 = extract<47:40>(v4569)
  t337 = extract<39:32>(v4569)
  t338 = extract<31:24>(v4569)
  t339 = extract<23:16>(v4569)
  t340 = extract<15:8>(v4569)
  t341 = extract<63:56>(v4582)
  t342 = extract<55:48>(v4582)
  t343 = extract<47:40>(v4582)
  t344 = extract<39:32>(v4582)
  t345 = extract<31:24>(v4582)
  t346 = extract<23:16>(v4582)
  t347 = extract<15:8>(v4582)
  t348 = extract<63:56>(v4595)
  t349 = extract<55:48>(v4595)
  t350 = extract<47:40>(v4595)
  t351 = extract<39:32>(v4595)
  t352 = extract<31:24>(v4595)
  t353 = extract<23:16>(v4595)
  t354 = extract<15:8>(v4595)
  t355 = extract<63:56>(v5364)
  t356 = extract<55:48>(v5364)
  t357 = extract<47:40>(v5364)
  t358 = extract<39:32>(v5364)
  t359 = extract<31:24>(v5364)
  t360 = extract<23:16>(v5364)
  t361 = extract<15:8>(v5364)
  t362 = ((v5634 == 0) ? 0x1 : 0x0)
  t363 = extract<63:56>(v6139)
  t364 = extract<55:48>(v6139)
  t365 = extract<47:40>(v6139)
  t366 = extract<39:32>(v6139)
  t367 = extract<31:24>(v6139)
  t368 = extract<23:16>(v6139)
  t369 = extract<15:8>(v6139)
  t370 = extract<63:56>(v6280)
  t371 = extract<55:48>(v6280)
  t372 = extract<47:40>(v6280)
  t373 = extract<39:32>(v6280)
  t374 = extract<31:24>(v6280)
  t375 = extract<23:16>(v6280)
  t376 = extract<15:8>(v6280)
  t377 = extract<63:56>(v6428)
  t378 = extract<55:48>(v6428)
  t379 = extract<47:40>(v6428)
  t380 = extract<39:32>(v6428)
  t381 = extract<31:24>(v6428)
  t382 = extract<23:16>(v6428)
  t383 = extract<15:8>(v6428)
  t384 = ((((v5634 == 0) ? 0x1 : 0x0) | 0x1) & 0x1d)
  t385 = zext<?>(v6472)
  t386 = (v6473 & 0x1)
  t387 = extract<63:56>(v6535)
  t388 = extract<55:48>(v6535)
  t389 = extract<47:40>(v6535)
  t390 = extract<39:32>(v6535)
  t391 = extract<31:24>(v6535)
  t392 = extract<23:16>(v6535)
  t393 = extract<15:8>(v6535)
  t394 = extract<63:56>(v6517)
  t395 = extract<55:48>(v6517)
  t396 = extract<47:40>(v6517)
  t397 = extract<39:32>(v6517)
  t398 = extract<31:24>(v6517)
  t399 = extract<23:16>(v6517)
  t400 = extract<15:8>(v6517)
  t401 = extract<63:56>(v6581)
  t402 = extract<55:48>(v6581)
  t403 = extract<47:40>(v6581)
  t404 = extract<39:32>(v6581)
  t405 = extract<31:24>(v6581)
  t406 = extract<23:16>(v6581)
  t407 = extract<15:8>(v6581)
  t408 = extract<63:56>(v6616)
  t409 = extract<55:48>(v6616)
  t410 = extract<47:40>(v6616)
  t411 = extract<39:32>(v6616)
  t412 = extract<31:24>(v6616)
  t413 = extract<23:16>(v6616)
  t414 = extract<15:8>(v6616)
  t415 = extract<63:56>(v6651)
  t416 = extract<55:48>(v6651)
  t417 = extract<47:40>(v6651)
  t418 = extract<39:32>(v6651)
  t419 = extract<31:24>(v6651)
  t420 = extract<23:16>(v6651)
  t421 = extract<15:8>(v6651)
  t422 = extract<63:56>(v7158)
  t423 = extract<55:48>(v7158)
  t424 = extract<47:40>(v7158)
  t425 = extract<39:32>(v7158)
  t426 = extract<31:24>(v7158)
  t427 = extract<23:16>(v7158)
  t428 = extract<15:8>(v7158)
  t429 = extract<63:56>(v8895)
  t430 = extract<55:48>(v8895)
  t431 = extract<47:40>(v8895)
  t432 = extract<39:32>(v8895)
  t433 = extract<31:24>(v8895)
  t434 = extract<23:16>(v8895)
  t435 = extract<15:8>(v8895)
  t436 = extract<63:56>(v8908)
  t437 = extract<55:48>(v8908)
  t438 = extract<47:40>(v8908)
  t439 = extract<39:32>(v8908)
  t440 = extract<31:24>(v8908)
  t441 = extract<23:16>(v8908)
  t442 = extract<15:8>(v8908)
  t443 = extract<63:56>(v8921)
  t444 = extract<55:48>(v8921)
  t445 = extract<47:40>(v8921)
  t446 = extract<39:32>(v8921)
  t447 = extract<31:24>(v8921)
  t448 = extract<23:16>(v8921)
  t449 = extract<15:8>(v8921)
  t450 = extract<63:56>(v8936)
  t451 = extract<55:48>(v8936)
  t452 = extract<47:40>(v8936)
  t453 = extract<39:32>(v8936)
  t454 = extract<31:24>(v8936)
  t455 = extract<23:16>(v8936)
  t456 = extract<15:8>(v8936)
  t457 = extract<63:56>(v8949)
  t458 = extract<55:48>(v8949)
  t459 = extract<47:40>(v8949)
  t460 = extract<39:32>(v8949)
  t461 = extract<31:24>(v8949)
  t462 = extract<23:16>(v8949)
  t463 = extract<15:8>(v8949)
  t464 = extract<63:56>(v8962)
  t465 = extract<55:48>(v8962)
  t466 = extract<47:40>(v8962)
  t467 = extract<39:32>(v8962)
  t468 = extract<31:24>(v8962)
  t469 = extract<23:16>(v8962)
  t470 = extract<15:8>(v8962)
  t471 = extract<63:56>(v8975)
  t472 = extract<55:48>(v8975)
  t473 = extract<47:40>(v8975)
  t474 = extract<39:32>(v8975)
  t475 = extract<31:24>(v8975)
  t476 = extract<23:16>(v8975)
  t477 = extract<15:8>(v8975)
  t478 = extract<63:56>(v8988)
  t479 = extract<55:48>(v8988)
  t480 = extract<47:40>(v8988)
  t481 = extract<39:32>(v8988)
  t482 = extract<31:24>(v8988)
  t483 = extract<23:16>(v8988)
  t484 = extract<15:8>(v8988)
  t485 = extract<63:56>(v9757)
  t486 = extract<55:48>(v9757)
  t487 = extract<47:40>(v9757)
  t488 = extract<39:32>(v9757)
  t489 = extract<31:24>(v9757)
  t490 = extract<23:16>(v9757)
  t491 = extract<15:8>(v9757)
  t492 = ((v10027 == 0) ? 0x1 : 0x0)
  t493 = extract<63:56>(v10532)
  t494 = extract<55:48>(v10532)
  t495 = extract<47:40>(v10532)
  t496 = extract<39:32>(v10532)
  t497 = extract<31:24>(v10532)
  t498 = extract<23:16>(v10532)
  t499 = extract<15:8>(v10532)
  t500 = extract<63:56>(v10673)
  t501 = extract<55:48>(v10673)
  t502 = extract<47:40>(v10673)
  t503 = extract<39:32>(v10673)
  t504 = extract<31:24>(v10673)
  t505 = extract<23:16>(v10673)
  t506 = extract<15:8>(v10673)
  t507 = ((((v10027 == 0) ? 0x1 : 0x0) | 0x1) & 0xc7)
  t508 = zext<?>(v10865)
  t509 = (v10866 & 0x1)
  t510 = extract<63:56>(v10910)
  t511 = extract<55:48>(v10910)
  t512 = extract<47:40>(v10910)
  t513 = extract<39:32>(v10910)
  t514 = extract<31:24>(v10910)
  t515 = extract<23:16>(v10910)
  t516 = extract<15:8>(v10910)
  t517 = extract<63:56>(v11044)
  t518 = extract<55:48>(v11044)
  t519 = extract<47:40>(v11044)
  t520 = extract<39:32>(v11044)
  t521 = extract<31:24>(v11044)
  t522 = extract<23:16>(v11044)
  t523 = extract<15:8>(v11044)
  t524 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v11053, v11054, v11055, v11056, v11057, v11058, v11059, v11060)
  t525 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t526 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t527 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v2461, v2462, v2463, v2464, v2465, v2466, v2467, v2468)
  t528 = concat(v10948, v10949, v10950, v10951, v10952, v10953, v10954, v10955, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t529 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v10782, v10783, v10784, v10785, v10786, v10787, v10788, v10789)
  t530 = concat(v10771, v10772, v10773, v10774, v10775, v10776, v10777, v10778, v10760, v10761, v10762, v10763, v10764, v10765, v10766, v10767)
  t531 = extract<63:56>(v11551)
  t532 = extract<55:48>(v11551)
  t533 = extract<47:40>(v11551)
  t534 = extract<39:32>(v11551)
  t535 = extract<31:24>(v11551)
  t536 = extract<23:16>(v11551)
  t537 = extract<15:8>(v11551)
  t538 = extract<63:56>(v14526)
  t539 = extract<55:48>(v14526)
  t540 = extract<47:40>(v14526)
  t541 = extract<39:32>(v14526)
  t542 = extract<31:24>(v14526)
  t543 = extract<23:16>(v14526)
  t544 = extract<15:8>(v14526)
  t545 = extract<63:56>(v14539)
  t546 = extract<55:48>(v14539)
  t547 = extract<47:40>(v14539)
  t548 = extract<39:32>(v14539)
  t549 = extract<31:24>(v14539)
  t550 = extract<23:16>(v14539)
  t551 = extract<15:8>(v14539)
  t552 = extract<63:56>(v14565)
  t553 = extract<55:48>(v14565)
  t554 = extract<47:40>(v14565)
  t555 = extract<39:32>(v14565)
  t556 = extract<31:24>(v14565)
  t557 = extract<23:16>(v14565)
  t558 = extract<15:8>(v14565)
  t559 = extract<63:56>(v14890)
  t560 = extract<55:48>(v14890)
  t561 = extract<47:40>(v14890)
  t562 = extract<39:32>(v14890)
  t563 = extract<31:24>(v14890)
  t564 = extract<23:16>(v14890)
  t565 = extract<15:8>(v14890)
  t566 = extract<63:56>(v15061)
  t567 = extract<55:48>(v15061)
  t568 = extract<47:40>(v15061)
  t569 = extract<39:32>(v15061)
  t570 = extract<31:24>(v15061)
  t571 = extract<23:16>(v15061)
  t572 = extract<15:8>(v15061)
  t573 = extract<63:56>(v15191)
  t574 = extract<55:48>(v15191)
  t575 = extract<47:40>(v15191)
  t576 = extract<39:32>(v15191)
  t577 = extract<31:24>(v15191)
  t578 = extract<23:16>(v15191)
  t579 = extract<15:8>(v15191)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400c1966: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142052ebe: mov rbp, rsp
    rbp = v2770;

    // 0x142052ec8: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142052ed4: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x142052ee0: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x142052eff: mov rax, rdx
    rax = v2831;

    // 0x142052f20: mov rdi, r13
    rdi = v2859;

    // 0x142052f23: xor rdi, rax
    rdi = v2861;

    // 0x142052f2a: mov rcx, rdi
    rcx = v2872;

    // 0x142052f31: mov r8, rdi
    r8 = v2872;

    // 0x142052f45: mov r14, r13
    r14 = v2859;

    // 0x142052f48: xor r14, r9
    r14 = v2901;

    // 0x142052f4f: mov rcx, r14
    rcx = v2912;

    // 0x142052f56: mov r15, r14
    r15 = v2912;

    // 0x142052f88: mov r9, r13
    r9 = v2859;

    // 0x142052f8b: xor r9, rax
    r9 = v2979;

    // 0x142052f92: mov rcx, r9
    rcx = v2990;

    // 0x142052f99: mov r14, r9
    r14 = v2990;

    // 0x142052fc0: or rcx, rdi
    rcx = v2972;

    // 0x142052fd0: mov r9, r13
    r9 = v2859;

    // 0x142052fd3: xor r9, rdi
    r9 = v3073;

    // 0x142052fda: mov rcx, r9
    rcx = v3084;

    // 0x142052fe1: mov r14, r9
    r14 = v3084;

    // 0x142052fe8: shr r14, cl
    r14 = v3099;

    // 0x142053010: imul r11, rcx
    r11 = v2851;

    // 0x1420530b6: mov r8, r13
    r8 = v2859;

    // 0x1420530b9: mov r12, r13
    r12 = v2859;

    // 0x1420530bc: xor r12, r9
    r12 = v3326;

    // 0x1420530c3: mov rcx, r12
    rcx = v3350;

    // 0x1420530ca: mov rax, r12
    rax = v3350;

    // 0x1420530de: mov rdx, r13
    rdx = v2859;

    // 0x1420530e1: xor rdx, rsi
    rdx = v3379;

    // 0x1420530e8: mov rcx, rdx
    rcx = v3390;

    // 0x1420530ef: mov r13, rdx
    r13 = v3390;

    // 0x142053125: mov rsi, r8
    rsi = v3339;

    // 0x142053128: xor rsi, rax
    rsi = v3457;

    // 0x14205312f: mov rcx, rsi
    rcx = v3479;

    // 0x142053136: mov r12, rsi
    r12 = v3479;

    // 0x142053160: or rcx, rdx
    rcx = v3450;

    // 0x142053170: xor r8, rdx
    r8 = v3562;

    // 0x142053177: mov rcx, r8
    rcx = v3571;

    // 0x14205317e: mov r12, r8
    r12 = v3571;

    // 0x1420531b1: imul r15, rcx
    r15 = v3318;

    // 0x1420531c2: sub r14, rdi
    r14 = v3650;

    // 0x1420531c8: mov r14, qword ptr [rbp - 0x30]
    r14 = v2792;

    // 0x1420531d2: add rbx, rdi
    rbx = v3698;

    // 0x1420531d5: mov r8, qword ptr [rbp - 0x28]
    r8 = v3286;

    // 0x1420531dd: add rbx, rax
    rbx = v3706;

    // 0x1420531fe: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2673;

    // 0x142053202: mov rdi, qword ptr [rdx + 0xc0]
    rdi = v2390;

    // 0x142053238: sub rcx, rdx
    rcx = v3811;

    // 0x14205324b: add rax, rdx
    rax = v3837;

    // 0x14205325f: add rdx, rsi
    rdx = v3855;

    // 0x14205327a: mov r11, r14
    r11 = v3688;

    // 0x142053280: mov rax, rcx
    rax = v3899;

    // 0x14205329d: imul rsi, r9
    rsi = v3919;

    // 0x1420532b4: mov rax, rcx
    rax = v3899;

    // 0x1420532c7: imul rsi, r9
    rsi = v3979;

    // 0x1420532de: mov rax, rcx
    rax = v3899;

    // 0x1420532f1: imul rsi, r9
    rsi = v4028;

    // 0x142053308: mov rax, rcx
    rax = v3899;

    // 0x14205331b: imul rsi, r9
    rsi = v4077;

    // 0x142053342: imul rax, r9
    rax = v4124;

    // 0x142053349: mov r10, rsi
    r10 = v4136;

    // 0x142053356: mov r13, qword ptr [rbp - 0x38]
    r13 = v2805;

    // 0x14205335a: mov r11, r13
    r11 = v4148;

    // 0x14205335d: xor r11, rsi
    r11 = v4146;

    // 0x142053364: mov rcx, r11
    rcx = v4159;

    // 0x14205336b: mov r9, r11
    r9 = v4159;

    // 0x142053390: mov rsi, r13
    rsi = v4148;

    // 0x142053393: xor rsi, rax
    rsi = v4218;

    // 0x14205339a: mov rcx, rsi
    rcx = v4229;

    // 0x1420533a1: mov r10, rsi
    r10 = v4229;

    // 0x1420533b8: mov r12, r13
    r12 = v4148;

    // 0x1420533bb: xor r12, rsi
    r12 = v4265;

    // 0x1420533c2: mov rcx, r12
    rcx = v4276;

    // 0x1420533c9: mov r11, r12
    r11 = v4276;

    // 0x1420533eb: mov rsi, r13
    rsi = v4148;

    // 0x1420533ee: xor rsi, rax
    rsi = v4327;

    // 0x1420533f5: mov rcx, rsi
    rcx = v4338;

    // 0x1420533fc: mov r12, rsi
    r12 = v4338;

    // 0x142053453: mov rax, r13
    rax = v4148;

    // 0x142053456: xor rax, rsi
    rax = v4447;

    // 0x14205345d: mov rcx, rax
    rcx = v4458;

    // 0x142053464: mov r12, rax
    r12 = v4458;

    // 0x14205346e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2673;

    // 0x142053472: mov r10, qword ptr [rcx]
    r10 = v2710;

    // 0x142053479: mov r10, qword ptr [rcx + 8]
    r10 = v2048;

    // 0x142053484: mov r10, qword ptr [rcx + 0x30]
    r10 = v2050;

    // 0x14205348f: mov r10, qword ptr [rcx + 0x50]
    r10 = v2054;

    // 0x14205349a: mov r13, qword ptr [rcx + 0x88]
    r13 = v2058;

    // 0x1420534a1: mov r10, qword ptr [rcx + 0xe8]
    r10 = v2051;

    // 0x1420534af: mov r10, qword ptr [rcx + 0x100]
    r10 = v2055;

    // 0x1420534bd: mov r10, qword ptr [rcx + 0x150]
    r10 = v2403;

    // 0x1420534cb: mov r10, qword ptr [rcx + 0x158]
    r10 = v2059;

    // 0x1420534d9: mov r10, qword ptr [rcx + 0x170]
    r10 = v2049;

    // 0x1420534f1: mov r10, qword ptr [rbp - 0x10]
    r10 = v3720;

    // 0x142053536: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3339;

    // 0x14205353a: xor rsi, rdx
    rsi = v4675;

    // 0x142053541: mov rcx, rsi
    rcx = v4686;

    // 0x142053548: mov rdi, rsi
    rdi = v4686;

    // 0x14205357d: mov rax, rdi
    rax = v4748;

    // 0x142053580: sub rax, r11
    rax = v4770;

    // 0x142053590: imul r9, qword ptr [rbp - 0x60]
    r9 = v4782;

    // 0x142053595: add r9, r11
    r9 = v4790;

    // 0x1420535a2: mov rax, rcx
    rax = v4717;

    // 0x1420535a5: mov rdi, rcx
    rdi = v4717;

    // 0x1420535a8: xor rdi, rsi
    rdi = v4802;

    // 0x1420535af: mov rcx, rdi
    rcx = v4815;

    // 0x1420535b6: mov rdx, rdi
    rdx = v4815;

    // 0x1420535ca: mov r10, rax
    r10 = v4804;

    // 0x1420535cd: mov r11, rax
    r11 = v4804;

    // 0x1420535d0: xor r10, r8
    r10 = v4844;

    // 0x1420535d7: mov rcx, r10
    rcx = v4857;

    // 0x1420535de: mov rax, r10
    rax = v4857;

    // 0x142053606: mov r8, rcx
    r8 = v4917;

    // 0x14205361a: mov rsi, r11
    rsi = v4848;

    // 0x14205361d: xor rsi, rdx
    rsi = v4937;

    // 0x142053624: mov rcx, rsi
    rcx = v4948;

    // 0x14205362b: mov rdi, rsi
    rdi = v4948;

    // 0x142053653: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2818;

    // 0x142053657: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3198;

    // 0x142053672: mov rcx, r8
    rcx = v4924;

    // 0x142053685: mov r8, r11
    r8 = v4848;

    // 0x14205368f: xor r8, rdi
    r8 = v5062;

    // 0x142053696: mov rcx, r8
    rcx = v5084;

    // 0x14205369d: mov r10, r8
    r10 = v5084;

    // 0x1420536ae: mov rcx, rsi
    rcx = v5017;

    // 0x1420536d7: mov r8, rdx
    r8 = v5166;

    // 0x1420536e8: mov rdi, r11
    rdi = v4848;

    // 0x1420536eb: xor rdi, rdx
    rdi = v5186;

    // 0x1420536f2: mov rcx, rdi
    rcx = v5197;

    // 0x1420536f9: mov rsi, rdi
    rsi = v5197;

    // 0x142053714: mov rax, rsi
    rax = v5237;

    // 0x14205371a: sub rax, r12
    rax = v5257;

    // 0x142053736: add rax, r9
    rax = v4794;

    // 0x142053750: mov rdx, r13
    rdx = v4541;

    // 0x142053753: mov r11, r13
    r11 = v4541;

    // 0x142053756: xor r11, r8
    r11 = t1;

    // 0x142053759: imul r11, r8
    r11 = t2;

    // 0x14205375d: mov rcx, r11
    rcx = v5331;

    // 0x142053760: shr rcx, 0x3c
    rcx = t3;

    // 0x142053764: mov rbx, r11
    rbx = v5331;

    // 0x142053767: shr rbx, 0x20
    rbx = t4;

    // 0x14205376b: shr rbx, cl
    rbx = t5;

    // 0x142053778: mov rax, rdx
    rax = v5320;

    // 0x14205377b: mov r10, rdx
    r10 = v5320;

    // 0x14205377e: xor rax, r13
    rax = t6;

    // 0x142053781: imul rax, r13
    rax = t7;

    // 0x142053785: mov rcx, rax
    rcx = v5373;

    // 0x142053788: shr rcx, 0x3c
    rcx = t8;

    // 0x14205378c: mov rdx, rax
    rdx = v5373;

    // 0x14205378f: shr rdx, 0x20
    rdx = t9;

    // 0x142053793: shr rdx, cl
    rdx = t10;

    // 0x142053796: xor rbx, r11
    rbx = t11;

    // 0x142053799: imul rbx, r8
    rbx = t12;

    // 0x14205379d: xor rdx, rax
    rdx = t13;

    // 0x1420537a0: imul rdx, r13
    rdx = t14;

    // 0x1420537a4: xor rbx, rdx
    rbx = t15;

    // 0x1420537b1: xor r11, rbx
    r11 = t16;

    // 0x1420537be: mov r8, r10
    r8 = v5364;

    // 0x1420537c1: xor r8, rax
    r8 = t17;

    // 0x1420537c4: imul r8, rax
    r8 = t18;

    // 0x1420537c8: mov rcx, r8
    rcx = v5451;

    // 0x1420537cb: shr rcx, 0x3c
    rcx = t19;

    // 0x1420537cf: mov r13, r8
    r13 = v5451;

    // 0x1420537d2: shr r13, 0x20
    r13 = t20;

    // 0x1420537d6: shr r13, cl
    r13 = t21;

    // 0x1420537d9: xor r13, r8
    r13 = t22;

    // 0x1420537dc: imul r13, rax
    r13 = t23;

    // 0x1420537e0: xor r13, rdx
    r13 = t24;

    // 0x1420537ed: xor rbx, r13
    rbx = t25;

    // 0x1420537fa: mov r8, r10
    r8 = v5364;

    // 0x142053801: xor r8, rax
    r8 = t26;

    // 0x142053804: imul r8, rax
    r8 = t27;

    // 0x142053808: mov rcx, r8
    rcx = v5529;

    // 0x14205380b: shr rcx, 0x3c
    rcx = t28;

    // 0x14205380f: mov r13, r8
    r13 = v5529;

    // 0x142053812: shr r13, 0x20
    r13 = t29;

    // 0x142053816: shr r13, cl
    r13 = t30;

    // 0x142053819: or rbx, r11
    rbx = t31;

    // 0x14205381c: xor r13, r8
    r13 = t32;

    // 0x14205381f: imul r13, rax
    r13 = t33;

    // 0x142053823: xor r13, rdx
    r13 = t34;

    // 0x142053830: xor rax, r13
    rax = t35;

    // 0x142053833: mov r13, qword ptr [rbp - 0x48]
    r13 = v2818;

    // 0x14205383a: mov r11, qword ptr [rbp - 0x28]
    r11 = v3286;

    // 0x14205384e: or rax, rbx
    rax = t36;

    // 0x142053866: sete cl
    rcx = t37;

    // 0x142053869: mov rbx, rcx
    rbx = v5651;

    // 0x14205387a: mov r8, r10
    r8 = v5364;

    // 0x14205387d: xor r8, rax
    r8 = t38;

    // 0x142053880: imul r8, rax
    r8 = t39;

    // 0x142053884: mov rcx, r8
    rcx = v5670;

    // 0x142053887: shr rcx, 0x3c
    rcx = t40;

    // 0x14205388b: mov r14, r8
    r14 = v5670;

    // 0x14205388e: shr r14, 0x20
    r14 = t41;

    // 0x142053892: shr r14, cl
    r14 = t42;

    // 0x1420538a7: xor r14, r8
    r14 = t43;

    // 0x1420538aa: imul r14, rax
    r14 = t44;

    // 0x1420538ae: xor r14, rdx
    r14 = t45;

    // 0x1420538b1: mov rcx, r14
    rcx = v5725;

    // 0x1420538b4: sub rcx, r9
    rcx = t46;

    // 0x1420538b7: sub rcx, r12
    rcx = v5734;

    // 0x1420538ba: sub rcx, rsi
    rcx = v5742;

    // 0x1420538bd: sub rcx, rdi
    rcx = v5750;

    // 0x1420538ca: add rax, rcx
    rax = t47;

    // 0x1420538d0: mov r10, rbx
    r10 = v5776;

    // 0x1420538dd: mov r8, qword ptr [rbp - 0x40]
    r8 = v3339;

    // 0x1420538e1: xor r8, rdx
    r8 = v5785;

    // 0x1420538e8: mov rcx, r8
    rcx = v5796;

    // 0x1420538ef: mov r15, r8
    r15 = v5796;

    // 0x1420538f9: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3632;

    // 0x142053912: mov rcx, r15
    rcx = v5845;

    // 0x142053918: sub rcx, r12
    rcx = v5865;

    // 0x14205391b: sub rcx, rsi
    rcx = v5873;

    // 0x142053926: sub rcx, rdi
    rcx = v5881;

    // 0x142053929: sub rcx, rax
    rcx = v5904;

    // 0x14205393d: add r9, qword ptr [rbp - 0x78]
    r9 = v5930;

    // 0x142053941: add r9, rdi
    r9 = v5938;

    // 0x142053944: add r9, rax
    r9 = v5946;

    // 0x14205394b: add r9, rdx
    r9 = v5954;

    // 0x14205395b: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4502;

    // 0x142053962: sub rdx, rax
    rdx = t48;

    // 0x14205396f: add rcx, rdx
    rcx = t49;

    // 0x142053972: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5019;

    // 0x142053976: or rdx, qword ptr [rbp - 0x18]
    rdx = v5166;

    // 0x14205397e: mov r15, qword ptr [rbp - 0x38]
    r15 = v4719;

    // 0x142053982: or r15, qword ptr [rbp - 0x60]
    r15 = v3145;

    // 0x142053986: or r15, rdx
    r15 = v6025;

    // 0x142053989: mov rsi, r15
    rsi = v6032;

    // 0x14205398c: imul rsi, rcx
    rsi = v5995;

    // 0x1420539a0: sub rdx, rsi
    rdx = t50;

    // 0x1420539ad: add r12, rdx
    r12 = t51;

    // 0x1420539b0: sub rcx, rsi
    rcx = t52;

    // 0x1420539b3: add rsi, rax
    rsi = t53;

    // 0x1420539b6: mov r8, r10
    r8 = v5783;

    // 0x1420539b9: or r8, qword ptr [rbp - 0x10]
    r8 = v5605;

    // 0x1420539c1: sub rcx, r12
    rcx = v6080;

    // 0x1420539c4: add rsi, r12
    rsi = v6088;

    // 0x1420539d1: add rdx, rsi
    rdx = t54;

    // 0x1420539d8: add rdx, rcx
    rdx = v6127;

    // 0x1420539e5: mov r11, r13
    r11 = v5592;

    // 0x1420539eb: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4515;

    // 0x1420539f2: sub rsi, rcx
    rsi = t55;

    // 0x1420539ff: add rax, rsi
    rax = t56;

    // 0x142053a02: mov r12, r15
    r12 = v6032;

    // 0x142053a05: imul r12, rax
    r12 = v6170;

    // 0x142053a19: sub rsi, r12
    rsi = t57;

    // 0x142053a26: add r13, rsi
    r13 = t58;

    // 0x142053a29: sub rax, r12
    rax = t59;

    // 0x142053a2c: add r12, rcx
    r12 = t60;

    // 0x142053a33: sub rax, r13
    rax = v6219;

    // 0x142053a36: add r12, r13
    r12 = v6227;

    // 0x142053a43: add rsi, r12
    rsi = t61;

    // 0x142053a4e: add rsi, rax
    rsi = v6257;

    // 0x142053a51: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5142;

    // 0x142053a5f: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4528;

    // 0x142053a66: mov r10, qword ptr [rbp - 0x70]
    r10 = v5701;

    // 0x142053a6a: sub rdi, r10
    rdi = v6297;

    // 0x142053a6d: or r8, rbx
    r8 = v5827;

    // 0x142053a8f: mov r11, qword ptr [rbp - 0x108]
    r11 = v4188;

    // 0x142053ab0: mov r9, qword ptr [rbp - 0x50]
    r9 = v2673;

    // 0x142053abf: setne dl
    rdx = t62;

    // 0x142053ac2: or dl, bl
    rdx = t62;

    // 0x142053ac4: and dl, r12b
    rdx = t62;

    // 0x142053aca: or rdx, r8
    rdx = v6415;

    // 0x142053acd: imul rdi, rdx
    rdi = v6301;

    // 0x142053ad1: add rdi, r10
    rdi = v6424;

    // 0x142053ad8: mov sil, byte ptr [rbp - 3]
    rsi = t63;

    // 0x142053adf: mov bl, byte ptr [rbp - 2]
    rbx = t64;

    // 0x142053ae2: or bl, sil
    rbx = t65;

    // 0x142053ae5: and bl, al
    rbx = t66;

    // 0x142053ae7: movzx eax, bl
    rax = t67;

    // 0x142053aea: and eax, r15d
    rax = t68;

    // 0x142053aed: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4543;

    // 0x142053af4: mov r8, qword ptr [rbp - 0x80]
    r8 = v5364;

    // 0x142053af8: sub rsi, r8
    rsi = t69;

    // 0x142053afb: mov r15, qword ptr [rbp - 0x58]
    r15 = v5827;

    // 0x142053aff: or eax, r15d
    rax = t68;

    // 0x142053b02: imul rsi, rax
    rsi = t70;

    // 0x142053b06: add rsi, r8
    rsi = t71;

    // 0x142053b09: mov rdi, rsi
    rdi = v6509;

    // 0x142053b0c: mov rsi, r8
    rsi = v6486;

    // 0x142053b0f: mov r8, qword ptr [rbp - 0x88]
    r8 = v5638;

    // 0x142053b16: sub rsi, r8
    rsi = v6519;

    // 0x142053b19: imul rsi, rdx
    rsi = v6523;

    // 0x142053b1d: add rsi, r8
    rsi = v6531;

    // 0x142053b2e: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4569;

    // 0x142053b35: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4660;

    // 0x142053b3c: sub rsi, rdi
    rsi = v6565;

    // 0x142053b3f: imul rsi, rdx
    rsi = v6569;

    // 0x142053b43: add rsi, rdi
    rsi = v6577;

    // 0x142053b4d: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4582;

    // 0x142053b54: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4848;

    // 0x142053b5b: sub rsi, rdi
    rsi = v6600;

    // 0x142053b5e: imul rsi, rdx
    rsi = v6604;

    // 0x142053b62: add rsi, rdi
    rsi = v6612;

    // 0x142053b6c: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4556;

    // 0x142053b73: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4595;

    // 0x142053b7a: sub rsi, rdx
    rsi = t72;

    // 0x142053b7d: imul rsi, rax
    rsi = t73;

    // 0x142053b81: add rsi, rdx
    rsi = t74;

    // 0x142053b95: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4489;

    // 0x142053ba3: mov r8, qword ptr [rbp - 0x60]
    r8 = v3145;

    // 0x142053ba7: imul rax, r8
    rax = v6682;

    // 0x142053bbb: mov r10, qword ptr [rbp - 0x20]
    r10 = v6005;

    // 0x142053bc3: mov rcx, rsi
    rcx = v6672;

    // 0x142053bc6: mov r11, rsi
    r11 = v6672;

    // 0x142053bcc: add r14, rcx
    r14 = t75;

    // 0x142053bcf: sub r14, rdx
    r14 = v6732;

    // 0x142053bdc: add rsi, r14
    rsi = t76;

    // 0x142053be3: mov rbx, qword ptr [rbp - 0x68]
    rbx = v5783;

    // 0x142053beb: sub rcx, rdx
    rcx = v6758;

    // 0x142053bee: sub rcx, rsi
    rcx = v6772;

    // 0x142053bfe: add rdx, rax
    rdx = v6692;

    // 0x142053c01: add rdx, rsi
    rdx = v6798;

    // 0x142053c15: add rax, rdi
    rax = v6816;

    // 0x142053c2d: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4403;

    // 0x142053c3a: mov rdx, rcx
    rdx = v6858;

    // 0x142053c5b: mov rdi, r10
    rdi = v6714;

    // 0x142053c5e: add rax, rcx
    rax = v6888;

    // 0x142053c7e: mov r10, qword ptr [rbp - 0x120]
    r10 = v3759;

    // 0x142053c95: add rcx, rax
    rcx = v6947;

    // 0x142053ca9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4719;

    // 0x142053cc9: lea rcx, [rdx + r11]
    rcx = v6988;

    // 0x142053ccd: imul rcx, r8
    rcx = v6990;

    // 0x142053ce5: sub rdx, rsi
    rdx = v6996;

    // 0x142053cfa: sub rdx, rdi
    rdx = v7018;

    // 0x142053d0e: sub rdx, r8
    rdx = v7040;

    // 0x142053d18: add rax, r10
    rax = v6935;

    // 0x142053d1e: add rax, rsi
    rax = v7090;

    // 0x142053d21: add rax, rdi
    rax = v7098;

    // 0x142053d24: add rax, r8
    rax = v7106;

    // 0x142053d27: add rax, rdx
    rax = v7114;

    // 0x142053d3b: mov r12, r9
    r12 = v6364;

    // 0x142053d45: pop rbp
    rbp = v2057;

    // 0x142052ebe: mov rbp, rsp
    rbp = v7163;

    // 0x142052ec8: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142052ed4: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x142052ee0: mov r10, qword ptr [r12 + 0x198]
    r10 = v6828;

    // 0x142052eff: mov rax, rdx
    rax = v7224;

    // 0x142052f20: mov rdi, r13
    rdi = v7252;

    // 0x142052f23: xor rdi, rax
    rdi = v7254;

    // 0x142052f2a: mov rcx, rdi
    rcx = v7265;

    // 0x142052f31: mov r8, rdi
    r8 = v7265;

    // 0x142052f45: mov r14, r13
    r14 = v7252;

    // 0x142052f48: xor r14, r9
    r14 = v7294;

    // 0x142052f4f: mov rcx, r14
    rcx = v7305;

    // 0x142052f56: mov r15, r14
    r15 = v7305;

    // 0x142052f88: mov r9, r13
    r9 = v7252;

    // 0x142052f8b: xor r9, rax
    r9 = v7372;

    // 0x142052f92: mov rcx, r9
    rcx = v7383;

    // 0x142052f99: mov r14, r9
    r14 = v7383;

    // 0x142052fc0: or rcx, rdi
    rcx = v7365;

    // 0x142052fd0: mov r9, r13
    r9 = v7252;

    // 0x142052fd3: xor r9, rdi
    r9 = v7466;

    // 0x142052fda: mov rcx, r9
    rcx = v7477;

    // 0x142052fe1: mov r14, r9
    r14 = v7477;

    // 0x142052fe8: shr r14, cl
    r14 = v7492;

    // 0x142053010: imul r11, rcx
    r11 = v7244;

    // 0x142053060: imul rdi, rcx
    rdi = v7636;

    // 0x1420530b6: mov r8, r13
    r8 = v7252;

    // 0x1420530b9: mov r12, r13
    r12 = v7252;

    // 0x1420530bc: xor r12, r9
    r12 = v7719;

    // 0x1420530c3: mov rcx, r12
    rcx = v7743;

    // 0x1420530ca: mov rax, r12
    rax = v7743;

    // 0x1420530de: mov rdx, r13
    rdx = v7252;

    // 0x1420530e1: xor rdx, rsi
    rdx = v7772;

    // 0x1420530e8: mov rcx, rdx
    rcx = v7783;

    // 0x1420530ef: mov r13, rdx
    r13 = v7783;

    // 0x142053125: mov rsi, r8
    rsi = v7732;

    // 0x142053128: xor rsi, rax
    rsi = v7850;

    // 0x14205312f: mov rcx, rsi
    rcx = v7872;

    // 0x142053136: mov r12, rsi
    r12 = v7872;

    // 0x142053160: or rcx, rdx
    rcx = v7843;

    // 0x142053170: xor r8, rdx
    r8 = v7955;

    // 0x142053177: mov rcx, r8
    rcx = v7964;

    // 0x14205317e: mov r12, r8
    r12 = v7964;

    // 0x1420531b1: imul r15, rcx
    r15 = v7711;

    // 0x1420531c8: mov r14, qword ptr [rbp - 0x30]
    r14 = v7185;

    // 0x1420531d5: mov r8, qword ptr [rbp - 0x28]
    r8 = v7679;

    // 0x1420531dd: add rbx, rax
    rbx = v8099;

    // 0x1420531fe: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7148;

    // 0x142053202: mov rdi, qword ptr [rdx + 0xc0]
    rdi = v2390;

    // 0x142053223: imul rdx, qword ptr [rbp - 0x18]
    rdx = v8183;

    // 0x14205325f: add rdx, rsi
    rdx = v8256;

    // 0x14205327a: mov r11, r14
    r11 = v8081;

    // 0x142053280: mov rax, rcx
    rax = v8292;

    // 0x1420532a4: add rdi, rsi
    rdi = v8335;

    // 0x1420532b4: mov rax, rcx
    rax = v8292;

    // 0x1420532ce: add r8, rsi
    r8 = v8384;

    // 0x1420532de: mov rax, rcx
    rax = v8292;

    // 0x1420532f8: add r14, rsi
    r14 = v8433;

    // 0x142053308: mov rax, rcx
    rax = v8292;

    // 0x142053322: add r15, rsi
    r15 = v8482;

    // 0x142053349: mov r10, rsi
    r10 = v8529;

    // 0x142053356: mov r13, qword ptr [rbp - 0x38]
    r13 = v7198;

    // 0x14205335a: mov r11, r13
    r11 = v8541;

    // 0x14205335d: xor r11, rsi
    r11 = v8539;

    // 0x142053364: mov rcx, r11
    rcx = v8552;

    // 0x14205336b: mov r9, r11
    r9 = v8552;

    // 0x142053375: add r10, rax
    r10 = v8537;

    // 0x142053390: mov rsi, r13
    rsi = v8541;

    // 0x142053393: xor rsi, rax
    rsi = v8611;

    // 0x14205339a: mov rcx, rsi
    rcx = v8622;

    // 0x1420533a1: mov r10, rsi
    r10 = v8622;

    // 0x1420533b8: mov r12, r13
    r12 = v8541;

    // 0x1420533bb: xor r12, rsi
    r12 = v8658;

    // 0x1420533c2: mov rcx, r12
    rcx = v8669;

    // 0x1420533c9: mov r11, r12
    r11 = v8669;

    // 0x1420533eb: mov rsi, r13
    rsi = v8541;

    // 0x1420533ee: xor rsi, rax
    rsi = v8720;

    // 0x1420533f5: mov rcx, rsi
    rcx = v8731;

    // 0x1420533fc: mov r12, rsi
    r12 = v8731;

    // 0x142053453: mov rax, r13
    rax = v8541;

    // 0x142053456: xor rax, rsi
    rax = v8840;

    // 0x14205345d: mov rcx, rax
    rcx = v8851;

    // 0x142053464: mov r12, rax
    r12 = v8851;

    // 0x14205346e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7148;

    // 0x142053472: mov r10, qword ptr [rcx]
    r10 = v6351;

    // 0x142053479: mov r10, qword ptr [rcx + 8]
    r10 = v6139;

    // 0x142053484: mov r10, qword ptr [rcx + 0x30]
    r10 = v6280;

    // 0x14205348f: mov r10, qword ptr [rcx + 0x50]
    r10 = v6428;

    // 0x14205349a: mov r13, qword ptr [rcx + 0x88]
    r13 = v6535;

    // 0x1420534a1: mov r10, qword ptr [rcx + 0xe8]
    r10 = v6517;

    // 0x1420534af: mov r10, qword ptr [rcx + 0x100]
    r10 = v2055;

    // 0x1420534bd: mov r10, qword ptr [rcx + 0x150]
    r10 = v6581;

    // 0x1420534cb: mov r10, qword ptr [rcx + 0x158]
    r10 = v6616;

    // 0x1420534d9: mov r10, qword ptr [rcx + 0x170]
    r10 = v6651;

    // 0x1420534f1: mov r10, qword ptr [rbp - 0x10]
    r10 = v8113;

    // 0x142053536: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7732;

    // 0x14205353a: xor rsi, rdx
    rsi = v9068;

    // 0x142053541: mov rcx, rsi
    rcx = v9079;

    // 0x142053548: mov rdi, rsi
    rdi = v9079;

    // 0x14205357d: mov rax, rdi
    rax = v9141;

    // 0x142053580: sub rax, r11
    rax = v9163;

    // 0x142053590: imul r9, qword ptr [rbp - 0x60]
    r9 = v9175;

    // 0x142053595: add r9, r11
    r9 = v9183;

    // 0x1420535a2: mov rax, rcx
    rax = v9110;

    // 0x1420535a5: mov rdi, rcx
    rdi = v9110;

    // 0x1420535a8: xor rdi, rsi
    rdi = v9195;

    // 0x1420535af: mov rcx, rdi
    rcx = v9208;

    // 0x1420535b6: mov rdx, rdi
    rdx = v9208;

    // 0x1420535ca: mov r10, rax
    r10 = v9197;

    // 0x1420535cd: mov r11, rax
    r11 = v9197;

    // 0x1420535d0: xor r10, r8
    r10 = v9237;

    // 0x1420535d7: mov rcx, r10
    rcx = v9250;

    // 0x1420535de: mov rax, r10
    rax = v9250;

    // 0x142053606: mov r8, rcx
    r8 = v9310;

    // 0x14205361a: mov rsi, r11
    rsi = v9241;

    // 0x14205361d: xor rsi, rdx
    rsi = v9330;

    // 0x142053624: mov rcx, rsi
    rcx = v9341;

    // 0x14205362b: mov rdi, rsi
    rdi = v9341;

    // 0x142053653: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7211;

    // 0x142053657: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7591;

    // 0x14205366e: imul r12, rcx
    r12 = v9432;

    // 0x142053672: mov rcx, r8
    rcx = v9317;

    // 0x142053685: mov r8, r11
    r8 = v9241;

    // 0x14205368f: xor r8, rdi
    r8 = v9455;

    // 0x142053696: mov rcx, r8
    rcx = v9477;

    // 0x14205369d: mov r10, r8
    r10 = v9477;

    // 0x1420536ae: mov rcx, rsi
    rcx = v9410;

    // 0x1420536d7: mov r8, rdx
    r8 = v9559;

    // 0x1420536e8: mov rdi, r11
    rdi = v9241;

    // 0x1420536eb: xor rdi, rdx
    rdi = v9579;

    // 0x1420536f2: mov rcx, rdi
    rcx = v9590;

    // 0x1420536f9: mov rsi, rdi
    rsi = v9590;

    // 0x142053714: mov rax, rsi
    rax = v9630;

    // 0x14205372e: lea rax, [r12 + rsi]
    rax = v9440;

    // 0x142053750: mov rdx, r13
    rdx = v8934;

    // 0x142053753: mov r11, r13
    r11 = v8934;

    // 0x142053756: xor r11, r8
    r11 = t77;

    // 0x142053759: imul r11, r8
    r11 = t78;

    // 0x14205375d: mov rcx, r11
    rcx = v9724;

    // 0x142053760: shr rcx, 0x3c
    rcx = t79;

    // 0x142053764: mov rbx, r11
    rbx = v9724;

    // 0x142053767: shr rbx, 0x20
    rbx = t80;

    // 0x14205376b: shr rbx, cl
    rbx = t81;

    // 0x142053778: mov rax, rdx
    rax = v9713;

    // 0x14205377b: mov r10, rdx
    r10 = v9713;

    // 0x14205377e: xor rax, r13
    rax = t82;

    // 0x142053781: imul rax, r13
    rax = t83;

    // 0x142053785: mov rcx, rax
    rcx = v9766;

    // 0x142053788: shr rcx, 0x3c
    rcx = t84;

    // 0x14205378c: mov rdx, rax
    rdx = v9766;

    // 0x14205378f: shr rdx, 0x20
    rdx = t85;

    // 0x142053793: shr rdx, cl
    rdx = t86;

    // 0x142053796: xor rbx, r11
    rbx = t87;

    // 0x142053799: imul rbx, r8
    rbx = t88;

    // 0x14205379d: xor rdx, rax
    rdx = t89;

    // 0x1420537a0: imul rdx, r13
    rdx = t90;

    // 0x1420537a4: xor rbx, rdx
    rbx = t91;

    // 0x1420537b1: xor r11, rbx
    r11 = t92;

    // 0x1420537be: mov r8, r10
    r8 = v9757;

    // 0x1420537c1: xor r8, rax
    r8 = t93;

    // 0x1420537c4: imul r8, rax
    r8 = t94;

    // 0x1420537c8: mov rcx, r8
    rcx = v9844;

    // 0x1420537cb: shr rcx, 0x3c
    rcx = t95;

    // 0x1420537cf: mov r13, r8
    r13 = v9844;

    // 0x1420537d2: shr r13, 0x20
    r13 = t96;

    // 0x1420537d6: shr r13, cl
    r13 = t97;

    // 0x1420537d9: xor r13, r8
    r13 = t98;

    // 0x1420537dc: imul r13, rax
    r13 = t99;

    // 0x1420537e0: xor r13, rdx
    r13 = t100;

    // 0x1420537ed: xor rbx, r13
    rbx = t101;

    // 0x1420537fa: mov r8, r10
    r8 = v9757;

    // 0x142053801: xor r8, rax
    r8 = t102;

    // 0x142053804: imul r8, rax
    r8 = t103;

    // 0x142053808: mov rcx, r8
    rcx = v9922;

    // 0x14205380b: shr rcx, 0x3c
    rcx = t104;

    // 0x14205380f: mov r13, r8
    r13 = v9922;

    // 0x142053812: shr r13, 0x20
    r13 = t105;

    // 0x142053816: shr r13, cl
    r13 = t106;

    // 0x142053819: or rbx, r11
    rbx = t107;

    // 0x14205381c: xor r13, r8
    r13 = t108;

    // 0x14205381f: imul r13, rax
    r13 = t109;

    // 0x142053823: xor r13, rdx
    r13 = t110;

    // 0x142053830: xor rax, r13
    rax = t111;

    // 0x142053833: mov r13, qword ptr [rbp - 0x48]
    r13 = v7211;

    // 0x14205383a: mov r11, qword ptr [rbp - 0x28]
    r11 = v7679;

    // 0x14205384e: or rax, rbx
    rax = t112;

    // 0x142053866: sete cl
    rcx = t113;

    // 0x142053869: mov rbx, rcx
    rbx = v10044;

    // 0x14205387a: mov r8, r10
    r8 = v9757;

    // 0x14205387d: xor r8, rax
    r8 = t114;

    // 0x142053880: imul r8, rax
    r8 = t115;

    // 0x142053884: mov rcx, r8
    rcx = v10063;

    // 0x142053887: shr rcx, 0x3c
    rcx = t116;

    // 0x14205388b: mov r14, r8
    r14 = v10063;

    // 0x14205388e: shr r14, 0x20
    r14 = t117;

    // 0x142053892: shr r14, cl
    r14 = t118;

    // 0x1420538a7: xor r14, r8
    r14 = t119;

    // 0x1420538aa: imul r14, rax
    r14 = t120;

    // 0x1420538ae: xor r14, rdx
    r14 = t121;

    // 0x1420538b1: mov rcx, r14
    rcx = v10118;

    // 0x1420538b4: sub rcx, r9
    rcx = t122;

    // 0x1420538b7: sub rcx, r12
    rcx = t123;

    // 0x1420538ba: sub rcx, rsi
    rcx = v10135;

    // 0x1420538bd: sub rcx, rdi
    rcx = v10143;

    // 0x1420538ca: add rax, rcx
    rax = t124;

    // 0x1420538d0: mov r10, rbx
    r10 = v10169;

    // 0x1420538dd: mov r8, qword ptr [rbp - 0x40]
    r8 = v7732;

    // 0x1420538e1: xor r8, rdx
    r8 = v10178;

    // 0x1420538e8: mov rcx, r8
    rcx = v10189;

    // 0x1420538ef: mov r15, r8
    r15 = v10189;

    // 0x1420538f9: mov rbx, qword ptr [rbp - 0x58]
    rbx = v8025;

    // 0x142053912: mov rcx, r15
    rcx = v10238;

    // 0x14205391b: sub rcx, rsi
    rcx = v10266;

    // 0x142053926: sub rcx, rdi
    rcx = v10274;

    // 0x142053929: sub rcx, rax
    rcx = v10297;

    // 0x142053941: add r9, rdi
    r9 = v10331;

    // 0x142053944: add r9, rax
    r9 = v10339;

    // 0x14205394b: add r9, rdx
    r9 = v10347;

    // 0x14205395b: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v8895;

    // 0x142053962: sub rdx, rax
    rdx = t125;

    // 0x14205396f: add rcx, rdx
    rcx = t126;

    // 0x142053972: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9412;

    // 0x142053976: or rdx, qword ptr [rbp - 0x18]
    rdx = v10396;

    // 0x14205397e: mov r15, qword ptr [rbp - 0x38]
    r15 = v9112;

    // 0x142053982: or r15, qword ptr [rbp - 0x60]
    r15 = v7538;

    // 0x142053989: mov rsi, r15
    rsi = v10425;

    // 0x14205398c: imul rsi, rcx
    rsi = v10388;

    // 0x1420539a0: sub rdx, rsi
    rdx = t127;

    // 0x1420539ad: add r12, rdx
    r12 = t128;

    // 0x1420539b0: sub rcx, rsi
    rcx = t129;

    // 0x1420539b3: add rsi, rax
    rsi = t130;

    // 0x1420539b6: mov r8, r10
    r8 = v10176;

    // 0x1420539b9: or r8, qword ptr [rbp - 0x10]
    r8 = v9998;

    // 0x1420539c1: sub rcx, r12
    rcx = v10473;

    // 0x1420539c4: add rsi, r12
    rsi = v10481;

    // 0x1420539d1: add rdx, rsi
    rdx = t131;

    // 0x1420539d8: add rdx, rcx
    rdx = v10520;

    // 0x1420539e5: mov r11, r13
    r11 = v9985;

    // 0x1420539eb: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v8908;

    // 0x1420539f2: sub rsi, rcx
    rsi = t132;

    // 0x1420539ff: add rax, rsi
    rax = t133;

    // 0x142053a02: mov r12, r15
    r12 = v10425;

    // 0x142053a05: imul r12, rax
    r12 = v10563;

    // 0x142053a19: sub rsi, r12
    rsi = t134;

    // 0x142053a26: add r13, rsi
    r13 = t135;

    // 0x142053a29: sub rax, r12
    rax = t136;

    // 0x142053a2c: add r12, rcx
    r12 = t137;

    // 0x142053a33: sub rax, r13
    rax = v10612;

    // 0x142053a36: add r12, r13
    r12 = v10620;

    // 0x142053a43: add rsi, r12
    rsi = t138;

    // 0x142053a4e: add rsi, rax
    rsi = v10650;

    // 0x142053a51: mov rcx, qword ptr [rbp - 0x90]
    rcx = v9535;

    // 0x142053a5f: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v8921;

    // 0x142053a66: mov r10, qword ptr [rbp - 0x70]
    r10 = v10094;

    // 0x142053a6a: sub rdi, r10
    rdi = v10690;

    // 0x142053a6d: or r8, rbx
    r8 = v10220;

    // 0x142053a8f: mov r11, qword ptr [rbp - 0x108]
    r11 = v8581;

    // 0x142053ab0: mov r9, qword ptr [rbp - 0x50]
    r9 = v7148;

    // 0x142053abf: setne dl
    rdx = t139;

    // 0x142053ac2: or dl, bl
    rdx = t139;

    // 0x142053ac4: and dl, r12b
    rdx = t140;

    // 0x142053aca: or rdx, r8
    rdx = v10702;

    // 0x142053ad1: add rdi, r10
    rdi = v10692;

    // 0x142053ad8: mov sil, byte ptr [rbp - 3]
    rsi = t141;

    // 0x142053adf: mov bl, byte ptr [rbp - 2]
    rbx = t142;

    // 0x142053ae2: or bl, sil
    rbx = t143;

    // 0x142053ae5: and bl, al
    rbx = t144;

    // 0x142053ae7: movzx eax, bl
    rax = t145;

    // 0x142053aea: and eax, r15d
    rax = t146;

    // 0x142053aed: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v8936;

    // 0x142053af4: mov r8, qword ptr [rbp - 0x80]
    r8 = v9757;

    // 0x142053af8: sub rsi, r8
    rsi = t147;

    // 0x142053afb: mov r15, qword ptr [rbp - 0x58]
    r15 = v10220;

    // 0x142053aff: or eax, r15d
    rax = t146;

    // 0x142053b02: imul rsi, rax
    rsi = t148;

    // 0x142053b06: add rsi, r8
    rsi = t149;

    // 0x142053b09: mov rdi, rsi
    rdi = v10902;

    // 0x142053b0c: mov rsi, r8
    rsi = v10879;

    // 0x142053b0f: mov r8, qword ptr [rbp - 0x88]
    r8 = v10031;

    // 0x142053b16: sub rsi, r8
    rsi = v10912;

    // 0x142053b1d: add rsi, r8
    rsi = v10914;

    // 0x142053b2e: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v8962;

    // 0x142053b35: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v9053;

    // 0x142053b3c: sub rsi, rdi
    rsi = v10958;

    // 0x142053b43: add rsi, rdi
    rsi = v10960;

    // 0x142053b4d: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v8975;

    // 0x142053b54: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v9241;

    // 0x142053b5b: sub rsi, rdi
    rsi = v10993;

    // 0x142053b62: add rsi, rdi
    rsi = v10995;

    // 0x142053b6c: mov rdx, qword ptr [rbp - 0x100]
    rdx = v8949;

    // 0x142053b73: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v8988;

    // 0x142053b7a: sub rsi, rdx
    rsi = t150;

    // 0x142053b7d: imul rsi, rax
    rsi = t151;

    // 0x142053b81: add rsi, rdx
    rsi = t152;

    // 0x142053b95: mov rsi, qword ptr [rbp - 0x30]
    rsi = v8882;

    // 0x142053ba3: mov r8, qword ptr [rbp - 0x60]
    r8 = v7538;

    // 0x142053ba7: imul rax, r8
    rax = v11075;

    // 0x142053bbb: mov r10, qword ptr [rbp - 0x20]
    r10 = v10398;

    // 0x142053bbf: imul rdx, r10
    rdx = v11099;

    // 0x142053bc3: mov rcx, rsi
    rcx = v11065;

    // 0x142053bc6: mov r11, rsi
    r11 = v11065;

    // 0x142053bcc: add r14, rcx
    r14 = t153;

    // 0x142053bcf: sub r14, rdx
    r14 = t154;

    // 0x142053bdc: add rsi, r14
    rsi = t155;

    // 0x142053be3: mov rbx, qword ptr [rbp - 0x68]
    rbx = v10176;

    // 0x142053bee: sub rcx, rsi
    rcx = v11165;

    // 0x142053c01: add rdx, rsi
    rdx = v11191;

    // 0x142053c15: add rax, rdi
    rax = v11217;

    // 0x142053c2d: mov rcx, qword ptr [rbp - 0x118]
    rcx = v8796;

    // 0x142053c3a: mov rdx, rcx
    rdx = v11251;

    // 0x142053c57: imul rcx, r10
    rcx = v11271;

    // 0x142053c5b: mov rdi, r10
    rdi = v11107;

    // 0x142053c7e: mov r10, qword ptr [rbp - 0x120]
    r10 = v8152;

    // 0x142053c95: add rcx, rax
    rcx = v11340;

    // 0x142053ca9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9112;

    // 0x142053cc9: lea rcx, [rdx + r11]
    rcx = v11381;

    // 0x142053ccd: imul rcx, r8
    rcx = v11383;

    // 0x142053ce1: imul rsi, rdi
    rsi = v11399;

    // 0x142053cfa: sub rdx, rdi
    rdx = v11411;

    // 0x142053d0e: sub rdx, r8
    rdx = v11433;

    // 0x142053d18: add rax, r10
    rax = v11328;

    // 0x142053d21: add rax, rdi
    rax = v11491;

    // 0x142053d24: add rax, r8
    rax = v11499;

    // 0x142053d27: add rax, rdx
    rax = v11507;

    // 0x142053d3b: mov r12, r9
    r12 = v10757;

    // 0x142053d45: pop rbp
    rbp = v7158;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v11295;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v11348;

    // 0x14038d65a: mov rsp, r12
    rsp = v11541;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t156;
    zmm0 = t157;
    zmm0 = t158;
    zmm0 = t159;
    zmm0 = t160;
    zmm0 = t161;
    zmm0 = t162;

    // 0x14038d691: mov r12, rsp
    r12 = v12360;

    // 0x140c8ff97: mov rbp, rsp
    rbp = v12452;

    // 0x140c8ffb5: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v12413;

    // 0x140c8ffee: mov rdx, rsi
    rdx = v12520;

    // 0x140c8fff1: xor rdx, rax
    rdx = v12522;

    // 0x140c8fff8: mov rcx, rdx
    rcx = v12533;

    // 0x140c8ffff: mov rbx, rdx
    rbx = v12533;

    // 0x140c90006: shr rbx, cl
    rbx = v12548;

    // 0x140c9001d: mov rdx, rsi
    rdx = v12520;

    // 0x140c90020: xor rdx, rax
    rdx = v12581;

    // 0x140c90027: mov rcx, rdx
    rcx = v12592;

    // 0x140c9002e: mov r10, rdx
    r10 = v12592;

    // 0x140c90059: mov r10, rsi
    r10 = v12520;

    // 0x140c9005c: xor r10, rax
    r10 = v12648;

    // 0x140c90063: mov rcx, r10
    rcx = v12659;

    // 0x140c9006a: mov r11, r10
    r11 = v12659;

    // 0x140c9008d: or rcx, rdx
    rcx = v12641;

    // 0x140c9009d: mov r10, rsi
    r10 = v12520;

    // 0x140c900a0: xor r10, rdx
    r10 = v12731;

    // 0x140c900a7: mov rcx, r10
    rcx = v12742;

    // 0x140c900ae: mov r11, r10
    r11 = v12742;

    // 0x140c900d9: imul r9, rcx
    r9 = v12562;

    // 0x140c900dd: mov r13, rcx
    r13 = v12803;

    // 0x140c90125: mov rax, r14
    rax = v12489;

    // 0x140c90140: mov r10, rdi
    r10 = v12493;

    // 0x140c9014c: imul r8, rcx
    r8 = v12912;

    // 0x140c901a3: mov rdi, rcx
    rdi = v13023;

    // 0x140c901a6: mov r14, rcx
    r14 = v13023;

    // 0x140c901a9: xor rdi, r8
    rdi = v13025;

    // 0x140c901b0: mov rcx, rdi
    rcx = v13038;

    // 0x140c901b7: mov r9, rdi
    r9 = v13038;

    // 0x140c901ce: mov r11, r14
    r11 = v13029;

    // 0x140c901d1: xor r11, r10
    r11 = v13074;

    // 0x140c901d8: mov rcx, r11
    rcx = v13085;

    // 0x140c901df: mov rdi, r11
    rdi = v13085;

    // 0x140c90201: mov r11, r14
    r11 = v13029;

    // 0x140c90204: mov r15, r14
    r15 = v13029;

    // 0x140c90207: xor r11, r10
    r11 = v13136;

    // 0x140c9020e: mov rcx, r11
    rcx = v13149;

    // 0x140c90215: mov r14, r11
    r14 = v13149;

    // 0x140c9024d: mov r11, r15
    r11 = v13140;

    // 0x140c90257: xor r11, r9
    r11 = v13215;

    // 0x140c9025e: mov rcx, r11
    rcx = v13237;

    // 0x140c90265: mov r14, r11
    r14 = v13237;

    // 0x140c9029a: mov r11, r15
    r11 = v13140;

    // 0x140c9029d: xor r11, r10
    r11 = v13309;

    // 0x140c902a4: mov rcx, r11
    rcx = v13320;

    // 0x140c902ab: mov r14, r11
    r14 = v13320;

    // 0x140c902e9: sub r11, rcx
    r11 = v13401;

    // 0x140c902ec: mov r10, rcx
    r10 = v13388;

    // 0x140c902f9: xor rsi, r8
    rsi = v13413;

    // 0x140c90300: mov rcx, rsi
    rcx = v13422;

    // 0x140c90307: mov r9, rsi
    r9 = v13422;

    // 0x140c90311: imul r11, rdi
    r11 = v13403;

    // 0x140c90326: sub r9, r10
    r9 = v13484;

    // 0x140c90329: mov rbx, r10
    rbx = v13411;

    // 0x140c9033d: mov r14, rcx
    r14 = v13514;

    // 0x140c90351: mov rdx, qword ptr [rbp - 0x40]
    rdx = v12476;

    // 0x140c90355: mov r8, rdx
    r8 = v13537;

    // 0x140c90358: xor r8, rdi
    r8 = v13535;

    // 0x140c9035f: mov rcx, r8
    rcx = v13548;

    // 0x140c90366: mov rsi, r8
    rsi = v13548;

    // 0x140c9037a: mov r10, rdx
    r10 = v13537;

    // 0x140c9037d: mov r15, rdx
    r15 = v13537;

    // 0x140c90380: xor r10, r9
    r10 = v13577;

    // 0x140c90387: mov rcx, r10
    rcx = v13590;

    // 0x140c9038e: mov rdx, r10
    rdx = v13590;

    // 0x140c903b6: mov r10, rcx
    r10 = v13650;

    // 0x140c903ca: mov rdi, r15
    rdi = v13581;

    // 0x140c903cd: xor rdi, rsi
    rdi = v13670;

    // 0x140c903d4: mov rcx, rdi
    rcx = v13681;

    // 0x140c903db: mov r8, rdi
    r8 = v13681;

    // 0x140c903fc: mov rsi, rcx
    rsi = v13730;

    // 0x140c90406: mov r12, rax
    r12 = v12875;

    // 0x140c90412: mov rdi, r14
    rdi = v13522;

    // 0x140c90418: imul rdi, r13
    rdi = v13767;

    // 0x140c9042d: lea r9, [rbx + r11]
    r9 = v13451;

    // 0x140c9043e: sub rdi, r9
    rdi = v13811;

    // 0x140c90448: imul rdi, rax
    rdi = v13813;

    // 0x140c9044c: mov r13, rdi
    r13 = v13834;

    // 0x140c9044f: mov rcx, r10
    rcx = v13657;

    // 0x140c90462: mov rdi, r15
    rdi = v13581;

    // 0x140c90465: xor rdi, rsi
    rdi = v13851;

    // 0x140c9046c: mov rcx, rdi
    rcx = v13862;

    // 0x140c90473: mov r8, rdi
    r8 = v13862;

    // 0x140c904a3: mov r8, rax
    r8 = v13943;

    // 0x140c904b0: mov rsi, r15
    rsi = v13581;

    // 0x140c904b3: xor rsi, rax
    rsi = v13947;

    // 0x140c904ba: mov rcx, rsi
    rcx = v13958;

    // 0x140c904c1: mov rdi, rsi
    rdi = v13958;

    // 0x140c904c8: shr rdi, cl
    rdi = v13973;

    // 0x140c904e6: sub rdi, r9
    rdi = v14018;

    // 0x140c90504: mov rcx, rax
    rcx = v14073;

    // 0x140c90517: mov r8, r12
    r8 = v13750;

    // 0x140c90527: lea rax, [r13 + rcx]
    rax = v13838;

    // 0x140c90533: add rax, r9
    rax = v14124;

    // 0x140c90543: mov r9, rcx
    r9 = v14147;

    // 0x140c90546: mov rbx, qword ptr [rbp - 0x38]
    rbx = v12369;

    // 0x140c9054a: mov r13, qword ptr [rbx + 0x30]
    r13 = v10673;

    // 0x140c90558: mov rsi, r13
    rsi = v14159;

    // 0x140c9055b: xor rsi, rdx
    rsi = t163;

    // 0x140c9055e: imul rsi, rdx
    rsi = t164;

    // 0x140c90562: mov rcx, rsi
    rcx = v14172;

    // 0x140c90565: shr rcx, 0x3c
    rcx = t165;

    // 0x140c90569: mov rax, rsi
    rax = v14172;

    // 0x140c9056c: shr rax, 0x20
    rax = t166;

    // 0x140c90570: shr rax, cl
    rax = t167;

    // 0x140c9057d: mov r14, r13
    r14 = v14159;

    // 0x140c90580: xor r14, rdi
    r14 = t168;

    // 0x140c90583: imul r14, rdi
    r14 = t169;

    // 0x140c90587: mov rcx, r14
    rcx = v14212;

    // 0x140c9058a: shr rcx, 0x3c
    rcx = t170;

    // 0x140c9058e: mov r12, r14
    r12 = v14212;

    // 0x140c90591: shr r12, 0x20
    r12 = t171;

    // 0x140c90595: shr r12, cl
    r12 = t172;

    // 0x140c90598: xor rax, rsi
    rax = t173;

    // 0x140c9059b: imul rax, rdx
    rax = t174;

    // 0x140c9059f: xor r12, r14
    r12 = t175;

    // 0x140c905a2: imul r12, rdi
    r12 = t176;

    // 0x140c905a6: xor r12, rax
    r12 = t177;

    // 0x140c905b3: xor rdx, r12
    rdx = t178;

    // 0x140c905c0: mov rdi, r13
    rdi = v14159;

    // 0x140c905c3: xor rdi, rsi
    rdi = t179;

    // 0x140c905c6: imul rdi, rsi
    rdi = t180;

    // 0x140c905ca: mov rcx, rdi
    rcx = v14290;

    // 0x140c905cd: shr rcx, 0x3c
    rcx = t181;

    // 0x140c905d1: mov r14, rdi
    r14 = v14290;

    // 0x140c905d4: shr r14, 0x20
    r14 = t182;

    // 0x140c905d8: shr r14, cl
    r14 = t183;

    // 0x140c905db: xor r14, rdi
    r14 = t184;

    // 0x140c905de: imul r14, rsi
    r14 = t185;

    // 0x140c905e2: xor r14, rax
    r14 = t186;

    // 0x140c905ef: xor rsi, r14
    rsi = t187;

    // 0x140c905fc: mov r14, r13
    r14 = v14159;

    // 0x140c905ff: xor r14, rdi
    r14 = t188;

    // 0x140c90602: imul r14, rdi
    r14 = t189;

    // 0x140c90606: mov rcx, r14
    rcx = v14357;

    // 0x140c90609: shr rcx, 0x3c
    rcx = t190;

    // 0x140c9060d: mov r12, r14
    r12 = v14357;

    // 0x140c90610: shr r12, 0x20
    r12 = t191;

    // 0x140c90614: shr r12, cl
    r12 = t192;

    // 0x140c90617: or rsi, rdx
    rsi = t193;

    // 0x140c9061a: xor r12, r14
    r12 = t194;

    // 0x140c9061d: imul r12, rdi
    r12 = t195;

    // 0x140c90621: xor r12, rax
    r12 = t196;

    // 0x140c9062e: xor rcx, r12
    rcx = t197;

    // 0x140c9064c: or rcx, rsi
    rcx = t198;

    // 0x140c9064f: sete r9b
    r9 = t199;

    // 0x140c9065d: xor r13, r8
    r13 = t200;

    // 0x140c90660: imul r13, r8
    r13 = t201;

    // 0x140c90664: mov rcx, r13
    rcx = v14484;

    // 0x140c90667: shr rcx, 0x3c
    rcx = t202;

    // 0x140c9066b: mov r10, r13
    r10 = v14484;

    // 0x140c9066e: shr r10, 0x20
    r10 = t203;

    // 0x140c90672: shr r10, cl
    r10 = t204;

    // 0x140c90675: mov rcx, qword ptr [rbx]
    rcx = v12392;

    // 0x140c9067f: mov rdx, qword ptr [rbx + 8]
    rdx = v10532;

    // 0x140c90687: mov rdx, qword ptr [rbx + 0x100]
    rdx = v2055;

    // 0x140c906a0: mov r14, qword ptr [rbx + 0x170]
    r14 = v11044;

    // 0x140c906c3: mov r15, qword ptr [rbp - 0x20]
    r15 = v12966;

    // 0x140c906c7: mov r14, qword ptr [rbp - 0x18]
    r14 = v13004;

    // 0x140c906d2: xor r10, r13
    r10 = t205;

    // 0x140c906d5: imul r10, r8
    r10 = t206;

    // 0x140c906d9: xor r10, rax
    r10 = t207;

    // 0x140c906dc: mov rax, r10
    rax = v14626;

    // 0x140c906df: sub rax, qword ptr [rbp - 0x88]
    rax = v14633;

    // 0x140c906e6: sub rax, qword ptr [rbp - 0x98]
    rax = t208;

    // 0x140c906ed: sub rax, qword ptr [rbp - 0x28]
    rax = v14643;

    // 0x140c906f1: mov rdx, qword ptr [rbp - 0x68]
    rdx = v14444;

    // 0x140c906f5: sub rax, rdx
    rax = v14651;

    // 0x140c90702: add r8, rax
    r8 = t209;

    // 0x140c90705: mov rax, qword ptr [rbp - 0x58]
    rax = v13411;

    // 0x140c90709: add rax, rcx
    rax = v14513;

    // 0x140c90721: add r11, rdx
    r11 = v14716;

    // 0x140c90735: mov rcx, r9
    rcx = v14608;

    // 0x140c9073c: add rax, r8
    rax = v14734;

    // 0x140c90743: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v13140;

    // 0x140c90776: mov r8, r15
    r8 = v14802;

    // 0x140c90779: xor r8, rsi
    r8 = v14810;

    // 0x140c9077c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v14526;

    // 0x140c90780: sub rdx, r8
    rdx = t210;

    // 0x140c90792: mov r9, rbx
    r9 = v14840;

    // 0x140c90795: or r9, qword ptr [rbp - 0x60]
    r9 = v13821;

    // 0x140c90799: mov r14, qword ptr [rbp - 0x78]
    r14 = v14431;

    // 0x140c9079d: or r9, r14
    r9 = v14849;

    // 0x140c907a0: or r9, rcx
    r9 = v14858;

    // 0x140c907a3: or r9, qword ptr [rbp - 0x50]
    r9 = v14865;

    // 0x140c907ab: imul rdx, r9
    rdx = v14821;

    // 0x140c907af: add rdx, r8
    rdx = t211;

    // 0x140c907b6: mov r11, rdi
    r11 = v14778;

    // 0x140c907c9: or r11, rax
    r11 = v14784;

    // 0x140c907cc: mov rcx, qword ptr [rbp - 0x40]
    rcx = v12476;

    // 0x140c907e0: imul rax, r9
    rax = v14960;

    // 0x140c907e7: mov r13, qword ptr [rbp - 0xc0]
    r13 = v13925;

    // 0x140c907f8: imul rdi, r9
    rdi = v14989;

    // 0x140c907ff: mov rdx, qword ptr [rbp - 0x90]
    rdx = v14539;

    // 0x140c90806: mov rsi, qword ptr [rbp - 0x80]
    rsi = v14578;

    // 0x140c9080a: sub rdx, rsi
    rdx = v15009;

    // 0x140c9080d: or r14, qword ptr [rbp - 0x20]
    r14 = v14608;

    // 0x140c90822: mov r12, qword ptr [rbp - 0x38]
    r12 = v12369;

    // 0x140c90826: mov r13, qword ptr [rbp - 0x18]
    r13 = v14759;

    // 0x140c9082e: mov r13, qword ptr [rbp - 0x10]
    r13 = v14890;

    // 0x140c90852: or rax, r14
    rax = v15021;

    // 0x140c90859: add rax, rsi
    rax = v15011;

    // 0x140c90864: mov rax, qword ptr [rbp - 0x70]
    rax = v14552;

    // 0x140c9086b: imul rax, r9
    rax = v15146;

    // 0x140c9087a: mov rax, qword ptr [rbp - 0xb0]
    rax = v14565;

    // 0x140c90881: sub rax, r11
    rax = t212;

    // 0x140c90884: imul rax, r9
    rax = v15179;

    // 0x140c90888: add rax, r11
    rax = t213;

    // 0x140c908a1: sub rax, qword ptr [rbp - 0x58]
    rax = v15212;

    // 0x140c908a5: mov rdx, qword ptr [rbp - 0x48]
    rdx = v13455;

    // 0x140c908a9: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v13514;

    // 0x140c908b4: mov r8, qword ptr [rbp - 0xa8]
    r8 = v14513;

    // 0x140c908bb: sub rax, rdi
    rax = v15219;

    // 0x140c908ce: add rdi, qword ptr [rbp - 0x28]
    rdi = v14681;

    // 0x140c908e3: add rax, rcx
    rax = v15273;

    // 0x140c908f8: add rax, r10
    rax = t214;

    // 0x140c90900: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v12945;

    // 0x140c90917: add rcx, rax
    rcx = v15330;

    // 0x140c90922: or rbx, rdx
    rbx = v15227;

    // 0x140c90936: imul rsi, rbx
    rsi = v15366;

    // 0x140c9093a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v13989;

    // 0x140c9093e: or rdx, qword ptr [rbp - 0x60]
    rdx = v13821;

    // 0x140c9094c: imul rax, rbx
    rax = v15387;

    // 0x140c9095d: imul rcx, rdx
    rcx = v15395;

    // 0x140c90975: mov rax, rsi
    rax = v15374;

    // 0x140c9097e: add rax, rdx
    rax = v15439;

    // 0x140c90981: mov rcx, rax
    rcx = v15447;

    // 0x140c9099c: pop rbp
    rbp = v11551;

    // 0x1404003fb: mov rsp, r12
    rsp = v15046;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v15061;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10673;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = 0x0;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v15001;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10910;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14972;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v15125;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v15158;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v15191;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14040040b: ret
    rsp = 0x7fff001ff080;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t215;
    *(uint8_t*)0x7fff001fee4e = t216;
    *(uint8_t*)0x7fff001fee4d = t217;
    *(uint8_t*)0x7fff001fee4c = t218;
    *(uint8_t*)0x7fff001fee4b = t219;
    *(uint8_t*)0x7fff001fee4a = t220;
    *(uint8_t*)0x7fff001fee49 = t221;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t222;
    *(uint8_t*)0x7fff001fee76 = t223;
    *(uint8_t*)0x7fff001fee75 = t224;
    *(uint8_t*)0x7fff001fee74 = t225;
    *(uint8_t*)0x7fff001fee73 = t226;
    *(uint8_t*)0x7fff001fee72 = t227;
    *(uint8_t*)0x7fff001fee71 = t228;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t229;
    *(uint8_t*)0x7fff001fee96 = t230;
    *(uint8_t*)0x7fff001fee95 = t231;
    *(uint8_t*)0x7fff001fee94 = t232;
    *(uint8_t*)0x7fff001fee93 = t233;
    *(uint8_t*)0x7fff001fee92 = t234;
    *(uint8_t*)0x7fff001fee91 = t235;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t236;
    *(uint8_t*)0x7fff001feece = t237;
    *(uint8_t*)0x7fff001feecd = t238;
    *(uint8_t*)0x7fff001feecc = t239;
    *(uint8_t*)0x7fff001feecb = t240;
    *(uint8_t*)0x7fff001feeca = t241;
    *(uint8_t*)0x7fff001feec9 = t242;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t243;
    *(uint8_t*)0x7fff001fee26 = t244;
    *(uint8_t*)0x7fff001fee25 = t245;
    *(uint8_t*)0x7fff001fee24 = t246;
    *(uint8_t*)0x7fff001fee23 = t247;
    *(uint8_t*)0x7fff001fee22 = t248;
    *(uint8_t*)0x7fff001fee21 = t249;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t250;
    *(uint8_t*)0x7fff001fef2e = t251;
    *(uint8_t*)0x7fff001fef2d = t252;
    *(uint8_t*)0x7fff001fef2c = t253;
    *(uint8_t*)0x7fff001fef2b = t254;
    *(uint8_t*)0x7fff001fef2a = t255;
    *(uint8_t*)0x7fff001fef29 = t256;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t257;
    *(uint8_t*)0x7fff001fef3e = t258;
    *(uint8_t*)0x7fff001fef3d = t259;
    *(uint8_t*)0x7fff001fef3c = t260;
    *(uint8_t*)0x7fff001fef3b = t261;
    *(uint8_t*)0x7fff001fef3a = t262;
    *(uint8_t*)0x7fff001fef39 = t263;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t264;
    *(uint8_t*)0x7fff001fef46 = t265;
    *(uint8_t*)0x7fff001fef45 = t266;
    *(uint8_t*)0x7fff001fef44 = t267;
    *(uint8_t*)0x7fff001fef43 = t268;
    *(uint8_t*)0x7fff001fef42 = t269;
    *(uint8_t*)0x7fff001fef41 = t270;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t271;
    *(uint8_t*)0x7fff001fef66 = t272;
    *(uint8_t*)0x7fff001fef65 = t273;
    *(uint8_t*)0x7fff001fef64 = t274;
    *(uint8_t*)0x7fff001fef63 = t275;
    *(uint8_t*)0x7fff001fef62 = t276;
    *(uint8_t*)0x7fff001fef61 = t277;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t278;
    *(uint8_t*)0x7fff001fef96 = t279;
    *(uint8_t*)0x7fff001fef95 = t280;
    *(uint8_t*)0x7fff001fef94 = t281;
    *(uint8_t*)0x7fff001fef93 = t282;
    *(uint8_t*)0x7fff001fef92 = t283;
    *(uint8_t*)0x7fff001fef91 = t284;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t285;
    *(uint8_t*)0x7fff001fef9e = t286;
    *(uint8_t*)0x7fff001fef9d = t287;
    *(uint8_t*)0x7fff001fef9c = t288;
    *(uint8_t*)0x7fff001fef9b = t289;
    *(uint8_t*)0x7fff001fef9a = t290;
    *(uint8_t*)0x7fff001fef99 = t291;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t292;
    *(uint8_t*)0x7fff001fefb6 = t293;
    *(uint8_t*)0x7fff001fefb5 = t294;
    *(uint8_t*)0x7fff001fefb4 = t295;
    *(uint8_t*)0x7fff001fefb3 = t296;
    *(uint8_t*)0x7fff001fefb2 = t297;
    *(uint8_t*)0x7fff001fefb1 = t298;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403e59e2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400c1977: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400c1988: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142052ebd: push rbp
    *(uint8_t*)0x7fff001fee37 = t271;
    *(uint8_t*)0x7fff001fee36 = t272;
    *(uint8_t*)0x7fff001fee35 = t273;
    *(uint8_t*)0x7fff001fee34 = t274;
    *(uint8_t*)0x7fff001fee33 = t275;
    *(uint8_t*)0x7fff001fee32 = t276;
    *(uint8_t*)0x7fff001fee31 = t277;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142052ed0: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x142052edc: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x142052faa: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2948;

    // 0x142052fff: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14205300c: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3145;

    // 0x14205301e: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe94e784d670f4db5;

    // 0x142053031: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe94e784d670f4db6;

    // 0x142053037: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3198;

    // 0x14205304c: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3220;

    // 0x14205306e: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc9c292f286e33c5f;

    // 0x142053081: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc9c292f286e33c60;

    // 0x142053087: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3286;

    // 0x1420530b2: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x142053121: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3339;

    // 0x14205314a: mov qword ptr [rbp - 0x110], r13
    *(uint64_t*)0x7fff001fed20 = v3437;

    // 0x14205319c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420531a9: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3632;

    // 0x1420531e0: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3720;

    // 0x14205320c: mov qword ptr [rbp - 0x120], rdi
    *(uint64_t*)0x7fff001fed10 = v3759;

    // 0x14205326f: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v2818;

    // 0x142053378: mov qword ptr [rbp - 0x108], r10
    *(uint64_t*)0x7fff001fed28 = v4188;

    // 0x14205342d: mov qword ptr [rbp - 0x118], r10
    *(uint64_t*)0x7fff001fed18 = v4403;

    // 0x142053475: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v4489;

    // 0x14205347d: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t299;
    *(uint8_t*)0x7fff001fed86 = t300;
    *(uint8_t*)0x7fff001fed85 = t301;
    *(uint8_t*)0x7fff001fed84 = t302;
    *(uint8_t*)0x7fff001fed83 = t303;
    *(uint8_t*)0x7fff001fed82 = t304;
    *(uint8_t*)0x7fff001fed81 = t305;
    *(uint64_t*)0x7fff001fed80 = v4502;

    // 0x142053488: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t306;
    *(uint8_t*)0x7fff001fed7e = t307;
    *(uint8_t*)0x7fff001fed7d = t308;
    *(uint8_t*)0x7fff001fed7c = t309;
    *(uint8_t*)0x7fff001fed7b = t310;
    *(uint8_t*)0x7fff001fed7a = t311;
    *(uint8_t*)0x7fff001fed79 = t312;
    *(uint64_t*)0x7fff001fed78 = v4515;

    // 0x142053493: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t313;
    *(uint8_t*)0x7fff001fed6e = t314;
    *(uint8_t*)0x7fff001fed6d = t315;
    *(uint8_t*)0x7fff001fed6c = t316;
    *(uint8_t*)0x7fff001fed6b = t317;
    *(uint8_t*)0x7fff001fed6a = t318;
    *(uint8_t*)0x7fff001fed69 = t319;
    *(uint64_t*)0x7fff001fed68 = v4528;

    // 0x1420534a8: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t320;
    *(uint8_t*)0x7fff001fed56 = t321;
    *(uint8_t*)0x7fff001fed55 = t322;
    *(uint8_t*)0x7fff001fed54 = t323;
    *(uint8_t*)0x7fff001fed53 = t324;
    *(uint8_t*)0x7fff001fed52 = t325;
    *(uint8_t*)0x7fff001fed51 = t326;
    *(uint64_t*)0x7fff001fed50 = v4543;

    // 0x1420534b6: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t327;
    *(uint8_t*)0x7fff001fed36 = t328;
    *(uint8_t*)0x7fff001fed35 = t329;
    *(uint8_t*)0x7fff001fed34 = t330;
    *(uint8_t*)0x7fff001fed33 = t331;
    *(uint8_t*)0x7fff001fed32 = t332;
    *(uint8_t*)0x7fff001fed31 = t333;
    *(uint64_t*)0x7fff001fed30 = v4556;

    // 0x1420534c4: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t334;
    *(uint8_t*)0x7fff001fed4e = t335;
    *(uint8_t*)0x7fff001fed4d = t336;
    *(uint8_t*)0x7fff001fed4c = t337;
    *(uint8_t*)0x7fff001fed4b = t338;
    *(uint8_t*)0x7fff001fed4a = t339;
    *(uint8_t*)0x7fff001fed49 = t340;
    *(uint64_t*)0x7fff001fed48 = v4569;

    // 0x1420534d2: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t341;
    *(uint8_t*)0x7fff001fed46 = t342;
    *(uint8_t*)0x7fff001fed45 = t343;
    *(uint8_t*)0x7fff001fed44 = t344;
    *(uint8_t*)0x7fff001fed43 = t345;
    *(uint8_t*)0x7fff001fed42 = t346;
    *(uint8_t*)0x7fff001fed41 = t347;
    *(uint64_t*)0x7fff001fed40 = v4582;

    // 0x1420534e0: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t348;
    *(uint8_t*)0x7fff001fed3e = t349;
    *(uint8_t*)0x7fff001fed3d = t350;
    *(uint8_t*)0x7fff001fed3c = t351;
    *(uint8_t*)0x7fff001fed3b = t352;
    *(uint8_t*)0x7fff001fed3a = t353;
    *(uint8_t*)0x7fff001fed39 = t354;
    *(uint64_t*)0x7fff001fed38 = v4595;

    // 0x1420534f5: mov qword ptr [rcx + r10], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0xf;
    *(uint8_t*)0x7fff001fed09 = 0x85;
    *(uint64_t*)0x7fff001fed08 = v3867;

    // 0x142053510: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb48aa5cc5a98ec39;

    // 0x142053521: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v4660;

    // 0x142053563: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v4719;

    // 0x142053572: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v4748;

    // 0x142053609: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4917;

    // 0x14205364c: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v4997;

    // 0x14205365d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5019;

    // 0x142053688: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v4848;

    // 0x1420536c3: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v5142;

    // 0x1420536da: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5166;

    // 0x14205370d: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v5237;

    // 0x142053732: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v5287;

    // 0x1420537fd: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t355;
    *(uint8_t*)0x7fff001fedb6 = t356;
    *(uint8_t*)0x7fff001fedb5 = t357;
    *(uint8_t*)0x7fff001fedb4 = t358;
    *(uint8_t*)0x7fff001fedb3 = t359;
    *(uint8_t*)0x7fff001fedb2 = t360;
    *(uint8_t*)0x7fff001fedb1 = t361;
    *(uint64_t*)0x7fff001fedb0 = v5364;

    // 0x142053844: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5605;

    // 0x14205385f: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v5638;

    // 0x14205386c: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t362;
    *(uint8_t*)0x7fff001fee2e = t362;

    // 0x1420538a3: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v5701;

    // 0x14205390e: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v5845;

    // 0x14205391e: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v5783;

    // 0x14205397a: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6005;

    // 0x142053a46: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v5827;

    // 0x142053aac: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v6351;

    // 0x142053ab4: mov qword ptr [r9], r11
    *(uint64_t*)0x7fff001fee40 = v6351;

    // 0x142053ab7: mov qword ptr [r9 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t363;
    *(uint8_t*)0x7fff001fee4e = t364;
    *(uint8_t*)0x7fff001fee4d = t365;
    *(uint8_t*)0x7fff001fee4c = t366;
    *(uint8_t*)0x7fff001fee4b = t367;
    *(uint8_t*)0x7fff001fee4a = t368;
    *(uint8_t*)0x7fff001fee49 = t369;
    *(uint64_t*)0x7fff001fee48 = v6139;

    // 0x142053abb: mov qword ptr [r9 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t370;
    *(uint8_t*)0x7fff001fee76 = t371;
    *(uint8_t*)0x7fff001fee75 = t372;
    *(uint8_t*)0x7fff001fee74 = t373;
    *(uint8_t*)0x7fff001fee73 = t374;
    *(uint8_t*)0x7fff001fee72 = t375;
    *(uint8_t*)0x7fff001fee71 = t376;
    *(uint64_t*)0x7fff001fee70 = v6280;

    // 0x142053ad4: mov qword ptr [r9 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t377;
    *(uint8_t*)0x7fff001fee96 = t378;
    *(uint8_t*)0x7fff001fee95 = t379;
    *(uint8_t*)0x7fff001fee94 = t380;
    *(uint8_t*)0x7fff001fee93 = t381;
    *(uint8_t*)0x7fff001fee92 = t382;
    *(uint8_t*)0x7fff001fee91 = t383;
    *(uint64_t*)0x7fff001fee90 = v6428;

    // 0x142053ae7: movzx eax, bl
    *(bytes<0>*)<sym> = t384;
    *(bytes<0>*)<sym> = t385;

    // 0x142053aea: and eax, r15d
    *(bytes<0>*)<sym> = t386;

    // 0x142053b20: mov qword ptr [r9 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t387;
    *(uint8_t*)0x7fff001feece = t388;
    *(uint8_t*)0x7fff001feecd = t389;
    *(uint8_t*)0x7fff001feecc = t390;
    *(uint8_t*)0x7fff001feecb = t391;
    *(uint8_t*)0x7fff001feeca = t392;
    *(uint8_t*)0x7fff001feec9 = t393;
    *(uint64_t*)0x7fff001feec8 = v6535;

    // 0x142053b27: mov qword ptr [r9 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t394;
    *(uint8_t*)0x7fff001fef2e = t395;
    *(uint8_t*)0x7fff001fef2d = t396;
    *(uint8_t*)0x7fff001fef2c = t397;
    *(uint8_t*)0x7fff001fef2b = t398;
    *(uint8_t*)0x7fff001fef2a = t399;
    *(uint8_t*)0x7fff001fef29 = t400;
    *(uint64_t*)0x7fff001fef28 = v6517;

    // 0x142053b46: mov qword ptr [r9 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t401;
    *(uint8_t*)0x7fff001fef96 = t402;
    *(uint8_t*)0x7fff001fef95 = t403;
    *(uint8_t*)0x7fff001fef94 = t404;
    *(uint8_t*)0x7fff001fef93 = t405;
    *(uint8_t*)0x7fff001fef92 = t406;
    *(uint8_t*)0x7fff001fef91 = t407;
    *(uint64_t*)0x7fff001fef90 = v6581;

    // 0x142053b65: mov qword ptr [r9 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t408;
    *(uint8_t*)0x7fff001fef9e = t409;
    *(uint8_t*)0x7fff001fef9d = t410;
    *(uint8_t*)0x7fff001fef9c = t411;
    *(uint8_t*)0x7fff001fef9b = t412;
    *(uint8_t*)0x7fff001fef9a = t413;
    *(uint8_t*)0x7fff001fef99 = t414;
    *(uint64_t*)0x7fff001fef98 = v6616;

    // 0x142053b84: mov qword ptr [r9 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t415;
    *(uint8_t*)0x7fff001fefb6 = t416;
    *(uint8_t*)0x7fff001fefb5 = t417;
    *(uint8_t*)0x7fff001fefb4 = t418;
    *(uint8_t*)0x7fff001fefb3 = t419;
    *(uint8_t*)0x7fff001fefb2 = t420;
    *(uint8_t*)0x7fff001fefb1 = t421;
    *(uint64_t*)0x7fff001fefb0 = v6651;

    // 0x142053c18: mov qword ptr [r9 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6828;

    // 0x142053c61: mov qword ptr [r9 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6902;

    // 0x142053c98: mov qword ptr [r9 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v6955;

    // 0x142052ebd: push rbp
    *(uint8_t*)0x7fff001fee37 = t422;
    *(uint8_t*)0x7fff001fee36 = t423;
    *(uint8_t*)0x7fff001fee35 = t424;
    *(uint8_t*)0x7fff001fee34 = t425;
    *(uint8_t*)0x7fff001fee33 = t426;
    *(uint8_t*)0x7fff001fee32 = t427;
    *(uint8_t*)0x7fff001fee31 = t428;
    *(uint64_t*)0x7fff001fee30 = v7158;

    // 0x142052ed0: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7185;

    // 0x142052edc: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v7198;

    // 0x142052faa: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v7341;

    // 0x142052fff: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14205300c: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v7538;

    // 0x14205301e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x130f7580193cfe5f;

    // 0x142053031: cmp r10, rax
    *(bytes<0>*)<sym> = 0x130f7580193cfe60;

    // 0x142053037: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7591;

    // 0x14205304c: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v7613;

    // 0x14205306e: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf38390253910ed09;

    // 0x142053081: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf38390253910ed0a;

    // 0x142053087: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v7679;

    // 0x1420530b2: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v7148;

    // 0x142053121: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v7732;

    // 0x14205314a: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = 0x80;
    *(uint8_t*)0x7fff001fed26 = 0x76;
    *(uint8_t*)0x7fff001fed25 = 0xc6;
    *(uint8_t*)0x7fff001fed24 = 0xf8;
    *(uint8_t*)0x7fff001fed23 = 0x2a;
    *(uint8_t*)0x7fff001fed22 = 0x69;
    *(uint8_t*)0x7fff001fed21 = 0x4f;
    *(uint64_t*)0x7fff001fed20 = v7830;

    // 0x14205319c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420531a9: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v8025;

    // 0x1420531e0: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v8113;

    // 0x14205320c: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v8152;

    // 0x14205326f: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v7211;

    // 0x142053378: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0xa7;
    *(uint8_t*)0x7fff001fed2e = 0x96;
    *(uint8_t*)0x7fff001fed2d = 0x70;
    *(uint8_t*)0x7fff001fed2c = 0x5b;
    *(uint8_t*)0x7fff001fed2b = 0xa9;
    *(uint8_t*)0x7fff001fed2a = 0xdc;
    *(uint8_t*)0x7fff001fed29 = 0xb2;
    *(uint64_t*)0x7fff001fed28 = v8581;

    // 0x14205342d: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0xdd;
    *(uint8_t*)0x7fff001fed1e = 0xc4;
    *(uint8_t*)0x7fff001fed1d = 0x70;
    *(uint8_t*)0x7fff001fed1c = 0x6d;
    *(uint8_t*)0x7fff001fed1b = 0x36;
    *(uint8_t*)0x7fff001fed1a = 0x7c;
    *(uint8_t*)0x7fff001fed19 = 0x62;
    *(uint64_t*)0x7fff001fed18 = v8796;

    // 0x142053475: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v8882;

    // 0x14205347d: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t429;
    *(uint8_t*)0x7fff001fed86 = t430;
    *(uint8_t*)0x7fff001fed85 = t431;
    *(uint8_t*)0x7fff001fed84 = t432;
    *(uint8_t*)0x7fff001fed83 = t433;
    *(uint8_t*)0x7fff001fed82 = t434;
    *(uint8_t*)0x7fff001fed81 = t435;
    *(uint64_t*)0x7fff001fed80 = v8895;

    // 0x142053488: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t436;
    *(uint8_t*)0x7fff001fed7e = t437;
    *(uint8_t*)0x7fff001fed7d = t438;
    *(uint8_t*)0x7fff001fed7c = t439;
    *(uint8_t*)0x7fff001fed7b = t440;
    *(uint8_t*)0x7fff001fed7a = t441;
    *(uint8_t*)0x7fff001fed79 = t442;
    *(uint64_t*)0x7fff001fed78 = v8908;

    // 0x142053493: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t443;
    *(uint8_t*)0x7fff001fed6e = t444;
    *(uint8_t*)0x7fff001fed6d = t445;
    *(uint8_t*)0x7fff001fed6c = t446;
    *(uint8_t*)0x7fff001fed6b = t447;
    *(uint8_t*)0x7fff001fed6a = t448;
    *(uint8_t*)0x7fff001fed69 = t449;
    *(uint64_t*)0x7fff001fed68 = v8921;

    // 0x1420534a8: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t450;
    *(uint8_t*)0x7fff001fed56 = t451;
    *(uint8_t*)0x7fff001fed55 = t452;
    *(uint8_t*)0x7fff001fed54 = t453;
    *(uint8_t*)0x7fff001fed53 = t454;
    *(uint8_t*)0x7fff001fed52 = t455;
    *(uint8_t*)0x7fff001fed51 = t456;
    *(uint64_t*)0x7fff001fed50 = v8936;

    // 0x1420534b6: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t457;
    *(uint8_t*)0x7fff001fed36 = t458;
    *(uint8_t*)0x7fff001fed35 = t459;
    *(uint8_t*)0x7fff001fed34 = t460;
    *(uint8_t*)0x7fff001fed33 = t461;
    *(uint8_t*)0x7fff001fed32 = t462;
    *(uint8_t*)0x7fff001fed31 = t463;
    *(uint64_t*)0x7fff001fed30 = v8949;

    // 0x1420534c4: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t464;
    *(uint8_t*)0x7fff001fed4e = t465;
    *(uint8_t*)0x7fff001fed4d = t466;
    *(uint8_t*)0x7fff001fed4c = t467;
    *(uint8_t*)0x7fff001fed4b = t468;
    *(uint8_t*)0x7fff001fed4a = t469;
    *(uint8_t*)0x7fff001fed49 = t470;
    *(uint64_t*)0x7fff001fed48 = v8962;

    // 0x1420534d2: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t471;
    *(uint8_t*)0x7fff001fed46 = t472;
    *(uint8_t*)0x7fff001fed45 = t473;
    *(uint8_t*)0x7fff001fed44 = t474;
    *(uint8_t*)0x7fff001fed43 = t475;
    *(uint8_t*)0x7fff001fed42 = t476;
    *(uint8_t*)0x7fff001fed41 = t477;
    *(uint64_t*)0x7fff001fed40 = v8975;

    // 0x1420534e0: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t478;
    *(uint8_t*)0x7fff001fed3e = t479;
    *(uint8_t*)0x7fff001fed3d = t480;
    *(uint8_t*)0x7fff001fed3c = t481;
    *(uint8_t*)0x7fff001fed3b = t482;
    *(uint8_t*)0x7fff001fed3a = t483;
    *(uint8_t*)0x7fff001fed39 = t484;
    *(uint64_t*)0x7fff001fed38 = v8988;

    // 0x1420534f5: mov qword ptr [rcx + r10], rdx
    *(uint64_t*)0x7fff001ff048 = v8260;

    // 0x142053510: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb48aa5cc5a98ec39;

    // 0x142053521: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9053;

    // 0x142053563: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v9112;

    // 0x142053572: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0xdd;
    *(uint8_t*)0x7fff001fed66 = 0xcd;
    *(uint8_t*)0x7fff001fed65 = 0x64;
    *(uint8_t*)0x7fff001fed64 = 0x5d;
    *(uint8_t*)0x7fff001fed63 = 0x88;
    *(uint8_t*)0x7fff001fed62 = 0xb1;
    *(uint8_t*)0x7fff001fed61 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v9141;

    // 0x142053609: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xad;
    *(uint8_t*)0x7fff001fed96 = 0x3;
    *(uint8_t*)0x7fff001fed95 = 0x2c;
    *(uint8_t*)0x7fff001fed94 = 0x49;
    *(uint8_t*)0x7fff001fed93 = 0xb3;
    *(uint8_t*)0x7fff001fed92 = 0xa4;
    *(uint8_t*)0x7fff001fed91 = 0xe1;
    *(uint64_t*)0x7fff001fed90 = v9310;

    // 0x14205364c: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0xd6;
    *(uint8_t*)0x7fff001fed9e = 0xba;
    *(uint8_t*)0x7fff001fed9d = 0xb7;
    *(uint8_t*)0x7fff001fed9c = 0x3d;
    *(uint8_t*)0x7fff001fed9b = 0xc;
    *(uint8_t*)0x7fff001fed9a = 0xe1;
    *(uint8_t*)0x7fff001fed99 = 0x4;
    *(uint64_t*)0x7fff001fed98 = v9390;

    // 0x14205365d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v9412;

    // 0x142053688: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9241;

    // 0x1420536c3: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x60;
    *(uint8_t*)0x7fff001feda6 = 0x84;
    *(uint8_t*)0x7fff001feda5 = 0xb7;
    *(uint8_t*)0x7fff001feda4 = 0x14;
    *(uint8_t*)0x7fff001feda3 = 0xd4;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x6f;
    *(uint64_t*)0x7fff001feda0 = v9535;

    // 0x1420536da: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v9559;

    // 0x14205370d: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0xc8;
    *(uint8_t*)0x7fff001fed76 = 0xb2;
    *(uint8_t*)0x7fff001fed75 = 0xdb;
    *(uint8_t*)0x7fff001fed74 = 0x37;
    *(uint8_t*)0x7fff001fed73 = 0x56;
    *(uint8_t*)0x7fff001fed72 = 0xac;
    *(uint8_t*)0x7fff001fed71 = 0x64;
    *(uint64_t*)0x7fff001fed70 = v9630;

    // 0x142053732: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v9680;

    // 0x1420537fd: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t485;
    *(uint8_t*)0x7fff001fedb6 = t486;
    *(uint8_t*)0x7fff001fedb5 = t487;
    *(uint8_t*)0x7fff001fedb4 = t488;
    *(uint8_t*)0x7fff001fedb3 = t489;
    *(uint8_t*)0x7fff001fedb2 = t490;
    *(uint8_t*)0x7fff001fedb1 = t491;
    *(uint64_t*)0x7fff001fedb0 = v9757;

    // 0x142053844: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9998;

    // 0x14205385f: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v10031;

    // 0x14205386c: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t492;
    *(uint8_t*)0x7fff001fee2e = t492;

    // 0x1420538a3: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v10094;

    // 0x14205390e: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v10238;

    // 0x14205391e: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v10176;

    // 0x14205397a: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v10398;

    // 0x142053a46: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v10220;

    // 0x142053aac: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v10744;

    // 0x142053ab4: mov qword ptr [r9], r11
    *(uint64_t*)0x7fff001fee40 = v10744;

    // 0x142053ab7: mov qword ptr [r9 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t493;
    *(uint8_t*)0x7fff001fee4e = t494;
    *(uint8_t*)0x7fff001fee4d = t495;
    *(uint8_t*)0x7fff001fee4c = t496;
    *(uint8_t*)0x7fff001fee4b = t497;
    *(uint8_t*)0x7fff001fee4a = t498;
    *(uint8_t*)0x7fff001fee49 = t499;
    *(uint64_t*)0x7fff001fee48 = v10532;

    // 0x142053abb: mov qword ptr [r9 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t500;
    *(uint8_t*)0x7fff001fee76 = t501;
    *(uint8_t*)0x7fff001fee75 = t502;
    *(uint8_t*)0x7fff001fee74 = t503;
    *(uint8_t*)0x7fff001fee73 = t504;
    *(uint8_t*)0x7fff001fee72 = t505;
    *(uint8_t*)0x7fff001fee71 = t506;
    *(uint64_t*)0x7fff001fee70 = v10673;

    // 0x142053ad4: mov qword ptr [r9 + 0x50], rdi
    *(uint64_t*)0x7fff001fee90 = v10821;

    // 0x142053ae7: movzx eax, bl
    *(bytes<0>*)<sym> = t507;
    *(bytes<0>*)<sym> = t508;

    // 0x142053aea: and eax, r15d
    *(bytes<0>*)<sym> = t509;

    // 0x142053b20: mov qword ptr [r9 + 0x88], rsi
    *(uint64_t*)0x7fff001feec8 = v10928;

    // 0x142053b27: mov qword ptr [r9 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t510;
    *(uint8_t*)0x7fff001fef2e = t511;
    *(uint8_t*)0x7fff001fef2d = t512;
    *(uint8_t*)0x7fff001fef2c = t513;
    *(uint8_t*)0x7fff001fef2b = t514;
    *(uint8_t*)0x7fff001fef2a = t515;
    *(uint8_t*)0x7fff001fef29 = t516;
    *(uint64_t*)0x7fff001fef28 = v10910;

    // 0x142053b46: mov qword ptr [r9 + 0x150], rsi
    *(uint64_t*)0x7fff001fef90 = v10974;

    // 0x142053b65: mov qword ptr [r9 + 0x158], rsi
    *(uint64_t*)0x7fff001fef98 = v11009;

    // 0x142053b84: mov qword ptr [r9 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t517;
    *(uint8_t*)0x7fff001fefb6 = t518;
    *(uint8_t*)0x7fff001fefb5 = t519;
    *(uint8_t*)0x7fff001fefb4 = t520;
    *(uint8_t*)0x7fff001fefb3 = t521;
    *(uint8_t*)0x7fff001fefb2 = t522;
    *(uint8_t*)0x7fff001fefb1 = t523;
    *(uint64_t*)0x7fff001fefb0 = v11044;

    // 0x142053c18: mov qword ptr [r9 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v11221;

    // 0x142053c61: mov qword ptr [r9 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v11295;

    // 0x142053c98: mov qword ptr [r9 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v11348;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v11555;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t524;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v2644;
    *(uint8_t*)0x7fff001ff036 = v2645;
    *(uint8_t*)0x7fff001ff035 = v2646;
    *(uint8_t*)0x7fff001ff034 = v2647;
    *(uint8_t*)0x7fff001ff033 = v2648;
    *(uint8_t*)0x7fff001ff032 = v2649;
    *(uint8_t*)0x7fff001ff031 = v2650;
    *(uint8_t*)0x7fff001ff030 = v2651;
    *(uint8_t*)0x7fff001ff02f = v11053;
    *(uint8_t*)0x7fff001ff02e = v11054;
    *(uint8_t*)0x7fff001ff02d = v11055;
    *(uint8_t*)0x7fff001ff02c = v11056;
    *(uint8_t*)0x7fff001ff02b = v11057;
    *(uint8_t*)0x7fff001ff02a = v11058;
    *(uint8_t*)0x7fff001ff029 = v11059;
    *(uint128_t*)0x7fff001ff028 = v11641;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t525;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v2535;
    *(uint8_t*)0x7fff001fefe6 = v2536;
    *(uint8_t*)0x7fff001fefe5 = v2537;
    *(uint8_t*)0x7fff001fefe4 = v2538;
    *(uint8_t*)0x7fff001fefe3 = v2539;
    *(uint8_t*)0x7fff001fefe2 = v2540;
    *(uint8_t*)0x7fff001fefe1 = v2541;
    *(uint8_t*)0x7fff001fefdf = v2524;
    *(uint8_t*)0x7fff001fefde = v2525;
    *(uint8_t*)0x7fff001fefdd = v2526;
    *(uint8_t*)0x7fff001fefdc = v2527;
    *(uint8_t*)0x7fff001fefdb = v2528;
    *(uint8_t*)0x7fff001fefda = v2529;
    *(uint8_t*)0x7fff001fefd9 = v2530;
    *(uint128_t*)0x7fff001fefd8 = v11792;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t526;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2494;
    *(uint8_t*)0x7fff001fefc6 = v2495;
    *(uint8_t*)0x7fff001fefc5 = v2496;
    *(uint8_t*)0x7fff001fefc4 = v2497;
    *(uint8_t*)0x7fff001fefc3 = v2498;
    *(uint8_t*)0x7fff001fefc2 = v2499;
    *(uint8_t*)0x7fff001fefc1 = v2500;
    *(uint8_t*)0x7fff001fefc0 = v2501;
    *(uint8_t*)0x7fff001fefbf = v2483;
    *(uint8_t*)0x7fff001fefbe = v2484;
    *(uint8_t*)0x7fff001fefbd = v2485;
    *(uint8_t*)0x7fff001fefbc = v2486;
    *(uint8_t*)0x7fff001fefbb = v2487;
    *(uint8_t*)0x7fff001fefba = v2488;
    *(uint8_t*)0x7fff001fefb9 = v2489;
    *(uint128_t*)0x7fff001fefb8 = v11853;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t527;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2472;
    *(uint8_t*)0x7fff001fefb6 = v2473;
    *(uint8_t*)0x7fff001fefb5 = v2474;
    *(uint8_t*)0x7fff001fefb4 = v2475;
    *(uint8_t*)0x7fff001fefb3 = v2476;
    *(uint8_t*)0x7fff001fefb2 = v2477;
    *(uint8_t*)0x7fff001fefb1 = v2478;
    *(uint8_t*)0x7fff001fefaf = v2461;
    *(uint8_t*)0x7fff001fefae = v2462;
    *(uint8_t*)0x7fff001fefad = v2463;
    *(uint8_t*)0x7fff001fefac = v2464;
    *(uint8_t*)0x7fff001fefab = v2465;
    *(uint8_t*)0x7fff001fefaa = v2466;
    *(uint8_t*)0x7fff001fefa9 = v2467;
    *(uint128_t*)0x7fff001fefa8 = v11884;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t528;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v10948;
    *(uint8_t*)0x7fff001fefa6 = v10949;
    *(uint8_t*)0x7fff001fefa5 = v10950;
    *(uint8_t*)0x7fff001fefa4 = v10951;
    *(uint8_t*)0x7fff001fefa3 = v10952;
    *(uint8_t*)0x7fff001fefa2 = v10953;
    *(uint8_t*)0x7fff001fefa1 = v10954;
    *(uint8_t*)0x7fff001fef9f = v2431;
    *(uint8_t*)0x7fff001fef9e = v2432;
    *(uint8_t*)0x7fff001fef9d = v2433;
    *(uint8_t*)0x7fff001fef9c = v2434;
    *(uint8_t*)0x7fff001fef9b = v2435;
    *(uint8_t*)0x7fff001fef9a = v2436;
    *(uint8_t*)0x7fff001fef99 = v2437;
    *(uint128_t*)0x7fff001fef98 = v11915;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x40;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x3d;
    *(uint128_t*)0x7fff001fef78 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x7f;
    *(uint8_t*)0x7fff001fef64 = 0xff;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x1f;
    *(uint8_t*)0x7fff001fef61 = 0xf0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x2;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;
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
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x60;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x4;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t529;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2143;
    *(uint8_t*)0x7fff001feef6 = v2144;
    *(uint8_t*)0x7fff001feef5 = v2145;
    *(uint8_t*)0x7fff001feef4 = v2146;
    *(uint8_t*)0x7fff001feef3 = v2147;
    *(uint8_t*)0x7fff001feef2 = v2148;
    *(uint8_t*)0x7fff001feef1 = v2149;
    *(uint8_t*)0x7fff001feeef = v10782;
    *(uint8_t*)0x7fff001feeee = v10783;
    *(uint8_t*)0x7fff001feeed = v10784;
    *(uint8_t*)0x7fff001feeec = v10785;
    *(uint8_t*)0x7fff001feeeb = v10786;
    *(uint8_t*)0x7fff001feeea = v10787;
    *(uint8_t*)0x7fff001feee9 = v10788;
    *(uint128_t*)0x7fff001feee8 = v12246;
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
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t530;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v10771;
    *(uint8_t*)0x7fff001feec6 = v10772;
    *(uint8_t*)0x7fff001feec5 = v10773;
    *(uint8_t*)0x7fff001feec4 = v10774;
    *(uint8_t*)0x7fff001feec3 = v10775;
    *(uint8_t*)0x7fff001feec2 = v10776;
    *(uint8_t*)0x7fff001feec1 = v10777;
    *(uint8_t*)0x7fff001feebf = v10760;
    *(uint8_t*)0x7fff001feebe = v10761;
    *(uint8_t*)0x7fff001feebd = v10762;
    *(uint8_t*)0x7fff001feebc = v10763;
    *(uint8_t*)0x7fff001feebb = v10764;
    *(uint8_t*)0x7fff001feeba = v10765;
    *(uint8_t*)0x7fff001feeb9 = v10766;
    *(uint128_t*)0x7fff001feeb8 = v12337;

    // 0x1421ed6c7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001feeb8 = v12392;

    // 0x1421ed6d8: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff058 = v12413;

    // 0x140c8ff96: push rbp
    *(uint8_t*)0x7fff001feea7 = t531;
    *(uint8_t*)0x7fff001feea6 = t532;
    *(uint8_t*)0x7fff001feea5 = t533;
    *(uint8_t*)0x7fff001feea4 = t534;
    *(uint8_t*)0x7fff001feea3 = t535;
    *(uint8_t*)0x7fff001feea2 = t536;
    *(uint8_t*)0x7fff001feea1 = t537;
    *(uint64_t*)0x7fff001feea0 = v11551;

    // 0x140c8ffb1: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v12476;

    // 0x140c900cc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c900ea: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa30d91e32881435;

    // 0x140c900ed: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee9d = 0x0;

    // 0x140c900fb: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa30d91e32881436;

    // 0x140c90112: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x441620c2785e8ed8;

    // 0x140c90122: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x441620c2785e8ed7;

    // 0x140c9012c: mov byte ptr [rbp - 2], r10b
    *(uint8_t*)0x7fff001fee9e = 0x0;

    // 0x140c90153: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v12369;

    // 0x140c9015f: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v12945;

    // 0x140c9016c: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee80 = v12966;

    // 0x140c9018d: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee88 = v13004;

    // 0x140c90250: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v13140;

    // 0x140c902c9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7d0eb888e3259745;

    // 0x140c90318: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v13455;

    // 0x140c9032c: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v13411;

    // 0x140c90340: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v13514;

    // 0x140c903b9: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001feddf = 0x8;
    *(uint8_t*)0x7fff001fedde = 0x56;
    *(uint8_t*)0x7fff001feddd = 0xcd;
    *(uint8_t*)0x7fff001feddc = 0xfa;
    *(uint8_t*)0x7fff001feddb = 0xe4;
    *(uint8_t*)0x7fff001fedda = 0x33;
    *(uint8_t*)0x7fff001fedd9 = 0xed;
    *(uint64_t*)0x7fff001fedd8 = v13650;

    // 0x140c903ff: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x6b;
    *(uint8_t*)0x7fff001fedd6 = 0xc2;
    *(uint8_t*)0x7fff001fedd5 = 0x3;
    *(uint8_t*)0x7fff001fedd4 = 0x25;
    *(uint8_t*)0x7fff001fedd3 = 0x74;
    *(uint8_t*)0x7fff001fedd2 = 0xce;
    *(uint8_t*)0x7fff001fedd1 = 0x22;
    *(uint64_t*)0x7fff001fedd0 = v13730;

    // 0x140c9040f: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee9f = 0x56;

    // 0x140c9041c: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fedef = 0x4b;
    *(uint8_t*)0x7fff001fedee = 0x38;
    *(uint8_t*)0x7fff001feded = 0x9f;
    *(uint8_t*)0x7fff001fedec = 0x26;
    *(uint8_t*)0x7fff001fedeb = 0x54;
    *(uint8_t*)0x7fff001fedea = 0x7;
    *(uint8_t*)0x7fff001fede9 = 0x9f;
    *(uint64_t*)0x7fff001fede8 = v13775;

    // 0x140c90444: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v13821;

    // 0x140c90499: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fede7 = 0x19;
    *(uint8_t*)0x7fff001fede6 = 0x1e;
    *(uint8_t*)0x7fff001fede5 = 0xe1;
    *(uint8_t*)0x7fff001fede4 = 0xaa;
    *(uint8_t*)0x7fff001fede3 = 0x94;
    *(uint8_t*)0x7fff001fede2 = 0x5c;
    *(uint8_t*)0x7fff001fede1 = 0x46;
    *(uint64_t*)0x7fff001fede0 = v13925;

    // 0x140c904d1: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v13989;

    // 0x140c904df: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v13803;

    // 0x140c904e9: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fee0f = 0xca;
    *(uint8_t*)0x7fff001fee0e = 0xda;
    *(uint8_t*)0x7fff001fee0d = 0x4b;
    *(uint8_t*)0x7fff001fee0c = 0x9;
    *(uint8_t*)0x7fff001fee0b = 0xf5;
    *(uint8_t*)0x7fff001fee0a = 0x12;
    *(uint8_t*)0x7fff001fee09 = 0xd8;
    *(uint64_t*)0x7fff001fee08 = v13838;

    // 0x140c90507: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee78 = v14073;

    // 0x140c9051a: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee77 = 0xc3;
    *(uint8_t*)0x7fff001fee76 = 0x6b;
    *(uint8_t*)0x7fff001fee75 = 0xa;
    *(uint8_t*)0x7fff001fee74 = 0x94;
    *(uint8_t*)0x7fff001fee73 = 0xf1;
    *(uint8_t*)0x7fff001fee72 = 0xbb;
    *(uint8_t*)0x7fff001fee71 = 0xc9;
    *(uint64_t*)0x7fff001fee70 = v13750;

    // 0x140c9051e: cmp r12, rax
    *(bytes<0>*)<sym> = 0xef331227e830b778;

    // 0x140c9052c: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fee07 = 0xca;
    *(uint8_t*)0x7fff001fee06 = 0xda;
    *(uint8_t*)0x7fff001fee05 = 0x4b;
    *(uint8_t*)0x7fff001fee04 = 0x9;
    *(uint8_t*)0x7fff001fee03 = 0xf5;
    *(uint8_t*)0x7fff001fee02 = 0x12;
    *(uint8_t*)0x7fff001fee01 = 0xd8;
    *(uint64_t*)0x7fff001fee00 = v14124;

    // 0x140c9063d: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v14431;

    // 0x140c90645: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v14444;

    // 0x140c90678: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fedff = 0x26;
    *(uint8_t*)0x7fff001fedfe = 0x37;
    *(uint8_t*)0x7fff001fedfd = 0x4e;
    *(uint8_t*)0x7fff001fedfc = 0xb1;
    *(uint8_t*)0x7fff001fedfb = 0xf9;
    *(uint8_t*)0x7fff001fedfa = 0x82;
    *(uint8_t*)0x7fff001fedf9 = 0xa5;
    *(uint64_t*)0x7fff001fedf8 = v14513;

    // 0x140c90683: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee97 = t538;
    *(uint8_t*)0x7fff001fee96 = t539;
    *(uint8_t*)0x7fff001fee95 = t540;
    *(uint8_t*)0x7fff001fee94 = t541;
    *(uint8_t*)0x7fff001fee93 = t542;
    *(uint8_t*)0x7fff001fee92 = t543;
    *(uint8_t*)0x7fff001fee91 = t544;
    *(uint64_t*)0x7fff001fee90 = v14526;

    // 0x140c9068e: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001fee17 = t545;
    *(uint8_t*)0x7fff001fee16 = t546;
    *(uint8_t*)0x7fff001fee15 = t547;
    *(uint8_t*)0x7fff001fee14 = t548;
    *(uint8_t*)0x7fff001fee13 = t549;
    *(uint8_t*)0x7fff001fee12 = t550;
    *(uint8_t*)0x7fff001fee11 = t551;
    *(uint64_t*)0x7fff001fee10 = v14539;

    // 0x140c9069c: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v14552;

    // 0x140c906a7: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fedf7 = t552;
    *(uint8_t*)0x7fff001fedf6 = t553;
    *(uint8_t*)0x7fff001fedf5 = t554;
    *(uint8_t*)0x7fff001fedf4 = t555;
    *(uint8_t*)0x7fff001fedf3 = t556;
    *(uint8_t*)0x7fff001fedf2 = t557;
    *(uint8_t*)0x7fff001fedf1 = t558;
    *(uint64_t*)0x7fff001fedf0 = v14565;

    // 0x140c906b5: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v14578;

    // 0x140c906cb: mov qword ptr [r12 + r15], r14
    *(uint8_t*)0x7fff001fedaf = 0xde;
    *(uint8_t*)0x7fff001fedae = 0xc3;
    *(uint8_t*)0x7fff001fedad = 0xc8;
    *(uint8_t*)0x7fff001fedac = 0x40;
    *(uint8_t*)0x7fff001fedab = 0x1e;
    *(uint8_t*)0x7fff001fedaa = 0xe2;
    *(uint8_t*)0x7fff001feda9 = 0x1b;
    *(uint64_t*)0x7fff001feda8 = v14595;

    // 0x140c9070c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee7f = 0x26;
    *(uint8_t*)0x7fff001fee7e = 0x37;
    *(uint8_t*)0x7fff001fee7d = 0x4e;
    *(uint8_t*)0x7fff001fee7c = 0xb1;
    *(uint8_t*)0x7fff001fee7b = 0xf9;
    *(uint8_t*)0x7fff001fee7a = 0x82;
    *(uint8_t*)0x7fff001fee79 = 0xa5;
    *(uint64_t*)0x7fff001fee78 = v14681;

    // 0x140c90738: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v14608;

    // 0x140c9073f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee8f = 0xa;
    *(uint8_t*)0x7fff001fee8e = 0x8e;
    *(uint8_t*)0x7fff001fee8d = 0xca;
    *(uint8_t*)0x7fff001fee8c = 0x18;
    *(uint8_t*)0x7fff001fee8b = 0x7;
    *(uint8_t*)0x7fff001fee8a = 0x11;
    *(uint8_t*)0x7fff001fee89 = 0x7b;
    *(uint64_t*)0x7fff001fee88 = v14759;

    // 0x140c907b2: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee97 = t559;
    *(uint8_t*)0x7fff001fee96 = t560;
    *(uint8_t*)0x7fff001fee95 = t561;
    *(uint8_t*)0x7fff001fee94 = t562;
    *(uint8_t*)0x7fff001fee93 = t563;
    *(uint8_t*)0x7fff001fee92 = t564;
    *(uint8_t*)0x7fff001fee91 = t565;
    *(uint64_t*)0x7fff001fee90 = v14890;

    // 0x140c907bd: cmp rax, 0x78
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c9082a: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001feebf = 0xa;
    *(uint8_t*)0x7fff001feebe = 0x8e;
    *(uint8_t*)0x7fff001feebd = 0xca;
    *(uint8_t*)0x7fff001feebc = 0x18;
    *(uint8_t*)0x7fff001feebb = 0x7;
    *(uint8_t*)0x7fff001feeba = 0x11;
    *(uint8_t*)0x7fff001feeb9 = 0x7b;
    *(uint64_t*)0x7fff001feeb8 = v15048;

    // 0x140c90832: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001feec7 = t566;
    *(uint8_t*)0x7fff001feec6 = t567;
    *(uint8_t*)0x7fff001feec5 = t568;
    *(uint8_t*)0x7fff001feec4 = t569;
    *(uint8_t*)0x7fff001feec3 = t570;
    *(uint8_t*)0x7fff001feec2 = t571;
    *(uint8_t*)0x7fff001feec1 = t572;
    *(uint64_t*)0x7fff001feec0 = v15061;

    // 0x140c90837: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v15001;

    // 0x140c9083f: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v14972;

    // 0x140c9085c: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v15125;

    // 0x140c90872: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint64_t*)0x7fff001ff010 = v15158;

    // 0x140c9088b: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001ff02f = t573;
    *(uint8_t*)0x7fff001ff02e = t574;
    *(uint8_t*)0x7fff001ff02d = t575;
    *(uint8_t*)0x7fff001ff02c = t576;
    *(uint8_t*)0x7fff001ff02b = t577;
    *(uint8_t*)0x7fff001ff02a = t578;
    *(uint8_t*)0x7fff001ff029 = t579;
    *(uint64_t*)0x7fff001ff028 = v15191;

    // 0x140c908e6: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001ff057 = 0x8e;
    *(uint8_t*)0x7fff001ff056 = 0xdc;
    *(uint8_t*)0x7fff001ff055 = 0xda;
    *(uint8_t*)0x7fff001ff054 = 0x2f;
    *(uint8_t*)0x7fff001ff053 = 0xd3;
    *(uint8_t*)0x7fff001ff052 = 0xc9;
    *(uint8_t*)0x7fff001ff051 = 0x20;
    *(uint64_t*)0x7fff001ff050 = v15285;

    // 0x140c9091a: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x1;
    *(uint8_t*)0x7fff001ff05b = 0x40;
    *(uint8_t*)0x7fff001ff05a = 0x48;
    *(uint8_t*)0x7fff001ff059 = 0x31;
    *(uint64_t*)0x7fff001ff058 = v15338;

    // 0x1404003fe: call 0x14038d18e
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x1;
    *(uint8_t*)0x7fff001feeb3 = 0x40;
    *(uint8_t*)0x7fff001feeb2 = 0x40;
    *(uint8_t*)0x7fff001feeb1 = 0x4;
    *(uint64_t*)0x7fff001feeb0 = 0x140400403;
```
