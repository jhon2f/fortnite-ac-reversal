# Devirtualized pseudocode — chain driver_14040f0f6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040f0f6` |
| seed | `0x7b26bc17709abb3f` |
| insns_emulated | `3873` |
| expected_insns | `1222` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc9c9b9521ca791d4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1182 |
| raw mem_writes | 6418 |
| stmts after lifting | 2568 |
| constant-only writes before fold | 1269 |
| constant-only writes after fold  | 1269 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 650 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.77 |

## Final register state (meta.final_regs)

```
   rax = 0xc9c9b9521ca77dd8
   rcx = 0xad1681d30e5b5919
   rdx = 0xc9d87022f00c6780
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xc9c9b9521ca791d6
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2822)
    t2 = zext<?>(v2825)
    t3 = (v2835 & v2833)
    t4 = (v2855 >> 0x2a)
    t5 = zext<?>(v2904)
    t6 = zext<?>(v2909)
    t7 = zext<?>(v2942)
    t8 = (v2950 >> 0x1c)
    t9 = (v2968 >> 0x1b)
   t10 = zext<?>(v2993)
   t11 = zext<?>(v2996)
   t12 = (v3056 << 0x1c)
   t13 = (v2943 | v3066)
   t14 = zext<?>(v3080)
   t15 = zext<?>(v3088)
   t16 = (v3096 >> 0x38)
   t17 = concat(extract<63:8>(v2997), (((~(v3171) & ~(v3175)) == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, (((~(v3171) & ~(v3175)) == 1) ? 0x1 : 0x0))
   t19 = concat(0x0, extract<7:0>(v3109))
   t20 = concat(0x0, (extract<7:0>(v3109) + (((~(v3171) & ~(v3175)) == 1) ? 0x1 : 0x0)))
   t21 = zext<?>(v3296)
   t22 = (v3297 << 0x38)
   t23 = (v3073 & v3306)
   t24 = (v3308 | v3299)
   t25 = (v3373 - v3315)
   t26 = (v3453 + v3464)
   t27 = (v3466 - v3315)
   t28 = (v3474 - v3385)
   t29 = (v3490 + v3482)
   t30 = (v3385 + v3315)
   t31 = (v3375 - v3385)
   t32 = (v3720 - v3464)
   t33 = (v3730 - v3713)
   t34 = (v3740 + v3732)
   t35 = (v3713 + v3464)
   t36 = (v3754 + v3750)
   t37 = -(v3781)
   t38 = (v3957 - v3950)
   t39 = (v3967 + v3959)
   t40 = (v3950 + v3783)
   t41 = (v3992 + v3977)
   t42 = (v4128 - v3783)
   t43 = (v4130 + v4059)
   t44 = (v4138 - v4087)
   t45 = (v4120 + v3722)
   t46 = (v4169 - v4087)
   t47 = (v4021 + v3783)
   t48 = (v4185 + v4087)
   t49 = (v4939 ^ v4935)
   t50 = (v4941 * v4935)
   t51 = (v4952 >> 0x3c)
   t52 = (v4978 >> 0x20)
   t53 = zext<?>(v4989)
   t54 = (v4982 >> (zext<64>(extract<7:0>(v4954)) & 0x3f))
   t55 = (v4992 ^ v4948)
   t56 = (v5017 * v4935)
   t57 = (v5030 ^ v5028)
   t58 = (v5032 * v5028)
   t59 = (v5043 >> 0x3c)
   t60 = (v5052 >> 0x20)
   t61 = zext<?>(v5063)
   t62 = (v5056 >> (zext<64>(extract<7:0>(v5045)) & 0x3f))
   t63 = (v5066 ^ v5039)
   t64 = (v5073 * v5028)
   t65 = (v5080 ^ v5024)
   t66 = (v5091 ^ v5084)
   t67 = (v5102 ^ v5100)
   t68 = (v5104 * v5100)
   t69 = (v5115 >> 0x3c)
   t70 = (v5124 >> 0x20)
   t71 = zext<?>(v5135)
   t72 = (v5128 >> (zext<64>(extract<7:0>(v5117)) & 0x3f))
   t73 = (v5138 ^ v5111)
   t74 = (v5145 * v5100)
   t75 = (v5152 ^ v5024)
   t76 = (v5163 ^ v5156)
   t77 = (v5165 | v5093)
   t78 = concat(extract<63:8>(v5111), ((v5217 == 1) ? 0x1 : 0x0))
   t79 = (v5223 ^ v5221)
   t80 = (v5225 * v5221)
   t81 = (v5236 >> 0x3c)
   t82 = (v5245 >> 0x20)
   t83 = zext<?>(v5256)
   t84 = (v5249 >> (zext<64>(extract<7:0>(v5238)) & 0x3f))
   t85 = concat(extract<63:8>(v5111), (((v5217 == 1) ? 0x1 : 0x0) & 0x1))
   t86 = (v5259 ^ v5232)
   t87 = (v5273 * v5221)
   t88 = (v5280 ^ v5024)
   t89 = concat(0x0, ((v5306 == 1) ? 0x1 : 0x0))
   t90 = (v5314 ^ v5312)
   t91 = (v5316 * v5312)
   t92 = (v5327 >> 0x3c)
   t93 = (v5336 >> 0x20)
   t94 = zext<?>(v5347)
   t95 = (v5340 >> (zext<64>(extract<7:0>(v5329)) & 0x3f))
   t96 = zext<?>(v5358)
   t97 = zext<?>(v5361)
   t98 = (v5350 ^ v5323)
   t99 = (v5380 * v5312)
  t100 = (v5387 ^ v5024)
  t101 = (v5417 - v5409)
  t102 = (v5427 + v5419)
  t103 = (v5439 ^ v5437)
  t104 = (v5441 * v5437)
  t105 = (v5452 >> 0x3c)
  t106 = (v5489 >> 0x3a)
  t107 = zext<?>(v5500)
  t108 = (v5493 >> (zext<64>(extract<7:0>(v5454)) & 0x3f))
  t109 = (v5429 * v5362)
  t110 = (v5510 + v5409)
  t111 = (v5503 ^ v5448)
  t112 = (v5524 * v5437)
  t113 = (v5537 ^ v5535)
  t114 = (v5541 * v5535)
  t115 = (v5552 >> 0x3c)
  t116 = (v5561 >> 0x3a)
  t117 = zext<?>(v5572)
  t118 = (v5565 >> (zext<64>(extract<7:0>(v5554)) & 0x3f))
  t119 = (v5575 ^ v5548)
  t120 = (v5582 * v5535)
  t121 = (v5604 - v5522)
  t122 = (v5589 ^ v5531)
  t123 = concat(0x0, ((v5657 == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v5661)
  t125 = (v5675 ^ v5671)
  t126 = (v5677 * v5671)
  t127 = (v5688 >> 0x3c)
  t128 = (v5697 >> 0x3a)
  t129 = zext<?>(v5708)
  t130 = (v5701 >> (zext<64>(extract<7:0>(v5690)) & 0x3f))
  t131 = (v5711 ^ v5684)
  t132 = (v5718 * v5671)
  t133 = (v5725 ^ v5531)
  t134 = concat(0x0, ((v5758 == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v5762)
  t136 = (v5774 ^ v5772)
  t137 = (v5776 * v5772)
  t138 = (v5787 >> 0x3c)
  t139 = (v5796 >> 0x3a)
  t140 = zext<?>(v5807)
  t141 = (v5800 >> (zext<64>(extract<7:0>(v5789)) & 0x3f))
  t142 = (v5810 ^ v5783)
  t143 = (v5817 * v5772)
  t144 = (v5824 ^ v5531)
  t145 = concat(0x0, ((v5843 == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v5858)
  t147 = (v5888 ^ v5886)
  t148 = (v5890 * v5886)
  t149 = (v5901 >> 0x3c)
  t150 = (v5910 >> 0x3a)
  t151 = zext<?>(v5921)
  t152 = (v5914 >> (zext<64>(extract<7:0>(v5903)) & 0x3f))
  t153 = (v5924 ^ v5897)
  t154 = (v5931 * v5886)
  t155 = (v5938 ^ v5531)
  t156 = (v5960 - v5614)
  t157 = (v6002 + v5983)
  t158 = (v6016 ^ v6012)
  t159 = (v6018 * v6012)
  t160 = (v6029 >> 0x3c)
  t161 = (v6038 >> 0x1e)
  t162 = zext<?>(v6051)
  t163 = (v6044 >> (zext<64>(extract<7:0>(v6031)) & 0x3f))
  t164 = (v6054 ^ v6025)
  t165 = (v6061 * v6012)
  t166 = (v6074 ^ v6072)
  t167 = (v6076 * v6072)
  t168 = (v6087 >> 0x3c)
  t169 = (v6096 >> 0x1e)
  t170 = zext<?>(v6109)
  t171 = (v6102 >> (zext<64>(extract<7:0>(v6089)) & 0x3f))
  t172 = (v6112 ^ v6083)
  t173 = (v6119 * v6072)
  t174 = (v6166 - v6158)
  t175 = (v6126 ^ v6068)
  t176 = concat(0x0, ((v6215 == 1) ? 0x1 : 0x0))
  t177 = (v6221 ^ v6219)
  t178 = (v6223 * v6219)
  t179 = (v6234 >> 0x3c)
  t180 = (v6243 >> 0x1e)
  t181 = zext<?>(v6256)
  t182 = (v6249 >> (zext<64>(extract<7:0>(v6236)) & 0x3f))
  t183 = (v6259 ^ v6230)
  t184 = (v6283 * v6219)
  t185 = (v6290 ^ v6068)
  t186 = concat(0x0, ((v6323 == 1) ? 0x1 : 0x0))
  t187 = (v6329 ^ v6327)
  t188 = (v6331 * v6327)
  t189 = (v6342 >> 0x3c)
  t190 = (v6351 >> 0x1e)
  t191 = zext<?>(v6362)
  t192 = (v6355 >> (zext<64>(extract<7:0>(v6344)) & 0x3f))
  t193 = concat(extract<63:8>(v6270), 0x10)
  t194 = (v6365 ^ v6338)
  t195 = (v6382 * v6327)
  t196 = (v6389 ^ v6068)
  t197 = concat(0x0, ((v6408 == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v6420)
  t199 = (v6014 ^ v6448)
  t200 = (v6450 * v6448)
  t201 = (v6461 >> 0x3c)
  t202 = (v6470 >> 0x1e)
  t203 = zext<?>(v6481)
  t204 = (v6474 >> (zext<64>(extract<7:0>(v6463)) & 0x3f))
  t205 = (v6484 ^ v6457)
  t206 = (v6491 * v6448)
  t207 = (v6498 ^ v6068)
  t208 = (v6520 - v5614)
  t209 = (v6554 + v6546)
  t210 = (v6158 + v3564)
  t211 = (v6580 + v6572)
  t212 = (v6710 - v6923)
  t213 = (v6941 - v6919)
  t214 = (v6965 * v6967)
  t215 = (v6949 + v6969)
  t216 = (v6957 - v6969)
  t217 = (v6931 - v6969)
  t218 = (v7082 - v7075)
  t219 = (v7092 + v7084)
  t220 = (v7102 * v7104)
  t221 = (v7104 + v7094)
  t222 = (v7106 + v7094)
  t223 = (v7075 + v3783)
  t224 = (v7148 - v7180)
  t225 = (v7156 - v7180)
  t226 = (v7172 + v7180)
  t227 = (v7184 * v7219)
  t228 = (v7192 - v7228)
  t229 = (v7200 + v7228)
  t230 = (v7248 + v7240)
  t231 = (v7281 * v7283)
  t232 = (v7360 * v7219)
  t233 = (v7388 + v7368)
  t234 = (v7390 - v7368)
  t235 = (v7488 - v7470)
  t236 = (v7498 + v7490)
  t237 = (v7621 + v7500)
  t238 = (v7568 * v7623)
  t239 = (v7967 & 0xffffffffffffff00)
  t240 = (v7965 | v7969)
  t241 = (v7983 * v7976)
  t242 = (v7989 * v7976)
  t243 = (v7985 + v7995)
  t244 = (v7991 + v7995)
  t245 = (v8013 + v3783)
  t246 = (v8015 + v7470)
  t247 = (v7997 - v7631)
  t248 = (v8005 - v7631)
  t249 = (v7631 + v8023)
  t250 = (v8160 * v8162)
  t251 = (v8162 - v8168)
  t252 = (v8023 - v8196)
  t253 = (v8170 - v8218)
  t254 = (v8234 * v8236)
  t255 = (v8244 - v8214)
  t256 = (v8252 - v8238)
  t257 = (v8226 - v8272)
  t258 = (v8164 - v8196)
  t259 = (v8286 - v8214)
  t260 = (v8294 - v8238)
  t261 = (v8214 + v8196)
  t262 = (v8318 + v8272)
  t263 = (v8379 + v5391)
  t264 = zext<?>(v8395)
  t265 = zext<?>(v8405)
  t266 = zext<?>(v8408)
  t267 = (v8429 + v5942)
  t268 = zext<?>(v8454)
  t269 = zext<?>(v8457)
  t270 = zext<?>(v8470)
  t271 = zext<?>(v8481)
  t272 = zext<?>(v8504)
  t273 = (v8387 >> 0x20)
  t274 = (v8437 >> 0x20)
  t275 = zext<?>(v8548)
  t276 = zext<?>(v8561)
  t277 = zext<?>(v8572)
  t278 = (v8587 + v6502)
  t279 = zext<?>(v8603)
  t280 = zext<?>(v8606)
  t281 = (v8595 >> 0x20)
  t282 = zext<?>(v8657)
  t283 = (v8739 * v8236)
  t284 = (v8729 - v8747)
  t285 = (v8759 + v8751)
  t286 = (v8781 + v8773)
  t287 = (v8803 + v8795)
  t288 = (v8825 + v8817)
  t289 = (v8847 + v8747)
  t290 = (v8895 + v8887)
  t291 = (v8897 + v6618)
  t292 = (v9083 * v9081)
  t293 = (v9089 >> 0x20)
  t294 = (v9098 >> 0x3c)
  t295 = (v9091 >> (zext<64>(extract<7:0>(v9100)) & 0x3f))
  t296 = (v9107 ^ v9085)
  t297 = (v9114 * v9081)
  t298 = (v9121 ^ v8947)
  t299 = (v9145 * v9125)
  t300 = (v9151 ^ v8947)
  t301 = (v9153 ^ v9147)
  t302 = (v9125 * v9079)
  t303 = (v9171 - v9167)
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
  t388 = extract<63:56>(v2792)
  t389 = extract<55:48>(v2792)
  t390 = extract<47:40>(v2792)
  t391 = extract<39:32>(v2792)
  t392 = extract<31:24>(v2792)
  t393 = extract<23:16>(v2792)
  t394 = extract<15:8>(v2792)
  t395 = extract<31:0>(v2818)
  t396 = (v2822 & 0xfffffff)
  t397 = (v2904 & 0xfffffff)
  t398 = extract<31:0>(v2952)
  t399 = (extract<31:0>(v2952) & 0xfffffff)
  t400 = (v2993 & 0xfffffff)
  t401 = extract<63:56>(v2818)
  t402 = extract<55:48>(v2818)
  t403 = extract<47:40>(v2818)
  t404 = extract<39:32>(v2818)
  t405 = extract<31:24>(v2818)
  t406 = extract<23:16>(v2818)
  t407 = extract<15:8>(v2818)
  t408 = (v2996 - v3080)
  t409 = (extract<7:0>(v3109) + (((~(v3171) & ~(v3175)) == 1) ? 0x1 : 0x0))
  t410 = zext<?>(v3295)
  t411 = extract<63:56>(v3577)
  t412 = extract<55:48>(v3577)
  t413 = extract<47:40>(v3577)
  t414 = extract<39:32>(v3577)
  t415 = extract<31:24>(v3577)
  t416 = extract<23:16>(v3577)
  t417 = extract<15:8>(v3577)
  t418 = extract<63:56>(v3590)
  t419 = extract<55:48>(v3590)
  t420 = extract<47:40>(v3590)
  t421 = extract<39:32>(v3590)
  t422 = extract<31:24>(v3590)
  t423 = extract<23:16>(v3590)
  t424 = extract<15:8>(v3590)
  t425 = extract<63:56>(v3616)
  t426 = extract<55:48>(v3616)
  t427 = extract<47:40>(v3616)
  t428 = extract<39:32>(v3616)
  t429 = extract<31:24>(v3616)
  t430 = extract<23:16>(v3616)
  t431 = extract<15:8>(v3616)
  t432 = extract<63:56>(v3644)
  t433 = extract<55:48>(v3644)
  t434 = extract<47:40>(v3644)
  t435 = extract<39:32>(v3644)
  t436 = extract<31:24>(v3644)
  t437 = extract<23:16>(v3644)
  t438 = extract<15:8>(v3644)
  t439 = extract<63:56>(v3683)
  t440 = extract<55:48>(v3683)
  t441 = extract<47:40>(v3683)
  t442 = extract<39:32>(v3683)
  t443 = extract<31:24>(v3683)
  t444 = extract<23:16>(v3683)
  t445 = extract<15:8>(v3683)
  t446 = extract<63:56>(v3696)
  t447 = extract<55:48>(v3696)
  t448 = extract<47:40>(v3696)
  t449 = extract<39:32>(v3696)
  t450 = extract<31:24>(v3696)
  t451 = extract<23:16>(v3696)
  t452 = extract<15:8>(v3696)
  t453 = extract<63:56>(v3762)
  t454 = extract<55:48>(v3762)
  t455 = extract<47:40>(v3762)
  t456 = extract<39:32>(v3762)
  t457 = extract<31:24>(v3762)
  t458 = extract<23:16>(v3762)
  t459 = extract<15:8>(v3762)
  t460 = extract<63:56>(v3785)
  t461 = extract<55:48>(v3785)
  t462 = extract<47:40>(v3785)
  t463 = extract<39:32>(v3785)
  t464 = extract<31:24>(v3785)
  t465 = extract<23:16>(v3785)
  t466 = extract<15:8>(v3785)
  t467 = extract<63:56>(v3783)
  t468 = extract<55:48>(v3783)
  t469 = extract<47:40>(v3783)
  t470 = extract<39:32>(v3783)
  t471 = extract<31:24>(v3783)
  t472 = extract<23:16>(v3783)
  t473 = extract<15:8>(v3783)
  t474 = extract<63:56>(v4000)
  t475 = extract<55:48>(v4000)
  t476 = extract<47:40>(v4000)
  t477 = extract<39:32>(v4000)
  t478 = extract<31:24>(v4000)
  t479 = extract<23:16>(v4000)
  t480 = extract<15:8>(v4000)
  t481 = extract<63:56>(v4229)
  t482 = extract<55:48>(v4229)
  t483 = extract<47:40>(v4229)
  t484 = extract<39:32>(v4229)
  t485 = extract<31:24>(v4229)
  t486 = extract<23:16>(v4229)
  t487 = extract<15:8>(v4229)
  t488 = extract<31:0>(v4954)
  t489 = extract<31:0>(v5045)
  t490 = extract<31:0>(v5117)
  t491 = extract<31:0>(v5238)
  t492 = (v5284 - v5291)
  t493 = extract<31:0>(v5329)
  t494 = (((v5217 == 1) ? 0x1 : 0x0) & 0x1)
  t495 = zext<?>(v5357)
  t496 = (extract<31:0>(v5310) & v5358)
  t497 = extract<63:56>(v5362)
  t498 = extract<55:48>(v5362)
  t499 = extract<47:40>(v5362)
  t500 = extract<39:32>(v5362)
  t501 = extract<31:24>(v5361)
  t502 = extract<23:16>(v5361)
  t503 = extract<15:8>(v5361)
  t504 = extract<63:56>(v5391)
  t505 = extract<55:48>(v5391)
  t506 = extract<47:40>(v5391)
  t507 = extract<39:32>(v5391)
  t508 = extract<31:24>(v5391)
  t509 = extract<23:16>(v5391)
  t510 = extract<15:8>(v5391)
  t511 = extract<31:0>(v5454)
  t512 = extract<31:0>(v5554)
  t513 = (v5635 - v5642)
  t514 = extract<31:0>(v5659)
  t515 = ((v5657 == 1) ? 0x1 : 0x0)
  t516 = extract<31:0>(v5690)
  t517 = (v5736 - v5743)
  t518 = extract<31:0>(v5760)
  t519 = ((v5758 == 1) ? 0x1 : 0x0)
  t520 = extract<31:0>(v5789)
  t521 = (v5828 - v5835)
  t522 = ((v5843 == 1) ? 0x1 : 0x0)
  t523 = extract<31:0>(v5847)
  t524 = (v5762 & extract<31:0>(v5847))
  t525 = extract<31:0>(v5903)
  t526 = extract<63:56>(v5942)
  t527 = extract<55:48>(v5942)
  t528 = extract<47:40>(v5942)
  t529 = extract<39:32>(v5942)
  t530 = extract<31:24>(v5942)
  t531 = extract<23:16>(v5942)
  t532 = extract<15:8>(v5942)
  t533 = extract<63:56>(v5614)
  t534 = extract<55:48>(v5614)
  t535 = extract<47:40>(v5614)
  t536 = extract<39:32>(v5614)
  t537 = extract<31:24>(v5614)
  t538 = extract<23:16>(v5614)
  t539 = extract<15:8>(v5614)
  t540 = extract<31:0>(v6031)
  t541 = extract<31:0>(v6089)
  t542 = (v6193 - v6200)
  t543 = extract<31:0>(v6236)
  t544 = (v6301 - v6308)
  t545 = extract<31:0>(v6344)
  t546 = (v6393 - v6400)
  t547 = (extract<31:0>(v6418) & extract<31:0>(v6325))
  t548 = extract<31:0>(v6463)
  t549 = extract<63:56>(v6502)
  t550 = extract<55:48>(v6502)
  t551 = extract<47:40>(v6502)
  t552 = extract<39:32>(v6502)
  t553 = extract<31:24>(v6502)
  t554 = extract<23:16>(v6502)
  t555 = extract<15:8>(v6502)
  t556 = extract<63:56>(v6618)
  t557 = extract<55:48>(v6618)
  t558 = extract<47:40>(v6618)
  t559 = extract<39:32>(v6618)
  t560 = extract<31:24>(v6618)
  t561 = extract<23:16>(v6618)
  t562 = extract<15:8>(v6618)
  t563 = extract<63:56>(v7054)
  t564 = extract<55:48>(v7054)
  t565 = extract<47:40>(v7054)
  t566 = extract<39:32>(v7054)
  t567 = extract<31:24>(v7054)
  t568 = extract<23:16>(v7054)
  t569 = extract<15:8>(v7054)
  t570 = extract<63:56>(v7262)
  t571 = extract<55:48>(v7262)
  t572 = extract<47:40>(v7262)
  t573 = extract<39:32>(v7262)
  t574 = extract<31:24>(v7262)
  t575 = extract<23:16>(v7262)
  t576 = extract<15:8>(v7262)
  t577 = extract<63:56>(v7293)
  t578 = extract<55:48>(v7293)
  t579 = extract<47:40>(v7293)
  t580 = extract<39:32>(v7293)
  t581 = extract<31:24>(v7293)
  t582 = extract<23:16>(v7293)
  t583 = extract<15:8>(v7293)
  t584 = extract<63:56>(v7500)
  t585 = extract<55:48>(v7500)
  t586 = extract<47:40>(v7500)
  t587 = extract<39:32>(v7500)
  t588 = extract<31:24>(v7500)
  t589 = extract<23:16>(v7500)
  t590 = extract<15:8>(v7500)
  t591 = extract<63:56>(v7880)
  t592 = extract<55:48>(v7880)
  t593 = extract<47:40>(v7880)
  t594 = extract<39:32>(v7880)
  t595 = extract<31:24>(v7880)
  t596 = extract<23:16>(v7880)
  t597 = extract<15:8>(v7880)
  t598 = extract<63:56>(v7893)
  t599 = extract<55:48>(v7893)
  t600 = extract<47:40>(v7893)
  t601 = extract<39:32>(v7893)
  t602 = extract<31:24>(v7893)
  t603 = extract<23:16>(v7893)
  t604 = extract<15:8>(v7893)
  t605 = extract<63:56>(v7906)
  t606 = extract<55:48>(v7906)
  t607 = extract<47:40>(v7906)
  t608 = extract<39:32>(v7906)
  t609 = extract<31:24>(v7906)
  t610 = extract<23:16>(v7906)
  t611 = extract<15:8>(v7906)
  t612 = extract<63:56>(v7919)
  t613 = extract<55:48>(v7919)
  t614 = extract<47:40>(v7919)
  t615 = extract<39:32>(v7919)
  t616 = extract<31:24>(v7919)
  t617 = extract<23:16>(v7919)
  t618 = extract<15:8>(v7919)
  t619 = extract<63:56>(v7418)
  t620 = extract<55:48>(v7418)
  t621 = extract<47:40>(v7418)
  t622 = extract<39:32>(v7418)
  t623 = extract<31:24>(v7418)
  t624 = extract<23:16>(v7418)
  t625 = extract<15:8>(v7418)
  t626 = extract<63:56>(v8081)
  t627 = extract<55:48>(v8081)
  t628 = extract<47:40>(v8081)
  t629 = extract<39:32>(v8081)
  t630 = extract<31:24>(v8081)
  t631 = extract<23:16>(v8081)
  t632 = extract<15:8>(v8081)
  t633 = extract<63:56>(v8141)
  t634 = extract<55:48>(v8141)
  t635 = extract<47:40>(v8141)
  t636 = extract<39:32>(v8141)
  t637 = extract<31:24>(v8141)
  t638 = extract<23:16>(v8141)
  t639 = extract<15:8>(v8141)
  t640 = extract<63:56>(v8356)
  t641 = extract<55:48>(v8356)
  t642 = extract<47:40>(v8356)
  t643 = extract<39:32>(v8356)
  t644 = extract<31:24>(v8356)
  t645 = extract<23:16>(v8356)
  t646 = extract<15:8>(v8356)
  t647 = (v8405 & extract<31:0>(v5760))
  t648 = extract<31:0>(v8437)
  t649 = (v8454 - extract<31:0>(v8387))
  t650 = extract<31:0>(v8387)
  t651 = (0x5030e9c5 - v8470)
  t652 = (0xd1b432a5 - v8470)
  t653 = extract<31:24>(v8387)
  t654 = extract<23:16>(v8387)
  t655 = extract<15:8>(v8387)
  t656 = (extract<31:0>(v8541) - extract<31:0>(v8534))
  t657 = extract<31:0>(v8534)
  t658 = (0x6b1275c6 - v8561)
  t659 = extract<31:0>(v8595)
  t660 = (v8603 - v8561)
  t661 = extract<31:24>(v8534)
  t662 = extract<23:16>(v8534)
  t663 = extract<15:8>(v8534)
  t664 = extract<7:0>(v8534)
  t665 = (extract<31:0>(v8650) + 0xcb14d8c0)
  t666 = extract<63:56>(v8953)
  t667 = extract<55:48>(v8953)
  t668 = extract<47:40>(v8953)
  t669 = extract<39:32>(v8953)
  t670 = extract<31:24>(v8953)
  t671 = extract<23:16>(v8953)
  t672 = extract<15:8>(v8953)
  t673 = extract<63:56>(v8961)
  t674 = extract<55:48>(v8961)
  t675 = extract<47:40>(v8961)
  t676 = extract<39:32>(v8961)
  t677 = extract<31:24>(v8961)
  t678 = extract<23:16>(v8961)
  t679 = extract<15:8>(v8961)
  t680 = extract<63:56>(v8993)
  t681 = extract<55:48>(v8993)
  t682 = extract<47:40>(v8993)
  t683 = extract<39:32>(v8993)
  t684 = extract<31:24>(v8993)
  t685 = extract<23:16>(v8993)
  t686 = extract<15:8>(v8993)
  t687 = extract<63:56>(v8991)
  t688 = extract<55:48>(v8991)
  t689 = extract<47:40>(v8991)
  t690 = extract<39:32>(v8991)
  t691 = extract<31:24>(v8991)
  t692 = extract<23:16>(v8991)
  t693 = extract<15:8>(v8991)
  t694 = extract<63:56>(v9077)
  t695 = extract<55:48>(v9077)
  t696 = extract<47:40>(v9077)
  t697 = extract<39:32>(v9077)
  t698 = extract<31:24>(v9077)
  t699 = extract<23:16>(v9077)
  t700 = extract<15:8>(v9077)
  t701 = extract<7:0>(v9173)
  t702 = (0x2 * extract<7:0>(v9173))
  t703 = (0x3 * extract<7:0>(v9173))
  t704 = (0x4 * extract<7:0>(v9173))
  t705 = (0x5 * extract<7:0>(v9173))
  t706 = (0x6 * extract<7:0>(v9173))
  t707 = (0x7 * extract<7:0>(v9173))
  t708 = (0x8 * extract<7:0>(v9173))
  t709 = (0x9 * extract<7:0>(v9173))
  t710 = (0xa * extract<7:0>(v9173))
  t711 = (0xb * extract<7:0>(v9173))
  t712 = (0xc * extract<7:0>(v9173))
  t713 = (0xd * extract<7:0>(v9173))
  t714 = (0xe * extract<7:0>(v9173))
  t715 = (0xf * extract<7:0>(v9173))
  t716 = (0x10 * extract<7:0>(v9173))
  t717 = (0x11 * extract<7:0>(v9173))
  t718 = (0x12 * extract<7:0>(v9173))
  t719 = (0x13 * extract<7:0>(v9173))
  t720 = (0x14 * extract<7:0>(v9173))
  t721 = (0x15 * extract<7:0>(v9173))
  t722 = (0x16 * extract<7:0>(v9173))
  t723 = (0x17 * extract<7:0>(v9173))
  t724 = (0x18 * extract<7:0>(v9173))
  t725 = (0x19 * extract<7:0>(v9173))
  t726 = (0x1a * extract<7:0>(v9173))
  t727 = (0x1b * extract<7:0>(v9173))
  t728 = (0x1c * extract<7:0>(v9173))
  t729 = (0x1d * extract<7:0>(v9173))
  t730 = (0x1e * extract<7:0>(v9173))
  t731 = (0x1f * extract<7:0>(v9173))
  t732 = (0x20 * extract<7:0>(v9173))
  t733 = (0x21 * extract<7:0>(v9173))
  t734 = (0x22 * extract<7:0>(v9173))
  t735 = (0x23 * extract<7:0>(v9173))
  t736 = (0x24 * extract<7:0>(v9173))
  t737 = (0x25 * extract<7:0>(v9173))
  t738 = (0x26 * extract<7:0>(v9173))
  t739 = (0x27 * extract<7:0>(v9173))
  t740 = (0x28 * extract<7:0>(v9173))
  t741 = (0x29 * extract<7:0>(v9173))
  t742 = (0x2a * extract<7:0>(v9173))
  t743 = (0x2b * extract<7:0>(v9173))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140136851: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1408768e3: mov rbp, rsp
    rbp = v2770;

    // 0x1408768ed: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x1408768f9: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x140876905: mov r13, qword ptr [r12 + 0x158]
    r13 = v2059;

    // 0x140876912: mov eax, r13d
    rax = t1;

    // 0x140876915: and eax, ecx
    rax = t2;

    // 0x140876921: mov rsi, r9
    rsi = v2792;

    // 0x140876924: and rsi, rdx
    rsi = t3;

    // 0x14087692e: mov rdi, r9
    rdi = v2792;

    // 0x140876931: shr rdi, 0x2a
    rdi = t4;

    // 0x140876939: mov rsi, r10
    rsi = v2805;

    // 0x14087694a: add rsi, rdx
    rsi = v2851;

    // 0x14087694d: lea edx, [rsi + r13]
    rdx = t5;

    // 0x140876951: mov ebx, edx
    rbx = t5;

    // 0x140876953: and ebx, ecx
    rbx = t6;

    // 0x14087695c: sub edx, edi
    rdx = t5;

    // 0x14087695e: and edx, ecx
    rdx = t7;

    // 0x140876960: mov r10, r13
    r10 = v2818;

    // 0x140876963: shr r10, 0x1c
    r10 = t8;

    // 0x140876967: mov r9, rsi
    r9 = v2896;

    // 0x14087696e: mov rdi, r13
    rdi = v2818;

    // 0x140876971: shr rdi, 0x1b
    rdi = t9;

    // 0x140876975: mov r8, rsi
    r8 = v2896;

    // 0x14087697f: lea r11d, [r9 + r10]
    r11 = t10;

    // 0x140876983: and r10d, ecx
    r10 = t11;

    // 0x140876995: add r11d, edi
    r11 = t10;

    // 0x140876998: mov r14d, r11d
    r14 = t10;

    // 0x14087699b: sub r11d, r8d
    r11 = t10;

    // 0x14087699e: sub r11d, eax
    r11 = t10;

    // 0x1408769a1: mov r15d, r11d
    r15 = t10;

    // 0x1408769a4: shl r11, 0x1c
    r11 = t12;

    // 0x1408769a8: or rdx, r11
    rdx = t13;

    // 0x1408769ab: and r14d, ecx
    r14 = t14;

    // 0x1408769ae: and r15d, ecx
    r15 = t15;

    // 0x1408769b1: mov rbx, r13
    rbx = v2818;

    // 0x1408769bb: shr rbx, 0x38
    rbx = t16;

    // 0x1408769bf: mov r11, rsi
    r11 = v2896;

    // 0x1408769c6: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x1408769ea: seta r10b
    r10 = t17;

    // 0x1408769ff: or dil, r10b
    rdi = t18;

    // 0x140876a26: add r11b, bl
    r11 = t19;

    // 0x140876a29: add r11b, dil
    r11 = t20;

    // 0x140876a2c: add r11b, al
    r11 = t20;

    // 0x140876a2f: movzx eax, r11b
    rax = t21;

    // 0x140876a33: shl rax, 0x38
    rax = t22;

    // 0x140876a41: and rdx, rsi
    rdx = t23;

    // 0x140876a44: or rdx, rax
    rdx = t24;

    // 0x140876a7c: mov rdi, r14
    rdi = v3371;

    // 0x140876a7f: sub rdi, rdx
    rdi = t25;

    // 0x140876a82: mov r8, rdi
    r8 = v3375;

    // 0x140876a85: imul r8, r12
    r8 = v3383;

    // 0x140876ab8: mov r11, r10
    r11 = v3436;

    // 0x140876acc: mov rax, rcx
    rax = v3125;

    // 0x140876acf: mov r15, qword ptr [rbp - 0xd0]
    r15 = v2673;

    // 0x140876ad6: mov rbx, qword ptr [r15 + 0x120]
    rbx = v2057;

    // 0x140876add: add r9, rbx
    r9 = t26;

    // 0x140876ae0: sub r9, rdx
    r9 = t27;

    // 0x140876ae3: sub r9, r8
    r9 = t28;

    // 0x140876af0: add r10, r9
    r10 = t29;

    // 0x140876af3: lea r9, [r8 + rdx]
    r9 = t30;

    // 0x140876afb: add r9, r10
    r9 = v3500;

    // 0x140876b16: sub rdi, r8
    rdi = t31;

    // 0x140876b19: sub rdi, r10
    rdi = v3544;

    // 0x140876b20: mov rdx, qword ptr [r15]
    rdx = v2710;

    // 0x140876b2a: mov rdx, qword ptr [r15 + 8]
    rdx = v2048;

    // 0x140876b35: mov rdx, qword ptr [r15 + 0x30]
    rdx = v2050;

    // 0x140876b48: mov rdx, qword ptr [r15 + 0x50]
    rdx = v2054;

    // 0x140876b53: mov rdx, qword ptr [r15 + 0xa8]
    rdx = v2315;

    // 0x140876b5a: mov r10, qword ptr [r15 + 0xc0]
    r10 = v2390;

    // 0x140876b68: mov r10, qword ptr [r15 + 0xe8]
    r10 = v2051;

    // 0x140876b8f: mov r10, qword ptr [r15 + 0x150]
    r10 = v2403;

    // 0x140876b9d: mov r10, qword ptr [r15 + 0x170]
    r10 = v2049;

    // 0x140876bbc: mov rdi, r14
    rdi = v3371;

    // 0x140876bbf: sub rdi, rbx
    rdi = t32;

    // 0x140876bc2: mov r8, rdi
    r8 = v3722;

    // 0x140876bc5: sub r8, r15
    r8 = t33;

    // 0x140876bd2: add r9, r8
    r9 = t34;

    // 0x140876bd5: imul r9, r12
    r9 = v3742;

    // 0x140876bd9: add r15, rbx
    r15 = t35;

    // 0x140876bdc: add r15, r9
    r15 = t36;

    // 0x140876be3: mov r8, rbx
    r8 = v3464;

    // 0x140876be6: mov r13, rbx
    r13 = v3464;

    // 0x140876be9: neg r8
    r8 = t37;

    // 0x140876bf0: mov r9, r10
    r9 = v3709;

    // 0x140876c04: mov r8, r9
    r8 = v3804;

    // 0x140876c07: mov r15, r9
    r15 = v3804;

    // 0x140876c22: or r10, r8
    r10 = v3825;

    // 0x140876c25: mov r8, r15
    r8 = v3834;

    // 0x140876c3e: or r10, rcx
    r10 = v3914;

    // 0x140876c52: mov rcx, rdi
    rcx = v3722;

    // 0x140876c55: sub rcx, r8
    rcx = t38;

    // 0x140876c62: add rsi, rcx
    rsi = t39;

    // 0x140876c65: imul rsi, r12
    rsi = v3969;

    // 0x140876c70: add r8, r13
    r8 = t40;

    // 0x140876c73: add r8, rsi
    r8 = t41;

    // 0x140876cc3: imul rcx, r12
    rcx = v4047;

    // 0x140876cc7: mov r11, r12
    r11 = v3369;

    // 0x140876cca: mov r9, r15
    r9 = v3834;

    // 0x140876ce6: mov r10, rsi
    r10 = v4120;

    // 0x140876ce9: sub r10, r13
    r10 = t42;

    // 0x140876cec: add r10, r8
    r10 = t43;

    // 0x140876cf3: sub r10, rcx
    r10 = t44;

    // 0x140876cf6: add r10, r9
    r10 = v4153;

    // 0x140876cf9: add rsi, rdi
    rsi = t45;

    // 0x140876cfc: sub rsi, rcx
    rsi = t46;

    // 0x140876cff: add rbx, r13
    rbx = t47;

    // 0x140876d02: add rbx, rcx
    rbx = t48;

    // 0x140876d05: mov r8, qword ptr [rbp - 0x80]
    r8 = v3436;

    // 0x140876d0d: sub rsi, r10
    rsi = v4177;

    // 0x140876d10: add rbx, r10
    rbx = v4193;

    // 0x140876d13: mov r12, qword ptr [rbp - 0x78]
    r12 = v3531;

    // 0x140876d1b: add rbx, rsi
    rbx = v4215;

    // 0x140876d3c: mov r13, rax
    r13 = v3460;

    // 0x140876d4f: imul rdi, r11
    rdi = v4278;

    // 0x140876d7a: sub r14, rsi
    r14 = v4329;

    // 0x140876d90: add rdi, rsi
    rdi = v4363;

    // 0x140876d97: add rdi, rcx
    rdi = v4371;

    // 0x140876dcb: imul rdx, r11
    rdx = v4430;

    // 0x140876e0a: add rcx, rsi
    rcx = v4495;

    // 0x140876e1e: mov rdi, r15
    rdi = v3834;

    // 0x140876e21: xor rdi, rsi
    rdi = v4526;

    // 0x140876e28: mov rdx, rdi
    rdx = v4537;

    // 0x140876e3e: mov r8, rdi
    r8 = v4537;

    // 0x140876e4b: xor r8, rdi
    r8 = v4537;

    // 0x140876e5c: mov r10, r15
    r10 = v3834;

    // 0x140876e5f: xor r10, rsi
    r10 = v4609;

    // 0x140876e66: mov rdx, r10
    rdx = v4620;

    // 0x140876e6d: mov rdi, r10
    rdi = v4620;

    // 0x140876e7a: xor rdi, r10
    rdi = v4620;

    // 0x140876e9b: mov r10, r15
    r10 = v3834;

    // 0x140876e9e: xor r10, r8
    r10 = v4681;

    // 0x140876ea5: mov rdx, r10
    rdx = v4692;

    // 0x140876eac: mov rbx, r10
    rbx = v4692;

    // 0x140876eb9: xor rbx, r10
    rbx = v4692;

    // 0x140876eda: mov rbx, r15
    rbx = v3834;

    // 0x140876edd: mov rsi, r15
    rsi = v3834;

    // 0x140876ee7: xor rbx, r10
    rbx = v4752;

    // 0x140876eee: mov rdx, rbx
    rdx = v4776;

    // 0x140876ef5: mov r15, rbx
    r15 = v4776;

    // 0x140876f02: xor r15, rbx
    r15 = v4776;

    // 0x140876f2b: mov r10, rsi
    r10 = v4756;

    // 0x140876f2e: xor r10, r8
    r10 = v4852;

    // 0x140876f35: mov rdx, r10
    rdx = v4863;

    // 0x140876f3c: mov r15, r10
    r15 = v4863;

    // 0x140876f49: xor r15, r10
    r15 = v4863;

    // 0x140876f65: mov rsi, rcx
    rsi = v4931;

    // 0x140876f72: mov r12, qword ptr [rbp - 0x100]
    r12 = v3616;

    // 0x140876f79: mov r10, r12
    r10 = v4937;

    // 0x140876f7c: xor r10, r8
    r10 = t49;

    // 0x140876f7f: imul r10, r8
    r10 = t50;

    // 0x140876f83: mov rdx, r10
    rdx = v4948;

    // 0x140876f86: shr rdx, 0x3c
    rdx = t51;

    // 0x140876f91: mov rdi, r10
    rdi = v4948;

    // 0x140876f96: shr rdi, cl
    rdi = t52;

    // 0x140876f99: mov ecx, edx
    rcx = t53;

    // 0x140876f9b: shr rdi, cl
    rdi = t54;

    // 0x140876fa7: xor rdi, r10
    rdi = t55;

    // 0x140876faa: imul rdi, r8
    rdi = t56;

    // 0x140876fb8: mov r10, r12
    r10 = v4937;

    // 0x140876fbb: xor r10, r8
    r10 = t57;

    // 0x140876fbe: imul r10, r8
    r10 = t58;

    // 0x140876fc2: mov rdx, r10
    rdx = v5039;

    // 0x140876fc5: shr rdx, 0x3c
    rdx = t59;

    // 0x140876fc9: mov rbx, r10
    rbx = v5039;

    // 0x140876fce: shr rbx, cl
    rbx = t60;

    // 0x140876fd1: mov ecx, edx
    rcx = t61;

    // 0x140876fd3: shr rbx, cl
    rbx = t62;

    // 0x140876fd6: xor rbx, r10
    rbx = t63;

    // 0x140876fd9: imul rbx, r8
    rbx = t64;

    // 0x140876fdd: xor rbx, rdi
    rbx = t65;

    // 0x140876fea: xor r8, rbx
    r8 = t66;

    // 0x140876ff7: mov rbx, r12
    rbx = v4937;

    // 0x140876ffa: xor rbx, r10
    rbx = t67;

    // 0x140876ffd: imul rbx, r10
    rbx = t68;

    // 0x140877001: mov rdx, rbx
    rdx = v5111;

    // 0x140877004: shr rdx, 0x3c
    rdx = t69;

    // 0x140877008: mov r15, rbx
    r15 = v5111;

    // 0x14087700d: shr r15, cl
    r15 = t70;

    // 0x140877010: mov ecx, edx
    rcx = t71;

    // 0x140877012: shr r15, cl
    r15 = t72;

    // 0x140877015: xor r15, rbx
    r15 = t73;

    // 0x140877018: imul r15, r10
    r15 = t74;

    // 0x14087701c: xor r15, rdi
    r15 = t75;

    // 0x140877029: xor rcx, r15
    rcx = t76;

    // 0x140877040: sub r10, r9
    r10 = v5185;

    // 0x14087704d: imul r10, rdx
    r10 = v5187;

    // 0x140877051: or rcx, r8
    rcx = t77;

    // 0x140877054: sete bl
    rbx = t78;

    // 0x140877061: mov rdx, r12
    rdx = v4937;

    // 0x140877064: xor rdx, rsi
    rdx = t79;

    // 0x140877067: imul rdx, rsi
    rdx = t80;

    // 0x14087706b: mov r8, rdx
    r8 = v5232;

    // 0x14087706e: shr r8, 0x3c
    r8 = t81;

    // 0x140877072: mov r15, rdx
    r15 = v5232;

    // 0x140877077: shr r15, cl
    r15 = t82;

    // 0x14087707a: mov ecx, r8d
    rcx = t83;

    // 0x14087707d: shr r15, cl
    r15 = t84;

    // 0x140877080: and bl, r11b
    rbx = t85;

    // 0x140877083: xor r15, rdx
    r15 = t86;

    // 0x140877086: imul r15, rsi
    r15 = t87;

    // 0x14087708a: xor r15, rdi
    r15 = t88;

    // 0x14087709c: sete dl
    rdx = t89;

    // 0x14087709f: mov r11, rdx
    r11 = v5308;

    // 0x1408770ac: mov r8, r12
    r8 = v4937;

    // 0x1408770af: xor r8, rsi
    r8 = t90;

    // 0x1408770b2: imul r8, rsi
    r8 = t91;

    // 0x1408770b6: mov rdx, r8
    rdx = v5323;

    // 0x1408770b9: shr rdx, 0x3c
    rdx = t92;

    // 0x1408770bd: mov r14, r8
    r14 = v5323;

    // 0x1408770c2: shr r14, cl
    r14 = t93;

    // 0x1408770c5: mov ecx, edx
    rcx = t94;

    // 0x1408770c7: shr r14, cl
    r14 = t95;

    // 0x1408770ca: movzx eax, bl
    rax = t96;

    // 0x1408770cd: and r11d, eax
    r11 = t97;

    // 0x1408770d7: xor r14, r8
    r14 = t98;

    // 0x1408770da: imul r14, rsi
    r14 = t99;

    // 0x1408770de: xor r14, rdi
    r14 = t100;

    // 0x1408770e8: add r10, r9
    r10 = v5208;

    // 0x1408770eb: mov rax, r14
    rax = v5391;

    // 0x1408770ee: sub rax, r10
    rax = t101;

    // 0x1408770fb: add rsi, rax
    rsi = t102;

    // 0x140877108: mov r8, r12
    r8 = v4937;

    // 0x14087710b: xor r8, rdi
    r8 = t103;

    // 0x14087710e: imul r8, rdi
    r8 = t104;

    // 0x140877112: mov rdx, r8
    rdx = v5448;

    // 0x140877115: shr rdx, 0x3c
    rdx = t105;

    // 0x140877124: mov r14, r8
    r14 = v5448;

    // 0x140877129: shr r14, cl
    r14 = t106;

    // 0x14087712c: mov ecx, edx
    rcx = t107;

    // 0x14087712e: shr r14, cl
    r14 = t108;

    // 0x140877131: imul rsi, r11
    rsi = t109;

    // 0x140877135: add rsi, r10
    rsi = t110;

    // 0x140877138: mov r10, rsi
    r10 = v5514;

    // 0x14087713b: xor r14, r8
    r14 = t111;

    // 0x14087713e: imul r14, rdi
    r14 = t112;

    // 0x14087714c: mov r8, r12
    r8 = v4937;

    // 0x14087714f: mov r11, r12
    r11 = v4937;

    // 0x140877152: xor r8, rdi
    r8 = t113;

    // 0x140877155: imul r8, rdi
    r8 = t114;

    // 0x140877159: mov rdx, r8
    rdx = v5548;

    // 0x14087715c: shr rdx, 0x3c
    rdx = t115;

    // 0x140877160: mov r9, r8
    r9 = v5548;

    // 0x140877165: shr r9, cl
    r9 = t116;

    // 0x140877168: mov ecx, edx
    rcx = t117;

    // 0x14087716a: shr r9, cl
    r9 = t118;

    // 0x14087716d: xor r9, r8
    r9 = t119;

    // 0x140877170: imul r9, rdi
    r9 = t120;

    // 0x140877174: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3436;

    // 0x140877187: sub rdx, r10
    rdx = t121;

    // 0x14087718a: mov r12, r10
    r12 = v5522;

    // 0x140877198: mov r15, rdx
    r15 = v5629;

    // 0x14087719b: xor r9, r14
    r9 = t122;

    // 0x1408771ad: sete dl
    rdx = t123;

    // 0x1408771b0: mov ebx, edx
    rbx = t124;

    // 0x1408771c2: mov r13, r11
    r13 = v5539;

    // 0x1408771c5: mov r9, r11
    r9 = v5539;

    // 0x1408771c8: xor r9, rdi
    r9 = t125;

    // 0x1408771cb: imul r9, rdi
    r9 = t126;

    // 0x1408771cf: mov rdx, r9
    rdx = v5684;

    // 0x1408771d2: shr rdx, 0x3c
    rdx = t127;

    // 0x1408771d6: mov r10, r9
    r10 = v5684;

    // 0x1408771db: shr r10, cl
    r10 = t128;

    // 0x1408771de: mov ecx, edx
    rcx = t129;

    // 0x1408771e0: shr r10, cl
    r10 = t130;

    // 0x1408771e3: xor r10, r9
    r10 = t131;

    // 0x1408771e6: imul r10, rdi
    r10 = t132;

    // 0x1408771ec: xor r10, r14
    r10 = t133;

    // 0x1408771fe: sete dl
    rdx = t134;

    // 0x140877201: mov esi, edx
    rsi = t135;

    // 0x140877213: mov r9, r11
    r9 = v5539;

    // 0x140877216: xor r9, rdi
    r9 = t136;

    // 0x140877219: imul r9, rdi
    r9 = t137;

    // 0x14087721d: mov rdx, r9
    rdx = v5783;

    // 0x140877220: shr rdx, 0x3c
    rdx = t138;

    // 0x140877224: mov r10, r9
    r10 = v5783;

    // 0x140877229: shr r10, cl
    r10 = t139;

    // 0x14087722c: mov ecx, edx
    rcx = t140;

    // 0x14087722e: shr r10, cl
    r10 = t141;

    // 0x140877231: xor r10, r9
    r10 = t142;

    // 0x140877234: imul r10, rdi
    r10 = t143;

    // 0x140877238: xor r10, r14
    r10 = t144;

    // 0x14087724d: sete dl
    rdx = t145;

    // 0x140877256: mov ecx, esi
    rcx = t135;

    // 0x140877258: and ecx, edx
    rcx = t146;

    // 0x14087725c: mov rsi, rcx
    rsi = v5866;

    // 0x14087726d: mov r9, r11
    r9 = v5539;

    // 0x140877270: xor r9, rdi
    r9 = t147;

    // 0x140877273: imul r9, rdi
    r9 = t148;

    // 0x140877277: mov rdx, r9
    rdx = v5897;

    // 0x14087727a: shr rdx, 0x3c
    rdx = t149;

    // 0x14087727e: mov r8, r9
    r8 = v5897;

    // 0x140877283: shr r8, cl
    r8 = t150;

    // 0x140877286: mov ecx, edx
    rcx = t151;

    // 0x140877288: shr r8, cl
    r8 = t152;

    // 0x14087728b: xor r8, r9
    r8 = t153;

    // 0x14087728e: imul r8, rdi
    r8 = t154;

    // 0x140877292: xor r8, r14
    r8 = t155;

    // 0x14087729c: mov rax, r8
    rax = v5942;

    // 0x14087729f: sub rax, r12
    rax = t156;

    // 0x1408772a2: mov r11, r12
    r11 = v5614;

    // 0x1408772ac: sub rax, r15
    rax = v5962;

    // 0x1408772c0: add r12, rax
    r12 = t157;

    // 0x1408772cd: mov r8, r13
    r8 = v5673;

    // 0x1408772d0: mov r9, r13
    r9 = v5673;

    // 0x1408772d3: xor r9, rdi
    r9 = t158;

    // 0x1408772d6: imul r9, rdi
    r9 = t159;

    // 0x1408772da: mov rax, r9
    rax = v6025;

    // 0x1408772dd: shr rax, 0x3c
    rax = t160;

    // 0x1408772e1: mov r14, r9
    r14 = v6025;

    // 0x1408772e4: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4552;

    // 0x1408772ed: shr r14, cl
    r14 = t161;

    // 0x1408772f0: mov ecx, eax
    rcx = t162;

    // 0x1408772f2: shr r14, cl
    r14 = t163;

    // 0x1408772f5: xor r14, r9
    r14 = t164;

    // 0x1408772f8: imul r14, rdi
    r14 = t165;

    // 0x140877306: mov r10, r13
    r10 = v5673;

    // 0x140877309: xor r10, rbx
    r10 = t166;

    // 0x14087730c: imul r10, rbx
    r10 = t167;

    // 0x140877310: mov rax, r10
    rax = v6083;

    // 0x140877313: shr rax, 0x3c
    rax = t168;

    // 0x140877317: mov r9, r10
    r9 = v6083;

    // 0x14087731c: mov rdi, rdx
    rdi = v6040;

    // 0x14087731f: shr r9, cl
    r9 = t169;

    // 0x140877322: mov ecx, eax
    rcx = t170;

    // 0x140877324: shr r9, cl
    r9 = t171;

    // 0x140877327: xor r9, r10
    r9 = t172;

    // 0x14087732a: imul r9, rbx
    r9 = t173;

    // 0x140877339: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3531;

    // 0x140877346: add rbx, r11
    rbx = v5970;

    // 0x140877353: sub r10, rbx
    r10 = t174;

    // 0x140877361: xor r9, r14
    r9 = t175;

    // 0x140877374: sete r15b
    r15 = t176;

    // 0x140877382: mov rax, r13
    rax = v5673;

    // 0x140877385: xor rax, r11
    rax = t177;

    // 0x140877388: imul rax, r11
    rax = t178;

    // 0x14087738c: mov rdx, rax
    rdx = v6230;

    // 0x14087738f: shr rdx, 0x3c
    rdx = t179;

    // 0x140877393: mov r9, rax
    r9 = v6230;

    // 0x140877398: mov r12, rdi
    r12 = v6100;

    // 0x14087739b: shr r9, cl
    r9 = t180;

    // 0x14087739e: mov ecx, edx
    rcx = t181;

    // 0x1408773a0: shr r9, cl
    r9 = t182;

    // 0x1408773ad: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3930;

    // 0x1408773b1: mov r13, qword ptr [rbp - 0x10]
    r13 = v3762;

    // 0x1408773b9: xor r9, rax
    r9 = t183;

    // 0x1408773bc: imul r9, r11
    r9 = t184;

    // 0x1408773c3: xor r9, r14
    r9 = t185;

    // 0x1408773d5: sete dil
    rdi = t186;

    // 0x1408773e3: mov rax, r8
    rax = v6014;

    // 0x1408773e6: xor rax, rsi
    rax = t187;

    // 0x1408773e9: imul rax, rsi
    rax = t188;

    // 0x1408773ed: mov rdx, rax
    rdx = v6338;

    // 0x1408773f0: shr rdx, 0x3c
    rdx = t189;

    // 0x1408773f4: mov r9, rax
    r9 = v6338;

    // 0x1408773fa: shr r9, cl
    r9 = t190;

    // 0x1408773fd: mov ecx, edx
    rcx = t191;

    // 0x1408773ff: shr r9, cl
    r9 = t192;

    // 0x14087740c: mov rdx, qword ptr [rbp - 8]
    rdx = v4000;

    // 0x140877410: mov r13b, byte ptr [rbp - 0x40]
    r13 = t193;

    // 0x140877418: xor r9, rax
    r9 = t194;

    // 0x14087741b: imul r9, rsi
    r9 = t195;

    // 0x14087741f: xor r9, r14
    r9 = t196;

    // 0x140877439: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4229;

    // 0x140877446: sete al
    rax = t197;

    // 0x140877449: and eax, edi
    rax = t198;

    // 0x14087744e: mov r15, rax
    r15 = v6428;

    // 0x14087745f: xor r8, rdx
    r8 = t199;

    // 0x140877462: imul r8, rdx
    r8 = t200;

    // 0x140877466: mov rax, r8
    rax = v6457;

    // 0x140877469: shr rax, 0x3c
    rax = t201;

    // 0x14087746d: mov rdi, r8
    rdi = v6457;

    // 0x140877473: shr rdi, cl
    rdi = t202;

    // 0x140877476: mov ecx, eax
    rcx = t203;

    // 0x140877478: shr rdi, cl
    rdi = t204;

    // 0x14087747b: xor rdi, r8
    rdi = t205;

    // 0x14087747e: imul rdi, rdx
    rdi = t206;

    // 0x140877482: xor rdi, r14
    rdi = t207;

    // 0x140877489: mov rax, rdi
    rax = v6502;

    // 0x14087748c: sub rax, qword ptr [rbp - 0xf0]
    rax = t208;

    // 0x140877493: sub rax, qword ptr [rbp - 0xf8]
    rax = v6522;

    // 0x14087749a: sub rax, qword ptr [rbp - 0xe8]
    rax = v6530;

    // 0x1408774a1: sub rax, r10
    rax = v6538;

    // 0x1408774ae: add rsi, rax
    rsi = t209;

    // 0x1408774b1: add rbx, qword ptr [rbp - 0xe0]
    rbx = t210;

    // 0x1408774b8: add rbx, r10
    rbx = v6564;

    // 0x1408774c5: add rax, rbx
    rax = t211;

    // 0x1408774c8: mov r8, rax
    r8 = v6582;

    // 0x1408774cf: mov r14, qword ptr [rbp - 0x28]
    r14 = v2805;

    // 0x1408774d3: mov rdi, r14
    rdi = v6596;

    // 0x1408774e4: mov rax, rdi
    rax = v6600;

    // 0x1408774ea: mov rcx, rax
    rcx = v6611;

    // 0x1408774ed: add r8, rsi
    r8 = v6590;

    // 0x140877506: mov rdx, r14
    rdx = v6596;

    // 0x140877522: mov r8, qword ptr [rbp - 0x88]
    r8 = v3577;

    // 0x140877529: sub r8, r11
    r8 = v6692;

    // 0x14087752c: mov r15, qword ptr [rbp - 0xb0]
    r15 = v4999;

    // 0x140877533: mov rsi, r15
    rsi = v6702;

    // 0x14087753a: mov r12, r8
    r12 = v6694;

    // 0x14087753d: add rax, rcx
    rax = v6616;

    // 0x14087754c: lea rdi, [rax + rcx]
    rdi = v6728;

    // 0x14087755d: add rcx, rcx
    rcx = v6734;

    // 0x140877560: mov r8, rdi
    r8 = v6730;

    // 0x140877563: sub rdi, rcx
    rdi = v6730;

    // 0x140877569: mov rcx, rax
    rcx = v6712;

    // 0x14087757c: mov r9, rax
    r9 = v6712;

    // 0x1408775a6: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4383;

    // 0x1408775ad: mov r8, qword ptr [rbp - 0x108]
    r8 = v4507;

    // 0x1408775c9: mov r9, r11
    r9 = v6414;

    // 0x1408775d0: mov rdx, rcx
    rdx = v6885;

    // 0x1408775d3: sub rdx, rax
    rdx = v6907;

    // 0x1408775d6: mov r13, qword ptr [rbp - 0xc0]
    r13 = v5195;

    // 0x1408775dd: imul rdx, r13
    rdx = v6909;

    // 0x1408775e1: add rsi, rdx
    rsi = v6919;

    // 0x1408775e4: sub r12, rsi
    r12 = t212;

    // 0x1408775e7: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2792;

    // 0x1408775eb: sub rsi, rax
    rsi = v6939;

    // 0x1408775ee: add rax, rdx
    rax = v6919;

    // 0x1408775f1: sub rsi, rdx
    rsi = t213;

    // 0x1408775f4: mov rdx, r12
    rdx = v6931;

    // 0x1408775f7: mov r11, qword ptr [rbp - 0xa8]
    r11 = v5362;

    // 0x1408775fe: imul rdx, r11
    rdx = t214;

    // 0x140877602: add rax, rdx
    rax = t215;

    // 0x140877605: sub rsi, rdx
    rsi = t216;

    // 0x140877608: sub r12, rdx
    r12 = t217;

    // 0x14087760b: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5616;

    // 0x140877613: add rax, rsi
    rax = v6973;

    // 0x140877616: sub r12, rsi
    r12 = v6989;

    // 0x140877619: mov r10, qword ptr [rbp - 0x68]
    r10 = v5866;

    // 0x14087761d: or r10, qword ptr [rbp - 0x70]
    r10 = v6176;

    // 0x140877621: mov rdx, r10
    rdx = v7021;

    // 0x140877628: mov r14, qword ptr [rbp - 8]
    r14 = v6428;

    // 0x14087762c: or rdx, r14
    rdx = v7041;

    // 0x140877633: add r12, rax
    r12 = v7003;

    // 0x14087764b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3785;

    // 0x14087764f: sub rdx, rax
    rdx = t218;

    // 0x14087765c: add rdi, rdx
    rdi = t219;

    // 0x140877669: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3590;

    // 0x14087766d: imul rdx, rsi
    rdx = t220;

    // 0x140877671: add rsi, rdi
    rsi = t221;

    // 0x140877674: mov r8, r15
    r8 = v6702;

    // 0x14087767b: add rdx, rdi
    rdx = t222;

    // 0x14087767e: add rdi, r9
    rdi = v7094;

    // 0x140877681: sub rdi, r8
    rdi = v7132;

    // 0x140877684: sub rsi, r8
    rsi = v7110;

    // 0x140877687: sub rdx, r8
    rdx = v7124;

    // 0x14087768a: add rax, qword ptr [rbp - 0xc8]
    rax = t223;

    // 0x140877691: add rax, r8
    rax = v7164;

    // 0x140877694: imul rdi, r13
    rdi = v7140;

    // 0x140877698: sub rsi, rdi
    rsi = t224;

    // 0x14087769b: sub rdx, rdi
    rdx = t225;

    // 0x14087769e: add rax, rdi
    rax = t226;

    // 0x1408776a1: mov r9, r10
    r9 = v7021;

    // 0x1408776a4: or r9, rbx
    r9 = v6997;

    // 0x1408776a7: mov rdi, rbx
    rdi = v6997;

    // 0x1408776aa: or r9, r11
    r9 = v6967;

    // 0x1408776ad: mov r12, r11
    r12 = v6967;

    // 0x1408776b0: imul rsi, r9
    rsi = t227;

    // 0x1408776b4: sub rdx, rsi
    rdx = t228;

    // 0x1408776b7: add rax, rsi
    rax = t229;

    // 0x1408776c4: add r10, rax
    r10 = t230;

    // 0x1408776cb: add r10, rdx
    r10 = v7250;

    // 0x1408776dc: mov rax, qword ptr [rbp - 0x50]
    rax = v3644;

    // 0x1408776e0: imul rdx, rax
    rdx = t231;

    // 0x1408776e8: add rdx, rax
    rdx = v7283;

    // 0x1408776ef: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2805;

    // 0x1408776f3: mov rax, rbx
    rax = v7312;

    // 0x1408776f6: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3930;

    // 0x1408776fd: mov rdx, rax
    rdx = v7318;

    // 0x140877704: add rsi, rdx
    rsi = v7316;

    // 0x14087770a: imul rcx, r13
    rcx = v7340;

    // 0x14087770e: add rdx, rcx
    rdx = v7348;

    // 0x140877714: imul rax, r9
    rax = t232;

    // 0x140877726: mov r8, rbx
    r8 = v7312;

    // 0x140877733: add rdx, rax
    rdx = t233;

    // 0x140877736: sub r11, rax
    r11 = t234;

    // 0x14087773d: add r11, rdx
    r11 = v7398;

    // 0x14087774a: mov rax, qword ptr [rbp - 0x130]
    rax = v3657;

    // 0x140877759: add r10, rax
    r10 = v7428;

    // 0x140877766: mov rax, qword ptr [rbp - 0x138]
    rax = v3670;

    // 0x140877775: add rbx, rax
    rbx = v7448;

    // 0x140877782: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4266;

    // 0x14087778d: mov rax, qword ptr [rbp - 0x18]
    rax = v3785;

    // 0x140877791: sub rax, rdx
    rax = t235;

    // 0x14087779e: add rdx, rax
    rdx = t236;

    // 0x1408777b7: mov r9, qword ptr [rbp - 0x140]
    r9 = v3339;

    // 0x1408777be: or r9, rax
    r9 = v7527;

    // 0x1408777c1: or r9, rdi
    r9 = v7217;

    // 0x1408777c4: or r9, qword ptr [rbp - 0x68]
    r9 = v5866;

    // 0x1408777c8: or r9, r12
    r9 = v7226;

    // 0x1408777d5: mov rax, r14
    rax = v7519;

    // 0x1408777d8: xor rax, r8
    rax = v7575;

    // 0x1408777df: mov r15, rax
    r15 = v7586;

    // 0x1408777e6: mov r12, rax
    r12 = v7586;

    // 0x1408777e9: mov r13, qword ptr [rbp - 0xb8]
    r13 = v4552;

    // 0x1408777fc: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3683;

    // 0x140877803: add rcx, rdx
    rcx = t237;

    // 0x140877806: imul r9, rcx
    r9 = t238;

    // 0x140877814: mov rdx, r14
    rdx = v7519;

    // 0x140877817: xor rdx, rdi
    rdx = v7635;

    // 0x14087781e: mov rsi, rdx
    rsi = v7646;

    // 0x140877825: mov r15, rdx
    r15 = v7646;

    // 0x14087784e: mov rdi, r14
    rdi = v7519;

    // 0x140877851: xor rdi, rsi
    rdi = v7708;

    // 0x140877858: mov rax, rdi
    rax = v7719;

    // 0x14087785f: mov r8, rdi
    r8 = v7719;

    // 0x14087788e: xor r14, rsi
    r14 = v7779;

    // 0x140877895: mov rax, r14
    rax = v7788;

    // 0x14087789c: mov rdi, r14
    rdi = v7788;

    // 0x1408778d6: mov r14, qword ptr [rbp - 0xd0]
    r14 = v2673;

    // 0x1408778dd: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6618;

    // 0x1408778e4: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7054;

    // 0x1408778ef: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7262;

    // 0x1408778f7: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7293;

    // 0x14087791a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3683;

    // 0x140877921: and rcx, 0xffffffffffffff00
    rcx = t239;

    // 0x140877928: or rax, rcx
    rax = t240;

    // 0x140877935: imul rcx, rax
    rcx = t241;

    // 0x140877943: imul rdx, rax
    rdx = t242;

    // 0x140877947: mov rax, qword ptr [rbp - 0x18]
    rax = v7500;

    // 0x14087794b: add rcx, rax
    rcx = t243;

    // 0x14087794e: add rdx, rax
    rdx = t244;

    // 0x14087795b: add rax, qword ptr [rbp - 0xc8]
    rax = t245;

    // 0x140877962: add rax, qword ptr [rbp - 0x20]
    rax = t246;

    // 0x140877966: sub rcx, r9
    rcx = t247;

    // 0x14087796e: sub rdx, r9
    rdx = t248;

    // 0x140877971: sub rdx, rcx
    rdx = v8043;

    // 0x140877974: add r9, rax
    r9 = t249;

    // 0x140877977: add r9, rcx
    r9 = v8059;

    // 0x14087797a: mov r15, qword ptr [rbp - 8]
    r15 = v6428;

    // 0x140877982: add r9, rdx
    r9 = v8067;

    // 0x14087798c: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3406;

    // 0x140877993: or rdx, qword ptr [rbp - 0x28]
    rdx = v8100;

    // 0x140877997: mov rcx, qword ptr [rbp - 0x160]
    rcx = v2818;

    // 0x14087799e: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3834;

    // 0x1408779a5: sub rcx, rsi
    rcx = v8109;

    // 0x1408779a8: or rdx, r15
    rdx = v8102;

    // 0x1408779ab: mov rbx, qword ptr [rbp - 0x58]
    rbx = v7021;

    // 0x1408779af: or rdx, rbx
    rdx = v8121;

    // 0x1408779b2: imul rdx, rcx
    rdx = v8113;

    // 0x1408779b6: add rdx, rsi
    rdx = v8137;

    // 0x1408779ca: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3696;

    // 0x1408779d1: imul rcx, rdx
    rcx = t250;

    // 0x1408779d5: mov r10, qword ptr [rbp - 0x158]
    r10 = v3603;

    // 0x1408779dc: sub rdx, r10
    rdx = t251;

    // 0x1408779e9: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4999;

    // 0x140877a06: add r10, r8
    r10 = v8168;

    // 0x140877a09: sub rax, r10
    rax = t252;

    // 0x140877a0c: mov r12, qword ptr [rbp - 0xc0]
    r12 = v5195;

    // 0x140877a13: imul rax, r12
    rax = v8204;

    // 0x140877a17: add r8, rax
    r8 = v8214;

    // 0x140877a1a: sub rdx, r8
    rdx = t253;

    // 0x140877a1d: mov r8, rdx
    r8 = v8226;

    // 0x140877a20: mov r13, qword ptr [rbp - 0xa8]
    r13 = v5362;

    // 0x140877a27: imul r8, r13
    r8 = t254;

    // 0x140877a2b: mov r11, qword ptr [rbp - 0x38]
    r11 = v6414;

    // 0x140877a32: sub r11, rax
    r11 = t255;

    // 0x140877a35: sub r11, r8
    r11 = t256;

    // 0x140877a3d: lea r9, [r8 + r11]
    r9 = v8238;

    // 0x140877a41: sub rdx, r9
    rdx = t257;

    // 0x140877a48: sub rcx, r10
    rcx = t258;

    // 0x140877a4b: sub rcx, rax
    rcx = t259;

    // 0x140877a4e: sub rcx, r8
    rcx = t260;

    // 0x140877a51: sub rcx, r11
    rcx = v8302;

    // 0x140877a54: add rax, r10
    rax = t261;

    // 0x140877a57: add rax, r9
    rax = t262;

    // 0x140877a5a: sub rcx, rdx
    rcx = v8310;

    // 0x140877a5d: add rax, rdx
    rax = v8326;

    // 0x140877a60: mov r10, r15
    r10 = v8075;

    // 0x140877a67: add rax, rcx
    rax = v8342;

    // 0x140877a7b: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3564;

    // 0x140877a85: add rcx, qword ptr [rbp - 0x128]
    rcx = t263;

    // 0x140877a8c: mov edx, dword ptr [rbp - 0x94]
    rdx = t264;

    // 0x140877a95: mov r11d, dword ptr [rbp - 0x9c]
    r11 = t265;

    // 0x140877a9c: and r11d, dword ptr [rbp - 0x98]
    r11 = t266;

    // 0x140877aa6: mov rax, qword ptr [rbp - 0x90]
    rax = v3631;

    // 0x140877abe: add rax, qword ptr [rbp - 0x118]
    rax = t267;

    // 0x140877ac5: mov r9, qword ptr [rbp - 0x78]
    r9 = v3531;

    // 0x140877acd: mov edx, eax
    rdx = t268;

    // 0x140877acf: sub edx, ecx
    rdx = t269;

    // 0x140877ad5: add edx, ecx
    rdx = t270;

    // 0x140877adc: sub ebx, edx
    rbx = t271;

    // 0x140877ae2: add ebx, edx
    rbx = t270;

    // 0x140877ae9: sub edx, ebx
    rdx = t272;

    // 0x140877aef: mov r8, r10
    r8 = v8350;

    // 0x140877af2: add edx, ebx
    rdx = t270;

    // 0x140877afb: shr rcx, 0x20
    rcx = t273;

    // 0x140877aff: shr rax, 0x20
    rax = t274;

    // 0x140877b03: sub eax, ecx
    rax = t275;

    // 0x140877b09: add eax, ecx
    rax = t276;

    // 0x140877b10: sub ecx, eax
    rcx = t277;

    // 0x140877b23: add rdx, qword ptr [rbp - 0x40]
    rdx = t278;

    // 0x140877b27: mov ebx, edx
    rbx = t279;

    // 0x140877b29: sub ebx, eax
    rbx = t280;

    // 0x140877b2b: add eax, ecx
    rax = t276;

    // 0x140877b2d: sub ebx, ecx
    rbx = t280;

    // 0x140877b33: add ebx, eax
    rbx = t276;

    // 0x140877b3c: shr rdx, 0x20
    rdx = t281;

    // 0x140877b40: add edx, 0xcb14d8c0
    rdx = t282;

    // 0x140877b4a: mov rbx, r10
    rbx = v8350;

    // 0x140877b83: add rax, rdi
    rax = v8715;

    // 0x140877b86: imul rax, r12
    rax = v8717;

    // 0x140877b9a: imul rcx, r13
    rcx = t283;

    // 0x140877b9e: sub rdi, rcx
    rdi = t284;

    // 0x140877bab: add rdx, rdi
    rdx = t285;

    // 0x140877bb3: sub rdi, rdx
    rdi = v8751;

    // 0x140877bc0: add r8, rdi
    r8 = t286;

    // 0x140877bc8: sub rdi, r8
    rdi = v8773;

    // 0x140877bd5: add r9, rdi
    r9 = t287;

    // 0x140877bdd: sub rdi, r9
    rdi = v8795;

    // 0x140877bea: add r10, rdi
    r10 = t288;

    // 0x140877bf1: add rsi, qword ptr [rbp - 0x90]
    rsi = v3631;

    // 0x140877bfb: add rsi, rcx
    rsi = t289;

    // 0x140877bfe: add rsi, rdx
    rsi = v8855;

    // 0x140877c01: add rsi, r8
    rsi = v8863;

    // 0x140877c04: add rsi, r9
    rsi = v8871;

    // 0x140877c07: add rsi, r10
    rsi = v8879;

    // 0x140877c14: add rax, rsi
    rax = t290;

    // 0x140877c17: add rax, qword ptr [rbp - 0x10]
    rax = t291;

    // 0x140877c1b: mov r12, r14
    r12 = v7878;

    // 0x140877c25: pop rbp
    rbp = v2057;

    // 0x1403ed748: mov rsp, r12
    rsp = v8913;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7893;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7906;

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
    r9 = v7919;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7418;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7438;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7458;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8081;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8141;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8356;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14005582b: mov rsi, rdx
    rsi = v8997;

    // 0x14005582e: mov rax, rcx
    rax = v8941;

    // 0x140055831: movabs rdx, 0xc9d87022f00c6780
    rdx = 0xc9d87022f00c6780;

    // 0x14005583b: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140055845: mov r10, r8
    r10 = v8947;

    // 0x140055848: imul r10, r9
    r10 = t292;

    // 0x14005584c: mov rbx, r10
    rbx = v9085;

    // 0x14005584f: shr rbx, 0x20
    rbx = t293;

    // 0x140055853: mov rcx, r10
    rcx = v9085;

    // 0x140055856: shr rcx, 0x3c
    rcx = t294;

    // 0x14005585a: shr rbx, cl
    rbx = t295;

    // 0x14005585d: xor rbx, r10
    rbx = t296;

    // 0x140055860: imul rbx, r9
    rbx = t297;

    // 0x140055864: xor rbx, r8
    rbx = t298;

    // 0x14005586a: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14005587d: imul rax, rbx
    rax = t299;

    // 0x14005588b: xor rdi, r8
    rdi = t300;

    // 0x14005588e: xor rdi, rax
    rdi = t301;

    // 0x140055891: imul rbx, rdx
    rbx = t302;

    // 0x14005589c: sub rax, rbx
    rax = t303;

    // 0x14005589f: mov rcx, rdi
    rcx = v9160;

    // 0x1400558a2: call rax
    rsp = 0x7fff001fefa8;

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

    // 0x14040f10d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140136862: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140136873: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1408768e2: push rbp
    *(uint8_t*)0x7fff001fee37 = t360;
    *(uint8_t*)0x7fff001fee36 = t361;
    *(uint8_t*)0x7fff001fee35 = t362;
    *(uint8_t*)0x7fff001fee34 = t363;
    *(uint8_t*)0x7fff001fee33 = t364;
    *(uint8_t*)0x7fff001fee32 = t365;
    *(uint8_t*)0x7fff001fee31 = t366;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1408768f5: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t388;
    *(uint8_t*)0x7fff001fedde = t389;
    *(uint8_t*)0x7fff001feddd = t390;
    *(uint8_t*)0x7fff001feddc = t391;
    *(uint8_t*)0x7fff001feddb = t392;
    *(uint8_t*)0x7fff001fedda = t393;
    *(uint8_t*)0x7fff001fedd9 = t394;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x140876901: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x140876912: mov eax, r13d
    *(bytes<0>*)<sym> = t395;

    // 0x140876915: and eax, ecx
    *(bytes<0>*)<sym> = t396;

    // 0x14087694d: lea edx, [rsi + r13]
    *(bytes<0>*)<sym> = t395;

    // 0x140876953: and ebx, ecx
    *(bytes<0>*)<sym> = t397;

    // 0x14087695e: and edx, ecx
    *(bytes<0>*)<sym> = t397;

    // 0x14087697f: lea r11d, [r9 + r10]
    *(bytes<0>*)<sym> = t398;

    // 0x140876983: and r10d, ecx
    *(bytes<0>*)<sym> = t399;

    // 0x140876988: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140876990: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408769ab: and r14d, ecx
    *(bytes<0>*)<sym> = t400;

    // 0x1408769ae: and r15d, ecx
    *(bytes<0>*)<sym> = t400;

    // 0x1408769b4: mov qword ptr [rbp - 0x160], r13
    *(uint8_t*)0x7fff001fecd7 = t401;
    *(uint8_t*)0x7fff001fecd6 = t402;
    *(uint8_t*)0x7fff001fecd5 = t403;
    *(uint8_t*)0x7fff001fecd4 = t404;
    *(uint8_t*)0x7fff001fecd3 = t405;
    *(uint8_t*)0x7fff001fecd2 = t406;
    *(uint8_t*)0x7fff001fecd1 = t407;
    *(uint64_t*)0x7fff001fecd0 = v2818;

    // 0x1408769ce: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x1408769e7: cmp r10d, r14d
    *(bytes<0>*)<sym> = t408;

    // 0x1408769f1: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140876a02: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140876a0f: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140876a2f: movzx eax, r11b
    *(bytes<0>*)<sym> = t409;
    *(bytes<0>*)<sym> = t410;

    // 0x140876a53: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x4c75cdd5b7829145;

    // 0x140876a5a: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3339;

    // 0x140876a6e: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x4c75cdd5b7829146;

    // 0x140876a96: cmp rcx, r9
    *(bytes<0>*)<sym> = 0xfc50dda809abb421;

    // 0x140876a9d: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3406;

    // 0x140876ab1: cmp rcx, r9
    *(bytes<0>*)<sym> = 0xfc50dda809abb422;

    // 0x140876abb: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3436;

    // 0x140876b0b: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xd9985128961a3de8;

    // 0x140876b12: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3531;

    // 0x140876b23: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x5d;
    *(uint8_t*)0x7fff001fed56 = 0xbf;
    *(uint8_t*)0x7fff001fed55 = 0x56;
    *(uint8_t*)0x7fff001fed54 = 0x5c;
    *(uint8_t*)0x7fff001fed53 = 0x12;
    *(uint8_t*)0x7fff001fed52 = 0x3d;
    *(uint8_t*)0x7fff001fed51 = 0xa3;
    *(uint64_t*)0x7fff001fed50 = v3564;

    // 0x140876b2e: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t411;
    *(uint8_t*)0x7fff001fedae = t412;
    *(uint8_t*)0x7fff001fedad = t413;
    *(uint8_t*)0x7fff001fedac = t414;
    *(uint8_t*)0x7fff001fedab = t415;
    *(uint8_t*)0x7fff001fedaa = t416;
    *(uint8_t*)0x7fff001feda9 = t417;
    *(uint64_t*)0x7fff001feda8 = v3577;

    // 0x140876b39: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t418;
    *(uint8_t*)0x7fff001fedee = t419;
    *(uint8_t*)0x7fff001feded = t420;
    *(uint8_t*)0x7fff001fedec = t421;
    *(uint8_t*)0x7fff001fedeb = t422;
    *(uint8_t*)0x7fff001fedea = t423;
    *(uint8_t*)0x7fff001fede9 = t424;
    *(uint64_t*)0x7fff001fede8 = v3590;

    // 0x140876b41: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x60;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x4;
    *(uint64_t*)0x7fff001fecd8 = v3603;

    // 0x140876b4c: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t425;
    *(uint8_t*)0x7fff001fed36 = t426;
    *(uint8_t*)0x7fff001fed35 = t427;
    *(uint8_t*)0x7fff001fed34 = t428;
    *(uint8_t*)0x7fff001fed33 = t429;
    *(uint8_t*)0x7fff001fed32 = t430;
    *(uint8_t*)0x7fff001fed31 = t431;
    *(uint64_t*)0x7fff001fed30 = v3616;

    // 0x140876b61: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3631;

    // 0x140876b6f: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t432;
    *(uint8_t*)0x7fff001fede6 = t433;
    *(uint8_t*)0x7fff001fede5 = t434;
    *(uint8_t*)0x7fff001fede4 = t435;
    *(uint8_t*)0x7fff001fede3 = t436;
    *(uint8_t*)0x7fff001fede2 = t437;
    *(uint8_t*)0x7fff001fede1 = t438;
    *(uint64_t*)0x7fff001fede0 = v3644;

    // 0x140876b7a: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3657;

    // 0x140876b88: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3670;

    // 0x140876b96: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t439;
    *(uint8_t*)0x7fff001fed5e = t440;
    *(uint8_t*)0x7fff001fed5d = t441;
    *(uint8_t*)0x7fff001fed5c = t442;
    *(uint8_t*)0x7fff001fed5b = t443;
    *(uint8_t*)0x7fff001fed5a = t444;
    *(uint8_t*)0x7fff001fed59 = t445;
    *(uint64_t*)0x7fff001fed58 = v3683;

    // 0x140876ba4: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t446;
    *(uint8_t*)0x7fff001fecee = t447;
    *(uint8_t*)0x7fff001feced = t448;
    *(uint8_t*)0x7fff001fecec = t449;
    *(uint8_t*)0x7fff001feceb = t450;
    *(uint8_t*)0x7fff001fecea = t451;
    *(uint8_t*)0x7fff001fece9 = t452;
    *(uint64_t*)0x7fff001fece8 = v3696;

    // 0x140876bdf: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t453;
    *(uint8_t*)0x7fff001fee26 = t454;
    *(uint8_t*)0x7fff001fee25 = t455;
    *(uint8_t*)0x7fff001fee24 = t456;
    *(uint8_t*)0x7fff001fee23 = t457;
    *(uint8_t*)0x7fff001fee22 = t458;
    *(uint8_t*)0x7fff001fee21 = t459;
    *(uint64_t*)0x7fff001fee20 = v3762;

    // 0x140876bec: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t460;
    *(uint8_t*)0x7fff001fee1e = t461;
    *(uint8_t*)0x7fff001fee1d = t462;
    *(uint8_t*)0x7fff001fee1c = t463;
    *(uint8_t*)0x7fff001fee1b = t464;
    *(uint8_t*)0x7fff001fee1a = t465;
    *(uint8_t*)0x7fff001fee19 = t466;
    *(uint64_t*)0x7fff001fee18 = v3785;

    // 0x140876c14: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x40;

    // 0x140876c2c: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140876c41: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3930;

    // 0x140876c69: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t467;
    *(uint8_t*)0x7fff001fed6e = t468;
    *(uint8_t*)0x7fff001fed6d = t469;
    *(uint8_t*)0x7fff001fed6c = t470;
    *(uint8_t*)0x7fff001fed6b = t471;
    *(uint8_t*)0x7fff001fed6a = t472;
    *(uint8_t*)0x7fff001fed69 = t473;
    *(uint64_t*)0x7fff001fed68 = v3783;

    // 0x140876c76: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t474;
    *(uint8_t*)0x7fff001fee2e = t475;
    *(uint8_t*)0x7fff001fee2d = t476;
    *(uint8_t*)0x7fff001fee2c = t477;
    *(uint8_t*)0x7fff001fee2b = t478;
    *(uint8_t*)0x7fff001fee2a = t479;
    *(uint8_t*)0x7fff001fee29 = t480;
    *(uint64_t*)0x7fff001fee28 = v4000;

    // 0x140876cd1: cmp r8, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x140876d1e: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t481;
    *(uint8_t*)0x7fff001fedfe = t482;
    *(uint8_t*)0x7fff001fedfd = t483;
    *(uint8_t*)0x7fff001fedfc = t484;
    *(uint8_t*)0x7fff001fedfb = t485;
    *(uint8_t*)0x7fff001fedfa = t486;
    *(uint8_t*)0x7fff001fedf9 = t487;
    *(uint64_t*)0x7fff001fedf8 = v4229;

    // 0x140876d9a: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0xbb;
    *(uint8_t*)0x7fff001fed26 = 0x55;
    *(uint8_t*)0x7fff001fed25 = 0x41;
    *(uint8_t*)0x7fff001fed24 = 0xcb;
    *(uint8_t*)0x7fff001fed23 = 0xdf;
    *(uint8_t*)0x7fff001fed22 = 0x50;
    *(uint8_t*)0x7fff001fed21 = 0x7b;
    *(uint64_t*)0x7fff001fed20 = v4383;

    // 0x140876e0d: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x5;
    *(uint8_t*)0x7fff001fed29 = 0x58;
    *(uint64_t*)0x7fff001fed28 = v4507;

    // 0x140876e34: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x86;
    *(uint8_t*)0x7fff001fed7a = 0x31;
    *(uint8_t*)0x7fff001fed79 = 0x73;
    *(uint64_t*)0x7fff001fed78 = v4552;

    // 0x140876ee0: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3834;

    // 0x140876f5f: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe8aedbea0d906591;

    // 0x140876f99: mov ecx, edx
    *(bytes<0>*)<sym> = t488;

    // 0x140876fa0: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4999;

    // 0x140876fd1: mov ecx, edx
    *(bytes<0>*)<sym> = t489;

    // 0x140877010: mov ecx, edx
    *(bytes<0>*)<sym> = t490;

    // 0x140877046: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5195;

    // 0x14087707a: mov ecx, r8d
    *(bytes<0>*)<sym> = t491;

    // 0x140877099: cmp r15, rcx
    *(bytes<0>*)<sym> = t492;

    // 0x1408770c5: mov ecx, edx
    *(bytes<0>*)<sym> = t493;

    // 0x1408770ca: movzx eax, bl
    *(bytes<0>*)<sym> = t494;
    *(bytes<0>*)<sym> = t495;

    // 0x1408770cd: and r11d, eax
    *(bytes<0>*)<sym> = t496;

    // 0x1408770d0: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t497;
    *(uint8_t*)0x7fff001fed8e = t498;
    *(uint8_t*)0x7fff001fed8d = t499;
    *(uint8_t*)0x7fff001fed8c = t500;
    *(uint8_t*)0x7fff001fed8b = t501;
    *(uint8_t*)0x7fff001fed8a = t502;
    *(uint8_t*)0x7fff001fed89 = t503;
    *(uint64_t*)0x7fff001fed88 = v5362;

    // 0x1408770e1: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = t504;
    *(uint8_t*)0x7fff001fed0e = t505;
    *(uint8_t*)0x7fff001fed0d = t506;
    *(uint8_t*)0x7fff001fed0c = t507;
    *(uint8_t*)0x7fff001fed0b = t508;
    *(uint8_t*)0x7fff001fed0a = t509;
    *(uint8_t*)0x7fff001fed09 = t510;
    *(uint64_t*)0x7fff001fed08 = v5391;

    // 0x140877119: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0xa3;
    *(uint8_t*)0x7fff001fee06 = 0x8f;
    *(uint8_t*)0x7fff001fee05 = 0x6b;
    *(uint8_t*)0x7fff001fee04 = 0x1d;
    *(uint8_t*)0x7fff001fee03 = 0x86;
    *(uint8_t*)0x7fff001fee02 = 0x31;
    *(uint8_t*)0x7fff001fee01 = 0x73;
    *(uint64_t*)0x7fff001fee00 = v4266;

    // 0x14087712c: mov ecx, edx
    *(bytes<0>*)<sym> = t511;

    // 0x140877168: mov ecx, edx
    *(bytes<0>*)<sym> = t512;

    // 0x140877190: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5616;

    // 0x1408771aa: cmp r9, rcx
    *(bytes<0>*)<sym> = t513;

    // 0x1408771b0: mov ebx, edx
    *(bytes<0>*)<sym> = t514;

    // 0x1408771b2: mov dword ptr [rbp - 0x9c], edx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = t515;
    *(uint32_t*)0x7fff001fed94 = t514;

    // 0x1408771de: mov ecx, edx
    *(bytes<0>*)<sym> = t516;

    // 0x1408771fb: cmp r10, rcx
    *(bytes<0>*)<sym> = t517;

    // 0x140877201: mov esi, edx
    *(bytes<0>*)<sym> = t518;

    // 0x140877203: mov dword ptr [rbp - 0x98], edx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = t519;
    *(uint32_t*)0x7fff001fed98 = t518;

    // 0x14087722c: mov ecx, edx
    *(bytes<0>*)<sym> = t520;

    // 0x140877245: cmp r10, rcx
    *(bytes<0>*)<sym> = t521;

    // 0x140877250: mov dword ptr [rbp - 0x94], edx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = t522;
    *(uint32_t*)0x7fff001fed9c = t523;

    // 0x140877258: and ecx, edx
    *(bytes<0>*)<sym> = t524;

    // 0x14087725f: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5866;

    // 0x140877286: mov ecx, edx
    *(bytes<0>*)<sym> = t525;

    // 0x140877295: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t526;
    *(uint8_t*)0x7fff001fed1e = t527;
    *(uint8_t*)0x7fff001fed1d = t528;
    *(uint8_t*)0x7fff001fed1c = t529;
    *(uint8_t*)0x7fff001fed1b = t530;
    *(uint8_t*)0x7fff001fed1a = t531;
    *(uint8_t*)0x7fff001fed19 = t532;
    *(uint64_t*)0x7fff001fed18 = v5942;

    // 0x1408772a5: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = t533;
    *(uint8_t*)0x7fff001fed46 = t534;
    *(uint8_t*)0x7fff001fed45 = t535;
    *(uint8_t*)0x7fff001fed44 = t536;
    *(uint8_t*)0x7fff001fed43 = t537;
    *(uint8_t*)0x7fff001fed42 = t538;
    *(uint8_t*)0x7fff001fed41 = t539;
    *(uint64_t*)0x7fff001fed40 = v5614;

    // 0x1408772af: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5633;

    // 0x1408772f0: mov ecx, eax
    *(bytes<0>*)<sym> = t540;

    // 0x140877322: mov ecx, eax
    *(bytes<0>*)<sym> = t541;

    // 0x140877332: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6130;

    // 0x140877359: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6176;

    // 0x140877371: cmp r9, rax
    *(bytes<0>*)<sym> = t542;

    // 0x14087739e: mov ecx, edx
    *(bytes<0>*)<sym> = t543;

    // 0x1408773b5: mov qword ptr [rcx + r13], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v6268;

    // 0x1408773d2: cmp r9, rax
    *(bytes<0>*)<sym> = t544;

    // 0x1408773fd: mov ecx, edx
    *(bytes<0>*)<sym> = t545;

    // 0x14087742c: cmp r9, rax
    *(bytes<0>*)<sym> = t546;

    // 0x140877449: and eax, edi
    *(bytes<0>*)<sym> = t547;

    // 0x140877451: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6428;

    // 0x140877476: mov ecx, eax
    *(bytes<0>*)<sym> = t548;

    // 0x140877485: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t549;
    *(uint8_t*)0x7fff001fedf6 = t550;
    *(uint8_t*)0x7fff001fedf5 = t551;
    *(uint8_t*)0x7fff001fedf4 = t552;
    *(uint8_t*)0x7fff001fedf3 = t553;
    *(uint8_t*)0x7fff001fedf2 = t554;
    *(uint8_t*)0x7fff001fedf1 = t555;
    *(uint64_t*)0x7fff001fedf0 = v6502;

    // 0x1408774f0: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t556;
    *(uint8_t*)0x7fff001fee26 = t557;
    *(uint8_t*)0x7fff001fee25 = t558;
    *(uint8_t*)0x7fff001fee24 = t559;
    *(uint8_t*)0x7fff001fee23 = t560;
    *(uint8_t*)0x7fff001fee22 = t561;
    *(uint8_t*)0x7fff001fee21 = t562;
    *(uint64_t*)0x7fff001fee20 = v6618;

    // 0x14087758e: cmp r8, r9
    *(bytes<0>*)<sym> = v6793;

    // 0x140877597: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408775b4: mov qword ptr [rax + rdx], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x5;
    *(uint8_t*)0x7fff001ff009 = 0x58;
    *(uint64_t*)0x7fff001ff008 = v6857;

    // 0x1408775cc: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6414;

    // 0x140877624: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7021;

    // 0x140877636: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t563;
    *(uint8_t*)0x7fff001fedae = t564;
    *(uint8_t*)0x7fff001fedad = t565;
    *(uint8_t*)0x7fff001fedac = t566;
    *(uint8_t*)0x7fff001fedab = t567;
    *(uint8_t*)0x7fff001fedaa = t568;
    *(uint8_t*)0x7fff001feda9 = t569;
    *(uint64_t*)0x7fff001feda8 = v7054;

    // 0x1408776ce: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t570;
    *(uint8_t*)0x7fff001fedee = t571;
    *(uint8_t*)0x7fff001feded = t572;
    *(uint8_t*)0x7fff001fedec = t573;
    *(uint8_t*)0x7fff001fedeb = t574;
    *(uint8_t*)0x7fff001fedea = t575;
    *(uint8_t*)0x7fff001fede9 = t576;
    *(uint64_t*)0x7fff001fede8 = v7262;

    // 0x1408776eb: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t577;
    *(uint8_t*)0x7fff001fede6 = t578;
    *(uint8_t*)0x7fff001fede5 = t579;
    *(uint8_t*)0x7fff001fede4 = t580;
    *(uint8_t*)0x7fff001fede3 = t581;
    *(uint8_t*)0x7fff001fede2 = t582;
    *(uint8_t*)0x7fff001fede1 = t583;
    *(uint64_t*)0x7fff001fede0 = v7293;

    // 0x140877789: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x66;
    *(uint8_t*)0x7fff001fee16 = 0xbe;
    *(uint8_t*)0x7fff001fee15 = 0x66;
    *(uint8_t*)0x7fff001fee14 = 0x38;
    *(uint8_t*)0x7fff001fee13 = 0x2c;
    *(uint8_t*)0x7fff001fee12 = 0x89;
    *(uint8_t*)0x7fff001fee11 = 0x34;
    *(uint64_t*)0x7fff001fee10 = v7470;

    // 0x1408777a1: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t584;
    *(uint8_t*)0x7fff001fee1e = t585;
    *(uint8_t*)0x7fff001fee1d = t586;
    *(uint8_t*)0x7fff001fee1c = t587;
    *(uint8_t*)0x7fff001fee1b = t588;
    *(uint8_t*)0x7fff001fee1a = t589;
    *(uint8_t*)0x7fff001fee19 = t590;
    *(uint64_t*)0x7fff001fee18 = v7500;

    // 0x1408777b3: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7527;

    // 0x1408778e1: mov qword ptr [r14], rcx
    *(uint8_t*)0x7fff001fee47 = t591;
    *(uint8_t*)0x7fff001fee46 = t592;
    *(uint8_t*)0x7fff001fee45 = t593;
    *(uint8_t*)0x7fff001fee44 = t594;
    *(uint8_t*)0x7fff001fee43 = t595;
    *(uint8_t*)0x7fff001fee42 = t596;
    *(uint8_t*)0x7fff001fee41 = t597;
    *(uint64_t*)0x7fff001fee40 = v7880;

    // 0x1408778eb: mov qword ptr [r14 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t598;
    *(uint8_t*)0x7fff001fee4e = t599;
    *(uint8_t*)0x7fff001fee4d = t600;
    *(uint8_t*)0x7fff001fee4c = t601;
    *(uint8_t*)0x7fff001fee4b = t602;
    *(uint8_t*)0x7fff001fee4a = t603;
    *(uint8_t*)0x7fff001fee49 = t604;
    *(uint64_t*)0x7fff001fee48 = v7893;

    // 0x1408778f3: mov qword ptr [r14 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t605;
    *(uint8_t*)0x7fff001fee76 = t606;
    *(uint8_t*)0x7fff001fee75 = t607;
    *(uint8_t*)0x7fff001fee74 = t608;
    *(uint8_t*)0x7fff001fee73 = t609;
    *(uint8_t*)0x7fff001fee72 = t610;
    *(uint8_t*)0x7fff001fee71 = t611;
    *(uint64_t*)0x7fff001fee70 = v7906;

    // 0x1408778fb: mov qword ptr [r14 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t612;
    *(uint8_t*)0x7fff001fef2e = t613;
    *(uint8_t*)0x7fff001fef2d = t614;
    *(uint8_t*)0x7fff001fef2c = t615;
    *(uint8_t*)0x7fff001fef2b = t616;
    *(uint8_t*)0x7fff001fef2a = t617;
    *(uint8_t*)0x7fff001fef29 = t618;
    *(uint64_t*)0x7fff001fef28 = v7919;

    // 0x140877902: mov qword ptr [r14 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t619;
    *(uint8_t*)0x7fff001fef36 = t620;
    *(uint8_t*)0x7fff001fef35 = t621;
    *(uint8_t*)0x7fff001fef34 = t622;
    *(uint8_t*)0x7fff001fef33 = t623;
    *(uint8_t*)0x7fff001fef32 = t624;
    *(uint8_t*)0x7fff001fef31 = t625;
    *(uint64_t*)0x7fff001fef30 = v7418;

    // 0x140877909: mov qword ptr [r14 + 0x108], r10
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7438;

    // 0x140877910: mov qword ptr [r14 + 0x128], rbx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7458;

    // 0x140877985: mov qword ptr [r14 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t626;
    *(uint8_t*)0x7fff001fef96 = t627;
    *(uint8_t*)0x7fff001fef95 = t628;
    *(uint8_t*)0x7fff001fef94 = t629;
    *(uint8_t*)0x7fff001fef93 = t630;
    *(uint8_t*)0x7fff001fef92 = t631;
    *(uint8_t*)0x7fff001fef91 = t632;
    *(uint64_t*)0x7fff001fef90 = v8081;

    // 0x1408779b9: mov qword ptr [r14 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t633;
    *(uint8_t*)0x7fff001fef9e = t634;
    *(uint8_t*)0x7fff001fef9d = t635;
    *(uint8_t*)0x7fff001fef9c = t636;
    *(uint8_t*)0x7fff001fef9b = t637;
    *(uint8_t*)0x7fff001fef9a = t638;
    *(uint8_t*)0x7fff001fef99 = t639;
    *(uint64_t*)0x7fff001fef98 = v8141;

    // 0x140877a6a: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t640;
    *(uint8_t*)0x7fff001fefb6 = t641;
    *(uint8_t*)0x7fff001fefb5 = t642;
    *(uint8_t*)0x7fff001fefb4 = t643;
    *(uint8_t*)0x7fff001fefb3 = t644;
    *(uint8_t*)0x7fff001fefb2 = t645;
    *(uint8_t*)0x7fff001fefb1 = t646;
    *(uint64_t*)0x7fff001fefb0 = v8356;

    // 0x140877a8c: mov edx, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t523;

    // 0x140877a95: mov r11d, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t514;

    // 0x140877a9c: and r11d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t647;

    // 0x140877acd: mov edx, eax
    *(bytes<0>*)<sym> = t648;

    // 0x140877acf: sub edx, ecx
    *(bytes<0>*)<sym> = t649;

    // 0x140877ad5: add edx, ecx
    *(bytes<0>*)<sym> = t650;

    // 0x140877adc: sub ebx, edx
    *(bytes<0>*)<sym> = t651;

    // 0x140877ae9: sub edx, ebx
    *(bytes<0>*)<sym> = t652;

    // 0x140877af4: mov dword ptr [r14 + 0x198], edx
    *(uint8_t*)0x7fff001fefdb = t653;
    *(uint8_t*)0x7fff001fefda = t654;
    *(uint8_t*)0x7fff001fefd9 = t655;
    *(uint32_t*)0x7fff001fefd8 = v8470;

    // 0x140877b03: sub eax, ecx
    *(bytes<0>*)<sym> = t656;

    // 0x140877b09: add eax, ecx
    *(bytes<0>*)<sym> = t657;

    // 0x140877b10: sub ecx, eax
    *(bytes<0>*)<sym> = t658;

    // 0x140877b27: mov ebx, edx
    *(bytes<0>*)<sym> = t659;

    // 0x140877b29: sub ebx, eax
    *(bytes<0>*)<sym> = t660;

    // 0x140877b35: mov dword ptr [r14 + 0x19c], ebx
    *(uint8_t*)0x7fff001fefdf = t661;
    *(uint8_t*)0x7fff001fefde = t662;
    *(uint8_t*)0x7fff001fefdd = t663;
    *(uint8_t*)0x7fff001fefdc = t664;
    *(uint32_t*)0x7fff001fefdc = v8561;

    // 0x140877b40: add edx, 0xcb14d8c0
    *(bytes<0>*)<sym> = t665;

    // 0x140877b53: mov dword ptr [r14 + 0x1a0], edx
    *(uint32_t*)0x7fff001fefe0 = 0x34eb2740;

    // 0x140877b67: mov dword ptr [r14 + 0x1a4], 0xe4392407
    *(uint32_t*)0x7fff001fefe4 = 0xe4392407;

    // 0x140877b72: mov qword ptr [r14 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8689;

    // 0x1403ed74b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xd7;
    *(uint64_t*)0x7fff001fee38 = 0x1403ed750;

    // 0x1403ed758: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xd7;
    *(uint64_t*)0x7fff001feff8 = 0x1403ed75c;

    // 0x140055822: push r14
    *(uint8_t*)0x7fff001feff7 = t666;
    *(uint8_t*)0x7fff001feff6 = t667;
    *(uint8_t*)0x7fff001feff5 = t668;
    *(uint8_t*)0x7fff001feff4 = t669;
    *(uint8_t*)0x7fff001feff3 = t670;
    *(uint8_t*)0x7fff001feff2 = t671;
    *(uint8_t*)0x7fff001feff1 = t672;
    *(uint64_t*)0x7fff001feff0 = v8953;

    // 0x140055824: push rsi
    *(uint8_t*)0x7fff001fefef = t673;
    *(uint8_t*)0x7fff001fefee = t674;
    *(uint8_t*)0x7fff001fefed = t675;
    *(uint8_t*)0x7fff001fefec = t676;
    *(uint8_t*)0x7fff001fefeb = t677;
    *(uint8_t*)0x7fff001fefea = t678;
    *(uint8_t*)0x7fff001fefe9 = t679;
    *(uint64_t*)0x7fff001fefe8 = v8961;

    // 0x140055825: push rdi
    *(uint8_t*)0x7fff001fefe7 = t680;
    *(uint8_t*)0x7fff001fefe6 = t681;
    *(uint8_t*)0x7fff001fefe5 = t682;
    *(uint8_t*)0x7fff001fefe4 = t683;
    *(uint8_t*)0x7fff001fefe3 = t684;
    *(uint8_t*)0x7fff001fefe2 = t685;
    *(uint8_t*)0x7fff001fefe1 = t686;
    *(uint64_t*)0x7fff001fefe0 = v8993;

    // 0x140055826: push rbx
    *(uint8_t*)0x7fff001fefdf = t687;
    *(uint8_t*)0x7fff001fefde = t688;
    *(uint8_t*)0x7fff001fefdd = t689;
    *(uint8_t*)0x7fff001fefdc = t690;
    *(uint8_t*)0x7fff001fefdb = t691;
    *(uint8_t*)0x7fff001fefda = t692;
    *(uint8_t*)0x7fff001fefd9 = t693;
    *(uint64_t*)0x7fff001fefd8 = v8991;

    // 0x140055867: mov qword ptr [rsi], rax
    *(uint8_t*)0x457 = t694;
    *(uint8_t*)0x456 = t695;
    *(uint8_t*)0x455 = t696;
    *(uint8_t*)0x454 = t697;
    *(uint8_t*)0x453 = t698;
    *(uint8_t*)0x452 = t699;
    *(uint8_t*)0x451 = t700;
    *(uint64_t*)0x450 = v9077;

    // 0x1400558a2: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x5;
    *(uint8_t*)0x7fff001fefa9 = 0x58;
    *(uint64_t*)0x7fff001fefa8 = 0x1400558a4;

    // 0xc9c9b9521ca77dd8: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t701;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t701;

    // 0xc9c9b9521ca77dda: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t702;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t702;

    // 0xc9c9b9521ca77ddc: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t703;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t703;

    // 0xc9c9b9521ca77dde: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t704;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t704;

    // 0xc9c9b9521ca77de0: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t705;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t705;

    // 0xc9c9b9521ca77de2: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t706;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t706;

    // 0xc9c9b9521ca77de4: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t707;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t707;

    // 0xc9c9b9521ca77de6: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t708;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t708;

    // 0xc9c9b9521ca77de8: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t709;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t709;

    // 0xc9c9b9521ca77dea: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t710;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t710;

    // 0xc9c9b9521ca77dec: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t711;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t711;

    // 0xc9c9b9521ca77dee: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t712;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t712;

    // 0xc9c9b9521ca77df0: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t713;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t713;

    // 0xc9c9b9521ca77df2: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t714;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t714;

    // 0xc9c9b9521ca77df4: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t715;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t715;

    // 0xc9c9b9521ca77df6: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t716;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t716;

    // 0xc9c9b9521ca77df8: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t717;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t717;

    // 0xc9c9b9521ca77dfa: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t718;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t718;

    // 0xc9c9b9521ca77dfc: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t719;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t719;

    // 0xc9c9b9521ca77dfe: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t720;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t720;

    // 0xc9c9b9521ca77e00: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t721;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t721;

    // 0xc9c9b9521ca77e02: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t722;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t722;

    // 0xc9c9b9521ca77e04: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t723;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t723;

    // 0xc9c9b9521ca77e06: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t724;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t724;

    // 0xc9c9b9521ca77e08: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t725;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t725;

    // 0xc9c9b9521ca77e0a: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t726;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t726;

    // 0xc9c9b9521ca77e0c: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t727;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t727;

    // 0xc9c9b9521ca77e0e: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t728;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t728;

    // 0xc9c9b9521ca77e10: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t729;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t729;

    // 0xc9c9b9521ca77e12: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t730;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t730;

    // 0xc9c9b9521ca77e14: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t731;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t731;

    // 0xc9c9b9521ca77e16: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t732;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t732;

    // 0xc9c9b9521ca77e18: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t733;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t733;

    // 0xc9c9b9521ca77e1a: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t734;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t734;

    // 0xc9c9b9521ca77e1c: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t735;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t735;

    // 0xc9c9b9521ca77e1e: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t736;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t736;

    // 0xc9c9b9521ca77e20: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t737;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t737;

    // 0xc9c9b9521ca77e22: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t738;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t738;

    // 0xc9c9b9521ca77e24: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t739;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t739;

    // 0xc9c9b9521ca77e26: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t740;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t740;

    // 0xc9c9b9521ca77e28: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t741;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t741;

    // 0xc9c9b9521ca77e2a: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t742;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t742;

    // 0xc9c9b9521ca77e2c: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t743;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t743;
```
