# Devirtualized pseudocode — chain driver_14044fbb7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044fbb7` |
| seed | `0x28336c1d092a6c93` |
| insns_emulated | `4000` |
| expected_insns | `740` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18fc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 706 |
| raw mem_writes | 7411 |
| stmts after lifting | 8117 |
| constant-only writes before fold | 7341 |
| constant-only writes after fold  | 7341 |
| byte-stores coalesced | 95 |
| stmts killed by DCE | 6805 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x18fe
```

## CSE common sub-expressions

```
    t1 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
    t2 = (v3311 - v3072)
    t3 = (v3324 - v3304)
    t4 = (v3340 + v3332)
    t5 = (v3365 - v3350)
    t6 = (v3381 + v3373)
    t7 = (v3391 + v3350)
    t8 = (v3407 + v3399)
    t9 = (v3799 ^ v3797)
   t10 = (v3801 * v3797)
   t11 = (v3812 >> 0x3c)
   t12 = (v3821 >> 0x20)
   t13 = (v3823 >> (zext<64>(extract<7:0>(v3814)) & 0x3f))
   t14 = (v3830 ^ v3808)
   t15 = (v3857 * v3797)
   t16 = (v3870 ^ v3868)
   t17 = (v3874 * v3868)
   t18 = (v3885 >> 0x3c)
   t19 = (v3894 >> 0x20)
   t20 = (v3896 >> (zext<64>(extract<7:0>(v3887)) & 0x3f))
   t21 = (v3903 ^ v3881)
   t22 = (v3910 * v3868)
   t23 = (v3864 ^ v3917)
   t24 = concat(0x0, ((v3987 == 1) ? 0x1 : 0x0))
   t25 = (v3997 ^ v3995)
   t26 = (v3999 * v3995)
   t27 = (v4010 >> 0x3c)
   t28 = (v4019 >> 0x20)
   t29 = (v4021 >> (zext<64>(extract<7:0>(v4012)) & 0x3f))
   t30 = (v4028 ^ v4006)
   t31 = (v4035 * v3995)
   t32 = (v4042 ^ v3917)
   t33 = concat(0x0, ((v4068 == 1) ? 0x1 : 0x0))
   t34 = (v4087 ^ v4085)
   t35 = (v4089 * v4085)
   t36 = (v4100 >> 0x3c)
   t37 = (v4109 >> 0x20)
   t38 = (v4111 >> (zext<64>(extract<7:0>(v4102)) & 0x3f))
   t39 = (v4118 ^ v4096)
   t40 = (v4125 * v4085)
   t41 = concat(0x0, (((v3987 == 1) ? 0x1 : 0x0) & ((v4068 == 1) ? 0x1 : 0x0)))
   t42 = concat(0x0, ((((v3987 == 1) ? 0x1 : 0x0) & ((v4068 == 1) ? 0x1 : 0x0)) & 0x1))
   t43 = (v4132 ^ v3917)
   t44 = concat(0x0, ((v4172 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v4176)
   t46 = (v4188 ^ v4186)
   t47 = (v4190 * v4186)
   t48 = (v4201 >> 0x3c)
   t49 = (v4210 >> 0x20)
   t50 = (v4212 >> (zext<64>(extract<7:0>(v4203)) & 0x3f))
   t51 = (v4219 ^ v4197)
   t52 = (v4226 * v4186)
   t53 = (v4233 ^ v3917)
   t54 = (v4263 - v4255)
   t55 = (v4273 + v4265)
   t56 = zext<?>(v4284)
   t57 = zext<?>(v4287)
   t58 = (v4310 ^ v4308)
   t59 = (v4312 * v4308)
   t60 = (v4323 >> 0x3c)
   t61 = (v4332 >> 0x20)
   t62 = (v4334 >> (zext<64>(extract<7:0>(v4325)) & 0x3f))
   t63 = (v4275 * v4295)
   t64 = (v4348 + v4255)
   t65 = (v4341 ^ v4319)
   t66 = (v4360 * v4308)
   t67 = (v4373 ^ v4371)
   t68 = (v4375 * v4371)
   t69 = (v4386 >> 0x3c)
   t70 = (v4395 >> 0x20)
   t71 = (v4397 >> (zext<64>(extract<7:0>(v4388)) & 0x3f))
   t72 = (v4404 ^ v4382)
   t73 = (v4411 * v4371)
   t74 = (v4433 - v4352)
   t75 = (v4367 ^ v4418)
   t76 = concat(0x0, ((v4475 == 1) ? 0x1 : 0x0))
   t77 = (v4485 ^ v4483)
   t78 = (v4487 * v4483)
   t79 = (v4498 >> 0x3c)
   t80 = (v4507 >> 0x20)
   t81 = (v4509 >> (zext<64>(extract<7:0>(v4500)) & 0x3f))
   t82 = (v4516 ^ v4494)
   t83 = (v4523 * v4483)
   t84 = (v4530 ^ v4418)
   t85 = concat(0x0, ((v4556 == 1) ? 0x1 : 0x0))
   t86 = (v4573 ^ v4571)
   t87 = (v4586 * v4571)
   t88 = (v4597 >> 0x3c)
   t89 = (v4606 >> 0x20)
   t90 = (v4608 >> (zext<64>(extract<7:0>(v4599)) & 0x3f))
   t91 = (v4615 ^ v4593)
   t92 = (v4622 * v4571)
   t93 = zext<?>(v4633)
   t94 = concat(extract<63:8>(v4634), (((v4475 == 1) ? 0x1 : 0x0) & ((v4556 == 1) ? 0x1 : 0x0)))
   t95 = concat(extract<63:8>(v4634), 0x0)
   t96 = (v4629 ^ v4418)
   t97 = concat(0x0, ((v4674 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v4678)
   t99 = (v4690 ^ v4688)
  t100 = (v4692 * v4688)
  t101 = (v4703 >> 0x3c)
  t102 = (v4712 >> 0x20)
  t103 = (v4714 >> (zext<64>(extract<7:0>(v4705)) & 0x3f))
  t104 = (v4721 ^ v4699)
  t105 = (v4743 * v4688)
  t106 = (v4750 ^ v4418)
  t107 = (v4774 - v4772)
  t108 = (v4784 + v4776)
  t109 = -(v4772)
  t110 = (v4834 + v4826)
  t111 = (v4352 + v2981)
  t112 = (v4868 + v4860)
  t113 = (v4980 * v4984)
  t114 = (v5073 ^ v3100)
  t115 = (v4982 - v5175)
  t116 = (v5201 + v5175)
  t117 = (v5213 - v5205)
  t118 = (v5215 * v5091)
  t119 = (v5008 - v5205)
  t120 = (v5010 - v5205)
  t121 = (v5245 - v5205)
  t122 = (v5223 + v5205)
  t123 = (v5229 - v5223)
  t124 = (v5237 - v5223)
  t125 = (v5247 - v5223)
  t126 = (v5390 - v5382)
  t127 = (v5392 + v5400)
  t128 = (v5412 | v3955)
  t129 = (v5414 * v5402)
  t130 = (v5464 - v5432)
  t131 = (v5472 + v5480)
  t132 = (v5436 - v5432)
  t133 = (v5432 + v5382)
  t134 = (v5526 + v5518)
  t135 = (v5410 * v5633)
  t136 = (v5639 * v5635)
  t137 = (v5645 * v5647)
  t138 = (v5625 ^ v5653)
  t139 = (v5662 - v5633)
  t140 = (v5672 * v5655)
  t141 = (v5655 + v5664)
  t142 = (v5679 + v5664)
  t143 = (v5649 + v5633)
  t144 = (v5871 - v5873)
  t145 = (v5903 * v5875)
  t146 = (v5910 + v5873)
  t147 = zext<?>(v5935)
  t148 = concat(extract<63:8>(v5936), (((v4172 == 1) ? 0x1 : 0x0) & ((v3987 == 1) ? 0x1 : 0x0)))
  t149 = concat(extract<63:8>(v5936), ((((v4172 == 1) ? 0x1 : 0x0) & ((v3987 == 1) ? 0x1 : 0x0)) & 0x1))
  t150 = zext<?>(v5989)
  t151 = zext<?>(v5994)
  t152 = (v5995 | v5981)
  t153 = zext<?>(v6009)
  t154 = concat(extract<63:8>(v6010), (((v4674 == 1) ? 0x1 : 0x0) & ((v4475 == 1) ? 0x1 : 0x0)))
  t155 = concat(extract<63:8>(v6010), 0x0)
  t156 = (v6044 * v6037)
  t157 = (v6050 * v6052)
  t158 = extract<127:64>((zext<?>(v6050) * 0x9e0614711b418362))
  t159 = (v6055 + v6046)
  t160 = (v6054 + v6067)
  t161 = ((v6077 + v6059) + zext<?>(v6071))
  t162 = zext<?>(v6153)
  t163 = zext<?>(v6161)
  t164 = (v6178 - v6176)
  t165 = (v6169 * v6180)
  t166 = (v6188 + v6176)
  t167 = (v6213 - v6211)
  t168 = (v6223 + v6215)
  t169 = (v6245 - v6237)
  t170 = (v6237 + v2981)
  t171 = (v6267 + v6259)
  t172 = (v6334 * v4288)
  t173 = (v6324 - v6336)
  t174 = (v6348 + v6340)
  t175 = (v6332 + v6362)
  t176 = (v6390 + v6382)
  t177 = (v6412 + v6336)
  t178 = (v6452 + v6444)
  t179 = (v6454 + v4902)
  t180 = extract<63:56>(v2048)
  t181 = extract<55:48>(v2048)
  t182 = extract<47:40>(v2048)
  t183 = extract<39:32>(v2048)
  t184 = extract<31:24>(v2048)
  t185 = extract<23:16>(v2048)
  t186 = extract<15:8>(v2048)
  t187 = extract<63:56>(v2050)
  t188 = extract<55:48>(v2050)
  t189 = extract<47:40>(v2050)
  t190 = extract<39:32>(v2050)
  t191 = extract<31:24>(v2050)
  t192 = extract<23:16>(v2050)
  t193 = extract<15:8>(v2050)
  t194 = extract<63:56>(v2054)
  t195 = extract<55:48>(v2054)
  t196 = extract<47:40>(v2054)
  t197 = extract<39:32>(v2054)
  t198 = extract<31:24>(v2054)
  t199 = extract<23:16>(v2054)
  t200 = extract<15:8>(v2054)
  t201 = extract<63:56>(v2058)
  t202 = extract<55:48>(v2058)
  t203 = extract<47:40>(v2058)
  t204 = extract<39:32>(v2058)
  t205 = extract<31:24>(v2058)
  t206 = extract<23:16>(v2058)
  t207 = extract<15:8>(v2058)
  t208 = extract<63:56>(v2056)
  t209 = extract<55:48>(v2056)
  t210 = extract<47:40>(v2056)
  t211 = extract<39:32>(v2056)
  t212 = extract<31:24>(v2056)
  t213 = extract<23:16>(v2056)
  t214 = extract<15:8>(v2056)
  t215 = extract<63:56>(v2051)
  t216 = extract<55:48>(v2051)
  t217 = extract<47:40>(v2051)
  t218 = extract<39:32>(v2051)
  t219 = extract<31:24>(v2051)
  t220 = extract<23:16>(v2051)
  t221 = extract<15:8>(v2051)
  t222 = extract<63:56>(v2053)
  t223 = extract<55:48>(v2053)
  t224 = extract<47:40>(v2053)
  t225 = extract<39:32>(v2053)
  t226 = extract<31:24>(v2053)
  t227 = extract<23:16>(v2053)
  t228 = extract<15:8>(v2053)
  t229 = extract<63:56>(v2055)
  t230 = extract<55:48>(v2055)
  t231 = extract<47:40>(v2055)
  t232 = extract<39:32>(v2055)
  t233 = extract<31:24>(v2055)
  t234 = extract<23:16>(v2055)
  t235 = extract<15:8>(v2055)
  t236 = extract<63:56>(v2057)
  t237 = extract<55:48>(v2057)
  t238 = extract<47:40>(v2057)
  t239 = extract<39:32>(v2057)
  t240 = extract<31:24>(v2057)
  t241 = extract<23:16>(v2057)
  t242 = extract<15:8>(v2057)
  t243 = extract<63:56>(v2403)
  t244 = extract<55:48>(v2403)
  t245 = extract<47:40>(v2403)
  t246 = extract<39:32>(v2403)
  t247 = extract<31:24>(v2403)
  t248 = extract<23:16>(v2403)
  t249 = extract<15:8>(v2403)
  t250 = extract<63:56>(v2059)
  t251 = extract<55:48>(v2059)
  t252 = extract<47:40>(v2059)
  t253 = extract<39:32>(v2059)
  t254 = extract<31:24>(v2059)
  t255 = extract<23:16>(v2059)
  t256 = extract<15:8>(v2059)
  t257 = extract<63:56>(v2049)
  t258 = extract<55:48>(v2049)
  t259 = extract<47:40>(v2049)
  t260 = extract<39:32>(v2049)
  t261 = extract<31:24>(v2049)
  t262 = extract<23:16>(v2049)
  t263 = extract<15:8>(v2049)
  t264 = extract<63:56>(v3023)
  t265 = extract<55:48>(v3023)
  t266 = extract<47:40>(v3023)
  t267 = extract<39:32>(v3023)
  t268 = extract<31:24>(v3023)
  t269 = extract<23:16>(v3023)
  t270 = extract<15:8>(v3023)
  t271 = extract<63:56>(v3059)
  t272 = extract<55:48>(v3059)
  t273 = extract<47:40>(v3059)
  t274 = extract<39:32>(v3059)
  t275 = extract<31:24>(v3059)
  t276 = extract<23:16>(v3059)
  t277 = extract<15:8>(v3059)
  t278 = extract<63:56>(v3074)
  t279 = extract<55:48>(v3074)
  t280 = extract<47:40>(v3074)
  t281 = extract<39:32>(v3074)
  t282 = extract<31:24>(v3074)
  t283 = extract<23:16>(v3074)
  t284 = extract<15:8>(v3074)
  t285 = extract<63:56>(v3087)
  t286 = extract<55:48>(v3087)
  t287 = extract<47:40>(v3087)
  t288 = extract<39:32>(v3087)
  t289 = extract<31:24>(v3087)
  t290 = extract<23:16>(v3087)
  t291 = extract<15:8>(v3087)
  t292 = extract<63:56>(v3100)
  t293 = extract<55:48>(v3100)
  t294 = extract<47:40>(v3100)
  t295 = extract<39:32>(v3100)
  t296 = extract<31:24>(v3100)
  t297 = extract<23:16>(v3100)
  t298 = extract<15:8>(v3100)
  t299 = extract<63:56>(v3139)
  t300 = extract<55:48>(v3139)
  t301 = extract<47:40>(v3139)
  t302 = extract<39:32>(v3139)
  t303 = extract<31:24>(v3139)
  t304 = extract<23:16>(v3139)
  t305 = extract<15:8>(v3139)
  t306 = extract<63:56>(v3421)
  t307 = extract<55:48>(v3421)
  t308 = extract<47:40>(v3421)
  t309 = extract<39:32>(v3421)
  t310 = extract<31:24>(v3421)
  t311 = extract<23:16>(v3421)
  t312 = extract<15:8>(v3421)
  t313 = (v3972 - v3979)
  t314 = ((v3987 == 1) ? 0x1 : 0x0)
  t315 = (v4046 - v4053)
  t316 = (v4150 - v4157)
  t317 = extract<31:0>(v4174)
  t318 = ((v4172 == 1) ? 0x1 : 0x0)
  t319 = extract<63:56>(v4237)
  t320 = extract<55:48>(v4237)
  t321 = extract<47:40>(v4237)
  t322 = extract<39:32>(v4237)
  t323 = extract<31:24>(v4237)
  t324 = extract<23:16>(v4237)
  t325 = extract<15:8>(v4237)
  t326 = ((((v3987 == 1) ? 0x1 : 0x0) & ((v4068 == 1) ? 0x1 : 0x0)) & 0x1)
  t327 = zext<?>(v4283)
  t328 = (v4284 & v4176)
  t329 = extract<63:56>(v4288)
  t330 = extract<55:48>(v4288)
  t331 = extract<47:40>(v4288)
  t332 = extract<39:32>(v4288)
  t333 = extract<31:24>(v4287)
  t334 = extract<23:16>(v4287)
  t335 = extract<15:8>(v4287)
  t336 = (v4460 - v4467)
  t337 = ((v4475 == 1) ? 0x1 : 0x0)
  t338 = (v4534 - v4541)
  t339 = extract<31:0>(v4477)
  t340 = (v4652 - v4659)
  t341 = extract<31:0>(v4676)
  t342 = ((v4674 == 1) ? 0x1 : 0x0)
  t343 = extract<63:56>(v4730)
  t344 = extract<55:48>(v4730)
  t345 = extract<47:40>(v4730)
  t346 = extract<39:32>(v4730)
  t347 = extract<31:24>(v4730)
  t348 = extract<23:16>(v4730)
  t349 = extract<15:8>(v4730)
  t350 = extract<63:56>(v4754)
  t351 = extract<55:48>(v4754)
  t352 = extract<47:40>(v4754)
  t353 = extract<39:32>(v4754)
  t354 = extract<31:24>(v4754)
  t355 = extract<23:16>(v4754)
  t356 = extract<15:8>(v4754)
  t357 = extract<63:56>(v4902)
  t358 = extract<55:48>(v4902)
  t359 = extract<47:40>(v4902)
  t360 = extract<39:32>(v4902)
  t361 = extract<31:24>(v4902)
  t362 = extract<23:16>(v4902)
  t363 = extract<15:8>(v4902)
  t364 = extract<63:56>(v4986)
  t365 = extract<55:48>(v4986)
  t366 = extract<47:40>(v4986)
  t367 = extract<39:32>(v4986)
  t368 = extract<31:24>(v4986)
  t369 = extract<23:16>(v4986)
  t370 = extract<15:8>(v4986)
  t371 = extract<63:56>(v5175)
  t372 = extract<55:48>(v5175)
  t373 = extract<47:40>(v5175)
  t374 = extract<39:32>(v5175)
  t375 = extract<31:24>(v5175)
  t376 = extract<23:16>(v5175)
  t377 = extract<15:8>(v5175)
  t378 = extract<63:56>(v5345)
  t379 = extract<55:48>(v5345)
  t380 = extract<47:40>(v5345)
  t381 = extract<39:32>(v5345)
  t382 = extract<31:24>(v5345)
  t383 = extract<23:16>(v5345)
  t384 = extract<15:8>(v5345)
  t385 = extract<63:56>(v5335)
  t386 = extract<55:48>(v5335)
  t387 = extract<47:40>(v5335)
  t388 = extract<39:32>(v5335)
  t389 = extract<31:24>(v5335)
  t390 = extract<23:16>(v5335)
  t391 = extract<15:8>(v5335)
  t392 = extract<63:56>(v5414)
  t393 = extract<55:48>(v5414)
  t394 = extract<47:40>(v5414)
  t395 = extract<39:32>(v5414)
  t396 = extract<31:24>(v5414)
  t397 = extract<23:16>(v5414)
  t398 = extract<15:8>(v5414)
  t399 = extract<63:56>(v5564)
  t400 = extract<55:48>(v5564)
  t401 = extract<47:40>(v5564)
  t402 = extract<39:32>(v5564)
  t403 = extract<31:24>(v5564)
  t404 = extract<23:16>(v5564)
  t405 = extract<15:8>(v5564)
  t406 = extract<63:56>(v5761)
  t407 = extract<55:48>(v5761)
  t408 = extract<47:40>(v5761)
  t409 = extract<39:32>(v5761)
  t410 = extract<31:24>(v5761)
  t411 = extract<23:16>(v5761)
  t412 = extract<15:8>(v5761)
  t413 = extract<63:56>(v5914)
  t414 = extract<55:48>(v5914)
  t415 = extract<47:40>(v5914)
  t416 = extract<39:32>(v5914)
  t417 = extract<31:24>(v5914)
  t418 = extract<23:16>(v5914)
  t419 = extract<15:8>(v5914)
  t420 = ((((v4172 == 1) ? 0x1 : 0x0) & ((v3987 == 1) ? 0x1 : 0x0)) & 0x1)
  t421 = zext<?>(v5988)
  t422 = (extract<31:0>(v5992) & v5989)
  t423 = (0xed & extract<31:0>(v5901))
  t424 = (v6153 & 0x1)
  t425 = extract<63:56>(v6192)
  t426 = extract<55:48>(v6192)
  t427 = extract<47:40>(v6192)
  t428 = extract<39:32>(v6192)
  t429 = extract<31:24>(v6192)
  t430 = extract<23:16>(v6192)
  t431 = extract<15:8>(v6192)
  t432 = extract<63:56>(v6277)
  t433 = extract<55:48>(v6277)
  t434 = extract<47:40>(v6277)
  t435 = extract<39:32>(v6277)
  t436 = extract<31:24>(v6277)
  t437 = extract<23:16>(v6277)
  t438 = extract<15:8>(v6277)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411c9643: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14201c87c: mov rbp, rsp
    rbp = v2770;

    // 0x14201c88b: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14201c893: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x14201c8ce: imul rdx, rsi
    rdx = v2844;

    // 0x14201c8d2: mov r11, rsi
    r11 = v2824;

    // 0x14201c8f9: mov rbx, rsi
    rbx = v2889;

    // 0x14201c8fc: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x14201c91b: mov rdi, rcx
    rdi = v2906;

    // 0x14201c93b: add rsi, r8
    rsi = v2947;

    // 0x14201c94e: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x14201c95c: mov r14, r9
    r14 = v2794;

    // 0x14201c966: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x14201c976: add rax, r8
    rax = v3015;

    // 0x14201c97d: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x14201c986: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x14201c98e: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x14201c99d: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14201c9a9: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x14201c9d3: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14201c9ec: mov r13, qword ptr [rdx + rax]
    r13 = t1;

    // 0x14201ca0a: mov r12, r10
    r12 = v2796;

    // 0x14201ca41: add rsi, r8
    rsi = v3225;

    // 0x14201ca44: imul rax, r11
    rax = v3186;

    // 0x14201ca66: add rdx, rcx
    rdx = v3271;

    // 0x14201ca76: mov rcx, r13
    rcx = v3154;

    // 0x14201ca80: sub rcx, r9
    rcx = t2;

    // 0x14201ca83: sub rcx, rax
    rcx = t3;

    // 0x14201ca90: add rsi, rcx
    rsi = t4;

    // 0x14201ca93: imul rsi, r11
    rsi = v3342;

    // 0x14201ca97: mov r14, r11
    r14 = v2856;

    // 0x14201caaa: sub rcx, rsi
    rcx = t5;

    // 0x14201cab7: add r8, rcx
    r8 = t6;

    // 0x14201cabd: add rax, rsi
    rax = t7;

    // 0x14201caca: add rcx, rax
    rcx = t8;

    // 0x14201cad1: add rcx, r8
    rcx = v3409;

    // 0x14201cae2: mov r8, r15
    r8 = v2893;

    // 0x14201cae5: xor r8, rax
    r8 = v3440;

    // 0x14201caec: mov rcx, r8
    rcx = v3451;

    // 0x14201caf3: mov rsi, r8
    rsi = v3451;

    // 0x14201cb07: mov r10, r15
    r10 = v2893;

    // 0x14201cb0a: xor r10, r9
    r10 = v3480;

    // 0x14201cb11: mov rcx, r10
    rcx = v3491;

    // 0x14201cb18: mov r11, r10
    r11 = v3491;

    // 0x14201cb4a: mov r9, r15
    r9 = v2893;

    // 0x14201cb4d: xor r9, r8
    r9 = v3559;

    // 0x14201cb54: mov rcx, r9
    rcx = v3570;

    // 0x14201cb5b: mov r10, r9
    r10 = v3570;

    // 0x14201cb86: mov r10, r15
    r10 = v2893;

    // 0x14201cb8d: xor r10, r9
    r10 = v3626;

    // 0x14201cb94: mov rcx, r10
    rcx = v3648;

    // 0x14201cb9b: mov r11, r10
    r11 = v3648;

    // 0x14201cba2: shr r11, cl
    r11 = v3663;

    // 0x14201cbce: xor r15, r8
    r15 = v3720;

    // 0x14201cbd5: mov rcx, r15
    rcx = v3729;

    // 0x14201cbdc: mov r10, r15
    r10 = v3729;

    // 0x14201cc03: mov r10, rsi
    r10 = v3793;

    // 0x14201cc10: mov r8, r13
    r8 = v3154;

    // 0x14201cc13: xor r8, rsi
    r8 = t9;

    // 0x14201cc16: imul r8, rsi
    r8 = t10;

    // 0x14201cc1a: mov rcx, r8
    rcx = v3808;

    // 0x14201cc1d: shr rcx, 0x3c
    rcx = t11;

    // 0x14201cc21: mov r9, r8
    r9 = v3808;

    // 0x14201cc24: shr r9, 0x20
    r9 = t12;

    // 0x14201cc28: shr r9, cl
    r9 = t13;

    // 0x14201cc2e: mov r11, r10
    r11 = v3837;

    // 0x14201cc38: xor r9, r8
    r9 = t14;

    // 0x14201cc3b: imul r9, rsi
    r9 = t15;

    // 0x14201cc49: mov r10, r13
    r10 = v3154;

    // 0x14201cc4c: mov r15, r13
    r15 = v3154;

    // 0x14201cc4f: xor r10, rsi
    r10 = t16;

    // 0x14201cc52: imul r10, rsi
    r10 = t17;

    // 0x14201cc56: mov rcx, r10
    rcx = v3881;

    // 0x14201cc59: shr rcx, 0x3c
    rcx = t18;

    // 0x14201cc5d: mov r8, r10
    r8 = v3881;

    // 0x14201cc60: shr r8, 0x20
    r8 = t19;

    // 0x14201cc64: shr r8, cl
    r8 = t20;

    // 0x14201cc67: xor r8, r10
    r8 = t21;

    // 0x14201cc6a: imul r8, rsi
    r8 = t22;

    // 0x14201cc89: sub rsi, rax
    rsi = v3945;

    // 0x14201cc93: imul rsi, rcx
    rsi = v3947;

    // 0x14201cc97: xor r9, r8
    r9 = t23;

    // 0x14201cca7: sete bl
    rbx = t24;

    // 0x14201ccb7: mov r10, r13
    r10 = v3154;

    // 0x14201ccba: xor r10, r9
    r10 = t25;

    // 0x14201ccbd: imul r10, r9
    r10 = t26;

    // 0x14201ccc1: mov rcx, r10
    rcx = v4006;

    // 0x14201ccc4: shr rcx, 0x3c
    rcx = t27;

    // 0x14201ccc8: mov r11, r10
    r11 = v4006;

    // 0x14201cccb: shr r11, 0x20
    r11 = t28;

    // 0x14201cccf: shr r11, cl
    r11 = t29;

    // 0x14201ccd2: xor r11, r10
    r11 = t30;

    // 0x14201ccd5: imul r11, r9
    r11 = t31;

    // 0x14201ccd9: xor r11, r8
    r11 = t32;

    // 0x14201ccec: sete r9b
    r9 = t33;

    // 0x14201ccf0: mov r13, r9
    r13 = v4070;

    // 0x14201cd04: mov r10, r15
    r10 = v3872;

    // 0x14201cd07: xor r10, r9
    r10 = t34;

    // 0x14201cd0a: imul r10, r9
    r10 = t35;

    // 0x14201cd0e: mov rcx, r10
    rcx = v4096;

    // 0x14201cd11: shr rcx, 0x3c
    rcx = t36;

    // 0x14201cd15: mov r11, r10
    r11 = v4096;

    // 0x14201cd18: shr r11, 0x20
    r11 = t37;

    // 0x14201cd1c: shr r11, cl
    r11 = t38;

    // 0x14201cd1f: xor r11, r10
    r11 = t39;

    // 0x14201cd22: imul r11, r9
    r11 = t40;

    // 0x14201cd26: and bl, r13b
    rbx = t41;

    // 0x14201cd29: and bl, r14b
    rbx = t42;

    // 0x14201cd2c: xor r11, r8
    r11 = t43;

    // 0x14201cd3f: sete r9b
    r9 = t44;

    // 0x14201cd43: mov r14d, r9d
    r14 = t45;

    // 0x14201cd54: mov r10, r15
    r10 = v3872;

    // 0x14201cd57: xor r10, r9
    r10 = t46;

    // 0x14201cd5a: imul r10, r9
    r10 = t47;

    // 0x14201cd5e: mov rcx, r10
    rcx = v4197;

    // 0x14201cd61: shr rcx, 0x3c
    rcx = t48;

    // 0x14201cd65: mov r11, r10
    r11 = v4197;

    // 0x14201cd68: shr r11, 0x20
    r11 = t49;

    // 0x14201cd6c: shr r11, cl
    r11 = t50;

    // 0x14201cd6f: xor r11, r10
    r11 = t51;

    // 0x14201cd72: imul r11, r9
    r11 = t52;

    // 0x14201cd76: xor r11, r8
    r11 = t53;

    // 0x14201cd80: add rsi, rax
    rsi = v3968;

    // 0x14201cd83: mov rcx, r11
    rcx = v4237;

    // 0x14201cd86: sub rcx, rsi
    rcx = t54;

    // 0x14201cd93: add rax, rcx
    rax = t55;

    // 0x14201cd96: movzx ecx, bl
    rcx = t56;

    // 0x14201cd99: and ecx, r14d
    rcx = t57;

    // 0x14201cd9c: mov r11, rcx
    r11 = v4288;

    // 0x14201cdad: mov r10, r15
    r10 = v3872;

    // 0x14201cdb0: xor r10, r8
    r10 = t58;

    // 0x14201cdb3: imul r10, r8
    r10 = t59;

    // 0x14201cdb7: mov rcx, r10
    rcx = v4319;

    // 0x14201cdba: shr rcx, 0x3c
    rcx = t60;

    // 0x14201cdbe: mov r9, r10
    r9 = v4319;

    // 0x14201cdc1: shr r9, 0x20
    r9 = t61;

    // 0x14201cdc5: shr r9, cl
    r9 = t62;

    // 0x14201cdc8: imul rax, r11
    rax = t63;

    // 0x14201cdcc: add rax, rsi
    rax = t64;

    // 0x14201cdcf: xor r9, r10
    r9 = t65;

    // 0x14201cdd2: imul r9, r8
    r9 = t66;

    // 0x14201cde0: mov r10, r15
    r10 = v3872;

    // 0x14201cde3: xor r10, rsi
    r10 = t67;

    // 0x14201cde6: imul r10, rsi
    r10 = t68;

    // 0x14201cdea: mov rcx, r10
    rcx = v4382;

    // 0x14201cded: shr rcx, 0x3c
    rcx = t69;

    // 0x14201cdf1: mov r8, r10
    r8 = v4382;

    // 0x14201cdf4: shr r8, 0x20
    r8 = t70;

    // 0x14201cdf8: shr r8, cl
    r8 = t71;

    // 0x14201cdfb: xor r8, r10
    r8 = t72;

    // 0x14201cdfe: imul r8, rsi
    r8 = t73;

    // 0x14201ce05: mov r14, qword ptr [rbp - 0x70]
    r14 = v2891;

    // 0x14201ce16: sub rsi, rax
    rsi = t74;

    // 0x14201ce24: xor r9, r8
    r9 = t75;

    // 0x14201ce34: sete r13b
    r13 = t76;

    // 0x14201ce46: mov r10, r15
    r10 = v3872;

    // 0x14201ce49: xor r10, r9
    r10 = t77;

    // 0x14201ce4c: imul r10, r9
    r10 = t78;

    // 0x14201ce50: mov rcx, r10
    rcx = v4494;

    // 0x14201ce53: shr rcx, 0x3c
    rcx = t79;

    // 0x14201ce57: mov r11, r10
    r11 = v4494;

    // 0x14201ce5a: shr r11, 0x20
    r11 = t80;

    // 0x14201ce5e: shr r11, cl
    r11 = t81;

    // 0x14201ce61: xor r11, r10
    r11 = t82;

    // 0x14201ce64: imul r11, r9
    r11 = t83;

    // 0x14201ce68: xor r11, r8
    r11 = t84;

    // 0x14201ce7b: sete r9b
    r9 = t85;

    // 0x14201ce90: mov r10, r15
    r10 = v3872;

    // 0x14201ce9a: xor r10, rbx
    r10 = t86;

    // 0x14201ce9d: imul r10, rbx
    r10 = t87;

    // 0x14201cea1: mov rcx, r10
    rcx = v4593;

    // 0x14201cea4: shr rcx, 0x3c
    rcx = t88;

    // 0x14201cea8: mov r11, r10
    r11 = v4593;

    // 0x14201ceab: shr r11, 0x20
    r11 = t89;

    // 0x14201ceaf: shr r11, cl
    r11 = t90;

    // 0x14201ceb2: xor r11, r10
    r11 = t91;

    // 0x14201ceb5: imul r11, rbx
    r11 = t92;

    // 0x14201ceb9: mov ebx, r13d
    rbx = t93;

    // 0x14201cebc: and bl, r9b
    rbx = t94;

    // 0x14201cebf: and bl, r14b
    rbx = t95;

    // 0x14201cec2: mov r13, r14
    r13 = v4424;

    // 0x14201cec5: xor r11, r8
    r11 = t96;

    // 0x14201ced8: sete r9b
    r9 = t97;

    // 0x14201cedc: mov r14d, r9d
    r14 = t98;

    // 0x14201ceed: mov r10, r15
    r10 = v3872;

    // 0x14201cef0: xor r10, r9
    r10 = t99;

    // 0x14201cef3: imul r10, r9
    r10 = t100;

    // 0x14201cef7: mov rcx, r10
    rcx = v4699;

    // 0x14201cefa: shr rcx, 0x3c
    rcx = t101;

    // 0x14201cefe: mov r11, r10
    r11 = v4699;

    // 0x14201cf01: shr r11, 0x20
    r11 = t102;

    // 0x14201cf05: shr r11, cl
    r11 = t103;

    // 0x14201cf12: mov r15, qword ptr [rbp - 0x18]
    r15 = v3421;

    // 0x14201cf1a: xor r11, r10
    r11 = t104;

    // 0x14201cf1d: imul r11, r9
    r11 = t105;

    // 0x14201cf21: xor r11, r8
    r11 = t106;

    // 0x14201cf2b: lea rcx, [rax + rsi]
    rcx = v4352;

    // 0x14201cf2f: mov rdx, r11
    rdx = v4754;

    // 0x14201cf32: sub rdx, rcx
    rdx = t107;

    // 0x14201cf3f: add r8, rdx
    r8 = t108;

    // 0x14201cf50: neg rcx
    rcx = t109;

    // 0x14201cf53: sub rcx, r8
    rcx = v4818;

    // 0x14201cf60: add rdx, rcx
    rdx = t110;

    // 0x14201cf63: add rax, qword ptr [rbp - 0x88]
    rax = t111;

    // 0x14201cf6a: add rax, rsi
    rax = v4844;

    // 0x14201cf6d: add rax, r8
    rax = v4852;

    // 0x14201cf7a: add rcx, rax
    rcx = t112;

    // 0x14201cf8c: add rcx, rdx
    rcx = v4870;

    // 0x14201cfba: mov rcx, r12
    rcx = v3174;

    // 0x14201cfd2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3087;

    // 0x14201cfd6: mov r13, rdx
    r13 = v4980;

    // 0x14201cfe3: imul rdx, rax
    rdx = t113;

    // 0x14201cfee: mov r12, r11
    r12 = v5001;

    // 0x14201d00c: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2893;

    // 0x14201d033: mov r8, qword ptr [rbp - 0x30]
    r8 = v3955;

    // 0x14201d037: imul rdx, r8
    rdx = v5047;

    // 0x14201d04e: mov rbx, rax
    rbx = v5045;

    // 0x14201d054: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4288;

    // 0x14201d060: sub rbx, rax
    rbx = v5081;

    // 0x14201d06a: add rsi, rbx
    rsi = v5108;

    // 0x14201d07c: xor r10, qword ptr [rbp - 0x80]
    r10 = t114;

    // 0x14201d087: sub r13, r10
    r13 = t115;

    // 0x14201d08a: imul r13, r8
    r13 = v5193;

    // 0x14201d08e: add r13, r10
    r13 = t116;

    // 0x14201d091: mov r10, qword ptr [rbp - 0x10]
    r10 = v4986;

    // 0x14201d095: sub r10, r13
    r10 = t117;

    // 0x14201d098: imul r10, rcx
    r10 = t118;

    // 0x14201d09c: mov rbx, rcx
    rbx = v5091;

    // 0x14201d09f: sub r12, r13
    r12 = t119;

    // 0x14201d0a2: sub r11, r13
    r11 = t120;

    // 0x14201d0a5: mov rax, qword ptr [rbp - 0xd8]
    rax = v3023;

    // 0x14201d0ac: sub rax, r13
    rax = t121;

    // 0x14201d0af: lea r14, [r10 + r13]
    r14 = t122;

    // 0x14201d0b3: sub r12, r10
    r12 = t123;

    // 0x14201d0b6: sub r11, r10
    r11 = t124;

    // 0x14201d0b9: sub rax, r10
    rax = t125;

    // 0x14201d0bc: mov r8, qword ptr [rbp - 0x68]
    r8 = v4443;

    // 0x14201d0c4: add r14, r12
    r14 = v5255;

    // 0x14201d0c7: sub r11, r12
    r11 = v5265;

    // 0x14201d0ca: sub rax, r12
    rax = v5273;

    // 0x14201d0d2: add r14, r11
    r14 = v5287;

    // 0x14201d0d5: sub rax, r11
    rax = v5303;

    // 0x14201d0dd: add rax, r14
    rax = v5315;

    // 0x14201d0e0: mov r10, qword ptr [rbp - 0x38]
    r10 = v2673;

    // 0x14201d0e4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4902;

    // 0x14201d0f9: mov r12, qword ptr [rbp - 0x48]
    r12 = v3174;

    // 0x14201d100: mov r13, qword ptr [rbp - 0x78]
    r13 = v2794;

    // 0x14201d107: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3059;

    // 0x14201d10b: sub rcx, r14
    rcx = t126;

    // 0x14201d118: add rcx, rax
    rcx = t127;

    // 0x14201d11b: mov r10, rbx
    r10 = v5227;

    // 0x14201d11e: mov r11, rbx
    r11 = v5227;

    // 0x14201d121: or r11, qword ptr [rbp - 0x30]
    r11 = t128;

    // 0x14201d129: imul r11, rcx
    r11 = t129;

    // 0x14201d12d: mov rax, rcx
    rax = v5402;

    // 0x14201d133: mov rbx, r12
    rbx = v5371;

    // 0x14201d142: sub r15, r11
    r15 = t130;

    // 0x14201d14f: add r15, rcx
    r15 = t131;

    // 0x14201d152: sub rax, r11
    rax = t132;

    // 0x14201d155: add r11, r14
    r11 = t133;

    // 0x14201d15c: sub rax, r15
    rax = v5490;

    // 0x14201d15f: add r11, r15
    r11 = v5498;

    // 0x14201d16c: add r8, r11
    r8 = t134;

    // 0x14201d16f: mov r15, qword ptr [rbp - 0x58]
    r15 = v4796;

    // 0x14201d173: mov rcx, r15
    rcx = v5536;

    // 0x14201d176: mov r12, qword ptr [rbp - 0x50]
    r12 = v4885;

    // 0x14201d17a: or rcx, r12
    rcx = v5540;

    // 0x14201d185: add r8, rax
    r8 = v5528;

    // 0x14201d188: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2673;

    // 0x14201d1a2: add r8, r13
    r8 = v5380;

    // 0x14201d1c6: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3074;

    // 0x14201d1cd: imul r10, rcx
    r10 = t135;

    // 0x14201d1db: imul r14, r10
    r14 = t136;

    // 0x14201d1df: mov r8, r10
    r8 = v5635;

    // 0x14201d1ec: imul r8, r13
    r8 = t137;

    // 0x14201d1f0: mov r10, qword ptr [rbp - 0x80]
    r10 = v3100;

    // 0x14201d1f4: xor r11, r10
    r11 = t138;

    // 0x14201d1f7: mov rax, r14
    rax = v5641;

    // 0x14201d1fa: sub rax, rcx
    rax = t139;

    // 0x14201d200: imul r13, r11
    r13 = t140;

    // 0x14201d204: add r11, rax
    r11 = t141;

    // 0x14201d207: add r13, rax
    r13 = t142;

    // 0x14201d20a: add r8, rcx
    r8 = t143;

    // 0x14201d20d: mov rax, qword ptr [rbp - 0x68]
    rax = v4443;

    // 0x14201d215: sub r13, r11
    r13 = v5691;

    // 0x14201d218: sub r14, r11
    r14 = v5641;

    // 0x14201d21b: add r8, r11
    r8 = v5699;

    // 0x14201d222: sub r14, r13
    r14 = v5721;

    // 0x14201d225: add r8, r13
    r8 = v5729;

    // 0x14201d22c: add r8, r14
    r8 = v5749;

    // 0x14201d22f: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2673;

    // 0x14201d241: add rdx, qword ptr [rbp - 0x20]
    rdx = v5093;

    // 0x14201d249: mov r11, rax
    r11 = v5707;

    // 0x14201d24c: sub r9, rdi
    r9 = v5782;

    // 0x14201d24f: sub rsi, rdi
    rsi = v5159;

    // 0x14201d252: add rdx, rdi
    rdx = v5798;

    // 0x14201d259: sub rsi, r9
    rsi = v5812;

    // 0x14201d25c: add rdx, r9
    rdx = v5828;

    // 0x14201d263: add rdx, rsi
    rdx = v5848;

    // 0x14201d26d: mov rdx, r10
    rdx = v5653;

    // 0x14201d270: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5175;

    // 0x14201d277: sub rdx, rsi
    rdx = t144;

    // 0x14201d27a: mov rax, r12
    rax = v5540;

    // 0x14201d27d: mov r10, r12
    r10 = v5540;

    // 0x14201d280: or rax, r11
    rax = v5802;

    // 0x14201d283: or rax, r15
    rax = v5536;

    // 0x14201d286: mov r8, qword ptr [rbp - 0x28]
    r8 = v5414;

    // 0x14201d28a: or rax, r8
    rax = v5901;

    // 0x14201d28d: imul rax, rdx
    rax = t145;

    // 0x14201d291: add rax, rsi
    rax = t146;

    // 0x14201d29b: mov r12, rbx
    r12 = v5769;

    // 0x14201d29e: mov ecx, dword ptr [rbp - 0x40]
    rcx = t147;

    // 0x14201d2a1: and cl, byte ptr [rbp - 2]
    rcx = t148;

    // 0x14201d2a4: mov rax, qword ptr [rbp - 0xb8]
    rax = v3354;

    // 0x14201d2ab: and cl, al
    rcx = t149;

    // 0x14201d2ad: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3174;

    // 0x14201d2b3: or rax, r10
    rax = v5956;

    // 0x14201d2b8: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2891;

    // 0x14201d2be: or rdx, rax
    rdx = v5963;

    // 0x14201d2c1: movzx eax, cl
    rax = t150;

    // 0x14201d2c4: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4070;

    // 0x14201d2cb: and ecx, eax
    rcx = t151;

    // 0x14201d2cd: or rcx, rdx
    rcx = t152;

    // 0x14201d2d0: mov eax, dword ptr [rbp - 0x3c]
    rax = t153;

    // 0x14201d2d3: and al, byte ptr [rbp - 1]
    rax = t154;

    // 0x14201d2d6: and al, sil
    rax = t155;

    // 0x14201d2dc: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4558;

    // 0x14201d2e5: or rdx, rcx
    rdx = v6002;

    // 0x14201d2f2: imul rsi, rdx
    rsi = t156;

    // 0x14201d2f6: mov rax, rdx
    rax = v6037;

    // 0x14201d303: mul rdx
    rax = t157;
    rdx = t158;

    // 0x14201d306: add rdx, rsi
    rdx = t159;

    // 0x14201d313: add rax, rsi
    rax = t160;

    // 0x14201d320: adc rsi, rdx
    rsi = t161;

    // 0x14201d323: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3126;

    // 0x14201d32e: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3113;

    // 0x14201d33c: add rdx, rdi
    rdx = v6095;

    // 0x14201d33f: add rdx, rsi
    rdx = v6089;

    // 0x14201d35a: and eax, r8d
    rax = t162;

    // 0x14201d35d: and eax, 1
    rax = t163;

    // 0x14201d360: or rax, qword ptr [rbp - 0x10]
    rax = v6162;

    // 0x14201d364: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3872;

    // 0x14201d36b: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3139;

    // 0x14201d372: sub rdx, rcx
    rdx = t164;

    // 0x14201d375: imul rax, rdx
    rax = t165;

    // 0x14201d379: add rax, rcx
    rax = t166;

    // 0x14201d384: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4237;

    // 0x14201d38b: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4754;

    // 0x14201d392: sub rdx, rcx
    rdx = t167;

    // 0x14201d39f: add rax, rdx
    rax = t168;

    // 0x14201d3a6: add rax, rcx
    rax = v6211;

    // 0x14201d3b3: sub rcx, rax
    rcx = t169;

    // 0x14201d3ba: add rax, qword ptr [rbp - 0x88]
    rax = t170;

    // 0x14201d3cb: add rdx, rax
    rdx = t171;

    // 0x14201d3ce: add rdx, rcx
    rdx = v6269;

    // 0x14201d3e3: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3837;

    // 0x14201d406: add rcx, rsi
    rcx = v6310;

    // 0x14201d409: imul rcx, qword ptr [rbp - 0x30]
    rcx = v6312;

    // 0x14201d41f: imul rdi, qword ptr [rbp - 0x60]
    rdi = t172;

    // 0x14201d424: sub rsi, rdi
    rsi = t173;

    // 0x14201d431: add r8, rsi
    r8 = t174;

    // 0x14201d438: sub rsi, r8
    rsi = v6340;

    // 0x14201d43b: add rdx, rsi
    rdx = t175;

    // 0x14201d442: sub rsi, rdx
    rsi = v6362;

    // 0x14201d44f: add r9, rsi
    r9 = t176;

    // 0x14201d456: add rax, qword ptr [rbp - 0xf8]
    rax = v3072;

    // 0x14201d460: add rax, rdi
    rax = t177;

    // 0x14201d463: add rax, r8
    rax = v6420;

    // 0x14201d466: add rax, rdx
    rax = v6428;

    // 0x14201d469: add rax, r9
    rax = v6436;

    // 0x14201d476: add rcx, rax
    rcx = t178;

    // 0x14201d479: add rcx, qword ptr [rbp - 0x18]
    rcx = t179;

    // 0x14201d484: pop rbp
    rbp = v2057;

    // 0x14042455d: mov rsp, r12
    rsp = v5933;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5335;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5564;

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
    r9 = v5761;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5852;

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
    rbx = v5914;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6192;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14042456d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t180;
    *(uint8_t*)0x7fff001fee4e = t181;
    *(uint8_t*)0x7fff001fee4d = t182;
    *(uint8_t*)0x7fff001fee4c = t183;
    *(uint8_t*)0x7fff001fee4b = t184;
    *(uint8_t*)0x7fff001fee4a = t185;
    *(uint8_t*)0x7fff001fee49 = t186;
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
    *(uint8_t*)0x7fff001fee77 = t187;
    *(uint8_t*)0x7fff001fee76 = t188;
    *(uint8_t*)0x7fff001fee75 = t189;
    *(uint8_t*)0x7fff001fee74 = t190;
    *(uint8_t*)0x7fff001fee73 = t191;
    *(uint8_t*)0x7fff001fee72 = t192;
    *(uint8_t*)0x7fff001fee71 = t193;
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
    *(uint8_t*)0x7fff001fee97 = t194;
    *(uint8_t*)0x7fff001fee96 = t195;
    *(uint8_t*)0x7fff001fee95 = t196;
    *(uint8_t*)0x7fff001fee94 = t197;
    *(uint8_t*)0x7fff001fee93 = t198;
    *(uint8_t*)0x7fff001fee92 = t199;
    *(uint8_t*)0x7fff001fee91 = t200;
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
    *(uint8_t*)0x7fff001feecf = t201;
    *(uint8_t*)0x7fff001feece = t202;
    *(uint8_t*)0x7fff001feecd = t203;
    *(uint8_t*)0x7fff001feecc = t204;
    *(uint8_t*)0x7fff001feecb = t205;
    *(uint8_t*)0x7fff001feeca = t206;
    *(uint8_t*)0x7fff001feec9 = t207;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t208;
    *(uint8_t*)0x7fff001fee26 = t209;
    *(uint8_t*)0x7fff001fee25 = t210;
    *(uint8_t*)0x7fff001fee24 = t211;
    *(uint8_t*)0x7fff001fee23 = t212;
    *(uint8_t*)0x7fff001fee22 = t213;
    *(uint8_t*)0x7fff001fee21 = t214;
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
    *(uint8_t*)0x7fff001fef2f = t215;
    *(uint8_t*)0x7fff001fef2e = t216;
    *(uint8_t*)0x7fff001fef2d = t217;
    *(uint8_t*)0x7fff001fef2c = t218;
    *(uint8_t*)0x7fff001fef2b = t219;
    *(uint8_t*)0x7fff001fef2a = t220;
    *(uint8_t*)0x7fff001fef29 = t221;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t222;
    *(uint8_t*)0x7fff001fef3e = t223;
    *(uint8_t*)0x7fff001fef3d = t224;
    *(uint8_t*)0x7fff001fef3c = t225;
    *(uint8_t*)0x7fff001fef3b = t226;
    *(uint8_t*)0x7fff001fef3a = t227;
    *(uint8_t*)0x7fff001fef39 = t228;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t229;
    *(uint8_t*)0x7fff001fef46 = t230;
    *(uint8_t*)0x7fff001fef45 = t231;
    *(uint8_t*)0x7fff001fef44 = t232;
    *(uint8_t*)0x7fff001fef43 = t233;
    *(uint8_t*)0x7fff001fef42 = t234;
    *(uint8_t*)0x7fff001fef41 = t235;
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
    *(uint8_t*)0x7fff001fef67 = t236;
    *(uint8_t*)0x7fff001fef66 = t237;
    *(uint8_t*)0x7fff001fef65 = t238;
    *(uint8_t*)0x7fff001fef64 = t239;
    *(uint8_t*)0x7fff001fef63 = t240;
    *(uint8_t*)0x7fff001fef62 = t241;
    *(uint8_t*)0x7fff001fef61 = t242;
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
    *(uint8_t*)0x7fff001fef97 = t243;
    *(uint8_t*)0x7fff001fef96 = t244;
    *(uint8_t*)0x7fff001fef95 = t245;
    *(uint8_t*)0x7fff001fef94 = t246;
    *(uint8_t*)0x7fff001fef93 = t247;
    *(uint8_t*)0x7fff001fef92 = t248;
    *(uint8_t*)0x7fff001fef91 = t249;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t250;
    *(uint8_t*)0x7fff001fef9e = t251;
    *(uint8_t*)0x7fff001fef9d = t252;
    *(uint8_t*)0x7fff001fef9c = t253;
    *(uint8_t*)0x7fff001fef9b = t254;
    *(uint8_t*)0x7fff001fef9a = t255;
    *(uint8_t*)0x7fff001fef99 = t256;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t257;
    *(uint8_t*)0x7fff001fefb6 = t258;
    *(uint8_t*)0x7fff001fefb5 = t259;
    *(uint8_t*)0x7fff001fefb4 = t260;
    *(uint8_t*)0x7fff001fefb3 = t261;
    *(uint8_t*)0x7fff001fefb2 = t262;
    *(uint8_t*)0x7fff001fefb1 = t263;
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

    // 0x14044fbce: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1411c9654: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1411c9665: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14201c87b: push rbp
    *(uint8_t*)0x7fff001fee37 = t236;
    *(uint8_t*)0x7fff001fee36 = t237;
    *(uint8_t*)0x7fff001fee35 = t238;
    *(uint8_t*)0x7fff001fee34 = t239;
    *(uint8_t*)0x7fff001fee33 = t240;
    *(uint8_t*)0x7fff001fee32 = t241;
    *(uint8_t*)0x7fff001fee31 = t242;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14201c8b4: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x417199ff5aec7ca;

    // 0x14201c8df: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x990e7300dd8549ab;

    // 0x14201c8e2: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14201c8f2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x990e7300dd8549ac;

    // 0x14201c952: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x59;
    *(uint8_t*)0x7fff001fedae = 0x5b;
    *(uint8_t*)0x7fff001fedad = 0xbf;
    *(uint8_t*)0x7fff001fedac = 0x63;
    *(uint8_t*)0x7fff001fedab = 0x36;
    *(uint8_t*)0x7fff001fedaa = 0x5c;
    *(uint8_t*)0x7fff001feda9 = 0xc7;
    *(uint64_t*)0x7fff001feda8 = v2981;

    // 0x14201c95f: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2794;

    // 0x14201c96b: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t264;
    *(uint8_t*)0x7fff001fed5e = t265;
    *(uint8_t*)0x7fff001fed5d = t266;
    *(uint8_t*)0x7fff001fed5c = t267;
    *(uint8_t*)0x7fff001fed5b = t268;
    *(uint8_t*)0x7fff001fed5a = t269;
    *(uint8_t*)0x7fff001fed59 = t270;
    *(uint64_t*)0x7fff001fed58 = v3023;

    // 0x14201c979: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x14201c982: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t271;
    *(uint8_t*)0x7fff001fee0e = t272;
    *(uint8_t*)0x7fff001fee0d = t273;
    *(uint8_t*)0x7fff001fee0c = t274;
    *(uint8_t*)0x7fff001fee0b = t275;
    *(uint8_t*)0x7fff001fee0a = t276;
    *(uint8_t*)0x7fff001fee09 = t277;
    *(uint64_t*)0x7fff001fee08 = v3059;

    // 0x14201c996: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t278;
    *(uint8_t*)0x7fff001fed56 = t279;
    *(uint8_t*)0x7fff001fed55 = t280;
    *(uint8_t*)0x7fff001fed54 = t281;
    *(uint8_t*)0x7fff001fed53 = t282;
    *(uint8_t*)0x7fff001fed52 = t283;
    *(uint8_t*)0x7fff001fed51 = t284;
    *(uint64_t*)0x7fff001fed50 = v3074;

    // 0x14201c9a5: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t285;
    *(uint8_t*)0x7fff001fee26 = t286;
    *(uint8_t*)0x7fff001fee25 = t287;
    *(uint8_t*)0x7fff001fee24 = t288;
    *(uint8_t*)0x7fff001fee23 = t289;
    *(uint8_t*)0x7fff001fee22 = t290;
    *(uint8_t*)0x7fff001fee21 = t291;
    *(uint64_t*)0x7fff001fee20 = v3087;

    // 0x14201c9b1: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t292;
    *(uint8_t*)0x7fff001fedb6 = t293;
    *(uint8_t*)0x7fff001fedb5 = t294;
    *(uint8_t*)0x7fff001fedb4 = t295;
    *(uint8_t*)0x7fff001fedb3 = t296;
    *(uint8_t*)0x7fff001fedb2 = t297;
    *(uint8_t*)0x7fff001fedb1 = t298;
    *(uint64_t*)0x7fff001fedb0 = v3100;

    // 0x14201c9bd: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3113;

    // 0x14201c9cc: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3126;

    // 0x14201c9db: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t299;
    *(uint8_t*)0x7fff001fed36 = t300;
    *(uint8_t*)0x7fff001fed35 = t301;
    *(uint8_t*)0x7fff001fed34 = t302;
    *(uint8_t*)0x7fff001fed33 = t303;
    *(uint8_t*)0x7fff001fed32 = t304;
    *(uint8_t*)0x7fff001fed31 = t305;
    *(uint64_t*)0x7fff001fed30 = v3139;

    // 0x14201ca5e: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2891;

    // 0x14201ca79: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v3072;

    // 0x14201cad4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t306;
    *(uint8_t*)0x7fff001fee1e = t307;
    *(uint8_t*)0x7fff001fee1d = t308;
    *(uint8_t*)0x7fff001fee1c = t309;
    *(uint8_t*)0x7fff001fee1b = t310;
    *(uint8_t*)0x7fff001fee1a = t311;
    *(uint8_t*)0x7fff001fee19 = t312;
    *(uint64_t*)0x7fff001fee18 = v3421;

    // 0x14201cb89: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2893;

    // 0x14201cbfc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x61aa0e386c8532a4;

    // 0x14201cc31: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3837;

    // 0x14201cc72: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3354;

    // 0x14201cc8f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3955;

    // 0x14201cca4: cmp r9, rcx
    *(bytes<0>*)<sym> = t313;

    // 0x14201ccaa: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t314;
    *(uint8_t*)0x7fff001fee2e = t314;

    // 0x14201cce9: cmp r11, rcx
    *(bytes<0>*)<sym> = t315;

    // 0x14201ccf3: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4070;

    // 0x14201cd3c: cmp r11, rcx
    *(bytes<0>*)<sym> = t316;

    // 0x14201cd43: mov r14d, r9d
    *(bytes<0>*)<sym> = t317;

    // 0x14201cd46: mov dword ptr [rbp - 0x40], r9d
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = t318;
    *(uint32_t*)0x7fff001fedf0 = t317;

    // 0x14201cd79: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t319;
    *(uint8_t*)0x7fff001fed6e = t320;
    *(uint8_t*)0x7fff001fed6d = t321;
    *(uint8_t*)0x7fff001fed6c = t322;
    *(uint8_t*)0x7fff001fed6b = t323;
    *(uint8_t*)0x7fff001fed6a = t324;
    *(uint8_t*)0x7fff001fed69 = t325;
    *(uint64_t*)0x7fff001fed68 = v4237;

    // 0x14201cd96: movzx ecx, bl
    *(bytes<0>*)<sym> = t326;
    *(bytes<0>*)<sym> = t327;

    // 0x14201cd99: and ecx, r14d
    *(bytes<0>*)<sym> = t328;

    // 0x14201cd9f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t329;
    *(uint8_t*)0x7fff001fedd6 = t330;
    *(uint8_t*)0x7fff001fedd5 = t331;
    *(uint8_t*)0x7fff001fedd4 = t332;
    *(uint8_t*)0x7fff001fedd3 = t333;
    *(uint8_t*)0x7fff001fedd2 = t334;
    *(uint8_t*)0x7fff001fedd1 = t335;
    *(uint64_t*)0x7fff001fedd0 = v4288;

    // 0x14201ce1c: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4443;

    // 0x14201ce31: cmp r9, rcx
    *(bytes<0>*)<sym> = t336;

    // 0x14201ce38: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = t337;
    *(uint8_t*)0x7fff001fee2f = t337;

    // 0x14201ce78: cmp r11, rcx
    *(bytes<0>*)<sym> = t338;

    // 0x14201ce7f: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4558;

    // 0x14201ce93: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = v1039;
    *(uint8_t*)0x7fff001fed86 = v1037;
    *(uint8_t*)0x7fff001fed85 = v1035;
    *(uint8_t*)0x7fff001fed84 = v1033;
    *(uint8_t*)0x7fff001fed83 = v1031;
    *(uint8_t*)0x7fff001fed82 = v1029;
    *(uint8_t*)0x7fff001fed81 = v1027;
    *(uint64_t*)0x7fff001fed80 = v3872;

    // 0x14201ceb9: mov ebx, r13d
    *(bytes<0>*)<sym> = t339;

    // 0x14201ced5: cmp r11, rcx
    *(bytes<0>*)<sym> = t340;

    // 0x14201cedc: mov r14d, r9d
    *(bytes<0>*)<sym> = t341;

    // 0x14201cedf: mov dword ptr [rbp - 0x3c], r9d
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = t342;
    *(uint32_t*)0x7fff001fedf4 = t341;

    // 0x14201cf16: mov qword ptr [rcx + rdx], r15
    *(uint8_t*)0x7fff001ff00f = t343;
    *(uint8_t*)0x7fff001ff00e = t344;
    *(uint8_t*)0x7fff001ff00d = t345;
    *(uint8_t*)0x7fff001ff00c = t346;
    *(uint8_t*)0x7fff001ff00b = t347;
    *(uint8_t*)0x7fff001ff00a = t348;
    *(uint8_t*)0x7fff001ff009 = t349;
    *(uint64_t*)0x7fff001ff008 = v4730;

    // 0x14201cf24: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t350;
    *(uint8_t*)0x7fff001fed8e = t351;
    *(uint8_t*)0x7fff001fed8d = t352;
    *(uint8_t*)0x7fff001fed8c = t353;
    *(uint8_t*)0x7fff001fed8b = t354;
    *(uint8_t*)0x7fff001fed8a = t355;
    *(uint8_t*)0x7fff001fed89 = t356;
    *(uint64_t*)0x7fff001fed88 = v4754;

    // 0x14201cf48: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4796;

    // 0x14201cf84: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4885;

    // 0x14201cf8f: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t357;
    *(uint8_t*)0x7fff001fee1e = t358;
    *(uint8_t*)0x7fff001fee1d = t359;
    *(uint8_t*)0x7fff001fee1c = t360;
    *(uint8_t*)0x7fff001fee1b = t361;
    *(uint8_t*)0x7fff001fee1a = t362;
    *(uint8_t*)0x7fff001fee19 = t363;
    *(uint64_t*)0x7fff001fee18 = v4902;

    // 0x14201cfbd: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x7e;
    *(uint8_t*)0x7fff001fedee = 0x35;
    *(uint8_t*)0x7fff001feded = 0x50;
    *(uint8_t*)0x7fff001fedec = 0x25;
    *(uint8_t*)0x7fff001fedeb = 0x6f;
    *(uint8_t*)0x7fff001fedea = 0x83;
    *(uint8_t*)0x7fff001fede9 = 0x26;
    *(uint64_t*)0x7fff001fede8 = v3174;

    // 0x14201cfe7: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t364;
    *(uint8_t*)0x7fff001fee26 = t365;
    *(uint8_t*)0x7fff001fee25 = t366;
    *(uint8_t*)0x7fff001fee24 = t367;
    *(uint8_t*)0x7fff001fee23 = t368;
    *(uint8_t*)0x7fff001fee22 = t369;
    *(uint8_t*)0x7fff001fee21 = t370;
    *(uint64_t*)0x7fff001fee20 = v4986;

    // 0x14201d05c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5093;

    // 0x14201d063: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x63;
    *(uint8_t*)0x7fff001feda6 = 0x41;
    *(uint8_t*)0x7fff001feda5 = 0x3c;
    *(uint8_t*)0x7fff001feda4 = 0x41;
    *(uint8_t*)0x7fff001feda3 = 0xa8;
    *(uint8_t*)0x7fff001feda2 = 0x23;
    *(uint8_t*)0x7fff001feda1 = 0xf8;
    *(uint64_t*)0x7fff001feda0 = v5108;

    // 0x14201d080: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t371;
    *(uint8_t*)0x7fff001fed9e = t372;
    *(uint8_t*)0x7fff001fed9d = t373;
    *(uint8_t*)0x7fff001fed9c = t374;
    *(uint8_t*)0x7fff001fed9b = t375;
    *(uint8_t*)0x7fff001fed9a = t376;
    *(uint8_t*)0x7fff001fed99 = t377;
    *(uint64_t*)0x7fff001fed98 = v5175;

    // 0x14201d0e8: mov qword ptr [r10], rcx
    *(uint8_t*)0x7fff001fee47 = t378;
    *(uint8_t*)0x7fff001fee46 = t379;
    *(uint8_t*)0x7fff001fee45 = t380;
    *(uint8_t*)0x7fff001fee44 = t381;
    *(uint8_t*)0x7fff001fee43 = t382;
    *(uint8_t*)0x7fff001fee42 = t383;
    *(uint8_t*)0x7fff001fee41 = t384;
    *(uint64_t*)0x7fff001fee40 = v5345;

    // 0x14201d0eb: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t385;
    *(uint8_t*)0x7fff001fee4e = t386;
    *(uint8_t*)0x7fff001fee4d = t387;
    *(uint8_t*)0x7fff001fee4c = t388;
    *(uint8_t*)0x7fff001fee4b = t389;
    *(uint8_t*)0x7fff001fee4a = t390;
    *(uint8_t*)0x7fff001fee49 = t391;
    *(uint64_t*)0x7fff001fee48 = v5335;

    // 0x14201d125: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t392;
    *(uint8_t*)0x7fff001fee0e = t393;
    *(uint8_t*)0x7fff001fee0d = t394;
    *(uint8_t*)0x7fff001fee0c = t395;
    *(uint8_t*)0x7fff001fee0b = t396;
    *(uint8_t*)0x7fff001fee0a = t397;
    *(uint8_t*)0x7fff001fee09 = t398;
    *(uint64_t*)0x7fff001fee08 = v5414;

    // 0x14201d17d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5542;

    // 0x14201d18c: mov qword ptr [rcx + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t399;
    *(uint8_t*)0x7fff001fee76 = t400;
    *(uint8_t*)0x7fff001fee75 = t401;
    *(uint8_t*)0x7fff001fee74 = t402;
    *(uint8_t*)0x7fff001fee73 = t403;
    *(uint8_t*)0x7fff001fee72 = t404;
    *(uint8_t*)0x7fff001fee71 = t405;
    *(uint64_t*)0x7fff001fee70 = v5564;

    // 0x14201d1a5: mov qword ptr [rcx + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v5595;

    // 0x14201d233: mov qword ptr [rbx + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t406;
    *(uint8_t*)0x7fff001fef2e = t407;
    *(uint8_t*)0x7fff001fef2d = t408;
    *(uint8_t*)0x7fff001fef2c = t409;
    *(uint8_t*)0x7fff001fef2b = t410;
    *(uint8_t*)0x7fff001fef2a = t411;
    *(uint8_t*)0x7fff001fef29 = t412;
    *(uint64_t*)0x7fff001fef28 = v5761;

    // 0x14201d266: mov qword ptr [rbx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5852;

    // 0x14201d294: mov qword ptr [rbx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t413;
    *(uint8_t*)0x7fff001fef96 = t414;
    *(uint8_t*)0x7fff001fef95 = t415;
    *(uint8_t*)0x7fff001fef94 = t416;
    *(uint8_t*)0x7fff001fef93 = t417;
    *(uint8_t*)0x7fff001fef92 = t418;
    *(uint8_t*)0x7fff001fef91 = t419;
    *(uint64_t*)0x7fff001fef90 = v5914;

    // 0x14201d29e: mov ecx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t317;

    // 0x14201d2c1: movzx eax, cl
    *(bytes<0>*)<sym> = t420;
    *(bytes<0>*)<sym> = t421;

    // 0x14201d2cb: and ecx, eax
    *(bytes<0>*)<sym> = t422;

    // 0x14201d2d0: mov eax, dword ptr [rbp - 0x3c]
    *(bytes<0>*)<sym> = t341;

    // 0x14201d342: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v6099;

    // 0x14201d34a: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v6112;

    // 0x14201d35a: and eax, r8d
    *(bytes<0>*)<sym> = t423;

    // 0x14201d35d: and eax, 1
    *(bytes<0>*)<sym> = t424;

    // 0x14201d37c: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t425;
    *(uint8_t*)0x7fff001fefb6 = t426;
    *(uint8_t*)0x7fff001fefb5 = t427;
    *(uint8_t*)0x7fff001fefb4 = t428;
    *(uint8_t*)0x7fff001fefb3 = t429;
    *(uint8_t*)0x7fff001fefb2 = t430;
    *(uint8_t*)0x7fff001fefb1 = t431;
    *(uint64_t*)0x7fff001fefb0 = v6192;

    // 0x14201d3d1: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t432;
    *(uint8_t*)0x7fff001fefde = t433;
    *(uint8_t*)0x7fff001fefdd = t434;
    *(uint8_t*)0x7fff001fefdc = t435;
    *(uint8_t*)0x7fff001fefdb = t436;
    *(uint8_t*)0x7fff001fefda = t437;
    *(uint8_t*)0x7fff001fefd9 = t438;
    *(uint64_t*)0x7fff001fefd8 = v6277;

    // 0x140424560: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x45;
    *(uint64_t*)0x7fff001fee38 = 0x140424565;

    // 0x14042456d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x45;
    *(uint64_t*)0x7fff001feff8 = 0x140424571;

    // 0x18fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
