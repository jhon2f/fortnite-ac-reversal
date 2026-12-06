# Devirtualized pseudocode — chain bdll_1803f5d04

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f5d04` |
| seed | `0x5a0c9582ef8aada2` |
| insns_emulated | `4000` |
| expected_insns | `2263` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xcaa365cc9d77cc46` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2110 |
| raw mem_writes | 5138 |
| stmts after lifting | 3978 |
| constant-only writes before fold | 2248 |
| constant-only writes after fold  | 2248 |
| byte-stores coalesced | 179 |
| stmts killed by DCE | 1617 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.28 |

## Final register state (meta.final_regs)

```
   rax = 0x3
   rcx = 0x0
   rdx = 0xa
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xcaa365cc9d77cc48
```

## CSE common sub-expressions

```
    t1 = (v3071 + v3112)
    t2 = (v3073 + v3112)
    t3 = (v3169 * v2936)
    t4 = (v3177 & v3175)
    t5 = (v3186 & v3175)
    t6 = (v3195 + 0xc)
    t7 = (v3197 & v3175)
    t8 = (v3219 >> 0x28)
    t9 = zext<?>(v3230)
   t10 = zext<?>(v3264)
   t11 = (v3265 << 0x28)
   t12 = (v3273 | v3205)
   t13 = (v3287 - v3280)
   t14 = (v3376 & v3175)
   t15 = (v3385 + 0xc)
   t16 = (v3393 & v3175)
   t17 = zext<?>(v3415)
   t18 = concat(0x0, (((~(v3433) & ~(v3437)) == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3449)
   t20 = (v3450 << 0x28)
   t21 = (v3458 | v3401)
   t22 = (v3531 - v3465)
   t23 = (v3704 ^ v3689)
   t24 = (v3706 * v3689)
   t25 = (v3717 >> 0x3c)
   t26 = (v3726 >> 0x20)
   t27 = (v3728 >> (zext<64>(extract<7:0>(v3719)) & 0x3f))
   t28 = (v3735 ^ v3713)
   t29 = (v3751 ^ v3749)
   t30 = (v3753 * v3749)
   t31 = (v3764 >> 0x3c)
   t32 = (v3773 >> 0x20)
   t33 = (v3775 >> (zext<64>(extract<7:0>(v3766)) & 0x3f))
   t34 = (v3742 * v3689)
   t35 = (v3782 ^ v3760)
   t36 = (v3793 * v3749)
   t37 = (v3800 ^ v3789)
   t38 = (v3811 ^ v3804)
   t39 = concat(0x0, ((v3825 == 0) ? 0x1 : 0x0))
   t40 = (v3842 ^ v3840)
   t41 = (v3844 * v3840)
   t42 = (v3855 >> 0x3c)
   t43 = (v3864 >> 0x20)
   t44 = (v3866 >> (zext<64>(extract<7:0>(v3857)) & 0x3f))
   t45 = (v3873 ^ v3851)
   t46 = (v3880 * v3840)
   t47 = (v3887 ^ v3789)
   t48 = (v3898 ^ v3891)
   t49 = concat(0x0, ((v3912 == 0) ? 0x1 : 0x0))
   t50 = (v3907 | v3820)
   t51 = concat(0x0, ((v3939 == 1) ? 0x1 : 0x0))
   t52 = (v3945 ^ v3943)
   t53 = (v3958 * v3943)
   t54 = (v3969 >> 0x3c)
   t55 = (v3978 >> 0x20)
   t56 = (v3980 >> (zext<64>(extract<7:0>(v3971)) & 0x3f))
   t57 = (v3987 ^ v3965)
   t58 = (v3998 * v3943)
   t59 = (v4005 ^ v3789)
   t60 = concat(0x0, ((v4038 == 0) ? 0x1 : 0x0))
   t61 = concat(0x0, ((v4038 == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v4055)
   t63 = (v4063 * v3681)
   t64 = (v4065 + v3659)
   t65 = (v4073 - v4065)
   t66 = (v3702 ^ v4308)
   t67 = (v4310 * v4308)
   t68 = (v4321 >> 0x3c)
   t69 = (v4330 >> 0x20)
   t70 = (v4332 >> (zext<64>(extract<7:0>(v4323)) & 0x3f))
   t71 = (v4339 ^ v4317)
   t72 = (v4346 * v4308)
   t73 = (v4353 ^ v3789)
   t74 = (v4406 + v4357)
   t75 = zext<?>(v4730)
   t76 = (v4408 * v4731)
   t77 = (v4911 - v4894)
   t78 = (v4934 + v4894)
   t79 = (v5099 - v5106)
   t80 = (v5122 + v5114)
   t81 = (v5140 ^ v5136)
   t82 = (v5142 * v5136)
   t83 = (v5153 >> 0x3c)
   t84 = (v5162 >> 0x20)
   t85 = (v5164 >> (zext<64>(extract<7:0>(v5155)) & 0x3f))
   t86 = (v5171 ^ v5149)
   t87 = (v5186 * v5136)
   t88 = (v5199 ^ v5197)
   t89 = (v5201 * v5197)
   t90 = (v5212 >> 0x3c)
   t91 = (v5221 >> 0x20)
   t92 = (v5223 >> (zext<64>(extract<7:0>(v5214)) & 0x3f))
   t93 = (v5230 ^ v5208)
   t94 = (v5237 * v5197)
   t95 = (v5244 ^ v5193)
   t96 = (v5255 ^ v5248)
   t97 = (v5266 ^ v5264)
   t98 = (v5268 * v5264)
   t99 = (v5279 >> 0x3c)
  t100 = (v5288 >> 0x20)
  t101 = (v5290 >> (zext<64>(extract<7:0>(v5281)) & 0x3f))
  t102 = (v5297 ^ v5275)
  t103 = (v5304 * v5264)
  t104 = (v5311 ^ v5193)
  t105 = (v5324 ^ v5322)
  t106 = (v5326 * v5322)
  t107 = (v5337 >> 0x3c)
  t108 = (v5346 >> 0x20)
  t109 = (v5348 >> (zext<64>(extract<7:0>(v5339)) & 0x3f))
  t110 = (v5362 ^ v5315)
  t111 = (v5364 | v5257)
  t112 = (v5355 ^ v5333)
  t113 = (v5378 * v5322)
  t114 = (v5385 ^ v5193)
  t115 = (v5396 ^ v5389)
  t116 = (v5427 - v5178)
  t117 = (v5398 | v5371)
  t118 = concat(0x0, ((v5455 == 1) ? 0x1 : 0x0))
  t119 = (v5465 ^ v5463)
  t120 = (v5467 * v5463)
  t121 = (v5478 >> 0x3c)
  t122 = (v5487 >> 0x20)
  t123 = (v5491 >> (zext<64>(extract<7:0>(v5480)) & 0x3f))
  t124 = (v5498 ^ v5489)
  t125 = (v5525 * v5463)
  t126 = (v5532 ^ v5193)
  t127 = (v5554 - v5178)
  t128 = (v5623 + v5564)
  t129 = (v5726 - v5709)
  t130 = (v5709 + v2792)
  t131 = (v6332 - v5178)
  t132 = (v6366 + v6358)
  t133 = (v6449 | v3914)
  t134 = (v6541 | v6543)
  t135 = (v6545 | v6451)
  t136 = (v6575 * v6577)
  t137 = (v6523 - v6579)
  t138 = (v6577 - v6579)
  t139 = (v6579 + v6533)
  t140 = -(v6670)
  t141 = (v6674 + v6682)
  t142 = (v6684 * v4731)
  t143 = (v6682 - v6692)
  t144 = (v6704 - v6670)
  t145 = (v6706 + v3019)
  t146 = (v6692 + v6670)
  t147 = (v6714 - v6739)
  t148 = (v6696 - v6739)
  t149 = (v6722 + v6739)
  t150 = (v6789 + v6781)
  t151 = (v6839 - v6831)
  t152 = (v6841 + v6849)
  t153 = (v6859 * v6851)
  t154 = (v6865 - v6861)
  t155 = (v6873 + v6849)
  t156 = (v6851 - v6861)
  t157 = (v6861 + v6831)
  t158 = (v6925 + v6917)
  t159 = (v6969 ^ v6965)
  t160 = (v6971 * v6965)
  t161 = (v6982 >> 0x3c)
  t162 = (v6991 >> 0x20)
  t163 = (v6993 >> (zext<64>(extract<7:0>(v6984)) & 0x3f))
  t164 = zext<?>(v7030)
  t165 = zext<?>(v7038)
  t166 = (v7045 ^ v7043)
  t167 = (v7047 * v7043)
  t168 = (v7058 >> 0x3c)
  t169 = (v7054 >> 0x20)
  t170 = (v7069 >> (zext<64>(extract<7:0>(v7062)) & 0x3f))
  t171 = zext<?>(v7083)
  t172 = zext<?>(v7091)
  t173 = zext<?>(v7096)
  t174 = (v7104 - v7106)
  t175 = (v6568 * v7108)
  t176 = concat(extract<63:8>(v7097), (extract<7:0>(v7096) ^ 0x76))
  t177 = concat(extract<63:8>(v7097), ((extract<7:0>(v7096) ^ 0x76) + 0xa2))
  t178 = zext<?>(v7141)
  t179 = -(v7106)
  t180 = (v7169 - v7116)
  t181 = (v7108 - v7116)
  t182 = (v7116 + v7106)
  t183 = (v7251 | v3827)
  t184 = (v7308 | v7258)
  t185 = (v7258 | v7301)
  t186 = (v7340 * v3150)
  t187 = (v7347 + v6533)
  t188 = (v7435 * v7106)
  t189 = (v8050 + v5536)
  t190 = (v8185 * v8187)
  t191 = (v8193 * v8187)
  t192 = (v8199 + v8195)
  t193 = (v8195 - v8209)
  t194 = (v8221 + v8213)
  t195 = (v8243 + v8235)
  t196 = (v8265 + v8257)
  t197 = (v8287 + v8279)
  t198 = (v8309 + v8301)
  t199 = (v8189 + v2818)
  t200 = (v8323 + v8209)
  t201 = (v8379 + v8371)
  t202 = (v8381 + v6393)
  t203 = zext<?>(v9080)
  t204 = zext<?>(v9085)
  t205 = (v8592 * v9086)
  t206 = (v9370 - v9093)
  t207 = (v9386 + v9378)
  t208 = (v9388 + v9439)
  t209 = (v9451 + v9093)
  t210 = (v9504 * v9086)
  t211 = (v10154 - v10162)
  t212 = (v10164 + v9702)
  t213 = (v10172 + v10148)
  t214 = (v10188 + v10162)
  t215 = (v10256 * v10258)
  t216 = (v10276 - v10260)
  t217 = (v10292 + v10260)
  t218 = (v10365 * v10258)
  t219 = (v10371 - v10367)
  t220 = (v10387 + v10367)
  t221 = (v10436 * v10258)
  t222 = (v10442 - v10438)
  t223 = (v10458 + v10438)
  t224 = (v10520 * v10258)
  t225 = (v10528 - v10544)
  t226 = (v10536 + v10544)
  t227 = (v11055 * v10258)
  t228 = (v11077 - v11069)
  t229 = (v11195 - v11069)
  t230 = (v11550 - v11069)
  t231 = (v11581 + v11573)
  t232 = (v11069 + v8676)
  t233 = (v11615 + v11607)
  t234 = (v11673 - v11648)
  t235 = (v11675 + v11701)
  t236 = (v11703 * v11683)
  t237 = (v11660 - v11705)
  t238 = (v11957 + v11701)
  t239 = (v12174 + v12184)
  t240 = (v11675 + v12184)
  t241 = (v12184 + v11957)
  t242 = (v12200 - v11705)
  t243 = (v12331 * v12321)
  t244 = (v12348 - v12333)
  t245 = (v12364 + v12356)
  t246 = (v12321 - v12333)
  t247 = (v12474 - v12467)
  t248 = (v12476 + v12486)
  t249 = (v12488 * v12329)
  t250 = (v12786 + v12788)
  t251 = (v12770 - v12790)
  t252 = (v12800 + v12486)
  t253 = (v12920 - v12790)
  t254 = (v12922 + v12904)
  t255 = (v12948 - v12788)
  t256 = (v12912 + v12800)
  t257 = (v13032 + v13024)
  t258 = (v13085 - v13087)
  t259 = (v13089 + v13121)
  t260 = (v13123 * v13125)
  t261 = (v13131 - v13127)
  t262 = (v13141 + v13121)
  t263 = -(v13127)
  t264 = (v13204 + v13166)
  t265 = (v13166 + v13160)
  t266 = (v13206 - v13127)
  t267 = (v13069 - v13304)
  t268 = (v13314 + v13306)
  t269 = (v13366 * v13400)
  t270 = (v13376 + v13418)
  t271 = concat(extract<63:8>(v13418), 0x1)
  t272 = concat(extract<63:8>(v13400), 0x1)
  t273 = concat(extract<63:8>(v13400), (0x1 | extract<7:0>(v9085)))
  t274 = concat(extract<63:8>(v13418), (0x1 | (0x1 | extract<7:0>(v9085))))
  t275 = (v13468 * v13470)
  t276 = zext<?>(v13477)
  t277 = (v13478 * v13470)
  t278 = (v13484 * v13480)
  t279 = (v13486 + v13472)
  t280 = (v13498 * v13470)
  t281 = (v13504 * v13480)
  t282 = (v13506 + v13500)
  t283 = (v14230 * v13400)
  t284 = (v14238 + v14221)
  t285 = (v14265 * v14273)
  t286 = (v14275 + v14263)
  t287 = (v14287 - v14279)
  t288 = (v14279 + v8676)
  t289 = (v14305 + v14297)
  t290 = (v14356 * v14273)
  t291 = -(v14364)
  t292 = (v14376 + v14368)
  t293 = (v14398 + v14390)
  t294 = (v14420 + v14412)
  t295 = (v14434 + v14364)
  t296 = (v14466 + v14078)
  t297 = (v14482 + v14474)
  t298 = extract<63:56>(v2059)
  t299 = extract<55:48>(v2059)
  t300 = extract<47:40>(v2059)
  t301 = extract<39:32>(v2059)
  t302 = extract<31:24>(v2059)
  t303 = extract<23:16>(v2059)
  t304 = extract<15:8>(v2059)
  t305 = extract<63:56>(v2050)
  t306 = extract<55:48>(v2050)
  t307 = extract<47:40>(v2050)
  t308 = extract<39:32>(v2050)
  t309 = extract<31:24>(v2050)
  t310 = extract<23:16>(v2050)
  t311 = extract<15:8>(v2050)
  t312 = extract<63:56>(v2056)
  t313 = extract<55:48>(v2056)
  t314 = extract<47:40>(v2056)
  t315 = extract<39:32>(v2056)
  t316 = extract<31:24>(v2056)
  t317 = extract<23:16>(v2056)
  t318 = extract<15:8>(v2056)
  t319 = extract<63:56>(v2048)
  t320 = extract<55:48>(v2048)
  t321 = extract<47:40>(v2048)
  t322 = extract<39:32>(v2048)
  t323 = extract<31:24>(v2048)
  t324 = extract<23:16>(v2048)
  t325 = extract<15:8>(v2048)
  t326 = extract<63:56>(v2049)
  t327 = extract<55:48>(v2049)
  t328 = extract<47:40>(v2049)
  t329 = extract<39:32>(v2049)
  t330 = extract<31:24>(v2049)
  t331 = extract<23:16>(v2049)
  t332 = extract<15:8>(v2049)
  t333 = extract<63:56>(v2055)
  t334 = extract<55:48>(v2055)
  t335 = extract<47:40>(v2055)
  t336 = extract<39:32>(v2055)
  t337 = extract<31:24>(v2055)
  t338 = extract<23:16>(v2055)
  t339 = extract<15:8>(v2055)
  t340 = extract<63:56>(v2054)
  t341 = extract<55:48>(v2054)
  t342 = extract<47:40>(v2054)
  t343 = extract<39:32>(v2054)
  t344 = extract<31:24>(v2054)
  t345 = extract<23:16>(v2054)
  t346 = extract<15:8>(v2054)
  t347 = extract<63:56>(v2051)
  t348 = extract<55:48>(v2051)
  t349 = extract<47:40>(v2051)
  t350 = extract<39:32>(v2051)
  t351 = extract<31:24>(v2051)
  t352 = extract<23:16>(v2051)
  t353 = extract<15:8>(v2051)
  t354 = extract<63:56>(v2247)
  t355 = extract<55:48>(v2247)
  t356 = extract<47:40>(v2247)
  t357 = extract<39:32>(v2247)
  t358 = extract<31:24>(v2247)
  t359 = extract<23:16>(v2247)
  t360 = extract<15:8>(v2247)
  t361 = extract<63:56>(v2058)
  t362 = extract<55:48>(v2058)
  t363 = extract<47:40>(v2058)
  t364 = extract<39:32>(v2058)
  t365 = extract<31:24>(v2058)
  t366 = extract<23:16>(v2058)
  t367 = extract<15:8>(v2058)
  t368 = extract<63:56>(v2053)
  t369 = extract<55:48>(v2053)
  t370 = extract<47:40>(v2053)
  t371 = extract<39:32>(v2053)
  t372 = extract<31:24>(v2053)
  t373 = extract<23:16>(v2053)
  t374 = extract<15:8>(v2053)
  t375 = extract<63:56>(v2057)
  t376 = extract<55:48>(v2057)
  t377 = extract<47:40>(v2057)
  t378 = extract<39:32>(v2057)
  t379 = extract<31:24>(v2057)
  t380 = extract<23:16>(v2057)
  t381 = extract<15:8>(v2057)
  t382 = extract<63:56>(v2805)
  t383 = extract<55:48>(v2805)
  t384 = extract<47:40>(v2805)
  t385 = extract<39:32>(v2805)
  t386 = extract<31:24>(v2805)
  t387 = extract<23:16>(v2805)
  t388 = extract<15:8>(v2805)
  t389 = extract<63:56>(v2936)
  t390 = extract<55:48>(v2936)
  t391 = extract<47:40>(v2936)
  t392 = extract<39:32>(v2936)
  t393 = extract<31:24>(v2936)
  t394 = extract<23:16>(v2936)
  t395 = extract<15:8>(v2936)
  t396 = extract<63:56>(v2980)
  t397 = extract<55:48>(v2980)
  t398 = extract<47:40>(v2980)
  t399 = extract<39:32>(v2980)
  t400 = extract<31:24>(v2980)
  t401 = extract<23:16>(v2980)
  t402 = extract<15:8>(v2980)
  t403 = extract<63:56>(v2993)
  t404 = extract<55:48>(v2993)
  t405 = extract<47:40>(v2993)
  t406 = extract<39:32>(v2993)
  t407 = extract<31:24>(v2993)
  t408 = extract<23:16>(v2993)
  t409 = extract<15:8>(v2993)
  t410 = extract<63:56>(v3019)
  t411 = extract<55:48>(v3019)
  t412 = extract<47:40>(v3019)
  t413 = extract<39:32>(v3019)
  t414 = extract<31:24>(v3019)
  t415 = extract<23:16>(v3019)
  t416 = extract<15:8>(v3019)
  t417 = extract<63:56>(v3045)
  t418 = extract<55:48>(v3045)
  t419 = extract<47:40>(v3045)
  t420 = extract<39:32>(v3045)
  t421 = extract<31:24>(v3045)
  t422 = extract<23:16>(v3045)
  t423 = extract<15:8>(v3045)
  t424 = extract<63:56>(v3131)
  t425 = extract<55:48>(v3131)
  t426 = extract<47:40>(v3131)
  t427 = extract<39:32>(v3131)
  t428 = extract<31:24>(v3131)
  t429 = extract<23:16>(v3131)
  t430 = extract<15:8>(v3131)
  t431 = extract<63:56>(v3150)
  t432 = extract<55:48>(v3150)
  t433 = extract<47:40>(v3150)
  t434 = extract<39:32>(v3150)
  t435 = extract<31:24>(v3150)
  t436 = extract<23:16>(v3150)
  t437 = extract<15:8>(v3150)
  t438 = extract<31:0>(v3223)
  t439 = (v3205 - v3188)
  t440 = (v3230 + zext<?>(v3258))
  t441 = -(v3378)
  t442 = (v3401 - v3378)
  t443 = ((extract<31:0>(v3439) + v3415) + zext<?>(v3443))
  t444 = extract<63:56>(v3702)
  t445 = extract<55:48>(v3702)
  t446 = extract<47:40>(v3702)
  t447 = extract<39:32>(v3702)
  t448 = extract<31:24>(v3702)
  t449 = extract<23:16>(v3702)
  t450 = extract<15:8>(v3702)
  t451 = (v4009 - v4016)
  t452 = (extract<31:0>(v4053) & extract<31:0>(v3941))
  t453 = (0x1 & v4055)
  t454 = extract<63:56>(v4731)
  t455 = extract<55:48>(v4731)
  t456 = extract<47:40>(v4731)
  t457 = extract<39:32>(v4731)
  t458 = extract<31:24>(v4730)
  t459 = extract<23:16>(v4730)
  t460 = extract<15:8>(v4730)
  t461 = extract<63:56>(v5536)
  t462 = extract<55:48>(v5536)
  t463 = extract<47:40>(v5536)
  t464 = extract<39:32>(v5536)
  t465 = extract<31:24>(v5536)
  t466 = extract<23:16>(v5536)
  t467 = extract<15:8>(v5536)
  t468 = extract<63:56>(v6393)
  t469 = extract<55:48>(v6393)
  t470 = extract<47:40>(v6393)
  t471 = extract<39:32>(v6393)
  t472 = extract<31:24>(v6393)
  t473 = extract<23:16>(v6393)
  t474 = extract<15:8>(v6393)
  t475 = extract<63:56>(v6451)
  t476 = extract<55:48>(v6451)
  t477 = extract<47:40>(v6451)
  t478 = extract<39:32>(v6451)
  t479 = extract<31:24>(v6451)
  t480 = extract<23:16>(v6451)
  t481 = extract<15:8>(v6451)
  t482 = extract<63:56>(v6651)
  t483 = extract<55:48>(v6651)
  t484 = extract<47:40>(v6651)
  t485 = extract<39:32>(v6651)
  t486 = extract<31:24>(v6651)
  t487 = extract<23:16>(v6651)
  t488 = extract<15:8>(v6651)
  t489 = extract<63:56>(v6803)
  t490 = extract<55:48>(v6803)
  t491 = extract<47:40>(v6803)
  t492 = extract<39:32>(v6803)
  t493 = extract<31:24>(v6803)
  t494 = extract<23:16>(v6803)
  t495 = extract<15:8>(v6803)
  t496 = extract<63:56>(v7011)
  t497 = extract<55:48>(v7011)
  t498 = extract<47:40>(v7011)
  t499 = extract<39:32>(v7011)
  t500 = extract<31:24>(v7011)
  t501 = extract<23:16>(v7011)
  t502 = extract<15:8>(v7011)
  t503 = (extract<31:0>(v6978) ^ extract<31:0>(v7000))
  t504 = (0x93a2b6a9 * v7030)
  t505 = (extract<31:0>(v7060) ^ extract<31:0>(v7076))
  t506 = (0x5311c9cb * v7083)
  t507 = (v7091 ^ v7038)
  t508 = extract<31:0>(v7133)
  t509 = extract<63:56>(v7221)
  t510 = extract<55:48>(v7221)
  t511 = extract<47:40>(v7221)
  t512 = extract<39:32>(v7221)
  t513 = extract<31:24>(v7221)
  t514 = extract<23:16>(v7221)
  t515 = extract<15:8>(v7221)
  t516 = extract<63:56>(v7443)
  t517 = extract<55:48>(v7443)
  t518 = extract<47:40>(v7443)
  t519 = extract<39:32>(v7443)
  t520 = extract<31:24>(v7443)
  t521 = extract<23:16>(v7443)
  t522 = extract<15:8>(v7443)
  t523 = extract<63:56>(v7814)
  t524 = extract<55:48>(v7814)
  t525 = extract<47:40>(v7814)
  t526 = extract<39:32>(v7814)
  t527 = extract<31:24>(v7814)
  t528 = extract<23:16>(v7814)
  t529 = extract<15:8>(v7814)
  t530 = extract<63:56>(v7827)
  t531 = extract<55:48>(v7827)
  t532 = extract<47:40>(v7827)
  t533 = extract<39:32>(v7827)
  t534 = extract<31:24>(v7827)
  t535 = extract<23:16>(v7827)
  t536 = extract<15:8>(v7827)
  t537 = extract<63:56>(v7840)
  t538 = extract<55:48>(v7840)
  t539 = extract<47:40>(v7840)
  t540 = extract<39:32>(v7840)
  t541 = extract<31:24>(v7840)
  t542 = extract<23:16>(v7840)
  t543 = extract<15:8>(v7840)
  t544 = extract<63:56>(v7853)
  t545 = extract<55:48>(v7853)
  t546 = extract<47:40>(v7853)
  t547 = extract<39:32>(v7853)
  t548 = extract<31:24>(v7853)
  t549 = extract<23:16>(v7853)
  t550 = extract<15:8>(v7853)
  t551 = extract<63:56>(v7866)
  t552 = extract<55:48>(v7866)
  t553 = extract<47:40>(v7866)
  t554 = extract<39:32>(v7866)
  t555 = extract<31:24>(v7866)
  t556 = extract<23:16>(v7866)
  t557 = extract<15:8>(v7866)
  t558 = extract<63:56>(v7351)
  t559 = extract<55:48>(v7351)
  t560 = extract<47:40>(v7351)
  t561 = extract<39:32>(v7351)
  t562 = extract<31:24>(v7351)
  t563 = extract<23:16>(v7351)
  t564 = extract<15:8>(v7351)
  t565 = extract<63:56>(v7901)
  t566 = extract<55:48>(v7901)
  t567 = extract<47:40>(v7901)
  t568 = extract<39:32>(v7901)
  t569 = extract<31:24>(v7901)
  t570 = extract<23:16>(v7901)
  t571 = extract<15:8>(v7901)
  t572 = extract<63:56>(v8407)
  t573 = extract<55:48>(v8407)
  t574 = extract<47:40>(v8407)
  t575 = extract<39:32>(v8407)
  t576 = extract<31:24>(v8407)
  t577 = extract<23:16>(v8407)
  t578 = extract<15:8>(v8407)
  t579 = extract<63:56>(v8676)
  t580 = extract<55:48>(v8676)
  t581 = extract<47:40>(v8676)
  t582 = extract<39:32>(v8676)
  t583 = extract<31:24>(v8676)
  t584 = extract<23:16>(v8676)
  t585 = extract<15:8>(v8676)
  t586 = extract<63:56>(v8689)
  t587 = extract<55:48>(v8689)
  t588 = extract<47:40>(v8689)
  t589 = extract<39:32>(v8689)
  t590 = extract<31:24>(v8689)
  t591 = extract<23:16>(v8689)
  t592 = extract<15:8>(v8689)
  t593 = extract<63:56>(v8702)
  t594 = extract<55:48>(v8702)
  t595 = extract<47:40>(v8702)
  t596 = extract<39:32>(v8702)
  t597 = extract<31:24>(v8702)
  t598 = extract<23:16>(v8702)
  t599 = extract<15:8>(v8702)
  t600 = extract<63:56>(v8715)
  t601 = extract<55:48>(v8715)
  t602 = extract<47:40>(v8715)
  t603 = extract<39:32>(v8715)
  t604 = extract<31:24>(v8715)
  t605 = extract<23:16>(v8715)
  t606 = extract<15:8>(v8715)
  t607 = extract<63:56>(v8728)
  t608 = extract<55:48>(v8728)
  t609 = extract<47:40>(v8728)
  t610 = extract<39:32>(v8728)
  t611 = extract<31:24>(v8728)
  t612 = extract<23:16>(v8728)
  t613 = extract<15:8>(v8728)
  t614 = extract<63:56>(v8741)
  t615 = extract<55:48>(v8741)
  t616 = extract<47:40>(v8741)
  t617 = extract<39:32>(v8741)
  t618 = extract<31:24>(v8741)
  t619 = extract<23:16>(v8741)
  t620 = extract<15:8>(v8741)
  t621 = extract<63:56>(v8767)
  t622 = extract<55:48>(v8767)
  t623 = extract<47:40>(v8767)
  t624 = extract<39:32>(v8767)
  t625 = extract<31:24>(v8767)
  t626 = extract<23:16>(v8767)
  t627 = extract<15:8>(v8767)
  t628 = (extract<31:0>(v8767) * 0xf373121d)
  t629 = (v9080 >> 0x1f)
  t630 = extract<63:56>(v9086)
  t631 = extract<55:48>(v9086)
  t632 = extract<47:40>(v9086)
  t633 = extract<39:32>(v9086)
  t634 = extract<31:24>(v9085)
  t635 = extract<23:16>(v9085)
  t636 = extract<15:8>(v9085)
  t637 = extract<63:56>(v9512)
  t638 = extract<55:48>(v9512)
  t639 = extract<47:40>(v9512)
  t640 = extract<39:32>(v9512)
  t641 = extract<31:24>(v9512)
  t642 = extract<23:16>(v9512)
  t643 = extract<15:8>(v9512)
  t644 = extract<63:56>(v10480)
  t645 = extract<55:48>(v10480)
  t646 = extract<47:40>(v10480)
  t647 = extract<39:32>(v10480)
  t648 = extract<31:24>(v10480)
  t649 = extract<23:16>(v10480)
  t650 = extract<15:8>(v10480)
  t651 = extract<63:56>(v10568)
  t652 = extract<55:48>(v10568)
  t653 = extract<47:40>(v10568)
  t654 = extract<39:32>(v10568)
  t655 = extract<31:24>(v10568)
  t656 = extract<23:16>(v10568)
  t657 = extract<15:8>(v10568)
  t658 = extract<63:56>(v11629)
  t659 = extract<55:48>(v11629)
  t660 = extract<47:40>(v11629)
  t661 = extract<39:32>(v11629)
  t662 = extract<31:24>(v11629)
  t663 = extract<23:16>(v11629)
  t664 = extract<15:8>(v11629)
  t665 = extract<63:56>(v11683)
  t666 = extract<55:48>(v11683)
  t667 = extract<47:40>(v11683)
  t668 = extract<39:32>(v11683)
  t669 = extract<63:56>(v12298)
  t670 = extract<55:48>(v12298)
  t671 = extract<47:40>(v12298)
  t672 = extract<39:32>(v12298)
  t673 = extract<31:24>(v12298)
  t674 = extract<23:16>(v12298)
  t675 = extract<15:8>(v12298)
  t676 = extract<63:56>(v12446)
  t677 = extract<55:48>(v12446)
  t678 = extract<47:40>(v12446)
  t679 = extract<39:32>(v12446)
  t680 = extract<31:24>(v12446)
  t681 = extract<23:16>(v12446)
  t682 = extract<15:8>(v12446)
  t683 = extract<63:56>(v12496)
  t684 = extract<55:48>(v12496)
  t685 = extract<47:40>(v12496)
  t686 = extract<39:32>(v12496)
  t687 = extract<31:24>(v12496)
  t688 = extract<23:16>(v12496)
  t689 = extract<15:8>(v12496)
  t690 = extract<63:56>(v13046)
  t691 = extract<55:48>(v13046)
  t692 = extract<47:40>(v13046)
  t693 = extract<39:32>(v13046)
  t694 = extract<31:24>(v13046)
  t695 = extract<23:16>(v13046)
  t696 = extract<15:8>(v13046)
  t697 = extract<63:56>(v13400)
  t698 = extract<55:48>(v13400)
  t699 = extract<47:40>(v13400)
  t700 = extract<39:32>(v13400)
  t701 = extract<63:56>(v13422)
  t702 = extract<55:48>(v13422)
  t703 = extract<47:40>(v13422)
  t704 = extract<39:32>(v13422)
  t705 = extract<31:24>(v13422)
  t706 = extract<23:16>(v13422)
  t707 = extract<15:8>(v13422)
  t708 = (0x1 | (0x1 | extract<7:0>(v9085)))
  t709 = zext<?>(v13476)
  t710 = extract<63:56>(v14078)
  t711 = extract<55:48>(v14078)
  t712 = extract<47:40>(v14078)
  t713 = extract<39:32>(v14078)
  t714 = extract<31:24>(v14078)
  t715 = extract<23:16>(v14078)
  t716 = extract<15:8>(v14078)
  t717 = extract<63:56>(v14091)
  t718 = extract<55:48>(v14091)
  t719 = extract<47:40>(v14091)
  t720 = extract<39:32>(v14091)
  t721 = extract<31:24>(v14091)
  t722 = extract<23:16>(v14091)
  t723 = extract<15:8>(v14091)
  t724 = extract<63:56>(v14104)
  t725 = extract<55:48>(v14104)
  t726 = extract<47:40>(v14104)
  t727 = extract<39:32>(v14104)
  t728 = extract<31:24>(v14104)
  t729 = extract<23:16>(v14104)
  t730 = extract<15:8>(v14104)
  t731 = extract<63:56>(v14117)
  t732 = extract<55:48>(v14117)
  t733 = extract<47:40>(v14117)
  t734 = extract<39:32>(v14117)
  t735 = extract<31:24>(v14117)
  t736 = extract<23:16>(v14117)
  t737 = extract<15:8>(v14117)
  t738 = extract<63:56>(v13296)
  t739 = extract<55:48>(v13296)
  t740 = extract<47:40>(v13296)
  t741 = extract<39:32>(v13296)
  t742 = extract<31:24>(v13296)
  t743 = extract<23:16>(v13296)
  t744 = extract<15:8>(v13296)
  t745 = extract<63:56>(v13346)
  t746 = extract<55:48>(v13346)
  t747 = extract<47:40>(v13346)
  t748 = extract<39:32>(v13346)
  t749 = extract<31:24>(v13346)
  t750 = extract<23:16>(v13346)
  t751 = extract<15:8>(v13346)
  t752 = extract<63:56>(v14152)
  t753 = extract<55:48>(v14152)
  t754 = extract<47:40>(v14152)
  t755 = extract<39:32>(v14152)
  t756 = extract<31:24>(v14152)
  t757 = extract<23:16>(v14152)
  t758 = extract<15:8>(v14152)
  t759 = extract<63:56>(v13522)
  t760 = extract<55:48>(v13522)
  t761 = extract<47:40>(v13522)
  t762 = extract<39:32>(v13522)
  t763 = extract<31:24>(v13522)
  t764 = extract<23:16>(v13522)
  t765 = extract<15:8>(v13522)
  t766 = extract<63:56>(v14242)
  t767 = extract<55:48>(v14242)
  t768 = extract<47:40>(v14242)
  t769 = extract<39:32>(v14242)
  t770 = extract<31:24>(v14242)
  t771 = extract<23:16>(v14242)
  t772 = extract<15:8>(v14242)
  t773 = extract<63:56>(v14321)
  t774 = extract<55:48>(v14321)
  t775 = extract<47:40>(v14321)
  t776 = extract<39:32>(v14321)
  t777 = extract<31:24>(v14321)
  t778 = extract<23:16>(v14321)
  t779 = extract<15:8>(v14321)
  t780 = extract<7:0>(v14572)
  t781 = (0x2 * extract<7:0>(v14572))
  t782 = (0x3 * extract<7:0>(v14572))
  t783 = (0x4 * extract<7:0>(v14572))
  t784 = (0x5 * extract<7:0>(v14572))
  t785 = (0x6 * extract<7:0>(v14572))
  t786 = (0x7 * extract<7:0>(v14572))
  t787 = (0x8 * extract<7:0>(v14572))
  t788 = (0x9 * extract<7:0>(v14572))
  t789 = (0xa * extract<7:0>(v14572))
  t790 = (0xb * extract<7:0>(v14572))
  t791 = (0xc * extract<7:0>(v14572))
  t792 = (0xd * extract<7:0>(v14572))
  t793 = (0xe * extract<7:0>(v14572))
  t794 = (0xf * extract<7:0>(v14572))
  t795 = (0x10 * extract<7:0>(v14572))
  t796 = (0x11 * extract<7:0>(v14572))
  t797 = (0x12 * extract<7:0>(v14572))
  t798 = (0x13 * extract<7:0>(v14572))
  t799 = (0x14 * extract<7:0>(v14572))
  t800 = (0x15 * extract<7:0>(v14572))
  t801 = (0x16 * extract<7:0>(v14572))
  t802 = (0x17 * extract<7:0>(v14572))
  t803 = (0x18 * extract<7:0>(v14572))
  t804 = (0x19 * extract<7:0>(v14572))
  t805 = (0x1a * extract<7:0>(v14572))
  t806 = (0x1b * extract<7:0>(v14572))
  t807 = (0x1c * extract<7:0>(v14572))
  t808 = (0x1d * extract<7:0>(v14572))
  t809 = (0x1e * extract<7:0>(v14572))
  t810 = (0x1f * extract<7:0>(v14572))
  t811 = (0x20 * extract<7:0>(v14572))
  t812 = (0x21 * extract<7:0>(v14572))
  t813 = (0x22 * extract<7:0>(v14572))
  t814 = (0x23 * extract<7:0>(v14572))
  t815 = (0x24 * extract<7:0>(v14572))
  t816 = (0x25 * extract<7:0>(v14572))
  t817 = (0x26 * extract<7:0>(v14572))
  t818 = (0x27 * extract<7:0>(v14572))
  t819 = (0x28 * extract<7:0>(v14572))
  t820 = (0x29 * extract<7:0>(v14572))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1812b6865: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18109bf65: mov rbp, rsp
    rbp = v2770;

    // 0x18109bf6f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18109bf7a: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18109bf83: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18109bf8f: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x18109bf97: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x18109bfd7: mov r15, rdx
    r15 = v2891;

    // 0x18109bfe4: mov rcx, r13
    rcx = v2897;

    // 0x18109bffb: mov r9, qword ptr [r12 + 0x78]
    r9 = v2048;

    // 0x18109c007: imul r8, rdx
    r8 = v2928;

    // 0x18109c015: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18109c024: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18109c03f: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x18109c04b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18109c057: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x18109c075: mov r8, qword ptr [r12 + 0x38]
    r8 = v2050;

    // 0x18109c07a: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x18109c0bc: add r8, r10
    r8 = t1;

    // 0x18109c0c6: add rdx, r10
    rdx = t2;

    // 0x18109c0da: imul rdx, r9
    rdx = t3;

    // 0x18109c0e8: mov r9, rdx
    r9 = v3171;

    // 0x18109c0eb: and r9, rcx
    r9 = t4;

    // 0x18109c0ee: lea r10, [rax + rdx]
    r10 = v3171;

    // 0x18109c0f2: and r10, rcx
    r10 = t5;

    // 0x18109c0f5: lea r11, [rax + rdx]
    r11 = v3171;

    // 0x18109c0f9: add r11, 0xc
    r11 = t6;

    // 0x18109c0fd: and r11, rcx
    r11 = t7;

    // 0x18109c104: mov r8, rdx
    r8 = v3171;

    // 0x18109c107: mov r14, rdx
    r14 = v3171;

    // 0x18109c10a: shr r8, 0x28
    r8 = t8;

    // 0x18109c10e: add eax, r8d
    rax = t9;

    // 0x18109c11c: adc ebx, eax
    rbx = t10;

    // 0x18109c11e: shl rbx, 0x28
    rbx = t11;

    // 0x18109c122: or rbx, r11
    rbx = t12;

    // 0x18109c12c: sub rax, rbx
    rax = t13;

    // 0x18109c12f: imul rax, r15
    rax = v3289;

    // 0x18109c154: imul r11, r15
    r11 = v3322;

    // 0x18109c170: mov r11, r10
    r11 = v3363;

    // 0x18109c176: mov r13, r14
    r13 = v3221;

    // 0x18109c179: lea rbx, [r10 + r14]
    rbx = v3221;

    // 0x18109c17d: and rbx, rcx
    rbx = t14;

    // 0x18109c180: add r14, r10
    r14 = v3221;

    // 0x18109c183: add r14, 0xc
    r14 = t15;

    // 0x18109c187: and r14, rcx
    r14 = t16;

    // 0x18109c18e: add r10d, r8d
    r10 = t17;

    // 0x18109c197: seta r9b
    r9 = t18;

    // 0x18109c19e: adc r9d, r10d
    r9 = t19;

    // 0x18109c1a1: shl r9, 0x28
    r9 = t20;

    // 0x18109c1a5: or r9, r14
    r9 = t21;

    // 0x18109c1d7: mov r11, rsi
    r11 = v3529;

    // 0x18109c1da: sub r11, r9
    r11 = t22;

    // 0x18109c1dd: imul r11, r15
    r11 = v3533;

    // 0x18109c222: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2833;

    // 0x18109c230: mov r8, qword ptr [rbp - 0x88]
    r8 = v2818;

    // 0x18109c25b: mov rdx, r13
    rdx = v3374;

    // 0x18109c25e: mov r12, r13
    r12 = v3374;

    // 0x18109c261: xor r12, r8
    r12 = t23;

    // 0x18109c264: imul r12, r8
    r12 = t24;

    // 0x18109c268: mov rcx, r12
    rcx = v3713;

    // 0x18109c26b: shr rcx, 0x3c
    rcx = t25;

    // 0x18109c26f: mov r10, r12
    r10 = v3713;

    // 0x18109c272: shr r10, 0x20
    r10 = t26;

    // 0x18109c276: shr r10, cl
    r10 = t27;

    // 0x18109c279: xor r10, r12
    r10 = t28;

    // 0x18109c286: mov rax, r13
    rax = v3374;

    // 0x18109c289: xor rax, r12
    rax = t29;

    // 0x18109c28c: imul rax, r12
    rax = t30;

    // 0x18109c290: mov rcx, rax
    rcx = v3760;

    // 0x18109c293: shr rcx, 0x3c
    rcx = t31;

    // 0x18109c297: mov r13, rax
    r13 = v3760;

    // 0x18109c29a: shr r13, 0x20
    r13 = t32;

    // 0x18109c29e: shr r13, cl
    r13 = t33;

    // 0x18109c2a1: imul r10, r8
    r10 = t34;

    // 0x18109c2a5: xor r13, rax
    r13 = t35;

    // 0x18109c2a8: imul r13, r12
    r13 = t36;

    // 0x18109c2ac: xor r13, r10
    r13 = t37;

    // 0x18109c2bb: xor r12, r13
    r12 = t38;

    // 0x18109c2be: setne al
    rax = t39;

    // 0x18109c2d2: mov r8, rdx
    r8 = v3702;

    // 0x18109c2d5: xor r8, rax
    r8 = t40;

    // 0x18109c2d8: imul r8, rax
    r8 = t41;

    // 0x18109c2dc: mov rcx, r8
    rcx = v3851;

    // 0x18109c2df: shr rcx, 0x3c
    rcx = t42;

    // 0x18109c2e3: mov r13, r8
    r13 = v3851;

    // 0x18109c2e6: shr r13, 0x20
    r13 = t43;

    // 0x18109c2ea: shr r13, cl
    r13 = t44;

    // 0x18109c2ed: xor r13, r8
    r13 = t45;

    // 0x18109c2f0: imul r13, rax
    r13 = t46;

    // 0x18109c2f4: xor r13, r10
    r13 = t47;

    // 0x18109c303: xor rax, r13
    rax = t48;

    // 0x18109c306: setne cl
    rcx = t49;

    // 0x18109c313: or rax, r12
    rax = t50;

    // 0x18109c316: sete r8b
    r8 = t51;

    // 0x18109c324: mov r12, rdx
    r12 = v3702;

    // 0x18109c32e: xor r12, rax
    r12 = t52;

    // 0x18109c331: imul r12, rax
    r12 = t53;

    // 0x18109c335: mov rcx, r12
    rcx = v3965;

    // 0x18109c338: shr rcx, 0x3c
    rcx = t54;

    // 0x18109c33c: mov r13, r12
    r13 = v3965;

    // 0x18109c33f: shr r13, 0x20
    r13 = t55;

    // 0x18109c343: shr r13, cl
    r13 = t56;

    // 0x18109c34a: xor r13, r12
    r13 = t57;

    // 0x18109c34d: imul r13, rax
    r13 = t58;

    // 0x18109c351: xor r13, r10
    r13 = t59;

    // 0x18109c366: setne cl
    rcx = t60;

    // 0x18109c36d: sete r9b
    r9 = t61;

    // 0x18109c371: and r9d, r8d
    r9 = t62;

    // 0x18109c374: mov rax, r9
    rax = v4056;

    // 0x18109c377: imul rax, r15
    rax = t63;

    // 0x18109c37b: mov r11, rsi
    r11 = v3529;

    // 0x18109c37e: mov rcx, rsi
    rcx = v3529;

    // 0x18109c384: lea r8, [rax + rbx]
    r8 = t64;

    // 0x18109c388: sub rcx, rax
    rcx = t65;

    // 0x18109c38b: mov r12, qword ptr [rbp - 0x30]
    r12 = v2893;

    // 0x18109c38f: imul rcx, r12
    rcx = v4083;

    // 0x18109c3a8: mov rsi, rdi
    rsi = v3650;

    // 0x18109c3c2: mov rbx, r8
    rbx = v4138;

    // 0x18109c3e9: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2897;

    // 0x18109c3ff: mov r13, rbx
    r13 = v4140;

    // 0x18109c409: imul r8, rax
    r8 = v4185;

    // 0x18109c40d: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2831;

    // 0x18109c421: mov r8, rsi
    r8 = v4112;

    // 0x18109c44f: mov rcx, rdi
    rcx = v4219;

    // 0x18109c46f: xor rdx, rax
    rdx = t66;

    // 0x18109c472: imul rdx, rax
    rdx = t67;

    // 0x18109c476: mov rcx, rdx
    rcx = v4317;

    // 0x18109c479: shr rcx, 0x3c
    rcx = t68;

    // 0x18109c47d: mov r8, rdx
    r8 = v4317;

    // 0x18109c480: shr r8, 0x20
    r8 = t69;

    // 0x18109c484: shr r8, cl
    r8 = t70;

    // 0x18109c487: xor r8, rdx
    r8 = t71;

    // 0x18109c48a: imul r8, rax
    r8 = t72;

    // 0x18109c48e: xor r8, r10
    r8 = t73;

    // 0x18109c49b: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3301;

    // 0x18109c49f: mov rsi, rdi
    rsi = v4366;

    // 0x18109c4a2: xor rsi, rax
    rsi = v4364;

    // 0x18109c4a9: mov rcx, rsi
    rcx = v4377;

    // 0x18109c4b0: mov rbx, rsi
    rbx = v4377;

    // 0x18109c4c4: add r14, r8
    r14 = t74;

    // 0x18109c4d8: mov rsi, rdi
    rsi = v4366;

    // 0x18109c4db: xor rsi, rax
    rsi = v4427;

    // 0x18109c4e2: mov rcx, rsi
    rcx = v4438;

    // 0x18109c4e9: mov r8, rsi
    r8 = v4438;

    // 0x18109c514: mov rsi, rdi
    rsi = v4366;

    // 0x18109c517: xor rsi, rax
    rsi = v4494;

    // 0x18109c51e: mov rcx, rsi
    rcx = v4505;

    // 0x18109c525: mov rbx, rsi
    rbx = v4505;

    // 0x18109c546: mov rdx, rax
    rdx = v4554;

    // 0x18109c553: xor rdi, rax
    rdi = v4563;

    // 0x18109c55a: mov rcx, rdi
    rcx = v4572;

    // 0x18109c561: mov rsi, rdi
    rsi = v4572;

    // 0x18109c5a1: mov rdi, rcx
    rdi = v4684;

    // 0x18109c5ae: mov r13, qword ptr [rbp - 0x28]
    r13 = v3032;

    // 0x18109c5b2: mov rsi, r13
    rsi = v4690;

    // 0x18109c5b5: xor rsi, rdx
    rsi = v4688;

    // 0x18109c5bc: mov rcx, rsi
    rcx = v4701;

    // 0x18109c5c3: mov rax, rsi
    rax = v4701;

    // 0x18109c5cd: and edi, r9d
    rdi = t75;

    // 0x18109c5e5: mov rsi, r13
    rsi = v4690;

    // 0x18109c5e8: xor rsi, rdx
    rsi = v4760;

    // 0x18109c5ef: mov rcx, rsi
    rcx = v4771;

    // 0x18109c5f6: mov r9, rsi
    r9 = v4771;

    // 0x18109c621: mov rsi, r13
    rsi = v4690;

    // 0x18109c624: xor rsi, rdx
    rsi = v4827;

    // 0x18109c62b: mov rcx, rsi
    rcx = v4838;

    // 0x18109c632: mov r9, rsi
    r9 = v4838;

    // 0x18109c653: imul r14, rdi
    r14 = t76;

    // 0x18109c657: mov rsi, r12
    rsi = v4091;

    // 0x18109c65c: mov r12, qword ptr [rbp - 0x68]
    r12 = v2833;

    // 0x18109c66d: sub r9, r14
    r9 = t77;

    // 0x18109c677: imul r9, rdx
    r9 = v4913;

    // 0x18109c68e: mov rdi, r13
    rdi = v4690;

    // 0x18109c691: xor rdi, rsi
    rdi = v4954;

    // 0x18109c698: mov rcx, rdi
    rcx = v4965;

    // 0x18109c69f: mov r8, rdi
    r8 = v4965;

    // 0x18109c6a6: shr r8, cl
    r8 = v4980;

    // 0x18109c6ce: mov r8, rsi
    r8 = v5028;

    // 0x18109c6df: mov rsi, r13
    rsi = v4690;

    // 0x18109c6e2: xor rsi, rdx
    rsi = v5048;

    // 0x18109c6e9: mov rcx, rsi
    rcx = v5059;

    // 0x18109c6f0: mov rdi, rsi
    rdi = v5059;

    // 0x18109c704: add r9, r14
    r9 = t78;

    // 0x18109c707: sub rdi, r9
    rdi = t79;

    // 0x18109c714: add rbx, rdi
    rbx = t80;

    // 0x18109c725: mov r10, qword ptr [rbp - 0x18]
    r10 = v2805;

    // 0x18109c729: mov rdx, r10
    rdx = v5138;

    // 0x18109c72c: xor rdx, rax
    rdx = t81;

    // 0x18109c72f: imul rdx, rax
    rdx = t82;

    // 0x18109c733: mov rcx, rdx
    rcx = v5149;

    // 0x18109c736: shr rcx, 0x3c
    rcx = t83;

    // 0x18109c73a: mov rsi, rdx
    rsi = v5149;

    // 0x18109c73d: shr rsi, 0x20
    rsi = t84;

    // 0x18109c741: shr rsi, cl
    rsi = t85;

    // 0x18109c744: add rbx, r9
    rbx = v5106;

    // 0x18109c747: xor rsi, rdx
    rsi = t86;

    // 0x18109c74a: imul rsi, rax
    rsi = t87;

    // 0x18109c758: mov rdx, r10
    rdx = v5138;

    // 0x18109c75b: xor rdx, rax
    rdx = t88;

    // 0x18109c75e: imul rdx, rax
    rdx = t89;

    // 0x18109c762: mov rcx, rdx
    rcx = v5208;

    // 0x18109c765: shr rcx, 0x3c
    rcx = t90;

    // 0x18109c769: mov rdi, rdx
    rdi = v5208;

    // 0x18109c76c: shr rdi, 0x20
    rdi = t91;

    // 0x18109c770: shr rdi, cl
    rdi = t92;

    // 0x18109c773: xor rdi, rdx
    rdi = t93;

    // 0x18109c776: imul rdi, rax
    rdi = t94;

    // 0x18109c77a: xor rdi, rsi
    rdi = t95;

    // 0x18109c787: xor rax, rdi
    rax = t96;

    // 0x18109c794: mov rdi, r10
    rdi = v5138;

    // 0x18109c797: xor rdi, rdx
    rdi = t97;

    // 0x18109c79a: imul rdi, rdx
    rdi = t98;

    // 0x18109c79e: mov rcx, rdi
    rcx = v5275;

    // 0x18109c7a1: shr rcx, 0x3c
    rcx = t99;

    // 0x18109c7a5: mov r9, rdi
    r9 = v5275;

    // 0x18109c7a8: shr r9, 0x20
    r9 = t100;

    // 0x18109c7ac: shr r9, cl
    r9 = t101;

    // 0x18109c7af: xor r9, rdi
    r9 = t102;

    // 0x18109c7b2: imul r9, rdx
    r9 = t103;

    // 0x18109c7b6: xor r9, rsi
    r9 = t104;

    // 0x18109c7c3: mov rdi, r10
    rdi = v5138;

    // 0x18109c7c6: xor rdi, rdx
    rdi = t105;

    // 0x18109c7c9: imul rdi, rdx
    rdi = t106;

    // 0x18109c7cd: mov rcx, rdi
    rcx = v5333;

    // 0x18109c7d0: shr rcx, 0x3c
    rcx = t107;

    // 0x18109c7d4: mov r8, rdi
    r8 = v5333;

    // 0x18109c7d7: shr r8, 0x20
    r8 = t108;

    // 0x18109c7db: shr r8, cl
    r8 = t109;

    // 0x18109c7e8: xor rcx, r9
    rcx = t110;

    // 0x18109c7eb: or rcx, rax
    rcx = t111;

    // 0x18109c7ee: xor r8, rdi
    r8 = t112;

    // 0x18109c7f1: imul r8, rdx
    r8 = t113;

    // 0x18109c7f5: xor r8, rsi
    r8 = t114;

    // 0x18109c802: xor rax, r8
    rax = t115;

    // 0x18109c81c: sub rdi, rbx
    rdi = t116;

    // 0x18109c823: mov r9, rdi
    r9 = v5437;

    // 0x18109c828: or rax, rcx
    rax = t117;

    // 0x18109c836: sete dl
    rdx = t118;

    // 0x18109c843: mov rdi, r10
    rdi = v5138;

    // 0x18109c846: xor rdi, rax
    rdi = t119;

    // 0x18109c849: imul rdi, rax
    rdi = t120;

    // 0x18109c84d: mov rcx, rdi
    rcx = v5474;

    // 0x18109c850: shr rcx, 0x3c
    rcx = t121;

    // 0x18109c854: mov r8, rdi
    r8 = v5474;

    // 0x18109c857: mov r10, rdi
    r10 = v5474;

    // 0x18109c85a: shr r8, 0x20
    r8 = t122;

    // 0x18109c85e: shr r8, cl
    r8 = t123;

    // 0x18109c864: mov rdi, rdx
    rdi = v5505;

    // 0x18109c86e: xor r8, r10
    r8 = t124;

    // 0x18109c871: imul r8, rax
    r8 = t125;

    // 0x18109c875: xor r8, rsi
    r8 = t126;

    // 0x18109c87f: mov rax, r8
    rax = v5536;

    // 0x18109c882: sub rax, rbx
    rax = t127;

    // 0x18109c885: sub rax, r9
    rax = v5556;

    // 0x18109c899: mov rsi, r14
    rsi = v5459;

    // 0x18109c8a3: mov rcx, rsi
    rcx = v5594;

    // 0x18109c8aa: mov r15, rsi
    r15 = v5594;

    // 0x18109c8be: add r11, rax
    r11 = t128;

    // 0x18109c8d2: mov rdx, r14
    rdx = v5459;

    // 0x18109c8d5: mov rsi, r14
    rsi = v5459;

    // 0x18109c8df: mov rcx, rdx
    rcx = v5657;

    // 0x18109c8e6: mov r14, rdx
    r14 = v5657;

    // 0x18109c8fb: add r9, r11
    r9 = v5697;

    // 0x18109c8fe: add r9, rbx
    r9 = v5178;

    // 0x18109c901: mov rax, qword ptr [rbp - 0x20]
    rax = v4140;

    // 0x18109c912: sub r10, r9
    r10 = t129;

    // 0x18109c915: add r9, qword ptr [rbp - 0xb0]
    r9 = t130;

    // 0x18109c927: add r9, r10
    r9 = v5736;

    // 0x18109c948: mov rdx, rsi
    rdx = v5648;

    // 0x18109c952: mov rcx, rdx
    rcx = v5801;

    // 0x18109c959: mov r14, rdx
    r14 = v5801;

    // 0x18109c988: mov rdx, rsi
    rdx = v5648;

    // 0x18109c98b: mov r14, rsi
    r14 = v5648;

    // 0x18109c99c: mov rcx, rdx
    rcx = v5886;

    // 0x18109c9a3: mov r12, rdx
    r12 = v5886;

    // 0x18109c9d7: mov r8, r13
    r8 = v4690;

    // 0x18109c9da: mov rsi, r13
    rsi = v4690;

    // 0x18109c9dd: xor rsi, r12
    rsi = v5963;

    // 0x18109c9e4: mov rcx, rsi
    rcx = v5976;

    // 0x18109c9eb: mov rdi, rsi
    rdi = v5976;

    // 0x18109c9ff: mov rdx, r8
    rdx = v5965;

    // 0x18109ca02: xor rdx, r13
    rdx = v6005;

    // 0x18109ca09: mov rcx, rdx
    rcx = v6016;

    // 0x18109ca10: mov rax, rdx
    rax = v6016;

    // 0x18109ca42: mov rdx, r8
    rdx = v5965;

    // 0x18109ca45: xor rdx, rax
    rdx = v6083;

    // 0x18109ca4c: mov rcx, rdx
    rcx = v6094;

    // 0x18109ca53: mov rsi, rdx
    rsi = v6094;

    // 0x18109ca7e: xor r8, rdx
    r8 = v6150;

    // 0x18109ca85: mov rcx, r8
    rcx = v6159;

    // 0x18109ca8c: mov r13, r8
    r13 = v6159;

    // 0x18109cac9: mov rsi, r14
    rsi = v5866;

    // 0x18109cad3: mov rcx, rsi
    rcx = v6263;

    // 0x18109cada: mov rdi, rsi
    rdi = v6263;

    // 0x18109cae7: mov r14, qword ptr [rbp - 0x10]
    r14 = v5950;

    // 0x18109cafc: mov rax, rdi
    rax = v6314;

    // 0x18109caff: sub rax, rbx
    rax = t131;

    // 0x18109cb02: sub rax, qword ptr [rbp - 0xb8]
    rax = v6334;

    // 0x18109cb09: sub rax, r11
    rax = v6342;

    // 0x18109cb0c: sub rax, r10
    rax = v6350;

    // 0x18109cb19: add rcx, rax
    rcx = t132;

    // 0x18109cb20: mov rbx, r14
    rbx = v6296;

    // 0x18109cb27: add rcx, r9
    rcx = v5761;

    // 0x18109cb3b: mov r8, qword ptr [rbp - 0x78]
    r8 = v4657;

    // 0x18109cb46: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4040;

    // 0x18109cb4a: or rsi, qword ptr [rbp - 0xd0]
    rsi = t133;

    // 0x18109cb5f: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2833;

    // 0x18109cb7b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3006;

    // 0x18109cb85: add rdx, qword ptr [rbp - 0xf0]
    rdx = v3112;

    // 0x18109cb9d: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3827;

    // 0x18109cba4: mov r12, qword ptr [rbp - 0x80]
    r12 = v4921;

    // 0x18109cba8: or r10, r12
    r10 = t134;

    // 0x18109cbab: or r10, rsi
    r10 = t135;

    // 0x18109cbae: mov r9, qword ptr [rbp - 0x30]
    r9 = v5028;

    // 0x18109cbb2: or r10, r9
    r10 = v6552;

    // 0x18109cbb5: or r10, r8
    r10 = v6561;

    // 0x18109cbb8: mov rsi, r10
    rsi = v6568;

    // 0x18109cbbb: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3131;

    // 0x18109cbc2: imul rsi, rcx
    rsi = t136;

    // 0x18109cbc6: sub rdx, rsi
    rdx = t137;

    // 0x18109cbc9: mov r11, qword ptr [rbp - 0x70]
    r11 = v5414;

    // 0x18109cbd1: sub rcx, rsi
    rcx = t138;

    // 0x18109cbd4: sub rcx, rdx
    rcx = v6597;

    // 0x18109cbd7: add rsi, r15
    rsi = t139;

    // 0x18109cbda: add rsi, rdx
    rsi = v6613;

    // 0x18109cbdd: mov r14, qword ptr [rbp - 0xa0]
    r14 = v5505;

    // 0x18109cbe4: mov rdx, r14
    rdx = v6629;

    // 0x18109cbe7: or rdx, qword ptr [rbp - 0x18]
    rdx = v5744;

    // 0x18109cbeb: or rdx, rbx
    rdx = v6380;

    // 0x18109cbf2: add rsi, rcx
    rsi = v6621;

    // 0x18109cbf9: mov r8, qword ptr [rbp - 0x110]
    r8 = v2936;

    // 0x18109cc00: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v4097;

    // 0x18109cc07: sub rbx, r8
    rbx = t140;

    // 0x18109cc14: add rbx, rcx
    rbx = t141;

    // 0x18109cc17: imul rbx, qword ptr [rbp - 0x38]
    rbx = t142;

    // 0x18109cc1c: sub rcx, rbx
    rcx = t143;

    // 0x18109cc1f: mov rsi, rcx
    rsi = v6696;

    // 0x18109cc22: sub rsi, r8
    rsi = t144;

    // 0x18109cc25: add rsi, qword ptr [rbp - 0x60]
    rsi = t145;

    // 0x18109cc29: add rbx, r8
    rbx = t146;

    // 0x18109cc2c: mov r8, r9
    r8 = v6559;

    // 0x18109cc2f: or r8, r12
    r8 = v6543;

    // 0x18109cc32: imul r8, rcx
    r8 = v6696;

    // 0x18109cc36: sub rsi, r8
    rsi = t147;

    // 0x18109cc39: sub rcx, r8
    rcx = t148;

    // 0x18109cc3c: add rbx, r8
    rbx = t149;

    // 0x18109cc43: mov r9, r11
    r9 = v6591;

    // 0x18109cc46: sub rcx, rsi
    rcx = v6751;

    // 0x18109cc49: add rbx, rsi
    rbx = v6759;

    // 0x18109cc56: add rsi, rbx
    rsi = t150;

    // 0x18109cc5d: add rsi, rcx
    rsi = v6791;

    // 0x18109cc75: mov r11, qword ptr [rbp - 0x118]
    r11 = v2980;

    // 0x18109cc7c: sub r11, rcx
    r11 = t151;

    // 0x18109cc89: add r11, rsi
    r11 = t152;

    // 0x18109cc8c: mov r8, r10
    r8 = v6568;

    // 0x18109cc8f: imul r8, r11
    r8 = t153;

    // 0x18109cc96: sub rax, r8
    rax = t154;

    // 0x18109cc99: add rax, rsi
    rax = t155;

    // 0x18109cc9c: sub r11, r8
    r11 = t156;

    // 0x18109cc9f: add r8, rcx
    r8 = t157;

    // 0x18109cca6: sub r11, rax
    r11 = v6889;

    // 0x18109cca9: add r8, rax
    r8 = v6897;

    // 0x18109ccb6: add rax, r8
    rax = t158;

    // 0x18109ccb9: mov r13, rax
    r13 = v6927;

    // 0x18109ccc4: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3474;

    // 0x18109ccdb: mov r12, qword ptr [rbp - 0xe8]
    r12 = v3702;

    // 0x18109cce2: mov rax, r12
    rax = v6967;

    // 0x18109cce5: xor rax, r8
    rax = t159;

    // 0x18109cce8: imul rax, r8
    rax = t160;

    // 0x18109ccec: mov rcx, rax
    rcx = v6978;

    // 0x18109ccef: shr rcx, 0x3c
    rcx = t161;

    // 0x18109ccf3: mov rsi, rax
    rsi = v6978;

    // 0x18109ccf6: shr rsi, 0x20
    rsi = t162;

    // 0x18109ccfa: shr rsi, cl
    rsi = t163;

    // 0x18109cd01: add r13, r11
    r13 = v6935;

    // 0x18109cd08: xor eax, esi
    rax = t164;

    // 0x18109cd0a: imul r8d, eax
    r8 = t165;

    // 0x18109cd18: mov rsi, r12
    rsi = v6967;

    // 0x18109cd1b: xor rsi, rax
    rsi = t166;

    // 0x18109cd1e: imul rsi, rax
    rsi = t167;

    // 0x18109cd22: mov rcx, rsi
    rcx = v7054;

    // 0x18109cd25: mov r11, rsi
    r11 = v7054;

    // 0x18109cd28: shr rcx, 0x3c
    rcx = t168;

    // 0x18109cd2c: shr rsi, 0x20
    rsi = t169;

    // 0x18109cd30: shr rsi, cl
    rsi = t170;

    // 0x18109cd33: xor r11d, esi
    r11 = t171;

    // 0x18109cd36: imul eax, r11d
    rax = t172;

    // 0x18109cd3a: xor eax, r8d
    rax = t173;

    // 0x18109cd3d: mov r12, qword ptr [rbp - 0x90]
    r12 = v2993;

    // 0x18109cd44: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3045;

    // 0x18109cd4b: sub r12, rsi
    r12 = t174;

    // 0x18109cd4e: imul r10, r12
    r10 = t175;

    // 0x18109cd60: xor al, 0x76
    rax = t176;

    // 0x18109cd62: add al, 0xa2
    rax = t177;

    // 0x18109cd64: mov ecx, eax
    rcx = t178;

    // 0x18109cd68: add rbx, r13
    rbx = v7122;

    // 0x18109cd6b: mov rax, qword ptr [rbp - 0x28]
    rax = v3032;

    // 0x18109cd6f: add r13, rax
    r13 = v7159;

    // 0x18109cd72: sub rax, rsi
    rax = t179;

    // 0x18109cd75: sub rax, r10
    rax = t180;

    // 0x18109cd78: sub r12, r10
    r12 = t181;

    // 0x18109cd7b: lea rcx, [r10 + rsi]
    rcx = t182;

    // 0x18109cd7f: mov r8, qword ptr [rbp - 0x70]
    r8 = v5414;

    // 0x18109cd87: add rcx, rax
    rcx = v7193;

    // 0x18109cd8a: sub r12, rax
    r12 = v7185;

    // 0x18109cd91: add r12, rcx
    r12 = v7201;

    // 0x18109cd9b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5028;

    // 0x18109cd9f: or rcx, r14
    rcx = v6629;

    // 0x18109cda2: mov r11, qword ptr [rbp - 0x40]
    r11 = v6451;

    // 0x18109cda6: or r11, rcx
    r11 = v7249;

    // 0x18109cda9: or r11, qword ptr [rbp - 0xa8]
    r11 = t183;

    // 0x18109cdba: or rdx, qword ptr [rbp - 0x138]
    rdx = v2861;

    // 0x18109cdc1: mov rax, r8
    rax = v7195;

    // 0x18109cdc4: or rax, qword ptr [rbp - 0x18]
    rax = v5744;

    // 0x18109cdc8: or rdx, rax
    rdx = v7285;

    // 0x18109cdcb: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4921;

    // 0x18109cdcf: or rax, rdi
    rax = v7299;

    // 0x18109cdd2: or r8, rdi
    r8 = v7299;

    // 0x18109cdd5: or r8, r11
    r8 = t184;

    // 0x18109cdd8: or r11, rax
    r11 = t185;

    // 0x18109cddb: mov r14, qword ptr [rbp - 0x10]
    r14 = v6296;

    // 0x18109cddf: or r11, r14
    r11 = v7322;

    // 0x18109cde2: mov r10, qword ptr [rbp - 0x78]
    r10 = v6431;

    // 0x18109cde6: or r11, r10
    r11 = v7331;

    // 0x18109cde9: imul r11, qword ptr [rbp - 0x130]
    r11 = t186;

    // 0x18109cdf1: add r11, r15
    r11 = t187;

    // 0x18109ce02: mov r9, rbx
    r9 = v7151;

    // 0x18109ce0a: add rdi, r9
    rdi = v7367;

    // 0x18109ce0d: sub r13, r9
    r13 = v7161;

    // 0x18109ce10: or rax, rcx
    rax = v7301;

    // 0x18109ce13: or rax, r14
    rax = v7387;

    // 0x18109ce1a: add r13, rdi
    r13 = v7371;

    // 0x18109ce1d: or rdx, rcx
    rdx = v7242;

    // 0x18109ce20: or rdx, r14
    rdx = v7329;

    // 0x18109ce3b: add rcx, rax
    rcx = v7433;

    // 0x18109ce3e: imul rcx, rsi
    rcx = t188;

    // 0x18109ce46: or r8, r10
    r8 = v7315;

    // 0x18109ce57: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3058;

    // 0x18109ce6a: mov rdx, rcx
    rdx = v7469;

    // 0x18109ce87: add r8, rdx
    r8 = v7494;

    // 0x18109ce94: mov r15, qword ptr [rbp - 0x88]
    r15 = v2818;

    // 0x18109cea9: mov r10, qword ptr [rbp - 0xc0]
    r10 = v5648;

    // 0x18109ceb0: mov rdi, r10
    rdi = v7526;

    // 0x18109ceba: mov rcx, rdi
    rcx = v7537;

    // 0x18109cec1: mov rdx, rdi
    rdx = v7537;

    // 0x18109cee9: mov rcx, r10
    rcx = v7585;

    // 0x18109cef0: mov rbx, r10
    rbx = v7585;

    // 0x18109cf25: add r14, r8
    r14 = v7568;

    // 0x18109cf3d: mov rax, r15
    rax = v7518;

    // 0x18109cf4a: mov rdx, rcx
    rdx = v7654;

    // 0x18109cf78: mov r15, qword ptr [rbp - 0x128]
    r15 = v2673;

    // 0x18109cf7f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6393;

    // 0x18109cf86: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6651;

    // 0x18109cf8e: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6803;

    // 0x18109cf96: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7011;

    // 0x18109cfa1: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7221;

    // 0x18109cfbd: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7443;

    // 0x18109d000: sub r8, r14
    r8 = v7508;

    // 0x18109d003: add r8, rcx
    r8 = v7979;

    // 0x18109d006: add r12, qword ptr [rbp - 0x40]
    r12 = v7471;

    // 0x18109d00a: add r12, r14
    r12 = v7670;

    // 0x18109d00d: mov r11, qword ptr [rbp - 0x10]
    r11 = v6296;

    // 0x18109d015: add r12, r8
    r12 = v8017;

    // 0x18109d029: mov r8, qword ptr [rbp - 0x80]
    r8 = v4921;

    // 0x18109d02d: imul rcx, r8
    rcx = v8040;

    // 0x18109d03e: add rax, qword ptr [rbp - 0xd8]
    rax = t189;

    // 0x18109d053: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5505;

    // 0x18109d05e: sub rcx, rax
    rcx = v8044;

    // 0x18109d06e: mov r10, qword ptr [rbp - 0x18]
    r10 = v5744;

    // 0x18109d076: sub rcx, rsi
    rcx = v8082;

    // 0x18109d086: imul rcx, r8
    rcx = v8122;

    // 0x18109d091: add rcx, rax
    rcx = v8128;

    // 0x18109d094: add rcx, rsi
    rcx = v8136;

    // 0x18109d0a8: add rax, rdx
    rax = v8154;

    // 0x18109d0bc: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4731;

    // 0x18109d0c0: imul rax, rcx
    rax = t190;

    // 0x18109d0ce: imul rdx, rcx
    rdx = t191;

    // 0x18109d0dc: add rcx, rdx
    rcx = t192;

    // 0x18109d0df: imul rcx, r8
    rcx = v8201;

    // 0x18109d0e3: sub rdx, rcx
    rdx = t193;

    // 0x18109d0f0: add rsi, rdx
    rsi = t194;

    // 0x18109d0f8: sub rdx, rsi
    rdx = v8213;

    // 0x18109d105: add rdi, rdx
    rdi = t195;

    // 0x18109d10d: sub rdx, rdi
    rdx = v8235;

    // 0x18109d11a: add r8, rdx
    r8 = t196;

    // 0x18109d121: sub rdx, r8
    rdx = v8257;

    // 0x18109d12e: add r9, rdx
    r9 = t197;

    // 0x18109d135: sub rdx, r9
    rdx = v8279;

    // 0x18109d142: add r10, rdx
    r10 = t198;

    // 0x18109d149: add rax, qword ptr [rbp - 0x88]
    rax = t199;

    // 0x18109d150: add rax, rcx
    rax = t200;

    // 0x18109d153: add rax, rsi
    rax = v8331;

    // 0x18109d156: add rax, rdi
    rax = v8339;

    // 0x18109d159: add rax, r8
    rax = v8347;

    // 0x18109d15c: add rax, r9
    rax = v8355;

    // 0x18109d15f: add rax, r10
    rax = v8363;

    // 0x18109d16c: add rcx, rax
    rcx = t201;

    // 0x18109d16f: add rcx, qword ptr [rbp - 0x20]
    rcx = t202;

    // 0x18109d173: mov r12, r15
    r12 = v7812;

    // 0x18109d17d: pop rbp
    rbp = v2057;

    // 0x180ee21bf: mov rbp, rsp
    rbp = v8412;

    // 0x180ee21c9: mov r10, qword ptr [r12 + 0x50]
    r10 = v2234;

    // 0x180ee21d5: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180ee21dd: mov rdi, qword ptr [r12 + 0x198]
    rdi = v8166;

    // 0x180ee21f7: mov r9, rcx
    r9 = v8468;

    // 0x180ee2212: mov rdx, rsi
    rdx = v8447;

    // 0x180ee2236: mov rax, rdi
    rax = v8449;

    // 0x180ee2247: mov rdi, rdx
    rdi = v8555;

    // 0x180ee224a: mov rbx, rdx
    rbx = v8555;

    // 0x180ee2254: mov rdx, rdi
    rdx = v8561;

    // 0x180ee227f: mov rsi, rbx
    rsi = v8620;

    // 0x180ee2285: mov rax, r12
    rax = v8397;

    // 0x180ee22a0: mov rsi, qword ptr [rax]
    rsi = v7814;

    // 0x180ee22aa: mov rdx, qword ptr [rax + 0x38]
    rdx = v7827;

    // 0x180ee22b2: mov rdx, qword ptr [rax + 0x78]
    rdx = v7840;

    // 0x180ee22ba: mov rdx, qword ptr [rax + 0x80]
    rdx = v7853;

    // 0x180ee22c5: mov rdx, qword ptr [rax + 0xc8]
    rdx = v7866;

    // 0x180ee22d3: mov rdx, qword ptr [rax + 0x138]
    rdx = v2053;

    // 0x180ee22e1: mov rdx, qword ptr [rax + 0x170]
    rdx = v7405;

    // 0x180ee22ef: mov rdx, qword ptr [rax + 0x178]
    rdx = v7901;

    // 0x180ee2319: mov rsi, qword ptr [rax + 0x190]
    rsi = v8021;

    // 0x180ee2335: mov r15, r11
    r15 = v8819;

    // 0x180ee2338: xor r15, r8
    r15 = v8821;

    // 0x180ee233f: mov rcx, r15
    rcx = v8832;

    // 0x180ee2346: mov r9, r15
    r9 = v8832;

    // 0x180ee235a: mov rsi, r11
    rsi = v8819;

    // 0x180ee235d: xor rsi, r13
    rsi = v8861;

    // 0x180ee2364: mov rcx, rsi
    rcx = v8872;

    // 0x180ee236b: mov rax, rsi
    rax = v8872;

    // 0x180ee239d: mov r9, r11
    r9 = v8819;

    // 0x180ee23a0: xor r9, rsi
    r9 = v8939;

    // 0x180ee23a7: mov rcx, r9
    rcx = v8950;

    // 0x180ee23ae: mov r15, r9
    r15 = v8950;

    // 0x180ee23d9: mov r15, r11
    r15 = v8819;

    // 0x180ee23dc: xor r15, rsi
    r15 = v9006;

    // 0x180ee23e3: mov rcx, r15
    rcx = v9017;

    // 0x180ee23ea: mov r13, r15
    r13 = v9017;

    // 0x180ee240e: imul ecx, edx, 0xf373121d
    rcx = t203;

    // 0x180ee2414: shr ecx, 0x1f
    rcx = t204;

    // 0x180ee2417: imul rdi, rcx
    rdi = t205;

    // 0x180ee2426: mov rax, r11
    rax = v8819;

    // 0x180ee242d: mov r13, rax
    r13 = v9119;

    // 0x180ee2437: mov rax, r11
    rax = v8819;

    // 0x180ee243e: mov r15, rax
    r15 = v9141;

    // 0x180ee24b1: mov rbx, r11
    rbx = v8819;

    // 0x180ee24b4: mov r13, r11
    r13 = v8819;

    // 0x180ee24c4: mov rax, qword ptr [rbp - 0x18]
    rax = v8447;

    // 0x180ee24c8: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8434;

    // 0x180ee24d9: sub rax, rdi
    rax = t206;

    // 0x180ee24e6: add rdx, rax
    rdx = t207;

    // 0x180ee24ff: imul r12, rax
    r12 = v8653;

    // 0x180ee2503: add rdx, r12
    rdx = t208;

    // 0x180ee2509: add r14, rdi
    r14 = t209;

    // 0x180ee2511: add r14, rdx
    r14 = v9459;

    // 0x180ee253d: mov rax, qword ptr [rbp - 0x10]
    rax = v8561;

    // 0x180ee2544: imul rax, rcx
    rax = t210;

    // 0x180ee255d: mov rcx, rdx
    rcx = v9481;

    // 0x180ee2560: mov r12, rdx
    r12 = v9481;

    // 0x180ee256e: mov rdx, rcx
    rdx = v9562;

    // 0x180ee2597: mov rdi, r12
    rdi = v9549;

    // 0x180ee25ce: mov rdx, r13
    rdx = v9325;

    // 0x180ee25d1: xor r13, r15
    r13 = v9709;

    // 0x180ee25d8: mov rcx, r13
    rcx = v9720;

    // 0x180ee25df: mov r12, r13
    r12 = v9720;

    // 0x180ee25f3: mov r9, rdx
    r9 = v9711;

    // 0x180ee25f6: xor r9, rdi
    r9 = v9749;

    // 0x180ee25fd: mov rcx, r9
    rcx = v9760;

    // 0x180ee2604: mov rax, r9
    rax = v9760;

    // 0x180ee2636: mov r9, rdx
    r9 = v9711;

    // 0x180ee2639: xor r9, rdi
    r9 = v9827;

    // 0x180ee2640: mov rcx, r9
    rcx = v9838;

    // 0x180ee2647: mov r13, r9
    r13 = v9838;

    // 0x180ee2672: mov r9, rdx
    r9 = v9711;

    // 0x180ee267c: xor r9, rdi
    r9 = v9894;

    // 0x180ee2683: mov rcx, r9
    rcx = v9916;

    // 0x180ee268a: mov r13, r9
    r13 = v9916;

    // 0x180ee2709: mov rax, qword ptr [rbp - 0x40]
    rax = v9426;

    // 0x180ee2712: imul rax, r15
    rax = v9981;

    // 0x180ee2716: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8434;

    // 0x180ee2720: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9512;

    // 0x180ee2724: sub r14, rdx
    r14 = t211;

    // 0x180ee2727: add r14, rsi
    r14 = t212;

    // 0x180ee272a: add r14, rax
    r14 = t213;

    // 0x180ee2730: add r8, rdx
    r8 = t214;

    // 0x180ee2733: mov rdi, qword ptr [rbp - 0x80]
    rdi = v8468;

    // 0x180ee273b: add r8, r14
    r8 = v10196;

    // 0x180ee275a: mov r15, qword ptr [rbp - 0x28]
    r15 = v8449;

    // 0x180ee276e: mov rbx, qword ptr [rbp - 0x30]
    rbx = v8620;

    // 0x180ee2776: mov r12, qword ptr [rbp - 0x70]
    r12 = v9086;

    // 0x180ee277a: imul rdx, r12
    rdx = t215;

    // 0x180ee277e: mov r10, qword ptr [rbp - 0x18]
    r10 = v8447;

    // 0x180ee278f: sub rax, rdx
    rax = t216;

    // 0x180ee2795: add rcx, rdx
    rcx = t217;

    // 0x180ee279c: add rcx, rax
    rcx = v10300;

    // 0x180ee27d7: imul rdx, r12
    rdx = t218;

    // 0x180ee27de: sub rcx, rdx
    rcx = t219;

    // 0x180ee27e4: add rsi, rdx
    rsi = t220;

    // 0x180ee27e7: mov r8, rdi
    r8 = v10204;

    // 0x180ee27ee: add rsi, rcx
    rsi = v10395;

    // 0x180ee280f: imul rdi, r12
    rdi = t221;

    // 0x180ee2816: sub rcx, rdi
    rcx = t222;

    // 0x180ee281c: add rdx, rdi
    rdx = t223;

    // 0x180ee2823: mov r13, r8
    r13 = v10403;

    // 0x180ee2826: add rdx, rcx
    rdx = v10466;

    // 0x180ee284a: mov rdx, rbx
    rdx = v10254;

    // 0x180ee2856: imul rdx, r12
    rdx = t224;

    // 0x180ee285a: sub rcx, rdx
    rcx = t225;

    // 0x180ee285d: add rdi, rdx
    rdi = t226;

    // 0x180ee2864: add rdi, rcx
    rdi = v10556;

    // 0x180ee2878: mov r10, qword ptr [rbp - 0xb8]
    r10 = v8754;

    // 0x180ee287f: mov r8, r10
    r8 = v10589;

    // 0x180ee2882: xor r8, rdi
    r8 = v10587;

    // 0x180ee2889: mov rcx, r8
    rcx = v10600;

    // 0x180ee2890: mov r9, r8
    r9 = v10600;

    // 0x180ee289d: mov r14, r9
    r14 = v10629;

    // 0x180ee28aa: mov r9, r10
    r9 = v10589;

    // 0x180ee28ad: xor r9, r8
    r9 = v10638;

    // 0x180ee28b4: mov rcx, r9
    rcx = v10649;

    // 0x180ee28bb: mov r11, r9
    r11 = v10649;

    // 0x180ee28da: mov r8, r10
    r8 = v10589;

    // 0x180ee28dd: xor r8, rdi
    r8 = v10693;

    // 0x180ee28e4: mov rcx, r8
    rcx = v10704;

    // 0x180ee28eb: mov rbx, r8
    rbx = v10704;

    // 0x180ee2925: mov rdx, r15
    rdx = v10235;

    // 0x180ee296e: mov rbx, r10
    rbx = v10589;

    // 0x180ee2971: xor rbx, rdi
    rbx = v10859;

    // 0x180ee2978: mov rcx, rbx
    rcx = v10870;

    // 0x180ee297f: mov r14, rbx
    r14 = v10870;

    // 0x180ee29b7: xor r10, r9
    r10 = v10946;

    // 0x180ee29be: mov rcx, r10
    rcx = v10955;

    // 0x180ee29c5: mov r14, r10
    r14 = v10955;

    // 0x180ee2a05: mov r10, rax
    r10 = v11029;

    // 0x180ee2a19: sub rax, r8
    rax = v11053;

    // 0x180ee2a1c: imul rax, r12
    rax = t227;

    // 0x180ee2a20: mov r15, r12
    r15 = v10258;

    // 0x180ee2a23: add rax, r8
    rax = v11063;

    // 0x180ee2a30: sub rsi, rax
    rsi = t228;

    // 0x180ee2a38: mov r11, rcx
    r11 = v11089;

    // 0x180ee2a49: mov rdx, qword ptr [rbp - 0x68]
    rdx = v10220;

    // 0x180ee2a4d: mov r9, rdx
    r9 = v11111;

    // 0x180ee2a50: xor r9, r8
    r9 = v11109;

    // 0x180ee2a57: mov rcx, r9
    rcx = v11122;

    // 0x180ee2a5e: mov rdi, r9
    rdi = v11122;

    // 0x180ee2a68: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v10119;

    // 0x180ee2a7c: or rcx, r11
    rcx = v11096;

    // 0x180ee2a91: sub r11, rax
    r11 = t229;

    // 0x180ee2a94: sub r11, rsi
    r11 = v11197;

    // 0x180ee2aa8: mov r9, rdx
    r9 = v11111;

    // 0x180ee2aab: xor r9, r8
    r9 = v11224;

    // 0x180ee2ab2: mov rcx, r9
    rcx = v11235;

    // 0x180ee2ab9: mov rbx, r9
    rbx = v11235;

    // 0x180ee2ae4: mov r9, rdx
    r9 = v11111;

    // 0x180ee2ae7: xor r9, rdi
    r9 = v11291;

    // 0x180ee2aee: mov rcx, r9
    rcx = v11302;

    // 0x180ee2af5: mov r14, r9
    r14 = v11302;

    // 0x180ee2b16: mov rdi, qword ptr [rbp - 0x40]
    rdi = v9426;

    // 0x180ee2b3a: mov r9, rdx
    r9 = v11111;

    // 0x180ee2b3d: xor r9, r8
    r9 = v11393;

    // 0x180ee2b44: mov rcx, r9
    rcx = v11404;

    // 0x180ee2b4b: mov r14, r9
    r14 = v11404;

    // 0x180ee2b76: mov r12, r8
    r12 = v11475;

    // 0x180ee2b83: mov r9, rdx
    r9 = v11111;

    // 0x180ee2b86: xor r9, r8
    r9 = v11479;

    // 0x180ee2b8d: mov rcx, r9
    rcx = v11490;

    // 0x180ee2b94: mov r14, r9
    r14 = v11490;

    // 0x180ee2bb3: sub r14, rax
    r14 = t230;

    // 0x180ee2bb6: sub r14, rsi
    r14 = v11557;

    // 0x180ee2bb9: sub r14, r11
    r14 = v11565;

    // 0x180ee2bc6: add rcx, r14
    rcx = t231;

    // 0x180ee2bc9: add rax, qword ptr [rbp - 0xc8]
    rax = t232;

    // 0x180ee2bd0: add rax, rsi
    rax = v11591;

    // 0x180ee2bd3: add rax, r11
    rax = v11599;

    // 0x180ee2be0: add rsi, rax
    rsi = t233;

    // 0x180ee2be7: add rsi, rcx
    rsi = v11617;

    // 0x180ee2bf1: mov rax, qword ptr [rbp - 0x98]
    rax = v10770;

    // 0x180ee2bf8: mov rcx, rax
    rcx = v11648;

    // 0x180ee2bfe: mov r11, rcx
    r11 = v11652;

    // 0x180ee2c08: mov r14, qword ptr [rbp - 0x20]
    r14 = v8689;

    // 0x180ee2c0c: sub r14, rax
    r14 = t234;

    // 0x180ee2c0f: or r10, r15
    r10 = v11067;

    // 0x180ee2c20: lea r15, [r14 + r12]
    r15 = t235;

    // 0x180ee2c24: imul r15, r10
    r15 = t236;

    // 0x180ee2c28: sub r11, r15
    r11 = t237;

    // 0x180ee2c2b: mov r9, rdx
    r9 = v11111;

    // 0x180ee2c69: mov r9, rdi
    r9 = v11817;

    // 0x180ee2c70: or rcx, r9
    rcx = v11827;

    // 0x180ee2c9e: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v10480;

    // 0x180ee2cc4: add rcx, r11
    rcx = v11709;

    // 0x180ee2cc7: add rcx, rax
    rcx = v11949;

    // 0x180ee2cca: lea rdx, [rcx + r12]
    rdx = t238;

    // 0x180ee2cd3: mov rsi, qword ptr [rbp - 0x78]
    rsi = v9481;

    // 0x180ee2d0c: mov r8, rdi
    r8 = v12054;

    // 0x180ee2d13: or r10, r8
    r10 = v12064;

    // 0x180ee2d16: mov r8, qword ptr [rbp - 0x50]
    r8 = v9562;

    // 0x180ee2d23: mov r13, r8
    r13 = v12080;

    // 0x180ee2d45: add r10, r11
    r10 = v11709;

    // 0x180ee2d4f: add r10, rax
    r10 = v12157;

    // 0x180ee2d52: mov rax, r12
    rax = v11701;

    // 0x180ee2d55: sub rax, rdx
    rax = v12182;

    // 0x180ee2d58: add r10, rax
    r10 = t239;

    // 0x180ee2d5b: add r14, rax
    r14 = t240;

    // 0x180ee2d5e: add rax, rcx
    rax = t241;

    // 0x180ee2d61: sub r14, r15
    r14 = t242;

    // 0x180ee2d64: add r15, qword ptr [rbp - 0x38]
    r15 = v11705;

    // 0x180ee2d68: add r15, rdx
    r15 = v12224;

    // 0x180ee2d73: sub r14, r10
    r14 = v12216;

    // 0x180ee2d76: sub rax, r10
    rax = v12208;

    // 0x180ee2d79: add r15, r10
    r15 = v12232;

    // 0x180ee2d7c: mov rcx, r14
    rcx = v12244;

    // 0x180ee2d7f: mov rdi, qword ptr [rbp - 0x60]
    rdi = v11367;

    // 0x180ee2d87: sub rax, rcx
    rax = v12252;

    // 0x180ee2d8a: add r15, rcx
    r15 = v12260;

    // 0x180ee2d8d: mov r10, qword ptr [rbp - 0x18]
    r10 = v11521;

    // 0x180ee2d95: add r15, rax
    r15 = v12284;

    // 0x180ee2d9c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8702;

    // 0x180ee2da0: mov r11, qword ptr [rbp - 0x68]
    r11 = v10220;

    // 0x180ee2da4: sub rdx, r11
    rdx = v12317;

    // 0x180ee2da7: mov r9, qword ptr [rbp - 0x20]
    r9 = v11683;

    // 0x180ee2dab: mov rax, r9
    rax = v12329;

    // 0x180ee2dae: imul rax, rdx
    rax = t243;

    // 0x180ee2dbc: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8449;

    // 0x180ee2dc3: sub rcx, r11
    rcx = v12341;

    // 0x180ee2dc6: sub rcx, rax
    rcx = t244;

    // 0x180ee2dd3: add r8, rcx
    r8 = t245;

    // 0x180ee2dd6: sub rdx, rax
    rdx = t246;

    // 0x180ee2dd9: add rax, r11
    rax = v12333;

    // 0x180ee2ddc: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11173;

    // 0x180ee2de4: add rax, rcx
    rax = v12382;

    // 0x180ee2de7: sub rdx, rcx
    rdx = v12374;

    // 0x180ee2dea: sub r8, rcx
    r8 = v12366;

    // 0x180ee2ded: mov rcx, rdx
    rcx = v12404;

    // 0x180ee2df4: add rax, rcx
    rax = v12396;

    // 0x180ee2df7: sub r8, rcx
    r8 = v12412;

    // 0x180ee2dfe: add r8, rax
    r8 = v12426;

    // 0x180ee2e12: mov rax, qword ptr [rbp - 0x48]
    rax = v8715;

    // 0x180ee2e16: sub rax, rcx
    rax = t247;

    // 0x180ee2e19: mov r12, rcx
    r12 = v12467;

    // 0x180ee2e26: add rax, rcx
    rax = t248;

    // 0x180ee2e29: imul rax, r9
    rax = t249;

    // 0x180ee2e36: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v9711;

    // 0x180ee2e4e: mov r8, rdx
    r8 = v12513;

    // 0x180ee2e64: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v9141;

    // 0x180ee2ea3: or r10, rax
    r10 = v12557;

    // 0x180ee2ebb: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v9119;

    // 0x180ee2eec: mov r14, r12
    r14 = v12484;

    // 0x180ee2eef: mov r12, qword ptr [rbp - 0x48]
    r12 = v12496;

    // 0x180ee2ef3: lea rdx, [r14 + r12]
    rdx = t250;

    // 0x180ee2ef7: sub r10, rdx
    r10 = t251;

    // 0x180ee2efa: add r10, rax
    r10 = v12792;

    // 0x180ee2f04: lea r11, [r10 + rcx]
    r11 = t252;

    // 0x180ee2f24: or rax, r8
    rax = v12824;

    // 0x180ee2f42: add rdi, rax
    rdi = v12888;

    // 0x180ee2f45: sub rcx, r11
    rcx = v12486;

    // 0x180ee2f48: mov rax, rcx
    rax = v12912;

    // 0x180ee2f4b: sub rax, rdx
    rax = t253;

    // 0x180ee2f4e: add rax, rdi
    rax = t254;

    // 0x180ee2f51: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v9711;

    // 0x180ee2f58: add rsi, rcx
    rsi = v12912;

    // 0x180ee2f5e: sub rsi, r12
    rsi = t255;

    // 0x180ee2f61: add rcx, r10
    rcx = t256;

    // 0x180ee2f64: add r11, rdx
    r11 = v12790;

    // 0x180ee2f67: mov r9, qword ptr [rbp - 0xa0]
    r9 = v11160;

    // 0x180ee2f72: sub rsi, rax
    rsi = v12956;

    // 0x180ee2f75: sub rcx, rax
    rcx = v12964;

    // 0x180ee2f78: add r11, rax
    r11 = v12972;

    // 0x180ee2f7b: mov r15, qword ptr [rbp - 0x60]
    r15 = v11367;

    // 0x180ee2f83: sub rcx, rsi
    rcx = v12994;

    // 0x180ee2f86: add r11, rsi
    r11 = v13002;

    // 0x180ee2f93: add rax, r11
    rax = t257;

    // 0x180ee2f9b: add rax, rcx
    rax = v13034;

    // 0x180ee2fac: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8449;

    // 0x180ee2fc0: mov r8, qword ptr [rbp - 0x110]
    r8 = v8728;

    // 0x180ee2fc7: mov r11, qword ptr [rbp - 0x98]
    r11 = v10770;

    // 0x180ee2fce: sub r8, r11
    r8 = t258;

    // 0x180ee2fd7: mov rsi, qword ptr [rbp - 0x68]
    rsi = v10220;

    // 0x180ee2fe8: lea r13, [r8 + r14]
    r13 = t259;

    // 0x180ee2fec: mov rbx, qword ptr [rbp - 0x20]
    rbx = v11683;

    // 0x180ee2ff0: imul r13, rbx
    r13 = t260;

    // 0x180ee2ff4: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v11652;

    // 0x180ee2ffb: sub rdi, r13
    rdi = t261;

    // 0x180ee2ffe: add rdi, rsi
    rdi = v13133;

    // 0x180ee3001: mov rsi, qword ptr [rbp - 0x78]
    rsi = v9481;

    // 0x180ee3008: lea rcx, [rdi + r14]
    rcx = t262;

    // 0x180ee300c: mov r10, rdi
    r10 = v13141;

    // 0x180ee3014: sub r14, rcx
    r14 = v13121;

    // 0x180ee3017: mov rdi, r14
    rdi = v13166;

    // 0x180ee301d: add rdi, rsi
    rdi = v13151;

    // 0x180ee3020: sub rdi, r13
    rdi = t263;

    // 0x180ee3027: mov rsi, r8
    rsi = v13089;

    // 0x180ee302a: add rsi, r14
    rsi = t264;

    // 0x180ee302d: add r14, r10
    r14 = t265;

    // 0x180ee3030: sub rsi, r13
    rsi = t266;

    // 0x180ee3033: add r13, qword ptr [rbp - 0x38]
    r13 = v13127;

    // 0x180ee3037: add r13, rcx
    r13 = v13230;

    // 0x180ee303a: sub rsi, rdi
    rsi = v13222;

    // 0x180ee303d: sub r14, rdi
    r14 = v13214;

    // 0x180ee3040: add r13, rdi
    r13 = v13238;

    // 0x180ee3047: sub r14, rsi
    r14 = v13254;

    // 0x180ee304a: add r13, rsi
    r13 = v13262;

    // 0x180ee304d: mov r9, qword ptr [rbp - 0x18]
    r9 = v11521;

    // 0x180ee3055: add r13, r14
    r13 = v13282;

    // 0x180ee3058: mov rsi, qword ptr [rbp - 0x118]
    rsi = v8741;

    // 0x180ee305f: sub rdx, rsi
    rdx = t267;

    // 0x180ee306c: add r11, rdx
    r11 = t268;

    // 0x180ee306f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v11173;

    // 0x180ee3073: mov rcx, rdi
    rcx = v13324;

    // 0x180ee3076: or rcx, r15
    rcx = v13010;

    // 0x180ee3079: or rcx, r9
    rcx = v13290;

    // 0x180ee3080: add r11, rsi
    r11 = v13304;

    // 0x180ee3083: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v8754;

    // 0x180ee30a7: mov rax, rbx
    rax = v13125;

    // 0x180ee30aa: or rax, rdi
    rax = v13384;

    // 0x180ee30ad: or rax, r15
    rax = v13386;

    // 0x180ee30b0: or rax, r9
    rax = v13393;

    // 0x180ee30b7: imul rdx, rax
    rdx = t269;

    // 0x180ee30bb: add rsi, rdx
    rsi = t270;

    // 0x180ee30c2: mov dl, byte ptr [rbp - 1]
    rdx = t271;

    // 0x180ee30c5: or dl, byte ptr [rbp - 2]
    rdx = t271;

    // 0x180ee30c8: mov al, byte ptr [rbp - 3]
    rax = t272;

    // 0x180ee30cb: mov rbx, qword ptr [rbp - 0x70]
    rbx = v9086;

    // 0x180ee30cf: or al, bl
    rax = t273;

    // 0x180ee30d1: or dl, al
    rdx = t274;

    // 0x180ee30dd: mov rdi, qword ptr [rbp - 0x108]
    rdi = v8767;

    // 0x180ee30e4: imul rax, rdi
    rax = t275;

    // 0x180ee30e8: movzx edx, dl
    rdx = t276;

    // 0x180ee30eb: imul rdx, rdi
    rdx = t277;

    // 0x180ee30f9: imul rsi, rdx
    rsi = t278;

    // 0x180ee30fd: add rsi, rax
    rsi = t279;

    // 0x180ee310a: imul rax, rdi
    rax = t280;

    // 0x180ee3118: imul r10, rdx
    r10 = t281;

    // 0x180ee311c: add r10, rax
    r10 = t282;

    // 0x180ee3123: add r10, rsi
    r10 = v13490;

    // 0x180ee3126: mov r8, qword ptr [rbp - 0xa8]
    r8 = v11029;

    // 0x180ee312d: mov rcx, r8
    rcx = v13530;

    // 0x180ee3130: mov r14, qword ptr [rbp - 0x120]
    r14 = v8780;

    // 0x180ee3153: mov rax, rcx
    rax = v13536;

    // 0x180ee3159: mov r9, rax
    r9 = v13550;

    // 0x180ee315c: add rdx, rsi
    rdx = v13542;

    // 0x180ee315f: mov r12, qword ptr [rbp - 0x128]
    r12 = v8793;

    // 0x180ee316e: add rdi, rdx
    rdi = v13557;

    // 0x180ee3171: mov rax, r14
    rax = v13534;

    // 0x180ee3174: add r9, r14
    r9 = v13534;

    // 0x180ee3195: mov rsi, rax
    rsi = v13609;

    // 0x180ee3198: add rdx, r14
    rdx = v13603;

    // 0x180ee319f: add r12, rdx
    r12 = v13616;

    // 0x180ee31ba: mov rax, rcx
    rax = v13536;

    // 0x180ee31c0: mov rcx, rax
    rcx = v13646;

    // 0x180ee31c3: add rdx, r14
    rdx = v13638;

    // 0x180ee31ca: add r8, rdx
    r8 = v13653;

    // 0x180ee31cd: add rsi, rax
    rsi = v13646;

    // 0x180ee31d0: mov rdx, r12
    rdx = v13628;

    // 0x180ee31de: add r9, rsi
    r9 = v13695;

    // 0x180ee31e4: sub rcx, rsi
    rcx = v13651;

    // 0x180ee31e7: sbb r8, rdx
    r8 = v13665;

    // 0x180ee31f1: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8468;

    // 0x180ee31f7: or rsi, qword ptr [rbp - 0x10]
    rsi = v11089;

    // 0x180ee31fb: mov rax, qword ptr [rbp - 0x40]
    rax = v9426;

    // 0x180ee3201: or rax, rsi
    rax = v13742;

    // 0x180ee3204: mov rbx, qword ptr [rbp - 0x18]
    rbx = v11521;

    // 0x180ee3208: or rax, rbx
    rax = v13765;

    // 0x180ee320b: mov r14, rax
    r14 = v13767;

    // 0x180ee3211: mov rsi, rax
    rsi = v13776;

    // 0x180ee3214: mov rcx, rdx
    rcx = v13777;

    // 0x180ee321b: add rcx, r8
    rcx = v13785;

    // 0x180ee321e: add rsi, r9
    rsi = v13699;

    // 0x180ee322e: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v10568;

    // 0x180ee3235: mov rdi, qword ptr [rbp - 0x38]
    rdi = v10792;

    // 0x180ee3247: mov rax, qword ptr [rbp - 0x78]
    rax = v9481;

    // 0x180ee326c: mov rdi, rax
    rdi = v13875;

    // 0x180ee326f: mov r9, rdx
    r9 = v13876;

    // 0x180ee327f: mov rax, r8
    rax = v13834;

    // 0x180ee3285: add rax, rdi
    rax = v13880;

    // 0x180ee3298: add r8, r8
    r8 = v13919;

    // 0x180ee329b: mov rdi, rax
    rdi = v13901;

    // 0x180ee329e: sub rdi, r8
    rdi = v13934;

    // 0x180ee32a7: mov r9, rax
    r9 = v13901;

    // 0x180ee32b1: mov rdx, rax
    rdx = v13901;

    // 0x180ee32be: lea r15, [rax + r14]
    r15 = v13976;

    // 0x180ee32cc: add rax, rdi
    rax = v13980;

    // 0x180ee32f3: add rdi, r14
    rdi = v13976;

    // 0x180ee3302: mov r12, qword ptr [rbp - 0x130]
    r12 = v8649;

    // 0x180ee3309: mov r9, qword ptr [rbp - 0xe0]
    r9 = v11629;

    // 0x180ee3314: mov rdi, qword ptr [rbp - 0x50]
    rdi = v12298;

    // 0x180ee331d: mov rdi, qword ptr [rbp - 0x58]
    rdi = v12446;

    // 0x180ee3326: mov rdi, qword ptr [rbp - 0x48]
    rdi = v13046;

    // 0x180ee3342: mov rdi, qword ptr [rbp - 0x28]
    rdi = v13422;

    // 0x180ee3377: mov rax, qword ptr [rbp - 0x138]
    rax = v8806;

    // 0x180ee3381: imul rax, qword ptr [rbp - 0x20]
    rax = t283;

    // 0x180ee3386: add rax, r8
    rax = t284;

    // 0x180ee339b: mov rcx, qword ptr [rbp - 0x100]
    rcx = v10811;

    // 0x180ee33a5: mov rsi, qword ptr [rbp - 0x70]
    rsi = v9086;

    // 0x180ee33a9: imul rax, rsi
    rax = t285;

    // 0x180ee33ad: add rax, rcx
    rax = t286;

    // 0x180ee33ba: sub rcx, rax
    rcx = t287;

    // 0x180ee33bd: add rax, qword ptr [rbp - 0xc8]
    rax = t288;

    // 0x180ee33ce: add rdx, rax
    rdx = t289;

    // 0x180ee33d1: mov r8, qword ptr [rbp - 0x60]
    r8 = v11367;

    // 0x180ee33d9: add rdx, rcx
    rdx = v14307;

    // 0x180ee33ee: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v11029;

    // 0x180ee3411: add rcx, rdx
    rcx = v14354;

    // 0x180ee3414: imul rcx, rsi
    rcx = t290;

    // 0x180ee3418: sub rdx, rcx
    rdx = t291;

    // 0x180ee3425: add rsi, rdx
    rsi = t292;

    // 0x180ee342d: sub rdx, rsi
    rdx = v14368;

    // 0x180ee343a: add rdi, rdx
    rdi = t293;

    // 0x180ee3441: sub rdx, rdi
    rdx = v14390;

    // 0x180ee344e: add r8, rdx
    r8 = t294;

    // 0x180ee3455: add rax, qword ptr [rbp - 0x88]
    rax = v8434;

    // 0x180ee345c: add rax, rcx
    rax = t295;

    // 0x180ee345f: add rax, rsi
    rax = v14442;

    // 0x180ee3462: add rax, rdi
    rax = v14450;

    // 0x180ee3465: add rax, r8
    rax = v14458;

    // 0x180ee3468: add rax, r9
    rax = t296;

    // 0x180ee3475: add rcx, rax
    rcx = t297;

    // 0x180ee347f: pop rbp
    rbp = v8407;

    // 0x1803a77d2: mov rsp, r12
    rsp = v14076;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v14091;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v14104;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v14117;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13296;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7351;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v13346;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v14152;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v13522;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v14242;

    // 0x1803a77e2: call r10
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t298;
    *(uint8_t*)0x7fff001fee4e = t299;
    *(uint8_t*)0x7fff001fee4d = t300;
    *(uint8_t*)0x7fff001fee4c = t301;
    *(uint8_t*)0x7fff001fee4b = t302;
    *(uint8_t*)0x7fff001fee4a = t303;
    *(uint8_t*)0x7fff001fee49 = t304;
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
    *(uint8_t*)0x7fff001fee7f = t305;
    *(uint8_t*)0x7fff001fee7e = t306;
    *(uint8_t*)0x7fff001fee7d = t307;
    *(uint8_t*)0x7fff001fee7c = t308;
    *(uint8_t*)0x7fff001fee7b = t309;
    *(uint8_t*)0x7fff001fee7a = t310;
    *(uint8_t*)0x7fff001fee79 = t311;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t312;
    *(uint8_t*)0x7fff001fee26 = t313;
    *(uint8_t*)0x7fff001fee25 = t314;
    *(uint8_t*)0x7fff001fee24 = t315;
    *(uint8_t*)0x7fff001fee23 = t316;
    *(uint8_t*)0x7fff001fee22 = t317;
    *(uint8_t*)0x7fff001fee21 = t318;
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
    *(uint8_t*)0x7fff001feebf = t319;
    *(uint8_t*)0x7fff001feebe = t320;
    *(uint8_t*)0x7fff001feebd = t321;
    *(uint8_t*)0x7fff001feebc = t322;
    *(uint8_t*)0x7fff001feebb = t323;
    *(uint8_t*)0x7fff001feeba = t324;
    *(uint8_t*)0x7fff001feeb9 = t325;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t326;
    *(uint8_t*)0x7fff001feec6 = t327;
    *(uint8_t*)0x7fff001feec5 = t328;
    *(uint8_t*)0x7fff001feec4 = t329;
    *(uint8_t*)0x7fff001feec3 = t330;
    *(uint8_t*)0x7fff001feec2 = t331;
    *(uint8_t*)0x7fff001feec1 = t332;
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
    *(uint8_t*)0x7fff001feee7 = t333;
    *(uint8_t*)0x7fff001feee6 = t334;
    *(uint8_t*)0x7fff001feee5 = t335;
    *(uint8_t*)0x7fff001feee4 = t336;
    *(uint8_t*)0x7fff001feee3 = t337;
    *(uint8_t*)0x7fff001feee2 = t338;
    *(uint8_t*)0x7fff001feee1 = t339;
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
    *(uint8_t*)0x7fff001feeff = t340;
    *(uint8_t*)0x7fff001feefe = t341;
    *(uint8_t*)0x7fff001feefd = t342;
    *(uint8_t*)0x7fff001feefc = t343;
    *(uint8_t*)0x7fff001feefb = t344;
    *(uint8_t*)0x7fff001feefa = t345;
    *(uint8_t*)0x7fff001feef9 = t346;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t347;
    *(uint8_t*)0x7fff001fef0e = t348;
    *(uint8_t*)0x7fff001fef0d = t349;
    *(uint8_t*)0x7fff001fef0c = t350;
    *(uint8_t*)0x7fff001fef0b = t351;
    *(uint8_t*)0x7fff001fef0a = t352;
    *(uint8_t*)0x7fff001fef09 = t353;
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
    *(uint8_t*)0x7fff001fef37 = t354;
    *(uint8_t*)0x7fff001fef36 = t355;
    *(uint8_t*)0x7fff001fef35 = t356;
    *(uint8_t*)0x7fff001fef34 = t357;
    *(uint8_t*)0x7fff001fef33 = t358;
    *(uint8_t*)0x7fff001fef32 = t359;
    *(uint8_t*)0x7fff001fef31 = t360;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t361;
    *(uint8_t*)0x7fff001fef66 = t362;
    *(uint8_t*)0x7fff001fef65 = t363;
    *(uint8_t*)0x7fff001fef64 = t364;
    *(uint8_t*)0x7fff001fef63 = t365;
    *(uint8_t*)0x7fff001fef62 = t366;
    *(uint8_t*)0x7fff001fef61 = t367;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t368;
    *(uint8_t*)0x7fff001fef7e = t369;
    *(uint8_t*)0x7fff001fef7d = t370;
    *(uint8_t*)0x7fff001fef7c = t371;
    *(uint8_t*)0x7fff001fef7b = t372;
    *(uint8_t*)0x7fff001fef7a = t373;
    *(uint8_t*)0x7fff001fef79 = t374;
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
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t375;
    *(uint8_t*)0x7fff001fefbe = t376;
    *(uint8_t*)0x7fff001fefbd = t377;
    *(uint8_t*)0x7fff001fefbc = t378;
    *(uint8_t*)0x7fff001fefbb = t379;
    *(uint8_t*)0x7fff001fefba = t380;
    *(uint8_t*)0x7fff001fefb9 = t381;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f5d1b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1812b6876: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1812b6887: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18109bf64: push rbp
    *(uint8_t*)0x7fff001fee37 = t375;
    *(uint8_t*)0x7fff001fee36 = t376;
    *(uint8_t*)0x7fff001fee35 = t377;
    *(uint8_t*)0x7fff001fee34 = t378;
    *(uint8_t*)0x7fff001fee33 = t379;
    *(uint8_t*)0x7fff001fee32 = t380;
    *(uint8_t*)0x7fff001fee31 = t381;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18109bf73: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x18109bf7f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t382;
    *(uint8_t*)0x7fff001fee1e = t383;
    *(uint8_t*)0x7fff001fee1d = t384;
    *(uint8_t*)0x7fff001fee1c = t385;
    *(uint8_t*)0x7fff001fee1b = t386;
    *(uint8_t*)0x7fff001fee1a = t387;
    *(uint8_t*)0x7fff001fee19 = t388;
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x18109bf88: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v2818;

    // 0x18109bfb8: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xecf171f37964ed3;

    // 0x18109bfbe: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v2861;

    // 0x18109bfd1: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xecf171f37964ed4;

    // 0x18109bfe7: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2897;

    // 0x18109c000: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t389;
    *(uint8_t*)0x7fff001fed26 = t390;
    *(uint8_t*)0x7fff001fed25 = t391;
    *(uint8_t*)0x7fff001fed24 = t392;
    *(uint8_t*)0x7fff001fed23 = t393;
    *(uint8_t*)0x7fff001fed22 = t394;
    *(uint8_t*)0x7fff001fed21 = t395;
    *(uint64_t*)0x7fff001fed20 = v2936;

    // 0x18109c00e: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2831;

    // 0x18109c01d: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t396;
    *(uint8_t*)0x7fff001fed1e = t397;
    *(uint8_t*)0x7fff001fed1d = t398;
    *(uint8_t*)0x7fff001fed1c = t399;
    *(uint8_t*)0x7fff001fed1b = t400;
    *(uint8_t*)0x7fff001fed1a = t401;
    *(uint8_t*)0x7fff001fed19 = t402;
    *(uint64_t*)0x7fff001fed18 = v2980;

    // 0x18109c02c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t403;
    *(uint8_t*)0x7fff001feda6 = t404;
    *(uint8_t*)0x7fff001feda5 = t405;
    *(uint8_t*)0x7fff001feda4 = t406;
    *(uint8_t*)0x7fff001feda3 = t407;
    *(uint8_t*)0x7fff001feda2 = t408;
    *(uint8_t*)0x7fff001feda1 = t409;
    *(uint64_t*)0x7fff001feda0 = v2993;

    // 0x18109c03b: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3006;

    // 0x18109c047: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t410;
    *(uint8_t*)0x7fff001fedd6 = t411;
    *(uint8_t*)0x7fff001fedd5 = t412;
    *(uint8_t*)0x7fff001fedd4 = t413;
    *(uint8_t*)0x7fff001fedd3 = t414;
    *(uint8_t*)0x7fff001fedd2 = t415;
    *(uint8_t*)0x7fff001fedd1 = t416;
    *(uint64_t*)0x7fff001fedd0 = v3019;

    // 0x18109c053: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3032;

    // 0x18109c05f: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t417;
    *(uint8_t*)0x7fff001fed16 = t418;
    *(uint8_t*)0x7fff001fed15 = t419;
    *(uint8_t*)0x7fff001fed14 = t420;
    *(uint8_t*)0x7fff001fed13 = t421;
    *(uint8_t*)0x7fff001fed12 = t422;
    *(uint8_t*)0x7fff001fed11 = t423;
    *(uint64_t*)0x7fff001fed10 = v3045;

    // 0x18109c06e: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3058;

    // 0x18109c09d: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v2833;

    // 0x18109c0a1: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v3081;

    // 0x18109c0b5: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v3112;

    // 0x18109c0bf: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t424;
    *(uint8_t*)0x7fff001fed2e = t425;
    *(uint8_t*)0x7fff001fed2d = t426;
    *(uint8_t*)0x7fff001fed2c = t427;
    *(uint8_t*)0x7fff001fed2b = t428;
    *(uint8_t*)0x7fff001fed2a = t429;
    *(uint8_t*)0x7fff001fed29 = t430;
    *(uint64_t*)0x7fff001fed28 = v3131;

    // 0x18109c0c9: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t431;
    *(uint8_t*)0x7fff001fed06 = t432;
    *(uint8_t*)0x7fff001fed05 = t433;
    *(uint8_t*)0x7fff001fed04 = t434;
    *(uint8_t*)0x7fff001fed03 = t435;
    *(uint8_t*)0x7fff001fed02 = t436;
    *(uint8_t*)0x7fff001fed01 = t437;
    *(uint64_t*)0x7fff001fed00 = v3150;

    // 0x18109c10e: add eax, r8d
    *(bytes<0>*)<sym> = t438;

    // 0x18109c113: cmp r9, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18109c119: cmp r11, r10
    *(bytes<0>*)<sym> = t439;

    // 0x18109c11c: adc ebx, eax
    *(bytes<0>*)<sym> = t440;

    // 0x18109c158: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v2893;

    // 0x18109c18e: add r10d, r8d
    *(bytes<0>*)<sym> = t438;

    // 0x18109c194: cmp r11, rbx
    *(bytes<0>*)<sym> = t441;

    // 0x18109c19b: cmp r14, rbx
    *(bytes<0>*)<sym> = t442;

    // 0x18109c19e: adc r9d, r10d
    *(bytes<0>*)<sym> = t443;

    // 0x18109c1b7: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v3474;

    // 0x18109c1be: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3301;

    // 0x18109c202: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18109c20b: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18109c254: mov qword ptr [rbp - 0x128], r12
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x18109c2c1: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3827;

    // 0x18109c309: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3914;

    // 0x18109c327: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t444;
    *(uint8_t*)0x7fff001fed4e = t445;
    *(uint8_t*)0x7fff001fed4d = t446;
    *(uint8_t*)0x7fff001fed4c = t447;
    *(uint8_t*)0x7fff001fed4b = t448;
    *(uint8_t*)0x7fff001fed4a = t449;
    *(uint8_t*)0x7fff001fed49 = t450;
    *(uint64_t*)0x7fff001fed48 = v3702;

    // 0x18109c363: cmp r13, rax
    *(bytes<0>*)<sym> = t451;

    // 0x18109c369: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4040;

    // 0x18109c371: and r9d, r8d
    *(bytes<0>*)<sym> = t452;

    // 0x18109c397: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4097;

    // 0x18109c3bb: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xdefd09683af876fc;

    // 0x18109c3d2: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfc7bf72f46b09ecc;

    // 0x18109c3e3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfc7bf72f46b09ecb;

    // 0x18109c402: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v4140;

    // 0x18109c43e: mov qword ptr [rax + rcx], rsi
    *(uint64_t*)0x7fff001fed98 = v4250;

    // 0x18109c56e: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v4601;

    // 0x18109c595: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4657;

    // 0x18109c5cd: and edi, r9d
    *(bytes<0>*)<sym> = t453;

    // 0x18109c5d0: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t454;
    *(uint8_t*)0x7fff001fedfe = t455;
    *(uint8_t*)0x7fff001fedfd = t456;
    *(uint8_t*)0x7fff001fedfc = t457;
    *(uint8_t*)0x7fff001fedfb = t458;
    *(uint8_t*)0x7fff001fedfa = t459;
    *(uint8_t*)0x7fff001fedf9 = t460;
    *(uint64_t*)0x7fff001fedf8 = v4731;

    // 0x18109c673: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4921;

    // 0x18109c6bd: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x3121dc88bdb6c4d9;

    // 0x18109c6d1: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v5028;

    // 0x18109c80e: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v5414;

    // 0x18109c867: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v5505;

    // 0x18109c878: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t461;
    *(uint8_t*)0x7fff001fed5e = t462;
    *(uint8_t*)0x7fff001fed5d = t463;
    *(uint8_t*)0x7fff001fed5c = t464;
    *(uint8_t*)0x7fff001fed5b = t465;
    *(uint8_t*)0x7fff001fed5a = t466;
    *(uint8_t*)0x7fff001fed59 = t467;
    *(uint64_t*)0x7fff001fed58 = v5536;

    // 0x18109c888: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v5441;

    // 0x18109c91f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5744;

    // 0x18109c937: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfded13b9689e0c63;

    // 0x18109c977: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3923799d3781c7a;

    // 0x18109c98e: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v5648;

    // 0x18109c9c3: cmp r12, rax
    *(bytes<0>*)<sym> = 0x9a2c5da08aece266;

    // 0x18109c9c9: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5950;

    // 0x18109caf8: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v6314;

    // 0x18109cb23: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v6296;

    // 0x18109cb2a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t468;
    *(uint8_t*)0x7fff001fee16 = t469;
    *(uint8_t*)0x7fff001fee15 = t470;
    *(uint8_t*)0x7fff001fee14 = t471;
    *(uint8_t*)0x7fff001fee13 = t472;
    *(uint8_t*)0x7fff001fee12 = t473;
    *(uint8_t*)0x7fff001fee11 = t474;
    *(uint64_t*)0x7fff001fee10 = v6393;

    // 0x18109cb30: cmp qword ptr [rbp - 0xc8], 0
    *(bytes<0>*)<sym> = v4601;

    // 0x18109cb42: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v6431;

    // 0x18109cb51: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t475;
    *(uint8_t*)0x7fff001fedf6 = t476;
    *(uint8_t*)0x7fff001fedf5 = t477;
    *(uint8_t*)0x7fff001fedf4 = t478;
    *(uint8_t*)0x7fff001fedf3 = t479;
    *(uint8_t*)0x7fff001fedf2 = t480;
    *(uint8_t*)0x7fff001fedf1 = t481;
    *(uint64_t*)0x7fff001fedf0 = v6451;

    // 0x18109cbf5: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t482;
    *(uint8_t*)0x7fff001fedde = t483;
    *(uint8_t*)0x7fff001feddd = t484;
    *(uint8_t*)0x7fff001feddc = t485;
    *(uint8_t*)0x7fff001feddb = t486;
    *(uint8_t*)0x7fff001fedda = t487;
    *(uint8_t*)0x7fff001fedd9 = t488;
    *(uint64_t*)0x7fff001fedd8 = v6651;

    // 0x18109cc60: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t489;
    *(uint8_t*)0x7fff001fedd6 = t490;
    *(uint8_t*)0x7fff001fedd5 = t491;
    *(uint8_t*)0x7fff001fedd4 = t492;
    *(uint8_t*)0x7fff001fedd3 = t493;
    *(uint8_t*)0x7fff001fedd2 = t494;
    *(uint8_t*)0x7fff001fedd1 = t495;
    *(uint64_t*)0x7fff001fedd0 = v6803;

    // 0x18109cd04: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t496;
    *(uint8_t*)0x7fff001fedee = t497;
    *(uint8_t*)0x7fff001feded = t498;
    *(uint8_t*)0x7fff001fedec = t499;
    *(uint8_t*)0x7fff001fedeb = t500;
    *(uint8_t*)0x7fff001fedea = t501;
    *(uint8_t*)0x7fff001fede9 = t502;
    *(uint64_t*)0x7fff001fede8 = v7011;

    // 0x18109cd08: xor eax, esi
    *(bytes<0>*)<sym> = t503;

    // 0x18109cd0a: imul r8d, eax
    *(bytes<0>*)<sym> = t504;

    // 0x18109cd33: xor r11d, esi
    *(bytes<0>*)<sym> = t505;

    // 0x18109cd36: imul eax, r11d
    *(bytes<0>*)<sym> = t506;

    // 0x18109cd3a: xor eax, r8d
    *(bytes<0>*)<sym> = t507;

    // 0x18109cd64: mov ecx, eax
    *(bytes<0>*)<sym> = t508;

    // 0x18109cd94: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = t509;
    *(uint8_t*)0x7fff001feda6 = t510;
    *(uint8_t*)0x7fff001feda5 = t511;
    *(uint8_t*)0x7fff001feda4 = t512;
    *(uint8_t*)0x7fff001feda3 = t513;
    *(uint8_t*)0x7fff001feda2 = t514;
    *(uint8_t*)0x7fff001feda1 = t515;
    *(uint64_t*)0x7fff001feda0 = v7221;

    // 0x18109ce42: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t516;
    *(uint8_t*)0x7fff001fee0e = t517;
    *(uint8_t*)0x7fff001fee0d = t518;
    *(uint8_t*)0x7fff001fee0c = t519;
    *(uint8_t*)0x7fff001fee0b = t520;
    *(uint8_t*)0x7fff001fee0a = t521;
    *(uint8_t*)0x7fff001fee09 = t522;
    *(uint64_t*)0x7fff001fee08 = v7443;

    // 0x18109ce62: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v7471;

    // 0x18109cf54: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x513fa89;

    // 0x18109cf75: cmp r10d, esi
    *(bytes<0>*)<sym> = 0xfe4daed2;

    // 0x18109cf83: mov qword ptr [r15], rdi
    *(uint8_t*)0x7fff001fee47 = t523;
    *(uint8_t*)0x7fff001fee46 = t524;
    *(uint8_t*)0x7fff001fee45 = t525;
    *(uint8_t*)0x7fff001fee44 = t526;
    *(uint8_t*)0x7fff001fee43 = t527;
    *(uint8_t*)0x7fff001fee42 = t528;
    *(uint8_t*)0x7fff001fee41 = t529;
    *(uint64_t*)0x7fff001fee40 = v7814;

    // 0x18109cf8a: mov qword ptr [r15 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t530;
    *(uint8_t*)0x7fff001fee7e = t531;
    *(uint8_t*)0x7fff001fee7d = t532;
    *(uint8_t*)0x7fff001fee7c = t533;
    *(uint8_t*)0x7fff001fee7b = t534;
    *(uint8_t*)0x7fff001fee7a = t535;
    *(uint8_t*)0x7fff001fee79 = t536;
    *(uint64_t*)0x7fff001fee78 = v7827;

    // 0x18109cf92: mov qword ptr [r15 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t537;
    *(uint8_t*)0x7fff001feebe = t538;
    *(uint8_t*)0x7fff001feebd = t539;
    *(uint8_t*)0x7fff001feebc = t540;
    *(uint8_t*)0x7fff001feebb = t541;
    *(uint8_t*)0x7fff001feeba = t542;
    *(uint8_t*)0x7fff001feeb9 = t543;
    *(uint64_t*)0x7fff001feeb8 = v7840;

    // 0x18109cf9a: mov qword ptr [r15 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t544;
    *(uint8_t*)0x7fff001feec6 = t545;
    *(uint8_t*)0x7fff001feec5 = t546;
    *(uint8_t*)0x7fff001feec4 = t547;
    *(uint8_t*)0x7fff001feec3 = t548;
    *(uint8_t*)0x7fff001feec2 = t549;
    *(uint8_t*)0x7fff001feec1 = t550;
    *(uint64_t*)0x7fff001feec0 = v7853;

    // 0x18109cfa8: mov qword ptr [r15 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t551;
    *(uint8_t*)0x7fff001fef0e = t552;
    *(uint8_t*)0x7fff001fef0d = t553;
    *(uint8_t*)0x7fff001fef0c = t554;
    *(uint8_t*)0x7fff001fef0b = t555;
    *(uint8_t*)0x7fff001fef0a = t556;
    *(uint8_t*)0x7fff001fef09 = t557;
    *(uint64_t*)0x7fff001fef08 = v7866;

    // 0x18109cfaf: mov qword ptr [r15 + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t558;
    *(uint8_t*)0x7fff001fef66 = t559;
    *(uint8_t*)0x7fff001fef65 = t560;
    *(uint8_t*)0x7fff001fef64 = t561;
    *(uint8_t*)0x7fff001fef63 = t562;
    *(uint8_t*)0x7fff001fef62 = t563;
    *(uint8_t*)0x7fff001fef61 = t564;
    *(uint64_t*)0x7fff001fef60 = v7351;

    // 0x18109cfb6: mov qword ptr [r15 + 0x170], r13
    *(uint64_t*)0x7fff001fefb0 = v7405;

    // 0x18109cfc1: mov qword ptr [r15 + 0x178], rdi
    *(uint8_t*)0x7fff001fefbf = t565;
    *(uint8_t*)0x7fff001fefbe = t566;
    *(uint8_t*)0x7fff001fefbd = t567;
    *(uint8_t*)0x7fff001fefbc = t568;
    *(uint8_t*)0x7fff001fefbb = t569;
    *(uint8_t*)0x7fff001fefba = t570;
    *(uint8_t*)0x7fff001fefb9 = t571;
    *(uint64_t*)0x7fff001fefb8 = v7901;

    // 0x18109cfcd: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x1b2512e;

    // 0x18109d018: mov qword ptr [r15 + 0x190], r12
    *(uint64_t*)0x7fff001fefd0 = v8021;

    // 0x18109d0ab: mov qword ptr [r15 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8166;

    // 0x180ee21be: push rbp
    *(uint8_t*)0x7fff001fee37 = t572;
    *(uint8_t*)0x7fff001fee36 = t573;
    *(uint8_t*)0x7fff001fee35 = t574;
    *(uint8_t*)0x7fff001fee34 = t575;
    *(uint8_t*)0x7fff001fee33 = t576;
    *(uint8_t*)0x7fff001fee32 = t577;
    *(uint8_t*)0x7fff001fee31 = t578;
    *(uint64_t*)0x7fff001fee30 = v8407;

    // 0x180ee21ce: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x7f;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xb6;
    *(uint64_t*)0x7fff001feda8 = v8434;

    // 0x180ee21f1: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x73a5c11c61f25450;

    // 0x180ee21fa: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8468;

    // 0x180ee2215: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v8447;

    // 0x180ee2239: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v8449;

    // 0x180ee2250: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v8561;

    // 0x180ee2274: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v8602;

    // 0x180ee227b: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v8620;

    // 0x180ee2299: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v8649;

    // 0x180ee22a3: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t579;
    *(uint8_t*)0x7fff001fed6e = t580;
    *(uint8_t*)0x7fff001fed6d = t581;
    *(uint8_t*)0x7fff001fed6c = t582;
    *(uint8_t*)0x7fff001fed6b = t583;
    *(uint8_t*)0x7fff001fed6a = t584;
    *(uint8_t*)0x7fff001fed69 = t585;
    *(uint64_t*)0x7fff001fed68 = v8676;

    // 0x180ee22ae: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t586;
    *(uint8_t*)0x7fff001fee16 = t587;
    *(uint8_t*)0x7fff001fee15 = t588;
    *(uint8_t*)0x7fff001fee14 = t589;
    *(uint8_t*)0x7fff001fee13 = t590;
    *(uint8_t*)0x7fff001fee12 = t591;
    *(uint8_t*)0x7fff001fee11 = t592;
    *(uint64_t*)0x7fff001fee10 = v8689;

    // 0x180ee22b6: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t593;
    *(uint8_t*)0x7fff001fedde = t594;
    *(uint8_t*)0x7fff001feddd = t595;
    *(uint8_t*)0x7fff001feddc = t596;
    *(uint8_t*)0x7fff001feddb = t597;
    *(uint8_t*)0x7fff001fedda = t598;
    *(uint8_t*)0x7fff001fedd9 = t599;
    *(uint64_t*)0x7fff001fedd8 = v8702;

    // 0x180ee22c1: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t600;
    *(uint8_t*)0x7fff001fedee = t601;
    *(uint8_t*)0x7fff001feded = t602;
    *(uint8_t*)0x7fff001fedec = t603;
    *(uint8_t*)0x7fff001fedeb = t604;
    *(uint8_t*)0x7fff001fedea = t605;
    *(uint8_t*)0x7fff001fede9 = t606;
    *(uint64_t*)0x7fff001fede8 = v8715;

    // 0x180ee22cc: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t607;
    *(uint8_t*)0x7fff001fed26 = t608;
    *(uint8_t*)0x7fff001fed25 = t609;
    *(uint8_t*)0x7fff001fed24 = t610;
    *(uint8_t*)0x7fff001fed23 = t611;
    *(uint8_t*)0x7fff001fed22 = t612;
    *(uint8_t*)0x7fff001fed21 = t613;
    *(uint64_t*)0x7fff001fed20 = v8728;

    // 0x180ee22da: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t614;
    *(uint8_t*)0x7fff001fed1e = t615;
    *(uint8_t*)0x7fff001fed1d = t616;
    *(uint8_t*)0x7fff001fed1c = t617;
    *(uint8_t*)0x7fff001fed1b = t618;
    *(uint8_t*)0x7fff001fed1a = t619;
    *(uint8_t*)0x7fff001fed19 = t620;
    *(uint64_t*)0x7fff001fed18 = v8741;

    // 0x180ee22e8: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8754;

    // 0x180ee22f6: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t621;
    *(uint8_t*)0x7fff001fed2e = t622;
    *(uint8_t*)0x7fff001fed2d = t623;
    *(uint8_t*)0x7fff001fed2c = t624;
    *(uint8_t*)0x7fff001fed2b = t625;
    *(uint8_t*)0x7fff001fed2a = t626;
    *(uint8_t*)0x7fff001fed29 = t627;
    *(uint64_t*)0x7fff001fed28 = v8767;

    // 0x180ee2304: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8780;

    // 0x180ee2312: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8793;

    // 0x180ee2320: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v8806;

    // 0x180ee240e: imul ecx, edx, 0xf373121d
    *(bytes<0>*)<sym> = t628;

    // 0x180ee2414: shr ecx, 0x1f
    *(bytes<0>*)<sym> = t629;

    // 0x180ee241b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t630;
    *(uint8_t*)0x7fff001fedc6 = t631;
    *(uint8_t*)0x7fff001fedc5 = t632;
    *(uint8_t*)0x7fff001fedc4 = t633;
    *(uint8_t*)0x7fff001fedc3 = t634;
    *(uint8_t*)0x7fff001fedc2 = t635;
    *(uint8_t*)0x7fff001fedc1 = t636;
    *(uint64_t*)0x7fff001fedc0 = v9086;

    // 0x180ee2430: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9119;

    // 0x180ee2441: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9141;

    // 0x180ee245f: cmp esi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ee2469: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ee2476: mov dword ptr [rbp - 0x38], edx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x180ee2483: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ee2491: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ee24fb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9426;

    // 0x180ee2548: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t637;
    *(uint8_t*)0x7fff001fee26 = t638;
    *(uint8_t*)0x7fff001fee25 = t639;
    *(uint8_t*)0x7fff001fee24 = t640;
    *(uint8_t*)0x7fff001fee23 = t641;
    *(uint8_t*)0x7fff001fee22 = t642;
    *(uint8_t*)0x7fff001fee21 = t643;
    *(uint64_t*)0x7fff001fee20 = v9512;

    // 0x180ee2563: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9481;

    // 0x180ee2571: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v9562;

    // 0x180ee257a: cmp edi, esi
    *(bytes<0>*)<sym> = 0xc0000008;

    // 0x180ee259e: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x180ee2675: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9711;

    // 0x180ee26d0: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ee26dc: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ee2702: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10119;

    // 0x180ee274c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10220;

    // 0x180ee27b6: mov dword ptr [rdx + rcx], eax
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x3;
    *(uint32_t*)0x7fff001ff028 = 0x3;

    // 0x180ee2829: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t644;
    *(uint8_t*)0x7fff001fed66 = t645;
    *(uint8_t*)0x7fff001fed65 = t646;
    *(uint8_t*)0x7fff001fed64 = t647;
    *(uint8_t*)0x7fff001fed63 = t648;
    *(uint8_t*)0x7fff001fed62 = t649;
    *(uint8_t*)0x7fff001fed61 = t650;
    *(uint64_t*)0x7fff001fed60 = v10480;

    // 0x180ee2867: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t651;
    *(uint8_t*)0x7fff001fed3e = t652;
    *(uint8_t*)0x7fff001fed3d = t653;
    *(uint8_t*)0x7fff001fed3c = t654;
    *(uint8_t*)0x7fff001fed3b = t655;
    *(uint8_t*)0x7fff001fed3a = t656;
    *(uint8_t*)0x7fff001fed39 = t657;
    *(uint64_t*)0x7fff001fed38 = v10568;

    // 0x180ee290b: mov dword ptr [rbp - 0x8c], edx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x180ee291e: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x11;
    *(uint8_t*)0x7fff001fed9e = 0x30;
    *(uint8_t*)0x7fff001fed9d = 0x16;
    *(uint8_t*)0x7fff001fed9c = 0x54;
    *(uint8_t*)0x7fff001fed9b = 0xb2;
    *(uint8_t*)0x7fff001fed9a = 0x7d;
    *(uint8_t*)0x7fff001fed99 = 0xc6;
    *(uint64_t*)0x7fff001fed98 = v10770;

    // 0x180ee2935: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10792;

    // 0x180ee293c: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x77;
    *(uint8_t*)0x7fff001fed36 = 0xed;
    *(uint8_t*)0x7fff001fed35 = 0xf3;
    *(uint8_t*)0x7fff001fed34 = 0xf7;
    *(uint8_t*)0x7fff001fed33 = 0x26;
    *(uint8_t*)0x7fff001fed32 = 0xc1;
    *(uint8_t*)0x7fff001fed31 = 0x88;
    *(uint64_t*)0x7fff001fed30 = v10811;

    // 0x180ee2960: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180ee29a0: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180ee29d9: mov dword ptr [rcx + rsi], eax
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x3;
    *(uint32_t*)0x7fff001ff020 = 0x3;

    // 0x180ee29f0: cmp r14, rax
    *(bytes<0>*)<sym> = 0x523f5f686828ae63;

    // 0x180ee29fb: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180ee2a08: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11029;

    // 0x180ee2a3b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11089;

    // 0x180ee2a75: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11160;

    // 0x180ee2a7f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11173;

    // 0x180ee2b21: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11367;

    // 0x180ee2b6f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3aa648a1bdffd20f;

    // 0x180ee2ba5: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11521;

    // 0x180ee2bea: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t658;
    *(uint8_t*)0x7fff001fed56 = t659;
    *(uint8_t*)0x7fff001fed55 = t660;
    *(uint8_t*)0x7fff001fed54 = t661;
    *(uint8_t*)0x7fff001fed53 = t662;
    *(uint8_t*)0x7fff001fed52 = t663;
    *(uint8_t*)0x7fff001fed51 = t664;
    *(uint64_t*)0x7fff001fed50 = v11629;

    // 0x180ee2c01: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xee;
    *(uint8_t*)0x7fff001fed5e = 0xcf;
    *(uint8_t*)0x7fff001fed5d = 0xe9;
    *(uint8_t*)0x7fff001fed5c = 0xab;
    *(uint8_t*)0x7fff001fed5b = 0x4d;
    *(uint8_t*)0x7fff001fed5a = 0x82;
    *(uint8_t*)0x7fff001fed59 = 0x39;
    *(uint64_t*)0x7fff001fed58 = v11652;

    // 0x180ee2c12: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t665;
    *(uint8_t*)0x7fff001fee16 = t666;
    *(uint8_t*)0x7fff001fee15 = t667;
    *(uint8_t*)0x7fff001fee14 = t668;
    *(uint8_t*)0x7fff001fee13 = t634;
    *(uint8_t*)0x7fff001fee12 = t635;
    *(uint8_t*)0x7fff001fee11 = t636;
    *(uint64_t*)0x7fff001fee10 = v11683;

    // 0x180ee2c58: cmp eax, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180ee2c60: cmp ecx, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180ee2c7a: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ee2c90: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ee2cab: mov dword ptr [rsi + rdx], edi
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x0;
    *(uint32_t*)0x7fff001ff038 = 0x0;

    // 0x180ee2cf9: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ee2d01: cmp r10d, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180ee2d2d: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ee2d98: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t669;
    *(uint8_t*)0x7fff001fede6 = t670;
    *(uint8_t*)0x7fff001fede5 = t671;
    *(uint8_t*)0x7fff001fede4 = t672;
    *(uint8_t*)0x7fff001fede3 = t673;
    *(uint8_t*)0x7fff001fede2 = t674;
    *(uint8_t*)0x7fff001fede1 = t675;
    *(uint64_t*)0x7fff001fede0 = v12298;

    // 0x180ee2e01: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t676;
    *(uint8_t*)0x7fff001fedde = t677;
    *(uint8_t*)0x7fff001feddd = t678;
    *(uint8_t*)0x7fff001feddc = t679;
    *(uint8_t*)0x7fff001feddb = t680;
    *(uint8_t*)0x7fff001fedda = t681;
    *(uint8_t*)0x7fff001fedd9 = t682;
    *(uint64_t*)0x7fff001fedd8 = v12446;

    // 0x180ee2e2d: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t683;
    *(uint8_t*)0x7fff001fedee = t684;
    *(uint8_t*)0x7fff001feded = t685;
    *(uint8_t*)0x7fff001fedec = t686;
    *(uint8_t*)0x7fff001fedeb = t687;
    *(uint8_t*)0x7fff001fedea = t688;
    *(uint8_t*)0x7fff001fede9 = t689;
    *(uint64_t*)0x7fff001fede8 = v12496;

    // 0x180ee2e87: cmp r11d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ee2e94: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x29;

    // 0x180ee2eb5: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ee2ec9: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ee2ed2: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ee2f12: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x2;

    // 0x180ee2f27: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ee2f9e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t690;
    *(uint8_t*)0x7fff001fedee = t691;
    *(uint8_t*)0x7fff001feded = t692;
    *(uint8_t*)0x7fff001fedec = t693;
    *(uint8_t*)0x7fff001fedeb = t694;
    *(uint8_t*)0x7fff001fedea = t695;
    *(uint8_t*)0x7fff001fede9 = t696;
    *(uint64_t*)0x7fff001fede8 = v13046;

    // 0x180ee30b3: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t697;
    *(uint8_t*)0x7fff001fee16 = t698;
    *(uint8_t*)0x7fff001fee15 = t699;
    *(uint8_t*)0x7fff001fee14 = t700;
    *(uint8_t*)0x7fff001fee13 = t634;
    *(uint8_t*)0x7fff001fee12 = t635;
    *(uint8_t*)0x7fff001fee11 = t636;
    *(uint64_t*)0x7fff001fee10 = v13400;

    // 0x180ee30be: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t701;
    *(uint8_t*)0x7fff001fee0e = t702;
    *(uint8_t*)0x7fff001fee0d = t703;
    *(uint8_t*)0x7fff001fee0c = t704;
    *(uint8_t*)0x7fff001fee0b = t705;
    *(uint8_t*)0x7fff001fee0a = t706;
    *(uint8_t*)0x7fff001fee09 = t707;
    *(uint64_t*)0x7fff001fee08 = v13422;

    // 0x180ee30e8: movzx edx, dl
    *(bytes<0>*)<sym> = t708;
    *(bytes<0>*)<sym> = t709;

    // 0x180ee3239: mov qword ptr [rax + rdx], rdi
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v13817;

    // 0x180ee32ec: cmp r15, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ee32f9: cmp rax, rdi
    *(bytes<0>*)<sym> = 0xfffffff545aefd58;

    // 0x180ee32ff: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ee3310: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t710;
    *(uint8_t*)0x7fff001fee46 = t711;
    *(uint8_t*)0x7fff001fee45 = t712;
    *(uint8_t*)0x7fff001fee44 = t713;
    *(uint8_t*)0x7fff001fee43 = t714;
    *(uint8_t*)0x7fff001fee42 = t715;
    *(uint8_t*)0x7fff001fee41 = t716;
    *(uint64_t*)0x7fff001fee40 = v14078;

    // 0x180ee3318: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t717;
    *(uint8_t*)0x7fff001fee7e = t718;
    *(uint8_t*)0x7fff001fee7d = t719;
    *(uint8_t*)0x7fff001fee7c = t720;
    *(uint8_t*)0x7fff001fee7b = t721;
    *(uint8_t*)0x7fff001fee7a = t722;
    *(uint8_t*)0x7fff001fee79 = t723;
    *(uint64_t*)0x7fff001fee78 = v14091;

    // 0x180ee3321: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t724;
    *(uint8_t*)0x7fff001feebe = t725;
    *(uint8_t*)0x7fff001feebd = t726;
    *(uint8_t*)0x7fff001feebc = t727;
    *(uint8_t*)0x7fff001feebb = t728;
    *(uint8_t*)0x7fff001feeba = t729;
    *(uint8_t*)0x7fff001feeb9 = t730;
    *(uint64_t*)0x7fff001feeb8 = v14104;

    // 0x180ee332a: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t731;
    *(uint8_t*)0x7fff001feec6 = t732;
    *(uint8_t*)0x7fff001feec5 = t733;
    *(uint8_t*)0x7fff001feec4 = t734;
    *(uint8_t*)0x7fff001feec3 = t735;
    *(uint8_t*)0x7fff001feec2 = t736;
    *(uint8_t*)0x7fff001feec1 = t737;
    *(uint64_t*)0x7fff001feec0 = v14117;

    // 0x180ee3332: mov qword ptr [r12 + 0xc8], r13
    *(uint8_t*)0x7fff001fef0f = t738;
    *(uint8_t*)0x7fff001fef0e = t739;
    *(uint8_t*)0x7fff001fef0d = t740;
    *(uint8_t*)0x7fff001fef0c = t741;
    *(uint8_t*)0x7fff001fef0b = t742;
    *(uint8_t*)0x7fff001fef0a = t743;
    *(uint8_t*)0x7fff001fef09 = t744;
    *(uint64_t*)0x7fff001fef08 = v13296;

    // 0x180ee333a: mov qword ptr [r12 + 0x138], r11
    *(uint8_t*)0x7fff001fef7f = t745;
    *(uint8_t*)0x7fff001fef7e = t746;
    *(uint8_t*)0x7fff001fef7d = t747;
    *(uint8_t*)0x7fff001fef7c = t748;
    *(uint8_t*)0x7fff001fef7b = t749;
    *(uint8_t*)0x7fff001fef7a = t750;
    *(uint8_t*)0x7fff001fef79 = t751;
    *(uint64_t*)0x7fff001fef78 = v13346;

    // 0x180ee3346: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t752;
    *(uint8_t*)0x7fff001fefb6 = t753;
    *(uint8_t*)0x7fff001fefb5 = t754;
    *(uint8_t*)0x7fff001fefb4 = t755;
    *(uint8_t*)0x7fff001fefb3 = t756;
    *(uint8_t*)0x7fff001fefb2 = t757;
    *(uint8_t*)0x7fff001fefb1 = t758;
    *(uint64_t*)0x7fff001fefb0 = v14152;

    // 0x180ee334e: mov qword ptr [r12 + 0x178], r10
    *(uint8_t*)0x7fff001fefbf = t759;
    *(uint8_t*)0x7fff001fefbe = t760;
    *(uint8_t*)0x7fff001fefbd = t761;
    *(uint8_t*)0x7fff001fefbc = t762;
    *(uint8_t*)0x7fff001fefbb = t763;
    *(uint8_t*)0x7fff001fefba = t764;
    *(uint8_t*)0x7fff001fefb9 = t765;
    *(uint64_t*)0x7fff001fefb8 = v13522;

    // 0x180ee3356: mov qword ptr [r12 + 0x180], rsi
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v13797;

    // 0x180ee3361: mov qword ptr [r12 + 0x188], rcx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v13805;

    // 0x180ee3389: mov qword ptr [r12 + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = t766;
    *(uint8_t*)0x7fff001fefd6 = t767;
    *(uint8_t*)0x7fff001fefd5 = t768;
    *(uint8_t*)0x7fff001fefd4 = t769;
    *(uint8_t*)0x7fff001fefd3 = t770;
    *(uint8_t*)0x7fff001fefd2 = t771;
    *(uint8_t*)0x7fff001fefd1 = t772;
    *(uint64_t*)0x7fff001fefd0 = v14242;

    // 0x180ee33dc: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t773;
    *(uint8_t*)0x7fff001fefde = t774;
    *(uint8_t*)0x7fff001fefdd = t775;
    *(uint8_t*)0x7fff001fefdc = t776;
    *(uint8_t*)0x7fff001fefdb = t777;
    *(uint8_t*)0x7fff001fefda = t778;
    *(uint8_t*)0x7fff001fefd9 = t779;
    *(uint64_t*)0x7fff001fefd8 = v14321;

    // 0x1803a77d5: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x77;
    *(uint64_t*)0x7fff001fee38 = 0x1803a77da;

    // 0x1803a77e2: call r10
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x77;
    *(uint64_t*)0x7fff001feff8 = 0x1803a77e5;

    // 0xcaa365cc9d77bf30: add byte ptr [rax], al
    *(uint8_t*)0x3 = t780;
    *(uint8_t*)0x3 = t780;

    // 0xcaa365cc9d77bf32: add byte ptr [rax], al
    *(uint8_t*)0x3 = t781;
    *(uint8_t*)0x3 = t781;

    // 0xcaa365cc9d77bf34: add byte ptr [rax], al
    *(uint8_t*)0x3 = t782;
    *(uint8_t*)0x3 = t782;

    // 0xcaa365cc9d77bf36: add byte ptr [rax], al
    *(uint8_t*)0x3 = t783;
    *(uint8_t*)0x3 = t783;

    // 0xcaa365cc9d77bf38: add byte ptr [rax], al
    *(uint8_t*)0x3 = t784;
    *(uint8_t*)0x3 = t784;

    // 0xcaa365cc9d77bf3a: add byte ptr [rax], al
    *(uint8_t*)0x3 = t785;
    *(uint8_t*)0x3 = t785;

    // 0xcaa365cc9d77bf3c: add byte ptr [rax], al
    *(uint8_t*)0x3 = t786;
    *(uint8_t*)0x3 = t786;

    // 0xcaa365cc9d77bf3e: add byte ptr [rax], al
    *(uint8_t*)0x3 = t787;
    *(uint8_t*)0x3 = t787;

    // 0xcaa365cc9d77bf40: add byte ptr [rax], al
    *(uint8_t*)0x3 = t788;
    *(uint8_t*)0x3 = t788;

    // 0xcaa365cc9d77bf42: add byte ptr [rax], al
    *(uint8_t*)0x3 = t789;
    *(uint8_t*)0x3 = t789;

    // 0xcaa365cc9d77bf44: add byte ptr [rax], al
    *(uint8_t*)0x3 = t790;
    *(uint8_t*)0x3 = t790;

    // 0xcaa365cc9d77bf46: add byte ptr [rax], al
    *(uint8_t*)0x3 = t791;
    *(uint8_t*)0x3 = t791;

    // 0xcaa365cc9d77bf48: add byte ptr [rax], al
    *(uint8_t*)0x3 = t792;
    *(uint8_t*)0x3 = t792;

    // 0xcaa365cc9d77bf4a: add byte ptr [rax], al
    *(uint8_t*)0x3 = t793;
    *(uint8_t*)0x3 = t793;

    // 0xcaa365cc9d77bf4c: add byte ptr [rax], al
    *(uint8_t*)0x3 = t794;
    *(uint8_t*)0x3 = t794;

    // 0xcaa365cc9d77bf4e: add byte ptr [rax], al
    *(uint8_t*)0x3 = t795;
    *(uint8_t*)0x3 = t795;

    // 0xcaa365cc9d77bf50: add byte ptr [rax], al
    *(uint8_t*)0x3 = t796;
    *(uint8_t*)0x3 = t796;

    // 0xcaa365cc9d77bf52: add byte ptr [rax], al
    *(uint8_t*)0x3 = t797;
    *(uint8_t*)0x3 = t797;

    // 0xcaa365cc9d77bf54: add byte ptr [rax], al
    *(uint8_t*)0x3 = t798;
    *(uint8_t*)0x3 = t798;

    // 0xcaa365cc9d77bf56: add byte ptr [rax], al
    *(uint8_t*)0x3 = t799;
    *(uint8_t*)0x3 = t799;

    // 0xcaa365cc9d77bf58: add byte ptr [rax], al
    *(uint8_t*)0x3 = t800;
    *(uint8_t*)0x3 = t800;

    // 0xcaa365cc9d77bf5a: add byte ptr [rax], al
    *(uint8_t*)0x3 = t801;
    *(uint8_t*)0x3 = t801;

    // 0xcaa365cc9d77bf5c: add byte ptr [rax], al
    *(uint8_t*)0x3 = t802;
    *(uint8_t*)0x3 = t802;

    // 0xcaa365cc9d77bf5e: add byte ptr [rax], al
    *(uint8_t*)0x3 = t803;
    *(uint8_t*)0x3 = t803;

    // 0xcaa365cc9d77bf60: add byte ptr [rax], al
    *(uint8_t*)0x3 = t804;
    *(uint8_t*)0x3 = t804;

    // 0xcaa365cc9d77bf62: add byte ptr [rax], al
    *(uint8_t*)0x3 = t805;
    *(uint8_t*)0x3 = t805;

    // 0xcaa365cc9d77bf64: add byte ptr [rax], al
    *(uint8_t*)0x3 = t806;
    *(uint8_t*)0x3 = t806;

    // 0xcaa365cc9d77bf66: add byte ptr [rax], al
    *(uint8_t*)0x3 = t807;
    *(uint8_t*)0x3 = t807;

    // 0xcaa365cc9d77bf68: add byte ptr [rax], al
    *(uint8_t*)0x3 = t808;
    *(uint8_t*)0x3 = t808;

    // 0xcaa365cc9d77bf6a: add byte ptr [rax], al
    *(uint8_t*)0x3 = t809;
    *(uint8_t*)0x3 = t809;

    // 0xcaa365cc9d77bf6c: add byte ptr [rax], al
    *(uint8_t*)0x3 = t810;
    *(uint8_t*)0x3 = t810;

    // 0xcaa365cc9d77bf6e: add byte ptr [rax], al
    *(uint8_t*)0x3 = t811;
    *(uint8_t*)0x3 = t811;

    // 0xcaa365cc9d77bf70: add byte ptr [rax], al
    *(uint8_t*)0x3 = t812;
    *(uint8_t*)0x3 = t812;

    // 0xcaa365cc9d77bf72: add byte ptr [rax], al
    *(uint8_t*)0x3 = t813;
    *(uint8_t*)0x3 = t813;

    // 0xcaa365cc9d77bf74: add byte ptr [rax], al
    *(uint8_t*)0x3 = t814;
    *(uint8_t*)0x3 = t814;

    // 0xcaa365cc9d77bf76: add byte ptr [rax], al
    *(uint8_t*)0x3 = t815;
    *(uint8_t*)0x3 = t815;

    // 0xcaa365cc9d77bf78: add byte ptr [rax], al
    *(uint8_t*)0x3 = t816;
    *(uint8_t*)0x3 = t816;

    // 0xcaa365cc9d77bf7a: add byte ptr [rax], al
    *(uint8_t*)0x3 = t817;
    *(uint8_t*)0x3 = t817;

    // 0xcaa365cc9d77bf7c: add byte ptr [rax], al
    *(uint8_t*)0x3 = t818;
    *(uint8_t*)0x3 = t818;

    // 0xcaa365cc9d77bf7e: add byte ptr [rax], al
    *(uint8_t*)0x3 = t819;
    *(uint8_t*)0x3 = t819;

    // 0xcaa365cc9d77bf80: add byte ptr [rax], al
    *(uint8_t*)0x3 = t820;
    *(uint8_t*)0x3 = t820;
```
