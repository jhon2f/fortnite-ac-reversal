# Devirtualized pseudocode — chain driver_1403ae63b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ae63b` |
| seed | `0xcd0225eb6597337a` |
| insns_emulated | `4000` |
| expected_insns | `1872` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1413ed1c6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3411 |
| raw mem_writes | 4980 |
| stmts after lifting | 8390 |
| constant-only writes before fold | 5223 |
| constant-only writes after fold  | 5223 |
| byte-stores coalesced | 569 |
| stmts killed by DCE | 4276 |
| CSE duplicate RHS avoided | 47 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0x681867bdfe493097
   rcx = 0x1
   rdx = 0x9761eec157ac7b5
   r12 = 0xfe493020
   r13 = 0x0
   rsp = 0x7fff001fec98
   rip = 0x1413ed1ca
```

## CSE common sub-expressions

```
    t1 = (v2854 - v2820)
    t2 = (v2856 - v2826)
    t3 = (v2883 + v2875)
    t4 = (v2826 + v2820)
    t5 = (v2910 + v2893)
    t6 = (v3122 + v2820)
    t7 = (v3153 - v3140)
    t8 = (v3050 + v3155)
    t9 = (v3349 + v2820)
   t10 = (v3367 - v3340)
   t11 = (v3394 + v3375)
   t12 = (v3428 - v3426)
   t13 = (v3406 + v3430)
   t14 = (v3457 + v3449)
   t15 = (v4015 + v3430)
   t16 = (v4022 - v3994)
   t17 = (v4038 + v4030)
   t18 = (v3994 + v4048)
   t19 = (v4048 - v4300)
   t20 = (v4323 + v4302)
   t21 = (v4323 + v4494)
   t22 = (v4293 + v4300)
   t23 = (v4520 + v4528)
   t24 = (v4780 + v4934)
   t25 = (v4780 + v4494)
   t26 = (v4771 + v2820)
   t27 = (v4966 + v4974)
   t28 = (v5444 + v5446)
   t29 = (v5448 + v5106)
   t30 = (v5115 + v5482)
   t31 = (v5115 + v5490)
   t32 = (v5492 - v5486)
   t33 = (v5486 + v5456)
   t34 = (v5546 + v5482)
   t35 = (v5546 + v5490)
   t36 = (v5560 - v5556)
   t37 = (v5537 + v5446)
   t38 = (v5576 + v5556)
   t39 = (v5584 + v5592)
   t40 = (v5680 + v5446)
   t41 = (v5682 + v5662)
   t42 = (v5803 - v5796)
   t43 = (v5813 + v5805)
   t44 = (v5836 - v5823)
   t45 = (v5852 + v5844)
   t46 = (v5796 + v5690)
   t47 = (v5862 + v5823)
   t48 = (v5870 + v5878)
   t49 = (v5964 & v5951)
   t50 = (v5960 >> 0x27)
   t51 = zext<?>(v6001)
   t52 = zext<?>(v6018)
   t53 = (v6027 << 0x27)
   t54 = (v6035 | v5972)
   t55 = (v6051 ^ v6049)
   t56 = (v6053 * v6049)
   t57 = (v6064 >> 0x3c)
   t58 = zext<?>(v6086)
   t59 = (v6079 >> (zext<64>(extract<7:0>(v6066)) & 0x3f))
   t60 = (v6089 ^ v6060)
   t61 = (v6096 * v6049)
   t62 = (v6109 ^ v6107)
   t63 = (v6111 * v6107)
   t64 = (v6122 >> 0x3c)
   t65 = zext<?>(v6142)
   t66 = (v6135 >> (zext<64>(extract<7:0>(v6124)) & 0x3f))
   t67 = (v6145 ^ v6118)
   t68 = (v6152 * v6107)
   t69 = (v6103 ^ v6159)
   t70 = concat(0x0, ((v6192 == 0) ? 0x1 : 0x0))
   t71 = concat(0x0, ((v6192 == 1) ? 0x1 : 0x0))
   t72 = (v6218 ^ v6216)
   t73 = (v6220 * v6216)
   t74 = (v6231 >> 0x3c)
   t75 = zext<?>(v6251)
   t76 = (v6244 >> (zext<64>(extract<7:0>(v6233)) & 0x3f))
   t77 = (v6254 ^ v6227)
   t78 = (v6261 * v6216)
   t79 = (v6268 ^ v6159)
   t80 = concat(0x0, ((v6312 == 0) ? 0x1 : 0x0))
   t81 = concat(0x0, ((v6312 == 1) ? 0x1 : 0x0))
   t82 = (v6338 ^ v6336)
   t83 = (v6340 * v6336)
   t84 = (v6351 >> 0x3c)
   t85 = zext<?>(v6371)
   t86 = (v6364 >> (zext<64>(extract<7:0>(v6353)) & 0x3f))
   t87 = (v6374 ^ v6347)
   t88 = (v6381 * v6336)
   t89 = zext<?>(v6392)
   t90 = (v6388 ^ v6159)
   t91 = concat(0x0, ((v6438 == 0) ? 0x1 : 0x0))
   t92 = concat(0x0, ((v6438 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v6455)
   t94 = (v5482 - v5907)
   t95 = (v6465 + v6473)
   t96 = (v6483 - v5907)
   t97 = (v6485 + v6473)
   t98 = (v6501 + v2820)
   t99 = (v6503 + v5907)
  t100 = zext<?>(v6521)
  t101 = (v5933 * v6522)
  t102 = (v6533 - v6529)
  t103 = (v6547 - v6529)
  t104 = (v6549 - v6543)
  t105 = (v6529 + v6511)
  t106 = (v6565 + v6543)
  t107 = (v6598 | v6522)
  t108 = (v6607 * v6475)
  t109 = (v6493 - v6614)
  t110 = (v6614 + v6511)
  t111 = (v6666 + v6673)
  t112 = (v6683 + v6675)
  t113 = (v6695 + v6673)
  t114 = (v6710 + v6702)
  t115 = (v6780 + v6748)
  t116 = (v6822 + v6814)
  t117 = (v7077 * v6522)
  t118 = (v7098 - v7085)
  t119 = (v7114 + v7106)
  t120 = (v7124 + v7085)
  t121 = (v7140 + v7132)
  t122 = concat(extract<63:8>(v6522), 0x0)
  t123 = zext<?>(v7182)
  t124 = (v7150 + v7201)
  t125 = (v6042 ^ v7307)
  t126 = (v7309 * v7307)
  t127 = (v7320 >> 0x3c)
  t128 = zext<?>(v7331)
  t129 = zext<?>(v7341)
  t130 = (v7334 >> (zext<64>(extract<7:0>(v7322)) & 0x3f))
  t131 = (v7344 ^ v7316)
  t132 = (v7363 * v7307)
  t133 = (v7370 ^ v6159)
  t134 = zext<?>(v7407)
  t135 = zext<?>(v7415)
  t136 = zext<?>(v7418)
  t137 = (v7517 + v7476)
  t138 = (v7546 + v7527)
  t139 = (v7627 + v7560)
  t140 = (v8256 ^ v8252)
  t141 = (v8258 * v8252)
  t142 = (v8269 >> 0x3c)
  t143 = (v8297 >> 0x20)
  t144 = zext<?>(v8308)
  t145 = (v8301 >> (zext<64>(extract<7:0>(v8271)) & 0x3f))
  t146 = (v8311 ^ v8265)
  t147 = (v8327 ^ v8325)
  t148 = (v8329 * v8325)
  t149 = (v8340 >> 0x3c)
  t150 = (v8349 >> 0x20)
  t151 = zext<?>(v8360)
  t152 = (v8353 >> (zext<64>(extract<7:0>(v8342)) & 0x3f))
  t153 = (v8318 * v8252)
  t154 = (v8363 ^ v8336)
  t155 = (v8374 * v8325)
  t156 = (v8370 ^ v8381)
  t157 = (v8464 ^ v8462)
  t158 = (v8466 * v8462)
  t159 = (v8477 >> 0x3c)
  t160 = (v8486 >> 0x20)
  t161 = zext<?>(v8497)
  t162 = (v8490 >> (zext<64>(extract<7:0>(v8479)) & 0x3f))
  t163 = (v8500 ^ v8473)
  t164 = (v8524 * v8462)
  t165 = (v8531 ^ v8381)
  t166 = concat(0x0, ((v8557 == 1) ? 0x1 : 0x0))
  t167 = (v8574 ^ v8572)
  t168 = (v8576 * v8572)
  t169 = (v8587 >> 0x3c)
  t170 = (v8596 >> 0x20)
  t171 = zext<?>(v8607)
  t172 = (v8600 >> (zext<64>(extract<7:0>(v8589)) & 0x3f))
  t173 = (v8610 ^ v8583)
  t174 = (v8617 * v8572)
  t175 = concat(extract<63:8>(v8336), ((v8439 == 1) ? 0x1 : 0x0))
  t176 = concat(extract<63:8>(v8336), (((v8439 == 1) ? 0x1 : 0x0) & ((v8557 == 1) ? 0x1 : 0x0)))
  t177 = concat(extract<63:8>(v8336), ((((v8439 == 1) ? 0x1 : 0x0) & ((v8557 == 1) ? 0x1 : 0x0)) & 0x1))
  t178 = (v8624 ^ v8381)
  t179 = concat(0x0, ((v8666 == 1) ? 0x1 : 0x0))
  t180 = zext<?>(v8670)
  t181 = (v8682 ^ v8680)
  t182 = (v8684 * v8680)
  t183 = (v8695 >> 0x3c)
  t184 = (v8704 >> 0x20)
  t185 = zext<?>(v8717)
  t186 = (v8710 >> (zext<64>(extract<7:0>(v8697)) & 0x3f))
  t187 = (v8720 ^ v8706)
  t188 = (v8727 * v8680)
  t189 = (v8734 ^ v8381)
  t190 = (v7844 + v8738)
  t191 = (v8794 - v8802)
  t192 = (v8812 + v8804)
  t193 = zext<?>(v8897)
  t194 = zext<?>(v8907)
  t195 = (v8814 * v8908)
  t196 = (v8888 + v8926)
  t197 = (v8951 * v8953)
  t198 = (v9007 * v8953)
  t199 = (v8953 * v8987)
  t200 = (v9021 + v2820)
  t201 = (v9009 + v9028)
  t202 = (v9036 + v9038)
  t203 = (v9092 + v9084)
  t204 = (v9254 - v9250)
  t205 = (v9242 + v9250)
  t206 = (v9256 * v8908)
  t207 = (v9264 + v9272)
  t208 = (v9352 + v9328)
  t209 = (v9334 - v9354)
  t210 = (v9370 + v9362)
  t211 = (v9326 - v9328)
  t212 = (v9474 + v3140)
  t213 = (v9495 - v9328)
  t214 = (v9328 + v9476)
  t215 = (v9552 - v9570)
  t216 = (v9560 + v9570)
  t217 = (v9574 * v9590)
  t218 = (v9582 + v9592)
  t219 = (v9615 - v9617)
  t220 = (v9631 + v9617)
  t221 = -(v9635)
  t222 = -(v9659)
  t223 = (v9675 - v9617)
  t224 = (v9028 + v9685)
  t225 = (v9687 + v9677)
  t226 = (v9619 + v9715)
  t227 = (v9819 | v9568)
  t228 = (v9811 * v9828)
  t229 = (v9835 + v9803)
  t230 = (v9867 - v9860)
  t231 = (v9869 + v9877)
  t232 = (v9907 | v6314)
  t233 = (v9914 | v6440)
  t234 = (v9921 | v6949)
  t235 = (v9928 * v9879)
  t236 = (v9860 + v9935)
  t237 = (v9957 * v9947)
  t238 = -(v9939)
  t239 = (v10033 + v9877)
  t240 = (v10053 - v10049)
  t241 = (v10055 - v9935)
  t242 = (v10049 + v9939)
  t243 = (v10079 + v10071)
  t244 = (v10063 * v9590)
  t245 = (v10081 + v10089)
  t246 = (v10497 - v10499)
  t247 = (v10501 - v10509)
  t248 = (v10521 + v10519)
  t249 = (v10547 | v10472)
  t250 = (v10549 | v6314)
  t251 = (v10556 | v6440)
  t252 = (v10563 | v10540)
  t253 = (v10570 * v10523)
  t254 = (v10509 + v10499)
  t255 = (v10589 + v10581)
  t256 = (v10591 + v10577)
  t257 = (v10634 * v10636)
  t258 = (v10636 + v10642)
  t259 = (v10638 + v10642)
  t260 = (v10656 - v10652)
  t261 = (v10652 + v9476)
  t262 = (v10664 * v10472)
  t263 = (v10672 + v10680)
  t264 = (v10705 * v10712)
  t265 = (v10712 * v10720)
  t266 = (v10997 - v11013)
  t267 = (v11005 + v11013)
  t268 = (v11017 * v10472)
  t269 = (v11025 + v11033)
  t270 = zext<?>(v11178)
  t271 = concat(extract<63:8>(v11188), (((v6438 == 1) ? 0x1 : 0x0) & v6333))
  t272 = zext<?>(v11203)
  t273 = concat(extract<63:8>(v11204), 0x0)
  t274 = concat(extract<63:8>(v11188), 0x0)
  t275 = (v11222 + v7476)
  t276 = zext<?>(v11238)
  t277 = concat(extract<63:8>(v11239), extract<7:0>((v11145 + v11230)))
  t278 = concat(extract<63:16>(v11239), 0x0)
  t279 = concat(extract<63:8>(v11188), 0x1)
  t280 = zext<?>(v11298)
  t281 = (v11307 + v8738)
  t282 = zext<?>(v11331)
  t283 = concat(extract<63:8>(v11332), extract<7:0>(v11331))
  t284 = (v11230 >> 0x8)
  t285 = (v11363 + v11158)
  t286 = zext<?>(v11390)
  t287 = concat(extract<63:8>(v11393), (v8896 & ((v8666 == 1) ? 0x1 : 0x0)))
  t288 = concat(extract<63:8>(v11391), (((v8666 == 1) ? 0x1 : 0x0) & ((v8439 == 1) ? 0x1 : 0x0)))
  t289 = concat(extract<63:8>(v11391), ((((v8666 == 1) ? 0x1 : 0x0) & ((v8439 == 1) ? 0x1 : 0x0)) & v2907))
  t290 = zext<?>(v11424)
  t291 = zext<?>(v11429)
  t292 = (v11315 >> 0x8)
  t293 = (v11437 + v11158)
  t294 = (v11548 * v11430)
  t295 = (v11594 + v11556)
  t296 = zext<?>(v11688)
  t297 = concat(extract<63:16>(v11689), (zext<16>(extract<7:0>(v11331)) * zext<?>(v11406)))
  t298 = concat(0xcfc800, (0x14 + extract<7:0>((zext<16>(extract<7:0>(v11331)) * zext<?>(v11406)))))
  t299 = concat(0xcfc800, ((0x14 + extract<7:0>((zext<16>(extract<7:0>(v11331)) * zext<?>(v11406)))) + 0xc5))
  t300 = (v11741 >> 0x30)
  t301 = (v11602 >> 0x20)
  t302 = (v12248 * v8908)
  t303 = (v12316 + v12256)
  t304 = (v12332 + v12324)
  t305 = (v12334 + v8930)
  t306 = zext<?>(v13162)
  t307 = zext<?>(v13239)
  t308 = zext<?>(v13316)
  t309 = zext<?>(v13469)
  t310 = zext<?>(v13698)
  t311 = zext<?>(v13737)
  t312 = zext<?>(v13814)
  t313 = zext<?>(v13929)
  t314 = zext<?>(v13968)
  t315 = zext<?>(v14007)
  t316 = (v14347 ^ v14167)
  t317 = (v14367 ^ v14167)
  t318 = (v14400 ^ v14167)
  t319 = (v14506 ^ v14452)
  t320 = concat(extract<63:8>(v14579), 0x1)
  t321 = concat(extract<63:8>(v14171), 0x0)
  t322 = concat(extract<63:8>(v14177), 0x1)
  t323 = zext<?>(v15063)
  t324 = zext<?>(v15184)
  t325 = zext<?>(v15215)
  t326 = zext<?>(v15366)
  t327 = zext<?>(v15397)
  t328 = zext<?>(v15578)
  t329 = zext<?>(v15699)
  t330 = zext<?>(v15760)
  t331 = (v16767 + v16750)
  t332 = (v16782 - v16774)
  t333 = (v16792 + v16784)
  t334 = concat(extract<63:8>(v16320), 0x0)
  t335 = (v16895 + v16774)
  t336 = (v17927 ^ v17925)
  t337 = (v17929 * v17925)
  t338 = (v17940 >> 0x3c)
  t339 = (v17977 >> 0x32)
  t340 = zext<?>(v17988)
  t341 = (v17981 >> (zext<64>(extract<7:0>(v17942)) & 0x3f))
  t342 = (v17991 ^ v17936)
  t343 = (v17998 * v17925)
  t344 = (v18011 ^ v18009)
  t345 = (v18013 * v18009)
  t346 = (v18024 >> 0x3c)
  t347 = (v18033 >> 0x32)
  t348 = zext<?>(v18044)
  t349 = (v18037 >> (zext<64>(extract<7:0>(v18026)) & 0x3f))
  t350 = (v18047 ^ v18020)
  t351 = (v18054 * v18009)
  t352 = (v18061 ^ v18005)
  t353 = (v18072 ^ v18065)
  t354 = (v18083 ^ v18081)
  t355 = (v18085 * v18081)
  t356 = (v18096 >> 0x3c)
  t357 = (v18105 >> 0x32)
  t358 = zext<?>(v18116)
  t359 = (v18109 >> (zext<64>(extract<7:0>(v18098)) & 0x3f))
  t360 = (v18119 ^ v18092)
  t361 = (v18126 * v18081)
  t362 = (v18133 ^ v18005)
  t363 = (v18144 ^ v18137)
  t364 = (v18146 | v18074)
  t365 = concat(0x0, ((v18196 == 1) ? 0x1 : 0x0))
  t366 = (v18202 ^ v18200)
  t367 = (v18204 * v18200)
  t368 = (v18215 >> 0x3c)
  t369 = (v18224 >> 0x32)
  t370 = zext<?>(v18235)
  t371 = (v18228 >> (zext<64>(extract<7:0>(v18217)) & 0x3f))
  t372 = (v18238 ^ v18211)
  t373 = (v18359 * v18200)
  t374 = (v18366 ^ v18005)
  t375 = concat(0x0, ((v18399 == 1) ? 0x1 : 0x0))
  t376 = (v17923 ^ v18405)
  t377 = (v18407 * v18405)
  t378 = (v18418 >> 0x3c)
  t379 = (v18427 >> 0x32)
  t380 = zext<?>(v18438)
  t381 = (v18431 >> (zext<64>(extract<7:0>(v18420)) & 0x3f))
  t382 = (v18441 ^ v18414)
  t383 = (v18468 * v18405)
  t384 = (v18475 ^ v18005)
  t385 = (v18530 + v18509)
  t386 = (v19373 * v19375)
  t387 = (v19389 + v19381)
  t388 = (v19399 * v19375)
  t389 = (v19427 + v19419)
  t390 = (v19834 + v19826)
  t391 = (v20241 - v20234)
  t392 = (v20251 + v20243)
  t393 = (v20263 + v20271)
  t394 = (v20369 - v20362)
  t395 = (v20379 + v20362)
  t396 = (v20780 - v20778)
  t397 = (v20805 + v20784)
  t398 = (v20820 + v20812)
  t399 = (v20841 - v20782)
  t400 = (v20843 - v20832)
  t401 = (v20883 + v20875)
  t402 = -(v21158)
  t403 = (v21199 - v21181)
  t404 = (v21220 + v21201)
  t405 = (v20832 + v21912)
  t406 = (v21922 + v21914)
  t407 = (v21924 + v21908)
  t408 = (v21942 + v21912)
  t409 = (v21957 + v21949)
  t410 = (v22269 + v20784)
  t411 = (v22284 + v22276)
  t412 = (v22444 + v22436)
  t413 = (v22515 - v22508)
  t414 = (v22571 + v22517)
  t415 = (v22508 + v20782)
  t416 = (v22906 - v22499)
  t417 = (v22922 + v22914)
  t418 = (v23205 + v23197)
  t419 = (v23325 - v23333)
  t420 = (v23335 - v23319)
  t421 = (v23188 + v23333)
  t422 = (v23351 + v23319)
  t423 = extract<63:56>(v2048)
  t424 = extract<55:48>(v2048)
  t425 = extract<47:40>(v2048)
  t426 = extract<39:32>(v2048)
  t427 = extract<31:24>(v2048)
  t428 = extract<23:16>(v2048)
  t429 = extract<15:8>(v2048)
  t430 = extract<63:56>(v2050)
  t431 = extract<55:48>(v2050)
  t432 = extract<47:40>(v2050)
  t433 = extract<39:32>(v2050)
  t434 = extract<31:24>(v2050)
  t435 = extract<23:16>(v2050)
  t436 = extract<15:8>(v2050)
  t437 = extract<63:56>(v2054)
  t438 = extract<55:48>(v2054)
  t439 = extract<47:40>(v2054)
  t440 = extract<39:32>(v2054)
  t441 = extract<31:24>(v2054)
  t442 = extract<23:16>(v2054)
  t443 = extract<15:8>(v2054)
  t444 = extract<63:56>(v2058)
  t445 = extract<55:48>(v2058)
  t446 = extract<47:40>(v2058)
  t447 = extract<39:32>(v2058)
  t448 = extract<31:24>(v2058)
  t449 = extract<23:16>(v2058)
  t450 = extract<15:8>(v2058)
  t451 = extract<63:56>(v2056)
  t452 = extract<55:48>(v2056)
  t453 = extract<47:40>(v2056)
  t454 = extract<39:32>(v2056)
  t455 = extract<31:24>(v2056)
  t456 = extract<23:16>(v2056)
  t457 = extract<15:8>(v2056)
  t458 = extract<63:56>(v2051)
  t459 = extract<55:48>(v2051)
  t460 = extract<47:40>(v2051)
  t461 = extract<39:32>(v2051)
  t462 = extract<31:24>(v2051)
  t463 = extract<23:16>(v2051)
  t464 = extract<15:8>(v2051)
  t465 = extract<63:56>(v2053)
  t466 = extract<55:48>(v2053)
  t467 = extract<47:40>(v2053)
  t468 = extract<39:32>(v2053)
  t469 = extract<31:24>(v2053)
  t470 = extract<23:16>(v2053)
  t471 = extract<15:8>(v2053)
  t472 = extract<63:56>(v2055)
  t473 = extract<55:48>(v2055)
  t474 = extract<47:40>(v2055)
  t475 = extract<39:32>(v2055)
  t476 = extract<31:24>(v2055)
  t477 = extract<23:16>(v2055)
  t478 = extract<15:8>(v2055)
  t479 = extract<63:56>(v2057)
  t480 = extract<55:48>(v2057)
  t481 = extract<47:40>(v2057)
  t482 = extract<39:32>(v2057)
  t483 = extract<31:24>(v2057)
  t484 = extract<23:16>(v2057)
  t485 = extract<15:8>(v2057)
  t486 = extract<63:56>(v2403)
  t487 = extract<55:48>(v2403)
  t488 = extract<47:40>(v2403)
  t489 = extract<39:32>(v2403)
  t490 = extract<31:24>(v2403)
  t491 = extract<23:16>(v2403)
  t492 = extract<15:8>(v2403)
  t493 = extract<63:56>(v2059)
  t494 = extract<55:48>(v2059)
  t495 = extract<47:40>(v2059)
  t496 = extract<39:32>(v2059)
  t497 = extract<31:24>(v2059)
  t498 = extract<23:16>(v2059)
  t499 = extract<15:8>(v2059)
  t500 = extract<63:56>(v2049)
  t501 = extract<55:48>(v2049)
  t502 = extract<47:40>(v2049)
  t503 = extract<39:32>(v2049)
  t504 = extract<31:24>(v2049)
  t505 = extract<23:16>(v2049)
  t506 = extract<15:8>(v2049)
  t507 = extract<63:56>(v2805)
  t508 = extract<55:48>(v2805)
  t509 = extract<47:40>(v2805)
  t510 = extract<39:32>(v2805)
  t511 = extract<31:24>(v2805)
  t512 = extract<23:16>(v2805)
  t513 = extract<15:8>(v2805)
  t514 = extract<63:56>(v2856)
  t515 = extract<55:48>(v2856)
  t516 = extract<47:40>(v2856)
  t517 = extract<39:32>(v2856)
  t518 = extract<31:24>(v2856)
  t519 = extract<23:16>(v2856)
  t520 = extract<15:8>(v2856)
  t521 = extract<63:56>(v2946)
  t522 = extract<55:48>(v2946)
  t523 = extract<47:40>(v2946)
  t524 = extract<39:32>(v2946)
  t525 = extract<31:24>(v2946)
  t526 = extract<23:16>(v2946)
  t527 = extract<15:8>(v2946)
  t528 = extract<63:56>(v2959)
  t529 = extract<55:48>(v2959)
  t530 = extract<47:40>(v2959)
  t531 = extract<39:32>(v2959)
  t532 = extract<31:24>(v2959)
  t533 = extract<23:16>(v2959)
  t534 = extract<15:8>(v2959)
  t535 = extract<63:56>(v2998)
  t536 = extract<55:48>(v2998)
  t537 = extract<47:40>(v2998)
  t538 = extract<39:32>(v2998)
  t539 = extract<31:24>(v2998)
  t540 = extract<23:16>(v2998)
  t541 = extract<15:8>(v2998)
  t542 = extract<63:56>(v3011)
  t543 = extract<55:48>(v3011)
  t544 = extract<47:40>(v3011)
  t545 = extract<39:32>(v3011)
  t546 = extract<31:24>(v3011)
  t547 = extract<23:16>(v3011)
  t548 = extract<15:8>(v3011)
  t549 = extract<63:56>(v3024)
  t550 = extract<55:48>(v3024)
  t551 = extract<47:40>(v3024)
  t552 = extract<39:32>(v3024)
  t553 = extract<31:24>(v3024)
  t554 = extract<23:16>(v3024)
  t555 = extract<15:8>(v3024)
  t556 = extract<63:56>(v3037)
  t557 = extract<55:48>(v3037)
  t558 = extract<47:40>(v3037)
  t559 = extract<39:32>(v3037)
  t560 = extract<31:24>(v3037)
  t561 = extract<23:16>(v3037)
  t562 = extract<15:8>(v3037)
  t563 = extract<63:56>(v3140)
  t564 = extract<55:48>(v3140)
  t565 = extract<47:40>(v3140)
  t566 = extract<39:32>(v3140)
  t567 = extract<31:24>(v3140)
  t568 = extract<23:16>(v3140)
  t569 = extract<15:8>(v3140)
  t570 = extract<63:56>(v3155)
  t571 = extract<55:48>(v3155)
  t572 = extract<47:40>(v3155)
  t573 = extract<39:32>(v3155)
  t574 = extract<31:24>(v3155)
  t575 = extract<23:16>(v3155)
  t576 = extract<15:8>(v3155)
  t577 = extract<63:56>(v3174)
  t578 = extract<55:48>(v3174)
  t579 = extract<47:40>(v3174)
  t580 = extract<39:32>(v3174)
  t581 = extract<31:24>(v3174)
  t582 = extract<23:16>(v3174)
  t583 = extract<15:8>(v3174)
  t584 = extract<63:56>(v2820)
  t585 = extract<55:48>(v2820)
  t586 = extract<47:40>(v2820)
  t587 = extract<39:32>(v2820)
  t588 = extract<31:24>(v2820)
  t589 = extract<23:16>(v2820)
  t590 = extract<15:8>(v2820)
  t591 = extract<63:56>(v3430)
  t592 = extract<55:48>(v3430)
  t593 = extract<47:40>(v3430)
  t594 = extract<39:32>(v3430)
  t595 = extract<31:24>(v3430)
  t596 = extract<23:16>(v3430)
  t597 = extract<15:8>(v3430)
  t598 = extract<63:56>(v4302)
  t599 = extract<55:48>(v4302)
  t600 = extract<47:40>(v4302)
  t601 = extract<39:32>(v4302)
  t602 = extract<31:24>(v4302)
  t603 = extract<23:16>(v4302)
  t604 = extract<15:8>(v4302)
  t605 = extract<63:56>(v5456)
  t606 = extract<55:48>(v5456)
  t607 = extract<47:40>(v5456)
  t608 = extract<39:32>(v5456)
  t609 = extract<31:24>(v5456)
  t610 = extract<23:16>(v5456)
  t611 = extract<15:8>(v5456)
  t612 = extract<63:56>(v5692)
  t613 = extract<55:48>(v5692)
  t614 = extract<47:40>(v5692)
  t615 = extract<39:32>(v5692)
  t616 = extract<31:24>(v5692)
  t617 = extract<23:16>(v5692)
  t618 = extract<15:8>(v5692)
  t619 = (extract<31:0>(v5979) + zext<?>(v5995))
  t620 = ((v6001 + 0xffffffff) + 0x1)
  t621 = extract<31:0>(v6066)
  t622 = extract<31:0>(v6124)
  t623 = (v6163 - v6170)
  t624 = extract<31:0>(v6207)
  t625 = extract<31:0>(v6233)
  t626 = extract<63:56>(v6159)
  t627 = extract<55:48>(v6159)
  t628 = extract<47:40>(v6159)
  t629 = extract<39:32>(v6159)
  t630 = extract<31:24>(v6159)
  t631 = extract<23:16>(v6159)
  t632 = extract<15:8>(v6159)
  t633 = (v6272 - v6290)
  t634 = ((v6312 == 1) ? 0x1 : 0x0)
  t635 = extract<31:0>(v6327)
  t636 = extract<31:0>(v6353)
  t637 = (extract<31:0>(v6327) & extract<31:0>(v6207))
  t638 = extract<31:24>(v6392)
  t639 = extract<23:16>(v6392)
  t640 = extract<15:8>(v6392)
  t641 = (v6409 - v6416)
  t642 = extract<31:0>(v6453)
  t643 = ((v6438 == 1) ? 0x1 : 0x0)
  t644 = (v6392 & v6455)
  t645 = extract<63:56>(v6824)
  t646 = extract<55:48>(v6824)
  t647 = extract<47:40>(v6824)
  t648 = extract<39:32>(v6824)
  t649 = extract<31:24>(v6824)
  t650 = extract<23:16>(v6824)
  t651 = extract<15:8>(v6824)
  t652 = extract<31:0>(v7180)
  t653 = extract<63:56>(v7205)
  t654 = extract<55:48>(v7205)
  t655 = extract<47:40>(v7205)
  t656 = extract<39:32>(v7205)
  t657 = extract<31:24>(v7205)
  t658 = extract<23:16>(v7205)
  t659 = extract<15:8>(v7205)
  t660 = extract<31:0>(v7322)
  t661 = (v6392 & 0x1)
  t662 = (v7407 & v7415)
  t663 = extract<63:56>(v7476)
  t664 = extract<55:48>(v7476)
  t665 = extract<47:40>(v7476)
  t666 = extract<39:32>(v7476)
  t667 = extract<31:24>(v7476)
  t668 = extract<23:16>(v7476)
  t669 = extract<15:8>(v7476)
  t670 = extract<63:56>(v7782)
  t671 = extract<55:48>(v7782)
  t672 = extract<47:40>(v7782)
  t673 = extract<39:32>(v7782)
  t674 = extract<31:24>(v7782)
  t675 = extract<23:16>(v7782)
  t676 = extract<15:8>(v7782)
  t677 = extract<31:0>(v8271)
  t678 = extract<31:0>(v8342)
  t679 = (v8424 - v8431)
  t680 = extract<31:0>(v8479)
  t681 = extract<63:56>(v8511)
  t682 = extract<55:48>(v8511)
  t683 = extract<47:40>(v8511)
  t684 = extract<39:32>(v8511)
  t685 = extract<31:24>(v8511)
  t686 = extract<23:16>(v8511)
  t687 = extract<15:8>(v8511)
  t688 = (v8535 - v8542)
  t689 = extract<31:0>(v8589)
  t690 = (v8644 - v8651)
  t691 = extract<31:0>(v8668)
  t692 = extract<31:0>(v8697)
  t693 = extract<63:56>(v8738)
  t694 = extract<55:48>(v8738)
  t695 = extract<47:40>(v8738)
  t696 = extract<39:32>(v8738)
  t697 = extract<31:24>(v8738)
  t698 = extract<23:16>(v8738)
  t699 = extract<15:8>(v8738)
  t700 = ((((v8439 == 1) ? 0x1 : 0x0) & ((v8557 == 1) ? 0x1 : 0x0)) & 0x1)
  t701 = zext<?>(v8896)
  t702 = extract<31:24>(v8897)
  t703 = extract<23:16>(v8897)
  t704 = extract<15:8>(v8897)
  t705 = (v8897 & v8670)
  t706 = extract<63:56>(v8908)
  t707 = extract<55:48>(v8908)
  t708 = extract<47:40>(v8908)
  t709 = extract<39:32>(v8908)
  t710 = extract<31:24>(v8907)
  t711 = extract<23:16>(v8907)
  t712 = extract<15:8>(v8907)
  t713 = extract<63:56>(v8930)
  t714 = extract<55:48>(v8930)
  t715 = extract<47:40>(v8930)
  t716 = extract<39:32>(v8930)
  t717 = extract<31:24>(v8930)
  t718 = extract<23:16>(v8930)
  t719 = extract<15:8>(v8930)
  t720 = extract<63:56>(v9286)
  t721 = extract<55:48>(v9286)
  t722 = extract<47:40>(v9286)
  t723 = extract<39:32>(v9286)
  t724 = extract<31:24>(v9286)
  t725 = extract<23:16>(v9286)
  t726 = extract<15:8>(v9286)
  t727 = extract<63:56>(v9276)
  t728 = extract<55:48>(v9276)
  t729 = extract<47:40>(v9276)
  t730 = extract<39:32>(v9276)
  t731 = extract<31:24>(v9276)
  t732 = extract<23:16>(v9276)
  t733 = extract<15:8>(v9276)
  t734 = extract<63:56>(v9476)
  t735 = extract<55:48>(v9476)
  t736 = extract<47:40>(v9476)
  t737 = extract<39:32>(v9476)
  t738 = extract<31:24>(v9476)
  t739 = extract<23:16>(v9476)
  t740 = extract<15:8>(v9476)
  t741 = extract<63:56>(v9596)
  t742 = extract<55:48>(v9596)
  t743 = extract<47:40>(v9596)
  t744 = extract<39:32>(v9596)
  t745 = extract<31:24>(v9596)
  t746 = extract<23:16>(v9596)
  t747 = extract<15:8>(v9596)
  t748 = extract<63:56>(v9839)
  t749 = extract<55:48>(v9839)
  t750 = extract<47:40>(v9839)
  t751 = extract<39:32>(v9839)
  t752 = extract<31:24>(v9839)
  t753 = extract<23:16>(v9839)
  t754 = extract<15:8>(v9839)
  t755 = extract<63:56>(v9959)
  t756 = extract<55:48>(v9959)
  t757 = extract<47:40>(v9959)
  t758 = extract<39:32>(v9959)
  t759 = extract<31:24>(v9959)
  t760 = extract<23:16>(v9959)
  t761 = extract<15:8>(v9959)
  t762 = extract<63:56>(v10014)
  t763 = extract<55:48>(v10014)
  t764 = extract<47:40>(v10014)
  t765 = extract<39:32>(v10014)
  t766 = extract<31:24>(v10014)
  t767 = extract<23:16>(v10014)
  t768 = extract<15:8>(v10014)
  t769 = extract<63:56>(v10093)
  t770 = extract<55:48>(v10093)
  t771 = extract<47:40>(v10093)
  t772 = extract<39:32>(v10093)
  t773 = extract<31:24>(v10093)
  t774 = extract<23:16>(v10093)
  t775 = extract<15:8>(v10093)
  t776 = extract<63:56>(v10599)
  t777 = extract<55:48>(v10599)
  t778 = extract<47:40>(v10599)
  t779 = extract<39:32>(v10599)
  t780 = extract<31:24>(v10599)
  t781 = extract<23:16>(v10599)
  t782 = extract<15:8>(v10599)
  t783 = extract<63:56>(v10684)
  t784 = extract<55:48>(v10684)
  t785 = extract<47:40>(v10684)
  t786 = extract<39:32>(v10684)
  t787 = extract<31:24>(v10684)
  t788 = extract<23:16>(v10684)
  t789 = extract<15:8>(v10684)
  t790 = extract<63:56>(v11037)
  t791 = extract<55:48>(v11037)
  t792 = extract<47:40>(v11037)
  t793 = extract<39:32>(v11037)
  t794 = extract<31:24>(v11037)
  t795 = extract<23:16>(v11037)
  t796 = extract<15:8>(v11037)
  t797 = extract<31:0>((v11145 + v11230))
  t798 = extract<31:0>(v11291)
  t799 = (0x27 + extract<31:0>(v11315))
  t800 = extract<31:0>(v11395)
  t801 = ((((v8666 == 1) ? 0x1 : 0x0) & ((v8439 == 1) ? 0x1 : 0x0)) & v2907)
  t802 = zext<?>(v11423)
  t803 = (extract<31:0>(v11427) & v11424)
  t804 = extract<31:0>(v11680)
  t805 = extract<7:0>(v11743)
  t806 = extract<31:24>(v11602)
  t807 = extract<23:16>(v11602)
  t808 = extract<15:8>(v11602)
  t809 = extract<7:0>(v11602)
  t810 = extract<31:0>(v11602)
  t811 = extract<15:8>(v11761)
  t812 = extract<7:0>(v11761)
  t813 = extract<15:0>(v11761)
  t814 = extract<63:56>(v12382)
  t815 = extract<55:48>(v12382)
  t816 = extract<47:40>(v12382)
  t817 = extract<39:32>(v12382)
  t818 = extract<31:24>(v12382)
  t819 = extract<23:16>(v12382)
  t820 = extract<15:8>(v12382)
  t821 = extract<63:56>(v12388)
  t822 = extract<55:48>(v12388)
  t823 = extract<47:40>(v12388)
  t824 = extract<39:32>(v12388)
  t825 = extract<31:24>(v12388)
  t826 = extract<23:16>(v12388)
  t827 = extract<15:8>(v12388)
  t828 = extract<63:56>(v12394)
  t829 = extract<55:48>(v12394)
  t830 = extract<47:40>(v12394)
  t831 = extract<39:32>(v12394)
  t832 = extract<31:24>(v12394)
  t833 = extract<23:16>(v12394)
  t834 = extract<15:8>(v12394)
  t835 = extract<63:56>(v12402)
  t836 = extract<55:48>(v12402)
  t837 = extract<47:40>(v12402)
  t838 = extract<39:32>(v12402)
  t839 = extract<31:24>(v12402)
  t840 = extract<23:16>(v12402)
  t841 = extract<15:8>(v12402)
  t842 = extract<63:56>(v12432)
  t843 = extract<55:48>(v12432)
  t844 = extract<47:40>(v12432)
  t845 = extract<39:32>(v12432)
  t846 = extract<31:24>(v12432)
  t847 = extract<23:16>(v12432)
  t848 = extract<15:8>(v12432)
  t849 = extract<63:56>(v12412)
  t850 = extract<55:48>(v12412)
  t851 = extract<47:40>(v12412)
  t852 = extract<39:32>(v12412)
  t853 = extract<31:24>(v12412)
  t854 = extract<23:16>(v12412)
  t855 = extract<15:8>(v12412)
  t856 = extract<63:56>(v12416)
  t857 = extract<55:48>(v12416)
  t858 = extract<47:40>(v12416)
  t859 = extract<39:32>(v12416)
  t860 = extract<31:24>(v12416)
  t861 = extract<23:16>(v12416)
  t862 = extract<15:8>(v12416)
  t863 = extract<63:56>(v12418)
  t864 = extract<55:48>(v12418)
  t865 = extract<47:40>(v12418)
  t866 = extract<39:32>(v12418)
  t867 = extract<31:24>(v12418)
  t868 = extract<23:16>(v12418)
  t869 = extract<15:8>(v12418)
  t870 = extract<63:56>(v12424)
  t871 = extract<55:48>(v12424)
  t872 = extract<47:40>(v12424)
  t873 = extract<39:32>(v12424)
  t874 = extract<31:24>(v12424)
  t875 = extract<23:16>(v12424)
  t876 = extract<15:8>(v12424)
  t877 = extract<63:56>(v12804)
  t878 = extract<55:48>(v12804)
  t879 = extract<47:40>(v12804)
  t880 = extract<39:32>(v12804)
  t881 = extract<31:24>(v12804)
  t882 = extract<23:16>(v12804)
  t883 = extract<15:8>(v12804)
  t884 = extract<63:56>(v12434)
  t885 = extract<55:48>(v12434)
  t886 = extract<47:40>(v12434)
  t887 = extract<39:32>(v12434)
  t888 = extract<31:24>(v12434)
  t889 = extract<23:16>(v12434)
  t890 = extract<15:8>(v12434)
  t891 = extract<63:56>(v12438)
  t892 = extract<55:48>(v12438)
  t893 = extract<47:40>(v12438)
  t894 = extract<39:32>(v12438)
  t895 = extract<31:24>(v12438)
  t896 = extract<23:16>(v12438)
  t897 = extract<15:8>(v12438)
  t898 = concat(v12495, v12496, v12497, v12498, v12499, v12500, v12501, v12502, v12476, v12477, v12478, v12479, v12480, v12481, v12482, v12483)
  t899 = concat(v12525, v12526, v12527, v12528, v12529, v12530, v12531, v12532, v12506, v12507, v12508, v12509, v12510, v12511, v12512, v12513)
  t900 = concat(v12566, v12567, v12568, v12569, v12570, v12571, v12572, v12573, v12555, v12556, v12557, v12558, v12559, v12560, v12561, v12562)
  t901 = concat(v12672, v12673, v12674, v12675, v12676, v12677, v12678, v12679, v12634, v12635, v12636, v12637, v12638, v12639, v12640, v12641)
  t902 = concat(v12862, v12863, v12864, v12865, v12866, v12867, v12868, v12869, v12851, v12852, v12853, v12854, v12855, v12856, v12857, v12858)
  t903 = concat(v12884, v12885, v12886, v12887, v12888, v12889, v12890, v12891, v12873, v12874, v12875, v12876, v12877, v12878, v12879, v12880)
  t904 = concat(v12925, v12926, v12927, v12928, v12929, v12930, v12931, v12932, v12906, v12907, v12908, v12909, v12910, v12911, v12912, v12913)
  t905 = concat(v12985, v12986, v12987, v12988, v12989, v12990, v12991, v12992, v12966, v12967, v12968, v12969, v12970, v12971, v12972, v12973)
  t906 = concat(v13015, v13016, v13017, v13018, v13019, v13020, v13021, v13022, v12996, v12997, v12998, v12999, v13000, v13001, v13002, v13003)
  t907 = concat(v13026, v13027, v13028, v13029, v13030, v13031, v13032, v13033, v13007, v13008, v13009, v13010, v13011, v13012, v13013, v13014)
  t908 = extract<63:56>(v14173)
  t909 = extract<55:48>(v14173)
  t910 = extract<47:40>(v14173)
  t911 = extract<39:32>(v14173)
  t912 = extract<31:24>(v14173)
  t913 = extract<23:16>(v14173)
  t914 = extract<15:8>(v14173)
  t915 = extract<63:56>(v14171)
  t916 = extract<55:48>(v14171)
  t917 = extract<47:40>(v14171)
  t918 = extract<39:32>(v14171)
  t919 = extract<31:24>(v14171)
  t920 = extract<23:16>(v14171)
  t921 = extract<15:8>(v14171)
  t922 = extract<63:56>(v14159)
  t923 = extract<55:48>(v14159)
  t924 = extract<47:40>(v14159)
  t925 = extract<39:32>(v14159)
  t926 = extract<31:24>(v14159)
  t927 = extract<23:16>(v14159)
  t928 = extract<15:8>(v14159)
  t929 = extract<63:56>(v14169)
  t930 = extract<55:48>(v14169)
  t931 = extract<47:40>(v14169)
  t932 = extract<39:32>(v14169)
  t933 = extract<31:24>(v14169)
  t934 = extract<23:16>(v14169)
  t935 = extract<15:8>(v14169)
  t936 = extract<63:56>(v14161)
  t937 = extract<55:48>(v14161)
  t938 = extract<47:40>(v14161)
  t939 = extract<39:32>(v14161)
  t940 = extract<31:24>(v14161)
  t941 = extract<23:16>(v14161)
  t942 = extract<15:8>(v14161)
  t943 = extract<63:56>(v14177)
  t944 = extract<55:48>(v14177)
  t945 = extract<47:40>(v14177)
  t946 = extract<39:32>(v14177)
  t947 = extract<31:24>(v14177)
  t948 = extract<23:16>(v14177)
  t949 = extract<15:8>(v14177)
  t950 = extract<63:56>(v14175)
  t951 = extract<55:48>(v14175)
  t952 = extract<47:40>(v14175)
  t953 = extract<39:32>(v14175)
  t954 = extract<31:24>(v14175)
  t955 = extract<23:16>(v14175)
  t956 = extract<15:8>(v14175)
  t957 = extract<63:56>(v14179)
  t958 = extract<55:48>(v14179)
  t959 = extract<47:40>(v14179)
  t960 = extract<39:32>(v14179)
  t961 = extract<31:24>(v14179)
  t962 = extract<23:16>(v14179)
  t963 = extract<15:8>(v14179)
  t964 = extract<63:56>(v14153)
  t965 = extract<55:48>(v14153)
  t966 = extract<47:40>(v14153)
  t967 = extract<39:32>(v14153)
  t968 = extract<31:24>(v14153)
  t969 = extract<23:16>(v14153)
  t970 = extract<15:8>(v14153)
  t971 = extract<63:56>(v14300)
  t972 = extract<55:48>(v14300)
  t973 = extract<47:40>(v14300)
  t974 = extract<39:32>(v14300)
  t975 = extract<31:24>(v14300)
  t976 = extract<23:16>(v14300)
  t977 = extract<15:8>(v14300)
  t978 = extract<63:56>(v14349)
  t979 = extract<55:48>(v14349)
  t980 = extract<47:40>(v14349)
  t981 = extract<39:32>(v14349)
  t982 = extract<31:24>(v14349)
  t983 = extract<23:16>(v14349)
  t984 = extract<15:8>(v14349)
  t985 = extract<63:56>(v14369)
  t986 = extract<55:48>(v14369)
  t987 = extract<47:40>(v14369)
  t988 = extract<39:32>(v14369)
  t989 = extract<31:24>(v14369)
  t990 = extract<23:16>(v14369)
  t991 = extract<15:8>(v14369)
  t992 = extract<63:56>(v14402)
  t993 = extract<55:48>(v14402)
  t994 = extract<47:40>(v14402)
  t995 = extract<39:32>(v14402)
  t996 = extract<31:24>(v14402)
  t997 = extract<23:16>(v14402)
  t998 = extract<15:8>(v14402)
  t999 = extract<63:56>(v14452)
  t1000 = extract<55:48>(v14452)
  t1001 = extract<47:40>(v14452)
  t1002 = extract<39:32>(v14452)
  t1003 = extract<31:24>(v14452)
  t1004 = extract<23:16>(v14452)
  t1005 = extract<15:8>(v14452)
  t1006 = extract<63:56>(v14508)
  t1007 = extract<55:48>(v14508)
  t1008 = extract<47:40>(v14508)
  t1009 = extract<39:32>(v14508)
  t1010 = extract<31:24>(v14508)
  t1011 = extract<23:16>(v14508)
  t1012 = extract<15:8>(v14508)
  t1013 = extract<63:56>(v14447)
  t1014 = extract<55:48>(v14447)
  t1015 = extract<47:40>(v14447)
  t1016 = extract<39:32>(v14447)
  t1017 = extract<31:24>(v14447)
  t1018 = extract<23:16>(v14447)
  t1019 = extract<15:8>(v14447)
  t1020 = extract<63:56>(v14792)
  t1021 = extract<55:48>(v14792)
  t1022 = extract<47:40>(v14792)
  t1023 = extract<39:32>(v14792)
  t1024 = extract<31:24>(v14792)
  t1025 = extract<23:16>(v14792)
  t1026 = extract<15:8>(v14792)
  t1027 = extract<63:56>(v14768)
  t1028 = extract<55:48>(v14768)
  t1029 = extract<47:40>(v14768)
  t1030 = extract<39:32>(v14768)
  t1031 = extract<31:24>(v14768)
  t1032 = extract<23:16>(v14768)
  t1033 = extract<15:8>(v14768)
  t1034 = extract<63:56>(v14731)
  t1035 = extract<55:48>(v14731)
  t1036 = extract<47:40>(v14731)
  t1037 = extract<39:32>(v14731)
  t1038 = extract<31:24>(v14731)
  t1039 = extract<23:16>(v14731)
  t1040 = extract<15:8>(v14731)
  t1041 = extract<63:56>(v14910)
  t1042 = extract<55:48>(v14910)
  t1043 = extract<47:40>(v14910)
  t1044 = extract<39:32>(v14910)
  t1045 = extract<31:24>(v14910)
  t1046 = extract<23:16>(v14910)
  t1047 = extract<15:8>(v14910)
  t1048 = extract<63:56>(v14904)
  t1049 = extract<55:48>(v14904)
  t1050 = extract<47:40>(v14904)
  t1051 = extract<39:32>(v14904)
  t1052 = extract<31:24>(v14904)
  t1053 = extract<23:16>(v14904)
  t1054 = extract<15:8>(v14904)
  t1055 = extract<63:56>(v14908)
  t1056 = extract<55:48>(v14908)
  t1057 = extract<47:40>(v14908)
  t1058 = extract<39:32>(v14908)
  t1059 = extract<31:24>(v14908)
  t1060 = extract<23:16>(v14908)
  t1061 = extract<15:8>(v14908)
  t1062 = extract<63:56>(v14912)
  t1063 = extract<55:48>(v14912)
  t1064 = extract<47:40>(v14912)
  t1065 = extract<39:32>(v14912)
  t1066 = extract<31:24>(v14912)
  t1067 = extract<23:16>(v14912)
  t1068 = extract<15:8>(v14912)
  t1069 = extract<63:56>(v14900)
  t1070 = extract<55:48>(v14900)
  t1071 = extract<47:40>(v14900)
  t1072 = extract<39:32>(v14900)
  t1073 = extract<31:24>(v14900)
  t1074 = extract<23:16>(v14900)
  t1075 = extract<15:8>(v14900)
  t1076 = extract<63:56>(v14902)
  t1077 = extract<55:48>(v14902)
  t1078 = extract<47:40>(v14902)
  t1079 = extract<39:32>(v14902)
  t1080 = extract<31:24>(v14902)
  t1081 = extract<23:16>(v14902)
  t1082 = extract<15:8>(v14902)
  t1083 = extract<63:56>(v14914)
  t1084 = extract<55:48>(v14914)
  t1085 = extract<47:40>(v14914)
  t1086 = extract<39:32>(v14914)
  t1087 = extract<31:24>(v14914)
  t1088 = extract<23:16>(v14914)
  t1089 = extract<15:8>(v14914)
  t1090 = concat(v15005, v15006, v15007, v15008, v15009, v15010, v15011, v15012, v14994, v14995, v14996, v14997, v14998, v14999, v15000, v15001)
  t1091 = concat(v13972, v13973, v13974, v13975, v13976, v13977, v13978, v13979, v14983, v14984, v14985, v14986, v14987, v14988, v14989, v14990)
  t1092 = concat(v14972, v14973, v14974, v14975, v14976, v14977, v14978, v14979, v13941, v13942, v13943, v13944, v13945, v13946, v13947, v13948)
  t1093 = concat(v14961, v14962, v14963, v14964, v14965, v14966, v14967, v14968, v14950, v14951, v14952, v14953, v14954, v14955, v14956, v14957)
  t1094 = concat(v14830, v14831, v14832, v14833, v14834, v14835, v14836, v14837, v13710, v13711, v13712, v13713, v13714, v13715, v13716, v13717)
  t1095 = concat(v13473, v13474, v13475, v13476, v13477, v13478, v13479, v13480, v14939, v14940, v14941, v14942, v14943, v14944, v14945, v14946)
  t1096 = concat(v14928, v14929, v14930, v14931, v14932, v14933, v14934, v14935, v14917, v14918, v14919, v14920, v14921, v14922, v14923, v14924)
  t1097 = concat(v14806, v14807, v14808, v14809, v14810, v14811, v14812, v14813, v13251, v13252, v13253, v13254, v13255, v13256, v13257, v13258)
  t1098 = extract<63:56>(v15871)
  t1099 = extract<55:48>(v15871)
  t1100 = extract<47:40>(v15871)
  t1101 = extract<39:32>(v15871)
  t1102 = extract<31:24>(v15871)
  t1103 = extract<23:16>(v15871)
  t1104 = extract<15:8>(v15871)
  t1105 = extract<63:56>(v15915)
  t1106 = extract<55:48>(v15915)
  t1107 = extract<47:40>(v15915)
  t1108 = extract<39:32>(v15915)
  t1109 = extract<31:24>(v15915)
  t1110 = extract<23:16>(v15915)
  t1111 = extract<15:8>(v15915)
  t1112 = extract<63:56>(v15921)
  t1113 = extract<55:48>(v15921)
  t1114 = extract<47:40>(v15921)
  t1115 = extract<39:32>(v15921)
  t1116 = extract<31:24>(v15921)
  t1117 = extract<23:16>(v15921)
  t1118 = extract<15:8>(v15921)
  t1119 = extract<63:56>(v15929)
  t1120 = extract<55:48>(v15929)
  t1121 = extract<47:40>(v15929)
  t1122 = extract<39:32>(v15929)
  t1123 = extract<31:24>(v15929)
  t1124 = extract<23:16>(v15929)
  t1125 = extract<15:8>(v15929)
  t1126 = extract<63:56>(v15959)
  t1127 = extract<55:48>(v15959)
  t1128 = extract<47:40>(v15959)
  t1129 = extract<39:32>(v15959)
  t1130 = extract<31:24>(v15959)
  t1131 = extract<23:16>(v15959)
  t1132 = extract<15:8>(v15959)
  t1133 = extract<63:56>(v15939)
  t1134 = extract<55:48>(v15939)
  t1135 = extract<47:40>(v15939)
  t1136 = extract<39:32>(v15939)
  t1137 = extract<31:24>(v15939)
  t1138 = extract<23:16>(v15939)
  t1139 = extract<15:8>(v15939)
  t1140 = extract<63:56>(v15943)
  t1141 = extract<55:48>(v15943)
  t1142 = extract<47:40>(v15943)
  t1143 = extract<39:32>(v15943)
  t1144 = extract<31:24>(v15943)
  t1145 = extract<23:16>(v15943)
  t1146 = extract<15:8>(v15943)
  t1147 = extract<63:56>(v15945)
  t1148 = extract<55:48>(v15945)
  t1149 = extract<47:40>(v15945)
  t1150 = extract<39:32>(v15945)
  t1151 = extract<31:24>(v15945)
  t1152 = extract<23:16>(v15945)
  t1153 = extract<15:8>(v15945)
  t1154 = extract<63:56>(v15951)
  t1155 = extract<55:48>(v15951)
  t1156 = extract<47:40>(v15951)
  t1157 = extract<39:32>(v15951)
  t1158 = extract<31:24>(v15951)
  t1159 = extract<23:16>(v15951)
  t1160 = extract<15:8>(v15951)
  t1161 = extract<63:56>(v16320)
  t1162 = extract<55:48>(v16320)
  t1163 = extract<47:40>(v16320)
  t1164 = extract<39:32>(v16320)
  t1165 = extract<31:24>(v16320)
  t1166 = extract<23:16>(v16320)
  t1167 = extract<15:8>(v16320)
  t1168 = extract<63:56>(v15961)
  t1169 = extract<55:48>(v15961)
  t1170 = extract<47:40>(v15961)
  t1171 = extract<39:32>(v15961)
  t1172 = extract<31:24>(v15961)
  t1173 = extract<23:16>(v15961)
  t1174 = extract<15:8>(v15961)
  t1175 = extract<63:56>(v16750)
  t1176 = extract<55:48>(v16750)
  t1177 = extract<47:40>(v16750)
  t1178 = extract<39:32>(v16750)
  t1179 = extract<31:24>(v16750)
  t1180 = extract<23:16>(v16750)
  t1181 = extract<15:8>(v16750)
  t1182 = extract<63:56>(v16899)
  t1183 = extract<55:48>(v16899)
  t1184 = extract<47:40>(v16899)
  t1185 = extract<39:32>(v16899)
  t1186 = extract<31:24>(v16899)
  t1187 = extract<23:16>(v16899)
  t1188 = extract<15:8>(v16899)
  t1189 = extract<31:0>(v17942)
  t1190 = extract<31:0>(v18026)
  t1191 = extract<31:0>(v18098)
  t1192 = extract<31:0>(v18217)
  t1193 = extract<63:56>(v18271)
  t1194 = extract<55:48>(v18271)
  t1195 = extract<47:40>(v18271)
  t1196 = extract<39:32>(v18271)
  t1197 = extract<31:24>(v18271)
  t1198 = extract<23:16>(v18271)
  t1199 = extract<15:8>(v18271)
  t1200 = extract<63:56>(v18310)
  t1201 = extract<55:48>(v18310)
  t1202 = extract<47:40>(v18310)
  t1203 = extract<39:32>(v18310)
  t1204 = extract<31:24>(v18310)
  t1205 = extract<23:16>(v18310)
  t1206 = extract<15:8>(v18310)
  t1207 = (v18377 - v18384)
  t1208 = extract<31:0>(v18420)
  t1209 = extract<63:56>(v20275)
  t1210 = extract<55:48>(v20275)
  t1211 = extract<47:40>(v20275)
  t1212 = extract<39:32>(v20275)
  t1213 = extract<31:24>(v20275)
  t1214 = extract<23:16>(v20275)
  t1215 = extract<15:8>(v20275)
  t1216 = extract<63:56>(v20383)
  t1217 = extract<55:48>(v20383)
  t1218 = extract<47:40>(v20383)
  t1219 = extract<39:32>(v20383)
  t1220 = extract<31:24>(v20383)
  t1221 = extract<23:16>(v20383)
  t1222 = extract<15:8>(v20383)
  t1223 = extract<63:56>(v20701)
  t1224 = extract<55:48>(v20701)
  t1225 = extract<47:40>(v20701)
  t1226 = extract<39:32>(v20701)
  t1227 = extract<31:24>(v20701)
  t1228 = extract<23:16>(v20701)
  t1229 = extract<15:8>(v20701)
  t1230 = extract<63:56>(v20784)
  t1231 = extract<55:48>(v20784)
  t1232 = extract<47:40>(v20784)
  t1233 = extract<39:32>(v20784)
  t1234 = extract<31:24>(v20784)
  t1235 = extract<23:16>(v20784)
  t1236 = extract<15:8>(v20784)
  t1237 = extract<63:56>(v20843)
  t1238 = extract<55:48>(v20843)
  t1239 = extract<47:40>(v20843)
  t1240 = extract<39:32>(v20843)
  t1241 = extract<31:24>(v20843)
  t1242 = extract<23:16>(v20843)
  t1243 = extract<15:8>(v20843)
  t1244 = extract<63:56>(v20782)
  t1245 = extract<55:48>(v20782)
  t1246 = extract<47:40>(v20782)
  t1247 = extract<39:32>(v20782)
  t1248 = extract<31:24>(v20782)
  t1249 = extract<23:16>(v20782)
  t1250 = extract<15:8>(v20782)
  t1251 = extract<63:56>(v20885)
  t1252 = extract<55:48>(v20885)
  t1253 = extract<47:40>(v20885)
  t1254 = extract<39:32>(v20885)
  t1255 = extract<31:24>(v20885)
  t1256 = extract<23:16>(v20885)
  t1257 = extract<15:8>(v20885)
  t1258 = extract<63:56>(v20921)
  t1259 = extract<55:48>(v20921)
  t1260 = extract<47:40>(v20921)
  t1261 = extract<39:32>(v20921)
  t1262 = extract<31:24>(v20921)
  t1263 = extract<23:16>(v20921)
  t1264 = extract<15:8>(v20921)
  t1265 = extract<63:56>(v20960)
  t1266 = extract<55:48>(v20960)
  t1267 = extract<47:40>(v20960)
  t1268 = extract<39:32>(v20960)
  t1269 = extract<31:24>(v20960)
  t1270 = extract<23:16>(v20960)
  t1271 = extract<15:8>(v20960)
  t1272 = extract<63:56>(v21160)
  t1273 = extract<55:48>(v21160)
  t1274 = extract<47:40>(v21160)
  t1275 = extract<39:32>(v21160)
  t1276 = extract<31:24>(v21160)
  t1277 = extract<23:16>(v21160)
  t1278 = extract<15:8>(v21160)
  t1279 = extract<63:56>(v21201)
  t1280 = extract<55:48>(v21201)
  t1281 = extract<47:40>(v21201)
  t1282 = extract<39:32>(v21201)
  t1283 = extract<31:24>(v21201)
  t1284 = extract<23:16>(v21201)
  t1285 = extract<15:8>(v21201)
  t1286 = extract<63:56>(v21222)
  t1287 = extract<55:48>(v21222)
  t1288 = extract<47:40>(v21222)
  t1289 = extract<39:32>(v21222)
  t1290 = extract<31:24>(v21222)
  t1291 = extract<23:16>(v21222)
  t1292 = extract<15:8>(v21222)
  t1293 = extract<63:56>(v21241)
  t1294 = extract<55:48>(v21241)
  t1295 = extract<47:40>(v21241)
  t1296 = extract<39:32>(v21241)
  t1297 = extract<31:24>(v21241)
  t1298 = extract<23:16>(v21241)
  t1299 = extract<15:8>(v21241)
  t1300 = extract<63:56>(v23383)
  t1301 = extract<55:48>(v23383)
  t1302 = extract<47:40>(v23383)
  t1303 = extract<39:32>(v23383)
  t1304 = extract<31:24>(v23383)
  t1305 = extract<23:16>(v23383)
  t1306 = extract<15:8>(v23383)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141fdd856: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14073ccb4: mov rbp, rsp
    rbp = v2770;

    // 0x14073ccbe: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14073ccc9: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14073ccd5: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x14073ccdd: mov r10, qword ptr [r12 + 0x120]
    r10 = v2057;

    // 0x14073cce5: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14073cd0c: mov rdx, rcx
    rdx = v2850;

    // 0x14073cd16: sub rax, r10
    rax = t1;

    // 0x14073cd1d: sub rax, rdi
    rax = t2;

    // 0x14073cd2a: add rcx, rax
    rcx = t3;

    // 0x14073cd2d: imul rcx, rdx
    rcx = v2885;

    // 0x14073cd31: mov r15, rdx
    r15 = v2852;

    // 0x14073cd38: add rdi, r10
    rdi = t4;

    // 0x14073cd3b: add rdi, rcx
    rdi = t5;

    // 0x14073cd3e: mov rsi, r8
    rsi = v2818;

    // 0x14073cd4f: mov rax, rsi
    rax = v2928;

    // 0x14073cd55: mov rcx, rax
    rcx = v2939;

    // 0x14073cd58: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14073cd61: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14073cd70: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14073cd7c: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14073cd8b: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14073cd9a: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14073cda9: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14073cdb8: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14073cdc7: mov r11, qword ptr [r12 + 0x30]
    r11 = v2050;

    // 0x14073ce1f: lea r9, [r8 + r10]
    r9 = t6;

    // 0x14073ce34: sub r8, r9
    r8 = t7;

    // 0x14073ce3e: add r11, r8
    r11 = t8;

    // 0x14073ce48: add rax, rcx
    rax = v2944;

    // 0x14073ce5a: add rsi, rsi
    rsi = v3211;

    // 0x14073ce67: lea rcx, [rax + r8]
    rcx = v3226;

    // 0x14073ce6b: mov r9, rcx
    r9 = v3228;

    // 0x14073ce6e: sub rcx, rsi
    rcx = v3228;

    // 0x14073ce74: mov rsi, rax
    rsi = v3193;

    // 0x14073cebf: add rax, r10
    rax = t9;

    // 0x14073cec2: sub rax, rsi
    rax = t10;

    // 0x14073ced6: add rcx, rax
    rcx = t11;

    // 0x14073cee6: mov r13, r14
    r13 = v2822;

    // 0x14073cef4: mov r8, r10
    r8 = v2820;

    // 0x14073cef7: sub r8, rax
    r8 = t12;

    // 0x14073cefe: add rdx, r8
    rdx = t13;

    // 0x14073cf0b: add rax, rdx
    rax = t14;

    // 0x14073cf0e: imul rcx, r15
    rcx = v3396;

    // 0x14073cf16: mov r15, rcx
    r15 = v3471;

    // 0x14073cf19: mov rsi, rcx
    rsi = v3471;

    // 0x14073cf20: mov rdx, rdi
    rdx = v3054;

    // 0x14073cf27: mov r8, rdi
    r8 = v3054;

    // 0x14073cf37: sub rcx, rdi
    rcx = v3471;

    // 0x14073cf56: or r15, rcx
    r15 = v3529;

    // 0x14073cf61: mov r8, rsi
    r8 = v3475;

    // 0x14073cf82: mov r14, r15
    r14 = v3585;

    // 0x14073cf85: xor r14, rbx
    r14 = v3645;

    // 0x14073cf8c: mov rdx, r14
    rdx = v3656;

    // 0x14073cfa5: mov r11, r14
    r11 = v3656;

    // 0x14073cfab: shr r11, cl
    r11 = v3697;

    // 0x14073cfc0: mov rsi, r15
    rsi = v3585;

    // 0x14073cfc3: xor rsi, r13
    rsi = v3724;

    // 0x14073cfca: mov rdx, rsi
    rdx = v3735;

    // 0x14073cfd1: mov r10, rsi
    r10 = v3735;

    // 0x14073cfd7: shr r10, cl
    r10 = v3748;

    // 0x14073cffa: mov r13, r15
    r13 = v3585;

    // 0x14073cffd: xor r13, rbx
    r13 = v3797;

    // 0x14073d004: mov rdx, r13
    rdx = v3808;

    // 0x14073d00b: mov r14, r13
    r14 = v3808;

    // 0x14073d011: shr r14, cl
    r14 = v3821;

    // 0x14073d016: shr r14, cl
    r14 = v3825;

    // 0x14073d02d: xor r14, r10
    r14 = v3786;

    // 0x14073d03a: xor r15, r11
    r15 = v3868;

    // 0x14073d041: mov rdx, r15
    rdx = v3877;

    // 0x14073d048: mov rbx, r15
    rbx = v3877;

    // 0x14073d04e: shr rbx, cl
    rbx = v3890;

    // 0x14073d096: imul rax, rcx
    rax = v3459;

    // 0x14073d09a: mov r15, rcx
    r15 = v3992;

    // 0x14073d0ae: mov r11, qword ptr [rbp - 0x18]
    r11 = v2822;

    // 0x14073d0b5: add rcx, qword ptr [rbp - 0x10]
    rcx = t15;

    // 0x14073d0b9: sub rcx, rax
    rcx = t16;

    // 0x14073d0c6: add rdx, rcx
    rdx = t17;

    // 0x14073d0d0: add rax, r13
    rax = t18;

    // 0x14073d0d3: mov r14, qword ptr [rbp - 0x30]
    r14 = v2852;

    // 0x14073d0d7: imul rdx, r14
    rdx = v4040;

    // 0x14073d0e9: mov rdi, rcx
    rdi = v4064;

    // 0x14073d0ec: mov r8, rcx
    r8 = v4064;

    // 0x14073d0ef: xor rdi, rax
    rdi = v4066;

    // 0x14073d0f6: mov rsi, rdi
    rsi = v4079;

    // 0x14073d0fd: mov rdx, rdi
    rdx = v4079;

    // 0x14073d103: shr rdx, cl
    rdx = v4092;

    // 0x14073d11c: mov rdi, r8
    rdi = v4070;

    // 0x14073d11f: xor rdi, rax
    rdi = v4123;

    // 0x14073d126: mov rsi, rdi
    rsi = v4134;

    // 0x14073d12d: mov r9, rdi
    r9 = v4134;

    // 0x14073d133: shr r9, cl
    r9 = v4147;

    // 0x14073d145: mov r10, r9
    r10 = v4174;

    // 0x14073d15f: mov rdi, r8
    rdi = v4070;

    // 0x14073d162: mov r9, r8
    r9 = v4070;

    // 0x14073d169: xor rdi, rdx
    rdi = v4196;

    // 0x14073d170: mov rsi, rdi
    rsi = v4220;

    // 0x14073d177: mov r8, rdi
    r8 = v4220;

    // 0x14073d17d: shr r8, cl
    r8 = v4233;

    // 0x14073d1b0: mov r11, qword ptr [rbp - 0x48]
    r11 = v2820;

    // 0x14073d1b4: sub r13, r11
    r13 = t19;

    // 0x14073d1e3: mov r8, r9
    r8 = v4200;

    // 0x14073d1e6: xor r8, rax
    r8 = v4356;

    // 0x14073d1ed: mov rsi, r8
    rsi = v4367;

    // 0x14073d1f4: mov r9, r8
    r9 = v4367;

    // 0x14073d1fa: shr r9, cl
    r9 = v4380;

    // 0x14073d242: or r15, rcx
    r15 = v4441;

    // 0x14073d245: lea rcx, [rdi + r13]
    rcx = t20;

    // 0x14073d24d: mov r13, qword ptr [rbp - 0x28]
    r13 = v2856;

    // 0x14073d251: add rdi, r13
    rdi = t21;

    // 0x14073d254: sub rdi, rcx
    rdi = v4496;

    // 0x14073d257: add rdx, r11
    rdx = t22;

    // 0x14073d25a: add rdx, rcx
    rdx = v4512;

    // 0x14073d25d: imul rdi, r14
    rdi = v4504;

    // 0x14073d261: add rdx, rdi
    rdx = t23;

    // 0x14073d27b: mov r8, rax
    r8 = v4542;

    // 0x14073d27e: xor r8, rdi
    r8 = v4544;

    // 0x14073d285: mov rsi, r8
    rsi = v4555;

    // 0x14073d28c: mov rdx, r8
    rdx = v4555;

    // 0x14073d292: shr rdx, cl
    rdx = v4568;

    // 0x14073d2ab: mov r8, rax
    r8 = v4542;

    // 0x14073d2ae: xor r8, rdi
    r8 = v4599;

    // 0x14073d2b5: mov rsi, r8
    rsi = v4610;

    // 0x14073d2bc: mov r9, r8
    r9 = v4610;

    // 0x14073d2c2: shr r9, cl
    r9 = v4623;

    // 0x14073d2d4: mov r10, r9
    r10 = v4650;

    // 0x14073d2ee: mov rdi, rax
    rdi = v4542;

    // 0x14073d2f5: xor rdi, rdx
    rdi = v4672;

    // 0x14073d2fc: mov rsi, rdi
    rsi = v4694;

    // 0x14073d303: mov r9, rdi
    r9 = v4694;

    // 0x14073d309: shr r9, cl
    r9 = v4707;

    // 0x14073d31b: mov r14, r10
    r14 = v4661;

    // 0x14073d339: mov r11, qword ptr [rbp - 0x18]
    r11 = v2822;

    // 0x14073d368: xor rax, r8
    rax = v4813;

    // 0x14073d36f: mov rsi, rax
    rsi = v4822;

    // 0x14073d376: mov r10, rax
    r10 = v4822;

    // 0x14073d37c: shr r10, cl
    r10 = v4835;

    // 0x14073d3b2: mov rsi, r15
    rsi = v4481;

    // 0x14073d3b5: or rsi, rax
    rsi = v4896;

    // 0x14073d3bc: mov rax, qword ptr [rbp - 0x68]
    rax = v4302;

    // 0x14073d3c0: lea rcx, [rdi + rax]
    rcx = t24;

    // 0x14073d3c8: add rdi, r13
    rdi = t25;

    // 0x14073d3cb: sub rdi, rcx
    rdi = v4942;

    // 0x14073d3ce: add rdx, qword ptr [rbp - 0x48]
    rdx = t26;

    // 0x14073d3d2: add rdx, rcx
    rdx = v4958;

    // 0x14073d3d5: imul rdi, qword ptr [rbp - 0x30]
    rdi = v4950;

    // 0x14073d3da: add rdx, rdi
    rdx = t27;

    // 0x14073d3f4: mov rdi, rcx
    rdi = v4988;

    // 0x14073d3f7: mov r9, rcx
    r9 = v4988;

    // 0x14073d3fa: xor rdi, rdx
    rdi = v4990;

    // 0x14073d401: mov rsi, rdi
    rsi = v5003;

    // 0x14073d408: mov r8, rdi
    r8 = v5003;

    // 0x14073d40e: shr r8, cl
    r8 = v5016;

    // 0x14073d427: mov rdi, r9
    rdi = v4994;

    // 0x14073d42a: mov r10, r9
    r10 = v4994;

    // 0x14073d42d: xor rdi, rdx
    rdi = v5047;

    // 0x14073d434: mov rsi, rdi
    rsi = v5060;

    // 0x14073d43b: mov r9, rdi
    r9 = v5060;

    // 0x14073d441: shr r9, cl
    r9 = v5073;

    // 0x14073d46d: mov r14, r9
    r14 = v5100;

    // 0x14073d4a1: mov rbx, r10
    rbx = v5051;

    // 0x14073d4ab: mov r9, r10
    r9 = v5051;

    // 0x14073d4ae: xor r9, r8
    r9 = v5178;

    // 0x14073d4b5: mov rsi, r9
    rsi = v5202;

    // 0x14073d4bc: mov r10, r9
    r10 = v5202;

    // 0x14073d4c6: shr r10, cl
    r10 = v5215;

    // 0x14073d4cb: shr r10, cl
    r10 = v5223;

    // 0x14073d4d5: xor r10, r14
    r10 = v5130;

    // 0x14073d50d: mov r9, rbx
    r9 = v5180;

    // 0x14073d510: xor r9, rax
    r9 = v5314;

    // 0x14073d517: mov rsi, r9
    rsi = v5325;

    // 0x14073d51e: mov r10, r9
    r10 = v5325;

    // 0x14073d524: shr r10, cl
    r10 = v5338;

    // 0x14073d55f: or r15, r13
    r15 = v5165;

    // 0x14073d562: mov r13, r8
    r13 = v5301;

    // 0x14073d575: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2820;

    // 0x14073d579: add rcx, rsi
    rcx = t28;

    // 0x14073d57c: add rcx, rdi
    rcx = t29;

    // 0x14073d586: or r13, qword ptr [rbp - 0x70]
    r13 = v5437;

    // 0x14073d58a: mov r15, qword ptr [rbp - 0x68]
    r15 = v4302;

    // 0x14073d58e: lea rax, [rdx + r15]
    rax = t30;

    // 0x14073d592: imul rax, r13
    rax = v5484;

    // 0x14073d596: mov r8, qword ptr [rbp - 0x28]
    r8 = v2856;

    // 0x14073d59a: add rdx, r8
    rdx = t31;

    // 0x14073d59d: sub rdx, rax
    rdx = t32;

    // 0x14073d5a0: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2852;

    // 0x14073d5a4: imul rdx, rdi
    rdx = v5500;

    // 0x14073d5a8: add rax, rcx
    rax = t33;

    // 0x14073d5d0: lea rdx, [rcx + r15]
    rdx = t34;

    // 0x14073d5d4: imul rdx, r13
    rdx = v5554;

    // 0x14073d5d8: add rcx, r8
    rcx = t35;

    // 0x14073d5db: sub rcx, rdx
    rcx = t36;

    // 0x14073d5de: add rax, rsi
    rax = t37;

    // 0x14073d5e1: add rax, rdx
    rax = t38;

    // 0x14073d5e4: imul rcx, rdi
    rcx = v5568;

    // 0x14073d5e8: add rax, rcx
    rax = t39;

    // 0x14073d5f9: mov rax, qword ptr [rbp - 0x20]
    rax = v2972;

    // 0x14073d611: mov r9, r11
    r9 = v4769;

    // 0x14073d627: imul rdx, rdi
    rdx = v5646;

    // 0x14073d62b: mov r11, rdi
    r11 = v5508;

    // 0x14073d64c: add rcx, rsi
    rcx = t40;

    // 0x14073d64f: mov rdi, rsi
    rdi = v5446;

    // 0x14073d652: add rcx, r10
    rcx = t41;

    // 0x14073d659: mov rsi, r8
    rsi = v5615;

    // 0x14073d666: mov r8, r9
    r8 = v5627;

    // 0x14073d67c: imul rax, r11
    rax = v5734;

    // 0x14073d689: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4070;

    // 0x14073d6a8: mov rcx, r15
    rcx = v5482;

    // 0x14073d6ab: sub rcx, rax
    rcx = t42;

    // 0x14073d6b8: add rdx, rcx
    rdx = t43;

    // 0x14073d6bb: imul rdx, r13
    rdx = v5815;

    // 0x14073d6cf: sub rcx, rdx
    rcx = t44;

    // 0x14073d6dc: add rsi, rcx
    rsi = t45;

    // 0x14073d6df: add rax, rdi
    rax = t46;

    // 0x14073d6e2: add rax, rdx
    rax = t47;

    // 0x14073d6e5: imul rsi, r11
    rsi = v5854;

    // 0x14073d6e9: add rax, rsi
    rax = t48;

    // 0x14073d72b: mov rcx, rdi
    rcx = v5892;

    // 0x14073d73e: mov r8, qword ptr [rbp - 0x130]
    r8 = v3024;

    // 0x14073d745: mov rsi, r8
    rsi = v5960;

    // 0x14073d748: sub rsi, rdi
    rsi = v5962;

    // 0x14073d74b: and rsi, rdx
    rsi = t49;

    // 0x14073d74e: shr r8, 0x27
    r8 = t50;

    // 0x14073d759: adc r8d, 0
    r8 = t51;

    // 0x14073d761: adc r8d, -1
    r8 = t52;

    // 0x14073d765: sub r8d, edi
    r8 = t52;

    // 0x14073d768: shl r8, 0x27
    r8 = t53;

    // 0x14073d76c: or r8, rsi
    r8 = t54;

    // 0x14073d779: mov rbx, r8
    rbx = v6042;

    // 0x14073d77c: xor rbx, r10
    rbx = t55;

    // 0x14073d77f: imul rbx, r10
    rbx = t56;

    // 0x14073d783: mov rsi, rbx
    rsi = v6060;

    // 0x14073d786: shr rsi, 0x3c
    rsi = t57;

    // 0x14073d78a: mov rdi, rbx
    rdi = v6060;

    // 0x14073d794: shr rdi, cl
    rdi = v6073;

    // 0x14073d797: mov ecx, esi
    rcx = t58;

    // 0x14073d799: shr rdi, cl
    rdi = t59;

    // 0x14073d79c: xor rdi, rbx
    rdi = t60;

    // 0x14073d79f: imul rdi, r10
    rdi = t61;

    // 0x14073d7ad: mov rdx, r8
    rdx = v6042;

    // 0x14073d7b0: xor rdx, rbx
    rdx = t62;

    // 0x14073d7b3: imul rdx, rbx
    rdx = t63;

    // 0x14073d7b7: mov rsi, rdx
    rsi = v6118;

    // 0x14073d7ba: shr rsi, 0x3c
    rsi = t64;

    // 0x14073d7be: mov r10, rdx
    r10 = v6118;

    // 0x14073d7c4: shr r10, cl
    r10 = v6131;

    // 0x14073d7c7: mov ecx, esi
    rcx = t65;

    // 0x14073d7c9: shr r10, cl
    r10 = t66;

    // 0x14073d7cc: xor r10, rdx
    r10 = t67;

    // 0x14073d7cf: imul r10, rbx
    r10 = t68;

    // 0x14073d7d3: xor rdi, r10
    rdi = t69;

    // 0x14073d7e8: setne sil
    rsi = t70;

    // 0x14073d7f3: sete r14b
    r14 = t71;

    // 0x14073d808: mov rdi, r8
    rdi = v6042;

    // 0x14073d80b: xor rdi, rdx
    rdi = t72;

    // 0x14073d80e: imul rdi, rdx
    rdi = t73;

    // 0x14073d812: mov rsi, rdi
    rsi = v6227;

    // 0x14073d815: shr rsi, 0x3c
    rsi = t74;

    // 0x14073d819: mov rbx, rdi
    rbx = v6227;

    // 0x14073d81f: shr rbx, cl
    rbx = v6240;

    // 0x14073d822: mov ecx, esi
    rcx = t75;

    // 0x14073d824: shr rbx, cl
    rbx = t76;

    // 0x14073d827: xor rbx, rdi
    rbx = t77;

    // 0x14073d82a: imul rbx, rdx
    rbx = t78;

    // 0x14073d82e: xor rbx, r10
    rbx = t79;

    // 0x14073d849: setne sil
    rsi = t80;

    // 0x14073d854: sete dl
    rdx = t81;

    // 0x14073d867: mov rdi, r8
    rdi = v6042;

    // 0x14073d86a: xor rdi, r11
    rdi = t82;

    // 0x14073d86d: imul rdi, r11
    rdi = t83;

    // 0x14073d871: mov rsi, rdi
    rsi = v6347;

    // 0x14073d874: shr rsi, 0x3c
    rsi = t84;

    // 0x14073d878: mov rbx, rdi
    rbx = v6347;

    // 0x14073d87e: shr rbx, cl
    rbx = v6360;

    // 0x14073d881: mov ecx, esi
    rcx = t85;

    // 0x14073d883: shr rbx, cl
    rbx = t86;

    // 0x14073d886: xor rbx, rdi
    rbx = t87;

    // 0x14073d889: imul rbx, r11
    rbx = t88;

    // 0x14073d88d: and edx, r14d
    rdx = t89;

    // 0x14073d890: mov esi, edx
    rsi = t89;

    // 0x14073d898: xor rbx, r10
    rbx = t90;

    // 0x14073d8ac: setne dl
    rdx = t91;

    // 0x14073d8b6: sete dil
    rdi = t92;

    // 0x14073d8ba: mov edx, edi
    rdx = t93;

    // 0x14073d8c2: sub r15, r12
    r15 = t94;

    // 0x14073d8cf: add r15, rcx
    r15 = t95;

    // 0x14073d8d2: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2856;

    // 0x14073d8d6: sub rbx, r12
    rbx = t96;

    // 0x14073d8d9: add rbx, rcx
    rbx = t97;

    // 0x14073d8e6: add rdi, qword ptr [rbp - 0x48]
    rdi = t98;

    // 0x14073d8ea: add rdi, r12
    rdi = t99;

    // 0x14073d8ed: mov r10d, esi
    r10 = t89;

    // 0x14073d8f0: and r10d, edx
    r10 = t100;

    // 0x14073d8f3: imul rax, r10
    rax = t101;

    // 0x14073d8f7: mov rdx, r15
    rdx = v6475;

    // 0x14073d8fa: sub rdx, rax
    rdx = t102;

    // 0x14073d8fd: imul rdx, r13
    rdx = v6535;

    // 0x14073d901: mov rsi, rbx
    rsi = v6493;

    // 0x14073d904: sub rsi, rax
    rsi = t103;

    // 0x14073d907: sub rsi, rdx
    rsi = t104;

    // 0x14073d90a: add rax, rdi
    rax = t105;

    // 0x14073d90d: add rax, rdx
    rax = t106;

    // 0x14073d910: mov r11, qword ptr [rbp - 0x30]
    r11 = v2852;

    // 0x14073d914: imul rsi, r11
    rsi = v6557;

    // 0x14073d921: mov rdx, r13
    rdx = v5475;

    // 0x14073d924: or rdx, r10
    rdx = t107;

    // 0x14073d927: or rdx, rax
    rdx = v6600;

    // 0x14073d92a: imul rdx, r15
    rdx = t108;

    // 0x14073d92e: sub rbx, rdx
    rbx = t109;

    // 0x14073d931: add rdx, rdi
    rdx = t110;

    // 0x14073d934: imul rbx, r11
    rbx = v6618;

    // 0x14073d938: mov r12, qword ptr [rbp - 0x18]
    r12 = v2822;

    // 0x14073d95b: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3430;

    // 0x14073d95f: add rdx, rbx
    rdx = t111;

    // 0x14073d96c: add r9, rdx
    r9 = t112;

    // 0x14073d97c: add rdx, rbx
    rdx = t113;

    // 0x14073d989: add rdi, rdx
    rdi = t114;

    // 0x14073d994: sub rdi, r9
    rdi = v6724;

    // 0x14073d99b: add rdi, r9
    rdi = v6720;

    // 0x14073d99e: sub rbx, rdi
    rbx = v6673;

    // 0x14073d9a1: lea rcx, [rdi + rbp]
    rcx = v2782;

    // 0x14073d9c0: add rax, rbx
    rax = t115;

    // 0x14073d9c3: add rcx, rdi
    rcx = v6758;

    // 0x14073d9cd: sub rax, rdi
    rax = v6787;

    // 0x14073d9da: add rcx, rax
    rcx = t116;

    // 0x14073d9ee: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2972;

    // 0x14073da0c: mov rax, qword ptr [rbp - 0x50]
    rax = v5301;

    // 0x14073da17: or rax, qword ptr [rbp - 0xf0]
    rax = v6884;

    // 0x14073da1e: mov r9, rax
    r9 = v6891;

    // 0x14073da33: mov r15, qword ptr [rbp - 0x90]
    r15 = v3992;

    // 0x14073da3f: mov r14, rdx
    r14 = v6920;

    // 0x14073da55: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4916;

    // 0x14073da59: or rdx, r9
    rdx = v6949;

    // 0x14073da5c: imul rdx, rdi
    rdx = v6874;

    // 0x14073da60: mov r13, qword ptr [rbp - 0xe8]
    r13 = v5662;

    // 0x14073da6d: mov rsi, rdx
    rsi = v6976;

    // 0x14073da83: imul rdx, r11
    rdx = v7002;

    // 0x14073dabb: imul rdi, r10
    rdi = t117;

    // 0x14073dacf: sub rcx, rdi
    rcx = t118;

    // 0x14073dadc: add r9, rcx
    r9 = t119;

    // 0x14073dae6: add rdx, rdi
    rdx = t120;

    // 0x14073daf3: add rcx, rdx
    rcx = t121;

    // 0x14073daf6: mov r13, rcx
    r13 = v7142;

    // 0x14073db03: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5051;

    // 0x14073db0a: xor rcx, rdx
    rcx = v7152;

    // 0x14073db11: mov rsi, rcx
    rsi = v7163;

    // 0x14073db18: mov rbx, rcx
    rbx = v7163;

    // 0x14073db1b: mov rdi, rcx
    rdi = v7163;

    // 0x14073db1e: mov r10b, byte ptr [rbp - 0x40]
    r10 = t122;

    // 0x14073db22: mov ecx, r10d
    rcx = t123;

    // 0x14073db25: shr rbx, cl
    rbx = v7176;

    // 0x14073db2d: imul r9, r11
    r9 = v7116;

    // 0x14073db31: add r13, r9
    r13 = t124;

    // 0x14073db5a: imul r13, r15
    r13 = v7244;

    // 0x14073db81: sub rdi, r11
    rdi = v7250;

    // 0x14073db95: xor r8, rdx
    r8 = t125;

    // 0x14073db98: imul r8, rdx
    r8 = t126;

    // 0x14073db9c: mov rsi, r8
    rsi = v7316;

    // 0x14073db9f: shr rsi, 0x3c
    rsi = t127;

    // 0x14073dba3: mov r9, r8
    r9 = v7316;

    // 0x14073dba6: mov ecx, r10d
    rcx = t128;

    // 0x14073dba9: shr r9, cl
    r9 = v7329;

    // 0x14073dbac: mov ecx, esi
    rcx = t129;

    // 0x14073dbae: shr r9, cl
    r9 = t130;

    // 0x14073dbbe: mov rdi, rcx
    rdi = v7353;

    // 0x14073dbc1: xor r9, r8
    r9 = t131;

    // 0x14073dbc4: imul r9, rdx
    r9 = t132;

    // 0x14073dbc8: xor r9, qword ptr [rbp - 0xe0]
    r9 = t133;

    // 0x14073dbd4: mov rsi, rcx
    rsi = v7383;

    // 0x14073dbdb: mov edx, dword ptr [rbp - 0xa0]
    rdx = t89;

    // 0x14073dbe1: mov ecx, edx
    rcx = t89;

    // 0x14073dbe3: and ecx, r15d
    rcx = t134;

    // 0x14073dbe6: mov r10d, dword ptr [rbp - 0x9c]
    r10 = t135;

    // 0x14073dbed: and ecx, r10d
    rcx = t136;

    // 0x14073dbf6: mov r15, rdi
    r15 = v7361;

    // 0x14073dc1f: sub r13, r11
    r13 = v7246;

    // 0x14073dc26: add rax, r9
    rax = t137;

    // 0x14073dc29: sub rax, r15
    rax = v7519;

    // 0x14073dc3d: add r11, rax
    r11 = t138;

    // 0x14073dc44: sub rax, r11
    rax = v7527;

    // 0x14073dc58: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4542;

    // 0x14073dc5c: xor rcx, rdx
    rcx = v7579;

    // 0x14073dc63: mov rsi, rcx
    rsi = v7590;

    // 0x14073dc6a: mov rdi, rcx
    rdi = v7590;

    // 0x14073dc6d: mov r8, rcx
    r8 = v7590;

    // 0x14073dc77: shr rdi, cl
    rdi = v7603;

    // 0x14073dc89: add rbx, rax
    rbx = t139;

    // 0x14073dca8: mov r9, qword ptr [rbp - 0x160]
    r9 = v5522;

    // 0x14073dcaf: mov rdx, r9
    rdx = v7668;

    // 0x14073dcb2: xor rdx, rax
    rdx = v7666;

    // 0x14073dcb9: mov rsi, rdx
    rsi = v7679;

    // 0x14073dcc0: mov r8, rdx
    r8 = v7679;

    // 0x14073dcc6: shr r8, cl
    r8 = v7692;

    // 0x14073dcdf: mov rdx, r9
    rdx = v7668;

    // 0x14073dce2: mov r10, r9
    r10 = v7668;

    // 0x14073dce5: xor rdx, rax
    rdx = v7723;

    // 0x14073dcec: mov rsi, rdx
    rsi = v7736;

    // 0x14073dcf3: mov r9, rdx
    r9 = v7736;

    // 0x14073dcf9: shr r9, cl
    r9 = v7749;

    // 0x14073dcfe: shr r9, cl
    r9 = v7753;

    // 0x14073dd08: mov rax, qword ptr [rbp - 0x10]
    rax = v6824;

    // 0x14073dd0c: imul rax, qword ptr [rbp - 0x30]
    rax = v7780;

    // 0x14073dd26: mov rax, qword ptr [rbp - 0x90]
    rax = v3992;

    // 0x14073dd2d: imul rdx, rax
    rdx = v7799;

    // 0x14073dd3a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4896;

    // 0x14073dd44: mov r14, rax
    r14 = v7801;

    // 0x14073dd47: sub r13, r15
    r13 = v7509;

    // 0x14073dd4a: mov rax, r13
    rax = v7844;

    // 0x14073dd4d: sub rax, r11
    rax = v7852;

    // 0x14073dd50: sub rax, rbx
    rax = v7854;

    // 0x14073dd6b: xor r9, r8
    r9 = v7719;

    // 0x14073dd8d: mov r11, r10
    r11 = v7727;

    // 0x14073dd90: mov r15, r10
    r15 = v7727;

    // 0x14073dd93: xor r11, r9
    r11 = v7926;

    // 0x14073dd9a: mov rsi, r11
    rsi = v7939;

    // 0x14073dda1: mov rbx, r11
    rbx = v7939;

    // 0x14073dda7: shr rbx, cl
    rbx = v7952;

    // 0x14073ddd8: mov r11, r15
    r11 = v7930;

    // 0x14073dddb: xor r11, r9
    r11 = v8006;

    // 0x14073dde2: mov rsi, r11
    rsi = v8017;

    // 0x14073dde9: mov rbx, r11
    rbx = v8017;

    // 0x14073ddef: shr rbx, cl
    rbx = v8030;

    // 0x14073de1c: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4441;

    // 0x14073de2b: mov rdi, rsi
    rdi = v8111;

    // 0x14073de3f: mov r9, qword ptr [rbp - 0x60]
    r9 = v4070;

    // 0x14073de43: xor r9, r8
    r9 = v8131;

    // 0x14073de4a: mov rsi, r9
    rsi = v8142;

    // 0x14073de51: mov r10, r9
    r10 = v8142;

    // 0x14073de57: shr r10, cl
    r10 = v8155;

    // 0x14073de74: sub rax, qword ptr [rbp - 0x38]
    rax = v7862;

    // 0x14073de8c: sub rax, rbx
    rax = v8204;

    // 0x14073dea6: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2946;

    // 0x14073deaa: mov r9, rdi
    r9 = v8254;

    // 0x14073dead: xor r9, r10
    r9 = t140;

    // 0x14073deb0: imul r9, r10
    r9 = t141;

    // 0x14073deb4: mov rsi, r9
    rsi = v8265;

    // 0x14073deb7: shr rsi, 0x3c
    rsi = t142;

    // 0x14073debb: mov r8, qword ptr [rbp - 0x18]
    r8 = v2822;

    // 0x14073dec6: mov r15, r9
    r15 = v8265;

    // 0x14073decb: shr r15, cl
    r15 = t143;

    // 0x14073dece: mov ecx, esi
    rcx = t144;

    // 0x14073ded0: shr r15, cl
    r15 = t145;

    // 0x14073ded3: xor r15, r9
    r15 = t146;

    // 0x14073dee0: mov r12, rdi
    r12 = v8254;

    // 0x14073dee3: xor r12, r11
    r12 = t147;

    // 0x14073dee6: imul r12, r11
    r12 = t148;

    // 0x14073deea: mov rsi, r12
    rsi = v8336;

    // 0x14073deed: shr rsi, 0x3c
    rsi = t149;

    // 0x14073def1: mov r9, r12
    r9 = v8336;

    // 0x14073def6: shr r9, cl
    r9 = t150;

    // 0x14073def9: mov ecx, esi
    rcx = t151;

    // 0x14073defb: shr r9, cl
    r9 = t152;

    // 0x14073defe: imul r15, r10
    r15 = t153;

    // 0x14073df02: xor r9, r12
    r9 = t154;

    // 0x14073df05: imul r9, r11
    r9 = t155;

    // 0x14073df09: mov r10, qword ptr [rbp - 0x30]
    r10 = v2852;

    // 0x14073df1a: imul r14, rcx
    r14 = v8244;

    // 0x14073df25: xor r15, r9
    r15 = t156;

    // 0x14073df35: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v6795;

    // 0x14073df3c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7782;

    // 0x14073df5c: mov r14, rdi
    r14 = v8254;

    // 0x14073df5f: xor r14, r11
    r14 = t157;

    // 0x14073df62: imul r14, r11
    r14 = t158;

    // 0x14073df66: mov rsi, r14
    rsi = v8473;

    // 0x14073df69: shr rsi, 0x3c
    rsi = t159;

    // 0x14073df6d: mov r15, r14
    r15 = v8473;

    // 0x14073df72: shr r15, cl
    r15 = t160;

    // 0x14073df75: mov ecx, esi
    rcx = t161;

    // 0x14073df77: shr r15, cl
    r15 = t162;

    // 0x14073df84: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v7030;

    // 0x14073df8b: mov r8, qword ptr [rbp - 0xc8]
    r8 = v7205;

    // 0x14073df96: xor r15, r14
    r15 = t163;

    // 0x14073df99: imul r15, r11
    r15 = t164;

    // 0x14073df9d: xor r15, r9
    r15 = t165;

    // 0x14073dfb0: sete r8b
    r8 = t166;

    // 0x14073dfc5: mov r14, rdi
    r14 = v8254;

    // 0x14073dfc8: xor r14, r11
    r14 = t167;

    // 0x14073dfcb: imul r14, r11
    r14 = t168;

    // 0x14073dfcf: mov rsi, r14
    rsi = v8583;

    // 0x14073dfd2: shr rsi, 0x3c
    rsi = t169;

    // 0x14073dfd6: mov r15, r14
    r15 = v8583;

    // 0x14073dfdb: shr r15, cl
    r15 = t170;

    // 0x14073dfde: mov ecx, esi
    rcx = t171;

    // 0x14073dfe0: shr r15, cl
    r15 = t172;

    // 0x14073dfe3: xor r15, r14
    r15 = t173;

    // 0x14073dfe6: imul r15, r11
    r15 = t174;

    // 0x14073dfea: mov r12b, byte ptr [rbp - 0xc0]
    r12 = t175;

    // 0x14073dff1: and r12b, r8b
    r12 = t176;

    // 0x14073dff4: and r12b, r10b
    r12 = t177;

    // 0x14073dff7: xor r15, r9
    r15 = t178;

    // 0x14073e009: sete sil
    rsi = t179;

    // 0x14073e00d: mov r8d, esi
    r8 = t180;

    // 0x14073e020: mov rcx, rdi
    rcx = v8254;

    // 0x14073e023: xor rcx, r11
    rcx = t181;

    // 0x14073e026: imul rcx, r11
    rcx = t182;

    // 0x14073e02a: mov rsi, rcx
    rsi = v8691;

    // 0x14073e02d: shr rsi, 0x3c
    rsi = t183;

    // 0x14073e031: mov rdi, rcx
    rdi = v8691;

    // 0x14073e034: mov r14, rcx
    r14 = v8691;

    // 0x14073e039: shr rdi, cl
    rdi = t184;

    // 0x14073e03c: mov ecx, esi
    rcx = t185;

    // 0x14073e03e: shr rdi, cl
    rdi = t186;

    // 0x14073e041: xor rdi, r14
    rdi = t187;

    // 0x14073e044: imul rdi, r11
    rdi = t188;

    // 0x14073e048: xor rdi, r9
    rdi = t189;

    // 0x14073e052: add r13, rdi
    r13 = t190;

    // 0x14073e055: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v7556;

    // 0x14073e05c: sub r13, rcx
    r13 = v8756;

    // 0x14073e05f: mov rsi, qword ptr [rbp - 0x58]
    rsi = v7807;

    // 0x14073e063: sub r13, rsi
    r13 = v8766;

    // 0x14073e066: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7888;

    // 0x14073e06a: sub r13, rdi
    r13 = v8776;

    // 0x14073e06d: sub r13, rbx
    r13 = v8786;

    // 0x14073e070: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v8409;

    // 0x14073e077: sub r13, r9
    r13 = t191;

    // 0x14073e084: add rax, r13
    rax = t192;

    // 0x14073e08e: add rdx, qword ptr [rbp - 0x1c0]
    rdx = v8822;

    // 0x14073e095: add rdx, qword ptr [rbp - 0x1b8]
    rdx = v8830;

    // 0x14073e09c: add rdx, rcx
    rdx = v8838;

    // 0x14073e09f: add rdx, rsi
    rdx = v8846;

    // 0x14073e0a2: add rdx, rdi
    rdx = v8854;

    // 0x14073e0a5: add rdx, rbx
    rdx = v8862;

    // 0x14073e0b8: movzx edx, r12b
    rdx = t193;

    // 0x14073e0bf: and edx, r8d
    rdx = t194;

    // 0x14073e0c6: imul rax, rdx
    rax = t195;

    // 0x14073e0ca: add rcx, rax
    rcx = t196;

    // 0x14073e0df: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2805;

    // 0x14073e0e6: imul rcx, rsi
    rcx = t197;

    // 0x14073e0ea: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6927;

    // 0x14073e0f1: mov r11, qword ptr [rbp - 0x128]
    r11 = v4468;

    // 0x14073e0f8: or rdi, r11
    rdi = v8961;

    // 0x14073e0ff: mov rdx, rdi
    rdx = v8963;

    // 0x14073e110: mov r8, rdx
    r8 = v8983;

    // 0x14073e117: add r8, rcx
    r8 = v8955;

    // 0x14073e122: imul rdi, rsi
    rdi = t198;

    // 0x14073e126: imul rsi, r9
    rsi = t199;

    // 0x14073e134: mov r15, qword ptr [rbp - 0x18]
    r15 = v2822;

    // 0x14073e13b: add rax, qword ptr [rbp - 0x48]
    rax = t200;

    // 0x14073e13f: lea r9, [rdi + rax]
    r9 = t201;

    // 0x14073e14d: add r9, rcx
    r9 = t202;

    // 0x14073e150: add r9, rdx
    r9 = v9040;

    // 0x14073e158: sub rdx, r9
    rdx = v9003;

    // 0x14073e15b: add rsi, rdx
    rsi = v9013;

    // 0x14073e15e: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7491;

    // 0x14073e162: mov r10, rcx
    r10 = v9076;

    // 0x14073e169: add rdi, rdx
    rdi = v9009;

    // 0x14073e16c: mov r12, qword ptr [rbp - 0x1c8]
    r12 = v5456;

    // 0x14073e173: add r12, rdi
    r12 = t203;

    // 0x14073e176: sub r12, r10
    r12 = v9094;

    // 0x14073e179: mov r14, qword ptr [rbp - 0x28]
    r14 = v7426;

    // 0x14073e181: sub rdx, r10
    rdx = v9060;

    // 0x14073e184: sub rdx, r12
    rdx = v9116;

    // 0x14073e187: add rdi, qword ptr [rbp - 0xb8]
    rdi = v9084;

    // 0x14073e18e: sub rdi, r10
    rdi = v9132;

    // 0x14073e191: add r10, r12
    r10 = v9112;

    // 0x14073e194: sub rdi, r12
    rdi = v9140;

    // 0x14073e197: add r9, r8
    r9 = v8995;

    // 0x14073e19a: sub rsi, r10
    rsi = v9068;

    // 0x14073e19d: add r9, r10
    r9 = v9164;

    // 0x14073e1a0: mov r13, qword ptr [rbp - 0x70]
    r13 = v7824;

    // 0x14073e1a8: sub rsi, rdx
    rsi = v9172;

    // 0x14073e1ab: sub rdi, rdx
    rdi = v9156;

    // 0x14073e1ae: add r9, rdx
    r9 = v9180;

    // 0x14073e1b1: mov rdx, rsi
    rdx = v9194;

    // 0x14073e1b4: mov rbx, qword ptr [rbp - 0x98]
    rbx = v8111;

    // 0x14073e1bf: sub rdi, rdx
    rdi = v9202;

    // 0x14073e1c2: sub rsi, rdx
    rsi = v9194;

    // 0x14073e1c5: add r9, rdx
    r9 = v9210;

    // 0x14073e1c8: imul rdi, qword ptr [rbp - 0x40]
    rdi = v9226;

    // 0x14073e1cd: mov rdx, rsi
    rdx = v9234;

    // 0x14073e1d0: sub rdx, rdi
    rdx = t204;

    // 0x14073e1d3: add r9, rdi
    r9 = t205;

    // 0x14073e1d6: imul rdx, qword ptr [rbp - 0x10]
    rdx = t206;

    // 0x14073e1db: add r9, rdx
    r9 = t207;

    // 0x14073e1de: mov r12, qword ptr [rbp - 0x168]
    r12 = v2673;

    // 0x14073e1e5: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8930;

    // 0x14073e1f2: mov rdx, r11
    rdx = v8961;

    // 0x14073e1f5: or rdx, rcx
    rdx = v9076;

    // 0x14073e1f8: or rdx, qword ptr [rbp - 0x50]
    rdx = v6949;

    // 0x14073e1fc: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v3174;

    // 0x14073e203: imul rdx, rsi
    rdx = v9326;

    // 0x14073e21b: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3122;

    // 0x14073e222: add rdi, rdx
    rdi = t208;

    // 0x14073e225: sub r8, rdi
    r8 = t209;

    // 0x14073e232: add rdi, r8
    rdi = t210;

    // 0x14073e239: sub rsi, rdx
    rsi = t211;

    // 0x14073e23c: sub rsi, rdi
    rsi = v9384;

    // 0x14073e249: mov r9, qword ptr [rbp - 0x60]
    r9 = v4070;

    // 0x14073e269: add r8, qword ptr [rbp - 0x188]
    r8 = v3155;

    // 0x14073e270: add r8, r9
    r8 = v9458;

    // 0x14073e27d: add r9, qword ptr [rbp - 0x110]
    r9 = t212;

    // 0x14073e28b: sub r8, rdi
    r8 = v9466;

    // 0x14073e28e: sub r8, rdx
    r8 = t213;

    // 0x14073e291: add rdx, r9
    rdx = t214;

    // 0x14073e294: add rdx, rdi
    rdx = v9511;

    // 0x14073e297: mov r15, rbx
    r15 = v9220;

    // 0x14073e29a: mov r11, r13
    r11 = v9188;

    // 0x14073e29d: or rbx, r13
    rbx = v9188;

    // 0x14073e2a0: mov r9, rsi
    r9 = v9392;

    // 0x14073e2a7: sub r8, r9
    r8 = v9503;

    // 0x14073e2aa: sub rsi, r9
    rsi = v9392;

    // 0x14073e2ad: add rdx, r9
    rdx = v9519;

    // 0x14073e2b0: mov r14, qword ptr [rbp - 0x40]
    r14 = v8396;

    // 0x14073e2b4: imul r8, r14
    r8 = v9544;

    // 0x14073e2b8: sub rsi, r8
    rsi = t215;

    // 0x14073e2bb: add rdx, r8
    rdx = t216;

    // 0x14073e2be: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8908;

    // 0x14073e2c2: imul rsi, rdi
    rsi = t217;

    // 0x14073e2c6: add rdx, rsi
    rdx = t218;

    // 0x14073e2ce: mov r8, qword ptr [rbp - 0x130]
    r8 = v3024;

    // 0x14073e2d5: mov r10, qword ptr [rbp - 0x118]
    r10 = v2959;

    // 0x14073e2dc: sub r8, r10
    r8 = t219;

    // 0x14073e2df: mov r13, qword ptr [rbp - 0x90]
    r13 = v3992;

    // 0x14073e2e6: mov r9, r13
    r9 = v9627;

    // 0x14073e2e9: imul r9, r8
    r9 = v9619;

    // 0x14073e2ed: lea rdx, [r9 + r10]
    rdx = t220;

    // 0x14073e2f1: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5892;

    // 0x14073e2f8: sub rsi, rdx
    rsi = t221;

    // 0x14073e303: add rdx, rsi
    rdx = v9635;

    // 0x14073e306: add rsi, r9
    rsi = v9631;

    // 0x14073e309: neg rsi
    rsi = t222;

    // 0x14073e30c: mov r9, rsi
    r9 = v9667;

    // 0x14073e30f: sub r9, r10
    r9 = t223;

    // 0x14073e31c: add rax, rcx
    rax = t224;

    // 0x14073e31f: add rax, r9
    rax = t225;

    // 0x14073e327: add rdx, rax
    rdx = v9651;

    // 0x14073e32a: sub rsi, rax
    rsi = v9667;

    // 0x14073e32d: add r9, qword ptr [rbp - 0xb0]
    r9 = v9677;

    // 0x14073e334: sub r9, rax
    r9 = v9723;

    // 0x14073e337: add r8, rsi
    r8 = t226;

    // 0x14073e33a: mov rax, r8
    rax = v9739;

    // 0x14073e342: sub r9, rax
    r9 = v9731;

    // 0x14073e34e: add rdx, rcx
    rdx = v9707;

    // 0x14073e351: sub r8, rcx
    r8 = v9739;

    // 0x14073e354: sub rsi, rax
    rsi = v9715;

    // 0x14073e357: sub rsi, r9
    rsi = v9783;

    // 0x14073e35e: add rdx, r8
    rdx = v9767;

    // 0x14073e361: sub rsi, r8
    rsi = v9791;

    // 0x14073e364: mov rax, rdi
    rax = v9590;

    // 0x14073e367: or rax, r14
    rax = t227;

    // 0x14073e36a: or rax, r15
    rax = v9821;

    // 0x14073e36d: imul rsi, rax
    rsi = t228;

    // 0x14073e371: add rsi, rdx
    rsi = t229;

    // 0x14073e38a: mov r10, qword ptr [rbp - 0x120]
    r10 = v2998;

    // 0x14073e391: sub r10, rax
    r10 = t230;

    // 0x14073e39e: add r10, rcx
    r10 = t231;

    // 0x14073e3a1: or rbx, qword ptr [rbp - 0x128]
    rbx = v4468;

    // 0x14073e3af: mov r8, rbx
    r8 = v9887;

    // 0x14073e3b2: or r8, qword ptr [rbp - 0x180]
    r8 = v6194;

    // 0x14073e3b9: or r8, qword ptr [rbp - 0x178]
    r8 = t232;

    // 0x14073e3c0: or r8, qword ptr [rbp - 0x170]
    r8 = t233;

    // 0x14073e3c7: or r8, qword ptr [rbp - 0x50]
    r8 = t234;

    // 0x14073e3cb: imul r8, r10
    r8 = t235;

    // 0x14073e3cf: add rax, r8
    rax = t236;

    // 0x14073e3d2: mov r9, qword ptr [rbp - 0x198]
    r9 = v3037;

    // 0x14073e3d9: mov r11, qword ptr [rbp - 0x78]
    r11 = v8963;

    // 0x14073e3ef: imul rbx, r9
    rbx = t237;

    // 0x14073e404: mov rsi, r11
    rsi = v9951;

    // 0x14073e416: add rsi, rbx
    rsi = v9959;

    // 0x14073e419: mov r9, qword ptr [rbp - 0xb0]
    r9 = v8445;

    // 0x14073e420: add rsi, r9
    rsi = v10004;

    // 0x14073e42a: sub r9, rax
    r9 = t238;

    // 0x14073e42d: add r9, rcx
    r9 = t239;

    // 0x14073e430: imul r9, r14
    r9 = v10041;

    // 0x14073e434: mov rcx, r10
    rcx = v9879;

    // 0x14073e437: sub rcx, r9
    rcx = t240;

    // 0x14073e43a: sub rcx, r8
    rcx = t241;

    // 0x14073e43d: add r9, rax
    r9 = t242;

    // 0x14073e44a: add rax, r9
    rax = t243;

    // 0x14073e44d: imul rcx, rdi
    rcx = t244;

    // 0x14073e451: add rax, rcx
    rax = t245;

    // 0x14073e45c: mov rbx, r12
    rbx = v9284;

    // 0x14073e469: mov rax, qword ptr [rbp - 0x1e0]
    rax = v3340;

    // 0x14073e482: mov r14, qword ptr [rbp - 0x1e8]
    r14 = v2818;

    // 0x14073e489: add r14, rdi
    r14 = v10124;

    // 0x14073e48c: mov r12, r13
    r12 = v9627;

    // 0x14073e48f: mov rsi, r13
    rsi = v9627;

    // 0x14073e492: imul rsi, r14
    rsi = v10130;

    // 0x14073e4a0: mov r10, qword ptr [rbp - 0x160]
    r10 = v5522;

    // 0x14073e4ab: mov r13, rdi
    r13 = v10124;

    // 0x14073e4b1: add r13, r9
    r13 = v10150;

    // 0x14073e4be: imul rcx, r12
    rcx = v10172;

    // 0x14073e4d3: mov r9, qword ptr [rbp - 0x88]
    r9 = v6927;

    // 0x14073e4e6: add rsi, r9
    rsi = v10142;

    // 0x14073e4ef: mov rcx, r10
    rcx = v10236;

    // 0x14073e4f7: add r9, rcx
    r9 = v10246;

    // 0x14073e4fa: sub r13, r9
    r13 = v10164;

    // 0x14073e4fd: mov r11, qword ptr [rbp - 0x80]
    r11 = v7491;

    // 0x14073e50c: add r8, r9
    r8 = v10280;

    // 0x14073e50f: sub r10, r9
    r10 = v10236;

    // 0x14073e512: add r9, rsi
    r9 = v10220;

    // 0x14073e515: mov rax, qword ptr [rbp - 0x1d8]
    rax = v5765;

    // 0x14073e522: sub rax, rcx
    rax = v10316;

    // 0x14073e525: sub rax, r13
    rax = v10324;

    // 0x14073e528: mov r13, qword ptr [rbp - 0x28]
    r13 = v7426;

    // 0x14073e530: add r8, r10
    r8 = v10342;

    // 0x14073e533: add r9, r10
    r9 = v10298;

    // 0x14073e536: sub rax, r10
    rax = v10332;

    // 0x14073e539: mov rcx, r14
    rcx = v10130;

    // 0x14073e53f: mov rsi, rcx
    rsi = v10372;

    // 0x14073e542: mov r14, qword ptr [rbp - 0x70]
    r14 = v7824;

    // 0x14073e54d: sub r9, rsi
    r9 = v10388;

    // 0x14073e550: mov r15, qword ptr [rbp - 0x98]
    r15 = v8111;

    // 0x14073e55b: sub rax, rsi
    rax = v10362;

    // 0x14073e55e: add rsi, r9
    rsi = v10406;

    // 0x14073e561: sub rax, r9
    rax = v10410;

    // 0x14073e564: add r8, rsi
    r8 = v10418;

    // 0x14073e567: sub rcx, rsi
    rcx = v10372;

    // 0x14073e56a: mov r12, qword ptr [rbp - 0x40]
    r12 = v8396;

    // 0x14073e572: add r8, rax
    r8 = v10452;

    // 0x14073e575: sub rcx, rax
    rcx = v10442;

    // 0x14073e578: mov r10, qword ptr [rbp - 0x10]
    r10 = v8908;

    // 0x14073e580: add rcx, r8
    rcx = v10456;

    // 0x14073e58a: mov rax, qword ptr [rbp - 0x1f8]
    rax = v3011;

    // 0x14073e591: mov r8, qword ptr [rbp - 0x48]
    r8 = v2820;

    // 0x14073e595: sub rax, r8
    rax = t246;

    // 0x14073e598: mov rdx, qword ptr [rbp - 0x100]
    rdx = v9334;

    // 0x14073e59f: sub rax, rdx
    rax = t247;

    // 0x14073e5a2: mov rcx, rax
    rcx = v10511;

    // 0x14073e5af: add rax, rcx
    rax = t248;

    // 0x14073e5b2: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6949;

    // 0x14073e5b6: or rcx, r12
    rcx = v10531;

    // 0x14073e5b9: or rcx, qword ptr [rbp - 0xb8]
    rcx = v10533;

    // 0x14073e5c0: mov rsi, qword ptr [rbp - 0x180]
    rsi = v6194;

    // 0x14073e5c7: or rsi, r10
    rsi = t249;

    // 0x14073e5ca: or rsi, qword ptr [rbp - 0x178]
    rsi = t250;

    // 0x14073e5d1: or rsi, qword ptr [rbp - 0x170]
    rsi = t251;

    // 0x14073e5d8: or rsi, rcx
    rsi = t252;

    // 0x14073e5db: imul rsi, rax
    rsi = t253;

    // 0x14073e5df: add rdx, r8
    rdx = t254;

    // 0x14073e5ec: add rax, rdx
    rax = t255;

    // 0x14073e5ef: add rax, rsi
    rax = t256;

    // 0x14073e5f9: mov rax, r11
    rax = v10266;

    // 0x14073e5fc: or rax, r13
    rax = v10340;

    // 0x14073e5ff: or rax, rcx
    rax = v10540;

    // 0x14073e60c: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3024;

    // 0x14073e613: imul rcx, rdi
    rcx = t257;

    // 0x14073e617: mov r8, qword ptr [rbp - 0x188]
    r8 = v3155;

    // 0x14073e61e: add rdi, r8
    rdi = t258;

    // 0x14073e621: imul rax, rdi
    rax = v10644;

    // 0x14073e625: add rcx, r8
    rcx = t259;

    // 0x14073e628: sub rcx, rax
    rcx = t260;

    // 0x14073e62b: add rax, qword ptr [rbp - 0x110]
    rax = t261;

    // 0x14073e632: imul rcx, r10
    rcx = t262;

    // 0x14073e636: add rax, rcx
    rax = t263;

    // 0x14073e64d: mov r8, qword ptr [rbp - 0x198]
    r8 = v3037;

    // 0x14073e654: imul rax, r8
    rax = t264;

    // 0x14073e658: mov rdx, qword ptr [rbp - 0x118]
    rdx = v9951;

    // 0x14073e66d: add rdx, rax
    rdx = v10714;

    // 0x14073e670: imul r8, rcx
    r8 = t265;

    // 0x14073e674: mov rax, qword ptr [rbp - 0x18]
    rax = v10174;

    // 0x14073e678: sub rax, qword ptr [rbp - 0x60]
    rax = v10738;

    // 0x14073e689: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7383;

    // 0x14073e695: sub rax, rcx
    rax = v10740;

    // 0x14073e6b1: mov rcx, r11
    rcx = v10266;

    // 0x14073e6b4: mov rax, rsi
    rax = v10758;

    // 0x14073e6b7: mov r9, qword ptr [rbp - 0x120]
    r9 = v10014;

    // 0x14073e6c2: mov rsi, qword ptr [rbp - 0x78]
    rsi = v9989;

    // 0x14073e6c6: sub rsi, rax
    rsi = v10829;

    // 0x14073e6c9: add r8, rsi
    r8 = v10734;

    // 0x14073e6d0: sub r9, rax
    r9 = v10823;

    // 0x14073e6d3: sub r9, rcx
    r9 = v10851;

    // 0x14073e6d6: mov r11, qword ptr [rbp - 0x108]
    r11 = v9959;

    // 0x14073e6dd: add r11, qword ptr [rbp - 0x1f0]
    r11 = v10867;

    // 0x14073e6e8: add r11, rsi
    r11 = v10869;

    // 0x14073e6eb: sub rsi, rcx
    rsi = v10831;

    // 0x14073e6ee: sub rsi, r9
    rsi = v10889;

    // 0x14073e6f1: sub r11, rcx
    r11 = v10881;

    // 0x14073e6f4: add rcx, r9
    rcx = v10877;

    // 0x14073e6f7: sub r11, r9
    r11 = v10905;

    // 0x14073e6fa: add rax, rdx
    rax = v10726;

    // 0x14073e6fd: mov rdi, r8
    rdi = v10839;

    // 0x14073e700: sub rdi, rcx
    rdi = v10937;

    // 0x14073e703: add rax, rcx
    rax = v10929;

    // 0x14073e70a: sub rdi, rsi
    rdi = v10939;

    // 0x14073e70d: sub r11, rsi
    r11 = v10921;

    // 0x14073e710: add rax, rsi
    rax = v10947;

    // 0x14073e713: mov rcx, rdi
    rcx = v10959;

    // 0x14073e71a: sub r11, rcx
    r11 = v10967;

    // 0x14073e71d: sub rdi, rcx
    rdi = v10959;

    // 0x14073e720: add rax, rcx
    rax = v10975;

    // 0x14073e723: imul r11, r12
    r11 = v10989;

    // 0x14073e727: sub rdi, r11
    rdi = t266;

    // 0x14073e72a: add rax, r11
    rax = t267;

    // 0x14073e72d: imul rdi, r10
    rdi = t268;

    // 0x14073e731: add rax, rdi
    rax = t269;

    // 0x14073e747: mov rdx, qword ptr [rbp - 0x190]
    rdx = v5393;

    // 0x14073e750: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3992;

    // 0x14073e76e: imul rcx, rsi
    rcx = v11101;

    // 0x14073e77d: mov r10, qword ptr [rbp - 0x138]
    r10 = v2792;

    // 0x14073e784: mov rax, qword ptr [rbp - 0xe8]
    rax = v7235;

    // 0x14073e79b: mov r14, rax
    r14 = v11115;

    // 0x14073e7c3: mov ebx, dword ptr [rbp - 0x9c]
    rbx = t270;

    // 0x14073e7cb: mov r11d, ebx
    r11 = t270;

    // 0x14073e7ce: and r11b, byte ptr [rbp - 0x144]
    r11 = t271;

    // 0x14073e7da: mov eax, dword ptr [rbp - 0x148]
    rax = t272;

    // 0x14073e7e0: and al, dil
    rax = t273;

    // 0x14073e7e3: and r11b, al
    r11 = t274;

    // 0x14073e7f3: add r13, qword ptr [rbp - 0xf0]
    r13 = t275;

    // 0x14073e7fa: lea eax, [r8 + r13]
    rax = t276;

    // 0x14073e7fe: sub al, bl
    rax = t277;

    // 0x14073e800: mul r11b
    rax = t278;

    // 0x14073e820: mov r11b, byte ptr [rbp - 0x68]
    r11 = t279;

    // 0x14073e824: or r11b, byte ptr [rbp - 1]
    r11 = t279;

    // 0x14073e828: or r11b, byte ptr [rbp - 2]
    r11 = t279;

    // 0x14073e82c: and r11b, al
    r11 = t274;

    // 0x14073e82f: mov edi, r11d
    rdi = t280;

    // 0x14073e843: add rax, qword ptr [rbp - 0xd0]
    rax = t281;

    // 0x14073e84d: add r8d, eax
    r8 = t282;

    // 0x14073e850: sub r8b, bl
    r8 = t283;

    // 0x14073e85c: shr r13, 8
    r13 = t284;

    // 0x14073e860: add r13, r15
    r13 = t285;

    // 0x14073e863: sub r13, r9
    r13 = v11370;

    // 0x14073e86a: mov edx, dword ptr [rbp - 0xc8]
    rdx = t286;

    // 0x14073e870: mov r10d, dword ptr [rbp - 0x38]
    r10 = t193;

    // 0x14073e874: and r10b, dl
    r10 = t287;

    // 0x14073e87b: and dl, byte ptr [rbp - 0xc0]
    rdx = t288;

    // 0x14073e881: and dl, byte ptr [rbp - 0x30]
    rdx = t289;

    // 0x14073e884: movzx r10d, dl
    r10 = t290;

    // 0x14073e888: mov r12, qword ptr [rbp - 0xd8]
    r12 = v8559;

    // 0x14073e88f: and r12d, r10d
    r12 = t291;

    // 0x14073e892: shr rax, 8
    rax = t292;

    // 0x14073e896: add rax, r15
    rax = t293;

    // 0x14073e8a0: mov r14, qword ptr [rbp - 0x90]
    r14 = v3992;

    // 0x14073e8b1: mov rdx, r14
    rdx = v11456;

    // 0x14073e8b4: mov rdi, r14
    rdi = v11456;

    // 0x14073e8c1: imul rdx, r14
    rdx = v11478;

    // 0x14073e8c5: sub rcx, r9
    rcx = v11103;

    // 0x14073e8c8: sub rcx, r13
    rcx = v11484;

    // 0x14073e8d2: sub rcx, r14
    rcx = v11492;

    // 0x14073e8d9: sub rax, r9
    rax = v11444;

    // 0x14073e8dc: sub rax, r13
    rax = v11524;

    // 0x14073e8df: sub rax, r14
    rax = v11532;

    // 0x14073e8e2: sub rax, rcx
    rax = v11540;

    // 0x14073e8e5: imul rax, r12
    rax = t294;

    // 0x14073e8e9: add r9, rdx
    r9 = v11480;

    // 0x14073e8ec: add r9, r13
    r9 = v11560;

    // 0x14073e8ef: add r9, r14
    r9 = v11568;

    // 0x14073e8f2: add r9, rcx
    r9 = v11576;

    // 0x14073e902: add rcx, rax
    rcx = t295;

    // 0x14073e921: mov r12, rdi
    r12 = v11476;

    // 0x14073e92e: sub r8b, dl
    r8 = t283;

    // 0x14073e931: sub r8b, r9b
    r8 = t283;

    // 0x14073e934: sub r8b, al
    r8 = t283;

    // 0x14073e937: mov eax, r8d
    rax = t296;

    // 0x14073e93a: mul byte ptr [rbp - 0x38]
    rax = t297;

    // 0x14073e945: add bl, al
    rbx = t298;

    // 0x14073e947: add bl, 0xc5
    rbx = t299;

    // 0x14073e94a: mov r9, qword ptr [rbp - 0x168]
    r9 = v2673;

    // 0x14073e958: mov rax, rcx
    rax = v11602;

    // 0x14073e95b: shr rax, 0x30
    rax = t300;

    // 0x14073e96d: shr rcx, 0x20
    rcx = t301;

    // 0x14073e983: mov r15, qword ptr [rbp - 0x138]
    r15 = v2792;

    // 0x14073e9c5: mov rsi, rdx
    rsi = v11847;

    // 0x14073e9cb: imul rsi, r12
    rsi = v11857;

    // 0x14073e9e6: mov rcx, r8
    rcx = v11887;

    // 0x14073e9f7: sub rdi, rcx
    rdi = v11916;

    // 0x14073e9fe: mov r11, qword ptr [rbp - 0x128]
    r11 = v4468;

    // 0x14073ea05: or r10, r11
    r10 = v11936;

    // 0x14073ea40: add r10, r11
    r10 = v11992;

    // 0x14073ea43: mov r11, r10
    r11 = v11994;

    // 0x14073ea6e: add rsi, rcx
    rsi = v11869;

    // 0x14073ea71: add rdi, rsi
    rdi = v12056;

    // 0x14073ea7b: mov rax, rdi
    rax = v12064;

    // 0x14073eaaf: mov rdi, qword ptr [rbp - 0x18]
    rdi = v10775;

    // 0x14073eab3: mov rbx, qword ptr [rbp - 0x50]
    rbx = v10804;

    // 0x14073eab7: sub rdi, rbx
    rdi = v12144;

    // 0x14073ead6: imul r12, rsi
    r12 = v12170;

    // 0x14073eada: sub rdi, rdx
    rdi = v12148;

    // 0x14073eae5: sub rdi, rsi
    rdi = v12176;

    // 0x14073eae8: mov r10, rsi
    r10 = v12192;

    // 0x14073eaeb: mov rsi, qword ptr [rbp - 0x98]
    rsi = v8111;

    // 0x14073eaf6: sub rdi, rsi
    rdi = v12196;

    // 0x14073eaf9: mov r8, rsi
    r8 = v12208;

    // 0x14073eb09: imul rsi, qword ptr [rbp - 0x40]
    rsi = v12224;

    // 0x14073eb11: mov r11, rdi
    r11 = v12236;

    // 0x14073eb21: imul rdi, qword ptr [rbp - 0x10]
    rdi = t302;

    // 0x14073eb2d: add r12, qword ptr [rbp - 0x60]
    r12 = v12260;

    // 0x14073eb31: add r12, qword ptr [rbp - 0x48]
    r12 = v12268;

    // 0x14073eb35: add r12, rbx
    r12 = v12276;

    // 0x14073eb38: add r12, rdx
    r12 = v12284;

    // 0x14073eb3b: add r12, r10
    r12 = v12292;

    // 0x14073eb3e: add r12, r8
    r12 = v12300;

    // 0x14073eb44: add r12, rdi
    r12 = t303;

    // 0x14073eb51: add rdx, r12
    rdx = t304;

    // 0x14073eb54: add rdx, qword ptr [rbp - 0x58]
    rdx = t305;

    // 0x14073eb5f: mov r12, r9
    r12 = v11735;

    // 0x14073eb69: pop rbp
    rbp = v2057;

    // 0x1403e06dd: mov rsp, r12
    rsp = v12354;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9276;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9596;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9839;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10093;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10478;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10599;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10684;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11037;

    // 0x14038d2f8: pop rax
    rax = v12414;

    // 0x14038d313: pop rax
    rax = v12682;

    // 0x14038d3d5: pop rbx
    rbx = v12432;

    // 0x14038d3d6: pop rax
    rax = v12729;

    // 0x1425b5e71: mov rax, qword ptr [r12 + 0xb8]
    rax = v12791;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v13107;

    // 0x14038efcd: mov rsp, r12
    rsp = v13074;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t306;
    zmm0 = t307;
    zmm0 = t308;
    zmm0 = t309;
    zmm0 = t310;
    zmm0 = t311;
    zmm0 = t312;
    zmm0 = t313;
    zmm0 = t314;
    zmm0 = t315;

    // 0x14038f004: mov r12, rsp
    r12 = v13147;

    // 0x14219c929: mov rsi, qword ptr [r12]
    rsi = v12382;

    // 0x14219c92d: mov rdi, qword ptr [r12 + 0x28]
    rdi = v12388;

    // 0x14219c937: mov r9, qword ptr [r12 + 0x48]
    r9 = v12394;

    // 0x14219c93c: mov r10, qword ptr [r12 + 0x80]
    r10 = v12402;

    // 0x14219c954: mov rdx, qword ptr [r12 + 0xe0]
    rdx = v12412;

    // 0x14219c95c: mov r11, qword ptr [r12 + 0xf0]
    r11 = v12416;

    // 0x14219c964: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v12418;

    // 0x14219c96c: mov r14, qword ptr [r12 + 0x118]
    r14 = v12424;

    // 0x14219c974: mov r15, qword ptr [r12 + 0x148]
    r15 = v12804;

    // 0x14219c97c: mov r13, qword ptr [r12 + 0x150]
    r13 = v12434;

    // 0x14219c984: mov rbp, qword ptr [r12 + 0x168]
    rbp = v12438;

    // 0x14219c9b7: mov rsi, qword ptr [rcx + 0x28]
    rsi = v5765;

    // 0x14219c9bf: or rsi, rdi
    rsi = v14155;

    // 0x14219c9f2: xor rsi, rdx
    rsi = t316;

    // 0x14219ca06: xor rsi, rdx
    rsi = t317;

    // 0x14219ca27: xor rsi, rdx
    rsi = t318;

    // 0x14219ca47: pop rbp
    rbp = v12424;

    // 0x141a39930: mov rax, qword ptr [r12 + 0xe0]
    rax = v12412;

    // 0x141a39938: mov rcx, qword ptr [r12 + 0x118]
    rcx = v14420;

    // 0x141a39969: xor rcx, rax
    rcx = t319;

    // 0x14112528a: mov rbp, rsp
    rbp = v14528;

    // 0x141125291: mov rdx, qword ptr [r12]
    rdx = v14477;

    // 0x141125295: mov r15, qword ptr [r12 + 0x28]
    r15 = v12388;

    // 0x14112529a: mov r9, qword ptr [r12 + 0x48]
    r9 = v12394;

    // 0x14112529f: mov r11, qword ptr [r12 + 0x80]
    r11 = v14477;

    // 0x1411252b3: mov r10, qword ptr [r12 + 0x118]
    r10 = v14420;

    // 0x1411252bb: mov rsi, qword ptr [r12 + 0x150]
    rsi = v12434;

    // 0x1411252c3: mov rdi, qword ptr [r12 + 0x168]
    rdi = v12438;

    // 0x1411252cf: mov r8, qword ptr [r10 + 0x30]
    r8 = v14153;

    // 0x1411252e2: setb r8b
    r8 = t320;

    // 0x1411252ed: seta bl
    rbx = t321;

    // 0x1411252f4: setbe r13b
    r13 = t322;

    // 0x1411252f8: or r13b, r11b
    r13 = t322;

    // 0x1411252ff: cmovne rax, r14
    rax = v14636;

    // 0x141125303: mov rax, qword ptr [rax]
    rax = v4468;

    // 0x14112530d: cmovne rcx, r14
    rcx = v14636;

    // 0x141125314: cmovne rax, r14
    rax = v14636;

    // 0x14112531c: cmovne r11, r14
    r11 = v14636;

    // 0x141125320: mov rax, qword ptr [rax]
    rax = v4468;

    // 0x141125327: mov rcx, qword ptr [rcx]
    rcx = v4468;

    // 0x141125331: cmovne r11, r14
    r11 = v14636;

    // 0x14112533c: cmovne r13, r14
    r13 = v14636;

    // 0x141125344: and bl, r8b
    rbx = t321;

    // 0x141125351: cmovne rsi, qword ptr [r11]
    rsi = v14573;

    // 0x141125355: cmovne rcx, r14
    rcx = v14714;

    // 0x14112535f: cmovne r10, r14
    r10 = v14716;

    // 0x141125376: cmove r10, r8
    r10 = v14753;

    // 0x141125380: cmove rax, r9
    rax = v14554;

    // 0x141125384: cmove rdi, rcx
    rdi = v14744;

    // 0x14112538e: cmove r9, r10
    r9 = v14757;

    // 0x141125397: cmove rdx, rcx
    rdx = v14550;

    // 0x14112539b: cmove r15, rcx
    r15 = v14552;

    // 0x1411253ad: mov rax, qword ptr [rbp - 8]
    rax = v14581;

    // 0x1411253d1: pop rbp
    rbp = v14447;

    // 0x14015a438: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v14387;

    // 0x14015a448: mov rdx, qword ptr [r12 + 0x118]
    rdx = v14420;

    // 0x14015a458: mov rdx, qword ptr [rcx + 0xc8]
    rdx = v14175;

    // 0x14015a45f: mov rsi, qword ptr [rcx + 0xd0]
    rsi = v14177;

    // 0x14015a466: mov rdi, qword ptr [rcx + 0xd8]
    rdi = v14161;

    // 0x14015a46d: mov r8, qword ptr [rcx + 0xe0]
    r8 = v14157;

    // 0x14015a474: mov r9, qword ptr [rcx + 0xe8]
    r9 = v14169;

    // 0x14015a47b: mov r10, qword ptr [rcx + 0xf0]
    r10 = v14159;

    // 0x14015a482: mov r11, qword ptr [rcx + 0xf8]
    r11 = v14171;

    // 0x14015a489: mov rcx, qword ptr [rcx + 0x100]
    rcx = v14173;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v15015;

    // 0x14038d534: mov rsp, r12
    rsp = v14122;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t323;
    zmm0 = t324;
    zmm0 = t325;
    zmm0 = t326;
    zmm0 = t327;
    zmm0 = t328;
    zmm0 = t329;
    zmm0 = t330;

    // 0x14038d56b: mov r12, rsp
    r12 = v15843;

    // 0x141c67d30: mov rax, qword ptr [r12 + 0x190]
    rax = v14914;

    // 0x1403cd1b3: mov rsp, r12
    rsp = v15852;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v14792;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v14910;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v14904;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v12412;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v14908;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v14912;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v15871;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v14900;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v14902;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14038d0ae: pop rax
    rax = v15941;

    // 0x14038d0c9: pop rax
    rax = v16198;

    // 0x14038d18b: pop rbx
    rbx = v15959;

    // 0x14038d18c: pop rax
    rax = v16245;

    // 0x141c1f0b4: mov rax, qword ptr [r12]
    rax = v16594;

    // 0x141a1c0ca: mov rbp, rsp
    rbp = v16726;

    // 0x141a1c0d4: mov r9, qword ptr [r12 + 0xf0]
    r9 = v16323;

    // 0x141a1c0dc: mov rcx, qword ptr [r12 + 0x120]
    rcx = v15951;

    // 0x141a1c0e8: mov r13, qword ptr [r12 + 0x1b0]
    r13 = v16687;

    // 0x141a1c0fd: add rax, rcx
    rax = t331;

    // 0x141a1c104: sub rcx, rax
    rcx = t332;

    // 0x141a1c111: add rdx, rcx
    rdx = t333;

    // 0x141a1c13b: seta bl
    rbx = t334;

    // 0x141a1c16c: imul rcx, rdx
    rcx = v16794;

    // 0x141a1c170: add rcx, rax
    rcx = t335;

    // 0x141a1c181: mov rdi, r9
    rdi = v16748;

    // 0x141a1c184: mov rsi, r9
    rsi = v16748;

    // 0x141a1c187: xor rsi, r8
    rsi = v16918;

    // 0x141a1c18e: mov rdx, rsi
    rdx = v16931;

    // 0x141a1c19c: mov r9, rsi
    r9 = v16931;

    // 0x141a1c1ac: mov r14, r9
    r14 = v16981;

    // 0x141a1c1b9: mov r9, rdi
    r9 = v16920;

    // 0x141a1c1bc: mov rbx, rdi
    rbx = v16920;

    // 0x141a1c1bf: xor r9, rsi
    r9 = v16990;

    // 0x141a1c1c6: mov rdx, r9
    rdx = v17003;

    // 0x141a1c1cd: mov rdi, r9
    rdi = v17003;

    // 0x141a1c1d7: shr rdi, cl
    rdi = v17020;

    // 0x141a1c1e8: mov r11, rbx
    r11 = v16994;

    // 0x141a1c1eb: xor r11, r10
    r11 = v17040;

    // 0x141a1c1f2: mov rdx, r11
    rdx = v17051;

    // 0x141a1c1f9: mov r8, r11
    r8 = v17051;

    // 0x141a1c203: shr r8, cl
    r8 = v17068;

    // 0x141a1c221: mov r11, rbx
    r11 = v16994;

    // 0x141a1c228: mov r9, rbx
    r9 = v16994;

    // 0x141a1c22b: xor r9, rsi
    r9 = v17113;

    // 0x141a1c232: mov rdx, r9
    rdx = v17137;

    // 0x141a1c239: mov r10, r9
    r10 = v17137;

    // 0x141a1c2a7: mov r9, r11
    r9 = v17115;

    // 0x141a1c2aa: xor r9, r8
    r9 = v17267;

    // 0x141a1c2b1: mov rdx, r9
    rdx = v17278;

    // 0x141a1c2b8: mov r10, r9
    r10 = v17278;

    // 0x141a1c315: mov rax, qword ptr [r12 + 0x1a8]
    rax = v16672;

    // 0x141a1c327: mov r10, rax
    r10 = v17398;

    // 0x141a1c32a: mov r11, rax
    r11 = v17398;

    // 0x141a1c334: mov rdx, r10
    rdx = v17413;

    // 0x141a1c342: mov r8, r10
    r8 = v17413;

    // 0x141a1c360: mov r10, r11
    r10 = v17404;

    // 0x141a1c36a: mov rdx, r10
    rdx = v17485;

    // 0x141a1c371: mov rbx, r10
    rbx = v17485;

    // 0x141a1c39f: mov rbx, r11
    rbx = v17404;

    // 0x141a1c3a9: mov rdx, rbx
    rdx = v17556;

    // 0x141a1c3b7: mov r12, rbx
    r12 = v17556;

    // 0x141a1c3db: mov r14, r13
    r14 = v16763;

    // 0x141a1c3fa: sub r9, rsi
    r9 = v17662;

    // 0x141a1c411: mov r12, r11
    r12 = v17404;

    // 0x141a1c41f: mov rdx, r12
    rdx = v17707;

    // 0x141a1c426: mov r13, r12
    r13 = v17707;

    // 0x141a1c452: mov r15, rdx
    r15 = v17782;

    // 0x141a1c45f: mov rbx, r11
    rbx = v17404;

    // 0x141a1c469: mov rdx, rbx
    rdx = v17797;

    // 0x141a1c470: mov r11, rbx
    r11 = v17797;

    // 0x141a1c496: add r9, rsi
    r9 = v17361;

    // 0x141a1c499: mov rax, r11
    rax = v17861;

    // 0x141a1c49c: sub rax, r9
    rax = v17887;

    // 0x141a1c4b0: add rcx, r9
    rcx = v17879;

    // 0x141a1c4b3: mov r15, rcx
    r15 = v17911;

    // 0x141a1c4b6: mov r12, qword ptr [rbp - 0x90]
    r12 = v16590;

    // 0x141a1c4bd: mov rdi, qword ptr [r12 + 0x50]
    rdi = v15921;

    // 0x141a1c4cc: mov r9, rdi
    r9 = v17923;

    // 0x141a1c4cf: xor r9, r8
    r9 = t336;

    // 0x141a1c4d2: imul r9, r8
    r9 = t337;

    // 0x141a1c4d6: mov rdx, r9
    rdx = v17936;

    // 0x141a1c4d9: shr rdx, 0x3c
    rdx = t338;

    // 0x141a1c4e8: mov r13, r9
    r13 = v17936;

    // 0x141a1c4ed: shr r13, cl
    r13 = t339;

    // 0x141a1c4f0: mov ecx, edx
    rcx = t340;

    // 0x141a1c4f2: shr r13, cl
    r13 = t341;

    // 0x141a1c4f5: xor r13, r9
    r13 = t342;

    // 0x141a1c4f8: imul r13, r8
    r13 = t343;

    // 0x141a1c506: mov r9, rdi
    r9 = v17923;

    // 0x141a1c509: xor r9, r8
    r9 = t344;

    // 0x141a1c50c: imul r9, r8
    r9 = t345;

    // 0x141a1c510: mov rdx, r9
    rdx = v18020;

    // 0x141a1c513: shr rdx, 0x3c
    rdx = t346;

    // 0x141a1c517: mov r10, r9
    r10 = v18020;

    // 0x141a1c51c: shr r10, cl
    r10 = t347;

    // 0x141a1c51f: mov ecx, edx
    rcx = t348;

    // 0x141a1c521: shr r10, cl
    r10 = t349;

    // 0x141a1c524: xor r10, r9
    r10 = t350;

    // 0x141a1c527: imul r10, r8
    r10 = t351;

    // 0x141a1c52b: xor r10, r13
    r10 = t352;

    // 0x141a1c538: xor r8, r10
    r8 = t353;

    // 0x141a1c545: mov r10, rdi
    r10 = v17923;

    // 0x141a1c548: xor r10, r9
    r10 = t354;

    // 0x141a1c54b: imul r10, r9
    r10 = t355;

    // 0x141a1c54f: mov rdx, r10
    rdx = v18092;

    // 0x141a1c552: shr rdx, 0x3c
    rdx = t356;

    // 0x141a1c556: mov rbx, r10
    rbx = v18092;

    // 0x141a1c55b: shr rbx, cl
    rbx = t357;

    // 0x141a1c55e: mov ecx, edx
    rcx = t358;

    // 0x141a1c560: shr rbx, cl
    rbx = t359;

    // 0x141a1c563: xor rbx, r10
    rbx = t360;

    // 0x141a1c566: imul rbx, r9
    rbx = t361;

    // 0x141a1c56a: xor rbx, r13
    rbx = t362;

    // 0x141a1c577: xor rcx, rbx
    rcx = t363;

    // 0x141a1c598: sub r14, r15
    r14 = v18177;

    // 0x141a1c59f: or rcx, r8
    rcx = t364;

    // 0x141a1c5a2: sete sil
    rsi = t365;

    // 0x141a1c5b0: mov rdx, rdi
    rdx = v17923;

    // 0x141a1c5b3: xor rdx, r8
    rdx = t366;

    // 0x141a1c5b6: imul rdx, r8
    rdx = t367;

    // 0x141a1c5ba: mov rbx, rdx
    rbx = v18211;

    // 0x141a1c5bd: shr rbx, 0x3c
    rbx = t368;

    // 0x141a1c5c1: mov r10, rdx
    r10 = v18211;

    // 0x141a1c5c6: shr r10, cl
    r10 = t369;

    // 0x141a1c5c9: mov ecx, ebx
    rcx = t370;

    // 0x141a1c5cb: shr r10, cl
    r10 = t371;

    // 0x141a1c5ce: mov r9, qword ptr [r12]
    r9 = v16627;

    // 0x141a1c5d6: mov r9, qword ptr [r12 + 8]
    r9 = v15909;

    // 0x141a1c5e2: mov r9, qword ptr [r12 + 0x30]
    r9 = v15915;

    // 0x141a1c5ee: mov r9, qword ptr [r12 + 0xa8]
    r9 = v16232;

    // 0x141a1c5fd: mov r9, qword ptr [r12 + 0xc0]
    r9 = v16307;

    // 0x141a1c60c: mov r9, qword ptr [r12 + 0xe8]
    r9 = v15939;

    // 0x141a1c61b: mov r9, qword ptr [r12 + 0x170]
    r9 = v15965;

    // 0x141a1c62a: mov rcx, qword ptr [r12 + 0x198]
    rcx = v16646;

    // 0x141a1c643: mov r9, qword ptr [rbp - 0x30]
    r9 = v16994;

    // 0x141a1c647: mov rbx, qword ptr [rbp - 8]
    rbx = v16899;

    // 0x141a1c64f: xor r10, rdx
    r10 = t372;

    // 0x141a1c652: imul r10, r8
    r10 = t373;

    // 0x141a1c659: xor r10, r13
    r10 = t374;

    // 0x141a1c66b: sete dl
    rdx = t375;

    // 0x141a1c66e: mov r8, rdx
    r8 = v18401;

    // 0x141a1c67b: xor rdi, rsi
    rdi = t376;

    // 0x141a1c67e: imul rdi, rsi
    rdi = t377;

    // 0x141a1c682: mov rdx, rdi
    rdx = v18414;

    // 0x141a1c685: shr rdx, 0x3c
    rdx = t378;

    // 0x141a1c689: mov r12, rdi
    r12 = v18414;

    // 0x141a1c68e: shr r12, cl
    r12 = t379;

    // 0x141a1c691: mov ecx, edx
    rcx = t380;

    // 0x141a1c693: shr r12, cl
    r12 = t381;

    // 0x141a1c6a1: xor r12, rdi
    r12 = t382;

    // 0x141a1c6a4: imul r12, rsi
    r12 = t383;

    // 0x141a1c6a8: xor r12, r13
    r12 = t384;

    // 0x141a1c6ab: mov rax, r12
    rax = v18479;

    // 0x141a1c6ae: mov r13, r15
    r13 = v17919;

    // 0x141a1c6b8: sub rax, r15
    rax = v18486;

    // 0x141a1c6bb: sub rax, r14
    rax = v18501;

    // 0x141a1c6be: mov r9, r14
    r9 = v18187;

    // 0x141a1c6d2: add r11, rax
    r11 = t385;

    // 0x141a1c6df: mov r15, qword ptr [rbp - 0x40]
    r15 = v17404;

    // 0x141a1c6e3: mov rsi, r15
    rsi = v18542;

    // 0x141a1c6ed: mov rdx, rsi
    rdx = v18553;

    // 0x141a1c6f4: mov rdi, qword ptr [rbp - 0x28]
    rdi = v17627;

    // 0x141a1c6fe: mov r10, rsi
    r10 = v18553;

    // 0x141a1c718: mov r14, r15
    r14 = v18542;

    // 0x141a1c722: mov rdx, r14
    rdx = v18623;

    // 0x141a1c729: mov r8, r14
    r8 = v18623;

    // 0x141a1c74e: mov rbx, r15
    rbx = v18542;

    // 0x141a1c758: mov rdx, rbx
    rdx = v18689;

    // 0x141a1c75f: mov r14, rbx
    r14 = v18689;

    // 0x141a1c7a2: add r10, r13
    r10 = v18488;

    // 0x141a1c7af: sub r14, r10
    r14 = v18783;

    // 0x141a1c7cd: mov rdx, r15
    rdx = v18542;

    // 0x141a1c7d7: mov rsi, rdx
    rsi = v18830;

    // 0x141a1c7de: mov r13, rdx
    r13 = v18830;

    // 0x141a1c812: mov rdi, rdx
    rdi = v18904;

    // 0x141a1c82d: mov rdx, r15
    rdx = v18933;

    // 0x141a1c834: mov rbx, r15
    rbx = v18933;

    // 0x141a1c84f: mov rax, rbx
    rax = v18977;

    // 0x141a1c852: sub rax, qword ptr [rbp - 0xc0]
    rax = v18995;

    // 0x141a1c859: sub rax, qword ptr [rbp - 0xc8]
    rax = v18997;

    // 0x141a1c860: sub rax, r11
    rax = v19005;

    // 0x141a1c863: sub rax, r14
    rax = v19013;

    // 0x141a1c873: mov r11, qword ptr [rbp - 0x80]
    r11 = v18245;

    // 0x141a1c877: add r10, r11
    r10 = v19039;

    // 0x141a1c87a: add r10, r14
    r10 = v19041;

    // 0x141a1c88e: add rax, rcx
    rax = v19059;

    // 0x141a1c89a: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v18336;

    // 0x141a1c8b8: mov r8, rdi
    r8 = v19092;

    // 0x141a1c8cf: mov rdi, rsi
    rdi = v19183;

    // 0x141a1c8d6: or rax, rdi
    rax = v19140;

    // 0x141a1c916: or rdx, rcx
    rdx = v19295;

    // 0x141a1c919: mov r8, rdx
    r8 = v19309;

    // 0x141a1c92d: mov rcx, r15
    rcx = v19331;

    // 0x141a1c930: mov r10, qword ptr [rbp - 0x38]
    r10 = v17832;

    // 0x141a1c934: or rcx, r10
    rcx = v19338;

    // 0x141a1c937: mov rdx, qword ptr [rbp - 0x88]
    rdx = v18258;

    // 0x141a1c941: imul rcx, rdx
    rcx = v19351;

    // 0x141a1c945: mov rbx, rdx
    rbx = v19351;

    // 0x141a1c955: mov rdi, qword ptr [rbp - 0x70]
    rdi = v16750;

    // 0x141a1c959: imul rdx, rdi
    rdx = t386;

    // 0x141a1c95d: sub rdx, r8
    rdx = v19377;

    // 0x141a1c96a: add rsi, rdx
    rsi = t387;

    // 0x141a1c977: imul rdx, rdi
    rdx = t388;

    // 0x141a1c97b: mov r9, qword ptr [rbp - 0xd0]
    r9 = v18164;

    // 0x141a1c986: sub rdx, r8
    rdx = v19401;

    // 0x141a1c989: sub rdx, rsi
    rdx = v19411;

    // 0x141a1c996: add rdi, rdx
    rdi = t389;

    // 0x141a1c999: add r8, rsi
    r8 = v19407;

    // 0x141a1c99c: add rsi, rcx
    rsi = v19359;

    // 0x141a1c9a7: add r8, rdi
    r8 = v19461;

    // 0x141a1c9ae: sub rbx, rdi
    rbx = v19453;

    // 0x141a1c9d0: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v18284;

    // 0x141a1c9eb: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v17343;

    // 0x141a1c9f6: sub rdx, rax
    rdx = v19555;

    // 0x141a1ca06: mov rdx, qword ptr [rbp - 0x60]
    rdx = v17644;

    // 0x141a1ca0e: add rdi, rax
    rdi = v19565;

    // 0x141a1ca11: mov rax, qword ptr [rbp - 0x58]
    rax = v17861;

    // 0x141a1ca15: sub rax, rdi
    rax = v19601;

    // 0x141a1ca3d: add r13, r11
    r13 = v19627;

    // 0x141a1ca48: mov r8, qword ptr [rbp - 0x18]
    r8 = v18793;

    // 0x141a1ca4c: or r15, r8
    r15 = v19331;

    // 0x141a1ca4f: mov rsi, r9
    rsi = v19405;

    // 0x141a1ca52: or r15, r9
    r15 = v19654;

    // 0x141a1ca55: mov rax, r10
    rax = v19340;

    // 0x141a1ca58: or r15, r10
    r15 = v19663;

    // 0x141a1ca5f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v16994;

    // 0x141a1ca63: mov r15, qword ptr [rbp - 0x78]
    r15 = v17208;

    // 0x141a1ca67: sub r15, rcx
    r15 = v19692;

    // 0x141a1ca6e: sub r11, r13
    r11 = v19623;

    // 0x141a1ca7b: lea r9, [r11 + rdx]
    r9 = v19714;

    // 0x141a1ca83: mov r13, r9
    r13 = v19718;

    // 0x141a1ca8e: add rcx, rax
    rcx = v19735;

    // 0x141a1ca9b: sub r9, rcx
    r9 = v19747;

    // 0x141a1caa2: add rcx, r9
    rcx = v19757;

    // 0x141a1caa9: add r9, rax
    r9 = v19735;

    // 0x141a1cab6: sub r10, rdi
    r10 = v19788;

    // 0x141a1cab9: sub r10, rbx
    r10 = v19790;

    // 0x141a1cac0: sub r12, rdi
    r12 = v18479;

    // 0x141a1cac3: sub r12, rbx
    r12 = v19810;

    // 0x141a1cac6: sub r12, r10
    r12 = v19818;

    // 0x141a1cad3: add r14, r12
    r14 = t390;

    // 0x141a1cad6: sub r11, r13
    r11 = v19706;

    // 0x141a1cae3: add rdx, r11
    rdx = v19852;

    // 0x141a1caee: mov r12, qword ptr [rbp - 0x98]
    r12 = v18904;

    // 0x141a1caf5: mov rax, qword ptr [rbp - 8]
    rax = v18450;

    // 0x141a1caf9: or r12, rax
    r12 = v19879;

    // 0x141a1cb00: sub r11, rdx
    r11 = v19844;

    // 0x141a1cb0d: add rcx, r11
    rcx = v19900;

    // 0x141a1cb18: or rax, r8
    rax = v19652;

    // 0x141a1cb1b: mov r13, r8
    r13 = v19652;

    // 0x141a1cb1e: sub r15, r9
    r15 = v19694;

    // 0x141a1cb32: mov rsi, qword ptr [rbp - 0x28]
    rsi = v17627;

    // 0x141a1cb39: mov rdx, qword ptr [rbp - 0x80]
    rdx = v18245;

    // 0x141a1cb3d: lea r8, [rdx + rdi]
    r8 = v19965;

    // 0x141a1cb45: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v18284;

    // 0x141a1cb52: sub rdx, rbx
    rdx = v19990;

    // 0x141a1cb55: sub rdx, r10
    rdx = v19998;

    // 0x141a1cb5c: sub rdx, r14
    rdx = v20006;

    // 0x141a1cb6c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v18977;

    // 0x141a1cb70: sub rdx, rdi
    rdx = v20043;

    // 0x141a1cb73: mov rax, r13
    rax = v19932;

    // 0x141a1cb7a: sub rdx, rbx
    rdx = v20045;

    // 0x141a1cb7d: sub rdx, r10
    rdx = v20059;

    // 0x141a1cb80: sub rdx, r14
    rdx = v20067;

    // 0x141a1cb83: sub rdx, r8
    rdx = v20075;

    // 0x141a1cb93: sub r11, rcx
    r11 = v19892;

    // 0x141a1cba0: add rcx, r11
    rcx = v20109;

    // 0x141a1cbab: mov rdi, rax
    rdi = v20053;

    // 0x141a1cbae: sub r11, rcx
    r11 = v20101;

    // 0x141a1cbbb: add r11, rax
    r11 = v20144;

    // 0x141a1cbbe: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v16819;

    // 0x141a1cbc5: mov rcx, qword ptr [rbp - 0x98]
    rcx = v18904;

    // 0x141a1cbcc: or rdx, rcx
    rdx = v20154;

    // 0x141a1cbcf: sub r15, r9
    r15 = v19934;

    // 0x141a1cbde: or rcx, rdi
    rcx = v20134;

    // 0x141a1cbe1: mov rax, qword ptr [rbp - 0x88]
    rax = v19484;

    // 0x141a1cbec: add rax, qword ptr [rbp - 0x70]
    rax = v19465;

    // 0x141a1cbf0: mov rdi, qword ptr [rbp - 0x90]
    rdi = v16590;

    // 0x141a1cbf7: mov r14, qword ptr [rbp - 0x20]
    r14 = v19071;

    // 0x141a1cc0f: mov rax, qword ptr [rbp - 0xd8]
    rax = v18271;

    // 0x141a1cc16: sub rax, rcx
    rax = t391;

    // 0x141a1cc23: add r14, rax
    r14 = t392;

    // 0x141a1cc33: imul r14, rdx
    r14 = v20253;

    // 0x141a1cc37: add rax, r14
    rax = t393;

    // 0x141a1cc3e: or r12, qword ptr [rbp - 0x58]
    r12 = v19672;

    // 0x141a1cc42: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v18323;

    // 0x141a1cc49: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v18336;

    // 0x141a1cc53: imul rsi, rdx
    rsi = v20305;

    // 0x141a1cc61: mov rax, qword ptr [rbp - 0x28]
    rax = v17627;

    // 0x141a1cc83: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v18310;

    // 0x141a1cc8a: sub rcx, rdi
    rcx = t394;

    // 0x141a1cc8d: imul r12, rcx
    r12 = v20371;

    // 0x141a1cc91: add r12, rdi
    r12 = t395;

    // 0x141a1cc94: mov rax, qword ptr [rbp - 0x90]
    rax = v16590;

    // 0x141a1cca2: mov rcx, qword ptr [rbp - 0x30]
    rcx = v19761;

    // 0x141a1cca6: add rcx, r9
    rcx = v19950;

    // 0x141a1cca9: add r15, rcx
    r15 = v20406;

    // 0x141a1ccba: mov r12, rax
    r12 = v20391;

    // 0x141a1ccbd: add rbx, qword ptr [rbp - 0x48]
    rbx = v19967;

    // 0x141a1ccc1: add rbx, r10
    rbx = v20446;

    // 0x141a1ccc4: add rbx, qword ptr [rbp - 0x38]
    rbx = v20454;

    // 0x141a1ccc8: add rbx, r8
    rbx = v20462;

    // 0x141a1ccd8: add rax, r13
    rax = v20480;

    // 0x141a1cce3: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v18297;

    // 0x141a1cd0a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v18793;

    // 0x141a1cd12: add rcx, rax
    rcx = v20537;

    // 0x141a1cd1d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v18245;

    // 0x141a1cd38: add rax, rcx
    rax = v20582;

    // 0x141a1cd55: add rax, rsi
    rax = v20507;

    // 0x141a1cd58: add rax, qword ptr [rbp - 0x68]
    rax = v20619;

    // 0x141a1cd5c: add rax, qword ptr [rbp - 0x78]
    rax = v20627;

    // 0x141a1cd60: add rax, qword ptr [rbp - 0x60]
    rax = v20635;

    // 0x141a1cd64: add rax, qword ptr [rbp - 0x50]
    rax = v20643;

    // 0x141a1cd68: add rax, qword ptr [rbp - 8]
    rax = v20651;

    // 0x141a1cd6c: add rax, r11
    rax = v20659;

    // 0x141a1cd87: pop rbp
    rbp = v15951;

    // 0x1413ec6be: mov rbp, rsp
    rbp = v20706;

    // 0x1413ec6c1: sub rsp, 0x198
    rsp = 0x7fff001fec98;

    // 0x1413ec6c8: mov rdx, qword ptr [r12 + 0x120]
    rdx = v15951;

    // 0x1413ec6d0: mov rdi, qword ptr [r12 + 0x198]
    rdi = v20488;

    // 0x1413ec6fb: mov r8, rcx
    r8 = v20763;

    // 0x1413ec709: mov r9, rdx
    r9 = v20728;

    // 0x1413ec70c: mov rsi, rdx
    rsi = v20728;

    // 0x1413ec70f: sub r9, r10
    r9 = t396;

    // 0x1413ec723: add rcx, r9
    rcx = t397;

    // 0x1413ec730: add rax, rcx
    rax = t398;

    // 0x1413ec740: mov r9, rdi
    r9 = v20730;

    // 0x1413ec74a: sub rcx, rsi
    rcx = t399;

    // 0x1413ec751: mov r15, rsi
    r15 = v20782;

    // 0x1413ec758: sub rcx, rdx
    rcx = t400;

    // 0x1413ec765: add rsi, rcx
    rsi = t401;

    // 0x1413ec76c: mov rcx, qword ptr [r12]
    rcx = v20208;

    // 0x1413ec77b: mov rcx, qword ptr [r12 + 0x30]
    rcx = v20275;

    // 0x1413ec787: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v16232;

    // 0x1413ec793: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v16307;

    // 0x1413ec7a2: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v20383;

    // 0x1413ec7b1: mov rcx, qword ptr [r12 + 0x128]
    rcx = v15953;

    // 0x1413ec7c0: mov rcx, qword ptr [r12 + 0x170]
    rcx = v20354;

    // 0x1413ec7cf: mov r11, qword ptr [r12 + 8]
    r11 = v20198;

    // 0x1413ec7ed: mov r8, rsi
    r8 = v21014;

    // 0x1413ec7f0: xor r8, rdi
    r8 = v21016;

    // 0x1413ec7f7: mov rax, r8
    rax = v21027;

    // 0x1413ec801: mov r13, r9
    r13 = v20839;

    // 0x1413ec810: mov r9, r8
    r9 = v21027;

    // 0x1413ec821: mov rbx, r9
    rbx = v21090;

    // 0x1413ec82e: mov r9, rsi
    r9 = v21014;

    // 0x1413ec831: xor r9, r8
    r9 = v21099;

    // 0x1413ec838: mov rax, r9
    rax = v21110;

    // 0x1413ec83f: mov r10, r9
    r10 = v21110;

    // 0x1413ec858: mov rax, r15
    rax = v20862;

    // 0x1413ec85b: neg rax
    rax = t402;

    // 0x1413ec879: mov rdi, rax
    rdi = v21160;

    // 0x1413ec87c: sub rdi, rcx
    rdi = t403;

    // 0x1413ec890: add rax, rdi
    rax = t404;

    // 0x1413ec89a: add r11, rax
    r11 = v21222;

    // 0x1413ec8c6: mov r9, rsi
    r9 = v21014;

    // 0x1413ec8c9: xor r9, rdi
    r9 = v21292;

    // 0x1413ec8d0: mov rax, r9
    rax = v21303;

    // 0x1413ec8d7: mov r10, r9
    r10 = v21303;

    // 0x1413ec918: mov r9, rsi
    r9 = v21014;

    // 0x1413ec91b: xor r9, r8
    r9 = v21399;

    // 0x1413ec922: mov rax, r9
    rax = v21410;

    // 0x1413ec929: mov r10, r9
    r10 = v21410;

    // 0x1413ec95e: mov r11, rcx
    r11 = v21500;

    // 0x1413ec972: mov r9, rsi
    r9 = v21014;

    // 0x1413ec975: xor r9, r8
    r9 = v21515;

    // 0x1413ec97c: mov rax, r9
    rax = v21526;

    // 0x1413ec983: mov rdi, r9
    rdi = v21526;

    // 0x1413ec99b: mov rbx, rsi
    rbx = v21014;

    // 0x1413ec99e: xor rbx, r10
    rbx = v21559;

    // 0x1413ec9a5: mov rax, rbx
    rax = v21570;

    // 0x1413ec9ac: mov r14, rbx
    r14 = v21570;

    // 0x1413ec9f0: mov r8, rsi
    r8 = v21014;

    // 0x1413ec9f3: xor r8, rdi
    r8 = v21661;

    // 0x1413ec9fa: mov rax, r8
    rax = v21672;

    // 0x1413eca01: mov r9, r8
    r9 = v21672;

    // 0x1413eca49: mov r8, rsi
    r8 = v21014;

    // 0x1413eca4c: xor r8, rdi
    r8 = v21772;

    // 0x1413eca53: mov rax, r8
    rax = v21783;

    // 0x1413eca5a: mov r9, r8
    r9 = v21783;

    // 0x1413ecaa6: or rax, r11
    rax = v21502;

    // 0x1413ecaa9: imul rax, qword ptr [rbp - 0x30]
    rax = v20885;

    // 0x1413ecaae: mov rdi, qword ptr [rbp - 0x18]
    rdi = v20784;

    // 0x1413ecab2: add rdx, rdi
    rdx = t405;

    // 0x1413ecabf: add rcx, rdx
    rcx = t406;

    // 0x1413ecac2: add rcx, rax
    rcx = t407;

    // 0x1413ecad3: add rax, rdi
    rax = t408;

    // 0x1413ecae0: add rdx, rax
    rdx = t409;

    // 0x1413ecae3: mov r14, qword ptr [rbp - 0x20]
    r14 = v20763;

    // 0x1413ecaf2: mov rax, qword ptr [rcx + rax]
    rax = v18187;

    // 0x1413ecb1e: mov r9, rsi
    r9 = v21014;

    // 0x1413ecb21: xor r9, rdi
    r9 = v22024;

    // 0x1413ecb28: mov rax, r9
    rax = v22035;

    // 0x1413ecb2f: mov r8, r9
    r8 = v22035;

    // 0x1413ecb4a: mov r10, rsi
    r10 = v21014;

    // 0x1413ecb4d: xor r10, r9
    r10 = v22075;

    // 0x1413ecb54: mov rax, r10
    rax = v22086;

    // 0x1413ecb62: mov r12, r10
    r12 = v22086;

    // 0x1413ecbaf: mov r8, rsi
    r8 = v21014;

    // 0x1413ecbc8: mov r10, r14
    r10 = v21967;

    // 0x1413ecbe4: mov r14, qword ptr [rbp - 0x60]
    r14 = v20839;

    // 0x1413ecbeb: add rax, qword ptr [rbp - 0x18]
    rax = t410;

    // 0x1413ecbf9: add rdx, rax
    rdx = t411;

    // 0x1413ecc03: mov rax, qword ptr [rbp - 0x98]
    rax = v21975;

    // 0x1413ecc50: mov rdx, rcx
    rdx = v22383;

    // 0x1413ecc75: mov rax, qword ptr [rbp - 0x58]
    rax = v20782;

    // 0x1413ecc79: add rax, r13
    rax = t412;

    // 0x1413ecc91: mov rdx, r9
    rdx = v22454;

    // 0x1413ecca3: or rdx, rcx
    rdx = v22460;

    // 0x1413eccb3: mov r8, qword ptr [rbp - 0x10]
    r8 = v20843;

    // 0x1413eccb7: sub r8, rsi
    r8 = t413;

    // 0x1413eccc4: mov rbx, r9
    rbx = v22454;

    // 0x1413eccc7: xor rbx, rdi
    rbx = v22525;

    // 0x1413eccce: mov rax, rbx
    rax = v22536;

    // 0x1413eccd5: mov r12, rbx
    r12 = v22536;

    // 0x1413eccf0: add r15, r8
    r15 = t414;

    // 0x1413eccfd: mov r14, r9
    r14 = v22454;

    // 0x1413ecd00: xor r14, r8
    r14 = v22581;

    // 0x1413ecd07: mov r10, r14
    r10 = v22592;

    // 0x1413ecd0e: mov rax, r14
    rax = v22592;

    // 0x1413ecd2e: mov r14, r12
    r14 = v22632;

    // 0x1413ecd56: mov r8, r9
    r8 = v22454;

    // 0x1413ecd60: xor r8, rdi
    r8 = v22684;

    // 0x1413ecd67: mov rax, r8
    rax = v22706;

    // 0x1413ecd6e: mov r10, r8
    r10 = v22706;

    // 0x1413ecd80: shr r10, cl
    r10 = v22729;

    // 0x1413ecd8d: mov rdi, r14
    rdi = v22654;

    // 0x1413ecdbc: xor r9, r11
    r9 = v22804;

    // 0x1413ecdc3: mov rax, r9
    rax = v22813;

    // 0x1413ecdca: mov r10, r9
    r10 = v22813;

    // 0x1413ece00: add rsi, qword ptr [rbp - 0x58]
    rsi = t415;

    // 0x1413ece04: sub rsi, rdx
    rsi = t416;

    // 0x1413ece11: add rax, rsi
    rax = t417;

    // 0x1413ece21: add rax, r15
    rax = v22924;

    // 0x1413ece37: mov r8, r15
    r8 = v22968;

    // 0x1413ece3a: xor r8, rdx
    r8 = v22970;

    // 0x1413ece41: mov rsi, r8
    rsi = v22981;

    // 0x1413ece48: mov r11, qword ptr [rbp - 0x60]
    r11 = v20839;

    // 0x1413ece53: add r12b, 0xc4
    r12 = 0xfe493020;

    // 0x1413ece57: mov rdi, r8
    rdi = v22981;

    // 0x1413ece76: mov r9, r15
    r9 = v22968;

    // 0x1413ece79: xor r9, r8
    r9 = v23044;

    // 0x1413ece80: mov rsi, r9
    rsi = v23055;

    // 0x1413ece87: mov rdx, r9
    rdx = v23055;

    // 0x1413eceb6: mov r8, r15
    r8 = v22968;

    // 0x1413eceb9: xor r8, rdi
    r8 = v23115;

    // 0x1413ecec0: mov rsi, r8
    rsi = v23126;

    // 0x1413ecec7: mov r10, r8
    r10 = v23126;

    // 0x1413ecf06: mov rax, qword ptr [rbp - 0x10]
    rax = v20843;

    // 0x1413ecf0a: add rax, rdi
    rax = t418;

    // 0x1413ecf10: or rcx, r9
    rcx = v23108;

    // 0x1413ecf21: mov r10, r15
    r10 = v22968;

    // 0x1413ecf24: xor r10, r9
    r10 = v23231;

    // 0x1413ecf2b: mov rsi, r10
    rsi = v23242;

    // 0x1413ecf32: mov r14, r10
    r14 = v23242;

    // 0x1413ecf61: imul rax, r9
    rax = v23207;

    // 0x1413ecf6f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v20782;

    // 0x1413ecf73: sub rdi, rcx
    rdi = t419;

    // 0x1413ecf76: sub rdi, rax
    rdi = t420;

    // 0x1413ecf79: add rbx, rcx
    rbx = t421;

    // 0x1413ecf7c: add rbx, rax
    rbx = t422;

    // 0x1413ecf7f: mov rax, qword ptr [rbp - 0x20]
    rax = v20763;

    // 0x1413ecf87: add rbx, rdi
    rbx = v23359;

    // 0x1413ecf94: mov rcx, qword ptr [rcx + rbx]
    rcx = v3037;

    // 0x1413ecfa9: mov r8, qword ptr [rbp - 0x80]
    r8 = v20934;

    // 0x1413ecfbd: mov rsi, qword ptr [rbp - 0x78]
    rsi = v22383;

    // 0x1413ecfca: imul rcx, r9
    rcx = v23428;

    // 0x1413ed003: mov r11, r15
    r11 = v22968;

    // 0x1413ed006: xor r11, r10
    r11 = v23503;

    // 0x1413ed00d: mov rsi, r11
    rsi = v23514;

    // 0x1413ed014: mov rbx, r11
    rbx = v23514;

    // 0x1413ed030: mov r14, rbx
    r14 = v23569;

    // 0x1413ed044: mov r8, r15
    r8 = v22968;

    // 0x1413ed047: xor r8, rdi
    r8 = v23589;

    // 0x1413ed04e: mov rsi, r8
    rsi = v23600;

    // 0x1413ed055: mov rdx, r8
    rdx = v23600;

    // 0x1413ed074: mov r8, r15
    r8 = v22968;

    // 0x1413ed077: xor r8, rdi
    r8 = v23644;

    // 0x1413ed07e: mov rsi, r8
    rsi = v23655;

    // 0x1413ed085: mov r10, r8
    r10 = v23655;

    // 0x1413ed0b4: mov r10, r15
    r10 = v22968;

    // 0x1413ed0be: xor r10, r8
    r10 = v23715;

    // 0x1413ed0c5: mov rsi, r10
    rsi = v23737;

    // 0x1413ed0cc: mov r11, r10
    r11 = v23737;

    // 0x1413ed0e1: xor r11, rdx
    r11 = 0x780045b558b2d20c;

    // 0x1413ed0fb: xor r15, r10
    r15 = v23797;

    // 0x1413ed102: mov rsi, r15
    rsi = v23806;

    // 0x1413ed109: mov rbx, r15
    rbx = v23806;

    // 0x1413ed121: xor rbx, rdx
    rbx = 0x10dc0f34a507de1f;

    // 0x1413ed14c: mov r10, rax
    r10 = v23894;

    // 0x1413ed15d: mov r13, qword ptr [rbp - 0xb0]
    r13 = v22204;

    // 0x1413ed164: mov r8, r13
    r8 = v23916;

    // 0x1413ed167: xor r8, rdi
    r8 = v23914;

    // 0x1413ed16e: mov rax, r8
    rax = v23927;

    // 0x1413ed175: mov rsi, r8
    rsi = v23927;

    // 0x1413ed178: mov r14b, byte ptr [rbp - 0x48]
    r14 = 0xe900cded3802ef0e;

    // 0x1413ed184: shr rsi, cl
    rsi = v23946;

    // 0x1413ed18a: imul rsi, rdi
    rsi = 0x801e04026ac0138c;

    // 0x1413ed18e: movabs rdi, 0xa9d26446a3a55a2f
    rdi = 0xa9d26446a3a55a2f;

    // 0x1413ed198: mov r8, r13
    r8 = v23916;

    // 0x1413ed19b: xor r8, rdi
    r8 = v23973;

    // 0x1413ed19e: imul r8, rdi
    r8 = 0x189a05593a5b14a1;

    // 0x1413ed1a2: mov rax, r8
    rax = v23984;

    // 0x1413ed1a9: mov r9, r8
    r9 = v23984;

    // 0x1413ed1b2: mov ecx, eax
    rcx = 0x1;

    // 0x1413ed1ba: imul r9, rdi
    r9 = 0x967a64219a73ba39;

    // 0x1413ed1be: imul rdx, r10
    rdx = v23875;

    // 0x1413ed1c2: mov rax, qword ptr [rbp - 0x60]
    rax = v20839;

    // 0x1413ed1c6: mov r15, qword ptr [rbp - 0x20]
    r15 = v20763;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t423;
    *(uint8_t*)0x7fff001fee4e = t424;
    *(uint8_t*)0x7fff001fee4d = t425;
    *(uint8_t*)0x7fff001fee4c = t426;
    *(uint8_t*)0x7fff001fee4b = t427;
    *(uint8_t*)0x7fff001fee4a = t428;
    *(uint8_t*)0x7fff001fee49 = t429;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t430;
    *(uint8_t*)0x7fff001fee76 = t431;
    *(uint8_t*)0x7fff001fee75 = t432;
    *(uint8_t*)0x7fff001fee74 = t433;
    *(uint8_t*)0x7fff001fee73 = t434;
    *(uint8_t*)0x7fff001fee72 = t435;
    *(uint8_t*)0x7fff001fee71 = t436;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t437;
    *(uint8_t*)0x7fff001fee96 = t438;
    *(uint8_t*)0x7fff001fee95 = t439;
    *(uint8_t*)0x7fff001fee94 = t440;
    *(uint8_t*)0x7fff001fee93 = t441;
    *(uint8_t*)0x7fff001fee92 = t442;
    *(uint8_t*)0x7fff001fee91 = t443;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t444;
    *(uint8_t*)0x7fff001feece = t445;
    *(uint8_t*)0x7fff001feecd = t446;
    *(uint8_t*)0x7fff001feecc = t447;
    *(uint8_t*)0x7fff001feecb = t448;
    *(uint8_t*)0x7fff001feeca = t449;
    *(uint8_t*)0x7fff001feec9 = t450;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t451;
    *(uint8_t*)0x7fff001fee26 = t452;
    *(uint8_t*)0x7fff001fee25 = t453;
    *(uint8_t*)0x7fff001fee24 = t454;
    *(uint8_t*)0x7fff001fee23 = t455;
    *(uint8_t*)0x7fff001fee22 = t456;
    *(uint8_t*)0x7fff001fee21 = t457;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t458;
    *(uint8_t*)0x7fff001fef2e = t459;
    *(uint8_t*)0x7fff001fef2d = t460;
    *(uint8_t*)0x7fff001fef2c = t461;
    *(uint8_t*)0x7fff001fef2b = t462;
    *(uint8_t*)0x7fff001fef2a = t463;
    *(uint8_t*)0x7fff001fef29 = t464;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t465;
    *(uint8_t*)0x7fff001fef3e = t466;
    *(uint8_t*)0x7fff001fef3d = t467;
    *(uint8_t*)0x7fff001fef3c = t468;
    *(uint8_t*)0x7fff001fef3b = t469;
    *(uint8_t*)0x7fff001fef3a = t470;
    *(uint8_t*)0x7fff001fef39 = t471;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t472;
    *(uint8_t*)0x7fff001fef46 = t473;
    *(uint8_t*)0x7fff001fef45 = t474;
    *(uint8_t*)0x7fff001fef44 = t475;
    *(uint8_t*)0x7fff001fef43 = t476;
    *(uint8_t*)0x7fff001fef42 = t477;
    *(uint8_t*)0x7fff001fef41 = t478;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t479;
    *(uint8_t*)0x7fff001fef66 = t480;
    *(uint8_t*)0x7fff001fef65 = t481;
    *(uint8_t*)0x7fff001fef64 = t482;
    *(uint8_t*)0x7fff001fef63 = t483;
    *(uint8_t*)0x7fff001fef62 = t484;
    *(uint8_t*)0x7fff001fef61 = t485;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t486;
    *(uint8_t*)0x7fff001fef96 = t487;
    *(uint8_t*)0x7fff001fef95 = t488;
    *(uint8_t*)0x7fff001fef94 = t489;
    *(uint8_t*)0x7fff001fef93 = t490;
    *(uint8_t*)0x7fff001fef92 = t491;
    *(uint8_t*)0x7fff001fef91 = t492;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t493;
    *(uint8_t*)0x7fff001fef9e = t494;
    *(uint8_t*)0x7fff001fef9d = t495;
    *(uint8_t*)0x7fff001fef9c = t496;
    *(uint8_t*)0x7fff001fef9b = t497;
    *(uint8_t*)0x7fff001fef9a = t498;
    *(uint8_t*)0x7fff001fef99 = t499;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t500;
    *(uint8_t*)0x7fff001fefb6 = t501;
    *(uint8_t*)0x7fff001fefb5 = t502;
    *(uint8_t*)0x7fff001fefb4 = t503;
    *(uint8_t*)0x7fff001fefb3 = t504;
    *(uint8_t*)0x7fff001fefb2 = t505;
    *(uint8_t*)0x7fff001fefb1 = t506;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403ae652: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141fdd867: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141fdd878: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14073ccb3: push rbp
    *(uint8_t*)0x7fff001fee37 = t479;
    *(uint8_t*)0x7fff001fee36 = t480;
    *(uint8_t*)0x7fff001fee35 = t481;
    *(uint8_t*)0x7fff001fee34 = t482;
    *(uint8_t*)0x7fff001fee33 = t483;
    *(uint8_t*)0x7fff001fee32 = t484;
    *(uint8_t*)0x7fff001fee31 = t485;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14073ccc2: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v2792;

    // 0x14073ccce: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t507;
    *(uint8_t*)0x7fff001fed36 = t508;
    *(uint8_t*)0x7fff001fed35 = t509;
    *(uint8_t*)0x7fff001fed34 = t510;
    *(uint8_t*)0x7fff001fed33 = t511;
    *(uint8_t*)0x7fff001fed32 = t512;
    *(uint8_t*)0x7fff001fed31 = t513;
    *(uint64_t*)0x7fff001fed30 = v2805;

    // 0x14073cd06: cmp r14, rax
    *(bytes<0>*)<sym> = 0x34ebf75d3fdc1e0;

    // 0x14073cd19: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t514;
    *(uint8_t*)0x7fff001fee0e = t515;
    *(uint8_t*)0x7fff001fee0d = t516;
    *(uint8_t*)0x7fff001fee0c = t517;
    *(uint8_t*)0x7fff001fee0b = t518;
    *(uint8_t*)0x7fff001fee0a = t519;
    *(uint8_t*)0x7fff001fee09 = t520;
    *(uint64_t*)0x7fff001fee08 = v2856;

    // 0x14073cd34: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2852;

    // 0x14073cd5d: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t521;
    *(uint8_t*)0x7fff001fedbe = t522;
    *(uint8_t*)0x7fff001fedbd = t523;
    *(uint8_t*)0x7fff001fedbc = t524;
    *(uint8_t*)0x7fff001fedbb = t525;
    *(uint8_t*)0x7fff001fedba = t526;
    *(uint8_t*)0x7fff001fedb9 = t527;
    *(uint64_t*)0x7fff001fedb8 = v2946;

    // 0x14073cd69: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t528;
    *(uint8_t*)0x7fff001fed1e = t529;
    *(uint8_t*)0x7fff001fed1d = t530;
    *(uint8_t*)0x7fff001fed1c = t531;
    *(uint8_t*)0x7fff001fed1b = t532;
    *(uint8_t*)0x7fff001fed1a = t533;
    *(uint8_t*)0x7fff001fed19 = t534;
    *(uint64_t*)0x7fff001fed18 = v2959;

    // 0x14073cd78: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2972;

    // 0x14073cd84: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x40;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x3d;
    *(uint64_t*)0x7fff001fec90 = v2985;

    // 0x14073cd93: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t535;
    *(uint8_t*)0x7fff001fed16 = t536;
    *(uint8_t*)0x7fff001fed15 = t537;
    *(uint8_t*)0x7fff001fed14 = t538;
    *(uint8_t*)0x7fff001fed13 = t539;
    *(uint8_t*)0x7fff001fed12 = t540;
    *(uint8_t*)0x7fff001fed11 = t541;
    *(uint64_t*)0x7fff001fed10 = v2998;

    // 0x14073cda2: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = t542;
    *(uint8_t*)0x7fff001fec3e = t543;
    *(uint8_t*)0x7fff001fec3d = t544;
    *(uint8_t*)0x7fff001fec3c = t545;
    *(uint8_t*)0x7fff001fec3b = t546;
    *(uint8_t*)0x7fff001fec3a = t547;
    *(uint8_t*)0x7fff001fec39 = t548;
    *(uint64_t*)0x7fff001fec38 = v3011;

    // 0x14073cdb1: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t549;
    *(uint8_t*)0x7fff001fed06 = t550;
    *(uint8_t*)0x7fff001fed05 = t551;
    *(uint8_t*)0x7fff001fed04 = t552;
    *(uint8_t*)0x7fff001fed03 = t553;
    *(uint8_t*)0x7fff001fed02 = t554;
    *(uint8_t*)0x7fff001fed01 = t555;
    *(uint64_t*)0x7fff001fed00 = v3024;

    // 0x14073cdc0: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t556;
    *(uint8_t*)0x7fff001fec9e = t557;
    *(uint8_t*)0x7fff001fec9d = t558;
    *(uint8_t*)0x7fff001fec9c = t559;
    *(uint8_t*)0x7fff001fec9b = t560;
    *(uint8_t*)0x7fff001fec9a = t561;
    *(uint8_t*)0x7fff001fec99 = t562;
    *(uint64_t*)0x7fff001fec98 = v3037;

    // 0x14073cde9: mov qword ptr [rbp - 0x1e8], r8
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v2818;

    // 0x14073ce18: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v3122;

    // 0x14073ce23: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t563;
    *(uint8_t*)0x7fff001fed26 = t564;
    *(uint8_t*)0x7fff001fed25 = t565;
    *(uint8_t*)0x7fff001fed24 = t566;
    *(uint8_t*)0x7fff001fed23 = t567;
    *(uint8_t*)0x7fff001fed22 = t568;
    *(uint8_t*)0x7fff001fed21 = t569;
    *(uint64_t*)0x7fff001fed20 = v3140;

    // 0x14073ce37: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = t570;
    *(uint8_t*)0x7fff001fecae = t571;
    *(uint8_t*)0x7fff001fecad = t572;
    *(uint8_t*)0x7fff001fecac = t573;
    *(uint8_t*)0x7fff001fecab = t574;
    *(uint8_t*)0x7fff001fecaa = t575;
    *(uint8_t*)0x7fff001feca9 = t576;
    *(uint64_t*)0x7fff001feca8 = v3155;

    // 0x14073ce41: mov qword ptr [rbp - 0x1d0], r11
    *(uint8_t*)0x7fff001fec67 = t577;
    *(uint8_t*)0x7fff001fec66 = t578;
    *(uint8_t*)0x7fff001fec65 = t579;
    *(uint8_t*)0x7fff001fec64 = t580;
    *(uint8_t*)0x7fff001fec63 = t581;
    *(uint8_t*)0x7fff001fec62 = t582;
    *(uint8_t*)0x7fff001fec61 = t583;
    *(uint64_t*)0x7fff001fec60 = v3174;

    // 0x14073ce93: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14073ce9c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14073cebb: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t584;
    *(uint8_t*)0x7fff001fedee = t585;
    *(uint8_t*)0x7fff001feded = t586;
    *(uint8_t*)0x7fff001fedec = t587;
    *(uint8_t*)0x7fff001fedeb = t588;
    *(uint8_t*)0x7fff001fedea = t589;
    *(uint8_t*)0x7fff001fede9 = t590;
    *(uint64_t*)0x7fff001fede8 = v2820;

    // 0x14073cec5: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = 0x6;
    *(uint8_t*)0x7fff001fec56 = 0xbb;
    *(uint8_t*)0x7fff001fec55 = 0x3;
    *(uint8_t*)0x7fff001fec54 = 0x43;
    *(uint8_t*)0x7fff001fec53 = 0xeb;
    *(uint8_t*)0x7fff001fec52 = 0xfc;
    *(uint8_t*)0x7fff001fec51 = 0xf;
    *(uint64_t*)0x7fff001fec50 = v3340;

    // 0x14073cee9: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2822;

    // 0x14073cefa: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t591;
    *(uint8_t*)0x7fff001fee26 = t592;
    *(uint8_t*)0x7fff001fee25 = t593;
    *(uint8_t*)0x7fff001fee24 = t594;
    *(uint8_t*)0x7fff001fee23 = t595;
    *(uint8_t*)0x7fff001fee22 = t596;
    *(uint8_t*)0x7fff001fee21 = t597;
    *(uint64_t*)0x7fff001fee20 = v3430;

    // 0x14073cf30: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v3471;

    // 0x14073cf3d: cmp rcx, r8
    *(bytes<0>*)<sym> = v3529;

    // 0x14073cf44: cmp r8, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x14073cf93: mov qword ptr [rbp - 0x168], r12
    *(uint64_t*)0x7fff001fecc8 = v2673;

    // 0x14073d09d: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3992;

    // 0x14073d165: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v4070;

    // 0x14073d18f: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v4185;

    // 0x14073d1b7: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t598;
    *(uint8_t*)0x7fff001fedce = t599;
    *(uint8_t*)0x7fff001fedcd = t600;
    *(uint8_t*)0x7fff001fedcc = t601;
    *(uint8_t*)0x7fff001fedcb = t602;
    *(uint8_t*)0x7fff001fedca = t603;
    *(uint8_t*)0x7fff001fedc9 = t604;
    *(uint64_t*)0x7fff001fedc8 = v4302;

    // 0x14073d1d3: mov dword ptr [rbp - 0x158], esi
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x14073d216: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3d92c1e3b6f7f656;

    // 0x14073d221: mov dword ptr [rbp - 0x154], eax
    *(uint32_t*)0x7fff001fecdc = 0x0;

    // 0x14073d22b: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4441;

    // 0x14073d23b: mov qword ptr [rbp - 0x128], r15
    *(uint64_t*)0x7fff001fed08 = v4468;

    // 0x14073d2f1: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4542;

    // 0x14073d31e: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v4661;

    // 0x14073d358: mov dword ptr [rbp - 0x150], esi
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x14073d398: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xac59bab113881d1f;

    // 0x14073d3a4: mov dword ptr [rbp - 0x14c], esi
    *(uint32_t*)0x7fff001fece4 = 0x0;

    // 0x14073d3ae: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4896;

    // 0x14073d3b8: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4916;

    // 0x14073d47f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x3b40b3a1c0d04874;

    // 0x14073d486: mov dword ptr [rbp - 0xa8], esi
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x14073d490: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v5165;

    // 0x14073d4a4: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v5051;

    // 0x14073d4d8: mov qword ptr [rbp - 0xf8], r14
    *(uint64_t*)0x7fff001fed38 = v5130;

    // 0x14073d4ee: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xdf87d8af04dfb2bb;

    // 0x14073d4f5: mov dword ptr [rbp - 0xa4], esi
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x14073d4ff: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v5301;

    // 0x14073d542: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x953c76b0e557def2;

    // 0x14073d549: mov qword ptr [rbp - 0x190], rsi
    *(uint64_t*)0x7fff001feca0 = v5393;

    // 0x14073d558: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v5408;

    // 0x14073d57f: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t605;
    *(uint8_t*)0x7fff001fec6e = t606;
    *(uint8_t*)0x7fff001fec6d = t607;
    *(uint8_t*)0x7fff001fec6c = t608;
    *(uint8_t*)0x7fff001fec6b = t609;
    *(uint8_t*)0x7fff001fec6a = t610;
    *(uint8_t*)0x7fff001fec69 = t611;
    *(uint64_t*)0x7fff001fec68 = v5456;

    // 0x14073d5af: mov qword ptr [rbp - 0x160], r9
    *(uint64_t*)0x7fff001fecd0 = v5522;

    // 0x14073d63b: mov qword ptr [rbp - 0xe8], r10
    *(uint64_t*)0x7fff001fed48 = v5662;

    // 0x14073d655: mov qword ptr [rdx + r8], rcx
    *(uint8_t*)0x7fff001ff02f = t612;
    *(uint8_t*)0x7fff001ff02e = t613;
    *(uint8_t*)0x7fff001ff02d = t614;
    *(uint8_t*)0x7fff001ff02c = t615;
    *(uint8_t*)0x7fff001ff02b = t616;
    *(uint8_t*)0x7fff001ff02a = t617;
    *(uint8_t*)0x7fff001ff029 = t618;
    *(uint64_t*)0x7fff001ff028 = v5692;

    // 0x14073d690: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v5765;

    // 0x14073d697: mov qword ptr [rax + rsi], rdx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v5765;

    // 0x14073d6fa: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v5892;

    // 0x14073d756: cmp rsi, rcx
    *(bytes<0>*)<sym> = v5972;

    // 0x14073d759: adc r8d, 0
    *(bytes<0>*)<sym> = t619;

    // 0x14073d75d: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x14073d761: adc r8d, -1
    *(bytes<0>*)<sym> = t620;

    // 0x14073d797: mov ecx, esi
    *(bytes<0>*)<sym> = t621;

    // 0x14073d7c7: mov ecx, esi
    *(bytes<0>*)<sym> = t622;

    // 0x14073d7e5: cmp rdi, rcx
    *(bytes<0>*)<sym> = t623;

    // 0x14073d7ec: mov qword ptr [rbp - 0x180], rsi
    *(uint64_t*)0x7fff001fecb0 = v6194;

    // 0x14073d7f7: mov dword ptr [rbp - 0x148], r14d
    *(uint32_t*)0x7fff001fece8 = t624;

    // 0x14073d822: mov ecx, esi
    *(bytes<0>*)<sym> = t625;

    // 0x14073d831: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t626;
    *(uint8_t*)0x7fff001fed56 = t627;
    *(uint8_t*)0x7fff001fed55 = t628;
    *(uint8_t*)0x7fff001fed54 = t629;
    *(uint8_t*)0x7fff001fed53 = t630;
    *(uint8_t*)0x7fff001fed52 = t631;
    *(uint8_t*)0x7fff001fed51 = t632;
    *(uint64_t*)0x7fff001fed50 = v6159;

    // 0x14073d846: cmp rbx, rcx
    *(bytes<0>*)<sym> = t633;

    // 0x14073d84d: mov qword ptr [rbp - 0x178], rsi
    *(uint64_t*)0x7fff001fecb8 = v6314;

    // 0x14073d857: mov dword ptr [rbp - 0x144], edx
    *(uint8_t*)0x7fff001fecec = t634;
    *(uint32_t*)0x7fff001fecec = t635;

    // 0x14073d881: mov ecx, esi
    *(bytes<0>*)<sym> = t636;

    // 0x14073d88d: and edx, r14d
    *(bytes<0>*)<sym> = t637;

    // 0x14073d892: mov dword ptr [rbp - 0xa0], edx
    *(uint8_t*)0x7fff001fed93 = t638;
    *(uint8_t*)0x7fff001fed92 = t639;
    *(uint8_t*)0x7fff001fed91 = t640;
    *(uint32_t*)0x7fff001fed90 = v6392;

    // 0x14073d8a9: cmp rbx, rcx
    *(bytes<0>*)<sym> = t641;

    // 0x14073d8af: mov qword ptr [rbp - 0x170], rdx
    *(uint64_t*)0x7fff001fecc0 = v6440;

    // 0x14073d8ba: mov edx, edi
    *(bytes<0>*)<sym> = t642;

    // 0x14073d8bc: mov dword ptr [rbp - 0x9c], edi
    *(uint8_t*)0x7fff001fed94 = t643;
    *(uint32_t*)0x7fff001fed94 = t642;

    // 0x14073d8f0: and r10d, edx
    *(bytes<0>*)<sym> = t644;

    // 0x14073d94b: mov dword ptr [rbx + rdx], edi
    *(uint8_t*)0x7fff001fec33 = 0x4e;
    *(uint8_t*)0x7fff001fec32 = 0x3e;
    *(uint8_t*)0x7fff001fec31 = 0xd0;
    *(uint8_t*)0x7fff001fec30 = 0x60;
    *(uint32_t*)0x7fff001fec30 = 0x4e3ed060;

    // 0x14073d9c6: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v6795;

    // 0x14073d9dd: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t645;
    *(uint8_t*)0x7fff001fee26 = t646;
    *(uint8_t*)0x7fff001fee25 = t647;
    *(uint8_t*)0x7fff001fee24 = t648;
    *(uint8_t*)0x7fff001fee23 = t649;
    *(uint8_t*)0x7fff001fee22 = t650;
    *(uint8_t*)0x7fff001fee21 = t651;
    *(uint64_t*)0x7fff001fee20 = v6824;

    // 0x14073da51: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v6949;

    // 0x14073da8a: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v7030;

    // 0x14073db22: mov ecx, r10d
    *(bytes<0>*)<sym> = t652;

    // 0x14073db34: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t653;
    *(uint8_t*)0x7fff001fed6e = t654;
    *(uint8_t*)0x7fff001fed6d = t655;
    *(uint8_t*)0x7fff001fed6c = t656;
    *(uint8_t*)0x7fff001fed6b = t657;
    *(uint8_t*)0x7fff001fed6a = t658;
    *(uint8_t*)0x7fff001fed69 = t659;
    *(uint64_t*)0x7fff001fed68 = v7205;

    // 0x14073db62: mov qword ptr [rbp - 0xe8], rbx
    *(uint64_t*)0x7fff001fed48 = v7235;

    // 0x14073db76: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v6927;

    // 0x14073db84: mov qword ptr [rbp - 0x1c0], r11
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v7284;

    // 0x14073dba6: mov ecx, r10d
    *(bytes<0>*)<sym> = t652;

    // 0x14073dbac: mov ecx, esi
    *(bytes<0>*)<sym> = t660;

    // 0x14073dbd7: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7383;

    // 0x14073dbe3: and ecx, r15d
    *(bytes<0>*)<sym> = t661;

    // 0x14073dbe6: mov r10d, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t642;

    // 0x14073dbed: and ecx, r10d
    *(bytes<0>*)<sym> = t662;

    // 0x14073dbf2: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v7426;

    // 0x14073dc12: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t663;
    *(uint8_t*)0x7fff001fed46 = t664;
    *(uint8_t*)0x7fff001fed45 = t665;
    *(uint8_t*)0x7fff001fed44 = t666;
    *(uint8_t*)0x7fff001fed43 = t667;
    *(uint8_t*)0x7fff001fed42 = t668;
    *(uint8_t*)0x7fff001fed41 = t669;
    *(uint64_t*)0x7fff001fed40 = v7476;

    // 0x14073dc1b: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v7491;

    // 0x14073dc2c: mov qword ptr [rbp - 0x1b8], r15
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v7446;

    // 0x14073dc47: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v7556;

    // 0x14073dc97: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v7648;

    // 0x14073dd11: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t670;
    *(uint8_t*)0x7fff001fee26 = t671;
    *(uint8_t*)0x7fff001fee25 = t672;
    *(uint8_t*)0x7fff001fee24 = t673;
    *(uint8_t*)0x7fff001fee23 = t674;
    *(uint8_t*)0x7fff001fee22 = t675;
    *(uint8_t*)0x7fff001fee21 = t676;
    *(uint64_t*)0x7fff001fee20 = v7782;

    // 0x14073dd36: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v7807;

    // 0x14073dd40: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v7824;

    // 0x14073dd67: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v7888;

    // 0x14073dd78: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2d7ab7051dcf34e5;

    // 0x14073ddc3: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x499265000146a484;

    // 0x14073de11: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0xcb9f13e3ebf71078;

    // 0x14073de2e: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v8111;

    // 0x14073de6d: mov qword ptr [rbp - 0xe0], r10
    *(uint64_t*)0x7fff001fed50 = v8186;

    // 0x14073dece: mov ecx, esi
    *(bytes<0>*)<sym> = t677;

    // 0x14073def9: mov ecx, esi
    *(bytes<0>*)<sym> = t678;

    // 0x14073df16: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v8396;

    // 0x14073df1e: mov qword ptr [rbp - 0x1a8], r14
    *(uint8_t*)0x7fff001fec8f = 0xf6;
    *(uint8_t*)0x7fff001fec8e = 0x7e;
    *(uint8_t*)0x7fff001fec8d = 0x9;
    *(uint8_t*)0x7fff001fec8c = 0x22;
    *(uint8_t*)0x7fff001fec8b = 0x51;
    *(uint8_t*)0x7fff001fec8a = 0xe4;
    *(uint8_t*)0x7fff001fec89 = 0xe4;
    *(uint64_t*)0x7fff001fec88 = v8409;

    // 0x14073df32: cmp r15, rcx
    *(bytes<0>*)<sym> = t679;

    // 0x14073df44: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v8445;

    // 0x14073df75: mov ecx, esi
    *(bytes<0>*)<sym> = t680;

    // 0x14073df92: mov qword ptr [rcx + rsi], r8
    *(uint8_t*)0x7fff001ff00f = t681;
    *(uint8_t*)0x7fff001ff00e = t682;
    *(uint8_t*)0x7fff001ff00d = t683;
    *(uint8_t*)0x7fff001ff00c = t684;
    *(uint8_t*)0x7fff001ff00b = t685;
    *(uint8_t*)0x7fff001ff00a = t686;
    *(uint8_t*)0x7fff001ff009 = t687;
    *(uint64_t*)0x7fff001ff008 = v8511;

    // 0x14073dfad: cmp r15, rcx
    *(bytes<0>*)<sym> = t688;

    // 0x14073dfb4: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v8559;

    // 0x14073dfde: mov ecx, esi
    *(bytes<0>*)<sym> = t689;

    // 0x14073e006: cmp r15, rcx
    *(bytes<0>*)<sym> = t690;

    // 0x14073e00d: mov r8d, esi
    *(bytes<0>*)<sym> = t691;

    // 0x14073e010: mov dword ptr [rbp - 0xc8], esi
    *(uint32_t*)0x7fff001fed68 = t691;

    // 0x14073e03c: mov ecx, esi
    *(bytes<0>*)<sym> = t692;

    // 0x14073e04b: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t693;
    *(uint8_t*)0x7fff001fed66 = t694;
    *(uint8_t*)0x7fff001fed65 = t695;
    *(uint8_t*)0x7fff001fed64 = t696;
    *(uint8_t*)0x7fff001fed63 = t697;
    *(uint8_t*)0x7fff001fed62 = t698;
    *(uint8_t*)0x7fff001fed61 = t699;
    *(uint64_t*)0x7fff001fed60 = v8738;

    // 0x14073e0b8: movzx edx, r12b
    *(bytes<0>*)<sym> = t700;
    *(bytes<0>*)<sym> = t701;

    // 0x14073e0bc: mov dword ptr [rbp - 0x38], edx
    *(uint8_t*)0x7fff001fedfb = t702;
    *(uint8_t*)0x7fff001fedfa = t703;
    *(uint8_t*)0x7fff001fedf9 = t704;
    *(uint32_t*)0x7fff001fedf8 = v8897;

    // 0x14073e0bf: and edx, r8d
    *(bytes<0>*)<sym> = t705;

    // 0x14073e0c2: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t706;
    *(uint8_t*)0x7fff001fee26 = t707;
    *(uint8_t*)0x7fff001fee25 = t708;
    *(uint8_t*)0x7fff001fee24 = t709;
    *(uint8_t*)0x7fff001fee23 = t710;
    *(uint8_t*)0x7fff001fee22 = t711;
    *(uint8_t*)0x7fff001fee21 = t712;
    *(uint64_t*)0x7fff001fee20 = v8908;

    // 0x14073e0cd: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t713;
    *(uint8_t*)0x7fff001fedde = t714;
    *(uint8_t*)0x7fff001feddd = t715;
    *(uint8_t*)0x7fff001feddc = t716;
    *(uint8_t*)0x7fff001feddb = t717;
    *(uint8_t*)0x7fff001fedda = t718;
    *(uint8_t*)0x7fff001fedd9 = t719;
    *(uint64_t*)0x7fff001fedd8 = v8930;

    // 0x14073e0fb: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v8963;

    // 0x14073e1e9: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t720;
    *(uint8_t*)0x7fff001fee46 = t721;
    *(uint8_t*)0x7fff001fee45 = t722;
    *(uint8_t*)0x7fff001fee44 = t723;
    *(uint8_t*)0x7fff001fee43 = t724;
    *(uint8_t*)0x7fff001fee42 = t725;
    *(uint8_t*)0x7fff001fee41 = t726;
    *(uint64_t*)0x7fff001fee40 = v9286;

    // 0x14073e1ed: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t727;
    *(uint8_t*)0x7fff001fee4e = t728;
    *(uint8_t*)0x7fff001fee4d = t729;
    *(uint8_t*)0x7fff001fee4c = t730;
    *(uint8_t*)0x7fff001fee4b = t731;
    *(uint8_t*)0x7fff001fee4a = t732;
    *(uint8_t*)0x7fff001fee49 = t733;
    *(uint64_t*)0x7fff001fee48 = v9276;

    // 0x14073e214: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v9334;

    // 0x14073e284: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t734;
    *(uint8_t*)0x7fff001fed26 = t735;
    *(uint8_t*)0x7fff001fed25 = t736;
    *(uint8_t*)0x7fff001fed24 = t737;
    *(uint8_t*)0x7fff001fed23 = t738;
    *(uint8_t*)0x7fff001fed22 = t739;
    *(uint8_t*)0x7fff001fed21 = t740;
    *(uint64_t*)0x7fff001fed20 = v9476;

    // 0x14073e2c9: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t741;
    *(uint8_t*)0x7fff001fee76 = t742;
    *(uint8_t*)0x7fff001fee75 = t743;
    *(uint8_t*)0x7fff001fee74 = t744;
    *(uint8_t*)0x7fff001fee73 = t745;
    *(uint8_t*)0x7fff001fee72 = t746;
    *(uint8_t*)0x7fff001fee71 = t747;
    *(uint64_t*)0x7fff001fee70 = v9596;

    // 0x14073e374: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t748;
    *(uint8_t*)0x7fff001feece = t749;
    *(uint8_t*)0x7fff001feecd = t750;
    *(uint8_t*)0x7fff001feecc = t751;
    *(uint8_t*)0x7fff001feecb = t752;
    *(uint8_t*)0x7fff001feeca = t753;
    *(uint8_t*)0x7fff001feec9 = t754;
    *(uint64_t*)0x7fff001feec8 = v9839;

    // 0x14073e3a8: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v9887;

    // 0x14073e3f3: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t755;
    *(uint8_t*)0x7fff001fed2e = t756;
    *(uint8_t*)0x7fff001fed2d = t757;
    *(uint8_t*)0x7fff001fed2c = t758;
    *(uint8_t*)0x7fff001fed2b = t759;
    *(uint8_t*)0x7fff001fed2a = t760;
    *(uint8_t*)0x7fff001fed29 = t761;
    *(uint64_t*)0x7fff001fed28 = v9959;

    // 0x14073e407: mov qword ptr [rbp - 0x118], r11
    *(uint64_t*)0x7fff001fed18 = v9951;

    // 0x14073e412: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v9989;

    // 0x14073e423: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t762;
    *(uint8_t*)0x7fff001fed16 = t763;
    *(uint8_t*)0x7fff001fed15 = t764;
    *(uint8_t*)0x7fff001fed14 = t765;
    *(uint8_t*)0x7fff001fed13 = t766;
    *(uint8_t*)0x7fff001fed12 = t767;
    *(uint8_t*)0x7fff001fed11 = t768;
    *(uint64_t*)0x7fff001fed10 = v10014;

    // 0x14073e454: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t769;
    *(uint8_t*)0x7fff001fef2e = t770;
    *(uint8_t*)0x7fff001fef2d = t771;
    *(uint8_t*)0x7fff001fef2c = t772;
    *(uint8_t*)0x7fff001fef2b = t773;
    *(uint8_t*)0x7fff001fef2a = t774;
    *(uint8_t*)0x7fff001fef29 = t775;
    *(uint64_t*)0x7fff001fef28 = v10093;

    // 0x14073e4c2: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v10174;

    // 0x14073e4de: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v10201;

    // 0x14073e583: mov qword ptr [rbx + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v10478;

    // 0x14073e5f2: mov qword ptr [rbx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t776;
    *(uint8_t*)0x7fff001fef96 = t777;
    *(uint8_t*)0x7fff001fef95 = t778;
    *(uint8_t*)0x7fff001fef94 = t779;
    *(uint8_t*)0x7fff001fef93 = t780;
    *(uint8_t*)0x7fff001fef92 = t781;
    *(uint8_t*)0x7fff001fef91 = t782;
    *(uint64_t*)0x7fff001fef90 = v10599;

    // 0x14073e639: mov qword ptr [rbx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t783;
    *(uint8_t*)0x7fff001fef9e = t784;
    *(uint8_t*)0x7fff001fef9d = t785;
    *(uint8_t*)0x7fff001fef9c = t786;
    *(uint8_t*)0x7fff001fef9b = t787;
    *(uint8_t*)0x7fff001fef9a = t788;
    *(uint8_t*)0x7fff001fef99 = t789;
    *(uint64_t*)0x7fff001fef98 = v10684;

    // 0x14073e691: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v10760;

    // 0x14073e698: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v10775;

    // 0x14073e6ad: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v10804;

    // 0x14073e734: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t790;
    *(uint8_t*)0x7fff001fefb6 = t791;
    *(uint8_t*)0x7fff001fefb5 = t792;
    *(uint8_t*)0x7fff001fefb4 = t793;
    *(uint8_t*)0x7fff001fefb3 = t794;
    *(uint8_t*)0x7fff001fefb2 = t795;
    *(uint8_t*)0x7fff001fefb1 = t796;
    *(uint64_t*)0x7fff001fefb0 = v11037;

    // 0x14073e7c3: mov ebx, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t642;

    // 0x14073e7da: mov eax, dword ptr [rbp - 0x148]
    *(bytes<0>*)<sym> = t624;

    // 0x14073e7fa: lea eax, [r8 + r13]
    *(bytes<0>*)<sym> = t797;

    // 0x14073e82f: mov edi, r11d
    *(bytes<0>*)<sym> = t798;

    // 0x14073e84d: add r8d, eax
    *(bytes<0>*)<sym> = t799;

    // 0x14073e86a: mov edx, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t691;

    // 0x14073e877: mov dword ptr [rbp - 0x38], r10d
    *(uint8_t*)0x7fff001fedfb = t702;
    *(uint8_t*)0x7fff001fedfa = t703;
    *(uint8_t*)0x7fff001fedf9 = t704;
    *(uint32_t*)0x7fff001fedf8 = t800;

    // 0x14073e884: movzx r10d, dl
    *(bytes<0>*)<sym> = t801;
    *(bytes<0>*)<sym> = t802;

    // 0x14073e88f: and r12d, r10d
    *(bytes<0>*)<sym> = t803;

    // 0x14073e937: mov eax, r8d
    *(bytes<0>*)<sym> = t804;

    // 0x14073e95f: mov byte ptr [r9 + 0x19f], al
    *(uint8_t*)0x7fff001fefdf = t805;
    *(uint8_t*)0x7fff001fefdf = t805;

    // 0x14073e966: mov dword ptr [r9 + 0x199], ecx
    *(uint8_t*)0x7fff001fefdc = t806;
    *(uint8_t*)0x7fff001fefdb = t807;
    *(uint8_t*)0x7fff001fefda = t808;
    *(uint8_t*)0x7fff001fefd9 = t809;
    *(uint32_t*)0x7fff001fefd9 = t810;

    // 0x14073e971: mov word ptr [r9 + 0x19d], cx
    *(uint8_t*)0x7fff001fefde = t811;
    *(uint8_t*)0x7fff001fefdd = t812;
    *(uint16_t*)0x7fff001fefdd = t813;

    // 0x14073e9b1: mov dword ptr [rbp - 0x30], edx
    *(uint32_t*)0x7fff001fee00 = 0x835d5fea;

    // 0x14073ea51: mov dword ptr [r9 + 0x1a1], r10d
    *(uint32_t*)0x7fff001fefe1 = 0x59c1f41f;

    // 0x14073ea5c: mov word ptr [r9 + 0x1a5], r10w
    *(uint16_t*)0x7fff001fefe5 = 0x2428;

    // 0x14073ea89: mov dword ptr [r9 + 0x1a9], edi
    *(uint32_t*)0x7fff001fefe9 = 0x37af4a7;

    // 0x14073ea94: mov word ptr [r9 + 0x1ad], di
    *(uint16_t*)0x7fff001fefed = 0xc8e4;

    // 0x1403e06ed: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x6;
    *(uint64_t*)0x7fff001feff8 = 0x1403e06f1;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t814;
    *(uint8_t*)0x7fff001fee3e = t815;
    *(uint8_t*)0x7fff001fee3d = t816;
    *(uint8_t*)0x7fff001fee3c = t817;
    *(uint8_t*)0x7fff001fee3b = t818;
    *(uint8_t*)0x7fff001fee3a = t819;
    *(uint8_t*)0x7fff001fee39 = t820;
    *(uint64_t*)0x7fff001fee38 = v12382;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t821;
    *(uint8_t*)0x7fff001fee66 = t822;
    *(uint8_t*)0x7fff001fee65 = t823;
    *(uint8_t*)0x7fff001fee64 = t824;
    *(uint8_t*)0x7fff001fee63 = t825;
    *(uint8_t*)0x7fff001fee62 = t826;
    *(uint8_t*)0x7fff001fee61 = t827;
    *(uint64_t*)0x7fff001fee60 = v12388;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v12392;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t828;
    *(uint8_t*)0x7fff001fee86 = t829;
    *(uint8_t*)0x7fff001fee85 = t830;
    *(uint8_t*)0x7fff001fee84 = t831;
    *(uint8_t*)0x7fff001fee83 = t832;
    *(uint8_t*)0x7fff001fee82 = t833;
    *(uint8_t*)0x7fff001fee81 = t834;
    *(uint64_t*)0x7fff001fee80 = v12394;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t835;
    *(uint8_t*)0x7fff001feebe = t836;
    *(uint8_t*)0x7fff001feebd = t837;
    *(uint8_t*)0x7fff001feebc = t838;
    *(uint8_t*)0x7fff001feebb = t839;
    *(uint8_t*)0x7fff001feeba = t840;
    *(uint8_t*)0x7fff001feeb9 = t841;
    *(uint64_t*)0x7fff001feeb8 = v12402;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v12414;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v12668;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v12682;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v12716;

    // 0x14038d314: movups xmmword ptr [rsp + 0xb0], xmm7
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v12729;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t842;
    *(uint8_t*)0x7fff001fee1e = t843;
    *(uint8_t*)0x7fff001fee1d = t844;
    *(uint8_t*)0x7fff001fee1c = t845;
    *(uint8_t*)0x7fff001fee1b = t846;
    *(uint8_t*)0x7fff001fee1a = t847;
    *(uint8_t*)0x7fff001fee19 = t848;
    *(uint64_t*)0x7fff001fee18 = v12432;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v12791;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t849;
    *(uint8_t*)0x7fff001fef1e = t850;
    *(uint8_t*)0x7fff001fef1d = t851;
    *(uint8_t*)0x7fff001fef1c = t852;
    *(uint8_t*)0x7fff001fef1b = t853;
    *(uint8_t*)0x7fff001fef1a = t854;
    *(uint8_t*)0x7fff001fef19 = t855;
    *(uint64_t*)0x7fff001fef18 = v12412;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v12807;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t856;
    *(uint8_t*)0x7fff001fef2e = t857;
    *(uint8_t*)0x7fff001fef2d = t858;
    *(uint8_t*)0x7fff001fef2c = t859;
    *(uint8_t*)0x7fff001fef2b = t860;
    *(uint8_t*)0x7fff001fef2a = t861;
    *(uint8_t*)0x7fff001fef29 = t862;
    *(uint64_t*)0x7fff001fef28 = v12416;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t863;
    *(uint8_t*)0x7fff001fef36 = t864;
    *(uint8_t*)0x7fff001fef35 = t865;
    *(uint8_t*)0x7fff001fef34 = t866;
    *(uint8_t*)0x7fff001fef33 = t867;
    *(uint8_t*)0x7fff001fef32 = t868;
    *(uint8_t*)0x7fff001fef31 = t869;
    *(uint64_t*)0x7fff001fef30 = v12418;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v12420;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t870;
    *(uint8_t*)0x7fff001fef56 = t871;
    *(uint8_t*)0x7fff001fef55 = t872;
    *(uint8_t*)0x7fff001fef54 = t873;
    *(uint8_t*)0x7fff001fef53 = t874;
    *(uint8_t*)0x7fff001fef52 = t875;
    *(uint8_t*)0x7fff001fef51 = t876;
    *(uint64_t*)0x7fff001fef50 = v12424;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v12426;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t877;
    *(uint8_t*)0x7fff001fef86 = t878;
    *(uint8_t*)0x7fff001fef85 = t879;
    *(uint8_t*)0x7fff001fef84 = t880;
    *(uint8_t*)0x7fff001fef83 = t881;
    *(uint8_t*)0x7fff001fef82 = t882;
    *(uint8_t*)0x7fff001fef81 = t883;
    *(uint64_t*)0x7fff001fef80 = v12804;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t884;
    *(uint8_t*)0x7fff001fef8e = t885;
    *(uint8_t*)0x7fff001fef8d = t886;
    *(uint8_t*)0x7fff001fef8c = t887;
    *(uint8_t*)0x7fff001fef8b = t888;
    *(uint8_t*)0x7fff001fef8a = t889;
    *(uint8_t*)0x7fff001fef89 = t890;
    *(uint64_t*)0x7fff001fef88 = v12434;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t891;
    *(uint8_t*)0x7fff001fefa6 = t892;
    *(uint8_t*)0x7fff001fefa5 = t893;
    *(uint8_t*)0x7fff001fefa4 = t894;
    *(uint8_t*)0x7fff001fefa3 = t895;
    *(uint8_t*)0x7fff001fefa2 = t896;
    *(uint8_t*)0x7fff001fefa1 = t897;
    *(uint64_t*)0x7fff001fefa0 = v12438;

    // 0x1425b5e8c: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v13107;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v13129;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t898;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = v12495;
    *(uint8_t*)0x7fff001fed3e = v12496;
    *(uint8_t*)0x7fff001fed3d = v12497;
    *(uint8_t*)0x7fff001fed3c = v12498;
    *(uint8_t*)0x7fff001fed3b = v12499;
    *(uint8_t*)0x7fff001fed3a = v12500;
    *(uint8_t*)0x7fff001fed39 = v12501;
    *(uint8_t*)0x7fff001fed37 = v12476;
    *(uint8_t*)0x7fff001fed36 = v12477;
    *(uint8_t*)0x7fff001fed35 = v12478;
    *(uint8_t*)0x7fff001fed34 = v12479;
    *(uint8_t*)0x7fff001fed33 = v12480;
    *(uint8_t*)0x7fff001fed32 = v12481;
    *(uint8_t*)0x7fff001fed31 = v12482;
    *(uint128_t*)0x7fff001fed30 = v13162;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t899;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = v12525;
    *(uint8_t*)0x7fff001fed5e = v12526;
    *(uint8_t*)0x7fff001fed5d = v12527;
    *(uint8_t*)0x7fff001fed5c = v12528;
    *(uint8_t*)0x7fff001fed5b = v12529;
    *(uint8_t*)0x7fff001fed5a = v12530;
    *(uint8_t*)0x7fff001fed59 = v12531;
    *(uint8_t*)0x7fff001fed57 = v12506;
    *(uint8_t*)0x7fff001fed56 = v12507;
    *(uint8_t*)0x7fff001fed55 = v12508;
    *(uint8_t*)0x7fff001fed54 = v12509;
    *(uint8_t*)0x7fff001fed53 = v12510;
    *(uint8_t*)0x7fff001fed52 = v12511;
    *(uint8_t*)0x7fff001fed51 = v12512;
    *(uint128_t*)0x7fff001fed50 = v13239;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t900;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v12566;
    *(uint8_t*)0x7fff001fed7e = v12567;
    *(uint8_t*)0x7fff001fed7d = v12568;
    *(uint8_t*)0x7fff001fed7c = v12569;
    *(uint8_t*)0x7fff001fed7b = v12570;
    *(uint8_t*)0x7fff001fed7a = v12571;
    *(uint8_t*)0x7fff001fed79 = v12572;
    *(uint8_t*)0x7fff001fed77 = v12555;
    *(uint8_t*)0x7fff001fed76 = v12556;
    *(uint8_t*)0x7fff001fed75 = v12557;
    *(uint8_t*)0x7fff001fed74 = v12558;
    *(uint8_t*)0x7fff001fed73 = v12559;
    *(uint8_t*)0x7fff001fed72 = v12560;
    *(uint8_t*)0x7fff001fed71 = v12561;
    *(uint128_t*)0x7fff001fed70 = v13316;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t901;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = v12672;
    *(uint8_t*)0x7fff001fedbe = v12673;
    *(uint8_t*)0x7fff001fedbd = v12674;
    *(uint8_t*)0x7fff001fedbc = v12675;
    *(uint8_t*)0x7fff001fedbb = v12676;
    *(uint8_t*)0x7fff001fedba = v12677;
    *(uint8_t*)0x7fff001fedb9 = v12678;
    *(uint8_t*)0x7fff001fedb7 = v12634;
    *(uint8_t*)0x7fff001fedb6 = v12635;
    *(uint8_t*)0x7fff001fedb5 = v12636;
    *(uint8_t*)0x7fff001fedb4 = v12637;
    *(uint8_t*)0x7fff001fedb3 = v12638;
    *(uint8_t*)0x7fff001fedb2 = v12639;
    *(uint8_t*)0x7fff001fedb1 = v12640;
    *(uint128_t*)0x7fff001fedb0 = v13469;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedc0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedd0 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fede0 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t902;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v12862;
    *(uint8_t*)0x7fff001fee1e = v12863;
    *(uint8_t*)0x7fff001fee1d = v12864;
    *(uint8_t*)0x7fff001fee1c = v12865;
    *(uint8_t*)0x7fff001fee1b = v12866;
    *(uint8_t*)0x7fff001fee1a = v12867;
    *(uint8_t*)0x7fff001fee19 = v12868;
    *(uint8_t*)0x7fff001fee17 = v12851;
    *(uint8_t*)0x7fff001fee16 = v12852;
    *(uint8_t*)0x7fff001fee15 = v12853;
    *(uint8_t*)0x7fff001fee14 = v12854;
    *(uint8_t*)0x7fff001fee13 = v12855;
    *(uint8_t*)0x7fff001fee12 = v12856;
    *(uint8_t*)0x7fff001fee11 = v12857;
    *(uint128_t*)0x7fff001fee10 = v13698;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t903;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = v12884;
    *(uint8_t*)0x7fff001fee2e = v12885;
    *(uint8_t*)0x7fff001fee2d = v12886;
    *(uint8_t*)0x7fff001fee2c = v12887;
    *(uint8_t*)0x7fff001fee2b = v12888;
    *(uint8_t*)0x7fff001fee2a = v12889;
    *(uint8_t*)0x7fff001fee29 = v12890;
    *(uint8_t*)0x7fff001fee27 = v12873;
    *(uint8_t*)0x7fff001fee26 = v12874;
    *(uint8_t*)0x7fff001fee25 = v12875;
    *(uint8_t*)0x7fff001fee24 = v12876;
    *(uint8_t*)0x7fff001fee23 = v12877;
    *(uint8_t*)0x7fff001fee22 = v12878;
    *(uint8_t*)0x7fff001fee21 = v12879;
    *(uint128_t*)0x7fff001fee20 = v13737;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t904;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = v12925;
    *(uint8_t*)0x7fff001fee4e = v12926;
    *(uint8_t*)0x7fff001fee4d = v12927;
    *(uint8_t*)0x7fff001fee4c = v12928;
    *(uint8_t*)0x7fff001fee4b = v12929;
    *(uint8_t*)0x7fff001fee4a = v12930;
    *(uint8_t*)0x7fff001fee49 = v12931;
    *(uint8_t*)0x7fff001fee47 = v12906;
    *(uint8_t*)0x7fff001fee46 = v12907;
    *(uint8_t*)0x7fff001fee45 = v12908;
    *(uint8_t*)0x7fff001fee44 = v12909;
    *(uint8_t*)0x7fff001fee43 = v12910;
    *(uint8_t*)0x7fff001fee42 = v12911;
    *(uint8_t*)0x7fff001fee41 = v12912;
    *(uint128_t*)0x7fff001fee40 = v13814;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t905;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = v12985;
    *(uint8_t*)0x7fff001fee7e = v12986;
    *(uint8_t*)0x7fff001fee7d = v12987;
    *(uint8_t*)0x7fff001fee7c = v12988;
    *(uint8_t*)0x7fff001fee7b = v12989;
    *(uint8_t*)0x7fff001fee7a = v12990;
    *(uint8_t*)0x7fff001fee79 = v12991;
    *(uint8_t*)0x7fff001fee77 = v12966;
    *(uint8_t*)0x7fff001fee76 = v12967;
    *(uint8_t*)0x7fff001fee75 = v12968;
    *(uint8_t*)0x7fff001fee74 = v12969;
    *(uint8_t*)0x7fff001fee73 = v12970;
    *(uint8_t*)0x7fff001fee72 = v12971;
    *(uint8_t*)0x7fff001fee71 = v12972;
    *(uint128_t*)0x7fff001fee70 = v13929;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t906;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = v13015;
    *(uint8_t*)0x7fff001fee8e = v13016;
    *(uint8_t*)0x7fff001fee8d = v13017;
    *(uint8_t*)0x7fff001fee8c = v13018;
    *(uint8_t*)0x7fff001fee8b = v13019;
    *(uint8_t*)0x7fff001fee8a = v13020;
    *(uint8_t*)0x7fff001fee89 = v13021;
    *(uint8_t*)0x7fff001fee87 = v12996;
    *(uint8_t*)0x7fff001fee86 = v12997;
    *(uint8_t*)0x7fff001fee85 = v12998;
    *(uint8_t*)0x7fff001fee84 = v12999;
    *(uint8_t*)0x7fff001fee83 = v13000;
    *(uint8_t*)0x7fff001fee82 = v13001;
    *(uint8_t*)0x7fff001fee81 = v13002;
    *(uint128_t*)0x7fff001fee80 = v13968;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t907;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v13026;
    *(uint8_t*)0x7fff001fee9e = v13027;
    *(uint8_t*)0x7fff001fee9d = v13028;
    *(uint8_t*)0x7fff001fee9c = v13029;
    *(uint8_t*)0x7fff001fee9b = v13030;
    *(uint8_t*)0x7fff001fee9a = v13031;
    *(uint8_t*)0x7fff001fee99 = v13032;
    *(uint8_t*)0x7fff001fee97 = v13007;
    *(uint8_t*)0x7fff001fee96 = v13008;
    *(uint8_t*)0x7fff001fee95 = v13009;
    *(uint8_t*)0x7fff001fee94 = v13010;
    *(uint8_t*)0x7fff001fee93 = v13011;
    *(uint8_t*)0x7fff001fee92 = v13012;
    *(uint8_t*)0x7fff001fee91 = v13013;
    *(uint128_t*)0x7fff001fee90 = v14007;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219c928: push rbp
    *(uint8_t*)0x7fff001fed27 = t870;
    *(uint8_t*)0x7fff001fed26 = t871;
    *(uint8_t*)0x7fff001fed25 = t872;
    *(uint8_t*)0x7fff001fed24 = t873;
    *(uint8_t*)0x7fff001fed23 = t874;
    *(uint8_t*)0x7fff001fed22 = t875;
    *(uint8_t*)0x7fff001fed21 = t876;
    *(uint64_t*)0x7fff001fed20 = v12424;

    // 0x14219c98c: mov qword ptr [rcx - 8], r14
    *(uint8_t*)0x7fff001feff7 = t908;
    *(uint8_t*)0x7fff001feff6 = t909;
    *(uint8_t*)0x7fff001feff5 = t910;
    *(uint8_t*)0x7fff001feff4 = t911;
    *(uint8_t*)0x7fff001feff3 = t912;
    *(uint8_t*)0x7fff001feff2 = t913;
    *(uint8_t*)0x7fff001feff1 = t914;
    *(uint64_t*)0x7fff001feff0 = v14173;

    // 0x14219c990: mov qword ptr [rcx - 0x10], rbx
    *(uint8_t*)0x7fff001fefef = t915;
    *(uint8_t*)0x7fff001fefee = t916;
    *(uint8_t*)0x7fff001fefed = t917;
    *(uint8_t*)0x7fff001fefec = t918;
    *(uint8_t*)0x7fff001fefeb = t919;
    *(uint8_t*)0x7fff001fefea = t920;
    *(uint8_t*)0x7fff001fefe9 = t921;
    *(uint64_t*)0x7fff001fefe8 = v14171;

    // 0x14219c994: mov qword ptr [rcx - 0x18], r9
    *(uint8_t*)0x7fff001fefe7 = t922;
    *(uint8_t*)0x7fff001fefe6 = t923;
    *(uint8_t*)0x7fff001fefe5 = t924;
    *(uint8_t*)0x7fff001fefe4 = t925;
    *(uint8_t*)0x7fff001fefe3 = t926;
    *(uint8_t*)0x7fff001fefe2 = t927;
    *(uint8_t*)0x7fff001fefe1 = t928;
    *(uint64_t*)0x7fff001fefe0 = v14159;

    // 0x14219c998: mov qword ptr [rcx - 0x20], r11
    *(uint8_t*)0x7fff001fefdf = t929;
    *(uint8_t*)0x7fff001fefde = t930;
    *(uint8_t*)0x7fff001fefdd = t931;
    *(uint8_t*)0x7fff001fefdc = t932;
    *(uint8_t*)0x7fff001fefdb = t933;
    *(uint8_t*)0x7fff001fefda = t934;
    *(uint8_t*)0x7fff001fefd9 = t935;
    *(uint64_t*)0x7fff001fefd8 = v14169;

    // 0x14219c99c: mov qword ptr [rcx - 0x28], r8
    *(uint64_t*)0x7fff001fefd0 = v14157;

    // 0x14219c9a0: mov qword ptr [rcx - 0x30], r10
    *(uint8_t*)0x7fff001fefcf = t936;
    *(uint8_t*)0x7fff001fefce = t937;
    *(uint8_t*)0x7fff001fefcd = t938;
    *(uint8_t*)0x7fff001fefcc = t939;
    *(uint8_t*)0x7fff001fefcb = t940;
    *(uint8_t*)0x7fff001fefca = t941;
    *(uint8_t*)0x7fff001fefc9 = t942;
    *(uint64_t*)0x7fff001fefc8 = v14161;

    // 0x14219c9a4: mov qword ptr [rcx - 0x38], r13
    *(uint8_t*)0x7fff001fefc7 = t943;
    *(uint8_t*)0x7fff001fefc6 = t944;
    *(uint8_t*)0x7fff001fefc5 = t945;
    *(uint8_t*)0x7fff001fefc4 = t946;
    *(uint8_t*)0x7fff001fefc3 = t947;
    *(uint8_t*)0x7fff001fefc2 = t948;
    *(uint8_t*)0x7fff001fefc1 = t949;
    *(uint64_t*)0x7fff001fefc0 = v14177;

    // 0x14219c9a8: mov qword ptr [rcx - 0x40], r15
    *(uint8_t*)0x7fff001fefbf = t950;
    *(uint8_t*)0x7fff001fefbe = t951;
    *(uint8_t*)0x7fff001fefbd = t952;
    *(uint8_t*)0x7fff001fefbc = t953;
    *(uint8_t*)0x7fff001fefbb = t954;
    *(uint8_t*)0x7fff001fefba = t955;
    *(uint8_t*)0x7fff001fefb9 = t956;
    *(uint64_t*)0x7fff001fefb8 = v14175;

    // 0x14219c9ac: mov qword ptr [rcx - 0x90], rbp
    *(uint8_t*)0x7fff001fef6f = t957;
    *(uint8_t*)0x7fff001fef6e = t958;
    *(uint8_t*)0x7fff001fef6d = t959;
    *(uint8_t*)0x7fff001fef6c = t960;
    *(uint8_t*)0x7fff001fef6b = t961;
    *(uint8_t*)0x7fff001fef6a = t962;
    *(uint8_t*)0x7fff001fef69 = t963;
    *(uint64_t*)0x7fff001fef68 = v14179;

    // 0x14219c9b3: mov qword ptr [rcx - 0x58], rsi
    *(uint8_t*)0x7fff001fefa7 = t964;
    *(uint8_t*)0x7fff001fefa6 = t965;
    *(uint8_t*)0x7fff001fefa5 = t966;
    *(uint8_t*)0x7fff001fefa4 = t967;
    *(uint8_t*)0x7fff001fefa3 = t968;
    *(uint8_t*)0x7fff001fefa2 = t969;
    *(uint8_t*)0x7fff001fefa1 = t970;
    *(uint64_t*)0x7fff001fefa0 = v14153;

    // 0x14219c9c2: mov qword ptr [rcx - 0x98], rsi
    *(uint8_t*)0x7fff001fef67 = t971;
    *(uint8_t*)0x7fff001fef66 = t972;
    *(uint8_t*)0x7fff001fef65 = t973;
    *(uint8_t*)0x7fff001fef64 = t974;
    *(uint8_t*)0x7fff001fef63 = t975;
    *(uint8_t*)0x7fff001fef62 = t976;
    *(uint8_t*)0x7fff001fef61 = t977;
    *(uint64_t*)0x7fff001fef60 = v14300;

    // 0x14219c9db: mov qword ptr [rax + 0x373f55], rsi
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v14318;

    // 0x14219c9e2: mov word ptr [rcx - 0x4a], 0
    *(uint16_t*)0x7fff001fefae = 0x0;

    // 0x14219c9f5: mov qword ptr [rcx - 0xa8], rsi
    *(uint8_t*)0x7fff001fef57 = t978;
    *(uint8_t*)0x7fff001fef56 = t979;
    *(uint8_t*)0x7fff001fef55 = t980;
    *(uint8_t*)0x7fff001fef54 = t981;
    *(uint8_t*)0x7fff001fef53 = t982;
    *(uint8_t*)0x7fff001fef52 = t983;
    *(uint8_t*)0x7fff001fef51 = t984;
    *(uint64_t*)0x7fff001fef50 = v14349;

    // 0x14219ca09: mov qword ptr [r12 + 0x40], rsi
    *(uint8_t*)0x7fff001fed77 = t985;
    *(uint8_t*)0x7fff001fed76 = t986;
    *(uint8_t*)0x7fff001fed75 = t987;
    *(uint8_t*)0x7fff001fed74 = t988;
    *(uint8_t*)0x7fff001fed73 = t989;
    *(uint8_t*)0x7fff001fed72 = t990;
    *(uint8_t*)0x7fff001fed71 = t991;
    *(uint64_t*)0x7fff001fed70 = v14369;

    // 0x14219ca15: mov qword ptr [r12 + 0xa0], rsi
    *(uint64_t*)0x7fff001fedd0 = v14387;

    // 0x14219ca2a: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fee27 = t992;
    *(uint8_t*)0x7fff001fee26 = t993;
    *(uint8_t*)0x7fff001fee25 = t994;
    *(uint8_t*)0x7fff001fee24 = t995;
    *(uint8_t*)0x7fff001fee23 = t996;
    *(uint8_t*)0x7fff001fee22 = t997;
    *(uint8_t*)0x7fff001fee21 = t998;
    *(uint64_t*)0x7fff001fee20 = v14402;

    // 0x14219ca39: mov qword ptr [r12 + 0x118], rcx
    *(uint64_t*)0x7fff001fee48 = v14420;

    // 0x141a3994d: mov qword ptr [rcx - 0x18], rax
    *(uint8_t*)0x7fff001fef5f = t999;
    *(uint8_t*)0x7fff001fef5e = t1000;
    *(uint8_t*)0x7fff001fef5d = t1001;
    *(uint8_t*)0x7fff001fef5c = t1002;
    *(uint8_t*)0x7fff001fef5b = t1003;
    *(uint8_t*)0x7fff001fef5a = t1004;
    *(uint8_t*)0x7fff001fef59 = t1005;
    *(uint64_t*)0x7fff001fef58 = v14452;

    // 0x141a39953: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fed30 = v14477;

    // 0x141a39957: mov qword ptr [r12 + 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v14477;

    // 0x141a3996c: mov qword ptr [r12 + 0x148], rcx
    *(uint8_t*)0x7fff001fee7f = t1006;
    *(uint8_t*)0x7fff001fee7e = t1007;
    *(uint8_t*)0x7fff001fee7d = t1008;
    *(uint8_t*)0x7fff001fee7c = t1009;
    *(uint8_t*)0x7fff001fee7b = t1010;
    *(uint8_t*)0x7fff001fee7a = t1011;
    *(uint8_t*)0x7fff001fee79 = t1012;
    *(uint64_t*)0x7fff001fee78 = v14508;

    // 0x141125289: push rbp
    *(uint8_t*)0x7fff001fed27 = t1013;
    *(uint8_t*)0x7fff001fed26 = t1014;
    *(uint8_t*)0x7fff001fed25 = t1015;
    *(uint8_t*)0x7fff001fed24 = t1016;
    *(uint8_t*)0x7fff001fed23 = t1017;
    *(uint8_t*)0x7fff001fed22 = t1018;
    *(uint8_t*)0x7fff001fed21 = t1019;
    *(uint64_t*)0x7fff001fed20 = v14447;

    // 0x1411252af: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fed10 = v14558;

    // 0x1411252d7: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fed18 = v14581;

    // 0x1411252db: cmp r11, 0x500
    *(bytes<0>*)<sym> = 0xfffffffffffffb00;

    // 0x1411252ea: cmp rcx, rdx
    *(bytes<0>*)<sym> = v14581;

    // 0x1411252f0: mov qword ptr [r10 + 0x18], rdx
    *(uint64_t*)0x7fff001fef88 = v14550;

    // 0x141125306: test r13b, r13b
    *(bytes<0>*)<sym> = 0x1;

    // 0x141125311: test r13b, r13b
    *(bytes<0>*)<sym> = 0x1;

    // 0x14112532a: test r13b, r13b
    *(bytes<0>*)<sym> = 0x1;

    // 0x141125335: test r13b, r13b
    *(bytes<0>*)<sym> = 0x1;

    // 0x141125340: mov qword ptr [r13], rcx
    *(uint64_t*)0x7fff001fed08 = v14672;

    // 0x14112534f: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141125359: mov dword ptr [rcx], 2
    *(uint32_t*)0x7fff001fefb0 = 0x2;

    // 0x141125367: test rcx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14112537e: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14112539f: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v14790;

    // 0x1411253a3: mov qword ptr [r12 + 0x28], r15
    *(uint8_t*)0x7fff001fed5f = t1020;
    *(uint8_t*)0x7fff001fed5e = t1021;
    *(uint8_t*)0x7fff001fed5d = t1022;
    *(uint8_t*)0x7fff001fed5c = t1023;
    *(uint8_t*)0x7fff001fed5b = t1024;
    *(uint8_t*)0x7fff001fed5a = t1025;
    *(uint8_t*)0x7fff001fed59 = t1026;
    *(uint64_t*)0x7fff001fed58 = v14792;

    // 0x1411253a8: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fed7f = t1027;
    *(uint8_t*)0x7fff001fed7e = t1028;
    *(uint8_t*)0x7fff001fed7d = t1029;
    *(uint8_t*)0x7fff001fed7c = t1030;
    *(uint8_t*)0x7fff001fed7b = t1031;
    *(uint8_t*)0x7fff001fed7a = t1032;
    *(uint8_t*)0x7fff001fed79 = t1033;
    *(uint64_t*)0x7fff001fed78 = v14768;

    // 0x1411253b1: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fee18 = v14827;

    // 0x1411253b9: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fee87 = t1034;
    *(uint8_t*)0x7fff001fee86 = t1035;
    *(uint8_t*)0x7fff001fee85 = t1036;
    *(uint8_t*)0x7fff001fee84 = t1037;
    *(uint8_t*)0x7fff001fee83 = t1038;
    *(uint8_t*)0x7fff001fee82 = t1039;
    *(uint8_t*)0x7fff001fee81 = t1040;
    *(uint64_t*)0x7fff001fee80 = v14731;

    // 0x1411253c1: mov qword ptr [r12 + 0x168], rdi
    *(uint64_t*)0x7fff001fee98 = v14770;

    // 0x14015a490: mov qword ptr [r12 + 0x40], r8
    *(uint64_t*)0x7fff001fed70 = v14906;

    // 0x14015a495: mov qword ptr [r12 + 0x48], r10
    *(uint8_t*)0x7fff001fed7f = t1041;
    *(uint8_t*)0x7fff001fed7e = t1042;
    *(uint8_t*)0x7fff001fed7d = t1043;
    *(uint8_t*)0x7fff001fed7c = t1044;
    *(uint8_t*)0x7fff001fed7b = t1045;
    *(uint8_t*)0x7fff001fed7a = t1046;
    *(uint8_t*)0x7fff001fed79 = t1047;
    *(uint64_t*)0x7fff001fed78 = v14910;

    // 0x14015a49a: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t1048;
    *(uint8_t*)0x7fff001fedb6 = t1049;
    *(uint8_t*)0x7fff001fedb5 = t1050;
    *(uint8_t*)0x7fff001fedb4 = t1051;
    *(uint8_t*)0x7fff001fedb3 = t1052;
    *(uint8_t*)0x7fff001fedb2 = t1053;
    *(uint8_t*)0x7fff001fedb1 = t1054;
    *(uint64_t*)0x7fff001fedb0 = v14904;

    // 0x14015a4a2: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fee27 = t1055;
    *(uint8_t*)0x7fff001fee26 = t1056;
    *(uint8_t*)0x7fff001fee25 = t1057;
    *(uint8_t*)0x7fff001fee24 = t1058;
    *(uint8_t*)0x7fff001fee23 = t1059;
    *(uint8_t*)0x7fff001fee22 = t1060;
    *(uint8_t*)0x7fff001fee21 = t1061;
    *(uint64_t*)0x7fff001fee20 = v14908;

    // 0x14015a4aa: mov qword ptr [r12 + 0xf8], r11
    *(uint8_t*)0x7fff001fee2f = t1062;
    *(uint8_t*)0x7fff001fee2e = t1063;
    *(uint8_t*)0x7fff001fee2d = t1064;
    *(uint8_t*)0x7fff001fee2c = t1065;
    *(uint8_t*)0x7fff001fee2b = t1066;
    *(uint8_t*)0x7fff001fee2a = t1067;
    *(uint8_t*)0x7fff001fee29 = t1068;
    *(uint64_t*)0x7fff001fee28 = v14912;

    // 0x14015a4b2: mov qword ptr [r12 + 0x148], rdx
    *(uint8_t*)0x7fff001fee7f = t1069;
    *(uint8_t*)0x7fff001fee7e = t1070;
    *(uint8_t*)0x7fff001fee7d = t1071;
    *(uint8_t*)0x7fff001fee7c = t1072;
    *(uint8_t*)0x7fff001fee7b = t1073;
    *(uint8_t*)0x7fff001fee7a = t1074;
    *(uint8_t*)0x7fff001fee79 = t1075;
    *(uint64_t*)0x7fff001fee78 = v14900;

    // 0x14015a4ba: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fee87 = t1076;
    *(uint8_t*)0x7fff001fee86 = t1077;
    *(uint8_t*)0x7fff001fee85 = t1078;
    *(uint8_t*)0x7fff001fee84 = t1079;
    *(uint8_t*)0x7fff001fee83 = t1080;
    *(uint8_t*)0x7fff001fee82 = t1081;
    *(uint8_t*)0x7fff001fee81 = t1082;
    *(uint64_t*)0x7fff001fee80 = v14902;

    // 0x14015a4c2: mov qword ptr [r12 + 0x190], rcx
    *(uint8_t*)0x7fff001feec7 = t1083;
    *(uint8_t*)0x7fff001feec6 = t1084;
    *(uint8_t*)0x7fff001feec5 = t1085;
    *(uint8_t*)0x7fff001feec4 = t1086;
    *(uint8_t*)0x7fff001feec3 = t1087;
    *(uint8_t*)0x7fff001feec2 = t1088;
    *(uint8_t*)0x7fff001feec1 = t1089;
    *(uint64_t*)0x7fff001feec0 = v14914;

    // 0x14015a4dd: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001feed0 = v15015;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v15037;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1090;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v15005;
    *(uint8_t*)0x7fff001fefd6 = v15006;
    *(uint8_t*)0x7fff001fefd5 = v15007;
    *(uint8_t*)0x7fff001fefd4 = v15008;
    *(uint8_t*)0x7fff001fefd3 = v15009;
    *(uint8_t*)0x7fff001fefd2 = v15010;
    *(uint8_t*)0x7fff001fefd1 = v15011;
    *(uint8_t*)0x7fff001fefcf = v14994;
    *(uint8_t*)0x7fff001fefce = v14995;
    *(uint8_t*)0x7fff001fefcd = v14996;
    *(uint8_t*)0x7fff001fefcc = v14997;
    *(uint8_t*)0x7fff001fefcb = v14998;
    *(uint8_t*)0x7fff001fefca = v14999;
    *(uint8_t*)0x7fff001fefc9 = v15000;
    *(uint128_t*)0x7fff001fefc8 = v15063;
    *(uint128_t*)0x7fff001fefa8 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1091;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v13972;
    *(uint8_t*)0x7fff001fef96 = v13973;
    *(uint8_t*)0x7fff001fef95 = v13974;
    *(uint8_t*)0x7fff001fef94 = v13975;
    *(uint8_t*)0x7fff001fef93 = v13976;
    *(uint8_t*)0x7fff001fef92 = v13977;
    *(uint8_t*)0x7fff001fef91 = v13978;
    *(uint8_t*)0x7fff001fef8f = v14983;
    *(uint8_t*)0x7fff001fef8e = v14984;
    *(uint8_t*)0x7fff001fef8d = v14985;
    *(uint8_t*)0x7fff001fef8c = v14986;
    *(uint8_t*)0x7fff001fef8b = v14987;
    *(uint8_t*)0x7fff001fef8a = v14988;
    *(uint8_t*)0x7fff001fef89 = v14989;
    *(uint128_t*)0x7fff001fef88 = v15184;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1092;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v14972;
    *(uint8_t*)0x7fff001fef86 = v14973;
    *(uint8_t*)0x7fff001fef85 = v14974;
    *(uint8_t*)0x7fff001fef84 = v14975;
    *(uint8_t*)0x7fff001fef83 = v14976;
    *(uint8_t*)0x7fff001fef82 = v14977;
    *(uint8_t*)0x7fff001fef81 = v14978;
    *(uint8_t*)0x7fff001fef7f = v13941;
    *(uint8_t*)0x7fff001fef7e = v13942;
    *(uint8_t*)0x7fff001fef7d = v13943;
    *(uint8_t*)0x7fff001fef7c = v13944;
    *(uint8_t*)0x7fff001fef7b = v13945;
    *(uint8_t*)0x7fff001fef7a = v13946;
    *(uint8_t*)0x7fff001fef79 = v13947;
    *(uint128_t*)0x7fff001fef78 = v15215;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x7fff001fef700000000000000000;
    *(uint128_t*)0x7fff001fef38 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1093;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v14961;
    *(uint8_t*)0x7fff001fef36 = v14962;
    *(uint8_t*)0x7fff001fef35 = v14963;
    *(uint8_t*)0x7fff001fef34 = v14964;
    *(uint8_t*)0x7fff001fef33 = v14965;
    *(uint8_t*)0x7fff001fef32 = v14966;
    *(uint8_t*)0x7fff001fef31 = v14967;
    *(uint8_t*)0x7fff001fef2f = v14950;
    *(uint8_t*)0x7fff001fef2e = v14951;
    *(uint8_t*)0x7fff001fef2d = v14952;
    *(uint8_t*)0x7fff001fef2c = v14953;
    *(uint8_t*)0x7fff001fef2b = v14954;
    *(uint8_t*)0x7fff001fef2a = v14955;
    *(uint8_t*)0x7fff001fef29 = v14956;
    *(uint128_t*)0x7fff001fef28 = v15366;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1094;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v14830;
    *(uint8_t*)0x7fff001fef26 = v14831;
    *(uint8_t*)0x7fff001fef25 = v14832;
    *(uint8_t*)0x7fff001fef24 = v14833;
    *(uint8_t*)0x7fff001fef23 = v14834;
    *(uint8_t*)0x7fff001fef22 = v14835;
    *(uint8_t*)0x7fff001fef21 = v14836;
    *(uint8_t*)0x7fff001fef1f = v13710;
    *(uint8_t*)0x7fff001fef1e = v13711;
    *(uint8_t*)0x7fff001fef1d = v13712;
    *(uint8_t*)0x7fff001fef1c = v13713;
    *(uint8_t*)0x7fff001fef1b = v13714;
    *(uint8_t*)0x7fff001fef1a = v13715;
    *(uint8_t*)0x7fff001fef19 = v13716;
    *(uint128_t*)0x7fff001fef18 = v15397;
    *(uint128_t*)0x7fff001feef8 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x140003dc30000000000000000;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1095;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v13473;
    *(uint8_t*)0x7fff001feec6 = v13474;
    *(uint8_t*)0x7fff001feec5 = v13475;
    *(uint8_t*)0x7fff001feec4 = v13476;
    *(uint8_t*)0x7fff001feec3 = v13477;
    *(uint8_t*)0x7fff001feec2 = v13478;
    *(uint8_t*)0x7fff001feec1 = v13479;
    *(uint8_t*)0x7fff001feebf = v14939;
    *(uint8_t*)0x7fff001feebe = v14940;
    *(uint8_t*)0x7fff001feebd = v14941;
    *(uint8_t*)0x7fff001feebc = v14942;
    *(uint8_t*)0x7fff001feebb = v14943;
    *(uint8_t*)0x7fff001feeba = v14944;
    *(uint8_t*)0x7fff001feeb9 = v14945;
    *(uint128_t*)0x7fff001feeb8 = v15578;
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1096;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v14928;
    *(uint8_t*)0x7fff001fee86 = v14929;
    *(uint8_t*)0x7fff001fee85 = v14930;
    *(uint8_t*)0x7fff001fee84 = v14931;
    *(uint8_t*)0x7fff001fee83 = v14932;
    *(uint8_t*)0x7fff001fee82 = v14933;
    *(uint8_t*)0x7fff001fee81 = v14934;
    *(uint8_t*)0x7fff001fee7f = v14917;
    *(uint8_t*)0x7fff001fee7e = v14918;
    *(uint8_t*)0x7fff001fee7d = v14919;
    *(uint8_t*)0x7fff001fee7c = v14920;
    *(uint8_t*)0x7fff001fee7b = v14921;
    *(uint8_t*)0x7fff001fee7a = v14922;
    *(uint8_t*)0x7fff001fee79 = v14923;
    *(uint128_t*)0x7fff001fee78 = v15699;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1097;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee67 = v14806;
    *(uint8_t*)0x7fff001fee66 = v14807;
    *(uint8_t*)0x7fff001fee65 = v14808;
    *(uint8_t*)0x7fff001fee64 = v14809;
    *(uint8_t*)0x7fff001fee63 = v14810;
    *(uint8_t*)0x7fff001fee62 = v14811;
    *(uint8_t*)0x7fff001fee61 = v14812;
    *(uint8_t*)0x7fff001fee5f = v13251;
    *(uint8_t*)0x7fff001fee5e = v13252;
    *(uint8_t*)0x7fff001fee5d = v13253;
    *(uint8_t*)0x7fff001fee5c = v13254;
    *(uint8_t*)0x7fff001fee5b = v13255;
    *(uint8_t*)0x7fff001fee5a = v13256;
    *(uint8_t*)0x7fff001fee59 = v13257;
    *(uint128_t*)0x7fff001fee58 = v15760;
    *(uint128_t*)0x7fff001fee48 = 0x0;
    *(uint128_t*)0x7fff001fee38 = 0x0;

    // 0x141c67d38: mov qword ptr [r12 + 0x118], rax
    *(uint8_t*)0x7fff001fef57 = t1098;
    *(uint8_t*)0x7fff001fef56 = t1099;
    *(uint8_t*)0x7fff001fef55 = t1100;
    *(uint8_t*)0x7fff001fef54 = t1101;
    *(uint8_t*)0x7fff001fef53 = t1102;
    *(uint8_t*)0x7fff001fef52 = t1103;
    *(uint8_t*)0x7fff001fef51 = t1104;
    *(uint64_t*)0x7fff001fef50 = v15871;

    // 0x1403e06f9: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x6;
    *(uint64_t*)0x7fff001fee38 = 0x1403e06fe;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fee48 = v15909;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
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
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t1105;
    *(uint8_t*)0x7fff001fee76 = t1106;
    *(uint8_t*)0x7fff001fee75 = t1107;
    *(uint8_t*)0x7fff001fee74 = t1108;
    *(uint8_t*)0x7fff001fee73 = t1109;
    *(uint8_t*)0x7fff001fee72 = t1110;
    *(uint8_t*)0x7fff001fee71 = t1111;
    *(uint64_t*)0x7fff001fee70 = v15915;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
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
    *(uint64_t*)0x7fff001fee88 = v15919;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t1112;
    *(uint8_t*)0x7fff001fee96 = t1113;
    *(uint8_t*)0x7fff001fee95 = t1114;
    *(uint8_t*)0x7fff001fee94 = t1115;
    *(uint8_t*)0x7fff001fee93 = t1116;
    *(uint8_t*)0x7fff001fee92 = t1117;
    *(uint8_t*)0x7fff001fee91 = t1118;
    *(uint64_t*)0x7fff001fee90 = v15921;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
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
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t1119;
    *(uint8_t*)0x7fff001feece = t1120;
    *(uint8_t*)0x7fff001feecd = t1121;
    *(uint8_t*)0x7fff001feecc = t1122;
    *(uint8_t*)0x7fff001feecb = t1123;
    *(uint8_t*)0x7fff001feeca = t1124;
    *(uint8_t*)0x7fff001feec9 = t1125;
    *(uint64_t*)0x7fff001feec8 = v15929;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v15941;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v16184;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v16198;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v16232;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v16245;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t1126;
    *(uint8_t*)0x7fff001fee26 = t1127;
    *(uint8_t*)0x7fff001fee25 = t1128;
    *(uint8_t*)0x7fff001fee24 = t1129;
    *(uint8_t*)0x7fff001fee23 = t1130;
    *(uint8_t*)0x7fff001fee22 = t1131;
    *(uint8_t*)0x7fff001fee21 = t1132;
    *(uint64_t*)0x7fff001fee20 = v15959;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v16307;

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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t1133;
    *(uint8_t*)0x7fff001fef2e = t1134;
    *(uint8_t*)0x7fff001fef2d = t1135;
    *(uint8_t*)0x7fff001fef2c = t1136;
    *(uint8_t*)0x7fff001fef2b = t1137;
    *(uint8_t*)0x7fff001fef2a = t1138;
    *(uint8_t*)0x7fff001fef29 = t1139;
    *(uint64_t*)0x7fff001fef28 = v15939;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v16323;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t1140;
    *(uint8_t*)0x7fff001fef3e = t1141;
    *(uint8_t*)0x7fff001fef3d = t1142;
    *(uint8_t*)0x7fff001fef3c = t1143;
    *(uint8_t*)0x7fff001fef3b = t1144;
    *(uint8_t*)0x7fff001fef3a = t1145;
    *(uint8_t*)0x7fff001fef39 = t1146;
    *(uint64_t*)0x7fff001fef38 = v15943;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t1147;
    *(uint8_t*)0x7fff001fef46 = t1148;
    *(uint8_t*)0x7fff001fef45 = t1149;
    *(uint8_t*)0x7fff001fef44 = t1150;
    *(uint8_t*)0x7fff001fef43 = t1151;
    *(uint8_t*)0x7fff001fef42 = t1152;
    *(uint8_t*)0x7fff001fef41 = t1153;
    *(uint64_t*)0x7fff001fef40 = v15945;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v15947;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t1154;
    *(uint8_t*)0x7fff001fef66 = t1155;
    *(uint8_t*)0x7fff001fef65 = t1156;
    *(uint8_t*)0x7fff001fef64 = t1157;
    *(uint8_t*)0x7fff001fef63 = t1158;
    *(uint8_t*)0x7fff001fef62 = t1159;
    *(uint8_t*)0x7fff001fef61 = t1160;
    *(uint64_t*)0x7fff001fef60 = v15951;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v15953;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t1161;
    *(uint8_t*)0x7fff001fef96 = t1162;
    *(uint8_t*)0x7fff001fef95 = t1163;
    *(uint8_t*)0x7fff001fef94 = t1164;
    *(uint8_t*)0x7fff001fef93 = t1165;
    *(uint8_t*)0x7fff001fef92 = t1166;
    *(uint8_t*)0x7fff001fef91 = t1167;
    *(uint64_t*)0x7fff001fef90 = v16320;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t1168;
    *(uint8_t*)0x7fff001fef9e = t1169;
    *(uint8_t*)0x7fff001fef9d = t1170;
    *(uint8_t*)0x7fff001fef9c = t1171;
    *(uint8_t*)0x7fff001fef9b = t1172;
    *(uint8_t*)0x7fff001fef9a = t1173;
    *(uint8_t*)0x7fff001fef99 = t1174;
    *(uint64_t*)0x7fff001fef98 = v15961;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint64_t*)0x7fff001fefb0 = v15965;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403e0708: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v16594;

    // 0x141c1f0c5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v16627;

    // 0x141c1f0d3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v16646;

    // 0x141c1f0e5: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v16659;

    // 0x141c1f0f7: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v16672;

    // 0x141c1f10c: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0x27;
    *(uint8_t*)0x7fff001feff6 = 0x62;
    *(uint8_t*)0x7fff001feff5 = 0x2f;
    *(uint8_t*)0x7fff001feff4 = 0xef;
    *(uint8_t*)0x7fff001feff3 = 0xc1;
    *(uint8_t*)0x7fff001feff2 = 0xbc;
    *(uint8_t*)0x7fff001feff1 = 0xa3;
    *(uint64_t*)0x7fff001feff0 = v16687;

    // 0x141a1c0c9: push rbp
    *(uint8_t*)0x7fff001fee37 = t1154;
    *(uint8_t*)0x7fff001fee36 = t1155;
    *(uint8_t*)0x7fff001fee35 = t1156;
    *(uint8_t*)0x7fff001fee34 = t1157;
    *(uint8_t*)0x7fff001fee33 = t1158;
    *(uint8_t*)0x7fff001fee32 = t1159;
    *(uint8_t*)0x7fff001fee31 = t1160;
    *(uint64_t*)0x7fff001fee30 = v15951;

    // 0x141a1c0e4: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t1175;
    *(uint8_t*)0x7fff001fedc6 = t1176;
    *(uint8_t*)0x7fff001fedc5 = t1177;
    *(uint8_t*)0x7fff001fedc4 = t1178;
    *(uint8_t*)0x7fff001fedc3 = t1179;
    *(uint8_t*)0x7fff001fedc2 = t1180;
    *(uint8_t*)0x7fff001fedc1 = t1181;
    *(uint64_t*)0x7fff001fedc0 = v16750;

    // 0x141a1c120: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x60763539eb9ba8e1;

    // 0x141a1c127: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v16819;

    // 0x141a1c138: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x60763539eb9ba8e2;

    // 0x141a1c14d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x9c3dcf7d704edaee;

    // 0x141a1c161: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x9c3dcf7d704edaed;

    // 0x141a1c173: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t1182;
    *(uint8_t*)0x7fff001fee2e = t1183;
    *(uint8_t*)0x7fff001fee2d = t1184;
    *(uint8_t*)0x7fff001fee2c = t1185;
    *(uint8_t*)0x7fff001fee2b = t1186;
    *(uint8_t*)0x7fff001fee2a = t1187;
    *(uint8_t*)0x7fff001fee29 = t1188;
    *(uint64_t*)0x7fff001fee28 = v16899;

    // 0x141a1c224: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v16994;

    // 0x141a1c27d: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v17208;

    // 0x141a1c284: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v17223;

    // 0x141a1c2d9: cmp r10, rax
    *(bytes<0>*)<sym> = 0x605681a1c4ff8d61;

    // 0x141a1c2e6: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v17343;

    // 0x141a1c2fb: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfc3c7a2b776abdaf;

    // 0x141a1c30e: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfc3c7a2b776abdb0;

    // 0x141a1c3b0: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v16590;

    // 0x141a1c3ec: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v17644;

    // 0x141a1c414: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v17404;

    // 0x141a1c44c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb250f92304c672f8;

    // 0x141a1c484: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v17832;

    // 0x141a1c492: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v17861;

    // 0x141a1c4dd: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x27;
    *(uint8_t*)0x7fff001fee0e = 0x62;
    *(uint8_t*)0x7fff001fee0d = 0x2f;
    *(uint8_t*)0x7fff001fee0c = 0xef;
    *(uint64_t*)0x7fff001fee08 = v17627;

    // 0x141a1c4f0: mov ecx, edx
    *(bytes<0>*)<sym> = t1189;

    // 0x141a1c51f: mov ecx, edx
    *(bytes<0>*)<sym> = t1190;

    // 0x141a1c55e: mov ecx, edx
    *(bytes<0>*)<sym> = t1191;

    // 0x141a1c587: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v18164;

    // 0x141a1c5c9: mov ecx, ebx
    *(bytes<0>*)<sym> = t1192;

    // 0x141a1c5d2: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v18245;

    // 0x141a1c5db: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v18258;

    // 0x141a1c5e7: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t1193;
    *(uint8_t*)0x7fff001fed5e = t1194;
    *(uint8_t*)0x7fff001fed5d = t1195;
    *(uint8_t*)0x7fff001fed5c = t1196;
    *(uint8_t*)0x7fff001fed5b = t1197;
    *(uint8_t*)0x7fff001fed5a = t1198;
    *(uint8_t*)0x7fff001fed59 = t1199;
    *(uint64_t*)0x7fff001fed58 = v18271;

    // 0x141a1c5f6: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v18284;

    // 0x141a1c605: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v18297;

    // 0x141a1c614: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t1200;
    *(uint8_t*)0x7fff001fed4e = t1201;
    *(uint8_t*)0x7fff001fed4d = t1202;
    *(uint8_t*)0x7fff001fed4c = t1203;
    *(uint8_t*)0x7fff001fed4b = t1204;
    *(uint8_t*)0x7fff001fed4a = t1205;
    *(uint8_t*)0x7fff001fed49 = t1206;
    *(uint64_t*)0x7fff001fed48 = v18310;

    // 0x141a1c623: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v18323;

    // 0x141a1c632: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v18336;

    // 0x141a1c668: cmp r10, rcx
    *(bytes<0>*)<sym> = t1207;

    // 0x141a1c691: mov ecx, edx
    *(bytes<0>*)<sym> = t1208;

    // 0x141a1c69d: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v18450;

    // 0x141a1c6b1: mov qword ptr [rbp - 0xc0], r15
    *(uint64_t*)0x7fff001fed70 = v17919;

    // 0x141a1c6c1: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v18187;

    // 0x141a1c7b5: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v18793;

    // 0x141a1c802: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xea978cc7ae61d72c;

    // 0x141a1c815: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v18904;

    // 0x141a1c84b: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf3 = 0x29;
    *(uint8_t*)0x7fff001fedf2 = 0x32;
    *(uint8_t*)0x7fff001fedf1 = 0xe2;
    *(uint64_t*)0x7fff001fedf0 = v18977;

    // 0x141a1c891: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v19071;

    // 0x141a1c8bf: cmp esi, edx
    *(bytes<0>*)<sym> = 0x2d24c1d;

    // 0x141a1c8c6: cmp eax, esi
    *(bytes<0>*)<sym> = 0xfd280001;

    // 0x141a1c8ed: cmp esi, ebx
    *(bytes<0>*)<sym> = 0xffffffc5;

    // 0x141a1c9aa: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v19465;

    // 0x141a1c9b1: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v19484;

    // 0x141a1c9bb: or qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v16819;

    // 0x141a1ca44: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v19637;

    // 0x141a1ca5b: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v19672;

    // 0x141a1ca86: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v19718;

    // 0x141a1caa5: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v19761;

    // 0x141a1caea: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v19862;

    // 0x141a1cb14: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v19910;

    // 0x141a1cb41: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0xd7;
    *(uint8_t*)0x7fff001fedee = 0xef;
    *(uint8_t*)0x7fff001feded = 0x5e;
    *(uint8_t*)0x7fff001fedec = 0xc2;
    *(uint8_t*)0x7fff001fedeb = 0x12;
    *(uint8_t*)0x7fff001fedea = 0x2c;
    *(uint8_t*)0x7fff001fede9 = 0xb2;
    *(uint64_t*)0x7fff001fede8 = v19967;

    // 0x141a1cb58: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v19888;

    // 0x141a1cba7: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v20119;

    // 0x141a1cbfb: mov qword ptr [rdi], r14
    *(uint8_t*)0x7fff001fee47 = 0xa;
    *(uint8_t*)0x7fff001fee46 = 0xf4;
    *(uint8_t*)0x7fff001fee45 = 0xda;
    *(uint8_t*)0x7fff001fee44 = 0xb8;
    *(uint8_t*)0x7fff001fee43 = 0x3e;
    *(uint8_t*)0x7fff001fee42 = 0x3c;
    *(uint8_t*)0x7fff001fee41 = 0x74;
    *(uint64_t*)0x7fff001fee40 = v20208;

    // 0x141a1cbfe: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v20198;

    // 0x141a1cc3a: mov qword ptr [rdi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t1209;
    *(uint8_t*)0x7fff001fee76 = t1210;
    *(uint8_t*)0x7fff001fee75 = t1211;
    *(uint8_t*)0x7fff001fee74 = t1212;
    *(uint8_t*)0x7fff001fee73 = t1213;
    *(uint8_t*)0x7fff001fee72 = t1214;
    *(uint8_t*)0x7fff001fee71 = t1215;
    *(uint64_t*)0x7fff001fee70 = v20275;

    // 0x141a1cc9b: mov qword ptr [rax + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t1216;
    *(uint8_t*)0x7fff001fef2e = t1217;
    *(uint8_t*)0x7fff001fef2d = t1218;
    *(uint8_t*)0x7fff001fef2c = t1219;
    *(uint8_t*)0x7fff001fef2b = t1220;
    *(uint8_t*)0x7fff001fef2a = t1221;
    *(uint8_t*)0x7fff001fef29 = t1222;
    *(uint64_t*)0x7fff001fef28 = v20383;

    // 0x141a1ccac: mov qword ptr [rax + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v20414;

    // 0x141a1ccb3: mov qword ptr [rax + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v20354;

    // 0x141a1ccdb: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x68;
    *(uint8_t*)0x7fff001fefde = 0x18;
    *(uint8_t*)0x7fff001fefdd = 0x67;
    *(uint8_t*)0x7fff001fefdc = 0xbd;
    *(uint8_t*)0x7fff001fefdb = 0xfe;
    *(uint8_t*)0x7fff001fefda = 0x49;
    *(uint8_t*)0x7fff001fefd9 = 0x30;
    *(uint64_t*)0x7fff001fefd8 = v20488;

    // 0x141a1cd15: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xd8;
    *(uint8_t*)0x7fff001fefe6 = 0x26;
    *(uint8_t*)0x7fff001fefe5 = 0x7c;
    *(uint8_t*)0x7fff001fefe4 = 0xb5;
    *(uint8_t*)0x7fff001fefe3 = 0xd1;
    *(uint8_t*)0x7fff001fefe2 = 0x32;
    *(uint8_t*)0x7fff001fefe1 = 0xc1;
    *(uint64_t*)0x7fff001fefe0 = v20551;

    // 0x141a1cd3b: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x43;
    *(uint8_t*)0x7fff001fefe9 = 0x43;
    *(uint64_t*)0x7fff001fefe8 = v20594;

    // 0x1413ec6bd: push rbp
    *(uint8_t*)0x7fff001fee37 = t1223;
    *(uint8_t*)0x7fff001fee36 = t1224;
    *(uint8_t*)0x7fff001fee35 = t1225;
    *(uint8_t*)0x7fff001fee34 = t1226;
    *(uint8_t*)0x7fff001fee33 = t1227;
    *(uint8_t*)0x7fff001fee32 = t1228;
    *(uint8_t*)0x7fff001fee31 = t1229;
    *(uint64_t*)0x7fff001fee30 = v20701;

    // 0x1413ec6e2: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x9eea3f9a9d435111;

    // 0x1413ec6e5: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1413ec6f5: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x9eea3f9a9d435112;

    // 0x1413ec6fe: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v20763;

    // 0x1413ec712: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t1230;
    *(uint8_t*)0x7fff001fee1e = t1231;
    *(uint8_t*)0x7fff001fee1d = t1232;
    *(uint8_t*)0x7fff001fee1c = t1233;
    *(uint8_t*)0x7fff001fee1b = t1234;
    *(uint8_t*)0x7fff001fee1a = t1235;
    *(uint8_t*)0x7fff001fee19 = t1236;
    *(uint64_t*)0x7fff001fee18 = v20784;

    // 0x1413ec74d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t1237;
    *(uint8_t*)0x7fff001fee26 = t1238;
    *(uint8_t*)0x7fff001fee25 = t1239;
    *(uint8_t*)0x7fff001fee24 = t1240;
    *(uint8_t*)0x7fff001fee23 = t1241;
    *(uint8_t*)0x7fff001fee22 = t1242;
    *(uint8_t*)0x7fff001fee21 = t1243;
    *(uint64_t*)0x7fff001fee20 = v20843;

    // 0x1413ec754: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t1244;
    *(uint8_t*)0x7fff001fedde = t1245;
    *(uint8_t*)0x7fff001feddd = t1246;
    *(uint8_t*)0x7fff001feddc = t1247;
    *(uint8_t*)0x7fff001feddb = t1248;
    *(uint8_t*)0x7fff001fedda = t1249;
    *(uint8_t*)0x7fff001fedd9 = t1250;
    *(uint64_t*)0x7fff001fedd8 = v20782;

    // 0x1413ec768: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t1251;
    *(uint8_t*)0x7fff001fee06 = t1252;
    *(uint8_t*)0x7fff001fee05 = t1253;
    *(uint8_t*)0x7fff001fee04 = t1254;
    *(uint8_t*)0x7fff001fee03 = t1255;
    *(uint8_t*)0x7fff001fee02 = t1256;
    *(uint8_t*)0x7fff001fee01 = t1257;
    *(uint64_t*)0x7fff001fee00 = v20885;

    // 0x1413ec770: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xa;
    *(uint8_t*)0x7fff001fed7e = 0xf4;
    *(uint8_t*)0x7fff001fed7d = 0xda;
    *(uint8_t*)0x7fff001fed7c = 0xb8;
    *(uint8_t*)0x7fff001fed7b = 0x3e;
    *(uint8_t*)0x7fff001fed7a = 0x3c;
    *(uint8_t*)0x7fff001fed79 = 0x74;
    *(uint64_t*)0x7fff001fed78 = v20904;

    // 0x1413ec780: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t1258;
    *(uint8_t*)0x7fff001fed8e = t1259;
    *(uint8_t*)0x7fff001fed8d = t1260;
    *(uint8_t*)0x7fff001fed8c = t1261;
    *(uint8_t*)0x7fff001fed8b = t1262;
    *(uint8_t*)0x7fff001fed8a = t1263;
    *(uint8_t*)0x7fff001fed89 = t1264;
    *(uint64_t*)0x7fff001fed88 = v20921;

    // 0x1413ec78f: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v20934;

    // 0x1413ec79b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v20947;

    // 0x1413ec7aa: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t1265;
    *(uint8_t*)0x7fff001fecc6 = t1266;
    *(uint8_t*)0x7fff001fecc5 = t1267;
    *(uint8_t*)0x7fff001fecc4 = t1268;
    *(uint8_t*)0x7fff001fecc3 = t1269;
    *(uint8_t*)0x7fff001fecc2 = t1270;
    *(uint8_t*)0x7fff001fecc1 = t1271;
    *(uint64_t*)0x7fff001fecc0 = v20960;

    // 0x1413ec7b9: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v20973;

    // 0x1413ec7c8: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v20986;

    // 0x1413ec7d9: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v21001;

    // 0x1413ec804: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x68;
    *(uint8_t*)0x7fff001fedd6 = 0x18;
    *(uint8_t*)0x7fff001fedd5 = 0x67;
    *(uint8_t*)0x7fff001fedd4 = 0xbd;
    *(uint8_t*)0x7fff001fedd3 = 0xfe;
    *(uint8_t*)0x7fff001fedd2 = 0x49;
    *(uint8_t*)0x7fff001fedd1 = 0x30;
    *(uint64_t*)0x7fff001fedd0 = v20839;

    // 0x1413ec85e: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t1272;
    *(uint8_t*)0x7fff001fecde = t1273;
    *(uint8_t*)0x7fff001fecdd = t1274;
    *(uint8_t*)0x7fff001fecdc = t1275;
    *(uint8_t*)0x7fff001fecdb = t1276;
    *(uint8_t*)0x7fff001fecda = t1277;
    *(uint8_t*)0x7fff001fecd9 = t1278;
    *(uint64_t*)0x7fff001fecd8 = v21160;

    // 0x1413ec872: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0xbc;
    *(uint8_t*)0x7fff001fecee = 0x3a;
    *(uint8_t*)0x7fff001feced = 0x8f;
    *(uint8_t*)0x7fff001fecec = 0x7b;
    *(uint8_t*)0x7fff001feceb = 0x94;
    *(uint8_t*)0x7fff001fecea = 0x40;
    *(uint8_t*)0x7fff001fece9 = 0xae;
    *(uint64_t*)0x7fff001fece8 = v21181;

    // 0x1413ec87f: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t1279;
    *(uint8_t*)0x7fff001fecf6 = t1280;
    *(uint8_t*)0x7fff001fecf5 = t1281;
    *(uint8_t*)0x7fff001fecf4 = t1282;
    *(uint8_t*)0x7fff001fecf3 = t1283;
    *(uint8_t*)0x7fff001fecf2 = t1284;
    *(uint8_t*)0x7fff001fecf1 = t1285;
    *(uint64_t*)0x7fff001fecf0 = v21201;

    // 0x1413ec893: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t1286;
    *(uint8_t*)0x7fff001fecfe = t1287;
    *(uint8_t*)0x7fff001fecfd = t1288;
    *(uint8_t*)0x7fff001fecfc = t1289;
    *(uint8_t*)0x7fff001fecfb = t1290;
    *(uint8_t*)0x7fff001fecfa = t1291;
    *(uint8_t*)0x7fff001fecf9 = t1292;
    *(uint64_t*)0x7fff001fecf8 = v21222;

    // 0x1413ec89d: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t1293;
    *(uint8_t*)0x7fff001fed06 = t1294;
    *(uint8_t*)0x7fff001fed05 = t1295;
    *(uint8_t*)0x7fff001fed04 = t1296;
    *(uint8_t*)0x7fff001fed03 = t1297;
    *(uint8_t*)0x7fff001fed02 = t1298;
    *(uint8_t*)0x7fff001fed01 = t1299;
    *(uint64_t*)0x7fff001fed00 = v21241;

    // 0x1413ec8b9: mov dword ptr [rbp - 0x34], eax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x1413ec8f2: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0xeb;
    *(uint8_t*)0x7fff001fede6 = 0x5;
    *(uint8_t*)0x7fff001fede5 = 0xb5;
    *(uint8_t*)0x7fff001fede4 = 0x98;
    *(uint8_t*)0x7fff001fede3 = 0xe;
    *(uint8_t*)0x7fff001fede2 = 0xf6;
    *(uint8_t*)0x7fff001fede1 = 0x2a;
    *(uint64_t*)0x7fff001fede0 = v21143;

    // 0x1413ec908: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1413ec953: mov dword ptr [rbp - 0x28], ecx
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1413ec961: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v21500;

    // 0x1413ec9db: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0xa;
    *(uint8_t*)0x7fff001fecae = 0xa8;
    *(uint8_t*)0x7fff001fecad = 0xeb;
    *(uint8_t*)0x7fff001fecac = 0x71;
    *(uint8_t*)0x7fff001fecab = 0xe7;
    *(uint8_t*)0x7fff001fecaa = 0xb0;
    *(uint8_t*)0x7fff001feca9 = 0x8b;
    *(uint64_t*)0x7fff001feca8 = v21641;

    // 0x1413eca19: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x2d;
    *(uint8_t*)0x7fff001fed96 = 0xc1;
    *(uint8_t*)0x7fff001fed95 = 0x5d;
    *(uint8_t*)0x7fff001fed94 = 0x92;
    *(uint8_t*)0x7fff001fed93 = 0xef;
    *(uint8_t*)0x7fff001fed92 = 0x17;
    *(uint8_t*)0x7fff001fed91 = 0xcd;
    *(uint64_t*)0x7fff001fed90 = v21621;

    // 0x1413eca2f: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0xd3;
    *(uint8_t*)0x7fff001fecb6 = 0x9c;
    *(uint8_t*)0x7fff001fecb5 = 0xcc;
    *(uint8_t*)0x7fff001fecb4 = 0x6b;
    *(uint8_t*)0x7fff001fecb3 = 0x94;
    *(uint8_t*)0x7fff001fecb2 = 0xf7;
    *(uint8_t*)0x7fff001fecb1 = 0xcc;
    *(uint64_t*)0x7fff001fecb0 = v21743;

    // 0x1413eca3c: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1413eca7f: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x26;
    *(uint8_t*)0x7fff001fecce = 0x7b;
    *(uint8_t*)0x7fff001feccd = 0xc2;
    *(uint8_t*)0x7fff001feccc = 0xd5;
    *(uint8_t*)0x7fff001feccb = 0xdc;
    *(uint8_t*)0x7fff001fecca = 0x2e;
    *(uint8_t*)0x7fff001fecc9 = 0x23;
    *(uint64_t*)0x7fff001fecc8 = v21836;

    // 0x1413eca8e: mov dword ptr [rbp - 0x3c], eax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x1413eca96: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v21867;

    // 0x1413eca9f: mov dword ptr [rbp - 0x88], r13d
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1413ecaf6: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v21975;

    // 0x1413ecb5b: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v20444;

    // 0x1413ecb8b: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x5f;
    *(uint8_t*)0x7fff001fed0e = 0xcd;
    *(uint8_t*)0x7fff001fed0d = 0x8c;
    *(uint8_t*)0x7fff001fed0c = 0xd;
    *(uint8_t*)0x7fff001fed0b = 0xe2;
    *(uint8_t*)0x7fff001fed0a = 0xb8;
    *(uint8_t*)0x7fff001fed09 = 0x4c;
    *(uint64_t*)0x7fff001fed08 = v22154;

    // 0x1413ecbbe: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v22204;

    // 0x1413ecc53: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x36;
    *(uint8_t*)0x7fff001fedbe = 0x33;
    *(uint8_t*)0x7fff001fedbd = 0xe2;
    *(uint8_t*)0x7fff001fedbc = 0x35;
    *(uint8_t*)0x7fff001fedbb = 0x8b;
    *(uint8_t*)0x7fff001fedba = 0x7;
    *(uint8_t*)0x7fff001fedb9 = 0xbe;
    *(uint64_t*)0x7fff001fedb8 = v22383;

    // 0x1413ecc98: cmp rcx, 0x78
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413ecd3d: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x2253f5110efc5177;

    // 0x1413ecd46: mov dword ptr [rbp - 0xcc], edi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x1413ecd59: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v22454;

    // 0x1413ecd90: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x5a;
    *(uint8_t*)0x7fff001feda6 = 0x47;
    *(uint8_t*)0x7fff001feda5 = 0x13;
    *(uint8_t*)0x7fff001feda4 = 0x6a;
    *(uint8_t*)0x7fff001feda3 = 0xa;
    *(uint8_t*)0x7fff001feda2 = 0xc9;
    *(uint8_t*)0x7fff001feda1 = 0x95;
    *(uint64_t*)0x7fff001feda0 = v22654;

    // 0x1413ecda3: cmp r10, rax
    *(bytes<0>*)<sym> = 0x9cc8de19504a6bbd;

    // 0x1413ecdac: mov dword ptr [rbp - 0x84], ecx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x1413ecde2: mov dword ptr [rbp - 0x70], r14d
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1413ecdf5: cmp r10, rax
    *(bytes<0>*)<sym> = 0xadbccdd054b4597d;

    // 0x1413ecdfd: mov dword ptr [rbp - 0x18], ecx
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1413ece19: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v22934;

    // 0x1413ecf57: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413ecf98: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t1300;
    *(uint8_t*)0x7fff001fed16 = t1301;
    *(uint8_t*)0x7fff001fed15 = t1302;
    *(uint8_t*)0x7fff001fed14 = t1303;
    *(uint8_t*)0x7fff001fed13 = t1304;
    *(uint8_t*)0x7fff001fed12 = t1305;
    *(uint8_t*)0x7fff001fed11 = t1306;
    *(uint64_t*)0x7fff001fed10 = v23383;

    // 0x1413ed022: mov qword ptr [rdi + r13], r8
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x40;
    *(uint8_t*)0x7fff001fec9a = 0x1;
    *(uint8_t*)0x7fff001fec99 = 0xab;
    *(uint64_t*)0x7fff001fec98 = v23491;

    // 0x1413ed033: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0xe9;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0xcd;
    *(uint8_t*)0x7fff001fed1c = 0xed;
    *(uint8_t*)0x7fff001fed1b = 0x38;
    *(uint8_t*)0x7fff001fed1a = 0x2;
    *(uint8_t*)0x7fff001fed19 = 0xef;
    *(uint64_t*)0x7fff001fed18 = v23569;

    // 0x1413ed0b7: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v22968;

    // 0x1413ed14f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v23894;
```
