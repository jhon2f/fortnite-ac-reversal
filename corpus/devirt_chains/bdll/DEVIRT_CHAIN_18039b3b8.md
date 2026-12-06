# Devirtualized pseudocode — chain bdll_18039b3b8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039b3b8` |
| seed | `0xcc2ab9e9985a323c` |
| insns_emulated | `3331` |
| expected_insns | `884` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe3bee1d917f3d235` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 879 |
| raw mem_writes | 5967 |
| stmts after lifting | 2290 |
| constant-only writes before fold | 1240 |
| constant-only writes after fold  | 1240 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 586 |
| CSE duplicate RHS avoided | 77 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.83 |

## Final register state (meta.final_regs)

```
   rax = 0xe3bee1d917f3c015
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x65ef6f0d4bf3ab4b
   rsp = 0x7fff001fef68
   rip = 0xe3bee1d917f3d237
```

## CSE common sub-expressions

```
    t1 = (v2794 - v2792)
    t2 = concat(extract<63:8>(v2247), 0x0)
    t3 = (v2796 - v3425)
    t4 = (v3440 + v3432)
    t5 = (v3425 + v2792)
    t6 = (v3657 - v3483)
    t7 = (v3669 + v3659)
    t8 = (v3684 + v3676)
    t9 = (v3739 + v3659)
   t10 = (v3754 + v3746)
   t11 = (v3319 - v3483)
   t12 = zext<?>(v3947)
   t13 = zext<?>(v3950)
   t14 = (v3958 >> 0x1e)
   t15 = concat(0x0, ((v3989 == 1) ? 0x1 : 0x0))
   t16 = zext<?>(v3997)
   t17 = (v4006 << 0x1e)
   t18 = (v3951 | v4008)
   t19 = (v4022 >> 0x3c)
   t20 = concat(extract<63:8>(v3313), ((v4036 == 1) ? 0x1 : 0x0))
   t21 = concat(0x0, (((v3989 == 1) ? 0x1 : 0x0) & ((v4036 == 1) ? 0x1 : 0x0)))
   t22 = concat(0x0, ((((v3989 == 1) ? 0x1 : 0x0) & ((v4036 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4024)))
   t23 = (v4055 & v4015)
   t24 = zext<?>(v4065)
   t25 = (v4066 << 0x3c)
   t26 = (v4057 - v3926)
   t27 = (v4075 + v4068)
   t28 = (v4155 ^ v4153)
   t29 = (v4157 * v4153)
   t30 = (v4168 >> 0x3c)
   t31 = (v4177 >> 0x20)
   t32 = (v4179 >> (zext<64>(extract<7:0>(v4170)) & 0x3f))
   t33 = (v4186 ^ v4164)
   t34 = (v4203 * v4153)
   t35 = (v4216 ^ v4214)
   t36 = (v4218 * v4214)
   t37 = (v4229 >> 0x3c)
   t38 = (v4238 >> 0x20)
   t39 = (v4240 >> (zext<64>(extract<7:0>(v4231)) & 0x3f))
   t40 = (v4247 ^ v4225)
   t41 = (v4254 * v4214)
   t42 = (v4210 ^ v4261)
   t43 = concat(extract<63:8>(v3313), ((v4337 == 1) ? 0x1 : 0x0))
   t44 = (v4347 ^ v4345)
   t45 = (v4349 * v4345)
   t46 = (v4360 >> 0x3c)
   t47 = (v4369 >> 0x20)
   t48 = (v4371 >> (zext<64>(extract<7:0>(v4362)) & 0x3f))
   t49 = (v4378 ^ v4356)
   t50 = (v4385 * v4345)
   t51 = (v4392 ^ v4261)
   t52 = concat(0xa3d52f09f0ae4e, ((v4411 == 1) ? 0x1 : 0x0))
   t53 = (v4421 ^ v4419)
   t54 = (v4423 * v4419)
   t55 = (v4434 >> 0x3c)
   t56 = (v4443 >> 0x20)
   t57 = (v4445 >> (zext<64>(extract<7:0>(v4436)) & 0x3f))
   t58 = (v4452 ^ v4430)
   t59 = (v4459 * v4419)
   t60 = (v4466 ^ v4261)
   t61 = concat(extract<63:8>(v4470), ((v4485 == 1) ? 0x1 : 0x0))
   t62 = (v3272 ^ v4493)
   t63 = (v4495 * v4493)
   t64 = (v4506 >> 0x3c)
   t65 = (v4515 >> 0x20)
   t66 = (v4517 >> (zext<64>(extract<7:0>(v4508)) & 0x3f))
   t67 = (v4524 ^ v4502)
   t68 = (v4531 * v4493)
   t69 = (v4538 ^ v4261)
   t70 = (v4568 - v4560)
   t71 = (v4578 + v4570)
   t72 = zext<?>(v4588)
   t73 = concat(extract<63:8>(v4589), (((v4411 == 1) ? 0x1 : 0x0) & ((v4337 == 1) ? 0x1 : 0x0)))
   t74 = concat(extract<63:8>(v4589), ((((v4411 == 1) ? 0x1 : 0x0) & ((v4337 == 1) ? 0x1 : 0x0)) & ((v4485 == 1) ? 0x1 : 0x0)))
   t75 = zext<?>(v4606)
   t76 = zext<?>(v4609)
   t77 = (v4580 * v4610)
   t78 = (v4632 + v4560)
   t79 = (v4766 - v4674)
   t80 = concat(extract<63:8>(v3313), 0x0)
   t81 = (v5105 - v4674)
   t82 = (v5147 + v5126)
   t83 = (v5161 ^ v5157)
   t84 = (v5163 * v5157)
   t85 = (v5174 >> 0x3c)
   t86 = (v5183 >> 0x20)
   t87 = (v5185 >> (zext<64>(extract<7:0>(v5176)) & 0x3f))
   t88 = (v5201 ^ v5199)
   t89 = (v5203 * v5199)
   t90 = (v5214 >> 0x3c)
   t91 = (v5223 >> 0x20)
   t92 = (v5225 >> (zext<64>(extract<7:0>(v5216)) & 0x3f))
   t93 = (v5192 ^ v5170)
   t94 = (v5239 * v5157)
   t95 = (v5232 ^ v5210)
   t96 = (v5250 * v5199)
   t97 = (v5310 - v5300)
   t98 = (v5257 ^ v5246)
   t99 = concat(0xed4b27652cc762, ((v5352 == 1) ? 0x1 : 0x0))
  t100 = (v5362 ^ v5360)
  t101 = (v5364 * v5360)
  t102 = (v5375 >> 0x3c)
  t103 = (v5384 >> 0x20)
  t104 = (v5386 >> (zext<64>(extract<7:0>(v5377)) & 0x3f))
  t105 = (v5393 ^ v5371)
  t106 = (v5400 * v5360)
  t107 = (v5407 ^ v5246)
  t108 = concat(0x0, ((v5433 == 1) ? 0x1 : 0x0))
  t109 = (v5450 ^ v5448)
  t110 = (v5452 * v5448)
  t111 = (v5463 >> 0x3c)
  t112 = (v5472 >> 0x20)
  t113 = (v5474 >> (zext<64>(extract<7:0>(v5465)) & 0x3f))
  t114 = (v5481 ^ v5459)
  t115 = (v5488 * v5448)
  t116 = zext<?>(v5499)
  t117 = concat(extract<63:8>(v5500), (((v5352 == 1) ? 0x1 : 0x0) & ((v5433 == 1) ? 0x1 : 0x0)))
  t118 = concat(extract<63:8>(v5500), 0x0)
  t119 = (v5495 ^ v5246)
  t120 = concat(0x0, ((v5538 == 1) ? 0x1 : 0x0))
  t121 = (v5159 ^ v5549)
  t122 = (v5551 * v5549)
  t123 = (v5562 >> 0x3c)
  t124 = (v5571 >> 0x20)
  t125 = (v5573 >> (zext<64>(extract<7:0>(v5564)) & 0x3f))
  t126 = (v5580 ^ v5558)
  t127 = (v5619 * v5549)
  t128 = (v5626 ^ v5246)
  t129 = (v5630 - v4674)
  t130 = (v5669 + v5661)
  t131 = (v5300 + v3259)
  t132 = (v5695 + v5687)
  t133 = (v5761 - v5763)
  t134 = (v5870 + v5763)
  t135 = (v5917 ^ v5925)
  t136 = (v5934 - v5927)
  t137 = (v5946 + v5927)
  t138 = (v5958 - v5950)
  t139 = (v5970 * v5974)
  t140 = (v6011 ^ v5925)
  t141 = (v6048 - v5968)
  t142 = (v6050 - v5976)
  t143 = (v6070 - v5968)
  t144 = (v6072 - v5976)
  t145 = (v6088 + v5968)
  t146 = (v5972 - v6088)
  t147 = (v6168 ^ v5925)
  t148 = (v6185 + v6196)
  t149 = (v6178 + v6212)
  t150 = (v6224 - v6216)
  t151 = (v6226 + v6192)
  t152 = (v5974 * v6234)
  t153 = (v6196 - v6212)
  t154 = (v6293 - v6264)
  t155 = (v6257 + v6308)
  t156 = (v6316 + v6301)
  t157 = (v6308 + v6244)
  t158 = (v6234 - v6264)
  t159 = (v6264 + v6216)
  t160 = (v6404 + v6396)
  t161 = (v6439 - v6441)
  t162 = concat(extract<63:8>(v6420), 0x1)
  t163 = concat(extract<63:8>(v6420), 0xe9)
  t164 = (v6478 + v6441)
  t165 = zext<?>(v6536)
  t166 = concat(extract<63:8>(v6537), (((v5538 == 1) ? 0x1 : 0x0) & ((v5352 == 1) ? 0x1 : 0x0)))
  t167 = concat(extract<63:8>(v6537), 0x0)
  t168 = zext<?>(v6575)
  t169 = concat(0xa3d52f09f0ae4e, ((v4485 == 1) ? 0x1 : 0x0))
  t170 = concat(0xa3d52f09f0ae4e, (((v4485 == 1) ? 0x1 : 0x0) & ((v4411 == 1) ? 0x1 : 0x0)))
  t171 = concat(0xa3d52f09f0ae4e, ((((v4485 == 1) ? 0x1 : 0x0) & ((v4411 == 1) ? 0x1 : 0x0)) & ((v4337 == 1) ? 0x1 : 0x0)))
  t172 = zext<?>(v6602)
  t173 = zext<?>(v6605)
  t174 = (v6790 - v6792)
  t175 = (v6802 + v6792)
  t176 = (v6912 + v6910)
  t177 = (v6922 - v6914)
  t178 = (v6934 + v6932)
  t179 = (v7034 * v4610)
  t180 = (v7024 - v7042)
  t181 = (v7054 + v7046)
  t182 = (v7076 + v7068)
  t183 = (v7098 + v7090)
  t184 = (v7122 + v7112)
  t185 = (v7136 + v7042)
  t186 = (v7184 + v7176)
  t187 = (v7186 + v5731)
  t188 = (v7430 * v7428)
  t189 = (v7436 >> 0x20)
  t190 = (v7445 >> 0x3c)
  t191 = (v7438 >> (zext<64>(extract<7:0>(v7447)) & 0x3f))
  t192 = (v7454 ^ v7432)
  t193 = (v7465 * v7428)
  t194 = (v7474 ^ v7412)
  t195 = (v7472 * v7478)
  t196 = (v7463 ^ v7412)
  t197 = (v7508 ^ v7504)
  t198 = (v7461 * v7478)
  t199 = (v7420 ^ v7412)
  t200 = (v7526 ^ v7522)
  t201 = (v7418 * v7478)
  t202 = (v7540 ^ v7416)
  t203 = (v7426 * v7478)
  t204 = -(v7551)
  t205 = (v7567 * v7478)
  t206 = -(v7569)
  t207 = (v7585 * v7478)
  t208 = -(v7587)
  t209 = (v7424 * v7478)
  t210 = -(v7603)
  t211 = (v7422 * v7478)
  t212 = (v7623 - v7619)
  t213 = extract<63:56>(v2059)
  t214 = extract<55:48>(v2059)
  t215 = extract<47:40>(v2059)
  t216 = extract<39:32>(v2059)
  t217 = extract<31:24>(v2059)
  t218 = extract<23:16>(v2059)
  t219 = extract<15:8>(v2059)
  t220 = extract<63:56>(v2050)
  t221 = extract<55:48>(v2050)
  t222 = extract<47:40>(v2050)
  t223 = extract<39:32>(v2050)
  t224 = extract<31:24>(v2050)
  t225 = extract<23:16>(v2050)
  t226 = extract<15:8>(v2050)
  t227 = extract<63:56>(v2056)
  t228 = extract<55:48>(v2056)
  t229 = extract<47:40>(v2056)
  t230 = extract<39:32>(v2056)
  t231 = extract<31:24>(v2056)
  t232 = extract<23:16>(v2056)
  t233 = extract<15:8>(v2056)
  t234 = extract<63:56>(v2048)
  t235 = extract<55:48>(v2048)
  t236 = extract<47:40>(v2048)
  t237 = extract<39:32>(v2048)
  t238 = extract<31:24>(v2048)
  t239 = extract<23:16>(v2048)
  t240 = extract<15:8>(v2048)
  t241 = extract<63:56>(v2049)
  t242 = extract<55:48>(v2049)
  t243 = extract<47:40>(v2049)
  t244 = extract<39:32>(v2049)
  t245 = extract<31:24>(v2049)
  t246 = extract<23:16>(v2049)
  t247 = extract<15:8>(v2049)
  t248 = extract<63:56>(v2055)
  t249 = extract<55:48>(v2055)
  t250 = extract<47:40>(v2055)
  t251 = extract<39:32>(v2055)
  t252 = extract<31:24>(v2055)
  t253 = extract<23:16>(v2055)
  t254 = extract<15:8>(v2055)
  t255 = extract<63:56>(v2054)
  t256 = extract<55:48>(v2054)
  t257 = extract<47:40>(v2054)
  t258 = extract<39:32>(v2054)
  t259 = extract<31:24>(v2054)
  t260 = extract<23:16>(v2054)
  t261 = extract<15:8>(v2054)
  t262 = extract<63:56>(v2051)
  t263 = extract<55:48>(v2051)
  t264 = extract<47:40>(v2051)
  t265 = extract<39:32>(v2051)
  t266 = extract<31:24>(v2051)
  t267 = extract<23:16>(v2051)
  t268 = extract<15:8>(v2051)
  t269 = extract<63:56>(v2247)
  t270 = extract<55:48>(v2247)
  t271 = extract<47:40>(v2247)
  t272 = extract<39:32>(v2247)
  t273 = extract<31:24>(v2247)
  t274 = extract<23:16>(v2247)
  t275 = extract<15:8>(v2247)
  t276 = extract<63:56>(v2058)
  t277 = extract<55:48>(v2058)
  t278 = extract<47:40>(v2058)
  t279 = extract<39:32>(v2058)
  t280 = extract<31:24>(v2058)
  t281 = extract<23:16>(v2058)
  t282 = extract<15:8>(v2058)
  t283 = extract<63:56>(v2053)
  t284 = extract<55:48>(v2053)
  t285 = extract<47:40>(v2053)
  t286 = extract<39:32>(v2053)
  t287 = extract<31:24>(v2053)
  t288 = extract<23:16>(v2053)
  t289 = extract<15:8>(v2053)
  t290 = extract<63:56>(v2057)
  t291 = extract<55:48>(v2057)
  t292 = extract<47:40>(v2057)
  t293 = extract<39:32>(v2057)
  t294 = extract<31:24>(v2057)
  t295 = extract<23:16>(v2057)
  t296 = extract<15:8>(v2057)
  t297 = extract<63:56>(v3274)
  t298 = extract<55:48>(v3274)
  t299 = extract<47:40>(v3274)
  t300 = extract<39:32>(v3274)
  t301 = extract<31:24>(v3274)
  t302 = extract<23:16>(v3274)
  t303 = extract<15:8>(v3274)
  t304 = extract<63:56>(v3287)
  t305 = extract<55:48>(v3287)
  t306 = extract<47:40>(v3287)
  t307 = extract<39:32>(v3287)
  t308 = extract<31:24>(v3287)
  t309 = extract<23:16>(v3287)
  t310 = extract<15:8>(v3287)
  t311 = extract<63:56>(v3300)
  t312 = extract<55:48>(v3300)
  t313 = extract<47:40>(v3300)
  t314 = extract<39:32>(v3300)
  t315 = extract<31:24>(v3300)
  t316 = extract<23:16>(v3300)
  t317 = extract<15:8>(v3300)
  t318 = extract<63:56>(v3319)
  t319 = extract<55:48>(v3319)
  t320 = extract<47:40>(v3319)
  t321 = extract<39:32>(v3319)
  t322 = extract<31:24>(v3319)
  t323 = extract<23:16>(v3319)
  t324 = extract<15:8>(v3319)
  t325 = extract<63:56>(v3332)
  t326 = extract<55:48>(v3332)
  t327 = extract<47:40>(v3332)
  t328 = extract<39:32>(v3332)
  t329 = extract<31:24>(v3332)
  t330 = extract<23:16>(v3332)
  t331 = extract<15:8>(v3332)
  t332 = extract<63:56>(v3371)
  t333 = extract<55:48>(v3371)
  t334 = extract<47:40>(v3371)
  t335 = extract<39:32>(v3371)
  t336 = extract<31:24>(v3371)
  t337 = extract<23:16>(v3371)
  t338 = extract<15:8>(v3371)
  t339 = extract<63:56>(v2792)
  t340 = extract<55:48>(v2792)
  t341 = extract<47:40>(v2792)
  t342 = extract<39:32>(v2792)
  t343 = extract<31:24>(v2792)
  t344 = extract<23:16>(v2792)
  t345 = extract<15:8>(v2792)
  t346 = extract<63:56>(v3313)
  t347 = extract<55:48>(v3313)
  t348 = extract<47:40>(v3313)
  t349 = extract<39:32>(v3313)
  t350 = extract<31:24>(v3313)
  t351 = extract<23:16>(v3313)
  t352 = extract<15:8>(v3313)
  t353 = extract<31:0>((0x8 + v3945))
  t354 = (v3947 & 0x3fffffff)
  t355 = extract<63:56>(v3945)
  t356 = extract<55:48>(v3945)
  t357 = extract<47:40>(v3945)
  t358 = extract<39:32>(v3945)
  t359 = extract<31:24>(v3945)
  t360 = extract<23:16>(v3945)
  t361 = extract<15:8>(v3945)
  t362 = (v3950 - 0x8)
  t363 = (extract<31:0>(v3973) + extract<31:0>(v3995))
  t364 = (v3997 & 0x3fffffff)
  t365 = ((((v3989 == 1) ? 0x1 : 0x0) & ((v4036 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4024))
  t366 = zext<?>(v4064)
  t367 = (v4322 - v4329)
  t368 = ((v4337 == 1) ? 0x1 : 0x0)
  t369 = (v4396 - v4403)
  t370 = ((v4411 == 1) ? 0x1 : 0x0)
  t371 = (v4470 - v4477)
  t372 = ((v4485 == 1) ? 0x1 : 0x0)
  t373 = extract<63:56>(v4542)
  t374 = extract<55:48>(v4542)
  t375 = extract<47:40>(v4542)
  t376 = extract<39:32>(v4542)
  t377 = extract<31:24>(v4542)
  t378 = extract<23:16>(v4542)
  t379 = extract<15:8>(v4542)
  t380 = extract<31:0>(v4413)
  t381 = ((((v4411 == 1) ? 0x1 : 0x0) & ((v4337 == 1) ? 0x1 : 0x0)) & ((v4485 == 1) ? 0x1 : 0x0))
  t382 = zext<?>(v4605)
  t383 = (v4606 & 0x1)
  t384 = extract<63:56>(v4610)
  t385 = extract<55:48>(v4610)
  t386 = extract<47:40>(v4610)
  t387 = extract<39:32>(v4610)
  t388 = extract<31:24>(v4609)
  t389 = extract<23:16>(v4609)
  t390 = extract<15:8>(v4609)
  t391 = extract<63:56>(v4674)
  t392 = extract<55:48>(v4674)
  t393 = extract<47:40>(v4674)
  t394 = extract<39:32>(v4674)
  t395 = extract<31:24>(v4674)
  t396 = extract<23:16>(v4674)
  t397 = extract<15:8>(v4674)
  t398 = (v5337 - v5344)
  t399 = ((v5352 == 1) ? 0x1 : 0x0)
  t400 = (v5411 - v5418)
  t401 = extract<31:0>(v5354)
  t402 = (v5516 - v5523)
  t403 = ((v5538 == 1) ? 0x1 : 0x0)
  t404 = extract<31:0>(v5540)
  t405 = extract<63:56>(v5587)
  t406 = extract<55:48>(v5587)
  t407 = extract<47:40>(v5587)
  t408 = extract<39:32>(v5587)
  t409 = extract<31:24>(v5587)
  t410 = extract<23:16>(v5587)
  t411 = extract<15:8>(v5587)
  t412 = extract<63:56>(v5731)
  t413 = extract<55:48>(v5731)
  t414 = extract<47:40>(v5731)
  t415 = extract<39:32>(v5731)
  t416 = extract<31:24>(v5731)
  t417 = extract<23:16>(v5731)
  t418 = extract<15:8>(v5731)
  t419 = extract<63:56>(v5739)
  t420 = extract<55:48>(v5739)
  t421 = extract<47:40>(v5739)
  t422 = extract<39:32>(v5739)
  t423 = extract<31:24>(v5739)
  t424 = extract<23:16>(v5739)
  t425 = extract<15:8>(v5739)
  t426 = extract<63:56>(v5874)
  t427 = extract<55:48>(v5874)
  t428 = extract<47:40>(v5874)
  t429 = extract<39:32>(v5874)
  t430 = extract<31:24>(v5874)
  t431 = extract<23:16>(v5874)
  t432 = extract<15:8>(v5874)
  t433 = extract<63:56>(v6030)
  t434 = extract<55:48>(v6030)
  t435 = extract<47:40>(v6030)
  t436 = extract<39:32>(v6030)
  t437 = extract<31:24>(v6030)
  t438 = extract<23:16>(v6030)
  t439 = extract<15:8>(v6030)
  t440 = extract<63:56>(v6138)
  t441 = extract<55:48>(v6138)
  t442 = extract<47:40>(v6138)
  t443 = extract<39:32>(v6138)
  t444 = extract<31:24>(v6138)
  t445 = extract<23:16>(v6138)
  t446 = extract<15:8>(v6138)
  t447 = extract<63:56>(v6420)
  t448 = extract<55:48>(v6420)
  t449 = extract<47:40>(v6420)
  t450 = extract<39:32>(v6420)
  t451 = extract<31:24>(v6420)
  t452 = extract<23:16>(v6420)
  t453 = extract<15:8>(v6420)
  t454 = extract<63:56>(v6482)
  t455 = extract<55:48>(v6482)
  t456 = extract<47:40>(v6482)
  t457 = extract<39:32>(v6482)
  t458 = extract<31:24>(v6482)
  t459 = extract<23:16>(v6482)
  t460 = extract<15:8>(v6482)
  t461 = extract<31:0>(v6568)
  t462 = ((((v4485 == 1) ? 0x1 : 0x0) & ((v4411 == 1) ? 0x1 : 0x0)) & ((v4337 == 1) ? 0x1 : 0x0))
  t463 = zext<?>(v6601)
  t464 = (v6602 & 0x1)
  t465 = extract<63:56>(v6806)
  t466 = extract<55:48>(v6806)
  t467 = extract<47:40>(v6806)
  t468 = extract<39:32>(v6806)
  t469 = extract<31:24>(v6806)
  t470 = extract<23:16>(v6806)
  t471 = extract<15:8>(v6806)
  t472 = extract<63:56>(v6950)
  t473 = extract<55:48>(v6950)
  t474 = extract<47:40>(v6950)
  t475 = extract<39:32>(v6950)
  t476 = extract<31:24>(v6950)
  t477 = extract<23:16>(v6950)
  t478 = extract<15:8>(v6950)
  t479 = extract<63:56>(v7252)
  t480 = extract<55:48>(v7252)
  t481 = extract<47:40>(v7252)
  t482 = extract<39:32>(v7252)
  t483 = extract<31:24>(v7252)
  t484 = extract<23:16>(v7252)
  t485 = extract<15:8>(v7252)
  t486 = extract<63:56>(v7256)
  t487 = extract<55:48>(v7256)
  t488 = extract<47:40>(v7256)
  t489 = extract<39:32>(v7256)
  t490 = extract<31:24>(v7256)
  t491 = extract<23:16>(v7256)
  t492 = extract<15:8>(v7256)
  t493 = extract<63:56>(v7276)
  t494 = extract<55:48>(v7276)
  t495 = extract<47:40>(v7276)
  t496 = extract<39:32>(v7276)
  t497 = extract<31:24>(v7276)
  t498 = extract<23:16>(v7276)
  t499 = extract<15:8>(v7276)
  t500 = extract<63:56>(v7272)
  t501 = extract<55:48>(v7272)
  t502 = extract<47:40>(v7272)
  t503 = extract<39:32>(v7272)
  t504 = extract<31:24>(v7272)
  t505 = extract<23:16>(v7272)
  t506 = extract<15:8>(v7272)
  t507 = extract<63:56>(v7230)
  t508 = extract<55:48>(v7230)
  t509 = extract<47:40>(v7230)
  t510 = extract<39:32>(v7230)
  t511 = extract<31:24>(v7230)
  t512 = extract<23:16>(v7230)
  t513 = extract<15:8>(v7230)
  t514 = extract<63:56>(v7286)
  t515 = extract<55:48>(v7286)
  t516 = extract<47:40>(v7286)
  t517 = extract<39:32>(v7286)
  t518 = extract<31:24>(v7286)
  t519 = extract<23:16>(v7286)
  t520 = extract<15:8>(v7286)
  t521 = extract<63:56>(v7264)
  t522 = extract<55:48>(v7264)
  t523 = extract<47:40>(v7264)
  t524 = extract<39:32>(v7264)
  t525 = extract<31:24>(v7264)
  t526 = extract<23:16>(v7264)
  t527 = extract<15:8>(v7264)
  t528 = extract<63:56>(v7414)
  t529 = extract<55:48>(v7414)
  t530 = extract<47:40>(v7414)
  t531 = extract<39:32>(v7414)
  t532 = extract<31:24>(v7414)
  t533 = extract<23:16>(v7414)
  t534 = extract<15:8>(v7414)
  t535 = extract<7:0>(v7625)
  t536 = (0x2 * extract<7:0>(v7625))
  t537 = (0x3 * extract<7:0>(v7625))
  t538 = (0x4 * extract<7:0>(v7625))
  t539 = (0x5 * extract<7:0>(v7625))
  t540 = (0x6 * extract<7:0>(v7625))
  t541 = (0x7 * extract<7:0>(v7625))
  t542 = (0x8 * extract<7:0>(v7625))
  t543 = (0x9 * extract<7:0>(v7625))
  t544 = (0xa * extract<7:0>(v7625))
  t545 = (0xb * extract<7:0>(v7625))
  t546 = (0xc * extract<7:0>(v7625))
  t547 = (0xd * extract<7:0>(v7625))
  t548 = (0xe * extract<7:0>(v7625))
  t549 = (0xf * extract<7:0>(v7625))
  t550 = (0x10 * extract<7:0>(v7625))
  t551 = (0x11 * extract<7:0>(v7625))
  t552 = (0x12 * extract<7:0>(v7625))
  t553 = (0x13 * extract<7:0>(v7625))
  t554 = (0x14 * extract<7:0>(v7625))
  t555 = (0x15 * extract<7:0>(v7625))
  t556 = (0x16 * extract<7:0>(v7625))
  t557 = (0x17 * extract<7:0>(v7625))
  t558 = (0x18 * extract<7:0>(v7625))
  t559 = (0x19 * extract<7:0>(v7625))
  t560 = (0x1a * extract<7:0>(v7625))
  t561 = (0x1b * extract<7:0>(v7625))
  t562 = (0x1c * extract<7:0>(v7625))
  t563 = (0x1d * extract<7:0>(v7625))
  t564 = (0x1e * extract<7:0>(v7625))
  t565 = (0x1f * extract<7:0>(v7625))
  t566 = (0x20 * extract<7:0>(v7625))
  t567 = (0x21 * extract<7:0>(v7625))
  t568 = (0x22 * extract<7:0>(v7625))
  t569 = (0x23 * extract<7:0>(v7625))
  t570 = (0x24 * extract<7:0>(v7625))
  t571 = (0x25 * extract<7:0>(v7625))
  t572 = (0x26 * extract<7:0>(v7625))
  t573 = (0x27 * extract<7:0>(v7625))
  t574 = (0x28 * extract<7:0>(v7625))
  t575 = (0x29 * extract<7:0>(v7625))
  t576 = (0x2a * extract<7:0>(v7625))
  t577 = (0x2b * extract<7:0>(v7625))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18096ab54: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805ca38f: mov rbp, rsp
    rbp = v2770;

    // 0x1805ca399: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2247;

    // 0x1805ca3a8: sub rax, r11
    rax = t1;

    // 0x1805ca3ab: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1805ca3d7: mov r15, rsi
    r15 = v2837;

    // 0x1805ca3f0: mov r13, r12
    r13 = v2673;

    // 0x1805ca3f3: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x1805ca408: setb bl
    rbx = t2;

    // 0x1805ca418: mov rdi, rsi
    rdi = v2869;

    // 0x1805ca41b: mov r10, rsi
    r10 = v2869;

    // 0x1805ca41e: xor rdi, rdx
    rdi = v2887;

    // 0x1805ca425: mov rcx, rdi
    rcx = v2900;

    // 0x1805ca42c: mov rsi, rdi
    rsi = v2900;

    // 0x1805ca440: mov r9, r10
    r9 = v2891;

    // 0x1805ca443: mov r12, r10
    r12 = v2891;

    // 0x1805ca446: xor r9, r8
    r9 = v2929;

    // 0x1805ca44d: mov rcx, r9
    rcx = v2942;

    // 0x1805ca454: mov r10, r9
    r10 = v2942;

    // 0x1805ca486: mov r10, r12
    r10 = v2933;

    // 0x1805ca490: mov r8, r12
    r8 = v2933;

    // 0x1805ca493: xor r8, rdi
    r8 = v3009;

    // 0x1805ca49a: mov rcx, r8
    rcx = v3033;

    // 0x1805ca4a1: mov r9, r8
    r9 = v3033;

    // 0x1805ca4c2: or bl, r15b
    rbx = t2;

    // 0x1805ca4c5: mov r12, r15
    r12 = v2839;

    // 0x1805ca4d2: mov r9, rdi
    r9 = v3109;

    // 0x1805ca4eb: mov r8, r10
    r8 = v3011;

    // 0x1805ca4ee: xor r8, rdx
    r8 = v3133;

    // 0x1805ca4f5: mov rcx, r8
    rcx = v3144;

    // 0x1805ca4fc: mov r10, r8
    r10 = v3144;

    // 0x1805ca543: add rcx, qword ptr [r13 + 0x50]
    rcx = v2234;

    // 0x1805ca54e: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x1805ca559: mov rdx, qword ptr [r13 + 8]
    rdx = v2059;

    // 0x1805ca55d: mov rcx, qword ptr [r13 + 0x38]
    rcx = v2050;

    // 0x1805ca565: mov rcx, qword ptr [r13 + 0x78]
    rcx = v2048;

    // 0x1805ca56d: mov rcx, qword ptr [r13 + 0x80]
    rcx = v2049;

    // 0x1805ca57b: mov rbx, qword ptr [r13 + 0xa0]
    rbx = v2055;

    // 0x1805ca582: mov r8, qword ptr [r13 + 0xc0]
    r8 = v2398;

    // 0x1805ca590: mov r15, qword ptr [r13 + 0x120]
    r15 = v2058;

    // 0x1805ca59b: mov r10, qword ptr [r13 + 0x138]
    r10 = v2053;

    // 0x1805ca5c5: mov r10, qword ptr [r13 + 0x178]
    r10 = v2057;

    // 0x1805ca609: sub rax, r9
    rax = t3;

    // 0x1805ca616: add r10, rax
    r10 = t4;

    // 0x1805ca61d: add r9, r11
    r9 = t5;

    // 0x1805ca620: add r9, r10
    r9 = v3454;

    // 0x1805ca647: mov r9, r13
    r9 = v3483;

    // 0x1805ca64d: mov r10, r9
    r10 = v3487;

    // 0x1805ca667: add rax, r11
    rax = v3519;

    // 0x1805ca69e: add rax, r10
    rax = v3587;

    // 0x1805ca6d5: mov rax, rbx
    rax = v3313;

    // 0x1805ca6d8: sub rax, r13
    rax = t6;

    // 0x1805ca6e8: add rdi, rax
    rdi = t7;

    // 0x1805ca6f5: add r8, rdi
    r8 = t8;

    // 0x1805ca700: mov rdi, r10
    rdi = v3655;

    // 0x1805ca71f: add rdi, rax
    rdi = t9;

    // 0x1805ca72c: add rax, rdi
    rax = t10;

    // 0x1805ca7a2: mov r11, r10
    r11 = v3655;

    // 0x1805ca7a9: sub r15, r13
    r15 = t11;

    // 0x1805ca7b0: add r15, r13
    r15 = v3483;

    // 0x1805ca7b7: mov rcx, qword ptr [rdi + r13]
    rcx = v3313;

    // 0x1805ca7bb: lea eax, [rcx + 8]
    rax = t12;

    // 0x1805ca7be: and eax, 0x3fffffff
    rax = t13;

    // 0x1805ca7c3: mov rdi, rcx
    rdi = v3945;

    // 0x1805ca7c6: mov r10, rcx
    r10 = v3945;

    // 0x1805ca7cd: shr rdi, 0x1e
    rdi = t14;

    // 0x1805ca7d6: setb cl
    rcx = t15;

    // 0x1805ca7d9: add edi, ecx
    rdi = t16;

    // 0x1805ca7db: mov r8, rdi
    r8 = v3998;

    // 0x1805ca7de: shl r8, 0x1e
    r8 = t17;

    // 0x1805ca7e2: or rax, r8
    rax = t18;

    // 0x1805ca7e5: mov r8, r10
    r8 = v3960;

    // 0x1805ca7e8: shr r8, 0x3c
    r8 = t19;

    // 0x1805ca7f2: sete bl
    rbx = t20;

    // 0x1805ca7f5: and cl, bl
    rcx = t21;

    // 0x1805ca7f7: add cl, r8b
    rcx = t22;

    // 0x1805ca804: and rdi, rax
    rdi = t23;

    // 0x1805ca807: movzx eax, cl
    rax = t24;

    // 0x1805ca80a: shl rax, 0x3c
    rax = t25;

    // 0x1805ca80e: sub rdi, r15
    rdi = t26;

    // 0x1805ca811: add rdi, rax
    rdi = t27;

    // 0x1805ca814: mov r10, rdi
    r10 = v4083;

    // 0x1805ca821: mov r13, qword ptr [rbp - 0xa0]
    r13 = v2933;

    // 0x1805ca828: mov r8, r13
    r8 = v4095;

    // 0x1805ca82b: xor r8, rax
    r8 = v4093;

    // 0x1805ca832: mov rcx, r8
    rcx = v4106;

    // 0x1805ca839: mov rdi, r8
    rdi = v4106;

    // 0x1805ca857: mov r9, rdx
    r9 = v3272;

    // 0x1805ca85a: xor r9, rsi
    r9 = t28;

    // 0x1805ca85d: imul r9, rsi
    r9 = t29;

    // 0x1805ca861: mov rcx, r9
    rcx = v4164;

    // 0x1805ca864: shr rcx, 0x3c
    rcx = t30;

    // 0x1805ca868: mov r8, r9
    r8 = v4164;

    // 0x1805ca86b: shr r8, 0x20
    r8 = t31;

    // 0x1805ca86f: shr r8, cl
    r8 = t32;

    // 0x1805ca87f: xor r8, r9
    r8 = t33;

    // 0x1805ca882: imul r8, rsi
    r8 = t34;

    // 0x1805ca890: mov r9, rdx
    r9 = v3272;

    // 0x1805ca893: xor r9, rsi
    r9 = t35;

    // 0x1805ca896: imul r9, rsi
    r9 = t36;

    // 0x1805ca89a: mov rcx, r9
    rcx = v4225;

    // 0x1805ca89d: shr rcx, 0x3c
    rcx = t37;

    // 0x1805ca8a1: mov rdi, r9
    rdi = v4225;

    // 0x1805ca8a4: shr rdi, 0x20
    rdi = t38;

    // 0x1805ca8a8: shr rdi, cl
    rdi = t39;

    // 0x1805ca8ab: xor rdi, r9
    rdi = t40;

    // 0x1805ca8ae: imul rdi, rsi
    rdi = t41;

    // 0x1805ca8c8: mov r11, r14
    r11 = v2804;

    // 0x1805ca8e3: sub rsi, rax
    rsi = v4308;

    // 0x1805ca8e6: imul rsi, rcx
    rsi = v4310;

    // 0x1805ca8ea: xor r8, rdi
    r8 = t42;

    // 0x1805ca8fa: sete bl
    rbx = t43;

    // 0x1805ca90a: mov r9, rdx
    r9 = v3272;

    // 0x1805ca90d: xor r9, r8
    r9 = t44;

    // 0x1805ca910: imul r9, r8
    r9 = t45;

    // 0x1805ca914: mov rcx, r9
    rcx = v4356;

    // 0x1805ca917: shr rcx, 0x3c
    rcx = t46;

    // 0x1805ca91b: mov r10, r9
    r10 = v4356;

    // 0x1805ca91e: shr r10, 0x20
    r10 = t47;

    // 0x1805ca922: shr r10, cl
    r10 = t48;

    // 0x1805ca925: xor r10, r9
    r10 = t49;

    // 0x1805ca928: imul r10, r8
    r10 = t50;

    // 0x1805ca92c: xor r10, rdi
    r10 = t51;

    // 0x1805ca93c: sete r14b
    r14 = t52;

    // 0x1805ca94e: mov r9, rdx
    r9 = v3272;

    // 0x1805ca951: xor r9, r8
    r9 = t53;

    // 0x1805ca954: imul r9, r8
    r9 = t54;

    // 0x1805ca958: mov rcx, r9
    rcx = v4430;

    // 0x1805ca95b: shr rcx, 0x3c
    rcx = t55;

    // 0x1805ca95f: mov r10, r9
    r10 = v4430;

    // 0x1805ca962: shr r10, 0x20
    r10 = t56;

    // 0x1805ca966: shr r10, cl
    r10 = t57;

    // 0x1805ca969: xor r10, r9
    r10 = t58;

    // 0x1805ca96c: imul r10, r8
    r10 = t59;

    // 0x1805ca970: xor r10, rdi
    r10 = t60;

    // 0x1805ca980: sete r10b
    r10 = t61;

    // 0x1805ca992: xor rdx, r8
    rdx = t62;

    // 0x1805ca995: imul rdx, r8
    rdx = t63;

    // 0x1805ca999: mov rcx, rdx
    rcx = v4502;

    // 0x1805ca99c: shr rcx, 0x3c
    rcx = t64;

    // 0x1805ca9a0: mov r9, rdx
    r9 = v4502;

    // 0x1805ca9a3: shr r9, 0x20
    r9 = t65;

    // 0x1805ca9a7: shr r9, cl
    r9 = t66;

    // 0x1805ca9aa: xor r9, rdx
    r9 = t67;

    // 0x1805ca9ad: imul r9, r8
    r9 = t68;

    // 0x1805ca9b1: xor r9, rdi
    r9 = t69;

    // 0x1805ca9bb: add rsi, rax
    rsi = v4318;

    // 0x1805ca9be: mov rax, r9
    rax = v4542;

    // 0x1805ca9c1: sub rax, rsi
    rax = t70;

    // 0x1805ca9ce: add rcx, rax
    rcx = t71;

    // 0x1805ca9d1: mov eax, r14d
    rax = t72;

    // 0x1805ca9d4: and al, bl
    rax = t73;

    // 0x1805ca9d6: and al, r10b
    rax = t74;

    // 0x1805ca9d9: movzx eax, al
    rax = t75;

    // 0x1805ca9dc: and eax, r15d
    rax = t76;

    // 0x1805ca9e3: imul rcx, rax
    rcx = t77;

    // 0x1805ca9e7: mov r10, rcx
    r10 = v4628;

    // 0x1805ca9f4: mov rdi, r13
    rdi = v4095;

    // 0x1805ca9f7: xor rdi, rdx
    rdi = v4634;

    // 0x1805ca9fe: mov rcx, rdi
    rcx = v4645;

    // 0x1805caa05: mov rax, rdi
    rax = v4645;

    // 0x1805caa0f: add r10, rsi
    r10 = t78;

    // 0x1805caa23: mov rsi, r13
    rsi = v4095;

    // 0x1805caa26: xor rsi, rdx
    rsi = v4693;

    // 0x1805caa2d: mov rcx, rsi
    rcx = v4704;

    // 0x1805caa34: mov rdi, rsi
    rdi = v4704;

    // 0x1805caa4c: mov r8, qword ptr [rbp - 0x88]
    r8 = v2839;

    // 0x1805caa60: sub rdx, r10
    rdx = t79;

    // 0x1805caa71: mov r11, rdx
    r11 = v4789;

    // 0x1805caa90: mov r9, rcx
    r9 = v4829;

    // 0x1805caaa4: mov rsi, r13
    rsi = v4095;

    // 0x1805caaa7: xor rsi, rdx
    rsi = v4844;

    // 0x1805caaae: mov rcx, rsi
    rcx = v4855;

    // 0x1805caab5: mov rdi, rsi
    rdi = v4855;

    // 0x1805caadd: sete bl
    rbx = t80;

    // 0x1805caaed: mov rsi, r13
    rsi = v4095;

    // 0x1805caaf0: xor rsi, rdx
    rsi = v4928;

    // 0x1805caaf7: mov rcx, rsi
    rcx = v4939;

    // 0x1805caafe: mov rdi, rsi
    rdi = v4939;

    // 0x1805cab41: xor r13, rsi
    r13 = v5038;

    // 0x1805cab48: mov rcx, r13
    rcx = v5047;

    // 0x1805cab4f: mov rdx, r13
    rdx = v5047;

    // 0x1805cab6a: mov rax, rdx
    rax = v5087;

    // 0x1805cab6d: sub rax, r10
    rax = t81;

    // 0x1805cab77: sub rax, r11
    rax = v5107;

    // 0x1805cab7a: mov r15, r11
    r15 = v4793;

    // 0x1805cab8e: add r12, rax
    r12 = t82;

    // 0x1805cab9b: mov r11, qword ptr [rbp - 0x78]
    r11 = v3945;

    // 0x1805cab9f: mov rdi, r11
    rdi = v5159;

    // 0x1805caba2: xor rdi, rdx
    rdi = t83;

    // 0x1805caba5: imul rdi, rdx
    rdi = t84;

    // 0x1805caba9: mov rcx, rdi
    rcx = v5170;

    // 0x1805cabac: shr rcx, 0x3c
    rcx = t85;

    // 0x1805cabb0: mov rsi, rdi
    rsi = v5170;

    // 0x1805cabb3: shr rsi, 0x20
    rsi = t86;

    // 0x1805cabb7: shr rsi, cl
    rsi = t87;

    // 0x1805cabc4: mov rbx, r11
    rbx = v5159;

    // 0x1805cabc7: xor rbx, rax
    rbx = t88;

    // 0x1805cabca: imul rbx, rax
    rbx = t89;

    // 0x1805cabce: mov rcx, rbx
    rcx = v5210;

    // 0x1805cabd1: shr rcx, 0x3c
    rcx = t90;

    // 0x1805cabd5: mov r14, rbx
    r14 = v5210;

    // 0x1805cabd8: shr r14, 0x20
    r14 = t91;

    // 0x1805cabdc: shr r14, cl
    r14 = t92;

    // 0x1805cabdf: xor rsi, rdi
    rsi = t93;

    // 0x1805cabe2: imul rsi, rdx
    rsi = t94;

    // 0x1805cabe6: xor r14, rbx
    r14 = t95;

    // 0x1805cabe9: imul r14, rax
    r14 = t96;

    // 0x1805cabff: mov rax, qword ptr [rbp - 0x58]
    rax = v4286;

    // 0x1805cac05: mov r13, qword ptr [rbp - 0x70]
    r13 = v3655;

    // 0x1805cac10: add r8, r10
    r8 = v4674;

    // 0x1805cac1d: mov r9, r10
    r9 = v5308;

    // 0x1805cac20: sub r9, r8
    r9 = t97;

    // 0x1805cac2e: xor r14, rsi
    r14 = t98;

    // 0x1805cac3e: sete dl
    rdx = t99;

    // 0x1805cac4e: mov rbx, r11
    rbx = v5159;

    // 0x1805cac51: xor rbx, rax
    rbx = t100;

    // 0x1805cac54: imul rbx, rax
    rbx = t101;

    // 0x1805cac58: mov rcx, rbx
    rcx = v5371;

    // 0x1805cac5b: shr rcx, 0x3c
    rcx = t102;

    // 0x1805cac5f: mov r14, rbx
    r14 = v5371;

    // 0x1805cac62: shr r14, 0x20
    r14 = t103;

    // 0x1805cac66: shr r14, cl
    r14 = t104;

    // 0x1805cac69: xor r14, rbx
    r14 = t105;

    // 0x1805cac6c: imul r14, rax
    r14 = t106;

    // 0x1805cac70: xor r14, rsi
    r14 = t107;

    // 0x1805cac82: sete al
    rax = t108;

    // 0x1805cac96: mov r14, r11
    r14 = v5159;

    // 0x1805cac99: xor r14, rdi
    r14 = t109;

    // 0x1805cac9c: imul r14, rdi
    r14 = t110;

    // 0x1805caca0: mov rcx, r14
    rcx = v5459;

    // 0x1805caca3: shr rcx, 0x3c
    rcx = t111;

    // 0x1805caca7: mov rbx, r14
    rbx = v5459;

    // 0x1805cacaa: shr rbx, 0x20
    rbx = t112;

    // 0x1805cacae: shr rbx, cl
    rbx = t113;

    // 0x1805cacb1: xor rbx, r14
    rbx = t114;

    // 0x1805cacb4: imul rbx, rdi
    rbx = t115;

    // 0x1805cacb8: mov edi, edx
    rdi = t116;

    // 0x1805cacba: and dil, al
    rdi = t117;

    // 0x1805cacbd: and dil, r13b
    rdi = t118;

    // 0x1805cacc0: xor rbx, rsi
    rbx = t119;

    // 0x1805cacd3: sete r15b
    r15 = t120;

    // 0x1805cace5: xor r11, rbx
    r11 = t121;

    // 0x1805cace8: imul r11, rbx
    r11 = t122;

    // 0x1805cacec: mov rcx, r11
    rcx = v5558;

    // 0x1805cacef: shr rcx, 0x3c
    rcx = t123;

    // 0x1805cacf3: mov rax, r11
    rax = v5558;

    // 0x1805cacf6: shr rax, 0x20
    rax = t124;

    // 0x1805cacfa: shr rax, cl
    rax = t125;

    // 0x1805cacfd: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3319;

    // 0x1805cad08: mov r14, qword ptr [rbp - 0x28]
    r14 = v3871;

    // 0x1805cad10: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3852;

    // 0x1805cad14: mov r14, qword ptr [rbp - 0x38]
    r14 = v3886;

    // 0x1805cad1c: xor rax, r11
    rax = t126;

    // 0x1805cad1f: imul rax, rbx
    rax = t127;

    // 0x1805cad23: xor rax, rsi
    rax = t128;

    // 0x1805cad26: sub rax, qword ptr [rbp - 0xc8]
    rax = t129;

    // 0x1805cad2d: sub rax, qword ptr [rbp - 0xd0]
    rax = v5637;

    // 0x1805cad34: sub rax, r12
    rax = v5645;

    // 0x1805cad37: sub rax, r9
    rax = v5653;

    // 0x1805cad44: add rcx, rax
    rcx = t130;

    // 0x1805cad47: add r8, qword ptr [rbp - 0xc0]
    r8 = t131;

    // 0x1805cad4e: add r8, r9
    r8 = v5679;

    // 0x1805cad5b: add rax, r8
    rax = t132;

    // 0x1805cad69: mov r11, rdx
    r11 = v5707;

    // 0x1805cad70: add rax, rcx
    rax = v5697;

    // 0x1805cad73: mov r9, rax
    r9 = v5731;

    // 0x1805cad7a: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4904;

    // 0x1805cad88: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3274;

    // 0x1805cad8c: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3332;

    // 0x1805cad93: sub rsi, rdi
    rsi = t133;

    // 0x1805cad96: mov r12, qword ptr [rbp - 0x58]
    r12 = v4286;

    // 0x1805cadae: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3926;

    // 0x1805cadb2: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4265;

    // 0x1805cadb9: mov rcx, qword ptr [r8 + rcx]
    rcx = v5604;

    // 0x1805cadc8: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5320;

    // 0x1805cadd3: or rcx, r11
    rcx = v5848;

    // 0x1805cadda: mov rax, rsi
    rax = v5765;

    // 0x1805caddd: imul rax, rcx
    rax = v5868;

    // 0x1805cade1: add rax, rdi
    rax = t134;

    // 0x1805cade4: mov r15, qword ptr [rbp - 0x120]
    r15 = v2867;

    // 0x1805cae0c: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3371;

    // 0x1805cae13: xor rcx, r9
    rcx = t135;

    // 0x1805cae16: mov rax, qword ptr [rbp - 0x20]
    rax = v3319;

    // 0x1805cae1a: sub rax, rcx
    rax = t136;

    // 0x1805cae1d: mov r11, qword ptr [rbp - 0x90]
    r11 = v4290;

    // 0x1805cae24: imul rax, r11
    rax = v5936;

    // 0x1805cae28: add rax, rcx
    rax = t137;

    // 0x1805cae2b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3287;

    // 0x1805cae2f: sub rcx, rax
    rcx = t138;

    // 0x1805cae32: mov r8, rax
    r8 = v5950;

    // 0x1805cae35: mov rax, rcx
    rax = v5960;

    // 0x1805cae38: mov rdi, rcx
    rdi = v5960;

    // 0x1805cae3b: mov r14, qword ptr [rbp - 0x80]
    r14 = v4610;

    // 0x1805cae3f: imul rax, r14
    rax = t139;

    // 0x1805cae43: mov rbx, qword ptr [rbp - 0x98]
    rbx = v5263;

    // 0x1805cae4a: or rbx, qword ptr [rbp - 0xa8]
    rbx = v4776;

    // 0x1805cae73: xor r13, r9
    r13 = t140;

    // 0x1805cae7a: mov rcx, r13
    rcx = v6030;

    // 0x1805cae7d: sub rcx, r8
    rcx = t141;

    // 0x1805cae80: sub rcx, rax
    rcx = t142;

    // 0x1805cae87: mov rsi, qword ptr [rbp - 0x128]
    rsi = v2792;

    // 0x1805cae8e: sub rsi, r8
    rsi = t143;

    // 0x1805cae91: sub rsi, rax
    rsi = t144;

    // 0x1805cae94: add rax, rcx
    rax = v5976;

    // 0x1805cae97: sub rsi, rcx
    rsi = v6080;

    // 0x1805cae9a: lea rcx, [rax + r8]
    rcx = t145;

    // 0x1805cae9e: sub rdi, rax
    rdi = t146;

    // 0x1805caea5: add rcx, rsi
    rcx = v6104;

    // 0x1805caea8: sub rdi, rsi
    rdi = v6106;

    // 0x1805caeb0: add rdi, rcx
    rdi = v6118;

    // 0x1805caede: xor rcx, r9
    rcx = t147;

    // 0x1805caeeb: mov rsi, rax
    rsi = v6192;

    // 0x1805caef1: add rcx, rsi
    rcx = t148;

    // 0x1805caef4: imul rcx, r11
    rcx = v6204;

    // 0x1805caef8: add r8, rcx
    r8 = t149;

    // 0x1805caefb: mov r13, qword ptr [rbp - 0x138]
    r13 = v3300;

    // 0x1805caf02: sub r13, r8
    r13 = t150;

    // 0x1805caf05: add r13, rax
    r13 = t151;

    // 0x1805caf12: mov r9, qword ptr [rbp - 0x30]
    r9 = v5808;

    // 0x1805caf16: mov r12, r9
    r12 = v6244;

    // 0x1805caf23: imul r14, r13
    r14 = t152;

    // 0x1805caf27: mov rdi, r9
    rdi = v6244;

    // 0x1805caf34: sub rsi, rcx
    rsi = t153;

    // 0x1805caf3b: sub rsi, r14
    rsi = t154;

    // 0x1805caf3e: add rax, rsi
    rax = t155;

    // 0x1805caf41: add rax, rdi
    rax = t156;

    // 0x1805caf48: add rsi, r9
    rsi = t157;

    // 0x1805caf4b: sub r13, r14
    r13 = t158;

    // 0x1805caf4e: add r14, r8
    r14 = t159;

    // 0x1805caf51: sub rsi, rax
    rsi = v6336;

    // 0x1805caf54: sub r13, rax
    r13 = v6344;

    // 0x1805caf57: add r14, rax
    r14 = v6352;

    // 0x1805caf5e: sub r13, rsi
    r13 = v6368;

    // 0x1805caf61: add r14, rsi
    r14 = v6376;

    // 0x1805caf6e: add rax, r14
    rax = t160;

    // 0x1805caf71: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5707;

    // 0x1805caf79: add rax, r13
    rax = v6406;

    // 0x1805caf83: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3313;

    // 0x1805caf8a: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3945;

    // 0x1805caf8e: sub rcx, rdx
    rcx = t161;

    // 0x1805caf91: mov al, byte ptr [rbp - 6]
    rax = t162;

    // 0x1805caf98: or al, sil
    rax = t163;

    // 0x1805cafa1: or rax, rdi
    rax = v6464;

    // 0x1805cafa4: imul rax, rcx
    rax = v6443;

    // 0x1805cafa8: add rax, rdx
    rax = t164;

    // 0x1805cafbc: mov r9, qword ptr [rbp - 0x140]
    r9 = v3358;

    // 0x1805cafc3: sub r9, r12
    r9 = v6505;

    // 0x1805cafcb: mov r11, qword ptr [rbp - 0x148]
    r11 = v3345;

    // 0x1805cafd2: sbb r11, r8
    r11 = v6517;

    // 0x1805cafdb: mov edi, dword ptr [rbp - 0x5c]
    rdi = t165;

    // 0x1805cafde: and dil, byte ptr [rbp - 1]
    rdi = t166;

    // 0x1805cafe2: mov rax, qword ptr [rbp - 0x88]
    rax = v2839;

    // 0x1805cafed: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4286;

    // 0x1805caff3: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3655;

    // 0x1805caff7: and dil, dl
    rdi = t167;

    // 0x1805caffa: mov r13d, edi
    r13 = t168;

    // 0x1805cafff: mov cl, byte ptr [rbp - 3]
    rcx = t169;

    // 0x1805cb002: and cl, byte ptr [rbp - 4]
    rcx = t170;

    // 0x1805cb005: and cl, byte ptr [rbp - 5]
    rcx = t171;

    // 0x1805cb008: movzx edi, cl
    rdi = t172;

    // 0x1805cb00b: and edi, dword ptr [rbp - 0x14]
    rdi = t173;

    // 0x1805cb011: mov r14, qword ptr [rbp - 0x100]
    r14 = v4829;

    // 0x1805cb01f: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v5435;

    // 0x1805cb033: or rcx, rax
    rcx = v6559;

    // 0x1805cb036: or rcx, rdx
    rcx = v6578;

    // 0x1805cb039: or rcx, rdi
    rcx = v6606;

    // 0x1805cb03c: or rcx, r14
    rcx = v6665;

    // 0x1805cb03f: or rcx, rbx
    rcx = v6672;

    // 0x1805cb042: mov rdi, r11
    rdi = v6519;

    // 0x1805cb049: mov rax, rcx
    rax = v6679;

    // 0x1805cb04f: add rdx, rdi
    rdx = v6688;

    // 0x1805cb052: add rax, r12
    rax = v6503;

    // 0x1805cb066: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2933;

    // 0x1805cb07e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5850;

    // 0x1805cb082: imul rax, rdx
    rax = v6757;

    // 0x1805cb091: mov rax, qword ptr [rbp - 0xb0]
    rax = v3371;

    // 0x1805cb098: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6030;

    // 0x1805cb09c: sub rax, rsi
    rax = t174;

    // 0x1805cb09f: imul rax, rdx
    rax = v6794;

    // 0x1805cb0a3: add rax, rsi
    rax = t175;

    // 0x1805cb0b7: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3397;

    // 0x1805cb0be: sub rdx, rsi
    rdx = v6829;

    // 0x1805cb0c6: mov rax, qword ptr [rbp - 0x158]
    rax = v3384;

    // 0x1805cb0cd: sbb rax, rdi
    rax = v6841;

    // 0x1805cb0d4: mov r8, rax
    r8 = v6851;

    // 0x1805cb0d7: mov rax, rcx
    rax = v6679;

    // 0x1805cb0dd: add rdx, r8
    rdx = v6855;

    // 0x1805cb0e0: add rax, rsi
    rax = v6827;

    // 0x1805cb0f4: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3259;

    // 0x1805cb0fb: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4542;

    // 0x1805cb102: add rcx, rdx
    rcx = t176;

    // 0x1805cb10f: sub rax, rcx
    rax = t177;

    // 0x1805cb112: mov rsi, rcx
    rsi = v6914;

    // 0x1805cb11f: add rcx, rsi
    rcx = t178;

    // 0x1805cb122: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5263;

    // 0x1805cb12d: add rcx, rax
    rcx = v6936;

    // 0x1805cb16b: add rax, r10
    rax = v7010;

    // 0x1805cb16e: imul rax, qword ptr [rbp - 0x90]
    rax = v7012;

    // 0x1805cb186: imul rcx, qword ptr [rbp - 0x80]
    rcx = t179;

    // 0x1805cb18b: sub r10, rcx
    r10 = t180;

    // 0x1805cb198: add rdx, r10
    rdx = t181;

    // 0x1805cb1a3: sub r10, rdx
    r10 = v7046;

    // 0x1805cb1b0: add rsi, r10
    rsi = t182;

    // 0x1805cb1b7: sub r10, rsi
    r10 = v7068;

    // 0x1805cb1c4: add rdi, r10
    rdi = t183;

    // 0x1805cb1cc: sub r10, rdi
    r10 = v7090;

    // 0x1805cb1cf: mov r8, rdi
    r8 = v7108;

    // 0x1805cb1dc: add rdi, r10
    rdi = t184;

    // 0x1805cb1eb: add rax, rcx
    rax = t185;

    // 0x1805cb1ee: add rax, rdx
    rax = v7144;

    // 0x1805cb1f1: add rax, rsi
    rax = v7152;

    // 0x1805cb1f4: add rax, r8
    rax = v7160;

    // 0x1805cb1f7: add rax, rdi
    rax = v7168;

    // 0x1805cb204: add rcx, rax
    rcx = t186;

    // 0x1805cb207: add rcx, qword ptr [rbp - 0x38]
    rcx = t187;

    // 0x1805cb20b: mov r12, r15
    r12 = v5882;

    // 0x1805cb215: pop rbp
    rbp = v2057;

    // 0x18039bfc2: mov rsp, r12
    rsp = v7202;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5874;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6138;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6420;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6482;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6771;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6806;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180185c29: mov r15, rdx
    r15 = v7246;

    // 0x180185c2c: mov r8, rcx
    r8 = v7244;

    // 0x180185c2f: movabs r10, 0xf384325fc887ed70
    r10 = 0xf384325fc887ed70;

    // 0x180185c75: mov rax, r15
    rax = v7412;

    // 0x180185c78: imul rax, rdx
    rax = t188;

    // 0x180185c7c: mov rbp, rax
    rbp = v7432;

    // 0x180185c7f: shr rbp, 0x20
    rbp = t189;

    // 0x180185c83: mov rcx, rax
    rcx = v7432;

    // 0x180185c86: shr rcx, 0x3c
    rcx = t190;

    // 0x180185c8a: shr rbp, cl
    rbp = t191;

    // 0x180185ca1: xor rbp, rax
    rbp = t192;

    // 0x180185cae: imul rbp, rdx
    rbp = t193;

    // 0x180185cb2: xor rbp, r15
    rbp = t194;

    // 0x180185e2a: imul rax, rbp
    rax = t195;

    // 0x180185e2e: xor r14, r15
    r14 = t196;

    // 0x180185e31: xor r14, rax
    r14 = t197;

    // 0x180185e34: imul rsi, rbp
    rsi = t198;

    // 0x180185e38: xor rbx, r15
    rbx = t199;

    // 0x180185e3b: xor rbx, rsi
    rbx = t200;

    // 0x180185e3e: imul rdi, rbp
    rdi = t201;

    // 0x180185e42: xor rdi, r10
    rdi = t202;

    // 0x180185e45: imul r12, rbp
    r12 = t203;

    // 0x180185e50: neg r12
    r12 = t204;

    // 0x180185e53: mov r15, qword ptr [rax + r12]
    r15 = 0x0;

    // 0x180185e61: imul rax, rbp
    rax = t205;

    // 0x180185e6c: neg rax
    rax = t206;

    // 0x180185e6f: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185e7d: imul rax, rbp
    rax = t207;

    // 0x180185e88: neg rax
    rax = t208;

    // 0x180185e8b: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x180185e8f: imul r13, rbp
    r13 = t209;

    // 0x180185e9a: neg r13
    r13 = t210;

    // 0x180185e9d: mov rdx, qword ptr [rax + r13]
    rdx = 0x0;

    // 0x180185ea1: imul r9, rbp
    r9 = t211;

    // 0x180185eac: sub rax, r9
    rax = t212;

    // 0x180185eaf: mov r8, r14
    r8 = v7515;

    // 0x180185eb2: call rax
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t213;
    *(uint8_t*)0x7fff001fee4e = t214;
    *(uint8_t*)0x7fff001fee4d = t215;
    *(uint8_t*)0x7fff001fee4c = t216;
    *(uint8_t*)0x7fff001fee4b = t217;
    *(uint8_t*)0x7fff001fee4a = t218;
    *(uint8_t*)0x7fff001fee49 = t219;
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
    *(uint8_t*)0x7fff001fee7f = t220;
    *(uint8_t*)0x7fff001fee7e = t221;
    *(uint8_t*)0x7fff001fee7d = t222;
    *(uint8_t*)0x7fff001fee7c = t223;
    *(uint8_t*)0x7fff001fee7b = t224;
    *(uint8_t*)0x7fff001fee7a = t225;
    *(uint8_t*)0x7fff001fee79 = t226;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t227;
    *(uint8_t*)0x7fff001fee26 = t228;
    *(uint8_t*)0x7fff001fee25 = t229;
    *(uint8_t*)0x7fff001fee24 = t230;
    *(uint8_t*)0x7fff001fee23 = t231;
    *(uint8_t*)0x7fff001fee22 = t232;
    *(uint8_t*)0x7fff001fee21 = t233;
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
    *(uint8_t*)0x7fff001feebf = t234;
    *(uint8_t*)0x7fff001feebe = t235;
    *(uint8_t*)0x7fff001feebd = t236;
    *(uint8_t*)0x7fff001feebc = t237;
    *(uint8_t*)0x7fff001feebb = t238;
    *(uint8_t*)0x7fff001feeba = t239;
    *(uint8_t*)0x7fff001feeb9 = t240;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t241;
    *(uint8_t*)0x7fff001feec6 = t242;
    *(uint8_t*)0x7fff001feec5 = t243;
    *(uint8_t*)0x7fff001feec4 = t244;
    *(uint8_t*)0x7fff001feec3 = t245;
    *(uint8_t*)0x7fff001feec2 = t246;
    *(uint8_t*)0x7fff001feec1 = t247;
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
    *(uint8_t*)0x7fff001feee7 = t248;
    *(uint8_t*)0x7fff001feee6 = t249;
    *(uint8_t*)0x7fff001feee5 = t250;
    *(uint8_t*)0x7fff001feee4 = t251;
    *(uint8_t*)0x7fff001feee3 = t252;
    *(uint8_t*)0x7fff001feee2 = t253;
    *(uint8_t*)0x7fff001feee1 = t254;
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
    *(uint8_t*)0x7fff001feeff = t255;
    *(uint8_t*)0x7fff001feefe = t256;
    *(uint8_t*)0x7fff001feefd = t257;
    *(uint8_t*)0x7fff001feefc = t258;
    *(uint8_t*)0x7fff001feefb = t259;
    *(uint8_t*)0x7fff001feefa = t260;
    *(uint8_t*)0x7fff001feef9 = t261;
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
    *(uint8_t*)0x7fff001fef0f = t262;
    *(uint8_t*)0x7fff001fef0e = t263;
    *(uint8_t*)0x7fff001fef0d = t264;
    *(uint8_t*)0x7fff001fef0c = t265;
    *(uint8_t*)0x7fff001fef0b = t266;
    *(uint8_t*)0x7fff001fef0a = t267;
    *(uint8_t*)0x7fff001fef09 = t268;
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
    *(uint8_t*)0x7fff001fef37 = t269;
    *(uint8_t*)0x7fff001fef36 = t270;
    *(uint8_t*)0x7fff001fef35 = t271;
    *(uint8_t*)0x7fff001fef34 = t272;
    *(uint8_t*)0x7fff001fef33 = t273;
    *(uint8_t*)0x7fff001fef32 = t274;
    *(uint8_t*)0x7fff001fef31 = t275;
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
    *(uint8_t*)0x7fff001fef67 = t276;
    *(uint8_t*)0x7fff001fef66 = t277;
    *(uint8_t*)0x7fff001fef65 = t278;
    *(uint8_t*)0x7fff001fef64 = t279;
    *(uint8_t*)0x7fff001fef63 = t280;
    *(uint8_t*)0x7fff001fef62 = t281;
    *(uint8_t*)0x7fff001fef61 = t282;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t283;
    *(uint8_t*)0x7fff001fef7e = t284;
    *(uint8_t*)0x7fff001fef7d = t285;
    *(uint8_t*)0x7fff001fef7c = t286;
    *(uint8_t*)0x7fff001fef7b = t287;
    *(uint8_t*)0x7fff001fef7a = t288;
    *(uint8_t*)0x7fff001fef79 = t289;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t290;
    *(uint8_t*)0x7fff001fefbe = t291;
    *(uint8_t*)0x7fff001fefbd = t292;
    *(uint8_t*)0x7fff001fefbc = t293;
    *(uint8_t*)0x7fff001fefbb = t294;
    *(uint8_t*)0x7fff001fefba = t295;
    *(uint8_t*)0x7fff001fefb9 = t296;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039b3cf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18096ab65: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18096ab76: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805ca38e: push rbp
    *(uint8_t*)0x7fff001fee37 = t290;
    *(uint8_t*)0x7fff001fee36 = t291;
    *(uint8_t*)0x7fff001fee35 = t292;
    *(uint8_t*)0x7fff001fee34 = t293;
    *(uint8_t*)0x7fff001fee33 = t294;
    *(uint8_t*)0x7fff001fee32 = t295;
    *(uint8_t*)0x7fff001fee31 = t296;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805ca3bd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf3962f437ee707e7;

    // 0x1805ca3d0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf3962f437ee707e8;

    // 0x1805ca3e6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x144bb44920216a70;

    // 0x1805ca3ed: mov dword ptr [rbp - 0x14], esi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint32_t*)0x7fff001fee1c = 0x1;

    // 0x1805ca405: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x144bb44920216a6f;

    // 0x1805ca40b: mov byte ptr [rbp - 7], bl
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x1805ca489: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2933;

    // 0x1805ca4c8: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2839;

    // 0x1805ca51a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1f0b52f02f97dd41;

    // 0x1805ca527: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3205;

    // 0x1805ca53c: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2867;

    // 0x1805ca547: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x7f;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xb6;
    *(uint64_t*)0x7fff001fecd0 = v3240;

    // 0x1805ca552: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xa1;
    *(uint8_t*)0x7fff001fed76 = 0x6b;
    *(uint8_t*)0x7fff001fed75 = 0xc9;
    *(uint8_t*)0x7fff001fed74 = 0x73;
    *(uint8_t*)0x7fff001fed73 = 0x24;
    *(uint8_t*)0x7fff001fed72 = 0x4b;
    *(uint8_t*)0x7fff001fed71 = 0xde;
    *(uint64_t*)0x7fff001fed70 = v3259;

    // 0x1805ca561: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t297;
    *(uint8_t*)0x7fff001fedf6 = t298;
    *(uint8_t*)0x7fff001fedf5 = t299;
    *(uint8_t*)0x7fff001fedf4 = t300;
    *(uint8_t*)0x7fff001fedf3 = t301;
    *(uint8_t*)0x7fff001fedf2 = t302;
    *(uint8_t*)0x7fff001fedf1 = t303;
    *(uint64_t*)0x7fff001fedf0 = v3274;

    // 0x1805ca569: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t304;
    *(uint8_t*)0x7fff001fedee = t305;
    *(uint8_t*)0x7fff001feded = t306;
    *(uint8_t*)0x7fff001fedec = t307;
    *(uint8_t*)0x7fff001fedeb = t308;
    *(uint8_t*)0x7fff001fedea = t309;
    *(uint8_t*)0x7fff001fede9 = t310;
    *(uint64_t*)0x7fff001fede8 = v3287;

    // 0x1805ca574: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t311;
    *(uint8_t*)0x7fff001fecfe = t312;
    *(uint8_t*)0x7fff001fecfd = t313;
    *(uint8_t*)0x7fff001fecfc = t314;
    *(uint8_t*)0x7fff001fecfb = t315;
    *(uint8_t*)0x7fff001fecfa = t316;
    *(uint8_t*)0x7fff001fecf9 = t317;
    *(uint64_t*)0x7fff001fecf8 = v3300;

    // 0x1805ca597: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t318;
    *(uint8_t*)0x7fff001fee16 = t319;
    *(uint8_t*)0x7fff001fee15 = t320;
    *(uint8_t*)0x7fff001fee14 = t321;
    *(uint8_t*)0x7fff001fee13 = t322;
    *(uint8_t*)0x7fff001fee12 = t323;
    *(uint8_t*)0x7fff001fee11 = t324;
    *(uint64_t*)0x7fff001fee10 = v3319;

    // 0x1805ca5a2: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t325;
    *(uint8_t*)0x7fff001fed1e = t326;
    *(uint8_t*)0x7fff001fed1d = t327;
    *(uint8_t*)0x7fff001fed1c = t328;
    *(uint8_t*)0x7fff001fed1b = t329;
    *(uint8_t*)0x7fff001fed1a = t330;
    *(uint8_t*)0x7fff001fed19 = t331;
    *(uint64_t*)0x7fff001fed18 = v3332;

    // 0x1805ca5b0: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3345;

    // 0x1805ca5be: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3358;

    // 0x1805ca5cc: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t332;
    *(uint8_t*)0x7fff001fed86 = t333;
    *(uint8_t*)0x7fff001fed85 = t334;
    *(uint8_t*)0x7fff001fed84 = t335;
    *(uint8_t*)0x7fff001fed83 = t336;
    *(uint8_t*)0x7fff001fed82 = t337;
    *(uint8_t*)0x7fff001fed81 = t338;
    *(uint64_t*)0x7fff001fed80 = v3371;

    // 0x1805ca5da: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3384;

    // 0x1805ca5e8: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3397;

    // 0x1805ca5ef: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t339;
    *(uint8_t*)0x7fff001fed0e = t340;
    *(uint8_t*)0x7fff001fed0d = t341;
    *(uint8_t*)0x7fff001fed0c = t342;
    *(uint8_t*)0x7fff001fed0b = t343;
    *(uint8_t*)0x7fff001fed0a = t344;
    *(uint8_t*)0x7fff001fed09 = t345;
    *(uint64_t*)0x7fff001fed08 = v2792;

    // 0x1805ca674: movdqu xmmword ptr [r10 + rax], xmm1
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint8_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint128_t*)0x7fff001ff070 = 0x0;

    // 0x1805ca6ab: movdqu xmmword ptr [rdi + rax], xmm0
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint8_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint128_t*)0x7fff001ff060 = 0x0;

    // 0x1805ca6ba: cmp r14, rax
    *(bytes<0>*)<sym> = 0xcc31a292eb332497;

    // 0x1805ca6bd: setb byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x1805ca6ce: cmp r14, rax
    *(bytes<0>*)<sym> = 0xcc31a292eb332498;

    // 0x1805ca6fc: mov qword ptr [r8 + r13], rbx
    *(uint8_t*)0x7fff001fecc7 = t346;
    *(uint8_t*)0x7fff001fecc6 = t347;
    *(uint8_t*)0x7fff001fecc5 = t348;
    *(uint8_t*)0x7fff001fecc4 = t349;
    *(uint8_t*)0x7fff001fecc3 = t350;
    *(uint8_t*)0x7fff001fecc2 = t351;
    *(uint8_t*)0x7fff001fecc1 = t352;
    *(uint64_t*)0x7fff001fecc0 = v3313;

    // 0x1805ca707: mov qword ptr [rdi + r13], rbx
    *(uint8_t*)0x7fff001fecc7 = t346;
    *(uint8_t*)0x7fff001fecc6 = t347;
    *(uint8_t*)0x7fff001fecc5 = t348;
    *(uint8_t*)0x7fff001fecc4 = t349;
    *(uint8_t*)0x7fff001fecc3 = t350;
    *(uint8_t*)0x7fff001fecc2 = t351;
    *(uint8_t*)0x7fff001fecc1 = t352;
    *(uint64_t*)0x7fff001fecc0 = v3313;

    // 0x1805ca70b: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = t346;
    *(uint8_t*)0x7fff001fed06 = t347;
    *(uint8_t*)0x7fff001fed05 = t348;
    *(uint8_t*)0x7fff001fed04 = t349;
    *(uint8_t*)0x7fff001fed03 = t350;
    *(uint8_t*)0x7fff001fed02 = t351;
    *(uint8_t*)0x7fff001fed01 = t352;
    *(uint64_t*)0x7fff001fed00 = v3313;

    // 0x1805ca733: mov qword ptr [rax + r13], rbx
    *(uint8_t*)0x7fff001fecc7 = t346;
    *(uint8_t*)0x7fff001fecc6 = t347;
    *(uint8_t*)0x7fff001fecc5 = t348;
    *(uint8_t*)0x7fff001fecc4 = t349;
    *(uint8_t*)0x7fff001fecc3 = t350;
    *(uint8_t*)0x7fff001fecc2 = t351;
    *(uint8_t*)0x7fff001fecc1 = t352;
    *(uint64_t*)0x7fff001fecc0 = v3313;

    // 0x1805ca78e: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3852;

    // 0x1805ca796: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3871;

    // 0x1805ca79e: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3886;

    // 0x1805ca7a5: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3655;

    // 0x1805ca7b3: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3926;

    // 0x1805ca7bb: lea eax, [rcx + 8]
    *(bytes<0>*)<sym> = t353;

    // 0x1805ca7be: and eax, 0x3fffffff
    *(bytes<0>*)<sym> = t354;

    // 0x1805ca7c9: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t355;
    *(uint8_t*)0x7fff001fedbe = t356;
    *(uint8_t*)0x7fff001fedbd = t357;
    *(uint8_t*)0x7fff001fedbc = t358;
    *(uint8_t*)0x7fff001fedbb = t359;
    *(uint8_t*)0x7fff001fedba = t360;
    *(uint8_t*)0x7fff001fedb9 = t361;
    *(uint64_t*)0x7fff001fedb8 = v3945;

    // 0x1805ca7d3: cmp eax, 8
    *(bytes<0>*)<sym> = t362;

    // 0x1805ca7d9: add edi, ecx
    *(bytes<0>*)<sym> = t363;

    // 0x1805ca7ec: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t364;

    // 0x1805ca807: movzx eax, cl
    *(bytes<0>*)<sym> = t365;
    *(bytes<0>*)<sym> = t366;

    // 0x1805ca8b6: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4265;

    // 0x1805ca8d2: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4290;

    // 0x1805ca8f7: cmp r8, rcx
    *(bytes<0>*)<sym> = t367;

    // 0x1805ca8fd: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = t368;
    *(uint8_t*)0x7fff001fee2b = t368;

    // 0x1805ca939: cmp r10, rcx
    *(bytes<0>*)<sym> = t369;

    // 0x1805ca940: mov byte ptr [rbp - 4], r14b
    *(uint8_t*)0x7fff001fee2c = t370;
    *(uint8_t*)0x7fff001fee2c = t370;

    // 0x1805ca97d: cmp r10, rcx
    *(bytes<0>*)<sym> = t371;

    // 0x1805ca984: mov byte ptr [rbp - 3], r10b
    *(uint8_t*)0x7fff001fee2d = t372;
    *(uint8_t*)0x7fff001fee2d = t372;

    // 0x1805ca9b4: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t373;
    *(uint8_t*)0x7fff001fed26 = t374;
    *(uint8_t*)0x7fff001fed25 = t375;
    *(uint8_t*)0x7fff001fed24 = t376;
    *(uint8_t*)0x7fff001fed23 = t377;
    *(uint8_t*)0x7fff001fed22 = t378;
    *(uint8_t*)0x7fff001fed21 = t379;
    *(uint64_t*)0x7fff001fed20 = v4542;

    // 0x1805ca9d1: mov eax, r14d
    *(bytes<0>*)<sym> = t380;

    // 0x1805ca9d9: movzx eax, al
    *(bytes<0>*)<sym> = t381;
    *(bytes<0>*)<sym> = t382;

    // 0x1805ca9dc: and eax, r15d
    *(bytes<0>*)<sym> = t383;

    // 0x1805ca9df: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t384;
    *(uint8_t*)0x7fff001fedb6 = t385;
    *(uint8_t*)0x7fff001fedb5 = t386;
    *(uint8_t*)0x7fff001fedb4 = t387;
    *(uint8_t*)0x7fff001fedb3 = t388;
    *(uint8_t*)0x7fff001fedb2 = t389;
    *(uint8_t*)0x7fff001fedb1 = t390;
    *(uint64_t*)0x7fff001fedb0 = v4610;

    // 0x1805caa45: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0xa3;
    *(uint8_t*)0x7fff001fedde = 0xd5;
    *(uint8_t*)0x7fff001feddd = 0x2f;
    *(uint8_t*)0x7fff001feddc = 0x9;
    *(uint8_t*)0x7fff001feddb = 0xf0;
    *(uint8_t*)0x7fff001fedda = 0xae;
    *(uint8_t*)0x7fff001fedd9 = 0x4e;
    *(uint64_t*)0x7fff001fedd8 = v4286;

    // 0x1805caa66: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4776;

    // 0x1805caa86: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x9f;
    *(uint8_t*)0x7fff001fed4e = 0x63;
    *(uint8_t*)0x7fff001fed4d = 0xdd;
    *(uint8_t*)0x7fff001fed4c = 0xe5;
    *(uint8_t*)0x7fff001fed4b = 0xf4;
    *(uint8_t*)0x7fff001fed4a = 0x90;
    *(uint8_t*)0x7fff001fed49 = 0x27;
    *(uint64_t*)0x7fff001fed48 = v4811;

    // 0x1805caa93: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4829;

    // 0x1805caad6: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x15;
    *(uint8_t*)0x7fff001fed56 = 0x14;
    *(uint8_t*)0x7fff001fed55 = 0x2b;
    *(uint8_t*)0x7fff001fed54 = 0x94;
    *(uint8_t*)0x7fff001fed53 = 0x23;
    *(uint8_t*)0x7fff001fed52 = 0x6d;
    *(uint8_t*)0x7fff001fed51 = 0x5d;
    *(uint64_t*)0x7fff001fed50 = v4904;

    // 0x1805caae0: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1805cab27: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x7f;
    *(uint8_t*)0x7fff001fed5e = 0x8d;
    *(uint8_t*)0x7fff001fed5d = 0x48;
    *(uint8_t*)0x7fff001fed5c = 0x81;
    *(uint8_t*)0x7fff001fed5b = 0xa8;
    *(uint8_t*)0x7fff001fed5a = 0x7f;
    *(uint8_t*)0x7fff001fed59 = 0xe6;
    *(uint64_t*)0x7fff001fed58 = v5009;

    // 0x1805cab34: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1805cab63: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x3f;
    *(uint8_t*)0x7fff001fed2e = 0x1f;
    *(uint8_t*)0x7fff001fed2d = 0xe5;
    *(uint8_t*)0x7fff001fed2c = 0xe8;
    *(uint8_t*)0x7fff001fed2b = 0x1d;
    *(uint8_t*)0x7fff001fed2a = 0xbf;
    *(uint8_t*)0x7fff001fed29 = 0x6;
    *(uint64_t*)0x7fff001fed28 = v5087;

    // 0x1805cab70: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t391;
    *(uint8_t*)0x7fff001fed6e = t392;
    *(uint8_t*)0x7fff001fed6d = t393;
    *(uint8_t*)0x7fff001fed6c = t394;
    *(uint8_t*)0x7fff001fed6b = t395;
    *(uint8_t*)0x7fff001fed6a = t396;
    *(uint8_t*)0x7fff001fed69 = t397;
    *(uint64_t*)0x7fff001fed68 = v4674;

    // 0x1805cab7d: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4793;

    // 0x1805cabf4: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5263;

    // 0x1805cac26: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5320;

    // 0x1805cac3b: cmp r14, rcx
    *(bytes<0>*)<sym> = t398;

    // 0x1805cac41: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = t399;
    *(uint8_t*)0x7fff001fee2f = t399;

    // 0x1805cac7f: cmp r14, rcx
    *(bytes<0>*)<sym> = t400;

    // 0x1805cac85: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5435;

    // 0x1805cacb8: mov edi, edx
    *(bytes<0>*)<sym> = t401;

    // 0x1805cacd0: cmp rbx, rcx
    *(bytes<0>*)<sym> = t402;

    // 0x1805cacd7: mov dword ptr [rbp - 0x5c], r15d
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = t403;
    *(uint32_t*)0x7fff001fedd4 = t404;

    // 0x1805cad0c: mov qword ptr [r14 + r13], rcx
    *(uint8_t*)0x7fff001fecc7 = t405;
    *(uint8_t*)0x7fff001fecc6 = t406;
    *(uint8_t*)0x7fff001fecc5 = t407;
    *(uint8_t*)0x7fff001fecc4 = t408;
    *(uint8_t*)0x7fff001fecc3 = t409;
    *(uint8_t*)0x7fff001fecc2 = t410;
    *(uint8_t*)0x7fff001fecc1 = t411;
    *(uint64_t*)0x7fff001fecc0 = v5587;

    // 0x1805cad18: mov qword ptr [r14 + r13], rcx
    *(uint8_t*)0x7fff001fecc7 = 0xad;
    *(uint8_t*)0x7fff001fecc6 = 0x90;
    *(uint8_t*)0x7fff001fecc5 = 0x2;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0xaa;
    *(uint8_t*)0x7fff001fecc2 = 0x8b;
    *(uint8_t*)0x7fff001fecc1 = 0x1c;
    *(uint64_t*)0x7fff001fecc0 = v5604;

    // 0x1805cad6c: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5707;

    // 0x1805cad76: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t412;
    *(uint8_t*)0x7fff001fedfe = t413;
    *(uint8_t*)0x7fff001fedfd = t414;
    *(uint8_t*)0x7fff001fedfc = t415;
    *(uint8_t*)0x7fff001fedfb = t416;
    *(uint8_t*)0x7fff001fedfa = t417;
    *(uint8_t*)0x7fff001fedf9 = t418;
    *(uint64_t*)0x7fff001fedf8 = v5731;

    // 0x1805cadbd: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xad;
    *(uint8_t*)0x7fff001fee06 = 0x90;
    *(uint8_t*)0x7fff001fee05 = 0x2;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint8_t*)0x7fff001fee03 = 0xaa;
    *(uint8_t*)0x7fff001fee02 = 0x8b;
    *(uint8_t*)0x7fff001fee01 = 0x1c;
    *(uint64_t*)0x7fff001fee00 = v5808;

    // 0x1805cadd6: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5850;

    // 0x1805cadeb: mov qword ptr [r15], r9
    *(uint8_t*)0x7fff001fee47 = t419;
    *(uint8_t*)0x7fff001fee46 = t420;
    *(uint8_t*)0x7fff001fee45 = t421;
    *(uint8_t*)0x7fff001fee44 = t422;
    *(uint8_t*)0x7fff001fee43 = t423;
    *(uint8_t*)0x7fff001fee42 = t424;
    *(uint8_t*)0x7fff001fee41 = t425;
    *(uint64_t*)0x7fff001fee40 = v5739;

    // 0x1805cadee: mov qword ptr [r15 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t426;
    *(uint8_t*)0x7fff001fee7e = t427;
    *(uint8_t*)0x7fff001fee7d = t428;
    *(uint8_t*)0x7fff001fee7c = t429;
    *(uint8_t*)0x7fff001fee7b = t430;
    *(uint8_t*)0x7fff001fee7a = t431;
    *(uint8_t*)0x7fff001fee79 = t432;
    *(uint64_t*)0x7fff001fee78 = v5874;

    // 0x1805cae5e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x5d;
    *(uint8_t*)0x7fff001fedf6 = 0x7c;
    *(uint8_t*)0x7fff001fedf5 = 0xe5;
    *(uint8_t*)0x7fff001fedf4 = 0x10;
    *(uint8_t*)0x7fff001fedf3 = 0x24;
    *(uint8_t*)0x7fff001fedf2 = 0xb9;
    *(uint8_t*)0x7fff001fedf1 = 0x80;
    *(uint64_t*)0x7fff001fedf0 = v5991;

    // 0x1805cae6f: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x25;
    *(uint8_t*)0x7fff001fedee = 0xd3;
    *(uint8_t*)0x7fff001feded = 0x50;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x49;
    *(uint8_t*)0x7fff001fedea = 0x28;
    *(uint8_t*)0x7fff001fede9 = 0x16;
    *(uint64_t*)0x7fff001fede8 = v6011;

    // 0x1805cae76: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t433;
    *(uint8_t*)0x7fff001fee16 = t434;
    *(uint8_t*)0x7fff001fee15 = t435;
    *(uint8_t*)0x7fff001fee14 = t436;
    *(uint8_t*)0x7fff001fee13 = t437;
    *(uint8_t*)0x7fff001fee12 = t438;
    *(uint8_t*)0x7fff001fee11 = t439;
    *(uint64_t*)0x7fff001fee10 = v6030;

    // 0x1805caeb3: mov qword ptr [r15 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t440;
    *(uint8_t*)0x7fff001feebe = t441;
    *(uint8_t*)0x7fff001feebd = t442;
    *(uint8_t*)0x7fff001feebc = t443;
    *(uint8_t*)0x7fff001feebb = t444;
    *(uint8_t*)0x7fff001feeba = t445;
    *(uint8_t*)0x7fff001feeb9 = t446;
    *(uint64_t*)0x7fff001feeb8 = v6138;

    // 0x1805caf2e: cmp rax, r12
    *(bytes<0>*)<sym> = 0x48;

    // 0x1805caf7c: mov qword ptr [r15 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t447;
    *(uint8_t*)0x7fff001feec6 = t448;
    *(uint8_t*)0x7fff001feec5 = t449;
    *(uint8_t*)0x7fff001feec4 = t450;
    *(uint8_t*)0x7fff001feec3 = t451;
    *(uint8_t*)0x7fff001feec2 = t452;
    *(uint8_t*)0x7fff001feec1 = t453;
    *(uint64_t*)0x7fff001feec0 = v6420;

    // 0x1805cafab: mov qword ptr [r15 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t454;
    *(uint8_t*)0x7fff001feee6 = t455;
    *(uint8_t*)0x7fff001feee5 = t456;
    *(uint8_t*)0x7fff001feee4 = t457;
    *(uint8_t*)0x7fff001feee3 = t458;
    *(uint8_t*)0x7fff001feee2 = t459;
    *(uint8_t*)0x7fff001feee1 = t460;
    *(uint64_t*)0x7fff001feee0 = v6482;

    // 0x1805cafdb: mov edi, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = t404;

    // 0x1805caffa: mov r13d, edi
    *(bytes<0>*)<sym> = t461;

    // 0x1805cb008: movzx edi, cl
    *(bytes<0>*)<sym> = t462;
    *(bytes<0>*)<sym> = t463;

    // 0x1805cb00b: and edi, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t464;

    // 0x1805cb058: mov qword ptr [r15 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v6707;

    // 0x1805cb05f: mov qword ptr [r15 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v6715;

    // 0x1805cb08a: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6771;

    // 0x1805cb0a6: mov qword ptr [r15 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t465;
    *(uint8_t*)0x7fff001fefbe = t466;
    *(uint8_t*)0x7fff001fefbd = t467;
    *(uint8_t*)0x7fff001fefbc = t468;
    *(uint8_t*)0x7fff001fefbb = t469;
    *(uint8_t*)0x7fff001fefba = t470;
    *(uint8_t*)0x7fff001fefb9 = t471;
    *(uint64_t*)0x7fff001fefb8 = v6806;

    // 0x1805cb0e6: mov qword ptr [r15 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v6872;

    // 0x1805cb0ed: mov qword ptr [r15 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v6880;

    // 0x1805cb130: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t472;
    *(uint8_t*)0x7fff001fefde = t473;
    *(uint8_t*)0x7fff001fefdd = t474;
    *(uint8_t*)0x7fff001fefdc = t475;
    *(uint8_t*)0x7fff001fefdb = t476;
    *(uint8_t*)0x7fff001fefda = t477;
    *(uint8_t*)0x7fff001fefd9 = t478;
    *(uint64_t*)0x7fff001fefd8 = v6950;

    // 0x1805cb14b: mov qword ptr [r15 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6979;

    // 0x18039bfc5: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xbf;
    *(uint64_t*)0x7fff001fee38 = 0x18039bfca;

    // 0x18039bfd2: call 0x180185c19
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xbf;
    *(uint64_t*)0x7fff001feff8 = 0x18039bfd7;

    // 0x180185c19: push r15
    *(uint8_t*)0x7fff001feff7 = t479;
    *(uint8_t*)0x7fff001feff6 = t480;
    *(uint8_t*)0x7fff001feff5 = t481;
    *(uint8_t*)0x7fff001feff4 = t482;
    *(uint8_t*)0x7fff001feff3 = t483;
    *(uint8_t*)0x7fff001feff2 = t484;
    *(uint8_t*)0x7fff001feff1 = t485;
    *(uint64_t*)0x7fff001feff0 = v7252;

    // 0x180185c1b: push r14
    *(uint8_t*)0x7fff001fefef = t486;
    *(uint8_t*)0x7fff001fefee = t487;
    *(uint8_t*)0x7fff001fefed = t488;
    *(uint8_t*)0x7fff001fefec = t489;
    *(uint8_t*)0x7fff001fefeb = t490;
    *(uint8_t*)0x7fff001fefea = t491;
    *(uint8_t*)0x7fff001fefe9 = t492;
    *(uint64_t*)0x7fff001fefe8 = v7256;

    // 0x180185c1d: push r13
    *(uint8_t*)0x7fff001fefe7 = t493;
    *(uint8_t*)0x7fff001fefe6 = t494;
    *(uint8_t*)0x7fff001fefe5 = t495;
    *(uint8_t*)0x7fff001fefe4 = t496;
    *(uint8_t*)0x7fff001fefe3 = t497;
    *(uint8_t*)0x7fff001fefe2 = t498;
    *(uint8_t*)0x7fff001fefe1 = t499;
    *(uint64_t*)0x7fff001fefe0 = v7276;

    // 0x180185c1f: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7266;

    // 0x180185c21: push rsi
    *(uint8_t*)0x7fff001fefd7 = t500;
    *(uint8_t*)0x7fff001fefd6 = t501;
    *(uint8_t*)0x7fff001fefd5 = t502;
    *(uint8_t*)0x7fff001fefd4 = t503;
    *(uint8_t*)0x7fff001fefd3 = t504;
    *(uint8_t*)0x7fff001fefd2 = t505;
    *(uint8_t*)0x7fff001fefd1 = t506;
    *(uint64_t*)0x7fff001fefd0 = v7272;

    // 0x180185c22: push rdi
    *(uint8_t*)0x7fff001fefcf = t507;
    *(uint8_t*)0x7fff001fefce = t508;
    *(uint8_t*)0x7fff001fefcd = t509;
    *(uint8_t*)0x7fff001fefcc = t510;
    *(uint8_t*)0x7fff001fefcb = t511;
    *(uint8_t*)0x7fff001fefca = t512;
    *(uint8_t*)0x7fff001fefc9 = t513;
    *(uint64_t*)0x7fff001fefc8 = v7230;

    // 0x180185c23: push rbp
    *(uint8_t*)0x7fff001fefc7 = t514;
    *(uint8_t*)0x7fff001fefc6 = t515;
    *(uint8_t*)0x7fff001fefc5 = t516;
    *(uint8_t*)0x7fff001fefc4 = t517;
    *(uint8_t*)0x7fff001fefc3 = t518;
    *(uint8_t*)0x7fff001fefc2 = t519;
    *(uint8_t*)0x7fff001fefc1 = t520;
    *(uint64_t*)0x7fff001fefc0 = v7286;

    // 0x180185c24: push rbx
    *(uint8_t*)0x7fff001fefbf = t521;
    *(uint8_t*)0x7fff001fefbe = t522;
    *(uint8_t*)0x7fff001fefbd = t523;
    *(uint8_t*)0x7fff001fefbc = t524;
    *(uint8_t*)0x7fff001fefbb = t525;
    *(uint8_t*)0x7fff001fefba = t526;
    *(uint8_t*)0x7fff001fefb9 = t527;
    *(uint64_t*)0x7fff001fefb8 = v7264;

    // 0x180185cb5: test r8, r8
    *(bytes<0>*)<sym> = v7414;

    // 0x180185cb8: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef9f = t528;
    *(uint8_t*)0x7fff001fef9e = t529;
    *(uint8_t*)0x7fff001fef9d = t530;
    *(uint8_t*)0x7fff001fef9c = t531;
    *(uint8_t*)0x7fff001fef9b = t532;
    *(uint8_t*)0x7fff001fef9a = t533;
    *(uint8_t*)0x7fff001fef99 = t534;
    *(uint64_t*)0x7fff001fef98 = v7414;

    // 0x180185eb2: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x18;
    *(uint8_t*)0x7fff001fef69 = 0x5e;
    *(uint64_t*)0x7fff001fef68 = 0x180185eb4;

    // 0xe3bee1d917f3c015: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t535;
    *(uint8_t*)0xe3bee1d917f3c015 = t535;

    // 0xe3bee1d917f3c017: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t536;
    *(uint8_t*)0xe3bee1d917f3c015 = t536;

    // 0xe3bee1d917f3c019: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t537;
    *(uint8_t*)0xe3bee1d917f3c015 = t537;

    // 0xe3bee1d917f3c01b: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t538;
    *(uint8_t*)0xe3bee1d917f3c015 = t538;

    // 0xe3bee1d917f3c01d: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t539;
    *(uint8_t*)0xe3bee1d917f3c015 = t539;

    // 0xe3bee1d917f3c01f: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t540;
    *(uint8_t*)0xe3bee1d917f3c015 = t540;

    // 0xe3bee1d917f3c021: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t541;
    *(uint8_t*)0xe3bee1d917f3c015 = t541;

    // 0xe3bee1d917f3c023: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t542;
    *(uint8_t*)0xe3bee1d917f3c015 = t542;

    // 0xe3bee1d917f3c025: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t543;
    *(uint8_t*)0xe3bee1d917f3c015 = t543;

    // 0xe3bee1d917f3c027: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t544;
    *(uint8_t*)0xe3bee1d917f3c015 = t544;

    // 0xe3bee1d917f3c029: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t545;
    *(uint8_t*)0xe3bee1d917f3c015 = t545;

    // 0xe3bee1d917f3c02b: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t546;
    *(uint8_t*)0xe3bee1d917f3c015 = t546;

    // 0xe3bee1d917f3c02d: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t547;
    *(uint8_t*)0xe3bee1d917f3c015 = t547;

    // 0xe3bee1d917f3c02f: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t548;
    *(uint8_t*)0xe3bee1d917f3c015 = t548;

    // 0xe3bee1d917f3c031: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t549;
    *(uint8_t*)0xe3bee1d917f3c015 = t549;

    // 0xe3bee1d917f3c033: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t550;
    *(uint8_t*)0xe3bee1d917f3c015 = t550;

    // 0xe3bee1d917f3c035: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t551;
    *(uint8_t*)0xe3bee1d917f3c015 = t551;

    // 0xe3bee1d917f3c037: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t552;
    *(uint8_t*)0xe3bee1d917f3c015 = t552;

    // 0xe3bee1d917f3c039: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t553;
    *(uint8_t*)0xe3bee1d917f3c015 = t553;

    // 0xe3bee1d917f3c03b: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t554;
    *(uint8_t*)0xe3bee1d917f3c015 = t554;

    // 0xe3bee1d917f3c03d: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t555;
    *(uint8_t*)0xe3bee1d917f3c015 = t555;

    // 0xe3bee1d917f3c03f: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t556;
    *(uint8_t*)0xe3bee1d917f3c015 = t556;

    // 0xe3bee1d917f3c041: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t557;
    *(uint8_t*)0xe3bee1d917f3c015 = t557;

    // 0xe3bee1d917f3c043: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t558;
    *(uint8_t*)0xe3bee1d917f3c015 = t558;

    // 0xe3bee1d917f3c045: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t559;
    *(uint8_t*)0xe3bee1d917f3c015 = t559;

    // 0xe3bee1d917f3c047: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t560;
    *(uint8_t*)0xe3bee1d917f3c015 = t560;

    // 0xe3bee1d917f3c049: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t561;
    *(uint8_t*)0xe3bee1d917f3c015 = t561;

    // 0xe3bee1d917f3c04b: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t562;
    *(uint8_t*)0xe3bee1d917f3c015 = t562;

    // 0xe3bee1d917f3c04d: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t563;
    *(uint8_t*)0xe3bee1d917f3c015 = t563;

    // 0xe3bee1d917f3c04f: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t564;
    *(uint8_t*)0xe3bee1d917f3c015 = t564;

    // 0xe3bee1d917f3c051: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t565;
    *(uint8_t*)0xe3bee1d917f3c015 = t565;

    // 0xe3bee1d917f3c053: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t566;
    *(uint8_t*)0xe3bee1d917f3c015 = t566;

    // 0xe3bee1d917f3c055: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t567;
    *(uint8_t*)0xe3bee1d917f3c015 = t567;

    // 0xe3bee1d917f3c057: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t568;
    *(uint8_t*)0xe3bee1d917f3c015 = t568;

    // 0xe3bee1d917f3c059: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t569;
    *(uint8_t*)0xe3bee1d917f3c015 = t569;

    // 0xe3bee1d917f3c05b: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t570;
    *(uint8_t*)0xe3bee1d917f3c015 = t570;

    // 0xe3bee1d917f3c05d: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t571;
    *(uint8_t*)0xe3bee1d917f3c015 = t571;

    // 0xe3bee1d917f3c05f: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t572;
    *(uint8_t*)0xe3bee1d917f3c015 = t572;

    // 0xe3bee1d917f3c061: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t573;
    *(uint8_t*)0xe3bee1d917f3c015 = t573;

    // 0xe3bee1d917f3c063: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t574;
    *(uint8_t*)0xe3bee1d917f3c015 = t574;

    // 0xe3bee1d917f3c065: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t575;
    *(uint8_t*)0xe3bee1d917f3c015 = t575;

    // 0xe3bee1d917f3c067: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t576;
    *(uint8_t*)0xe3bee1d917f3c015 = t576;

    // 0xe3bee1d917f3c069: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t577;
    *(uint8_t*)0xe3bee1d917f3c015 = t577;
```
