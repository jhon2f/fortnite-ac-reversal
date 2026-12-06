# Devirtualized pseudocode — chain driver_14046e7db

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046e7db` |
| seed | `0x1a1992f6546cc3c4` |
| insns_emulated | `4000` |
| expected_insns | `3576` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60cddc6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3307 |
| raw mem_writes | 3609 |
| stmts after lifting | 6916 |
| constant-only writes before fold | 4371 |
| constant-only writes after fold  | 4371 |
| byte-stores coalesced | 312 |
| stmts killed by DCE | 3567 |
| CSE duplicate RHS avoided | 37 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60cddc8
```

## CSE common sub-expressions

```
    t1 = (v2883 - v2881)
    t2 = (v2895 + v2885)
    t3 = (v2910 + v2902)
    t4 = concat(extract<63:8>(v2054), 0x1)
    t5 = (v2833 - v2881)
    t6 = (v2881 - v2831)
    t7 = (v3216 - v3201)
    t8 = (v3226 + v3218)
    t9 = (v3236 + v2831)
   t10 = (v3238 + v3201)
   t11 = zext<?>(v3254)
   t12 = concat(extract<63:8>(v3255), 0x1)
   t13 = (v3316 + v3208)
   t14 = (v3326 + v2831)
   t15 = (v3362 - v3355)
   t16 = (v3372 + v3364)
   t17 = (v3355 + v2831)
   t18 = (v3386 + v3382)
   t19 = (v3208 - v3417)
   t20 = (v3432 + v3424)
   t21 = (v3417 + v2831)
   t22 = (v3442 + v3450)
   t23 = (v3522 >> 0x23)
   t24 = (v3759 + v2885)
   t25 = (v3774 + v3766)
   t26 = -(v5933)
   t27 = (v5967 - v5933)
   t28 = (v6089 & v3246)
   t29 = (v6104 * v6106)
   t30 = (v6106 - v6097)
   t31 = (v6108 - v6097)
   t32 = (v6097 + v6156)
   t33 = (v6160 - v6156)
   t34 = (v6840 - v6880)
   t35 = (v6882 + v6873)
   t36 = (v6904 * v6880)
   t37 = (v6951 ^ v7102)
   t38 = (v7102 - v7104)
   t39 = concat(extract<63:8>(v6932), 0x1)
   t40 = (v7249 + v7104)
   t41 = (v7104 - v7303)
   t42 = (v7317 - v7303)
   t43 = (v7327 + v7335)
   t44 = (v7357 * v7303)
   t45 = (v7905 * v7888)
   t46 = (v7926 * v7924)
   t47 = (v7928 + v7932)
   t48 = (v8058 - v7932)
   t49 = (v8060 + v8051)
   t50 = (v8081 + v8079)
   t51 = (v8104 - v7901)
   t52 = (v8106 - v8051)
   t53 = (v8163 - v7901)
   t54 = (v8165 + v2059)
   t55 = (v8205 + v8125)
   t56 = (v8371 + v8520)
   t57 = (v8373 + v8520)
   t58 = -(v8173)
   t59 = (v8155 + v8997)
   t60 = (v9013 + v9011)
   t61 = (v9015 + v9017)
   t62 = (v9046 - v9039)
   t63 = (v9056 + v9048)
   t64 = (v9039 + v9013)
   t65 = (v9076 + v9066)
   t66 = (v9382 - v9373)
   t67 = (v9392 + v9384)
   t68 = (v9373 + v9074)
   t69 = (v9410 + v9402)
   t70 = (v9454 - v9447)
   t71 = (v9464 + v9456)
   t72 = (v9447 + v9074)
   t73 = (v9482 + v9474)
   t74 = (v9608 - v9610)
   t75 = (v9590 + v9612)
   t76 = (v9631 - v9551)
   t77 = (v9647 + v9639)
   t78 = (v9813 + v9551)
   t79 = (v10066 - v10058)
   t80 = (v10076 + v10068)
   t81 = (v10155 - v10058)
   t82 = (v10187 + v10179)
   t83 = (v10058 + v8280)
   t84 = (v10296 - v10280)
   t85 = (v10308 + v10298)
   t86 = (v10280 + v10326)
   t87 = (v10332 - v10350)
   t88 = (v10401 + v10358)
   t89 = (v10298 + v10383)
   t90 = (v10411 - v10326)
   t91 = (v10439 + v10431)
   t92 = (v10350 + v7901)
   t93 = (v10465 + v10457)
   t94 = (v10502 + v9612)
   t95 = (v10509 - v10519)
   t96 = (v10534 + v10526)
   t97 = (v10577 + v10519)
   t98 = (v10546 - v10583)
   t99 = (v10599 + v10591)
  t100 = (v10619 - v10583)
  t101 = (v10676 + v10668)
  t102 = (v10583 + v8280)
  t103 = (v13014 - v13007)
  t104 = (v13024 + v13026)
  t105 = (v13028 + v13016)
  t106 = (v13097 - v13084)
  t107 = (v13113 + v13105)
  t108 = (v13036 - v13129)
  t109 = (v13147 + v13016)
  t110 = (v13156 - v13084)
  t111 = (v13188 + v13180)
  t112 = (v13198 * v13026)
  t113 = (v13200 + v13016)
  t114 = (v13204 - v13084)
  t115 = (v13242 + v13250)
  t116 = (v13007 + v13260)
  t117 = (v13262 + v13129)
  t118 = (v13294 + v13286)
  t119 = (v13389 - v13385)
  t120 = (v13340 + v13391)
  t121 = (v13419 + v13260)
  t122 = (v13391 + v13421)
  t123 = (v13383 - v13411)
  t124 = (v13469 + v13461)
  t125 = (v13411 + v13360)
  t126 = (v13802 + v8254)
  t127 = (v13804 + v13798)
  t128 = (v13822 + v13830)
  t129 = -(v13853)
  t130 = (v13893 * v13853)
  t131 = (v13895 - v13865)
  t132 = (v13865 + v13853)
  t133 = -(v13913)
  t134 = (v13929 - v13853)
  t135 = (v13939 + v13421)
  t136 = (v13941 + v13931)
  t137 = (v14010 + v7901)
  t138 = (v14020 + v14012)
  t139 = (v13373 - v14036)
  t140 = (v14022 + v14040)
  t141 = (v14086 - v14036)
  t142 = (v14112 - v14102)
  t143 = (v14102 + v13352)
  t144 = (v14234 + v14232)
  t145 = (v14192 + v14244)
  t146 = (v14401 + v8319)
  t147 = (v14403 + v14397)
  t148 = (v14425 + v14419)
  t149 = (v14474 * v7888)
  t150 = (v14545 - v14547)
  t151 = (v14581 + v14583)
  t152 = (v14585 + v14577)
  t153 = (v14514 + v14612)
  t154 = (v14573 + v14547)
  t155 = (v14654 + v14652)
  t156 = (v14654 - v14660)
  t157 = (v14612 + v14675)
  t158 = (v14656 - v14660)
  t159 = (v15230 + v15264)
  t160 = (v15272 + v15245)
  t161 = (v15290 * v8358)
  t162 = (v15292 + v15280)
  t163 = (v15304 + v13352)
  t164 = (v15807 - v15748)
  t165 = (v15821 - v15754)
  t166 = (v15831 + v15823)
  t167 = (v15754 + v15811)
  t168 = (v16137 - v15809)
  t169 = (v16139 + v16104)
  t170 = (v16155 + v16147)
  t171 = (v16185 - v16167)
  t172 = (v16195 + v16187)
  t173 = (v16214 - v16124)
  t174 = (v16224 - v16207)
  t175 = (v16245 + v16226)
  t176 = (v16263 ^ v16261)
  t177 = (v16265 * v16261)
  t178 = (v16276 >> 0x3c)
  t179 = (v16285 >> 0x20)
  t180 = (v16287 >> (zext<64>(extract<7:0>(v16278)) & 0x3f))
  t181 = (v16303 ^ v16301)
  t182 = (v16305 * v16301)
  t183 = (v16316 >> 0x3c)
  t184 = (v16325 >> 0x20)
  t185 = (v16327 >> (zext<64>(extract<7:0>(v16318)) & 0x3f))
  t186 = (v16294 ^ v16272)
  t187 = (v16341 * v16261)
  t188 = (v16334 ^ v16312)
  t189 = (v16352 * v16301)
  t190 = (v16348 ^ v16359)
  t191 = (v16372 ^ v16363)
  t192 = (v16259 ^ v16381)
  t193 = (v16396 * v16381)
  t194 = (v16407 >> 0x3c)
  t195 = (v16416 >> 0x20)
  t196 = (v16418 >> (zext<64>(extract<7:0>(v16409)) & 0x3f))
  t197 = (v16425 ^ v16403)
  t198 = (v16432 * v16381)
  t199 = (v16439 ^ v16370)
  t200 = (v16461 ^ v16443)
  t201 = (v16463 | v16374)
  t202 = concat(0x0, ((v16488 == 1) ? 0x1 : 0x0))
  t203 = (v16494 ^ v16492)
  t204 = (v16496 * v16492)
  t205 = (v16507 >> 0x3c)
  t206 = (v16516 >> 0x20)
  t207 = (v16518 >> (zext<64>(extract<7:0>(v16509)) & 0x3f))
  t208 = (v16525 ^ v16503)
  t209 = (v16532 * v16492)
  t210 = (v16539 ^ v16370)
  t211 = concat(0x0, ((v16558 == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v16564)
  t213 = (v16247 * v16572)
  t214 = (v16594 + v16602)
  t215 = (v16574 + v16616)
  t216 = (v15813 - v16663)
  t217 = (v16678 + v16670)
  t218 = (v16216 - v16104)
  t219 = (v16696 + v16688)
  t220 = (v16698 * v16606)
  t221 = (v16728 + v16736)
  t222 = (v16663 + v16616)
  t223 = (v16969 * v16606)
  t224 = (v16999 + v17007)
  t225 = (v18470 ^ v18466)
  t226 = (v18472 * v18466)
  t227 = (v18483 >> 0x3c)
  t228 = (v18492 >> 0x20)
  t229 = (v18494 >> (zext<64>(extract<7:0>(v18485)) & 0x3f))
  t230 = (v18501 ^ v18479)
  t231 = (v18516 * v18466)
  t232 = (v18529 ^ v18527)
  t233 = (v18533 * v18527)
  t234 = (v18544 >> 0x3c)
  t235 = (v18553 >> 0x20)
  t236 = (v18555 >> (zext<64>(extract<7:0>(v18546)) & 0x3f))
  t237 = (v18562 ^ v18540)
  t238 = (v18569 * v18527)
  t239 = (v18576 ^ v18523)
  t240 = (v18587 ^ v18580)
  t241 = (v18598 ^ v18596)
  t242 = (v18600 * v18596)
  t243 = (v18611 >> 0x3c)
  t244 = (v18620 >> 0x20)
  t245 = (v18622 >> (zext<64>(extract<7:0>(v18613)) & 0x3f))
  t246 = (v18629 ^ v18607)
  t247 = (v18636 * v18596)
  t248 = (v18643 ^ v18523)
  t249 = (v18656 ^ v18654)
  t250 = (v18658 * v18654)
  t251 = (v18669 >> 0x3c)
  t252 = (v18678 >> 0x20)
  t253 = (v18680 >> (zext<64>(extract<7:0>(v18671)) & 0x3f))
  t254 = (v18694 ^ v18647)
  t255 = (v18696 | v18589)
  t256 = (v18687 ^ v18665)
  t257 = (v18710 * v18654)
  t258 = (v18717 ^ v18523)
  t259 = (v18728 ^ v18721)
  t260 = (v18730 | v18703)
  t261 = concat(0x0, ((v18789 == 1) ? 0x1 : 0x0))
  t262 = (v18797 ^ v18795)
  t263 = (v18799 * v18795)
  t264 = (v18810 >> 0x3c)
  t265 = (v18819 >> 0x20)
  t266 = (v18821 >> (zext<64>(extract<7:0>(v18812)) & 0x3f))
  t267 = (v18828 ^ v18806)
  t268 = (v18844 * v18795)
  t269 = (v18851 ^ v18523)
  t270 = (v18895 ^ v18891)
  t271 = (v18897 * v18891)
  t272 = (v18908 >> 0x3c)
  t273 = (v18917 >> 0x20)
  t274 = (v18919 >> (zext<64>(extract<7:0>(v18910)) & 0x3f))
  t275 = (v18933 + v18883)
  t276 = (v18926 ^ v18904)
  t277 = (v18943 * v18891)
  t278 = (v18956 ^ v18954)
  t279 = (v18958 * v18954)
  t280 = (v18969 >> 0x3c)
  t281 = (v18978 >> 0x20)
  t282 = (v18980 >> (zext<64>(extract<7:0>(v18971)) & 0x3f))
  t283 = (v18987 ^ v18965)
  t284 = (v18994 * v18954)
  t285 = (v19001 ^ v18950)
  t286 = (v19012 ^ v19005)
  t287 = (v19023 ^ v19021)
  t288 = (v19025 * v19021)
  t289 = (v19036 >> 0x3c)
  t290 = (v19045 >> 0x20)
  t291 = (v19047 >> (zext<64>(extract<7:0>(v19038)) & 0x3f))
  t292 = (v19054 ^ v19032)
  t293 = (v19061 * v19021)
  t294 = (v19068 ^ v18950)
  t295 = (v19081 ^ v19079)
  t296 = (v19083 * v19079)
  t297 = (v19094 >> 0x3c)
  t298 = (v19103 >> 0x20)
  t299 = (v19105 >> (zext<64>(extract<7:0>(v19096)) & 0x3f))
  t300 = (v19119 ^ v19072)
  t301 = (v19121 | v19014)
  t302 = (v19112 ^ v19090)
  t303 = (v19135 * v19079)
  t304 = (v19142 ^ v18950)
  t305 = (v19153 ^ v19146)
  t306 = (v19155 | v19128)
  t307 = concat(0x0, ((v19234 == 1) ? 0x1 : 0x0))
  t308 = zext<?>(v19246)
  t309 = (v19263 ^ v19261)
  t310 = (v19265 * v19261)
  t311 = (v19276 >> 0x3c)
  t312 = (v19285 >> 0x20)
  t313 = (v19287 >> (zext<64>(extract<7:0>(v19278)) & 0x3f))
  t314 = (v19294 ^ v19272)
  t315 = (v19301 * v19261)
  t316 = (v19308 ^ v16370)
  t317 = (v19364 + v19356)
  t318 = (v20059 + v19885)
  t319 = (v20077 + v20069)
  t320 = (v20291 * v20293)
  t321 = (v20305 * v20299)
  t322 = (v20307 + v20295)
  t323 = (v20299 * v20289)
  t324 = (v20303 * v20293)
  t325 = (v20331 ^ v20327)
  t326 = (v20333 * v20327)
  t327 = (v20344 >> 0x3c)
  t328 = (v20353 >> 0x20)
  t329 = (v20355 >> (zext<64>(extract<7:0>(v20346)) & 0x3f))
  t330 = (v20319 + v20323)
  t331 = (v20329 ^ v20377)
  t332 = (v20379 * v20377)
  t333 = (v20390 >> 0x3c)
  t334 = (v20399 >> 0x20)
  t335 = (v20401 >> (zext<64>(extract<7:0>(v20392)) & 0x3f))
  t336 = zext<?>(v20415)
  t337 = zext<?>(v20423)
  t338 = zext<?>(v20428)
  t339 = zext<?>(v20436)
  t340 = zext<?>(v20441)
  t341 = (v20293 & 0xffffffffffffff00)
  t342 = (v20482 + v20475)
  t343 = concat(extract<63:8>(v20442), (extract<7:0>(v20441) ^ 0xf0))
  t344 = concat(extract<63:8>(v20442), ((extract<7:0>(v20441) ^ 0xf0) + 0x9c))
  t345 = zext<?>(v20508)
  t346 = (v20509 | v20475)
  t347 = (v20518 * v20511)
  t348 = (v20484 + v20369)
  t349 = (v20538 + v20520)
  t350 = (v20787 * v20789)
  t351 = (v20915 - v20451)
  t352 = (v20925 + v20917)
  t353 = (v20957 + v20951)
  t354 = (v21004 * v21006)
  t355 = (v21018 * v21016)
  t356 = (v21020 + v21008)
  t357 = (v21012 * v21002)
  t358 = (v21036 * v21006)
  t359 = (v21006 * v21016)
  t360 = (v21038 + v21032)
  t361 = (v21042 + v21032)
  t362 = (v21120 * v21122)
  t363 = (v21269 + v19312)
  t364 = (v21301 + v21299)
  t365 = extract<63:56>(v2048)
  t366 = extract<55:48>(v2048)
  t367 = extract<47:40>(v2048)
  t368 = extract<39:32>(v2048)
  t369 = extract<31:24>(v2048)
  t370 = extract<23:16>(v2048)
  t371 = extract<15:8>(v2048)
  t372 = extract<63:56>(v2050)
  t373 = extract<55:48>(v2050)
  t374 = extract<47:40>(v2050)
  t375 = extract<39:32>(v2050)
  t376 = extract<31:24>(v2050)
  t377 = extract<23:16>(v2050)
  t378 = extract<15:8>(v2050)
  t379 = extract<63:56>(v2054)
  t380 = extract<55:48>(v2054)
  t381 = extract<47:40>(v2054)
  t382 = extract<39:32>(v2054)
  t383 = extract<31:24>(v2054)
  t384 = extract<23:16>(v2054)
  t385 = extract<15:8>(v2054)
  t386 = extract<63:56>(v2058)
  t387 = extract<55:48>(v2058)
  t388 = extract<47:40>(v2058)
  t389 = extract<39:32>(v2058)
  t390 = extract<31:24>(v2058)
  t391 = extract<23:16>(v2058)
  t392 = extract<15:8>(v2058)
  t393 = extract<63:56>(v2056)
  t394 = extract<55:48>(v2056)
  t395 = extract<47:40>(v2056)
  t396 = extract<39:32>(v2056)
  t397 = extract<31:24>(v2056)
  t398 = extract<23:16>(v2056)
  t399 = extract<15:8>(v2056)
  t400 = extract<63:56>(v2051)
  t401 = extract<55:48>(v2051)
  t402 = extract<47:40>(v2051)
  t403 = extract<39:32>(v2051)
  t404 = extract<31:24>(v2051)
  t405 = extract<23:16>(v2051)
  t406 = extract<15:8>(v2051)
  t407 = extract<63:56>(v2053)
  t408 = extract<55:48>(v2053)
  t409 = extract<47:40>(v2053)
  t410 = extract<39:32>(v2053)
  t411 = extract<31:24>(v2053)
  t412 = extract<23:16>(v2053)
  t413 = extract<15:8>(v2053)
  t414 = extract<63:56>(v2055)
  t415 = extract<55:48>(v2055)
  t416 = extract<47:40>(v2055)
  t417 = extract<39:32>(v2055)
  t418 = extract<31:24>(v2055)
  t419 = extract<23:16>(v2055)
  t420 = extract<15:8>(v2055)
  t421 = extract<63:56>(v2057)
  t422 = extract<55:48>(v2057)
  t423 = extract<47:40>(v2057)
  t424 = extract<39:32>(v2057)
  t425 = extract<31:24>(v2057)
  t426 = extract<23:16>(v2057)
  t427 = extract<15:8>(v2057)
  t428 = extract<63:56>(v2403)
  t429 = extract<55:48>(v2403)
  t430 = extract<47:40>(v2403)
  t431 = extract<39:32>(v2403)
  t432 = extract<31:24>(v2403)
  t433 = extract<23:16>(v2403)
  t434 = extract<15:8>(v2403)
  t435 = extract<63:56>(v2059)
  t436 = extract<55:48>(v2059)
  t437 = extract<47:40>(v2059)
  t438 = extract<39:32>(v2059)
  t439 = extract<31:24>(v2059)
  t440 = extract<23:16>(v2059)
  t441 = extract<15:8>(v2059)
  t442 = extract<63:56>(v2049)
  t443 = extract<55:48>(v2049)
  t444 = extract<47:40>(v2049)
  t445 = extract<39:32>(v2049)
  t446 = extract<31:24>(v2049)
  t447 = extract<23:16>(v2049)
  t448 = extract<15:8>(v2049)
  t449 = extract<63:56>(v2818)
  t450 = extract<55:48>(v2818)
  t451 = extract<47:40>(v2818)
  t452 = extract<39:32>(v2818)
  t453 = extract<31:24>(v2818)
  t454 = extract<23:16>(v2818)
  t455 = extract<15:8>(v2818)
  t456 = extract<63:56>(v3052)
  t457 = extract<55:48>(v3052)
  t458 = extract<47:40>(v3052)
  t459 = extract<39:32>(v3052)
  t460 = extract<31:24>(v3052)
  t461 = extract<23:16>(v3052)
  t462 = extract<15:8>(v3052)
  t463 = extract<63:56>(v3067)
  t464 = extract<55:48>(v3067)
  t465 = extract<47:40>(v3067)
  t466 = extract<39:32>(v3067)
  t467 = extract<31:24>(v3067)
  t468 = extract<23:16>(v3067)
  t469 = extract<15:8>(v3067)
  t470 = extract<63:56>(v3095)
  t471 = extract<55:48>(v3095)
  t472 = extract<47:40>(v3095)
  t473 = extract<39:32>(v3095)
  t474 = extract<31:24>(v3095)
  t475 = extract<23:16>(v3095)
  t476 = extract<15:8>(v3095)
  t477 = extract<63:56>(v3121)
  t478 = extract<55:48>(v3121)
  t479 = extract<47:40>(v3121)
  t480 = extract<39:32>(v3121)
  t481 = extract<31:24>(v3121)
  t482 = extract<23:16>(v3121)
  t483 = extract<15:8>(v3121)
  t484 = extract<63:56>(v3134)
  t485 = extract<55:48>(v3134)
  t486 = extract<47:40>(v3134)
  t487 = extract<39:32>(v3134)
  t488 = extract<31:24>(v3134)
  t489 = extract<23:16>(v3134)
  t490 = extract<15:8>(v3134)
  t491 = extract<63:56>(v3160)
  t492 = extract<55:48>(v3160)
  t493 = extract<47:40>(v3160)
  t494 = extract<39:32>(v3160)
  t495 = extract<31:24>(v3160)
  t496 = extract<23:16>(v3160)
  t497 = extract<15:8>(v3160)
  t498 = extract<31:0>(v2934)
  t499 = extract<63:56>(v3065)
  t500 = extract<55:48>(v3065)
  t501 = extract<47:40>(v3065)
  t502 = extract<39:32>(v3065)
  t503 = extract<31:24>(v3065)
  t504 = extract<23:16>(v3065)
  t505 = extract<15:8>(v3065)
  t506 = extract<63:56>(v3246)
  t507 = extract<55:48>(v3246)
  t508 = extract<47:40>(v3246)
  t509 = extract<39:32>(v3246)
  t510 = extract<31:24>(v3246)
  t511 = extract<23:16>(v3246)
  t512 = extract<15:8>(v3246)
  t513 = extract<63:56>(v3524)
  t514 = extract<55:48>(v3524)
  t515 = extract<47:40>(v3524)
  t516 = extract<39:32>(v3524)
  t517 = extract<31:24>(v3524)
  t518 = extract<23:16>(v3524)
  t519 = extract<15:8>(v3524)
  t520 = extract<63:56>(v6059)
  t521 = extract<55:48>(v6059)
  t522 = extract<47:40>(v6059)
  t523 = extract<39:32>(v6059)
  t524 = extract<31:24>(v6059)
  t525 = extract<23:16>(v6059)
  t526 = extract<15:8>(v6059)
  t527 = extract<63:56>(v6188)
  t528 = extract<55:48>(v6188)
  t529 = extract<47:40>(v6188)
  t530 = extract<39:32>(v6188)
  t531 = extract<31:24>(v6188)
  t532 = extract<23:16>(v6188)
  t533 = extract<15:8>(v6188)
  t534 = extract<63:56>(v7154)
  t535 = extract<55:48>(v7154)
  t536 = extract<47:40>(v7154)
  t537 = extract<39:32>(v7154)
  t538 = extract<31:24>(v7154)
  t539 = extract<23:16>(v7154)
  t540 = extract<15:8>(v7154)
  t541 = extract<63:56>(v7167)
  t542 = extract<55:48>(v7167)
  t543 = extract<47:40>(v7167)
  t544 = extract<39:32>(v7167)
  t545 = extract<31:24>(v7167)
  t546 = extract<23:16>(v7167)
  t547 = extract<15:8>(v7167)
  t548 = extract<63:56>(v6932)
  t549 = extract<55:48>(v6932)
  t550 = extract<47:40>(v6932)
  t551 = extract<39:32>(v6932)
  t552 = extract<31:24>(v6932)
  t553 = extract<23:16>(v6932)
  t554 = extract<15:8>(v6932)
  t555 = extract<63:56>(v7094)
  t556 = extract<55:48>(v7094)
  t557 = extract<47:40>(v7094)
  t558 = extract<39:32>(v7094)
  t559 = extract<31:24>(v7094)
  t560 = extract<23:16>(v7094)
  t561 = extract<15:8>(v7094)
  t562 = extract<63:56>(v7253)
  t563 = extract<55:48>(v7253)
  t564 = extract<47:40>(v7253)
  t565 = extract<39:32>(v7253)
  t566 = extract<31:24>(v7253)
  t567 = extract<23:16>(v7253)
  t568 = extract<15:8>(v7253)
  t569 = extract<63:56>(v7447)
  t570 = extract<55:48>(v7447)
  t571 = extract<47:40>(v7447)
  t572 = extract<39:32>(v7447)
  t573 = extract<31:24>(v7447)
  t574 = extract<23:16>(v7447)
  t575 = extract<15:8>(v7447)
  t576 = extract<63:56>(v7861)
  t577 = extract<55:48>(v7861)
  t578 = extract<47:40>(v7861)
  t579 = extract<39:32>(v7861)
  t580 = extract<31:24>(v7861)
  t581 = extract<23:16>(v7861)
  t582 = extract<15:8>(v7861)
  t583 = extract<63:56>(v7888)
  t584 = extract<55:48>(v7888)
  t585 = extract<47:40>(v7888)
  t586 = extract<39:32>(v7888)
  t587 = extract<31:24>(v7888)
  t588 = extract<23:16>(v7888)
  t589 = extract<15:8>(v7888)
  t590 = extract<63:56>(v7907)
  t591 = extract<55:48>(v7907)
  t592 = extract<47:40>(v7907)
  t593 = extract<39:32>(v7907)
  t594 = extract<31:24>(v7907)
  t595 = extract<23:16>(v7907)
  t596 = extract<15:8>(v7907)
  t597 = extract<63:56>(v8060)
  t598 = extract<55:48>(v8060)
  t599 = extract<47:40>(v8060)
  t600 = extract<39:32>(v8060)
  t601 = extract<31:24>(v8060)
  t602 = extract<23:16>(v8060)
  t603 = extract<15:8>(v8060)
  t604 = extract<63:56>(v8083)
  t605 = extract<55:48>(v8083)
  t606 = extract<47:40>(v8083)
  t607 = extract<39:32>(v8083)
  t608 = extract<31:24>(v8083)
  t609 = extract<23:16>(v8083)
  t610 = extract<15:8>(v8083)
  t611 = extract<63:56>(v8106)
  t612 = extract<55:48>(v8106)
  t613 = extract<47:40>(v8106)
  t614 = extract<39:32>(v8106)
  t615 = extract<31:24>(v8106)
  t616 = extract<23:16>(v8106)
  t617 = extract<15:8>(v8106)
  t618 = extract<63:56>(v7901)
  t619 = extract<55:48>(v7901)
  t620 = extract<47:40>(v7901)
  t621 = extract<39:32>(v7901)
  t622 = extract<31:24>(v7901)
  t623 = extract<23:16>(v7901)
  t624 = extract<15:8>(v7901)
  t625 = extract<63:56>(v8186)
  t626 = extract<55:48>(v8186)
  t627 = extract<47:40>(v8186)
  t628 = extract<39:32>(v8186)
  t629 = extract<31:24>(v8186)
  t630 = extract<23:16>(v8186)
  t631 = extract<15:8>(v8186)
  t632 = extract<63:56>(v8228)
  t633 = extract<55:48>(v8228)
  t634 = extract<47:40>(v8228)
  t635 = extract<39:32>(v8228)
  t636 = extract<31:24>(v8228)
  t637 = extract<23:16>(v8228)
  t638 = extract<15:8>(v8228)
  t639 = extract<63:56>(v8254)
  t640 = extract<55:48>(v8254)
  t641 = extract<47:40>(v8254)
  t642 = extract<39:32>(v8254)
  t643 = extract<31:24>(v8254)
  t644 = extract<23:16>(v8254)
  t645 = extract<15:8>(v8254)
  t646 = extract<63:56>(v8267)
  t647 = extract<55:48>(v8267)
  t648 = extract<47:40>(v8267)
  t649 = extract<39:32>(v8267)
  t650 = extract<31:24>(v8267)
  t651 = extract<23:16>(v8267)
  t652 = extract<15:8>(v8267)
  t653 = extract<63:56>(v8319)
  t654 = extract<55:48>(v8319)
  t655 = extract<47:40>(v8319)
  t656 = extract<39:32>(v8319)
  t657 = extract<31:24>(v8319)
  t658 = extract<23:16>(v8319)
  t659 = extract<15:8>(v8319)
  t660 = extract<63:56>(v8345)
  t661 = extract<55:48>(v8345)
  t662 = extract<47:40>(v8345)
  t663 = extract<39:32>(v8345)
  t664 = extract<31:24>(v8345)
  t665 = extract<23:16>(v8345)
  t666 = extract<15:8>(v8345)
  t667 = extract<63:56>(v8358)
  t668 = extract<55:48>(v8358)
  t669 = extract<47:40>(v8358)
  t670 = extract<39:32>(v8358)
  t671 = extract<31:24>(v8358)
  t672 = extract<23:16>(v8358)
  t673 = extract<15:8>(v8358)
  t674 = extract<63:56>(v8539)
  t675 = extract<55:48>(v8539)
  t676 = extract<47:40>(v8539)
  t677 = extract<39:32>(v8539)
  t678 = extract<31:24>(v8539)
  t679 = extract<23:16>(v8539)
  t680 = extract<15:8>(v8539)
  t681 = extract<63:56>(v8558)
  t682 = extract<55:48>(v8558)
  t683 = extract<47:40>(v8558)
  t684 = extract<39:32>(v8558)
  t685 = extract<31:24>(v8558)
  t686 = extract<23:16>(v8558)
  t687 = extract<15:8>(v8558)
  t688 = extract<63:56>(v8577)
  t689 = extract<55:48>(v8577)
  t690 = extract<47:40>(v8577)
  t691 = extract<39:32>(v8577)
  t692 = extract<31:24>(v8577)
  t693 = extract<23:16>(v8577)
  t694 = extract<15:8>(v8577)
  t695 = extract<63:56>(v9612)
  t696 = extract<55:48>(v9612)
  t697 = extract<47:40>(v9612)
  t698 = extract<39:32>(v9612)
  t699 = extract<31:24>(v9612)
  t700 = extract<23:16>(v9612)
  t701 = extract<15:8>(v9612)
  t702 = extract<63:56>(v10219)
  t703 = extract<55:48>(v10219)
  t704 = extract<47:40>(v10219)
  t705 = extract<39:32>(v10219)
  t706 = extract<31:24>(v10219)
  t707 = extract<23:16>(v10219)
  t708 = extract<15:8>(v10219)
  t709 = extract<63:56>(v10481)
  t710 = extract<55:48>(v10481)
  t711 = extract<47:40>(v10481)
  t712 = extract<39:32>(v10481)
  t713 = extract<31:24>(v10481)
  t714 = extract<23:16>(v10481)
  t715 = extract<15:8>(v10481)
  t716 = extract<63:56>(v10730)
  t717 = extract<55:48>(v10730)
  t718 = extract<47:40>(v10730)
  t719 = extract<39:32>(v10730)
  t720 = extract<31:24>(v10730)
  t721 = extract<23:16>(v10730)
  t722 = extract<15:8>(v10730)
  t723 = extract<63:56>(v11922)
  t724 = extract<55:48>(v11922)
  t725 = extract<47:40>(v11922)
  t726 = extract<39:32>(v11922)
  t727 = extract<31:24>(v11922)
  t728 = extract<23:16>(v11922)
  t729 = extract<15:8>(v11922)
  t730 = extract<63:56>(v13310)
  t731 = extract<55:48>(v13310)
  t732 = extract<47:40>(v13310)
  t733 = extract<39:32>(v13310)
  t734 = extract<31:24>(v13310)
  t735 = extract<23:16>(v13310)
  t736 = extract<15:8>(v13310)
  t737 = extract<63:56>(v13527)
  t738 = extract<55:48>(v13527)
  t739 = extract<47:40>(v13527)
  t740 = extract<39:32>(v13527)
  t741 = extract<31:24>(v13527)
  t742 = extract<23:16>(v13527)
  t743 = extract<15:8>(v13527)
  t744 = extract<63:56>(v13834)
  t745 = extract<55:48>(v13834)
  t746 = extract<47:40>(v13834)
  t747 = extract<39:32>(v13834)
  t748 = extract<31:24>(v13834)
  t749 = extract<23:16>(v13834)
  t750 = extract<15:8>(v13834)
  t751 = extract<63:56>(v14433)
  t752 = extract<55:48>(v14433)
  t753 = extract<47:40>(v14433)
  t754 = extract<39:32>(v14433)
  t755 = extract<31:24>(v14433)
  t756 = extract<23:16>(v14433)
  t757 = extract<15:8>(v14433)
  t758 = extract<63:56>(v14593)
  t759 = extract<55:48>(v14593)
  t760 = extract<47:40>(v14593)
  t761 = extract<39:32>(v14593)
  t762 = extract<31:24>(v14593)
  t763 = extract<23:16>(v14593)
  t764 = extract<15:8>(v14593)
  t765 = extract<63:56>(v14614)
  t766 = extract<55:48>(v14614)
  t767 = extract<47:40>(v14614)
  t768 = extract<39:32>(v14614)
  t769 = extract<31:24>(v14614)
  t770 = extract<23:16>(v14614)
  t771 = extract<15:8>(v14614)
  t772 = extract<63:56>(v14633)
  t773 = extract<55:48>(v14633)
  t774 = extract<47:40>(v14633)
  t775 = extract<39:32>(v14633)
  t776 = extract<31:24>(v14633)
  t777 = extract<23:16>(v14633)
  t778 = extract<15:8>(v14633)
  t779 = extract<63:56>(v14660)
  t780 = extract<55:48>(v14660)
  t781 = extract<47:40>(v14660)
  t782 = extract<39:32>(v14660)
  t783 = extract<31:24>(v14660)
  t784 = extract<23:16>(v14660)
  t785 = extract<15:8>(v14660)
  t786 = extract<63:56>(v14675)
  t787 = extract<55:48>(v14675)
  t788 = extract<47:40>(v14675)
  t789 = extract<39:32>(v14675)
  t790 = extract<31:24>(v14675)
  t791 = extract<23:16>(v14675)
  t792 = extract<15:8>(v14675)
  t793 = extract<63:56>(v15062)
  t794 = extract<55:48>(v15062)
  t795 = extract<47:40>(v15062)
  t796 = extract<39:32>(v15062)
  t797 = extract<31:24>(v15062)
  t798 = extract<23:16>(v15062)
  t799 = extract<15:8>(v15062)
  t800 = extract<63:56>(v15075)
  t801 = extract<55:48>(v15075)
  t802 = extract<47:40>(v15075)
  t803 = extract<39:32>(v15075)
  t804 = extract<31:24>(v15075)
  t805 = extract<23:16>(v15075)
  t806 = extract<15:8>(v15075)
  t807 = extract<63:56>(v15101)
  t808 = extract<55:48>(v15101)
  t809 = extract<47:40>(v15101)
  t810 = extract<39:32>(v15101)
  t811 = extract<31:24>(v15101)
  t812 = extract<23:16>(v15101)
  t813 = extract<15:8>(v15101)
  t814 = extract<63:56>(v14002)
  t815 = extract<55:48>(v14002)
  t816 = extract<47:40>(v14002)
  t817 = extract<39:32>(v14002)
  t818 = extract<31:24>(v14002)
  t819 = extract<23:16>(v14002)
  t820 = extract<15:8>(v14002)
  t821 = extract<63:56>(v14182)
  t822 = extract<55:48>(v14182)
  t823 = extract<47:40>(v14182)
  t824 = extract<39:32>(v14182)
  t825 = extract<31:24>(v14182)
  t826 = extract<23:16>(v14182)
  t827 = extract<15:8>(v14182)
  t828 = extract<63:56>(v15147)
  t829 = extract<55:48>(v15147)
  t830 = extract<47:40>(v15147)
  t831 = extract<39:32>(v15147)
  t832 = extract<31:24>(v15147)
  t833 = extract<23:16>(v15147)
  t834 = extract<15:8>(v15147)
  t835 = extract<63:56>(v15160)
  t836 = extract<55:48>(v15160)
  t837 = extract<47:40>(v15160)
  t838 = extract<39:32>(v15160)
  t839 = extract<31:24>(v15160)
  t840 = extract<23:16>(v15160)
  t841 = extract<15:8>(v15160)
  t842 = extract<63:56>(v15184)
  t843 = extract<55:48>(v15184)
  t844 = extract<47:40>(v15184)
  t845 = extract<39:32>(v15184)
  t846 = extract<31:24>(v15184)
  t847 = extract<23:16>(v15184)
  t848 = extract<15:8>(v15184)
  t849 = extract<63:56>(v15197)
  t850 = extract<55:48>(v15197)
  t851 = extract<47:40>(v15197)
  t852 = extract<39:32>(v15197)
  t853 = extract<31:24>(v15197)
  t854 = extract<23:16>(v15197)
  t855 = extract<15:8>(v15197)
  t856 = extract<63:56>(v15358)
  t857 = extract<55:48>(v15358)
  t858 = extract<47:40>(v15358)
  t859 = extract<39:32>(v15358)
  t860 = extract<31:24>(v15358)
  t861 = extract<23:16>(v15358)
  t862 = extract<15:8>(v15358)
  t863 = extract<63:56>(v15682)
  t864 = extract<55:48>(v15682)
  t865 = extract<47:40>(v15682)
  t866 = extract<39:32>(v15682)
  t867 = extract<31:24>(v15682)
  t868 = extract<23:16>(v15682)
  t869 = extract<15:8>(v15682)
  t870 = extract<63:56>(v15722)
  t871 = extract<55:48>(v15722)
  t872 = extract<47:40>(v15722)
  t873 = extract<39:32>(v15722)
  t874 = extract<31:24>(v15722)
  t875 = extract<23:16>(v15722)
  t876 = extract<15:8>(v15722)
  t877 = extract<63:56>(v15735)
  t878 = extract<55:48>(v15735)
  t879 = extract<47:40>(v15735)
  t880 = extract<39:32>(v15735)
  t881 = extract<31:24>(v15735)
  t882 = extract<23:16>(v15735)
  t883 = extract<15:8>(v15735)
  t884 = extract<63:56>(v15895)
  t885 = extract<55:48>(v15895)
  t886 = extract<47:40>(v15895)
  t887 = extract<39:32>(v15895)
  t888 = extract<31:24>(v15895)
  t889 = extract<23:16>(v15895)
  t890 = extract<15:8>(v15895)
  t891 = extract<63:56>(v15947)
  t892 = extract<55:48>(v15947)
  t893 = extract<47:40>(v15947)
  t894 = extract<39:32>(v15947)
  t895 = extract<31:24>(v15947)
  t896 = extract<23:16>(v15947)
  t897 = extract<15:8>(v15947)
  t898 = extract<63:56>(v15960)
  t899 = extract<55:48>(v15960)
  t900 = extract<47:40>(v15960)
  t901 = extract<39:32>(v15960)
  t902 = extract<31:24>(v15960)
  t903 = extract<23:16>(v15960)
  t904 = extract<15:8>(v15960)
  t905 = extract<63:56>(v15986)
  t906 = extract<55:48>(v15986)
  t907 = extract<47:40>(v15986)
  t908 = extract<39:32>(v15986)
  t909 = extract<31:24>(v15986)
  t910 = extract<23:16>(v15986)
  t911 = extract<15:8>(v15986)
  t912 = extract<63:56>(v15999)
  t913 = extract<55:48>(v15999)
  t914 = extract<47:40>(v15999)
  t915 = extract<39:32>(v15999)
  t916 = extract<31:24>(v15999)
  t917 = extract<23:16>(v15999)
  t918 = extract<15:8>(v15999)
  t919 = extract<63:56>(v16012)
  t920 = extract<55:48>(v16012)
  t921 = extract<47:40>(v16012)
  t922 = extract<39:32>(v16012)
  t923 = extract<31:24>(v16012)
  t924 = extract<23:16>(v16012)
  t925 = extract<15:8>(v16012)
  t926 = extract<63:56>(v15853)
  t927 = extract<55:48>(v15853)
  t928 = extract<47:40>(v15853)
  t929 = extract<39:32>(v15853)
  t930 = extract<31:24>(v15853)
  t931 = extract<23:16>(v15853)
  t932 = extract<15:8>(v15853)
  t933 = extract<63:56>(v16259)
  t934 = extract<55:48>(v16259)
  t935 = extract<47:40>(v16259)
  t936 = extract<39:32>(v16259)
  t937 = extract<31:24>(v16259)
  t938 = extract<23:16>(v16259)
  t939 = extract<15:8>(v16259)
  t940 = extract<63:56>(v16370)
  t941 = extract<55:48>(v16370)
  t942 = extract<47:40>(v16370)
  t943 = extract<39:32>(v16370)
  t944 = extract<31:24>(v16370)
  t945 = extract<23:16>(v16370)
  t946 = extract<15:8>(v16370)
  t947 = (v16543 - v16550)
  t948 = (extract<31:0>(v16562) & extract<31:0>(v16490))
  t949 = extract<63:56>(v16640)
  t950 = extract<55:48>(v16640)
  t951 = extract<47:40>(v16640)
  t952 = extract<39:32>(v16640)
  t953 = extract<31:24>(v16640)
  t954 = extract<23:16>(v16640)
  t955 = extract<15:8>(v16640)
  t956 = extract<63:56>(v16606)
  t957 = extract<55:48>(v16606)
  t958 = extract<47:40>(v16606)
  t959 = extract<39:32>(v16606)
  t960 = extract<31:24>(v16564)
  t961 = extract<23:16>(v16564)
  t962 = extract<15:8>(v16564)
  t963 = extract<63:56>(v16779)
  t964 = extract<55:48>(v16779)
  t965 = extract<47:40>(v16779)
  t966 = extract<39:32>(v16779)
  t967 = extract<31:24>(v16779)
  t968 = extract<23:16>(v16779)
  t969 = extract<15:8>(v16779)
  t970 = extract<63:56>(v18855)
  t971 = extract<55:48>(v18855)
  t972 = extract<47:40>(v18855)
  t973 = extract<39:32>(v18855)
  t974 = extract<31:24>(v18855)
  t975 = extract<23:16>(v18855)
  t976 = extract<15:8>(v18855)
  t977 = (extract<31:0>(v19244) | v16564)
  t978 = extract<63:56>(v19312)
  t979 = extract<55:48>(v19312)
  t980 = extract<47:40>(v19312)
  t981 = extract<39:32>(v19312)
  t982 = extract<31:24>(v19312)
  t983 = extract<23:16>(v19312)
  t984 = extract<15:8>(v19312)
  t985 = extract<63:56>(v20194)
  t986 = extract<55:48>(v20194)
  t987 = extract<47:40>(v20194)
  t988 = extract<39:32>(v20194)
  t989 = extract<31:24>(v20194)
  t990 = extract<23:16>(v20194)
  t991 = extract<15:8>(v20194)
  t992 = (extract<31:0>(v20340) ^ extract<31:0>(v20362))
  t993 = (0x531d69a5 * v20415)
  t994 = (extract<31:0>(v20386) ^ extract<31:0>(v20408))
  t995 = (0x1a7718b7 * v20428)
  t996 = (v20436 ^ v20423)
  t997 = ((extract<7:0>(v20441) ^ 0xf0) + 0x9c)
  t998 = zext<?>(v20507)
  t999 = extract<63:56>(v20568)
  t1000 = extract<55:48>(v20568)
  t1001 = extract<47:40>(v20568)
  t1002 = extract<39:32>(v20568)
  t1003 = extract<31:24>(v20568)
  t1004 = extract<23:16>(v20568)
  t1005 = extract<15:8>(v20568)
  t1006 = extract<63:56>(v20801)
  t1007 = extract<55:48>(v20801)
  t1008 = extract<47:40>(v20801)
  t1009 = extract<39:32>(v20801)
  t1010 = extract<31:24>(v20801)
  t1011 = extract<23:16>(v20801)
  t1012 = extract<15:8>(v20801)
  t1013 = extract<63:56>(v20836)
  t1014 = extract<55:48>(v20836)
  t1015 = extract<47:40>(v20836)
  t1016 = extract<39:32>(v20836)
  t1017 = extract<31:24>(v20836)
  t1018 = extract<23:16>(v20836)
  t1019 = extract<15:8>(v20836)
  t1020 = extract<63:56>(v20867)
  t1021 = extract<55:48>(v20867)
  t1022 = extract<47:40>(v20867)
  t1023 = extract<39:32>(v20867)
  t1024 = extract<31:24>(v20867)
  t1025 = extract<23:16>(v20867)
  t1026 = extract<15:8>(v20867)
  t1027 = extract<63:56>(v20965)
  t1028 = extract<55:48>(v20965)
  t1029 = extract<47:40>(v20965)
  t1030 = extract<39:32>(v20965)
  t1031 = extract<31:24>(v20965)
  t1032 = extract<23:16>(v20965)
  t1033 = extract<15:8>(v20965)
  t1034 = extract<63:56>(v21086)
  t1035 = extract<55:48>(v21086)
  t1036 = extract<47:40>(v21086)
  t1037 = extract<39:32>(v21086)
  t1038 = extract<31:24>(v21086)
  t1039 = extract<23:16>(v21086)
  t1040 = extract<15:8>(v21086)
  t1041 = extract<63:56>(v21562)
  t1042 = extract<55:48>(v21562)
  t1043 = extract<47:40>(v21562)
  t1044 = extract<39:32>(v21562)
  t1045 = extract<31:24>(v21562)
  t1046 = extract<23:16>(v21562)
  t1047 = extract<15:8>(v21562)
  t1048 = extract<63:56>(v21594)
  t1049 = extract<55:48>(v21594)
  t1050 = extract<47:40>(v21594)
  t1051 = extract<39:32>(v21594)
  t1052 = extract<31:24>(v21594)
  t1053 = extract<23:16>(v21594)
  t1054 = extract<15:8>(v21594)
  t1055 = extract<63:56>(v21592)
  t1056 = extract<55:48>(v21592)
  t1057 = extract<47:40>(v21592)
  t1058 = extract<39:32>(v21592)
  t1059 = extract<31:24>(v21592)
  t1060 = extract<23:16>(v21592)
  t1061 = extract<15:8>(v21592)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14021164b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142b3b4fd: mov rbp, rsp
    rbp = v2783;

    // 0x142b3b507: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142b3b512: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142b3b51b: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142b3b523: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x142b3b52b: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x142b3b55f: mov r8, rcx
    r8 = v2831;

    // 0x142b3b562: sub r8, rbx
    r8 = t1;

    // 0x142b3b572: add rax, r8
    rax = t2;

    // 0x142b3b57f: add r9, rax
    r9 = t3;

    // 0x142b3b593: setb r14b
    r14 = t4;

    // 0x142b3b5b2: sub rdx, rbx
    rdx = t5;

    // 0x142b3b5b5: sub rdx, r9
    rdx = v2970;

    // 0x142b3b5bc: add rdx, r9
    rdx = v2920;

    // 0x142b3b5d1: lea r11, [rdx + rbp]
    r11 = v2795;

    // 0x142b3b5e0: mov r13, rax
    r13 = v3015;

    // 0x142b3b5e7: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142b3b5f0: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x142b3b5f5: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x142b3b601: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x142b3b609: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x142b3b618: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x142b3b627: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142b3b633: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x142b3b642: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x142b3b660: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x142b3b66f: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x142b3b690: sub rbx, rcx
    rbx = t6;

    // 0x142b3b693: mov rdx, rbx
    rdx = v3208;

    // 0x142b3b696: sub rdx, r11
    rdx = t7;

    // 0x142b3b6a3: add r15, rdx
    r15 = t8;

    // 0x142b3b6b0: add rax, rcx
    rax = t9;

    // 0x142b3b6b3: add rax, r11
    rax = t10;

    // 0x142b3b6b6: mov r11d, r14d
    r11 = t11;

    // 0x142b3b6b9: or r11b, r13b
    r11 = t12;

    // 0x142b3b6c0: imul r15, r14
    r15 = v3228;

    // 0x142b3b6c8: mov rdx, rax
    rdx = v3246;

    // 0x142b3b6fd: lea r12, [r11 + rbx]
    r12 = t13;

    // 0x142b3b701: imul r12, r14
    r12 = v3334;

    // 0x142b3b705: lea r13, [r15 + rcx]
    r13 = t14;

    // 0x142b3b71a: mov r13, rbx
    r13 = v3208;

    // 0x142b3b71d: sub r13, r12
    r13 = t15;

    // 0x142b3b72a: add rax, r13
    rax = t16;

    // 0x142b3b72d: imul rax, r14
    rax = v3374;

    // 0x142b3b731: add r12, rcx
    r12 = t17;

    // 0x142b3b734: add r12, rax
    r12 = t18;

    // 0x142b3b752: sub rbx, rax
    rbx = t19;

    // 0x142b3b75f: add r12, rbx
    r12 = t20;

    // 0x142b3b762: add rax, rcx
    rax = t21;

    // 0x142b3b765: imul r12, r14
    r12 = v3434;

    // 0x142b3b769: add rax, r12
    rax = t22;

    // 0x142b3b784: imul r11, r14
    r11 = v3485;

    // 0x142b3b793: mov rax, rdx
    rax = v3281;

    // 0x142b3b796: shr rax, cl
    rax = t23;

    // 0x142b3b7b4: mov r14, r10
    r14 = v3475;

    // 0x142b3b7c7: mov r15, qword ptr [rbp - 0x20]
    r15 = v2868;

    // 0x142b3b7e6: sub r9, rcx
    r9 = v3616;

    // 0x142b3b7f6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2957;

    // 0x142b3b7fe: add r9, rcx
    r9 = v3592;

    // 0x142b3b83f: add rcx, r10
    rcx = v3702;

    // 0x142b3b842: lea rax, [r9 + rbp]
    rax = v2795;

    // 0x142b3b84d: mov r13, qword ptr [rbp - 0x18]
    r13 = v3015;

    // 0x142b3b866: add rax, r8
    rax = t24;

    // 0x142b3b873: add rcx, rax
    rcx = t25;

    // 0x142b3b87a: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3108;

    // 0x142b3b889: mov rax, rdi
    rax = v3788;

    // 0x142b3b88c: mov r11, rdi
    r11 = v3788;

    // 0x142b3b89e: mov r9, rax
    r9 = v3827;

    // 0x142b3b8a5: or r8, r9
    r8 = v3792;

    // 0x142b3b8a8: mov r9, rdi
    r9 = v3788;

    // 0x142b3b8d3: add r9, rax
    r9 = v3902;

    // 0x142b3b8ec: mov rdi, rax
    rdi = v3918;

    // 0x142b3b93f: mov rdi, r11
    rdi = v3801;

    // 0x142b3b942: xor r11, r8
    r11 = v4079;

    // 0x142b3b949: mov rcx, r11
    rcx = v4090;

    // 0x142b3b950: mov r10, r11
    r10 = v4090;

    // 0x142b3b964: mov rbx, rdi
    rbx = v4081;

    // 0x142b3b967: mov r12, rdi
    r12 = v4081;

    // 0x142b3b96a: xor rbx, rax
    rbx = v4119;

    // 0x142b3b971: mov rcx, rbx
    rcx = v4132;

    // 0x142b3b978: mov r9, rbx
    r9 = v4132;

    // 0x142b3b9aa: mov r10, rdi
    r10 = v4081;

    // 0x142b3b9ad: xor r10, rax
    r10 = v4200;

    // 0x142b3b9b4: mov rcx, r10
    rcx = v4211;

    // 0x142b3b9bb: mov r11, r10
    r11 = v4211;

    // 0x142b3b9e6: mov r11, rdi
    r11 = v4081;

    // 0x142b3b9e9: xor r11, r10
    r11 = v4267;

    // 0x142b3b9f0: mov rcx, r11
    rcx = v4278;

    // 0x142b3b9f7: mov rbx, r11
    rbx = v4278;

    // 0x142b3ba2a: mov r10, rdi
    r10 = v4081;

    // 0x142b3ba2d: xor r10, rax
    r10 = v4350;

    // 0x142b3ba34: mov rcx, r10
    rcx = v4361;

    // 0x142b3ba3b: mov r11, r10
    r11 = v4361;

    // 0x142b3ba61: mov r11, rcx
    r11 = v4425;

    // 0x142b3ba6e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3186;

    // 0x142b3ba72: mov r9, rdx
    r9 = v4431;

    // 0x142b3ba75: xor r9, rax
    r9 = v4429;

    // 0x142b3ba7c: mov rcx, r9
    rcx = v4442;

    // 0x142b3ba83: mov r10, r9
    r10 = v4442;

    // 0x142b3ba90: mov r14, r11
    r14 = v4471;

    // 0x142b3baab: mov r11, rdx
    r11 = v4431;

    // 0x142b3baae: xor r11, rax
    r11 = v4502;

    // 0x142b3bab5: mov rcx, r11
    rcx = v4513;

    // 0x142b3babc: mov r9, r11
    r9 = v4513;

    // 0x142b3bae7: mov r10, rdx
    r10 = v4431;

    // 0x142b3baea: xor r10, rax
    r10 = v4569;

    // 0x142b3baf1: mov rcx, r10
    rcx = v4580;

    // 0x142b3baf8: mov rbx, r10
    rbx = v4580;

    // 0x142b3bb19: mov rcx, rax
    rcx = v4629;

    // 0x142b3bb20: mov r13, rsi
    r13 = v2835;

    // 0x142b3bb2e: mov rdi, r15
    rdi = v3590;

    // 0x142b3bb41: sub r10, r8
    r10 = v4679;

    // 0x142b3bb5f: mov rbx, rdx
    rbx = v4431;

    // 0x142b3bb62: xor rbx, r11
    rbx = v4713;

    // 0x142b3bb69: mov rcx, rbx
    rcx = v4724;

    // 0x142b3bb70: mov r14, rbx
    r14 = v4724;

    // 0x142b3bba0: mov rsi, rax
    rsi = v4805;

    // 0x142b3bbb1: mov r11, rdx
    r11 = v4431;

    // 0x142b3bbb4: xor r11, rdi
    r11 = v4811;

    // 0x142b3bbbb: mov rcx, r11
    rcx = v4822;

    // 0x142b3bbc2: mov rbx, r11
    rbx = v4822;

    // 0x142b3bbe3: add r10, r8
    r10 = v4638;

    // 0x142b3bbe6: mov rax, rbx
    rax = v4880;

    // 0x142b3bbe9: sub rax, r10
    rax = v4906;

    // 0x142b3bbfd: add r9, r10
    r9 = v4898;

    // 0x142b3bc0a: mov rax, rdx
    rax = v4431;

    // 0x142b3bc0d: xor rax, r10
    rax = v4938;

    // 0x142b3bc14: mov rcx, rax
    rcx = v4949;

    // 0x142b3bc1b: mov r8, rax
    r8 = v4949;

    // 0x142b3bc32: mov r11, rdx
    r11 = v4431;

    // 0x142b3bc35: xor r11, rax
    r11 = v4985;

    // 0x142b3bc3c: mov rcx, r11
    rcx = v4996;

    // 0x142b3bc43: mov rdi, r11
    rdi = v4996;

    // 0x142b3bc65: mov r10, rdx
    r10 = v4431;

    // 0x142b3bc68: xor r10, rax
    r10 = v5047;

    // 0x142b3bc6f: mov rcx, r10
    rcx = v5058;

    // 0x142b3bc76: mov r11, r10
    r11 = v5058;

    // 0x142b3bcb5: mov r14, qword ptr [rbp - 0x10]
    r14 = v2957;

    // 0x142b3bcc6: sub r10, r9
    r10 = v5156;

    // 0x142b3bcd4: mov rax, rcx
    rax = v5089;

    // 0x142b3bce7: mov r8, rdx
    r8 = v4431;

    // 0x142b3bcea: xor r8, rax
    r8 = v5194;

    // 0x142b3bcf1: mov rcx, r8
    rcx = v5205;

    // 0x142b3bcf8: mov r11, r8
    r11 = v5205;

    // 0x142b3bcff: shr r11, cl
    r11 = v5220;

    // 0x142b3bd28: mov r8, rax
    r8 = v5286;

    // 0x142b3bd35: mov rsi, rdx
    rsi = v4431;

    // 0x142b3bd38: xor rsi, rax
    rsi = v5290;

    // 0x142b3bd3f: mov rcx, rsi
    rcx = v5301;

    // 0x142b3bd46: mov rdx, rsi
    rdx = v5301;

    // 0x142b3bd56: mov r15, r8
    r15 = v5332;

    // 0x142b3bd6e: mov rdi, rdx
    rdi = v5363;

    // 0x142b3bd71: sub rdi, r9
    rdi = v5381;

    // 0x142b3bd74: sub rdi, r10
    rdi = v5383;

    // 0x142b3bd81: mov r11, r12
    r11 = v4123;

    // 0x142b3bd84: xor r11, rax
    r11 = v5399;

    // 0x142b3bd8b: mov rcx, r11
    rcx = v5410;

    // 0x142b3bd92: mov r8, r11
    r8 = v5410;

    // 0x142b3bdba: mov r11, r12
    r11 = v4123;

    // 0x142b3bdbd: xor r11, rax
    r11 = v5460;

    // 0x142b3bdc4: mov rcx, r11
    rcx = v5471;

    // 0x142b3bdcb: mov rdi, r11
    rdi = v5471;

    // 0x142b3bde9: mov r11, r12
    r11 = v4123;

    // 0x142b3bdec: xor r11, rax
    r11 = v5518;

    // 0x142b3bdf3: mov rcx, r11
    rcx = v5529;

    // 0x142b3bdfa: mov r14, r11
    r14 = v5529;

    // 0x142b3be35: mov r8, r12
    r8 = v4123;

    // 0x142b3be38: xor r8, rax
    r8 = v5601;

    // 0x142b3be3f: mov rcx, r8
    rcx = v5612;

    // 0x142b3be46: mov r11, r8
    r11 = v5612;

    // 0x142b3be72: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3015;

    // 0x142b3be7c: add r8, r9
    r8 = v4930;

    // 0x142b3be89: sub r11, r8
    r11 = v5704;

    // 0x142b3bea3: mov r14, rcx
    r14 = v5745;

    // 0x142b3beb0: mov rbx, r12
    rbx = v4123;

    // 0x142b3beb3: xor rbx, rax
    rbx = v5749;

    // 0x142b3beba: mov rcx, rbx
    rcx = v5760;

    // 0x142b3bec1: mov r12, rbx
    r12 = v5760;

    // 0x142b3bedc: mov rax, r12
    rax = v5807;

    // 0x142b3bedf: sub rax, r9
    rax = v5825;

    // 0x142b3bee2: sub rax, r10
    rax = v5827;

    // 0x142b3bee5: sub rax, rsi
    rax = v5835;

    // 0x142b3bee8: sub rax, r11
    rax = v5843;

    // 0x142b3bef8: add r8, qword ptr [rbp - 0x88]
    r8 = v2805;

    // 0x142b3beff: add r8, r11
    r8 = v5869;

    // 0x142b3bf1a: add rax, rcx
    rax = v5887;

    // 0x142b3bf24: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3186;

    // 0x142b3bf28: mov rax, rdi
    rax = v5929;

    // 0x142b3bf2b: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2818;

    // 0x142b3bf2f: sub rax, rsi
    rax = t26;

    // 0x142b3bf32: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4851;

    // 0x142b3bf36: or rcx, qword ptr [rbp - 0x80]
    rcx = v4661;

    // 0x142b3bf45: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3067;

    // 0x142b3bf49: sub rcx, rsi
    rcx = t27;

    // 0x142b3bf4c: sub rcx, rax
    rcx = v5969;

    // 0x142b3bf4f: mov r10, qword ptr [rbp - 0x68]
    r10 = v5166;

    // 0x142b3bf57: add rcx, rax
    rcx = v5963;

    // 0x142b3bf5a: add rsi, rcx
    rsi = v5933;

    // 0x142b3bf5d: or r14, r15
    r14 = v5714;

    // 0x142b3bf60: mov rax, r14
    rax = v6007;

    // 0x142b3bf6a: mov r11, qword ptr [rbp - 0x10]
    r11 = v5332;

    // 0x142b3bf6e: or rax, r11
    rax = v6027;

    // 0x142b3bf7c: add rcx, rsi
    rcx = v5999;

    // 0x142b3bf9d: and rax, qword ptr [rbp - 0x38]
    rax = t28;

    // 0x142b3bfab: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3052;

    // 0x142b3bfaf: imul rsi, rcx
    rsi = t29;

    // 0x142b3bfb3: sub rcx, rax
    rcx = t30;

    // 0x142b3bfc6: or rdx, r11
    rdx = v6142;

    // 0x142b3bfc9: imul rdx, rcx
    rdx = v6112;

    // 0x142b3bfcd: sub rsi, rax
    rsi = t31;

    // 0x142b3bfd0: add rax, rdx
    rax = t32;

    // 0x142b3bfd3: sub rsi, rdx
    rsi = t33;

    // 0x142b3bfda: add rsi, rax
    rsi = v6168;

    // 0x142b3bfe7: mov r12, qword ptr [rbp - 0x28]
    r12 = v3173;

    // 0x142b3bffe: mov rax, rdi
    rax = v5929;

    // 0x142b3c02e: or r11, r10
    r11 = v5985;

    // 0x142b3c0c5: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3173;

    // 0x142b3c0f9: mov rax, qword ptr [rbp - 0x70]
    rax = v4642;

    // 0x142b3c14b: mov r9, qword ptr [rbp - 0x108]
    r9 = v3920;

    // 0x142b3c156: mov r15, qword ptr [rbp - 0xf8]
    r15 = v4061;

    // 0x142b3c195: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3095;

    // 0x142b3c19c: sub rdi, rdx
    rdi = t34;

    // 0x142b3c19f: add rdi, rax
    rdi = t35;

    // 0x142b3c1a2: mov r8, qword ptr [rbp - 0x90]
    r8 = v6323;

    // 0x142b3c1b7: imul rcx, rdx
    rcx = t36;

    // 0x142b3c1bb: sub rcx, rdi
    rcx = v6906;

    // 0x142b3c1be: mov r11, qword ptr [rbp - 0x98]
    r11 = v6007;

    // 0x142b3c1c9: add rcx, rdi
    rcx = v6900;

    // 0x142b3c1cc: add rcx, rdx
    rcx = v6880;

    // 0x142b3c1ea: mov rdx, rax
    rdx = v6951;

    // 0x142b3c1ed: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3108;

    // 0x142b3c1f1: sub rdx, rsi
    rdx = v6959;

    // 0x142b3c1f4: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5945;

    // 0x142b3c1ff: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3524;

    // 0x142b3c206: sub rdi, rsi
    rdi = v6977;

    // 0x142b3c209: sub rdi, rdx
    rdi = v6979;

    // 0x142b3c210: add rdi, rdx
    rdi = v6973;

    // 0x142b3c213: add rsi, rdi
    rsi = v6999;

    // 0x142b3c21d: add rdi, rsi
    rdi = v7007;

    // 0x142b3c220: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5268;

    // 0x142b3c22e: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3121;

    // 0x142b3c235: mov r8, qword ptr [rbp - 0x50]
    r8 = v3186;

    // 0x142b3c239: sub rsi, r8
    rsi = v7044;

    // 0x142b3c249: mov r9, qword ptr [rbp - 0x38]
    r9 = v6129;

    // 0x142b3c254: or rdx, r11
    rdx = v7081;

    // 0x142b3c257: imul rdx, rsi
    rdx = v7048;

    // 0x142b3c25b: add rdx, r8
    rdx = v7090;

    // 0x142b3c25e: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3134;

    // 0x142b3c265: xor rax, rsi
    rax = t37;

    // 0x142b3c268: sub rsi, rax
    rsi = t38;

    // 0x142b3c275: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4787;

    // 0x142b3c283: mov r12, qword ptr [rbp - 0x128]
    r12 = v2673;

    // 0x142b3c28a: mov r14, qword ptr [rbp - 0xa8]
    r14 = v5910;

    // 0x142b3c295: mov r9, qword ptr [rbp - 0x58]
    r9 = v6059;

    // 0x142b3c29e: mov r9, qword ptr [rbp - 0x40]
    r9 = v6188;

    // 0x142b3c2bf: setne cl
    rcx = t39;

    // 0x142b3c2c2: or cl, bl
    rcx = t39;

    // 0x142b3c2c4: and cl, r8b
    rcx = t39;

    // 0x142b3c2c7: mov r9, qword ptr [rbp - 0x68]
    r9 = v5166;

    // 0x142b3c2cb: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6029;

    // 0x142b3c2cf: or rdx, r9
    rdx = v7229;

    // 0x142b3c2d5: or rdx, rcx
    rdx = v7240;

    // 0x142b3c2d8: imul rdx, rsi
    rdx = v7111;

    // 0x142b3c2dc: add rdx, rax
    rdx = t40;

    // 0x142b3c2f1: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3147;

    // 0x142b3c300: add rcx, rdx
    rcx = v7274;

    // 0x142b3c30b: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3160;

    // 0x142b3c312: sub rax, rcx
    rax = t41;

    // 0x142b3c319: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3598;

    // 0x142b3c320: sub rdx, rcx
    rdx = t42;

    // 0x142b3c323: sub rdx, rax
    rdx = v7319;

    // 0x142b3c330: add rdx, rsi
    rdx = t43;

    // 0x142b3c337: add rdx, rax
    rdx = v7313;

    // 0x142b3c344: imul rax, rcx
    rax = t44;

    // 0x142b3c348: add rcx, rdx
    rcx = v7303;

    // 0x142b3c34b: sub rax, rdx
    rax = v7359;

    // 0x142b3c351: mov rsi, rdx
    rsi = v7379;

    // 0x142b3c354: mov r10, qword ptr [rbp - 0x10]
    r10 = v5332;

    // 0x142b3c35c: add rcx, rsi
    rcx = v7363;

    // 0x142b3c35f: sub rax, rsi
    rax = v7371;

    // 0x142b3c362: sub rdx, rsi
    rdx = v7379;

    // 0x142b3c365: mov r11, qword ptr [rbp - 0xb0]
    r11 = v5714;

    // 0x142b3c370: add rcx, rax
    rcx = v7395;

    // 0x142b3c373: sub rdx, rax
    rdx = v7411;

    // 0x142b3c376: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v5789;

    // 0x142b3c381: add rdx, rcx
    rdx = v7425;

    // 0x142b3c39d: mov r8, qword ptr [rbp - 0x20]
    r8 = v4851;

    // 0x142b3c3a5: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2805;

    // 0x142b3c3ac: lea rcx, [rdi + rax]
    rcx = v7482;

    // 0x142b3c3c1: add rax, rdx
    rax = v7496;

    // 0x142b3c3ce: sub rsi, rax
    rsi = v7508;

    // 0x142b3c3d1: mov r15, qword ptr [rbp - 0x18]
    r15 = v5807;

    // 0x142b3c3d5: sub r15, rax
    r15 = v7518;

    // 0x142b3c3dc: sub r15, rsi
    r15 = v7520;

    // 0x142b3c3ec: add rdx, rcx
    rdx = v7484;

    // 0x142b3c3ef: add rdx, rsi
    rdx = v7550;

    // 0x142b3c403: add rcx, rax
    rcx = v7568;

    // 0x142b3c446: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4471;

    // 0x142b3c469: add rcx, rdx
    rcx = v7655;

    // 0x142b3c471: sub rdx, rcx
    rdx = v7651;

    // 0x142b3c47e: add rsi, rdx
    rsi = v7677;

    // 0x142b3c485: sub rdx, rsi
    rdx = v7669;

    // 0x142b3c492: add rdi, rdx
    rdi = v7699;

    // 0x142b3c499: sub rdx, rdi
    rdx = v7691;

    // 0x142b3c4a6: add r8, rdx
    r8 = v7721;

    // 0x142b3c4ad: sub rdx, r8
    rdx = v7713;

    // 0x142b3c4ba: add r9, rdx
    r9 = v7743;

    // 0x142b3c4c1: sub rdx, r9
    rdx = v7735;

    // 0x142b3c4ce: add r10, rdx
    r10 = v7765;

    // 0x142b3c4d5: add rax, qword ptr [rbp - 0x150]
    rax = v3082;

    // 0x142b3c4dc: add rax, rcx
    rax = v7779;

    // 0x142b3c4df: add rax, rsi
    rax = v7787;

    // 0x142b3c4e2: add rax, rdi
    rax = v7795;

    // 0x142b3c4e5: add rax, r8
    rax = v7803;

    // 0x142b3c4e8: add rax, r9
    rax = v7811;

    // 0x142b3c4eb: add rax, r10
    rax = v7819;

    // 0x142b3c505: pop rbp
    rbp = v2057;

    // 0x1418b7a8b: mov rbp, rsp
    rbp = v7866;

    // 0x1418b7a95: mov rcx, qword ptr [r12 + 0x100]
    rcx = v7253;

    // 0x1418b7aa4: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x1418b7aac: mov r13, qword ptr [r12 + 0x198]
    r13 = v7580;

    // 0x1418b7abe: imul rax, rcx
    rax = t45;

    // 0x1418b7ac2: mov r9, rax
    r9 = v7907;

    // 0x1418b7ad6: mov rax, rcx
    rax = v7888;

    // 0x1418b7ad9: imul rax, rdx
    rax = t46;

    // 0x1418b7ae4: add rax, r8
    rax = t47;

    // 0x1418b7b0a: mov rsi, rdx
    rsi = v7973;

    // 0x1418b7b39: mov rbx, rsi
    rbx = v7975;

    // 0x1418b7b43: imul rcx, rax
    rcx = v7934;

    // 0x1418b7b54: mov rax, rdi
    rax = v7901;

    // 0x1418b7b57: sub rax, r8
    rax = t48;

    // 0x1418b7b5e: lea rsi, [rax + rdx]
    rsi = t49;

    // 0x1418b7b6c: add rax, rsi
    rax = t50;

    // 0x1418b7b6f: mov r14, rax
    r14 = v8083;

    // 0x1418b7b7d: sub rsi, rdi
    rsi = t51;

    // 0x1418b7b84: sub rsi, rdx
    rsi = t52;

    // 0x1418b7ba5: mov r10, r11
    r10 = v8155;

    // 0x1418b7ba8: sub r10, rdi
    r10 = t53;

    // 0x1418b7bab: mov rax, rdi
    rax = v7901;

    // 0x1418b7bb2: add r10, qword ptr [r12 + 0x158]
    r10 = t54;

    // 0x1418b7bcb: add rdi, rsi
    rdi = t55;

    // 0x1418b7bce: mov rsi, qword ptr [r12]
    rsi = v7141;

    // 0x1418b7bd9: mov rsi, qword ptr [r12 + 8]
    rsi = v7154;

    // 0x1418b7bee: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1418b7bfa: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1418b7c09: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1418b7c15: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1418b7c24: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v7027;

    // 0x1418b7c33: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v7094;

    // 0x1418b7c42: mov rsi, qword ptr [r12 + 0x128]
    rsi = v7284;

    // 0x1418b7c51: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1418b7c60: mov rsi, qword ptr [r12 + 0x170]
    rsi = v7447;

    // 0x1418b7c6f: mov r15, qword ptr [r12 + 0x30]
    r15 = v7167;

    // 0x1418b7c74: mov r10, qword ptr [r12 + 0xe8]
    r10 = v6932;

    // 0x1418b7c85: mov rcx, r14
    rcx = v8091;

    // 0x1418b7c8c: mov r8, qword ptr [rcx + r8]
    r8 = v2805;

    // 0x1418b7c9a: mov r9, r8
    r9 = v8394;

    // 0x1418b7ca4: mov rcx, r9
    rcx = v8407;

    // 0x1418b7cab: mov rdx, r9
    rdx = v8407;

    // 0x1418b7cc2: mov rbx, r8
    rbx = v8394;

    // 0x1418b7ccc: mov rcx, rbx
    rcx = v8454;

    // 0x1418b7cd3: mov r14, rbx
    r14 = v8454;

    // 0x1418b7d0d: add r15, rcx
    r15 = t56;

    // 0x1418b7d17: add r10, rcx
    r10 = t57;

    // 0x1418b7d21: neg rax
    rax = t58;

    // 0x1418b7d4f: mov rbx, r8
    rbx = v8394;

    // 0x1418b7d59: mov rcx, rbx
    rcx = v8644;

    // 0x1418b7d60: mov r14, rbx
    r14 = v8644;

    // 0x1418b7da6: mov rcx, r8
    rcx = v8739;

    // 0x1418b7dad: mov rbx, r8
    rbx = v8739;

    // 0x1418b7de6: add rdi, qword ptr [rbp - 0x30]
    rdi = v8083;

    // 0x1418b7df6: mov r14, qword ptr [rdi + rdx]
    r14 = v2805;

    // 0x1418b7e0d: mov rcx, r14
    rcx = v8834;

    // 0x1418b7e2c: mov rdi, r14
    rdi = v8834;

    // 0x1418b7e64: add rbx, rax
    rbx = v8977;

    // 0x1418b7e67: mov r15, qword ptr [rbp - 0x20]
    r15 = v8106;

    // 0x1418b7e6b: add r11, r15
    r11 = t59;

    // 0x1418b7e72: mov rax, qword ptr [rbp - 0x80]
    rax = v8135;

    // 0x1418b7e76: mov rsi, qword ptr [rbp - 0x38]
    rsi = v8060;

    // 0x1418b7e7a: lea rdx, [rsi + rax]
    rdx = t60;

    // 0x1418b7e88: add rdx, rax
    rdx = t61;

    // 0x1418b7e8b: add rdx, r11
    rdx = v9019;

    // 0x1418b7e8e: mov r9, rdx
    r9 = v9027;

    // 0x1418b7e9e: mov rdx, r15
    rdx = v8997;

    // 0x1418b7ea1: sub rdx, rax
    rdx = t62;

    // 0x1418b7eae: add r15, rdx
    r15 = t63;

    // 0x1418b7eb1: add rax, rsi
    rax = t64;

    // 0x1418b7eb4: mov r11, rsi
    r11 = v9013;

    // 0x1418b7ec1: add rdx, rax
    rdx = t65;

    // 0x1418b7ec8: add rdx, r15
    rdx = v9078;

    // 0x1418b7ecb: mov r8, rdx
    r8 = v9090;

    // 0x1418b7ed7: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7975;

    // 0x1418b7ef5: mov r8, rsi
    r8 = v9104;

    // 0x1418b7f0d: mov rax, rcx
    rax = v9168;

    // 0x1418b7f7a: mov rax, r12
    rax = v9335;

    // 0x1418b7f8e: add rax, rdx
    rax = v9349;

    // 0x1418b7f91: mov rsi, rax
    rsi = v9361;

    // 0x1418b7fa1: mov r9, qword ptr [rbp - 0x20]
    r9 = v8106;

    // 0x1418b7fa5: mov rcx, r9
    rcx = v9380;

    // 0x1418b7fa8: sub rcx, rax
    rcx = t66;

    // 0x1418b7fb5: add rdx, rcx
    rdx = t67;

    // 0x1418b7fb8: add rax, r11
    rax = t68;

    // 0x1418b7fc5: add rcx, rax
    rcx = t69;

    // 0x1418b7fd3: add rcx, rdx
    rcx = v9412;

    // 0x1418b7fd6: mov rdi, rcx
    rdi = v9435;

    // 0x1418b7fe6: mov rdx, r9
    rdx = v9380;

    // 0x1418b7fe9: sub rdx, rax
    rdx = t70;

    // 0x1418b7ff6: add rcx, rdx
    rcx = t71;

    // 0x1418b7ff9: add rax, r11
    rax = t72;

    // 0x1418b8006: add rdx, rax
    rdx = t73;

    // 0x1418b800d: add rdx, rcx
    rdx = v9484;

    // 0x1418b8063: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7901;

    // 0x1418b8067: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8280;

    // 0x1418b806b: sub rdx, rcx
    rdx = t74;

    // 0x1418b8075: add rax, rdx
    rax = t75;

    // 0x1418b8078: sub rax, r9
    rax = t76;

    // 0x1418b8085: add r11, rax
    r11 = t77;

    // 0x1418b8098: mov r8, r12
    r8 = v9666;

    // 0x1418b809e: mov r10, rax
    r10 = v9659;

    // 0x1418b80b2: mov rsi, qword ptr [rbp - 0x50]
    rsi = v8375;

    // 0x1418b80b6: mov rdx, rsi
    rdx = v9699;

    // 0x1418b80c0: mov rcx, rdx
    rcx = v9710;

    // 0x1418b80c7: mov rax, rdx
    rax = v9710;

    // 0x1418b80ef: mov r15, rsi
    r15 = v9699;

    // 0x1418b80f2: mov r13, rsi
    r13 = v9699;

    // 0x1418b80fc: mov rcx, r15
    rcx = v9773;

    // 0x1418b8103: mov rsi, r15
    rsi = v9773;

    // 0x1418b8114: imul r11, rdi
    r11 = v9649;

    // 0x1418b811b: mov r8, rsi
    r8 = v9809;

    // 0x1418b8140: mov rax, r13
    rax = v9764;

    // 0x1418b814a: mov rcx, rax
    rcx = v9860;

    // 0x1418b8151: mov rdx, rax
    rdx = v9860;

    // 0x1418b8198: mov rdx, r13
    rdx = v9764;

    // 0x1418b81a2: mov rcx, rdx
    rcx = v9963;

    // 0x1418b81a9: mov rsi, rdx
    rsi = v9963;

    // 0x1418b81de: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v9110;

    // 0x1418b81f8: add r11, r9
    r11 = t78;

    // 0x1418b81fb: mov rax, r10
    rax = v9684;

    // 0x1418b81fe: sub rax, r11
    rax = t79;

    // 0x1418b820b: add rcx, rax
    rcx = t80;

    // 0x1418b8218: add rcx, r14
    rcx = v10078;

    // 0x1418b8225: mov r13, qword ptr [rbp - 0x128]
    r13 = v7903;

    // 0x1418b8236: mov rdx, r12
    rdx = v9666;

    // 0x1418b8249: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v8809;

    // 0x1418b8254: mov rdx, rdi
    rdx = v10111;

    // 0x1418b8257: sub rdx, r11
    rdx = t81;

    // 0x1418b825a: add rdx, rsi
    rdx = v10157;

    // 0x1418b825d: mov r15, qword ptr [rbp - 0x40]
    r15 = v7994;

    // 0x1418b8265: sub rdx, rcx
    rdx = v10165;

    // 0x1418b8272: add rsi, rdx
    rsi = t82;

    // 0x1418b8275: add r11, qword ptr [rbp - 0x18]
    r11 = t83;

    // 0x1418b8279: add r11, rcx
    r11 = v10197;

    // 0x1418b827c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7975;

    // 0x1418b8284: add r11, rsi
    r11 = v10205;

    // 0x1418b82af: mov r10, rdx
    r10 = v10257;

    // 0x1418b82d3: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8577;

    // 0x1418b82d7: sub rsi, r14
    rsi = t84;

    // 0x1418b82e7: add rdx, rsi
    rdx = t85;

    // 0x1418b82ea: mov rax, qword ptr [rbp - 0x90]
    rax = v9575;

    // 0x1418b82f1: imul rdx, rax
    rdx = v10316;

    // 0x1418b8309: add r14, rdx
    r14 = t86;

    // 0x1418b830c: sub r9, r14
    r9 = t87;

    // 0x1418b832c: add rcx, r9
    rcx = t88;

    // 0x1418b832f: add rsi, r10
    rsi = t89;

    // 0x1418b8332: sub rsi, rdx
    rsi = t90;

    // 0x1418b8339: sub rsi, rcx
    rsi = v10419;

    // 0x1418b8346: add rdx, rsi
    rdx = t91;

    // 0x1418b8349: add r14, qword ptr [rbp - 0x28]
    r14 = t92;

    // 0x1418b834d: add r14, rcx
    r14 = v10449;

    // 0x1418b835a: add rcx, r14
    rcx = t93;

    // 0x1418b835d: mov r14, rdi
    r14 = v10213;

    // 0x1418b8364: add rcx, rdx
    rcx = v10467;

    // 0x1418b837b: add rcx, qword ptr [rbp - 0xe8]
    rcx = t94;

    // 0x1418b838f: sub rcx, rdx
    rcx = t95;

    // 0x1418b839c: add r10, rcx
    r10 = t96;

    // 0x1418b83ac: mov rsi, r12
    rsi = v9666;

    // 0x1418b83c3: imul r10, rax
    r10 = v10536;

    // 0x1418b83c7: mov rdi, rax
    rdi = v10324;

    // 0x1418b83ca: add r10, rdx
    r10 = t97;

    // 0x1418b83cd: sub rcx, r10
    rcx = t98;

    // 0x1418b83da: add rax, rcx
    rax = t99;

    // 0x1418b83dd: add rax, r9
    rax = v10601;

    // 0x1418b8401: sub rcx, r10
    rcx = t100;

    // 0x1418b8404: add rcx, rdx
    rcx = v10648;

    // 0x1418b840b: sub rcx, rax
    rcx = v10656;

    // 0x1418b8418: add r9, rcx
    r9 = t101;

    // 0x1418b841b: add r10, qword ptr [rbp - 0x18]
    r10 = t102;

    // 0x1418b841f: add r10, rax
    r10 = v10686;

    // 0x1418b8426: mov r12, r14
    r12 = v10475;

    // 0x1418b8429: mov r8, qword ptr [rbp - 0x130]
    r8 = v8306;

    // 0x1418b8430: mov rsi, r8
    rsi = v10708;

    // 0x1418b8441: mov rax, rsi
    rax = v10712;

    // 0x1418b8447: mov rcx, rax
    rcx = v10723;

    // 0x1418b844a: add r10, r9
    r10 = v10694;

    // 0x1418b8463: mov rdx, r8
    rdx = v10708;

    // 0x1418b8473: mov r14, r8
    r14 = v10708;

    // 0x1418b8486: add rax, rcx
    rax = v10728;

    // 0x1418b848b: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v9125;

    // 0x1418b84b2: add rsi, rsi
    rsi = v10835;

    // 0x1418b84bf: lea rcx, [rax + r10]
    rcx = v10850;

    // 0x1418b84c3: mov rbx, rcx
    rbx = v10852;

    // 0x1418b84c6: sub rcx, rsi
    rcx = v10852;

    // 0x1418b84cc: mov rsi, rax
    rsi = v10806;

    // 0x1418b851d: mov r9, rdi
    r9 = v10581;

    // 0x1418b8520: imul rax, rdi
    rax = v10992;

    // 0x1418b8531: mov rdx, qword ptr [rbp - 0x108]
    rdx = v8293;

    // 0x1418b853b: mov rdi, rsi
    rdi = v10964;

    // 0x1418b8572: add rax, rsi
    rax = v11097;

    // 0x1418b8575: sub rcx, rsi
    rcx = v11081;

    // 0x1418b8589: add rdx, rax
    rdx = v11101;

    // 0x1418b859d: mov rdx, r14
    rdx = v10789;

    // 0x1418b85a0: xor rdx, rax
    rdx = v11150;

    // 0x1418b85a7: mov rcx, rdx
    rcx = v11161;

    // 0x1418b85ae: mov rsi, rdx
    rsi = v11161;

    // 0x1418b85c5: mov r10, r14
    r10 = v10789;

    // 0x1418b85c8: mov r12, r14
    r12 = v10789;

    // 0x1418b85cb: xor r10, rdi
    r10 = v11197;

    // 0x1418b85d2: mov rcx, r10
    rcx = v11210;

    // 0x1418b85d9: mov rdx, r10
    rdx = v11210;

    // 0x1418b85fb: mov r10, r14
    r10 = v10789;

    // 0x1418b85fe: xor r10, rdi
    r10 = v11261;

    // 0x1418b8605: mov rcx, r10
    rcx = v11272;

    // 0x1418b860c: mov rbx, r10
    rbx = v11272;

    // 0x1418b8644: mov r10, r14
    r10 = v10789;

    // 0x1418b8647: xor r10, rsi
    r10 = v11338;

    // 0x1418b864e: mov rcx, r10
    rcx = v11349;

    // 0x1418b8655: mov rbx, r10
    rbx = v11349;

    // 0x1418b867b: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9504;

    // 0x1418b8691: mov rbx, r14
    rbx = v10789;

    // 0x1418b8694: xor rbx, r10
    rbx = v11425;

    // 0x1418b869b: mov rcx, rbx
    rcx = v11436;

    // 0x1418b86a2: mov r14, rbx
    r14 = v11436;

    // 0x1418b86ac: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9519;

    // 0x1418b86b4: mov r11, r8
    r11 = v10824;

    // 0x1418b86d3: mov r8, rdx
    r8 = v11515;

    // 0x1418b86e0: mov r10, r12
    r10 = v11201;

    // 0x1418b86e3: xor r10, rdi
    r10 = v11519;

    // 0x1418b86ea: mov rcx, r10
    rcx = v11530;

    // 0x1418b86f1: mov rdx, r10
    rdx = v11530;

    // 0x1418b8713: mov rdi, r12
    rdi = v11201;

    // 0x1418b8716: xor rdi, rsi
    rdi = v11588;

    // 0x1418b871d: mov rcx, rdi
    rcx = v11599;

    // 0x1418b8724: mov r10, rdi
    r10 = v11599;

    // 0x1418b874f: mov rbx, r12
    rbx = v11201;

    // 0x1418b8752: xor rbx, r10
    rbx = v11655;

    // 0x1418b8759: mov rcx, rbx
    rcx = v11666;

    // 0x1418b8760: mov rdi, rbx
    rdi = v11666;

    // 0x1418b877e: mov rbx, r12
    rbx = v11201;

    // 0x1418b8781: xor rbx, r10
    rbx = v11713;

    // 0x1418b8788: mov rcx, rbx
    rcx = v11724;

    // 0x1418b878f: mov r14, rbx
    r14 = v11724;

    // 0x1418b87c4: mov r15, r13
    r15 = v10109;

    // 0x1418b87e4: sub rsi, rax
    rsi = v11835;

    // 0x1418b87e7: imul rsi, r8
    rsi = v11837;

    // 0x1418b87f1: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9534;

    // 0x1418b87f5: mov rcx, qword ptr [rcx + r11]
    rcx = v11421;

    // 0x1418b880e: mov r10, r12
    r10 = v11201;

    // 0x1418b8811: xor r10, rdi
    r10 = v11880;

    // 0x1418b8818: mov rcx, r10
    rcx = v11891;

    // 0x1418b881f: mov rbx, r10
    rbx = v11891;

    // 0x1418b8826: shr rbx, cl
    rbx = v11906;

    // 0x1418b8833: mov r14, qword ptr [rbp - 0xa0]
    r14 = v10481;

    // 0x1418b883a: mov r11, qword ptr [rbp - 0x98]
    r11 = v10219;

    // 0x1418b8856: add rsi, rax
    rsi = v11845;

    // 0x1418b886d: add rax, rsi
    rax = v11973;

    // 0x1418b887a: mov r8, qword ptr [rbp - 0x50]
    r8 = v8375;

    // 0x1418b887e: mov rdi, r8
    rdi = v12013;

    // 0x1418b8888: mov rcx, rdi
    rcx = v12024;

    // 0x1418b888f: mov rsi, rdi
    rsi = v12024;

    // 0x1418b88a6: mov r10, r8
    r10 = v12013;

    // 0x1418b88b0: mov rcx, r10
    rcx = v12071;

    // 0x1418b88b7: mov r11, r10
    r11 = v12071;

    // 0x1418b88cc: mov r9, qword ptr [rbp - 0x40]
    r9 = v7994;

    // 0x1418b8914: mov r11, r8
    r11 = v12013;

    // 0x1418b891e: mov rcx, r11
    rcx = v12200;

    // 0x1418b8925: mov rbx, r11
    rbx = v12200;

    // 0x1418b8946: mov r14, rcx
    r14 = v12249;

    // 0x1418b895a: mov r11, r8
    r11 = v12013;

    // 0x1418b8964: mov rcx, r11
    rcx = v12280;

    // 0x1418b896b: mov rbx, r11
    rbx = v12280;

    // 0x1418b899f: mov rcx, r9
    rcx = v12115;

    // 0x1418b89ad: mov r9, rsi
    r9 = v12386;

    // 0x1418b89ba: mov rdi, r8
    rdi = v12013;

    // 0x1418b89c4: mov rcx, rdi
    rcx = v12406;

    // 0x1418b89cb: mov r8, rdi
    r8 = v12406;

    // 0x1418b89ea: mov rcx, r8
    rcx = v12446;

    // 0x1418b89f0: sub rcx, rdx
    rcx = v12466;

    // 0x1418b8a0a: mov rdi, qword ptr [rbp - 0x68]
    rdi = v8241;

    // 0x1418b8a0e: mov rbx, rdi
    rbx = v12494;

    // 0x1418b8a18: mov rcx, rbx
    rcx = v12505;

    // 0x1418b8a1f: mov r11, rbx
    r11 = v12505;

    // 0x1418b8a33: mov r12, rdi
    r12 = v12494;

    // 0x1418b8a36: mov r13, rdi
    r13 = v12494;

    // 0x1418b8a40: mov rcx, r12
    rcx = v12547;

    // 0x1418b8a47: mov rdi, r12
    rdi = v12547;

    // 0x1418b8a79: mov rbx, r13
    rbx = v12538;

    // 0x1418b8a83: mov rcx, rbx
    rcx = v12625;

    // 0x1418b8a8a: mov r14, rbx
    r14 = v12625;

    // 0x1418b8ab5: mov r14, r13
    r14 = v12538;

    // 0x1418b8abf: mov rcx, r14
    rcx = v12692;

    // 0x1418b8ac6: mov r12, r14
    r12 = v12692;

    // 0x1418b8aee: mov r13, r9
    r13 = v12393;

    // 0x1418b8af1: mov r9, qword ptr [rbp - 0x10]
    r9 = v7975;

    // 0x1418b8af8: mov r10, r15
    r10 = v11800;

    // 0x1418b8b02: add rdi, rax
    rdi = v12003;

    // 0x1418b8b42: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v8394;

    // 0x1418b8b50: mov rcx, rbx
    rcx = v12854;

    // 0x1418b8b57: mov r9, rbx
    r9 = v12854;

    // 0x1418b8b76: mov rcx, r9
    rcx = v12894;

    // 0x1418b8b7c: sub rcx, rdx
    rcx = v12914;

    // 0x1418b8b7f: sub rcx, rsi
    rcx = v12922;

    // 0x1418b8b82: sub rcx, r8
    rcx = v12930;

    // 0x1418b8b99: add rdi, r8
    rdi = v12956;

    // 0x1418b8bad: add rcx, rax
    rcx = v12974;

    // 0x1418b8bc4: mov r12, qword ptr [rbp - 0x48]
    r12 = v8577;

    // 0x1418b8bc8: sub r12, rax
    r12 = t103;

    // 0x1418b8bd5: mov r14, qword ptr [rbp - 0xf0]
    r14 = v8228;

    // 0x1418b8bdc: add rcx, r14
    rcx = t104;

    // 0x1418b8bdf: add rcx, r12
    rcx = t105;

    // 0x1418b8be2: mov rsi, qword ptr [rbp - 0x30]
    rsi = v11937;

    // 0x1418b8be6: or rsi, qword ptr [rbp - 0x38]
    rsi = v11817;

    // 0x1418b8bf1: mov rdi, rsi
    rdi = v13046;

    // 0x1418b8bf4: or rdi, qword ptr [rbp - 0x20]
    rdi = v13064;

    // 0x1418b8bfc: imul rdi, rcx
    rdi = v13036;

    // 0x1418b8c10: sub rsi, rdi
    rsi = t106;

    // 0x1418b8c1d: add r8, rsi
    r8 = t107;

    // 0x1418b8c20: mov r9, qword ptr [rbp - 0x18]
    r9 = v12136;

    // 0x1418b8c28: lea rsi, [rdi + r8]
    rsi = v13084;

    // 0x1418b8c2c: sub rcx, rsi
    rcx = t108;

    // 0x1418b8c2f: mov rdx, r13
    rdx = v12759;

    // 0x1418b8c43: mov r13, r10
    r13 = v12765;

    // 0x1418b8c46: add r11, r12
    r11 = t109;

    // 0x1418b8c49: sub r11, rdi
    r11 = t110;

    // 0x1418b8c4c: sub r11, r8
    r11 = v13164;

    // 0x1418b8c4f: sub r11, rcx
    r11 = v13172;

    // 0x1418b8c5c: add rbx, r11
    rbx = t111;

    // 0x1418b8c69: imul r11, r14
    r11 = t112;

    // 0x1418b8c6d: add r11, r12
    r11 = t113;

    // 0x1418b8c70: sub r11, rdi
    r11 = t114;

    // 0x1418b8c73: sub r11, r8
    r11 = v13212;

    // 0x1418b8c76: mov r10, qword ptr [rbp - 0x40]
    r10 = v12794;

    // 0x1418b8c7e: sub r11, rcx
    r11 = v13220;

    // 0x1418b8c81: sub r11, rbx
    r11 = v13234;

    // 0x1418b8c8e: add r11, rdi
    r11 = t115;

    // 0x1418b8c91: mov r12, qword ptr [rbp - 0x28]
    r12 = v7901;

    // 0x1418b8c95: add rax, r12
    rax = t116;

    // 0x1418b8c98: add rax, rsi
    rax = t117;

    // 0x1418b8c9b: add rax, rcx
    rax = v13270;

    // 0x1418b8c9e: add rax, rbx
    rax = v13278;

    // 0x1418b8cab: add rcx, rax
    rcx = t118;

    // 0x1418b8cae: mov rbx, r15
    rbx = v12836;

    // 0x1418b8cb5: add rcx, r11
    rcx = v13296;

    // 0x1418b8ce3: mov r11, qword ptr [rbp - 0xf8]
    r11 = v8500;

    // 0x1418b8ced: mov rdi, rcx
    rdi = v13352;

    // 0x1418b8cf7: mov r8, qword ptr [rbp - 0x10]
    r8 = v13066;

    // 0x1418b8cfb: mov rsi, qword ptr [rbp - 0x100]
    rsi = v8539;

    // 0x1418b8d02: imul r8, rsi
    r8 = v13383;

    // 0x1418b8d06: mov rcx, r11
    rcx = v13373;

    // 0x1418b8d09: sub rcx, r8
    rcx = t119;

    // 0x1418b8d0c: add rax, rcx
    rax = t120;

    // 0x1418b8d13: add r8, rax
    r8 = v13385;

    // 0x1418b8d16: mov r14, qword ptr [rbp - 0x158]
    r14 = v10111;

    // 0x1418b8d1d: add r14, r12
    r14 = t121;

    // 0x1418b8d20: add rcx, r14
    rcx = t122;

    // 0x1418b8d23: sub rcx, rax
    rcx = v13429;

    // 0x1418b8d26: sub rsi, r8
    rsi = t123;

    // 0x1418b8d29: mov rax, rdx
    rax = v13139;

    // 0x1418b8d2c: mov r12, rdx
    r12 = v13139;

    // 0x1418b8d33: sub rcx, rax
    rcx = v13437;

    // 0x1418b8d40: add rdx, rcx
    rdx = t124;

    // 0x1418b8d43: sub rsi, rax
    rsi = v13445;

    // 0x1418b8d46: add r8, rdi
    r8 = t125;

    // 0x1418b8d49: add r8, rax
    r8 = v13487;

    // 0x1418b8d50: sub rsi, rdx
    rsi = v13479;

    // 0x1418b8d53: add r8, rdx
    r8 = v13495;

    // 0x1418b8d5a: add r8, rsi
    r8 = v13515;

    // 0x1418b8d66: mov rcx, qword ptr [rbp - 0x90]
    rcx = v12329;

    // 0x1418b8d77: mov r9, qword ptr [rbp - 0xa0]
    r9 = v12176;

    // 0x1418b8d92: mov r13, r10
    r13 = v13228;

    // 0x1418b8da3: or r9, r15
    r9 = v12836;

    // 0x1418b8da9: or r9, rax
    r9 = v13632;

    // 0x1418b8db6: imul rax, r9
    rax = v13641;

    // 0x1418b8dc7: imul rcx, qword ptr [rbp - 0x68]
    rcx = v8241;

    // 0x1418b8dda: mov r8, qword ptr [rbp - 0x50]
    r8 = v8375;

    // 0x1418b8dde: mov rsi, r8
    rsi = v13674;

    // 0x1418b8de8: mov rcx, rsi
    rcx = v13685;

    // 0x1418b8def: mov rdi, rsi
    rdi = v13685;

    // 0x1418b8e11: mov rcx, r8
    rcx = v13734;

    // 0x1418b8e18: mov rax, r8
    rax = v13734;

    // 0x1418b8e5f: add rcx, qword ptr [rbp - 0x188]
    rcx = t126;

    // 0x1418b8e66: add rcx, rdi
    rcx = t127;

    // 0x1418b8e76: imul rcx, r9
    rcx = v13812;

    // 0x1418b8e7a: add rdx, rcx
    rdx = t128;

    // 0x1418b8e81: mov rdi, qword ptr [rbp - 0x190]
    rdi = v8267;

    // 0x1418b8e88: mov r15, qword ptr [rbp - 0x150]
    r15 = v10973;

    // 0x1418b8e8f: sub r15, rdi
    r15 = t129;

    // 0x1418b8e92: imul r15, qword ptr [rbp - 0xc0]
    r15 = v13857;

    // 0x1418b8e9a: mov rdx, r12
    rdx = v13455;

    // 0x1418b8ea1: mov rcx, r12
    rcx = v13455;

    // 0x1418b8ea4: mov r8, qword ptr [rbp - 0x18]
    r8 = v12136;

    // 0x1418b8ea8: or rcx, r8
    rcx = v13884;

    // 0x1418b8eb5: imul r10, rdi
    r10 = t130;

    // 0x1418b8eb9: sub r10, r15
    r10 = t131;

    // 0x1418b8ec0: lea rcx, [r15 + rdi]
    rcx = t132;

    // 0x1418b8ec4: add r15, r10
    r15 = v13865;

    // 0x1418b8ec7: neg r15
    r15 = t133;

    // 0x1418b8eca: mov rsi, r15
    rsi = v13921;

    // 0x1418b8ecd: sub rsi, rdi
    rsi = t134;

    // 0x1418b8eda: add rdi, r14
    rdi = t135;

    // 0x1418b8edd: add rdi, rsi
    rdi = t136;

    // 0x1418b8ee0: add r10, rcx
    r10 = v13911;

    // 0x1418b8ee3: mov r14, r13
    r14 = v13600;

    // 0x1418b8eea: sub r15, rdi
    r15 = v13921;

    // 0x1418b8eed: add r10, rdi
    r10 = v13957;

    // 0x1418b8ef8: add r10, r15
    r10 = v13979;

    // 0x1418b8efb: mov rsi, qword ptr [rbp - 0x170]
    rsi = v9659;

    // 0x1418b8f02: add rsi, qword ptr [rbp - 0x28]
    rsi = t137;

    // 0x1418b8f10: add rcx, rsi
    rcx = t138;

    // 0x1418b8f13: mov r13, qword ptr [rbp - 0x10]
    r13 = v13066;

    // 0x1418b8f17: mov rsi, r13
    rsi = v14030;

    // 0x1418b8f1a: mov r15, qword ptr [rbp - 0x178]
    r15 = v8558;

    // 0x1418b8f21: imul rsi, r15
    rsi = v14034;

    // 0x1418b8f25: sub r11, rsi
    r11 = t139;

    // 0x1418b8f28: add rcx, r11
    rcx = t140;

    // 0x1418b8f58: sub r11, rsi
    r11 = t141;

    // 0x1418b8f5b: lea r12, [rsi + rcx]
    r12 = v14036;

    // 0x1418b8f5f: sub r11, rcx
    r11 = v14094;

    // 0x1418b8f62: mov rsi, r15
    rsi = v14034;

    // 0x1418b8f65: sub rsi, r12
    rsi = t142;

    // 0x1418b8f6c: sub r11, rdx
    r11 = v14104;

    // 0x1418b8f6f: sub rsi, rdx
    rsi = v14114;

    // 0x1418b8f72: add r12, qword ptr [rbp - 0x48]
    r12 = t143;

    // 0x1418b8f76: add r12, rdx
    r12 = v14142;

    // 0x1418b8f7d: sub rsi, r11
    rsi = v14134;

    // 0x1418b8f80: add r12, r11
    r12 = v14150;

    // 0x1418b8f87: add r12, rsi
    r12 = v14170;

    // 0x1418b8fa5: mov r15, qword ptr [rbp - 0x130]
    r15 = v8306;

    // 0x1418b8fb0: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v10964;

    // 0x1418b8fba: mov rdi, r15
    rdi = v14210;

    // 0x1418b8fbd: imul rdi, r13
    rdi = v14218;

    // 0x1418b8fc4: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7901;

    // 0x1418b8fc8: mov r13, qword ptr [rbp - 0x80]
    r13 = v8135;

    // 0x1418b8fcc: add r13, rcx
    r13 = t144;

    // 0x1418b8fcf: sub rcx, rdx
    rcx = v14232;

    // 0x1418b8fd2: add rsi, rcx
    rsi = t145;

    // 0x1418b8fd9: add rdi, rsi
    rdi = v14220;

    // 0x1418b8fdf: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v10383;

    // 0x1418b8fe6: sub rdi, rdx
    rdi = v14280;

    // 0x1418b8fe9: sub r11, rdx
    r11 = v14204;

    // 0x1418b8ff0: sub rdi, rsi
    rdi = v14282;

    // 0x1418b8ff3: sub r11, rsi
    r11 = v14290;

    // 0x1418b8ff6: mov rbx, qword ptr [rbp - 0x58]
    rbx = v13455;

    // 0x1418b8ffe: add rcx, r15
    rcx = v14318;

    // 0x1418b9001: sub rdi, r15
    rdi = v14300;

    // 0x1418b9004: sub r11, r15
    r11 = v14308;

    // 0x1418b900b: add rcx, rdi
    rcx = v14346;

    // 0x1418b900e: sub r11, rdi
    r11 = v14338;

    // 0x1418b9011: mov rdi, qword ptr [rbp - 0x60]
    rdi = v13304;

    // 0x1418b9019: add r11, rcx
    r11 = v14350;

    // 0x1418b904f: add rcx, qword ptr [rbp - 0x1a0]
    rcx = t146;

    // 0x1418b9056: add rcx, rsi
    rcx = t147;

    // 0x1418b9059: imul rcx, r9
    rcx = v14411;

    // 0x1418b906a: add rdx, rcx
    rdx = t148;

    // 0x1418b9091: imul rdx, qword ptr [rbp - 0x1b8]
    rdx = t149;

    // 0x1418b9099: mov rcx, rdi
    rcx = v14366;

    // 0x1418b909c: mov r8, rdi
    r8 = v14366;

    // 0x1418b909f: or rcx, r14
    rcx = v13965;

    // 0x1418b90a5: or rax, rcx
    rax = v14496;

    // 0x1418b90a8: imul rdx, rax
    rdx = v14481;

    // 0x1418b90ac: mov r14, rdx
    r14 = v14510;

    // 0x1418b90b9: mov rax, qword ptr [rbp - 0x1a8]
    rax = v8332;

    // 0x1418b90c8: add r9, rax
    r9 = v14518;

    // 0x1418b90d0: mov rdx, qword ptr [rbp - 0x110]
    rdx = v8345;

    // 0x1418b90d7: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v11865;

    // 0x1418b90de: sub rdx, rdi
    rdx = t150;

    // 0x1418b90e7: or rax, r8
    rax = v14559;

    // 0x1418b90ea: imul rdx, rax
    rdx = v14549;

    // 0x1418b90ee: imul rax, qword ptr [rbp - 0x1b0]
    rax = v8186;

    // 0x1418b90f6: mov rcx, r13
    rcx = v14236;

    // 0x1418b9103: add rcx, rsi
    rcx = t151;

    // 0x1418b9106: add rcx, rax
    rcx = t152;

    // 0x1418b910d: mov rax, qword ptr [rbp - 0x118]
    rax = v7907;

    // 0x1418b9114: add r14, rax
    r14 = t153;

    // 0x1418b911b: add rdx, rdi
    rdx = t154;

    // 0x1418b9125: mov rcx, qword ptr [rbp - 0x138]
    rcx = v8358;

    // 0x1418b912c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v8520;

    // 0x1418b9130: lea r8, [rdx + rcx]
    r8 = t155;

    // 0x1418b9134: mov rcx, qword ptr [rbp - 0x10]
    rcx = v13066;

    // 0x1418b9138: imul rcx, r8
    rcx = v14656;

    // 0x1418b9140: sub rdx, rcx
    rdx = t156;

    // 0x1418b9147: add rax, rdx
    rax = t157;

    // 0x1418b9156: sub r8, rcx
    r8 = t158;

    // 0x1418b9159: sub r8, rax
    r8 = v14717;

    // 0x1418b918f: mov r13, rdi
    r13 = v14547;

    // 0x1418b919c: mov rax, rdi
    rax = v14547;

    // 0x1418b919f: mov rbx, rdi
    rbx = v14547;

    // 0x1418b91c7: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v10730;

    // 0x1418b91ce: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v11131;

    // 0x1418b91fd: mov rdx, rbx
    rdx = v14821;

    // 0x1418b9229: mov rcx, qword ptr [rbp - 0x198]
    rcx = v7139;

    // 0x1418b9230: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v12986;

    // 0x1418b923a: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v13310;

    // 0x1418b9245: mov rsi, qword ptr [rbp - 0x100]
    rsi = v13527;

    // 0x1418b9250: mov rsi, qword ptr [rbp - 0x68]
    rsi = v13657;

    // 0x1418b9258: mov rsi, qword ptr [rbp - 0x50]
    rsi = v13834;

    // 0x1418b9275: mov rsi, qword ptr [rbp - 0x28]
    rsi = v14433;

    // 0x1418b9280: mov rsi, qword ptr [rbp - 0x70]
    rsi = v14614;

    // 0x1418b9292: mov rsi, qword ptr [rbp - 0x110]
    rsi = v14633;

    // 0x1418b92a0: mov rsi, qword ptr [rbp - 0x80]
    rsi = v14593;

    // 0x1418b92ab: mov r12, rcx
    r12 = v15047;

    // 0x1418b92cb: mov rax, qword ptr [rbp - 0x78]
    rax = v14675;

    // 0x1418b92cf: mov rsi, qword ptr [rbp - 0x118]
    rsi = v14702;

    // 0x1418b92d6: sub rax, rsi
    rax = v15252;

    // 0x1418b92d9: sub rax, r8
    rax = v15256;

    // 0x1418b92dc: add r15, rax
    r15 = t159;

    // 0x1418b92df: mov rcx, rax
    rcx = v15264;

    // 0x1418b92e2: add r15, rdx
    r15 = t160;

    // 0x1418b92ef: imul rax, qword ptr [rbp - 0x138]
    rax = t161;

    // 0x1418b92f7: add rax, rcx
    rax = t162;

    // 0x1418b92fa: mov rcx, qword ptr [rbp - 0x10]
    rcx = v14660;

    // 0x1418b92fe: add rcx, qword ptr [rbp - 0x48]
    rcx = t163;

    // 0x1418b9302: add rcx, rsi
    rcx = v15306;

    // 0x1418b9305: add rcx, r8
    rcx = v15314;

    // 0x1418b9308: mov r10, qword ptr [rbp - 0x40]
    r10 = v12794;

    // 0x1418b9310: sub rax, r15
    rax = v15296;

    // 0x1418b9313: add rcx, r15
    rcx = v15322;

    // 0x1418b9316: mov r11, qword ptr [rbp - 0x60]
    r11 = v13304;

    // 0x1418b931e: add rcx, rax
    rcx = v15344;

    // 0x1418b933a: mov r8, qword ptr [rbp - 0x58]
    r8 = v13455;

    // 0x1418b9342: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v12894;

    // 0x1418b9349: sub rdx, rax
    rdx = v15393;

    // 0x1418b9359: add rax, qword ptr [rbp - 0x140]
    rax = v8215;

    // 0x1418b9371: add rdx, rcx
    rdx = v15423;

    // 0x1418b938d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11559;

    // 0x1418b939f: add rax, r9
    rax = v15470;

    // 0x1418b93a2: imul rax, qword ptr [rbp - 0x38]
    rax = v15472;

    // 0x1418b93ca: sub r9, rdx
    r9 = v15484;

    // 0x1418b93d5: sub r9, rsi
    r9 = v15512;

    // 0x1418b93e9: sub r9, rdi
    r9 = v15532;

    // 0x1418b93fd: sub r9, r8
    r9 = v15554;

    // 0x1418b9400: mov r10, r9
    r10 = v15576;

    // 0x1418b9414: add rcx, qword ptr [rbp - 0x108]
    rcx = v8293;

    // 0x1418b941e: add rcx, rdx
    rcx = v15608;

    // 0x1418b9421: add rcx, rsi
    rcx = v15616;

    // 0x1418b9424: add rcx, rdi
    rcx = v15624;

    // 0x1418b9427: add rcx, r8
    rcx = v15632;

    // 0x1418b942a: add rcx, r9
    rcx = v15640;

    // 0x1418b9444: pop rbp
    rbp = v7861;

    // 0x140b9cd4b: mov rbp, rsp
    rbp = v15687;

    // 0x140b9cd55: mov rax, qword ptr [r12]
    rax = v15049;

    // 0x140b9cd5d: mov rax, qword ptr [r12 + 8]
    rax = v15062;

    // 0x140b9cd66: mov rax, qword ptr [r12 + 0x30]
    rax = v15075;

    // 0x140b9cd72: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x140b9cd7a: mov r9, qword ptr [r12 + 0x198]
    r9 = v15435;

    // 0x140b9cdbe: mov r10, rax
    r10 = v15805;

    // 0x140b9cdc1: mov r8, rax
    r8 = v15805;

    // 0x140b9cdc4: mov rax, rdx
    rax = v15748;

    // 0x140b9cdc7: sub r10, rdx
    r10 = t164;

    // 0x140b9cdca: mov rdx, r10
    rdx = v15813;

    // 0x140b9cdcd: sub rdx, rcx
    rdx = t165;

    // 0x140b9cdda: add rsi, rdx
    rsi = t166;

    // 0x140b9cde1: add rcx, rax
    rcx = t167;

    // 0x140b9cde4: mov rdi, rax
    rdi = v15811;

    // 0x140b9cde7: add rcx, rsi
    rcx = v15845;

    // 0x140b9ce04: mov rax, qword ptr [r12 + 0x48]
    rax = v15088;

    // 0x140b9ce10: mov rax, qword ptr [r12 + 0x88]
    rax = v14002;

    // 0x140b9ce1f: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140b9ce2e: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140b9ce3d: mov rax, qword ptr [r12 + 0xf0]
    rax = v14372;

    // 0x140b9ce4c: mov rax, qword ptr [r12 + 0xf8]
    rax = v15147;

    // 0x140b9ce5b: mov rax, qword ptr [r12 + 0x100]
    rax = v15160;

    // 0x140b9ce6a: mov rax, qword ptr [r12 + 0x128]
    rax = v14528;

    // 0x140b9ce79: mov rax, qword ptr [r12 + 0x150]
    rax = v15184;

    // 0x140b9ce88: mov rax, qword ptr [r12 + 0x158]
    rax = v15197;

    // 0x140b9ce97: mov rax, qword ptr [r12 + 0x170]
    rax = v15358;

    // 0x140b9cec0: mov rdx, r9
    rdx = v15750;

    // 0x140b9cee2: mov r15, rax
    r15 = v16087;

    // 0x140b9cef6: mov rsi, rdx
    rsi = v16047;

    // 0x140b9cf00: mov rax, rdi
    rax = v15853;

    // 0x140b9cf0a: mov rcx, rdi
    rcx = v15853;

    // 0x140b9cf0d: sub rcx, r8
    rcx = t168;

    // 0x140b9cf10: add rcx, r9
    rcx = t169;

    // 0x140b9cf1d: add rdx, rcx
    rdx = t170;

    // 0x140b9cf31: mov rcx, r10
    rcx = v15813;

    // 0x140b9cf34: sub rcx, rdi
    rcx = t171;

    // 0x140b9cf41: add rbx, rcx
    rbx = t172;

    // 0x140b9cf58: sub r11, rax
    r11 = t173;

    // 0x140b9cf5b: mov rcx, r11
    rcx = v16216;

    // 0x140b9cf5e: sub rcx, r14
    rcx = t174;

    // 0x140b9cf72: add r12, rcx
    r12 = t175;

    // 0x140b9cf79: mov rsi, qword ptr [rdx + r8]
    rsi = v8558;

    // 0x140b9cf87: mov r13, rsi
    r13 = v16259;

    // 0x140b9cf8a: xor r13, r8
    r13 = t176;

    // 0x140b9cf8d: imul r13, r8
    r13 = t177;

    // 0x140b9cf91: mov rcx, r13
    rcx = v16272;

    // 0x140b9cf94: shr rcx, 0x3c
    rcx = t178;

    // 0x140b9cf98: mov rdx, r13
    rdx = v16272;

    // 0x140b9cf9b: shr rdx, 0x20
    rdx = t179;

    // 0x140b9cf9f: shr rdx, cl
    rdx = t180;

    // 0x140b9cfac: mov r15, rsi
    r15 = v16259;

    // 0x140b9cfaf: xor r15, rdi
    r15 = t181;

    // 0x140b9cfb2: imul r15, rdi
    r15 = t182;

    // 0x140b9cfb6: mov rcx, r15
    rcx = v16312;

    // 0x140b9cfb9: shr rcx, 0x3c
    rcx = t183;

    // 0x140b9cfbd: mov rax, r15
    rax = v16312;

    // 0x140b9cfc0: shr rax, 0x20
    rax = t184;

    // 0x140b9cfc4: shr rax, cl
    rax = t185;

    // 0x140b9cfc7: xor rdx, r13
    rdx = t186;

    // 0x140b9cfca: imul rdx, r8
    rdx = t187;

    // 0x140b9cfce: xor rax, r15
    rax = t188;

    // 0x140b9cfd1: imul rax, rdi
    rax = t189;

    // 0x140b9cfd5: xor rdx, rax
    rdx = t190;

    // 0x140b9cfd8: mov rdi, rax
    rdi = v16359;

    // 0x140b9cfe5: xor rax, rdx
    rax = t191;

    // 0x140b9cff2: mov r8, rsi
    r8 = v16259;

    // 0x140b9cffc: xor rsi, rdx
    rsi = t192;

    // 0x140b9cfff: imul rsi, rdx
    rsi = t193;

    // 0x140b9d003: mov rcx, rsi
    rcx = v16403;

    // 0x140b9d006: shr rcx, 0x3c
    rcx = t194;

    // 0x140b9d00a: mov r15, rsi
    r15 = v16403;

    // 0x140b9d00d: shr r15, 0x20
    r15 = t195;

    // 0x140b9d011: shr r15, cl
    r15 = t196;

    // 0x140b9d014: xor r15, rsi
    r15 = t197;

    // 0x140b9d017: imul r15, rdx
    r15 = t198;

    // 0x140b9d01b: xor r15, rdi
    r15 = t199;

    // 0x140b9d02c: xor rcx, r15
    rcx = t200;

    // 0x140b9d02f: mov r13, qword ptr [rbp - 8]
    r13 = v15792;

    // 0x140b9d039: or rcx, rax
    rcx = t201;

    // 0x140b9d03c: sete dl
    rdx = t202;

    // 0x140b9d049: mov rsi, r8
    rsi = v16383;

    // 0x140b9d04c: xor rsi, rax
    rsi = t203;

    // 0x140b9d04f: imul rsi, rax
    rsi = t204;

    // 0x140b9d053: mov rcx, rsi
    rcx = v16503;

    // 0x140b9d056: shr rcx, 0x3c
    rcx = t205;

    // 0x140b9d05a: mov r15, rsi
    r15 = v16503;

    // 0x140b9d05d: shr r15, 0x20
    r15 = t206;

    // 0x140b9d061: shr r15, cl
    r15 = t207;

    // 0x140b9d064: xor r15, rsi
    r15 = t208;

    // 0x140b9d067: imul r15, rax
    r15 = t209;

    // 0x140b9d06b: xor r15, rdi
    r15 = t210;

    // 0x140b9d080: sete al
    rax = t211;

    // 0x140b9d083: and eax, edx
    rax = t212;

    // 0x140b9d085: mov rcx, rax
    rcx = v16565;

    // 0x140b9d088: mov rdx, qword ptr [rbp - 0x10]
    rdx = v16167;

    // 0x140b9d08f: sub r14, rbx
    r14 = v16576;

    // 0x140b9d09f: imul r12, rcx
    r12 = t213;

    // 0x140b9d0a3: mov r14, rcx
    r14 = v16572;

    // 0x140b9d0a6: add rax, r12
    rax = t214;

    // 0x140b9d0a9: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v15853;

    // 0x140b9d0b0: add rdx, rsi
    rdx = t215;

    // 0x140b9d0b3: add rdx, rbx
    rdx = v16618;

    // 0x140b9d0b6: mov rbx, qword ptr [rbp - 0x18]
    rbx = v16087;

    // 0x140b9d0be: add rdx, rax
    rdx = v16626;

    // 0x140b9d0cf: mov r8, qword ptr [rbp - 0xa8]
    r8 = v16047;

    // 0x140b9d0d9: sub r10, rdi
    r10 = t216;

    // 0x140b9d0e6: add rax, r10
    rax = t217;

    // 0x140b9d0e9: sub r11, r9
    r11 = t218;

    // 0x140b9d0f6: add rcx, r11
    rcx = t219;

    // 0x140b9d100: sub r9, rax
    r9 = v16710;

    // 0x140b9d110: imul rcx, r14
    rcx = t220;

    // 0x140b9d118: add rdx, rcx
    rdx = t221;

    // 0x140b9d11b: add rdi, rsi
    rdi = t222;

    // 0x140b9d11e: add rdi, rax
    rdi = v16759;

    // 0x140b9d125: add rdi, rdx
    rdi = v16767;

    // 0x140b9d136: mov r9, r8
    r9 = v16661;

    // 0x140b9d188: mov rsi, rdx
    rsi = v16887;

    // 0x140b9d18f: add rdi, rax
    rdi = v16802;

    // 0x140b9d19c: mov r8, qword ptr [rbp - 0xd8]
    r8 = v15908;

    // 0x140b9d1e1: sub rax, rcx
    rax = v16981;

    // 0x140b9d1f1: imul rdx, r14
    rdx = t223;

    // 0x140b9d1f5: add rsi, rdx
    rsi = t224;

    // 0x140b9d1fb: add rdi, rcx
    rdi = v17019;

    // 0x140b9d202: add rdi, rsi
    rdi = v17027;

    // 0x140b9d20e: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v15934;

    // 0x140b9d215: mov rsi, rcx
    rsi = v17060;

    // 0x140b9d21b: mov rdx, rcx
    rdx = v17060;

    // 0x140b9d21e: mov r15, rcx
    r15 = v17060;

    // 0x140b9d22f: mov rcx, r10
    rcx = v17089;

    // 0x140b9d23d: mov rax, r14
    rax = v17102;

    // 0x140b9d24b: add rax, r12
    rax = v17115;

    // 0x140b9d24e: mov r13, rax
    r13 = v17119;

    // 0x140b9d251: add rax, rcx
    rax = v17095;

    // 0x140b9d271: add r8, r8
    r8 = v17155;

    // 0x140b9d27e: add rax, rbx
    rax = v17170;

    // 0x140b9d281: mov r11, rax
    r11 = v17172;

    // 0x140b9d284: sub rax, r8
    rax = v17172;

    // 0x140b9d290: mov rsi, r15
    rsi = v17073;

    // 0x140b9d2c8: mov rdx, rcx
    rdx = v17146;

    // 0x140b9d316: mov rax, qword ptr [rbp - 0xe8]
    rax = v15921;

    // 0x140b9d320: mov rcx, rdx
    rcx = v17398;

    // 0x140b9d340: mov r13, r9
    r13 = v16800;

    // 0x140b9d346: mov r9, qword ptr [rbp - 8]
    r9 = v15792;

    // 0x140b9d34e: sub rcx, rdx
    rcx = v17457;

    // 0x140b9d35e: add rdx, rax
    rdx = v17418;

    // 0x140b9d36e: mov rdi, rax
    rdi = v17499;

    // 0x140b9d37b: mov rdx, r15
    rdx = v17073;

    // 0x140b9d37e: xor rdx, rax
    rdx = v17509;

    // 0x140b9d385: mov rcx, rdx
    rcx = v17520;

    // 0x140b9d38c: mov r10, rdx
    r10 = v17520;

    // 0x140b9d39b: add rdi, rsi
    rdi = v17507;

    // 0x140b9d3b3: mov rdx, r15
    rdx = v17073;

    // 0x140b9d3b6: xor rdx, rax
    rdx = v17583;

    // 0x140b9d3bd: mov rcx, rdx
    rcx = v17594;

    // 0x140b9d3c4: mov rbx, rdx
    rbx = v17594;

    // 0x140b9d3d8: mov r8, r15
    r8 = v17073;

    // 0x140b9d3db: xor r8, rsi
    r8 = v17623;

    // 0x140b9d3e2: mov rcx, r8
    rcx = v17634;

    // 0x140b9d3e9: mov r11, r8
    r11 = v17634;

    // 0x140b9d43e: mov r8, r15
    r8 = v17073;

    // 0x140b9d441: xor r8, rsi
    r8 = v17749;

    // 0x140b9d448: mov rcx, r8
    rcx = v17760;

    // 0x140b9d44f: mov r11, r8
    r11 = v17760;

    // 0x140b9d48f: mov rsi, r15
    rsi = v17073;

    // 0x140b9d492: xor rsi, rdx
    rsi = v17852;

    // 0x140b9d499: mov rcx, rsi
    rcx = v17863;

    // 0x140b9d4a0: mov r8, rsi
    r8 = v17863;

    // 0x140b9d4d3: mov rdi, rdx
    rdi = v17947;

    // 0x140b9d4e0: mov r10, qword ptr [rbp - 0xc0]
    r10 = v15882;

    // 0x140b9d4e7: mov r8, r10
    r8 = v17953;

    // 0x140b9d4f1: mov rcx, r8
    rcx = v17964;

    // 0x140b9d4f8: mov rdx, r8
    rdx = v17964;

    // 0x140b9d51c: mov r8, r10
    r8 = v17953;

    // 0x140b9d51f: mov r14, r10
    r14 = v17953;

    // 0x140b9d529: mov rcx, r8
    rcx = v18035;

    // 0x140b9d530: mov r11, r8
    r11 = v18035;

    // 0x140b9d548: mov rdi, r9
    rdi = v17465;

    // 0x140b9d55b: sub r10, rax
    r10 = v18101;

    // 0x140b9d585: mov rsi, r14
    rsi = v18026;

    // 0x140b9d58f: mov rcx, rsi
    rcx = v18162;

    // 0x140b9d596: mov r8, rsi
    r8 = v18162;

    // 0x140b9d5cd: mov r8, r14
    r8 = v18026;

    // 0x140b9d5d0: mov r15, r14
    r15 = v18026;

    // 0x140b9d5da: mov rcx, r8
    rcx = v18251;

    // 0x140b9d5e1: mov r14, r8
    r14 = v18251;

    // 0x140b9d61f: mov rdi, rcx
    rdi = v18345;

    // 0x140b9d633: mov rsi, r15
    rsi = v18242;

    // 0x140b9d63d: mov rcx, rsi
    rcx = v18376;

    // 0x140b9d644: mov r8, rsi
    r8 = v18376;

    // 0x140b9d65c: add r10, rax
    r10 = v18075;

    // 0x140b9d65f: mov rax, r8
    rax = v18416;

    // 0x140b9d662: sub rax, r10
    rax = v18442;

    // 0x140b9d680: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v15895;

    // 0x140b9d687: mov rdx, rsi
    rdx = v18468;

    // 0x140b9d68a: xor rdx, rax
    rdx = t225;

    // 0x140b9d68d: imul rdx, rax
    rdx = t226;

    // 0x140b9d691: mov rcx, rdx
    rcx = v18479;

    // 0x140b9d694: shr rcx, 0x3c
    rcx = t227;

    // 0x140b9d698: mov r8, rdx
    r8 = v18479;

    // 0x140b9d69b: shr r8, 0x20
    r8 = t228;

    // 0x140b9d69f: shr r8, cl
    r8 = t229;

    // 0x140b9d6a2: add r12, r10
    r12 = v18434;

    // 0x140b9d6a5: xor r8, rdx
    r8 = t230;

    // 0x140b9d6a8: imul r8, rax
    r8 = t231;

    // 0x140b9d6b6: mov rdx, rsi
    rdx = v18468;

    // 0x140b9d6b9: mov rdi, rsi
    rdi = v18468;

    // 0x140b9d6bc: xor rdx, rax
    rdx = t232;

    // 0x140b9d6bf: imul rdx, rax
    rdx = t233;

    // 0x140b9d6c3: mov rcx, rdx
    rcx = v18540;

    // 0x140b9d6c6: shr rcx, 0x3c
    rcx = t234;

    // 0x140b9d6ca: mov rsi, rdx
    rsi = v18540;

    // 0x140b9d6cd: shr rsi, 0x20
    rsi = t235;

    // 0x140b9d6d1: shr rsi, cl
    rsi = t236;

    // 0x140b9d6d4: xor rsi, rdx
    rsi = t237;

    // 0x140b9d6d7: imul rsi, rax
    rsi = t238;

    // 0x140b9d6db: xor rsi, r8
    rsi = t239;

    // 0x140b9d6e8: xor rax, rsi
    rax = t240;

    // 0x140b9d6f5: mov r10, rdi
    r10 = v18531;

    // 0x140b9d6f8: xor r10, rsi
    r10 = t241;

    // 0x140b9d6fb: imul r10, rsi
    r10 = t242;

    // 0x140b9d6ff: mov rcx, r10
    rcx = v18607;

    // 0x140b9d702: shr rcx, 0x3c
    rcx = t243;

    // 0x140b9d706: mov rdx, r10
    rdx = v18607;

    // 0x140b9d709: shr rdx, 0x20
    rdx = t244;

    // 0x140b9d70d: shr rdx, cl
    rdx = t245;

    // 0x140b9d710: xor rdx, r10
    rdx = t246;

    // 0x140b9d713: imul rdx, rsi
    rdx = t247;

    // 0x140b9d717: xor rdx, r8
    rdx = t248;

    // 0x140b9d724: mov r10, rdi
    r10 = v18531;

    // 0x140b9d727: xor r10, rsi
    r10 = t249;

    // 0x140b9d72a: imul r10, rsi
    r10 = t250;

    // 0x140b9d72e: mov rcx, r10
    rcx = v18665;

    // 0x140b9d731: shr rcx, 0x3c
    rcx = t251;

    // 0x140b9d735: mov r14, r10
    r14 = v18665;

    // 0x140b9d738: shr r14, 0x20
    r14 = t252;

    // 0x140b9d73c: shr r14, cl
    r14 = t253;

    // 0x140b9d749: xor rcx, rdx
    rcx = t254;

    // 0x140b9d74c: or rcx, rax
    rcx = t255;

    // 0x140b9d74f: xor r14, r10
    r14 = t256;

    // 0x140b9d752: imul r14, rsi
    r14 = t257;

    // 0x140b9d756: xor r14, r8
    r14 = t258;

    // 0x140b9d763: xor rdx, r14
    rdx = t259;

    // 0x140b9d766: mov r9, qword ptr [rbp - 0x50]
    r9 = v16887;

    // 0x140b9d76d: mov r11, r13
    r11 = v17455;

    // 0x140b9d77d: sub rax, r12
    rax = v18750;

    // 0x140b9d78e: or rdx, rcx
    rdx = t260;

    // 0x140b9d791: sete sil
    rsi = t261;

    // 0x140b9d795: mov r10, rsi
    r10 = v18791;

    // 0x140b9d7a2: mov rsi, rdi
    rsi = v18531;

    // 0x140b9d7a5: xor rsi, rdx
    rsi = t262;

    // 0x140b9d7a8: imul rsi, rdx
    rsi = t263;

    // 0x140b9d7ac: mov rcx, rsi
    rcx = v18806;

    // 0x140b9d7af: shr rcx, 0x3c
    rcx = t264;

    // 0x140b9d7b3: mov rdi, rsi
    rdi = v18806;

    // 0x140b9d7b6: shr rdi, 0x20
    rdi = t265;

    // 0x140b9d7ba: shr rdi, cl
    rdi = t266;

    // 0x140b9d7c0: mov r14, r10
    r14 = v18835;

    // 0x140b9d7c3: xor rdi, rsi
    rdi = t267;

    // 0x140b9d7c6: imul rdi, rdx
    rdi = t268;

    // 0x140b9d7ca: xor rdi, r8
    rdi = t269;

    // 0x140b9d7d1: mov rdx, rdi
    rdx = v18855;

    // 0x140b9d7d4: sub rdx, r12
    rdx = v18873;

    // 0x140b9d7d7: sub rdx, rax
    rdx = v18875;

    // 0x140b9d7e4: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v16259;

    // 0x140b9d7eb: mov r10, rbx
    r10 = v18893;

    // 0x140b9d7ee: xor r10, rsi
    r10 = t270;

    // 0x140b9d7f1: imul r10, rsi
    r10 = t271;

    // 0x140b9d7f5: mov rcx, r10
    rcx = v18904;

    // 0x140b9d7f8: shr rcx, 0x3c
    rcx = t272;

    // 0x140b9d7fc: mov r9, r10
    r9 = v18904;

    // 0x140b9d7ff: shr r9, 0x20
    r9 = t273;

    // 0x140b9d803: shr r9, cl
    r9 = t274;

    // 0x140b9d810: add r8, rdx
    r8 = t275;

    // 0x140b9d813: xor r9, r10
    r9 = t276;

    // 0x140b9d816: imul r9, rsi
    r9 = t277;

    // 0x140b9d824: mov rsi, rbx
    rsi = v18893;

    // 0x140b9d827: xor rsi, rdx
    rsi = t278;

    // 0x140b9d82a: imul rsi, rdx
    rsi = t279;

    // 0x140b9d82e: mov rcx, rsi
    rcx = v18965;

    // 0x140b9d831: shr rcx, 0x3c
    rcx = t280;

    // 0x140b9d835: mov r10, rsi
    r10 = v18965;

    // 0x140b9d838: shr r10, 0x20
    r10 = t281;

    // 0x140b9d83c: shr r10, cl
    r10 = t282;

    // 0x140b9d83f: xor r10, rsi
    r10 = t283;

    // 0x140b9d842: imul r10, rdx
    r10 = t284;

    // 0x140b9d846: xor r10, r9
    r10 = t285;

    // 0x140b9d853: xor rdx, r10
    rdx = t286;

    // 0x140b9d860: mov r15, rbx
    r15 = v18893;

    // 0x140b9d863: xor r15, r10
    r15 = t287;

    // 0x140b9d866: imul r15, r10
    r15 = t288;

    // 0x140b9d86a: mov rcx, r15
    rcx = v19032;

    // 0x140b9d86d: shr rcx, 0x3c
    rcx = t289;

    // 0x140b9d871: mov rsi, r15
    rsi = v19032;

    // 0x140b9d874: shr rsi, 0x20
    rsi = t290;

    // 0x140b9d878: shr rsi, cl
    rsi = t291;

    // 0x140b9d87b: xor rsi, r15
    rsi = t292;

    // 0x140b9d87e: imul rsi, r10
    rsi = t293;

    // 0x140b9d882: xor rsi, r9
    rsi = t294;

    // 0x140b9d88f: mov r15, rbx
    r15 = v18893;

    // 0x140b9d892: xor r15, r10
    r15 = t295;

    // 0x140b9d895: imul r15, r10
    r15 = t296;

    // 0x140b9d899: mov rcx, r15
    rcx = v19090;

    // 0x140b9d89c: shr rcx, 0x3c
    rcx = t297;

    // 0x140b9d8a0: mov r13, r15
    r13 = v19090;

    // 0x140b9d8a3: shr r13, 0x20
    r13 = t298;

    // 0x140b9d8a7: shr r13, cl
    r13 = t299;

    // 0x140b9d8b4: xor rcx, rsi
    rcx = t300;

    // 0x140b9d8b7: or rcx, rdx
    rcx = t301;

    // 0x140b9d8ba: xor r13, r15
    r13 = t302;

    // 0x140b9d8bd: imul r13, r10
    r13 = t303;

    // 0x140b9d8c1: xor r13, r9
    r13 = t304;

    // 0x140b9d8ce: xor rdx, r13
    rdx = t305;

    // 0x140b9d8d1: mov r13, r14
    r13 = v18842;

    // 0x140b9d8df: mov rdi, qword ptr [rbp - 0x18]
    rdi = v16087;

    // 0x140b9d8e5: mov r14, r11
    r14 = v18741;

    // 0x140b9d8ef: add r9, r12
    r9 = v18508;

    // 0x140b9d8fc: sub r10, r9
    r10 = v19202;

    // 0x140b9d90b: or rdx, rcx
    rdx = t306;

    // 0x140b9d918: mov rdx, qword ptr [rbp - 0x10]
    rdx = v16640;

    // 0x140b9d926: sete r11b
    r11 = t307;

    // 0x140b9d92a: or r11d, dword ptr [rbp - 0x48]
    r11 = t308;

    // 0x140b9d93b: mov r15, rbx
    r15 = v18893;

    // 0x140b9d93e: xor r15, rdx
    r15 = t309;

    // 0x140b9d941: imul r15, rdx
    r15 = t310;

    // 0x140b9d945: mov rcx, r15
    rcx = v19272;

    // 0x140b9d948: shr rcx, 0x3c
    rcx = t311;

    // 0x140b9d94c: mov rdi, r15
    rdi = v19272;

    // 0x140b9d94f: shr rdi, 0x20
    rdi = t312;

    // 0x140b9d953: shr rdi, cl
    rdi = t313;

    // 0x140b9d956: xor rdi, r15
    rdi = t314;

    // 0x140b9d959: imul rdi, rdx
    rdi = t315;

    // 0x140b9d95d: xor rdi, qword ptr [rbp - 0x68]
    rdi = t316;

    // 0x140b9d965: mov rcx, rdi
    rcx = v19312;

    // 0x140b9d968: sub rcx, r12
    rcx = v19330;

    // 0x140b9d96b: sub rcx, rax
    rcx = v19332;

    // 0x140b9d96e: sub rcx, r8
    rcx = v19340;

    // 0x140b9d971: sub rcx, r10
    rcx = v19348;

    // 0x140b9d97e: add rax, rcx
    rax = t317;

    // 0x140b9d981: add r9, qword ptr [rbp - 0x28]
    r9 = v15709;

    // 0x140b9d985: add r9, r10
    r9 = v19374;

    // 0x140b9d999: mov r12, r11
    r12 = v19254;

    // 0x140b9d99c: add rbx, rax
    rbx = v19392;

    // 0x140b9d9a3: mov rdi, qword ptr [rbp - 0x78]
    rdi = v15722;

    // 0x140b9d9a7: sub rdi, rsi
    rdi = v19425;

    // 0x140b9d9aa: mov rdx, rdi
    rdx = v19427;

    // 0x140b9d9c6: sub r8, rax
    r8 = v19443;

    // 0x140b9d9db: add rdx, rcx
    rdx = v19470;

    // 0x140b9d9de: sub rdi, rdx
    rdi = v19427;

    // 0x140b9d9eb: mov r8, rsi
    r8 = v19240;

    // 0x140b9d9f1: add r8, r8
    r8 = v19494;

    // 0x140b9d9f4: lea rdx, [rsi + r10]
    rdx = v19490;

    // 0x140b9d9f8: mov r11, rdx
    r11 = v19509;

    // 0x140b9d9fb: sub rdx, r8
    rdx = v19509;

    // 0x140b9da0e: mov r9, r13
    r9 = v19162;

    // 0x140b9da11: or r9, qword ptr [rbp - 0x20]
    r9 = v18760;

    // 0x140b9da19: mov r14, qword ptr [rbp - 0xa0]
    r14 = v18345;

    // 0x140b9da20: or r9, r14
    r9 = v19557;

    // 0x140b9da2b: add r8, r9
    r8 = v19566;

    // 0x140b9da2e: mov r15, rsi
    r15 = v19240;

    // 0x140b9da59: mov r10, qword ptr [rbp - 0x70]
    r10 = v16779;

    // 0x140b9da73: mov r10, qword ptr [rbp - 0x60]
    r10 = v17039;

    // 0x140b9da77: mov r11, qword ptr [rbp - 0x40]
    r11 = v17553;

    // 0x140b9da82: sub rdx, rax
    rdx = v19530;

    // 0x140b9da85: sub rdx, rcx
    rdx = v19685;

    // 0x140b9da93: sub rdx, r9
    rdx = v19693;

    // 0x140b9da99: mov rax, rdi
    rax = v19482;

    // 0x140b9da9c: sub rax, r9
    rax = v19732;

    // 0x140b9da9f: mov rsi, qword ptr [rbp - 8]
    rsi = v19212;

    // 0x140b9daa7: add r8, rdx
    r8 = v19744;

    // 0x140b9daaa: sub rax, rdx
    rax = v19734;

    // 0x140b9dab1: mov rdi, r12
    rdi = v19404;

    // 0x140b9dab4: add rax, r8
    rax = v19748;

    // 0x140b9dab7: mov r8, qword ptr [rbp - 0xc8]
    r8 = v15210;

    // 0x140b9dac5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v18138;

    // 0x140b9dada: mov r15, qword ptr [rbp - 0x28]
    r15 = v15709;

    // 0x140b9dafe: sub r15, rdx
    r15 = v19813;

    // 0x140b9db0e: mov r11, r15
    r11 = v19867;

    // 0x140b9db15: mov rdx, qword ptr [rbp - 0x20]
    rdx = v18760;

    // 0x140b9db1d: mov r10, r9
    r10 = v19900;

    // 0x140b9db40: add r9, r15
    r9 = v19923;

    // 0x140b9db4c: sub r15, r9
    r15 = v19919;

    // 0x140b9db59: add r9, r15
    r9 = v19956;

    // 0x140b9db64: sub r15, r9
    r15 = v19948;

    // 0x140b9db71: add rax, r15
    rax = v19989;

    // 0x140b9db78: mov r9, rax
    r9 = v19999;

    // 0x140b9db84: mov r14, rcx
    r14 = v19804;

    // 0x140b9db87: mov r12, qword ptr [rbp - 0x108]
    r12 = v18225;

    // 0x140b9db8e: or r14, r12
    r14 = v20025;

    // 0x140b9db9a: or r12, rcx
    r12 = v20045;

    // 0x140b9db9d: mov rax, qword ptr [rbp - 0x50]
    rax = v18855;

    // 0x140b9dba1: add rax, r11
    rax = t318;

    // 0x140b9dba4: sub rax, r10
    rax = v20061;

    // 0x140b9dbb1: add rcx, rax
    rcx = t319;

    // 0x140b9dbb4: mov rax, qword ptr [rbp - 0x100]
    rax = v18842;

    // 0x140b9dbbb: or r12, rax
    r12 = v20052;

    // 0x140b9dbbe: mov r11, r12
    r11 = v20089;

    // 0x140b9dbc9: sub r15, r9
    r15 = v19981;

    // 0x140b9dbd6: add rcx, r15
    rcx = v20121;

    // 0x140b9dbe1: or rax, rsi
    rax = v19742;

    // 0x140b9dbe4: or r14, rax
    r14 = v20038;

    // 0x140b9dbee: or r14, rdi
    r14 = v20153;

    // 0x140b9dbfb: imul rcx, r14
    rcx = v20178;

    // 0x140b9dc0c: imul r9, qword ptr [rbp - 0x88]
    r9 = v15735;

    // 0x140b9dc18: mov r12, qword ptr [rbp - 0xa8]
    r12 = v16047;

    // 0x140b9dc31: mov rcx, qword ptr [rbp - 0x130]
    rcx = v16857;

    // 0x140b9dc38: or rcx, rsi
    rcx = v20235;

    // 0x140b9dc3b: or rcx, rax
    rcx = v20237;

    // 0x140b9dc3e: or rcx, rdi
    rcx = v20244;

    // 0x140b9dc4b: imul rax, rcx
    rax = v20258;

    // 0x140b9dc5c: imul rcx, qword ptr [rbp - 0xc0]
    rcx = v15882;

    // 0x140b9dc76: mov r10, qword ptr [rbp - 0xb8]
    r10 = v15895;

    // 0x140b9dc7d: imul rax, r10
    rax = t320;

    // 0x140b9dc81: imul r11, r10
    r11 = v20293;

    // 0x140b9dc93: imul rbx, r11
    rbx = t321;

    // 0x140b9dc97: add rbx, rax
    rbx = t322;

    // 0x140b9dc9a: imul r11, rcx
    r11 = t323;

    // 0x140b9dc9e: imul rdi, r10
    rdi = t324;

    // 0x140b9dcac: mov r8, qword ptr [rbp - 0xb0]
    r8 = v16259;

    // 0x140b9dcb3: mov rax, r8
    rax = v20329;

    // 0x140b9dcb6: xor rax, r9
    rax = t325;

    // 0x140b9dcb9: imul rax, r9
    rax = t326;

    // 0x140b9dcbd: mov rcx, rax
    rcx = v20340;

    // 0x140b9dcc0: shr rcx, 0x3c
    rcx = t327;

    // 0x140b9dcc4: mov rsi, rax
    rsi = v20340;

    // 0x140b9dcc7: shr rsi, 0x20
    rsi = t328;

    // 0x140b9dccb: shr rsi, cl
    rsi = t329;

    // 0x140b9dcce: add r11, rdi
    r11 = t330;

    // 0x140b9dcdb: xor r8, rdi
    r8 = t331;

    // 0x140b9dcde: imul r8, rdi
    r8 = t332;

    // 0x140b9dce2: mov rcx, r8
    rcx = v20386;

    // 0x140b9dce5: shr rcx, 0x3c
    rcx = t333;

    // 0x140b9dce9: mov rdx, r8
    rdx = v20386;

    // 0x140b9dcec: shr rdx, 0x20
    rdx = t334;

    // 0x140b9dcf0: shr rdx, cl
    rdx = t335;

    // 0x140b9dcf3: xor eax, esi
    rax = t336;

    // 0x140b9dcf5: imul r9d, eax
    r9 = t337;

    // 0x140b9dcf9: xor r8d, edx
    r8 = t338;

    // 0x140b9dcfc: imul edi, r8d
    rdi = t339;

    // 0x140b9dd00: xor edi, r9d
    rdi = t340;

    // 0x140b9dd17: and r10, 0xffffffffffffff00
    r10 = t341;

    // 0x140b9dd21: add rax, r10
    rax = t342;

    // 0x140b9dd24: xor dil, 0xf0
    rdi = t343;

    // 0x140b9dd28: add dil, 0x9c
    rdi = t344;

    // 0x140b9dd2c: movzx edx, dil
    rdx = t345;

    // 0x140b9dd30: or rdx, r10
    rdx = t346;

    // 0x140b9dd3d: imul rsi, rdx
    rsi = t347;

    // 0x140b9dd41: add rax, r11
    rax = t348;

    // 0x140b9dd44: mov r8, qword ptr [rbp - 8]
    r8 = v19212;

    // 0x140b9dd4c: sub r11, rax
    r11 = v20369;

    // 0x140b9dd4f: add r11, rsi
    r11 = t349;

    // 0x140b9dd52: add rax, rbx
    rax = v20311;

    // 0x140b9dd55: mov r9, qword ptr [rbp - 0xf0]
    r9 = v19768;

    // 0x140b9dd60: add rax, r11
    rax = v20554;

    // 0x140b9dd63: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v15210;

    // 0x140b9dd71: mov rax, qword ptr [rbp - 0x98]
    rax = v17736;

    // 0x140b9dd86: mov rbx, qword ptr [rbp - 0x110]
    rbx = v17934;

    // 0x140b9dd90: mov r10, qword ptr [rbp - 0x30]
    r10 = v18083;

    // 0x140b9dd94: or rax, r10
    rax = v20611;

    // 0x140b9dd97: or rax, r8
    rax = v20620;

    // 0x140b9dd9a: mov r12, qword ptr [rbp - 0x10]
    r12 = v19539;

    // 0x140b9dd9e: or rax, r12
    rax = v20627;

    // 0x140b9dda1: mov r11, qword ptr [rbp - 0xa0]
    r11 = v18345;

    // 0x140b9dda8: or rax, r11
    rax = v20636;

    // 0x140b9ddab: or rax, r9
    rax = v20645;

    // 0x140b9ddb8: imul rdx, rax
    rdx = v20659;

    // 0x140b9ddc9: imul rsi, qword ptr [rbp - 0xd8]
    rsi = v15908;

    // 0x140b9ddd8: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v15934;

    // 0x140b9dddf: mov rdi, qword ptr [rbp - 0x120]
    rdi = v17398;

    // 0x140b9dde6: sub rdi, rsi
    rdi = v20692;

    // 0x140b9ddfb: sub rdx, rdi
    rdx = v20708;

    // 0x140b9de02: add rdx, rdi
    rdx = v20702;

    // 0x140b9de05: add rsi, rdx
    rsi = v20724;

    // 0x140b9de08: mov r10, r12
    r10 = v20634;

    // 0x140b9de0b: or r10, r8
    r10 = v20532;

    // 0x140b9de0e: or r10, r9
    r10 = v20562;

    // 0x140b9de18: add rdx, rsi
    rdx = v20732;

    // 0x140b9de2c: mov rsi, qword ptr [rbp - 0x138]
    rsi = v15947;

    // 0x140b9de33: imul rdx, rsi
    rdx = t350;

    // 0x140b9de3b: mov r8, r9
    r8 = v20562;

    // 0x140b9de3e: add rdx, rsi
    rdx = v20789;

    // 0x140b9de52: imul rdx, r14
    rdx = v20820;

    // 0x140b9de63: imul rsi, qword ptr [rbp - 0x140]
    rsi = v15960;

    // 0x140b9de7c: imul rdx, rax
    rdx = v20851;

    // 0x140b9de8d: imul rax, qword ptr [rbp - 0xe0]
    rax = v15853;

    // 0x140b9dea6: imul rax, r14
    rax = v20882;

    // 0x140b9dec6: mov r12, rcx
    r12 = v20576;

    // 0x140b9dec9: mov rdx, qword ptr [rbp - 0x158]
    rdx = v15986;

    // 0x140b9ded0: sub rdx, r13
    rdx = t351;

    // 0x140b9dedd: add rax, rdx
    rax = t352;

    // 0x140b9dee0: mov rdx, qword ptr [rbp - 0x148]
    rdx = v16057;

    // 0x140b9dee7: or rdx, qword ptr [rbp - 0x88]
    rdx = v20935;

    // 0x140b9deee: or rdx, r9
    rdx = v20937;

    // 0x140b9def1: imul rdx, rax
    rdx = v20927;

    // 0x140b9df02: add rax, rdx
    rax = t353;

    // 0x140b9df0c: mov r9, rbx
    r9 = v20609;

    // 0x140b9df0f: mov rbx, qword ptr [rbp - 0x30]
    rbx = v18083;

    // 0x140b9df13: or r9, rbx
    r9 = v20984;

    // 0x140b9df2b: mov rdi, qword ptr [rbp - 0x160]
    rdi = v15999;

    // 0x140b9df32: imul rcx, rdi
    rcx = t354;

    // 0x140b9df36: imul r9, rdi
    r9 = v21006;

    // 0x140b9df44: mov rsi, r9
    rsi = v21012;

    // 0x140b9df47: imul rsi, rdx
    rsi = t355;

    // 0x140b9df4b: add rsi, rcx
    rsi = t356;

    // 0x140b9df4e: imul r9, rax
    r9 = t357;

    // 0x140b9df5c: imul rax, rdi
    rax = t358;

    // 0x140b9df60: imul rdi, rdx
    rdi = t359;

    // 0x140b9df64: add rax, r9
    rax = t360;

    // 0x140b9df67: add rdi, r9
    rdi = t361;

    // 0x140b9df6e: add rsi, rax
    rsi = v21024;

    // 0x140b9df71: sub rdi, rax
    rdi = v21054;

    // 0x140b9df78: add rdi, rsi
    rdi = v21066;

    // 0x140b9df8d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v17993;

    // 0x140b9df98: or rcx, rbx
    rcx = v20986;

    // 0x140b9dfa5: mov rsi, qword ptr [rbp - 0x168]
    rsi = v16012;

    // 0x140b9dfac: imul rdx, rsi
    rdx = t362;

    // 0x140b9dfb0: mov rdi, qword ptr [rbp - 0x78]
    rdi = v19639;

    // 0x140b9dfb4: sub rsi, rdi
    rsi = v21122;

    // 0x140b9dfbb: sub rdx, rdi
    rdx = v21124;

    // 0x140b9dfbe: sub rdx, rcx
    rdx = v21142;

    // 0x140b9dfc5: add rdx, rcx
    rdx = v21138;

    // 0x140b9dfc8: add rdi, rdx
    rdi = v21162;

    // 0x140b9dfcb: sub rsi, rdx
    rsi = v21130;

    // 0x140b9dfce: mov rcx, qword ptr [rbp - 0x10]
    rcx = v19539;

    // 0x140b9dfd6: add rdi, rcx
    rdi = v21188;

    // 0x140b9dfd9: add rdx, rcx
    rdx = v21188;

    // 0x140b9dfdc: sub rsi, rcx
    rsi = v21178;

    // 0x140b9dfe2: mov r9, qword ptr [rbp - 8]
    r9 = v19212;

    // 0x140b9dfea: add rdi, rdx
    rdi = v21226;

    // 0x140b9dfed: sub rsi, rdx
    rsi = v21208;

    // 0x140b9dff4: add rsi, rdi
    rsi = v21230;

    // 0x140b9dfff: mov rcx, qword ptr [rbp - 0x38]
    rcx = v19867;

    // 0x140b9e003: add rcx, qword ptr [rbp - 0x18]
    rcx = t363;

    // 0x140b9e007: mov rdx, qword ptr [rbp - 0x40]
    rdx = v19900;

    // 0x140b9e00b: sub rcx, rdx
    rcx = v21271;

    // 0x140b9e00e: mov rsi, qword ptr [rbp - 0x80]
    rsi = v20098;

    // 0x140b9e012: sub rcx, rsi
    rcx = v21281;

    // 0x140b9e015: mov rdi, rcx
    rdi = v21291;

    // 0x140b9e022: add rcx, rdi
    rcx = t364;

    // 0x140b9e025: add rdx, qword ptr [rbp - 0x58]
    rdx = v19831;

    // 0x140b9e029: add rdx, rsi
    rdx = v21289;

    // 0x140b9e02c: mov rsi, rdx
    rsi = v21319;

    // 0x140b9e039: add rdx, rsi
    rdx = v21329;

    // 0x140b9e040: add rdx, rcx
    rdx = v21331;

    // 0x140b9e05d: mov rcx, qword ptr [rbp - 0x70]
    rcx = v19848;

    // 0x140b9e070: mov rsi, qword ptr [rbp - 0x20]
    rsi = v20131;

    // 0x140b9e074: sub r15, rsi
    r15 = v20113;

    // 0x140b9e081: add rcx, r15
    rcx = v21406;

    // 0x140b9e088: sub r15, rcx
    r15 = v21398;

    // 0x140b9e095: add rdx, r15
    rdx = v21428;

    // 0x140b9e09c: add rax, qword ptr [rbp - 0xe8]
    rax = v15921;

    // 0x140b9e0a3: add rax, qword ptr [rbp - 0x28]
    rax = v21442;

    // 0x140b9e0a7: add rax, qword ptr [rbp - 0x60]
    rax = v21450;

    // 0x140b9e0ab: add rax, qword ptr [rbp - 0x48]
    rax = v21458;

    // 0x140b9e0af: add rax, rsi
    rax = v21466;

    // 0x140b9e0b2: add rax, rcx
    rax = v21474;

    // 0x140b9e0b5: add rax, rdx
    rax = v21482;

    // 0x140b9e0d0: pop rbp
    rbp = v15682;

    // 0x1403f08b2: mov rsp, r12
    rsp = v20913;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v19770;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v20194;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v20274;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v15101;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v20568;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v14182;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v20768;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v20801;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v20836;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v20867;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v20898;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v20965;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v21086;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v21250;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v21598;

    // 0x1401b0888: mov rdi, rcx
    rdi = v21542;

    // 0x1401b0895: mov rdx, rcx
    rdx = v21542;

    // 0x1401b089c: mov rbx, rdx
    rbx = v21672;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v21672;

    // 0x1401b08ad: xor rbx, rdx
    rbx = v21694;

    // 0x1401b08b4: xor rbx, rdi
    rbx = v21708;

    // 0x1401b08cf: xor rcx, rdi
    rcx = v21725;

    // 0x1401b08d2: xor rcx, rax
    rcx = v21727;

    // 0x1401b08ed: xor r8, rax
    r8 = v21747;

    // 0x1401b08fa: imul rax, rbx
    rax = 0x0;

    // 0x1401b0905: sub r9, rax
    r9 = v21762;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t365;
    *(uint8_t*)0x7fff001fee4e = t366;
    *(uint8_t*)0x7fff001fee4d = t367;
    *(uint8_t*)0x7fff001fee4c = t368;
    *(uint8_t*)0x7fff001fee4b = t369;
    *(uint8_t*)0x7fff001fee4a = t370;
    *(uint8_t*)0x7fff001fee49 = t371;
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
    *(uint8_t*)0x7fff001fee77 = t372;
    *(uint8_t*)0x7fff001fee76 = t373;
    *(uint8_t*)0x7fff001fee75 = t374;
    *(uint8_t*)0x7fff001fee74 = t375;
    *(uint8_t*)0x7fff001fee73 = t376;
    *(uint8_t*)0x7fff001fee72 = t377;
    *(uint8_t*)0x7fff001fee71 = t378;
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
    *(uint8_t*)0x7fff001fee97 = t379;
    *(uint8_t*)0x7fff001fee96 = t380;
    *(uint8_t*)0x7fff001fee95 = t381;
    *(uint8_t*)0x7fff001fee94 = t382;
    *(uint8_t*)0x7fff001fee93 = t383;
    *(uint8_t*)0x7fff001fee92 = t384;
    *(uint8_t*)0x7fff001fee91 = t385;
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
    *(uint8_t*)0x7fff001feecf = t386;
    *(uint8_t*)0x7fff001feece = t387;
    *(uint8_t*)0x7fff001feecd = t388;
    *(uint8_t*)0x7fff001feecc = t389;
    *(uint8_t*)0x7fff001feecb = t390;
    *(uint8_t*)0x7fff001feeca = t391;
    *(uint8_t*)0x7fff001feec9 = t392;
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
    *(uint8_t*)0x7fff001fee27 = t393;
    *(uint8_t*)0x7fff001fee26 = t394;
    *(uint8_t*)0x7fff001fee25 = t395;
    *(uint8_t*)0x7fff001fee24 = t396;
    *(uint8_t*)0x7fff001fee23 = t397;
    *(uint8_t*)0x7fff001fee22 = t398;
    *(uint8_t*)0x7fff001fee21 = t399;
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
    *(uint8_t*)0x7fff001fef2f = t400;
    *(uint8_t*)0x7fff001fef2e = t401;
    *(uint8_t*)0x7fff001fef2d = t402;
    *(uint8_t*)0x7fff001fef2c = t403;
    *(uint8_t*)0x7fff001fef2b = t404;
    *(uint8_t*)0x7fff001fef2a = t405;
    *(uint8_t*)0x7fff001fef29 = t406;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t407;
    *(uint8_t*)0x7fff001fef3e = t408;
    *(uint8_t*)0x7fff001fef3d = t409;
    *(uint8_t*)0x7fff001fef3c = t410;
    *(uint8_t*)0x7fff001fef3b = t411;
    *(uint8_t*)0x7fff001fef3a = t412;
    *(uint8_t*)0x7fff001fef39 = t413;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t414;
    *(uint8_t*)0x7fff001fef46 = t415;
    *(uint8_t*)0x7fff001fef45 = t416;
    *(uint8_t*)0x7fff001fef44 = t417;
    *(uint8_t*)0x7fff001fef43 = t418;
    *(uint8_t*)0x7fff001fef42 = t419;
    *(uint8_t*)0x7fff001fef41 = t420;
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
    *(uint8_t*)0x7fff001fef67 = t421;
    *(uint8_t*)0x7fff001fef66 = t422;
    *(uint8_t*)0x7fff001fef65 = t423;
    *(uint8_t*)0x7fff001fef64 = t424;
    *(uint8_t*)0x7fff001fef63 = t425;
    *(uint8_t*)0x7fff001fef62 = t426;
    *(uint8_t*)0x7fff001fef61 = t427;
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
    *(uint8_t*)0x7fff001fef97 = t428;
    *(uint8_t*)0x7fff001fef96 = t429;
    *(uint8_t*)0x7fff001fef95 = t430;
    *(uint8_t*)0x7fff001fef94 = t431;
    *(uint8_t*)0x7fff001fef93 = t432;
    *(uint8_t*)0x7fff001fef92 = t433;
    *(uint8_t*)0x7fff001fef91 = t434;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t435;
    *(uint8_t*)0x7fff001fef9e = t436;
    *(uint8_t*)0x7fff001fef9d = t437;
    *(uint8_t*)0x7fff001fef9c = t438;
    *(uint8_t*)0x7fff001fef9b = t439;
    *(uint8_t*)0x7fff001fef9a = t440;
    *(uint8_t*)0x7fff001fef99 = t441;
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
    *(uint8_t*)0x7fff001fefb7 = t442;
    *(uint8_t*)0x7fff001fefb6 = t443;
    *(uint8_t*)0x7fff001fefb5 = t444;
    *(uint8_t*)0x7fff001fefb4 = t445;
    *(uint8_t*)0x7fff001fefb3 = t446;
    *(uint8_t*)0x7fff001fefb2 = t447;
    *(uint8_t*)0x7fff001fefb1 = t448;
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

    // 0x14046e7f2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14021165c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14021166a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14021167f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142b3b4fc: push rbp
    *(uint8_t*)0x7fff001fee37 = t421;
    *(uint8_t*)0x7fff001fee36 = t422;
    *(uint8_t*)0x7fff001fee35 = t423;
    *(uint8_t*)0x7fff001fee34 = t424;
    *(uint8_t*)0x7fff001fee33 = t425;
    *(uint8_t*)0x7fff001fee32 = t426;
    *(uint8_t*)0x7fff001fee31 = t427;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142b3b50b: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x142b3b517: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t449;
    *(uint8_t*)0x7fff001fedee = t450;
    *(uint8_t*)0x7fff001feded = t451;
    *(uint8_t*)0x7fff001fedec = t452;
    *(uint8_t*)0x7fff001fedeb = t453;
    *(uint8_t*)0x7fff001fedea = t454;
    *(uint8_t*)0x7fff001fede9 = t455;
    *(uint64_t*)0x7fff001fede8 = v2818;

    // 0x142b3b53d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xe1cb36c90b714357;

    // 0x142b3b550: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xe1cb36c90b714358;

    // 0x142b3b557: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2868;

    // 0x142b3b590: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x6d3e0edeeb3b93b3;

    // 0x142b3b5a7: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x6d3e0edeeb3b93b4;

    // 0x142b3b5ae: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2957;

    // 0x142b3b5cb: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x4888e870190e2620;

    // 0x142b3b5e3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3015;

    // 0x142b3b5ec: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t456;
    *(uint8_t*)0x7fff001fedf6 = t457;
    *(uint8_t*)0x7fff001fedf5 = t458;
    *(uint8_t*)0x7fff001fedf4 = t459;
    *(uint8_t*)0x7fff001fedf3 = t460;
    *(uint8_t*)0x7fff001fedf2 = t461;
    *(uint8_t*)0x7fff001fedf1 = t462;
    *(uint64_t*)0x7fff001fedf0 = v3052;

    // 0x142b3b5fd: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t463;
    *(uint8_t*)0x7fff001fedde = t464;
    *(uint8_t*)0x7fff001feddd = t465;
    *(uint8_t*)0x7fff001feddc = t466;
    *(uint8_t*)0x7fff001feddb = t467;
    *(uint8_t*)0x7fff001fedda = t468;
    *(uint8_t*)0x7fff001fedd9 = t469;
    *(uint64_t*)0x7fff001fedd8 = v3067;

    // 0x142b3b611: mov qword ptr [rbp - 0x150], rdi
    *(uint64_t*)0x7fff001fece0 = v3082;

    // 0x142b3b620: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t470;
    *(uint8_t*)0x7fff001fed16 = t471;
    *(uint8_t*)0x7fff001fed15 = t472;
    *(uint8_t*)0x7fff001fed14 = t473;
    *(uint8_t*)0x7fff001fed13 = t474;
    *(uint8_t*)0x7fff001fed12 = t475;
    *(uint8_t*)0x7fff001fed11 = t476;
    *(uint64_t*)0x7fff001fed10 = v3095;

    // 0x142b3b62f: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3108;

    // 0x142b3b63b: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t477;
    *(uint8_t*)0x7fff001fed06 = t478;
    *(uint8_t*)0x7fff001fed05 = t479;
    *(uint8_t*)0x7fff001fed04 = t480;
    *(uint8_t*)0x7fff001fed03 = t481;
    *(uint8_t*)0x7fff001fed02 = t482;
    *(uint8_t*)0x7fff001fed01 = t483;
    *(uint64_t*)0x7fff001fed00 = v3121;

    // 0x142b3b64a: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t484;
    *(uint8_t*)0x7fff001fecfe = t485;
    *(uint8_t*)0x7fff001fecfd = t486;
    *(uint8_t*)0x7fff001fecfc = t487;
    *(uint8_t*)0x7fff001fecfb = t488;
    *(uint8_t*)0x7fff001fecfa = t489;
    *(uint8_t*)0x7fff001fecf9 = t490;
    *(uint64_t*)0x7fff001fecf8 = v3134;

    // 0x142b3b659: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v3147;

    // 0x142b3b668: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t491;
    *(uint8_t*)0x7fff001fecee = t492;
    *(uint8_t*)0x7fff001feced = t493;
    *(uint8_t*)0x7fff001fecec = t494;
    *(uint8_t*)0x7fff001feceb = t495;
    *(uint8_t*)0x7fff001fecea = t496;
    *(uint8_t*)0x7fff001fece9 = t497;
    *(uint64_t*)0x7fff001fece8 = v3160;

    // 0x142b3b677: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3173;

    // 0x142b3b67f: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3186;

    // 0x142b3b6b6: mov r11d, r14d
    *(bytes<0>*)<sym> = t498;

    // 0x142b3b6c4: mov qword ptr [r15 + rax], r10
    *(uint8_t*)0x7fff001fee07 = t499;
    *(uint8_t*)0x7fff001fee06 = t500;
    *(uint8_t*)0x7fff001fee05 = t501;
    *(uint8_t*)0x7fff001fee04 = t502;
    *(uint8_t*)0x7fff001fee03 = t503;
    *(uint8_t*)0x7fff001fee02 = t504;
    *(uint8_t*)0x7fff001fee01 = t505;
    *(uint64_t*)0x7fff001fee00 = v3065;

    // 0x142b3b6cb: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t506;
    *(uint8_t*)0x7fff001fedfe = t507;
    *(uint8_t*)0x7fff001fedfd = t508;
    *(uint8_t*)0x7fff001fedfc = t509;
    *(uint8_t*)0x7fff001fedfb = t510;
    *(uint8_t*)0x7fff001fedfa = t511;
    *(uint8_t*)0x7fff001fedf9 = t512;
    *(uint64_t*)0x7fff001fedf8 = v3246;

    // 0x142b3b6cf: mov qword ptr [rbp - 0x128], r12
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x142b3b709: mov qword ptr [r12 + r13], r10
    *(uint8_t*)0x7fff001fee07 = t499;
    *(uint8_t*)0x7fff001fee06 = t500;
    *(uint8_t*)0x7fff001fee05 = t501;
    *(uint8_t*)0x7fff001fee04 = t502;
    *(uint8_t*)0x7fff001fee03 = t503;
    *(uint8_t*)0x7fff001fee02 = t504;
    *(uint8_t*)0x7fff001fee01 = t505;
    *(uint64_t*)0x7fff001fee00 = v3065;

    // 0x142b3b741: mov qword ptr [rax + r12], r10
    *(uint8_t*)0x7fff001fee07 = t499;
    *(uint8_t*)0x7fff001fee06 = t500;
    *(uint8_t*)0x7fff001fee05 = t501;
    *(uint8_t*)0x7fff001fee04 = t502;
    *(uint8_t*)0x7fff001fee03 = t503;
    *(uint8_t*)0x7fff001fee02 = t504;
    *(uint8_t*)0x7fff001fee01 = t505;
    *(uint64_t*)0x7fff001fee00 = v3065;

    // 0x142b3b776: mov qword ptr [rcx + rax], r10
    *(uint8_t*)0x7fff001fee07 = t499;
    *(uint8_t*)0x7fff001fee06 = t500;
    *(uint8_t*)0x7fff001fee05 = t501;
    *(uint8_t*)0x7fff001fee04 = t502;
    *(uint8_t*)0x7fff001fee03 = t503;
    *(uint8_t*)0x7fff001fee02 = t504;
    *(uint8_t*)0x7fff001fee01 = t505;
    *(uint64_t*)0x7fff001fee00 = v3065;

    // 0x142b3b799: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t513;
    *(uint8_t*)0x7fff001fed26 = t514;
    *(uint8_t*)0x7fff001fed25 = t515;
    *(uint8_t*)0x7fff001fed24 = t516;
    *(uint8_t*)0x7fff001fed23 = t517;
    *(uint8_t*)0x7fff001fed22 = t518;
    *(uint8_t*)0x7fff001fed21 = t519;
    *(uint64_t*)0x7fff001fed20 = v3524;

    // 0x142b3b7a0: mov qword ptr [r11 + r15], rax
    *(uint8_t*)0x7fff001fee07 = t513;
    *(uint8_t*)0x7fff001fee06 = t514;
    *(uint8_t*)0x7fff001fee05 = t515;
    *(uint8_t*)0x7fff001fee04 = t516;
    *(uint8_t*)0x7fff001fee03 = t517;
    *(uint8_t*)0x7fff001fee02 = t518;
    *(uint8_t*)0x7fff001fee01 = t519;
    *(uint64_t*)0x7fff001fee00 = v3524;

    // 0x142b3b7dc: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v3598;

    // 0x142b3b855: mov qword ptr [r9 + rax], rcx
    *(uint64_t*)0x7fff001fee00 = v3714;

    // 0x142b3b895: cmp r8d, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b3b8af: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b3b8de: mov qword ptr [rbp - 0x108], r9
    *(uint64_t*)0x7fff001fed28 = v3920;

    // 0x142b3b919: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x33f66;

    // 0x142b3b920: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x19fb3;

    // 0x142b3b92e: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v4061;

    // 0x142b3ba5b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x5812db03e5a66b68;

    // 0x142b3ba93: mov qword ptr [rbp - 0x100], r11
    *(uint64_t*)0x7fff001fed30 = v4471;

    // 0x142b3bb33: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4661;

    // 0x142b3bb4b: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v4693;

    // 0x142b3bb96: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v4787;

    // 0x142b3bbce: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4851;

    // 0x142b3bbdc: mov qword ptr [rbp - 0xf0], rbx
    *(uint64_t*)0x7fff001fed40 = v4880;

    // 0x142b3bc8d: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v5089;

    // 0x142b3bcab: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v5127;

    // 0x142b3bccc: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5166;

    // 0x142b3bd1e: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v5268;

    // 0x142b3bd59: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5332;

    // 0x142b3bd67: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v5363;

    // 0x142b3be6b: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v4642;

    // 0x142b3be94: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v5714;

    // 0x142b3bed8: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v5807;

    // 0x142b3bf0f: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed78 = v5789;

    // 0x142b3bf1d: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v5910;

    // 0x142b3bf3a: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v5945;

    // 0x142b3bf63: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v6007;

    // 0x142b3bf71: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v6029;

    // 0x142b3bf7f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t520;
    *(uint8_t*)0x7fff001fedde = t521;
    *(uint8_t*)0x7fff001feddd = t522;
    *(uint8_t*)0x7fff001feddc = t523;
    *(uint8_t*)0x7fff001feddb = t524;
    *(uint8_t*)0x7fff001fedda = t525;
    *(uint8_t*)0x7fff001fedd9 = t526;
    *(uint64_t*)0x7fff001fedd8 = v6059;

    // 0x142b3bfbf: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v6129;

    // 0x142b3bfdd: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t527;
    *(uint8_t*)0x7fff001fedf6 = t528;
    *(uint8_t*)0x7fff001fedf5 = t529;
    *(uint8_t*)0x7fff001fedf4 = t530;
    *(uint8_t*)0x7fff001fedf3 = t531;
    *(uint8_t*)0x7fff001fedf2 = t532;
    *(uint8_t*)0x7fff001fedf1 = t533;
    *(uint64_t*)0x7fff001fedf0 = v6188;

    // 0x142b3c031: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v6323;

    // 0x142b3c052: cmp esi, r13d
    *(bytes<0>*)<sym> = 0xfc43cdba;

    // 0x142b3c05b: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b3c061: mov dword ptr [rbp - 0x5c], eax
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x142b3c067: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b3c070: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x246;

    // 0x142b3c076: cmp edx, r14d
    *(bytes<0>*)<sym> = 0xff8;

    // 0x142b3c0ac: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b3c0cd: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0x28390a3;

    // 0x142b3c0ec: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0xf28390a3;

    // 0x142b3c108: cmp r13d, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b3c115: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b3c12e: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b3c144: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b3c15d: mov dword ptr [r9 + r14], r15d
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x142b3c161: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b3c291: mov qword ptr [r12], r14
    *(uint64_t*)0x7fff001fee40 = v7141;

    // 0x142b3c299: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t534;
    *(uint8_t*)0x7fff001fee4e = t535;
    *(uint8_t*)0x7fff001fee4d = t536;
    *(uint8_t*)0x7fff001fee4c = t537;
    *(uint8_t*)0x7fff001fee4b = t538;
    *(uint8_t*)0x7fff001fee4a = t539;
    *(uint8_t*)0x7fff001fee49 = t540;
    *(uint64_t*)0x7fff001fee48 = v7154;

    // 0x142b3c2a2: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t541;
    *(uint8_t*)0x7fff001fee76 = t542;
    *(uint8_t*)0x7fff001fee75 = t543;
    *(uint8_t*)0x7fff001fee74 = t544;
    *(uint8_t*)0x7fff001fee73 = t545;
    *(uint8_t*)0x7fff001fee72 = t546;
    *(uint8_t*)0x7fff001fee71 = t547;
    *(uint64_t*)0x7fff001fee70 = v7167;

    // 0x142b3c2a7: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t548;
    *(uint8_t*)0x7fff001fef2e = t549;
    *(uint8_t*)0x7fff001fef2d = t550;
    *(uint8_t*)0x7fff001fef2c = t551;
    *(uint8_t*)0x7fff001fef2b = t552;
    *(uint8_t*)0x7fff001fef2a = t553;
    *(uint8_t*)0x7fff001fef29 = t554;
    *(uint64_t*)0x7fff001fef28 = v6932;

    // 0x142b3c2af: mov qword ptr [r12 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v7027;

    // 0x142b3c2b7: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t555;
    *(uint8_t*)0x7fff001fef3e = t556;
    *(uint8_t*)0x7fff001fef3d = t557;
    *(uint8_t*)0x7fff001fef3c = t558;
    *(uint8_t*)0x7fff001fef3b = t559;
    *(uint8_t*)0x7fff001fef3a = t560;
    *(uint8_t*)0x7fff001fef39 = t561;
    *(uint64_t*)0x7fff001fef38 = v7094;

    // 0x142b3c2df: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t562;
    *(uint8_t*)0x7fff001fef46 = t563;
    *(uint8_t*)0x7fff001fef45 = t564;
    *(uint8_t*)0x7fff001fef44 = t565;
    *(uint8_t*)0x7fff001fef43 = t566;
    *(uint8_t*)0x7fff001fef42 = t567;
    *(uint8_t*)0x7fff001fef41 = t568;
    *(uint64_t*)0x7fff001fef40 = v7253;

    // 0x142b3c303: mov qword ptr [r12 + 0x128], rcx
    *(uint64_t*)0x7fff001fef68 = v7284;

    // 0x142b3c384: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t569;
    *(uint8_t*)0x7fff001fefb6 = t570;
    *(uint8_t*)0x7fff001fefb5 = t571;
    *(uint8_t*)0x7fff001fefb4 = t572;
    *(uint8_t*)0x7fff001fefb3 = t573;
    *(uint8_t*)0x7fff001fefb2 = t574;
    *(uint8_t*)0x7fff001fefb1 = t575;
    *(uint64_t*)0x7fff001fefb0 = v7447;

    // 0x142b3c406: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7580;

    // 0x142b3c418: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7599;

    // 0x142b3c434: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7622;

    // 0x1418b7a8a: push rbp
    *(uint8_t*)0x7fff001fee37 = t576;
    *(uint8_t*)0x7fff001fee36 = t577;
    *(uint8_t*)0x7fff001fee35 = t578;
    *(uint8_t*)0x7fff001fee34 = t579;
    *(uint8_t*)0x7fff001fee33 = t580;
    *(uint8_t*)0x7fff001fee32 = t581;
    *(uint8_t*)0x7fff001fee31 = t582;
    *(uint64_t*)0x7fff001fee30 = v7861;

    // 0x1418b7a9d: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t583;
    *(uint8_t*)0x7fff001fec7e = t584;
    *(uint8_t*)0x7fff001fec7d = t585;
    *(uint8_t*)0x7fff001fec7c = t586;
    *(uint8_t*)0x7fff001fec7b = t587;
    *(uint8_t*)0x7fff001fec7a = t588;
    *(uint8_t*)0x7fff001fec79 = t589;
    *(uint64_t*)0x7fff001fec78 = v7888;

    // 0x1418b7ac5: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t590;
    *(uint8_t*)0x7fff001fed1e = t591;
    *(uint8_t*)0x7fff001fed1d = t592;
    *(uint8_t*)0x7fff001fed1c = t593;
    *(uint8_t*)0x7fff001fed1b = t594;
    *(uint8_t*)0x7fff001fed1a = t595;
    *(uint8_t*)0x7fff001fed19 = t596;
    *(uint64_t*)0x7fff001fed18 = v7907;

    // 0x1418b7af1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x77f04fbcdce85cc3;

    // 0x1418b7b04: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x77f04fbcdce85cc4;

    // 0x1418b7b19: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xdcf0d68583ad9f0e;

    // 0x1418b7b1f: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v7994;

    // 0x1418b7b2d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xdcf0d68583ad9f0d;

    // 0x1418b7b3c: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v7975;

    // 0x1418b7b5a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t597;
    *(uint8_t*)0x7fff001fedfe = t598;
    *(uint8_t*)0x7fff001fedfd = t599;
    *(uint8_t*)0x7fff001fedfc = t600;
    *(uint8_t*)0x7fff001fedfb = t601;
    *(uint8_t*)0x7fff001fedfa = t602;
    *(uint8_t*)0x7fff001fedf9 = t603;
    *(uint64_t*)0x7fff001fedf8 = v8060;

    // 0x1418b7b72: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t604;
    *(uint8_t*)0x7fff001fee06 = t605;
    *(uint8_t*)0x7fff001fee05 = t606;
    *(uint8_t*)0x7fff001fee04 = t607;
    *(uint8_t*)0x7fff001fee03 = t608;
    *(uint8_t*)0x7fff001fee02 = t609;
    *(uint8_t*)0x7fff001fee01 = t610;
    *(uint64_t*)0x7fff001fee00 = v8083;

    // 0x1418b7b80: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t611;
    *(uint8_t*)0x7fff001fee16 = t612;
    *(uint8_t*)0x7fff001fee15 = t613;
    *(uint8_t*)0x7fff001fee14 = t614;
    *(uint8_t*)0x7fff001fee13 = t615;
    *(uint8_t*)0x7fff001fee12 = t616;
    *(uint8_t*)0x7fff001fee11 = t617;
    *(uint64_t*)0x7fff001fee10 = v8106;

    // 0x1418b7b94: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v8135;

    // 0x1418b7bae: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t618;
    *(uint8_t*)0x7fff001fee0e = t619;
    *(uint8_t*)0x7fff001fee0d = t620;
    *(uint8_t*)0x7fff001fee0c = t621;
    *(uint8_t*)0x7fff001fee0b = t622;
    *(uint8_t*)0x7fff001fee0a = t623;
    *(uint8_t*)0x7fff001fee09 = t624;
    *(uint64_t*)0x7fff001fee08 = v7901;

    // 0x1418b7bba: mov qword ptr [rbp - 0x1b0], r10
    *(uint8_t*)0x7fff001fec87 = t625;
    *(uint8_t*)0x7fff001fec86 = t626;
    *(uint8_t*)0x7fff001fec85 = t627;
    *(uint8_t*)0x7fff001fec84 = t628;
    *(uint8_t*)0x7fff001fec83 = t629;
    *(uint8_t*)0x7fff001fec82 = t630;
    *(uint8_t*)0x7fff001fec81 = t631;
    *(uint64_t*)0x7fff001fec80 = v8186;

    // 0x1418b7bd2: mov qword ptr [rbp - 0x140], rsi
    *(uint64_t*)0x7fff001fecf0 = v8215;

    // 0x1418b7bde: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t632;
    *(uint8_t*)0x7fff001fed46 = t633;
    *(uint8_t*)0x7fff001fed45 = t634;
    *(uint8_t*)0x7fff001fed44 = t635;
    *(uint8_t*)0x7fff001fed43 = t636;
    *(uint8_t*)0x7fff001fed42 = t637;
    *(uint8_t*)0x7fff001fed41 = t638;
    *(uint64_t*)0x7fff001fed40 = v8228;

    // 0x1418b7bea: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v8241;

    // 0x1418b7bf3: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t639;
    *(uint8_t*)0x7fff001fecae = t640;
    *(uint8_t*)0x7fff001fecad = t641;
    *(uint8_t*)0x7fff001fecac = t642;
    *(uint8_t*)0x7fff001fecab = t643;
    *(uint8_t*)0x7fff001fecaa = t644;
    *(uint8_t*)0x7fff001feca9 = t645;
    *(uint64_t*)0x7fff001feca8 = v8254;

    // 0x1418b7c02: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t646;
    *(uint8_t*)0x7fff001feca6 = t647;
    *(uint8_t*)0x7fff001feca5 = t648;
    *(uint8_t*)0x7fff001feca4 = t649;
    *(uint8_t*)0x7fff001feca3 = t650;
    *(uint8_t*)0x7fff001feca2 = t651;
    *(uint8_t*)0x7fff001feca1 = t652;
    *(uint64_t*)0x7fff001feca0 = v8267;

    // 0x1418b7c11: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v8280;

    // 0x1418b7c1d: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v8293;

    // 0x1418b7c2c: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v8306;

    // 0x1418b7c3b: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = t653;
    *(uint8_t*)0x7fff001fec96 = t654;
    *(uint8_t*)0x7fff001fec95 = t655;
    *(uint8_t*)0x7fff001fec94 = t656;
    *(uint8_t*)0x7fff001fec93 = t657;
    *(uint8_t*)0x7fff001fec92 = t658;
    *(uint8_t*)0x7fff001fec91 = t659;
    *(uint64_t*)0x7fff001fec90 = v8319;

    // 0x1418b7c4a: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v8332;

    // 0x1418b7c59: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t660;
    *(uint8_t*)0x7fff001fed26 = t661;
    *(uint8_t*)0x7fff001fed25 = t662;
    *(uint8_t*)0x7fff001fed24 = t663;
    *(uint8_t*)0x7fff001fed23 = t664;
    *(uint8_t*)0x7fff001fed22 = t665;
    *(uint8_t*)0x7fff001fed21 = t666;
    *(uint64_t*)0x7fff001fed20 = v8345;

    // 0x1418b7c68: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t667;
    *(uint8_t*)0x7fff001fecfe = t668;
    *(uint8_t*)0x7fff001fecfd = t669;
    *(uint8_t*)0x7fff001fecfc = t670;
    *(uint8_t*)0x7fff001fecfb = t671;
    *(uint8_t*)0x7fff001fecfa = t672;
    *(uint8_t*)0x7fff001fecf9 = t673;
    *(uint64_t*)0x7fff001fecf8 = v8358;

    // 0x1418b7c81: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v8375;

    // 0x1418b7cf5: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v8500;

    // 0x1418b7d09: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v8520;

    // 0x1418b7d10: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = t674;
    *(uint8_t*)0x7fff001fed36 = t675;
    *(uint8_t*)0x7fff001fed35 = t676;
    *(uint8_t*)0x7fff001fed34 = t677;
    *(uint8_t*)0x7fff001fed33 = t678;
    *(uint8_t*)0x7fff001fed32 = t679;
    *(uint8_t*)0x7fff001fed31 = t680;
    *(uint64_t*)0x7fff001fed30 = v8539;

    // 0x1418b7d1a: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = t681;
    *(uint8_t*)0x7fff001fecbe = t682;
    *(uint8_t*)0x7fff001fecbd = t683;
    *(uint8_t*)0x7fff001fecbc = t684;
    *(uint8_t*)0x7fff001fecbb = t685;
    *(uint8_t*)0x7fff001fecba = t686;
    *(uint8_t*)0x7fff001fecb9 = t687;
    *(uint64_t*)0x7fff001fecb8 = v8558;

    // 0x1418b7d24: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t688;
    *(uint8_t*)0x7fff001fedee = t689;
    *(uint8_t*)0x7fff001feded = t690;
    *(uint8_t*)0x7fff001fedec = t691;
    *(uint8_t*)0x7fff001fedeb = t692;
    *(uint8_t*)0x7fff001fedea = t693;
    *(uint8_t*)0x7fff001fede9 = t694;
    *(uint64_t*)0x7fff001fede8 = v8577;

    // 0x1418b7d37: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf781b148c93847a6;

    // 0x1418b7d48: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v8394;

    // 0x1418b7d74: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v8483;

    // 0x1418b7d85: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1bc10dfa187c7b26;

    // 0x1418b7d92: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1418b7dcb: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x2e1ba6432e077994;

    // 0x1418b7dd6: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1418b7e18: cmp eax, esi
    *(bytes<0>*)<sym> = 0x128;

    // 0x1418b7e33: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b7ee3: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v9110;

    // 0x1418b7eee: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v9125;

    // 0x1418b7f04: cmp edx, eax
    *(bytes<0>*)<sym> = 0xbdb587;

    // 0x1418b7f2c: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0xcb;
    *(uint8_t*)0x7fff001fecb2 = 0x9e;
    *(uint8_t*)0x7fff001fecb1 = 0x95;
    *(uint64_t*)0x7fff001fecb0 = v9203;

    // 0x1418b7f36: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x7f;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x1f;
    *(uint8_t*)0x7fff001fec99 = 0xee;
    *(uint64_t*)0x7fff001fec98 = v7139;

    // 0x1418b7f40: cmp r15d, eax
    *(bytes<0>*)<sym> = 0xff2c12a1;

    // 0x1418b7f4e: cmp ecx, 0x86935b
    *(bytes<0>*)<sym> = 0xffd3ed5f;

    // 0x1418b7fcc: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v8809;

    // 0x1418b8014: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v9504;

    // 0x1418b801c: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v9519;

    // 0x1418b8024: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v9534;

    // 0x1418b8041: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2d2189e0f98aaa6e;

    // 0x1418b8048: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v9575;

    // 0x1418b805c: mov qword ptr [rbp - 0x128], r13
    *(uint64_t*)0x7fff001fed08 = v7903;

    // 0x1418b806e: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t695;
    *(uint8_t*)0x7fff001fed4e = t696;
    *(uint8_t*)0x7fff001fed4d = t697;
    *(uint8_t*)0x7fff001fed4c = t698;
    *(uint8_t*)0x7fff001fed4b = t699;
    *(uint8_t*)0x7fff001fed4a = t700;
    *(uint8_t*)0x7fff001fed49 = t701;
    *(uint64_t*)0x7fff001fed48 = v9612;

    // 0x1418b80a1: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x70;
    *(uint8_t*)0x7fff001fecc6 = 0x5f;
    *(uint8_t*)0x7fff001fecc5 = 0x9;
    *(uint8_t*)0x7fff001fecc4 = 0x27;
    *(uint8_t*)0x7fff001fecc3 = 0x81;
    *(uint8_t*)0x7fff001fecc2 = 0xa5;
    *(uint8_t*)0x7fff001fecc1 = 0xa3;
    *(uint64_t*)0x7fff001fecc0 = v9659;

    // 0x1418b812b: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x8576fa83d46faef5;

    // 0x1418b8165: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v9824;

    // 0x1418b8176: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x7b29a7da099a5bd4;

    // 0x1418b818b: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1418b81c9: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x6c8cdefe555001ea;

    // 0x1418b81d7: mov word ptr [rbp - 0xb8], dx
    *(uint16_t*)0x7fff001fed78 = 0xb587;

    // 0x1418b81ee: mov dword ptr [rbp - 0x11c], ecx
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x1418b822f: mov qword ptr [rbp - 0x158], rdi
    *(uint64_t*)0x7fff001fecd8 = v10111;

    // 0x1418b8287: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t702;
    *(uint8_t*)0x7fff001fed9e = t703;
    *(uint8_t*)0x7fff001fed9d = t704;
    *(uint8_t*)0x7fff001fed9c = t705;
    *(uint8_t*)0x7fff001fed9b = t706;
    *(uint8_t*)0x7fff001fed9a = t707;
    *(uint8_t*)0x7fff001fed99 = t708;
    *(uint64_t*)0x7fff001fed98 = v10219;

    // 0x1418b82b2: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v10257;

    // 0x1418b8302: mov qword ptr [rbp - 0x168], r9
    *(uint64_t*)0x7fff001fecc8 = v10332;

    // 0x1418b831b: mov qword ptr [rbp - 0xe0], r10
    *(uint64_t*)0x7fff001fed50 = v10383;

    // 0x1418b8367: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t709;
    *(uint8_t*)0x7fff001fed96 = t710;
    *(uint8_t*)0x7fff001fed95 = t711;
    *(uint8_t*)0x7fff001fed94 = t712;
    *(uint8_t*)0x7fff001fed93 = t713;
    *(uint8_t*)0x7fff001fed92 = t714;
    *(uint8_t*)0x7fff001fed91 = t715;
    *(uint64_t*)0x7fff001fed90 = v10481;

    // 0x1418b844d: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t716;
    *(uint8_t*)0x7fff001fed4e = t717;
    *(uint8_t*)0x7fff001fed4d = t718;
    *(uint8_t*)0x7fff001fed4c = t719;
    *(uint8_t*)0x7fff001fed4b = t720;
    *(uint8_t*)0x7fff001fed4a = t721;
    *(uint8_t*)0x7fff001fed49 = t722;
    *(uint64_t*)0x7fff001fed48 = v10730;

    // 0x1418b84a0: mov word ptr [rcx + r8], si
    *(uint16_t*)0x7fff001feda8 = 0xb587;

    // 0x1418b84eb: cmp rbx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b84f4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b8513: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v10973;

    // 0x1418b853e: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v10964;

    // 0x1418b858c: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v11131;

    // 0x1418b86b0: mov qword ptr [rcx + r8], rdi
    *(uint64_t*)0x7fff001feda8 = v11421;

    // 0x1418b86cd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xae5e5d3b95a13479;

    // 0x1418b86fe: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v11559;

    // 0x1418b87d6: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v11817;

    // 0x1418b87f9: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v11865;

    // 0x1418b8841: mov qword ptr [rcx + r11], r14
    *(uint8_t*)0x5f7 = t723;
    *(uint8_t*)0x5f6 = t724;
    *(uint8_t*)0x5f5 = t725;
    *(uint8_t*)0x5f4 = t726;
    *(uint8_t*)0x5f3 = t727;
    *(uint8_t*)0x5f2 = t728;
    *(uint8_t*)0x5f1 = t729;
    *(uint64_t*)0x5f0 = v11922;

    // 0x1418b8848: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v11937;

    // 0x1418b88e6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v12136;

    // 0x1418b8903: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v12176;

    // 0x1418b8949: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v12249;

    // 0x1418b898c: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v12329;

    // 0x1418b89e3: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v12446;

    // 0x1418b8b15: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v12794;

    // 0x1418b8b6f: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v12894;

    // 0x1418b8bb0: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v12986;

    // 0x1418b8bea: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v13046;

    // 0x1418b8bf8: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v13066;

    // 0x1418b8cb8: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t730;
    *(uint8_t*)0x7fff001fed46 = t731;
    *(uint8_t*)0x7fff001fed45 = t732;
    *(uint8_t*)0x7fff001fed44 = t733;
    *(uint8_t*)0x7fff001fed43 = t734;
    *(uint8_t*)0x7fff001fed42 = t735;
    *(uint8_t*)0x7fff001fed41 = t736;
    *(uint64_t*)0x7fff001fed40 = v13310;

    // 0x1418b8cf0: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v13352;

    // 0x1418b8d5d: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t737;
    *(uint8_t*)0x7fff001fed36 = t738;
    *(uint8_t*)0x7fff001fed35 = t739;
    *(uint8_t*)0x7fff001fed34 = t740;
    *(uint8_t*)0x7fff001fed33 = t741;
    *(uint8_t*)0x7fff001fed32 = t742;
    *(uint8_t*)0x7fff001fed31 = t743;
    *(uint64_t*)0x7fff001fed30 = v13527;

    // 0x1418b8d9d: mov dword ptr [rbp - 0xf8], ecx
    *(uint32_t*)0x7fff001fed38 = 0x1;

    // 0x1418b8dcc: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v13657;

    // 0x1418b8e7d: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t744;
    *(uint8_t*)0x7fff001fede6 = t745;
    *(uint8_t*)0x7fff001fede5 = t746;
    *(uint8_t*)0x7fff001fede4 = t747;
    *(uint8_t*)0x7fff001fede3 = t748;
    *(uint8_t*)0x7fff001fede2 = t749;
    *(uint8_t*)0x7fff001fede1 = t750;
    *(uint64_t*)0x7fff001fede0 = v13834;

    // 0x1418b8e9d: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v13455;

    // 0x1418b8ef4: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v13304;

    // 0x1418b906d: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t751;
    *(uint8_t*)0x7fff001fee0e = t752;
    *(uint8_t*)0x7fff001fee0d = t753;
    *(uint8_t*)0x7fff001fee0c = t754;
    *(uint8_t*)0x7fff001fee0b = t755;
    *(uint8_t*)0x7fff001fee0a = t756;
    *(uint8_t*)0x7fff001fee09 = t757;
    *(uint64_t*)0x7fff001fee08 = v14433;

    // 0x1418b9109: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t758;
    *(uint8_t*)0x7fff001fedb6 = t759;
    *(uint8_t*)0x7fff001fedb5 = t760;
    *(uint8_t*)0x7fff001fedb4 = t761;
    *(uint8_t*)0x7fff001fedb3 = t762;
    *(uint8_t*)0x7fff001fedb2 = t763;
    *(uint8_t*)0x7fff001fedb1 = t764;
    *(uint64_t*)0x7fff001fedb0 = v14593;

    // 0x1418b9117: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t765;
    *(uint8_t*)0x7fff001fedc6 = t766;
    *(uint8_t*)0x7fff001fedc5 = t767;
    *(uint8_t*)0x7fff001fedc4 = t768;
    *(uint8_t*)0x7fff001fedc3 = t769;
    *(uint8_t*)0x7fff001fedc2 = t770;
    *(uint8_t*)0x7fff001fedc1 = t771;
    *(uint64_t*)0x7fff001fedc0 = v14614;

    // 0x1418b911e: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t772;
    *(uint8_t*)0x7fff001fed26 = t773;
    *(uint8_t*)0x7fff001fed25 = t774;
    *(uint8_t*)0x7fff001fed24 = t775;
    *(uint8_t*)0x7fff001fed23 = t776;
    *(uint8_t*)0x7fff001fed22 = t777;
    *(uint8_t*)0x7fff001fed21 = t778;
    *(uint64_t*)0x7fff001fed20 = v14633;

    // 0x1418b913c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t779;
    *(uint8_t*)0x7fff001fee26 = t780;
    *(uint8_t*)0x7fff001fee25 = t781;
    *(uint8_t*)0x7fff001fee24 = t782;
    *(uint8_t*)0x7fff001fee23 = t783;
    *(uint8_t*)0x7fff001fee22 = t784;
    *(uint8_t*)0x7fff001fee21 = t785;
    *(uint64_t*)0x7fff001fee20 = v14660;

    // 0x1418b9143: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t786;
    *(uint8_t*)0x7fff001fedbe = t787;
    *(uint8_t*)0x7fff001fedbd = t788;
    *(uint8_t*)0x7fff001fedbc = t789;
    *(uint8_t*)0x7fff001fedbb = t790;
    *(uint8_t*)0x7fff001fedba = t791;
    *(uint8_t*)0x7fff001fedb9 = t792;
    *(uint64_t*)0x7fff001fedb8 = v14675;

    // 0x1418b914f: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v14702;

    // 0x1418b91ad: cmp r15d, esi
    *(bytes<0>*)<sym> = 0xffd5fcfa;

    // 0x1418b91b4: cmp esi, ecx
    *(bytes<0>*)<sym> = 0xffd709eb;

    // 0x1418b91d5: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x60f = 0x0;
    *(uint8_t*)0x60e = 0x0;
    *(uint8_t*)0x60d = 0x0;
    *(uint8_t*)0x60c = 0x0;
    *(uint8_t*)0x60b = 0x0;
    *(uint8_t*)0x60a = 0x0;
    *(uint8_t*)0x609 = 0x0;
    *(uint64_t*)0x608 = v14874;

    // 0x1418b9210: cmp eax, 0x796ca5
    *(bytes<0>*)<sym> = 0xff9550b5;

    // 0x1418b921c: cmp esi, r13d
    *(bytes<0>*)<sym> = 0xff8fd7f3;

    // 0x1418b9226: cmp r13d, r14d
    *(bytes<0>*)<sym> = 0xffbc7d6f;

    // 0x1418b9237: mov qword ptr [rcx], rbx
    *(uint64_t*)0x7fff001fee40 = v15049;

    // 0x1418b9241: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t793;
    *(uint8_t*)0x7fff001fee4e = t794;
    *(uint8_t*)0x7fff001fee4d = t795;
    *(uint8_t*)0x7fff001fee4c = t796;
    *(uint8_t*)0x7fff001fee4b = t797;
    *(uint8_t*)0x7fff001fee4a = t798;
    *(uint8_t*)0x7fff001fee49 = t799;
    *(uint64_t*)0x7fff001fee48 = v15062;

    // 0x1418b924c: mov qword ptr [rcx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t800;
    *(uint8_t*)0x7fff001fee76 = t801;
    *(uint8_t*)0x7fff001fee75 = t802;
    *(uint8_t*)0x7fff001fee74 = t803;
    *(uint8_t*)0x7fff001fee73 = t804;
    *(uint8_t*)0x7fff001fee72 = t805;
    *(uint8_t*)0x7fff001fee71 = t806;
    *(uint64_t*)0x7fff001fee70 = v15075;

    // 0x1418b9254: mov qword ptr [rcx + 0x48], rsi
    *(uint64_t*)0x7fff001fee88 = v15088;

    // 0x1418b925c: mov qword ptr [rcx + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t807;
    *(uint8_t*)0x7fff001fee96 = t808;
    *(uint8_t*)0x7fff001fee95 = t809;
    *(uint8_t*)0x7fff001fee94 = t810;
    *(uint8_t*)0x7fff001fee93 = t811;
    *(uint8_t*)0x7fff001fee92 = t812;
    *(uint8_t*)0x7fff001fee91 = t813;
    *(uint64_t*)0x7fff001fee90 = v15101;

    // 0x1418b9260: mov qword ptr [rcx + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t814;
    *(uint8_t*)0x7fff001feece = t815;
    *(uint8_t*)0x7fff001feecd = t816;
    *(uint8_t*)0x7fff001feecc = t817;
    *(uint8_t*)0x7fff001feecb = t818;
    *(uint8_t*)0x7fff001feeca = t819;
    *(uint8_t*)0x7fff001feec9 = t820;
    *(uint64_t*)0x7fff001feec8 = v14002;

    // 0x1418b9267: mov qword ptr [rcx + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t821;
    *(uint8_t*)0x7fff001fef2e = t822;
    *(uint8_t*)0x7fff001fef2d = t823;
    *(uint8_t*)0x7fff001fef2c = t824;
    *(uint8_t*)0x7fff001fef2b = t825;
    *(uint8_t*)0x7fff001fef2a = t826;
    *(uint8_t*)0x7fff001fef29 = t827;
    *(uint64_t*)0x7fff001fef28 = v14182;

    // 0x1418b926e: mov qword ptr [rcx + 0xf0], r11
    *(uint64_t*)0x7fff001fef30 = v14372;

    // 0x1418b9279: mov qword ptr [rcx + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t828;
    *(uint8_t*)0x7fff001fef3e = t829;
    *(uint8_t*)0x7fff001fef3d = t830;
    *(uint8_t*)0x7fff001fef3c = t831;
    *(uint8_t*)0x7fff001fef3b = t832;
    *(uint8_t*)0x7fff001fef3a = t833;
    *(uint8_t*)0x7fff001fef39 = t834;
    *(uint64_t*)0x7fff001fef38 = v15147;

    // 0x1418b9284: mov qword ptr [rcx + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t835;
    *(uint8_t*)0x7fff001fef46 = t836;
    *(uint8_t*)0x7fff001fef45 = t837;
    *(uint8_t*)0x7fff001fef44 = t838;
    *(uint8_t*)0x7fff001fef43 = t839;
    *(uint8_t*)0x7fff001fef42 = t840;
    *(uint8_t*)0x7fff001fef41 = t841;
    *(uint64_t*)0x7fff001fef40 = v15160;

    // 0x1418b928b: mov qword ptr [rcx + 0x128], r9
    *(uint64_t*)0x7fff001fef68 = v14528;

    // 0x1418b9299: mov qword ptr [rcx + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t842;
    *(uint8_t*)0x7fff001fef96 = t843;
    *(uint8_t*)0x7fff001fef95 = t844;
    *(uint8_t*)0x7fff001fef94 = t845;
    *(uint8_t*)0x7fff001fef93 = t846;
    *(uint8_t*)0x7fff001fef92 = t847;
    *(uint8_t*)0x7fff001fef91 = t848;
    *(uint64_t*)0x7fff001fef90 = v15184;

    // 0x1418b92a4: mov qword ptr [rcx + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t849;
    *(uint8_t*)0x7fff001fef9e = t850;
    *(uint8_t*)0x7fff001fef9d = t851;
    *(uint8_t*)0x7fff001fef9c = t852;
    *(uint8_t*)0x7fff001fef9b = t853;
    *(uint8_t*)0x7fff001fef9a = t854;
    *(uint8_t*)0x7fff001fef99 = t855;
    *(uint64_t*)0x7fff001fef98 = v15197;

    // 0x1418b9321: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t856;
    *(uint8_t*)0x7fff001fefb6 = t857;
    *(uint8_t*)0x7fff001fefb5 = t858;
    *(uint8_t*)0x7fff001fefb4 = t859;
    *(uint8_t*)0x7fff001fefb3 = t860;
    *(uint8_t*)0x7fff001fefb2 = t861;
    *(uint8_t*)0x7fff001fefb1 = t862;
    *(uint64_t*)0x7fff001fefb0 = v15358;

    // 0x1418b9374: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v15435;

    // 0x140b9cd4a: push rbp
    *(uint8_t*)0x7fff001fee37 = t863;
    *(uint8_t*)0x7fff001fee36 = t864;
    *(uint8_t*)0x7fff001fee35 = t865;
    *(uint8_t*)0x7fff001fee34 = t866;
    *(uint8_t*)0x7fff001fee33 = t867;
    *(uint8_t*)0x7fff001fee32 = t868;
    *(uint8_t*)0x7fff001fee31 = t869;
    *(uint64_t*)0x7fff001fee30 = v15682;

    // 0x140b9cd59: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v15709;

    // 0x140b9cd62: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t870;
    *(uint8_t*)0x7fff001fedbe = t871;
    *(uint8_t*)0x7fff001fedbd = t872;
    *(uint8_t*)0x7fff001fedbc = t873;
    *(uint8_t*)0x7fff001fedbb = t874;
    *(uint8_t*)0x7fff001fedba = t875;
    *(uint8_t*)0x7fff001fedb9 = t876;
    *(uint64_t*)0x7fff001fedb8 = v15722;

    // 0x140b9cd6b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t877;
    *(uint8_t*)0x7fff001fedae = t878;
    *(uint8_t*)0x7fff001fedad = t879;
    *(uint8_t*)0x7fff001fedac = t880;
    *(uint8_t*)0x7fff001fedab = t881;
    *(uint8_t*)0x7fff001fedaa = t882;
    *(uint8_t*)0x7fff001feda9 = t883;
    *(uint64_t*)0x7fff001feda8 = v15735;

    // 0x140b9cd99: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfe9c743d9589d371;

    // 0x140b9cdac: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfe9c743d9589d372;

    // 0x140b9cdb3: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v15792;

    // 0x140b9ce09: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v15882;

    // 0x140b9ce18: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t884;
    *(uint8_t*)0x7fff001fed7e = t885;
    *(uint8_t*)0x7fff001fed7d = t886;
    *(uint8_t*)0x7fff001fed7c = t887;
    *(uint8_t*)0x7fff001fed7b = t888;
    *(uint8_t*)0x7fff001fed7a = t889;
    *(uint8_t*)0x7fff001fed79 = t890;
    *(uint64_t*)0x7fff001fed78 = v15895;

    // 0x140b9ce27: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v15908;

    // 0x140b9ce36: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v15921;

    // 0x140b9ce45: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v15934;

    // 0x140b9ce54: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t891;
    *(uint8_t*)0x7fff001fecfe = t892;
    *(uint8_t*)0x7fff001fecfd = t893;
    *(uint8_t*)0x7fff001fecfc = t894;
    *(uint8_t*)0x7fff001fecfb = t895;
    *(uint8_t*)0x7fff001fecfa = t896;
    *(uint8_t*)0x7fff001fecf9 = t897;
    *(uint64_t*)0x7fff001fecf8 = v15947;

    // 0x140b9ce63: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t898;
    *(uint8_t*)0x7fff001fecf6 = t899;
    *(uint8_t*)0x7fff001fecf5 = t900;
    *(uint8_t*)0x7fff001fecf4 = t901;
    *(uint8_t*)0x7fff001fecf3 = t902;
    *(uint8_t*)0x7fff001fecf2 = t903;
    *(uint8_t*)0x7fff001fecf1 = t904;
    *(uint64_t*)0x7fff001fecf0 = v15960;

    // 0x140b9ce72: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v15973;

    // 0x140b9ce81: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t905;
    *(uint8_t*)0x7fff001fecde = t906;
    *(uint8_t*)0x7fff001fecdd = t907;
    *(uint8_t*)0x7fff001fecdc = t908;
    *(uint8_t*)0x7fff001fecdb = t909;
    *(uint8_t*)0x7fff001fecda = t910;
    *(uint8_t*)0x7fff001fecd9 = t911;
    *(uint64_t*)0x7fff001fecd8 = v15986;

    // 0x140b9ce90: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t912;
    *(uint8_t*)0x7fff001fecd6 = t913;
    *(uint8_t*)0x7fff001fecd5 = t914;
    *(uint8_t*)0x7fff001fecd4 = t915;
    *(uint8_t*)0x7fff001fecd3 = t916;
    *(uint8_t*)0x7fff001fecd2 = t917;
    *(uint8_t*)0x7fff001fecd1 = t918;
    *(uint64_t*)0x7fff001fecd0 = v15999;

    // 0x140b9ce9f: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t919;
    *(uint8_t*)0x7fff001fecce = t920;
    *(uint8_t*)0x7fff001feccd = t921;
    *(uint8_t*)0x7fff001feccc = t922;
    *(uint8_t*)0x7fff001feccb = t923;
    *(uint8_t*)0x7fff001fecca = t924;
    *(uint8_t*)0x7fff001fecc9 = t925;
    *(uint64_t*)0x7fff001fecc8 = v16012;

    // 0x140b9ceb0: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x5bf = 0x0;
    *(uint8_t*)0x5be = 0x0;
    *(uint8_t*)0x5bd = 0x0;
    *(uint8_t*)0x5bc = 0x0;
    *(uint8_t*)0x5bb = 0x0;
    *(uint8_t*)0x5ba = 0x0;
    *(uint8_t*)0x5b9 = 0x0;
    *(uint64_t*)0x5b8 = v15874;

    // 0x140b9cec3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x80d6f0c128b8664d;

    // 0x140b9cec9: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v16057;

    // 0x140b9cedc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x80d6f0c128b8664e;

    // 0x140b9cee5: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v16087;

    // 0x140b9cef9: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x23;
    *(uint8_t*)0x7fff001fed8e = 0x69;
    *(uint8_t*)0x7fff001fed8d = 0x81;
    *(uint8_t*)0x7fff001fed8c = 0xd5;
    *(uint8_t*)0x7fff001fed8b = 0x41;
    *(uint8_t*)0x7fff001fed8a = 0xe5;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v16047;

    // 0x140b9cf03: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t926;
    *(uint8_t*)0x7fff001fed56 = t927;
    *(uint8_t*)0x7fff001fed55 = t928;
    *(uint8_t*)0x7fff001fed54 = t929;
    *(uint8_t*)0x7fff001fed53 = t930;
    *(uint8_t*)0x7fff001fed52 = t931;
    *(uint8_t*)0x7fff001fed51 = t932;
    *(uint64_t*)0x7fff001fed50 = v15853;

    // 0x140b9cf2d: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v16167;

    // 0x140b9cf61: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v15210;

    // 0x140b9cff5: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t933;
    *(uint8_t*)0x7fff001fed86 = t934;
    *(uint8_t*)0x7fff001fed85 = t935;
    *(uint8_t*)0x7fff001fed84 = t936;
    *(uint8_t*)0x7fff001fed83 = t937;
    *(uint8_t*)0x7fff001fed82 = t938;
    *(uint8_t*)0x7fff001fed81 = t939;
    *(uint64_t*)0x7fff001fed80 = v16259;

    // 0x140b9d01e: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t940;
    *(uint8_t*)0x7fff001fedce = t941;
    *(uint8_t*)0x7fff001fedcd = t942;
    *(uint8_t*)0x7fff001fedcc = t943;
    *(uint8_t*)0x7fff001fedcb = t944;
    *(uint8_t*)0x7fff001fedca = t945;
    *(uint8_t*)0x7fff001fedc9 = t946;
    *(uint64_t*)0x7fff001fedc8 = v16370;

    // 0x140b9d078: cmp r15, rax
    *(bytes<0>*)<sym> = t947;

    // 0x140b9d083: and eax, edx
    *(bytes<0>*)<sym> = t948;

    // 0x140b9d0c1: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t949;
    *(uint8_t*)0x7fff001fee26 = t950;
    *(uint8_t*)0x7fff001fee25 = t951;
    *(uint8_t*)0x7fff001fee24 = t952;
    *(uint8_t*)0x7fff001fee23 = t953;
    *(uint8_t*)0x7fff001fee22 = t954;
    *(uint8_t*)0x7fff001fee21 = t955;
    *(uint64_t*)0x7fff001fee20 = v16640;

    // 0x140b9d114: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t956;
    *(uint8_t*)0x7fff001fedee = t957;
    *(uint8_t*)0x7fff001feded = t958;
    *(uint8_t*)0x7fff001fedec = t959;
    *(uint8_t*)0x7fff001fedeb = t960;
    *(uint8_t*)0x7fff001fedea = t961;
    *(uint8_t*)0x7fff001fede9 = t962;
    *(uint64_t*)0x7fff001fede8 = v16606;

    // 0x140b9d128: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t963;
    *(uint8_t*)0x7fff001fedc6 = t964;
    *(uint8_t*)0x7fff001fedc5 = t965;
    *(uint8_t*)0x7fff001fedc4 = t966;
    *(uint8_t*)0x7fff001fedc3 = t967;
    *(uint8_t*)0x7fff001fedc2 = t968;
    *(uint8_t*)0x7fff001fedc1 = t969;
    *(uint64_t*)0x7fff001fedc0 = v16779;

    // 0x140b9d169: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa4a646d1dfbc3ea1;

    // 0x140b9d16f: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v16857;

    // 0x140b9d182: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa4a646d1dfbc3ea2;

    // 0x140b9d18b: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v16887;

    // 0x140b9d205: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v17039;

    // 0x140b9d2d1: cmp r12, r13
    *(bytes<0>*)<sym> = v17115;

    // 0x140b9d2d8: cmp rcx, r13
    *(bytes<0>*)<sym> = v17146;

    // 0x140b9d2f4: cmp r11, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b9d2fd: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b9d30f: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0xad;
    *(uint8_t*)0x7fff001fed16 = 0x13;
    *(uint8_t*)0x7fff001fed15 = 0x7;
    *(uint8_t*)0x7fff001fed14 = 0x36;
    *(uint8_t*)0x7fff001fed13 = 0x68;
    *(uint8_t*)0x7fff001fed12 = 0x5f;
    *(uint8_t*)0x7fff001fed11 = 0xeb;
    *(uint64_t*)0x7fff001fed10 = v17398;

    // 0x140b9d39e: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v17553;

    // 0x140b9d404: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0xd6;
    *(uint8_t*)0x7fff001fed0e = 0x2f;
    *(uint8_t*)0x7fff001fed0d = 0xf5;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x1e;
    *(uint8_t*)0x7fff001fed0a = 0xc;
    *(uint8_t*)0x7fff001fed09 = 0xc2;
    *(uint64_t*)0x7fff001fed08 = v17685;

    // 0x140b9d42d: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v17736;

    // 0x140b9d476: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v17823;

    // 0x140b9d4c2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x642c775bf8116f36;

    // 0x140b9d4c9: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v17934;

    // 0x140b9d504: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v17993;

    // 0x140b9d54d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v18083;

    // 0x140b9d577: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v18138;

    // 0x140b9d5bc: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v18225;

    // 0x140b9d608: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v18314;

    // 0x140b9d622: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v18345;

    // 0x140b9d658: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v18416;

    // 0x140b9d784: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v18760;

    // 0x140b9d7cd: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t970;
    *(uint8_t*)0x7fff001fede6 = t971;
    *(uint8_t*)0x7fff001fede5 = t972;
    *(uint8_t*)0x7fff001fede4 = t973;
    *(uint8_t*)0x7fff001fede3 = t974;
    *(uint8_t*)0x7fff001fede2 = t975;
    *(uint8_t*)0x7fff001fede1 = t976;
    *(uint64_t*)0x7fff001fede0 = v18855;

    // 0x140b9d8d4: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v18842;

    // 0x140b9d903: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v19212;

    // 0x140b9d92a: or r11d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t977;

    // 0x140b9d961: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t978;
    *(uint8_t*)0x7fff001fee1e = t979;
    *(uint8_t*)0x7fff001fee1d = t980;
    *(uint8_t*)0x7fff001fee1c = t981;
    *(uint8_t*)0x7fff001fee1b = t982;
    *(uint8_t*)0x7fff001fee1a = t983;
    *(uint8_t*)0x7fff001fee19 = t984;
    *(uint64_t*)0x7fff001fee18 = v19312;

    // 0x140b9d99f: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0xfc;
    *(uint8_t*)0x7fff001fedce = 0xdc;
    *(uint8_t*)0x7fff001fedcd = 0x88;
    *(uint8_t*)0x7fff001fedcc = 0x17;
    *(uint8_t*)0x7fff001fedcb = 0x7d;
    *(uint8_t*)0x7fff001fedca = 0xd0;
    *(uint8_t*)0x7fff001fedc9 = 0xbe;
    *(uint64_t*)0x7fff001fedc8 = v19406;

    // 0x140b9da15: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v19539;

    // 0x140b9da42: cmp rdx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b9da4c: cmp r11, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b9da61: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v19639;

    // 0x140b9da7b: mov qword ptr [rsi + r10], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v19664;

    // 0x140b9dabe: mov qword ptr [r8], rbx
    *(uint8_t*)0x7fff001fee47 = 0xfc;
    *(uint8_t*)0x7fff001fee46 = 0xdc;
    *(uint8_t*)0x7fff001fee45 = 0x88;
    *(uint8_t*)0x7fff001fee44 = 0x17;
    *(uint8_t*)0x7fff001fee43 = 0x7d;
    *(uint8_t*)0x7fff001fee42 = 0xd0;
    *(uint8_t*)0x7fff001fee41 = 0xbe;
    *(uint64_t*)0x7fff001fee40 = v19406;

    // 0x140b9dac1: mov qword ptr [r8 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v19770;

    // 0x140b9dae9: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v19831;

    // 0x140b9dafa: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0xca;
    *(uint8_t*)0x7fff001fedc6 = 0xfa;
    *(uint8_t*)0x7fff001fedc5 = 0x2a;
    *(uint8_t*)0x7fff001fedc4 = 0xd4;
    *(uint8_t*)0x7fff001fedc3 = 0x53;
    *(uint8_t*)0x7fff001fedc2 = 0xa2;
    *(uint8_t*)0x7fff001fedc1 = 0xd5;
    *(uint64_t*)0x7fff001fedc0 = v19848;

    // 0x140b9db11: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0xeb;
    *(uint8_t*)0x7fff001fedfe = 0xb4;
    *(uint8_t*)0x7fff001fedfd = 0xcf;
    *(uint8_t*)0x7fff001fedfc = 0x3d;
    *(uint8_t*)0x7fff001fedfb = 0xc3;
    *(uint8_t*)0x7fff001fedfa = 0x3;
    *(uint8_t*)0x7fff001fedf9 = 0x8b;
    *(uint64_t*)0x7fff001fedf8 = v19867;

    // 0x140b9db20: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v19900;

    // 0x140b9db48: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v19933;

    // 0x140b9db60: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v19966;

    // 0x140b9db7b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v19999;

    // 0x140b9dbc5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v20098;

    // 0x140b9dbdd: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v20131;

    // 0x140b9dbe7: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v19768;

    // 0x140b9dc14: mov qword ptr [r8 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t985;
    *(uint8_t*)0x7fff001fee76 = t986;
    *(uint8_t*)0x7fff001fee75 = t987;
    *(uint8_t*)0x7fff001fee74 = t988;
    *(uint8_t*)0x7fff001fee73 = t989;
    *(uint8_t*)0x7fff001fee72 = t990;
    *(uint8_t*)0x7fff001fee71 = t991;
    *(uint64_t*)0x7fff001fee70 = v20194;

    // 0x140b9dc2a: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v20217;

    // 0x140b9dc64: mov qword ptr [r8 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v20274;

    // 0x140b9dcf3: xor eax, esi
    *(bytes<0>*)<sym> = t992;

    // 0x140b9dcf5: imul r9d, eax
    *(bytes<0>*)<sym> = t993;

    // 0x140b9dcf9: xor r8d, edx
    *(bytes<0>*)<sym> = t994;

    // 0x140b9dcfc: imul edi, r8d
    *(bytes<0>*)<sym> = t995;

    // 0x140b9dd00: xor edi, r9d
    *(bytes<0>*)<sym> = t996;

    // 0x140b9dd2c: movzx edx, dil
    *(bytes<0>*)<sym> = t997;
    *(bytes<0>*)<sym> = t998;

    // 0x140b9dd6a: mov qword ptr [rcx + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t999;
    *(uint8_t*)0x7fff001feece = t1000;
    *(uint8_t*)0x7fff001feecd = t1001;
    *(uint8_t*)0x7fff001feecc = t1002;
    *(uint8_t*)0x7fff001feecb = t1003;
    *(uint8_t*)0x7fff001feeca = t1004;
    *(uint8_t*)0x7fff001feec9 = t1005;
    *(uint64_t*)0x7fff001feec8 = v20568;

    // 0x140b9dd7f: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v20591;

    // 0x140b9ddd1: mov qword ptr [rcx + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v20675;

    // 0x140b9de1b: mov qword ptr [rcx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v20768;

    // 0x140b9de41: mov qword ptr [rcx + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t1006;
    *(uint8_t*)0x7fff001fef3e = t1007;
    *(uint8_t*)0x7fff001fef3d = t1008;
    *(uint8_t*)0x7fff001fef3c = t1009;
    *(uint8_t*)0x7fff001fef3b = t1010;
    *(uint8_t*)0x7fff001fef3a = t1011;
    *(uint8_t*)0x7fff001fef39 = t1012;
    *(uint64_t*)0x7fff001fef38 = v20801;

    // 0x140b9de6b: mov qword ptr [rcx + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t1013;
    *(uint8_t*)0x7fff001fef46 = t1014;
    *(uint8_t*)0x7fff001fef45 = t1015;
    *(uint8_t*)0x7fff001fef44 = t1016;
    *(uint8_t*)0x7fff001fef43 = t1017;
    *(uint8_t*)0x7fff001fef42 = t1018;
    *(uint8_t*)0x7fff001fef41 = t1019;
    *(uint64_t*)0x7fff001fef40 = v20836;

    // 0x140b9de95: mov qword ptr [rcx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t1020;
    *(uint8_t*)0x7fff001fef66 = t1021;
    *(uint8_t*)0x7fff001fef65 = t1022;
    *(uint8_t*)0x7fff001fef64 = t1023;
    *(uint8_t*)0x7fff001fef63 = t1024;
    *(uint8_t*)0x7fff001fef62 = t1025;
    *(uint8_t*)0x7fff001fef61 = t1026;
    *(uint64_t*)0x7fff001fef60 = v20867;

    // 0x140b9debf: mov qword ptr [rcx + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v20898;

    // 0x140b9df05: mov qword ptr [rcx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t1027;
    *(uint8_t*)0x7fff001fef96 = t1028;
    *(uint8_t*)0x7fff001fef95 = t1029;
    *(uint8_t*)0x7fff001fef94 = t1030;
    *(uint8_t*)0x7fff001fef93 = t1031;
    *(uint8_t*)0x7fff001fef92 = t1032;
    *(uint8_t*)0x7fff001fef91 = t1033;
    *(uint64_t*)0x7fff001fef90 = v20965;

    // 0x140b9df7b: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t1034;
    *(uint8_t*)0x7fff001fef9e = t1035;
    *(uint8_t*)0x7fff001fef9d = t1036;
    *(uint8_t*)0x7fff001fef9c = t1037;
    *(uint8_t*)0x7fff001fef9b = t1038;
    *(uint8_t*)0x7fff001fef9a = t1039;
    *(uint8_t*)0x7fff001fef99 = t1040;
    *(uint64_t*)0x7fff001fef98 = v21086;

    // 0x140b9dff7: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v21250;

    // 0x140b9e043: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xdc;
    *(uint8_t*)0x7fff001fefde = 0xe;
    *(uint8_t*)0x7fff001fefdd = 0x88;
    *(uint8_t*)0x7fff001fefdc = 0xbf;
    *(uint8_t*)0x7fff001fefdb = 0x4e;
    *(uint8_t*)0x7fff001fefda = 0x8c;
    *(uint8_t*)0x7fff001fefd9 = 0x21;
    *(uint64_t*)0x7fff001fefd8 = v21343;

    // 0x140b9e055: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v21362;

    // 0x140b9e068: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v21377;

    // 0x1403f08b5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x8;
    *(uint64_t*)0x7fff001fee38 = 0x1403f08ba;

    // 0x1403f08c2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x8;
    *(uint64_t*)0x7fff001feff8 = 0x1403f08c6;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t1041;
    *(uint8_t*)0x7fff001feff6 = t1042;
    *(uint8_t*)0x7fff001feff5 = t1043;
    *(uint8_t*)0x7fff001feff4 = t1044;
    *(uint8_t*)0x7fff001feff3 = t1045;
    *(uint8_t*)0x7fff001feff2 = t1046;
    *(uint8_t*)0x7fff001feff1 = t1047;
    *(uint64_t*)0x7fff001feff0 = v21562;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t1048;
    *(uint8_t*)0x7fff001fefee = t1049;
    *(uint8_t*)0x7fff001fefed = t1050;
    *(uint8_t*)0x7fff001fefec = t1051;
    *(uint8_t*)0x7fff001fefeb = t1052;
    *(uint8_t*)0x7fff001fefea = t1053;
    *(uint8_t*)0x7fff001fefe9 = t1054;
    *(uint64_t*)0x7fff001fefe8 = v21594;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t1055;
    *(uint8_t*)0x7fff001fefe6 = t1056;
    *(uint8_t*)0x7fff001fefe5 = t1057;
    *(uint8_t*)0x7fff001fefe4 = t1058;
    *(uint8_t*)0x7fff001fefe3 = t1059;
    *(uint8_t*)0x7fff001fefe2 = t1060;
    *(uint8_t*)0x7fff001fefe1 = t1061;
    *(uint64_t*)0x7fff001fefe0 = v21592;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cddc6: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
