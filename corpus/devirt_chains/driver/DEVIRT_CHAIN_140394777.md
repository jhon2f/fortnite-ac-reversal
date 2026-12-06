# Devirtualized pseudocode — chain driver_140394777

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140394777` |
| seed | `0x103c1fe24c4f600c` |
| insns_emulated | `3729` |
| expected_insns | `1249` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xdb62b4cd9a12014e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1192 |
| raw mem_writes | 6212 |
| stmts after lifting | 2706 |
| constant-only writes before fold | 1347 |
| constant-only writes after fold  | 1347 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 694 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0xe6d82a90af658740
   rcx = 0xbd7dbedfba12b573
   rdx = 0xdb62b4cd9a11eea0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xdb62b4cd9a120150
```

## CSE common sub-expressions

```
    t1 = (v3154 * v3139)
    t2 = (v3162 & v3160)
    t3 = (v3182 & v3160)
    t4 = (v3213 >> 0x28)
    t5 = zext<?>(v3244)
    t6 = (v3270 + 0x8)
    t7 = (v3272 & v3160)
    t8 = zext<?>(v3295)
    t9 = (v3296 << 0x28)
   t10 = (v3304 | v3280)
   t11 = (v3318 - v3311)
   t12 = concat(extract<63:8>(v3156), 0x0)
   t13 = zext<?>(v3923)
   t14 = (v3934 & v3936)
   t15 = concat(0x0, (((~(v3954) & ~(v3958)) == 1) ? 0x1 : 0x0))
   t16 = (v3962 + 0x8)
   t17 = (v3964 & v3936)
   t18 = zext<?>(v3987)
   t19 = (v3988 << 0x28)
   t20 = (v3996 | v3972)
   t21 = (v4025 * v2805)
   t22 = zext<?>(v4042)
   t23 = concat(extract<63:8>(v4043), 0x0)
   t24 = zext<?>(v4052)
   t25 = zext<?>(v4057)
   t26 = concat(extract<63:8>(v4053), (extract<7:0>((v3332 + v4027)) - extract<7:0>((v4045 + v4045))))
   t27 = (v4068 - v4010)
   t28 = zext<?>(v4095)
   t29 = concat(extract<63:8>(v4096), (extract<7:0>(v4027) & 0x1f))
   t30 = concat(extract<63:8>(v4055), (extract<7:0>((v3332 + v4027)) & 0x1f))
   t31 = zext<?>(v4119)
   t32 = concat(extract<63:8>(v4120), (extract<7:0>(v4027) >> 0x5))
   t33 = concat(extract<63:8>(v4120), ((extract<7:0>(v4027) >> 0x5) + zext<?>(v4138)))
   t34 = concat(extract<63:8>(v4053), ((extract<7:0>((v3332 + v4027)) - extract<7:0>((v4045 + v4045))) & 0x1f))
   t35 = concat(extract<63:8>(v4120), (((extract<7:0>(v4027) >> 0x5) + zext<?>(v4138)) - zext<?>(v4161)))
   t36 = concat(extract<63:8>(v4120), ((((extract<7:0>(v4027) >> 0x5) + zext<?>(v4138)) - zext<?>(v4161)) << 0x5))
   t37 = concat(extract<63:8>(v4120), (((((extract<7:0>(v4027) >> 0x5) + zext<?>(v4138)) - zext<?>(v4161)) << 0x5) | ((extract<7:0>((v3332 + v4027)) - extract<7:0>((v4045 + v4045))) & 0x1f)))
   t38 = (v4234 ^ v4232)
   t39 = (v4236 * v4232)
   t40 = (v4247 >> 0x3c)
   t41 = (v4256 >> 0x20)
   t42 = (v4258 >> (zext<64>(extract<7:0>(v4249)) & 0x3f))
   t43 = (v4265 ^ v4243)
   t44 = (v4281 ^ v4279)
   t45 = (v4283 * v4279)
   t46 = (v4294 >> 0x3c)
   t47 = (v4303 >> 0x20)
   t48 = (v4305 >> (zext<64>(extract<7:0>(v4296)) & 0x3f))
   t49 = (v4272 * v4232)
   t50 = (v4312 ^ v4290)
   t51 = (v4323 * v4279)
   t52 = (v4319 ^ v4330)
   t53 = (v4341 ^ v4334)
   t54 = concat(0x0, ((v4355 == 0) ? 0x1 : 0x0))
   t55 = (v4372 ^ v4370)
   t56 = (v4374 * v4370)
   t57 = (v4385 >> 0x3c)
   t58 = (v4394 >> 0x20)
   t59 = (v4396 >> (zext<64>(extract<7:0>(v4387)) & 0x3f))
   t60 = (v4403 ^ v4381)
   t61 = (v4410 * v4370)
   t62 = (v4417 ^ v4330)
   t63 = (v4428 ^ v4421)
   t64 = concat(0x0, ((v4442 == 0) ? 0x1 : 0x0))
   t65 = (v4437 | v4350)
   t66 = concat(0x0, ((v4469 == 1) ? 0x1 : 0x0))
   t67 = (v4475 ^ v4473)
   t68 = (v4477 * v4473)
   t69 = (v4488 >> 0x3c)
   t70 = (v4497 >> 0x20)
   t71 = (v4499 >> (zext<64>(extract<7:0>(v4490)) & 0x3f))
   t72 = (v4506 ^ v4484)
   t73 = (v4513 * v4473)
   t74 = (v4520 ^ v4330)
   t75 = concat(0x0, ((v4546 == 0) ? 0x1 : 0x0))
   t76 = concat(0x0, ((v4546 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v4565)
   t78 = (v4224 * v4566)
   t79 = (v4589 - v4573)
   t80 = (v4573 + v3581)
   t81 = (v4725 * v4577)
   t82 = (v4764 - v4760)
   t83 = (v4823 * v4577)
   t84 = (v4835 - v4831)
   t85 = (v4752 * v4577)
   t86 = (v4591 - v4860)
   t87 = (v4774 + v3581)
   t88 = (v4831 + v3581)
   t89 = (v4860 + v3581)
   t90 = (v5001 * v4864)
   t91 = (v5019 + v5011)
   t92 = (v5054 - v5062)
   t93 = (v5085 + v5077)
   t94 = (v5232 ^ v5228)
   t95 = (v5234 * v5228)
   t96 = (v5245 >> 0x3c)
   t97 = (v5254 >> 0x20)
   t98 = (v5256 >> (zext<64>(extract<7:0>(v5247)) & 0x3f))
   t99 = (v5263 ^ v5241)
  t100 = (v5290 * v5228)
  t101 = (v5303 ^ v5301)
  t102 = (v5305 * v5301)
  t103 = (v5316 >> 0x3c)
  t104 = (v5325 >> 0x20)
  t105 = (v5327 >> (zext<64>(extract<7:0>(v5318)) & 0x3f))
  t106 = (v5334 ^ v5312)
  t107 = (v5341 * v5301)
  t108 = (v5297 ^ v5348)
  t109 = (v5359 ^ v5352)
  t110 = (v5370 ^ v5368)
  t111 = (v5374 * v5368)
  t112 = (v5385 >> 0x3c)
  t113 = (v5394 >> 0x20)
  t114 = (v5396 >> (zext<64>(extract<7:0>(v5387)) & 0x3f))
  t115 = (v5403 ^ v5381)
  t116 = (v5410 * v5368)
  t117 = (v5417 ^ v5348)
  t118 = (v5428 ^ v5421)
  t119 = (v5430 | v5361)
  t120 = concat(0x0, ((v5478 == 1) ? 0x1 : 0x0))
  t121 = (v5484 ^ v5482)
  t122 = (v5486 * v5482)
  t123 = (v5497 >> 0x3c)
  t124 = (v5506 >> 0x20)
  t125 = (v5508 >> (zext<64>(extract<7:0>(v5499)) & 0x3f))
  t126 = (v5515 ^ v5493)
  t127 = (v5522 * v5482)
  t128 = (v5529 ^ v5348)
  t129 = concat(0x0, ((v5555 == 1) ? 0x1 : 0x0))
  t130 = (v5563 ^ v5561)
  t131 = (v5565 * v5561)
  t132 = (v5576 >> 0x3c)
  t133 = (v5585 >> 0x20)
  t134 = (v5587 >> (zext<64>(extract<7:0>(v5578)) & 0x3f))
  t135 = zext<?>(v5601)
  t136 = (v5594 ^ v5572)
  t137 = (v5622 * v5561)
  t138 = (v5629 ^ v5348)
  t139 = (v5651 - v5462)
  t140 = (v5661 + v5653)
  t141 = (v5663 * v5609)
  t142 = (v5713 + v5462)
  t143 = (v5809 - v5717)
  t144 = concat(extract<63:8>(v5609), (((((extract<7:0>(v4027) >> 0x5) + zext<?>(v4138)) - zext<?>(v4161)) << 0x5) | ((extract<7:0>((v3332 + v4027)) - extract<7:0>((v4045 + v4045))) & 0x1f)))
  t145 = (v6128 - v5717)
  t146 = (v6130 - v5823)
  t147 = (v6148 + v6140)
  t148 = (v6160 ^ v6158)
  t149 = (v6162 * v6158)
  t150 = (v6173 >> 0x3c)
  t151 = (v6182 >> 0x20)
  t152 = (v6184 >> (zext<64>(extract<7:0>(v6175)) & 0x3f))
  t153 = zext<?>(v6200)
  t154 = (v6191 ^ v6169)
  t155 = (v6219 * v6158)
  t156 = (v6226 ^ v4330)
  t157 = (v6252 - v5717)
  t158 = (v6254 - v6138)
  t159 = (v6289 + v6281)
  t160 = (v6291 * v6201)
  t161 = (v6303 + v5717)
  t162 = (v6316 + v6299)
  t163 = (v6368 - v6318)
  t164 = (v6844 - v5717)
  t165 = (v6846 - v6138)
  t166 = (v6862 - v6299)
  t167 = (v6870 - v6464)
  t168 = (v6886 + v6878)
  t169 = (v5717 + v2792)
  t170 = (v6896 + v6303)
  t171 = (v6904 + v6299)
  t172 = (v6912 + v6464)
  t173 = zext<?>(v6970)
  t174 = (v6978 * v6971)
  t175 = (v6980 - v6984)
  t176 = (v6996 + v6984)
  t177 = (v6984 * v7002)
  t178 = (v7004 - v6996)
  t179 = (v7018 - v7000)
  t180 = (v7052 + v7044)
  t181 = (v7066 & v7062)
  t182 = (v7068 + v7068)
  t183 = (v7062 + v7064)
  t184 = (v7083 - v7075)
  t185 = (v7103 & v7101)
  t186 = (v7091 & v7101)
  t187 = (v7093 & v7101)
  t188 = (v7054 * v6201)
  t189 = (v7130 >> 0x27)
  t190 = (v7064 >> 0x26)
  t191 = zext<?>(v7146)
  t192 = concat(0x0, (((~(v7163) & ~(v7167)) == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v7171)
  t194 = (v7189 + v7187)
  t195 = zext<?>(v7193)
  t196 = zext<?>(v7217)
  t197 = zext<?>(v7226)
  t198 = (v7227 << 0x27)
  t199 = (v7235 | v7119)
  t200 = (v7249 * v7242)
  t201 = (v7242 - v7036)
  t202 = (v7251 - v7036)
  t203 = (v7036 + v7126)
  t204 = (v7255 - v7126)
  t205 = (v7263 - v7126)
  t206 = (v7271 + v7297)
  t207 = (v7287 - v7297)
  t208 = (v7329 + v6941)
  t209 = (v7331 + 0x1a1c9)
  t210 = (v7382 * v7384)
  t211 = (v7398 * v7394)
  t212 = (v7400 + v7386)
  t213 = (v7412 * v7394)
  t214 = (v7418 * v7384)
  t215 = (v7420 + v7414)
  t216 = (v7424 * v5602)
  t217 = (v7404 + v7432)
  t218 = (v7414 - v7432)
  t219 = (v7461 * v7384)
  t220 = (v7463 + v7444)
  t221 = (v7459 * v7384)
  t222 = (v7479 + v7444)
  t223 = (v7483 - v7475)
  t224 = (v7499 + v7491)
  t225 = (v7501 * v7509)
  t226 = (v7475 + v7511)
  t227 = (v7436 + v7515)
  t228 = (v7467 - v7515)
  t229 = (v7533 * v7384)
  t230 = (v7535 + v7444)
  t231 = (v7539 - v7475)
  t232 = (v7547 - v7511)
  t233 = (v7517 + v7563)
  t234 = (v7555 - v7563)
  t235 = (v7666 | v7675)
  t236 = (v7691 | v7698)
  t237 = (v7746 * v7739)
  t238 = (v7752 + v7748)
  t239 = (v7754 * v3022)
  t240 = (v7789 * v7785)
  t241 = (v7795 * v7785)
  t242 = (v7791 + v7783)
  t243 = (v7809 * v7783)
  t244 = (v7811 + v7797)
  t245 = (v7815 * v7698)
  t246 = (v7801 + v7823)
  t247 = (v7797 - v7823)
  t248 = (v7843 * v7783)
  t249 = (v7845 + v7835)
  t250 = (v7835 * v7682)
  t251 = (v7827 + v7857)
  t252 = (v7849 - v7857)
  t253 = (v8273 | v4444)
  t254 = (v8320 | v8275)
  t255 = (v8327 | v4357)
  t256 = (v8334 * v8246)
  t257 = extract<127:64>((zext<?>(v8334) * 0xbb2610bc2e640f7c))
  t258 = (v8345 + v4666)
  t259 = ((v8350 + v4685) + zext<?>(v8360))
  t260 = (v8425 * v8427)
  t261 = (v8416 * v8427)
  t262 = (v8439 * v8437)
  t263 = (v8441 + v8429)
  t264 = (v8433 * v8423)
  t265 = (v8457 * v8437)
  t266 = (v8463 + v8459)
  t267 = (v8465 + v8453)
  t268 = (v8445 + v8483)
  t269 = (v8453 - v8483)
  t270 = (v8503 * v8427)
  t271 = (v8509 * v8427)
  t272 = (v8505 + v8495)
  t273 = (v8516 + v8495)
  t274 = (v8522 + v8537)
  t275 = (v8567 + v8559)
  t276 = (v8577 * v8579)
  t277 = (v8579 + v8537)
  t278 = (v8581 + v8537)
  t279 = (v8569 * v8625)
  t280 = (v8601 + v8627)
  t281 = (v8609 - v8627)
  t282 = (v8617 - v8627)
  t283 = (v8631 + v8655)
  t284 = (v8647 - v8655)
  t285 = (v8716 - v8712)
  t286 = (v8726 + v8718)
  t287 = (v8728 * v7698)
  t288 = (v8736 + v8712)
  t289 = (v8748 - v8740)
  t290 = (v8762 - v8740)
  t291 = (v8764 - v8758)
  t292 = (v8780 + v8772)
  t293 = (v8794 - v8740)
  t294 = (v8796 - v8758)
  t295 = (v8820 + v8812)
  t296 = (v8822 * v8625)
  t297 = (v8834 - v8740)
  t298 = (v8836 - v8758)
  t299 = (v8852 - v8830)
  t300 = (v8870 + v8868)
  t301 = (v8740 + v2792)
  t302 = (v8880 + v8758)
  t303 = (v8896 + v8830)
  t304 = (v8912 + v8904)
  t305 = (v8959 * v7698)
  t306 = (v8953 - v8967)
  t307 = (v8979 + v8971)
  t308 = (v8971 - v8989)
  t309 = (v9003 + v8993)
  t310 = (v9025 + v9017)
  t311 = (v9027 * v8625)
  t312 = (v9017 - v9035)
  t313 = (v9047 + v9039)
  t314 = (v9039 - v9057)
  t315 = (v9069 + v9061)
  t316 = (v9083 + v8967)
  t317 = (v9091 + v9001)
  t318 = (v9107 + v9035)
  t319 = (v9115 + v9057)
  t320 = (v9139 + v9131)
  t321 = (v9141 + v7339)
  t322 = zext<?>(v9239)
  t323 = (v9300 * v9298)
  t324 = (v9306 >> 0x20)
  t325 = (v9315 >> 0x3c)
  t326 = (v9308 >> (zext<64>(extract<7:0>(v9317)) & 0x3f))
  t327 = (v9324 ^ v9302)
  t328 = (v9331 * v9298)
  t329 = (v9338 ^ v9296)
  t330 = concat(extract<63:8>(v9235), 0x0)
  t331 = (v9353 * v9342)
  t332 = (v9359 ^ v9296)
  t333 = (v9361 ^ v9355)
  t334 = (v9375 * v9342)
  t335 = (v9381 - v9377)
  t336 = extract<63:56>(v2048)
  t337 = extract<55:48>(v2048)
  t338 = extract<47:40>(v2048)
  t339 = extract<39:32>(v2048)
  t340 = extract<31:24>(v2048)
  t341 = extract<23:16>(v2048)
  t342 = extract<15:8>(v2048)
  t343 = extract<63:56>(v2050)
  t344 = extract<55:48>(v2050)
  t345 = extract<47:40>(v2050)
  t346 = extract<39:32>(v2050)
  t347 = extract<31:24>(v2050)
  t348 = extract<23:16>(v2050)
  t349 = extract<15:8>(v2050)
  t350 = extract<63:56>(v2054)
  t351 = extract<55:48>(v2054)
  t352 = extract<47:40>(v2054)
  t353 = extract<39:32>(v2054)
  t354 = extract<31:24>(v2054)
  t355 = extract<23:16>(v2054)
  t356 = extract<15:8>(v2054)
  t357 = extract<63:56>(v2058)
  t358 = extract<55:48>(v2058)
  t359 = extract<47:40>(v2058)
  t360 = extract<39:32>(v2058)
  t361 = extract<31:24>(v2058)
  t362 = extract<23:16>(v2058)
  t363 = extract<15:8>(v2058)
  t364 = extract<63:56>(v2056)
  t365 = extract<55:48>(v2056)
  t366 = extract<47:40>(v2056)
  t367 = extract<39:32>(v2056)
  t368 = extract<31:24>(v2056)
  t369 = extract<23:16>(v2056)
  t370 = extract<15:8>(v2056)
  t371 = extract<63:56>(v2051)
  t372 = extract<55:48>(v2051)
  t373 = extract<47:40>(v2051)
  t374 = extract<39:32>(v2051)
  t375 = extract<31:24>(v2051)
  t376 = extract<23:16>(v2051)
  t377 = extract<15:8>(v2051)
  t378 = extract<63:56>(v2053)
  t379 = extract<55:48>(v2053)
  t380 = extract<47:40>(v2053)
  t381 = extract<39:32>(v2053)
  t382 = extract<31:24>(v2053)
  t383 = extract<23:16>(v2053)
  t384 = extract<15:8>(v2053)
  t385 = extract<63:56>(v2055)
  t386 = extract<55:48>(v2055)
  t387 = extract<47:40>(v2055)
  t388 = extract<39:32>(v2055)
  t389 = extract<31:24>(v2055)
  t390 = extract<23:16>(v2055)
  t391 = extract<15:8>(v2055)
  t392 = extract<63:56>(v2057)
  t393 = extract<55:48>(v2057)
  t394 = extract<47:40>(v2057)
  t395 = extract<39:32>(v2057)
  t396 = extract<31:24>(v2057)
  t397 = extract<23:16>(v2057)
  t398 = extract<15:8>(v2057)
  t399 = extract<63:56>(v2403)
  t400 = extract<55:48>(v2403)
  t401 = extract<47:40>(v2403)
  t402 = extract<39:32>(v2403)
  t403 = extract<31:24>(v2403)
  t404 = extract<23:16>(v2403)
  t405 = extract<15:8>(v2403)
  t406 = extract<63:56>(v2059)
  t407 = extract<55:48>(v2059)
  t408 = extract<47:40>(v2059)
  t409 = extract<39:32>(v2059)
  t410 = extract<31:24>(v2059)
  t411 = extract<23:16>(v2059)
  t412 = extract<15:8>(v2059)
  t413 = extract<63:56>(v2049)
  t414 = extract<55:48>(v2049)
  t415 = extract<47:40>(v2049)
  t416 = extract<39:32>(v2049)
  t417 = extract<31:24>(v2049)
  t418 = extract<23:16>(v2049)
  t419 = extract<15:8>(v2049)
  t420 = extract<63:56>(v2805)
  t421 = extract<55:48>(v2805)
  t422 = extract<47:40>(v2805)
  t423 = extract<39:32>(v2805)
  t424 = extract<31:24>(v2805)
  t425 = extract<23:16>(v2805)
  t426 = extract<15:8>(v2805)
  t427 = extract<63:56>(v2996)
  t428 = extract<55:48>(v2996)
  t429 = extract<47:40>(v2996)
  t430 = extract<39:32>(v2996)
  t431 = extract<31:24>(v2996)
  t432 = extract<23:16>(v2996)
  t433 = extract<15:8>(v2996)
  t434 = extract<63:56>(v3009)
  t435 = extract<55:48>(v3009)
  t436 = extract<47:40>(v3009)
  t437 = extract<39:32>(v3009)
  t438 = extract<31:24>(v3009)
  t439 = extract<23:16>(v3009)
  t440 = extract<15:8>(v3009)
  t441 = extract<63:56>(v3022)
  t442 = extract<55:48>(v3022)
  t443 = extract<47:40>(v3022)
  t444 = extract<39:32>(v3022)
  t445 = extract<31:24>(v3022)
  t446 = extract<23:16>(v3022)
  t447 = extract<15:8>(v3022)
  t448 = extract<63:56>(v3048)
  t449 = extract<55:48>(v3048)
  t450 = extract<47:40>(v3048)
  t451 = extract<39:32>(v3048)
  t452 = extract<31:24>(v3048)
  t453 = extract<23:16>(v3048)
  t454 = extract<15:8>(v3048)
  t455 = extract<63:56>(v3100)
  t456 = extract<55:48>(v3100)
  t457 = extract<47:40>(v3100)
  t458 = extract<39:32>(v3100)
  t459 = extract<31:24>(v3100)
  t460 = extract<23:16>(v3100)
  t461 = extract<15:8>(v3100)
  t462 = extract<63:56>(v3139)
  t463 = extract<55:48>(v3139)
  t464 = extract<47:40>(v3139)
  t465 = extract<39:32>(v3139)
  t466 = extract<31:24>(v3139)
  t467 = extract<23:16>(v3139)
  t468 = extract<15:8>(v3139)
  t469 = extract<63:56>(v3164)
  t470 = extract<55:48>(v3164)
  t471 = extract<47:40>(v3164)
  t472 = extract<39:32>(v3164)
  t473 = extract<31:24>(v3164)
  t474 = extract<23:16>(v3164)
  t475 = extract<15:8>(v3164)
  t476 = extract<63:56>(v3156)
  t477 = extract<55:48>(v3156)
  t478 = extract<47:40>(v3156)
  t479 = extract<39:32>(v3156)
  t480 = extract<31:24>(v3156)
  t481 = extract<23:16>(v3156)
  t482 = extract<15:8>(v3156)
  t483 = extract<63:56>(v3226)
  t484 = extract<55:48>(v3226)
  t485 = extract<47:40>(v3226)
  t486 = extract<39:32>(v3226)
  t487 = extract<31:24>(v3226)
  t488 = extract<23:16>(v3226)
  t489 = extract<15:8>(v3226)
  t490 = extract<31:0>(v3226)
  t491 = (v3280 - 0x8)
  t492 = (v3244 + zext<?>(v3289))
  t493 = (v3164 - v3938)
  t494 = (v3972 - 0x8)
  t495 = ((extract<31:0>(v3960) + v3923) + zext<?>(v3981))
  t496 = extract<63:56>(v4003)
  t497 = extract<55:48>(v4003)
  t498 = extract<47:40>(v4003)
  t499 = extract<39:32>(v4003)
  t500 = extract<31:24>(v4003)
  t501 = extract<23:16>(v4003)
  t502 = extract<15:8>(v4003)
  t503 = extract<63:56>(v4027)
  t504 = extract<55:48>(v4027)
  t505 = extract<47:40>(v4027)
  t506 = extract<39:32>(v4027)
  t507 = extract<31:24>(v4027)
  t508 = extract<23:16>(v4027)
  t509 = extract<15:8>(v4027)
  t510 = extract<31:0>(v3332)
  t511 = extract<31:0>((v3332 + v4027))
  t512 = extract<31:0>((v4045 + v4045))
  t513 = extract<63:56>(v4080)
  t514 = extract<55:48>(v4080)
  t515 = extract<47:40>(v4080)
  t516 = extract<39:32>(v4080)
  t517 = extract<31:24>(v4080)
  t518 = extract<23:16>(v4080)
  t519 = extract<15:8>(v4080)
  t520 = extract<31:0>(v4027)
  t521 = ((extract<7:0>((v3332 + v4027)) & 0x1f) - (extract<7:0>(v4027) & 0x1f))
  t522 = ((extract<7:0>((v3332 + v4027)) & 0x1f) - ((extract<7:0>((v3332 + v4027)) - extract<7:0>((v4045 + v4045))) & 0x1f))
  t523 = (((((extract<7:0>(v4027) >> 0x5) + zext<?>(v4138)) - zext<?>(v4161)) << 0x5) | ((extract<7:0>((v3332 + v4027)) - extract<7:0>((v4045 + v4045))) & 0x1f))
  t524 = (v4524 - v4531)
  t525 = (extract<31:0>(v4563) & extract<31:0>(v4471))
  t526 = extract<63:56>(v4601)
  t527 = extract<55:48>(v4601)
  t528 = extract<47:40>(v4601)
  t529 = extract<39:32>(v4601)
  t530 = extract<31:24>(v4601)
  t531 = extract<23:16>(v4601)
  t532 = extract<15:8>(v4601)
  t533 = extract<63:56>(v4622)
  t534 = extract<55:48>(v4622)
  t535 = extract<47:40>(v4622)
  t536 = extract<39:32>(v4622)
  t537 = extract<31:24>(v4622)
  t538 = extract<23:16>(v4622)
  t539 = extract<15:8>(v4622)
  t540 = extract<63:56>(v4778)
  t541 = extract<55:48>(v4778)
  t542 = extract<47:40>(v4778)
  t543 = extract<39:32>(v4778)
  t544 = extract<31:24>(v4778)
  t545 = extract<23:16>(v4778)
  t546 = extract<15:8>(v4778)
  t547 = extract<63:56>(v4845)
  t548 = extract<55:48>(v4845)
  t549 = extract<47:40>(v4845)
  t550 = extract<39:32>(v4845)
  t551 = extract<31:24>(v4845)
  t552 = extract<23:16>(v4845)
  t553 = extract<15:8>(v4845)
  t554 = extract<63:56>(v4577)
  t555 = extract<55:48>(v4577)
  t556 = extract<47:40>(v4577)
  t557 = extract<39:32>(v4577)
  t558 = extract<31:24>(v4565)
  t559 = extract<23:16>(v4565)
  t560 = extract<15:8>(v4565)
  t561 = extract<63:56>(v4885)
  t562 = extract<55:48>(v4885)
  t563 = extract<47:40>(v4885)
  t564 = extract<39:32>(v4885)
  t565 = extract<31:24>(v4885)
  t566 = extract<23:16>(v4885)
  t567 = extract<15:8>(v4885)
  t568 = extract<63:56>(v4942)
  t569 = extract<55:48>(v4942)
  t570 = extract<47:40>(v4942)
  t571 = extract<39:32>(v4942)
  t572 = extract<31:24>(v4942)
  t573 = extract<23:16>(v4942)
  t574 = extract<15:8>(v4942)
  t575 = extract<63:56>(v4961)
  t576 = extract<55:48>(v4961)
  t577 = extract<47:40>(v4961)
  t578 = extract<39:32>(v4961)
  t579 = extract<31:24>(v4961)
  t580 = extract<23:16>(v4961)
  t581 = extract<15:8>(v4961)
  t582 = extract<63:56>(v4980)
  t583 = extract<55:48>(v4980)
  t584 = extract<47:40>(v4980)
  t585 = extract<39:32>(v4980)
  t586 = extract<31:24>(v4980)
  t587 = extract<23:16>(v4980)
  t588 = extract<15:8>(v4980)
  t589 = extract<63:56>(v5062)
  t590 = extract<55:48>(v5062)
  t591 = extract<47:40>(v5062)
  t592 = extract<39:32>(v5062)
  t593 = extract<31:24>(v5062)
  t594 = extract<23:16>(v5062)
  t595 = extract<15:8>(v5062)
  t596 = extract<63:56>(v5437)
  t597 = extract<55:48>(v5437)
  t598 = extract<47:40>(v5437)
  t599 = extract<39:32>(v5437)
  t600 = extract<31:24>(v5437)
  t601 = extract<23:16>(v5437)
  t602 = extract<15:8>(v5437)
  t603 = (v5533 - v5540)
  t604 = (extract<31:0>(v5559) & extract<31:0>(v5480))
  t605 = extract<63:56>(v5602)
  t606 = extract<55:48>(v5602)
  t607 = extract<47:40>(v5602)
  t608 = extract<39:32>(v5602)
  t609 = extract<31:24>(v5601)
  t610 = extract<23:16>(v5601)
  t611 = extract<15:8>(v5601)
  t612 = extract<63:56>(v5633)
  t613 = extract<55:48>(v5633)
  t614 = extract<47:40>(v5633)
  t615 = extract<39:32>(v5633)
  t616 = extract<31:24>(v5633)
  t617 = extract<23:16>(v5633)
  t618 = extract<15:8>(v5633)
  t619 = (v4565 & 0x1)
  t620 = extract<63:56>(v6201)
  t621 = extract<55:48>(v6201)
  t622 = extract<47:40>(v6201)
  t623 = extract<39:32>(v6201)
  t624 = extract<31:24>(v6200)
  t625 = extract<23:16>(v6200)
  t626 = extract<15:8>(v6200)
  t627 = extract<63:56>(v6230)
  t628 = extract<55:48>(v6230)
  t629 = extract<47:40>(v6230)
  t630 = extract<39:32>(v6230)
  t631 = extract<31:24>(v6230)
  t632 = extract<23:16>(v6230)
  t633 = extract<15:8>(v6230)
  t634 = extract<63:56>(v6138)
  t635 = extract<55:48>(v6138)
  t636 = extract<47:40>(v6138)
  t637 = extract<39:32>(v6138)
  t638 = extract<31:24>(v6138)
  t639 = extract<23:16>(v6138)
  t640 = extract<15:8>(v6138)
  t641 = extract<63:56>(v6303)
  t642 = extract<55:48>(v6303)
  t643 = extract<47:40>(v6303)
  t644 = extract<39:32>(v6303)
  t645 = extract<31:24>(v6303)
  t646 = extract<23:16>(v6303)
  t647 = extract<15:8>(v6303)
  t648 = (extract<31:0>(v6968) >> 0x14)
  t649 = (extract<31:0>(v7139) & 0x1f71576)
  t650 = (v7119 - v7112)
  t651 = (extract<31:0>(v7169) | v7146)
  t652 = (v7112 - v7105)
  t653 = (extract<31:0>(v7132) + zext<?>(v7181))
  t654 = (v7193 - v7171)
  t655 = (v7217 + 0xfb8abb)
  t656 = extract<63:56>(v7339)
  t657 = extract<55:48>(v7339)
  t658 = extract<47:40>(v7339)
  t659 = extract<39:32>(v7339)
  t660 = extract<31:24>(v7339)
  t661 = extract<23:16>(v7339)
  t662 = extract<15:8>(v7339)
  t663 = extract<63:56>(v7321)
  t664 = extract<55:48>(v7321)
  t665 = extract<47:40>(v7321)
  t666 = extract<39:32>(v7321)
  t667 = extract<31:24>(v7321)
  t668 = extract<23:16>(v7321)
  t669 = extract<15:8>(v7321)
  t670 = extract<63:56>(v7587)
  t671 = extract<55:48>(v7587)
  t672 = extract<47:40>(v7587)
  t673 = extract<39:32>(v7587)
  t674 = extract<31:24>(v7587)
  t675 = extract<23:16>(v7587)
  t676 = extract<15:8>(v7587)
  t677 = extract<63:56>(v7762)
  t678 = extract<55:48>(v7762)
  t679 = extract<47:40>(v7762)
  t680 = extract<39:32>(v7762)
  t681 = extract<31:24>(v7762)
  t682 = extract<23:16>(v7762)
  t683 = extract<15:8>(v7762)
  t684 = extract<63:56>(v7881)
  t685 = extract<55:48>(v7881)
  t686 = extract<47:40>(v7881)
  t687 = extract<39:32>(v7881)
  t688 = extract<31:24>(v7881)
  t689 = extract<23:16>(v7881)
  t690 = extract<15:8>(v7881)
  t691 = extract<63:56>(v8366)
  t692 = extract<55:48>(v8366)
  t693 = extract<47:40>(v8366)
  t694 = extract<39:32>(v8366)
  t695 = extract<31:24>(v8366)
  t696 = extract<23:16>(v8366)
  t697 = extract<15:8>(v8366)
  t698 = extract<63:56>(v8358)
  t699 = extract<55:48>(v8358)
  t700 = extract<47:40>(v8358)
  t701 = extract<39:32>(v8358)
  t702 = extract<31:24>(v8358)
  t703 = extract<23:16>(v8358)
  t704 = extract<15:8>(v8358)
  t705 = extract<63:56>(v8681)
  t706 = extract<55:48>(v8681)
  t707 = extract<47:40>(v8681)
  t708 = extract<39:32>(v8681)
  t709 = extract<31:24>(v8681)
  t710 = extract<23:16>(v8681)
  t711 = extract<15:8>(v8681)
  t712 = extract<63:56>(v8926)
  t713 = extract<55:48>(v8926)
  t714 = extract<47:40>(v8926)
  t715 = extract<39:32>(v8926)
  t716 = extract<31:24>(v8926)
  t717 = extract<23:16>(v8926)
  t718 = extract<15:8>(v8926)
  t719 = concat(v8377, v8378, v8379, v8380, v8381, v8382, v8383, v8384, v8388, v8389, v8390, v8391, v8392, v8393, v8394, v8395)
  t720 = extract<63:56>(v9205)
  t721 = extract<55:48>(v9205)
  t722 = extract<47:40>(v9205)
  t723 = extract<39:32>(v9205)
  t724 = extract<31:24>(v9205)
  t725 = extract<23:16>(v9205)
  t726 = extract<15:8>(v9205)
  t727 = extract<63:56>(v9235)
  t728 = extract<55:48>(v9235)
  t729 = extract<47:40>(v9235)
  t730 = extract<39:32>(v9235)
  t731 = extract<31:24>(v9235)
  t732 = extract<23:16>(v9235)
  t733 = extract<15:8>(v9235)
  t734 = extract<7:0>(v9377)
  t735 = (0x2 * extract<7:0>(v9377))
  t736 = (0x3 * extract<7:0>(v9377))
  t737 = (0x4 * extract<7:0>(v9377))
  t738 = (0x5 * extract<7:0>(v9377))
  t739 = (0x6 * extract<7:0>(v9377))
  t740 = (0x7 * extract<7:0>(v9377))
  t741 = (0x8 * extract<7:0>(v9377))
  t742 = (0x9 * extract<7:0>(v9377))
  t743 = (0xa * extract<7:0>(v9377))
  t744 = (0xb * extract<7:0>(v9377))
  t745 = (0xc * extract<7:0>(v9377))
  t746 = (0xd * extract<7:0>(v9377))
  t747 = (0xe * extract<7:0>(v9377))
  t748 = (0xf * extract<7:0>(v9377))
  t749 = (0x10 * extract<7:0>(v9377))
  t750 = (0x11 * extract<7:0>(v9377))
  t751 = (0x12 * extract<7:0>(v9377))
  t752 = (0x13 * extract<7:0>(v9377))
  t753 = (0x14 * extract<7:0>(v9377))
  t754 = (0x15 * extract<7:0>(v9377))
  t755 = (0x16 * extract<7:0>(v9377))
  t756 = (0x17 * extract<7:0>(v9377))
  t757 = (0x18 * extract<7:0>(v9377))
  t758 = (0x19 * extract<7:0>(v9377))
  t759 = (0x1a * extract<7:0>(v9377))
  t760 = (0x1b * extract<7:0>(v9377))
  t761 = (0x1c * extract<7:0>(v9377))
  t762 = (0x1d * extract<7:0>(v9377))
  t763 = (0x1e * extract<7:0>(v9377))
  t764 = (0x1f * extract<7:0>(v9377))
  t765 = (0x20 * extract<7:0>(v9377))
  t766 = (0x21 * extract<7:0>(v9377))
  t767 = (0x22 * extract<7:0>(v9377))
  t768 = (0x23 * extract<7:0>(v9377))
  t769 = (0x24 * extract<7:0>(v9377))
  t770 = (0x25 * extract<7:0>(v9377))
  t771 = (0x26 * extract<7:0>(v9377))
  t772 = (0x27 * extract<7:0>(v9377))
  t773 = (0x28 * extract<7:0>(v9377))
  t774 = (0x29 * extract<7:0>(v9377))
  t775 = (0x2a * extract<7:0>(v9377))
  t776 = (0x2b * extract<7:0>(v9377))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14189c876: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1424d63ed: mov rbp, rsp
    rbp = v2770;

    // 0x1424d63f7: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1424d6402: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1424d640b: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1424d6425: mov r9, rdx
    r9 = v2837;

    // 0x1424d6452: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1424d646a: mov rbx, rsi
    rbx = v2885;

    // 0x1424d647b: mov rdx, r11
    rdx = v2920;

    // 0x1424d64a8: imul rsi, rax
    rsi = v2940;

    // 0x1424d64ac: mov r13, rax
    r13 = v2977;

    // 0x1424d64b3: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1424d64bf: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1424d64cb: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1424d64da: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1424d64e9: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1424d64f8: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1424d6525: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1424d6552: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1424d656f: imul r10, rax
    r10 = t1;

    // 0x1424d657d: mov rdi, r10
    rdi = v3156;

    // 0x1424d6580: and rdi, r8
    rdi = t2;

    // 0x1424d6587: lea rax, [rdx + r10]
    rax = v3156;

    // 0x1424d658b: and rax, r8
    rax = t3;

    // 0x1424d658e: mov rcx, rdx
    rcx = v3152;

    // 0x1424d6591: mov rsi, rdx
    rsi = v3152;

    // 0x1424d659c: mov rdx, r10
    rdx = v3156;

    // 0x1424d65a3: shr rdx, 0x28
    rdx = t4;

    // 0x1424d65ab: add ecx, edx
    rcx = t5;

    // 0x1424d65b5: lea rax, [rsi + r10]
    rax = v3156;

    // 0x1424d65b9: add rax, 8
    rax = t6;

    // 0x1424d65bd: and rax, r8
    rax = t7;

    // 0x1424d65c4: adc edx, ecx
    rdx = t8;

    // 0x1424d65c6: shl rdx, 0x28
    rdx = t9;

    // 0x1424d65ca: or rdx, rax
    rdx = t10;

    // 0x1424d65d4: sub rax, rdx
    rax = t11;

    // 0x1424d65d7: imul rax, r13
    rax = v3320;

    // 0x1424d65db: mov r10b, byte ptr [rax + rdx]
    r10 = t12;

    // 0x1424d65f9: mov r13, r15
    r13 = v2818;

    // 0x1424d6610: imul rdx, r9
    rdx = v3375;

    // 0x1424d6614: mov rcx, r11
    rcx = v2920;

    // 0x1424d662d: mov r8, r14
    r8 = v2887;

    // 0x1424d6633: imul rsi, rbx
    rsi = v3407;

    // 0x1424d6652: mov rdx, rbx
    rdx = v3447;

    // 0x1424d6655: xor rdx, r14
    rdx = v3449;

    // 0x1424d665c: mov rcx, rdx
    rcx = v3460;

    // 0x1424d6663: mov rax, rdx
    rax = v3460;

    // 0x1424d6677: mov r15, rbx
    r15 = v3447;

    // 0x1424d667a: xor r15, r9
    r15 = v3489;

    // 0x1424d6681: mov rcx, r15
    rcx = v3500;

    // 0x1424d668f: mov r12, r15
    r12 = v3500;

    // 0x1424d6696: shr r12, cl
    r12 = v3526;

    // 0x1424d66f5: mov rsi, rbx
    rsi = v3447;

    // 0x1424d66f8: xor rsi, rax
    rsi = v3629;

    // 0x1424d66ff: mov rcx, rsi
    rcx = v3640;

    // 0x1424d6706: mov r9, rsi
    r9 = v3640;

    // 0x1424d6735: or rcx, rdx
    rcx = v3609;

    // 0x1424d6745: mov rsi, rbx
    rsi = v3447;

    // 0x1424d6748: xor rsi, rdx
    rsi = v3732;

    // 0x1424d674f: mov rcx, rsi
    rcx = v3743;

    // 0x1424d6756: mov r9, rsi
    r9 = v3743;

    // 0x1424d6797: imul r15, rcx
    r15 = v3585;

    // 0x1424d679e: mov r9, r8
    r9 = v3423;

    // 0x1424d67ae: imul r14, qword ptr [rbp - 0x10]
    r14 = v3854;

    // 0x1424d67ba: mov rax, rbx
    rax = v3447;

    // 0x1424d67c1: add eax, dword ptr [rbp - 0x38]
    rax = t13;

    // 0x1424d67c4: mov r11, qword ptr [rbp - 0x48]
    r11 = v3156;

    // 0x1424d67c8: lea rcx, [rbx + r11]
    rcx = v3932;

    // 0x1424d67d6: and rcx, rdi
    rcx = t14;

    // 0x1424d67df: seta sil
    rsi = t15;

    // 0x1424d67e3: lea rcx, [rbx + r11]
    rcx = v3932;

    // 0x1424d67e7: add rcx, 8
    rcx = t16;

    // 0x1424d67eb: and rcx, rdi
    rcx = t17;

    // 0x1424d67f2: adc esi, eax
    rsi = t18;

    // 0x1424d67f4: shl rsi, 0x28
    rsi = t19;

    // 0x1424d67f8: or rsi, rcx
    rsi = t20;

    // 0x1424d67fb: mov rdi, rsi
    rdi = v4003;

    // 0x1424d6810: imul r8, qword ptr [rbp - 0x40]
    r8 = t21;

    // 0x1424d681c: mov ecx, r10d
    rcx = t22;

    // 0x1424d681f: and cl, r8b
    rcx = t23;

    // 0x1424d6822: lea eax, [r10 + r8]
    rax = t24;

    // 0x1424d6826: mov edx, eax
    rdx = t24;

    // 0x1424d6828: lea esi, [rcx + rcx]
    rsi = t25;

    // 0x1424d682b: sub al, sil
    rax = t26;

    // 0x1424d6835: sub rsi, rdi
    rsi = t27;

    // 0x1424d6838: mov r15, qword ptr [rbp - 0x30]
    r15 = v2977;

    // 0x1424d683c: imul rsi, r15
    rsi = v4070;

    // 0x1424d6844: mov esi, r8d
    rsi = t28;

    // 0x1424d6847: and sil, 0x1f
    rsi = t29;

    // 0x1424d684b: and dl, 0x1f
    rdx = t30;

    // 0x1424d684e: shr r10b, 5
    r10 = t12;

    // 0x1424d6852: mov edi, r8d
    rdi = t31;

    // 0x1424d6855: shr dil, 5
    rdi = t32;

    // 0x1424d6859: shr cl, 4
    rcx = t23;

    // 0x1424d685f: adc dil, r10b
    rdi = t33;

    // 0x1424d6862: and al, 0x1f
    rax = t34;

    // 0x1424d6866: sbb dil, cl
    rdi = t35;

    // 0x1424d6869: shl dil, 5
    rdi = t36;

    // 0x1424d686d: or dil, al
    rdi = t37;

    // 0x1424d6874: mov r14, r9
    r14 = v3862;

    // 0x1424d6884: mov r9, qword ptr [rbp - 0x50]
    r9 = v2818;

    // 0x1424d68a5: mov rsi, r11
    rsi = v3932;

    // 0x1424d68a8: xor rsi, rdx
    rsi = t38;

    // 0x1424d68ab: imul rsi, rdx
    rsi = t39;

    // 0x1424d68af: mov rcx, rsi
    rcx = v4243;

    // 0x1424d68b2: shr rcx, 0x3c
    rcx = t40;

    // 0x1424d68b6: mov rax, rsi
    rax = v4243;

    // 0x1424d68b9: shr rax, 0x20
    rax = t41;

    // 0x1424d68bd: shr rax, cl
    rax = t42;

    // 0x1424d68c0: xor rax, rsi
    rax = t43;

    // 0x1424d68cd: mov r10, r11
    r10 = v3932;

    // 0x1424d68d0: xor r10, rsi
    r10 = t44;

    // 0x1424d68d3: imul r10, rsi
    r10 = t45;

    // 0x1424d68d7: mov rcx, r10
    rcx = v4290;

    // 0x1424d68da: shr rcx, 0x3c
    rcx = t46;

    // 0x1424d68de: mov r8, r10
    r8 = v4290;

    // 0x1424d68e1: shr r8, 0x20
    r8 = t47;

    // 0x1424d68e5: shr r8, cl
    r8 = t48;

    // 0x1424d68e8: imul rax, rdx
    rax = t49;

    // 0x1424d68ec: xor r8, r10
    r8 = t50;

    // 0x1424d68ef: imul r8, rsi
    r8 = t51;

    // 0x1424d68f3: xor rax, r8
    rax = t52;

    // 0x1424d6902: xor rdx, rax
    rdx = t53;

    // 0x1424d6905: setne cl
    rcx = t54;

    // 0x1424d6919: mov rsi, r11
    rsi = v3932;

    // 0x1424d691c: xor rsi, rax
    rsi = t55;

    // 0x1424d691f: imul rsi, rax
    rsi = t56;

    // 0x1424d6923: mov rcx, rsi
    rcx = v4381;

    // 0x1424d6926: shr rcx, 0x3c
    rcx = t57;

    // 0x1424d692a: mov r10, rsi
    r10 = v4381;

    // 0x1424d692d: shr r10, 0x20
    r10 = t58;

    // 0x1424d6931: shr r10, cl
    r10 = t59;

    // 0x1424d6934: xor r10, rsi
    r10 = t60;

    // 0x1424d6937: imul r10, rax
    r10 = t61;

    // 0x1424d693b: xor r10, r8
    r10 = t62;

    // 0x1424d694a: xor rcx, r10
    rcx = t63;

    // 0x1424d694d: setne al
    rax = t64;

    // 0x1424d6959: or rcx, rdx
    rcx = t65;

    // 0x1424d695c: sete al
    rax = t66;

    // 0x1424d6969: mov rsi, r11
    rsi = v3932;

    // 0x1424d696c: xor rsi, rdx
    rsi = t67;

    // 0x1424d696f: imul rsi, rdx
    rsi = t68;

    // 0x1424d6973: mov rcx, rsi
    rcx = v4484;

    // 0x1424d6976: shr rcx, 0x3c
    rcx = t69;

    // 0x1424d697a: mov r10, rsi
    r10 = v4484;

    // 0x1424d697d: shr r10, 0x20
    r10 = t70;

    // 0x1424d6981: shr r10, cl
    r10 = t71;

    // 0x1424d6984: xor r10, rsi
    r10 = t72;

    // 0x1424d6987: imul r10, rdx
    r10 = t73;

    // 0x1424d698b: xor r10, r8
    r10 = t74;

    // 0x1424d699d: setne dl
    rdx = t75;

    // 0x1424d69ac: sete cl
    rcx = t76;

    // 0x1424d69af: and ecx, eax
    rcx = t77;

    // 0x1424d69b1: imul rdi, rcx
    rdi = t78;

    // 0x1424d69b5: mov rdx, rcx
    rdx = v4566;

    // 0x1424d69c2: mov rcx, rax
    rcx = v4581;

    // 0x1424d69c5: mov r11, rax
    r11 = v4581;

    // 0x1424d69c8: sub rcx, rdi
    rcx = t79;

    // 0x1424d69cb: add rdi, r13
    rdi = t80;

    // 0x1424d69d2: mov rdi, r15
    rdi = v4078;

    // 0x1424d69d5: imul rcx, r15
    rcx = v4593;

    // 0x1424d6a1f: mov rsi, r9
    rsi = v4205;

    // 0x1424d6a4f: imul rcx, rdx
    rcx = t81;

    // 0x1424d6a53: mov rax, r11
    rax = v4591;

    // 0x1424d6a56: sub rax, rcx
    rax = t82;

    // 0x1424d6a59: mov r15, rcx
    r15 = v4760;

    // 0x1424d6a5c: mov rcx, rdi
    rcx = v4620;

    // 0x1424d6a5f: imul rax, rdi
    rax = v4766;

    // 0x1424d6a8b: imul r14, rdx
    r14 = t83;

    // 0x1424d6a8f: mov rax, r11
    rax = v4591;

    // 0x1424d6a92: sub rax, r14
    rax = t84;

    // 0x1424d6a95: imul rax, rcx
    rax = v4837;

    // 0x1424d6aa0: imul r10, rdx
    r10 = t85;

    // 0x1424d6aa4: mov r9, rdx
    r9 = v4577;

    // 0x1424d6aab: sub r11, r10
    r11 = t86;

    // 0x1424d6aae: imul r11, rcx
    r11 = v4877;

    // 0x1424d6ac0: mov rdx, rsi
    rdx = v4713;

    // 0x1424d6ad0: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3035;

    // 0x1424d6ae4: add r15, r13
    r15 = t87;

    // 0x1424d6aee: add r14, r13
    r14 = t88;

    // 0x1424d6af8: add r10, r13
    r10 = t89;

    // 0x1424d6b02: mov r11, qword ptr [rbp - 0x88]
    r11 = v2958;

    // 0x1424d6b16: imul r11, r9
    r11 = t90;

    // 0x1424d6b1a: add r11, r13
    r11 = t91;

    // 0x1424d6b2a: mov r15, rdx
    r15 = v4902;

    // 0x1424d6b2d: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3423;

    // 0x1424d6b34: mov rdx, r14
    rdx = v5042;

    // 0x1424d6b3d: imul r11, qword ptr [rbp - 0x10]
    r11 = v5023;

    // 0x1424d6b49: sub rdx, r11
    rdx = t92;

    // 0x1424d6b56: add rax, rdx
    rax = t93;

    // 0x1424d6b59: mov r9, rax
    r9 = v5087;

    // 0x1424d6b69: mov rdx, rsi
    rdx = v4913;

    // 0x1424d6b82: mov r13, qword ptr [rbp - 0x80]
    r13 = v2885;

    // 0x1424d6b86: imul rax, r13
    rax = v5134;

    // 0x1424d6b94: xor rbx, rdx
    rbx = v5148;

    // 0x1424d6b9b: mov rcx, rbx
    rcx = v5157;

    // 0x1424d6ba2: mov rsi, rbx
    rsi = v5157;

    // 0x1424d6bac: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4804;

    // 0x1424d6bc1: mov rdi, rsi
    rdi = v5222;

    // 0x1424d6bce: mov r10, qword ptr [rbp - 0x40]
    r10 = v2805;

    // 0x1424d6bd2: mov rsi, r10
    rsi = v5230;

    // 0x1424d6bd5: xor rsi, rax
    rsi = t94;

    // 0x1424d6bd8: imul rsi, rax
    rsi = t95;

    // 0x1424d6bdc: mov rcx, rsi
    rcx = v5241;

    // 0x1424d6bdf: shr rcx, 0x3c
    rcx = t96;

    // 0x1424d6be3: mov rdx, rsi
    rdx = v5241;

    // 0x1424d6be6: shr rdx, 0x20
    rdx = t97;

    // 0x1424d6bea: shr rdx, cl
    rdx = t98;

    // 0x1424d6bf0: mov r11, rdi
    r11 = v5270;

    // 0x1424d6bfa: xor rdx, rsi
    rdx = t99;

    // 0x1424d6bfd: imul rdx, rax
    rdx = t100;

    // 0x1424d6c0b: mov rdi, r10
    rdi = v5230;

    // 0x1424d6c0e: xor rdi, rsi
    rdi = t101;

    // 0x1424d6c11: imul rdi, rsi
    rdi = t102;

    // 0x1424d6c15: mov rcx, rdi
    rcx = v5312;

    // 0x1424d6c18: shr rcx, 0x3c
    rcx = t103;

    // 0x1424d6c1c: mov rax, rdi
    rax = v5312;

    // 0x1424d6c1f: shr rax, 0x20
    rax = t104;

    // 0x1424d6c23: shr rax, cl
    rax = t105;

    // 0x1424d6c26: xor rax, rdi
    rax = t106;

    // 0x1424d6c29: imul rax, rsi
    rax = t107;

    // 0x1424d6c2d: xor rdx, rax
    rdx = t108;

    // 0x1424d6c3a: xor rsi, rdx
    rsi = t109;

    // 0x1424d6c47: mov rdi, r10
    rdi = v5230;

    // 0x1424d6c4a: mov rbx, r10
    rbx = v5230;

    // 0x1424d6c4d: xor rdi, rdx
    rdi = t110;

    // 0x1424d6c50: imul rdi, rdx
    rdi = t111;

    // 0x1424d6c54: mov rcx, rdi
    rcx = v5381;

    // 0x1424d6c57: shr rcx, 0x3c
    rcx = t112;

    // 0x1424d6c5b: mov r10, rdi
    r10 = v5381;

    // 0x1424d6c5e: shr r10, 0x20
    r10 = t113;

    // 0x1424d6c62: shr r10, cl
    r10 = t114;

    // 0x1424d6c65: xor r10, rdi
    r10 = t115;

    // 0x1424d6c68: imul r10, rdx
    r10 = t116;

    // 0x1424d6c6c: xor r10, rax
    r10 = t117;

    // 0x1424d6c79: xor rcx, r10
    rcx = t118;

    // 0x1424d6c7c: imul r9, r13
    r9 = v5095;

    // 0x1424d6c94: imul r10, qword ptr [rbp - 0x90]
    r10 = v5454;

    // 0x1424d6c9f: or rcx, rsi
    rcx = t119;

    // 0x1424d6ca2: sete r11b
    r11 = t120;

    // 0x1424d6cb0: mov rsi, rbx
    rsi = v5372;

    // 0x1424d6cb3: xor rsi, rdx
    rsi = t121;

    // 0x1424d6cb6: imul rsi, rdx
    rsi = t122;

    // 0x1424d6cba: mov rcx, rsi
    rcx = v5493;

    // 0x1424d6cbd: shr rcx, 0x3c
    rcx = t123;

    // 0x1424d6cc1: mov rdi, rsi
    rdi = v5493;

    // 0x1424d6cc4: shr rdi, 0x20
    rdi = t124;

    // 0x1424d6cc8: shr rdi, cl
    rdi = t125;

    // 0x1424d6ccb: xor rdi, rsi
    rdi = t126;

    // 0x1424d6cce: imul rdi, rdx
    rdi = t127;

    // 0x1424d6cd2: xor rdi, rax
    rdi = t128;

    // 0x1424d6ce4: sete dl
    rdx = t129;

    // 0x1424d6ce7: mov r9, rdx
    r9 = v5557;

    // 0x1424d6cf4: mov rsi, rbx
    rsi = v5372;

    // 0x1424d6cf7: xor rsi, rdx
    rsi = t130;

    // 0x1424d6cfa: imul rsi, rdx
    rsi = t131;

    // 0x1424d6cfe: mov rcx, rsi
    rcx = v5572;

    // 0x1424d6d01: shr rcx, 0x3c
    rcx = t132;

    // 0x1424d6d05: mov rdi, rsi
    rdi = v5572;

    // 0x1424d6d08: shr rdi, 0x20
    rdi = t133;

    // 0x1424d6d0c: shr rdi, cl
    rdi = t134;

    // 0x1424d6d0f: and r9d, r11d
    r9 = t135;

    // 0x1424d6d12: mov r11, r9
    r11 = v5602;

    // 0x1424d6d1c: xor rdi, rsi
    rdi = t136;

    // 0x1424d6d1f: imul rdi, rdx
    rdi = t137;

    // 0x1424d6d23: xor rdi, rax
    rdi = t138;

    // 0x1424d6d2d: mov rax, rdi
    rax = v5633;

    // 0x1424d6d30: sub rax, r10
    rax = t139;

    // 0x1424d6d3d: add r12, rax
    r12 = t140;

    // 0x1424d6d4a: mov r9, qword ptr [rbp - 0x28]
    r9 = v3152;

    // 0x1424d6d4e: mov rsi, r9
    rsi = v5673;

    // 0x1424d6d51: xor rsi, rdx
    rsi = v5671;

    // 0x1424d6d58: mov rcx, rsi
    rcx = v5684;

    // 0x1424d6d5f: mov rax, rsi
    rax = v5684;

    // 0x1424d6d69: imul r12, r11
    r12 = t141;

    // 0x1424d6d6d: add r12, r10
    r12 = t142;

    // 0x1424d6d81: mov rsi, r9
    rsi = v5673;

    // 0x1424d6d84: xor rsi, rdx
    rsi = v5736;

    // 0x1424d6d8b: mov rcx, rsi
    rcx = v5747;

    // 0x1424d6d92: mov rdi, rsi
    rdi = v5747;

    // 0x1424d6da6: mov r13, qword ptr [rbp - 0x10]
    r13 = v2837;

    // 0x1424d6dbb: sub rdx, r12
    rdx = t143;

    // 0x1424d6dbe: imul rdx, rcx
    rdx = v5811;

    // 0x1424d6dc2: mov r15, rdx
    r15 = v5819;

    // 0x1424d6de6: mov rsi, r9
    rsi = v5673;

    // 0x1424d6de9: xor rsi, rdx
    rsi = v5851;

    // 0x1424d6df0: mov rcx, rsi
    rcx = v5862;

    // 0x1424d6df7: mov rdi, rsi
    rdi = v5862;

    // 0x1424d6e27: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3895;

    // 0x1424d6e42: mov rdi, r9
    rdi = v5673;

    // 0x1424d6e45: xor rdi, rsi
    rdi = v5952;

    // 0x1424d6e4c: mov rcx, rdi
    rcx = v5963;

    // 0x1424d6e53: mov r10, rdi
    r10 = v5963;

    // 0x1424d6e5d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4003;

    // 0x1424d6e61: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4080;

    // 0x1424d6e65: mov r11b, byte ptr [rbp - 1]
    r11 = t144;

    // 0x1424d6e8e: mov rsi, rcx
    rsi = v6034;

    // 0x1424d6e9b: xor r9, rdx
    r9 = v6043;

    // 0x1424d6ea2: mov rcx, r9
    rcx = v6052;

    // 0x1424d6ea9: mov rdi, r9
    rdi = v6052;

    // 0x1424d6ec8: mov rax, rdi
    rax = v6110;

    // 0x1424d6ecb: sub rax, r12
    rax = t145;

    // 0x1424d6ece: mov r9, r15
    r9 = v5823;

    // 0x1424d6ed1: sub rax, r15
    rax = t146;

    // 0x1424d6ede: add r15, rax
    r15 = t147;

    // 0x1424d6eeb: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3156;

    // 0x1424d6eef: xor rdi, rax
    rdi = t148;

    // 0x1424d6ef2: imul rdi, rax
    rdi = t149;

    // 0x1424d6ef6: mov rcx, rdi
    rcx = v6169;

    // 0x1424d6ef9: shr rcx, 0x3c
    rcx = t150;

    // 0x1424d6efd: mov rdx, rdi
    rdx = v6169;

    // 0x1424d6f00: shr rdx, 0x20
    rdx = t151;

    // 0x1424d6f04: shr rdx, cl
    rdx = t152;

    // 0x1424d6f07: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4577;

    // 0x1424d6f0b: and ecx, r13d
    rcx = t153;

    // 0x1424d6f12: xor rdx, rdi
    rdx = t154;

    // 0x1424d6f15: imul rdx, rax
    rdx = t155;

    // 0x1424d6f19: xor rdx, r8
    rdx = t156;

    // 0x1424d6f24: mov rax, rdx
    rax = v6230;

    // 0x1424d6f27: sub rax, r12
    rax = t157;

    // 0x1424d6f31: sub rax, r9
    rax = t158;

    // 0x1424d6f34: sub rax, r15
    rax = v6273;

    // 0x1424d6f41: add r14, rax
    r14 = t159;

    // 0x1424d6f44: imul r14, rcx
    r14 = t160;

    // 0x1424d6f48: lea rax, [r9 + r15]
    rax = v6138;

    // 0x1424d6f50: lea rdx, [rax + r12]
    rdx = t161;

    // 0x1424d6f54: add rdx, r14
    rdx = t162;

    // 0x1424d6f61: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3061;

    // 0x1424d6f68: mov r9, rdi
    r9 = v6328;

    // 0x1424d6f6b: xor r9, r8
    r9 = v6326;

    // 0x1424d6f72: mov rcx, r9
    rcx = v6339;

    // 0x1424d6f79: mov rax, r9
    rax = v6339;

    // 0x1424d6f8d: sub r10, rdx
    r10 = t163;

    // 0x1424d6fa1: mov r8, rdi
    r8 = v6328;

    // 0x1424d6fa4: xor r8, rdx
    r8 = v6389;

    // 0x1424d6fab: mov rcx, r8
    rcx = v6400;

    // 0x1424d6fb2: mov r9, r8
    r9 = v6400;

    // 0x1424d6fc3: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2885;

    // 0x1424d6fd3: imul r10, rcx
    r10 = v6370;

    // 0x1424d700c: mov r8, rdi
    r8 = v6328;

    // 0x1424d700f: xor r8, rdx
    r8 = v6497;

    // 0x1424d7016: mov rcx, r8
    rcx = v6508;

    // 0x1424d701d: mov r13, r8
    r13 = v6508;

    // 0x1424d7027: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4601;

    // 0x1424d702b: mov r11, qword ptr [rbp - 0x68]
    r11 = v4622;

    // 0x1424d7050: mov r11, rdx
    r11 = v6595;

    // 0x1424d7061: mov r13, rdi
    r13 = v6328;

    // 0x1424d7064: xor r13, rdx
    r13 = v6610;

    // 0x1424d706b: mov rcx, r13
    rcx = v6621;

    // 0x1424d7072: mov r8, r13
    r8 = v6621;

    // 0x1424d707c: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4778;

    // 0x1424d7083: mov rbx, qword ptr [rbp - 0x108]
    rbx = v4942;

    // 0x1424d708e: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4845;

    // 0x1424d7095: mov rbx, qword ptr [rbp - 0x100]
    rbx = v4961;

    // 0x1424d70d6: mov r8, rdi
    r8 = v6328;

    // 0x1424d70d9: xor r8, rsi
    r8 = v6758;

    // 0x1424d70e0: mov rcx, r8
    rcx = v6769;

    // 0x1424d70e7: mov rdi, r8
    rdi = v6769;

    // 0x1424d70f1: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4885;

    // 0x1424d70f5: mov r13, qword ptr [rbp - 0x130]
    r13 = v4923;

    // 0x1424d70fc: mov rbx, qword ptr [rbp - 0x128]
    rbx = v4980;

    // 0x1424d7115: mov rax, rdi
    rax = v6826;

    // 0x1424d7118: sub rax, r12
    rax = t164;

    // 0x1424d711b: sub rax, qword ptr [rbp - 0xf8]
    rax = t165;

    // 0x1424d7122: sub rax, r15
    rax = v6854;

    // 0x1424d7125: sub rax, r14
    rax = t166;

    // 0x1424d7128: sub rax, r10
    rax = t167;

    // 0x1424d7135: add rcx, rax
    rcx = t168;

    // 0x1424d7138: add r12, qword ptr [rbp - 0xf0]
    r12 = t169;

    // 0x1424d713f: add r12, qword ptr [rbp - 0x20]
    r12 = t170;

    // 0x1424d7143: add r12, r14
    r12 = t171;

    // 0x1424d7146: add r12, r10
    r12 = t172;

    // 0x1424d7154: add r12, rcx
    r12 = v6920;

    // 0x1424d7157: mov rax, qword ptr [rbp - 0x50]
    rax = v2818;

    // 0x1424d7163: mov rax, qword ptr [rbp - 0x140]
    rax = v4027;

    // 0x1424d716a: shr eax, cl
    rax = t173;

    // 0x1424d7176: imul rcx, rax
    rcx = t174;

    // 0x1424d717a: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2805;

    // 0x1424d717e: sub rcx, rsi
    rcx = t175;

    // 0x1424d7181: mov r15, qword ptr [rbp - 0x30]
    r15 = v5791;

    // 0x1424d7185: imul rcx, r15
    rcx = v6986;

    // 0x1424d7189: lea rax, [rcx + rsi]
    rax = t176;

    // 0x1424d7197: imul rsi, rdx
    rsi = t177;

    // 0x1424d719b: sub rsi, rcx
    rsi = t178;

    // 0x1424d71b0: mov r14, qword ptr [rbp - 0x28]
    r14 = v6081;

    // 0x1424d71b8: sub rdx, rax
    rdx = t179;

    // 0x1424d71bb: add rax, rsi
    rax = v7000;

    // 0x1424d71be: sub rdx, rsi
    rdx = v7028;

    // 0x1424d71cb: add rcx, rdx
    rcx = t180;

    // 0x1424d71d8: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3009;

    // 0x1424d71df: mov rsi, rdi
    rsi = v7064;

    // 0x1424d71e2: and rsi, rdx
    rsi = t181;

    // 0x1424d71e5: add rsi, rsi
    rsi = t182;

    // 0x1424d71e8: add rdx, rdi
    rdx = t183;

    // 0x1424d71eb: mov rbx, rdx
    rbx = v7083;

    // 0x1424d71ee: sub rdx, rsi
    rdx = t184;

    // 0x1424d71fb: mov r8, rdi
    r8 = v7064;

    // 0x1424d71fe: and r8, rsi
    r8 = t185;

    // 0x1424d7201: and rbx, rsi
    rbx = t186;

    // 0x1424d7204: and rdx, rsi
    rdx = t187;

    // 0x1424d7207: imul rcx, qword ptr [rbp - 0x18]
    rcx = t188;

    // 0x1424d720c: mov rsi, rdi
    rsi = v7064;

    // 0x1424d720f: shr rsi, 0x27
    rsi = t189;

    // 0x1424d7213: shr rdi, 0x26
    rdi = t190;

    // 0x1424d7217: and edi, 0x1f71576
    rdi = t191;

    // 0x1424d7223: seta r10b
    r10 = t192;

    // 0x1424d7227: or r10d, edi
    r10 = t193;

    // 0x1424d7234: mov r8, qword ptr [rbp - 0x88]
    r8 = v5062;

    // 0x1424d723b: lea r8, [r8 + rdi]
    r8 = t194;

    // 0x1424d723f: adc esi, 0
    rsi = t195;

    // 0x1424d7242: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5196;

    // 0x1424d7246: mov r9, qword ptr [rbp - 0x118]
    r9 = v5437;

    // 0x1424d7251: sub esi, r10d
    rsi = t196;

    // 0x1424d7254: add esi, 0xfb8abb
    rsi = t197;

    // 0x1424d725a: shl rsi, 0x27
    rsi = t198;

    // 0x1424d725e: or rsi, rdx
    rsi = t199;

    // 0x1424d726b: imul rdx, rsi
    rdx = t200;

    // 0x1424d726f: sub rsi, rax
    rsi = t201;

    // 0x1424d7272: sub rdx, rax
    rdx = t202;

    // 0x1424d7275: add rax, rcx
    rax = t203;

    // 0x1424d7278: sub rsi, rcx
    rsi = t204;

    // 0x1424d727b: sub rdx, rcx
    rdx = t205;

    // 0x1424d727e: mov r13, qword ptr [rbp - 0x10]
    r13 = v6451;

    // 0x1424d7282: imul rsi, r13
    rsi = v7279;

    // 0x1424d7286: add rax, rsi
    rax = t206;

    // 0x1424d7289: sub rdx, rsi
    rdx = t207;

    // 0x1424d7290: add rdx, rax
    rdx = v7301;

    // 0x1424d729d: add rax, r12
    rax = t208;

    // 0x1424d72a0: add rax, 0x1a1c9
    rax = t209;

    // 0x1424d72aa: mov rsi, qword ptr [rbp - 0x158]
    rsi = v2673;

    // 0x1424d72c2: mov rcx, qword ptr [rbp - 0x180]
    rcx = v2996;

    // 0x1424d72c9: imul rdx, rcx
    rdx = t210;

    // 0x1424d72cd: mov r12, qword ptr [rbp - 0x90]
    r12 = v3824;

    // 0x1424d72d4: mov r8, r12
    r8 = v7390;

    // 0x1424d72d7: imul r8, rcx
    r8 = v7384;

    // 0x1424d72e5: imul rax, r8
    rax = t211;

    // 0x1424d72e9: add rax, rdx
    rax = t212;

    // 0x1424d72f6: imul rdx, r8
    rdx = t213;

    // 0x1424d7304: imul r8, rcx
    r8 = t214;

    // 0x1424d7308: add r8, rdx
    r8 = t215;

    // 0x1424d730b: imul r8, qword ptr [rbp - 0xb0]
    r8 = t216;

    // 0x1424d7313: add rax, r8
    rax = t217;

    // 0x1424d7316: sub rdx, r8
    rdx = t218;

    // 0x1424d7319: or r14, r15
    r14 = v6994;

    // 0x1424d732a: imul rbx, rcx
    rbx = t219;

    // 0x1424d732e: add rbx, rdx
    rbx = t220;

    // 0x1424d7331: imul r14, rbx
    r14 = v7467;

    // 0x1424d7335: imul r8, rcx
    r8 = t221;

    // 0x1424d7339: add r8, rdx
    r8 = t222;

    // 0x1424d733c: sub r8, r14
    r8 = t223;

    // 0x1424d7349: add r10, r8
    r10 = t224;

    // 0x1424d734c: mov r9, qword ptr [rbp - 0x18]
    r9 = v6201;

    // 0x1424d7350: imul r10, r9
    r10 = t225;

    // 0x1424d7354: lea r8, [r14 + r10]
    r8 = t226;

    // 0x1424d7358: add rax, r8
    rax = t227;

    // 0x1424d735b: sub rbx, r8
    rbx = t228;

    // 0x1424d7368: imul r8, rcx
    r8 = t229;

    // 0x1424d736c: add r8, rdx
    r8 = t230;

    // 0x1424d736f: sub r8, r14
    r8 = t231;

    // 0x1424d7372: sub r8, r10
    r8 = t232;

    // 0x1424d7375: imul rbx, r13
    rbx = v7525;

    // 0x1424d7379: add rax, rbx
    rax = t233;

    // 0x1424d737c: sub r8, rbx
    r8 = t234;

    // 0x1424d7383: add r8, rax
    r8 = v7567;

    // 0x1424d7394: mov rax, qword ptr [rbp - 0xb8]
    rax = v3061;

    // 0x1424d73a9: mov rdi, qword ptr [rbp - 0x138]
    rdi = v5937;

    // 0x1424d73b4: add rbx, r14
    rbx = v7618;

    // 0x1424d73c9: sub r14, rbx
    r14 = v7618;

    // 0x1424d73cc: add r15, r14
    r15 = v7640;

    // 0x1424d73cf: add r14, rax
    r14 = v7608;

    // 0x1424d73d2: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5791;

    // 0x1424d73d6: or rdx, r13
    rdx = v7664;

    // 0x1424d73d9: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6081;

    // 0x1424d73dd: or rcx, r9
    rcx = v7509;

    // 0x1424d73e0: or rdx, rcx
    rdx = t235;

    // 0x1424d73e3: mov r8, rdx
    r8 = v7682;

    // 0x1424d73e6: or r8, r11
    r8 = v7689;

    // 0x1424d73e9: mov r13, qword ptr [rbp - 0xb0]
    r13 = v5602;

    // 0x1424d73f4: sub r14, r15
    r14 = v7656;

    // 0x1424d73fb: or r8, r13
    r8 = t236;

    // 0x1424d73fe: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3807;

    // 0x1424d7405: or r10, qword ptr [rbp - 0xe0]
    r10 = v3616;

    // 0x1424d740c: or r10, r8
    r10 = v7716;

    // 0x1424d740f: or r10, qword ptr [rbp - 0xe8]
    r10 = v7732;

    // 0x1424d7420: imul r8, r10
    r8 = t237;

    // 0x1424d742e: add r10, r8
    r10 = t238;

    // 0x1424d7431: imul r10, qword ptr [rbp - 0x190]
    r10 = t239;

    // 0x1424d7439: mov r9, rsi
    r9 = v7358;

    // 0x1424d7443: mov r8, r12
    r8 = v7390;

    // 0x1424d7446: mov rsi, r12
    rsi = v7390;

    // 0x1424d7449: mov rax, qword ptr [rbp - 0x198]
    rax = v3048;

    // 0x1424d7450: imul r8, rax
    r8 = v7783;

    // 0x1424d745e: imul r10, r8
    r10 = t240;

    // 0x1424d746c: imul r12, r8
    r12 = t241;

    // 0x1424d7470: add r10, rax
    r10 = t242;

    // 0x1424d747d: imul r8, rax
    r8 = t243;

    // 0x1424d7481: add r8, r12
    r8 = t244;

    // 0x1424d7484: imul r8, r13
    r8 = t245;

    // 0x1424d7488: add r10, r8
    r10 = t246;

    // 0x1424d748b: sub r12, r8
    r12 = t247;

    // 0x1424d7498: imul r8, rax
    r8 = t248;

    // 0x1424d749c: add r8, r12
    r8 = t249;

    // 0x1424d749f: imul r12, rdx
    r12 = t250;

    // 0x1424d74a3: add r10, r12
    r10 = t251;

    // 0x1424d74a6: sub r8, r12
    r8 = t252;

    // 0x1424d74ad: add r8, r10
    r8 = v7861;

    // 0x1424d74c5: add rbx, r8
    rbx = v7902;

    // 0x1424d74c8: add rbx, r15
    rbx = v7700;

    // 0x1424d74cb: add rbx, r14
    rbx = v7712;

    // 0x1424d74d5: mov r8, rsi
    r8 = v7781;

    // 0x1424d74d8: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v3074;

    // 0x1424d74ff: add rbx, r10
    rbx = v7943;

    // 0x1424d7510: add r8, r14
    r8 = v7957;

    // 0x1424d7517: add rbx, r8
    rbx = v7983;

    // 0x1424d751a: sub r14, r8
    r14 = v7957;

    // 0x1424d752b: mov r10, r14
    r10 = v7995;

    // 0x1424d752e: mov r12, qword ptr [rbp - 0x30]
    r12 = v5791;

    // 0x1424d7536: add r8, r14
    r8 = v7995;

    // 0x1424d7539: sub r8, r10
    r8 = v8017;

    // 0x1424d7540: add rbx, r10
    rbx = v8013;

    // 0x1424d7543: sub r14, r10
    r14 = v7995;

    // 0x1424d7546: add rbx, r8
    rbx = v8033;

    // 0x1424d7549: sub r14, r8
    r14 = v8045;

    // 0x1424d754c: mov rcx, r11
    rcx = v6930;

    // 0x1424d7553: mov rax, r11
    rax = v6930;

    // 0x1424d7556: mov r11, qword ptr [rbp - 0x10]
    r11 = v6451;

    // 0x1424d755a: or rax, r11
    rax = v8084;

    // 0x1424d7561: add r14, rbx
    r14 = v8053;

    // 0x1424d756b: mov rbx, qword ptr [rbp - 0x1a8]
    rbx = v3087;

    // 0x1424d7592: add rax, rbx
    rax = v8116;

    // 0x1424d75a3: add r8, r10
    r8 = v8130;

    // 0x1424d75aa: add rax, r8
    rax = v8156;

    // 0x1424d75ad: sub r10, r8
    r10 = v8130;

    // 0x1424d75c2: add r8, r10
    r8 = v8168;

    // 0x1424d75c5: add rax, rdx
    rax = v8182;

    // 0x1424d75c8: sub r8, rdx
    r8 = v8186;

    // 0x1424d75cf: add r8, rax
    r8 = v8194;

    // 0x1424d75d2: mov rbx, qword ptr [rbp - 0x1b0]
    rbx = v3126;

    // 0x1424d75ea: mov r10, qword ptr [rbp - 0x1b8]
    r10 = v3113;

    // 0x1424d760b: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4548;

    // 0x1424d7612: or rcx, qword ptr [rbp - 0x178]
    rcx = t253;

    // 0x1424d7625: mov rax, qword ptr [rbp - 0x70]
    rax = v6595;

    // 0x1424d7634: or rax, rsi
    rax = v8318;

    // 0x1424d7637: or rax, rcx
    rax = t254;

    // 0x1424d763a: or rax, qword ptr [rbp - 0x188]
    rax = t255;

    // 0x1424d7645: mul rdx
    rax = t256;
    rdx = t257;

    // 0x1424d7648: add rdx, r10
    rdx = v8346;

    // 0x1424d764b: add rax, qword ptr [rbp - 0xc8]
    rax = t258;

    // 0x1424d7652: adc rdx, qword ptr [rbp - 0xc0]
    rdx = t259;

    // 0x1424d7659: mov r14, r9
    r14 = v7766;

    // 0x1424d766a: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3616;

    // 0x1424d7671: or rbx, qword ptr [rbp - 0xe8]
    rbx = v3703;

    // 0x1424d7678: mov rax, qword ptr [rbp - 0xd8]
    rax = v3807;

    // 0x1424d767f: or rax, r13
    rax = v7698;

    // 0x1424d7682: or rbx, rax
    rbx = v8409;

    // 0x1424d7693: mov r10, qword ptr [rbp - 0x1c0]
    r10 = v3139;

    // 0x1424d769a: imul r9, r10
    r9 = t260;

    // 0x1424d769e: imul rbx, r10
    rbx = t261;

    // 0x1424d76ac: mov rax, rbx
    rax = v8433;

    // 0x1424d76af: imul rax, rdx
    rax = t262;

    // 0x1424d76b3: add rax, r9
    rax = t263;

    // 0x1424d76b6: imul rbx, r8
    rbx = t264;

    // 0x1424d76ba: mov r8, r10
    r8 = v8427;

    // 0x1424d76bd: imul r8, rdx
    r8 = t265;

    // 0x1424d76cb: add r9, r8
    r9 = t266;

    // 0x1424d76ce: add r9, rbx
    r9 = t267;

    // 0x1424d76d1: mov rcx, r12
    rcx = v8011;

    // 0x1424d76d4: imul r9, r12
    r9 = v8473;

    // 0x1424d76d8: add rax, r9
    rax = t268;

    // 0x1424d76db: sub rbx, r9
    rbx = t269;

    // 0x1424d76e8: imul r9, r10
    r9 = t270;

    // 0x1424d76ef: imul rdx, r10
    rdx = t271;

    // 0x1424d7701: add r9, rbx
    r9 = t272;

    // 0x1424d7704: add rdx, rbx
    rdx = t273;

    // 0x1424d7707: mov r15, qword ptr [rbp - 0x28]
    r15 = v6081;

    // 0x1424d770f: add r8, rdx
    r8 = t274;

    // 0x1424d7712: sub r8, r9
    r8 = v8551;

    // 0x1424d771f: add rbx, r8
    rbx = t275;

    // 0x1424d772c: mov r10, qword ptr [rbp - 0x1c8]
    r10 = v3100;

    // 0x1424d7733: imul r8, r10
    r8 = t276;

    // 0x1424d7737: add r10, rdx
    r10 = t277;

    // 0x1424d773a: add r8, rdx
    r8 = t278;

    // 0x1424d773d: add rax, r9
    rax = v8487;

    // 0x1424d7740: sub r10, r9
    r10 = v8585;

    // 0x1424d7743: sub r8, r9
    r8 = v8593;

    // 0x1424d7746: mov r12, qword ptr [rbp - 0x18]
    r12 = v6201;

    // 0x1424d774a: imul rbx, r12
    rbx = t279;

    // 0x1424d774e: add rax, rbx
    rax = t280;

    // 0x1424d7751: sub r10, rbx
    r10 = t281;

    // 0x1424d7754: sub r8, rbx
    r8 = t282;

    // 0x1424d7757: imul r10, r11
    r10 = v8639;

    // 0x1424d775b: add rax, r10
    rax = t283;

    // 0x1424d775e: sub r8, r10
    r8 = t284;

    // 0x1424d7761: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6930;

    // 0x1424d7769: add r8, rax
    r8 = v8659;

    // 0x1424d7784: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3824;

    // 0x1424d778b: imul rdx, rbx
    rdx = v8702;

    // 0x1424d778f: mov rsi, qword ptr [rbp - 0x148]
    rsi = v5633;

    // 0x1424d7796: sub rsi, rdx
    rsi = t285;

    // 0x1424d77a3: add rax, rsi
    rax = t286;

    // 0x1424d77a6: imul rax, r13
    rax = t287;

    // 0x1424d77aa: add rax, rdx
    rax = t288;

    // 0x1424d77b7: sub rdx, rax
    rdx = t289;

    // 0x1424d77ba: imul rdx, rcx
    rdx = v8750;

    // 0x1424d77be: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6110;

    // 0x1424d77c2: sub rsi, rax
    rsi = t290;

    // 0x1424d77c5: sub rsi, rdx
    rsi = t291;

    // 0x1424d77d2: add r9, rsi
    r9 = t292;

    // 0x1424d77d9: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6230;

    // 0x1424d77dd: sub rsi, rax
    rsi = t293;

    // 0x1424d77e0: sub rsi, rdx
    rsi = t294;

    // 0x1424d77e3: sub rsi, r9
    rsi = v8804;

    // 0x1424d77f0: add r8, rsi
    r8 = t295;

    // 0x1424d77f3: imul r8, r12
    r8 = t296;

    // 0x1424d77f7: mov r10, qword ptr [rbp - 0x58]
    r10 = v6826;

    // 0x1424d77fb: sub r10, rax
    r10 = t297;

    // 0x1424d77fe: sub r10, rdx
    r10 = t298;

    // 0x1424d7801: sub r10, r9
    r10 = v8844;

    // 0x1424d7804: sub r10, r8
    r10 = t299;

    // 0x1424d7807: mov r11, r10
    r11 = v8860;

    // 0x1424d7814: add r10, r11
    r10 = t300;

    // 0x1424d7817: add rax, qword ptr [rbp - 0xf0]
    rax = t301;

    // 0x1424d781e: add rax, rdx
    rax = t302;

    // 0x1424d7821: add rax, r9
    rax = v8888;

    // 0x1424d7824: add rax, r8
    rax = t303;

    // 0x1424d7831: add rdx, rax
    rdx = t304;

    // 0x1424d7838: add rdx, r10
    rdx = v8914;

    // 0x1424d784c: imul rax, rbx
    rax = v8945;

    // 0x1424d785a: imul r8, rbx
    r8 = v8951;

    // 0x1424d786b: imul rdx, r13
    rdx = t305;

    // 0x1424d786f: sub r8, rdx
    r8 = t306;

    // 0x1424d787c: add r9, r8
    r9 = t307;

    // 0x1424d787f: imul r9, rcx
    r9 = v8981;

    // 0x1424d7883: sub r8, r9
    r8 = t308;

    // 0x1424d7886: mov rcx, r9
    rcx = v8989;

    // 0x1424d7893: add r9, r8
    r9 = t309;

    // 0x1424d789a: sub r8, r9
    r8 = v8993;

    // 0x1424d78a7: add r10, r8
    r10 = t310;

    // 0x1424d78aa: imul r10, r12
    r10 = t311;

    // 0x1424d78ae: sub r8, r10
    r8 = t312;

    // 0x1424d78bb: add r11, r8
    r11 = t313;

    // 0x1424d78be: imul r11, qword ptr [rbp - 0x10]
    r11 = v9049;

    // 0x1424d78c3: sub r8, r11
    r8 = t314;

    // 0x1424d78d0: add rbx, r8
    rbx = t315;

    // 0x1424d78de: add rax, rdx
    rax = t316;

    // 0x1424d78e1: add rax, rcx
    rax = t317;

    // 0x1424d78e4: add rax, r9
    rax = v9099;

    // 0x1424d78e7: add rax, r10
    rax = t318;

    // 0x1424d78ea: add rax, r11
    rax = t319;

    // 0x1424d78ed: add rax, rbx
    rax = v9123;

    // 0x1424d78fa: add rdx, rax
    rdx = t320;

    // 0x1424d78fd: add rdx, qword ptr [rbp - 0x40]
    rdx = t321;

    // 0x1424d7901: mov r12, r14
    r12 = v8374;

    // 0x1424d790b: pop rbp
    rbp = v2057;

    // 0x140436342: mov rsp, r12
    rsp = v9157;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7321;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7587;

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
    rsi = v7762;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7881;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7922;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8097;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8214;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t322;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8681;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v9185;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v9185;

    // 0x140016112: imul r9, r8
    r9 = t323;

    // 0x140016116: mov r10, r9
    r10 = v9302;

    // 0x140016119: shr r10, 0x20
    r10 = t324;

    // 0x14001611d: mov rcx, r9
    rcx = v9302;

    // 0x140016120: shr rcx, 0x3c
    rcx = t325;

    // 0x140016124: shr r10, cl
    r10 = t326;

    // 0x140016127: xor r10, r9
    r10 = t327;

    // 0x14001612a: imul r10, r8
    r10 = t328;

    // 0x14001612e: xor r10, rax
    r10 = t329;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t330;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t331;

    // 0x140016155: xor rcx, rax
    rcx = t332;

    // 0x140016158: xor rcx, rdx
    rcx = t333;

    // 0x140016165: imul rax, r10
    rax = t334;

    // 0x140016170: sub rdx, rax
    rdx = t335;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t336;
    *(uint8_t*)0x7fff001fee4e = t337;
    *(uint8_t*)0x7fff001fee4d = t338;
    *(uint8_t*)0x7fff001fee4c = t339;
    *(uint8_t*)0x7fff001fee4b = t340;
    *(uint8_t*)0x7fff001fee4a = t341;
    *(uint8_t*)0x7fff001fee49 = t342;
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
    *(uint8_t*)0x7fff001fee77 = t343;
    *(uint8_t*)0x7fff001fee76 = t344;
    *(uint8_t*)0x7fff001fee75 = t345;
    *(uint8_t*)0x7fff001fee74 = t346;
    *(uint8_t*)0x7fff001fee73 = t347;
    *(uint8_t*)0x7fff001fee72 = t348;
    *(uint8_t*)0x7fff001fee71 = t349;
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
    *(uint8_t*)0x7fff001fee97 = t350;
    *(uint8_t*)0x7fff001fee96 = t351;
    *(uint8_t*)0x7fff001fee95 = t352;
    *(uint8_t*)0x7fff001fee94 = t353;
    *(uint8_t*)0x7fff001fee93 = t354;
    *(uint8_t*)0x7fff001fee92 = t355;
    *(uint8_t*)0x7fff001fee91 = t356;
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
    *(uint8_t*)0x7fff001feecf = t357;
    *(uint8_t*)0x7fff001feece = t358;
    *(uint8_t*)0x7fff001feecd = t359;
    *(uint8_t*)0x7fff001feecc = t360;
    *(uint8_t*)0x7fff001feecb = t361;
    *(uint8_t*)0x7fff001feeca = t362;
    *(uint8_t*)0x7fff001feec9 = t363;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t364;
    *(uint8_t*)0x7fff001fee26 = t365;
    *(uint8_t*)0x7fff001fee25 = t366;
    *(uint8_t*)0x7fff001fee24 = t367;
    *(uint8_t*)0x7fff001fee23 = t368;
    *(uint8_t*)0x7fff001fee22 = t369;
    *(uint8_t*)0x7fff001fee21 = t370;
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
    *(uint8_t*)0x7fff001fef2f = t371;
    *(uint8_t*)0x7fff001fef2e = t372;
    *(uint8_t*)0x7fff001fef2d = t373;
    *(uint8_t*)0x7fff001fef2c = t374;
    *(uint8_t*)0x7fff001fef2b = t375;
    *(uint8_t*)0x7fff001fef2a = t376;
    *(uint8_t*)0x7fff001fef29 = t377;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t378;
    *(uint8_t*)0x7fff001fef3e = t379;
    *(uint8_t*)0x7fff001fef3d = t380;
    *(uint8_t*)0x7fff001fef3c = t381;
    *(uint8_t*)0x7fff001fef3b = t382;
    *(uint8_t*)0x7fff001fef3a = t383;
    *(uint8_t*)0x7fff001fef39 = t384;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t385;
    *(uint8_t*)0x7fff001fef46 = t386;
    *(uint8_t*)0x7fff001fef45 = t387;
    *(uint8_t*)0x7fff001fef44 = t388;
    *(uint8_t*)0x7fff001fef43 = t389;
    *(uint8_t*)0x7fff001fef42 = t390;
    *(uint8_t*)0x7fff001fef41 = t391;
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
    *(uint8_t*)0x7fff001fef67 = t392;
    *(uint8_t*)0x7fff001fef66 = t393;
    *(uint8_t*)0x7fff001fef65 = t394;
    *(uint8_t*)0x7fff001fef64 = t395;
    *(uint8_t*)0x7fff001fef63 = t396;
    *(uint8_t*)0x7fff001fef62 = t397;
    *(uint8_t*)0x7fff001fef61 = t398;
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
    *(uint8_t*)0x7fff001fef97 = t399;
    *(uint8_t*)0x7fff001fef96 = t400;
    *(uint8_t*)0x7fff001fef95 = t401;
    *(uint8_t*)0x7fff001fef94 = t402;
    *(uint8_t*)0x7fff001fef93 = t403;
    *(uint8_t*)0x7fff001fef92 = t404;
    *(uint8_t*)0x7fff001fef91 = t405;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t406;
    *(uint8_t*)0x7fff001fef9e = t407;
    *(uint8_t*)0x7fff001fef9d = t408;
    *(uint8_t*)0x7fff001fef9c = t409;
    *(uint8_t*)0x7fff001fef9b = t410;
    *(uint8_t*)0x7fff001fef9a = t411;
    *(uint8_t*)0x7fff001fef99 = t412;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t413;
    *(uint8_t*)0x7fff001fefb6 = t414;
    *(uint8_t*)0x7fff001fefb5 = t415;
    *(uint8_t*)0x7fff001fefb4 = t416;
    *(uint8_t*)0x7fff001fefb3 = t417;
    *(uint8_t*)0x7fff001fefb2 = t418;
    *(uint8_t*)0x7fff001fefb1 = t419;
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

    // 0x14039478e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14189c887: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14189c898: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1424d63ec: push rbp
    *(uint8_t*)0x7fff001fee37 = t392;
    *(uint8_t*)0x7fff001fee36 = t393;
    *(uint8_t*)0x7fff001fee35 = t394;
    *(uint8_t*)0x7fff001fee34 = t395;
    *(uint8_t*)0x7fff001fee33 = t396;
    *(uint8_t*)0x7fff001fee32 = t397;
    *(uint8_t*)0x7fff001fee31 = t398;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1424d63fb: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xee;
    *(uint8_t*)0x7fff001fed46 = 0x57;
    *(uint8_t*)0x7fff001fed45 = 0x74;
    *(uint8_t*)0x7fff001fed44 = 0xed;
    *(uint8_t*)0x7fff001fed43 = 0xce;
    *(uint8_t*)0x7fff001fed42 = 0xee;
    *(uint8_t*)0x7fff001fed41 = 0xd7;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x1424d6407: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t420;
    *(uint8_t*)0x7fff001fedf6 = t421;
    *(uint8_t*)0x7fff001fedf5 = t422;
    *(uint8_t*)0x7fff001fedf4 = t423;
    *(uint8_t*)0x7fff001fedf3 = t424;
    *(uint8_t*)0x7fff001fedf2 = t425;
    *(uint8_t*)0x7fff001fedf1 = t426;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x1424d641f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x92ee49276af0b05e;

    // 0x1424d6428: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2837;

    // 0x1424d6436: cmp r15, rax
    *(bytes<0>*)<sym> = 0x92ee49276af0b05d;

    // 0x1424d643c: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1424d644b: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2bd31ac7a2226b2a;

    // 0x1424d646d: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2885;

    // 0x1424d649e: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v2958;

    // 0x1424d64af: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2977;

    // 0x1424d64b8: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t427;
    *(uint8_t*)0x7fff001fecb6 = t428;
    *(uint8_t*)0x7fff001fecb5 = t429;
    *(uint8_t*)0x7fff001fecb4 = t430;
    *(uint8_t*)0x7fff001fecb3 = t431;
    *(uint8_t*)0x7fff001fecb2 = t432;
    *(uint8_t*)0x7fff001fecb1 = t433;
    *(uint64_t*)0x7fff001fecb0 = v2996;

    // 0x1424d64c4: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t434;
    *(uint8_t*)0x7fff001fecce = t435;
    *(uint8_t*)0x7fff001feccd = t436;
    *(uint8_t*)0x7fff001feccc = t437;
    *(uint8_t*)0x7fff001feccb = t438;
    *(uint8_t*)0x7fff001fecca = t439;
    *(uint8_t*)0x7fff001fecc9 = t440;
    *(uint64_t*)0x7fff001fecc8 = v3009;

    // 0x1424d64d3: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t441;
    *(uint8_t*)0x7fff001feca6 = t442;
    *(uint8_t*)0x7fff001feca5 = t443;
    *(uint8_t*)0x7fff001feca4 = t444;
    *(uint8_t*)0x7fff001feca3 = t445;
    *(uint8_t*)0x7fff001feca2 = t446;
    *(uint8_t*)0x7fff001feca1 = t447;
    *(uint64_t*)0x7fff001feca0 = v3022;

    // 0x1424d64e2: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v3035;

    // 0x1424d64f1: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t448;
    *(uint8_t*)0x7fff001fec9e = t449;
    *(uint8_t*)0x7fff001fec9d = t450;
    *(uint8_t*)0x7fff001fec9c = t451;
    *(uint8_t*)0x7fff001fec9b = t452;
    *(uint8_t*)0x7fff001fec9a = t453;
    *(uint8_t*)0x7fff001fec99 = t454;
    *(uint64_t*)0x7fff001fec98 = v3048;

    // 0x1424d6500: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3061;

    // 0x1424d650f: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3074;

    // 0x1424d651e: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3087;

    // 0x1424d652d: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = t455;
    *(uint8_t*)0x7fff001fec6e = t456;
    *(uint8_t*)0x7fff001fec6d = t457;
    *(uint8_t*)0x7fff001fec6c = t458;
    *(uint8_t*)0x7fff001fec6b = t459;
    *(uint8_t*)0x7fff001fec6a = t460;
    *(uint8_t*)0x7fff001fec69 = t461;
    *(uint64_t*)0x7fff001fec68 = v3100;

    // 0x1424d653c: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3113;

    // 0x1424d654b: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3126;

    // 0x1424d655a: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = t462;
    *(uint8_t*)0x7fff001fec76 = t463;
    *(uint8_t*)0x7fff001fec75 = t464;
    *(uint8_t*)0x7fff001fec74 = t465;
    *(uint8_t*)0x7fff001fec73 = t466;
    *(uint8_t*)0x7fff001fec72 = t467;
    *(uint8_t*)0x7fff001fec71 = t468;
    *(uint64_t*)0x7fff001fec70 = v3139;

    // 0x1424d6583: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t469;
    *(uint8_t*)0x7fff001fee1e = t470;
    *(uint8_t*)0x7fff001fee1d = t471;
    *(uint8_t*)0x7fff001fee1c = t472;
    *(uint8_t*)0x7fff001fee1b = t473;
    *(uint8_t*)0x7fff001fee1a = t474;
    *(uint8_t*)0x7fff001fee19 = t475;
    *(uint64_t*)0x7fff001fee18 = v3164;

    // 0x1424d6594: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3152;

    // 0x1424d659f: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t476;
    *(uint8_t*)0x7fff001fedee = t477;
    *(uint8_t*)0x7fff001feded = t478;
    *(uint8_t*)0x7fff001fedec = t479;
    *(uint8_t*)0x7fff001fedeb = t480;
    *(uint8_t*)0x7fff001fedea = t481;
    *(uint8_t*)0x7fff001fede9 = t482;
    *(uint64_t*)0x7fff001fede8 = v3156;

    // 0x1424d65a7: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t483;
    *(uint8_t*)0x7fff001fedfe = t484;
    *(uint8_t*)0x7fff001fedfd = t485;
    *(uint8_t*)0x7fff001fedfc = t486;
    *(uint8_t*)0x7fff001fedfb = t487;
    *(uint8_t*)0x7fff001fedfa = t488;
    *(uint8_t*)0x7fff001fedf9 = t489;
    *(uint64_t*)0x7fff001fedf8 = v3226;

    // 0x1424d65ab: add ecx, edx
    *(bytes<0>*)<sym> = t490;

    // 0x1424d65af: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d65c0: cmp rax, 8
    *(bytes<0>*)<sym> = t491;

    // 0x1424d65c4: adc edx, ecx
    *(bytes<0>*)<sym> = t492;

    // 0x1424d65fc: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0xaf;
    *(uint8_t*)0x7fff001fede6 = 0xee;
    *(uint8_t*)0x7fff001fede5 = 0xc9;
    *(uint8_t*)0x7fff001fede4 = 0x44;
    *(uint8_t*)0x7fff001fede3 = 0x2f;
    *(uint8_t*)0x7fff001fede2 = 0x24;
    *(uint8_t*)0x7fff001fede1 = 0x8b;
    *(uint64_t*)0x7fff001fede0 = v2818;

    // 0x1424d6688: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x1424d66e4: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3616;

    // 0x1424d672c: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3703;

    // 0x1424d6776: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d677c: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3807;

    // 0x1424d678d: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3824;

    // 0x1424d67a1: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v3423;

    // 0x1424d67b6: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v3895;

    // 0x1424d67c1: add eax, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t490;

    // 0x1424d67db: cmp qword ptr [rbp - 0x18], rcx
    *(bytes<0>*)<sym> = t493;

    // 0x1424d67ee: cmp rcx, 8
    *(bytes<0>*)<sym> = t494;

    // 0x1424d67f2: adc esi, eax
    *(bytes<0>*)<sym> = t495;

    // 0x1424d67fe: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t496;
    *(uint8_t*)0x7fff001fedd6 = t497;
    *(uint8_t*)0x7fff001fedd5 = t498;
    *(uint8_t*)0x7fff001fedd4 = t499;
    *(uint8_t*)0x7fff001fedd3 = t500;
    *(uint8_t*)0x7fff001fedd2 = t501;
    *(uint8_t*)0x7fff001fedd1 = t502;
    *(uint64_t*)0x7fff001fedd0 = v4003;

    // 0x1424d6815: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t503;
    *(uint8_t*)0x7fff001fecf6 = t504;
    *(uint8_t*)0x7fff001fecf5 = t505;
    *(uint8_t*)0x7fff001fecf4 = t506;
    *(uint8_t*)0x7fff001fecf3 = t507;
    *(uint8_t*)0x7fff001fecf2 = t508;
    *(uint8_t*)0x7fff001fecf1 = t509;
    *(uint64_t*)0x7fff001fecf0 = v4027;

    // 0x1424d681c: mov ecx, r10d
    *(bytes<0>*)<sym> = t510;

    // 0x1424d6822: lea eax, [r10 + r8]
    *(bytes<0>*)<sym> = t511;

    // 0x1424d6828: lea esi, [rcx + rcx]
    *(bytes<0>*)<sym> = t512;

    // 0x1424d6840: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t513;
    *(uint8_t*)0x7fff001fee16 = t514;
    *(uint8_t*)0x7fff001fee15 = t515;
    *(uint8_t*)0x7fff001fee14 = t516;
    *(uint8_t*)0x7fff001fee13 = t517;
    *(uint8_t*)0x7fff001fee12 = t518;
    *(uint8_t*)0x7fff001fee11 = t519;
    *(uint64_t*)0x7fff001fee10 = v4080;

    // 0x1424d6844: mov esi, r8d
    *(bytes<0>*)<sym> = t520;

    // 0x1424d6852: mov edi, r8d
    *(bytes<0>*)<sym> = t520;

    // 0x1424d685c: cmp dl, sil
    *(bytes<0>*)<sym> = t521;

    // 0x1424d6864: cmp dl, al
    *(bytes<0>*)<sym> = t522;

    // 0x1424d6870: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = t523;
    *(uint8_t*)0x7fff001fee2f = t523;

    // 0x1424d6908: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4357;

    // 0x1424d6950: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4444;

    // 0x1424d699a: cmp r10, rcx
    *(bytes<0>*)<sym> = t524;

    // 0x1424d69a0: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4548;

    // 0x1424d69af: and ecx, eax
    *(bytes<0>*)<sym> = t525;

    // 0x1424d69ce: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t526;
    *(uint8_t*)0x7fff001fedc6 = t527;
    *(uint8_t*)0x7fff001fedc5 = t528;
    *(uint8_t*)0x7fff001fedc4 = t529;
    *(uint8_t*)0x7fff001fedc3 = t530;
    *(uint8_t*)0x7fff001fedc2 = t531;
    *(uint8_t*)0x7fff001fedc1 = t532;
    *(uint64_t*)0x7fff001fedc0 = v4601;

    // 0x1424d69d9: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t533;
    *(uint8_t*)0x7fff001fedce = t534;
    *(uint8_t*)0x7fff001fedcd = t535;
    *(uint8_t*)0x7fff001fedcc = t536;
    *(uint8_t*)0x7fff001fedcb = t537;
    *(uint8_t*)0x7fff001fedca = t538;
    *(uint8_t*)0x7fff001fedc9 = t539;
    *(uint64_t*)0x7fff001fedc8 = v4622;

    // 0x1424d69ea: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = 0x34;
    *(uint8_t*)0x7fff001fecd6 = 0x5a;
    *(uint8_t*)0x7fff001fecd5 = 0x20;
    *(uint8_t*)0x7fff001fecd4 = 0xf8;
    *(uint8_t*)0x7fff001fecd3 = 0x27;
    *(uint8_t*)0x7fff001fecd2 = 0xf0;
    *(uint8_t*)0x7fff001fecd1 = 0xaa;
    *(uint64_t*)0x7fff001fecd0 = v4639;

    // 0x1424d6a00: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x44;
    *(uint8_t*)0x7fff001fed6e = 0xd9;
    *(uint8_t*)0x7fff001fed6d = 0xef;
    *(uint8_t*)0x7fff001fed6c = 0x43;
    *(uint8_t*)0x7fff001fed6b = 0xd1;
    *(uint8_t*)0x7fff001fed6a = 0x9b;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v4666;

    // 0x1424d6a0b: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xff;
    *(uint8_t*)0x7fff001fed76 = 0xff;
    *(uint8_t*)0x7fff001fed75 = 0xff;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0xff;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0xff;
    *(uint64_t*)0x7fff001fed70 = v4685;

    // 0x1424d6a63: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t540;
    *(uint8_t*)0x7fff001fed16 = t541;
    *(uint8_t*)0x7fff001fed15 = t542;
    *(uint8_t*)0x7fff001fed14 = t543;
    *(uint8_t*)0x7fff001fed13 = t544;
    *(uint8_t*)0x7fff001fed12 = t545;
    *(uint8_t*)0x7fff001fed11 = t546;
    *(uint64_t*)0x7fff001fed10 = v4778;

    // 0x1424d6a84: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4804;

    // 0x1424d6a99: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t547;
    *(uint8_t*)0x7fff001fed26 = t548;
    *(uint8_t*)0x7fff001fed25 = t549;
    *(uint8_t*)0x7fff001fed24 = t550;
    *(uint8_t*)0x7fff001fed23 = t551;
    *(uint8_t*)0x7fff001fed22 = t552;
    *(uint8_t*)0x7fff001fed21 = t553;
    *(uint64_t*)0x7fff001fed20 = v4845;

    // 0x1424d6aa7: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t554;
    *(uint8_t*)0x7fff001fee1e = t555;
    *(uint8_t*)0x7fff001fee1d = t556;
    *(uint8_t*)0x7fff001fee1c = t557;
    *(uint8_t*)0x7fff001fee1b = t558;
    *(uint8_t*)0x7fff001fee1a = t559;
    *(uint8_t*)0x7fff001fee19 = t560;
    *(uint64_t*)0x7fff001fee18 = v4577;

    // 0x1424d6ab2: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t561;
    *(uint8_t*)0x7fff001fedde = t562;
    *(uint8_t*)0x7fff001feddd = t563;
    *(uint8_t*)0x7fff001feddc = t564;
    *(uint8_t*)0x7fff001feddb = t565;
    *(uint8_t*)0x7fff001fedda = t566;
    *(uint8_t*)0x7fff001fedd9 = t567;
    *(uint64_t*)0x7fff001fedd8 = v4885;

    // 0x1424d6add: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0xd7;
    *(uint8_t*)0x7fff001fed06 = 0xb6;
    *(uint8_t*)0x7fff001fed05 = 0xe;
    *(uint8_t*)0x7fff001fed04 = 0xb4;
    *(uint8_t*)0x7fff001fed03 = 0xd0;
    *(uint8_t*)0x7fff001fed02 = 0xd4;
    *(uint8_t*)0x7fff001fed01 = 0x49;
    *(uint64_t*)0x7fff001fed00 = v4923;

    // 0x1424d6ae7: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t568;
    *(uint8_t*)0x7fff001fed2e = t569;
    *(uint8_t*)0x7fff001fed2d = t570;
    *(uint8_t*)0x7fff001fed2c = t571;
    *(uint8_t*)0x7fff001fed2b = t572;
    *(uint8_t*)0x7fff001fed2a = t573;
    *(uint8_t*)0x7fff001fed29 = t574;
    *(uint64_t*)0x7fff001fed28 = v4942;

    // 0x1424d6af1: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = t575;
    *(uint8_t*)0x7fff001fed36 = t576;
    *(uint8_t*)0x7fff001fed35 = t577;
    *(uint8_t*)0x7fff001fed34 = t578;
    *(uint8_t*)0x7fff001fed33 = t579;
    *(uint8_t*)0x7fff001fed32 = t580;
    *(uint8_t*)0x7fff001fed31 = t581;
    *(uint64_t*)0x7fff001fed30 = v4961;

    // 0x1424d6afb: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t582;
    *(uint8_t*)0x7fff001fed0e = t583;
    *(uint8_t*)0x7fff001fed0d = t584;
    *(uint8_t*)0x7fff001fed0c = t585;
    *(uint8_t*)0x7fff001fed0b = t586;
    *(uint8_t*)0x7fff001fed0a = t587;
    *(uint8_t*)0x7fff001fed09 = t588;
    *(uint64_t*)0x7fff001fed08 = v4980;

    // 0x1424d6b42: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t589;
    *(uint8_t*)0x7fff001fedae = t590;
    *(uint8_t*)0x7fff001fedad = t591;
    *(uint8_t*)0x7fff001fedac = t592;
    *(uint8_t*)0x7fff001fedab = t593;
    *(uint8_t*)0x7fff001fedaa = t594;
    *(uint8_t*)0x7fff001feda9 = t595;
    *(uint64_t*)0x7fff001feda8 = v5062;

    // 0x1424d6bb6: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x1;
    *(uint8_t*)0x7fff001fedf9 = 0x60;
    *(uint64_t*)0x7fff001fedf8 = v5196;

    // 0x1424d6bf3: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0xf1;
    *(uint8_t*)0x7fff001fece6 = 0xf9;
    *(uint8_t*)0x7fff001fece5 = 0x35;
    *(uint8_t*)0x7fff001fece4 = 0xfd;
    *(uint8_t*)0x7fff001fece3 = 0x6a;
    *(uint8_t*)0x7fff001fece2 = 0x9e;
    *(uint8_t*)0x7fff001fece1 = 0x1c;
    *(uint64_t*)0x7fff001fece0 = v5270;

    // 0x1424d6c80: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t596;
    *(uint8_t*)0x7fff001fed1e = t597;
    *(uint8_t*)0x7fff001fed1d = t598;
    *(uint8_t*)0x7fff001fed1c = t599;
    *(uint8_t*)0x7fff001fed1b = t600;
    *(uint8_t*)0x7fff001fed1a = t601;
    *(uint8_t*)0x7fff001fed19 = t602;
    *(uint64_t*)0x7fff001fed18 = v5437;

    // 0x1424d6ce1: cmp rdi, rcx
    *(bytes<0>*)<sym> = t603;

    // 0x1424d6d0f: and r9d, r11d
    *(bytes<0>*)<sym> = t604;

    // 0x1424d6d15: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t605;
    *(uint8_t*)0x7fff001fed86 = t606;
    *(uint8_t*)0x7fff001fed85 = t607;
    *(uint8_t*)0x7fff001fed84 = t608;
    *(uint8_t*)0x7fff001fed83 = t609;
    *(uint8_t*)0x7fff001fed82 = t610;
    *(uint8_t*)0x7fff001fed81 = t611;
    *(uint64_t*)0x7fff001fed80 = v5602;

    // 0x1424d6d26: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t612;
    *(uint8_t*)0x7fff001fecee = t613;
    *(uint8_t*)0x7fff001feced = t614;
    *(uint8_t*)0x7fff001fecec = t615;
    *(uint8_t*)0x7fff001feceb = t616;
    *(uint8_t*)0x7fff001fecea = t617;
    *(uint8_t*)0x7fff001fece9 = t618;
    *(uint64_t*)0x7fff001fece8 = v5633;

    // 0x1424d6dad: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5791;

    // 0x1424d6dd5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x4e48f28648826ca4;

    // 0x1424d6e1a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xa10a4ce695c44690;

    // 0x1424d6e2e: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5937;

    // 0x1424d6e81: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x96ef19c718c872c1;

    // 0x1424d6eb6: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6081;

    // 0x1424d6ec4: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x46;
    *(uint8_t*)0x7fff001fedbe = 0x75;
    *(uint8_t*)0x7fff001fedbd = 0x3a;
    *(uint8_t*)0x7fff001fedbc = 0x35;
    *(uint8_t*)0x7fff001fedbb = 0x47;
    *(uint8_t*)0x7fff001fedba = 0xc7;
    *(uint8_t*)0x7fff001fedb9 = 0xc3;
    *(uint64_t*)0x7fff001fedb8 = v6110;

    // 0x1424d6f0b: and ecx, r13d
    *(bytes<0>*)<sym> = t619;

    // 0x1424d6f0e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t620;
    *(uint8_t*)0x7fff001fee1e = t621;
    *(uint8_t*)0x7fff001fee1d = t622;
    *(uint8_t*)0x7fff001fee1c = t623;
    *(uint8_t*)0x7fff001fee1b = t624;
    *(uint8_t*)0x7fff001fee1a = t625;
    *(uint8_t*)0x7fff001fee19 = t626;
    *(uint64_t*)0x7fff001fee18 = v6201;

    // 0x1424d6f1c: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t627;
    *(uint8_t*)0x7fff001fedee = t628;
    *(uint8_t*)0x7fff001feded = t629;
    *(uint8_t*)0x7fff001fedec = t630;
    *(uint8_t*)0x7fff001fedeb = t631;
    *(uint8_t*)0x7fff001fedea = t632;
    *(uint8_t*)0x7fff001fede9 = t633;
    *(uint64_t*)0x7fff001fede8 = v6230;

    // 0x1424d6f2a: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t634;
    *(uint8_t*)0x7fff001fed3e = t635;
    *(uint8_t*)0x7fff001fed3d = t636;
    *(uint8_t*)0x7fff001fed3c = t637;
    *(uint8_t*)0x7fff001fed3b = t638;
    *(uint8_t*)0x7fff001fed3a = t639;
    *(uint8_t*)0x7fff001fed39 = t640;
    *(uint64_t*)0x7fff001fed38 = v6138;

    // 0x1424d6f4c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t641;
    *(uint8_t*)0x7fff001fee16 = t642;
    *(uint8_t*)0x7fff001fee15 = t643;
    *(uint8_t*)0x7fff001fee14 = t644;
    *(uint8_t*)0x7fff001fee13 = t645;
    *(uint8_t*)0x7fff001fee12 = t646;
    *(uint8_t*)0x7fff001fee11 = t647;
    *(uint64_t*)0x7fff001fee10 = v6303;

    // 0x1424d6fcf: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6451;

    // 0x1424d6fe4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xecb4bee466d24161;

    // 0x1424d704a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x13912c27cac4c455;

    // 0x1424d7053: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6595;

    // 0x1424d709c: movups xmmword ptr [rcx + rbx], xmm0
    *(uint8_t*)0x7fff001fed9f = 0xff;
    *(uint8_t*)0x7fff001fed9e = 0xff;
    *(uint8_t*)0x7fff001fed9d = 0xff;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0xff;
    *(uint8_t*)0x7fff001fed9a = 0xff;
    *(uint8_t*)0x7fff001fed99 = 0xff;
    *(uint8_t*)0x7fff001fed98 = 0xff;
    *(uint128_t*)0x7fff001fed90 = 0xffffffffffffffff44d9ef43d19bf084;

    // 0x1424d70bf: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x6cb29beb9cf64b9;

    // 0x1424d70c9: mov dword ptr [rbp - 0x68], esi
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1424d7103: mov qword ptr [rcx + rbx], r13
    *(uint8_t*)0x7fff001fed97 = 0xd7;
    *(uint8_t*)0x7fff001fed96 = 0xb6;
    *(uint8_t*)0x7fff001fed95 = 0xe;
    *(uint8_t*)0x7fff001fed94 = 0xb4;
    *(uint8_t*)0x7fff001fed93 = 0xd0;
    *(uint8_t*)0x7fff001fed92 = 0xd4;
    *(uint8_t*)0x7fff001fed91 = 0x49;
    *(uint64_t*)0x7fff001fed90 = v6800;

    // 0x1424d7111: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0xf2;
    *(uint8_t*)0x7fff001fedde = 0x44;
    *(uint8_t*)0x7fff001feddd = 0x5;
    *(uint8_t*)0x7fff001feddc = 0x9b;
    *(uint8_t*)0x7fff001feddb = 0xed;
    *(uint8_t*)0x7fff001fedda = 0xe7;
    *(uint8_t*)0x7fff001fedd9 = 0x47;
    *(uint64_t*)0x7fff001fedd8 = v6826;

    // 0x1424d716a: shr eax, cl
    *(bytes<0>*)<sym> = t648;

    // 0x1424d7217: and edi, 0x1f71576
    *(bytes<0>*)<sym> = t649;

    // 0x1424d7220: cmp rdx, rbx
    *(bytes<0>*)<sym> = t650;

    // 0x1424d7227: or r10d, edi
    *(bytes<0>*)<sym> = t651;

    // 0x1424d722a: cmp rbx, r8
    *(bytes<0>*)<sym> = t652;

    // 0x1424d723f: adc esi, 0
    *(bytes<0>*)<sym> = t653;

    // 0x1424d724d: mov qword ptr [r9 + r8], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v7202;

    // 0x1424d7251: sub esi, r10d
    *(bytes<0>*)<sym> = t654;

    // 0x1424d7254: add esi, 0xfb8abb
    *(bytes<0>*)<sym> = t655;

    // 0x1424d72a6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t656;
    *(uint8_t*)0x7fff001fedf6 = t657;
    *(uint8_t*)0x7fff001fedf5 = t658;
    *(uint8_t*)0x7fff001fedf4 = t659;
    *(uint8_t*)0x7fff001fedf3 = t660;
    *(uint8_t*)0x7fff001fedf2 = t661;
    *(uint8_t*)0x7fff001fedf1 = t662;
    *(uint64_t*)0x7fff001fedf0 = v7339;

    // 0x1424d72b1: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001fee47 = t656;
    *(uint8_t*)0x7fff001fee46 = t657;
    *(uint8_t*)0x7fff001fee45 = t658;
    *(uint8_t*)0x7fff001fee44 = t659;
    *(uint8_t*)0x7fff001fee43 = t660;
    *(uint8_t*)0x7fff001fee42 = t661;
    *(uint8_t*)0x7fff001fee41 = t662;
    *(uint64_t*)0x7fff001fee40 = v7339;

    // 0x1424d72b4: mov qword ptr [rsi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t663;
    *(uint8_t*)0x7fff001fee4e = t664;
    *(uint8_t*)0x7fff001fee4d = t665;
    *(uint8_t*)0x7fff001fee4c = t666;
    *(uint8_t*)0x7fff001fee4b = t667;
    *(uint8_t*)0x7fff001fee4a = t668;
    *(uint8_t*)0x7fff001fee49 = t669;
    *(uint64_t*)0x7fff001fee48 = v7321;

    // 0x1424d7386: mov qword ptr [rsi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t670;
    *(uint8_t*)0x7fff001fee76 = t671;
    *(uint8_t*)0x7fff001fee75 = t672;
    *(uint8_t*)0x7fff001fee74 = t673;
    *(uint8_t*)0x7fff001fee73 = t674;
    *(uint8_t*)0x7fff001fee72 = t675;
    *(uint8_t*)0x7fff001fee71 = t676;
    *(uint64_t*)0x7fff001fee70 = v7587;

    // 0x1424d743c: mov qword ptr [rsi + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t677;
    *(uint8_t*)0x7fff001feece = t678;
    *(uint8_t*)0x7fff001feecd = t679;
    *(uint8_t*)0x7fff001feecc = t680;
    *(uint8_t*)0x7fff001feecb = t681;
    *(uint8_t*)0x7fff001feeca = t682;
    *(uint8_t*)0x7fff001feec9 = t683;
    *(uint64_t*)0x7fff001feec8 = v7762;

    // 0x1424d74b0: mov qword ptr [r9 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t684;
    *(uint8_t*)0x7fff001fef2e = t685;
    *(uint8_t*)0x7fff001fef2d = t686;
    *(uint8_t*)0x7fff001fef2c = t687;
    *(uint8_t*)0x7fff001fef2b = t688;
    *(uint8_t*)0x7fff001fef2a = t689;
    *(uint8_t*)0x7fff001fef29 = t690;
    *(uint64_t*)0x7fff001fef28 = v7881;

    // 0x1424d74ce: mov qword ptr [r9 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7922;

    // 0x1424d754f: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6930;

    // 0x1424d7564: mov qword ptr [r9 + 0x108], r14
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8097;

    // 0x1424d7604: mov qword ptr [r9 + 0x128], r8
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8214;

    // 0x1424d765c: mov qword ptr [r9 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t691;
    *(uint8_t*)0x7fff001fefae = t692;
    *(uint8_t*)0x7fff001fefad = t693;
    *(uint8_t*)0x7fff001fefac = t694;
    *(uint8_t*)0x7fff001fefab = t695;
    *(uint8_t*)0x7fff001fefaa = t696;
    *(uint8_t*)0x7fff001fefa9 = t697;
    *(uint64_t*)0x7fff001fefa8 = v8366;

    // 0x1424d7663: mov qword ptr [r9 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t698;
    *(uint8_t*)0x7fff001fefa6 = t699;
    *(uint8_t*)0x7fff001fefa5 = t700;
    *(uint8_t*)0x7fff001fefa4 = t701;
    *(uint8_t*)0x7fff001fefa3 = t702;
    *(uint8_t*)0x7fff001fefa2 = t703;
    *(uint8_t*)0x7fff001fefa1 = t704;
    *(uint64_t*)0x7fff001fefa0 = v8358;

    // 0x1424d776c: mov qword ptr [r14 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t705;
    *(uint8_t*)0x7fff001fefb6 = t706;
    *(uint8_t*)0x7fff001fefb5 = t707;
    *(uint8_t*)0x7fff001fefb4 = t708;
    *(uint8_t*)0x7fff001fefb3 = t709;
    *(uint8_t*)0x7fff001fefb2 = t710;
    *(uint8_t*)0x7fff001fefb1 = t711;
    *(uint64_t*)0x7fff001fefb0 = v8681;

    // 0x1424d783b: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t712;
    *(uint8_t*)0x7fff001fefde = t713;
    *(uint8_t*)0x7fff001fefdd = t714;
    *(uint8_t*)0x7fff001fefdc = t715;
    *(uint8_t*)0x7fff001fefdb = t716;
    *(uint8_t*)0x7fff001fefda = t717;
    *(uint8_t*)0x7fff001fefd9 = t718;
    *(uint64_t*)0x7fff001fefd8 = v8926;

    // 0x140436345: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x63;
    *(uint64_t*)0x7fff001fee38 = 0x14043634a;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t719;

    // 0x140436352: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x63;
    *(uint64_t*)0x7fff001feff8 = 0x140436356;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t720;
    *(uint8_t*)0x7fff001feff6 = t721;
    *(uint8_t*)0x7fff001feff5 = t722;
    *(uint8_t*)0x7fff001feff4 = t723;
    *(uint8_t*)0x7fff001feff3 = t724;
    *(uint8_t*)0x7fff001feff2 = t725;
    *(uint8_t*)0x7fff001feff1 = t726;
    *(uint64_t*)0x7fff001feff0 = v9205;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t727;
    *(uint8_t*)0x7fff001fefee = t728;
    *(uint8_t*)0x7fff001fefed = t729;
    *(uint8_t*)0x7fff001fefec = t730;
    *(uint8_t*)0x7fff001fefeb = t731;
    *(uint8_t*)0x7fff001fefea = t732;
    *(uint8_t*)0x7fff001fefe9 = t733;
    *(uint64_t*)0x7fff001fefe8 = v9235;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0xdb62b4cd9a11eea0: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t734;
    *(uint8_t*)0xe6d82a90af658740 = t734;

    // 0xdb62b4cd9a11eea2: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t735;
    *(uint8_t*)0xe6d82a90af658740 = t735;

    // 0xdb62b4cd9a11eea4: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t736;
    *(uint8_t*)0xe6d82a90af658740 = t736;

    // 0xdb62b4cd9a11eea6: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t737;
    *(uint8_t*)0xe6d82a90af658740 = t737;

    // 0xdb62b4cd9a11eea8: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t738;
    *(uint8_t*)0xe6d82a90af658740 = t738;

    // 0xdb62b4cd9a11eeaa: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t739;
    *(uint8_t*)0xe6d82a90af658740 = t739;

    // 0xdb62b4cd9a11eeac: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t740;
    *(uint8_t*)0xe6d82a90af658740 = t740;

    // 0xdb62b4cd9a11eeae: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t741;
    *(uint8_t*)0xe6d82a90af658740 = t741;

    // 0xdb62b4cd9a11eeb0: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t742;
    *(uint8_t*)0xe6d82a90af658740 = t742;

    // 0xdb62b4cd9a11eeb2: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t743;
    *(uint8_t*)0xe6d82a90af658740 = t743;

    // 0xdb62b4cd9a11eeb4: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t744;
    *(uint8_t*)0xe6d82a90af658740 = t744;

    // 0xdb62b4cd9a11eeb6: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t745;
    *(uint8_t*)0xe6d82a90af658740 = t745;

    // 0xdb62b4cd9a11eeb8: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t746;
    *(uint8_t*)0xe6d82a90af658740 = t746;

    // 0xdb62b4cd9a11eeba: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t747;
    *(uint8_t*)0xe6d82a90af658740 = t747;

    // 0xdb62b4cd9a11eebc: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t748;
    *(uint8_t*)0xe6d82a90af658740 = t748;

    // 0xdb62b4cd9a11eebe: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t749;
    *(uint8_t*)0xe6d82a90af658740 = t749;

    // 0xdb62b4cd9a11eec0: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t750;
    *(uint8_t*)0xe6d82a90af658740 = t750;

    // 0xdb62b4cd9a11eec2: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t751;
    *(uint8_t*)0xe6d82a90af658740 = t751;

    // 0xdb62b4cd9a11eec4: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t752;
    *(uint8_t*)0xe6d82a90af658740 = t752;

    // 0xdb62b4cd9a11eec6: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t753;
    *(uint8_t*)0xe6d82a90af658740 = t753;

    // 0xdb62b4cd9a11eec8: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t754;
    *(uint8_t*)0xe6d82a90af658740 = t754;

    // 0xdb62b4cd9a11eeca: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t755;
    *(uint8_t*)0xe6d82a90af658740 = t755;

    // 0xdb62b4cd9a11eecc: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t756;
    *(uint8_t*)0xe6d82a90af658740 = t756;

    // 0xdb62b4cd9a11eece: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t757;
    *(uint8_t*)0xe6d82a90af658740 = t757;

    // 0xdb62b4cd9a11eed0: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t758;
    *(uint8_t*)0xe6d82a90af658740 = t758;

    // 0xdb62b4cd9a11eed2: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t759;
    *(uint8_t*)0xe6d82a90af658740 = t759;

    // 0xdb62b4cd9a11eed4: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t760;
    *(uint8_t*)0xe6d82a90af658740 = t760;

    // 0xdb62b4cd9a11eed6: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t761;
    *(uint8_t*)0xe6d82a90af658740 = t761;

    // 0xdb62b4cd9a11eed8: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t762;
    *(uint8_t*)0xe6d82a90af658740 = t762;

    // 0xdb62b4cd9a11eeda: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t763;
    *(uint8_t*)0xe6d82a90af658740 = t763;

    // 0xdb62b4cd9a11eedc: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t764;
    *(uint8_t*)0xe6d82a90af658740 = t764;

    // 0xdb62b4cd9a11eede: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t765;
    *(uint8_t*)0xe6d82a90af658740 = t765;

    // 0xdb62b4cd9a11eee0: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t766;
    *(uint8_t*)0xe6d82a90af658740 = t766;

    // 0xdb62b4cd9a11eee2: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t767;
    *(uint8_t*)0xe6d82a90af658740 = t767;

    // 0xdb62b4cd9a11eee4: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t768;
    *(uint8_t*)0xe6d82a90af658740 = t768;

    // 0xdb62b4cd9a11eee6: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t769;
    *(uint8_t*)0xe6d82a90af658740 = t769;

    // 0xdb62b4cd9a11eee8: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t770;
    *(uint8_t*)0xe6d82a90af658740 = t770;

    // 0xdb62b4cd9a11eeea: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t771;
    *(uint8_t*)0xe6d82a90af658740 = t771;

    // 0xdb62b4cd9a11eeec: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t772;
    *(uint8_t*)0xe6d82a90af658740 = t772;

    // 0xdb62b4cd9a11eeee: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t773;
    *(uint8_t*)0xe6d82a90af658740 = t773;

    // 0xdb62b4cd9a11eef0: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t774;
    *(uint8_t*)0xe6d82a90af658740 = t774;

    // 0xdb62b4cd9a11eef2: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t775;
    *(uint8_t*)0xe6d82a90af658740 = t775;

    // 0xdb62b4cd9a11eef4: add byte ptr [rax], al
    *(uint8_t*)0xe6d82a90af658740 = t776;
    *(uint8_t*)0xe6d82a90af658740 = t776;
```
