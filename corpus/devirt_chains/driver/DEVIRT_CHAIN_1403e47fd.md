# Devirtualized pseudocode — chain driver_1403e47fd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e47fd` |
| seed | `0xd8528096112e9f8f` |
| insns_emulated | `4000` |
| expected_insns | `1333` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x30517eb8e4477d98` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1236 |
| raw mem_writes | 6613 |
| stmts after lifting | 7849 |
| constant-only writes before fold | 6791 |
| constant-only writes after fold  | 6791 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 6069 |
| CSE duplicate RHS avoided | 30 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x30517eb8e447693e
   rcx = 0x7fff001ff040
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x30517eb8e4477d9a
```

## CSE common sub-expressions

```
    t1 = (v3222 * v3075)
    t2 = (v3278 + v3286)
    t3 = (v3809 - v3749)
    t4 = (v3769 * v3075)
    t5 = (v3899 & v3882)
    t6 = (v3895 >> 0x28)
    t7 = zext<?>(v3941)
    t8 = (v3942 << 0x28)
    t9 = (v3952 | v3901)
   t10 = zext<?>(v3968)
   t11 = (v3976 & v3978)
   t12 = zext<?>(v3987)
   t13 = (v3959 >> 0x16)
   t14 = (v3995 & v3978)
   t15 = (v3988 * 0x1758e2)
   t16 = (v4013 << 0x16)
   t17 = (v4002 * 0x346dc)
   t18 = (v4033 << 0x16)
   t19 = (v4002 * 0x1758e2)
   t20 = (v4002 * 0x6594b)
   t21 = (v4074 >> 0x16)
   t22 = (v3980 * 0x1758e2)
   t23 = (v4087 >> 0x16)
   t24 = (v3980 * 0x346dc)
   t25 = (v3980 * 0x6594b)
   t26 = (v4070 << 0x16)
   t27 = (v4104 + v4100)
   t28 = (v4119 & v3591)
   t29 = (v3988 * 0x6594b)
   t30 = concat(0x0, (((~(v4154) & ~(v4158)) == 1) ? 0x1 : 0x0))
   t31 = (v4083 << 0x16)
   t32 = (v4162 + v4111)
   t33 = (v4169 & v4121)
   t34 = concat(0x0, (((~(v4193) & ~(v4197)) == 1) ? 0x1 : 0x0))
   t35 = (v4130 + v4096)
   t36 = (v4201 + v4203)
   t37 = (v4205 + v4015)
   t38 = (v4213 + v4048)
   t39 = (v4221 + v4076)
   t40 = (v4229 + v4089)
   t41 = (v4237 + v4160)
   t42 = (v4245 + v4199)
   t43 = (v4253 & v4121)
   t44 = (v4268 >> 0x14)
   t45 = (v3988 * 0x346dc)
   t46 = (v4009 >> 0x16)
   t47 = (v4299 >> 0x16)
   t48 = (v4048 + v4096)
   t49 = (v4316 & v4308)
   t50 = concat(0x0, (((~(v4334) & ~(v4338)) == 1) ? 0x1 : 0x0))
   t51 = (v4076 + v4203)
   t52 = (v4342 + v4308)
   t53 = (v4350 + v4089)
   t54 = (v4358 + v4160)
   t55 = (v4366 + v4199)
   t56 = (v4015 + v4382)
   t57 = (v4384 & v4392)
   t58 = (v4374 & v4392)
   t59 = concat(0x0, (((~(v4417) & ~(v4421)) == 1) ? 0x1 : 0x0))
   t60 = (v4292 + v4277)
   t61 = (v4425 + v4301)
   t62 = ((v4433 + v4340) + zext<?>(v4443))
   t63 = ((v4449 + v4423) + zext<?>(v4459))
   t64 = (v4465 << 0x18)
   t65 = (v4473 | v4270)
   t66 = concat(extract<63:8>(v4401), 0x81)
   t67 = (v4480 >> 0x1)
   t68 = (v4489 + v3823)
   t69 = (v4533 - v4535)
   t70 = zext<?>(v4619)
   t71 = zext<?>(v4622)
   t72 = (v4630 >> 0x17)
   t73 = concat(0x0, ((v4648 == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v4656)
   t75 = (v4665 << 0x17)
   t76 = (v4623 | v4667)
   t77 = (v4681 >> 0x2e)
   t78 = concat(0x0, ((v4702 == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v4706)
   t80 = zext<?>(v4714)
   t81 = (v4723 & v4674)
   t82 = (v4715 << 0x2e)
   t83 = (v4725 - v4535)
   t84 = (v4739 + v4732)
   t85 = (v5200 ^ v5196)
   t86 = (v5202 * v5196)
   t87 = (v5213 >> 0x3c)
   t88 = (v5222 >> 0x20)
   t89 = (v5224 >> (zext<64>(extract<7:0>(v5215)) & 0x3f))
   t90 = (v5240 ^ v5238)
   t91 = (v5242 * v5238)
   t92 = (v5253 >> 0x3c)
   t93 = (v5262 >> 0x20)
   t94 = (v5264 >> (zext<64>(extract<7:0>(v5255)) & 0x3f))
   t95 = (v5231 ^ v5209)
   t96 = (v5278 * v5196)
   t97 = (v5271 ^ v5249)
   t98 = (v5289 * v5238)
   t99 = (v5302 ^ v5300)
  t100 = (v5304 * v5300)
  t101 = (v5315 >> 0x3c)
  t102 = (v5324 >> 0x20)
  t103 = (v5326 >> (zext<64>(extract<7:0>(v5317)) & 0x3f))
  t104 = (v5333 ^ v5311)
  t105 = (v5340 * v5300)
  t106 = (v5347 ^ v5296)
  t107 = (v5360 ^ v5358)
  t108 = (v5362 * v5358)
  t109 = (v5373 >> 0x3c)
  t110 = (v5382 >> 0x20)
  t111 = (v5384 >> (zext<64>(extract<7:0>(v5375)) & 0x3f))
  t112 = (v5398 ^ v5351)
  t113 = (v5391 ^ v5369)
  t114 = (v5407 * v5358)
  t115 = (v5414 ^ v5296)
  t116 = (v5425 ^ v5418)
  t117 = (v5285 ^ v5296)
  t118 = (v5452 + v5434)
  t119 = (v5427 | v5400)
  t120 = concat(0x0, ((v5474 == 1) ? 0x1 : 0x0))
  t121 = (v5480 ^ v5478)
  t122 = (v5482 * v5478)
  t123 = (v5493 >> 0x3c)
  t124 = (v5502 >> 0x20)
  t125 = (v5504 >> (zext<64>(extract<7:0>(v5495)) & 0x3f))
  t126 = (v5511 ^ v5489)
  t127 = (v5518 * v5478)
  t128 = (v5525 ^ v5296)
  t129 = concat(0x0, ((v5544 == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v5550)
  t131 = (v5454 * v5558)
  t132 = (v5701 - v5675)
  t133 = (v6088 - v6080)
  t134 = (v6098 + v6090)
  t135 = (v6316 - v6112)
  t136 = (v6516 - v6112)
  t137 = (v6534 + v6526)
  t138 = (v6698 - v6690)
  t139 = (v7028 - v6112)
  t140 = (v7062 + v7054)
  t141 = (v6690 + v2867)
  t142 = (v7088 + v7080)
  t143 = (v7143 - v2792)
  t144 = (v7145 - v7136)
  t145 = (v7163 + v7161)
  t146 = (v7851 & v7847)
  t147 = (v7869 >> 0x14)
  t148 = (v7871 & v7847)
  t149 = (v7901 * v7853)
  t150 = (v7907 * v7878)
  t151 = (v7913 << 0x14)
  t152 = (v7922 * v7853)
  t153 = (v7928 << 0x14)
  t154 = (v7915 + v7903)
  t155 = (v7937 + v7930)
  t156 = (v7964 >> 0x28)
  t157 = zext<?>(v7977)
  t158 = zext<?>(v7980)
  t159 = zext<?>(v7988)
  t160 = zext<?>(v7995)
  t161 = zext<?>(v8000)
  t162 = zext<?>(v8008)
  t163 = zext<?>(v8027)
  t164 = zext<?>(v8041)
  t165 = zext<?>(v8057)
  t166 = zext<?>(v8062)
  t167 = (v8080 & v8078)
  t168 = (v7956 & v8078)
  t169 = (v7909 >> 0x14)
  t170 = (v7924 >> 0x14)
  t171 = concat(0x0, (((~(v8136) & ~(v8140)) == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v8144)
  t173 = zext<?>(v8153)
  t174 = zext<?>(v8162)
  t175 = zext<?>(v8171)
  t176 = zext<?>(v8180)
  t177 = zext<?>(v8189)
  t178 = zext<?>(v8198)
  t179 = zext<?>(v8207)
  t180 = zext<?>(v8223)
  t181 = zext<?>(v8232)
  t182 = (v8241 & v8243)
  t183 = zext<?>(v8260)
  t184 = zext<?>(v8271)
  t185 = (v8261 << 0x28)
  t186 = (v8279 | v8245)
  t187 = (v8293 & v8295)
  t188 = (v8286 >> 0x16)
  t189 = (v8304 & v8295)
  t190 = zext<?>(v8341)
  t191 = (v8297 * v8071)
  t192 = (v8348 * v8334)
  t193 = zext<?>(v8358)
  t194 = (v8311 * v8071)
  t195 = (v8367 << 0x16)
  t196 = (v8376 << 0x16)
  t197 = (v8378 + v8350)
  t198 = (v8385 + v8369)
  t199 = (v8393 & v8403)
  t200 = (v8395 & v8403)
  t201 = zext<?>(v8419)
  t202 = zext<?>(v8427)
  t203 = zext<?>(v8432)
  t204 = zext<?>(v8441)
  t205 = (v8363 >> 0x16)
  t206 = zext<?>(v8457)
  t207 = (v8354 >> 0x16)
  t208 = zext<?>(v8473)
  t209 = concat(0x0, (((~(v8491) & ~(v8495)) == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v8507)
  t211 = (v8508 << 0x2c)
  t212 = (v8516 | v8412)
  t213 = (v8530 * v8523)
  t214 = (v8532 + v8536)
  t215 = (v8578 * v5551)
  t216 = (v8584 + v8580)
  t217 = (v8617 + v8609)
  t218 = (v8650 + v8642)
  t219 = (v8685 + v8677)
  t220 = (v8718 + v8710)
  t221 = (v8753 + v8745)
  t222 = (v8914 - v8907)
  t223 = (v8924 + v8916)
  t224 = (v8956 + v8950)
  t225 = (v8987 + v5434)
  t226 = zext<?>(v9098)
  t227 = zext<?>(v9111)
  t228 = zext<?>(v9122)
  t229 = zext<?>(v9264)
  t230 = zext<?>(v9279)
  t231 = zext<?>(v9300)
  t232 = zext<?>(v9311)
  t233 = (v8995 >> 0x20)
  t234 = zext<?>(v9437)
  t235 = zext<?>(v9450)
  t236 = zext<?>(v9466)
  t237 = zext<?>(v9489)
  t238 = zext<?>(v9509)
  t239 = zext<?>(v9537)
  t240 = zext<?>(v9573)
  t241 = (v9673 * v5551)
  t242 = (v9675 + v3034)
  t243 = (v9735 + v9727)
  t244 = (v9737 + v7113)
  t245 = extract<63:56>(v2048)
  t246 = extract<55:48>(v2048)
  t247 = extract<47:40>(v2048)
  t248 = extract<39:32>(v2048)
  t249 = extract<31:24>(v2048)
  t250 = extract<23:16>(v2048)
  t251 = extract<15:8>(v2048)
  t252 = extract<63:56>(v2050)
  t253 = extract<55:48>(v2050)
  t254 = extract<47:40>(v2050)
  t255 = extract<39:32>(v2050)
  t256 = extract<31:24>(v2050)
  t257 = extract<23:16>(v2050)
  t258 = extract<15:8>(v2050)
  t259 = extract<63:56>(v2054)
  t260 = extract<55:48>(v2054)
  t261 = extract<47:40>(v2054)
  t262 = extract<39:32>(v2054)
  t263 = extract<31:24>(v2054)
  t264 = extract<23:16>(v2054)
  t265 = extract<15:8>(v2054)
  t266 = extract<63:56>(v2058)
  t267 = extract<55:48>(v2058)
  t268 = extract<47:40>(v2058)
  t269 = extract<39:32>(v2058)
  t270 = extract<31:24>(v2058)
  t271 = extract<23:16>(v2058)
  t272 = extract<15:8>(v2058)
  t273 = extract<63:56>(v2056)
  t274 = extract<55:48>(v2056)
  t275 = extract<47:40>(v2056)
  t276 = extract<39:32>(v2056)
  t277 = extract<31:24>(v2056)
  t278 = extract<23:16>(v2056)
  t279 = extract<15:8>(v2056)
  t280 = extract<63:56>(v2051)
  t281 = extract<55:48>(v2051)
  t282 = extract<47:40>(v2051)
  t283 = extract<39:32>(v2051)
  t284 = extract<31:24>(v2051)
  t285 = extract<23:16>(v2051)
  t286 = extract<15:8>(v2051)
  t287 = extract<63:56>(v2053)
  t288 = extract<55:48>(v2053)
  t289 = extract<47:40>(v2053)
  t290 = extract<39:32>(v2053)
  t291 = extract<31:24>(v2053)
  t292 = extract<23:16>(v2053)
  t293 = extract<15:8>(v2053)
  t294 = extract<63:56>(v2055)
  t295 = extract<55:48>(v2055)
  t296 = extract<47:40>(v2055)
  t297 = extract<39:32>(v2055)
  t298 = extract<31:24>(v2055)
  t299 = extract<23:16>(v2055)
  t300 = extract<15:8>(v2055)
  t301 = extract<63:56>(v2057)
  t302 = extract<55:48>(v2057)
  t303 = extract<47:40>(v2057)
  t304 = extract<39:32>(v2057)
  t305 = extract<31:24>(v2057)
  t306 = extract<23:16>(v2057)
  t307 = extract<15:8>(v2057)
  t308 = extract<63:56>(v2403)
  t309 = extract<55:48>(v2403)
  t310 = extract<47:40>(v2403)
  t311 = extract<39:32>(v2403)
  t312 = extract<31:24>(v2403)
  t313 = extract<23:16>(v2403)
  t314 = extract<15:8>(v2403)
  t315 = extract<63:56>(v2059)
  t316 = extract<55:48>(v2059)
  t317 = extract<47:40>(v2059)
  t318 = extract<39:32>(v2059)
  t319 = extract<31:24>(v2059)
  t320 = extract<23:16>(v2059)
  t321 = extract<15:8>(v2059)
  t322 = extract<63:56>(v2049)
  t323 = extract<55:48>(v2049)
  t324 = extract<47:40>(v2049)
  t325 = extract<39:32>(v2049)
  t326 = extract<31:24>(v2049)
  t327 = extract<23:16>(v2049)
  t328 = extract<15:8>(v2049)
  t329 = extract<63:56>(v2993)
  t330 = extract<55:48>(v2993)
  t331 = extract<47:40>(v2993)
  t332 = extract<39:32>(v2993)
  t333 = extract<31:24>(v2993)
  t334 = extract<23:16>(v2993)
  t335 = extract<15:8>(v2993)
  t336 = extract<63:56>(v3008)
  t337 = extract<55:48>(v3008)
  t338 = extract<47:40>(v3008)
  t339 = extract<39:32>(v3008)
  t340 = extract<31:24>(v3008)
  t341 = extract<23:16>(v3008)
  t342 = extract<15:8>(v3008)
  t343 = extract<63:56>(v3021)
  t344 = extract<55:48>(v3021)
  t345 = extract<47:40>(v3021)
  t346 = extract<39:32>(v3021)
  t347 = extract<31:24>(v3021)
  t348 = extract<23:16>(v3021)
  t349 = extract<15:8>(v3021)
  t350 = extract<63:56>(v3049)
  t351 = extract<55:48>(v3049)
  t352 = extract<47:40>(v3049)
  t353 = extract<39:32>(v3049)
  t354 = extract<31:24>(v3049)
  t355 = extract<23:16>(v3049)
  t356 = extract<15:8>(v3049)
  t357 = extract<63:56>(v3075)
  t358 = extract<55:48>(v3075)
  t359 = extract<47:40>(v3075)
  t360 = extract<39:32>(v3075)
  t361 = extract<31:24>(v3075)
  t362 = extract<23:16>(v3075)
  t363 = extract<15:8>(v3075)
  t364 = extract<63:56>(v3088)
  t365 = extract<55:48>(v3088)
  t366 = extract<47:40>(v3088)
  t367 = extract<39:32>(v3088)
  t368 = extract<31:24>(v3088)
  t369 = extract<23:16>(v3088)
  t370 = extract<15:8>(v3088)
  t371 = extract<63:56>(v3101)
  t372 = extract<55:48>(v3101)
  t373 = extract<47:40>(v3101)
  t374 = extract<39:32>(v3101)
  t375 = extract<31:24>(v3101)
  t376 = extract<23:16>(v3101)
  t377 = extract<15:8>(v3101)
  t378 = (extract<31:0>(v3926) + zext<?>(v3935))
  t379 = (v3941 & 0xfffff0)
  t380 = (v3968 >> 0x4)
  t381 = extract<63:56>(v4033)
  t382 = extract<55:48>(v4033)
  t383 = extract<47:40>(v4033)
  t384 = extract<39:32>(v4033)
  t385 = extract<31:24>(v4033)
  t386 = extract<23:16>(v4033)
  t387 = extract<15:8>(v4033)
  t388 = extract<63:56>(v4055)
  t389 = extract<55:48>(v4055)
  t390 = extract<47:40>(v4055)
  t391 = extract<39:32>(v4055)
  t392 = extract<31:24>(v4055)
  t393 = extract<23:16>(v4055)
  t394 = extract<15:8>(v4055)
  t395 = extract<63:56>(v4130)
  t396 = extract<55:48>(v4130)
  t397 = extract<47:40>(v4130)
  t398 = extract<39:32>(v4130)
  t399 = extract<31:24>(v4130)
  t400 = extract<23:16>(v4130)
  t401 = extract<15:8>(v4130)
  t402 = (v4100 - v4123)
  t403 = (v4123 - v4177)
  t404 = extract<63:56>(v4277)
  t405 = extract<55:48>(v4277)
  t406 = extract<47:40>(v4277)
  t407 = extract<39:32>(v4277)
  t408 = extract<31:24>(v4277)
  t409 = extract<23:16>(v4277)
  t410 = extract<15:8>(v4277)
  t411 = (v4096 - v4318)
  t412 = (v4318 - v4401)
  t413 = (v4394 - v4382)
  t414 = (v4261 - v4394)
  t415 = extract<31:0>((v4615 + v4617))
  t416 = (v4619 & 0x7fffff)
  t417 = (v4622 - 0x128)
  t418 = (extract<31:0>(v4632) + extract<31:0>(v4654))
  t419 = (v4656 & 0x7fffff)
  t420 = (extract<31:0>(v4704) & extract<31:0>(v4654))
  t421 = (v4706 + extract<31:0>(v4683))
  t422 = extract<63:56>(v5434)
  t423 = extract<55:48>(v5434)
  t424 = extract<47:40>(v5434)
  t425 = extract<39:32>(v5434)
  t426 = extract<31:24>(v5434)
  t427 = extract<23:16>(v5434)
  t428 = extract<15:8>(v5434)
  t429 = (v5529 - v5536)
  t430 = (extract<31:0>(v5548) & extract<31:0>(v5476))
  t431 = extract<63:56>(v5551)
  t432 = extract<55:48>(v5551)
  t433 = extract<47:40>(v5551)
  t434 = extract<39:32>(v5551)
  t435 = extract<31:24>(v5550)
  t436 = extract<23:16>(v5550)
  t437 = extract<15:8>(v5550)
  t438 = extract<63:56>(v7113)
  t439 = extract<55:48>(v7113)
  t440 = extract<47:40>(v7113)
  t441 = extract<39:32>(v7113)
  t442 = extract<31:24>(v7113)
  t443 = extract<23:16>(v7113)
  t444 = extract<15:8>(v7113)
  t445 = extract<63:56>(v7351)
  t446 = extract<55:48>(v7351)
  t447 = extract<47:40>(v7351)
  t448 = extract<39:32>(v7351)
  t449 = extract<31:24>(v7351)
  t450 = extract<23:16>(v7351)
  t451 = extract<15:8>(v7351)
  t452 = extract<63:56>(v7407)
  t453 = extract<55:48>(v7407)
  t454 = extract<47:40>(v7407)
  t455 = extract<39:32>(v7407)
  t456 = extract<31:24>(v7407)
  t457 = extract<23:16>(v7407)
  t458 = extract<15:8>(v7407)
  t459 = extract<63:56>(v7468)
  t460 = extract<55:48>(v7468)
  t461 = extract<47:40>(v7468)
  t462 = extract<39:32>(v7468)
  t463 = extract<31:24>(v7468)
  t464 = extract<23:16>(v7468)
  t465 = extract<15:8>(v7468)
  t466 = extract<63:56>(v7937)
  t467 = extract<55:48>(v7937)
  t468 = extract<47:40>(v7937)
  t469 = extract<39:32>(v7937)
  t470 = extract<31:24>(v7937)
  t471 = extract<23:16>(v7937)
  t472 = extract<15:8>(v7937)
  t473 = extract<31:0>(v7968)
  t474 = (v7977 & 0xfffff)
  t475 = (0xfffff * v7980)
  t476 = (0xfffff * extract<31:0>(v7968))
  t477 = (extract<31:0>(v7968) >> 0x14)
  t478 = (v8000 * 0xffffffff)
  t479 = (extract<31:0>(v7853) * 0xfffff)
  t480 = (extract<31:0>(v7966) * 0xf)
  t481 = extract<63:56>(v8042)
  t482 = extract<55:48>(v8042)
  t483 = extract<47:40>(v8042)
  t484 = extract<39:32>(v8042)
  t485 = extract<31:24>(v8041)
  t486 = extract<23:16>(v8041)
  t487 = extract<15:8>(v8041)
  t488 = (0xfffff * extract<31:0>(v7878))
  t489 = (0xffffff * extract<31:0>(v7878))
  t490 = extract<63:56>(v7956)
  t491 = extract<55:48>(v7956)
  t492 = extract<47:40>(v7956)
  t493 = extract<39:32>(v7956)
  t494 = extract<31:24>(v7956)
  t495 = extract<23:16>(v7956)
  t496 = extract<15:8>(v7956)
  t497 = (v7903 - v8082)
  t498 = (v8008 + v7995)
  t499 = (v8062 + v8041)
  t500 = (v8153 + v8144)
  t501 = (v8057 + v7988)
  t502 = (extract<31:0>(v8113) + v8171)
  t503 = (extract<31:0>(v8120) + v8027)
  t504 = (v8189 + v8180)
  t505 = (v8162 << 0x14)
  t506 = (v8106 - v8082)
  t507 = ((extract<31:0>(v8142) + v8198) + zext<?>(v8217))
  t508 = (v8223 + v8207)
  t509 = (v8245 - v8106)
  t510 = (v8232 + zext<?>(v8254))
  t511 = (0xfffff0 & v8260)
  t512 = (0x346dc * extract<31:0>(v8297))
  t513 = (0x1758e2 * extract<31:0>(v8311))
  t514 = (v8271 >> 0x4)
  t515 = (0x6594b * v8419)
  t516 = (v8427 + v8341)
  t517 = (v8358 + v8432)
  t518 = (extract<31:0>(v8450) + v8441)
  t519 = (extract<31:0>(v8466) + v8457)
  t520 = (v8350 - v8405)
  t521 = (v8412 - v8405)
  t522 = ((extract<31:0>(v8497) + v8473) + zext<?>(v8501))
  t523 = extract<63:56>(v8964)
  t524 = extract<55:48>(v8964)
  t525 = extract<47:40>(v8964)
  t526 = extract<39:32>(v8964)
  t527 = extract<31:24>(v8964)
  t528 = extract<23:16>(v8964)
  t529 = extract<15:8>(v8964)
  t530 = (0xd85908e7 - extract<31:0>(v8995))
  t531 = extract<31:0>(v8995)
  t532 = (0xf5c724bf - v9111)
  t533 = (0x6eef5de2 - v9111)
  t534 = (0xd907c425 - v9111)
  t535 = (0x8c81c82f - v9111)
  t536 = (0x6a9dc990 - v9111)
  t537 = extract<31:24>(v8995)
  t538 = extract<23:16>(v8995)
  t539 = extract<15:8>(v8995)
  t540 = (0x4ce76017 - extract<31:0>(v9423))
  t541 = extract<31:0>(v9423)
  t542 = (0x362f640b - v9450)
  t543 = (0xcbaa26b - v9450)
  t544 = (0xece7f6c - v9450)
  t545 = (0xb8d9386e - v9450)
  t546 = (0x9440a960 - v9450)
  t547 = extract<31:24>(v9423)
  t548 = extract<23:16>(v9423)
  t549 = extract<15:8>(v9423)
  t550 = extract<7:0>(v9423)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400df864: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1422dc97e: mov rbp, rsp
    rbp = v2770;

    // 0x1422dc988: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1422dc990: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1422dc9af: mov rdx, rdi
    rdx = v2807;

    // 0x1422dc9b2: mov rbx, rdi
    rbx = v2807;

    // 0x1422dc9df: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1422dc9fe: mov r14, r8
    r14 = v2897;

    // 0x1422dca23: or r8, rdi
    r8 = v2929;

    // 0x1422dca2a: mov r13, rdi
    r13 = v2865;

    // 0x1422dca34: imul rcx, r8
    rcx = v2840;

    // 0x1422dca3e: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x1422dca53: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1422dca5f: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1422dca6e: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1422dca7d: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x1422dca85: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1422dcaa0: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x1422dcaac: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1422dcab8: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1422dcb15: mov r11, rdx
    r11 = v3196;

    // 0x1422dcb43: mov rsi, r8
    rsi = v3034;

    // 0x1422dcb60: imul rdx, r10
    rdx = t1;

    // 0x1422dcb64: add rcx, rdx
    rcx = t2;

    // 0x1422dcb6b: lea rdx, [rdi + rcx]
    rdx = v3131;

    // 0x1422dcb7f: mov rax, rbx
    rax = v2817;

    // 0x1422dcb89: sub rax, rsi
    rax = v3324;

    // 0x1422dcb9c: add rdi, rcx
    rdi = v3354;

    // 0x1422dcb9f: add rdi, rsi
    rdi = v3362;

    // 0x1422dcba6: add rdi, rdx
    rdi = v3370;

    // 0x1422dcbb2: mov rbx, r15
    rbx = v3047;

    // 0x1422dcbb8: mov r11, r15
    r11 = v3047;

    // 0x1422dcbcd: mov rcx, r10
    rcx = v3439;

    // 0x1422dcbdb: mov rax, rdx
    rax = v3452;

    // 0x1422dcbe9: add rax, r8
    rax = v3465;

    // 0x1422dcbec: mov r9, rax
    r9 = v3469;

    // 0x1422dcbef: add rax, rcx
    rax = v3445;

    // 0x1422dcbfc: add r14, r14
    r14 = v3489;

    // 0x1422dcbff: mov rcx, rax
    rcx = v3479;

    // 0x1422dcc0c: add rax, r13
    rax = v3506;

    // 0x1422dcc0f: mov rsi, rax
    rsi = v3508;

    // 0x1422dcc12: sub rax, r14
    rax = v3508;

    // 0x1422dcc5e: mov r11, rcx
    r11 = v3600;

    // 0x1422dccad: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2794;

    // 0x1422dccc5: mov rcx, r11
    rcx = v3749;

    // 0x1422dcccf: mov rdx, qword ptr [rbp - 8]
    rdx = v3049;

    // 0x1422dccd3: sub rdx, r11
    rdx = t3;

    // 0x1422dccdb: sub rcx, rdx
    rcx = v3790;

    // 0x1422dcce2: add rdx, r11
    rdx = v3749;

    // 0x1422dccfe: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3116;

    // 0x1422dcd02: mov rcx, rdx
    rcx = v3884;

    // 0x1422dcd08: imul rax, qword ptr [rbp - 0x28]
    rax = t4;

    // 0x1422dcd0d: lea rsi, [rax + rdx]
    rsi = v3895;

    // 0x1422dcd11: and rsi, rdi
    rsi = t5;

    // 0x1422dcd1f: shr rax, 0x28
    rax = t6;

    // 0x1422dcd26: adc eax, edx
    rax = t7;

    // 0x1422dcd28: mov edi, eax
    rdi = t7;

    // 0x1422dcd2a: shl rax, 0x28
    rax = t8;

    // 0x1422dcd2e: or rax, rsi
    rax = t9;

    // 0x1422dcd36: and edi, ecx
    rdi = t10;

    // 0x1422dcd38: mov r9, rax
    r9 = v3959;

    // 0x1422dcd40: and r9, rcx
    r9 = t11;

    // 0x1422dcd43: shr edi, 4
    rdi = t12;

    // 0x1422dcd46: shr rax, 0x16
    rax = t13;

    // 0x1422dcd4a: and rax, rcx
    rax = t14;

    // 0x1422dcd4d: imul r8, rdi, 0x1758e2
    r8 = t15;

    // 0x1422dcd54: mov r10, r8
    r10 = v4009;

    // 0x1422dcd57: shl r10, 0x16
    r10 = t16;

    // 0x1422dcd62: imul rsi, rax, 0x346dc
    rsi = t17;

    // 0x1422dcd6d: shl rsi, 0x16
    rsi = t18;

    // 0x1422dcd71: imul rcx, rax, 0x1758e2
    rcx = t19;

    // 0x1422dcd7f: imul rax, rax, 0x6594b
    rax = t20;

    // 0x1422dcd86: mov rcx, rax
    rcx = v4070;

    // 0x1422dcd89: shr rcx, 0x16
    rcx = t21;

    // 0x1422dcd8d: imul rbx, r9, 0x1758e2
    rbx = t22;

    // 0x1422dcd94: mov r15, rbx
    r15 = v4083;

    // 0x1422dcd97: shr r15, 0x16
    r15 = t23;

    // 0x1422dcd9b: imul r13, r9, 0x346dc
    r13 = t24;

    // 0x1422dcda2: imul r9, r9, 0x6594b
    r9 = t25;

    // 0x1422dcda9: shl rax, 0x16
    rax = t26;

    // 0x1422dcdad: add rax, r9
    rax = t27;

    // 0x1422dcdb0: mov rdx, rax
    rdx = v4111;

    // 0x1422dcdb3: mov r12, r14
    r12 = v3591;

    // 0x1422dcdb6: and rdx, r14
    rdx = t28;

    // 0x1422dcdb9: imul r11, rdi, 0x6594b
    r11 = t29;

    // 0x1422dcdca: seta r14b
    r14 = t30;

    // 0x1422dcdce: shl rbx, 0x16
    rbx = t31;

    // 0x1422dcdd2: add rbx, rax
    rbx = t32;

    // 0x1422dcdd5: and rbx, r12
    rbx = t33;

    // 0x1422dcdde: seta r9b
    r9 = t34;

    // 0x1422dcde2: lea rax, [r11 + r13]
    rax = t35;

    // 0x1422dcde6: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4055;

    // 0x1422dcded: add rax, r11
    rax = t36;

    // 0x1422dcdf0: add rax, r10
    rax = t37;

    // 0x1422dcdf3: add rax, rsi
    rax = t38;

    // 0x1422dcdf6: add rax, rcx
    rax = t39;

    // 0x1422dcdf9: add rax, r15
    rax = t40;

    // 0x1422dcdfc: add rax, r14
    rax = t41;

    // 0x1422dcdff: add rax, r9
    rax = t42;

    // 0x1422dce02: and rax, r12
    rax = t43;

    // 0x1422dce05: mov rbx, rax
    rbx = v4261;

    // 0x1422dce08: shr rbx, 0x14
    rbx = t44;

    // 0x1422dce0c: imul rdx, rdi, 0x346dc
    rdx = t45;

    // 0x1422dce1a: shr r8, 0x16
    r8 = t46;

    // 0x1422dce1e: mov r12, qword ptr [rbp - 0x78]
    r12 = v4033;

    // 0x1422dce22: shr r12, 0x16
    r12 = t47;

    // 0x1422dce26: add rsi, r13
    rsi = t48;

    // 0x1422dce33: and rdi, rsi
    rdi = t49;

    // 0x1422dce3b: seta dl
    rdx = t50;

    // 0x1422dce3e: add rcx, r11
    rcx = t51;

    // 0x1422dce41: add rcx, rsi
    rcx = t52;

    // 0x1422dce44: add rcx, r15
    rcx = t53;

    // 0x1422dce47: add rcx, r14
    rcx = t54;

    // 0x1422dce4a: add rcx, r9
    rcx = t55;

    // 0x1422dce4d: mov r9, qword ptr [rbp - 0x70]
    r9 = v4130;

    // 0x1422dce51: add r10, r9
    r10 = t56;

    // 0x1422dce5e: and r10, rsi
    r10 = t57;

    // 0x1422dce61: and rcx, rsi
    rcx = t58;

    // 0x1422dce69: seta sil
    rsi = t59;

    // 0x1422dce6d: add r8, qword ptr [rbp - 0xa8]
    r8 = t60;

    // 0x1422dce74: add r8, r12
    r8 = t61;

    // 0x1422dce7a: adc r8, rdx
    r8 = t62;

    // 0x1422dce80: adc r8, rsi
    r8 = t63;

    // 0x1422dce83: shl r8, 0x18
    r8 = t64;

    // 0x1422dce87: or r8, rbx
    r8 = t65;

    // 0x1422dce8a: mov cl, byte ptr [rbp - 0x80]
    rcx = t66;

    // 0x1422dce8d: shr r8, cl
    r8 = t67;

    // 0x1422dce90: add r8, qword ptr [rbp - 0x20]
    r8 = t68;

    // 0x1422dce94: mov r15, qword ptr [rbp - 0xe8]
    r15 = v2897;

    // 0x1422dce9f: add r8, qword ptr [rbp - 8]
    r8 = v3842;

    // 0x1422dcead: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3382;

    // 0x1422dceb5: mov rax, qword ptr [rbp - 0x88]
    rax = v3021;

    // 0x1422dcec3: sub rax, r11
    rax = t69;

    // 0x1422dcec6: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2865;

    // 0x1422dcee0: mov r14, qword ptr [rbp - 0x60]
    r14 = v2794;

    // 0x1422dcee7: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2792;

    // 0x1422dceeb: mov rcx, rbx
    rcx = v4581;

    // 0x1422dcf0a: mov r13, qword ptr [rbp - 0xe0]
    r13 = v3008;

    // 0x1422dcf11: lea ecx, [rdx + r13]
    rcx = t70;

    // 0x1422dcf15: and ecx, 0x7fffff
    rcx = t71;

    // 0x1422dcf1b: mov rsi, r13
    rsi = v4617;

    // 0x1422dcf1e: shr rsi, 0x17
    rsi = t72;

    // 0x1422dcf26: setb dil
    rdi = t73;

    // 0x1422dcf2a: add esi, edi
    rsi = t74;

    // 0x1422dcf2c: mov rdx, rsi
    rdx = v4657;

    // 0x1422dcf2f: shl rdx, 0x17
    rdx = t75;

    // 0x1422dcf33: or rcx, rdx
    rcx = t76;

    // 0x1422dcf36: mov rdx, r13
    rdx = v4617;

    // 0x1422dcf39: shr rdx, 0x2e
    rdx = t77;

    // 0x1422dcf46: sete r8b
    r8 = t78;

    // 0x1422dcf4a: and r8d, edi
    r8 = t79;

    // 0x1422dcf4d: add r8d, edx
    r8 = t80;

    // 0x1422dcf5a: and rdx, rcx
    rdx = t81;

    // 0x1422dcf5d: shl r8, 0x2e
    r8 = t82;

    // 0x1422dcf61: sub rdx, r11
    rdx = t83;

    // 0x1422dcf64: add rdx, r8
    rdx = t84;

    // 0x1422dcf67: lea rcx, [rax + r11]
    rcx = v4535;

    // 0x1422dcf6b: sub rdx, rax
    rdx = v4747;

    // 0x1422dcf80: mov rdx, rcx
    rdx = v4769;

    // 0x1422dcf83: mov rdi, rcx
    rdi = v4769;

    // 0x1422dcf86: xor rdx, rax
    rdx = v4771;

    // 0x1422dcf8d: mov rcx, rdx
    rcx = v4784;

    // 0x1422dcf94: mov r12, rdx
    r12 = v4784;

    // 0x1422dcfaf: mov rsi, rdi
    rsi = v4775;

    // 0x1422dcfb2: xor rsi, rdx
    rsi = v4824;

    // 0x1422dcfb9: mov rcx, rsi
    rcx = v4835;

    // 0x1422dcfc0: mov rax, rsi
    rax = v4835;

    // 0x1422dcfde: mov rsi, rdi
    rsi = v4775;

    // 0x1422dcfe1: mov r8, rdi
    r8 = v4775;

    // 0x1422dcfe8: xor rsi, rdx
    rsi = v4882;

    // 0x1422dcfef: mov rcx, rsi
    rcx = v4906;

    // 0x1422dcff6: mov rdi, rsi
    rdi = v4906;

    // 0x1422dd04d: or rsi, rcx
    rsi = v4937;

    // 0x1422dd067: mov rdi, r8
    rdi = v4886;

    // 0x1422dd06a: xor rdi, rsi
    rdi = v5033;

    // 0x1422dd071: mov rcx, rdi
    rcx = v5044;

    // 0x1422dd078: mov r8, rdi
    r8 = v5044;

    // 0x1422dd0b5: imul rdx, rcx
    rdx = v5000;

    // 0x1422dd0bc: imul rax, qword ptr [rbp - 0x50]
    rax = v5149;

    // 0x1422dd0d8: mov r10, qword ptr [rbp - 0x30]
    r10 = v3088;

    // 0x1422dd0dc: mov rsi, r10
    rsi = v5198;

    // 0x1422dd0df: xor rsi, rdx
    rsi = t85;

    // 0x1422dd0e2: imul rsi, rdx
    rsi = t86;

    // 0x1422dd0e6: mov rcx, rsi
    rcx = v5209;

    // 0x1422dd0e9: shr rcx, 0x3c
    rcx = t87;

    // 0x1422dd0ed: mov r9, rsi
    r9 = v5209;

    // 0x1422dd0f0: shr r9, 0x20
    r9 = t88;

    // 0x1422dd0f4: shr r9, cl
    r9 = t89;

    // 0x1422dd101: mov r8, r10
    r8 = v5198;

    // 0x1422dd104: xor r8, rdi
    r8 = t90;

    // 0x1422dd107: imul r8, rdi
    r8 = t91;

    // 0x1422dd10b: mov rcx, r8
    rcx = v5249;

    // 0x1422dd10e: shr rcx, 0x3c
    rcx = t92;

    // 0x1422dd112: mov rax, r8
    rax = v5249;

    // 0x1422dd115: shr rax, 0x20
    rax = t93;

    // 0x1422dd119: shr rax, cl
    rax = t94;

    // 0x1422dd11c: xor r9, rsi
    r9 = t95;

    // 0x1422dd11f: imul r9, rdx
    r9 = t96;

    // 0x1422dd123: xor rax, r8
    rax = t97;

    // 0x1422dd126: imul rax, rdi
    rax = t98;

    // 0x1422dd134: mov rdi, r10
    rdi = v5198;

    // 0x1422dd137: xor rdi, rsi
    rdi = t99;

    // 0x1422dd13a: imul rdi, rsi
    rdi = t100;

    // 0x1422dd13e: mov rcx, rdi
    rcx = v5311;

    // 0x1422dd141: shr rcx, 0x3c
    rcx = t101;

    // 0x1422dd145: mov rdx, rdi
    rdx = v5311;

    // 0x1422dd148: shr rdx, 0x20
    rdx = t102;

    // 0x1422dd14c: shr rdx, cl
    rdx = t103;

    // 0x1422dd14f: xor rdx, rdi
    rdx = t104;

    // 0x1422dd152: imul rdx, rsi
    rdx = t105;

    // 0x1422dd156: xor rdx, rax
    rdx = t106;

    // 0x1422dd163: mov rdi, r10
    rdi = v5198;

    // 0x1422dd166: xor rdi, rsi
    rdi = t107;

    // 0x1422dd169: imul rdi, rsi
    rdi = t108;

    // 0x1422dd16d: mov rcx, rdi
    rcx = v5369;

    // 0x1422dd170: shr rcx, 0x3c
    rcx = t109;

    // 0x1422dd174: mov r8, rdi
    r8 = v5369;

    // 0x1422dd177: shr r8, 0x20
    r8 = t110;

    // 0x1422dd17b: shr r8, cl
    r8 = t111;

    // 0x1422dd188: xor rcx, rdx
    rcx = t112;

    // 0x1422dd18b: xor r8, rdi
    r8 = t113;

    // 0x1422dd18e: imul r8, rsi
    r8 = t114;

    // 0x1422dd192: xor r8, rax
    r8 = t115;

    // 0x1422dd19f: xor rdi, r8
    rdi = t116;

    // 0x1422dd1a2: xor r9, rax
    r9 = t117;

    // 0x1422dd1b6: add r11, r9
    r11 = t118;

    // 0x1422dd1bb: or rdi, rcx
    rdi = t119;

    // 0x1422dd1be: sete sil
    rsi = t120;

    // 0x1422dd1cc: mov rdx, r10
    rdx = v5198;

    // 0x1422dd1cf: xor rdx, rdi
    rdx = t121;

    // 0x1422dd1d2: imul rdx, rdi
    rdx = t122;

    // 0x1422dd1d6: mov rcx, rdx
    rcx = v5489;

    // 0x1422dd1d9: shr rcx, 0x3c
    rcx = t123;

    // 0x1422dd1dd: mov r8, rdx
    r8 = v5489;

    // 0x1422dd1e0: shr r8, 0x20
    r8 = t124;

    // 0x1422dd1e4: shr r8, cl
    r8 = t125;

    // 0x1422dd1e7: xor r8, rdx
    r8 = t126;

    // 0x1422dd1ea: imul r8, rdi
    r8 = t127;

    // 0x1422dd1ee: xor r8, rax
    r8 = t128;

    // 0x1422dd203: sete al
    rax = t129;

    // 0x1422dd206: and eax, esi
    rax = t130;

    // 0x1422dd208: mov r10, rax
    r10 = v5551;

    // 0x1422dd21c: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3047;

    // 0x1422dd220: mov rsi, rbx
    rsi = v5573;

    // 0x1422dd223: xor rsi, rdi
    rsi = v5571;

    // 0x1422dd22a: mov rcx, rsi
    rcx = v5584;

    // 0x1422dd231: mov rax, rsi
    rax = v5584;

    // 0x1422dd248: mov r9, rbx
    r9 = v5573;

    // 0x1422dd24b: xor r9, r8
    r9 = v5620;

    // 0x1422dd252: mov rcx, r9
    rcx = v5631;

    // 0x1422dd259: mov rsi, r9
    rsi = v5631;

    // 0x1422dd26e: imul r11, r10
    r11 = t131;

    // 0x1422dd275: mov r10, qword ptr [rbp - 0x68]
    r10 = v3196;

    // 0x1422dd28a: sub rdi, r11
    rdi = t132;

    // 0x1422dd2c5: mov r8, rbx
    r8 = v5573;

    // 0x1422dd2c8: xor r8, rax
    r8 = v5770;

    // 0x1422dd2cf: mov rcx, r8
    rcx = v5781;

    // 0x1422dd2d6: mov r9, r8
    r9 = v5781;

    // 0x1422dd321: mov r9, rbx
    r9 = v5573;

    // 0x1422dd324: xor r9, rdx
    r9 = v5883;

    // 0x1422dd32b: mov rcx, r9
    rcx = v5894;

    // 0x1422dd332: mov r14, r9
    r14 = v5894;

    // 0x1422dd372: mov r10, rdx
    r10 = v5984;

    // 0x1422dd37f: mov r9, rbx
    r9 = v5573;

    // 0x1422dd382: xor r9, r8
    r9 = v5993;

    // 0x1422dd389: mov rcx, r9
    rcx = v6004;

    // 0x1422dd390: mov rdx, r9
    rdx = v6004;

    // 0x1422dd3b2: add rdi, r11
    rdi = v5675;

    // 0x1422dd3b5: mov rax, rdx
    rax = v6062;

    // 0x1422dd3b8: sub rax, rdi
    rax = t133;

    // 0x1422dd3c5: add r13, rax
    r13 = t134;

    // 0x1422dd3cc: add r13, rdi
    r13 = v6080;

    // 0x1422dd3d9: mov rsi, rbx
    rsi = v5573;

    // 0x1422dd3dc: xor rsi, rdx
    rsi = v6120;

    // 0x1422dd3e3: mov rcx, rsi
    rcx = v6131;

    // 0x1422dd3ea: mov rax, rsi
    rax = v6131;

    // 0x1422dd401: mov r9, rbx
    r9 = v5573;

    // 0x1422dd404: xor r9, rdi
    r9 = v6167;

    // 0x1422dd40b: mov rcx, r9
    rcx = v6178;

    // 0x1422dd412: mov rsi, r9
    rsi = v6178;

    // 0x1422dd434: mov rdi, rbx
    rdi = v5573;

    // 0x1422dd437: xor rdi, rdx
    rdi = v6229;

    // 0x1422dd43e: mov rcx, rdi
    rcx = v6240;

    // 0x1422dd445: mov r9, rdi
    r9 = v6240;

    // 0x1422dd476: mov r10, qword ptr [rbp - 0x60]
    r10 = v2794;

    // 0x1422dd487: sub r9, r13
    r9 = t135;

    // 0x1422dd4a7: mov rdi, rbx
    rdi = v5573;

    // 0x1422dd4aa: xor rdi, rsi
    rdi = v6359;

    // 0x1422dd4b1: mov rcx, rdi
    rcx = v6370;

    // 0x1422dd4b4: mov r11, rdi
    r11 = v6370;

    // 0x1422dd4f3: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4775;

    // 0x1422dd4f7: mov rdx, rdi
    rdx = v6447;

    // 0x1422dd4fa: xor rdx, rax
    rdx = v6445;

    // 0x1422dd501: mov rcx, rdx
    rcx = v6458;

    // 0x1422dd508: mov rsi, rdx
    rsi = v6458;

    // 0x1422dd50f: shr rsi, cl
    rsi = v6473;

    // 0x1422dd523: mov rax, rsi
    rax = v6498;

    // 0x1422dd526: sub rax, r13
    rax = t136;

    // 0x1422dd529: sub rax, r9
    rax = v6518;

    // 0x1422dd536: add r8, rax
    r8 = t137;

    // 0x1422dd543: mov rax, rdi
    rax = v6447;

    // 0x1422dd546: xor rax, rdx
    rax = v6544;

    // 0x1422dd54d: mov rcx, rax
    rcx = v6555;

    // 0x1422dd554: mov r11, rax
    r11 = v6555;

    // 0x1422dd56b: mov r14, rdi
    r14 = v6447;

    // 0x1422dd56e: xor r14, rsi
    r14 = v6591;

    // 0x1422dd575: mov rcx, r14
    rcx = v6602;

    // 0x1422dd57c: mov rax, r14
    rax = v6602;

    // 0x1422dd591: mov rcx, qword ptr [rbp - 8]
    rcx = v5127;

    // 0x1422dd5a2: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2865;

    // 0x1422dd5b3: add rdx, r13
    rdx = v6112;

    // 0x1422dd5c0: sub rsi, rdx
    rsi = t138;

    // 0x1422dd5f0: mov r14, rdi
    r14 = v6447;

    // 0x1422dd5f3: xor r14, r11
    r14 = v6758;

    // 0x1422dd5fa: mov rcx, r14
    rcx = v6769;

    // 0x1422dd601: mov r15, r14
    r15 = v6769;

    // 0x1422dd63d: mov r15, rdi
    r15 = v6447;

    // 0x1422dd640: xor r15, r14
    r15 = v6851;

    // 0x1422dd647: mov rcx, r15
    rcx = v6862;

    // 0x1422dd64e: mov r12, r15
    r12 = v6862;

    // 0x1422dd679: mov r10, qword ptr [rbp - 0x20]
    r10 = v5177;

    // 0x1422dd6a5: xor rdi, r11
    rdi = v6961;

    // 0x1422dd6ac: mov rcx, rdi
    rcx = v6970;

    // 0x1422dd6b3: mov r14, rdi
    r14 = v6970;

    // 0x1422dd6ce: mov rax, r14
    rax = v7010;

    // 0x1422dd6d1: sub rax, r13
    rax = t139;

    // 0x1422dd6d4: sub rax, r9
    rax = v7030;

    // 0x1422dd6d7: sub rax, r8
    rax = v7038;

    // 0x1422dd6da: sub rax, rsi
    rax = v7046;

    // 0x1422dd6e7: add rcx, rax
    rcx = t140;

    // 0x1422dd6ea: add rdx, qword ptr [rbp - 0xc0]
    rdx = t141;

    // 0x1422dd6f1: add rdx, rsi
    rdx = v7072;

    // 0x1422dd6fe: add rax, rdx
    rax = t142;

    // 0x1422dd70c: add rax, rcx
    rax = v7090;

    // 0x1422dd71d: mov r9, qword ptr [rbp - 0x60]
    r9 = v2794;

    // 0x1422dd724: mov rcx, qword ptr [rbp - 0x138]
    rcx = v2993;

    // 0x1422dd72b: sub rcx, qword ptr [rbp - 0x18]
    rcx = t143;

    // 0x1422dd72f: sub rcx, rax
    rcx = t144;

    // 0x1422dd732: mov rdx, rcx
    rdx = v7153;

    // 0x1422dd73f: add rcx, rdx
    rcx = t145;

    // 0x1422dd742: mov r12, qword ptr [rbp - 0x110]
    r12 = v5746;

    // 0x1422dd749: mov rsi, r12
    rsi = v7173;

    // 0x1422dd74c: mov r14, qword ptr [rbp - 0x100]
    r14 = v5958;

    // 0x1422dd756: mov r15, qword ptr [rbp - 0x108]
    r15 = v5861;

    // 0x1422dd75d: mov rdx, r15
    rdx = v7186;

    // 0x1422dd763: mov rdi, qword ptr [rbp - 0x80]
    rdi = v6708;

    // 0x1422dd767: or rdi, qword ptr [rbp - 0x30]
    rdi = v6326;

    // 0x1422dd76b: mov r8, qword ptr [rbp - 8]
    r8 = v6655;

    // 0x1422dd76f: or r8, rbx
    r8 = v6954;

    // 0x1422dd77e: mov r9, qword ptr [rbp - 0x98]
    r9 = v3155;

    // 0x1422dd78b: or r9, rdi
    r9 = v7228;

    // 0x1422dd792: or r10, r8
    r10 = v7208;

    // 0x1422dd79f: or rdx, r8
    rdx = v7276;

    // 0x1422dd7a2: or r8, rdi
    r8 = v7199;

    // 0x1422dd7a5: mov r11, qword ptr [rbp - 0x78]
    r11 = v5683;

    // 0x1422dd7a9: mov rdi, r11
    rdi = v7297;

    // 0x1422dd7ac: mov r13, qword ptr [rbp - 0x70]
    r13 = v6033;

    // 0x1422dd7b0: or rdi, r13
    rdi = v7301;

    // 0x1422dd7b3: or rdi, r8
    rdi = v7290;

    // 0x1422dd7ba: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2792;

    // 0x1422dd7ce: add rcx, rdi
    rcx = v7333;

    // 0x1422dd7d1: mov rax, qword ptr [rbp - 0xb8]
    rax = v2673;

    // 0x1422dd7d8: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7113;

    // 0x1422dd7e3: mov rdi, rax
    rdi = v7349;

    // 0x1422dd7e6: or r9, r13
    r9 = v7244;

    // 0x1422dd7e9: or r9, r10
    r9 = v7377;

    // 0x1422dd7f6: imul rax, r9
    rax = v7391;

    // 0x1422dd807: imul rcx, qword ptr [rbp - 0xe0]
    rcx = v3008;

    // 0x1422dd820: or rax, r8
    rax = v7443;

    // 0x1422dd82d: imul rcx, rax
    rcx = v7452;

    // 0x1422dd83e: imul rax, qword ptr [rbp - 0x88]
    rax = v3021;

    // 0x1422dd857: imul rax, rdx
    rax = v7483;

    // 0x1422dd868: imul rcx, rbx
    rcx = v7321;

    // 0x1422dd87d: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3034;

    // 0x1422dd888: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3749;

    // 0x1422dd8a0: add rsi, rcx
    rsi = v7522;

    // 0x1422dd8a3: mov rdi, rsi
    rdi = v7546;

    // 0x1422dd8a6: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3790;

    // 0x1422dd8aa: sub rsi, rcx
    rsi = v7556;

    // 0x1422dd8da: mov rdx, rsi
    rdx = v7558;

    // 0x1422dd8e4: add rdi, rcx
    rdi = v7554;

    // 0x1422dd8e7: mov r9, rdi
    r9 = v7602;

    // 0x1422dd8ea: sub rdx, rcx
    rdx = v7588;

    // 0x1422dd8ed: add rax, rdx
    rax = v7612;

    // 0x1422dd8f0: mov r10, rdx
    r10 = v7612;

    // 0x1422dd902: mov r8, qword ptr [rbp - 0x10]
    r8 = v4775;

    // 0x1422dd906: mov rdi, r8
    rdi = v7636;

    // 0x1422dd909: xor rdi, rsi
    rdi = v7634;

    // 0x1422dd910: mov rcx, rdi
    rcx = v7647;

    // 0x1422dd917: mov rdx, rdi
    rdx = v7647;

    // 0x1422dd921: add r9, rax
    r9 = v7610;

    // 0x1422dd928: sub r10, rax
    r10 = v7628;

    // 0x1422dd940: mov rdi, r8
    rdi = v7636;

    // 0x1422dd943: xor rdi, rsi
    rdi = v7725;

    // 0x1422dd94a: mov rcx, rdi
    rcx = v7736;

    // 0x1422dd951: mov rax, rdi
    rax = v7736;

    // 0x1422dd9a8: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3075;

    // 0x1422dd9ac: mov r11, rcx
    r11 = v7849;

    // 0x1422dd9af: and r11, rax
    r11 = t146;

    // 0x1422dd9b2: mov r13, r8
    r13 = v7839;

    // 0x1422dd9b5: and r13, rax
    r13 = v7847;

    // 0x1422dd9b8: mov rsi, rcx
    rsi = v7849;

    // 0x1422dd9bb: shr rsi, 0x14
    rsi = t147;

    // 0x1422dd9bf: and rsi, rax
    rsi = t148;

    // 0x1422dd9c2: mov r12, r8
    r12 = v7839;

    // 0x1422dd9cc: mov r15, r13
    r15 = v7862;

    // 0x1422dd9cf: imul r15, r11
    r15 = t149;

    // 0x1422dd9d3: mov r14, r13
    r14 = v7862;

    // 0x1422dd9d6: imul r14, rsi
    r14 = t150;

    // 0x1422dd9da: mov r9, r14
    r9 = v7909;

    // 0x1422dd9dd: shl r9, 0x14
    r9 = t151;

    // 0x1422dd9e1: mov rbx, r12
    rbx = v7894;

    // 0x1422dd9e4: imul rbx, r11
    rbx = t152;

    // 0x1422dd9e8: mov rax, rbx
    rax = v7924;

    // 0x1422dd9eb: shl rax, 0x14
    rax = t153;

    // 0x1422dd9ef: add r9, r15
    r9 = t154;

    // 0x1422dd9f9: add r9, rax
    r9 = t155;

    // 0x1422dd9fc: mov rdx, rcx
    rdx = v7849;

    // 0x1422dd9ff: mov rax, rcx
    rax = v7849;

    // 0x1422dda02: shr rdx, 0x28
    rdx = t156;

    // 0x1422dda0c: mov ecx, edx
    rcx = t157;

    // 0x1422dda0e: and ecx, r10d
    rcx = t158;

    // 0x1422dda11: imul r13d, ecx
    r13 = t159;

    // 0x1422dda18: imul r12d, edx
    r12 = t160;

    // 0x1422dda1c: shr edx, 0x14
    rdx = t161;

    // 0x1422dda1f: imul edx, r8d
    rdx = t162;

    // 0x1422dda2a: imul r11d, r10d
    r11 = t163;

    // 0x1422dda35: imul eax, r10d
    rax = t164;

    // 0x1422dda3d: imul ecx, esi
    rcx = t165;

    // 0x1422dda40: imul r8d, esi
    r8 = t166;

    // 0x1422dda44: mov rsi, rdi
    rsi = v7801;

    // 0x1422dda5a: mov rax, qword ptr [rbp - 0x88]
    rax = v7937;

    // 0x1422dda61: and rax, r10
    rax = t167;

    // 0x1422dda68: and r9, r10
    r9 = t168;

    // 0x1422dda6b: shr r14, 0x14
    r14 = t169;

    // 0x1422dda6f: shr rbx, 0x14
    rbx = t170;

    // 0x1422dda79: seta r10b
    r10 = t171;

    // 0x1422dda7d: add edx, r12d
    rdx = t172;

    // 0x1422dda80: add r8d, dword ptr [rbp - 0x28]
    r8 = t173;

    // 0x1422dda84: add r8d, edx
    r8 = t174;

    // 0x1422dda87: add ecx, r13d
    rcx = t175;

    // 0x1422dda8a: add r14d, ecx
    r14 = t176;

    // 0x1422dda8d: add ebx, r11d
    rbx = t177;

    // 0x1422dda90: add ebx, r14d
    rbx = t178;

    // 0x1422dda93: shl r8d, 0x14
    r8 = t179;

    // 0x1422dda9a: adc r10d, ebx
    r10 = t180;

    // 0x1422dda9d: add r10d, r8d
    r10 = t181;

    // 0x1422ddaa0: mov rax, qword ptr [rbp - 0x58]
    rax = v7956;

    // 0x1422ddaae: and rax, rcx
    rax = t182;

    // 0x1422ddab4: adc r10d, dword ptr [rbp - 0x148]
    r10 = t183;

    // 0x1422ddac0: and ebx, r10d
    rbx = t184;

    // 0x1422ddac3: shl r10, 0x28
    r10 = t185;

    // 0x1422ddac7: or r10, rax
    r10 = t186;

    // 0x1422ddaca: mov rcx, r10
    rcx = v8286;

    // 0x1422ddad2: and rcx, rax
    rcx = t187;

    // 0x1422ddad5: shr r10, 0x16
    r10 = t188;

    // 0x1422ddad9: and r10, rax
    r10 = t189;

    // 0x1422ddadc: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7809;

    // 0x1422ddaec: imul edx, ecx
    rdx = t190;

    // 0x1422ddaef: mov r11, rdx
    r11 = v8342;

    // 0x1422ddaf2: mov rax, rcx
    rax = v8297;

    // 0x1422ddaf5: imul rcx, rsi
    rcx = t191;

    // 0x1422ddaf9: imul rax, rdi
    rax = t192;

    // 0x1422ddafd: imul edi, r10d
    rdi = t193;

    // 0x1422ddb01: imul r10, rsi
    r10 = t194;

    // 0x1422ddb05: mov r8, r10
    r8 = v8363;

    // 0x1422ddb08: shl r8, 0x16
    r8 = t195;

    // 0x1422ddb0c: mov rdx, rax
    rdx = v8354;

    // 0x1422ddb0f: shl rdx, 0x16
    rdx = t196;

    // 0x1422ddb13: add rdx, rcx
    rdx = t197;

    // 0x1422ddb16: mov r9, rdx
    r9 = v8385;

    // 0x1422ddb19: add rdx, r8
    rdx = t198;

    // 0x1422ddb26: and r9, r8
    r9 = t199;

    // 0x1422ddb29: and rdx, r8
    rdx = t200;

    // 0x1422ddb2c: shr ebx, 4
    rbx = t201;

    // 0x1422ddb2f: imul esi, ebx
    rsi = t202;

    // 0x1422ddb32: add esi, r11d
    rsi = t203;

    // 0x1422ddb35: add edi, esi
    rdi = t204;

    // 0x1422ddb37: shr r10, 0x16
    r10 = t205;

    // 0x1422ddb3b: add r10d, edi
    r10 = t206;

    // 0x1422ddb3e: shr rax, 0x16
    rax = t207;

    // 0x1422ddb42: add eax, r10d
    rax = t208;

    // 0x1422ddb4a: seta sil
    rsi = t209;

    // 0x1422ddb51: adc esi, eax
    rsi = t210;

    // 0x1422ddb53: shl rsi, 0x2c
    rsi = t211;

    // 0x1422ddb57: or rsi, rdx
    rsi = t212;

    // 0x1422ddb64: imul rax, rsi
    rax = t213;

    // 0x1422ddb68: mov r9, qword ptr [rbp - 0x48]
    r9 = v7695;

    // 0x1422ddb6c: add rax, r9
    rax = t214;

    // 0x1422ddb6f: add r9, qword ptr [rbp - 0x10]
    r9 = v8536;

    // 0x1422ddb73: mov rdi, qword ptr [rbp - 8]
    rdi = v6655;

    // 0x1422ddb7b: mov r10, qword ptr [rbp - 0x40]
    r10 = v7676;

    // 0x1422ddb7f: add r10, rax
    r10 = v8560;

    // 0x1422ddb82: sub r9, rax
    r9 = v8546;

    // 0x1422ddb8f: imul r8, qword ptr [rbp - 0x90]
    r8 = t215;

    // 0x1422ddba1: add rax, r8
    rax = t216;

    // 0x1422ddbad: sub r8, rax
    r8 = v8580;

    // 0x1422ddbba: add rax, r8
    rax = t217;

    // 0x1422ddbc6: sub r8, rax
    r8 = v8609;

    // 0x1422ddbd3: add rax, r8
    rax = t218;

    // 0x1422ddbd6: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6326;

    // 0x1422ddbe2: sub r8, rax
    r8 = v8642;

    // 0x1422ddbef: add rax, r8
    rax = t219;

    // 0x1422ddbfa: sub r8, rax
    r8 = v8677;

    // 0x1422ddc07: add rax, r8
    rax = t220;

    // 0x1422ddc0a: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6708;

    // 0x1422ddc16: sub r8, rax
    r8 = v8710;

    // 0x1422ddc23: add rsi, r8
    rsi = t221;

    // 0x1422ddc26: mov rax, qword ptr [rbp - 0x118]
    rax = v6954;

    // 0x1422ddc35: or rax, rdx
    rax = v8728;

    // 0x1422ddc38: mov rsi, rdx
    rsi = v8728;

    // 0x1422ddc3b: mov r8, r9
    r8 = v8570;

    // 0x1422ddc42: add r8, r10
    r8 = v8562;

    // 0x1422ddc45: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2673;

    // 0x1422ddc53: mov r8, rcx
    r8 = v8660;

    // 0x1422ddc56: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3062;

    // 0x1422ddc6f: add r9, rcx
    r9 = v8818;

    // 0x1422ddc8e: add r10, r11
    r10 = v8846;

    // 0x1422ddc95: add r9, r10
    r9 = v8858;

    // 0x1422ddc98: sub r11, r10
    r11 = v8846;

    // 0x1422ddc9f: add r11, r9
    r11 = v8862;

    // 0x1422ddca2: mov rdi, rdx
    rdi = v8803;

    // 0x1422ddcb6: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2794;

    // 0x1422ddcbd: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3101;

    // 0x1422ddcc4: sub rcx, rax
    rcx = t222;

    // 0x1422ddcd1: add r8, rcx
    r8 = t223;

    // 0x1422ddcd4: mov rcx, qword ptr [rbp - 0x160]
    rcx = v2929;

    // 0x1422ddcdb: or rcx, rsi
    rcx = v8934;

    // 0x1422ddcde: or rcx, qword ptr [rbp - 0x98]
    rcx = v8936;

    // 0x1422ddce5: imul rcx, r8
    rcx = v8926;

    // 0x1422ddcf6: add r8, rcx
    r8 = t224;

    // 0x1422ddd0a: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v2867;

    // 0x1422ddd14: add r9, qword ptr [rbp - 0x140]
    r9 = t225;

    // 0x1422ddd24: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3196;

    // 0x1422ddd4b: mov rax, rdx
    rax = v8905;

    // 0x1422ddd57: mov rdx, rax
    rdx = v9059;

    // 0x1422ddd6a: sub r10d, r9d
    r10 = t226;

    // 0x1422ddd71: add r10d, r9d
    r10 = t227;

    // 0x1422ddd77: sub r8d, r10d
    r8 = t228;

    // 0x1422ddd7e: add r8d, r10d
    r8 = t227;

    // 0x1422ddd9b: mov rax, qword ptr [rbp - 0xe8]
    rax = v2897;

    // 0x1422dddb2: mov rsi, rbx
    rsi = v8985;

    // 0x1422dddbf: mov rax, qword ptr [rbp - 0xb0]
    rax = v2865;

    // 0x1422dddc8: mov rbx, rdx
    rbx = v9201;

    // 0x1422dddee: mov rax, rsi
    rax = v9181;

    // 0x1422dddfd: sub esi, r8d
    rsi = t229;

    // 0x1422dde07: sub edx, r8d
    rdx = t230;

    // 0x1422dde1a: sub ecx, r8d
    rcx = t231;

    // 0x1422dde20: sub eax, r8d
    rax = t232;

    // 0x1422dde23: add r8d, esi
    r8 = t227;

    // 0x1422dde26: sub edx, esi
    rdx = t230;

    // 0x1422dde28: sub ecx, esi
    rcx = t231;

    // 0x1422dde2a: sub eax, esi
    rax = t232;

    // 0x1422dde30: add r8d, edx
    r8 = t227;

    // 0x1422dde33: sub ecx, edx
    rcx = t231;

    // 0x1422dde35: sub eax, edx
    rax = t232;

    // 0x1422dde3a: add r8d, ecx
    r8 = t227;

    // 0x1422dde3d: sub eax, ecx
    rax = t232;

    // 0x1422dde45: add eax, r8d
    rax = t227;

    // 0x1422dde48: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2673;

    // 0x1422dde55: shr r9, 0x20
    r9 = t233;

    // 0x1422dde5d: sub r15d, r9d
    r15 = t234;

    // 0x1422dde65: add r15d, r9d
    r15 = t235;

    // 0x1422dde6c: sub edi, r15d
    rdi = t236;

    // 0x1422dde73: add edi, r15d
    rdi = t235;

    // 0x1422dde7b: sub eax, edi
    rax = t237;

    // 0x1422dde85: sub r10d, edi
    r10 = t238;

    // 0x1422dde88: sub r10d, eax
    r10 = t238;

    // 0x1422dde93: sub r13d, edi
    r13 = t239;

    // 0x1422dde96: sub r13d, eax
    r13 = t239;

    // 0x1422dde99: sub r13d, r10d
    r13 = t239;

    // 0x1422ddea4: sub r14d, edi
    r14 = t240;

    // 0x1422ddea7: lea ecx, [rdi + rax]
    rcx = t235;

    // 0x1422ddeaa: sub r14d, eax
    r14 = t240;

    // 0x1422ddead: add ecx, r10d
    rcx = t235;

    // 0x1422ddeb0: sub r14d, r10d
    r14 = t240;

    // 0x1422ddeb3: add ecx, r13d
    rcx = t235;

    // 0x1422ddeb6: sub r14d, r13d
    r14 = t240;

    // 0x1422ddebd: add r14d, ecx
    r14 = t235;

    // 0x1422ddec0: mov r12, rdx
    r12 = v9414;

    // 0x1422ddef6: imul rax, qword ptr [rbp - 0x90]
    rax = t241;

    // 0x1422ddefe: add rax, qword ptr [rbp - 0xf0]
    rax = t242;

    // 0x1422ddf05: add rax, qword ptr [rbp - 0x28]
    rax = v9679;

    // 0x1422ddf09: add rax, qword ptr [rbp - 0x58]
    rax = v9687;

    // 0x1422ddf0d: add rax, qword ptr [rbp - 0x48]
    rax = v9695;

    // 0x1422ddf11: add rax, qword ptr [rbp - 0x40]
    rax = v9703;

    // 0x1422ddf15: add rax, qword ptr [rbp - 0x18]
    rax = v9711;

    // 0x1422ddf19: add rax, qword ptr [rbp - 0x10]
    rax = v9719;

    // 0x1422ddf27: add rcx, rax
    rcx = t243;

    // 0x1422ddf2a: add rcx, qword ptr [rbp - 0x20]
    rcx = t244;

    // 0x1422ddf35: pop rbp
    rbp = v2057;

    // 0x1403d7997: mov rsp, r12
    rsp = v9636;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7341;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7407;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7468;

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
    rax = v8795;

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
    r10 = v8882;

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
    rdx = v8964;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d79a7: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t245;
    *(uint8_t*)0x7fff001fee4e = t246;
    *(uint8_t*)0x7fff001fee4d = t247;
    *(uint8_t*)0x7fff001fee4c = t248;
    *(uint8_t*)0x7fff001fee4b = t249;
    *(uint8_t*)0x7fff001fee4a = t250;
    *(uint8_t*)0x7fff001fee49 = t251;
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
    *(uint8_t*)0x7fff001fee77 = t252;
    *(uint8_t*)0x7fff001fee76 = t253;
    *(uint8_t*)0x7fff001fee75 = t254;
    *(uint8_t*)0x7fff001fee74 = t255;
    *(uint8_t*)0x7fff001fee73 = t256;
    *(uint8_t*)0x7fff001fee72 = t257;
    *(uint8_t*)0x7fff001fee71 = t258;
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
    *(uint8_t*)0x7fff001fee97 = t259;
    *(uint8_t*)0x7fff001fee96 = t260;
    *(uint8_t*)0x7fff001fee95 = t261;
    *(uint8_t*)0x7fff001fee94 = t262;
    *(uint8_t*)0x7fff001fee93 = t263;
    *(uint8_t*)0x7fff001fee92 = t264;
    *(uint8_t*)0x7fff001fee91 = t265;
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
    *(uint8_t*)0x7fff001feecf = t266;
    *(uint8_t*)0x7fff001feece = t267;
    *(uint8_t*)0x7fff001feecd = t268;
    *(uint8_t*)0x7fff001feecc = t269;
    *(uint8_t*)0x7fff001feecb = t270;
    *(uint8_t*)0x7fff001feeca = t271;
    *(uint8_t*)0x7fff001feec9 = t272;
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
    *(uint8_t*)0x7fff001fee27 = t273;
    *(uint8_t*)0x7fff001fee26 = t274;
    *(uint8_t*)0x7fff001fee25 = t275;
    *(uint8_t*)0x7fff001fee24 = t276;
    *(uint8_t*)0x7fff001fee23 = t277;
    *(uint8_t*)0x7fff001fee22 = t278;
    *(uint8_t*)0x7fff001fee21 = t279;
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
    *(uint8_t*)0x7fff001fef2f = t280;
    *(uint8_t*)0x7fff001fef2e = t281;
    *(uint8_t*)0x7fff001fef2d = t282;
    *(uint8_t*)0x7fff001fef2c = t283;
    *(uint8_t*)0x7fff001fef2b = t284;
    *(uint8_t*)0x7fff001fef2a = t285;
    *(uint8_t*)0x7fff001fef29 = t286;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t287;
    *(uint8_t*)0x7fff001fef3e = t288;
    *(uint8_t*)0x7fff001fef3d = t289;
    *(uint8_t*)0x7fff001fef3c = t290;
    *(uint8_t*)0x7fff001fef3b = t291;
    *(uint8_t*)0x7fff001fef3a = t292;
    *(uint8_t*)0x7fff001fef39 = t293;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t294;
    *(uint8_t*)0x7fff001fef46 = t295;
    *(uint8_t*)0x7fff001fef45 = t296;
    *(uint8_t*)0x7fff001fef44 = t297;
    *(uint8_t*)0x7fff001fef43 = t298;
    *(uint8_t*)0x7fff001fef42 = t299;
    *(uint8_t*)0x7fff001fef41 = t300;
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
    *(uint8_t*)0x7fff001fef67 = t301;
    *(uint8_t*)0x7fff001fef66 = t302;
    *(uint8_t*)0x7fff001fef65 = t303;
    *(uint8_t*)0x7fff001fef64 = t304;
    *(uint8_t*)0x7fff001fef63 = t305;
    *(uint8_t*)0x7fff001fef62 = t306;
    *(uint8_t*)0x7fff001fef61 = t307;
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
    *(uint8_t*)0x7fff001fef97 = t308;
    *(uint8_t*)0x7fff001fef96 = t309;
    *(uint8_t*)0x7fff001fef95 = t310;
    *(uint8_t*)0x7fff001fef94 = t311;
    *(uint8_t*)0x7fff001fef93 = t312;
    *(uint8_t*)0x7fff001fef92 = t313;
    *(uint8_t*)0x7fff001fef91 = t314;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t315;
    *(uint8_t*)0x7fff001fef9e = t316;
    *(uint8_t*)0x7fff001fef9d = t317;
    *(uint8_t*)0x7fff001fef9c = t318;
    *(uint8_t*)0x7fff001fef9b = t319;
    *(uint8_t*)0x7fff001fef9a = t320;
    *(uint8_t*)0x7fff001fef99 = t321;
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
    *(uint8_t*)0x7fff001fefb7 = t322;
    *(uint8_t*)0x7fff001fefb6 = t323;
    *(uint8_t*)0x7fff001fefb5 = t324;
    *(uint8_t*)0x7fff001fefb4 = t325;
    *(uint8_t*)0x7fff001fefb3 = t326;
    *(uint8_t*)0x7fff001fefb2 = t327;
    *(uint8_t*)0x7fff001fefb1 = t328;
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

    // 0x1403e4814: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400df875: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400df886: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1422dc97d: push rbp
    *(uint8_t*)0x7fff001fee37 = t301;
    *(uint8_t*)0x7fff001fee36 = t302;
    *(uint8_t*)0x7fff001fee35 = t303;
    *(uint8_t*)0x7fff001fee34 = t304;
    *(uint8_t*)0x7fff001fee33 = t305;
    *(uint8_t*)0x7fff001fee32 = t306;
    *(uint8_t*)0x7fff001fee31 = t307;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1422dc9b5: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v2807;

    // 0x1422dc9d8: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x7d40b4b1f4b35a46;

    // 0x1422dc9e3: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0xd;
    *(uint8_t*)0x7fff001fed76 = 0x89;
    *(uint8_t*)0x7fff001fed75 = 0x1e;
    *(uint8_t*)0x7fff001fed74 = 0xec;
    *(uint8_t*)0x7fff001fed73 = 0x41;
    *(uint8_t*)0x7fff001fed72 = 0xbe;
    *(uint8_t*)0x7fff001fed71 = 0x77;
    *(uint64_t*)0x7fff001fed70 = v2867;

    // 0x1422dc9f7: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x9b51571b1e9e6562;

    // 0x1422dca01: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2897;

    // 0x1422dca15: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x9b51571b1e9e6561;

    // 0x1422dca1c: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v2929;

    // 0x1422dca26: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2942;

    // 0x1422dca2d: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2865;

    // 0x1422dca43: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t329;
    *(uint8_t*)0x7fff001fecfe = t330;
    *(uint8_t*)0x7fff001fecfd = t331;
    *(uint8_t*)0x7fff001fecfc = t332;
    *(uint8_t*)0x7fff001fecfb = t333;
    *(uint8_t*)0x7fff001fecfa = t334;
    *(uint8_t*)0x7fff001fecf9 = t335;
    *(uint64_t*)0x7fff001fecf8 = v2993;

    // 0x1422dca58: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t336;
    *(uint8_t*)0x7fff001fed56 = t337;
    *(uint8_t*)0x7fff001fed55 = t338;
    *(uint8_t*)0x7fff001fed54 = t339;
    *(uint8_t*)0x7fff001fed53 = t340;
    *(uint8_t*)0x7fff001fed52 = t341;
    *(uint8_t*)0x7fff001fed51 = t342;
    *(uint64_t*)0x7fff001fed50 = v3008;

    // 0x1422dca67: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t343;
    *(uint8_t*)0x7fff001fedae = t344;
    *(uint8_t*)0x7fff001fedad = t345;
    *(uint8_t*)0x7fff001fedac = t346;
    *(uint8_t*)0x7fff001fedab = t347;
    *(uint8_t*)0x7fff001fedaa = t348;
    *(uint8_t*)0x7fff001feda9 = t349;
    *(uint64_t*)0x7fff001feda8 = v3021;

    // 0x1422dca76: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v3034;

    // 0x1422dca8d: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t350;
    *(uint8_t*)0x7fff001fee2e = t351;
    *(uint8_t*)0x7fff001fee2d = t352;
    *(uint8_t*)0x7fff001fee2c = t353;
    *(uint8_t*)0x7fff001fee2b = t354;
    *(uint8_t*)0x7fff001fee2a = t355;
    *(uint8_t*)0x7fff001fee29 = t356;
    *(uint64_t*)0x7fff001fee28 = v3049;

    // 0x1422dca99: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3062;

    // 0x1422dcaa8: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t357;
    *(uint8_t*)0x7fff001fee0e = t358;
    *(uint8_t*)0x7fff001fee0d = t359;
    *(uint8_t*)0x7fff001fee0c = t360;
    *(uint8_t*)0x7fff001fee0b = t361;
    *(uint8_t*)0x7fff001fee0a = t362;
    *(uint8_t*)0x7fff001fee09 = t363;
    *(uint64_t*)0x7fff001fee08 = v3075;

    // 0x1422dcab4: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t364;
    *(uint8_t*)0x7fff001fee06 = t365;
    *(uint8_t*)0x7fff001fee05 = t366;
    *(uint8_t*)0x7fff001fee04 = t367;
    *(uint8_t*)0x7fff001fee03 = t368;
    *(uint8_t*)0x7fff001fee02 = t369;
    *(uint8_t*)0x7fff001fee01 = t370;
    *(uint64_t*)0x7fff001fee00 = v3088;

    // 0x1422dcac0: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t371;
    *(uint8_t*)0x7fff001fecde = t372;
    *(uint8_t*)0x7fff001fecdd = t373;
    *(uint8_t*)0x7fff001fecdc = t374;
    *(uint8_t*)0x7fff001fecdb = t375;
    *(uint8_t*)0x7fff001fecda = t376;
    *(uint8_t*)0x7fff001fecd9 = t377;
    *(uint64_t*)0x7fff001fecd8 = v3101;

    // 0x1422dcad5: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3116;

    // 0x1422dcaf2: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xf8a16a0ed8213b15;

    // 0x1422dcaf8: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3155;

    // 0x1422dcb0b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xf8a16a0ed8213b16;

    // 0x1422dcb0e: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x7;
    *(uint8_t*)0x7fff001fedd6 = 0x48;
    *(uint8_t*)0x7fff001fedd5 = 0x72;
    *(uint8_t*)0x7fff001fedd4 = 0x9e;
    *(uint8_t*)0x7fff001fedd3 = 0x5b;
    *(uint8_t*)0x7fff001fedd2 = 0xad;
    *(uint8_t*)0x7fff001fedd1 = 0x43;
    *(uint64_t*)0x7fff001fedd0 = v2794;

    // 0x1422dcb18: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3196;

    // 0x1422dcb49: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x1422dcba9: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3382;

    // 0x1422dcbbb: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3047;

    // 0x1422dcc67: cmp r8, r9
    *(bytes<0>*)<sym> = v3465;

    // 0x1422dcc6d: cmp rcx, r9
    *(bytes<0>*)<sym> = v3600;

    // 0x1422dcc86: cmp rsi, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422dcc8f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422dccc1: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3749;

    // 0x1422dcccb: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3790;

    // 0x1422dccde: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3823;

    // 0x1422dcce5: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3842;

    // 0x1422dcd18: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3908;

    // 0x1422dcd23: cmp rsi, rcx
    *(bytes<0>*)<sym> = v3901;

    // 0x1422dcd26: adc eax, edx
    *(bytes<0>*)<sym> = t378;

    // 0x1422dcd36: and edi, ecx
    *(bytes<0>*)<sym> = t379;

    // 0x1422dcd43: shr edi, 4
    *(bytes<0>*)<sym> = t380;

    // 0x1422dcd5b: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x1422dcd69: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t381;
    *(uint8_t*)0x7fff001fedbe = t382;
    *(uint8_t*)0x7fff001fedbd = t383;
    *(uint8_t*)0x7fff001fedbc = t384;
    *(uint8_t*)0x7fff001fedbb = t385;
    *(uint8_t*)0x7fff001fedba = t386;
    *(uint8_t*)0x7fff001fedb9 = t387;
    *(uint64_t*)0x7fff001fedb8 = v4033;

    // 0x1422dcd78: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t388;
    *(uint8_t*)0x7fff001fed96 = t389;
    *(uint8_t*)0x7fff001fed95 = t390;
    *(uint8_t*)0x7fff001fed94 = t391;
    *(uint8_t*)0x7fff001fed93 = t392;
    *(uint8_t*)0x7fff001fed92 = t393;
    *(uint8_t*)0x7fff001fed91 = t394;
    *(uint64_t*)0x7fff001fed90 = v4055;

    // 0x1422dcdc0: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t395;
    *(uint8_t*)0x7fff001fedc6 = t396;
    *(uint8_t*)0x7fff001fedc5 = t397;
    *(uint8_t*)0x7fff001fedc4 = t398;
    *(uint8_t*)0x7fff001fedc3 = t399;
    *(uint8_t*)0x7fff001fedc2 = t400;
    *(uint8_t*)0x7fff001fedc1 = t401;
    *(uint64_t*)0x7fff001fedc0 = v4130;

    // 0x1422dcdc7: cmp r9, rdx
    *(bytes<0>*)<sym> = t402;

    // 0x1422dcddb: cmp rdx, rbx
    *(bytes<0>*)<sym> = t403;

    // 0x1422dce13: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t404;
    *(uint8_t*)0x7fff001fed8e = t405;
    *(uint8_t*)0x7fff001fed8d = t406;
    *(uint8_t*)0x7fff001fed8c = t407;
    *(uint8_t*)0x7fff001fed8b = t408;
    *(uint8_t*)0x7fff001fed8a = t409;
    *(uint8_t*)0x7fff001fed89 = t410;
    *(uint64_t*)0x7fff001fed88 = v4277;

    // 0x1422dce38: cmp r13, rdi
    *(bytes<0>*)<sym> = t411;

    // 0x1422dce66: cmp rdi, rcx
    *(bytes<0>*)<sym> = t412;

    // 0x1422dce77: cmp r10, r9
    *(bytes<0>*)<sym> = t413;

    // 0x1422dce7d: cmp rax, r10
    *(bytes<0>*)<sym> = t414;

    // 0x1422dceb1: mov qword ptr [rax + rcx], r8
    *(uint8_t*)0x7fff001ff00f = 0x30;
    *(uint8_t*)0x7fff001ff00e = 0x51;
    *(uint8_t*)0x7fff001ff00d = 0x7e;
    *(uint8_t*)0x7fff001ff00c = 0xb8;
    *(uint8_t*)0x7fff001ff00b = 0xe4;
    *(uint8_t*)0x7fff001ff00a = 0x47;
    *(uint8_t*)0x7fff001ff009 = 0x69;
    *(uint64_t*)0x7fff001ff008 = v4510;

    // 0x1422dced1: movups xmmword ptr [rax + r11], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x1422dcf11: lea ecx, [rdx + r13]
    *(bytes<0>*)<sym> = t415;

    // 0x1422dcf15: and ecx, 0x7fffff
    *(bytes<0>*)<sym> = t416;

    // 0x1422dcf24: cmp ecx, edx
    *(bytes<0>*)<sym> = t417;

    // 0x1422dcf2a: add esi, edi
    *(bytes<0>*)<sym> = t418;

    // 0x1422dcf40: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t419;

    // 0x1422dcf4a: and r8d, edi
    *(bytes<0>*)<sym> = t420;

    // 0x1422dcf4d: add r8d, edx
    *(bytes<0>*)<sym> = t421;

    // 0x1422dcfe4: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4775;

    // 0x1422dd057: mov dword ptr [rbp - 0xa8], edi
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x1422dd098: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422dd09f: mov dword ptr [rbp - 0xa0], esi
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x1422dd0b1: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5127;

    // 0x1422dd0ca: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v5177;

    // 0x1422dd1a5: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t422;
    *(uint8_t*)0x7fff001fecf6 = t423;
    *(uint8_t*)0x7fff001fecf5 = t424;
    *(uint8_t*)0x7fff001fecf4 = t425;
    *(uint8_t*)0x7fff001fecf3 = t426;
    *(uint8_t*)0x7fff001fecf2 = t427;
    *(uint8_t*)0x7fff001fecf1 = t428;
    *(uint64_t*)0x7fff001fecf0 = v5434;

    // 0x1422dd1fb: cmp r8, rax
    *(bytes<0>*)<sym> = t429;

    // 0x1422dd206: and eax, esi
    *(bytes<0>*)<sym> = t430;

    // 0x1422dd20b: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t431;
    *(uint8_t*)0x7fff001feda6 = t432;
    *(uint8_t*)0x7fff001feda5 = t433;
    *(uint8_t*)0x7fff001feda4 = t434;
    *(uint8_t*)0x7fff001feda3 = t435;
    *(uint8_t*)0x7fff001feda2 = t436;
    *(uint8_t*)0x7fff001feda1 = t437;
    *(uint64_t*)0x7fff001feda0 = v5551;

    // 0x1422dd27c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5683;

    // 0x1422dd2a3: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x11c47db318feca6;

    // 0x1422dd2a9: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5746;

    // 0x1422dd2ff: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5de46fd7f1fc33e6;

    // 0x1422dd305: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5861;

    // 0x1422dd310: mov dword ptr [rbp - 0xd4], r8d
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x1422dd352: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xae5df10cdbfe8693;

    // 0x1422dd358: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5958;

    // 0x1422dd367: mov dword ptr [rbp - 0xd0], ecx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1422dd39d: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6033;

    // 0x1422dd3ab: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x58;
    *(uint8_t*)0x7fff001fed06 = 0x58;
    *(uint8_t*)0x7fff001fed05 = 0xc7;
    *(uint8_t*)0x7fff001fed04 = 0x6f;
    *(uint8_t*)0x7fff001fed03 = 0x61;
    *(uint8_t*)0x7fff001fed02 = 0x92;
    *(uint8_t*)0x7fff001fed01 = 0x9;
    *(uint64_t*)0x7fff001fed00 = v6062;

    // 0x1422dd48d: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6326;

    // 0x1422dd4d6: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xd7b56c176cbe2030;

    // 0x1422dd4e3: mov dword ptr [rbp - 0xcc], ebx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x1422dd51c: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0xad;
    *(uint8_t*)0x7fff001fed0e = 0x3c;
    *(uint8_t*)0x7fff001fed0d = 0xa6;
    *(uint8_t*)0x7fff001fed0c = 0x18;
    *(uint8_t*)0x7fff001fed0b = 0x29;
    *(uint8_t*)0x7fff001fed0a = 0x8c;
    *(uint8_t*)0x7fff001fed09 = 0xe6;
    *(uint64_t*)0x7fff001fed08 = v6498;

    // 0x1422dd59a: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6655;

    // 0x1422dd5c6: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6708;

    // 0x1422dd5dd: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x82b92784747f323a;

    // 0x1422dd627: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xeb2e9c8ab674351b;

    // 0x1422dd62d: mov dword ptr [rbp - 0xc4], ebx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x1422dd66c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x686e27f6638e3e5b;

    // 0x1422dd681: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6923;

    // 0x1422dd690: mov dword ptr [rbp - 0xc8], ecx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1422dd6c7: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0x74;
    *(uint8_t*)0x7fff001fed16 = 0x8;
    *(uint8_t*)0x7fff001fed15 = 0xe9;
    *(uint8_t*)0x7fff001fed14 = 0x16;
    *(uint8_t*)0x7fff001fed13 = 0x51;
    *(uint8_t*)0x7fff001fed12 = 0x39;
    *(uint8_t*)0x7fff001fed11 = 0xc9;
    *(uint64_t*)0x7fff001fed10 = v7010;

    // 0x1422dd705: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6954;

    // 0x1422dd70f: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t438;
    *(uint8_t*)0x7fff001fee16 = t439;
    *(uint8_t*)0x7fff001fee15 = t440;
    *(uint8_t*)0x7fff001fee14 = t441;
    *(uint8_t*)0x7fff001fee13 = t442;
    *(uint8_t*)0x7fff001fee12 = t443;
    *(uint8_t*)0x7fff001fee11 = t444;
    *(uint64_t*)0x7fff001fee10 = v7113;

    // 0x1422dd795: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7258;

    // 0x1422dd7dc: mov qword ptr [rax], rdi
    *(uint8_t*)0x7fff001fee47 = t445;
    *(uint8_t*)0x7fff001fee46 = t446;
    *(uint8_t*)0x7fff001fee45 = t447;
    *(uint8_t*)0x7fff001fee44 = t448;
    *(uint8_t*)0x7fff001fee43 = t449;
    *(uint8_t*)0x7fff001fee42 = t450;
    *(uint8_t*)0x7fff001fee41 = t451;
    *(uint64_t*)0x7fff001fee40 = v7351;

    // 0x1422dd7df: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v7341;

    // 0x1422dd80f: mov qword ptr [rdi + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t452;
    *(uint8_t*)0x7fff001fee96 = t453;
    *(uint8_t*)0x7fff001fee95 = t454;
    *(uint8_t*)0x7fff001fee94 = t455;
    *(uint8_t*)0x7fff001fee93 = t456;
    *(uint8_t*)0x7fff001fee92 = t457;
    *(uint8_t*)0x7fff001fee91 = t458;
    *(uint64_t*)0x7fff001fee90 = v7407;

    // 0x1422dd846: mov qword ptr [rdi + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t459;
    *(uint8_t*)0x7fff001feece = t460;
    *(uint8_t*)0x7fff001feecd = t461;
    *(uint8_t*)0x7fff001feecc = t462;
    *(uint8_t*)0x7fff001feecb = t463;
    *(uint8_t*)0x7fff001feeca = t464;
    *(uint8_t*)0x7fff001feec9 = t465;
    *(uint64_t*)0x7fff001feec8 = v7468;

    // 0x1422dd86c: mov qword ptr [rdi + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7499;

    // 0x1422dd924: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v7676;

    // 0x1422dd92b: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v7695;

    // 0x1422dd985: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v7809;

    // 0x1422dd9f2: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t466;
    *(uint8_t*)0x7fff001fedae = t467;
    *(uint8_t*)0x7fff001fedad = t468;
    *(uint8_t*)0x7fff001fedac = t469;
    *(uint8_t*)0x7fff001fedab = t470;
    *(uint8_t*)0x7fff001fedaa = t471;
    *(uint8_t*)0x7fff001feda9 = t472;
    *(uint64_t*)0x7fff001feda8 = v7937;

    // 0x1422dda0c: mov ecx, edx
    *(bytes<0>*)<sym> = t473;

    // 0x1422dda0e: and ecx, r10d
    *(bytes<0>*)<sym> = t474;

    // 0x1422dda11: imul r13d, ecx
    *(bytes<0>*)<sym> = t475;

    // 0x1422dda18: imul r12d, edx
    *(bytes<0>*)<sym> = t476;

    // 0x1422dda1c: shr edx, 0x14
    *(bytes<0>*)<sym> = t477;

    // 0x1422dda1f: imul edx, r8d
    *(bytes<0>*)<sym> = t478;

    // 0x1422dda2a: imul r11d, r10d
    *(bytes<0>*)<sym> = t479;

    // 0x1422dda35: imul eax, r10d
    *(bytes<0>*)<sym> = t480;

    // 0x1422dda39: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t481;
    *(uint8_t*)0x7fff001fee0e = t482;
    *(uint8_t*)0x7fff001fee0d = t483;
    *(uint8_t*)0x7fff001fee0c = t484;
    *(uint8_t*)0x7fff001fee0b = t485;
    *(uint8_t*)0x7fff001fee0a = t486;
    *(uint8_t*)0x7fff001fee09 = t487;
    *(uint64_t*)0x7fff001fee08 = v8042;

    // 0x1422dda3d: imul ecx, esi
    *(bytes<0>*)<sym> = t488;

    // 0x1422dda40: imul r8d, esi
    *(bytes<0>*)<sym> = t489;

    // 0x1422dda64: add qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t490;
    *(uint8_t*)0x7fff001fedde = t491;
    *(uint8_t*)0x7fff001feddd = t492;
    *(uint8_t*)0x7fff001feddc = t493;
    *(uint8_t*)0x7fff001feddb = t494;
    *(uint8_t*)0x7fff001fedda = t495;
    *(uint8_t*)0x7fff001fedd9 = t496;
    *(uint64_t*)0x7fff001fedd8 = v7956;

    // 0x1422dda76: cmp r15, rax
    *(bytes<0>*)<sym> = t497;

    // 0x1422dda7d: add edx, r12d
    *(bytes<0>*)<sym> = t498;

    // 0x1422dda80: add r8d, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t499;

    // 0x1422dda84: add r8d, edx
    *(bytes<0>*)<sym> = t500;

    // 0x1422dda87: add ecx, r13d
    *(bytes<0>*)<sym> = t501;

    // 0x1422dda8a: add r14d, ecx
    *(bytes<0>*)<sym> = t502;

    // 0x1422dda8d: add ebx, r11d
    *(bytes<0>*)<sym> = t503;

    // 0x1422dda90: add ebx, r14d
    *(bytes<0>*)<sym> = t504;

    // 0x1422dda93: shl r8d, 0x14
    *(bytes<0>*)<sym> = t505;

    // 0x1422dda97: cmp r9, rax
    *(bytes<0>*)<sym> = t506;

    // 0x1422dda9a: adc r10d, ebx
    *(bytes<0>*)<sym> = t507;

    // 0x1422dda9d: add r10d, r8d
    *(bytes<0>*)<sym> = t508;

    // 0x1422ddab1: cmp rax, r9
    *(bytes<0>*)<sym> = t509;

    // 0x1422ddab4: adc r10d, dword ptr [rbp - 0x148]
    *(bytes<0>*)<sym> = t510;

    // 0x1422ddac0: and ebx, r10d
    *(bytes<0>*)<sym> = t511;

    // 0x1422ddaec: imul edx, ecx
    *(bytes<0>*)<sym> = t512;

    // 0x1422ddafd: imul edi, r10d
    *(bytes<0>*)<sym> = t513;

    // 0x1422ddb2c: shr ebx, 4
    *(bytes<0>*)<sym> = t514;

    // 0x1422ddb2f: imul esi, ebx
    *(bytes<0>*)<sym> = t515;

    // 0x1422ddb32: add esi, r11d
    *(bytes<0>*)<sym> = t516;

    // 0x1422ddb35: add edi, esi
    *(bytes<0>*)<sym> = t517;

    // 0x1422ddb3b: add r10d, edi
    *(bytes<0>*)<sym> = t518;

    // 0x1422ddb42: add eax, r10d
    *(bytes<0>*)<sym> = t519;

    // 0x1422ddb47: cmp rcx, r9
    *(bytes<0>*)<sym> = t520;

    // 0x1422ddb4e: cmp rdx, r9
    *(bytes<0>*)<sym> = t521;

    // 0x1422ddb51: adc esi, eax
    *(bytes<0>*)<sym> = t522;

    // 0x1422ddba9: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8594;

    // 0x1422ddbc2: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8627;

    // 0x1422ddbde: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8662;

    // 0x1422ddbf6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8695;

    // 0x1422ddc12: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8730;

    // 0x1422ddc31: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8765;

    // 0x1422ddc4c: mov qword ptr [rdx + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x30;
    *(uint8_t*)0x7fff001fef36 = 0x51;
    *(uint8_t*)0x7fff001fef35 = 0x7e;
    *(uint8_t*)0x7fff001fef34 = 0xb8;
    *(uint8_t*)0x7fff001fef33 = 0xe4;
    *(uint8_t*)0x7fff001fef32 = 0x47;
    *(uint8_t*)0x7fff001fef31 = 0x69;
    *(uint64_t*)0x7fff001fef30 = v8795;

    // 0x1422ddca5: mov qword ptr [rdx + 0x128], r11
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8882;

    // 0x1422ddcf9: mov qword ptr [rdi + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t523;
    *(uint8_t*)0x7fff001fefb6 = t524;
    *(uint8_t*)0x7fff001fefb5 = t525;
    *(uint8_t*)0x7fff001fefb4 = t526;
    *(uint8_t*)0x7fff001fefb3 = t527;
    *(uint8_t*)0x7fff001fefb2 = t528;
    *(uint8_t*)0x7fff001fefb1 = t529;
    *(uint64_t*)0x7fff001fefb0 = v8964;

    // 0x1422ddd34: mov dword ptr [rbp - 0x50], eax
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1422ddd53: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9066;

    // 0x1422ddd6a: sub r10d, r9d
    *(bytes<0>*)<sym> = t530;

    // 0x1422ddd71: add r10d, r9d
    *(bytes<0>*)<sym> = t531;

    // 0x1422ddd77: sub r8d, r10d
    *(bytes<0>*)<sym> = t532;

    // 0x1422dddde: mov dword ptr [rbp - 0x38], eax
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1422dddfd: sub esi, r8d
    *(bytes<0>*)<sym> = t533;

    // 0x1422dde07: sub edx, r8d
    *(bytes<0>*)<sym> = t534;

    // 0x1422dde1a: sub ecx, r8d
    *(bytes<0>*)<sym> = t535;

    // 0x1422dde20: sub eax, r8d
    *(bytes<0>*)<sym> = t536;

    // 0x1422dde4f: mov dword ptr [rdx + 0x198], eax
    *(uint8_t*)0x7fff001fefdb = t537;
    *(uint8_t*)0x7fff001fefda = t538;
    *(uint8_t*)0x7fff001fefd9 = t539;
    *(uint32_t*)0x7fff001fefd8 = v9111;

    // 0x1422dde5d: sub r15d, r9d
    *(bytes<0>*)<sym> = t540;

    // 0x1422dde65: add r15d, r9d
    *(bytes<0>*)<sym> = t541;

    // 0x1422dde6c: sub edi, r15d
    *(bytes<0>*)<sym> = t542;

    // 0x1422dde7b: sub eax, edi
    *(bytes<0>*)<sym> = t543;

    // 0x1422dde85: sub r10d, edi
    *(bytes<0>*)<sym> = t544;

    // 0x1422dde93: sub r13d, edi
    *(bytes<0>*)<sym> = t545;

    // 0x1422ddea4: sub r14d, edi
    *(bytes<0>*)<sym> = t546;

    // 0x1422ddec3: mov dword ptr [rdx + 0x19c], r14d
    *(uint8_t*)0x7fff001fefdf = t547;
    *(uint8_t*)0x7fff001fefde = t548;
    *(uint8_t*)0x7fff001fefdd = t549;
    *(uint8_t*)0x7fff001fefdc = t550;
    *(uint32_t*)0x7fff001fefdc = v9450;

    // 0x1422ddedb: mov dword ptr [rdx + 0x1a0], 0x9be5fe99
    *(uint8_t*)0x7fff001fefe3 = 0x9b;
    *(uint8_t*)0x7fff001fefe2 = 0xe5;
    *(uint8_t*)0x7fff001fefe1 = 0xfe;
    *(uint8_t*)0x7fff001fefe0 = 0x99;
    *(uint32_t*)0x7fff001fefe0 = 0x9be5fe99;

    // 0x1422ddee5: mov qword ptr [rdx + 0x1a4], rax
    *(uint8_t*)0x7fff001fefeb = 0xed;
    *(uint8_t*)0x7fff001fefea = 0x25;
    *(uint8_t*)0x7fff001fefe9 = 0xe6;
    *(uint8_t*)0x7fff001fefe8 = 0x48;
    *(uint8_t*)0x7fff001fefe7 = 0x7;
    *(uint8_t*)0x7fff001fefe6 = 0x86;
    *(uint8_t*)0x7fff001fefe5 = 0x25;
    *(uint64_t*)0x7fff001fefe4 = v9647;

    // 0x1403d799a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x79;
    *(uint64_t*)0x7fff001fee38 = 0x1403d799f;

    // 0x1403d79a7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x79;
    *(uint64_t*)0x7fff001feff8 = 0x1403d79ab;

    // 0x30517eb8e4477d98: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = 0x24;
```
