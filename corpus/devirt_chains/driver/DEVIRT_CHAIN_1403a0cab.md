# Devirtualized pseudocode — chain driver_1403a0cab

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a0cab` |
| seed | `0xafa436c519d946a3` |
| insns_emulated | `3725` |
| expected_insns | `890` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14049dc7b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3323 |
| raw mem_writes | 3237 |
| stmts after lifting | 6560 |
| constant-only writes before fold | 4086 |
| constant-only writes after fold  | 4086 |
| byte-stores coalesced | 319 |
| stmts killed by DCE | 2638 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff3a0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2928 ^ v2403)
    t2 = (v5962 * v5968)
    t3 = (v5970 + v5976)
    t4 = (v5974 + v5968)
    t5 = (v6036 + v6028)
    t6 = (v6103 - v6099)
    t7 = (v6149 * v5968)
    t8 = (v6151 + v6075)
    t9 = (v6225 - v6099)
   t10 = (v6370 - v6363)
   t11 = (v6380 + v6372)
   t12 = (v6392 + v6447)
   t13 = (v6528 - v6526)
   t14 = (v6538 + v6526)
   t15 = (v6779 * v6781)
   t16 = (v6919 * v6921)
   t17 = (v6921 - v6927)
   t18 = (v6923 - v6927)
   t19 = (v6965 + v6949)
   t20 = -(v12266)
   t21 = (v13057 ^ v13053)
   t22 = (v13059 * v13053)
   t23 = (v13070 >> 0x3c)
   t24 = (v13079 >> 0x20)
   t25 = (v13081 >> (zext<64>(extract<7:0>(v13072)) & 0x3f))
   t26 = (v13097 ^ v13095)
   t27 = (v13101 * v13095)
   t28 = (v13112 >> 0x3c)
   t29 = (v13121 >> 0x20)
   t30 = (v13123 >> (zext<64>(extract<7:0>(v13114)) & 0x3f))
   t31 = (v13088 ^ v13066)
   t32 = (v13137 * v13053)
   t33 = (v13130 ^ v13108)
   t34 = (v13148 * v13095)
   t35 = (v13144 ^ v13155)
   t36 = (v13166 + v13159)
   t37 = (v13178 ^ v13176)
   t38 = (v13180 * v13176)
   t39 = (v13191 >> 0x3c)
   t40 = (v13200 >> 0x20)
   t41 = (v13202 >> (zext<64>(extract<7:0>(v13193)) & 0x3f))
   t42 = (v13209 ^ v13187)
   t43 = (v13216 * v13176)
   t44 = (v13223 ^ v13155)
   t45 = (v13234 ^ v13227)
   t46 = (v13245 ^ v13243)
   t47 = (v13247 * v13243)
   t48 = (v13258 >> 0x3c)
   t49 = (v13267 >> 0x20)
   t50 = (v13269 >> (zext<64>(extract<7:0>(v13260)) & 0x3f))
   t51 = (v13276 ^ v13254)
   t52 = (v13283 * v13243)
   t53 = (v13290 ^ v13155)
   t54 = (v13301 ^ v13294)
   t55 = (v13303 | v13236)
   t56 = concat(0x0, ((v13417 == 1) ? 0x1 : 0x0))
   t57 = (v13423 ^ v13421)
   t58 = (v13425 * v13421)
   t59 = (v13436 >> 0x3c)
   t60 = (v13445 >> 0x20)
   t61 = (v13447 >> (zext<64>(extract<7:0>(v13438)) & 0x3f))
   t62 = (v13454 ^ v13432)
   t63 = (v13461 * v13421)
   t64 = (v13468 ^ v13155)
   t65 = concat(0x0, ((v13494 == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v13538)
   t67 = (v13539 * v13168)
   t68 = (v13639 - v13546)
   t69 = (v13652 + 0x10baf5)
   t70 = (v13685 - v13683)
   t71 = (v13723 - v13683)
   t72 = (v13741 + v13733)
   t73 = (v13763 + v13755)
   t74 = (v13848 - v13683)
   t75 = (v13933 + v13874)
   t76 = (v13996 - v13683)
   t77 = (v14038 + v14030)
   t78 = (v14595 - v13683)
   t79 = (v14696 + v14646)
   t80 = (v14739 - v13683)
   t81 = (v14797 + v14789)
   t82 = (v14876 - v13546)
   t83 = (v14976 + v14968)
   t84 = (v13683 + v8231)
   t85 = (v15050 + v15042)
   t86 = (v15107 * v15103)
   t87 = (v15151 * v15105)
   t88 = (v15157 * v15105)
   t89 = (v16100 * v16096)
   t90 = (v16088 + v16102)
   t91 = (v16114 * v16098)
   t92 = (v16120 * v16098)
   t93 = zext<?>(v16246)
   t94 = -(v16247)
   t95 = (v16579 * v16244)
   t96 = -(v16798)
   t97 = -(v16905)
   t98 = -(v16903)
   t99 = (v17101 + v17009)
  t100 = (v17175 + v17167)
  t101 = (v17747 + v13546)
  t102 = (v17980 + v15084)
  t103 = zext<?>(v18094)
  t104 = zext<?>(v18305)
  t105 = zext<?>(v18336)
  t106 = zext<?>(v18367)
  t107 = zext<?>(v18698)
  t108 = zext<?>(v18789)
  t109 = (v18842 + v18840)
  t110 = (v18863 + v18840)
  t111 = (v18844 + 0x140003dc3)
  t112 = (v18892 + v18884)
  t113 = concat(0x0, ((v18941 == 1) ? 0x1 : 0x0))
  t114 = concat(0x0, (((~(v18971) & ~(v18975)) == 1) ? 0x1 : 0x0))
  t115 = (v18979 ^ v18928)
  t116 = (v18981 + v18990)
  t117 = (v19017 + v18998)
  t118 = (v19019 * v18977)
  t119 = concat(0x0, (((~(v19053) & ~(v19057)) == 1) ? 0x1 : 0x0))
  t120 = (v19074 ^ v18928)
  t121 = (v19076 + v18990)
  t122 = (v19083 - v19027)
  t123 = (v19099 + v19091)
  t124 = (v19101 * v19059)
  t125 = concat(0x0, (((~(v19149) & ~(v19153)) == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v19268)
  t127 = zext<?>(v19271)
  t128 = concat(v18348, v18349, v18350, v18351, v18352, v18353, v18354, v18355)
  t129 = (v19562 ^ v19560)
  t130 = (v19564 * v19560)
  t131 = (v19575 >> 0x3c)
  t132 = (v19584 >> 0x20)
  t133 = (v19586 >> (zext<64>(extract<7:0>(v19577)) & 0x3f))
  t134 = (v19602 ^ v19600)
  t135 = (v19604 * v19600)
  t136 = (v19615 >> 0x3c)
  t137 = (v19624 >> 0x20)
  t138 = (v19626 >> (zext<64>(extract<7:0>(v19617)) & 0x3f))
  t139 = (v19593 ^ v19571)
  t140 = (v19640 * v19560)
  t141 = (v19633 ^ v19611)
  t142 = (v19651 * v19600)
  t143 = (v19647 ^ v19658)
  t144 = (v19669 ^ v19662)
  t145 = (v19680 ^ v19678)
  t146 = (v19682 * v19678)
  t147 = (v19693 >> 0x3c)
  t148 = (v19702 >> 0x20)
  t149 = (v19704 >> (zext<64>(extract<7:0>(v19695)) & 0x3f))
  t150 = (v19711 ^ v19689)
  t151 = (v19718 * v19678)
  t152 = (v19725 ^ v19658)
  t153 = (v19747 ^ v19729)
  t154 = zext<?>(v19756)
  t155 = concat(extract<63:8>(v19757), (extract<7:0>(v18928) & (((~(v18971) & ~(v18975)) == 1) ? 0x1 : 0x0)))
  t156 = (v19749 | v19671)
  t157 = concat(0x1518c52623aa58, ((v19775 == 1) ? 0x1 : 0x0))
  t158 = (v19781 ^ v19779)
  t159 = (v19783 * v19779)
  t160 = (v19794 >> 0x3c)
  t161 = (v19803 >> 0x20)
  t162 = (v19805 >> (zext<64>(extract<7:0>(v19796)) & 0x3f))
  t163 = concat(0x1518c52623aa58, (((v19775 == 1) ? 0x1 : 0x0) & (((~(v18971) & ~(v18975)) == 1) ? 0x1 : 0x0)))
  t164 = (v19812 ^ v19790)
  t165 = (v19826 * v19779)
  t166 = (v19833 ^ v19658)
  t167 = concat(0x0, ((v19852 == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v19859)
  t169 = zext<?>(v19862)
  t170 = zext<?>(v20172)
  t171 = concat(extract<63:8>(v20173), ((((~(v19053) & ~(v19057)) == 1) ? 0x1 : 0x0) & extract<7:0>(v20175)))
  t172 = concat(0x7b4f7feffb57cf, ((v19128 == 1) ? 0x1 : 0x0))
  t173 = concat(0x7b4f7feffb57cf, (((v19128 == 1) ? 0x1 : 0x0) | (extract<7:0>(v18928) & (((~(v18971) & ~(v18975)) == 1) ? 0x1 : 0x0))))
  t174 = zext<?>(v20221)
  t175 = (v19448 | v20222)
  t176 = zext<?>(v20263)
  t177 = (v20295 | v19326)
  t178 = (v20297 | v19545)
  t179 = (v20304 | v19870)
  t180 = (v20311 | v20277)
  t181 = (v20325 * v20318)
  t182 = (v20331 + v20327)
  t183 = (v20343 ^ v20175)
  t184 = (v20345 + v18990)
  t185 = (v20360 + v20352)
  t186 = (v20362 * v20249)
  t187 = (v20385 >> 0x24)
  t188 = (v20396 * v20394)
  t189 = extract<127:64>((zext<?>(v20396) * 0xa0cb6b1000000000))
  t190 = zext<?>(v20405)
  t191 = zext<?>(v20410)
  t192 = (v20341 * v16219)
  t193 = (v20434 * v19272)
  t194 = (v20436 + 0x140003dc3)
  t195 = (v19558 & v20459)
  t196 = (v20470 * v20468)
  t197 = extract<127:64>((zext<?>(v20470) * 0x5f00ecbaea0cb6b1))
  t198 = (v20472 + v20403)
  t199 = zext<?>(v20487)
  t200 = (v20479 + v20496)
  t201 = (v20496 & v20479)
  t202 = (v20500 + v20500)
  t203 = (v20498 - v20507)
  t204 = (v20525 >> 0x24)
  t205 = zext<?>(v20534)
  t206 = zext<?>(v20542)
  t207 = (v20550 & v20459)
  t208 = (v20515 & v20459)
  t209 = (v20517 & v20459)
  t210 = (v20479 >> 0x23)
  t211 = zext<?>(v20580)
  t212 = concat(0x0, (((~(v20597) & ~(v20601)) == 1) ? 0x1 : 0x0))
  t213 = zext<?>(v20605)
  t214 = zext<?>(v20621)
  t215 = zext<?>(v20630)
  t216 = zext<?>(v20639)
  t217 = (v20640 << 0x24)
  t218 = (v20692 | v20566)
  t219 = (v20935 + v20933)
  t220 = (v21122 * v19272)
  t221 = zext<?>(v21145)
  t222 = concat(extract<63:8>(v21146), 0x0)
  t223 = (v21177 * v20318)
  t224 = (v21183 + v21179)
  t225 = (v21259 - v21266)
  t226 = (v21303 + v21295)
  t227 = (v20699 - v21325)
  t228 = (v21327 * v21335)
  t229 = (v21337 + v21325)
  t230 = (v21325 ^ v21349)
  t231 = (v21351 * v21349)
  t232 = (v21362 >> 0x3c)
  t233 = (v21371 >> 0x20)
  t234 = (v21373 >> (zext<64>(extract<7:0>(v21364)) & 0x3f))
  t235 = (v21380 ^ v21358)
  t236 = (v21387 * v21349)
  t237 = (v21394 ^ v19658)
  t238 = (v21405 - v21317)
  t239 = zext<?>(v21416)
  t240 = (v21407 * v21417)
  t241 = (v21423 - v21317)
  t242 = (v21425 - v21419)
  t243 = (v21481 + v21433)
  t244 = (v21483 * v21509)
  t245 = (v21419 + v21511)
  t246 = (v21515 + v21317)
  t247 = (v21502 - v21317)
  t248 = (v21525 - v21419)
  t249 = (v21533 - v21511)
  t250 = (v21549 - v21517)
  t251 = (v21551 * v20264)
  t252 = (v21541 - v21559)
  t253 = (v21571 + v21563)
  t254 = (v21517 + v20950)
  t255 = (v21581 + v21559)
  t256 = (v21597 + v21589)
  t257 = (v21621 | v20224)
  t258 = (v21637 * v21639)
  t259 = (v21628 | v21509)
  t260 = (v21645 * v21639)
  t261 = (v21658 * v21652)
  t262 = (v21660 + v21641)
  t263 = (v21639 * v21656)
  t264 = (v21652 * v21635)
  t265 = (v21676 + v21682)
  t266 = (v21690 * v21335)
  t267 = (v21700 + v21664)
  t268 = concat(extract<63:8>(v21756), ~(extract<7:0>(v21756)))
  t269 = zext<?>(v21761)
  t270 = zext<?>(v21764)
  t271 = (v21765 | v18947)
  t272 = (v21772 | v21509)
  t273 = (v21779 | v21698)
  t274 = (v21854 - v21850)
  t275 = (v21856 * v21417)
  t276 = (v21868 * v21876)
  t277 = (v21882 + v21878)
  t278 = (v21904 + v21896)
  t279 = (v21906 * v21417)
  t280 = (v21417 | v21876)
  t281 = (v21918 | v21509)
  t282 = (v21925 | v20277)
  t283 = (v21939 * v21950)
  t284 = (v21994 - v21864)
  t285 = (v22010 + v22002)
  t286 = (v21864 + v21850)
  t287 = (v22028 + v22020)
  t288 = (v22012 * v21509)
  t289 = (v22030 + v22038)
  t290 = (v22061 + v21848)
  t291 = (v21896 - v21914)
  t292 = (v22090 + v22082)
  t293 = (v22092 * v21509)
  t294 = (v22082 - v22100)
  t295 = (v22112 + v22104)
  t296 = (v22114 * v20264)
  t297 = (v22104 - v22122)
  t298 = (v22134 + v22126)
  t299 = (v22148 + v21914)
  t300 = (v22156 + v22100)
  t301 = (v22164 + v22122)
  t302 = (v22188 + v22180)
  t303 = (v22190 + v21611)
  t304 = extract<63:56>(v2048)
  t305 = extract<55:48>(v2048)
  t306 = extract<47:40>(v2048)
  t307 = extract<39:32>(v2048)
  t308 = extract<31:24>(v2048)
  t309 = extract<23:16>(v2048)
  t310 = extract<15:8>(v2048)
  t311 = extract<63:56>(v2050)
  t312 = extract<55:48>(v2050)
  t313 = extract<47:40>(v2050)
  t314 = extract<39:32>(v2050)
  t315 = extract<31:24>(v2050)
  t316 = extract<23:16>(v2050)
  t317 = extract<15:8>(v2050)
  t318 = extract<63:56>(v2054)
  t319 = extract<55:48>(v2054)
  t320 = extract<47:40>(v2054)
  t321 = extract<39:32>(v2054)
  t322 = extract<31:24>(v2054)
  t323 = extract<23:16>(v2054)
  t324 = extract<15:8>(v2054)
  t325 = extract<63:56>(v2058)
  t326 = extract<55:48>(v2058)
  t327 = extract<47:40>(v2058)
  t328 = extract<39:32>(v2058)
  t329 = extract<31:24>(v2058)
  t330 = extract<23:16>(v2058)
  t331 = extract<15:8>(v2058)
  t332 = extract<63:56>(v2056)
  t333 = extract<55:48>(v2056)
  t334 = extract<47:40>(v2056)
  t335 = extract<39:32>(v2056)
  t336 = extract<31:24>(v2056)
  t337 = extract<23:16>(v2056)
  t338 = extract<15:8>(v2056)
  t339 = extract<63:56>(v2051)
  t340 = extract<55:48>(v2051)
  t341 = extract<47:40>(v2051)
  t342 = extract<39:32>(v2051)
  t343 = extract<31:24>(v2051)
  t344 = extract<23:16>(v2051)
  t345 = extract<15:8>(v2051)
  t346 = extract<63:56>(v2053)
  t347 = extract<55:48>(v2053)
  t348 = extract<47:40>(v2053)
  t349 = extract<39:32>(v2053)
  t350 = extract<31:24>(v2053)
  t351 = extract<23:16>(v2053)
  t352 = extract<15:8>(v2053)
  t353 = extract<63:56>(v2055)
  t354 = extract<55:48>(v2055)
  t355 = extract<47:40>(v2055)
  t356 = extract<39:32>(v2055)
  t357 = extract<31:24>(v2055)
  t358 = extract<23:16>(v2055)
  t359 = extract<15:8>(v2055)
  t360 = extract<63:56>(v2057)
  t361 = extract<55:48>(v2057)
  t362 = extract<47:40>(v2057)
  t363 = extract<39:32>(v2057)
  t364 = extract<31:24>(v2057)
  t365 = extract<23:16>(v2057)
  t366 = extract<15:8>(v2057)
  t367 = extract<63:56>(v2403)
  t368 = extract<55:48>(v2403)
  t369 = extract<47:40>(v2403)
  t370 = extract<39:32>(v2403)
  t371 = extract<31:24>(v2403)
  t372 = extract<23:16>(v2403)
  t373 = extract<15:8>(v2403)
  t374 = extract<63:56>(v2059)
  t375 = extract<55:48>(v2059)
  t376 = extract<47:40>(v2059)
  t377 = extract<39:32>(v2059)
  t378 = extract<31:24>(v2059)
  t379 = extract<23:16>(v2059)
  t380 = extract<15:8>(v2059)
  t381 = extract<63:56>(v2049)
  t382 = extract<55:48>(v2049)
  t383 = extract<47:40>(v2049)
  t384 = extract<39:32>(v2049)
  t385 = extract<31:24>(v2049)
  t386 = extract<23:16>(v2049)
  t387 = extract<15:8>(v2049)
  t388 = extract<63:56>(v2936)
  t389 = extract<55:48>(v2936)
  t390 = extract<47:40>(v2936)
  t391 = extract<39:32>(v2936)
  t392 = extract<31:24>(v2936)
  t393 = extract<23:16>(v2936)
  t394 = extract<15:8>(v2936)
  t395 = extract<63:56>(v3119)
  t396 = extract<55:48>(v3119)
  t397 = extract<47:40>(v3119)
  t398 = extract<39:32>(v3119)
  t399 = extract<31:24>(v3119)
  t400 = extract<23:16>(v3119)
  t401 = extract<15:8>(v3119)
  t402 = extract<63:56>(v3132)
  t403 = extract<55:48>(v3132)
  t404 = extract<47:40>(v3132)
  t405 = extract<39:32>(v3132)
  t406 = extract<31:24>(v3132)
  t407 = extract<23:16>(v3132)
  t408 = extract<15:8>(v3132)
  t409 = extract<63:56>(v3145)
  t410 = extract<55:48>(v3145)
  t411 = extract<47:40>(v3145)
  t412 = extract<39:32>(v3145)
  t413 = extract<31:24>(v3145)
  t414 = extract<23:16>(v3145)
  t415 = extract<15:8>(v3145)
  t416 = extract<63:56>(v3160)
  t417 = extract<55:48>(v3160)
  t418 = extract<47:40>(v3160)
  t419 = extract<39:32>(v3160)
  t420 = extract<31:24>(v3160)
  t421 = extract<23:16>(v3160)
  t422 = extract<15:8>(v3160)
  t423 = extract<63:56>(v3175)
  t424 = extract<55:48>(v3175)
  t425 = extract<47:40>(v3175)
  t426 = extract<39:32>(v3175)
  t427 = extract<31:24>(v3175)
  t428 = extract<23:16>(v3175)
  t429 = extract<15:8>(v3175)
  t430 = extract<63:56>(v3188)
  t431 = extract<55:48>(v3188)
  t432 = extract<47:40>(v3188)
  t433 = extract<39:32>(v3188)
  t434 = extract<31:24>(v3188)
  t435 = extract<23:16>(v3188)
  t436 = extract<15:8>(v3188)
  t437 = extract<63:56>(v6542)
  t438 = extract<55:48>(v6542)
  t439 = extract<47:40>(v6542)
  t440 = extract<39:32>(v6542)
  t441 = extract<31:24>(v6542)
  t442 = extract<23:16>(v6542)
  t443 = extract<15:8>(v6542)
  t444 = extract<63:56>(v6351)
  t445 = extract<55:48>(v6351)
  t446 = extract<47:40>(v6351)
  t447 = extract<39:32>(v6351)
  t448 = extract<31:24>(v6351)
  t449 = extract<23:16>(v6351)
  t450 = extract<15:8>(v6351)
  t451 = extract<63:56>(v6716)
  t452 = extract<55:48>(v6716)
  t453 = extract<47:40>(v6716)
  t454 = extract<39:32>(v6716)
  t455 = extract<31:24>(v6716)
  t456 = extract<23:16>(v6716)
  t457 = extract<15:8>(v6716)
  t458 = extract<63:56>(v6451)
  t459 = extract<55:48>(v6451)
  t460 = extract<47:40>(v6451)
  t461 = extract<39:32>(v6451)
  t462 = extract<31:24>(v6451)
  t463 = extract<23:16>(v6451)
  t464 = extract<15:8>(v6451)
  t465 = extract<63:56>(v6831)
  t466 = extract<55:48>(v6831)
  t467 = extract<47:40>(v6831)
  t468 = extract<39:32>(v6831)
  t469 = extract<31:24>(v6831)
  t470 = extract<23:16>(v6831)
  t471 = extract<15:8>(v6831)
  t472 = extract<63:56>(v6969)
  t473 = extract<55:48>(v6969)
  t474 = extract<47:40>(v6969)
  t475 = extract<39:32>(v6969)
  t476 = extract<31:24>(v6969)
  t477 = extract<23:16>(v6969)
  t478 = extract<15:8>(v6969)
  t479 = extract<63:56>(v7004)
  t480 = extract<55:48>(v7004)
  t481 = extract<47:40>(v7004)
  t482 = extract<39:32>(v7004)
  t483 = extract<31:24>(v7004)
  t484 = extract<23:16>(v7004)
  t485 = extract<15:8>(v7004)
  t486 = extract<63:56>(v7299)
  t487 = extract<55:48>(v7299)
  t488 = extract<47:40>(v7299)
  t489 = extract<39:32>(v7299)
  t490 = extract<31:24>(v7299)
  t491 = extract<23:16>(v7299)
  t492 = extract<15:8>(v7299)
  t493 = extract<63:56>(v8244)
  t494 = extract<55:48>(v8244)
  t495 = extract<47:40>(v8244)
  t496 = extract<39:32>(v8244)
  t497 = extract<31:24>(v8244)
  t498 = extract<23:16>(v8244)
  t499 = extract<15:8>(v8244)
  t500 = extract<63:56>(v8257)
  t501 = extract<55:48>(v8257)
  t502 = extract<47:40>(v8257)
  t503 = extract<39:32>(v8257)
  t504 = extract<31:24>(v8257)
  t505 = extract<23:16>(v8257)
  t506 = extract<15:8>(v8257)
  t507 = extract<63:56>(v8283)
  t508 = extract<55:48>(v8283)
  t509 = extract<47:40>(v8283)
  t510 = extract<39:32>(v8283)
  t511 = extract<31:24>(v8283)
  t512 = extract<23:16>(v8283)
  t513 = extract<15:8>(v8283)
  t514 = extract<63:56>(v8296)
  t515 = extract<55:48>(v8296)
  t516 = extract<47:40>(v8296)
  t517 = extract<39:32>(v8296)
  t518 = extract<31:24>(v8296)
  t519 = extract<23:16>(v8296)
  t520 = extract<15:8>(v8296)
  t521 = extract<63:56>(v8348)
  t522 = extract<55:48>(v8348)
  t523 = extract<47:40>(v8348)
  t524 = extract<39:32>(v8348)
  t525 = extract<31:24>(v8348)
  t526 = extract<23:16>(v8348)
  t527 = extract<15:8>(v8348)
  t528 = extract<63:56>(v8361)
  t529 = extract<55:48>(v8361)
  t530 = extract<47:40>(v8361)
  t531 = extract<39:32>(v8361)
  t532 = extract<31:24>(v8361)
  t533 = extract<23:16>(v8361)
  t534 = extract<15:8>(v8361)
  t535 = extract<63:56>(v8374)
  t536 = extract<55:48>(v8374)
  t537 = extract<47:40>(v8374)
  t538 = extract<39:32>(v8374)
  t539 = extract<31:24>(v8374)
  t540 = extract<23:16>(v8374)
  t541 = extract<15:8>(v8374)
  t542 = extract<63:56>(v8387)
  t543 = extract<55:48>(v8387)
  t544 = extract<47:40>(v8387)
  t545 = extract<39:32>(v8387)
  t546 = extract<31:24>(v8387)
  t547 = extract<23:16>(v8387)
  t548 = extract<15:8>(v8387)
  t549 = extract<63:56>(v8400)
  t550 = extract<55:48>(v8400)
  t551 = extract<47:40>(v8400)
  t552 = extract<39:32>(v8400)
  t553 = extract<31:24>(v8400)
  t554 = extract<23:16>(v8400)
  t555 = extract<15:8>(v8400)
  t556 = extract<63:56>(v8413)
  t557 = extract<55:48>(v8413)
  t558 = extract<47:40>(v8413)
  t559 = extract<39:32>(v8413)
  t560 = extract<31:24>(v8413)
  t561 = extract<23:16>(v8413)
  t562 = extract<15:8>(v8413)
  t563 = extract<63:56>(v8426)
  t564 = extract<55:48>(v8426)
  t565 = extract<47:40>(v8426)
  t566 = extract<39:32>(v8426)
  t567 = extract<31:24>(v8426)
  t568 = extract<23:16>(v8426)
  t569 = extract<15:8>(v8426)
  t570 = extract<63:56>(v12280)
  t571 = extract<55:48>(v12280)
  t572 = extract<47:40>(v12280)
  t573 = extract<39:32>(v12280)
  t574 = extract<31:24>(v12280)
  t575 = extract<23:16>(v12280)
  t576 = extract<15:8>(v12280)
  t577 = (v13472 - v13479)
  t578 = (extract<31:0>(v13496) & extract<31:0>(v13419))
  t579 = extract<63:56>(v13546)
  t580 = extract<55:48>(v13546)
  t581 = extract<47:40>(v13546)
  t582 = extract<39:32>(v13546)
  t583 = extract<31:24>(v13546)
  t584 = extract<23:16>(v13546)
  t585 = extract<15:8>(v13546)
  t586 = extract<63:56>(v14285)
  t587 = extract<55:48>(v14285)
  t588 = extract<47:40>(v14285)
  t589 = extract<39:32>(v14285)
  t590 = extract<31:24>(v14285)
  t591 = extract<23:16>(v14285)
  t592 = extract<15:8>(v14285)
  t593 = extract<63:56>(v15084)
  t594 = extract<55:48>(v15084)
  t595 = extract<47:40>(v15084)
  t596 = extract<39:32>(v15084)
  t597 = extract<31:24>(v15084)
  t598 = extract<23:16>(v15084)
  t599 = extract<15:8>(v15084)
  t600 = extract<63:56>(v15490)
  t601 = extract<55:48>(v15490)
  t602 = extract<47:40>(v15490)
  t603 = extract<39:32>(v15490)
  t604 = extract<31:24>(v15490)
  t605 = extract<23:16>(v15490)
  t606 = extract<15:8>(v15490)
  t607 = extract<63:56>(v15664)
  t608 = extract<55:48>(v15664)
  t609 = extract<47:40>(v15664)
  t610 = extract<39:32>(v15664)
  t611 = extract<31:24>(v15664)
  t612 = extract<23:16>(v15664)
  t613 = extract<15:8>(v15664)
  t614 = extract<63:56>(v16219)
  t615 = extract<55:48>(v16219)
  t616 = extract<47:40>(v16219)
  t617 = extract<39:32>(v16219)
  t618 = extract<31:24>(v16219)
  t619 = extract<23:16>(v16219)
  t620 = extract<15:8>(v16219)
  t621 = (extract<31:0>(v16244) * 0xcb60bea9)
  t622 = extract<63:56>(v16455)
  t623 = extract<55:48>(v16455)
  t624 = extract<47:40>(v16455)
  t625 = extract<39:32>(v16455)
  t626 = extract<31:24>(v16246)
  t627 = extract<23:16>(v16246)
  t628 = extract<15:8>(v16246)
  t629 = extract<63:56>(v17407)
  t630 = extract<55:48>(v17407)
  t631 = extract<47:40>(v17407)
  t632 = extract<39:32>(v17407)
  t633 = extract<31:24>(v17407)
  t634 = extract<23:16>(v17407)
  t635 = extract<15:8>(v17407)
  t636 = extract<63:56>(v17755)
  t637 = extract<55:48>(v17755)
  t638 = extract<47:40>(v17755)
  t639 = extract<39:32>(v17755)
  t640 = extract<31:24>(v17755)
  t641 = extract<23:16>(v17755)
  t642 = extract<15:8>(v17755)
  t643 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v17418, v17419, v17420, v17421, v17422, v17423, v17424, v17425)
  t644 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t645 = concat(v16499, v16500, v16501, v16502, v16503, v16504, v16505, v16506, v16464, v16465, v16466, v16467, v16468, v16469, v16470, v16471)
  t646 = concat(v16228, v16229, v16230, v16231, v16232, v16233, v16234, v16235, v16055, v16056, v16057, v16058, v16059, v16060, v16061, v16062)
  t647 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v15673, v15674, v15675, v15676, v15677, v15678, v15679, v15680)
  t648 = concat(v15512, v15513, v15514, v15515, v15516, v15517, v15518, v15519, v15501, v15502, v15503, v15504, v15505, v15506, v15507, v15508)
  t649 = extract<63:56>(v18844)
  t650 = extract<55:48>(v18844)
  t651 = extract<47:40>(v18844)
  t652 = extract<39:32>(v18844)
  t653 = extract<31:24>(v18844)
  t654 = extract<23:16>(v18844)
  t655 = extract<15:8>(v18844)
  t656 = extract<63:56>(v18865)
  t657 = extract<55:48>(v18865)
  t658 = extract<47:40>(v18865)
  t659 = extract<39:32>(v18865)
  t660 = extract<31:24>(v18865)
  t661 = extract<23:16>(v18865)
  t662 = extract<15:8>(v18865)
  t663 = extract<63:56>(v18004)
  t664 = extract<55:48>(v18004)
  t665 = extract<47:40>(v18004)
  t666 = extract<39:32>(v18004)
  t667 = extract<31:24>(v18004)
  t668 = extract<23:16>(v18004)
  t669 = extract<15:8>(v18004)
  t670 = (v18928 - v18930)
  t671 = (v18928 - v18960)
  t672 = extract<63:56>(v19027)
  t673 = extract<55:48>(v19027)
  t674 = extract<47:40>(v19027)
  t675 = extract<39:32>(v19027)
  t676 = extract<31:24>(v19027)
  t677 = extract<23:16>(v19027)
  t678 = extract<15:8>(v19027)
  t679 = (v18928 - v19042)
  t680 = extract<63:56>(v19109)
  t681 = extract<55:48>(v19109)
  t682 = extract<47:40>(v19109)
  t683 = extract<39:32>(v19109)
  t684 = extract<31:24>(v19109)
  t685 = extract<23:16>(v19109)
  t686 = extract<15:8>(v19109)
  t687 = (v18928 - v19124)
  t688 = (v18928 - v19138)
  t689 = extract<31:0>(v19155)
  t690 = extract<31:0>(v18928)
  t691 = (v19268 & extract<31:0>(v19155))
  t692 = extract<63:56>(v19272)
  t693 = extract<55:48>(v19272)
  t694 = extract<47:40>(v19272)
  t695 = extract<39:32>(v19272)
  t696 = extract<31:24>(v19271)
  t697 = extract<23:16>(v19271)
  t698 = extract<15:8>(v19271)
  t699 = extract<63:56>(v19658)
  t700 = extract<55:48>(v19658)
  t701 = extract<47:40>(v19658)
  t702 = extract<39:32>(v19658)
  t703 = extract<31:24>(v19658)
  t704 = extract<23:16>(v19658)
  t705 = extract<15:8>(v19658)
  t706 = (extract<7:0>(v18928) & (((~(v18971) & ~(v18975)) == 1) ? 0x1 : 0x0))
  t707 = (v19837 - v19844)
  t708 = (((v19775 == 1) ? 0x1 : 0x0) & (((~(v18971) & ~(v18975)) == 1) ? 0x1 : 0x0))
  t709 = zext<?>(v19858)
  t710 = (extract<31:0>(v19856) & v19859)
  t711 = extract<63:56>(v19863)
  t712 = extract<55:48>(v19863)
  t713 = extract<47:40>(v19863)
  t714 = extract<39:32>(v19863)
  t715 = extract<31:24>(v19862)
  t716 = extract<23:16>(v19862)
  t717 = extract<15:8>(v19862)
  t718 = extract<31:0>(v20170)
  t719 = extract<63:56>(v18928)
  t720 = extract<55:48>(v18928)
  t721 = extract<47:40>(v18928)
  t722 = extract<39:32>(v18928)
  t723 = extract<31:24>(v18928)
  t724 = extract<23:16>(v18928)
  t725 = extract<15:8>(v18928)
  t726 = (((v19128 == 1) ? 0x1 : 0x0) | (extract<7:0>(v18928) & (((~(v18971) & ~(v18975)) == 1) ? 0x1 : 0x0)))
  t727 = zext<?>(v20220)
  t728 = extract<63:56>(v20224)
  t729 = extract<55:48>(v20224)
  t730 = extract<47:40>(v20224)
  t731 = extract<39:32>(v20224)
  t732 = extract<31:24>(v20224)
  t733 = extract<23:16>(v20224)
  t734 = extract<15:8>(v20224)
  t735 = ((((~(v19053) & ~(v19057)) == 1) ? 0x1 : 0x0) & extract<7:0>(v20175))
  t736 = zext<?>(v20262)
  t737 = extract<63:56>(v20264)
  t738 = extract<55:48>(v20264)
  t739 = extract<47:40>(v20264)
  t740 = extract<39:32>(v20264)
  t741 = extract<31:24>(v20263)
  t742 = extract<23:16>(v20263)
  t743 = extract<15:8>(v20263)
  t744 = extract<63:56>(v20277)
  t745 = extract<55:48>(v20277)
  t746 = extract<47:40>(v20277)
  t747 = extract<39:32>(v20277)
  t748 = (extract<31:0>(v20387) * 0xffffffae)
  t749 = (v20405 + extract<95:64>((zext<?>(v20396) * 0xa0cb6b1000000000)))
  t750 = extract<63:56>(v20419)
  t751 = extract<55:48>(v20419)
  t752 = extract<47:40>(v20419)
  t753 = extract<39:32>(v20419)
  t754 = extract<31:24>(v20419)
  t755 = extract<23:16>(v20419)
  t756 = extract<15:8>(v20419)
  t757 = extract<63:56>(v20440)
  t758 = extract<55:48>(v20440)
  t759 = extract<47:40>(v20440)
  t760 = extract<39:32>(v20440)
  t761 = extract<31:24>(v20440)
  t762 = extract<23:16>(v20440)
  t763 = extract<15:8>(v20440)
  t764 = ((extract<95:64>((zext<?>(v20470) * 0x5f00ecbaea0cb6b1)) + v20410) + zext<?>(v20481))
  t765 = (v20487 << 0x1c)
  t766 = (v20534 | extract<31:0>(v20527))
  t767 = (extract<31:0>(v20573) & 0x3824532)
  t768 = (v20566 - v20559)
  t769 = (extract<31:0>(v20603) | v20580)
  t770 = (v20559 - v20552)
  t771 = (v20542 + zext<?>(v20615))
  t772 = (v20621 - v20605)
  t773 = (v20630 + 0x9c12299)
  t774 = extract<63:56>(v20952)
  t775 = extract<55:48>(v20952)
  t776 = extract<47:40>(v20952)
  t777 = extract<39:32>(v20952)
  t778 = extract<31:24>(v20952)
  t779 = extract<23:16>(v20952)
  t780 = extract<15:8>(v20952)
  t781 = extract<63:56>(v20978)
  t782 = extract<55:48>(v20978)
  t783 = extract<47:40>(v20978)
  t784 = extract<39:32>(v20978)
  t785 = extract<31:24>(v20978)
  t786 = extract<23:16>(v20978)
  t787 = extract<15:8>(v20978)
  t788 = extract<63:56>(v20699)
  t789 = extract<55:48>(v20699)
  t790 = extract<47:40>(v20699)
  t791 = extract<39:32>(v20699)
  t792 = extract<31:24>(v20699)
  t793 = extract<23:16>(v20699)
  t794 = extract<15:8>(v20699)
  t795 = zext<?>(v21415)
  t796 = extract<63:56>(v21611)
  t797 = extract<55:48>(v21611)
  t798 = extract<47:40>(v21611)
  t799 = extract<39:32>(v21611)
  t800 = extract<31:24>(v21611)
  t801 = extract<23:16>(v21611)
  t802 = extract<15:8>(v21611)
  t803 = extract<63:56>(v21704)
  t804 = extract<55:48>(v21704)
  t805 = extract<47:40>(v21704)
  t806 = extract<39:32>(v21704)
  t807 = extract<31:24>(v21704)
  t808 = extract<23:16>(v21704)
  t809 = extract<15:8>(v21704)
  t810 = ~(extract<7:0>(v21756))
  t811 = zext<?>(v21760)
  t812 = (v21761 & 0x1)
  t813 = extract<63:56>(v21816)
  t814 = extract<55:48>(v21816)
  t815 = extract<47:40>(v21816)
  t816 = extract<39:32>(v21816)
  t817 = extract<31:24>(v21816)
  t818 = extract<23:16>(v21816)
  t819 = extract<15:8>(v21816)
  t820 = extract<63:56>(v21341)
  t821 = extract<55:48>(v21341)
  t822 = extract<47:40>(v21341)
  t823 = extract<39:32>(v21341)
  t824 = extract<31:24>(v21341)
  t825 = extract<23:16>(v21341)
  t826 = extract<15:8>(v21341)
  t827 = extract<63:56>(v21962)
  t828 = extract<55:48>(v21962)
  t829 = extract<47:40>(v21962)
  t830 = extract<39:32>(v21962)
  t831 = extract<31:24>(v21962)
  t832 = extract<23:16>(v21962)
  t833 = extract<15:8>(v21962)
  t834 = extract<63:56>(v22042)
  t835 = extract<55:48>(v22042)
  t836 = extract<47:40>(v22042)
  t837 = extract<39:32>(v22042)
  t838 = extract<31:24>(v22042)
  t839 = extract<23:16>(v22042)
  t840 = extract<15:8>(v22042)
  t841 = extract<63:56>(v22063)
  t842 = extract<55:48>(v22063)
  t843 = extract<47:40>(v22063)
  t844 = extract<39:32>(v22063)
  t845 = extract<31:24>(v22063)
  t846 = extract<23:16>(v22063)
  t847 = extract<15:8>(v22063)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1413562b1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14089a719: mov rbp, rsp
    rbp = v2770;

    // 0x14089a723: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x14089a763: mov r9, rdx
    r9 = v2850;

    // 0x14089a766: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14089a775: mov rcx, rdx
    rcx = v2856;

    // 0x14089a778: mov rbx, rdx
    rbx = v2856;

    // 0x14089a77e: mov rdx, rcx
    rdx = v2862;

    // 0x14089a791: imul rsi, r9
    rsi = v2882;

    // 0x14089a795: mov r10, r9
    r10 = v2852;

    // 0x14089a79f: mov r9, rdi
    r9 = v2854;

    // 0x14089a7bc: xor rdi, qword ptr [r12 + 0x150]
    rdi = t1;

    // 0x14089a7e8: imul rdx, r10
    rdx = v2981;

    // 0x14089a82d: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14089a845: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14089a851: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14089a85a: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14089a869: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x14089a871: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14089a880: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14089a888: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14089a897: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14089a8f7: mov rax, r15
    rax = v3290;

    // 0x14089a90e: mov r11, rsi
    r11 = v3173;

    // 0x14089a911: xor r11, r12
    r11 = v3330;

    // 0x14089a918: mov rcx, r11
    rcx = v3341;

    // 0x14089a91f: mov r14, r11
    r14 = v3341;

    // 0x14089a947: mov r11, rsi
    r11 = v3173;

    // 0x14089a94a: xor r11, rax
    r11 = v3391;

    // 0x14089a951: mov rcx, r11
    rcx = v3402;

    // 0x14089a958: mov rdx, r11
    rdx = v3402;

    // 0x14089a983: mov r14, rsi
    r14 = v3173;

    // 0x14089a986: xor r14, r11
    r14 = v3458;

    // 0x14089a98d: mov rcx, r14
    rcx = v3469;

    // 0x14089a994: mov r12, r14
    r12 = v3469;

    // 0x14089a99b: shr r12, cl
    r12 = v3484;

    // 0x14089a9bc: imul r9, qword ptr [rbp - 8]
    r9 = v3271;

    // 0x14089a9c1: mov r14, r13
    r14 = v3158;

    // 0x14089a9d1: or rcx, rax
    rcx = v3451;

    // 0x14089a9e2: mov rax, rsi
    rax = v3173;

    // 0x14089a9e5: mov r13, rsi
    r13 = v3173;

    // 0x14089a9e8: xor rax, r8
    rax = v3568;

    // 0x14089a9ef: mov rcx, rax
    rcx = v3581;

    // 0x14089a9f6: mov r11, rax
    r11 = v3581;

    // 0x14089aa4d: imul rbx, rax
    rbx = v3372;

    // 0x14089aa51: mov r9, rax
    r9 = v3666;

    // 0x14089aa61: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2792;

    // 0x14089aa88: imul rdx, r9
    rdx = v3726;

    // 0x14089aaa0: mov r10, qword ptr [rbp - 0x18]
    r10 = v3222;

    // 0x14089aadf: mov r12, qword ptr [rbp - 8]
    r12 = v3106;

    // 0x14089aae3: imul rcx, r12
    rcx = v3697;

    // 0x14089aae7: mov rdi, r11
    rdi = v3649;

    // 0x14089aaf5: imul rsi, r12
    rsi = v3767;

    // 0x14089ab04: imul rdx, qword ptr [rbp - 0x10]
    rdx = v3796;

    // 0x14089ab20: imul r8, r9
    r8 = v3833;

    // 0x14089ab2c: mov r9, r13
    r9 = v3572;

    // 0x14089ab32: mov rbx, r13
    rbx = v3572;

    // 0x14089ab43: mov r8, r10
    r8 = v3967;

    // 0x14089ab51: add r8, r14
    r8 = v3980;

    // 0x14089ab5b: mov rax, rsi
    rax = v3992;

    // 0x14089ab62: add rax, r8
    rax = v3984;

    // 0x14089ab7f: mov r11, rax
    r11 = v4005;

    // 0x14089ab85: mov rcx, rax
    rcx = v4005;

    // 0x14089ab88: add rax, rdx
    rax = v4029;

    // 0x14089ab8b: add r11, r11
    r11 = v4033;

    // 0x14089ab8e: mov rdx, rax
    rdx = v4042;

    // 0x14089ab91: sub rax, r11
    rax = v4042;

    // 0x14089ab9f: add r9, r11
    r9 = v4068;

    // 0x14089aba6: mov r11, r13
    r11 = v3572;

    // 0x14089abb4: add r11, r10
    r11 = v4082;

    // 0x14089abb7: add r11, r9
    r11 = v4074;

    // 0x14089abbe: add rsi, r11
    rsi = v4110;

    // 0x14089abc1: imul rdi, r12
    rdi = v3932;

    // 0x14089abdc: mov r9, r15
    r9 = v4022;

    // 0x14089abfe: mov r10, rdi
    r10 = v4209;

    // 0x14089ac4c: mov r14, qword ptr [rbp - 0x30]
    r14 = v2792;

    // 0x14089ac78: mov rsi, r13
    rsi = v3572;

    // 0x14089ac7b: xor rsi, rdx
    rsi = v4394;

    // 0x14089ac82: mov rcx, rsi
    rcx = v4405;

    // 0x14089ac89: mov rax, rsi
    rax = v4405;

    // 0x14089aca0: mov rdi, r13
    rdi = v3572;

    // 0x14089aca3: xor rdi, rsi
    rdi = v4441;

    // 0x14089acaa: mov rcx, rdi
    rcx = v4452;

    // 0x14089acb1: mov r8, rdi
    r8 = v4452;

    // 0x14089acd0: mov rsi, r13
    rsi = v3572;

    // 0x14089acd3: xor rsi, rdx
    rsi = v4496;

    // 0x14089acda: mov rcx, rsi
    rcx = v4507;

    // 0x14089ace1: mov rdi, rsi
    rdi = v4507;

    // 0x14089acf2: imul r10, qword ptr [rbp - 8]
    r10 = v4386;

    // 0x14089ad11: mov r11, r8
    r11 = v4570;

    // 0x14089ad21: mov r9, rcx
    r9 = v4602;

    // 0x14089ad4c: mov rdi, r13
    rdi = v3572;

    // 0x14089ad4f: xor rdi, rsi
    rdi = v4651;

    // 0x14089ad56: mov rcx, rdi
    rcx = v4662;

    // 0x14089ad5d: mov r8, rdi
    r8 = v4662;

    // 0x14089ad96: mov r8, r13
    r8 = v3572;

    // 0x14089ad99: xor r8, rdi
    r8 = v4738;

    // 0x14089ada0: mov rcx, r8
    rcx = v4749;

    // 0x14089ada7: mov r10, r8
    r10 = v4749;

    // 0x14089addd: imul r9, rdx
    r9 = v4579;

    // 0x14089adeb: mov rsi, r13
    rsi = v3572;

    // 0x14089adee: xor rsi, rdx
    rsi = v4848;

    // 0x14089adf5: mov rcx, rsi
    rcx = v4859;

    // 0x14089adfc: mov rax, rsi
    rax = v4859;

    // 0x14089ae13: mov r8, r13
    r8 = v3572;

    // 0x14089ae16: xor r8, rdi
    r8 = v4895;

    // 0x14089ae1d: mov rcx, r8
    rcx = v4906;

    // 0x14089ae24: mov rsi, r8
    rsi = v4906;

    // 0x14089ae46: mov rdi, r13
    rdi = v3572;

    // 0x14089ae49: xor rdi, rdx
    rdi = v4957;

    // 0x14089ae50: mov rcx, rdi
    rcx = v4968;

    // 0x14089ae57: mov r8, rdi
    r8 = v4968;

    // 0x14089ae85: mov rbx, r14
    rbx = v4348;

    // 0x14089ae8a: mov r8, qword ptr [rbp - 0x10]
    r8 = v2852;

    // 0x14089aea5: imul r10, rsi
    r10 = v5067;

    // 0x14089aeb9: mov rdi, r13
    rdi = v3572;

    // 0x14089aebc: xor rdi, rsi
    rdi = v5088;

    // 0x14089aec3: mov rcx, rdi
    rcx = v5099;

    // 0x14089aeca: mov r11, rdi
    r11 = v5099;

    // 0x14089aedb: mov rsi, r8
    rsi = v5037;

    // 0x14089aef6: mov r8, rdx
    r8 = v5172;

    // 0x14089af07: mov rdi, r13
    rdi = v3572;

    // 0x14089af0a: xor rdi, rsi
    rdi = v5178;

    // 0x14089af11: mov rcx, rdi
    rcx = v5189;

    // 0x14089af18: mov r11, rdi
    r11 = v5189;

    // 0x14089af25: mov r14, r8
    r14 = v5218;

    // 0x14089af3d: mov rax, r11
    rax = v5249;

    // 0x14089af43: mov rdi, r9
    rdi = v5057;

    // 0x14089af57: mov rsi, r13
    rsi = v3572;

    // 0x14089af5a: xor rsi, rdx
    rsi = v5298;

    // 0x14089af61: mov rcx, rsi
    rcx = v5309;

    // 0x14089af68: mov r15, rsi
    r15 = v5309;

    // 0x14089af90: mov rdx, r13
    rdx = v3572;

    // 0x14089af93: xor rdx, rax
    rdx = v5359;

    // 0x14089af9a: mov rcx, rdx
    rcx = v5370;

    // 0x14089afa1: mov rsi, rdx
    rsi = v5370;

    // 0x14089afcc: mov rsi, r13
    rsi = v3572;

    // 0x14089afcf: mov r9, r13
    r9 = v3572;

    // 0x14089afd2: xor rsi, rdx
    rsi = v5426;

    // 0x14089afd9: mov rcx, rsi
    rcx = v5439;

    // 0x14089afe0: mov r11, rsi
    r11 = v5439;

    // 0x14089b008: mov r14, qword ptr [rbp - 8]
    r14 = v3106;

    // 0x14089b00f: lea rsi, [r10 + r8]
    rsi = v5075;

    // 0x14089b02b: imul rdi, rdx
    rdi = v5522;

    // 0x14089b03f: mov rax, r13
    rax = v3572;

    // 0x14089b042: xor rax, r11
    rax = v5556;

    // 0x14089b049: mov rcx, rax
    rcx = v5567;

    // 0x14089b050: mov r13, rax
    r13 = v5567;

    // 0x14089b05a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3891;

    // 0x14089b05e: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v4133;

    // 0x14089b065: mov r12, qword ptr [rbp - 0x90]
    r12 = v4551;

    // 0x14089b0a8: mov r13, r9
    r13 = v5430;

    // 0x14089b0ab: xor r13, rdx
    r13 = v5661;

    // 0x14089b0b2: mov rcx, r13
    rcx = v5683;

    // 0x14089b0b9: mov rax, r13
    rax = v5683;

    // 0x14089b0cd: mov r12, qword ptr [rbp - 0x80]
    r12 = v5057;

    // 0x14089b0d7: sub rax, r8
    rax = v5740;

    // 0x14089b0e7: xor r9, rdx
    r9 = v5764;

    // 0x14089b0ee: mov rcx, r9
    rcx = v5773;

    // 0x14089b0f5: mov r15, r9
    r15 = v5773;

    // 0x14089b10c: mov r11, qword ptr [rbp - 0x20]
    r11 = v3695;

    // 0x14089b121: mov rax, r15
    rax = v5832;

    // 0x14089b12a: sub rax, r8
    rax = v5849;

    // 0x14089b134: sub rax, rcx
    rax = v5869;

    // 0x14089b14b: add rsi, rcx
    rsi = v5903;

    // 0x14089b15b: imul rdx, r11
    rdx = v5887;

    // 0x14089b15f: mov r12, r11
    r12 = v5814;

    // 0x14089b173: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2915;

    // 0x14089b189: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3119;

    // 0x14089b190: imul rdx, r9
    rdx = t2;

    // 0x14089b1a2: add rdx, r8
    rdx = t3;

    // 0x14089b1a7: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4718;

    // 0x14089b1b8: mov r10, qword ptr [rbp - 0x18]
    r10 = v4813;

    // 0x14089b1c7: sub rax, rdx
    rax = v5958;

    // 0x14089b1ca: add rsi, r9
    rsi = t4;

    // 0x14089b1cd: add rsi, rax
    rsi = t5;

    // 0x14089b1d0: mov r14, qword ptr [rbp - 0x88]
    r14 = v4209;

    // 0x14089b1db: add r14, qword ptr [rbp - 0xc0]
    r14 = v4022;

    // 0x14089b1e2: mov r10, qword ptr [rbp - 0x58]
    r10 = v4602;

    // 0x14089b1ea: sub r8, r10
    r8 = v5976;

    // 0x14089b1ed: add r14, r8
    r14 = v6075;

    // 0x14089b1f0: sub r14, rdx
    r14 = v6083;

    // 0x14089b1f3: imul r14, qword ptr [rbp - 0x50]
    r14 = v6091;

    // 0x14089b1f8: sub rsi, r10
    rsi = v6044;

    // 0x14089b1fb: sub rsi, r14
    rsi = t6;

    // 0x14089b1fe: mov r11, qword ptr [rbp - 0x30]
    r11 = v2792;

    // 0x14089b20b: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3857;

    // 0x14089b212: mov rax, r13
    rax = v6138;

    // 0x14089b222: imul rcx, r9
    rcx = t7;

    // 0x14089b226: add rax, r8
    rax = v6075;

    // 0x14089b229: add rcx, r8
    rcx = t8;

    // 0x14089b22c: sub rax, rdx
    rax = v6155;

    // 0x14089b22f: sub rcx, rdx
    rcx = v6163;

    // 0x14089b232: add rdx, rdi
    rdx = v5964;

    // 0x14089b235: add rdx, r10
    rdx = v6187;

    // 0x14089b238: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5218;

    // 0x14089b240: sub rax, rdi
    rax = v6171;

    // 0x14089b246: sub rcx, rdi
    rcx = v6179;

    // 0x14089b249: sub rcx, r14
    rcx = t9;

    // 0x14089b24f: sub rsi, rdi
    rsi = v6111;

    // 0x14089b252: add rdx, rdi
    rdx = v6241;

    // 0x14089b25a: sub rsi, rax
    rsi = v6249;

    // 0x14089b25d: sub rcx, rax
    rcx = v6233;

    // 0x14089b260: add rdx, rax
    rdx = v6257;

    // 0x14089b263: mov r8, rbx
    r8 = v5654;

    // 0x14089b26e: sub rcx, rsi
    rcx = v6277;

    // 0x14089b271: add rdx, rsi
    rdx = v6285;

    // 0x14089b285: imul rcx, r12
    rcx = v6310;

    // 0x14089b289: add rbx, rcx
    rbx = v6347;

    // 0x14089b296: mov rdx, r11
    rdx = v6119;

    // 0x14089b29c: mov rax, qword ptr [rbp - 0xf8]
    rax = v3145;

    // 0x14089b2a3: sub rax, rcx
    rax = t10;

    // 0x14089b2b0: add rdi, rax
    rdi = t11;

    // 0x14089b2cc: or r11, r8
    r11 = v6293;

    // 0x14089b2cf: mov rax, qword ptr [rbp - 0x38]
    rax = v3061;

    // 0x14089b2d3: or rax, r11
    rax = v6413;

    // 0x14089b2da: or r12, rax
    r12 = v5933;

    // 0x14089b2dd: imul rdi, r12
    rdi = v6382;

    // 0x14089b2e1: add rsi, rdi
    rsi = t12;

    // 0x14089b2e4: mov rax, r13
    rax = v6138;

    // 0x14089b2e7: mov r9, r13
    r9 = v6138;

    // 0x14089b311: or r8, r14
    r8 = v6499;

    // 0x14089b31b: mov rax, qword ptr [rbp - 0x68]
    rax = v2936;

    // 0x14089b31f: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3132;

    // 0x14089b323: sub rdx, rax
    rdx = t13;

    // 0x14089b326: imul rdx, r12
    rdx = v6530;

    // 0x14089b32a: add rdx, rax
    rdx = t14;

    // 0x14089b378: mov r10, qword ptr [rbp - 0x100]
    r10 = v2673;

    // 0x14089b37f: mov r14, qword ptr [rbp - 8]
    r14 = v5935;

    // 0x14089b38a: mov rax, qword ptr [rbp - 0x40]
    rax = v6542;

    // 0x14089b3b2: or rax, r9
    rax = v6765;

    // 0x14089b3bf: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3160;

    // 0x14089b3c6: imul rcx, rdx
    rcx = t15;

    // 0x14089b3ca: sub rdx, rax
    rdx = v6781;

    // 0x14089b3cd: mov r9, qword ptr [rbp - 0x38]
    r9 = v6422;

    // 0x14089b3d5: sub rcx, rax
    rcx = v6783;

    // 0x14089b3d8: add rax, rdx
    rax = v6797;

    // 0x14089b3db: sub rcx, rdx
    rcx = v6801;

    // 0x14089b3de: mov r8, qword ptr [rbp - 0x20]
    r8 = v5933;

    // 0x14089b3e2: imul rcx, r8
    rcx = v6817;

    // 0x14089b3e6: add rcx, rax
    rcx = v6827;

    // 0x14089b3f0: mov rax, qword ptr [rbp - 0x120]
    rax = v2820;

    // 0x14089b3f7: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5530;

    // 0x14089b3fb: or rax, rdi
    rax = v6852;

    // 0x14089b3fe: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5218;

    // 0x14089b402: or rax, rsi
    rax = v6854;

    // 0x14089b405: or rax, r11
    rax = v6863;

    // 0x14089b40b: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5430;

    // 0x14089b412: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4339;

    // 0x14089b41c: imul rcx, rax
    rcx = v6888;

    // 0x14089b434: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3175;

    // 0x14089b43b: imul rax, rcx
    rax = t16;

    // 0x14089b43f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2936;

    // 0x14089b443: sub rcx, rdx
    rcx = t17;

    // 0x14089b44a: sub rax, rdx
    rax = t18;

    // 0x14089b44d: add rdx, rcx
    rdx = v6927;

    // 0x14089b450: sub rax, rcx
    rax = v6941;

    // 0x14089b453: imul rax, r8
    rax = v6957;

    // 0x14089b457: add rax, rdx
    rax = t19;

    // 0x14089b461: mov rax, qword ptr [rbp - 0x118]
    rax = v3188;

    // 0x14089b468: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3874;

    // 0x14089b46f: sub rax, rcx
    rax = v6988;

    // 0x14089b472: imul rax, r12
    rax = v6992;

    // 0x14089b476: add rax, rcx
    rax = v7000;

    // 0x14089b4a0: sub rax, rcx
    rax = v7037;

    // 0x14089b4a8: add rax, rcx
    rax = v7033;

    // 0x14089b4ab: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5249;

    // 0x14089b4b2: sub rdx, rax
    rdx = v7059;

    // 0x14089b4c6: sub r15, rax
    r15 = v5832;

    // 0x14089b4c9: sub r15, rcx
    r15 = v7083;

    // 0x14089b4d9: add rax, qword ptr [rbp - 0x78]
    rax = v3091;

    // 0x14089b4dd: add rax, rcx
    rax = v7109;

    // 0x14089b4ed: imul rdx, r8
    rdx = v7101;

    // 0x14089b505: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5039;

    // 0x14089b509: imul rax, rdx
    rax = v7158;

    // 0x14089b517: imul rcx, rdx
    rcx = v7166;

    // 0x14089b52c: mov r9, qword ptr [rbp - 0x28]
    r9 = v5654;

    // 0x14089b530: or r9, rdi
    r9 = v6852;

    // 0x14089b533: sub rcx, rdx
    rcx = v7168;

    // 0x14089b543: imul rsi, r9
    rsi = v7205;

    // 0x14089b557: imul rdi, r8
    rdi = v7227;

    // 0x14089b55f: add rax, rdx
    rax = v7239;

    // 0x14089b578: mov r12, r10
    r12 = v6690;

    // 0x14089b582: pop rbp
    rbp = v2057;

    // 0x140f9205f: mov rbp, rsp
    rbp = v7304;

    // 0x140f92069: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140f92071: mov r8, qword ptr [r12 + 0xf0]
    r8 = v6900;

    // 0x140f92080: mov r11, qword ptr [r12 + 0x198]
    r11 = v7139;

    // 0x140f920a8: mov rdi, rsi
    rdi = v7369;

    // 0x140f920b5: mov rcx, rax
    rcx = v7375;

    // 0x140f920d3: add rdx, rsi
    rdx = v7418;

    // 0x140f92119: mov rdi, r9
    rdi = v7326;

    // 0x140f9211f: add rsi, rcx
    rsi = v7508;

    // 0x140f9213a: mov rcx, rdi
    rcx = v7506;

    // 0x140f92173: mov r10, r8
    r10 = v7602;

    // 0x140f92176: mov r14, r8
    r14 = v7602;

    // 0x140f92179: xor r10, r9
    r10 = v7604;

    // 0x140f92180: mov rcx, r10
    rcx = v7617;

    // 0x140f92187: mov r8, r10
    r8 = v7617;

    // 0x140f9219e: mov rbx, r14
    rbx = v7608;

    // 0x140f921a1: xor rbx, r10
    rbx = v7653;

    // 0x140f921a8: mov rcx, rbx
    rcx = v7664;

    // 0x140f921af: mov rax, rbx
    rax = v7664;

    // 0x140f921d8: mov r10, r14
    r10 = v7608;

    // 0x140f921db: xor r10, r9
    r10 = v7715;

    // 0x140f921e2: mov rcx, r10
    rcx = v7737;

    // 0x140f921e9: mov rbx, r10
    rbx = v7737;

    // 0x140f9221e: mov r8, r15
    r8 = v7524;

    // 0x140f9223d: mov r10, r14
    r10 = v7608;

    // 0x140f92240: xor r10, r9
    r10 = v7841;

    // 0x140f92247: mov rcx, r10
    rcx = v7852;

    // 0x140f9224e: mov r14, r10
    r14 = v7852;

    // 0x140f92281: add r11, r8
    r11 = v7817;

    // 0x140f9228e: mov rax, qword ptr [rbp - 0x60]
    rax = v7341;

    // 0x140f92299: mov rcx, r15
    rcx = v7524;

    // 0x140f922bc: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7587;

    // 0x140f922cd: mov r10, rdi
    r10 = v8019;

    // 0x140f922d0: xor r10, r8
    r10 = v8026;

    // 0x140f922d7: mov rcx, r10
    rcx = v8037;

    // 0x140f922de: mov r9, r10
    r9 = v8037;

    // 0x140f922f5: mov rbx, rdi
    rbx = v8019;

    // 0x140f922f8: xor rbx, r10
    rbx = v8073;

    // 0x140f922ff: mov rcx, rbx
    rcx = v8084;

    // 0x140f92306: mov r14, rbx
    r14 = v8084;

    // 0x140f9231b: mov r15, qword ptr [rbp - 0x38]
    r15 = v7371;

    // 0x140f92333: mov r13, r14
    r13 = v8124;

    // 0x140f9235b: mov rbx, rdi
    rbx = v8019;

    // 0x140f92365: xor rbx, r9
    rbx = v8180;

    // 0x140f9236c: mov rcx, rbx
    rcx = v8202;

    // 0x140f92373: mov r10, rbx
    r10 = v8202;

    // 0x140f9237d: mov rcx, qword ptr [r12]
    rcx = v6692;

    // 0x140f92388: mov rcx, qword ptr [r12 + 8]
    rcx = v6351;

    // 0x140f92394: mov rcx, qword ptr [r12 + 0x30]
    rcx = v6716;

    // 0x140f923ac: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140f923b8: mov rcx, qword ptr [r12 + 0x88]
    rcx = v6451;

    // 0x140f923c7: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140f923f4: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v6831;

    // 0x140f92403: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140f92412: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140f92421: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140f92430: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140f9243f: mov rcx, qword ptr [r12 + 0x158]
    rcx = v6969;

    // 0x140f9244e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v7004;

    // 0x140f92467: mov rax, qword ptr [rbp - 0x58]
    rax = v7445;

    // 0x140f924a4: xor rdi, rdx
    rdi = v8511;

    // 0x140f924ab: mov rcx, rdi
    rcx = v8520;

    // 0x140f924b2: mov r9, rdi
    r9 = v8520;

    // 0x140f924f5: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7947;

    // 0x140f92517: mov rcx, rdx
    rcx = v8650;

    // 0x140f9251a: mov r9, rdx
    r9 = v8650;

    // 0x140f92521: imul rcx, qword ptr [rbp - 0x20]
    rcx = v7996;

    // 0x140f92531: add r8, rsi
    r8 = v8688;

    // 0x140f92562: mov rdx, rsi
    rdx = v8721;

    // 0x140f92565: mov rdi, rsi
    rdi = v8721;

    // 0x140f92582: or rax, rdx
    rax = v8736;

    // 0x140f92587: mov rdx, rdi
    rdx = v8745;

    // 0x140f925a4: or rax, rdx
    rax = v8847;

    // 0x140f925b4: imul rcx, r9
    rcx = v8863;

    // 0x140f925c1: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7587;

    // 0x140f925e2: mov rsi, rax
    rsi = v8921;

    // 0x140f92610: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7341;

    // 0x140f92632: mov rsi, rcx
    rsi = v9023;

    // 0x140f92635: mov r15, rcx
    r15 = v9023;

    // 0x140f92638: xor rsi, rax
    rsi = v9030;

    // 0x140f9263f: mov rcx, rsi
    rcx = v9043;

    // 0x140f92646: mov rdi, rsi
    rdi = v9043;

    // 0x140f9264d: shr rdi, cl
    rdi = v9058;

    // 0x140f92657: mov r8, rdi
    r8 = v9079;

    // 0x140f92664: mov rsi, r15
    rsi = v9034;

    // 0x140f92667: xor rsi, rax
    rsi = v9085;

    // 0x140f9266e: mov rcx, rsi
    rcx = v9096;

    // 0x140f92675: mov rdi, rsi
    rdi = v9096;

    // 0x140f926b9: mov r9, r15
    r9 = v9034;

    // 0x140f926bc: xor r9, rdi
    r9 = v9180;

    // 0x140f926c3: mov rcx, r9
    rcx = v9191;

    // 0x140f926ca: mov rbx, r9
    rbx = v9191;

    // 0x140f9270e: mov rbx, r15
    rbx = v9034;

    // 0x140f92711: xor rbx, rdi
    rbx = v9284;

    // 0x140f92718: mov rcx, rbx
    rcx = v9295;

    // 0x140f9271f: mov r14, rbx
    r14 = v9295;

    // 0x140f9275f: mov r12, r15
    r12 = v9034;

    // 0x140f92762: xor r12, r14
    r12 = v9377;

    // 0x140f92769: mov rcx, r12
    rcx = v9399;

    // 0x140f92770: mov rbx, r12
    rbx = v9399;

    // 0x140f92787: mov r13, r15
    r13 = v9034;

    // 0x140f9278a: xor r13, r12
    r13 = v9435;

    // 0x140f92791: mov rcx, r13
    rcx = v9446;

    // 0x140f92798: mov rax, r13
    rax = v9446;

    // 0x140f927dc: mov r14, r15
    r14 = v9034;

    // 0x140f927df: xor r14, rbx
    r14 = v9523;

    // 0x140f927e6: mov rcx, r14
    rcx = v9545;

    // 0x140f927ed: mov r12, r14
    r12 = v9545;

    // 0x140f927f4: shr r12, cl
    r12 = v9560;

    // 0x140f9282d: mov r14, r15
    r14 = v9034;

    // 0x140f92830: xor r14, rbx
    r14 = v9631;

    // 0x140f92837: mov rcx, r14
    rcx = v9642;

    // 0x140f9283e: mov r12, r14
    r12 = v9642;

    // 0x140f92873: or rdi, r9
    rdi = v9375;

    // 0x140f92876: or r10, qword ptr [rbp - 0x10]
    r10 = v9178;

    // 0x140f9287a: or rdi, r10
    rdi = v9724;

    // 0x140f9287d: mov r9, qword ptr [rbp - 0x30]
    r9 = v7947;

    // 0x140f9289e: or rdi, rax
    rdi = v9738;

    // 0x140f928a1: mov rcx, rdi
    rcx = v9785;

    // 0x140f928a4: imul rcx, qword ptr [rbp - 0x20]
    rcx = v7996;

    // 0x140f928ac: mov r15, qword ptr [rbp - 0x38]
    r15 = v7371;

    // 0x140f928b4: mov rax, qword ptr [rbp - 0x40]
    rax = v7506;

    // 0x140f928bb: add rsi, r10
    rsi = v9814;

    // 0x140f928d6: mov r8, qword ptr [rbp - 0x60]
    r8 = v7341;

    // 0x140f928e9: mov r10, rsi
    r10 = v9832;

    // 0x140f928ec: mov r11, rsi
    r11 = v9832;

    // 0x140f92906: mov rsi, r10
    rsi = v9895;

    // 0x140f9290d: or rsi, r9
    rsi = v9849;

    // 0x140f92910: mov r9, r11
    r9 = v9858;

    // 0x140f9293c: or rsi, r14
    rsi = v9968;

    // 0x140f92949: imul r9, rdi
    r9 = v9984;

    // 0x140f92967: add r12, rcx
    r12 = v9996;

    // 0x140f92972: mov r15, qword ptr [rbp - 0x80]
    r15 = v7967;

    // 0x140f92976: mov rsi, r15
    rsi = v10058;

    // 0x140f92979: mov r13, qword ptr [rbp - 0x48]
    r13 = v7528;

    // 0x140f9298a: mov r10, qword ptr [rbp - 0xa0]
    r10 = v8019;

    // 0x140f92991: mov r9, r10
    r9 = v10074;

    // 0x140f92994: xor r9, rdi
    r9 = v10072;

    // 0x140f9299b: mov rcx, r9
    rcx = v10085;

    // 0x140f929a2: mov rdx, r9
    rdx = v10085;

    // 0x140f929c0: mov r11, rdx
    r11 = v10131;

    // 0x140f929cd: mov rdi, r10
    rdi = v10074;

    // 0x140f929d0: mov rdx, r10
    rdx = v10074;

    // 0x140f929d3: xor rdi, rsi
    rdi = v10137;

    // 0x140f929da: mov rcx, rdi
    rcx = v10150;

    // 0x140f929e1: mov r10, rdi
    r10 = v10150;

    // 0x140f92a0e: mov r8, qword ptr [rbp - 0xa8]
    r8 = v9767;

    // 0x140f92a18: mov r9, r8
    r9 = v10221;

    // 0x140f92a1f: mov r8, r11
    r8 = v10135;

    // 0x140f92a4e: mov r10, rdx
    r10 = v10141;

    // 0x140f92a51: xor r10, rdi
    r10 = v10285;

    // 0x140f92a58: mov rcx, r10
    rcx = v10296;

    // 0x140f92a5f: mov r11, r10
    r11 = v10296;

    // 0x140f92a73: mov rbx, r8
    rbx = v10241;

    // 0x140f92aa7: mov r10, rdx
    r10 = v10141;

    // 0x140f92aaa: xor r10, rdi
    r10 = v10391;

    // 0x140f92ab1: mov rcx, r10
    rcx = v10402;

    // 0x140f92ab8: mov r11, r10
    r11 = v10402;

    // 0x140f92af0: mov r10, r8
    r10 = v10389;

    // 0x140f92afd: or r10, rcx
    r10 = v10492;

    // 0x140f92b00: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8650;

    // 0x140f92b04: or rcx, r10
    rcx = v10517;

    // 0x140f92b07: or rcx, r9
    rcx = v10519;

    // 0x140f92b0a: imul rcx, rax
    rcx = v10116;

    // 0x140f92b2a: add r14, rax
    r14 = v10567;

    // 0x140f92b37: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7341;

    // 0x140f92b45: mov rax, r15
    rax = v10058;

    // 0x140f92b58: mov r11, rdx
    r11 = v10617;

    // 0x140f92b76: mov r8, qword ptr [rbp - 0x130]
    r8 = v8921;

    // 0x140f92bd5: mov r8, qword ptr [rbp - 0x98]
    r8 = v8925;

    // 0x140f92c1b: mov rsi, r8
    rsi = v10796;

    // 0x140f92c21: or rsi, rcx
    rsi = v10914;

    // 0x140f92c35: or rsi, rax
    rsi = v10937;

    // 0x140f92c42: mov rdx, rsi
    rdx = v10953;

    // 0x140f92c45: xor rdx, r8
    rdx = v10960;

    // 0x140f92c4c: mov rcx, rdx
    rcx = v10971;

    // 0x140f92c53: mov rax, rdx
    rax = v10971;

    // 0x140f92c6a: mov r15, rsi
    r15 = v10953;

    // 0x140f92c6d: xor r15, rdi
    r15 = v11007;

    // 0x140f92c74: mov rcx, r15
    rcx = v11018;

    // 0x140f92c7b: mov rdx, r15
    rdx = v11018;

    // 0x140f92c9d: mov r8, rsi
    r8 = v10953;

    // 0x140f92ca0: xor r8, rdi
    r8 = v11069;

    // 0x140f92ca7: mov rcx, r8
    rcx = v11080;

    // 0x140f92cae: mov r15, r8
    r15 = v11080;

    // 0x140f92ce9: xor rsi, rdi
    rsi = v11152;

    // 0x140f92cf0: mov rcx, rsi
    rcx = v11161;

    // 0x140f92cf7: mov r8, rsi
    r8 = v11161;

    // 0x140f92d65: or rsi, r10
    rsi = v10510;

    // 0x140f92d68: imul rsi, r11
    rsi = v10625;

    // 0x140f92d74: mov r12, rax
    r12 = v11319;

    // 0x140f92d77: mov rcx, r8
    rcx = v11241;

    // 0x140f92d85: mov rdi, rcx
    rdi = v11328;

    // 0x140f92d8c: mov rax, qword ptr [rbp - 0x130]
    rax = v8921;

    // 0x140f92e15: or rax, rdx
    rax = v11556;

    // 0x140f92e31: or rax, rcx
    rax = v11590;

    // 0x140f92e4f: mov r14, rax
    r14 = v11597;

    // 0x140f92e52: xor r14, r8
    r14 = v11641;

    // 0x140f92e59: mov rcx, r14
    rcx = v11652;

    // 0x140f92e60: mov r9, r14
    r9 = v11652;

    // 0x140f92e80: mov r14, rax
    r14 = v11597;

    // 0x140f92e83: xor r14, rdi
    r14 = v11706;

    // 0x140f92e8a: mov rcx, r14
    rcx = v11717;

    // 0x140f92e91: mov r8, r14
    r8 = v11717;

    // 0x140f92eaf: mov r15, rax
    r15 = v11597;

    // 0x140f92eb2: xor r15, rdi
    r15 = v11764;

    // 0x140f92eb9: mov rcx, r15
    rcx = v11775;

    // 0x140f92ec0: mov r14, r15
    r14 = v11775;

    // 0x140f92eeb: xor rax, rdi
    rax = v11831;

    // 0x140f92ef2: mov rcx, rax
    rcx = v11840;

    // 0x140f92ef9: mov r9, rax
    r9 = v11840;

    // 0x140f92f3a: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8650;

    // 0x140f92f3e: or rbx, qword ptr [rbp - 0x78]
    rbx = v11946;

    // 0x140f92f48: or r10, r11
    r10 = v10510;

    // 0x140f92f4b: mov rax, qword ptr [rbp - 0xe0]
    rax = v10617;

    // 0x140f92f52: imul r10, rax
    r10 = v11971;

    // 0x140f92f5c: mov rdi, rax
    rdi = v11985;

    // 0x140f92f5f: mov rax, qword ptr [rbp - 0xc0]
    rax = v10587;

    // 0x140f92f66: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v10640;

    // 0x140f92f77: sub rdi, r10
    rdi = v11993;

    // 0x140f92f7a: add rax, r10
    rax = v12007;

    // 0x140f92f8e: add rcx, rdi
    rcx = v12037;

    // 0x140f92f91: mov r15, qword ptr [rbp - 0x38]
    r15 = v7371;

    // 0x140f92f99: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7506;

    // 0x140f92f9d: mov rax, rdx
    rax = v11997;

    // 0x140f92fa3: add rax, rcx
    rax = v12067;

    // 0x140f92fc5: mov r14, qword ptr [rbp - 0x60]
    r14 = v7341;

    // 0x140f92fcc: mov r10, qword ptr [rbp - 0x80]
    r10 = v7967;

    // 0x140f92fd0: mov rcx, r10
    rcx = v12109;

    // 0x140f92fd6: mov rdi, rdx
    rdi = v12102;

    // 0x140f92fed: mov rax, rsi
    rax = v12063;

    // 0x140f92ffa: mov r8, qword ptr [rbp - 0x98]
    r8 = v11293;

    // 0x140f93001: mov r13, r8
    r13 = v12156;

    // 0x140f93008: mov rsi, r11
    rsi = v11962;

    // 0x140f9300f: sub rsi, r13
    rsi = v12166;

    // 0x140f93012: sub rdx, r13
    rdx = v12136;

    // 0x140f9301c: add r13, rdi
    r13 = v12186;

    // 0x140f93023: sub rdx, rsi
    rdx = v12178;

    // 0x140f93026: add r13, rsi
    r13 = v12205;

    // 0x140f93029: imul rdx, rbx
    rdx = v12217;

    // 0x140f93041: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8374;

    // 0x140f93048: sub r9, rdx
    r9 = t20;

    // 0x140f9304f: add r9, rdx
    r9 = v12266;

    // 0x140f93066: mov r9, r14
    r9 = v12100;

    // 0x140f93069: mov rdi, r10
    rdi = v12109;

    // 0x140f9306c: mov r13, r10
    r13 = v12109;

    // 0x140f9307f: mov rdi, r8
    rdi = v12156;

    // 0x140f93082: mov r14, r8
    r14 = v12156;

    // 0x140f93089: mov r8, r11
    r8 = v11962;

    // 0x140f93090: sub r8, rdi
    r8 = v12342;

    // 0x140f93093: sub rsi, rdi
    rsi = v12324;

    // 0x140f93099: add rdx, rdi
    rdx = v12362;

    // 0x140f930a0: mov rcx, r12
    rcx = v11326;

    // 0x140f930a3: sub rsi, r8
    rsi = v12354;

    // 0x140f930a6: add rdx, r8
    rdx = v12370;

    // 0x140f930b6: imul rsi, rbx
    rsi = v12384;

    // 0x140f930ce: mov rdx, r14
    rdx = v12334;

    // 0x140f930d1: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7996;

    // 0x140f930d9: mov rax, r11
    rax = v11962;

    // 0x140f930e0: mov rsi, r11
    rsi = v11962;

    // 0x140f930e7: sub rsi, rdx
    rsi = v12465;

    // 0x140f930ea: sub rdi, rdx
    rdi = v12444;

    // 0x140f930ed: mov r8, rdi
    r8 = v12477;

    // 0x140f930f0: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7947;

    // 0x140f930f7: add rdi, rdx
    rdi = v12489;

    // 0x140f930fe: mov r10, rcx
    r10 = v12382;

    // 0x140f93101: sub r8, rsi
    r8 = v12485;

    // 0x140f93104: add rdi, rsi
    rdi = v12497;

    // 0x140f93114: imul r8, rbx
    r8 = v12511;

    // 0x140f9311f: mov r11, qword ptr [rbp - 0x40]
    r11 = v7506;

    // 0x140f93126: add r12, rdx
    r12 = v12555;

    // 0x140f9313a: mov rcx, r13
    rcx = v12312;

    // 0x140f9313d: mov rdi, r13
    rdi = v12312;

    // 0x140f9315d: mov rdi, r14
    rdi = v12334;

    // 0x140f93164: mov r8, rax
    r8 = v12450;

    // 0x140f9316b: sub r8, rdi
    r8 = v12630;

    // 0x140f9316e: sub rsi, rdi
    rsi = v12605;

    // 0x140f93174: add rdx, rdi
    rdx = v12650;

    // 0x140f9317b: mov r13, r10
    r13 = v12509;

    // 0x140f9317e: sub rsi, r8
    rsi = v12642;

    // 0x140f93181: add rdx, r8
    rdx = v12658;

    // 0x140f93191: imul rsi, rbx
    rsi = v12672;

    // 0x140f9319f: add r12, rdi
    r12 = v12714;

    // 0x140f931b6: mov rdi, rcx
    rdi = v12591;

    // 0x140f931b9: mov r10, rcx
    r10 = v12591;

    // 0x140f931d9: mov rdi, r14
    rdi = v12334;

    // 0x140f931e0: mov r12, qword ptr [rbp - 0x28]
    r12 = v11962;

    // 0x140f931e4: mov r8, r12
    r8 = v12787;

    // 0x140f931eb: sub r8, rdi
    r8 = v12791;

    // 0x140f931ee: sub rsi, rdi
    rsi = v12764;

    // 0x140f931f4: add rdx, rdi
    rdx = v12811;

    // 0x140f931fb: sub rsi, r8
    rsi = v12803;

    // 0x140f931fe: add rdx, r8
    rdx = v12819;

    // 0x140f9320e: imul rsi, rbx
    rsi = v12831;

    // 0x140f9321c: add rax, rdi
    rax = v12873;

    // 0x140f93243: mov rdi, r14
    rdi = v12334;

    // 0x140f9324a: mov r8, r12
    r8 = v12787;

    // 0x140f93251: sub r8, rdi
    r8 = v12935;

    // 0x140f93258: sub rsi, rdi
    rsi = v12919;

    // 0x140f9325b: sub rsi, r8
    rsi = v12951;

    // 0x140f9325e: imul rsi, rbx
    rsi = v12959;

    // 0x140f93266: add rdx, rdi
    rdx = v12971;

    // 0x140f93269: add rdx, r8
    rdx = v12979;

    // 0x140f93289: mov r11, r9
    r11 = v12308;

    // 0x140f932b1: mov rsi, qword ptr [rbp - 0x160]
    rsi = v8283;

    // 0x140f932b8: mov r8, rsi
    r8 = v13055;

    // 0x140f932bb: xor r8, rdx
    r8 = t21;

    // 0x140f932be: imul r8, rdx
    r8 = t22;

    // 0x140f932c2: mov rcx, r8
    rcx = v13066;

    // 0x140f932c5: shr rcx, 0x3c
    rcx = t23;

    // 0x140f932c9: mov rdi, r8
    rdi = v13066;

    // 0x140f932cc: shr rdi, 0x20
    rdi = t24;

    // 0x140f932d0: shr rdi, cl
    rdi = t25;

    // 0x140f932dd: mov r10, rsi
    r10 = v13055;

    // 0x140f932e0: mov rbx, rsi
    rbx = v13055;

    // 0x140f932e3: xor r10, r9
    r10 = t26;

    // 0x140f932e6: imul r10, r9
    r10 = t27;

    // 0x140f932ea: mov rcx, r10
    rcx = v13108;

    // 0x140f932ed: shr rcx, 0x3c
    rcx = t28;

    // 0x140f932f1: mov rsi, r10
    rsi = v13108;

    // 0x140f932f4: shr rsi, 0x20
    rsi = t29;

    // 0x140f932f8: shr rsi, cl
    rsi = t30;

    // 0x140f932fb: xor rdi, r8
    rdi = t31;

    // 0x140f932fe: imul rdi, rdx
    rdi = t32;

    // 0x140f93302: xor rsi, r10
    rsi = t33;

    // 0x140f93305: imul rsi, r9
    rsi = t34;

    // 0x140f93309: xor rdi, rsi
    rdi = t35;

    // 0x140f93316: add rdx, rdi
    rdx = t36;

    // 0x140f93323: mov r8, rbx
    r8 = v13099;

    // 0x140f93326: xor r8, rdi
    r8 = t37;

    // 0x140f93329: imul r8, rdi
    r8 = t38;

    // 0x140f9332d: mov rcx, r8
    rcx = v13187;

    // 0x140f93330: shr rcx, 0x3c
    rcx = t39;

    // 0x140f93334: mov r9, r8
    r9 = v13187;

    // 0x140f93337: shr r9, 0x20
    r9 = t40;

    // 0x140f9333b: shr r9, cl
    r9 = t41;

    // 0x140f9333e: xor r9, r8
    r9 = t42;

    // 0x140f93341: imul r9, rdi
    r9 = t43;

    // 0x140f93345: xor r9, rsi
    r9 = t44;

    // 0x140f93352: xor r8, r9
    r8 = t45;

    // 0x140f9335f: mov r9, rbx
    r9 = v13099;

    // 0x140f93362: xor r9, rdi
    r9 = t46;

    // 0x140f93365: imul r9, rdi
    r9 = t47;

    // 0x140f93369: mov rcx, r9
    rcx = v13254;

    // 0x140f9336c: shr rcx, 0x3c
    rcx = t48;

    // 0x140f93370: mov r10, r9
    r10 = v13254;

    // 0x140f93373: shr r10, 0x20
    r10 = t49;

    // 0x140f93377: shr r10, cl
    r10 = t50;

    // 0x140f9337a: xor r10, r9
    r10 = t51;

    // 0x140f9337d: imul r10, rdi
    r10 = t52;

    // 0x140f93381: xor r10, rsi
    r10 = t53;

    // 0x140f9338e: xor rcx, r10
    rcx = t54;

    // 0x140f93391: mov r9, qword ptr [rbp - 0x18]
    r9 = v12247;

    // 0x140f9339d: mov r9, qword ptr [rbp - 0x10]
    r9 = v12414;

    // 0x140f933b5: mov r10, qword ptr [rbp - 0x48]
    r10 = v11241;

    // 0x140f933b9: sub r10, r9
    r10 = v13357;

    // 0x140f933c0: add r10, r9
    r10 = v13344;

    // 0x140f933d7: or rcx, r8
    rcx = t55;

    // 0x140f933da: sete dil
    rdi = t56;

    // 0x140f933e8: mov r9, rbx
    r9 = v13099;

    // 0x140f933eb: xor r9, r8
    r9 = t57;

    // 0x140f933ee: imul r9, r8
    r9 = t58;

    // 0x140f933f2: mov rcx, r9
    rcx = v13432;

    // 0x140f933f5: shr rcx, 0x3c
    rcx = t59;

    // 0x140f933f9: mov r10, r9
    r10 = v13432;

    // 0x140f933fc: shr r10, 0x20
    r10 = t60;

    // 0x140f93400: shr r10, cl
    r10 = t61;

    // 0x140f93403: xor r10, r9
    r10 = t62;

    // 0x140f93406: imul r10, r8
    r10 = t63;

    // 0x140f9340a: xor r10, rsi
    r10 = t64;

    // 0x140f9341d: sete r9b
    r9 = t65;

    // 0x140f9342b: mov r8, qword ptr [rbp - 0xa0]
    r8 = v8019;

    // 0x140f93432: xor r8, rsi
    r8 = v13498;

    // 0x140f93439: mov rcx, r8
    rcx = v13509;

    // 0x140f93440: mov r10, r8
    r10 = v13509;

    // 0x140f9344a: and r9d, edi
    r9 = t66;

    // 0x140f9344d: imul r9, rdx
    r9 = t67;

    // 0x140f93466: mov rsi, r15
    rsi = v12057;

    // 0x140f93479: mov r15, rdx
    r15 = v13601;

    // 0x140f93495: sub rdx, r9
    rdx = t68;

    // 0x140f93498: add rdx, 0x10baf5
    rdx = t69;

    // 0x140f934aa: lea r8, [r9 + rdx]
    r8 = v13546;

    // 0x140f934b8: sub r12, r8
    r12 = t70;

    // 0x140f934bb: mov rax, qword ptr [rbp - 0x98]
    rax = v11293;

    // 0x140f934c5: mov r11, rsi
    r11 = v13579;

    // 0x140f934d3: mov rax, r10
    rax = v13561;

    // 0x140f934d6: sub rax, r8
    rax = t71;

    // 0x140f934d9: sub rax, r12
    rax = v13725;

    // 0x140f934e6: add r14, rax
    r14 = t72;

    // 0x140f934ed: sub rax, r14
    rax = v13733;

    // 0x140f934fa: add r9, rax
    r9 = t73;

    // 0x140f93507: mov rsi, qword ptr [rbp - 0x158]
    rsi = v9034;

    // 0x140f9350e: mov rdx, rsi
    rdx = v13775;

    // 0x140f93511: xor rdx, rax
    rdx = v13773;

    // 0x140f93518: mov rcx, rdx
    rcx = v13786;

    // 0x140f9351f: mov rdi, rdx
    rdi = v13786;

    // 0x140f93542: mov rax, rdi
    rax = v13826;

    // 0x140f93545: sub rax, r8
    rax = t74;

    // 0x140f93548: sub rax, r12
    rax = v13850;

    // 0x140f9354b: sub rax, r14
    rax = v13858;

    // 0x140f9354e: sub rax, r9
    rax = v13866;

    // 0x140f93562: mov rdi, rsi
    rdi = v13775;

    // 0x140f93565: xor rdi, rdx
    rdi = v13893;

    // 0x140f9356c: mov rcx, rdi
    rcx = v13904;

    // 0x140f93573: mov rsi, rdi
    rsi = v13904;

    // 0x140f93587: add r15, rax
    r15 = t75;

    // 0x140f9359f: mov rax, qword ptr [rbp - 0xd0]
    rax = v10201;

    // 0x140f935b4: mov rax, rsi
    rax = v13954;

    // 0x140f935b7: sub rax, r8
    rax = t76;

    // 0x140f935ba: sub rax, r12
    rax = v13998;

    // 0x140f935bd: sub rax, r14
    rax = v14006;

    // 0x140f935c0: sub rax, r9
    rax = v14014;

    // 0x140f935c3: sub rax, r15
    rax = v14022;

    // 0x140f935d0: add rcx, rax
    rcx = t77;

    // 0x140f935d3: mov rbx, rcx
    rbx = v14040;

    // 0x140f935e0: mov r10, qword ptr [rbp - 0x50]
    r10 = v7587;

    // 0x140f935e4: mov rdx, r10
    rdx = v14052;

    // 0x140f935e7: xor rdx, r9
    rdx = v14050;

    // 0x140f935ee: mov rcx, rdx
    rcx = v14063;

    // 0x140f935f5: mov rax, rdx
    rax = v14063;

    // 0x140f9360c: mov rdx, r10
    rdx = v14052;

    // 0x140f9360f: xor rdx, rdi
    rdx = v14099;

    // 0x140f93616: mov rcx, rdx
    rcx = v14110;

    // 0x140f9361d: mov rsi, rdx
    rsi = v14110;

    // 0x140f93632: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7341;

    // 0x140f9363c: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v9767;

    // 0x140f9366d: mov rax, rdx
    rax = v14226;

    // 0x140f93681: mov rdi, r10
    rdi = v14052;

    // 0x140f93684: mov rdx, r10
    rdx = v14052;

    // 0x140f93687: xor rdx, rbx
    rdx = v14241;

    // 0x140f9368e: mov rcx, rdx
    rcx = v14254;

    // 0x140f93695: mov r9, rdx
    r9 = v14254;

    // 0x140f936a6: mov r10, qword ptr [rbp - 0x88]
    r10 = v12280;

    // 0x140f936ad: mov r13, qword ptr [rbp - 0x18]
    r13 = v13312;

    // 0x140f936b6: mov r10, qword ptr [rbp - 0x10]
    r10 = v13329;

    // 0x140f936ba: mov r13, qword ptr [rbp - 0x1a8]
    r13 = v13371;

    // 0x140f936c5: mov r13, rcx
    r13 = v14283;

    // 0x140f936f0: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12563;

    // 0x140f93706: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v12722;

    // 0x140f9372e: mov rdx, rdi
    rdx = v14243;

    // 0x140f93731: xor rdx, rax
    rdx = v14406;

    // 0x140f93738: mov rcx, rdx
    rcx = v14417;

    // 0x140f9373f: mov r9, rdx
    r9 = v14417;

    // 0x140f93753: mov r10, qword ptr [rbp - 0x1c8]
    r10 = v12881;

    // 0x140f93762: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v13034;

    // 0x140f93769: mov r10, qword ptr [rbp - 0x1b0]
    r10 = v13390;

    // 0x140f937a0: mov r10, rax
    r10 = v14526;

    // 0x140f937b1: xor rdi, rax
    rdi = v14546;

    // 0x140f937b8: mov rcx, rdi
    rcx = v14555;

    // 0x140f937bf: mov rbx, rdi
    rbx = v14555;

    // 0x140f937d3: sub rbx, r8
    rbx = t78;

    // 0x140f937d6: sub rbx, r12
    rbx = v14602;

    // 0x140f937d9: sub rbx, r14
    rbx = v14610;

    // 0x140f937dc: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v13844;

    // 0x140f937e3: sub rbx, rdi
    rbx = v14618;

    // 0x140f937e6: sub rbx, r15
    rbx = v14628;

    // 0x140f937e9: mov r11, qword ptr [rbp - 0x198]
    r11 = v14187;

    // 0x140f937f0: sub rbx, r11
    rbx = v14636;

    // 0x140f937fd: mov rax, qword ptr [rbp - 0xa0]
    rax = v8019;

    // 0x140f93804: xor rax, rdx
    rax = v14654;

    // 0x140f9380b: mov rcx, rax
    rcx = v14665;

    // 0x140f93812: mov r9, rax
    r9 = v14665;

    // 0x140f93815: mov rsi, rax
    rsi = v14665;

    // 0x140f93829: add rax, rbx
    rax = t79;

    // 0x140f93845: mov rcx, r9
    rcx = v14717;

    // 0x140f93848: sub rcx, r8
    rcx = t80;

    // 0x140f9384b: sub rcx, r12
    rcx = v14741;

    // 0x140f9384e: sub rcx, r14
    rcx = v14749;

    // 0x140f93851: sub rcx, rdi
    rcx = v14757;

    // 0x140f93854: sub rcx, r15
    rcx = v14765;

    // 0x140f93857: sub rcx, r11
    rcx = v14773;

    // 0x140f9385a: sub rcx, rax
    rcx = v14781;

    // 0x140f93867: add r13, rcx
    r13 = t81;

    // 0x140f93874: mov rsi, qword ptr [rbp - 0x118]
    rsi = v7608;

    // 0x140f9387b: xor rsi, rdx
    rsi = v14807;

    // 0x140f93882: mov rcx, rsi
    rcx = v14818;

    // 0x140f93889: mov r9, rsi
    r9 = v14818;

    // 0x140f938a8: mov rcx, r9
    rcx = v14858;

    // 0x140f938ab: sub rcx, qword ptr [rbp - 0x78]
    rcx = t82;

    // 0x140f938af: sub rcx, qword ptr [rbp - 0x1b8]
    rcx = v14878;

    // 0x140f938b6: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8630;

    // 0x140f938ba: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7371;

    // 0x140f938c8: sub rcx, r12
    rcx = v14886;

    // 0x140f938cb: sub rcx, r14
    rcx = v14920;

    // 0x140f938ce: sub rcx, rdi
    rcx = v14928;

    // 0x140f938d1: sub rcx, r15
    rcx = v14936;

    // 0x140f938d4: sub rcx, r11
    rcx = v14944;

    // 0x140f938d7: sub rcx, rax
    rcx = v14952;

    // 0x140f938da: sub rcx, r13
    rcx = v14960;

    // 0x140f938e7: add rdx, rcx
    rdx = t83;

    // 0x140f938ea: add r8, qword ptr [rbp - 0x128]
    r8 = t84;

    // 0x140f938f1: add r8, r12
    r8 = v14986;

    // 0x140f938f4: add r8, r14
    r8 = v14994;

    // 0x140f938f7: add r8, rdi
    r8 = v15002;

    // 0x140f938fa: add r8, r15
    r8 = v15010;

    // 0x140f938fd: add r8, r11
    r8 = v15018;

    // 0x140f93900: add r8, rax
    r8 = v15026;

    // 0x140f93903: add r8, r13
    r8 = v15034;

    // 0x140f93910: add rbx, r8
    rbx = t85;

    // 0x140f93913: mov rax, qword ptr [rbp - 0x68]
    rax = v7913;

    // 0x140f93921: add rbx, rdx
    rbx = v15052;

    // 0x140f93935: mov r10, qword ptr [rbp - 0x108]
    r10 = v8244;

    // 0x140f9393c: mov r9, r10
    r9 = v15105;

    // 0x140f9393f: imul r9, rax
    r9 = t86;

    // 0x140f93943: mov rcx, qword ptr [rbp - 0x18]
    rcx = v14365;

    // 0x140f93947: lea rsi, [rcx + r9]
    rsi = v15109;

    // 0x140f9394b: mov r11, rsi
    r11 = v15115;

    // 0x140f9395d: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v13344;

    // 0x140f93964: mov r8, rdi
    r8 = v15125;

    // 0x140f9396b: mov rcx, r9
    rcx = v15109;

    // 0x140f9396e: sub rcx, r11
    rcx = v15133;

    // 0x140f93971: add rcx, r8
    rcx = v15135;

    // 0x140f9397e: imul r8, r10
    r8 = t87;

    // 0x140f93985: imul rax, r10
    rax = t88;

    // 0x140f93989: add r8, r11
    r8 = v15153;

    // 0x140f9398c: mov r10, qword ptr [rbp - 0x80]
    r10 = v13706;

    // 0x140f93994: add r11, r10
    r11 = v15178;

    // 0x140f93997: sub rsi, r11
    rsi = v15115;

    // 0x140f9399a: sub r9, r11
    r9 = v15109;

    // 0x140f9399d: sub rax, r11
    rax = v15164;

    // 0x140f939a0: mov r12, qword ptr [rbp - 0x90]
    r12 = v13581;

    // 0x140f939ab: sub rcx, r10
    rcx = v15143;

    // 0x140f939ae: sub rcx, rsi
    rcx = v15220;

    // 0x140f939b6: add rdx, r9
    rdx = v15198;

    // 0x140f939c7: add r14, r9
    r14 = v15198;

    // 0x140f939d8: add r11, r9
    r11 = v15198;

    // 0x140f939db: add r10, r8
    r10 = v15168;

    // 0x140f939de: sub rdx, rsi
    rdx = v15240;

    // 0x140f939e1: sub r14, rsi
    r14 = v15254;

    // 0x140f939e4: sub rax, rsi
    rax = v15206;

    // 0x140f939e7: sub r11, rsi
    r11 = v15268;

    // 0x140f939ea: add r10, rsi
    r10 = v15276;

    // 0x140f939ed: mov r9, qword ptr [rbp - 0x28]
    r9 = v13601;

    // 0x140f939f5: sub r14, rdx
    r14 = v15292;

    // 0x140f939f8: sub rax, rdx
    rax = v15300;

    // 0x140f939fb: sub rcx, rdx
    rcx = v15228;

    // 0x140f939fe: sub r11, rdx
    r11 = v15308;

    // 0x140f93a01: add r10, rdx
    r10 = v15316;

    // 0x140f93a04: mov r15, qword ptr [rbp - 0xd0]
    r15 = v13974;

    // 0x140f93a0b: mov rdx, r15
    rdx = v15370;

    // 0x140f93a0e: mov r13, qword ptr [rbp - 0xa8]
    r13 = v14169;

    // 0x140f93a15: or rdx, r13
    rdx = v15374;

    // 0x140f93a1c: mov r8, rdx
    r8 = v15376;

    // 0x140f93a26: sub rax, r14
    rax = v15338;

    // 0x140f93a29: sub rcx, r14
    rcx = v15346;

    // 0x140f93a2c: sub r11, r14
    r11 = v15354;

    // 0x140f93a2f: add r10, r14
    r10 = v15362;

    // 0x140f93a32: mov r14, qword ptr [rbp - 0x20]
    r14 = v14526;

    // 0x140f93a3a: sub rcx, rax
    rcx = v15408;

    // 0x140f93a3d: sub r11, rax
    r11 = v15416;

    // 0x140f93a40: add r10, rax
    r10 = v15424;

    // 0x140f93a43: mov rdi, qword ptr [rbp - 0x58]
    rdi = v14898;

    // 0x140f93a4b: sub r11, rcx
    r11 = v15446;

    // 0x140f93a4e: add r10, rcx
    r10 = v15454;

    // 0x140f93a51: mov rsi, qword ptr [rbp - 0x68]
    rsi = v15062;

    // 0x140f93a59: add r10, r11
    r10 = v15476;

    // 0x140f93a5c: mov rax, qword ptr [rbp - 0x168]
    rax = v7289;

    // 0x140f93a6a: mov rbx, rax
    rbx = v15498;

    // 0x140f93a73: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v10477;

    // 0x140f93a82: mov rdx, rcx
    rdx = v15535;

    // 0x140f93a8a: mov r10, qword ptr [rbp - 0x80]
    r10 = v13706;

    // 0x140f93a98: mov rdx, qword ptr [rbp - 0x120]
    rdx = v8257;

    // 0x140f93a9f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v14450;

    // 0x140f93aa3: sub rdx, rcx
    rdx = v15573;

    // 0x140f93aa6: mov r11, r14
    r11 = v15432;

    // 0x140f93aa9: or r8, r14
    r8 = v15432;

    // 0x140f93aac: mov r14, r8
    r14 = v15587;

    // 0x140f93ab6: mov r8, rsi
    r8 = v15484;

    // 0x140f93ab9: or r8, rdi
    r8 = v15462;

    // 0x140f93abc: mov rsi, qword ptr [rbp - 0x30]
    rsi = v13621;

    // 0x140f93ac0: or rsi, r11
    rsi = v15585;

    // 0x140f93ac3: or rsi, r12
    rsi = v15214;

    // 0x140f93ac6: or rsi, r8
    rsi = v15609;

    // 0x140f93ac9: or r8, r14
    r8 = v15594;

    // 0x140f93acc: or r8, r9
    r8 = v15324;

    // 0x140f93acf: or rax, r8
    rax = v15566;

    // 0x140f93ad2: imul rax, rdx
    rax = v15577;

    // 0x140f93ad6: add rax, rcx
    rax = v15660;

    // 0x140f93add: mov rax, qword ptr [rbp - 0x1f8]
    rax = v8270;

    // 0x140f93ae4: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v12085;

    // 0x140f93aeb: sub rax, rdx
    rax = v15683;

    // 0x140f93aee: or rsi, r13
    rsi = v15374;

    // 0x140f93af1: or rsi, r15
    rsi = v15370;

    // 0x140f93af4: or rsi, r10
    rsi = v15553;

    // 0x140f93afb: add rax, rdx
    rax = v15685;

    // 0x140f93b02: mov rax, qword ptr [rbp - 0x160]
    rax = v8283;

    // 0x140f93b09: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v14382;

    // 0x140f93b10: sub rax, rcx
    rax = v15739;

    // 0x140f93b17: add rax, rcx
    rax = v15741;

    // 0x140f93b1e: mov rax, qword ptr [rbp - 0x200]
    rax = v8296;

    // 0x140f93b25: mov rdx, qword ptr [rbp - 0x48]
    rdx = v11241;

    // 0x140f93b29: sub rax, rdx
    rax = v15774;

    // 0x140f93b30: add rax, rdx
    rax = v15776;

    // 0x140f93b33: mov r11, rax
    r11 = v15790;

    // 0x140f93b44: mov rdx, qword ptr [rbp - 0x208]
    rdx = v8335;

    // 0x140f93b4b: sub rdx, rax
    rdx = v15815;

    // 0x140f93b53: mov rax, qword ptr [rbp - 0x210]
    rax = v8322;

    // 0x140f93b5a: sbb rax, r9
    rax = v15827;

    // 0x140f93b6b: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7371;

    // 0x140f93b91: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v14226;

    // 0x140f93bd4: mov r13, qword ptr [rbp - 0x98]
    r13 = v11293;

    // 0x140f93bde: mov r10, qword ptr [rbp - 0x30]
    r10 = v13621;

    // 0x140f93bfb: mov r11, rax
    r11 = v16017;

    // 0x140f93bfe: mov rax, rcx
    rax = v16010;

    // 0x140f93c04: add rdx, r11
    rdx = v16021;

    // 0x140f93c07: add rax, qword ptr [rbp - 0x48]
    rax = v15802;

    // 0x140f93c1c: mov r9, qword ptr [rbp - 0xe8]
    r9 = v12102;

    // 0x140f93c3e: mov rdi, qword ptr [rbp - 0x218]
    rdi = v8348;

    // 0x140f93c45: mov rdx, rdi
    rdx = v16098;

    // 0x140f93c48: imul rdx, rax
    rdx = t89;

    // 0x140f93c4c: add r9, rdx
    r9 = t90;

    // 0x140f93c59: imul rdx, rdi
    rdx = t91;

    // 0x140f93c60: imul rax, rdi
    rax = t92;

    // 0x140f93c64: mov rdi, r10
    rdi = v15966;

    // 0x140f93c6b: add rdx, rdi
    rdx = v16116;

    // 0x140f93c6e: sub rax, rdi
    rax = v16127;

    // 0x140f93c71: sub r9, rdi
    r9 = v16106;

    // 0x140f93c74: mov r14, qword ptr [rbp - 0x80]
    r14 = v13706;

    // 0x140f93c78: mov rdi, r14
    rdi = v16161;

    // 0x140f93c7f: add rdx, rdi
    rdx = v16137;

    // 0x140f93c82: sub r9, rdi
    r9 = v16153;

    // 0x140f93c85: sub rax, rdi
    rax = v16145;

    // 0x140f93c88: mov r11, qword ptr [rbp - 0x90]
    r11 = v13581;

    // 0x140f93c93: add rdx, r9
    rdx = v16169;

    // 0x140f93c96: sub rax, r9
    rax = v16185;

    // 0x140f93c9d: add rax, rdx
    rax = v16199;

    // 0x140f93cb9: mov r9, qword ptr [rbp - 0x228]
    r9 = v8413;

    // 0x140f93cc0: imul edx, r9d, 0xcb60bea9
    rdx = t93;

    // 0x140f93cc7: mov r8, qword ptr [rbp - 0x50]
    r8 = v7587;

    // 0x140f93ccb: sub r8, rdx
    r8 = t94;

    // 0x140f93cce: mov rdi, r10
    rdi = v15966;

    // 0x140f93cd1: mov r15, r10
    r15 = v15966;

    // 0x140f93cd8: sub rax, rdx
    rax = t94;

    // 0x140f93cdb: add rdx, rdi
    rdx = v16247;

    // 0x140f93cde: sub rax, rdi
    rax = v16269;

    // 0x140f93ce1: sub r8, rdi
    r8 = v16253;

    // 0x140f93ce4: mov rdi, r14
    rdi = v16161;

    // 0x140f93ceb: add rdx, rdi
    rdx = v16277;

    // 0x140f93cee: sub r8, rdi
    r8 = v16293;

    // 0x140f93cf1: sub rax, rdi
    rax = v16285;

    // 0x140f93cf4: mov rdi, r8
    rdi = v16315;

    // 0x140f93cfb: add rdx, rdi
    rdx = v16307;

    // 0x140f93cfe: sub rax, rdi
    rax = v16323;

    // 0x140f93d01: sub r8, rdi
    r8 = v16315;

    // 0x140f93d04: mov rdi, rax
    rdi = v16345;

    // 0x140f93d07: mov r10, qword ptr [rbp - 0x28]
    r10 = v13601;

    // 0x140f93d0f: add rdx, rdi
    rdx = v16337;

    // 0x140f93d12: sub r8, rdi
    r8 = v16353;

    // 0x140f93d15: sub rax, rdi
    rax = v16345;

    // 0x140f93d18: mov rdi, r8
    rdi = v16377;

    // 0x140f93d1b: mov r12, qword ptr [rbp - 0x120]
    r12 = v15587;

    // 0x140f93d26: add rdx, rdi
    rdx = v16369;

    // 0x140f93d29: sub rax, rdi
    rax = v16385;

    // 0x140f93d2c: sub r8, rdi
    r8 = v16377;

    // 0x140f93d2f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v14898;

    // 0x140f93d37: add rdx, rax
    rdx = v16401;

    // 0x140f93d3a: mov rdi, r8
    rdi = v16417;

    // 0x140f93d3d: sub rdi, rax
    rdi = v16439;

    // 0x140f93d40: mov r8, qword ptr [rbp - 0x68]
    r8 = v15062;

    // 0x140f93d48: add rdi, rdx
    rdi = v16431;

    // 0x140f93d52: mov rax, qword ptr [rbp - 0x230]
    rax = v8361;

    // 0x140f93d59: mov rdx, qword ptr [rbp - 0x18]
    rdx = v14365;

    // 0x140f93d5d: sub rax, rdx
    rax = v16474;

    // 0x140f93d64: add rax, rdx
    rax = v16476;

    // 0x140f93d6e: mov rax, qword ptr [rbp - 0x238]
    rax = v8387;

    // 0x140f93d75: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v9832;

    // 0x140f93d7c: sub rax, rdx
    rax = v16509;

    // 0x140f93d83: add rax, rdx
    rax = v16511;

    // 0x140f93d8d: mov rax, qword ptr [rbp - 0x240]
    rax = v8400;

    // 0x140f93d94: mov rdx, qword ptr [rbp - 0x220]
    rdx = v8721;

    // 0x140f93d9b: sub rax, rdx
    rax = v16544;

    // 0x140f93da2: add rax, rdx
    rax = v16546;

    // 0x140f93db6: mov rax, r9
    rax = v16244;

    // 0x140f93db9: imul rdx, r9
    rdx = t95;

    // 0x140f93dbd: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v11226;

    // 0x140f93dc4: sub rax, rdi
    rax = v16581;

    // 0x140f93dc7: mov rsi, rax
    rsi = v16589;

    // 0x140f93dce: sub rdx, rdi
    rdx = v16583;

    // 0x140f93dd1: sub rdx, rsi
    rdx = v16603;

    // 0x140f93dd4: sub rax, rsi
    rax = v16589;

    // 0x140f93dd7: add rsi, rdi
    rsi = v16587;

    // 0x140f93dda: mov rdi, r14
    rdi = v16161;

    // 0x140f93de1: add rsi, rdi
    rsi = v16637;

    // 0x140f93de4: sub rax, rdi
    rax = v16619;

    // 0x140f93de7: sub rdx, rdi
    rdx = v16611;

    // 0x140f93dea: mov rdi, rax
    rdi = v16649;

    // 0x140f93df1: add rsi, rdi
    rsi = v16667;

    // 0x140f93df4: sub rdx, rdi
    rdx = v16657;

    // 0x140f93df7: sub rax, rdi
    rax = v16649;

    // 0x140f93dfa: mov rdi, rdx
    rdi = v16679;

    // 0x140f93e01: add rsi, rdi
    rsi = v16697;

    // 0x140f93e04: sub rax, rdi
    rax = v16687;

    // 0x140f93e07: sub rdx, rdi
    rdx = v16679;

    // 0x140f93e0a: mov rdi, r12
    rdi = v16395;

    // 0x140f93e11: add rsi, rdi
    rsi = v16727;

    // 0x140f93e14: sub rdx, rdi
    rdx = v16717;

    // 0x140f93e17: sub rax, rdi
    rax = v16709;

    // 0x140f93e1e: add rsi, rdx
    rsi = v16755;

    // 0x140f93e21: sub rax, rdx
    rax = v16747;

    // 0x140f93e28: add rax, rsi
    rax = v16759;

    // 0x140f93e32: mov rdx, qword ptr [rbp - 0x248]
    rdx = v8426;

    // 0x140f93e39: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v14382;

    // 0x140f93e40: sub rbx, rdx
    rbx = t96;

    // 0x140f93e43: mov rdi, rbx
    rdi = v16802;

    // 0x140f93e4a: mov r8, qword ptr [rbp - 0x128]
    r8 = v8231;

    // 0x140f93e51: sub r8, qword ptr [rbp - 0x10]
    r8 = v16816;

    // 0x140f93e86: add rax, rsi
    rax = v16868;

    // 0x140f93e89: mov r9, r14
    r9 = v16161;

    // 0x140f93e9e: mov rax, qword ptr [rbp - 0x130]
    rax = v8921;

    // 0x140f93ea9: mov rsi, rdx
    rsi = v16798;

    // 0x140f93eac: lea r14, [rdi + rdx]
    r14 = v16798;

    // 0x140f93eb0: sub rax, r14
    rax = t97;

    // 0x140f93eb7: add rdi, r9
    rdi = v16915;

    // 0x140f93eba: sub rbx, rdi
    rbx = v16802;

    // 0x140f93ec1: sub rax, r9
    rax = v16907;

    // 0x140f93ec4: sub rax, rbx
    rax = v16939;

    // 0x140f93ec7: mov rdx, rax
    rdx = v16947;

    // 0x140f93ed7: mov rax, qword ptr [rbp - 0x158]
    rax = v9034;

    // 0x140f93ede: mov r12, rax
    r12 = v16967;

    // 0x140f93ee1: xor r12, r15
    r12 = v16965;

    // 0x140f93ee8: mov rcx, r12
    rcx = v16978;

    // 0x140f93eef: mov r13, r12
    r13 = v16978;

    // 0x140f93ef9: mov r10, rdi
    r10 = v16957;

    // 0x140f93efc: sub r10, rsi
    r10 = t98;

    // 0x140f93f09: xor rax, r11
    rax = v17017;

    // 0x140f93f10: mov rcx, rax
    rcx = v17026;

    // 0x140f93f13: mov rsi, rax
    rsi = v17026;

    // 0x140f93f49: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v11226;

    // 0x140f93f58: mov r11, qword ptr [rbp - 0x28]
    r11 = v13601;

    // 0x140f93f60: add rsi, r10
    rsi = v17009;

    // 0x140f93f63: mov r12, rbx
    r12 = v16935;

    // 0x140f93f66: sub rsi, rbx
    rsi = v17111;

    // 0x140f93f69: sub rsi, rdx
    rsi = v17121;

    // 0x140f93f6c: mov r15, qword ptr [rbp - 0xd0]
    r15 = v13974;

    // 0x140f93f77: add rcx, r10
    rcx = t99;

    // 0x140f93f7a: sub rcx, rbx
    rcx = v17143;

    // 0x140f93f7d: sub rcx, rdx
    rcx = v17151;

    // 0x140f93f80: sub rcx, rsi
    rcx = v17159;

    // 0x140f93f8d: add rax, rcx
    rax = t100;

    // 0x140f93f90: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v13344;

    // 0x140f93fa5: add rcx, r10
    rcx = v17009;

    // 0x140f93fa8: add r10, qword ptr [rbp - 0x258]
    r10 = v17009;

    // 0x140f93faf: add r9, r14
    r9 = v16905;

    // 0x140f93fb2: sub rdi, r12
    rdi = v16957;

    // 0x140f93fb5: sub rcx, r12
    rcx = v17193;

    // 0x140f93fb8: sub r10, r12
    r10 = v17201;

    // 0x140f93fbb: add r9, r12
    r9 = v17209;

    // 0x140f93fbe: sub rdi, rdx
    rdi = v17217;

    // 0x140f93fc1: sub rcx, rdx
    rcx = v17225;

    // 0x140f93fc4: sub r10, rdx
    r10 = v17233;

    // 0x140f93fc7: add r9, rdx
    r9 = v17241;

    // 0x140f93fca: sub rdi, rsi
    rdi = v17249;

    // 0x140f93fcd: sub rcx, rsi
    rcx = v17257;

    // 0x140f93fd0: sub r10, rsi
    r10 = v17265;

    // 0x140f93fd3: add r9, rsi
    r9 = v17273;

    // 0x140f93fd6: mov r14, qword ptr [rbp - 0xa8]
    r14 = v14169;

    // 0x140f93fe1: sub rdi, rax
    rdi = v17281;

    // 0x140f93fe4: sub rcx, rax
    rcx = v17289;

    // 0x140f93fe7: sub r10, rax
    r10 = v17297;

    // 0x140f93fea: add r9, rax
    r9 = v17305;

    // 0x140f93ff2: sub rcx, rdi
    rcx = v17327;

    // 0x140f93ff5: sub r10, rdi
    r10 = v17335;

    // 0x140f93ff8: add r9, rdi
    r9 = v17343;

    // 0x140f93ffb: mov r12, qword ptr [rbp - 0x58]
    r12 = v14898;

    // 0x140f94003: sub r10, rcx
    r10 = v17363;

    // 0x140f94006: add r9, rcx
    r9 = v17371;

    // 0x140f94009: mov r13, qword ptr [rbp - 0x68]
    r13 = v15062;

    // 0x140f94011: add r9, r10
    r9 = v17393;

    // 0x140f94014: mov rbx, qword ptr [rbp - 0x168]
    rbx = v7289;

    // 0x140f94022: mov r10, qword ptr [rbp - 0x10]
    r10 = v14450;

    // 0x140f94026: mov rax, qword ptr [rbp - 0x40]
    rax = v16836;

    // 0x140f9402a: add r10, rax
    r10 = v17430;

    // 0x140f9402d: sub r8, rax
    r8 = v16818;

    // 0x140f94048: mov r9, r11
    r9 = v17105;

    // 0x140f9404b: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v13826;

    // 0x140f94055: sub rcx, rax
    rcx = v17474;

    // 0x140f94058: mov rdx, rcx
    rdx = v17482;

    // 0x140f9406c: mov rdx, qword ptr [rbp - 0x100]
    rdx = v13954;

    // 0x140f94076: sub rdx, rax
    rdx = v17508;

    // 0x140f94079: sub rdx, rcx
    rdx = v17516;

    // 0x140f9408d: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v14717;

    // 0x140f94097: sub rdx, rax
    rdx = v17548;

    // 0x140f9409a: sub rdx, rcx
    rdx = v17556;

    // 0x140f9409d: sub rdx, rsi
    rdx = v17564;

    // 0x140f940b4: mov rdx, r10
    rdx = v17432;

    // 0x140f940b7: add rdx, rax
    rdx = v17466;

    // 0x140f940ba: sub r8, rax
    r8 = v17590;

    // 0x140f940bd: add rdx, rcx
    rdx = v17502;

    // 0x140f940c0: sub r8, rcx
    r8 = v17608;

    // 0x140f940c3: add rdx, rsi
    rdx = v17542;

    // 0x140f940c6: sub r8, rsi
    r8 = v17624;

    // 0x140f940cd: mov r11, r12
    r11 = v17379;

    // 0x140f940d0: add rdx, rdi
    rdx = v17648;

    // 0x140f940d3: sub r8, rdi
    r8 = v17640;

    // 0x140f940e7: add rax, rdx
    rax = v17654;

    // 0x140f94113: mov r10, qword ptr [rbp - 0x170]
    r10 = v8309;

    // 0x140f9411a: mov rcx, qword ptr [rbp - 0x128]
    rcx = v8231;

    // 0x140f94131: add rax, qword ptr [rbp - 0x78]
    rax = t101;

    // 0x140f9413c: mov r12, rbx
    r12 = v17415;

    // 0x140f9413f: mov rax, qword ptr [rbp - 0x30]
    rax = v13621;

    // 0x140f94151: mov rsi, qword ptr [rbp - 0x38]
    rsi = v16853;

    // 0x140f94155: mov rbx, qword ptr [rbp - 0x50]
    rbx = v16880;

    // 0x140f94159: sub rsi, rbx
    rsi = v17784;

    // 0x140f9415c: add rcx, rsi
    rcx = v17778;

    // 0x140f94167: sub rsi, rcx
    rsi = v17788;

    // 0x140f94174: lea rdx, [rsi + r8]
    rdx = v17816;

    // 0x140f9417c: sub rsi, rdx
    rsi = v17808;

    // 0x140f94189: add rdi, rsi
    rdi = v17832;

    // 0x140f94194: sub rsi, rdi
    rsi = v17824;

    // 0x140f941a1: add r9, rsi
    r9 = v17854;

    // 0x140f941a9: sub rsi, r9
    rsi = v17846;

    // 0x140f941ac: add r8, rsi
    r8 = v17816;

    // 0x140f941b3: sub rsi, r8
    rsi = v17868;

    // 0x140f941b6: mov r11, r8
    r11 = v17884;

    // 0x140f941b9: mov r8, rsi
    r8 = v17888;

    // 0x140f941c6: add rsi, r8
    rsi = v17900;

    // 0x140f941cd: add rax, r10
    rax = v17733;

    // 0x140f941d0: add rax, rbx
    rax = v17914;

    // 0x140f941d3: add rax, rcx
    rax = v17922;

    // 0x140f941d6: add rax, rdx
    rax = v17930;

    // 0x140f941d9: add rax, rdi
    rax = v17938;

    // 0x140f941dc: add rax, r9
    rax = v17946;

    // 0x140f941df: add rax, r11
    rax = v17954;

    // 0x140f941e2: add rax, rsi
    rax = v17962;

    // 0x140f941f2: add rcx, qword ptr [rbp - 0x110]
    rcx = t102;

    // 0x140f94200: pop rbp
    rbp = v7299;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v17714;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v17755;

    // 0x14038d65a: mov rsp, r12
    rsp = v17774;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t103;
    zmm0 = t104;
    zmm0 = t105;
    zmm0 = t106;
    zmm0 = t107;
    zmm0 = t108;

    // 0x14038d691: mov r12, rsp
    r12 = v18812;

    // 0x1418bf1d6: mov rax, qword ptr [r12]
    rax = v15084;

    // 0x1418bf1e4: add rcx, rax
    rcx = t109;

    // 0x1418bf1f5: add rdx, rax
    rdx = t110;

    // 0x1418bf200: add rcx, qword ptr [r12 + 0xc0]
    rcx = t111;

    // 0x1418bf212: add rax, rcx
    rax = t112;

    // 0x1413be727: mov rbp, rsp
    rbp = v18904;

    // 0x1413be739: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v18865;

    // 0x1413be750: setb sil
    rsi = t113;

    // 0x1413be76a: seta dil
    rdi = t114;

    // 0x1413be778: xor rcx, rbx
    rcx = t115;

    // 0x1413be785: add rcx, r9
    rcx = t116;

    // 0x1413be796: add rax, rcx
    rax = t117;

    // 0x1413be799: imul rax, rdi
    rax = t118;

    // 0x1413be7b0: seta dl
    rdx = t119;

    // 0x1413be7c9: xor rcx, rbx
    rcx = t120;

    // 0x1413be7cc: add rcx, r9
    rcx = t121;

    // 0x1413be7cf: sub rcx, rax
    rcx = t122;

    // 0x1413be7dc: add rax, rcx
    rax = t123;

    // 0x1413be7df: imul rax, rdx
    rax = t124;

    // 0x1413be807: seta al
    rax = t125;

    // 0x1413be817: mov r10, r11
    r10 = v19072;

    // 0x1413be81a: xor r10, r9
    r10 = v19164;

    // 0x1413be821: mov rcx, r10
    rcx = v19175;

    // 0x1413be828: mov r8, r10
    r8 = v19175;

    // 0x1413be843: mov r10, r11
    r10 = v19072;

    // 0x1413be846: mov r14, r11
    r14 = v19072;

    // 0x1413be849: xor r10, r9
    r10 = v19215;

    // 0x1413be850: mov rcx, r10
    rcx = v19228;

    // 0x1413be857: mov rsi, r10
    rsi = v19228;

    // 0x1413be868: mov ecx, ebx
    rcx = t126;

    // 0x1413be86a: and ecx, eax
    rcx = t127;

    // 0x1413be88c: mov r11, rax
    r11 = v19324;

    // 0x1413be8a4: mov r9, r14
    r9 = v19219;

    // 0x1413be8a7: xor r9, r8
    r9 = v19339;

    // 0x1413be8ae: mov rcx, r9
    rcx = v19361;

    // 0x1413be8b5: mov r10, r9
    r10 = v19361;

    // 0x1413be8c9: mov r15, rsi
    r15 = v19264;

    // 0x1413be8f7: mov r9, r14
    r9 = v19219;

    // 0x1413be8fa: xor r9, r8
    r9 = v19450;

    // 0x1413be901: mov rcx, r9
    rcx = v19461;

    // 0x1413be908: mov r10, r9
    r10 = v19461;

    // 0x1413be93d: mov r13, qword ptr [r12 + 0xf0]
    r13 = t128;

    // 0x1413be94f: mov r10, r13
    r10 = v19558;

    // 0x1413be952: xor r10, r9
    r10 = t129;

    // 0x1413be955: imul r10, r9
    r10 = t130;

    // 0x1413be959: mov rcx, r10
    rcx = v19571;

    // 0x1413be95c: shr rcx, 0x3c
    rcx = t131;

    // 0x1413be960: mov r8, r10
    r8 = v19571;

    // 0x1413be963: shr r8, 0x20
    r8 = t132;

    // 0x1413be967: shr r8, cl
    r8 = t133;

    // 0x1413be974: mov rax, r13
    rax = v19558;

    // 0x1413be977: xor rax, r14
    rax = t134;

    // 0x1413be97a: imul rax, r14
    rax = t135;

    // 0x1413be97e: mov rcx, rax
    rcx = v19611;

    // 0x1413be981: shr rcx, 0x3c
    rcx = t136;

    // 0x1413be985: mov r15, rax
    r15 = v19611;

    // 0x1413be988: shr r15, 0x20
    r15 = t137;

    // 0x1413be98c: shr r15, cl
    r15 = t138;

    // 0x1413be98f: xor r8, r10
    r8 = t139;

    // 0x1413be992: imul r8, r9
    r8 = t140;

    // 0x1413be996: xor r15, rax
    r15 = t141;

    // 0x1413be999: imul r15, r14
    r15 = t142;

    // 0x1413be99d: xor r8, r15
    r8 = t143;

    // 0x1413be9aa: xor r9, r8
    r9 = t144;

    // 0x1413be9b7: mov r10, r13
    r10 = v19558;

    // 0x1413be9ba: xor r10, r8
    r10 = t145;

    // 0x1413be9bd: imul r10, r8
    r10 = t146;

    // 0x1413be9c1: mov rcx, r10
    rcx = v19689;

    // 0x1413be9c4: shr rcx, 0x3c
    rcx = t147;

    // 0x1413be9c8: mov r14, r10
    r14 = v19689;

    // 0x1413be9cb: shr r14, 0x20
    r14 = t148;

    // 0x1413be9cf: shr r14, cl
    r14 = t149;

    // 0x1413be9d2: xor r14, r10
    r14 = t150;

    // 0x1413be9d5: imul r14, r8
    r14 = t151;

    // 0x1413be9d9: xor r14, r15
    r14 = t152;

    // 0x1413be9ed: xor rcx, r14
    rcx = t153;

    // 0x1413be9f0: mov edx, ebx
    rdx = t154;

    // 0x1413be9f2: and dl, dil
    rdx = t155;

    // 0x1413be9f8: or rcx, r9
    rcx = t156;

    // 0x1413be9fb: sete r8b
    r8 = t157;

    // 0x1413bea09: mov r10, r13
    r10 = v19558;

    // 0x1413bea0c: xor r10, r9
    r10 = t158;

    // 0x1413bea0f: imul r10, r9
    r10 = t159;

    // 0x1413bea13: mov rcx, r10
    rcx = v19790;

    // 0x1413bea16: shr rcx, 0x3c
    rcx = t160;

    // 0x1413bea1a: mov r14, r10
    r14 = v19790;

    // 0x1413bea1d: shr r14, 0x20
    r14 = t161;

    // 0x1413bea21: shr r14, cl
    r14 = t162;

    // 0x1413bea24: and r8b, dil
    r8 = t163;

    // 0x1413bea27: xor r14, r10
    r14 = t164;

    // 0x1413bea2a: imul r14, r9
    r14 = t165;

    // 0x1413bea2e: xor r14, r15
    r14 = t166;

    // 0x1413bea43: sete dil
    rdi = t167;

    // 0x1413bea47: movzx ecx, r8b
    rcx = t168;

    // 0x1413bea4b: and edi, ecx
    rdi = t169;

    // 0x1413bea4d: mov r14, rdi
    r14 = v19863;

    // 0x1413bea66: mov r8, rax
    r8 = v19883;

    // 0x1413bea69: mov r10, rax
    r10 = v19883;

    // 0x1413bea6c: xor r8, rdi
    r8 = v19885;

    // 0x1413bea73: mov rcx, r8
    rcx = v19898;

    // 0x1413bea7a: mov rax, r8
    rax = v19898;

    // 0x1413bea87: mov r15, rax
    r15 = v19927;

    // 0x1413bea94: mov rax, r10
    rax = v19889;

    // 0x1413bea97: xor r10, r9
    r10 = v19936;

    // 0x1413bea9e: mov rcx, r10
    rcx = v19947;

    // 0x1413beaa5: mov r8, r10
    r8 = v19947;

    // 0x1413beac7: mov r9, rax
    r9 = v19938;

    // 0x1413bead1: xor r9, rdi
    r9 = v19998;

    // 0x1413bead8: mov rcx, r9
    rcx = v20020;

    // 0x1413beadf: mov r10, r9
    r10 = v20020;

    // 0x1413beae6: shr r10, cl
    r10 = v20035;

    // 0x1413beb21: mov r9, rax
    r9 = v19938;

    // 0x1413beb24: xor r9, r8
    r9 = v20103;

    // 0x1413beb2b: mov rcx, r9
    rcx = v20114;

    // 0x1413beb32: mov r10, r9
    r10 = v20114;

    // 0x1413beb53: mov r10, qword ptr [rbp - 0x18]
    r10 = v19059;

    // 0x1413beb57: mov r8d, r10d
    r8 = t170;

    // 0x1413beb5a: mov r9, rbx
    r9 = v18928;

    // 0x1413beb64: and r8b, r9b
    r8 = t171;

    // 0x1413beb6f: mov cl, byte ptr [rbp - 0x10]
    rcx = t172;

    // 0x1413beb72: or cl, dl
    rcx = t173;

    // 0x1413beb74: movzx ecx, cl
    rcx = t174;

    // 0x1413beb77: or rsi, rcx
    rsi = t175;

    // 0x1413beb84: mov rdx, r10
    rdx = v20170;

    // 0x1413beb8b: movzx ecx, r8b
    rcx = t176;

    // 0x1413beb93: or rax, rcx
    rax = v20264;

    // 0x1413beb9a: mov rbx, rsi
    rbx = v20224;

    // 0x1413beb9d: or rbx, r11
    rbx = t177;

    // 0x1413beba0: or rbx, qword ptr [rbp - 0x68]
    rbx = t178;

    // 0x1413beba4: or rbx, r14
    rbx = t179;

    // 0x1413beba7: or rbx, rax
    rbx = t180;

    // 0x1413bebb4: imul rcx, rbx
    rcx = t181;

    // 0x1413bebc2: add rax, rcx
    rax = t182;

    // 0x1413bebc5: mov r10, rax
    r10 = v20333;

    // 0x1413bebd2: xor rcx, r9
    rcx = t183;

    // 0x1413bebd5: add rcx, qword ptr [rbp - 0x38]
    rcx = t184;

    // 0x1413bebe3: add r8, rcx
    r8 = t185;

    // 0x1413bebe6: imul r8, rdx
    r8 = t186;

    // 0x1413bebf1: mov rcx, r13
    rcx = v19558;

    // 0x1413bebf4: shr rcx, 0x24
    rcx = t187;

    // 0x1413bec02: mov rax, rcx
    rax = v20387;

    // 0x1413bec05: mul rdx
    rax = t188;
    rdx = t189;

    // 0x1413bec08: mov rsi, rax
    rsi = v20398;

    // 0x1413bec0b: imul edi, ecx, -0x52
    rdi = t190;

    // 0x1413bec0e: add edi, edx
    rdi = t191;

    // 0x1413bec10: imul r10, qword ptr [r12 + 0xe8]
    r10 = t192;

    // 0x1413bec27: imul rax, qword ptr [rbp - 0x48]
    rax = t193;

    // 0x1413bec2c: add rax, qword ptr [r12 + 0xc0]
    rax = t194;

    // 0x1413bec42: and r13, rcx
    r13 = t195;

    // 0x1413bec4f: mov rax, r13
    rax = v20461;

    // 0x1413bec52: mul rdx
    rax = t196;
    rdx = t197;

    // 0x1413bec55: mov r11, rdx
    r11 = v20473;

    // 0x1413bec58: add rax, rsi
    rax = t198;

    // 0x1413bec5b: adc r11d, edi
    r11 = t199;

    // 0x1413bec68: lea rsi, [rax + r10]
    rsi = t200;

    // 0x1413bec6c: and r10, rax
    r10 = t201;

    // 0x1413bec6f: add r10, r10
    r10 = t202;

    // 0x1413bec72: mov rdi, rsi
    rdi = v20498;

    // 0x1413bec75: sub rsi, r10
    rsi = t203;

    // 0x1413bec78: mov r10, rax
    r10 = v20479;

    // 0x1413bec7b: shr r10, 0x24
    r10 = t204;

    // 0x1413bec7f: shl r11d, 0x1c
    r11 = t205;

    // 0x1413bec83: or r11d, r10d
    r11 = t206;

    // 0x1413bec86: mov r10, rax
    r10 = v20479;

    // 0x1413bec89: and r10, rcx
    r10 = t207;

    // 0x1413bec8c: and rdi, rcx
    rdi = t208;

    // 0x1413bec8f: and rsi, rcx
    rsi = t209;

    // 0x1413bec92: shr rax, 0x23
    rax = t210;

    // 0x1413bec96: and eax, 0x3824532
    rax = t211;

    // 0x1413beca0: seta cl
    rcx = t212;

    // 0x1413beca3: or ecx, eax
    rcx = t213;

    // 0x1413beca8: adc r11d, 0
    r11 = t214;

    // 0x1413becac: sub r11d, ecx
    r11 = t215;

    // 0x1413becaf: add r11d, 0x9c12299
    r11 = t216;

    // 0x1413becc8: mov r15, r12
    r15 = v18821;

    // 0x1413beccb: mov r12, rdx
    r12 = v20648;

    // 0x1413becce: xor r12, rdi
    r12 = v20650;

    // 0x1413becd5: mov rcx, r12
    rcx = v20663;

    // 0x1413becdc: mov r10, r12
    r10 = v20663;

    // 0x1413bece3: shr r10, cl
    r10 = v20678;

    // 0x1413bece6: shl r11, 0x24
    r11 = t217;

    // 0x1413becea: or r11, rsi
    r11 = t218;

    // 0x1413becfe: mov r12, rdx
    r12 = v20648;

    // 0x1413bed01: xor r12, rdi
    r12 = v20717;

    // 0x1413bed08: mov rcx, r12
    rcx = v20728;

    // 0x1413bed0f: mov rsi, r12
    rsi = v20728;

    // 0x1413bed2d: mov rax, rdx
    rax = v20648;

    // 0x1413bed30: xor rax, r13
    rax = v20775;

    // 0x1413bed37: mov rcx, rax
    rcx = v20786;

    // 0x1413bed3e: mov r12, rax
    r12 = v20786;

    // 0x1413bed45: shr r12, cl
    r12 = v20801;

    // 0x1413bed69: mov r10, rdx
    r10 = v20648;

    // 0x1413bed6c: xor r10, rax
    r10 = v20843;

    // 0x1413bed73: mov rcx, r10
    rcx = v20854;

    // 0x1413bed7a: mov r13, r10
    r13 = v20854;

    // 0x1413bedb5: mov rax, qword ptr [rbp - 0x28]
    rax = v19027;

    // 0x1413bedb9: lea rax, [rax + r9]
    rax = t219;

    // 0x1413bedc1: mov r10, qword ptr [r15]
    r10 = v18844;

    // 0x1413bedc4: mov rcx, qword ptr [r15 + 8]
    rcx = v15490;

    // 0x1413bedd4: mov rcx, qword ptr [r15 + 0x100]
    rcx = v2055;

    // 0x1413beded: mov rcx, qword ptr [rbp - 0x30]
    rcx = v19109;

    // 0x1413bee07: xor rdx, rax
    rdx = v21021;

    // 0x1413bee0e: mov rcx, rdx
    rcx = v21030;

    // 0x1413bee15: mov r13, rdx
    r13 = v21030;

    // 0x1413bee52: mov rsi, r14
    rsi = v21118;

    // 0x1413bee55: sub rsi, r8
    rsi = v21120;

    // 0x1413bee58: imul rsi, qword ptr [rbp - 0x48]
    rsi = t220;

    // 0x1413bee5d: mov rax, qword ptr [rbp - 0x98]
    rax = v19430;

    // 0x1413bee6e: mov eax, dword ptr [rbp - 0x20]
    rax = t221;

    // 0x1413bee71: and al, cl
    rax = t222;

    // 0x1413bee76: mov rax, qword ptr [rbp - 0x50]
    rax = v19532;

    // 0x1413bee8a: imul rcx, rbx
    rcx = t223;

    // 0x1413bee98: add rdi, rcx
    rdi = t224;

    // 0x1413bee9b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v19219;

    // 0x1413beeb1: xor rdx, rdi
    rdx = v21210;

    // 0x1413beeb8: mov rcx, rdx
    rcx = v21219;

    // 0x1413beebf: mov rbx, rdx
    rbx = v21219;

    // 0x1413beed7: add rsi, r8
    rsi = v21130;

    // 0x1413beeeb: sub rbx, rsi
    rbx = t225;

    // 0x1413beef8: add r8, rbx
    r8 = t226;

    // 0x1413beeff: add r8, rsi
    r8 = v21266;

    // 0x1413bef02: mov rdx, qword ptr [rbp - 0x90]
    rdx = v19558;

    // 0x1413bef09: sub r11, rdx
    r11 = t227;

    // 0x1413bef0c: mov r12, qword ptr [rbp - 0x58]
    r12 = v20277;

    // 0x1413bef10: imul r11, r12
    r11 = t228;

    // 0x1413bef14: add r11, rdx
    r11 = t229;

    // 0x1413bef21: xor rdx, rbx
    rdx = t230;

    // 0x1413bef24: imul rdx, rbx
    rdx = t231;

    // 0x1413bef28: mov rcx, rdx
    rcx = v21358;

    // 0x1413bef2b: shr rcx, 0x3c
    rcx = t232;

    // 0x1413bef2f: mov rsi, rdx
    rsi = v21358;

    // 0x1413bef32: shr rsi, 0x20
    rsi = t233;

    // 0x1413bef36: shr rsi, cl
    rsi = t234;

    // 0x1413bef39: xor rsi, rdx
    rsi = t235;

    // 0x1413bef3c: imul rsi, rbx
    rsi = t236;

    // 0x1413bef40: xor rsi, qword ptr [rbp - 0xd8]
    rsi = t237;

    // 0x1413bef51: sub rdx, r8
    rdx = t238;

    // 0x1413bef54: movzx ebx, byte ptr [rbp - 1]
    rbx = t239;

    // 0x1413bef58: imul rdx, rbx
    rdx = t240;

    // 0x1413bef5c: mov r13, rsi
    r13 = v21398;

    // 0x1413bef5f: sub r13, r8
    r13 = t241;

    // 0x1413bef62: sub r13, rdx
    r13 = t242;

    // 0x1413bef6f: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v19938;

    // 0x1413bef76: xor rdi, r9
    rdi = v21441;

    // 0x1413bef7d: mov rcx, rdi
    rcx = v21452;

    // 0x1413bef84: mov rax, rdi
    rax = v21452;

    // 0x1413bef98: add rcx, r13
    rcx = t243;

    // 0x1413befa9: mov r13, qword ptr [rbp - 0xa0]
    r13 = v19863;

    // 0x1413befb0: imul rcx, r13
    rcx = t244;

    // 0x1413befb4: lea rdi, [rdx + rcx]
    rdi = t245;

    // 0x1413befb8: add rdi, r8
    rdi = t246;

    // 0x1413befbb: sub rax, r8
    rax = t247;

    // 0x1413befbe: sub rax, rdx
    rax = t248;

    // 0x1413befc1: sub rax, rcx
    rax = t249;

    // 0x1413befce: sub rcx, rdi
    rcx = t250;

    // 0x1413befd1: imul rcx, qword ptr [rbp - 0x60]
    rcx = t251;

    // 0x1413befd6: sub rax, rcx
    rax = t252;

    // 0x1413befe3: add rdx, rax
    rdx = t253;

    // 0x1413befe6: add rdi, r10
    rdi = t254;

    // 0x1413befe9: add rdi, rcx
    rdi = t255;

    // 0x1413beff6: add r15, rdi
    r15 = t256;

    // 0x1413beffe: add r15, rdx
    r15 = v21599;

    // 0x1413bf001: mov r9, qword ptr [rbp - 0xb0]
    r9 = v19324;

    // 0x1413bf00c: or r9, qword ptr [rbp - 0xc0]
    r9 = t257;

    // 0x1413bf021: mov rcx, qword ptr [rbp - 0x70]
    rcx = v20952;

    // 0x1413bf025: imul rdx, rcx
    rdx = t258;

    // 0x1413bf029: or r9, r13
    r9 = t259;

    // 0x1413bf02c: imul r9, rcx
    r9 = t260;

    // 0x1413bf03e: imul r8, r9
    r8 = t261;

    // 0x1413bf042: add r8, rdx
    r8 = t262;

    // 0x1413bf045: imul rcx, rdi
    rcx = t263;

    // 0x1413bf049: imul r9, rax
    r9 = t264;

    // 0x1413bf04d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v21006;

    // 0x1413bf051: add rcx, rdi
    rcx = v21672;

    // 0x1413bf054: add r9, rcx
    r9 = t265;

    // 0x1413bf057: mov rcx, r12
    rcx = v21335;

    // 0x1413bf05a: imul r9, r12
    r9 = t266;

    // 0x1413bf05e: add r9, r8
    r9 = t267;

    // 0x1413bf061: mov r12, qword ptr [rbp - 0x78]
    r12 = v20652;

    // 0x1413bf08a: add rdx, qword ptr [rbp - 0x80]
    rdx = v20965;

    // 0x1413bf08e: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v18928;

    // 0x1413bf095: not dil
    rdi = t268;

    // 0x1413bf098: movzx edi, dil
    rdi = t269;

    // 0x1413bf09c: and edi, 1
    rdi = t270;

    // 0x1413bf09f: or rdi, qword ptr [rbp - 0xe8]
    rdi = t271;

    // 0x1413bf0a6: or rdi, r13
    rdi = t272;

    // 0x1413bf0a9: or rdi, rcx
    rdi = t273;

    // 0x1413bf0b0: add rdi, rax
    rdi = v21738;

    // 0x1413bf0b8: mov rax, qword ptr [rbp - 0x18]
    rax = v20419;

    // 0x1413bf0cc: mov r9, qword ptr [rbp - 0x50]
    r9 = v21159;

    // 0x1413bf0d0: mov rdx, qword ptr [rbp - 0x40]
    rdx = v21276;

    // 0x1413bf0d8: mov rcx, r10
    rcx = v20950;

    // 0x1413bf0db: lea rax, [r10 + rdx]
    rax = v20950;

    // 0x1413bf0df: mov r10, rdx
    r10 = v21844;

    // 0x1413bf0ec: sub r8, rax
    r8 = t274;

    // 0x1413bf0ef: imul r8, rbx
    r8 = t275;

    // 0x1413bf0fa: mov rdi, qword ptr [rbp - 0x48]
    rdi = v19272;

    // 0x1413bf0fe: imul r14, rdi
    r14 = t276;

    // 0x1413bf10c: add rdx, r14
    rdx = t277;

    // 0x1413bf113: sub r14, rdx
    r14 = v21878;

    // 0x1413bf120: add r11, r14
    r11 = t278;

    // 0x1413bf123: imul r11, rbx
    r11 = t279;

    // 0x1413bf127: or rbx, rdi
    rbx = t280;

    // 0x1413bf12a: or rbx, r13
    rbx = t281;

    // 0x1413bf12d: or rbx, qword ptr [rbp - 0x58]
    rbx = t282;

    // 0x1413bf131: or rbx, r9
    rbx = v21932;

    // 0x1413bf134: mov rdi, qword ptr [rbp - 0x88]
    rdi = v20991;

    // 0x1413bf13b: mov r9, qword ptr [rbp - 0x28]
    r9 = v20978;

    // 0x1413bf13f: sub r9, rdi
    r9 = v21948;

    // 0x1413bf142: imul rbx, r9
    rbx = t283;

    // 0x1413bf146: add rbx, rdi
    rbx = v21958;

    // 0x1413bf151: mov rdi, qword ptr [rbp - 0x20]
    rdi = v21195;

    // 0x1413bf15d: sub rsi, r10
    rsi = v21398;

    // 0x1413bf160: sub rsi, r8
    rsi = t284;

    // 0x1413bf16d: add rdi, rsi
    rdi = t285;

    // 0x1413bf170: add r8, rax
    r8 = t286;

    // 0x1413bf17d: add rax, r8
    rax = t287;

    // 0x1413bf180: imul rdi, r13
    rdi = t288;

    // 0x1413bf184: add rax, rdi
    rax = t289;

    // 0x1413bf199: add rax, rcx
    rax = t290;

    // 0x1413bf1a4: sub r14, r11
    r14 = t291;

    // 0x1413bf1b1: add rax, r14
    rax = t292;

    // 0x1413bf1b4: imul rax, r13
    rax = t293;

    // 0x1413bf1b8: sub r14, rax
    r14 = t294;

    // 0x1413bf1c5: add rsi, r14
    rsi = t295;

    // 0x1413bf1c8: imul rsi, qword ptr [rbp - 0x60]
    rsi = t296;

    // 0x1413bf1cd: sub r14, rsi
    r14 = t297;

    // 0x1413bf1da: add rdi, r14
    rdi = t298;

    // 0x1413bf1e2: add rdx, qword ptr [rbp - 0x38]
    rdx = v20440;

    // 0x1413bf1e6: add rdx, r11
    rdx = t299;

    // 0x1413bf1e9: add rdx, rax
    rdx = t300;

    // 0x1413bf1ec: add rdx, rsi
    rdx = t301;

    // 0x1413bf1ef: add rdx, rdi
    rdx = v22172;

    // 0x1413bf1fc: add rax, rdx
    rax = t302;

    // 0x1413bf1ff: add rax, r15
    rax = t303;

    // 0x1413bf209: pop rbp
    rbp = v18004;

    // 0x14049dc6b: mov rsp, r12
    rsp = v21712;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v21704;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v15664;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v21797;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v21816;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v21341;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = 0x0;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v21962;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = 0x0;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v21981;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v17407;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14049dc7b: ret
    rsp = 0x7fff001ff3a0;

    // 0x1403a0cb3: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xc;
    *(uint64_t*)0x7fff001fee38 = 0x1403a0cb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t304;
    *(uint8_t*)0x7fff001fee4e = t305;
    *(uint8_t*)0x7fff001fee4d = t306;
    *(uint8_t*)0x7fff001fee4c = t307;
    *(uint8_t*)0x7fff001fee4b = t308;
    *(uint8_t*)0x7fff001fee4a = t309;
    *(uint8_t*)0x7fff001fee49 = t310;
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
    *(uint8_t*)0x7fff001fee77 = t311;
    *(uint8_t*)0x7fff001fee76 = t312;
    *(uint8_t*)0x7fff001fee75 = t313;
    *(uint8_t*)0x7fff001fee74 = t314;
    *(uint8_t*)0x7fff001fee73 = t315;
    *(uint8_t*)0x7fff001fee72 = t316;
    *(uint8_t*)0x7fff001fee71 = t317;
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
    *(uint8_t*)0x7fff001fee97 = t318;
    *(uint8_t*)0x7fff001fee96 = t319;
    *(uint8_t*)0x7fff001fee95 = t320;
    *(uint8_t*)0x7fff001fee94 = t321;
    *(uint8_t*)0x7fff001fee93 = t322;
    *(uint8_t*)0x7fff001fee92 = t323;
    *(uint8_t*)0x7fff001fee91 = t324;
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
    *(uint8_t*)0x7fff001feecf = t325;
    *(uint8_t*)0x7fff001feece = t326;
    *(uint8_t*)0x7fff001feecd = t327;
    *(uint8_t*)0x7fff001feecc = t328;
    *(uint8_t*)0x7fff001feecb = t329;
    *(uint8_t*)0x7fff001feeca = t330;
    *(uint8_t*)0x7fff001feec9 = t331;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t332;
    *(uint8_t*)0x7fff001fee26 = t333;
    *(uint8_t*)0x7fff001fee25 = t334;
    *(uint8_t*)0x7fff001fee24 = t335;
    *(uint8_t*)0x7fff001fee23 = t336;
    *(uint8_t*)0x7fff001fee22 = t337;
    *(uint8_t*)0x7fff001fee21 = t338;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t339;
    *(uint8_t*)0x7fff001fef2e = t340;
    *(uint8_t*)0x7fff001fef2d = t341;
    *(uint8_t*)0x7fff001fef2c = t342;
    *(uint8_t*)0x7fff001fef2b = t343;
    *(uint8_t*)0x7fff001fef2a = t344;
    *(uint8_t*)0x7fff001fef29 = t345;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t346;
    *(uint8_t*)0x7fff001fef3e = t347;
    *(uint8_t*)0x7fff001fef3d = t348;
    *(uint8_t*)0x7fff001fef3c = t349;
    *(uint8_t*)0x7fff001fef3b = t350;
    *(uint8_t*)0x7fff001fef3a = t351;
    *(uint8_t*)0x7fff001fef39 = t352;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t353;
    *(uint8_t*)0x7fff001fef46 = t354;
    *(uint8_t*)0x7fff001fef45 = t355;
    *(uint8_t*)0x7fff001fef44 = t356;
    *(uint8_t*)0x7fff001fef43 = t357;
    *(uint8_t*)0x7fff001fef42 = t358;
    *(uint8_t*)0x7fff001fef41 = t359;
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
    *(uint8_t*)0x7fff001fef67 = t360;
    *(uint8_t*)0x7fff001fef66 = t361;
    *(uint8_t*)0x7fff001fef65 = t362;
    *(uint8_t*)0x7fff001fef64 = t363;
    *(uint8_t*)0x7fff001fef63 = t364;
    *(uint8_t*)0x7fff001fef62 = t365;
    *(uint8_t*)0x7fff001fef61 = t366;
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
    *(uint8_t*)0x7fff001fef97 = t367;
    *(uint8_t*)0x7fff001fef96 = t368;
    *(uint8_t*)0x7fff001fef95 = t369;
    *(uint8_t*)0x7fff001fef94 = t370;
    *(uint8_t*)0x7fff001fef93 = t371;
    *(uint8_t*)0x7fff001fef92 = t372;
    *(uint8_t*)0x7fff001fef91 = t373;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t374;
    *(uint8_t*)0x7fff001fef9e = t375;
    *(uint8_t*)0x7fff001fef9d = t376;
    *(uint8_t*)0x7fff001fef9c = t377;
    *(uint8_t*)0x7fff001fef9b = t378;
    *(uint8_t*)0x7fff001fef9a = t379;
    *(uint8_t*)0x7fff001fef99 = t380;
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
    *(uint8_t*)0x7fff001fefb7 = t381;
    *(uint8_t*)0x7fff001fefb6 = t382;
    *(uint8_t*)0x7fff001fefb5 = t383;
    *(uint8_t*)0x7fff001fefb4 = t384;
    *(uint8_t*)0x7fff001fefb3 = t385;
    *(uint8_t*)0x7fff001fefb2 = t386;
    *(uint8_t*)0x7fff001fefb1 = t387;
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

    // 0x1403a0cc2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1413562c2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1413562d3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14089a718: push rbp
    *(uint8_t*)0x7fff001fee37 = t360;
    *(uint8_t*)0x7fff001fee36 = t361;
    *(uint8_t*)0x7fff001fee35 = t362;
    *(uint8_t*)0x7fff001fee34 = t363;
    *(uint8_t*)0x7fff001fee33 = t364;
    *(uint8_t*)0x7fff001fee32 = t365;
    *(uint8_t*)0x7fff001fee31 = t366;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14089a744: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7ebeebe6709453c5;

    // 0x14089a74a: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v2820;

    // 0x14089a75d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7ebeebe6709453c6;

    // 0x14089a798: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2852;

    // 0x14089a7c4: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t388;
    *(uint8_t*)0x7fff001fedce = t389;
    *(uint8_t*)0x7fff001fedcd = t390;
    *(uint8_t*)0x7fff001fedcc = t391;
    *(uint8_t*)0x7fff001fedcb = t392;
    *(uint8_t*)0x7fff001fedca = t393;
    *(uint8_t*)0x7fff001fedc9 = t394;
    *(uint64_t*)0x7fff001fedc8 = v2936;

    // 0x14089a7ec: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v2915;

    // 0x14089a805: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0xa8991708;

    // 0x14089a814: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x29636e12b450c41;

    // 0x14089a81a: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3061;

    // 0x14089a82a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x29636e12b450c42;

    // 0x14089a831: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3091;

    // 0x14089a841: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3106;

    // 0x14089a84a: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t395;
    *(uint8_t*)0x7fff001fed4e = t396;
    *(uint8_t*)0x7fff001fed4d = t397;
    *(uint8_t*)0x7fff001fed4c = t398;
    *(uint8_t*)0x7fff001fed4b = t399;
    *(uint8_t*)0x7fff001fed4a = t400;
    *(uint8_t*)0x7fff001fed49 = t401;
    *(uint64_t*)0x7fff001fed48 = v3119;

    // 0x14089a856: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t402;
    *(uint8_t*)0x7fff001fedf6 = t403;
    *(uint8_t*)0x7fff001fedf5 = t404;
    *(uint8_t*)0x7fff001fedf4 = t405;
    *(uint8_t*)0x7fff001fedf3 = t406;
    *(uint8_t*)0x7fff001fedf2 = t407;
    *(uint8_t*)0x7fff001fedf1 = t408;
    *(uint64_t*)0x7fff001fedf0 = v3132;

    // 0x14089a862: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t409;
    *(uint8_t*)0x7fff001fed3e = t410;
    *(uint8_t*)0x7fff001fed3d = t411;
    *(uint8_t*)0x7fff001fed3c = t412;
    *(uint8_t*)0x7fff001fed3b = t413;
    *(uint8_t*)0x7fff001fed3a = t414;
    *(uint8_t*)0x7fff001fed39 = t415;
    *(uint64_t*)0x7fff001fed38 = v3145;

    // 0x14089a879: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t416;
    *(uint8_t*)0x7fff001fed2e = t417;
    *(uint8_t*)0x7fff001fed2d = t418;
    *(uint8_t*)0x7fff001fed2c = t419;
    *(uint8_t*)0x7fff001fed2b = t420;
    *(uint8_t*)0x7fff001fed2a = t421;
    *(uint8_t*)0x7fff001fed29 = t422;
    *(uint64_t*)0x7fff001fed28 = v3160;

    // 0x14089a890: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t423;
    *(uint8_t*)0x7fff001fed26 = t424;
    *(uint8_t*)0x7fff001fed25 = t425;
    *(uint8_t*)0x7fff001fed24 = t426;
    *(uint8_t*)0x7fff001fed23 = t427;
    *(uint8_t*)0x7fff001fed22 = t428;
    *(uint8_t*)0x7fff001fed21 = t429;
    *(uint64_t*)0x7fff001fed20 = v3175;

    // 0x14089a89f: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t430;
    *(uint8_t*)0x7fff001fed1e = t431;
    *(uint8_t*)0x7fff001fed1d = t432;
    *(uint8_t*)0x7fff001fed1c = t433;
    *(uint8_t*)0x7fff001fed1b = t434;
    *(uint8_t*)0x7fff001fed1a = t435;
    *(uint8_t*)0x7fff001fed19 = t436;
    *(uint64_t*)0x7fff001fed18 = v3188;

    // 0x14089a8b0: movups xmmword ptr [rcx + rax], xmm0
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x14089a8b7: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3222;

    // 0x14089a8c5: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x14089a8f3: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v3158;

    // 0x14089a8fd: mov qword ptr [rbp - 0x100], r12
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x14089a9a8: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v3438;

    // 0x14089aa24: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14089aa2e: mov qword ptr [r9 + r11], r13
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint64_t*)0x7fff001ff048 = v3572;

    // 0x14089aa8c: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3695;

    // 0x14089aaee: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3857;

    // 0x14089aafd: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3874;

    // 0x14089ab0c: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3891;

    // 0x14089abc5: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v4133;

    // 0x14089abe5: cmp r14, r8
    *(bytes<0>*)<sym> = v3980;

    // 0x14089abec: cmp r15, r8
    *(bytes<0>*)<sym> = v4022;

    // 0x14089abef: mov qword ptr [rbp - 0xc0], r15
    *(uint64_t*)0x7fff001fed70 = v4022;

    // 0x14089ac01: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v4209;

    // 0x14089ac0d: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14089ac2b: cmp rdx, rcx
    *(bytes<0>*)<sym> = v4157;

    // 0x14089ac5a: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v4339;

    // 0x14089acfa: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v4551;

    // 0x14089ad14: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v4570;

    // 0x14089ad24: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4602;

    // 0x14089ad38: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4631;

    // 0x14089ad81: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4718;

    // 0x14089adc7: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe1260e4f8cbdd537;

    // 0x14089adcd: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4813;

    // 0x14089ae91: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v5039;

    // 0x14089aef0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf7ace915ffff1d0f;

    // 0x14089af28: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5218;

    // 0x14089af36: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v5249;

    // 0x14089af46: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v5057;

    // 0x14089b027: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v5530;

    // 0x14089b06c: mov qword ptr [rbx + rcx], r12
    *(uint64_t*)0x7fff001fed08 = v5600;

    // 0x14089b087: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3bb5e0bd57d2c86e;

    // 0x14089b0a1: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v5430;

    // 0x14089b165: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2e = 0xdc;
    *(uint8_t*)0x7fff001fee2d = 0x7b;
    *(uint8_t*)0x7fff001fee2c = 0xb8;
    *(uint8_t*)0x7fff001fee2b = 0x9d;
    *(uint8_t*)0x7fff001fee2a = 0x25;
    *(uint8_t*)0x7fff001fee29 = 0x66;
    *(uint64_t*)0x7fff001fee28 = v5935;

    // 0x14089b1bf: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v6006;

    // 0x14089b266: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v5654;

    // 0x14089b281: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v5933;

    // 0x14089b2d6: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6422;

    // 0x14089b32d: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t437;
    *(uint8_t*)0x7fff001fedf6 = t438;
    *(uint8_t*)0x7fff001fedf5 = t439;
    *(uint8_t*)0x7fff001fedf4 = t440;
    *(uint8_t*)0x7fff001fedf3 = t441;
    *(uint8_t*)0x7fff001fedf2 = t442;
    *(uint8_t*)0x7fff001fedf1 = t443;
    *(uint64_t*)0x7fff001fedf0 = v6542;

    // 0x14089b346: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0xfc000001;

    // 0x14089b35a: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x14089b365: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x3fffff;

    // 0x14089b375: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x3fffff;

    // 0x14089b383: mov qword ptr [r10], r14
    *(uint64_t*)0x7fff001fee40 = v6692;

    // 0x14089b386: mov qword ptr [r10 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t444;
    *(uint8_t*)0x7fff001fee4e = t445;
    *(uint8_t*)0x7fff001fee4d = t446;
    *(uint8_t*)0x7fff001fee4c = t447;
    *(uint8_t*)0x7fff001fee4b = t448;
    *(uint8_t*)0x7fff001fee4a = t449;
    *(uint8_t*)0x7fff001fee49 = t450;
    *(uint64_t*)0x7fff001fee48 = v6351;

    // 0x14089b38e: mov qword ptr [r10 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t451;
    *(uint8_t*)0x7fff001fee76 = t452;
    *(uint8_t*)0x7fff001fee75 = t453;
    *(uint8_t*)0x7fff001fee74 = t454;
    *(uint8_t*)0x7fff001fee73 = t455;
    *(uint8_t*)0x7fff001fee72 = t456;
    *(uint8_t*)0x7fff001fee71 = t457;
    *(uint64_t*)0x7fff001fee70 = v6716;

    // 0x14089b392: mov qword ptr [r10 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t458;
    *(uint8_t*)0x7fff001feece = t459;
    *(uint8_t*)0x7fff001feecd = t460;
    *(uint8_t*)0x7fff001feecc = t461;
    *(uint8_t*)0x7fff001feecb = t462;
    *(uint8_t*)0x7fff001feeca = t463;
    *(uint8_t*)0x7fff001feec9 = t464;
    *(uint64_t*)0x7fff001feec8 = v6451;

    // 0x14089b3e9: mov qword ptr [r10 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t465;
    *(uint8_t*)0x7fff001fef2e = t466;
    *(uint8_t*)0x7fff001fef2d = t467;
    *(uint8_t*)0x7fff001fef2c = t468;
    *(uint8_t*)0x7fff001fef2b = t469;
    *(uint8_t*)0x7fff001fef2a = t470;
    *(uint8_t*)0x7fff001fef29 = t471;
    *(uint64_t*)0x7fff001fef28 = v6831;

    // 0x14089b423: mov qword ptr [r10 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v6900;

    // 0x14089b45a: mov qword ptr [r10 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t472;
    *(uint8_t*)0x7fff001fef9e = t473;
    *(uint8_t*)0x7fff001fef9d = t474;
    *(uint8_t*)0x7fff001fef9c = t475;
    *(uint8_t*)0x7fff001fef9b = t476;
    *(uint8_t*)0x7fff001fef9a = t477;
    *(uint8_t*)0x7fff001fef99 = t478;
    *(uint64_t*)0x7fff001fef98 = v6969;

    // 0x14089b479: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t479;
    *(uint8_t*)0x7fff001fefb6 = t480;
    *(uint8_t*)0x7fff001fefb5 = t481;
    *(uint8_t*)0x7fff001fefb4 = t482;
    *(uint8_t*)0x7fff001fefb3 = t483;
    *(uint8_t*)0x7fff001fefb2 = t484;
    *(uint8_t*)0x7fff001fefb1 = t485;
    *(uint64_t*)0x7fff001fefb0 = v7004;

    // 0x14089b4f4: mov qword ptr [r10 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7139;

    // 0x140f9205e: push rbp
    *(uint8_t*)0x7fff001fee37 = t486;
    *(uint8_t*)0x7fff001fee36 = t487;
    *(uint8_t*)0x7fff001fee35 = t488;
    *(uint8_t*)0x7fff001fee34 = t489;
    *(uint8_t*)0x7fff001fee33 = t490;
    *(uint8_t*)0x7fff001fee32 = t491;
    *(uint8_t*)0x7fff001fee31 = t492;
    *(uint64_t*)0x7fff001fee30 = v7299;

    // 0x140f92079: mov qword ptr [rbp - 0x250], r8
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v7328;

    // 0x140f920a1: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe639dc4ff662b5e0;

    // 0x140f920cc: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v7371;

    // 0x140f920f0: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v7445;

    // 0x140f92101: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0xb5;
    *(uint8_t*)0x7fff001fedd6 = 0x46;
    *(uint8_t*)0x7fff001fedd5 = 0x42;
    *(uint8_t*)0x7fff001fedd4 = 0x77;
    *(uint8_t*)0x7fff001fedd3 = 0x2;
    *(uint8_t*)0x7fff001fedd2 = 0xa1;
    *(uint8_t*)0x7fff001fedd1 = 0xd7;
    *(uint64_t*)0x7fff001fedd0 = v7341;

    // 0x140f92136: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v7528;

    // 0x140f9213d: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v7506;

    // 0x140f92162: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v7587;

    // 0x140f921d1: mov qword ptr [rbp - 0x118], r14
    *(uint64_t*)0x7fff001fed18 = v7608;

    // 0x140f9220a: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v7704;

    // 0x140f9226c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x48104ff34c875888;

    // 0x140f92279: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v7913;

    // 0x140f92295: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v7947;

    // 0x140f9229f: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v7967;

    // 0x140f922b3: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v7996;

    // 0x140f92342: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f9234b: mov dword ptr [rbp - 0x14c], ebx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint32_t*)0x7fff001fece4 = 0x1;

    // 0x140f9235e: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v8019;

    // 0x140f92381: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0xb2;
    *(uint8_t*)0x7fff001fed0e = 0xdc;
    *(uint8_t*)0x7fff001fed0d = 0x7b;
    *(uint8_t*)0x7fff001fed0c = 0xb8;
    *(uint8_t*)0x7fff001fed0b = 0x9d;
    *(uint8_t*)0x7fff001fed0a = 0x25;
    *(uint8_t*)0x7fff001fed09 = 0x66;
    *(uint64_t*)0x7fff001fed08 = v8231;

    // 0x140f9238d: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t493;
    *(uint8_t*)0x7fff001fed2e = t494;
    *(uint8_t*)0x7fff001fed2d = t495;
    *(uint8_t*)0x7fff001fed2c = t496;
    *(uint8_t*)0x7fff001fed2b = t497;
    *(uint8_t*)0x7fff001fed2a = t498;
    *(uint8_t*)0x7fff001fed29 = t499;
    *(uint64_t*)0x7fff001fed28 = v8244;

    // 0x140f92399: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t500;
    *(uint8_t*)0x7fff001fed16 = t501;
    *(uint8_t*)0x7fff001fed15 = t502;
    *(uint8_t*)0x7fff001fed14 = t503;
    *(uint8_t*)0x7fff001fed13 = t504;
    *(uint8_t*)0x7fff001fed12 = t505;
    *(uint8_t*)0x7fff001fed11 = t506;
    *(uint64_t*)0x7fff001fed10 = v8257;

    // 0x140f923a5: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x60;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x4;
    *(uint64_t*)0x7fff001fec38 = v8270;

    // 0x140f923b1: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t507;
    *(uint8_t*)0x7fff001fecd6 = t508;
    *(uint8_t*)0x7fff001fecd5 = t509;
    *(uint8_t*)0x7fff001fecd4 = t510;
    *(uint8_t*)0x7fff001fecd3 = t511;
    *(uint8_t*)0x7fff001fecd2 = t512;
    *(uint8_t*)0x7fff001fecd1 = t513;
    *(uint64_t*)0x7fff001fecd0 = v8283;

    // 0x140f923c0: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = t514;
    *(uint8_t*)0x7fff001fec36 = t515;
    *(uint8_t*)0x7fff001fec35 = t516;
    *(uint8_t*)0x7fff001fec34 = t517;
    *(uint8_t*)0x7fff001fec33 = t518;
    *(uint8_t*)0x7fff001fec32 = t519;
    *(uint8_t*)0x7fff001fec31 = t520;
    *(uint64_t*)0x7fff001fec30 = v8296;

    // 0x140f923cf: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x40;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x3d;
    *(uint64_t*)0x7fff001fecc0 = v8309;

    // 0x140f923de: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v8322;

    // 0x140f923ed: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v8335;

    // 0x140f923fc: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = t521;
    *(uint8_t*)0x7fff001fec1e = t522;
    *(uint8_t*)0x7fff001fec1d = t523;
    *(uint8_t*)0x7fff001fec1c = t524;
    *(uint8_t*)0x7fff001fec1b = t525;
    *(uint8_t*)0x7fff001fec1a = t526;
    *(uint8_t*)0x7fff001fec19 = t527;
    *(uint64_t*)0x7fff001fec18 = v8348;

    // 0x140f9240b: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = t528;
    *(uint8_t*)0x7fff001fec06 = t529;
    *(uint8_t*)0x7fff001fec05 = t530;
    *(uint8_t*)0x7fff001fec04 = t531;
    *(uint8_t*)0x7fff001fec03 = t532;
    *(uint8_t*)0x7fff001fec02 = t533;
    *(uint8_t*)0x7fff001fec01 = t534;
    *(uint64_t*)0x7fff001fec00 = v8361;

    // 0x140f9241a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t535;
    *(uint8_t*)0x7fff001feda6 = t536;
    *(uint8_t*)0x7fff001feda5 = t537;
    *(uint8_t*)0x7fff001feda4 = t538;
    *(uint8_t*)0x7fff001feda3 = t539;
    *(uint8_t*)0x7fff001feda2 = t540;
    *(uint8_t*)0x7fff001feda1 = t541;
    *(uint64_t*)0x7fff001feda0 = v8374;

    // 0x140f92429: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = t542;
    *(uint8_t*)0x7fff001febfe = t543;
    *(uint8_t*)0x7fff001febfd = t544;
    *(uint8_t*)0x7fff001febfc = t545;
    *(uint8_t*)0x7fff001febfb = t546;
    *(uint8_t*)0x7fff001febfa = t547;
    *(uint8_t*)0x7fff001febf9 = t548;
    *(uint64_t*)0x7fff001febf8 = v8387;

    // 0x140f92438: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = t549;
    *(uint8_t*)0x7fff001febf6 = t550;
    *(uint8_t*)0x7fff001febf5 = t551;
    *(uint8_t*)0x7fff001febf4 = t552;
    *(uint8_t*)0x7fff001febf3 = t553;
    *(uint8_t*)0x7fff001febf2 = t554;
    *(uint8_t*)0x7fff001febf1 = t555;
    *(uint64_t*)0x7fff001febf0 = v8400;

    // 0x140f92447: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = t556;
    *(uint8_t*)0x7fff001fec0e = t557;
    *(uint8_t*)0x7fff001fec0d = t558;
    *(uint8_t*)0x7fff001fec0c = t559;
    *(uint8_t*)0x7fff001fec0b = t560;
    *(uint8_t*)0x7fff001fec0a = t561;
    *(uint8_t*)0x7fff001fec09 = t562;
    *(uint64_t*)0x7fff001fec08 = v8413;

    // 0x140f92456: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = t563;
    *(uint8_t*)0x7fff001febee = t564;
    *(uint8_t*)0x7fff001febed = t565;
    *(uint8_t*)0x7fff001febec = t566;
    *(uint8_t*)0x7fff001febeb = t567;
    *(uint8_t*)0x7fff001febea = t568;
    *(uint8_t*)0x7fff001febe9 = t569;
    *(uint64_t*)0x7fff001febe8 = v8426;

    // 0x140f9246b: mov qword ptr [rcx + rdx], rax
    *(uint64_t*)0x7fff001ff138 = v8441;

    // 0x140f92479: mov qword ptr [rbp - 0x1e8], r13
    *(uint8_t*)0x7fff001fec4f = 0x31;
    *(uint8_t*)0x7fff001fec4e = 0x39;
    *(uint8_t*)0x7fff001fec4d = 0xfb;
    *(uint8_t*)0x7fff001fec4c = 0x6c;
    *(uint8_t*)0x7fff001fec4b = 0x77;
    *(uint8_t*)0x7fff001fec4a = 0xcf;
    *(uint8_t*)0x7fff001fec49 = 0xe;
    *(uint64_t*)0x7fff001fec48 = v8150;

    // 0x140f9248c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f92494: mov dword ptr [rbp - 0x148], edx
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x1;
    *(uint32_t*)0x7fff001fece8 = 0x1;

    // 0x140f924e6: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f924ef: mov dword ptr [rbp - 0x144], esi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint32_t*)0x7fff001fecec = 0x1;

    // 0x140f9250e: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v8630;

    // 0x140f9251d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8650;

    // 0x140f9253f: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v8706;

    // 0x140f92568: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v8721;

    // 0x140f92577: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x1f;

    // 0x140f9258e: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f925d9: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v8925;

    // 0x140f925e0: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f925e5: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v8921;

    // 0x140f925f4: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x140f925fe: mov dword ptr [rbp - 0xc8], eax
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x140f92614: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xe639dc4ff662b5df;

    // 0x140f9261a: mov dword ptr [rbp - 0x140], ecx
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x1;

    // 0x140f926a5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x11769e5c9cf32f6a;

    // 0x140f926de: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v9083;

    // 0x140f926f4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc6ae49295ea312e;

    // 0x140f926fa: mov dword ptr [rbp - 0xac], eax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x140f92741: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8c102fef9560c546;

    // 0x140f92758: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xee;
    *(uint64_t*)0x7fff001fecc8 = v7289;

    // 0x140f927bd: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa297b1e26328a922;

    // 0x140f927c4: mov dword ptr [rbp - 0x138], r11d
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x140f927d5: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v9034;

    // 0x140f92801: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v9486;

    // 0x140f92814: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x54a5bbbb0af8af0f;

    // 0x140f9281d: mov dword ptr [rbp - 0x13c], ebx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint32_t*)0x7fff001fecf4 = 0x0;

    // 0x140f92865: cmp r12, rbx
    *(bytes<0>*)<sym> = 0xad46da8fce0b439f;

    // 0x140f9286c: mov dword ptr [rbp - 0x134], r11d
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint32_t*)0x7fff001fecfc = 0x0;

    // 0x140f92897: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v9767;

    // 0x140f928ef: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v9832;

    // 0x140f928fc: cmp r9d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f9291a: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f9296f: mov dword ptr [rbp - 0x70], ebx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x140f92a07: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v10201;

    // 0x140f92a1b: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v10221;

    // 0x140f92a33: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9e439be98414bf5f;

    // 0x140f92a3a: mov dword ptr [rbp - 0xb0], edi
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x140f92a76: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v10241;

    // 0x140f92a8c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x23be1a263d9294eb;

    // 0x140f92a93: mov dword ptr [rbp - 0xe8], edi
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x140f92ad8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1141a94c02bf06eb;

    // 0x140f92ae9: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v10477;

    // 0x140f92af6: mov qword ptr [rbp - 0x1e0], r10
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v10492;

    // 0x140f92b3e: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v10587;

    // 0x140f92b5b: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v10617;

    // 0x140f92b6f: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v10640;

    // 0x140f92b9b: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x140f92bbc: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f92bc4: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f92be5: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f92d29: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v11226;

    // 0x140f92d56: mov dword ptr [rbp - 0x6c], edx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x140f92d5e: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v11293;

    // 0x140f92d7a: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v11241;

    // 0x140f92da4: cmp dword ptr [rbp - 0x88], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f92dc4: cmp dword ptr [rbp - 0x18], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f92dcd: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f92ded: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f92dfd: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f92fb4: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v12085;

    // 0x140f92fd9: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x23;
    *(uint8_t*)0x7fff001fed4e = 0xb9;
    *(uint8_t*)0x7fff001fed4d = 0x5d;
    *(uint8_t*)0x7fff001fed4c = 0x3c;
    *(uint8_t*)0x7fff001fed4b = 0xea;
    *(uint8_t*)0x7fff001fed4a = 0xee;
    *(uint8_t*)0x7fff001fed49 = 0x32;
    *(uint64_t*)0x7fff001fed48 = v12102;

    // 0x140f93018: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v12148;

    // 0x140f9303d: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v12247;

    // 0x140f93052: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t570;
    *(uint8_t*)0x7fff001fedae = t571;
    *(uint8_t*)0x7fff001fedad = t572;
    *(uint8_t*)0x7fff001fedac = t573;
    *(uint8_t*)0x7fff001fedab = t574;
    *(uint8_t*)0x7fff001fedaa = t575;
    *(uint8_t*)0x7fff001feda9 = t576;
    *(uint64_t*)0x7fff001feda8 = v12280;

    // 0x140f930bd: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v12414;

    // 0x140f930dc: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v11962;

    // 0x140f93129: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v12563;

    // 0x140f931a2: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x35;
    *(uint8_t*)0x7fff001fed5e = 0xb;
    *(uint8_t*)0x7fff001fed5d = 0x55;
    *(uint8_t*)0x7fff001fed5c = 0x26;
    *(uint64_t*)0x7fff001fed58 = v12722;

    // 0x140f9321f: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0xd4;
    *(uint8_t*)0x7fff001fec6e = 0xa2;
    *(uint8_t*)0x7fff001fec6d = 0xb9;
    *(uint8_t*)0x7fff001fec6c = 0xac;
    *(uint8_t*)0x7fff001fec6b = 0xe5;
    *(uint8_t*)0x7fff001fec6a = 0xc6;
    *(uint8_t*)0x7fff001fec69 = 0x18;
    *(uint64_t*)0x7fff001fec68 = v12881;

    // 0x140f932a0: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x6b;
    *(uint8_t*)0x7fff001fec76 = 0xae;
    *(uint8_t*)0x7fff001fec75 = 0x60;
    *(uint8_t*)0x7fff001fec74 = 0xf9;
    *(uint8_t*)0x7fff001fec73 = 0x6d;
    *(uint8_t*)0x7fff001fec72 = 0x68;
    *(uint8_t*)0x7fff001fec71 = 0xf8;
    *(uint64_t*)0x7fff001fec70 = v13034;

    // 0x140f93399: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v13312;

    // 0x140f933a5: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v13329;

    // 0x140f933ae: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v13344;

    // 0x140f933c3: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v13371;

    // 0x140f933ce: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v13390;

    // 0x140f9341a: cmp r10, rcx
    *(bytes<0>*)<sym> = t577;

    // 0x140f9344a: and r9d, edi
    *(bytes<0>*)<sym> = t578;

    // 0x140f9345f: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x2f;
    *(uint8_t*)0x7fff001fed3e = 0x9b;
    *(uint8_t*)0x7fff001fed3d = 0x2d;
    *(uint8_t*)0x7fff001fed3c = 0x97;
    *(uint8_t*)0x7fff001fed3b = 0x11;
    *(uint8_t*)0x7fff001fed3a = 0xcf;
    *(uint8_t*)0x7fff001fed39 = 0x4b;
    *(uint64_t*)0x7fff001fed38 = v13561;

    // 0x140f9346f: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v13581;

    // 0x140f9347c: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v13601;

    // 0x140f93483: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v13621;

    // 0x140f93491: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t579;
    *(uint8_t*)0x7fff001fedbe = t580;
    *(uint8_t*)0x7fff001fedbd = t581;
    *(uint8_t*)0x7fff001fedbc = t582;
    *(uint8_t*)0x7fff001fedbb = t583;
    *(uint8_t*)0x7fff001fedba = t584;
    *(uint8_t*)0x7fff001fedb9 = t585;
    *(uint64_t*)0x7fff001fedb8 = v13546;

    // 0x140f934a3: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v13668;

    // 0x140f934cb: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v13706;

    // 0x140f93537: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x31;
    *(uint8_t*)0x7fff001fed46 = 0xfe;
    *(uint8_t*)0x7fff001fed45 = 0x85;
    *(uint8_t*)0x7fff001fed44 = 0xf0;
    *(uint8_t*)0x7fff001fed43 = 0xe0;
    *(uint8_t*)0x7fff001fed42 = 0x29;
    *(uint8_t*)0x7fff001fed41 = 0x2f;
    *(uint64_t*)0x7fff001fed40 = v13826;

    // 0x140f93551: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v13844;

    // 0x140f93598: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0xb5;
    *(uint8_t*)0x7fff001fed36 = 0xe8;
    *(uint8_t*)0x7fff001fed35 = 0xf9;
    *(uint8_t*)0x7fff001fed34 = 0x19;
    *(uint8_t*)0x7fff001fed33 = 0x60;
    *(uint8_t*)0x7fff001fed32 = 0xba;
    *(uint8_t*)0x7fff001fed31 = 0xce;
    *(uint64_t*)0x7fff001fed30 = v13954;

    // 0x140f935a9: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v13974;

    // 0x140f93639: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xc6;

    // 0x140f93646: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v14169;

    // 0x140f93651: mov qword ptr [rbp - 0x198], rbx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v14187;

    // 0x140f93667: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x90bb68dac45d0048;

    // 0x140f93670: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v14226;

    // 0x140f936b1: mov qword ptr [r13 + rcx], r10
    *(uint8_t*)0x7fff001feca7 = t586;
    *(uint8_t*)0x7fff001feca6 = t587;
    *(uint8_t*)0x7fff001feca5 = t588;
    *(uint8_t*)0x7fff001feca4 = t589;
    *(uint8_t*)0x7fff001feca3 = t590;
    *(uint8_t*)0x7fff001feca2 = t591;
    *(uint8_t*)0x7fff001feca1 = t592;
    *(uint64_t*)0x7fff001feca0 = v14285;

    // 0x140f936c1: mov qword ptr [r10 + rcx], r13
    *(uint64_t*)0x7fff001feca0 = v14302;

    // 0x140f936e3: cmp r9, rax
    *(bytes<0>*)<sym> = 0x25e20bfd850e6c33;

    // 0x140f936f8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v14365;

    // 0x140f93711: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v14382;

    // 0x140f9371e: mov dword ptr [rbp - 0x88], edx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x140f9375e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v14450;

    // 0x140f93770: mov qword ptr [r10 + r13], rcx
    *(uint8_t*)0x7fff001feca7 = 0x6b;
    *(uint8_t*)0x7fff001feca6 = 0xae;
    *(uint8_t*)0x7fff001feca5 = 0x60;
    *(uint8_t*)0x7fff001feca4 = 0xf9;
    *(uint8_t*)0x7fff001feca3 = 0x6d;
    *(uint8_t*)0x7fff001feca2 = 0x68;
    *(uint8_t*)0x7fff001feca1 = 0xf8;
    *(uint64_t*)0x7fff001feca0 = v14463;

    // 0x140f93788: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe4514fbc4e96f096;

    // 0x140f93793: mov dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x140f937a3: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v14526;

    // 0x140f9383a: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x4a;
    *(uint8_t*)0x7fff001fed96 = 0xa;
    *(uint8_t*)0x7fff001fed95 = 0xb6;
    *(uint8_t*)0x7fff001fed94 = 0x9c;
    *(uint8_t*)0x7fff001fed93 = 0x6a;
    *(uint8_t*)0x7fff001fed92 = 0x16;
    *(uint8_t*)0x7fff001fed91 = 0xf3;
    *(uint64_t*)0x7fff001fed90 = v14717;

    // 0x140f938a1: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x2d;
    *(uint8_t*)0x7fff001fed1e = 0x55;
    *(uint8_t*)0x7fff001fed1d = 0xdc;
    *(uint8_t*)0x7fff001fed1c = 0x94;
    *(uint8_t*)0x7fff001fed1b = 0xc6;
    *(uint8_t*)0x7fff001fed1a = 0xeb;
    *(uint8_t*)0x7fff001fed19 = 0x44;
    *(uint64_t*)0x7fff001fed18 = v14858;

    // 0x140f938c0: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v14898;

    // 0x140f93919: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v15062;

    // 0x140f93924: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = t593;
    *(uint8_t*)0x7fff001fed26 = t594;
    *(uint8_t*)0x7fff001fed25 = t595;
    *(uint8_t*)0x7fff001fed24 = t596;
    *(uint8_t*)0x7fff001fed23 = t597;
    *(uint8_t*)0x7fff001fed22 = t598;
    *(uint8_t*)0x7fff001fed21 = t599;
    *(uint64_t*)0x7fff001fed20 = v15084;

    // 0x140f93a1f: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v15376;

    // 0x140f93a63: mov qword ptr [rax], rbx
    *(uint8_t*)0x7fff001fee47 = t593;
    *(uint8_t*)0x7fff001fee46 = t594;
    *(uint8_t*)0x7fff001fee45 = t595;
    *(uint8_t*)0x7fff001fee44 = t596;
    *(uint8_t*)0x7fff001fee43 = t597;
    *(uint8_t*)0x7fff001fee42 = t598;
    *(uint8_t*)0x7fff001fee41 = t599;
    *(uint64_t*)0x7fff001fee40 = v15084;

    // 0x140f93a66: mov qword ptr [rax + 8], r10
    *(uint8_t*)0x7fff001fee4f = t600;
    *(uint8_t*)0x7fff001fee4e = t601;
    *(uint8_t*)0x7fff001fee4d = t602;
    *(uint8_t*)0x7fff001fee4c = t603;
    *(uint8_t*)0x7fff001fee4b = t604;
    *(uint8_t*)0x7fff001fee4a = t605;
    *(uint8_t*)0x7fff001fee49 = t606;
    *(uint64_t*)0x7fff001fee48 = v15490;

    // 0x140f93aaf: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v15587;

    // 0x140f93ad9: mov qword ptr [rbx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t607;
    *(uint8_t*)0x7fff001fee76 = t608;
    *(uint8_t*)0x7fff001fee75 = t609;
    *(uint8_t*)0x7fff001fee74 = t610;
    *(uint8_t*)0x7fff001fee73 = t611;
    *(uint8_t*)0x7fff001fee72 = t612;
    *(uint8_t*)0x7fff001fee71 = t613;
    *(uint64_t*)0x7fff001fee70 = v15664;

    // 0x140f93afe: mov qword ptr [rbx + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v15720;

    // 0x140f93b1a: mov qword ptr [rbx + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v15755;

    // 0x140f93b40: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v15802;

    // 0x140f93b5d: mov qword ptr [rbx + 0x88], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v15798;

    // 0x140f93c0e: mov qword ptr [rbx + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v16046;

    // 0x140f93c15: mov qword ptr [rbx + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v16038;

    // 0x140f93ca0: mov qword ptr [rbx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t614;
    *(uint8_t*)0x7fff001fef2e = t615;
    *(uint8_t*)0x7fff001fef2d = t616;
    *(uint8_t*)0x7fff001fef2c = t617;
    *(uint8_t*)0x7fff001fef2b = t618;
    *(uint8_t*)0x7fff001fef2a = t619;
    *(uint8_t*)0x7fff001fef29 = t620;
    *(uint64_t*)0x7fff001fef28 = v16219;

    // 0x140f93cc0: imul edx, r9d, 0xcb60bea9
    *(bytes<0>*)<sym> = t621;

    // 0x140f93d4b: mov qword ptr [rbx + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t622;
    *(uint8_t*)0x7fff001fef36 = t623;
    *(uint8_t*)0x7fff001fef35 = t624;
    *(uint8_t*)0x7fff001fef34 = t625;
    *(uint8_t*)0x7fff001fef33 = t626;
    *(uint8_t*)0x7fff001fef32 = t627;
    *(uint8_t*)0x7fff001fef31 = t628;
    *(uint64_t*)0x7fff001fef30 = v16455;

    // 0x140f93d67: mov qword ptr [rbx + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v16490;

    // 0x140f93d86: mov qword ptr [rbx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v16525;

    // 0x140f93da5: mov qword ptr [rbx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v16560;

    // 0x140f93e2b: mov qword ptr [rbx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v16779;

    // 0x140f93e66: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v16836;

    // 0x140f93e78: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v16853;

    // 0x140f93e90: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v16880;

    // 0x140f9401b: mov qword ptr [rbx + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t629;
    *(uint8_t*)0x7fff001fefb6 = t630;
    *(uint8_t*)0x7fff001fefb5 = t631;
    *(uint8_t*)0x7fff001fefb4 = t632;
    *(uint8_t*)0x7fff001fefb3 = t633;
    *(uint8_t*)0x7fff001fefb2 = t634;
    *(uint8_t*)0x7fff001fefb1 = t635;
    *(uint64_t*)0x7fff001fefb0 = v17407;

    // 0x140f940ea: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v17684;

    // 0x140f9410c: mov qword ptr [rbx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x3;
    *(uint64_t*)0x7fff001fefe0 = v17714;

    // 0x140f94135: mov qword ptr [rbx + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t636;
    *(uint8_t*)0x7fff001fefee = t637;
    *(uint8_t*)0x7fff001fefed = t638;
    *(uint8_t*)0x7fff001fefec = t639;
    *(uint8_t*)0x7fff001fefeb = t640;
    *(uint8_t*)0x7fff001fefea = t641;
    *(uint8_t*)0x7fff001fefe9 = t642;
    *(uint64_t*)0x7fff001fefe8 = v17755;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v18008;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff36f = 0x0;
    *(uint8_t*)0x7fff001ff36e = 0x0;
    *(uint8_t*)0x7fff001ff36d = 0x0;
    *(uint8_t*)0x7fff001ff36c = 0x0;
    *(uint8_t*)0x7fff001ff36b = 0x0;
    *(uint8_t*)0x7fff001ff36a = 0x0;
    *(uint8_t*)0x7fff001ff369 = 0x0;
    *(uint128_t*)0x7fff001ff368 = 0x0;
    *(uint8_t*)0x7fff001ff367 = 0x0;
    *(uint8_t*)0x7fff001ff366 = 0x0;
    *(uint8_t*)0x7fff001ff365 = 0x0;
    *(uint8_t*)0x7fff001ff364 = 0x0;
    *(uint8_t*)0x7fff001ff363 = 0x0;
    *(uint8_t*)0x7fff001ff362 = 0x0;
    *(uint8_t*)0x7fff001ff361 = 0x0;
    *(uint8_t*)0x7fff001ff360 = 0x0;
    *(uint8_t*)0x7fff001ff35f = 0x0;
    *(uint8_t*)0x7fff001ff35e = 0x0;
    *(uint8_t*)0x7fff001ff35d = 0x0;
    *(uint8_t*)0x7fff001ff35c = 0x0;
    *(uint8_t*)0x7fff001ff35b = 0x0;
    *(uint8_t*)0x7fff001ff35a = 0x0;
    *(uint8_t*)0x7fff001ff359 = 0x0;
    *(uint128_t*)0x7fff001ff358 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t643;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff357 = v2644;
    *(uint8_t*)0x7fff001ff356 = v2645;
    *(uint8_t*)0x7fff001ff355 = v2646;
    *(uint8_t*)0x7fff001ff354 = v2647;
    *(uint8_t*)0x7fff001ff353 = v2648;
    *(uint8_t*)0x7fff001ff352 = v2649;
    *(uint8_t*)0x7fff001ff351 = v2650;
    *(uint8_t*)0x7fff001ff350 = v2651;
    *(uint8_t*)0x7fff001ff34f = v17418;
    *(uint8_t*)0x7fff001ff34e = v17419;
    *(uint8_t*)0x7fff001ff34d = v17420;
    *(uint8_t*)0x7fff001ff34c = v17421;
    *(uint8_t*)0x7fff001ff34b = v17422;
    *(uint8_t*)0x7fff001ff34a = v17423;
    *(uint8_t*)0x7fff001ff349 = v17424;
    *(uint128_t*)0x7fff001ff348 = v18094;
    *(uint8_t*)0x7fff001ff347 = 0x0;
    *(uint8_t*)0x7fff001ff346 = 0x0;
    *(uint8_t*)0x7fff001ff345 = 0x0;
    *(uint8_t*)0x7fff001ff344 = 0x0;
    *(uint8_t*)0x7fff001ff343 = 0x0;
    *(uint8_t*)0x7fff001ff342 = 0x0;
    *(uint8_t*)0x7fff001ff341 = 0x0;
    *(uint8_t*)0x7fff001ff340 = 0x0;
    *(uint8_t*)0x7fff001ff33f = 0x0;
    *(uint8_t*)0x7fff001ff33e = 0x0;
    *(uint8_t*)0x7fff001ff33d = 0x0;
    *(uint8_t*)0x7fff001ff33c = 0x0;
    *(uint8_t*)0x7fff001ff33b = 0x0;
    *(uint8_t*)0x7fff001ff33a = 0x0;
    *(uint8_t*)0x7fff001ff339 = 0x0;
    *(uint128_t*)0x7fff001ff338 = 0x0;
    *(uint8_t*)0x7fff001ff32f = 0x0;
    *(uint8_t*)0x7fff001ff32e = 0x0;
    *(uint8_t*)0x7fff001ff32d = 0x0;
    *(uint8_t*)0x7fff001ff32c = 0x0;
    *(uint8_t*)0x7fff001ff32b = 0x0;
    *(uint8_t*)0x7fff001ff32a = 0x0;
    *(uint8_t*)0x7fff001ff329 = 0x0;
    *(uint128_t*)0x7fff001ff328 = 0x0;
    *(uint8_t*)0x7fff001ff327 = 0x0;
    *(uint8_t*)0x7fff001ff326 = 0x0;
    *(uint8_t*)0x7fff001ff325 = 0x0;
    *(uint8_t*)0x7fff001ff324 = 0x0;
    *(uint8_t*)0x7fff001ff323 = 0x0;
    *(uint8_t*)0x7fff001ff322 = 0x0;
    *(uint8_t*)0x7fff001ff321 = 0x0;
    *(uint8_t*)0x7fff001ff320 = 0x0;
    *(uint8_t*)0x7fff001ff31f = 0x0;
    *(uint8_t*)0x7fff001ff31e = 0x0;
    *(uint8_t*)0x7fff001ff31d = 0x0;
    *(uint8_t*)0x7fff001ff31c = 0x0;
    *(uint8_t*)0x7fff001ff31b = 0x0;
    *(uint8_t*)0x7fff001ff31a = 0x0;
    *(uint8_t*)0x7fff001ff319 = 0x0;
    *(uint128_t*)0x7fff001ff318 = 0x0;
    *(uint8_t*)0x7fff001ff317 = 0x0;
    *(uint8_t*)0x7fff001ff316 = 0x0;
    *(uint8_t*)0x7fff001ff315 = 0x0;
    *(uint8_t*)0x7fff001ff314 = 0x0;
    *(uint8_t*)0x7fff001ff313 = 0x0;
    *(uint8_t*)0x7fff001ff312 = 0x0;
    *(uint8_t*)0x7fff001ff311 = 0x0;
    *(uint8_t*)0x7fff001ff310 = 0x0;
    *(uint8_t*)0x7fff001ff30f = 0x0;
    *(uint8_t*)0x7fff001ff30e = 0x0;
    *(uint8_t*)0x7fff001ff30d = 0x0;
    *(uint8_t*)0x7fff001ff30c = 0x0;
    *(uint8_t*)0x7fff001ff30b = 0x0;
    *(uint8_t*)0x7fff001ff30a = 0x0;
    *(uint8_t*)0x7fff001ff309 = 0x0;
    *(uint128_t*)0x7fff001ff308 = 0x0;
    *(uint8_t*)0x7fff001ff307 = 0x0;
    *(uint8_t*)0x7fff001ff306 = 0x0;
    *(uint8_t*)0x7fff001ff305 = 0x0;
    *(uint8_t*)0x7fff001ff304 = 0x0;
    *(uint8_t*)0x7fff001ff303 = 0x0;
    *(uint8_t*)0x7fff001ff302 = 0x0;
    *(uint8_t*)0x7fff001ff301 = 0x0;
    *(uint8_t*)0x7fff001ff300 = 0x0;
    *(uint8_t*)0x7fff001ff2ff = 0x0;
    *(uint8_t*)0x7fff001ff2fe = 0x0;
    *(uint8_t*)0x7fff001ff2fd = 0x0;
    *(uint8_t*)0x7fff001ff2fc = 0x0;
    *(uint8_t*)0x7fff001ff2fb = 0x0;
    *(uint8_t*)0x7fff001ff2fa = 0x0;
    *(uint8_t*)0x7fff001ff2f9 = 0x0;
    *(uint128_t*)0x7fff001ff2f8 = 0x0;
    *(uint8_t*)0x7fff001ff2f7 = 0x0;
    *(uint8_t*)0x7fff001ff2f6 = 0x0;
    *(uint8_t*)0x7fff001ff2f5 = 0x0;
    *(uint8_t*)0x7fff001ff2f4 = 0x0;
    *(uint8_t*)0x7fff001ff2f3 = 0x0;
    *(uint8_t*)0x7fff001ff2f2 = 0x0;
    *(uint8_t*)0x7fff001ff2f1 = 0x0;
    *(uint8_t*)0x7fff001ff2f0 = 0x0;
    *(uint8_t*)0x7fff001ff2ef = 0x0;
    *(uint8_t*)0x7fff001ff2ee = 0x0;
    *(uint8_t*)0x7fff001ff2ed = 0x0;
    *(uint8_t*)0x7fff001ff2ec = 0x0;
    *(uint8_t*)0x7fff001ff2eb = 0x0;
    *(uint8_t*)0x7fff001ff2ea = 0x0;
    *(uint8_t*)0x7fff001ff2e9 = 0x0;
    *(uint128_t*)0x7fff001ff2e8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t644;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff2e7 = v2494;
    *(uint8_t*)0x7fff001ff2e6 = v2495;
    *(uint8_t*)0x7fff001ff2e5 = v2496;
    *(uint8_t*)0x7fff001ff2e4 = v2497;
    *(uint8_t*)0x7fff001ff2e3 = v2498;
    *(uint8_t*)0x7fff001ff2e2 = v2499;
    *(uint8_t*)0x7fff001ff2e1 = v2500;
    *(uint8_t*)0x7fff001ff2e0 = v2501;
    *(uint8_t*)0x7fff001ff2df = v2483;
    *(uint8_t*)0x7fff001ff2de = v2484;
    *(uint8_t*)0x7fff001ff2dd = v2485;
    *(uint8_t*)0x7fff001ff2dc = v2486;
    *(uint8_t*)0x7fff001ff2db = v2487;
    *(uint8_t*)0x7fff001ff2da = v2488;
    *(uint8_t*)0x7fff001ff2d9 = v2489;
    *(uint128_t*)0x7fff001ff2d8 = v18305;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t645;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff2d7 = v16499;
    *(uint8_t*)0x7fff001ff2d6 = v16500;
    *(uint8_t*)0x7fff001ff2d5 = v16501;
    *(uint8_t*)0x7fff001ff2d4 = v16502;
    *(uint8_t*)0x7fff001ff2d3 = v16503;
    *(uint8_t*)0x7fff001ff2d2 = v16504;
    *(uint8_t*)0x7fff001ff2d1 = v16505;
    *(uint8_t*)0x7fff001ff2d0 = v16506;
    *(uint8_t*)0x7fff001ff2cf = v16464;
    *(uint8_t*)0x7fff001ff2ce = v16465;
    *(uint8_t*)0x7fff001ff2cd = v16466;
    *(uint8_t*)0x7fff001ff2cc = v16467;
    *(uint8_t*)0x7fff001ff2cb = v16468;
    *(uint8_t*)0x7fff001ff2ca = v16469;
    *(uint8_t*)0x7fff001ff2c9 = v16470;
    *(uint128_t*)0x7fff001ff2c8 = v18336;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t646;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff2c7 = v16228;
    *(uint8_t*)0x7fff001ff2c6 = v16229;
    *(uint8_t*)0x7fff001ff2c5 = v16230;
    *(uint8_t*)0x7fff001ff2c4 = v16231;
    *(uint8_t*)0x7fff001ff2c3 = v16232;
    *(uint8_t*)0x7fff001ff2c2 = v16233;
    *(uint8_t*)0x7fff001ff2c1 = v16234;
    *(uint8_t*)0x7fff001ff2bf = v16055;
    *(uint8_t*)0x7fff001ff2be = v16056;
    *(uint8_t*)0x7fff001ff2bd = v16057;
    *(uint8_t*)0x7fff001ff2bc = v16058;
    *(uint8_t*)0x7fff001ff2bb = v16059;
    *(uint8_t*)0x7fff001ff2ba = v16060;
    *(uint8_t*)0x7fff001ff2b9 = v16061;
    *(uint128_t*)0x7fff001ff2b8 = v18367;
    *(uint8_t*)0x7fff001ff2b7 = 0x0;
    *(uint8_t*)0x7fff001ff2b6 = 0x0;
    *(uint8_t*)0x7fff001ff2b5 = 0x0;
    *(uint8_t*)0x7fff001ff2b4 = 0x0;
    *(uint8_t*)0x7fff001ff2b3 = 0x0;
    *(uint8_t*)0x7fff001ff2b2 = 0x0;
    *(uint8_t*)0x7fff001ff2b1 = 0x0;
    *(uint8_t*)0x7fff001ff2b0 = 0x0;
    *(uint8_t*)0x7fff001ff2af = 0x0;
    *(uint8_t*)0x7fff001ff2ae = 0x0;
    *(uint8_t*)0x7fff001ff2ad = 0x0;
    *(uint8_t*)0x7fff001ff2ac = 0x0;
    *(uint8_t*)0x7fff001ff2ab = 0x0;
    *(uint8_t*)0x7fff001ff2aa = 0x0;
    *(uint8_t*)0x7fff001ff2a9 = 0x0;
    *(uint128_t*)0x7fff001ff2a8 = 0x0;
    *(uint8_t*)0x7fff001ff2a7 = 0x0;
    *(uint8_t*)0x7fff001ff2a6 = 0x0;
    *(uint8_t*)0x7fff001ff2a5 = 0x0;
    *(uint8_t*)0x7fff001ff2a4 = 0x0;
    *(uint8_t*)0x7fff001ff2a3 = 0x0;
    *(uint8_t*)0x7fff001ff2a2 = 0x0;
    *(uint8_t*)0x7fff001ff2a1 = 0x0;
    *(uint8_t*)0x7fff001ff2a0 = 0x0;
    *(uint8_t*)0x7fff001ff29f = 0x0;
    *(uint8_t*)0x7fff001ff29e = 0x0;
    *(uint8_t*)0x7fff001ff29d = 0x0;
    *(uint8_t*)0x7fff001ff29c = 0x1;
    *(uint8_t*)0x7fff001ff29b = 0x40;
    *(uint8_t*)0x7fff001ff29a = 0x0;
    *(uint8_t*)0x7fff001ff299 = 0x3d;
    *(uint128_t*)0x7fff001ff298 = 0x140003dc3;
    *(uint8_t*)0x7fff001ff297 = 0x0;
    *(uint8_t*)0x7fff001ff296 = 0x0;
    *(uint8_t*)0x7fff001ff295 = 0x0;
    *(uint8_t*)0x7fff001ff294 = 0x0;
    *(uint8_t*)0x7fff001ff293 = 0x0;
    *(uint8_t*)0x7fff001ff292 = 0x0;
    *(uint8_t*)0x7fff001ff291 = 0x0;
    *(uint8_t*)0x7fff001ff290 = 0x0;
    *(uint8_t*)0x7fff001ff28f = 0x0;
    *(uint8_t*)0x7fff001ff28e = 0x0;
    *(uint8_t*)0x7fff001ff28d = 0x0;
    *(uint8_t*)0x7fff001ff28c = 0x0;
    *(uint8_t*)0x7fff001ff28b = 0x0;
    *(uint8_t*)0x7fff001ff28a = 0x0;
    *(uint8_t*)0x7fff001ff289 = 0x0;
    *(uint128_t*)0x7fff001ff288 = 0x0;
    *(uint8_t*)0x7fff001ff287 = 0x0;
    *(uint8_t*)0x7fff001ff286 = 0x0;
    *(uint8_t*)0x7fff001ff285 = 0x7f;
    *(uint8_t*)0x7fff001ff284 = 0xff;
    *(uint8_t*)0x7fff001ff283 = 0x0;
    *(uint8_t*)0x7fff001ff282 = 0x1f;
    *(uint8_t*)0x7fff001ff281 = 0xf0;
    *(uint8_t*)0x7fff001ff280 = 0x0;
    *(uint8_t*)0x7fff001ff27f = 0x0;
    *(uint8_t*)0x7fff001ff27e = 0x0;
    *(uint8_t*)0x7fff001ff27d = 0x0;
    *(uint8_t*)0x7fff001ff27c = 0x0;
    *(uint8_t*)0x7fff001ff27b = 0x0;
    *(uint8_t*)0x7fff001ff27a = 0x0;
    *(uint8_t*)0x7fff001ff279 = 0x0;
    *(uint128_t*)0x7fff001ff278 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001ff277 = 0x0;
    *(uint8_t*)0x7fff001ff276 = 0x0;
    *(uint8_t*)0x7fff001ff275 = 0x0;
    *(uint8_t*)0x7fff001ff274 = 0x0;
    *(uint8_t*)0x7fff001ff273 = 0x0;
    *(uint8_t*)0x7fff001ff272 = 0x0;
    *(uint8_t*)0x7fff001ff271 = 0x0;
    *(uint8_t*)0x7fff001ff270 = 0x0;
    *(uint8_t*)0x7fff001ff26f = 0x0;
    *(uint8_t*)0x7fff001ff26e = 0x0;
    *(uint8_t*)0x7fff001ff26d = 0x0;
    *(uint8_t*)0x7fff001ff26c = 0x0;
    *(uint8_t*)0x7fff001ff26b = 0x0;
    *(uint8_t*)0x7fff001ff26a = 0x0;
    *(uint8_t*)0x7fff001ff269 = 0x0;
    *(uint128_t*)0x7fff001ff268 = 0x2;
    *(uint8_t*)0x7fff001ff267 = 0x0;
    *(uint8_t*)0x7fff001ff266 = 0x0;
    *(uint8_t*)0x7fff001ff265 = 0x0;
    *(uint8_t*)0x7fff001ff264 = 0x0;
    *(uint8_t*)0x7fff001ff263 = 0x0;
    *(uint8_t*)0x7fff001ff262 = 0x0;
    *(uint8_t*)0x7fff001ff261 = 0x0;
    *(uint8_t*)0x7fff001ff260 = 0x0;
    *(uint8_t*)0x7fff001ff25f = 0x0;
    *(uint8_t*)0x7fff001ff25e = 0x0;
    *(uint8_t*)0x7fff001ff25d = 0x0;
    *(uint8_t*)0x7fff001ff25c = 0x0;
    *(uint8_t*)0x7fff001ff25b = 0x0;
    *(uint8_t*)0x7fff001ff25a = 0x0;
    *(uint8_t*)0x7fff001ff259 = 0x0;
    *(uint128_t*)0x7fff001ff258 = 0x0;
    *(uint8_t*)0x7fff001ff257 = 0x0;
    *(uint8_t*)0x7fff001ff256 = 0x0;
    *(uint8_t*)0x7fff001ff255 = 0x0;
    *(uint8_t*)0x7fff001ff254 = 0x0;
    *(uint8_t*)0x7fff001ff253 = 0x0;
    *(uint8_t*)0x7fff001ff252 = 0x0;
    *(uint8_t*)0x7fff001ff251 = 0x0;
    *(uint8_t*)0x7fff001ff250 = 0x0;
    *(uint8_t*)0x7fff001ff24f = 0x0;
    *(uint8_t*)0x7fff001ff24e = 0x0;
    *(uint8_t*)0x7fff001ff24d = 0x0;
    *(uint8_t*)0x7fff001ff24c = 0x0;
    *(uint8_t*)0x7fff001ff24b = 0x0;
    *(uint8_t*)0x7fff001ff24a = 0x0;
    *(uint8_t*)0x7fff001ff249 = 0x0;
    *(uint128_t*)0x7fff001ff248 = 0x0;
    *(uint8_t*)0x7fff001ff247 = 0x0;
    *(uint8_t*)0x7fff001ff246 = 0x0;
    *(uint8_t*)0x7fff001ff245 = 0x0;
    *(uint8_t*)0x7fff001ff244 = 0x0;
    *(uint8_t*)0x7fff001ff243 = 0x0;
    *(uint8_t*)0x7fff001ff242 = 0x0;
    *(uint8_t*)0x7fff001ff241 = 0x0;
    *(uint8_t*)0x7fff001ff240 = 0x0;
    *(uint8_t*)0x7fff001ff23f = 0x0;
    *(uint8_t*)0x7fff001ff23e = 0x0;
    *(uint8_t*)0x7fff001ff23d = 0x0;
    *(uint8_t*)0x7fff001ff23c = 0x0;
    *(uint8_t*)0x7fff001ff23b = 0x0;
    *(uint8_t*)0x7fff001ff23a = 0x0;
    *(uint8_t*)0x7fff001ff239 = 0x0;
    *(uint128_t*)0x7fff001ff238 = 0x0;
    *(uint8_t*)0x7fff001ff237 = 0x0;
    *(uint8_t*)0x7fff001ff236 = 0x0;
    *(uint8_t*)0x7fff001ff235 = 0x0;
    *(uint8_t*)0x7fff001ff234 = 0x0;
    *(uint8_t*)0x7fff001ff233 = 0x0;
    *(uint8_t*)0x7fff001ff232 = 0x0;
    *(uint8_t*)0x7fff001ff231 = 0x0;
    *(uint8_t*)0x7fff001ff230 = 0x0;
    *(uint128_t*)0x7fff001ff228 = 0x0;
    *(uint8_t*)0x7fff001ff227 = 0x0;
    *(uint8_t*)0x7fff001ff226 = 0x0;
    *(uint8_t*)0x7fff001ff225 = 0x0;
    *(uint8_t*)0x7fff001ff224 = 0x0;
    *(uint8_t*)0x7fff001ff223 = 0x0;
    *(uint8_t*)0x7fff001ff222 = 0x0;
    *(uint8_t*)0x7fff001ff221 = 0x0;
    *(uint8_t*)0x7fff001ff220 = 0x0;
    *(uint8_t*)0x7fff001ff21f = 0x0;
    *(uint8_t*)0x7fff001ff21e = 0x0;
    *(uint8_t*)0x7fff001ff21d = 0x0;
    *(uint8_t*)0x7fff001ff21c = 0x0;
    *(uint8_t*)0x7fff001ff21b = 0x0;
    *(uint8_t*)0x7fff001ff21a = 0x0;
    *(uint8_t*)0x7fff001ff219 = 0x0;
    *(uint128_t*)0x7fff001ff218 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t647;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff217 = v2143;
    *(uint8_t*)0x7fff001ff216 = v2144;
    *(uint8_t*)0x7fff001ff215 = v2145;
    *(uint8_t*)0x7fff001ff214 = v2146;
    *(uint8_t*)0x7fff001ff213 = v2147;
    *(uint8_t*)0x7fff001ff212 = v2148;
    *(uint8_t*)0x7fff001ff211 = v2149;
    *(uint8_t*)0x7fff001ff210 = v2150;
    *(uint8_t*)0x7fff001ff20f = v15673;
    *(uint8_t*)0x7fff001ff20e = v15674;
    *(uint8_t*)0x7fff001ff20d = v15675;
    *(uint8_t*)0x7fff001ff20c = v15676;
    *(uint8_t*)0x7fff001ff20b = v15677;
    *(uint8_t*)0x7fff001ff20a = v15678;
    *(uint8_t*)0x7fff001ff209 = v15679;
    *(uint128_t*)0x7fff001ff208 = v18698;
    *(uint8_t*)0x7fff001ff207 = 0x0;
    *(uint8_t*)0x7fff001ff206 = 0x0;
    *(uint8_t*)0x7fff001ff205 = 0x0;
    *(uint8_t*)0x7fff001ff204 = 0x0;
    *(uint8_t*)0x7fff001ff203 = 0x0;
    *(uint8_t*)0x7fff001ff202 = 0x0;
    *(uint8_t*)0x7fff001ff201 = 0x0;
    *(uint8_t*)0x7fff001ff200 = 0x0;
    *(uint8_t*)0x7fff001ff1ff = 0x0;
    *(uint8_t*)0x7fff001ff1fe = 0x0;
    *(uint8_t*)0x7fff001ff1fd = 0x0;
    *(uint8_t*)0x7fff001ff1fc = 0x0;
    *(uint8_t*)0x7fff001ff1fb = 0x0;
    *(uint8_t*)0x7fff001ff1fa = 0x0;
    *(uint8_t*)0x7fff001ff1f9 = 0x0;
    *(uint128_t*)0x7fff001ff1f8 = 0x0;
    *(uint8_t*)0x7fff001ff1f7 = 0x0;
    *(uint8_t*)0x7fff001ff1f6 = 0x0;
    *(uint8_t*)0x7fff001ff1f5 = 0x0;
    *(uint8_t*)0x7fff001ff1f4 = 0x0;
    *(uint8_t*)0x7fff001ff1f3 = 0x0;
    *(uint8_t*)0x7fff001ff1f2 = 0x0;
    *(uint8_t*)0x7fff001ff1f1 = 0x0;
    *(uint8_t*)0x7fff001ff1f0 = 0x0;
    *(uint8_t*)0x7fff001ff1ef = 0x0;
    *(uint8_t*)0x7fff001ff1ee = 0x0;
    *(uint8_t*)0x7fff001ff1ed = 0x0;
    *(uint8_t*)0x7fff001ff1ec = 0x0;
    *(uint8_t*)0x7fff001ff1eb = 0x0;
    *(uint8_t*)0x7fff001ff1ea = 0x0;
    *(uint8_t*)0x7fff001ff1e9 = 0x0;
    *(uint128_t*)0x7fff001ff1e8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t648;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1e7 = v15512;
    *(uint8_t*)0x7fff001ff1e6 = v15513;
    *(uint8_t*)0x7fff001ff1e5 = v15514;
    *(uint8_t*)0x7fff001ff1e4 = v15515;
    *(uint8_t*)0x7fff001ff1e3 = v15516;
    *(uint8_t*)0x7fff001ff1e2 = v15517;
    *(uint8_t*)0x7fff001ff1e1 = v15518;
    *(uint8_t*)0x7fff001ff1df = v15501;
    *(uint8_t*)0x7fff001ff1de = v15502;
    *(uint8_t*)0x7fff001ff1dd = v15503;
    *(uint8_t*)0x7fff001ff1dc = v15504;
    *(uint8_t*)0x7fff001ff1db = v15505;
    *(uint8_t*)0x7fff001ff1da = v15506;
    *(uint8_t*)0x7fff001ff1d9 = v15507;
    *(uint128_t*)0x7fff001ff1d8 = v18789;

    // 0x1418bf1e7: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001ff1df = t649;
    *(uint8_t*)0x7fff001ff1de = t650;
    *(uint8_t*)0x7fff001ff1dd = t651;
    *(uint8_t*)0x7fff001ff1dc = t652;
    *(uint8_t*)0x7fff001ff1db = t653;
    *(uint8_t*)0x7fff001ff1da = t654;
    *(uint8_t*)0x7fff001ff1d9 = t655;
    *(uint64_t*)0x7fff001ff1d8 = v18844;

    // 0x1418bf1f8: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff37f = t656;
    *(uint8_t*)0x7fff001ff37e = t657;
    *(uint8_t*)0x7fff001ff37d = t658;
    *(uint8_t*)0x7fff001ff37c = t659;
    *(uint8_t*)0x7fff001ff37b = t660;
    *(uint8_t*)0x7fff001ff37a = t661;
    *(uint8_t*)0x7fff001ff379 = t662;
    *(uint64_t*)0x7fff001ff378 = v18865;

    // 0x1413be726: push rbp
    *(uint8_t*)0x7fff001ff1c7 = t663;
    *(uint8_t*)0x7fff001ff1c6 = t664;
    *(uint8_t*)0x7fff001ff1c5 = t665;
    *(uint8_t*)0x7fff001ff1c4 = t666;
    *(uint8_t*)0x7fff001ff1c3 = t667;
    *(uint8_t*)0x7fff001ff1c2 = t668;
    *(uint8_t*)0x7fff001ff1c1 = t669;
    *(uint64_t*)0x7fff001ff1c0 = v18004;

    // 0x1413be74d: cmp rbx, rcx
    *(bytes<0>*)<sym> = t670;

    // 0x1413be754: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint64_t*)0x7fff001ff0d8 = v18947;

    // 0x1413be767: cmp rbx, rcx
    *(bytes<0>*)<sym> = t671;

    // 0x1413be788: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001ff188 = v18990;

    // 0x1413be79d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001ff19f = t672;
    *(uint8_t*)0x7fff001ff19e = t673;
    *(uint8_t*)0x7fff001ff19d = t674;
    *(uint8_t*)0x7fff001ff19c = t675;
    *(uint8_t*)0x7fff001ff19b = t676;
    *(uint8_t*)0x7fff001ff19a = t677;
    *(uint8_t*)0x7fff001ff199 = t678;
    *(uint64_t*)0x7fff001ff198 = v19027;

    // 0x1413be7ad: cmp rbx, rcx
    *(bytes<0>*)<sym> = t679;

    // 0x1413be7b3: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001ff1a8 = v19059;

    // 0x1413be7e3: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001ff197 = t680;
    *(uint8_t*)0x7fff001ff196 = t681;
    *(uint8_t*)0x7fff001ff195 = t682;
    *(uint8_t*)0x7fff001ff194 = t683;
    *(uint8_t*)0x7fff001ff193 = t684;
    *(uint8_t*)0x7fff001ff192 = t685;
    *(uint8_t*)0x7fff001ff191 = t686;
    *(uint64_t*)0x7fff001ff190 = v19109;

    // 0x1413be7f1: cmp rbx, rcx
    *(bytes<0>*)<sym> = t687;

    // 0x1413be804: cmp rbx, rcx
    *(bytes<0>*)<sym> = t688;

    // 0x1413be80a: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001ff1a0 = t689;

    // 0x1413be868: mov ecx, ebx
    *(bytes<0>*)<sym> = t690;

    // 0x1413be86a: and ecx, eax
    *(bytes<0>*)<sym> = t691;

    // 0x1413be86c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001ff17f = t692;
    *(uint8_t*)0x7fff001ff17e = t693;
    *(uint8_t*)0x7fff001ff17d = t694;
    *(uint8_t*)0x7fff001ff17c = t695;
    *(uint8_t*)0x7fff001ff17b = t696;
    *(uint8_t*)0x7fff001ff17a = t697;
    *(uint8_t*)0x7fff001ff179 = t698;
    *(uint64_t*)0x7fff001ff178 = v19272;

    // 0x1413be882: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001ff11f = 0x3d;
    *(uint8_t*)0x7fff001ff11e = 0xbf;
    *(uint8_t*)0x7fff001ff11d = 0xe5;
    *(uint8_t*)0x7fff001ff11c = 0xa4;
    *(uint8_t*)0x7fff001ff11b = 0x28;
    *(uint8_t*)0x7fff001ff11a = 0x7b;
    *(uint8_t*)0x7fff001ff119 = 0x8a;
    *(uint64_t*)0x7fff001ff118 = v19306;

    // 0x1413be88f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint64_t*)0x7fff001ff110 = v19324;

    // 0x1413be8a0: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001ff180 = v19219;

    // 0x1413be8cc: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001ff0e7 = 0xbf;
    *(uint8_t*)0x7fff001ff0e6 = 0x90;
    *(uint8_t*)0x7fff001ff0e5 = 0xfe;
    *(uint8_t*)0x7fff001ff0e4 = 0xad;
    *(uint8_t*)0x7fff001ff0e3 = 0xc7;
    *(uint8_t*)0x7fff001ff0e2 = 0x29;
    *(uint8_t*)0x7fff001ff0e1 = 0x9e;
    *(uint64_t*)0x7fff001ff0e0 = v19264;

    // 0x1413be8e2: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001ff12f = 0x46;
    *(uint8_t*)0x7fff001ff12e = 0xf6;
    *(uint8_t*)0x7fff001ff12d = 0x47;
    *(uint8_t*)0x7fff001ff12c = 0x96;
    *(uint8_t*)0x7fff001ff12b = 0x38;
    *(uint8_t*)0x7fff001ff12a = 0x3;
    *(uint8_t*)0x7fff001ff129 = 0x71;
    *(uint64_t*)0x7fff001ff128 = v19430;

    // 0x1413be92b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa600fb22793121ca;

    // 0x1413be931: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001ff170 = v19532;

    // 0x1413be939: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint64_t*)0x7fff001ff158 = v19545;

    // 0x1413be9dc: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001ff0ef = t699;
    *(uint8_t*)0x7fff001ff0ee = t700;
    *(uint8_t*)0x7fff001ff0ed = t701;
    *(uint8_t*)0x7fff001ff0ec = t702;
    *(uint8_t*)0x7fff001ff0eb = t703;
    *(uint8_t*)0x7fff001ff0ea = t704;
    *(uint8_t*)0x7fff001ff0e9 = t705;
    *(uint64_t*)0x7fff001ff0e8 = v19658;

    // 0x1413be9f0: mov edx, ebx
    *(bytes<0>*)<sym> = t690;

    // 0x1413be9f5: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001ff1bf = t706;
    *(uint8_t*)0x7fff001ff1bf = t706;

    // 0x1413bea3b: cmp r14, rcx
    *(bytes<0>*)<sym> = t707;

    // 0x1413bea47: movzx ecx, r8b
    *(bytes<0>*)<sym> = t708;
    *(bytes<0>*)<sym> = t709;

    // 0x1413bea4b: and edi, ecx
    *(bytes<0>*)<sym> = t710;

    // 0x1413bea50: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001ff127 = t711;
    *(uint8_t*)0x7fff001ff126 = t712;
    *(uint8_t*)0x7fff001ff125 = t713;
    *(uint8_t*)0x7fff001ff124 = t714;
    *(uint8_t*)0x7fff001ff123 = t715;
    *(uint8_t*)0x7fff001ff122 = t716;
    *(uint8_t*)0x7fff001ff121 = t717;
    *(uint64_t*)0x7fff001ff120 = v19863;

    // 0x1413beaca: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint64_t*)0x7fff001ff0f0 = v19938;

    // 0x1413beafd: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001ff0ff = 0x9d;
    *(uint8_t*)0x7fff001ff0fe = 0x20;
    *(uint8_t*)0x7fff001ff0fd = 0x43;
    *(uint8_t*)0x7fff001ff0fc = 0x96;
    *(uint8_t*)0x7fff001ff0fb = 0x47;
    *(uint8_t*)0x7fff001ff0fa = 0xae;
    *(uint8_t*)0x7fff001ff0f9 = 0x6e;
    *(uint64_t*)0x7fff001ff0f8 = v19976;

    // 0x1413beb57: mov r8d, r10d
    *(bytes<0>*)<sym> = t718;

    // 0x1413beb5d: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001ff10f = t719;
    *(uint8_t*)0x7fff001ff10e = t720;
    *(uint8_t*)0x7fff001ff10d = t721;
    *(uint8_t*)0x7fff001ff10c = t722;
    *(uint8_t*)0x7fff001ff10b = t723;
    *(uint8_t*)0x7fff001ff10a = t724;
    *(uint8_t*)0x7fff001ff109 = t725;
    *(uint64_t*)0x7fff001ff108 = v18928;

    // 0x1413beb74: movzx ecx, cl
    *(bytes<0>*)<sym> = t726;
    *(bytes<0>*)<sym> = t727;

    // 0x1413beb7a: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001ff107 = t728;
    *(uint8_t*)0x7fff001ff106 = t729;
    *(uint8_t*)0x7fff001ff105 = t730;
    *(uint8_t*)0x7fff001ff104 = t731;
    *(uint8_t*)0x7fff001ff103 = t732;
    *(uint8_t*)0x7fff001ff102 = t733;
    *(uint8_t*)0x7fff001ff101 = t734;
    *(uint64_t*)0x7fff001ff100 = v20224;

    // 0x1413beb87: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint64_t*)0x7fff001ff1b0 = v20242;

    // 0x1413beb8b: movzx ecx, r8b
    *(bytes<0>*)<sym> = t735;
    *(bytes<0>*)<sym> = t736;

    // 0x1413beb8f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001ff167 = t737;
    *(uint8_t*)0x7fff001ff166 = t738;
    *(uint8_t*)0x7fff001ff165 = t739;
    *(uint8_t*)0x7fff001ff164 = t740;
    *(uint8_t*)0x7fff001ff163 = t741;
    *(uint8_t*)0x7fff001ff162 = t742;
    *(uint8_t*)0x7fff001ff161 = t743;
    *(uint64_t*)0x7fff001ff160 = v20264;

    // 0x1413beb96: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001ff16f = t744;
    *(uint8_t*)0x7fff001ff16e = t745;
    *(uint8_t*)0x7fff001ff16d = t746;
    *(uint8_t*)0x7fff001ff16c = t747;
    *(uint8_t*)0x7fff001ff16b = t741;
    *(uint8_t*)0x7fff001ff16a = t742;
    *(uint8_t*)0x7fff001ff169 = t743;
    *(uint64_t*)0x7fff001ff168 = v20277;

    // 0x1413bebea: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001ff137 = v18348;
    *(uint8_t*)0x7fff001ff136 = v18349;
    *(uint8_t*)0x7fff001ff135 = v18350;
    *(uint8_t*)0x7fff001ff134 = v18351;
    *(uint8_t*)0x7fff001ff133 = v18352;
    *(uint8_t*)0x7fff001ff132 = v18353;
    *(uint8_t*)0x7fff001ff131 = v18354;
    *(uint64_t*)0x7fff001ff130 = v19558;

    // 0x1413bec0b: imul edi, ecx, -0x52
    *(bytes<0>*)<sym> = t748;

    // 0x1413bec0e: add edi, edx
    *(bytes<0>*)<sym> = t749;

    // 0x1413bec19: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001ff1af = t750;
    *(uint8_t*)0x7fff001ff1ae = t751;
    *(uint8_t*)0x7fff001ff1ad = t752;
    *(uint8_t*)0x7fff001ff1ac = t753;
    *(uint8_t*)0x7fff001ff1ab = t754;
    *(uint8_t*)0x7fff001ff1aa = t755;
    *(uint8_t*)0x7fff001ff1a9 = t756;
    *(uint64_t*)0x7fff001ff1a8 = v20419;

    // 0x1413bec34: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001ff18f = t757;
    *(uint8_t*)0x7fff001ff18e = t758;
    *(uint8_t*)0x7fff001ff18d = t759;
    *(uint8_t*)0x7fff001ff18c = t760;
    *(uint8_t*)0x7fff001ff18b = t761;
    *(uint8_t*)0x7fff001ff18a = t762;
    *(uint8_t*)0x7fff001ff189 = t763;
    *(uint64_t*)0x7fff001ff188 = v20440;

    // 0x1413bec5b: adc r11d, edi
    *(bytes<0>*)<sym> = t764;

    // 0x1413bec7f: shl r11d, 0x1c
    *(bytes<0>*)<sym> = t765;

    // 0x1413bec83: or r11d, r10d
    *(bytes<0>*)<sym> = t766;

    // 0x1413bec96: and eax, 0x3824532
    *(bytes<0>*)<sym> = t767;

    // 0x1413bec9d: cmp rsi, rdi
    *(bytes<0>*)<sym> = t768;

    // 0x1413beca3: or ecx, eax
    *(bytes<0>*)<sym> = t769;

    // 0x1413beca5: cmp rdi, r10
    *(bytes<0>*)<sym> = t770;

    // 0x1413beca8: adc r11d, 0
    *(bytes<0>*)<sym> = t771;

    // 0x1413becac: sub r11d, ecx
    *(bytes<0>*)<sym> = t772;

    // 0x1413becaf: add r11d, 0x9c12299
    *(bytes<0>*)<sym> = t773;

    // 0x1413bedbd: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x7f;
    *(uint8_t*)0x7fff001ff14c = 0xff;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x1f;
    *(uint8_t*)0x7fff001ff149 = 0xf1;
    *(uint64_t*)0x7fff001ff148 = v20652;

    // 0x1413bedc8: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001ff157 = t774;
    *(uint8_t*)0x7fff001ff156 = t775;
    *(uint8_t*)0x7fff001ff155 = t776;
    *(uint8_t*)0x7fff001ff154 = t777;
    *(uint8_t*)0x7fff001ff153 = t778;
    *(uint8_t*)0x7fff001ff152 = t779;
    *(uint8_t*)0x7fff001ff151 = t780;
    *(uint64_t*)0x7fff001ff150 = v20952;

    // 0x1413bedd0: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint64_t*)0x7fff001ff140 = v20965;

    // 0x1413beddb: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001ff19f = t781;
    *(uint8_t*)0x7fff001ff19e = t782;
    *(uint8_t*)0x7fff001ff19d = t783;
    *(uint8_t*)0x7fff001ff19c = t784;
    *(uint8_t*)0x7fff001ff19b = t785;
    *(uint8_t*)0x7fff001ff19a = t786;
    *(uint8_t*)0x7fff001ff199 = t787;
    *(uint64_t*)0x7fff001ff198 = v20978;

    // 0x1413bede6: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint64_t*)0x7fff001ff138 = v20991;

    // 0x1413bedf5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001ff197 = 0x0;
    *(uint8_t*)0x7fff001ff196 = 0x0;
    *(uint8_t*)0x7fff001ff195 = 0x0;
    *(uint8_t*)0x7fff001ff194 = 0x0;
    *(uint8_t*)0x7fff001ff193 = 0x0;
    *(uint8_t*)0x7fff001ff192 = 0x0;
    *(uint8_t*)0x7fff001ff191 = 0x0;
    *(uint64_t*)0x7fff001ff190 = v21006;

    // 0x1413bee1f: mov qword ptr [r8 + r9], r11
    *(uint8_t*)0x7fff001ff0d7 = t788;
    *(uint8_t*)0x7fff001ff0d6 = t789;
    *(uint8_t*)0x7fff001ff0d5 = t790;
    *(uint8_t*)0x7fff001ff0d4 = t791;
    *(uint8_t*)0x7fff001ff0d3 = t792;
    *(uint8_t*)0x7fff001ff0d2 = t793;
    *(uint8_t*)0x7fff001ff0d1 = t794;
    *(uint64_t*)0x7fff001ff0d0 = v20699;

    // 0x1413bee3a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x8b4a3f43f91ef4db;

    // 0x1413bee6e: mov eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t689;

    // 0x1413bee7c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint64_t*)0x7fff001ff170 = v21159;

    // 0x1413beea3: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint64_t*)0x7fff001ff1a0 = v21195;

    // 0x1413beee7: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001ff187 = 0x4e;
    *(uint8_t*)0x7fff001ff186 = 0x10;
    *(uint8_t*)0x7fff001ff185 = 0xe;
    *(uint8_t*)0x7fff001ff184 = 0xbe;
    *(uint8_t*)0x7fff001ff183 = 0xe9;
    *(uint8_t*)0x7fff001ff182 = 0x8;
    *(uint8_t*)0x7fff001ff181 = 0xcb;
    *(uint64_t*)0x7fff001ff180 = v21276;

    // 0x1413bef54: movzx ebx, byte ptr [rbp - 1]
    *(bytes<0>*)<sym> = t706;
    *(bytes<0>*)<sym> = t795;

    // 0x1413bf065: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001ff1df = t796;
    *(uint8_t*)0x7fff001ff1de = t797;
    *(uint8_t*)0x7fff001ff1dd = t798;
    *(uint8_t*)0x7fff001ff1dc = t799;
    *(uint8_t*)0x7fff001ff1db = t800;
    *(uint8_t*)0x7fff001ff1da = t801;
    *(uint8_t*)0x7fff001ff1d9 = t802;
    *(uint64_t*)0x7fff001ff1d8 = v21611;

    // 0x1413bf069: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001ff1e7 = t803;
    *(uint8_t*)0x7fff001ff1e6 = t804;
    *(uint8_t*)0x7fff001ff1e5 = t805;
    *(uint8_t*)0x7fff001ff1e4 = t806;
    *(uint8_t*)0x7fff001ff1e3 = t807;
    *(uint8_t*)0x7fff001ff1e2 = t808;
    *(uint8_t*)0x7fff001ff1e1 = t809;
    *(uint64_t*)0x7fff001ff1e0 = v21704;

    // 0x1413bf098: movzx edi, dil
    *(bytes<0>*)<sym> = t810;
    *(bytes<0>*)<sym> = t811;

    // 0x1413bf09c: and edi, 1
    *(bytes<0>*)<sym> = t812;

    // 0x1413bf0b3: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001ff22f = 0x0;
    *(uint8_t*)0x7fff001ff22e = 0x0;
    *(uint8_t*)0x7fff001ff22d = 0x0;
    *(uint8_t*)0x7fff001ff22c = 0x0;
    *(uint8_t*)0x7fff001ff22b = 0x0;
    *(uint8_t*)0x7fff001ff22a = 0x0;
    *(uint8_t*)0x7fff001ff229 = 0x0;
    *(uint64_t*)0x7fff001ff228 = v21797;

    // 0x1413bf0bc: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001ff2c7 = t813;
    *(uint8_t*)0x7fff001ff2c6 = t814;
    *(uint8_t*)0x7fff001ff2c5 = t815;
    *(uint8_t*)0x7fff001ff2c4 = t816;
    *(uint8_t*)0x7fff001ff2c3 = t817;
    *(uint8_t*)0x7fff001ff2c2 = t818;
    *(uint8_t*)0x7fff001ff2c1 = t819;
    *(uint64_t*)0x7fff001ff2c0 = v21816;

    // 0x1413bf0c4: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001ff2cf = t820;
    *(uint8_t*)0x7fff001ff2ce = t821;
    *(uint8_t*)0x7fff001ff2cd = t822;
    *(uint8_t*)0x7fff001ff2cc = t823;
    *(uint8_t*)0x7fff001ff2cb = t824;
    *(uint8_t*)0x7fff001ff2ca = t825;
    *(uint8_t*)0x7fff001ff2c9 = t826;
    *(uint64_t*)0x7fff001ff2c8 = v21341;

    // 0x1413bf149: mov qword ptr [r12 + 0x100], rbx
    *(uint8_t*)0x7fff001ff2df = t827;
    *(uint8_t*)0x7fff001ff2de = t828;
    *(uint8_t*)0x7fff001ff2dd = t829;
    *(uint8_t*)0x7fff001ff2dc = t830;
    *(uint8_t*)0x7fff001ff2db = t831;
    *(uint8_t*)0x7fff001ff2da = t832;
    *(uint8_t*)0x7fff001ff2d9 = t833;
    *(uint64_t*)0x7fff001ff2d8 = v21962;

    // 0x1413bf155: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001ff337 = 0x0;
    *(uint8_t*)0x7fff001ff336 = 0x0;
    *(uint8_t*)0x7fff001ff335 = 0x0;
    *(uint8_t*)0x7fff001ff334 = 0x0;
    *(uint8_t*)0x7fff001ff333 = 0x0;
    *(uint8_t*)0x7fff001ff332 = 0x0;
    *(uint8_t*)0x7fff001ff331 = 0x0;
    *(uint64_t*)0x7fff001ff330 = v21981;

    // 0x1413bf187: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001ff377 = t834;
    *(uint8_t*)0x7fff001ff376 = t835;
    *(uint8_t*)0x7fff001ff375 = t836;
    *(uint8_t*)0x7fff001ff374 = t837;
    *(uint8_t*)0x7fff001ff373 = t838;
    *(uint8_t*)0x7fff001ff372 = t839;
    *(uint8_t*)0x7fff001ff371 = t840;
    *(uint64_t*)0x7fff001ff370 = v22042;

    // 0x1413bf19c: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff37f = t841;
    *(uint8_t*)0x7fff001ff37e = t842;
    *(uint8_t*)0x7fff001ff37d = t843;
    *(uint8_t*)0x7fff001ff37c = t844;
    *(uint8_t*)0x7fff001ff37b = t845;
    *(uint8_t*)0x7fff001ff37a = t846;
    *(uint8_t*)0x7fff001ff379 = t847;
    *(uint64_t*)0x7fff001ff378 = v22063;

    // 0x14049dc6e: call 0x14038d18e
    *(uint8_t*)0x7fff001ff1d7 = 0x0;
    *(uint8_t*)0x7fff001ff1d6 = 0x0;
    *(uint8_t*)0x7fff001ff1d5 = 0x0;
    *(uint8_t*)0x7fff001ff1d4 = 0x1;
    *(uint8_t*)0x7fff001ff1d3 = 0x40;
    *(uint8_t*)0x7fff001ff1d2 = 0x49;
    *(uint8_t*)0x7fff001ff1d1 = 0xdc;
    *(uint64_t*)0x7fff001ff1d0 = 0x14049dc73;
```
