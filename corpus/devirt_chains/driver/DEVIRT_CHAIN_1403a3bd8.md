# Devirtualized pseudocode — chain driver_1403a3bd8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a3bd8` |
| seed | `0xa2e98321a81c2f0f` |
| insns_emulated | `3065` |
| expected_insns | `885` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x108c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 841 |
| raw mem_writes | 5279 |
| stmts after lifting | 1968 |
| constant-only writes before fold | 1013 |
| constant-only writes after fold  | 1013 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 529 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.11 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x108e
```

## CSE common sub-expressions

```
    t1 = (v2850 - v2807)
    t2 = (v2953 - v2807)
    t3 = (v2955 + v2933)
    t4 = (v2963 - v2886)
    t5 = (v2979 + v2971)
    t6 = zext<?>(v3082)
    t7 = zext<?>(v3085)
    t8 = zext<?>(v3126)
    t9 = (v3150 >> 0x19)
   t10 = zext<?>(v3175)
   t11 = zext<?>(v3183)
   t12 = (v3191 >> 0x1a)
   t13 = zext<?>(v3209)
   t14 = zext<?>(v3212)
   t15 = zext<?>(v3264)
   t16 = zext<?>(v3290)
   t17 = (v3280 << 0x1a)
   t18 = (v3298 | v3184)
   t19 = (v3078 >> 0x34)
   t20 = concat(0x0, (((~(v3365) & ~(v3369)) == 1) ? 0x1 : 0x0))
   t21 = zext<?>(v3404)
   t22 = zext<?>(v3483)
   t23 = zext<?>(v3492)
   t24 = (v3509 & v3305)
   t25 = (v3501 << 0x34)
   t26 = (v3511 | v3518)
   t27 = (v3525 - v3071)
   t28 = (v3551 + v3543)
   t29 = (v3563 + v3571)
   t30 = (v3927 ^ v3925)
   t31 = (v3929 * v3925)
   t32 = (v3940 >> 0x3c)
   t33 = (v3949 >> 0x20)
   t34 = (v3951 >> (zext<64>(extract<7:0>(v3942)) & 0x3f))
   t35 = (v3958 ^ v3936)
   t36 = (v3974 ^ v3972)
   t37 = (v3976 * v3972)
   t38 = (v3987 >> 0x3c)
   t39 = (v3996 >> 0x20)
   t40 = (v3998 >> (zext<64>(extract<7:0>(v3989)) & 0x3f))
   t41 = (v3965 * v3925)
   t42 = (v4005 ^ v3983)
   t43 = (v4016 * v3972)
   t44 = (v4012 ^ v4023)
   t45 = (v4036 ^ v4027)
   t46 = concat(0x0, ((v4050 == 0) ? 0x1 : 0x0))
   t47 = (v4067 ^ v4065)
   t48 = (v4069 * v4065)
   t49 = (v4080 >> 0x3c)
   t50 = (v4089 >> 0x20)
   t51 = (v4091 >> (zext<64>(extract<7:0>(v4082)) & 0x3f))
   t52 = (v4098 ^ v4076)
   t53 = (v4105 * v4065)
   t54 = (v4112 ^ v4034)
   t55 = (v4136 ^ v4116)
   t56 = concat(0x0, ((v4150 == 0) ? 0x1 : 0x0))
   t57 = (v4167 ^ v4165)
   t58 = (v4169 * v4165)
   t59 = (v4180 >> 0x3c)
   t60 = (v4189 >> 0x20)
   t61 = (v4191 >> (zext<64>(extract<7:0>(v4182)) & 0x3f))
   t62 = (v4198 ^ v4176)
   t63 = (v4205 * v4165)
   t64 = (v4212 ^ v4123)
   t65 = concat(0x0, ((v4245 == 1) ? 0x1 : 0x0))
   t66 = concat(0x0, ((v4245 == 0) ? 0x1 : 0x0))
   t67 = (v4264 ^ v4262)
   t68 = (v4266 * v4262)
   t69 = (v4277 >> 0x3c)
   t70 = (v4286 >> 0x20)
   t71 = (v4288 >> (zext<64>(extract<7:0>(v4279)) & 0x3f))
   t72 = (v4304 ^ v4302)
   t73 = (v4306 * v4302)
   t74 = (v4317 >> 0x3c)
   t75 = (v4326 >> 0x20)
   t76 = (v4328 >> (zext<64>(extract<7:0>(v4319)) & 0x3f))
   t77 = (v4295 ^ v4273)
   t78 = (v4342 * v4262)
   t79 = (v4335 ^ v4313)
   t80 = (v4353 * v4302)
   t81 = (v4360 ^ v4349)
   t82 = (v4371 ^ v4364)
   t83 = (v4382 ^ v4380)
   t84 = (v4384 * v4380)
   t85 = (v4395 >> 0x3c)
   t86 = (v4404 >> 0x20)
   t87 = (v4406 >> (zext<64>(extract<7:0>(v4397)) & 0x3f))
   t88 = (v4413 ^ v4391)
   t89 = (v4420 * v4380)
   t90 = (v4427 ^ v4349)
   t91 = (v4449 ^ v4431)
   t92 = (v4451 | v4373)
   t93 = concat(extract<63:8>(v4373), ((v4474 == 1) ? 0x1 : 0x0))
   t94 = (v4480 ^ v4478)
   t95 = (v4482 * v4478)
   t96 = (v4493 >> 0x3c)
   t97 = (v4502 >> 0x20)
   t98 = (v4504 >> (zext<64>(extract<7:0>(v4495)) & 0x3f))
   t99 = (v4511 ^ v4489)
  t100 = (v4518 * v4478)
  t101 = concat(extract<63:8>(v4373), (((v4474 == 1) ? 0x1 : 0x0) & 0x1))
  t102 = (v4525 ^ v4349)
  t103 = concat(0x0, ((v4551 == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v4558)
  t105 = zext<?>(v4561)
  t106 = (v4582 | v4260)
  t107 = (v4589 | v4063)
  t108 = (v4616 | v4603)
  t109 = (v4596 | v4618)
  t110 = (v4654 * v4636)
  t111 = (v4660 + v4656)
  t112 = (v4662 * v2049)
  t113 = (v4714 + v4712)
  t114 = (v4791 - v4784)
  t115 = (v4801 + v4793)
  t116 = (v4784 + v4712)
  t117 = (v4815 + v4811)
  t118 = (v5589 | v4045)
  t119 = concat(0xdb04821be23f75, ((v5596 == 1) ? 0x1 : 0x0))
  t120 = concat(0xdb04821be23f75, (((v5596 == 1) ? 0x1 : 0x0) & 0x1))
  t121 = (v5613 ^ v5611)
  t122 = (v5615 * v5611)
  t123 = (v5626 >> 0x3c)
  t124 = (v5635 >> 0x20)
  t125 = (v5637 >> (zext<64>(extract<7:0>(v5628)) & 0x3f))
  t126 = zext<?>(v5652)
  t127 = zext<?>(v5657)
  t128 = (v5644 ^ v5622)
  t129 = (v5665 * v5611)
  t130 = (v5672 ^ v4034)
  t131 = (v5694 - v5554)
  t132 = (v5696 - v5583)
  t133 = (v3923 ^ v5712)
  t134 = (v5714 * v5712)
  t135 = (v5725 >> 0x3c)
  t136 = (v5734 >> 0x20)
  t137 = (v5736 >> (zext<64>(extract<7:0>(v5727)) & 0x3f))
  t138 = (v5750 + v5704)
  t139 = (v5743 ^ v5721)
  t140 = (v5760 * v5712)
  t141 = (v5767 ^ v4349)
  t142 = (v5752 * v5658)
  t143 = (v5583 + v5789)
  t144 = (v5795 + v5554)
  t145 = (v5805 - v5554)
  t146 = (v5807 - v5583)
  t147 = (v5815 - v5789)
  t148 = (v5831 - v5797)
  t149 = (v5823 - v5843)
  t150 = (v5855 + v5847)
  t151 = (v5797 + v4724)
  t152 = (v5865 + v5843)
  t153 = (v5881 + v5873)
  t154 = (v5857 * v5891)
  t155 = (v5883 + v5893)
  t156 = (v5918 - v5928)
  t157 = (v5928 + v5949)
  t158 = (v5924 - v5953)
  t159 = (v5961 * v5793)
  t160 = (v5984 - v5953)
  t161 = (v5953 + v5980)
  t162 = (v5986 - v5980)
  t163 = (v5980 + v5949)
  t164 = (v5994 + v6018)
  t165 = (v6010 + v6018)
  t166 = -(v6030)
  t167 = (v6038 * v5891)
  t168 = (v6046 + v6022)
  t169 = (v6066 * v6062)
  t170 = (v6068 + v6060)
  t171 = (v6080 * v6060)
  t172 = (v6086 * v6062)
  t173 = (v6082 + v6088)
  t174 = (v6092 * v5793)
  t175 = (v6072 + v6100)
  t176 = (v6088 - v6100)
  t177 = (v6112 * v4618)
  t178 = (v6120 + v6104)
  t179 = (v6132 * v4636)
  t180 = (v6138 + v6134)
  t181 = (v6140 * v2792)
  t182 = (v6717 * v6725)
  t183 = (v6731 - v6701)
  t184 = (v6701 + v6727)
  t185 = (v6733 - v6727)
  t186 = (v6709 + v6727)
  t187 = (v6741 + v6767)
  t188 = (v6757 + v6767)
  t189 = -(v6779)
  t190 = (v6787 * v6795)
  t191 = (v6797 + v6771)
  t192 = (v6889 + v6865)
  t193 = (v6891 - v6883)
  t194 = (v6909 + v6907)
  t195 = (v6865 + v5771)
  t196 = (v6911 * v6725)
  t197 = (v6919 - v6883)
  t198 = (v6931 - v6927)
  t199 = (v6947 + v6939)
  t200 = (v6979 + v6927)
  t201 = (v6995 + v6987)
  t202 = (v6949 * v6795)
  t203 = (v6997 + v7005)
  t204 = (v7089 * v6725)
  t205 = (v7079 - v7097)
  t206 = (v7109 + v7101)
  t207 = (v7101 - v7119)
  t208 = (v7131 + v7123)
  t209 = (v7133 * v6795)
  t210 = (v7153 + v7097)
  t211 = (v7161 + v7119)
  t212 = (v7169 + v7141)
  t213 = (v7185 + v7177)
  t214 = (v7187 + v6579)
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
  t299 = extract<63:56>(v2852)
  t300 = extract<55:48>(v2852)
  t301 = extract<47:40>(v2852)
  t302 = extract<39:32>(v2852)
  t303 = extract<31:24>(v2852)
  t304 = extract<23:16>(v2852)
  t305 = extract<15:8>(v2852)
  t306 = extract<63:56>(v2807)
  t307 = extract<55:48>(v2807)
  t308 = extract<47:40>(v2807)
  t309 = extract<39:32>(v2807)
  t310 = extract<31:24>(v2807)
  t311 = extract<23:16>(v2807)
  t312 = extract<15:8>(v2807)
  t313 = extract<63:56>(v2882)
  t314 = extract<55:48>(v2882)
  t315 = extract<47:40>(v2882)
  t316 = extract<39:32>(v2882)
  t317 = extract<31:24>(v2882)
  t318 = extract<23:16>(v2882)
  t319 = extract<15:8>(v2882)
  t320 = extract<63:56>(v3054)
  t321 = extract<55:48>(v3054)
  t322 = extract<47:40>(v3054)
  t323 = extract<39:32>(v3054)
  t324 = extract<31:24>(v3054)
  t325 = extract<23:16>(v3054)
  t326 = extract<15:8>(v3054)
  t327 = extract<31:0>(v3078)
  t328 = (v3082 & 0x3ffffff)
  t329 = (v3126 & 0x3ffffff)
  t330 = extract<31:0>(v3193)
  t331 = (extract<31:0>(v3193) & 0x3ffffff)
  t332 = (v3209 & 0x3ffffff)
  t333 = (v3212 - v3264)
  t334 = extract<31:0>(v3371)
  t335 = extract<31:0>(v3342)
  t336 = (v3483 + v3404)
  t337 = extract<63:56>(v3525)
  t338 = extract<55:48>(v3525)
  t339 = extract<47:40>(v3525)
  t340 = extract<39:32>(v3525)
  t341 = extract<31:24>(v3525)
  t342 = extract<23:16>(v3525)
  t343 = extract<15:8>(v3525)
  t344 = extract<63:56>(v3575)
  t345 = extract<55:48>(v3575)
  t346 = extract<47:40>(v3575)
  t347 = extract<39:32>(v3575)
  t348 = extract<31:24>(v3575)
  t349 = extract<23:16>(v3575)
  t350 = extract<15:8>(v3575)
  t351 = extract<63:56>(v4045)
  t352 = extract<55:48>(v4045)
  t353 = extract<47:40>(v4045)
  t354 = extract<39:32>(v4045)
  t355 = extract<31:24>(v4045)
  t356 = extract<23:16>(v4045)
  t357 = extract<15:8>(v4045)
  t358 = extract<63:56>(v4034)
  t359 = extract<55:48>(v4034)
  t360 = extract<47:40>(v4034)
  t361 = extract<39:32>(v4034)
  t362 = extract<31:24>(v4034)
  t363 = extract<23:16>(v4034)
  t364 = extract<15:8>(v4034)
  t365 = extract<63:56>(v4145)
  t366 = extract<55:48>(v4145)
  t367 = extract<47:40>(v4145)
  t368 = extract<39:32>(v4145)
  t369 = extract<31:24>(v4145)
  t370 = extract<23:16>(v4145)
  t371 = extract<15:8>(v4145)
  t372 = (v4216 - v4223)
  t373 = extract<63:56>(v4349)
  t374 = extract<55:48>(v4349)
  t375 = extract<47:40>(v4349)
  t376 = extract<39:32>(v4349)
  t377 = extract<31:24>(v4349)
  t378 = extract<23:16>(v4349)
  t379 = extract<15:8>(v4349)
  t380 = (v4536 - v4543)
  t381 = (((v4474 == 1) ? 0x1 : 0x0) & 0x1)
  t382 = zext<?>(v4557)
  t383 = (extract<31:0>(v4555) & v4558)
  t384 = extract<63:56>(v4562)
  t385 = extract<55:48>(v4562)
  t386 = extract<47:40>(v4562)
  t387 = extract<39:32>(v4562)
  t388 = extract<31:24>(v4561)
  t389 = extract<23:16>(v4561)
  t390 = extract<15:8>(v4561)
  t391 = extract<63:56>(v4618)
  t392 = extract<55:48>(v4618)
  t393 = extract<47:40>(v4618)
  t394 = extract<39:32>(v4618)
  t395 = extract<31:24>(v4618)
  t396 = extract<23:16>(v4618)
  t397 = extract<15:8>(v4618)
  t398 = extract<63:56>(v4636)
  t399 = extract<55:48>(v4636)
  t400 = extract<47:40>(v4636)
  t401 = extract<39:32>(v4636)
  t402 = extract<31:24>(v4636)
  t403 = extract<23:16>(v4636)
  t404 = extract<15:8>(v4636)
  t405 = extract<63:56>(v4672)
  t406 = extract<55:48>(v4672)
  t407 = extract<47:40>(v4672)
  t408 = extract<39:32>(v4672)
  t409 = extract<31:24>(v4672)
  t410 = extract<23:16>(v4672)
  t411 = extract<15:8>(v4672)
  t412 = extract<63:56>(v4737)
  t413 = extract<55:48>(v4737)
  t414 = extract<47:40>(v4737)
  t415 = extract<39:32>(v4737)
  t416 = extract<31:24>(v4737)
  t417 = extract<23:16>(v4737)
  t418 = extract<15:8>(v4737)
  t419 = extract<63:56>(v4750)
  t420 = extract<55:48>(v4750)
  t421 = extract<47:40>(v4750)
  t422 = extract<39:32>(v4750)
  t423 = extract<31:24>(v4750)
  t424 = extract<23:16>(v4750)
  t425 = extract<15:8>(v4750)
  t426 = extract<63:56>(v4767)
  t427 = extract<55:48>(v4767)
  t428 = extract<47:40>(v4767)
  t429 = extract<39:32>(v4767)
  t430 = extract<31:24>(v4767)
  t431 = extract<23:16>(v4767)
  t432 = extract<15:8>(v4767)
  t433 = (((v5596 == 1) ? 0x1 : 0x0) & 0x1)
  t434 = zext<?>(v5651)
  t435 = (extract<31:0>(v5655) & v5652)
  t436 = extract<63:56>(v5676)
  t437 = extract<55:48>(v5676)
  t438 = extract<47:40>(v5676)
  t439 = extract<39:32>(v5676)
  t440 = extract<31:24>(v5676)
  t441 = extract<23:16>(v5676)
  t442 = extract<15:8>(v5676)
  t443 = extract<63:56>(v5771)
  t444 = extract<55:48>(v5771)
  t445 = extract<47:40>(v5771)
  t446 = extract<39:32>(v5771)
  t447 = extract<31:24>(v5771)
  t448 = extract<23:16>(v5771)
  t449 = extract<15:8>(v5771)
  t450 = extract<63:56>(v5897)
  t451 = extract<55:48>(v5897)
  t452 = extract<47:40>(v5897)
  t453 = extract<39:32>(v5897)
  t454 = extract<31:24>(v5897)
  t455 = extract<23:16>(v5897)
  t456 = extract<15:8>(v5897)
  t457 = extract<63:56>(v5793)
  t458 = extract<55:48>(v5793)
  t459 = extract<47:40>(v5793)
  t460 = extract<39:32>(v5793)
  t461 = extract<31:24>(v5657)
  t462 = extract<23:16>(v5657)
  t463 = extract<15:8>(v5657)
  t464 = extract<63:56>(v6148)
  t465 = extract<55:48>(v6148)
  t466 = extract<47:40>(v6148)
  t467 = extract<39:32>(v6148)
  t468 = extract<31:24>(v6148)
  t469 = extract<23:16>(v6148)
  t470 = extract<15:8>(v6148)
  t471 = extract<63:56>(v6579)
  t472 = extract<55:48>(v6579)
  t473 = extract<47:40>(v6579)
  t474 = extract<39:32>(v6579)
  t475 = extract<31:24>(v6579)
  t476 = extract<23:16>(v6579)
  t477 = extract<15:8>(v6579)
  t478 = extract<63:56>(v6050)
  t479 = extract<55:48>(v6050)
  t480 = extract<47:40>(v6050)
  t481 = extract<39:32>(v6050)
  t482 = extract<31:24>(v6050)
  t483 = extract<23:16>(v6050)
  t484 = extract<15:8>(v6050)
  t485 = extract<63:56>(v6124)
  t486 = extract<55:48>(v6124)
  t487 = extract<47:40>(v6124)
  t488 = extract<39:32>(v6124)
  t489 = extract<31:24>(v6124)
  t490 = extract<23:16>(v6124)
  t491 = extract<15:8>(v6124)
  t492 = extract<63:56>(v6614)
  t493 = extract<55:48>(v6614)
  t494 = extract<47:40>(v6614)
  t495 = extract<39:32>(v6614)
  t496 = extract<31:24>(v6614)
  t497 = extract<23:16>(v6614)
  t498 = extract<15:8>(v6614)
  t499 = extract<63:56>(v6801)
  t500 = extract<55:48>(v6801)
  t501 = extract<47:40>(v6801)
  t502 = extract<39:32>(v6801)
  t503 = extract<31:24>(v6801)
  t504 = extract<23:16>(v6801)
  t505 = extract<15:8>(v6801)
  t506 = extract<63:56>(v6820)
  t507 = extract<55:48>(v6820)
  t508 = extract<47:40>(v6820)
  t509 = extract<39:32>(v6820)
  t510 = extract<31:24>(v6820)
  t511 = extract<23:16>(v6820)
  t512 = extract<15:8>(v6820)
  t513 = extract<63:56>(v7009)
  t514 = extract<55:48>(v7009)
  t515 = extract<47:40>(v7009)
  t516 = extract<39:32>(v7009)
  t517 = extract<31:24>(v7009)
  t518 = extract<23:16>(v7009)
  t519 = extract<15:8>(v7009)
  t520 = extract<7:0>(v7261)
  t521 = (0x2 * extract<7:0>(v7261))
  t522 = (0x3 * extract<7:0>(v7261))
  t523 = (0x4 * extract<7:0>(v7261))
  t524 = (0x5 * extract<7:0>(v7261))
  t525 = (0x6 * extract<7:0>(v7261))
  t526 = (0x7 * extract<7:0>(v7261))
  t527 = (0x8 * extract<7:0>(v7261))
  t528 = (0x9 * extract<7:0>(v7261))
  t529 = (0xa * extract<7:0>(v7261))
  t530 = (0xb * extract<7:0>(v7261))
  t531 = (0xc * extract<7:0>(v7261))
  t532 = (0xd * extract<7:0>(v7261))
  t533 = (0xe * extract<7:0>(v7261))
  t534 = (0xf * extract<7:0>(v7261))
  t535 = (0x10 * extract<7:0>(v7261))
  t536 = (0x11 * extract<7:0>(v7261))
  t537 = (0x12 * extract<7:0>(v7261))
  t538 = (0x13 * extract<7:0>(v7261))
  t539 = (0x14 * extract<7:0>(v7261))
  t540 = (0x15 * extract<7:0>(v7261))
  t541 = (0x16 * extract<7:0>(v7261))
  t542 = (0x17 * extract<7:0>(v7261))
  t543 = (0x18 * extract<7:0>(v7261))
  t544 = (0x19 * extract<7:0>(v7261))
  t545 = (0x1a * extract<7:0>(v7261))
  t546 = (0x1b * extract<7:0>(v7261))
  t547 = (0x1c * extract<7:0>(v7261))
  t548 = (0x1d * extract<7:0>(v7261))
  t549 = (0x1e * extract<7:0>(v7261))
  t550 = (0x1f * extract<7:0>(v7261))
  t551 = (0x20 * extract<7:0>(v7261))
  t552 = (0x21 * extract<7:0>(v7261))
  t553 = (0x22 * extract<7:0>(v7261))
  t554 = (0x23 * extract<7:0>(v7261))
  t555 = (0x24 * extract<7:0>(v7261))
  t556 = (0x25 * extract<7:0>(v7261))
  t557 = (0x26 * extract<7:0>(v7261))
  t558 = (0x27 * extract<7:0>(v7261))
  t559 = (0x28 * extract<7:0>(v7261))
  t560 = (0x29 * extract<7:0>(v7261))
  t561 = (0x2a * extract<7:0>(v7261))
  t562 = (0x2b * extract<7:0>(v7261))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1415c835a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1412f253f: mov rbp, rsp
    rbp = v2770;

    // 0x1412f2549: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1412f2555: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x1412f255d: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1412f2565: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1412f259e: sub rcx, rdi
    rcx = t1;

    // 0x1412f25a9: imul rax, rcx
    rax = v2852;

    // 0x1412f25ad: mov r8, rax
    r8 = v2882;

    // 0x1412f25c6: mov r11, rcx
    r11 = v2916;

    // 0x1412f25da: mov r9, rsi
    r9 = v2809;

    // 0x1412f25e1: mov rcx, rdx
    rcx = v2792;

    // 0x1412f25e4: sub rcx, rdi
    rcx = t2;

    // 0x1412f25e7: add rcx, rax
    rcx = t3;

    // 0x1412f25ea: sub rcx, r8
    rcx = t4;

    // 0x1412f25f7: add rax, rcx
    rax = t5;

    // 0x1412f25fa: mov r10, rax
    r10 = v2981;

    // 0x1412f2601: mov rax, rbx
    rax = v2805;

    // 0x1412f2619: mov rcx, rax
    rcx = v3015;

    // 0x1412f2637: mov rax, rsi
    rax = v3026;

    // 0x1412f2647: imul r10, r11
    r10 = v2989;

    // 0x1412f265c: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1412f2666: mov r9d, esi
    r9 = t6;

    // 0x1412f2669: and r9d, ebx
    r9 = t7;

    // 0x1412f266c: add rax, rcx
    rax = v3020;

    // 0x1412f2678: lea r10d, [rax + rsi]
    r10 = t8;

    // 0x1412f2680: mov r12d, r10d
    r12 = t8;

    // 0x1412f2683: sub r10d, ecx
    r10 = t8;

    // 0x1412f2686: mov rcx, rsi
    rcx = v3078;

    // 0x1412f2689: shr rcx, 0x19
    rcx = t9;

    // 0x1412f268d: mov r8, rax
    r8 = v3093;

    // 0x1412f2697: and r12d, ebx
    r12 = t10;

    // 0x1412f269a: and r10d, ebx
    r10 = t11;

    // 0x1412f269d: mov r15, rsi
    r15 = v3078;

    // 0x1412f26a0: shr r15, 0x1a
    r15 = t12;

    // 0x1412f26a4: mov r14, rax
    r14 = v3093;

    // 0x1412f26ab: lea ecx, [r14 + r15]
    rcx = t13;

    // 0x1412f26af: and r15d, ebx
    r15 = t14;

    // 0x1412f26c6: add ecx, r11d
    rcx = t13;

    // 0x1412f26c9: mov r12d, ecx
    r12 = t13;

    // 0x1412f26cc: and r12d, ebx
    r12 = t15;

    // 0x1412f26cf: sub ecx, r8d
    rcx = t13;

    // 0x1412f26d2: sub ecx, r9d
    rcx = t13;

    // 0x1412f26d5: mov edx, ecx
    rdx = t13;

    // 0x1412f26d7: and edx, ebx
    rdx = t16;

    // 0x1412f26d9: shl rcx, 0x1a
    rcx = t17;

    // 0x1412f26dd: or rcx, r10
    rcx = t18;

    // 0x1412f26e3: mov r10, rax
    r10 = v3093;

    // 0x1412f26f0: shr rsi, 0x34
    rsi = t19;

    // 0x1412f26fd: seta bl
    rbx = t20;

    // 0x1412f2713: or edi, ebx
    rdi = t21;

    // 0x1412f2736: add esi, r10d
    rsi = t22;

    // 0x1412f2739: add esi, edi
    rsi = t23;

    // 0x1412f273b: sub esi, edx
    rsi = t23;

    // 0x1412f2747: and rax, rcx
    rax = t24;

    // 0x1412f274a: shl rsi, 0x34
    rsi = t25;

    // 0x1412f274e: or rax, rsi
    rax = t26;

    // 0x1412f2758: sub rax, r13
    rax = t27;

    // 0x1412f2765: add rcx, rax
    rcx = t28;

    // 0x1412f2775: imul rcx, qword ptr [rbp - 8]
    rcx = v3553;

    // 0x1412f277a: add rax, rcx
    rax = t29;

    // 0x1412f278d: mov rax, qword ptr [rbp - 0x28]
    rax = v2809;

    // 0x1412f27a8: mov r8, qword ptr [rbp - 0x68]
    r8 = v2805;

    // 0x1412f27ac: mov rsi, r8
    rsi = v3628;

    // 0x1412f27af: xor rsi, rdx
    rsi = v3626;

    // 0x1412f27b6: mov rcx, rsi
    rcx = v3639;

    // 0x1412f27bd: mov r14, rsi
    r14 = v3639;

    // 0x1412f27d8: mov rsi, r8
    rsi = v3628;

    // 0x1412f27db: mov rdi, r8
    rdi = v3628;

    // 0x1412f27de: xor rsi, rdx
    rsi = v3679;

    // 0x1412f27e5: mov rcx, rsi
    rcx = v3692;

    // 0x1412f27ec: mov r8, rsi
    r8 = v3692;

    // 0x1412f2817: mov r8, rdi
    r8 = v3683;

    // 0x1412f281a: xor r8, rdx
    r8 = v3748;

    // 0x1412f2821: mov rcx, r8
    rcx = v3759;

    // 0x1412f2828: mov r10, r8
    r10 = v3759;

    // 0x1412f285b: mov r8, rdi
    r8 = v3683;

    // 0x1412f285e: xor r8, rsi
    r8 = v3831;

    // 0x1412f2865: mov rcx, r8
    rcx = v3842;

    // 0x1412f286c: mov r10, r8
    r10 = v3842;

    // 0x1412f289b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2673;

    // 0x1412f289f: mov r12, qword ptr [rcx + 0x88]
    r12 = v2058;

    // 0x1412f28b0: mov r8, r12
    r8 = v3923;

    // 0x1412f28b3: xor r8, rdx
    r8 = t30;

    // 0x1412f28b6: imul r8, rdx
    r8 = t31;

    // 0x1412f28ba: mov rcx, r8
    rcx = v3936;

    // 0x1412f28bd: shr rcx, 0x3c
    rcx = t32;

    // 0x1412f28c1: mov rsi, r8
    rsi = v3936;

    // 0x1412f28c4: shr rsi, 0x20
    rsi = t33;

    // 0x1412f28c8: shr rsi, cl
    rsi = t34;

    // 0x1412f28cb: xor rsi, r8
    rsi = t35;

    // 0x1412f28d8: mov r10, r12
    r10 = v3923;

    // 0x1412f28db: xor r10, r8
    r10 = t36;

    // 0x1412f28de: imul r10, r8
    r10 = t37;

    // 0x1412f28e2: mov rcx, r10
    rcx = v3983;

    // 0x1412f28e5: shr rcx, 0x3c
    rcx = t38;

    // 0x1412f28e9: mov rdi, r10
    rdi = v3983;

    // 0x1412f28ec: shr rdi, 0x20
    rdi = t39;

    // 0x1412f28f0: shr rdi, cl
    rdi = t40;

    // 0x1412f28f3: imul rsi, rdx
    rsi = t41;

    // 0x1412f28f7: xor rdi, r10
    rdi = t42;

    // 0x1412f28fa: imul rdi, r8
    rdi = t43;

    // 0x1412f28fe: xor rsi, rdi
    rsi = t44;

    // 0x1412f2901: mov rdx, rdi
    rdx = v4023;

    // 0x1412f2910: xor rcx, rsi
    rcx = t45;

    // 0x1412f2917: setne dil
    rdi = t46;

    // 0x1412f2925: mov r8, r12
    r8 = v3923;

    // 0x1412f2928: xor r8, rsi
    r8 = t47;

    // 0x1412f292b: imul r8, rsi
    r8 = t48;

    // 0x1412f292f: mov rcx, r8
    rcx = v4076;

    // 0x1412f2932: shr rcx, 0x3c
    rcx = t49;

    // 0x1412f2936: mov r10, r8
    r10 = v4076;

    // 0x1412f2939: shr r10, 0x20
    r10 = t50;

    // 0x1412f293d: shr r10, cl
    r10 = t51;

    // 0x1412f2940: xor r10, r8
    r10 = t52;

    // 0x1412f2943: imul r10, rsi
    r10 = t53;

    // 0x1412f2947: xor r10, rdx
    r10 = t54;

    // 0x1412f294a: mov r9, rdx
    r9 = v4034;

    // 0x1412f2960: xor rcx, r10
    rcx = t55;

    // 0x1412f296a: setne dl
    rdx = t56;

    // 0x1412f2977: mov r8, r12
    r8 = v3923;

    // 0x1412f297a: xor r8, rsi
    r8 = t57;

    // 0x1412f297d: imul r8, rsi
    r8 = t58;

    // 0x1412f2981: mov rcx, r8
    rcx = v4176;

    // 0x1412f2984: shr rcx, 0x3c
    rcx = t59;

    // 0x1412f2988: mov r10, r8
    r10 = v4176;

    // 0x1412f298b: shr r10, 0x20
    r10 = t60;

    // 0x1412f298f: shr r10, cl
    r10 = t61;

    // 0x1412f2992: xor r10, r8
    r10 = t62;

    // 0x1412f2995: imul r10, rsi
    r10 = t63;

    // 0x1412f2999: xor r10, r9
    r10 = t64;

    // 0x1412f29ae: sete r8b
    r8 = t65;

    // 0x1412f29b6: setne sil
    rsi = t66;

    // 0x1412f29c4: mov r10, r12
    r10 = v3923;

    // 0x1412f29c7: xor r10, r8
    r10 = t67;

    // 0x1412f29ca: imul r10, r8
    r10 = t68;

    // 0x1412f29ce: mov rcx, r10
    rcx = v4273;

    // 0x1412f29d1: shr rcx, 0x3c
    rcx = t69;

    // 0x1412f29d5: mov r9, r10
    r9 = v4273;

    // 0x1412f29d8: shr r9, 0x20
    r9 = t70;

    // 0x1412f29dc: shr r9, cl
    r9 = t71;

    // 0x1412f29e9: mov r15, r12
    r15 = v3923;

    // 0x1412f29ec: xor r15, rbx
    r15 = t72;

    // 0x1412f29ef: imul r15, rbx
    r15 = t73;

    // 0x1412f29f3: mov rcx, r15
    rcx = v4313;

    // 0x1412f29f6: shr rcx, 0x3c
    rcx = t74;

    // 0x1412f29fa: mov r13, r15
    r13 = v4313;

    // 0x1412f29fd: shr r13, 0x20
    r13 = t75;

    // 0x1412f2a01: shr r13, cl
    r13 = t76;

    // 0x1412f2a04: xor r9, r10
    r9 = t77;

    // 0x1412f2a07: imul r9, r8
    r9 = t78;

    // 0x1412f2a0b: xor r13, r15
    r13 = t79;

    // 0x1412f2a0e: imul r13, rbx
    r13 = t80;

    // 0x1412f2a12: xor r13, r9
    r13 = t81;

    // 0x1412f2a1f: xor r8, r13
    r8 = t82;

    // 0x1412f2a2c: mov rbx, r12
    rbx = v3923;

    // 0x1412f2a2f: xor rbx, r10
    rbx = t83;

    // 0x1412f2a32: imul rbx, r10
    rbx = t84;

    // 0x1412f2a36: mov rcx, rbx
    rcx = v4391;

    // 0x1412f2a39: shr rcx, 0x3c
    rcx = t85;

    // 0x1412f2a3d: mov r15, rbx
    r15 = v4391;

    // 0x1412f2a40: shr r15, 0x20
    r15 = t86;

    // 0x1412f2a44: shr r15, cl
    r15 = t87;

    // 0x1412f2a47: xor r15, rbx
    r15 = t88;

    // 0x1412f2a4a: imul r15, r10
    r15 = t89;

    // 0x1412f2a4e: xor r15, r9
    r15 = t90;

    // 0x1412f2a62: xor rcx, r15
    rcx = t91;

    // 0x1412f2a67: mov rax, qword ptr [rbp - 8]
    rax = v2916;

    // 0x1412f2a6d: or rcx, r8
    rcx = t92;

    // 0x1412f2a70: sete r8b
    r8 = t93;

    // 0x1412f2a7e: mov r15, r12
    r15 = v3923;

    // 0x1412f2a81: xor r15, r10
    r15 = t94;

    // 0x1412f2a84: imul r15, r10
    r15 = t95;

    // 0x1412f2a88: mov rcx, r15
    rcx = v4489;

    // 0x1412f2a8b: shr rcx, 0x3c
    rcx = t96;

    // 0x1412f2a8f: mov r13, r15
    r13 = v4489;

    // 0x1412f2a92: shr r13, 0x20
    r13 = t97;

    // 0x1412f2a96: shr r13, cl
    r13 = t98;

    // 0x1412f2a99: xor r13, r15
    r13 = t99;

    // 0x1412f2a9c: imul r13, r10
    r13 = t100;

    // 0x1412f2aa0: and r8b, al
    r8 = t101;

    // 0x1412f2aa3: xor r13, r9
    r13 = t102;

    // 0x1412f2ab9: sete r10b
    r10 = t103;

    // 0x1412f2abd: movzx ecx, r8b
    rcx = t104;

    // 0x1412f2ac1: and r10d, ecx
    r10 = t105;

    // 0x1412f2acb: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3613;

    // 0x1412f2ad2: or rdx, r13
    rdx = v4163;

    // 0x1412f2ad5: or rdx, rsi
    rdx = t106;

    // 0x1412f2ad8: or rdx, rdi
    rdx = t107;

    // 0x1412f2ae5: mov rax, r10
    rax = v4562;

    // 0x1412f2ae8: or rax, rcx
    rax = t108;

    // 0x1412f2af2: or rdx, rax
    rdx = t109;

    // 0x1412f2b03: imul rcx, rdx
    rcx = t110;

    // 0x1412f2b11: add rsi, rcx
    rsi = t111;

    // 0x1412f2b14: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x1412f2b18: imul rsi, qword ptr [rax + 0x170]
    rsi = t112;

    // 0x1412f2b36: add rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x1412f2b44: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2807;

    // 0x1412f2b48: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2882;

    // 0x1412f2b4c: add rcx, rdi
    rcx = t113;

    // 0x1412f2b4f: mov rsi, qword ptr [rax]
    rsi = v2710;

    // 0x1412f2b56: mov rdx, qword ptr [rax + 8]
    rdx = v2048;

    // 0x1412f2b61: mov rdx, qword ptr [rax + 0x30]
    rdx = v2050;

    // 0x1412f2b70: mov rax, qword ptr [rbp - 0x10]
    rax = v3054;

    // 0x1412f2b74: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3575;

    // 0x1412f2b86: mov r9, qword ptr [rbp - 0x28]
    r9 = v2809;

    // 0x1412f2b8d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2852;

    // 0x1412f2b91: sub rdx, rcx
    rdx = t114;

    // 0x1412f2b9e: add rax, rdx
    rax = t115;

    // 0x1412f2ba1: imul rax, qword ptr [rbp - 0x18]
    rax = v4803;

    // 0x1412f2ba6: add rcx, rdi
    rcx = t116;

    // 0x1412f2ba9: add rcx, rax
    rcx = t117;

    // 0x1412f2bea: mov r15, qword ptr [rbp - 0x38]
    r15 = v2792;

    // 0x1412f2bf8: mov rcx, rdx
    rcx = v4884;

    // 0x1412f2bfb: mov r10, rdx
    r10 = v4884;

    // 0x1412f2c16: imul rdx, rcx
    rdx = v4906;

    // 0x1412f2c1d: mov rbx, r15
    rbx = v4880;

    // 0x1412f2c25: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2805;

    // 0x1412f2c4a: mov rcx, r13
    rcx = v4580;

    // 0x1412f2c4d: or rcx, qword ptr [rbp - 8]
    rcx = v2916;

    // 0x1412f2c5e: mov r15, r9
    r15 = v4782;

    // 0x1412f2c71: imul rax, rcx
    rax = v5031;

    // 0x1412f2c85: xor rsi, rax
    rsi = v5059;

    // 0x1412f2c8c: mov rcx, rsi
    rcx = v5068;

    // 0x1412f2c93: mov rdi, rsi
    rdi = v5068;

    // 0x1412f2cb1: mov r10, r11
    r10 = v4763;

    // 0x1412f2cbb: mov rcx, r10
    rcx = v5126;

    // 0x1412f2cc2: mov rax, r10
    rax = v5126;

    // 0x1412f2cea: mov r9, r11
    r9 = v4763;

    // 0x1412f2cf4: mov rcx, r9
    rcx = v5187;

    // 0x1412f2cfb: mov r10, r9
    r10 = v5187;

    // 0x1412f2d26: mov rbx, r11
    rbx = v4763;

    // 0x1412f2d30: mov rcx, rbx
    rcx = v5254;

    // 0x1412f2d37: mov r9, rbx
    r9 = v5254;

    // 0x1412f2d3e: shr r9, cl
    r9 = v5269;

    // 0x1412f2d55: mov rbx, r11
    rbx = v4763;

    // 0x1412f2d5f: mov rcx, rbx
    rcx = v5312;

    // 0x1412f2d66: mov r13, rbx
    r13 = v5312;

    // 0x1412f2d9f: mov r10, qword ptr [rbp - 0x18]
    r10 = v2837;

    // 0x1412f2db4: sub rdi, rdx
    rdi = v5410;

    // 0x1412f2db7: imul rdi, rbx
    rdi = v5412;

    // 0x1412f2dc9: mov r10, rcx
    r10 = v5435;

    // 0x1412f2de1: mov rcx, r11
    rcx = v5464;

    // 0x1412f2de8: mov rbx, r11
    rbx = v5464;

    // 0x1412f2e00: add rdi, rdx
    rdi = v5420;

    // 0x1412f2e03: mov rax, rbx
    rax = v5504;

    // 0x1412f2e1a: add rsi, rdi
    rsi = v5522;

    // 0x1412f2e34: imul rdx, rax
    rdx = v5575;

    // 0x1412f2e38: mov rbx, rax
    rbx = v5571;

    // 0x1412f2e3b: mov rax, qword ptr [rbp - 0xc0]
    rax = v4145;

    // 0x1412f2e42: or rax, qword ptr [rbp - 0x58]
    rax = t118;

    // 0x1412f2e54: sete al
    rax = t119;

    // 0x1412f2e57: and al, cl
    rax = t120;

    // 0x1412f2e63: mov r9, r12
    r9 = v3923;

    // 0x1412f2e66: xor r9, rdi
    r9 = t121;

    // 0x1412f2e69: imul r9, rdi
    r9 = t122;

    // 0x1412f2e6d: mov rcx, r9
    rcx = v5622;

    // 0x1412f2e70: shr rcx, 0x3c
    rcx = t123;

    // 0x1412f2e74: mov r13, r9
    r13 = v5622;

    // 0x1412f2e77: shr r13, 0x20
    r13 = t124;

    // 0x1412f2e7b: shr r13, cl
    r13 = t125;

    // 0x1412f2e7e: movzx eax, al
    rax = t126;

    // 0x1412f2e81: mov r10, qword ptr [rbp - 0x70]
    r10 = v4247;

    // 0x1412f2e85: and r10d, eax
    r10 = t127;

    // 0x1412f2e88: xor r13, r9
    r13 = t128;

    // 0x1412f2e8b: imul r13, rdi
    r13 = t129;

    // 0x1412f2e8f: xor r13, qword ptr [rbp - 0xa0]
    r13 = t130;

    // 0x1412f2e9a: mov rax, r13
    rax = v5676;

    // 0x1412f2e9d: sub rax, rsi
    rax = t131;

    // 0x1412f2ea0: sub rax, rdx
    rax = t132;

    // 0x1412f2ead: xor r12, rdi
    r12 = t133;

    // 0x1412f2eb0: imul r12, rdi
    r12 = t134;

    // 0x1412f2eb4: mov rcx, r12
    rcx = v5721;

    // 0x1412f2eb7: shr rcx, 0x3c
    rcx = t135;

    // 0x1412f2ebb: mov r9, r12
    r9 = v5721;

    // 0x1412f2ebe: shr r9, 0x20
    r9 = t136;

    // 0x1412f2ec2: shr r9, cl
    r9 = t137;

    // 0x1412f2ecf: add rcx, rax
    rcx = t138;

    // 0x1412f2ed2: xor r9, r12
    r9 = t139;

    // 0x1412f2ed5: imul r9, rdi
    r9 = t140;

    // 0x1412f2ed9: xor r9, qword ptr [rbp - 0x98]
    r9 = t141;

    // 0x1412f2ee4: imul rcx, r10
    rcx = t142;

    // 0x1412f2ee8: mov r11, r10
    r11 = v5658;

    // 0x1412f2eeb: lea rax, [rdx + rcx]
    rax = t143;

    // 0x1412f2eef: add rax, rsi
    rax = t144;

    // 0x1412f2ef2: mov rdi, r9
    rdi = v5771;

    // 0x1412f2ef5: sub rdi, rsi
    rdi = t145;

    // 0x1412f2ef8: sub rdi, rdx
    rdi = t146;

    // 0x1412f2efb: sub rdi, rcx
    rdi = t147;

    // 0x1412f2f08: sub rcx, rax
    rcx = t148;

    // 0x1412f2f0b: mov r10, qword ptr [rbp - 0x88]
    r10 = v4603;

    // 0x1412f2f12: imul rcx, r10
    rcx = v5833;

    // 0x1412f2f16: sub rdi, rcx
    rdi = t149;

    // 0x1412f2f23: add rdx, rdi
    rdx = t150;

    // 0x1412f2f26: add rax, qword ptr [rbp - 0x40]
    rax = t151;

    // 0x1412f2f2a: add rax, rcx
    rax = t152;

    // 0x1412f2f37: add rcx, rax
    rcx = t153;

    // 0x1412f2f3a: mov r9, qword ptr [rbp - 0x90]
    r9 = v4562;

    // 0x1412f2f41: imul rdx, r9
    rdx = t154;

    // 0x1412f2f45: add rcx, rdx
    rcx = t155;

    // 0x1412f2f56: imul rax, r8
    rax = v5916;

    // 0x1412f2f64: imul rsi, r8
    rsi = v5922;

    // 0x1412f2f68: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4737;

    // 0x1412f2f6f: sub rax, rdx
    rax = t156;

    // 0x1412f2f76: imul rax, rbx
    rax = v5930;

    // 0x1412f2f7a: add rdx, rax
    rdx = t157;

    // 0x1412f2f7d: sub rsi, rdx
    rsi = t158;

    // 0x1412f2f84: imul rsi, r11
    rsi = t159;

    // 0x1412f2f88: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2807;

    // 0x1412f2f8c: sub rcx, rdx
    rcx = t160;

    // 0x1412f2f8f: add rdx, rsi
    rdx = t161;

    // 0x1412f2f92: sub rcx, rsi
    rcx = t162;

    // 0x1412f2f95: add rsi, rax
    rsi = t163;

    // 0x1412f2f98: imul rcx, r10
    rcx = v6002;

    // 0x1412f2f9c: add rdx, rcx
    rdx = t164;

    // 0x1412f2f9f: add rsi, rcx
    rsi = t165;

    // 0x1412f2fa2: neg rsi
    rsi = t166;

    // 0x1412f2fa5: imul rsi, r9
    rsi = t167;

    // 0x1412f2fa9: add rsi, rdx
    rsi = t168;

    // 0x1412f2fac: mov rax, rbx
    rax = v5587;

    // 0x1412f2faf: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4750;

    // 0x1412f2fb6: imul rax, r8
    rax = v6060;

    // 0x1412f2fc4: imul rcx, rax
    rcx = t169;

    // 0x1412f2fc8: add rcx, r8
    rcx = t170;

    // 0x1412f2fd5: imul rdx, r8
    rdx = t171;

    // 0x1412f2fe3: imul rbx, rax
    rbx = t172;

    // 0x1412f2fe7: add rdx, rbx
    rdx = t173;

    // 0x1412f2fea: imul rdx, r11
    rdx = t174;

    // 0x1412f2fee: add rcx, rdx
    rcx = t175;

    // 0x1412f2ff1: sub rbx, rdx
    rbx = t176;

    // 0x1412f2ff4: imul rbx, qword ptr [rbp - 0xc8]
    rbx = t177;

    // 0x1412f2ffc: add rbx, rcx
    rbx = t178;

    // 0x1412f3009: imul rax, qword ptr [rbp - 0x50]
    rax = t179;

    // 0x1412f3018: add rcx, rax
    rcx = t180;

    // 0x1412f301b: imul rcx, qword ptr [rbp - 0x38]
    rcx = t181;

    // 0x1412f3024: mov r15, qword ptr [rbp - 0x68]
    r15 = v2805;

    // 0x1412f3028: mov rax, r15
    rax = v6163;

    // 0x1412f3031: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4963;

    // 0x1412f3035: or rdi, rax
    rdi = v6174;

    // 0x1412f303d: mov rdx, r15
    rdx = v6163;

    // 0x1412f3043: mov rcx, r15
    rcx = v6163;

    // 0x1412f305f: mov rax, r12
    rax = v6225;

    // 0x1412f306d: mov r13, r9
    r13 = v6238;

    // 0x1412f3074: add r13, r8
    r13 = v6210;

    // 0x1412f3077: mov rdx, r13
    rdx = v6251;

    // 0x1412f307a: add r13, rax
    r13 = v6231;

    // 0x1412f3085: add rax, rax
    rax = v6271;

    // 0x1412f308e: add r14, r13
    r14 = v6286;

    // 0x1412f3091: mov r8, r14
    r8 = v6288;

    // 0x1412f3094: sub r14, rax
    r14 = v6288;

    // 0x1412f30c8: imul r10, rdi
    r10 = v6356;

    // 0x1412f30cc: mov rdx, r15
    rdx = v6163;

    // 0x1412f30cf: sub r10, r15
    r10 = v6358;

    // 0x1412f30d2: imul r10, qword ptr [rbp - 8]
    r10 = v6364;

    // 0x1412f30d7: lea r11, [r10 + r15]
    r11 = v6372;

    // 0x1412f30e7: add r11, rdi
    r11 = v6376;

    // 0x1412f3117: mov rcx, rax
    rcx = v6326;

    // 0x1412f3120: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6308;

    // 0x1412f314d: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x1412f3151: mov r13, qword ptr [rbp - 0x58]
    r13 = v5897;

    // 0x1412f3163: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6148;

    // 0x1412f319d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6386;

    // 0x1412f31a1: add rcx, r10
    rcx = v6372;

    // 0x1412f31a7: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5587;

    // 0x1412f31ab: imul rax, rdi
    rax = v6687;

    // 0x1412f31b8: mov r15, qword ptr [rbp - 0x70]
    r15 = v5793;

    // 0x1412f31bc: imul rsi, r15
    rsi = t182;

    // 0x1412f31c0: mov rax, qword ptr [rbp - 0xe0]
    rax = v3525;

    // 0x1412f31c7: sub rax, r11
    rax = t183;

    // 0x1412f31ca: add r11, rsi
    r11 = t184;

    // 0x1412f31cd: sub rax, rsi
    rax = t185;

    // 0x1412f31d0: add rcx, rsi
    rcx = t186;

    // 0x1412f31d3: mov r14, qword ptr [rbp - 0x88]
    r14 = v4603;

    // 0x1412f31da: imul rax, r14
    rax = v6749;

    // 0x1412f31de: add r11, rax
    r11 = t187;

    // 0x1412f31e1: add rcx, rax
    rcx = t188;

    // 0x1412f31e4: neg rcx
    rcx = t189;

    // 0x1412f31e7: mov r10, qword ptr [rbp - 0x90]
    r10 = v4562;

    // 0x1412f31ee: imul rcx, r10
    rcx = t190;

    // 0x1412f31f2: add rcx, r11
    rcx = t191;

    // 0x1412f31fd: mov rax, qword ptr [rbp - 0xd0]
    rax = v4672;

    // 0x1412f3216: mov r8, qword ptr [rbp - 8]
    r8 = v5392;

    // 0x1412f321a: imul rcx, r8
    rcx = v6833;

    // 0x1412f322f: mov r9, qword ptr [rbp - 0x18]
    r9 = v5435;

    // 0x1412f3237: sub rcx, rax
    rcx = v6837;

    // 0x1412f3247: imul rdx, rdi
    rdx = v6875;

    // 0x1412f324b: mov r11, rdi
    r11 = v6695;

    // 0x1412f324e: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5676;

    // 0x1412f3252: add rsi, rcx
    rsi = t192;

    // 0x1412f3255: sub rsi, rdx
    rsi = t193;

    // 0x1412f3258: mov rdi, rsi
    rdi = v6899;

    // 0x1412f3265: add rsi, rdi
    rsi = t194;

    // 0x1412f3268: add rcx, qword ptr [rbp - 0x10]
    rcx = t195;

    // 0x1412f326c: imul rsi, r15
    rsi = t196;

    // 0x1412f3270: sub rcx, rdx
    rcx = t197;

    // 0x1412f3273: sub rcx, rsi
    rcx = t198;

    // 0x1412f3280: add rdi, rcx
    rdi = t199;

    // 0x1412f328d: imul rcx, r8
    rcx = v6957;

    // 0x1412f3295: add rcx, rax
    rcx = v6963;

    // 0x1412f329b: add rcx, rsi
    rcx = t200;

    // 0x1412f32a8: add rax, rcx
    rax = t201;

    // 0x1412f32ab: imul rdi, r10
    rdi = t202;

    // 0x1412f32af: add rax, rdi
    rax = t203;

    // 0x1412f32d3: add rax, rcx
    rax = v7034;

    // 0x1412f32d6: imul rax, r8
    rax = v7036;

    // 0x1412f32da: mov rsi, r9
    rsi = v6859;

    // 0x1412f32dd: or rsi, r11
    rsi = v6887;

    // 0x1412f32f0: imul rdx, rsi
    rdx = v7067;

    // 0x1412f3304: imul rsi, r15
    rsi = t204;

    // 0x1412f3308: sub rcx, rsi
    rcx = t205;

    // 0x1412f3315: add rdi, rcx
    rdi = t206;

    // 0x1412f3318: imul rdi, r14
    rdi = v7111;

    // 0x1412f331c: sub rcx, rdi
    rcx = t207;

    // 0x1412f3329: add r8, rcx
    r8 = t208;

    // 0x1412f332c: imul r8, r10
    r8 = t209;

    // 0x1412f333a: add rax, rsi
    rax = t210;

    // 0x1412f333d: add rax, rdi
    rax = t211;

    // 0x1412f3340: add rax, r8
    rax = t212;

    // 0x1412f334d: add rcx, rax
    rcx = t213;

    // 0x1412f3350: add rcx, r13
    rcx = t214;

    // 0x1412f335a: pop rbp
    rbp = v2057;

    // 0x1403d2dd8: mov rsp, r12
    rsp = v6577;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6050;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6124;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6801;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6820;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d2de8: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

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
    *(uint8_t*)0x7fff001fee77 = t222;
    *(uint8_t*)0x7fff001fee76 = t223;
    *(uint8_t*)0x7fff001fee75 = t224;
    *(uint8_t*)0x7fff001fee74 = t225;
    *(uint8_t*)0x7fff001fee73 = t226;
    *(uint8_t*)0x7fff001fee72 = t227;
    *(uint8_t*)0x7fff001fee71 = t228;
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
    *(uint8_t*)0x7fff001fee97 = t229;
    *(uint8_t*)0x7fff001fee96 = t230;
    *(uint8_t*)0x7fff001fee95 = t231;
    *(uint8_t*)0x7fff001fee94 = t232;
    *(uint8_t*)0x7fff001fee93 = t233;
    *(uint8_t*)0x7fff001fee92 = t234;
    *(uint8_t*)0x7fff001fee91 = t235;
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
    *(uint8_t*)0x7fff001feecf = t236;
    *(uint8_t*)0x7fff001feece = t237;
    *(uint8_t*)0x7fff001feecd = t238;
    *(uint8_t*)0x7fff001feecc = t239;
    *(uint8_t*)0x7fff001feecb = t240;
    *(uint8_t*)0x7fff001feeca = t241;
    *(uint8_t*)0x7fff001feec9 = t242;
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
    *(uint8_t*)0x7fff001fee27 = t243;
    *(uint8_t*)0x7fff001fee26 = t244;
    *(uint8_t*)0x7fff001fee25 = t245;
    *(uint8_t*)0x7fff001fee24 = t246;
    *(uint8_t*)0x7fff001fee23 = t247;
    *(uint8_t*)0x7fff001fee22 = t248;
    *(uint8_t*)0x7fff001fee21 = t249;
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
    *(uint8_t*)0x7fff001fef67 = t271;
    *(uint8_t*)0x7fff001fef66 = t272;
    *(uint8_t*)0x7fff001fef65 = t273;
    *(uint8_t*)0x7fff001fef64 = t274;
    *(uint8_t*)0x7fff001fef63 = t275;
    *(uint8_t*)0x7fff001fef62 = t276;
    *(uint8_t*)0x7fff001fef61 = t277;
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
    *(uint8_t*)0x7fff001fefb7 = t292;
    *(uint8_t*)0x7fff001fefb6 = t293;
    *(uint8_t*)0x7fff001fefb5 = t294;
    *(uint8_t*)0x7fff001fefb4 = t295;
    *(uint8_t*)0x7fff001fefb3 = t296;
    *(uint8_t*)0x7fff001fefb2 = t297;
    *(uint8_t*)0x7fff001fefb1 = t298;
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

    // 0x1403a3bef: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1415c836b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1415c837c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1412f253e: push rbp
    *(uint8_t*)0x7fff001fee37 = t271;
    *(uint8_t*)0x7fff001fee36 = t272;
    *(uint8_t*)0x7fff001fee35 = t273;
    *(uint8_t*)0x7fff001fee34 = t274;
    *(uint8_t*)0x7fff001fee33 = t275;
    *(uint8_t*)0x7fff001fee32 = t276;
    *(uint8_t*)0x7fff001fee31 = t277;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1412f2551: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x1412f2577: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xdbd25eff19df0035;

    // 0x1412f2588: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xdbd25eff19df0036;

    // 0x1412f2593: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2837;

    // 0x1412f25a1: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t299;
    *(uint8_t*)0x7fff001fedd6 = t300;
    *(uint8_t*)0x7fff001fedd5 = t301;
    *(uint8_t*)0x7fff001fedd4 = t302;
    *(uint8_t*)0x7fff001fedd3 = t303;
    *(uint8_t*)0x7fff001fedd2 = t304;
    *(uint8_t*)0x7fff001fedd1 = t305;
    *(uint64_t*)0x7fff001fedd0 = v2852;

    // 0x1412f25a5: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t306;
    *(uint8_t*)0x7fff001fee06 = t307;
    *(uint8_t*)0x7fff001fee05 = t308;
    *(uint8_t*)0x7fff001fee04 = t309;
    *(uint8_t*)0x7fff001fee03 = t310;
    *(uint8_t*)0x7fff001fee02 = t311;
    *(uint8_t*)0x7fff001fee01 = t312;
    *(uint64_t*)0x7fff001fee00 = v2807;

    // 0x1412f25b0: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t313;
    *(uint8_t*)0x7fff001fedf6 = t314;
    *(uint8_t*)0x7fff001fedf5 = t315;
    *(uint8_t*)0x7fff001fedf4 = t316;
    *(uint8_t*)0x7fff001fedf3 = t317;
    *(uint8_t*)0x7fff001fedf2 = t318;
    *(uint8_t*)0x7fff001fedf1 = t319;
    *(uint64_t*)0x7fff001fedf0 = v2882;

    // 0x1412f25c0: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x1ef611933363b686;

    // 0x1412f25c9: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2916;

    // 0x1412f25dd: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2809;

    // 0x1412f25fd: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x1412f264b: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t320;
    *(uint8_t*)0x7fff001fee26 = t321;
    *(uint8_t*)0x7fff001fee25 = t322;
    *(uint8_t*)0x7fff001fee24 = t323;
    *(uint8_t*)0x7fff001fee23 = t324;
    *(uint8_t*)0x7fff001fee22 = t325;
    *(uint8_t*)0x7fff001fee21 = t326;
    *(uint64_t*)0x7fff001fee20 = v3054;

    // 0x1412f2666: mov r9d, esi
    *(bytes<0>*)<sym> = t327;

    // 0x1412f2669: and r9d, ebx
    *(bytes<0>*)<sym> = t328;

    // 0x1412f2678: lea r10d, [rax + rsi]
    *(bytes<0>*)<sym> = t327;

    // 0x1412f267c: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1412f2697: and r12d, ebx
    *(bytes<0>*)<sym> = t329;

    // 0x1412f269a: and r10d, ebx
    *(bytes<0>*)<sym> = t329;

    // 0x1412f26ab: lea ecx, [r14 + r15]
    *(bytes<0>*)<sym> = t330;

    // 0x1412f26af: and r15d, ebx
    *(bytes<0>*)<sym> = t331;

    // 0x1412f26b5: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412f26bf: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412f26cc: and r12d, ebx
    *(bytes<0>*)<sym> = t332;

    // 0x1412f26d7: and edx, ebx
    *(bytes<0>*)<sym> = t332;

    // 0x1412f26fa: cmp r15d, r12d
    *(bytes<0>*)<sym> = t333;

    // 0x1412f2705: test r14d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412f2713: or edi, ebx
    *(bytes<0>*)<sym> = t334;

    // 0x1412f2717: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412f2725: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412f2736: add esi, r10d
    *(bytes<0>*)<sym> = t335;

    // 0x1412f2739: add esi, edi
    *(bytes<0>*)<sym> = t336;

    // 0x1412f2751: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t337;
    *(uint8_t*)0x7fff001fed56 = t338;
    *(uint8_t*)0x7fff001fed55 = t339;
    *(uint8_t*)0x7fff001fed54 = t340;
    *(uint8_t*)0x7fff001fed53 = t341;
    *(uint8_t*)0x7fff001fed52 = t342;
    *(uint8_t*)0x7fff001fed51 = t343;
    *(uint64_t*)0x7fff001fed50 = v3525;

    // 0x1412f277d: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t344;
    *(uint8_t*)0x7fff001fedee = t345;
    *(uint8_t*)0x7fff001feded = t346;
    *(uint8_t*)0x7fff001fedec = t347;
    *(uint8_t*)0x7fff001fedeb = t348;
    *(uint8_t*)0x7fff001fedea = t349;
    *(uint8_t*)0x7fff001fede9 = t350;
    *(uint64_t*)0x7fff001fede8 = v3575;

    // 0x1412f2791: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xb218fd25279f82f3;

    // 0x1412f2797: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3613;

    // 0x1412f288a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x161bc72a74d46740;

    // 0x1412f2897: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3903;

    // 0x1412f2913: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t351;
    *(uint8_t*)0x7fff001fedde = t352;
    *(uint8_t*)0x7fff001feddd = t353;
    *(uint8_t*)0x7fff001feddc = t354;
    *(uint8_t*)0x7fff001feddb = t355;
    *(uint8_t*)0x7fff001fedda = t356;
    *(uint8_t*)0x7fff001fedd9 = t357;
    *(uint64_t*)0x7fff001fedd8 = v4045;

    // 0x1412f294d: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t358;
    *(uint8_t*)0x7fff001fed96 = t359;
    *(uint8_t*)0x7fff001fed95 = t360;
    *(uint8_t*)0x7fff001fed94 = t361;
    *(uint8_t*)0x7fff001fed93 = t362;
    *(uint8_t*)0x7fff001fed92 = t363;
    *(uint8_t*)0x7fff001fed91 = t364;
    *(uint64_t*)0x7fff001fed90 = v4034;

    // 0x1412f2963: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t365;
    *(uint8_t*)0x7fff001fed76 = t366;
    *(uint8_t*)0x7fff001fed75 = t367;
    *(uint8_t*)0x7fff001fed74 = t368;
    *(uint8_t*)0x7fff001fed73 = t369;
    *(uint8_t*)0x7fff001fed72 = t370;
    *(uint8_t*)0x7fff001fed71 = t371;
    *(uint64_t*)0x7fff001fed70 = v4145;

    // 0x1412f29ab: cmp r10, rcx
    *(bytes<0>*)<sym> = t372;

    // 0x1412f29b2: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v4247;

    // 0x1412f2a51: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t373;
    *(uint8_t*)0x7fff001fed9e = t374;
    *(uint8_t*)0x7fff001fed9d = t375;
    *(uint8_t*)0x7fff001fed9c = t376;
    *(uint8_t*)0x7fff001fed9b = t377;
    *(uint8_t*)0x7fff001fed9a = t378;
    *(uint8_t*)0x7fff001fed99 = t379;
    *(uint64_t*)0x7fff001fed98 = v4349;

    // 0x1412f2ab0: cmp r13, rcx
    *(bytes<0>*)<sym> = t380;

    // 0x1412f2abd: movzx ecx, r8b
    *(bytes<0>*)<sym> = t381;
    *(bytes<0>*)<sym> = t382;

    // 0x1412f2ac1: and r10d, ecx
    *(bytes<0>*)<sym> = t383;

    // 0x1412f2ac4: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t384;
    *(uint8_t*)0x7fff001feda6 = t385;
    *(uint8_t*)0x7fff001feda5 = t386;
    *(uint8_t*)0x7fff001feda4 = t387;
    *(uint8_t*)0x7fff001feda3 = t388;
    *(uint8_t*)0x7fff001feda2 = t389;
    *(uint8_t*)0x7fff001feda1 = t390;
    *(uint64_t*)0x7fff001feda0 = v4562;

    // 0x1412f2ade: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4603;

    // 0x1412f2aeb: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t391;
    *(uint8_t*)0x7fff001fed6e = t392;
    *(uint8_t*)0x7fff001fed6d = t393;
    *(uint8_t*)0x7fff001fed6c = t394;
    *(uint8_t*)0x7fff001fed6b = t395;
    *(uint8_t*)0x7fff001fed6a = t396;
    *(uint8_t*)0x7fff001fed69 = t397;
    *(uint64_t*)0x7fff001fed68 = v4618;

    // 0x1412f2af5: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t398;
    *(uint8_t*)0x7fff001fede6 = t399;
    *(uint8_t*)0x7fff001fede5 = t400;
    *(uint8_t*)0x7fff001fede4 = t401;
    *(uint8_t*)0x7fff001fede3 = t402;
    *(uint8_t*)0x7fff001fede2 = t403;
    *(uint8_t*)0x7fff001fede1 = t404;
    *(uint64_t*)0x7fff001fede0 = v4636;

    // 0x1412f2b20: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t405;
    *(uint8_t*)0x7fff001fed66 = t406;
    *(uint8_t*)0x7fff001fed65 = t407;
    *(uint8_t*)0x7fff001fed64 = t408;
    *(uint8_t*)0x7fff001fed63 = t409;
    *(uint8_t*)0x7fff001fed62 = t410;
    *(uint8_t*)0x7fff001fed61 = t411;
    *(uint64_t*)0x7fff001fed60 = v4672;

    // 0x1412f2b3d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v4693;

    // 0x1412f2b52: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x79;
    *(uint8_t*)0x7fff001fedf6 = 0xd4;
    *(uint8_t*)0x7fff001fedf5 = 0x98;
    *(uint8_t*)0x7fff001fedf4 = 0xfb;
    *(uint8_t*)0x7fff001fedf3 = 0x3b;
    *(uint8_t*)0x7fff001fedf2 = 0xd2;
    *(uint8_t*)0x7fff001fedf1 = 0xc4;
    *(uint64_t*)0x7fff001fedf0 = v4724;

    // 0x1412f2b5a: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t412;
    *(uint8_t*)0x7fff001fed86 = t413;
    *(uint8_t*)0x7fff001fed85 = t414;
    *(uint8_t*)0x7fff001fed84 = t415;
    *(uint8_t*)0x7fff001fed83 = t416;
    *(uint8_t*)0x7fff001fed82 = t417;
    *(uint8_t*)0x7fff001fed81 = t418;
    *(uint64_t*)0x7fff001fed80 = v4737;

    // 0x1412f2b65: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t419;
    *(uint8_t*)0x7fff001fed7e = t420;
    *(uint8_t*)0x7fff001fed7d = t421;
    *(uint8_t*)0x7fff001fed7c = t422;
    *(uint8_t*)0x7fff001fed7b = t423;
    *(uint8_t*)0x7fff001fed7a = t424;
    *(uint8_t*)0x7fff001fed79 = t425;
    *(uint64_t*)0x7fff001fed78 = v4750;

    // 0x1412f2b78: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = t426;
    *(uint8_t*)0x7fff001ff00e = t427;
    *(uint8_t*)0x7fff001ff00d = t428;
    *(uint8_t*)0x7fff001ff00c = t429;
    *(uint8_t*)0x7fff001ff00b = t430;
    *(uint8_t*)0x7fff001ff00a = t431;
    *(uint8_t*)0x7fff001ff009 = t432;
    *(uint64_t*)0x7fff001ff008 = v4767;

    // 0x1412f2bd2: cmp r9, r8
    *(bytes<0>*)<sym> = 0xb218fd25279f82f4;

    // 0x1412f2be5: mov word ptr [r8 + rcx], dx
    *(uint16_t*)0x7fff001fed48 = 0x4448;

    // 0x1412f2c29: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412f2c2f: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4963;

    // 0x1412f2c47: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x1;
    *(uint32_t*)0x7fff001fed48 = 0x1;

    // 0x1412f2da6: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5392;

    // 0x1412f2dcc: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5435;

    // 0x1412f2dfc: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x3;
    *(uint8_t*)0x7fff001fedd6 = 0x35;
    *(uint8_t*)0x7fff001fedd5 = 0x93;
    *(uint8_t*)0x7fff001fedd4 = 0xf0;
    *(uint8_t*)0x7fff001fedd3 = 0x7f;
    *(uint8_t*)0x7fff001fedd2 = 0x64;
    *(uint8_t*)0x7fff001fedd1 = 0x2e;
    *(uint64_t*)0x7fff001fedd0 = v5504;

    // 0x1412f2e7e: movzx eax, al
    *(bytes<0>*)<sym> = t433;
    *(bytes<0>*)<sym> = t434;

    // 0x1412f2e85: and r10d, eax
    *(bytes<0>*)<sym> = t435;

    // 0x1412f2e96: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t436;
    *(uint8_t*)0x7fff001fee0e = t437;
    *(uint8_t*)0x7fff001fee0d = t438;
    *(uint8_t*)0x7fff001fee0c = t439;
    *(uint8_t*)0x7fff001fee0b = t440;
    *(uint8_t*)0x7fff001fee0a = t441;
    *(uint8_t*)0x7fff001fee09 = t442;
    *(uint64_t*)0x7fff001fee08 = v5676;

    // 0x1412f2ee0: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t443;
    *(uint8_t*)0x7fff001fee26 = t444;
    *(uint8_t*)0x7fff001fee25 = t445;
    *(uint8_t*)0x7fff001fee24 = t446;
    *(uint8_t*)0x7fff001fee23 = t447;
    *(uint8_t*)0x7fff001fee22 = t448;
    *(uint8_t*)0x7fff001fee21 = t449;
    *(uint64_t*)0x7fff001fee20 = v5771;

    // 0x1412f2f48: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t450;
    *(uint8_t*)0x7fff001fedde = t451;
    *(uint8_t*)0x7fff001feddd = t452;
    *(uint8_t*)0x7fff001feddc = t453;
    *(uint8_t*)0x7fff001feddb = t454;
    *(uint8_t*)0x7fff001fedda = t455;
    *(uint8_t*)0x7fff001fedd9 = t456;
    *(uint64_t*)0x7fff001fedd8 = v5897;

    // 0x1412f2f72: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5587;

    // 0x1412f2f80: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t457;
    *(uint8_t*)0x7fff001fedc6 = t458;
    *(uint8_t*)0x7fff001fedc5 = t459;
    *(uint8_t*)0x7fff001fedc4 = t460;
    *(uint8_t*)0x7fff001fedc3 = t461;
    *(uint8_t*)0x7fff001fedc2 = t462;
    *(uint8_t*)0x7fff001fedc1 = t463;
    *(uint64_t*)0x7fff001fedc0 = v5793;

    // 0x1412f3020: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t464;
    *(uint8_t*)0x7fff001fedfe = t465;
    *(uint8_t*)0x7fff001fedfd = t466;
    *(uint8_t*)0x7fff001fedfc = t467;
    *(uint8_t*)0x7fff001fedfb = t468;
    *(uint8_t*)0x7fff001fedfa = t469;
    *(uint8_t*)0x7fff001fedf9 = t470;
    *(uint64_t*)0x7fff001fedf8 = v6148;

    // 0x1412f3054: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6210;

    // 0x1412f30a4: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6308;

    // 0x1412f30e3: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6386;

    // 0x1412f30ed: cmp r14, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412f3124: cmp qword ptr [rbp - 0x30], rdx
    *(bytes<0>*)<sym> = v6210;

    // 0x1412f312c: cmp rax, rdx
    *(bytes<0>*)<sym> = v6326;

    // 0x1412f314a: cmp r8, r13
    *(bytes<0>*)<sym> = v6342;

    // 0x1412f3155: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t471;
    *(uint8_t*)0x7fff001fee46 = t472;
    *(uint8_t*)0x7fff001fee45 = t473;
    *(uint8_t*)0x7fff001fee44 = t474;
    *(uint8_t*)0x7fff001fee43 = t475;
    *(uint8_t*)0x7fff001fee42 = t476;
    *(uint8_t*)0x7fff001fee41 = t477;
    *(uint64_t*)0x7fff001fee40 = v6579;

    // 0x1412f3159: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t478;
    *(uint8_t*)0x7fff001fee4e = t479;
    *(uint8_t*)0x7fff001fee4d = t480;
    *(uint8_t*)0x7fff001fee4c = t481;
    *(uint8_t*)0x7fff001fee4b = t482;
    *(uint8_t*)0x7fff001fee4a = t483;
    *(uint8_t*)0x7fff001fee49 = t484;
    *(uint64_t*)0x7fff001fee48 = v6050;

    // 0x1412f315e: mov qword ptr [r12 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t485;
    *(uint8_t*)0x7fff001fee76 = t486;
    *(uint8_t*)0x7fff001fee75 = t487;
    *(uint8_t*)0x7fff001fee74 = t488;
    *(uint8_t*)0x7fff001fee73 = t489;
    *(uint8_t*)0x7fff001fee72 = t490;
    *(uint8_t*)0x7fff001fee71 = t491;
    *(uint64_t*)0x7fff001fee70 = v6124;

    // 0x1412f3167: mov qword ptr [r12 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t492;
    *(uint8_t*)0x7fff001feeee = t493;
    *(uint8_t*)0x7fff001feeed = t494;
    *(uint8_t*)0x7fff001feeec = t495;
    *(uint8_t*)0x7fff001feeeb = t496;
    *(uint8_t*)0x7fff001feeea = t497;
    *(uint8_t*)0x7fff001feee9 = t498;
    *(uint64_t*)0x7fff001feee8 = v6614;

    // 0x1412f31f5: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t499;
    *(uint8_t*)0x7fff001fef36 = t500;
    *(uint8_t*)0x7fff001fef35 = t501;
    *(uint8_t*)0x7fff001fef34 = t502;
    *(uint8_t*)0x7fff001fef33 = t503;
    *(uint8_t*)0x7fff001fef32 = t504;
    *(uint8_t*)0x7fff001fef31 = t505;
    *(uint64_t*)0x7fff001fef30 = v6801;

    // 0x1412f3204: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t506;
    *(uint8_t*)0x7fff001fefb6 = t507;
    *(uint8_t*)0x7fff001fefb5 = t508;
    *(uint8_t*)0x7fff001fefb4 = t509;
    *(uint8_t*)0x7fff001fefb3 = t510;
    *(uint8_t*)0x7fff001fefb2 = t511;
    *(uint8_t*)0x7fff001fefb1 = t512;
    *(uint64_t*)0x7fff001fefb0 = v6820;

    // 0x1412f32b2: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t513;
    *(uint8_t*)0x7fff001fefde = t514;
    *(uint8_t*)0x7fff001fefdd = t515;
    *(uint8_t*)0x7fff001fefdc = t516;
    *(uint8_t*)0x7fff001fefdb = t517;
    *(uint8_t*)0x7fff001fefda = t518;
    *(uint8_t*)0x7fff001fefd9 = t519;
    *(uint64_t*)0x7fff001fefd8 = v7009;

    // 0x1403d2ddb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x2d;
    *(uint64_t*)0x7fff001fee38 = 0x1403d2de0;

    // 0x1403d2de8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x2d;
    *(uint64_t*)0x7fff001feff8 = 0x1403d2dec;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;
```
