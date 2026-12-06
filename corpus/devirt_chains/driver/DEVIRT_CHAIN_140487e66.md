# Devirtualized pseudocode — chain driver_140487e66

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140487e66` |
| seed | `0xb6e3cd47144ebab8` |
| insns_emulated | `3590` |
| expected_insns | `1020` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfe35733f51df8517` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 963 |
| raw mem_writes | 6186 |
| stmts after lifting | 2217 |
| constant-only writes before fold | 998 |
| constant-only writes after fold  | 998 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 483 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0xfe35733f51df717f
   rcx = 0x14032be80
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xfe35733f51df8519
```

## CSE common sub-expressions

```
    t1 = (v2889 + v2055)
    t2 = (v4079 ^ v4075)
    t3 = (v4081 * v4075)
    t4 = (v4092 >> 0x3c)
    t5 = (v4101 >> 0x20)
    t6 = (v4103 >> (zext<64>(extract<7:0>(v4094)) & 0x3f))
    t7 = (v4110 ^ v4088)
    t8 = (v4128 ^ v4126)
    t9 = (v4132 * v4126)
   t10 = (v4143 >> 0x3c)
   t11 = (v4152 >> 0x20)
   t12 = (v4154 >> (zext<64>(extract<7:0>(v4145)) & 0x3f))
   t13 = (v4124 * v4075)
   t14 = (v4161 ^ v4139)
   t15 = (v4172 * v4126)
   t16 = (v4185 ^ v4183)
   t17 = (v4187 * v4183)
   t18 = (v4198 >> 0x3c)
   t19 = (v4207 >> 0x20)
   t20 = (v4209 >> (zext<64>(extract<7:0>(v4200)) & 0x3f))
   t21 = (v4216 ^ v4194)
   t22 = (v4223 * v4183)
   t23 = (v4230 ^ v4179)
   t24 = (v4241 ^ v4234)
   t25 = (v4252 ^ v4250)
   t26 = (v4254 * v4250)
   t27 = (v4265 >> 0x3c)
   t28 = (v4274 >> 0x20)
   t29 = (v4276 >> (zext<64>(extract<7:0>(v4267)) & 0x3f))
   t30 = (v4283 ^ v4261)
   t31 = (v4290 * v4250)
   t32 = (v4297 ^ v4179)
   t33 = (v4308 ^ v4301)
   t34 = (v4168 ^ v4179)
   t35 = (v4335 + v4317)
   t36 = (v4310 | v4243)
   t37 = concat(0x0, ((v4357 == 1) ? 0x1 : 0x0))
   t38 = (v4363 ^ v4361)
   t39 = (v4365 * v4361)
   t40 = (v4376 >> 0x3c)
   t41 = (v4385 >> 0x20)
   t42 = (v4387 >> (zext<64>(extract<7:0>(v4378)) & 0x3f))
   t43 = (v4394 ^ v4372)
   t44 = (v4401 * v4361)
   t45 = (v4408 ^ v4179)
   t46 = concat(0x0, ((v4427 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4433)
   t48 = (v4456 ^ v4454)
   t49 = (v4458 * v4454)
   t50 = (v4469 >> 0x3c)
   t51 = (v4478 >> 0x20)
   t52 = (v4480 >> (zext<64>(extract<7:0>(v4471)) & 0x3f))
   t53 = (v4487 ^ v4465)
   t54 = (v4503 ^ v4501)
   t55 = (v4505 * v4501)
   t56 = (v4516 >> 0x3c)
   t57 = (v4525 >> 0x20)
   t58 = (v4527 >> (zext<64>(extract<7:0>(v4518)) & 0x3f))
   t59 = (v4494 * v4454)
   t60 = (v4534 ^ v4512)
   t61 = (v4545 * v4501)
   t62 = (v4541 ^ v4552)
   t63 = (v4565 ^ v4563)
   t64 = (v4567 * v4563)
   t65 = (v4578 >> 0x3c)
   t66 = (v4587 >> 0x20)
   t67 = (v4589 >> (zext<64>(extract<7:0>(v4580)) & 0x3f))
   t68 = (v4603 ^ v4556)
   t69 = (v4596 ^ v4574)
   t70 = (v4612 * v4563)
   t71 = (v4619 ^ v4552)
   t72 = (v4630 ^ v4623)
   t73 = (v4632 | v4605)
   t74 = (v4648 ^ v4646)
   t75 = (v4650 * v4646)
   t76 = (v4661 >> 0x3c)
   t77 = (v4670 >> 0x20)
   t78 = (v4672 >> (zext<64>(extract<7:0>(v4663)) & 0x3f))
   t79 = (v4679 ^ v4657)
   t80 = (v4686 * v4646)
   t81 = (v4693 ^ v4552)
   t82 = (v4704 ^ v4697)
   t83 = (v4337 * v4441)
   t84 = (v4739 - v4713)
   t85 = (v4706 | v4639)
   t86 = concat(0x0, ((v4758 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v4764)
   t88 = (v4787 ^ v4785)
   t89 = (v4789 * v4785)
   t90 = (v4800 >> 0x3c)
   t91 = (v4809 >> 0x20)
   t92 = (v4811 >> (zext<64>(extract<7:0>(v4802)) & 0x3f))
   t93 = (v4818 ^ v4796)
   t94 = (v4825 * v4785)
   t95 = (v4832 ^ v4552)
   t96 = (v4749 + v4713)
   t97 = (v4836 - v4843)
   t98 = (v4859 + v4851)
   t99 = (v4861 * v4772)
  t100 = (v4869 + v4843)
  t101 = (v4883 ^ v4881)
  t102 = (v4885 * v4881)
  t103 = (v4896 >> 0x3c)
  t104 = (v4905 >> 0x20)
  t105 = (v4907 >> (zext<64>(extract<7:0>(v4898)) & 0x3f))
  t106 = (v4923 ^ v4921)
  t107 = (v4925 * v4921)
  t108 = (v4936 >> 0x3c)
  t109 = (v4945 >> 0x20)
  t110 = (v4947 >> (zext<64>(extract<7:0>(v4938)) & 0x3f))
  t111 = (v4914 ^ v4892)
  t112 = (v4961 * v4881)
  t113 = (v4954 ^ v4932)
  t114 = (v4972 * v4921)
  t115 = (v4979 ^ v4968)
  t116 = (v4990 ^ v4983)
  t117 = (v5001 ^ v4999)
  t118 = (v5003 * v4999)
  t119 = (v5014 >> 0x3c)
  t120 = (v5023 >> 0x20)
  t121 = (v5025 >> (zext<64>(extract<7:0>(v5016)) & 0x3f))
  t122 = (v5032 ^ v5010)
  t123 = (v5039 * v4999)
  t124 = (v5046 ^ v4968)
  t125 = (v5057 ^ v5050)
  t126 = (v5068 ^ v5066)
  t127 = (v5070 * v5066)
  t128 = (v5081 >> 0x3c)
  t129 = (v5090 >> 0x20)
  t130 = (v5092 >> (zext<64>(extract<7:0>(v5083)) & 0x3f))
  t131 = (v5059 | v4992)
  t132 = (v5099 ^ v5077)
  t133 = (v5113 * v5066)
  t134 = (v5120 ^ v4968)
  t135 = (v5131 ^ v5124)
  t136 = (v5149 - v4873)
  t137 = (v5133 | v5106)
  t138 = concat(0x0, ((v5181 == 1) ? 0x1 : 0x0))
  t139 = (v5196 ^ v5194)
  t140 = (v5198 * v5194)
  t141 = (v5209 >> 0x3c)
  t142 = (v5218 >> 0x20)
  t143 = (v5220 >> (zext<64>(extract<7:0>(v5211)) & 0x3f))
  t144 = (v5227 ^ v5205)
  t145 = (v5234 * v5194)
  t146 = (v5241 ^ v4968)
  t147 = (v5263 - v4873)
  t148 = (v5281 + v5273)
  t149 = (v5293 * v3129)
  t150 = (v5301 ^ v5299)
  t151 = (v5303 * v5299)
  t152 = (v5314 >> 0x3c)
  t153 = (v5323 >> 0x20)
  t154 = (v5325 >> (zext<64>(extract<7:0>(v5316)) & 0x3f))
  t155 = (v5332 ^ v5310)
  t156 = (v5348 ^ v5346)
  t157 = (v5350 * v5346)
  t158 = (v5361 >> 0x3c)
  t159 = (v5370 >> 0x20)
  t160 = (v5372 >> (zext<64>(extract<7:0>(v5363)) & 0x3f))
  t161 = (v5339 * v5299)
  t162 = (v5379 ^ v5357)
  t163 = (v5390 * v5346)
  t164 = (v5397 ^ v5386)
  t165 = (v5410 ^ v5408)
  t166 = (v5412 * v5408)
  t167 = (v5423 >> 0x3c)
  t168 = (v5432 >> 0x20)
  t169 = (v5434 >> (zext<64>(extract<7:0>(v5425)) & 0x3f))
  t170 = (v5448 ^ v5401)
  t171 = (v5441 ^ v5419)
  t172 = (v5457 * v5408)
  t173 = (v5464 ^ v5386)
  t174 = (v5475 ^ v5468)
  t175 = (v5520 - v5512)
  t176 = (v5477 | v5450)
  t177 = concat(0x5599a5, ((v5552 == 1) ? 0x1 : 0x0))
  t178 = (v5565 ^ v5563)
  t179 = (v5567 * v5563)
  t180 = (v5578 >> 0x3c)
  t181 = (v5587 >> 0x20)
  t182 = (v5589 >> (zext<64>(extract<7:0>(v5580)) & 0x3f))
  t183 = (v5596 ^ v5574)
  t184 = (v5603 * v5563)
  t185 = (v5610 ^ v5386)
  t186 = concat(0x0, ((v5629 == 1) ? 0x1 : 0x0))
  t187 = (v5295 ^ v5646)
  t188 = (v5648 * v5646)
  t189 = (v5659 >> 0x3c)
  t190 = (v5668 >> 0x20)
  t191 = (v5670 >> (zext<64>(extract<7:0>(v5661)) & 0x3f))
  t192 = (v5677 ^ v5655)
  t193 = (v5684 * v5646)
  t194 = (v5691 ^ v5386)
  t195 = (v5713 - v4873)
  t196 = (v5747 + v5739)
  t197 = (v5512 + v3023)
  t198 = (v5773 + v5765)
  t199 = (v5828 - v5830)
  t200 = (v5832 + v5821)
  t201 = (v5848 + v5840)
  t202 = (v5858 | v4721)
  t203 = (v5850 * v5860)
  t204 = (v5830 + v5878)
  t205 = (v5890 - v5882)
  t206 = -(v5882)
  t207 = -(v5930)
  t208 = zext<?>(v6045)
  t209 = zext<?>(v6050)
  t210 = zext<?>(v6058)
  t211 = zext<?>(v6067)
  t212 = zext<?>(v6074)
  t213 = (v6083 >> 0x1a)
  t214 = (v6092 >> 0x1a)
  t215 = zext<?>(v6101)
  t216 = zext<?>(v6111)
  t217 = zext<?>(v6114)
  t218 = zext<?>(v6122)
  t219 = zext<?>(v6130)
  t220 = (v6138 >> 0x1b)
  t221 = (v6147 >> 0x1b)
  t222 = zext<?>(v6156)
  t223 = zext<?>(v6159)
  t224 = concat(0x0, (((~(v6176) & ~(v6180)) == 1) ? 0x1 : 0x0))
  t225 = concat(0x0, (((~(v6193) & ~(v6197)) == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v6201)
  t227 = zext<?>(v6212)
  t228 = zext<?>(v6221)
  t229 = (v6222 << 0x1b)
  t230 = (v6131 | v6232)
  t231 = (v6070 >> 0x35)
  t232 = (v6255 >> 0x35)
  t233 = zext<?>(v6264)
  t234 = zext<?>(v6272)
  t235 = zext<?>(v6280)
  t236 = (v6288 >> 0x36)
  t237 = (v6297 >> 0x36)
  t238 = concat(0x0, (((~(v6315) & ~(v6319)) == 1) ? 0x1 : 0x0))
  t239 = zext<?>(v6323)
  t240 = concat(0x0, ((v6344 == 1) ? 0x1 : 0x0))
  t241 = zext<?>(v6348)
  t242 = zext<?>(v6356)
  t243 = concat(0x0, (((~(v6373) & ~(v6377)) == 1) ? 0x1 : 0x0))
  t244 = zext<?>(v6381)
  t245 = zext<?>(v6390)
  t246 = concat(0x0, ((v6411 == 1) ? 0x1 : 0x0))
  t247 = zext<?>(v6415)
  t248 = zext<?>(v6423)
  t249 = zext<?>(v6431)
  t250 = zext<?>(v6440)
  t251 = zext<?>(v6449)
  t252 = zext<?>(v6458)
  t253 = (v6459 << 0x36)
  t254 = (v6239 & v6474)
  t255 = (v6476 | v6467)
  t256 = (v6503 ^ v3103)
  t257 = (v6518 * v6511)
  t258 = (v6524 * v6511)
  t259 = (v6526 + v3062)
  t260 = (v6547 | v5860)
  t261 = (v6530 * v6570)
  t262 = (v6588 + v6520)
  t263 = (v6638 - v6483)
  t264 = (v6648 + v6483)
  t265 = (v6048 - v6483)
  t266 = (v6679 + v6483)
  t267 = zext<?>(v6708)
  t268 = zext<?>(v6716)
  t269 = zext<?>(v6729)
  t270 = zext<?>(v6732)
  t271 = zext<?>(v6740)
  t272 = (v6764 >> 0x1b)
  t273 = zext<?>(v6773)
  t274 = zext<?>(v6776)
  t275 = zext<?>(v6784)
  t276 = zext<?>(v6787)
  t277 = concat(0x0, (((~(v6821) & ~(v6825)) == 1) ? 0x1 : 0x0))
  t278 = zext<?>(v6839)
  t279 = zext<?>(v6855)
  t280 = zext<?>(v6864)
  t281 = (v6856 << 0x1b)
  t282 = (v6706 >> 0x36)
  t283 = zext<?>(v6913)
  t284 = concat(0x0, (((~(v7002) & ~(v7006)) == 1) ? 0x1 : 0x0))
  t285 = zext<?>(v7075)
  t286 = zext<?>(v7084)
  t287 = concat(0x0, ((v7105 == 1) ? 0x1 : 0x0))
  t288 = zext<?>(v7109)
  t289 = zext<?>(v7117)
  t290 = zext<?>(v7125)
  t291 = zext<?>(v7136)
  t292 = zext<?>(v7153)
  t293 = (v6879 & v7162)
  t294 = (v7154 << 0x36)
  t295 = (v7164 | v7171)
  t296 = (v7185 - v7178)
  t297 = (v7195 + v7178)
  t298 = (v7281 * v5860)
  t299 = (v7295 - v7293)
  t300 = (v7305 + v7297)
  t301 = (v7317 * v7228)
  t302 = (v7325 + v7321)
  t303 = (v7321 - v7335)
  t304 = (v7358 + v7350)
  t305 = (v7360 * v4765)
  t306 = (v7389 * v7319)
  t307 = (v7397 + v7387)
  t308 = (v7409 - v7401)
  t309 = (v7350 - v7372)
  t310 = (v7450 + v7442)
  t311 = (v7474 + v7466)
  t312 = (v7495 - v7289)
  t313 = -(v7515)
  t314 = (v7515 * v7546)
  t315 = (v7568 - v7293)
  t316 = (v7586 + v7578)
  t317 = (v7602 - v7560)
  t318 = (v7628 + v7620)
  t319 = (v7644 + v7652)
  t320 = -(v7289)
  t321 = (v7744 + v2893)
  t322 = (v7746 * v7772)
  t323 = (v7764 + v7774)
  t324 = (v7806 - v7799)
  t325 = (v7816 + v7808)
  t326 = (v7818 * v7772)
  t327 = (v7832 + v7826)
  t328 = (v7878 + v7560)
  t329 = (v7907 + v3023)
  t330 = (v7927 + v7925)
  t331 = (v7956 * v7958)
  t332 = (v7960 + v7756)
  t333 = (v7964 + v7335)
  t334 = (v7972 + v7368)
  t335 = (v8020 + v8012)
  t336 = (v8022 + v5798)
  t337 = extract<63:56>(v2048)
  t338 = extract<55:48>(v2048)
  t339 = extract<47:40>(v2048)
  t340 = extract<39:32>(v2048)
  t341 = extract<31:24>(v2048)
  t342 = extract<23:16>(v2048)
  t343 = extract<15:8>(v2048)
  t344 = extract<63:56>(v2050)
  t345 = extract<55:48>(v2050)
  t346 = extract<47:40>(v2050)
  t347 = extract<39:32>(v2050)
  t348 = extract<31:24>(v2050)
  t349 = extract<23:16>(v2050)
  t350 = extract<15:8>(v2050)
  t351 = extract<63:56>(v2054)
  t352 = extract<55:48>(v2054)
  t353 = extract<47:40>(v2054)
  t354 = extract<39:32>(v2054)
  t355 = extract<31:24>(v2054)
  t356 = extract<23:16>(v2054)
  t357 = extract<15:8>(v2054)
  t358 = extract<63:56>(v2058)
  t359 = extract<55:48>(v2058)
  t360 = extract<47:40>(v2058)
  t361 = extract<39:32>(v2058)
  t362 = extract<31:24>(v2058)
  t363 = extract<23:16>(v2058)
  t364 = extract<15:8>(v2058)
  t365 = extract<63:56>(v2056)
  t366 = extract<55:48>(v2056)
  t367 = extract<47:40>(v2056)
  t368 = extract<39:32>(v2056)
  t369 = extract<31:24>(v2056)
  t370 = extract<23:16>(v2056)
  t371 = extract<15:8>(v2056)
  t372 = extract<63:56>(v2051)
  t373 = extract<55:48>(v2051)
  t374 = extract<47:40>(v2051)
  t375 = extract<39:32>(v2051)
  t376 = extract<31:24>(v2051)
  t377 = extract<23:16>(v2051)
  t378 = extract<15:8>(v2051)
  t379 = extract<63:56>(v2053)
  t380 = extract<55:48>(v2053)
  t381 = extract<47:40>(v2053)
  t382 = extract<39:32>(v2053)
  t383 = extract<31:24>(v2053)
  t384 = extract<23:16>(v2053)
  t385 = extract<15:8>(v2053)
  t386 = extract<63:56>(v2055)
  t387 = extract<55:48>(v2055)
  t388 = extract<47:40>(v2055)
  t389 = extract<39:32>(v2055)
  t390 = extract<31:24>(v2055)
  t391 = extract<23:16>(v2055)
  t392 = extract<15:8>(v2055)
  t393 = extract<63:56>(v2057)
  t394 = extract<55:48>(v2057)
  t395 = extract<47:40>(v2057)
  t396 = extract<39:32>(v2057)
  t397 = extract<31:24>(v2057)
  t398 = extract<23:16>(v2057)
  t399 = extract<15:8>(v2057)
  t400 = extract<63:56>(v2403)
  t401 = extract<55:48>(v2403)
  t402 = extract<47:40>(v2403)
  t403 = extract<39:32>(v2403)
  t404 = extract<31:24>(v2403)
  t405 = extract<23:16>(v2403)
  t406 = extract<15:8>(v2403)
  t407 = extract<63:56>(v2059)
  t408 = extract<55:48>(v2059)
  t409 = extract<47:40>(v2059)
  t410 = extract<39:32>(v2059)
  t411 = extract<31:24>(v2059)
  t412 = extract<23:16>(v2059)
  t413 = extract<15:8>(v2059)
  t414 = extract<63:56>(v2049)
  t415 = extract<55:48>(v2049)
  t416 = extract<47:40>(v2049)
  t417 = extract<39:32>(v2049)
  t418 = extract<31:24>(v2049)
  t419 = extract<23:16>(v2049)
  t420 = extract<15:8>(v2049)
  t421 = extract<63:56>(v2893)
  t422 = extract<55:48>(v2893)
  t423 = extract<47:40>(v2893)
  t424 = extract<39:32>(v2893)
  t425 = extract<31:24>(v2893)
  t426 = extract<23:16>(v2893)
  t427 = extract<15:8>(v2893)
  t428 = extract<63:56>(v3036)
  t429 = extract<55:48>(v3036)
  t430 = extract<47:40>(v3036)
  t431 = extract<39:32>(v3036)
  t432 = extract<31:24>(v3036)
  t433 = extract<23:16>(v3036)
  t434 = extract<15:8>(v3036)
  t435 = extract<63:56>(v3049)
  t436 = extract<55:48>(v3049)
  t437 = extract<47:40>(v3049)
  t438 = extract<39:32>(v3049)
  t439 = extract<31:24>(v3049)
  t440 = extract<23:16>(v3049)
  t441 = extract<15:8>(v3049)
  t442 = extract<63:56>(v3062)
  t443 = extract<55:48>(v3062)
  t444 = extract<47:40>(v3062)
  t445 = extract<39:32>(v3062)
  t446 = extract<31:24>(v3062)
  t447 = extract<23:16>(v3062)
  t448 = extract<15:8>(v3062)
  t449 = extract<63:56>(v3075)
  t450 = extract<55:48>(v3075)
  t451 = extract<47:40>(v3075)
  t452 = extract<39:32>(v3075)
  t453 = extract<31:24>(v3075)
  t454 = extract<23:16>(v3075)
  t455 = extract<15:8>(v3075)
  t456 = extract<63:56>(v3088)
  t457 = extract<55:48>(v3088)
  t458 = extract<47:40>(v3088)
  t459 = extract<39:32>(v3088)
  t460 = extract<31:24>(v3088)
  t461 = extract<23:16>(v3088)
  t462 = extract<15:8>(v3088)
  t463 = extract<63:56>(v3103)
  t464 = extract<55:48>(v3103)
  t465 = extract<47:40>(v3103)
  t466 = extract<39:32>(v3103)
  t467 = extract<31:24>(v3103)
  t468 = extract<23:16>(v3103)
  t469 = extract<15:8>(v3103)
  t470 = extract<63:56>(v3116)
  t471 = extract<55:48>(v3116)
  t472 = extract<47:40>(v3116)
  t473 = extract<39:32>(v3116)
  t474 = extract<31:24>(v3116)
  t475 = extract<23:16>(v3116)
  t476 = extract<15:8>(v3116)
  t477 = extract<63:56>(v3129)
  t478 = extract<55:48>(v3129)
  t479 = extract<47:40>(v3129)
  t480 = extract<39:32>(v3129)
  t481 = extract<31:24>(v3129)
  t482 = extract<23:16>(v3129)
  t483 = extract<15:8>(v3129)
  t484 = extract<63:56>(v4317)
  t485 = extract<55:48>(v4317)
  t486 = extract<47:40>(v4317)
  t487 = extract<39:32>(v4317)
  t488 = extract<31:24>(v4317)
  t489 = extract<23:16>(v4317)
  t490 = extract<15:8>(v4317)
  t491 = (v4412 - v4419)
  t492 = (extract<31:0>(v4431) & extract<31:0>(v4359))
  t493 = extract<63:56>(v4434)
  t494 = extract<55:48>(v4434)
  t495 = extract<47:40>(v4434)
  t496 = extract<39:32>(v4434)
  t497 = extract<31:24>(v4433)
  t498 = extract<23:16>(v4433)
  t499 = extract<15:8>(v4433)
  t500 = (extract<31:0>(v4762) & 0x1)
  t501 = extract<63:56>(v4765)
  t502 = extract<55:48>(v4765)
  t503 = extract<47:40>(v4765)
  t504 = extract<39:32>(v4765)
  t505 = extract<31:24>(v4764)
  t506 = extract<23:16>(v4764)
  t507 = extract<15:8>(v4764)
  t508 = extract<63:56>(v5245)
  t509 = extract<55:48>(v5245)
  t510 = extract<47:40>(v5245)
  t511 = extract<39:32>(v5245)
  t512 = extract<31:24>(v5245)
  t513 = extract<23:16>(v5245)
  t514 = extract<15:8>(v5245)
  t515 = (v5614 - v5621)
  t516 = extract<63:56>(v5695)
  t517 = extract<55:48>(v5695)
  t518 = extract<47:40>(v5695)
  t519 = extract<39:32>(v5695)
  t520 = extract<31:24>(v5695)
  t521 = extract<23:16>(v5695)
  t522 = extract<15:8>(v5695)
  t523 = extract<63:56>(v5798)
  t524 = extract<55:48>(v5798)
  t525 = extract<47:40>(v5798)
  t526 = extract<39:32>(v5798)
  t527 = extract<31:24>(v5798)
  t528 = extract<23:16>(v5798)
  t529 = extract<15:8>(v5798)
  t530 = extract<63:56>(v5860)
  t531 = extract<55:48>(v5860)
  t532 = extract<47:40>(v5860)
  t533 = extract<39:32>(v5860)
  t534 = extract<31:24>(v5860)
  t535 = extract<23:16>(v5860)
  t536 = extract<15:8>(v5860)
  t537 = extract<63:56>(v6024)
  t538 = extract<55:48>(v6024)
  t539 = extract<47:40>(v6024)
  t540 = extract<39:32>(v6024)
  t541 = extract<31:24>(v6024)
  t542 = extract<23:16>(v6024)
  t543 = extract<15:8>(v6024)
  t544 = extract<31:0>(v6043)
  t545 = (v6045 & extract<31:0>(v6048))
  t546 = (v6050 + v6050)
  t547 = extract<31:0>((v6043 + v6048))
  t548 = (v6067 - v6058)
  t549 = (extract<31:0>(v6085) & extract<31:0>(v6094))
  t550 = extract<31:0>(v6048)
  t551 = (v6111 & 0x7ffffff)
  t552 = (v6067 & 0x7ffffff)
  t553 = (v6074 & 0x7ffffff)
  t554 = extract<31:0>((v6140 + v6149))
  t555 = (extract<31:0>(v6149) & 0x7ffffff)
  t556 = (v6114 - v6122)
  t557 = (v6130 - v6122)
  t558 = (v6156 + extract<31:0>(v6182))
  t559 = (v6201 - v6101)
  t560 = (v6212 - extract<31:0>(v6199))
  t561 = (extract<31:0>(v6248) & extract<31:0>(v6257))
  t562 = (v6201 & 0x7ffffff)
  t563 = (v6221 & 0x7ffffff)
  t564 = (v6159 - v6272)
  t565 = (extract<31:0>(v6140) + extract<31:0>(v6182))
  t566 = (v6323 & 0x7ffffff)
  t567 = (extract<31:0>(v6346) & extract<31:0>(v6182))
  t568 = (v6348 | extract<31:0>(v6321))
  t569 = (v6280 - v6272)
  t570 = (v6101 + extract<31:0>(v6199))
  t571 = -(v6381)
  t572 = (v6390 & 0x7ffffff)
  t573 = (extract<31:0>(v6413) & extract<31:0>(v6199))
  t574 = (v6415 | extract<31:0>(v6379))
  t575 = (v6423 + v6264)
  t576 = (extract<31:0>(v6299) + extract<31:0>(v6290))
  t577 = (v6440 + v6356)
  t578 = (v6449 - v6431)
  t579 = extract<63:56>(v6570)
  t580 = extract<55:48>(v6570)
  t581 = extract<47:40>(v6570)
  t582 = extract<39:32>(v6570)
  t583 = extract<31:24>(v6570)
  t584 = extract<23:16>(v6570)
  t585 = extract<15:8>(v6570)
  t586 = extract<63:56>(v6652)
  t587 = extract<55:48>(v6652)
  t588 = extract<47:40>(v6652)
  t589 = extract<39:32>(v6652)
  t590 = extract<31:24>(v6652)
  t591 = extract<23:16>(v6652)
  t592 = extract<15:8>(v6652)
  t593 = extract<63:56>(v6683)
  t594 = extract<55:48>(v6683)
  t595 = extract<47:40>(v6683)
  t596 = extract<39:32>(v6683)
  t597 = extract<31:24>(v6683)
  t598 = extract<23:16>(v6683)
  t599 = extract<15:8>(v6683)
  t600 = extract<31:0>(v6706)
  t601 = (v6729 & 0x7ffffff)
  t602 = (v6716 & 0x7ffffff)
  t603 = extract<31:0>(v6766)
  t604 = (v6773 & 0x7ffffff)
  t605 = -(v6740)
  t606 = (v6784 & 0x7ffffff)
  t607 = -(extract<31:0>(v6827))
  t608 = (0x7ffffff & v6855)
  t609 = extract<31:0>(v6904)
  t610 = (v6864 - v6839)
  t611 = extract<63:56>(v7010)
  t612 = extract<55:48>(v7010)
  t613 = extract<47:40>(v7010)
  t614 = extract<39:32>(v7010)
  t615 = extract<31:24>(v7010)
  t616 = extract<23:16>(v7010)
  t617 = extract<15:8>(v7010)
  t618 = extract<63:56>(v7023)
  t619 = extract<55:48>(v7023)
  t620 = extract<47:40>(v7023)
  t621 = extract<39:32>(v7023)
  t622 = extract<31:24>(v7023)
  t623 = extract<23:16>(v7023)
  t624 = extract<15:8>(v7023)
  t625 = extract<63:56>(v7036)
  t626 = extract<55:48>(v7036)
  t627 = extract<47:40>(v7036)
  t628 = extract<39:32>(v7036)
  t629 = extract<31:24>(v7036)
  t630 = extract<23:16>(v7036)
  t631 = extract<15:8>(v7036)
  t632 = extract<63:56>(v6592)
  t633 = extract<55:48>(v6592)
  t634 = extract<47:40>(v6592)
  t635 = extract<39:32>(v6592)
  t636 = extract<31:24>(v6592)
  t637 = extract<23:16>(v6592)
  t638 = extract<15:8>(v6592)
  t639 = extract<63:56>(v7060)
  t640 = extract<55:48>(v7060)
  t641 = extract<47:40>(v7060)
  t642 = extract<39:32>(v7060)
  t643 = extract<31:24>(v7060)
  t644 = extract<23:16>(v7060)
  t645 = extract<15:8>(v7060)
  t646 = (v6787 + extract<31:0>(v6827))
  t647 = -(v7075)
  t648 = (v7084 & 0x7ffffff)
  t649 = (extract<31:0>(v7107) & extract<31:0>(v6827))
  t650 = (v7109 | extract<31:0>(v7073))
  t651 = (v7117 + v6913)
  t652 = (v7136 - v7125)
  t653 = extract<63:56>(v7199)
  t654 = extract<55:48>(v7199)
  t655 = extract<47:40>(v7199)
  t656 = extract<39:32>(v7199)
  t657 = extract<31:24>(v7199)
  t658 = extract<23:16>(v7199)
  t659 = extract<15:8>(v7199)
  t660 = extract<63:56>(v7335)
  t661 = extract<55:48>(v7335)
  t662 = extract<47:40>(v7335)
  t663 = extract<39:32>(v7335)
  t664 = extract<31:24>(v7335)
  t665 = extract<23:16>(v7335)
  t666 = extract<15:8>(v7335)
  t667 = extract<63:56>(v7368)
  t668 = extract<55:48>(v7368)
  t669 = extract<47:40>(v7368)
  t670 = extract<39:32>(v7368)
  t671 = extract<31:24>(v7368)
  t672 = extract<23:16>(v7368)
  t673 = extract<15:8>(v7368)
  t674 = extract<63:56>(v7533)
  t675 = extract<55:48>(v7533)
  t676 = extract<47:40>(v7533)
  t677 = extract<39:32>(v7533)
  t678 = extract<31:24>(v7533)
  t679 = extract<23:16>(v7533)
  t680 = extract<15:8>(v7533)
  t681 = extract<63:56>(v7723)
  t682 = extract<55:48>(v7723)
  t683 = extract<47:40>(v7723)
  t684 = extract<39:32>(v7723)
  t685 = extract<31:24>(v7723)
  t686 = extract<23:16>(v7723)
  t687 = extract<15:8>(v7723)
  t688 = extract<63:56>(v7778)
  t689 = extract<55:48>(v7778)
  t690 = extract<47:40>(v7778)
  t691 = extract<39:32>(v7778)
  t692 = extract<31:24>(v7778)
  t693 = extract<23:16>(v7778)
  t694 = extract<15:8>(v7778)
  t695 = extract<63:56>(v7840)
  t696 = extract<55:48>(v7840)
  t697 = extract<47:40>(v7840)
  t698 = extract<39:32>(v7840)
  t699 = extract<31:24>(v7840)
  t700 = extract<23:16>(v7840)
  t701 = extract<15:8>(v7840)
  t702 = extract<63:56>(v7859)
  t703 = extract<55:48>(v7859)
  t704 = extract<47:40>(v7859)
  t705 = extract<39:32>(v7859)
  t706 = extract<31:24>(v7859)
  t707 = extract<23:16>(v7859)
  t708 = extract<15:8>(v7859)
  t709 = extract<63:56>(v7888)
  t710 = extract<55:48>(v7888)
  t711 = extract<47:40>(v7888)
  t712 = extract<39:32>(v7888)
  t713 = extract<31:24>(v7888)
  t714 = extract<23:16>(v7888)
  t715 = extract<15:8>(v7888)
  t716 = extract<63:56>(v7937)
  t717 = extract<55:48>(v7937)
  t718 = extract<47:40>(v7937)
  t719 = extract<39:32>(v7937)
  t720 = extract<31:24>(v7937)
  t721 = extract<23:16>(v7937)
  t722 = extract<15:8>(v7937)
  t723 = extract<7:0>(v8098)
  t724 = (0x2 * extract<7:0>(v8098))
  t725 = (0x3 * extract<7:0>(v8098))
  t726 = (0x4 * extract<7:0>(v8098))
  t727 = (0x5 * extract<7:0>(v8098))
  t728 = (0x6 * extract<7:0>(v8098))
  t729 = (0x7 * extract<7:0>(v8098))
  t730 = (0x8 * extract<7:0>(v8098))
  t731 = (0x9 * extract<7:0>(v8098))
  t732 = (0xa * extract<7:0>(v8098))
  t733 = (0xb * extract<7:0>(v8098))
  t734 = (0xc * extract<7:0>(v8098))
  t735 = (0xd * extract<7:0>(v8098))
  t736 = (0xe * extract<7:0>(v8098))
  t737 = (0xf * extract<7:0>(v8098))
  t738 = (0x10 * extract<7:0>(v8098))
  t739 = (0x11 * extract<7:0>(v8098))
  t740 = (0x12 * extract<7:0>(v8098))
  t741 = (0x13 * extract<7:0>(v8098))
  t742 = (0x14 * extract<7:0>(v8098))
  t743 = (0x15 * extract<7:0>(v8098))
  t744 = (0x16 * extract<7:0>(v8098))
  t745 = (0x17 * extract<7:0>(v8098))
  t746 = (0x18 * extract<7:0>(v8098))
  t747 = (0x19 * extract<7:0>(v8098))
  t748 = (0x1a * extract<7:0>(v8098))
  t749 = (0x1b * extract<7:0>(v8098))
  t750 = (0x1c * extract<7:0>(v8098))
  t751 = (0x1d * extract<7:0>(v8098))
  t752 = (0x1e * extract<7:0>(v8098))
  t753 = (0x1f * extract<7:0>(v8098))
  t754 = (0x20 * extract<7:0>(v8098))
  t755 = (0x21 * extract<7:0>(v8098))
  t756 = (0x22 * extract<7:0>(v8098))
  t757 = (0x23 * extract<7:0>(v8098))
  t758 = (0x24 * extract<7:0>(v8098))
  t759 = (0x25 * extract<7:0>(v8098))
  t760 = (0x26 * extract<7:0>(v8098))
  t761 = (0x27 * extract<7:0>(v8098))
  t762 = (0x28 * extract<7:0>(v8098))
  t763 = (0x29 * extract<7:0>(v8098))
  t764 = (0x2a * extract<7:0>(v8098))
  t765 = (0x2b * extract<7:0>(v8098))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140ed69ea: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1408e74b6: mov rbp, rsp
    rbp = v2770;

    // 0x1408e74c0: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1408e74c8: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1408e74d4: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1408e7500: mov r9, rsi
    r9 = v2840;

    // 0x1408e750a: mov rdx, rdi
    rdx = v2794;

    // 0x1408e753f: add rsi, qword ptr [r12 + 0x100]
    rsi = t1;

    // 0x1408e756f: mov r11, r9
    r11 = v2842;

    // 0x1408e7589: mov rbx, rdi
    rbx = v2973;

    // 0x1408e75b0: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x1408e75b8: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x1408e75c1: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x1408e75ca: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x1408e75d3: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x1408e75df: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x1408e75ee: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1408e75f6: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1408e7602: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x1408e7611: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1408e7633: imul rsi, rbx
    rsi = v3015;

    // 0x1408e764c: mov rdi, rdx
    rdi = v3197;

    // 0x1408e768b: add r10, rdx
    r10 = v3172;

    // 0x1408e7695: sub rcx, rdx
    rcx = v3267;

    // 0x1408e76a5: mov rsi, rax
    rsi = v3308;

    // 0x1408e76ad: mov rbx, r9
    rbx = v3101;

    // 0x1408e76b4: mov rdx, r9
    rdx = v3101;

    // 0x1408e76c8: mov rax, rcx
    rax = v3356;

    // 0x1408e76d6: mov rdi, r8
    rdi = v3369;

    // 0x1408e76e4: add rdi, r13
    rdi = v3382;

    // 0x1408e76e7: mov r14, rdi
    r14 = v3386;

    // 0x1408e76ea: add rdi, rax
    rdi = v3362;

    // 0x1408e76fa: add r10, r10
    r10 = v3406;

    // 0x1408e7707: add rax, rdi
    rax = v3421;

    // 0x1408e770a: mov r9, rax
    r9 = v3423;

    // 0x1408e770d: sub rax, r10
    rax = v3423;

    // 0x1408e772f: mov r12, rdi
    r12 = v3396;

    // 0x1408e7745: mov r11, rdi
    r11 = v3478;

    // 0x1408e7757: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3101;

    // 0x1408e77d7: mov r8, qword ptr [rbp - 0x50]
    r8 = v3101;

    // 0x1408e77db: mov rcx, r8
    rcx = v3738;

    // 0x1408e77ec: mov rax, rcx
    rax = v3742;

    // 0x1408e77f2: mov rsi, rax
    rsi = v3753;

    // 0x1408e77f5: mov rdi, rdx
    rdi = v3754;

    // 0x1408e781c: add rax, rsi
    rax = v3758;

    // 0x1408e782e: add rsi, rsi
    rsi = v3816;

    // 0x1408e783b: lea rcx, [rax + rdi]
    rcx = v3831;

    // 0x1408e783f: mov r8, rcx
    r8 = v3833;

    // 0x1408e7842: sub rcx, rsi
    rcx = v3833;

    // 0x1408e784b: mov rsi, rax
    rsi = v3798;

    // 0x1408e788c: mov rax, rsi
    rax = v3952;

    // 0x1408e7899: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3197;

    // 0x1408e78ab: mov r12, qword ptr [rbp - 0x48]
    r12 = v2807;

    // 0x1408e78b9: sub rcx, rax
    rcx = v4016;

    // 0x1408e78c9: add rax, r11
    rax = v3731;

    // 0x1408e78cc: mov r15, qword ptr [rbp - 0x30]
    r15 = v2842;

    // 0x1408e78d4: add rdx, rax
    rdx = v4042;

    // 0x1408e78e8: mov r8, qword ptr [rbp - 0x18]
    r8 = v3062;

    // 0x1408e78ec: mov rdx, r8
    rdx = v4077;

    // 0x1408e78ef: xor rdx, rax
    rdx = t2;

    // 0x1408e78f2: imul rdx, rax
    rdx = t3;

    // 0x1408e78f6: mov rcx, rdx
    rcx = v4088;

    // 0x1408e78f9: shr rcx, 0x3c
    rcx = t4;

    // 0x1408e78fd: mov rsi, rdx
    rsi = v4088;

    // 0x1408e7900: shr rsi, 0x20
    rsi = t5;

    // 0x1408e7904: shr rsi, cl
    rsi = t6;

    // 0x1408e7907: xor rsi, rdx
    rsi = t7;

    // 0x1408e790a: mov r9, rsi
    r9 = v4117;

    // 0x1408e7917: mov rdi, r8
    rdi = v4077;

    // 0x1408e791a: mov r11, r8
    r11 = v4077;

    // 0x1408e791d: xor rdi, rsi
    rdi = t8;

    // 0x1408e7920: imul rdi, rsi
    rdi = t9;

    // 0x1408e7924: mov rcx, rdi
    rcx = v4139;

    // 0x1408e7927: shr rcx, 0x3c
    rcx = t10;

    // 0x1408e792b: mov rdx, rdi
    rdx = v4139;

    // 0x1408e792e: shr rdx, 0x20
    rdx = t11;

    // 0x1408e7932: shr rdx, cl
    rdx = t12;

    // 0x1408e7935: imul r9, rax
    r9 = t13;

    // 0x1408e7939: xor rdx, rdi
    rdx = t14;

    // 0x1408e793c: imul rdx, rsi
    rdx = t15;

    // 0x1408e794a: mov rsi, r8
    rsi = v4077;

    // 0x1408e794d: xor rsi, rax
    rsi = t16;

    // 0x1408e7950: imul rsi, rax
    rsi = t17;

    // 0x1408e7954: mov rcx, rsi
    rcx = v4194;

    // 0x1408e7957: shr rcx, 0x3c
    rcx = t18;

    // 0x1408e795b: mov r8, rsi
    r8 = v4194;

    // 0x1408e795e: shr r8, 0x20
    r8 = t19;

    // 0x1408e7962: shr r8, cl
    r8 = t20;

    // 0x1408e7965: xor r8, rsi
    r8 = t21;

    // 0x1408e7968: imul r8, rax
    r8 = t22;

    // 0x1408e796c: xor r8, rdx
    r8 = t23;

    // 0x1408e7979: xor rdi, r8
    rdi = t24;

    // 0x1408e7986: mov rsi, r11
    rsi = v4130;

    // 0x1408e7989: xor rsi, rax
    rsi = t25;

    // 0x1408e798c: imul rsi, rax
    rsi = t26;

    // 0x1408e7990: mov rcx, rsi
    rcx = v4261;

    // 0x1408e7993: shr rcx, 0x3c
    rcx = t27;

    // 0x1408e7997: mov r8, rsi
    r8 = v4261;

    // 0x1408e799a: shr r8, 0x20
    r8 = t28;

    // 0x1408e799e: shr r8, cl
    r8 = t29;

    // 0x1408e79a1: xor r8, rsi
    r8 = t30;

    // 0x1408e79a4: imul r8, rax
    r8 = t31;

    // 0x1408e79a8: xor r8, rdx
    r8 = t32;

    // 0x1408e79b5: xor rcx, r8
    rcx = t33;

    // 0x1408e79b8: xor r9, rdx
    r9 = t34;

    // 0x1408e79cc: add rax, r9
    rax = t35;

    // 0x1408e79d1: or rcx, rdi
    rcx = t36;

    // 0x1408e79d4: sete sil
    rsi = t37;

    // 0x1408e79e2: mov r8, r11
    r8 = v4130;

    // 0x1408e79e5: xor r8, rdi
    r8 = t38;

    // 0x1408e79e8: imul r8, rdi
    r8 = t39;

    // 0x1408e79ec: mov rcx, r8
    rcx = v4372;

    // 0x1408e79ef: shr rcx, 0x3c
    rcx = t40;

    // 0x1408e79f3: mov r9, r8
    r9 = v4372;

    // 0x1408e79f6: shr r9, 0x20
    r9 = t41;

    // 0x1408e79fa: shr r9, cl
    r9 = t42;

    // 0x1408e79fd: xor r9, r8
    r9 = t43;

    // 0x1408e7a00: imul r9, rdi
    r9 = t44;

    // 0x1408e7a04: xor r9, rdx
    r9 = t45;

    // 0x1408e7a19: sete cl
    rcx = t46;

    // 0x1408e7a1c: and ecx, esi
    rcx = t47;

    // 0x1408e7a1e: mov r10, rcx
    r10 = v4434;

    // 0x1408e7a2f: mov rdx, r11
    rdx = v4130;

    // 0x1408e7a32: xor rdx, rdi
    rdx = t48;

    // 0x1408e7a35: imul rdx, rdi
    rdx = t49;

    // 0x1408e7a39: mov rcx, rdx
    rcx = v4465;

    // 0x1408e7a3c: shr rcx, 0x3c
    rcx = t50;

    // 0x1408e7a40: mov rsi, rdx
    rsi = v4465;

    // 0x1408e7a43: shr rsi, 0x20
    rsi = t51;

    // 0x1408e7a47: shr rsi, cl
    rsi = t52;

    // 0x1408e7a4a: xor rsi, rdx
    rsi = t53;

    // 0x1408e7a57: mov r9, r11
    r9 = v4130;

    // 0x1408e7a5a: xor r9, r8
    r9 = t54;

    // 0x1408e7a5d: imul r9, r8
    r9 = t55;

    // 0x1408e7a61: mov rcx, r9
    rcx = v4512;

    // 0x1408e7a64: shr rcx, 0x3c
    rcx = t56;

    // 0x1408e7a68: mov rdx, r9
    rdx = v4512;

    // 0x1408e7a6b: shr rdx, 0x20
    rdx = t57;

    // 0x1408e7a6f: shr rdx, cl
    rdx = t58;

    // 0x1408e7a72: imul rsi, rdi
    rsi = t59;

    // 0x1408e7a76: xor rdx, r9
    rdx = t60;

    // 0x1408e7a79: imul rdx, r8
    rdx = t61;

    // 0x1408e7a7d: xor rsi, rdx
    rsi = t62;

    // 0x1408e7a8a: mov r8, r11
    r8 = v4130;

    // 0x1408e7a8d: xor r8, rdi
    r8 = t63;

    // 0x1408e7a90: imul r8, rdi
    r8 = t64;

    // 0x1408e7a94: mov rcx, r8
    rcx = v4574;

    // 0x1408e7a97: shr rcx, 0x3c
    rcx = t65;

    // 0x1408e7a9b: mov r9, r8
    r9 = v4574;

    // 0x1408e7a9e: shr r9, 0x20
    r9 = t66;

    // 0x1408e7aa2: shr r9, cl
    r9 = t67;

    // 0x1408e7aaf: xor rcx, rsi
    rcx = t68;

    // 0x1408e7ab2: xor r9, r8
    r9 = t69;

    // 0x1408e7ab5: imul r9, rdi
    r9 = t70;

    // 0x1408e7ab9: xor r9, rdx
    r9 = t71;

    // 0x1408e7ac6: xor rdi, r9
    rdi = t72;

    // 0x1408e7ac9: or rdi, rcx
    rdi = t73;

    // 0x1408e7ad6: mov r8, r11
    r8 = v4130;

    // 0x1408e7ad9: xor r8, rsi
    r8 = t74;

    // 0x1408e7adc: imul r8, rsi
    r8 = t75;

    // 0x1408e7ae0: mov rcx, r8
    rcx = v4657;

    // 0x1408e7ae3: shr rcx, 0x3c
    rcx = t76;

    // 0x1408e7ae7: mov r9, r8
    r9 = v4657;

    // 0x1408e7aea: shr r9, 0x20
    r9 = t77;

    // 0x1408e7aee: shr r9, cl
    r9 = t78;

    // 0x1408e7af1: xor r9, r8
    r9 = t79;

    // 0x1408e7af4: imul r9, rsi
    r9 = t80;

    // 0x1408e7af8: xor r9, rdx
    r9 = t81;

    // 0x1408e7b05: xor rcx, r9
    rcx = t82;

    // 0x1408e7b08: imul rax, r10
    rax = t83;

    // 0x1408e7b0f: mov r9, qword ptr [rbp - 8]
    r9 = v2973;

    // 0x1408e7b24: sub rsi, rax
    rsi = t84;

    // 0x1408e7b27: imul rsi, r8
    rsi = v4741;

    // 0x1408e7b2b: or rcx, rdi
    rcx = t85;

    // 0x1408e7b33: sete cl
    rcx = t86;

    // 0x1408e7b36: and ecx, r9d
    rcx = t87;

    // 0x1408e7b39: mov r10, rcx
    r10 = v4765;

    // 0x1408e7b4d: mov r8, r11
    r8 = v4130;

    // 0x1408e7b50: xor r8, rdi
    r8 = t88;

    // 0x1408e7b53: imul r8, rdi
    r8 = t89;

    // 0x1408e7b57: mov rcx, r8
    rcx = v4796;

    // 0x1408e7b5a: shr rcx, 0x3c
    rcx = t90;

    // 0x1408e7b5e: mov r9, r8
    r9 = v4796;

    // 0x1408e7b61: shr r9, 0x20
    r9 = t91;

    // 0x1408e7b65: shr r9, cl
    r9 = t92;

    // 0x1408e7b68: xor r9, r8
    r9 = t93;

    // 0x1408e7b6b: imul r9, rdi
    r9 = t94;

    // 0x1408e7b6f: xor r9, rdx
    r9 = t95;

    // 0x1408e7b72: add rsi, rax
    rsi = t96;

    // 0x1408e7b75: sub r9, rsi
    r9 = t97;

    // 0x1408e7b82: add r14, r9
    r14 = t98;

    // 0x1408e7b85: imul r14, r10
    r14 = t99;

    // 0x1408e7b89: add r14, rsi
    r14 = t100;

    // 0x1408e7b96: mov rsi, r11
    rsi = v4130;

    // 0x1408e7b99: xor rsi, rax
    rsi = t101;

    // 0x1408e7b9c: imul rsi, rax
    rsi = t102;

    // 0x1408e7ba0: mov rcx, rsi
    rcx = v4892;

    // 0x1408e7ba3: shr rcx, 0x3c
    rcx = t103;

    // 0x1408e7ba7: mov rdx, rsi
    rdx = v4892;

    // 0x1408e7baa: shr rdx, 0x20
    rdx = t104;

    // 0x1408e7bae: shr rdx, cl
    rdx = t105;

    // 0x1408e7bbb: mov r8, r11
    r8 = v4130;

    // 0x1408e7bbe: xor r8, rdi
    r8 = t106;

    // 0x1408e7bc1: imul r8, rdi
    r8 = t107;

    // 0x1408e7bc5: mov rcx, r8
    rcx = v4932;

    // 0x1408e7bc8: shr rcx, 0x3c
    rcx = t108;

    // 0x1408e7bcc: mov r9, r8
    r9 = v4932;

    // 0x1408e7bcf: shr r9, 0x20
    r9 = t109;

    // 0x1408e7bd3: shr r9, cl
    r9 = t110;

    // 0x1408e7bd6: xor rdx, rsi
    rdx = t111;

    // 0x1408e7bd9: imul rdx, rax
    rdx = t112;

    // 0x1408e7bdd: xor r9, r8
    r9 = t113;

    // 0x1408e7be0: imul r9, rdi
    r9 = t114;

    // 0x1408e7be4: xor r9, rdx
    r9 = t115;

    // 0x1408e7bf1: xor rax, r9
    rax = t116;

    // 0x1408e7bfe: mov rdi, r11
    rdi = v4130;

    // 0x1408e7c01: xor rdi, rsi
    rdi = t117;

    // 0x1408e7c04: imul rdi, rsi
    rdi = t118;

    // 0x1408e7c08: mov rcx, rdi
    rcx = v5010;

    // 0x1408e7c0b: shr rcx, 0x3c
    rcx = t119;

    // 0x1408e7c0f: mov r8, rdi
    r8 = v5010;

    // 0x1408e7c12: shr r8, 0x20
    r8 = t120;

    // 0x1408e7c16: shr r8, cl
    r8 = t121;

    // 0x1408e7c19: xor r8, rdi
    r8 = t122;

    // 0x1408e7c1c: imul r8, rsi
    r8 = t123;

    // 0x1408e7c20: xor r8, rdx
    r8 = t124;

    // 0x1408e7c2d: xor rsi, r8
    rsi = t125;

    // 0x1408e7c3a: mov r8, r11
    r8 = v4130;

    // 0x1408e7c3d: xor r8, rdi
    r8 = t126;

    // 0x1408e7c40: imul r8, rdi
    r8 = t127;

    // 0x1408e7c44: mov rcx, r8
    rcx = v5077;

    // 0x1408e7c47: shr rcx, 0x3c
    rcx = t128;

    // 0x1408e7c4b: mov r9, r8
    r9 = v5077;

    // 0x1408e7c4e: shr r9, 0x20
    r9 = t129;

    // 0x1408e7c52: shr r9, cl
    r9 = t130;

    // 0x1408e7c55: or rsi, rax
    rsi = t131;

    // 0x1408e7c58: xor r9, r8
    r9 = t132;

    // 0x1408e7c5b: imul r9, rdi
    r9 = t133;

    // 0x1408e7c5f: xor r9, rdx
    r9 = t134;

    // 0x1408e7c6c: xor rcx, r9
    rcx = t135;

    // 0x1408e7c6f: mov r8, rbx
    r8 = v3991;

    // 0x1408e7c7f: sub rax, r14
    rax = t136;

    // 0x1408e7c8d: or rcx, rsi
    rcx = t137;

    // 0x1408e7c96: sete r13b
    r13 = t138;

    // 0x1408e7ca7: mov rdi, r11
    rdi = v4130;

    // 0x1408e7caa: xor rdi, rsi
    rdi = t139;

    // 0x1408e7cad: imul rdi, rsi
    rdi = t140;

    // 0x1408e7cb1: mov rcx, rdi
    rcx = v5205;

    // 0x1408e7cb4: shr rcx, 0x3c
    rcx = t141;

    // 0x1408e7cb8: mov r8, rdi
    r8 = v5205;

    // 0x1408e7cbb: shr r8, 0x20
    r8 = t142;

    // 0x1408e7cbf: shr r8, cl
    r8 = t143;

    // 0x1408e7cc2: xor r8, rdi
    r8 = t144;

    // 0x1408e7cc5: imul r8, rsi
    r8 = t145;

    // 0x1408e7cc9: xor r8, rdx
    r8 = t146;

    // 0x1408e7cd3: mov rcx, r8
    rcx = v5245;

    // 0x1408e7cd6: sub rcx, r14
    rcx = t147;

    // 0x1408e7cd9: sub rcx, rax
    rcx = v5265;

    // 0x1408e7ce6: add rdx, rcx
    rdx = t148;

    // 0x1408e7cf7: imul rsi, qword ptr [rbp - 0xb8]
    rsi = t149;

    // 0x1408e7d09: mov r8, rsi
    r8 = v5295;

    // 0x1408e7d0c: xor r8, rdi
    r8 = t150;

    // 0x1408e7d0f: imul r8, rdi
    r8 = t151;

    // 0x1408e7d13: mov rcx, r8
    rcx = v5310;

    // 0x1408e7d16: shr rcx, 0x3c
    rcx = t152;

    // 0x1408e7d1a: mov r9, r8
    r9 = v5310;

    // 0x1408e7d1d: shr r9, 0x20
    r9 = t153;

    // 0x1408e7d21: shr r9, cl
    r9 = t154;

    // 0x1408e7d24: xor r9, r8
    r9 = t155;

    // 0x1408e7d31: mov r11, rsi
    r11 = v5295;

    // 0x1408e7d34: xor r11, r10
    r11 = t156;

    // 0x1408e7d37: imul r11, r10
    r11 = t157;

    // 0x1408e7d3b: mov rcx, r11
    rcx = v5357;

    // 0x1408e7d3e: shr rcx, 0x3c
    rcx = t158;

    // 0x1408e7d42: mov r8, r11
    r8 = v5357;

    // 0x1408e7d45: shr r8, 0x20
    r8 = t159;

    // 0x1408e7d49: shr r8, cl
    r8 = t160;

    // 0x1408e7d4c: imul r9, rdi
    r9 = t161;

    // 0x1408e7d50: xor r8, r11
    r8 = t162;

    // 0x1408e7d53: imul r8, r10
    r8 = t163;

    // 0x1408e7d57: xor r8, r9
    r8 = t164;

    // 0x1408e7d64: mov r10, rsi
    r10 = v5295;

    // 0x1408e7d67: xor r10, rdi
    r10 = t165;

    // 0x1408e7d6a: imul r10, rdi
    r10 = t166;

    // 0x1408e7d6e: mov rcx, r10
    rcx = v5419;

    // 0x1408e7d71: shr rcx, 0x3c
    rcx = t167;

    // 0x1408e7d75: mov r11, r10
    r11 = v5419;

    // 0x1408e7d78: shr r11, 0x20
    r11 = t168;

    // 0x1408e7d7c: shr r11, cl
    r11 = t169;

    // 0x1408e7d89: xor rcx, r8
    rcx = t170;

    // 0x1408e7d8c: xor r11, r10
    r11 = t171;

    // 0x1408e7d8f: imul r11, rdi
    r11 = t172;

    // 0x1408e7d93: xor r11, r9
    r11 = t173;

    // 0x1408e7da0: xor rdi, r11
    rdi = t174;

    // 0x1408e7db1: mov r10, r15
    r10 = v4050;

    // 0x1408e7dbb: add r8, r14
    r8 = v4873;

    // 0x1408e7dc8: sub r11, r8
    r11 = t175;

    // 0x1408e7dda: or rdi, rcx
    rdi = t176;

    // 0x1408e7ddd: sete bl
    rbx = t177;

    // 0x1408e7ded: mov r10, rsi
    r10 = v5295;

    // 0x1408e7df0: xor r10, rdi
    r10 = t178;

    // 0x1408e7df3: imul r10, rdi
    r10 = t179;

    // 0x1408e7df7: mov rcx, r10
    rcx = v5574;

    // 0x1408e7dfa: shr rcx, 0x3c
    rcx = t180;

    // 0x1408e7dfe: mov r15, r10
    r15 = v5574;

    // 0x1408e7e01: shr r15, 0x20
    r15 = t181;

    // 0x1408e7e05: shr r15, cl
    r15 = t182;

    // 0x1408e7e08: xor r15, r10
    r15 = t183;

    // 0x1408e7e0b: imul r15, rdi
    r15 = t184;

    // 0x1408e7e0f: xor r15, r9
    r15 = t185;

    // 0x1408e7e24: sete dil
    rdi = t186;

    // 0x1408e7e2d: mov rbx, rdi
    rbx = v5637;

    // 0x1408e7e3a: xor rsi, rdi
    rsi = t187;

    // 0x1408e7e3d: imul rsi, rdi
    rsi = t188;

    // 0x1408e7e41: mov rcx, rsi
    rcx = v5655;

    // 0x1408e7e44: shr rcx, 0x3c
    rcx = t189;

    // 0x1408e7e48: mov r10, rsi
    r10 = v5655;

    // 0x1408e7e4b: shr r10, 0x20
    r10 = t190;

    // 0x1408e7e4f: shr r10, cl
    r10 = t191;

    // 0x1408e7e52: xor r10, rsi
    r10 = t192;

    // 0x1408e7e55: imul r10, rdi
    r10 = t193;

    // 0x1408e7e59: xor r10, r9
    r10 = t194;

    // 0x1408e7e63: mov rcx, r10
    rcx = v5695;

    // 0x1408e7e66: sub rcx, r14
    rcx = t195;

    // 0x1408e7e69: sub rcx, rax
    rcx = v5715;

    // 0x1408e7e6c: sub rcx, rdx
    rcx = v5723;

    // 0x1408e7e6f: sub rcx, r11
    rcx = v5731;

    // 0x1408e7e7c: add rax, rcx
    rax = t196;

    // 0x1408e7e7f: add r8, qword ptr [rbp - 0x80]
    r8 = t197;

    // 0x1408e7e83: add r8, r11
    r8 = v5757;

    // 0x1408e7e90: add rcx, r8
    rcx = t198;

    // 0x1408e7e9e: add rcx, rax
    rcx = v5775;

    // 0x1408e7eaf: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2807;

    // 0x1408e7eb6: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2794;

    // 0x1408e7eba: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3036;

    // 0x1408e7ebe: sub rcx, rsi
    rcx = t199;

    // 0x1408e7ec1: add rcx, rax
    rcx = t200;

    // 0x1408e7ece: add rax, rcx
    rax = t201;

    // 0x1408e7ed1: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4765;

    // 0x1408e7ed8: or rcx, qword ptr [rbp - 0x40]
    rcx = t202;

    // 0x1408e7ee0: imul rax, rcx
    rax = t203;

    // 0x1408e7ee4: add rsi, rax
    rsi = t204;

    // 0x1408e7ee7: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3062;

    // 0x1408e7eeb: sub rdi, rsi
    rdi = t205;

    // 0x1408e7ef6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3142;

    // 0x1408e7f02: add rax, rdi
    rax = v5878;

    // 0x1408e7f05: sub rdx, rsi
    rdx = t206;

    // 0x1408e7f08: sub rdx, rdi
    rdx = v5938;

    // 0x1408e7f0b: add rdi, rsi
    rdi = v5882;

    // 0x1408e7f0e: neg rax
    rax = t207;

    // 0x1408e7f11: mov rcx, rax
    rcx = v5962;

    // 0x1408e7f18: sub rdx, rcx
    rdx = v5946;

    // 0x1408e7f1b: sub rax, rcx
    rax = v5962;

    // 0x1408e7f1e: add rdi, rcx
    rdi = v5954;

    // 0x1408e7f25: sub rax, rdx
    rax = v5984;

    // 0x1408e7f28: add rdi, rdx
    rdi = v5992;

    // 0x1408e7f2f: add rdi, rax
    rdi = v6012;

    // 0x1408e7f36: mov rax, qword ptr [rbp - 0x78]
    rax = v3103;

    // 0x1408e7f3a: mov ecx, eax
    rcx = t208;

    // 0x1408e7f3c: mov r15, qword ptr [rbp - 0x20]
    r15 = v3075;

    // 0x1408e7f40: and ecx, r15d
    rcx = t209;

    // 0x1408e7f43: add ecx, ecx
    rcx = t210;

    // 0x1408e7f45: lea r9d, [rax + r15]
    r9 = t211;

    // 0x1408e7f49: mov rdx, rax
    rdx = v6043;

    // 0x1408e7f4c: mov eax, r9d
    rax = t211;

    // 0x1408e7f4f: sub r9d, ecx
    r9 = t212;

    // 0x1408e7f52: mov rcx, rdx
    rcx = v6070;

    // 0x1408e7f55: shr rcx, 0x1a
    rcx = t213;

    // 0x1408e7f59: mov rsi, r15
    rsi = v6048;

    // 0x1408e7f5c: shr rsi, 0x1a
    rsi = t214;

    // 0x1408e7f60: and ecx, esi
    rcx = t215;

    // 0x1408e7f68: mov esi, r15d
    rsi = t216;

    // 0x1408e7f6b: and esi, r10d
    rsi = t217;

    // 0x1408e7f6e: and eax, r10d
    rax = t218;

    // 0x1408e7f71: and r9d, r10d
    r9 = t219;

    // 0x1408e7f74: mov r8, rdx
    r8 = v6070;

    // 0x1408e7f77: shr r8, 0x1b
    r8 = t220;

    // 0x1408e7f7b: mov r13, r15
    r13 = v6048;

    // 0x1408e7f7e: shr r13, 0x1b
    r13 = t221;

    // 0x1408e7f82: lea edi, [r8 + r13]
    rdi = t222;

    // 0x1408e7f86: and r13d, r10d
    r13 = t223;

    // 0x1408e7f8d: seta bl
    rbx = t224;

    // 0x1408e7f95: seta sil
    rsi = t225;

    // 0x1408e7f99: add edi, ebx
    rdi = t226;

    // 0x1408e7f9b: mov r11d, edi
    r11 = t226;

    // 0x1408e7f9e: sub edi, ecx
    rdi = t227;

    // 0x1408e7fa0: sub edi, esi
    rdi = t228;

    // 0x1408e7fa2: mov r14d, edi
    r14 = t228;

    // 0x1408e7fa5: shl rdi, 0x1b
    rdi = t229;

    // 0x1408e7fa9: or r9, rdi
    r9 = t230;

    // 0x1408e7fac: mov rax, rdx
    rax = v6070;

    // 0x1408e7faf: shr rdx, 0x35
    rdx = t231;

    // 0x1408e7fb3: mov rdi, r15
    rdi = v6048;

    // 0x1408e7fb6: shr rdi, 0x35
    rdi = t232;

    // 0x1408e7fba: and edx, edi
    rdx = t233;

    // 0x1408e7fbc: and r11d, r10d
    r11 = t234;

    // 0x1408e7fbf: and r14d, r10d
    r14 = t235;

    // 0x1408e7fc2: mov rdi, rax
    rdi = v6246;

    // 0x1408e7fc5: shr rdi, 0x36
    rdi = t236;

    // 0x1408e7fc9: mov r12, r15
    r12 = v6048;

    // 0x1408e7fcc: shr r12, 0x36
    r12 = t237;

    // 0x1408e7fd5: seta al
    rax = t238;

    // 0x1408e7fd8: add r8d, ebx
    r8 = t239;

    // 0x1408e7fe5: sete r13b
    r13 = t240;

    // 0x1408e7fe9: and r13d, ebx
    r13 = t241;

    // 0x1408e7fec: or r13d, eax
    r13 = t242;

    // 0x1408e7ff4: seta al
    rax = t243;

    // 0x1408e7ff7: add ecx, esi
    rcx = t244;

    // 0x1408e7ff9: neg ecx
    rcx = t245;

    // 0x1408e8003: sete bl
    rbx = t246;

    // 0x1408e8006: and ebx, esi
    rbx = t247;

    // 0x1408e8008: or ebx, eax
    rbx = t248;

    // 0x1408e800a: add ebx, edx
    rbx = t249;

    // 0x1408e800c: add r12d, edi
    r12 = t250;

    // 0x1408e800f: add r12d, r13d
    r12 = t251;

    // 0x1408e8012: sub r12d, ebx
    r12 = t252;

    // 0x1408e8015: shl r12, 0x36
    r12 = t253;

    // 0x1408e8023: and r9, rax
    r9 = t254;

    // 0x1408e8026: or r9, r12
    r9 = t255;

    // 0x1408e8033: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2807;

    // 0x1408e8047: xor rdx, qword ptr [rbp - 0x78]
    rdx = t256;

    // 0x1408e8055: imul rax, rdx
    rax = t257;

    // 0x1408e8063: imul rcx, rdx
    rcx = t258;

    // 0x1408e8067: add rcx, qword ptr [rbp - 0x18]
    rcx = t259;

    // 0x1408e806b: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4434;

    // 0x1408e806f: or rdi, qword ptr [rbp - 8]
    rdi = v6538;

    // 0x1408e8073: or rdi, qword ptr [rbp - 0x98]
    rdi = v6540;

    // 0x1408e807a: or rdi, qword ptr [rbp - 0x30]
    rdi = t260;

    // 0x1408e807e: or rdi, qword ptr [rbp - 0x90]
    rdi = v6554;

    // 0x1408e8085: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5644;

    // 0x1408e808c: or rdi, rdx
    rdi = v6561;

    // 0x1408e8093: imul rcx, rdi
    rcx = t261;

    // 0x1408e8097: add rcx, rax
    rcx = t262;

    // 0x1408e80a7: or rsi, rdx
    rsi = v6613;

    // 0x1408e80ae: mov rax, qword ptr [rbp - 0x28]
    rax = v3049;

    // 0x1408e80b2: sub rax, r9
    rax = t263;

    // 0x1408e80b5: imul rax, rsi
    rax = v6640;

    // 0x1408e80b9: add rax, r9
    rax = t264;

    // 0x1408e80c0: sub r15, r9
    r15 = t265;

    // 0x1408e80c3: imul r15, rsi
    r15 = v6671;

    // 0x1408e80c7: add r15, r9
    r15 = t266;

    // 0x1408e80ce: mov r14, qword ptr [rbp - 0x10]
    r14 = v3142;

    // 0x1408e80d5: mov r12, qword ptr [rbp - 0xe8]
    r12 = v3116;

    // 0x1408e80dc: or edx, r12d
    rdx = t267;

    // 0x1408e80df: lea eax, [r14 + r12]
    rax = t268;

    // 0x1408e80e3: mov edi, eax
    rdi = t268;

    // 0x1408e80e7: mov r8d, r12d
    r8 = t269;

    // 0x1408e80ea: and r8d, r10d
    r8 = t270;

    // 0x1408e80ed: and edi, r10d
    rdi = t271;

    // 0x1408e80f3: mov r11, r14
    r11 = v6702;

    // 0x1408e80fa: mov rsi, r12
    rsi = v6706;

    // 0x1408e80fd: shr rsi, 0x1b
    rsi = t272;

    // 0x1408e8101: mov ebx, esi
    rbx = t273;

    // 0x1408e8103: and ebx, r10d
    rbx = t274;

    // 0x1408e8106: lea r9d, [r11 + rsi]
    r9 = t275;

    // 0x1408e810a: or esi, r11d
    rsi = t276;

    // 0x1408e811a: seta r8b
    r8 = t277;

    // 0x1408e811e: add r9d, edx
    r9 = t275;

    // 0x1408e8121: mov r13d, r9d
    r13 = t275;

    // 0x1408e8124: and r13d, r10d
    r13 = t278;

    // 0x1408e812a: sub r9d, r8d
    r9 = t279;

    // 0x1408e812d: and r10d, r9d
    r10 = t280;

    // 0x1408e8130: shl r9, 0x1b
    r9 = t281;

    // 0x1408e8134: or rax, r9
    rax = v6872;

    // 0x1408e813f: shr r12, 0x36
    r12 = t282;

    // 0x1408e8146: or edi, r12d
    rdi = t283;

    // 0x1408e8153: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3279;

    // 0x1408e815a: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3441;

    // 0x1408e8161: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4056;

    // 0x1408e8185: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2673;

    // 0x1408e818c: mov r10, qword ptr [rbp - 0x38]
    r10 = v5798;

    // 0x1408e8193: mov r10, qword ptr [rbp - 0x58]
    r10 = v6024;

    // 0x1408e819b: mov r10, qword ptr [rbp - 0x28]
    r10 = v6652;

    // 0x1408e81a7: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6683;

    // 0x1408e81b2: seta dl
    rdx = t284;

    // 0x1408e81b5: add esi, r8d
    rsi = t285;

    // 0x1408e81b8: neg esi
    rsi = t286;

    // 0x1408e81c2: sete cl
    rcx = t287;

    // 0x1408e81c5: and ecx, r8d
    rcx = t288;

    // 0x1408e81c8: or ecx, edx
    rcx = t289;

    // 0x1408e81ca: add ecx, edi
    rcx = t290;

    // 0x1408e81cc: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6886;

    // 0x1408e81d0: add edx, r12d
    rdx = t291;

    // 0x1408e81d3: add edx, ebx
    rdx = t291;

    // 0x1408e81d5: sub edx, ecx
    rdx = t292;

    // 0x1408e81e1: and rax, rcx
    rax = t293;

    // 0x1408e81e4: shl rdx, 0x36
    rdx = t294;

    // 0x1408e81e8: or rax, rdx
    rax = t295;

    // 0x1408e81eb: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3088;

    // 0x1408e81f2: sub rcx, rax
    rcx = t296;

    // 0x1408e81f5: imul rcx, qword ptr [rbp - 0x60]
    rcx = v7187;

    // 0x1408e81fa: add rcx, rax
    rcx = t297;

    // 0x1408e8212: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3101;

    // 0x1408e821a: mov r8, qword ptr [rbp - 0x70]
    r8 = v4434;

    // 0x1408e821e: mov rsi, r8
    rsi = v7228;

    // 0x1408e8237: add r12, rcx
    r12 = v7224;

    // 0x1408e8246: add r10, rsi
    r10 = v7252;

    // 0x1408e8249: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3731;

    // 0x1408e8250: add r11, r10
    r11 = v7279;

    // 0x1408e8253: imul r11, qword ptr [rbp - 0x30]
    r11 = t298;

    // 0x1408e8258: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4317;

    // 0x1408e825f: mov rax, qword ptr [rbp - 0xc8]
    rax = v5245;

    // 0x1408e8266: sub rax, rsi
    rax = t299;

    // 0x1408e8273: add rcx, rax
    rcx = t300;

    // 0x1408e8276: mov r9, rcx
    r9 = v7307;

    // 0x1408e8283: mov rdx, r8
    rdx = v7228;

    // 0x1408e8286: imul rdi, r8
    rdi = t301;

    // 0x1408e8294: add rax, rdi
    rax = t302;

    // 0x1408e8297: imul rax, qword ptr [rbp - 0x40]
    rax = v7327;

    // 0x1408e82a0: sub rdi, rax
    rdi = t303;

    // 0x1408e82ad: add rax, rdi
    rax = t304;

    // 0x1408e82b0: imul rax, qword ptr [rbp - 0xa0]
    rax = t305;

    // 0x1408e82b8: mov r8, rax
    r8 = v7368;

    // 0x1408e82c9: mov rax, qword ptr [rbp - 0x80]
    rax = v3023;

    // 0x1408e82d0: imul rcx, rdx
    rcx = t306;

    // 0x1408e82d4: add rcx, rax
    rcx = t307;

    // 0x1408e82e1: sub rdx, rcx
    rdx = t308;

    // 0x1408e82e4: mov r15, qword ptr [rbp - 0x90]
    r15 = v5187;

    // 0x1408e82f3: mov r13, r9
    r13 = v7425;

    // 0x1408e82fa: sub rdi, r8
    rdi = t309;

    // 0x1408e8307: add r14, rdi
    r14 = t310;

    // 0x1408e830a: mov rax, qword ptr [rbp - 8]
    rax = v5159;

    // 0x1408e8312: sub rdi, r14
    rdi = v7442;

    // 0x1408e831f: add rbx, rdi
    rbx = t311;

    // 0x1408e8326: or r15, rax
    r15 = v7460;

    // 0x1408e8329: add r10, qword ptr [rbp - 0xf8]
    r10 = v3952;

    // 0x1408e8330: sub r10, r11
    r10 = t312;

    // 0x1408e8337: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3129;

    // 0x1408e833e: mov rax, qword ptr [rbp - 0x108]
    rax = v3155;

    // 0x1408e8345: sub rax, r8
    rax = t313;

    // 0x1408e8348: mov r9, qword ptr [rbp - 0x98]
    r9 = v5530;

    // 0x1408e8353: lea r15, [rax + r8]
    r15 = v7515;

    // 0x1408e8365: imul r8, r15
    r8 = t314;

    // 0x1408e8369: sub r8, rax
    r8 = v7548;

    // 0x1408e836c: add rdx, rcx
    rdx = v7401;

    // 0x1408e836f: mov rax, qword ptr [rbp - 0xc0]
    rax = v5695;

    // 0x1408e8376: sub rax, rsi
    rax = t315;

    // 0x1408e8379: sub rax, r13
    rax = v7570;

    // 0x1408e8386: add r13, rax
    r13 = t316;

    // 0x1408e8389: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5644;

    // 0x1408e839e: sub rsi, rdx
    rsi = t317;

    // 0x1408e83a9: sub rdi, rbx
    rdi = v7466;

    // 0x1408e83b6: add r15, rdi
    r15 = t318;

    // 0x1408e83b9: mov rax, r9
    rax = v7527;

    // 0x1408e83c0: sub rdi, r15
    rdi = v7620;

    // 0x1408e83cd: add rdi, r9
    rdi = t319;

    // 0x1408e83d4: or rcx, rax
    rcx = v7638;

    // 0x1408e83e6: add rax, qword ptr [rbp - 0x10]
    rax = v7252;

    // 0x1408e83ea: add r12, r11
    r12 = v7289;

    // 0x1408e83ed: sub rax, r11
    rax = t320;

    // 0x1408e83f0: add r12, r10
    r12 = v7687;

    // 0x1408e83f3: sub rax, r10
    rax = v7695;

    // 0x1408e83fa: add rax, r12
    rax = v7703;

    // 0x1408e83fd: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2673;

    // 0x1408e8415: add rax, qword ptr [rbp - 0x110]
    rax = t321;

    // 0x1408e8426: mov r12, qword ptr [rbp - 0x68]
    r12 = v2794;

    // 0x1408e843b: mov r10, qword ptr [rbp - 0x18]
    r10 = v6570;

    // 0x1408e843f: imul rax, r10
    rax = t322;

    // 0x1408e8443: add r9, rax
    r9 = t323;

    // 0x1408e845b: mov r9, qword ptr [rbp - 0x78]
    r9 = v3103;

    // 0x1408e845f: sub r9, rax
    r9 = t324;

    // 0x1408e846c: add rcx, r9
    rcx = t325;

    // 0x1408e846f: imul rcx, r10
    rcx = t326;

    // 0x1408e8480: add r9, rcx
    r9 = t327;

    // 0x1408e848a: add r8, qword ptr [rbp - 8]
    r8 = v7533;

    // 0x1408e849f: add rax, rdx
    rax = t328;

    // 0x1408e84a2: add rax, rsi
    rax = v7880;

    // 0x1408e84ac: mov rax, qword ptr [rbp - 0xa8]
    rax = v4317;

    // 0x1408e84b3: add rax, qword ptr [rbp - 0x80]
    rax = t329;

    // 0x1408e84b7: add rax, qword ptr [rbp - 0x40]
    rax = v7909;

    // 0x1408e84bb: mov rcx, rax
    rcx = v7917;

    // 0x1408e84c8: add rax, rcx
    rax = t330;

    // 0x1408e84cb: add rax, r13
    rax = v7929;

    // 0x1408e84d5: mov rax, qword ptr [rbp - 0x70]
    rax = v4434;

    // 0x1408e84e3: imul rax, rcx
    rax = t331;

    // 0x1408e84e7: add rax, r12
    rax = t332;

    // 0x1408e84ea: add rax, qword ptr [rbp - 0x28]
    rax = t333;

    // 0x1408e84ee: add rax, qword ptr [rbp - 0x20]
    rax = t334;

    // 0x1408e84f2: add rax, r14
    rax = v7980;

    // 0x1408e84f5: add rax, rbx
    rax = v7988;

    // 0x1408e84f8: add rax, r15
    rax = v7996;

    // 0x1408e84fb: add rax, rdi
    rax = v8004;

    // 0x1408e8508: add rcx, rax
    rcx = t335;

    // 0x1408e850b: add rcx, qword ptr [rbp - 0x38]
    rcx = t336;

    // 0x1408e850f: mov r12, r11
    r12 = v7731;

    // 0x1408e8519: pop rbp
    rbp = v2057;

    // 0x14045540d: mov rsp, r12
    rsp = v8038;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7023;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7036;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6592;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7060;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7199;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7723;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7778;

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
    rbx = v7840;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7859;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14045541d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t337;
    *(uint8_t*)0x7fff001fee4e = t338;
    *(uint8_t*)0x7fff001fee4d = t339;
    *(uint8_t*)0x7fff001fee4c = t340;
    *(uint8_t*)0x7fff001fee4b = t341;
    *(uint8_t*)0x7fff001fee4a = t342;
    *(uint8_t*)0x7fff001fee49 = t343;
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
    *(uint8_t*)0x7fff001fee77 = t344;
    *(uint8_t*)0x7fff001fee76 = t345;
    *(uint8_t*)0x7fff001fee75 = t346;
    *(uint8_t*)0x7fff001fee74 = t347;
    *(uint8_t*)0x7fff001fee73 = t348;
    *(uint8_t*)0x7fff001fee72 = t349;
    *(uint8_t*)0x7fff001fee71 = t350;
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
    *(uint8_t*)0x7fff001fee97 = t351;
    *(uint8_t*)0x7fff001fee96 = t352;
    *(uint8_t*)0x7fff001fee95 = t353;
    *(uint8_t*)0x7fff001fee94 = t354;
    *(uint8_t*)0x7fff001fee93 = t355;
    *(uint8_t*)0x7fff001fee92 = t356;
    *(uint8_t*)0x7fff001fee91 = t357;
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
    *(uint8_t*)0x7fff001feecf = t358;
    *(uint8_t*)0x7fff001feece = t359;
    *(uint8_t*)0x7fff001feecd = t360;
    *(uint8_t*)0x7fff001feecc = t361;
    *(uint8_t*)0x7fff001feecb = t362;
    *(uint8_t*)0x7fff001feeca = t363;
    *(uint8_t*)0x7fff001feec9 = t364;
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
    *(uint8_t*)0x7fff001fee27 = t365;
    *(uint8_t*)0x7fff001fee26 = t366;
    *(uint8_t*)0x7fff001fee25 = t367;
    *(uint8_t*)0x7fff001fee24 = t368;
    *(uint8_t*)0x7fff001fee23 = t369;
    *(uint8_t*)0x7fff001fee22 = t370;
    *(uint8_t*)0x7fff001fee21 = t371;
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
    *(uint8_t*)0x7fff001fef2f = t372;
    *(uint8_t*)0x7fff001fef2e = t373;
    *(uint8_t*)0x7fff001fef2d = t374;
    *(uint8_t*)0x7fff001fef2c = t375;
    *(uint8_t*)0x7fff001fef2b = t376;
    *(uint8_t*)0x7fff001fef2a = t377;
    *(uint8_t*)0x7fff001fef29 = t378;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t379;
    *(uint8_t*)0x7fff001fef3e = t380;
    *(uint8_t*)0x7fff001fef3d = t381;
    *(uint8_t*)0x7fff001fef3c = t382;
    *(uint8_t*)0x7fff001fef3b = t383;
    *(uint8_t*)0x7fff001fef3a = t384;
    *(uint8_t*)0x7fff001fef39 = t385;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t386;
    *(uint8_t*)0x7fff001fef46 = t387;
    *(uint8_t*)0x7fff001fef45 = t388;
    *(uint8_t*)0x7fff001fef44 = t389;
    *(uint8_t*)0x7fff001fef43 = t390;
    *(uint8_t*)0x7fff001fef42 = t391;
    *(uint8_t*)0x7fff001fef41 = t392;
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
    *(uint8_t*)0x7fff001fef67 = t393;
    *(uint8_t*)0x7fff001fef66 = t394;
    *(uint8_t*)0x7fff001fef65 = t395;
    *(uint8_t*)0x7fff001fef64 = t396;
    *(uint8_t*)0x7fff001fef63 = t397;
    *(uint8_t*)0x7fff001fef62 = t398;
    *(uint8_t*)0x7fff001fef61 = t399;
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
    *(uint8_t*)0x7fff001fef97 = t400;
    *(uint8_t*)0x7fff001fef96 = t401;
    *(uint8_t*)0x7fff001fef95 = t402;
    *(uint8_t*)0x7fff001fef94 = t403;
    *(uint8_t*)0x7fff001fef93 = t404;
    *(uint8_t*)0x7fff001fef92 = t405;
    *(uint8_t*)0x7fff001fef91 = t406;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t407;
    *(uint8_t*)0x7fff001fef9e = t408;
    *(uint8_t*)0x7fff001fef9d = t409;
    *(uint8_t*)0x7fff001fef9c = t410;
    *(uint8_t*)0x7fff001fef9b = t411;
    *(uint8_t*)0x7fff001fef9a = t412;
    *(uint8_t*)0x7fff001fef99 = t413;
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
    *(uint8_t*)0x7fff001fefb7 = t414;
    *(uint8_t*)0x7fff001fefb6 = t415;
    *(uint8_t*)0x7fff001fefb5 = t416;
    *(uint8_t*)0x7fff001fefb4 = t417;
    *(uint8_t*)0x7fff001fefb3 = t418;
    *(uint8_t*)0x7fff001fefb2 = t419;
    *(uint8_t*)0x7fff001fefb1 = t420;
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

    // 0x140487e7d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140ed69fb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140ed6a0c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1408e74b5: push rbp
    *(uint8_t*)0x7fff001fee37 = t393;
    *(uint8_t*)0x7fff001fee36 = t394;
    *(uint8_t*)0x7fff001fee35 = t395;
    *(uint8_t*)0x7fff001fee34 = t396;
    *(uint8_t*)0x7fff001fee33 = t397;
    *(uint8_t*)0x7fff001fee32 = t398;
    *(uint8_t*)0x7fff001fee31 = t399;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1408e74d0: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x1408e74e6: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd87299e967460b13;

    // 0x1408e74f9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd87299e967460b14;

    // 0x1408e7547: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t421;
    *(uint8_t*)0x7fff001fed26 = t422;
    *(uint8_t*)0x7fff001fed25 = t423;
    *(uint8_t*)0x7fff001fed24 = t424;
    *(uint8_t*)0x7fff001fed23 = t425;
    *(uint8_t*)0x7fff001fed22 = t426;
    *(uint8_t*)0x7fff001fed21 = t427;
    *(uint64_t*)0x7fff001fed20 = v2893;

    // 0x1408e7572: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v2842;

    // 0x1408e7582: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x294926a8392c184e;

    // 0x1408e758c: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2973;

    // 0x1408e75b4: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x3e;
    *(uint8_t*)0x7fff001fedb6 = 0xad;
    *(uint8_t*)0x7fff001fedb5 = 0x38;
    *(uint8_t*)0x7fff001fedb4 = 0x7f;
    *(uint8_t*)0x7fff001fedb3 = 0xc7;
    *(uint8_t*)0x7fff001fedb2 = 0x3c;
    *(uint8_t*)0x7fff001fedb1 = 0x7a;
    *(uint64_t*)0x7fff001fedb0 = v3023;

    // 0x1408e75bd: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t428;
    *(uint8_t*)0x7fff001fedde = t429;
    *(uint8_t*)0x7fff001feddd = t430;
    *(uint8_t*)0x7fff001feddc = t431;
    *(uint8_t*)0x7fff001feddb = t432;
    *(uint8_t*)0x7fff001fedda = t433;
    *(uint8_t*)0x7fff001fedd9 = t434;
    *(uint64_t*)0x7fff001fedd8 = v3036;

    // 0x1408e75c6: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t435;
    *(uint8_t*)0x7fff001fee0e = t436;
    *(uint8_t*)0x7fff001fee0d = t437;
    *(uint8_t*)0x7fff001fee0c = t438;
    *(uint8_t*)0x7fff001fee0b = t439;
    *(uint8_t*)0x7fff001fee0a = t440;
    *(uint8_t*)0x7fff001fee09 = t441;
    *(uint64_t*)0x7fff001fee08 = v3049;

    // 0x1408e75cf: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t442;
    *(uint8_t*)0x7fff001fee1e = t443;
    *(uint8_t*)0x7fff001fee1d = t444;
    *(uint8_t*)0x7fff001fee1c = t445;
    *(uint8_t*)0x7fff001fee1b = t446;
    *(uint8_t*)0x7fff001fee1a = t447;
    *(uint8_t*)0x7fff001fee19 = t448;
    *(uint64_t*)0x7fff001fee18 = v3062;

    // 0x1408e75db: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t449;
    *(uint8_t*)0x7fff001fee16 = t450;
    *(uint8_t*)0x7fff001fee15 = t451;
    *(uint8_t*)0x7fff001fee14 = t452;
    *(uint8_t*)0x7fff001fee13 = t453;
    *(uint8_t*)0x7fff001fee12 = t454;
    *(uint8_t*)0x7fff001fee11 = t455;
    *(uint64_t*)0x7fff001fee10 = v3075;

    // 0x1408e75e7: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t456;
    *(uint8_t*)0x7fff001fed36 = t457;
    *(uint8_t*)0x7fff001fed35 = t458;
    *(uint8_t*)0x7fff001fed34 = t459;
    *(uint8_t*)0x7fff001fed33 = t460;
    *(uint8_t*)0x7fff001fed32 = t461;
    *(uint8_t*)0x7fff001fed31 = t462;
    *(uint64_t*)0x7fff001fed30 = v3088;

    // 0x1408e75fe: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t463;
    *(uint8_t*)0x7fff001fedbe = t464;
    *(uint8_t*)0x7fff001fedbd = t465;
    *(uint8_t*)0x7fff001fedbc = t466;
    *(uint8_t*)0x7fff001fedbb = t467;
    *(uint8_t*)0x7fff001fedba = t468;
    *(uint8_t*)0x7fff001fedb9 = t469;
    *(uint64_t*)0x7fff001fedb8 = v3103;

    // 0x1408e760a: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t470;
    *(uint8_t*)0x7fff001fed4e = t471;
    *(uint8_t*)0x7fff001fed4d = t472;
    *(uint8_t*)0x7fff001fed4c = t473;
    *(uint8_t*)0x7fff001fed4b = t474;
    *(uint8_t*)0x7fff001fed4a = t475;
    *(uint8_t*)0x7fff001fed49 = t476;
    *(uint64_t*)0x7fff001fed48 = v3116;

    // 0x1408e7619: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t477;
    *(uint8_t*)0x7fff001fed7e = t478;
    *(uint8_t*)0x7fff001fed7d = t479;
    *(uint8_t*)0x7fff001fed7c = t480;
    *(uint8_t*)0x7fff001fed7b = t481;
    *(uint8_t*)0x7fff001fed7a = t482;
    *(uint8_t*)0x7fff001fed79 = t483;
    *(uint64_t*)0x7fff001fed78 = v3129;

    // 0x1408e7624: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3142;

    // 0x1408e762c: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3155;

    // 0x1408e7646: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe4c45e746b0dac0e;

    // 0x1408e764f: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3197;

    // 0x1408e7663: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x94;
    *(uint8_t*)0x7fff001fedee = 0xaa;
    *(uint8_t*)0x7fff001feded = 0x6c;
    *(uint8_t*)0x7fff001fedec = 0xf5;
    *(uint8_t*)0x7fff001fedeb = 0x55;
    *(uint8_t*)0x7fff001fedea = 0x99;
    *(uint8_t*)0x7fff001fede9 = 0xa5;
    *(uint64_t*)0x7fff001fede8 = v2807;

    // 0x1408e768e: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v3279;

    // 0x1408e76b0: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3101;

    // 0x1408e7714: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3441;

    // 0x1408e7728: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x1408e7777: cmp r13, r14
    *(bytes<0>*)<sym> = v3382;

    // 0x1408e7797: cmp rdi, r14
    *(bytes<0>*)<sym> = v3478;

    // 0x1408e77b0: cmp r9, r12
    *(bytes<0>*)<sym> = v3494;

    // 0x1408e77c3: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408e786a: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408e7873: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408e7885: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x1;
    *(uint8_t*)0x7fff001fed3e = 0x3e;
    *(uint8_t*)0x7fff001fed3d = 0xc3;
    *(uint8_t*)0x7fff001fed3c = 0x88;
    *(uint8_t*)0x7fff001fed3b = 0x35;
    *(uint8_t*)0x7fff001fed3a = 0x5d;
    *(uint8_t*)0x7fff001fed39 = 0xe0;
    *(uint64_t*)0x7fff001fed38 = v3952;

    // 0x1408e788f: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0xfe;
    *(uint8_t*)0x7fff001fed5e = 0x35;
    *(uint8_t*)0x7fff001fed5d = 0x73;
    *(uint8_t*)0x7fff001fed5c = 0x3f;
    *(uint8_t*)0x7fff001fed5b = 0x51;
    *(uint8_t*)0x7fff001fed5a = 0xdf;
    *(uint8_t*)0x7fff001fed59 = 0x71;
    *(uint64_t*)0x7fff001fed58 = v3731;

    // 0x1408e78d7: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0xfe;
    *(uint8_t*)0x7fff001fed66 = 0x35;
    *(uint8_t*)0x7fff001fed65 = 0x73;
    *(uint8_t*)0x7fff001fed64 = 0x3f;
    *(uint8_t*)0x7fff001fed63 = 0x51;
    *(uint8_t*)0x7fff001fed62 = 0xdf;
    *(uint8_t*)0x7fff001fed61 = 0x71;
    *(uint64_t*)0x7fff001fed60 = v4056;

    // 0x1408e79bb: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t484;
    *(uint8_t*)0x7fff001fed8e = t485;
    *(uint8_t*)0x7fff001fed8d = t486;
    *(uint8_t*)0x7fff001fed8c = t487;
    *(uint8_t*)0x7fff001fed8b = t488;
    *(uint8_t*)0x7fff001fed8a = t489;
    *(uint8_t*)0x7fff001fed89 = t490;
    *(uint64_t*)0x7fff001fed88 = v4317;

    // 0x1408e7a11: cmp r9, rcx
    *(bytes<0>*)<sym> = t491;

    // 0x1408e7a1c: and ecx, esi
    *(bytes<0>*)<sym> = t492;

    // 0x1408e7a21: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t493;
    *(uint8_t*)0x7fff001fedc6 = t494;
    *(uint8_t*)0x7fff001fedc5 = t495;
    *(uint8_t*)0x7fff001fedc4 = t496;
    *(uint8_t*)0x7fff001fedc3 = t497;
    *(uint8_t*)0x7fff001fedc2 = t498;
    *(uint8_t*)0x7fff001fedc1 = t499;
    *(uint64_t*)0x7fff001fedc0 = v4434;

    // 0x1408e7b16: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v4721;

    // 0x1408e7b36: and ecx, r9d
    *(bytes<0>*)<sym> = t500;

    // 0x1408e7b3c: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t501;
    *(uint8_t*)0x7fff001fed96 = t502;
    *(uint8_t*)0x7fff001fed95 = t503;
    *(uint8_t*)0x7fff001fed94 = t504;
    *(uint8_t*)0x7fff001fed93 = t505;
    *(uint8_t*)0x7fff001fed92 = t506;
    *(uint8_t*)0x7fff001fed91 = t507;
    *(uint64_t*)0x7fff001fed90 = v4765;

    // 0x1408e7c85: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v5159;

    // 0x1408e7ccc: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t508;
    *(uint8_t*)0x7fff001fed6e = t509;
    *(uint8_t*)0x7fff001fed6d = t510;
    *(uint8_t*)0x7fff001fed6c = t511;
    *(uint8_t*)0x7fff001fed6b = t512;
    *(uint8_t*)0x7fff001fed6a = t513;
    *(uint8_t*)0x7fff001fed69 = t514;
    *(uint64_t*)0x7fff001fed68 = v5245;

    // 0x1408e7da7: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5187;

    // 0x1408e7dd3: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5530;

    // 0x1408e7e1c: cmp r15, rcx
    *(bytes<0>*)<sym> = t515;

    // 0x1408e7e5c: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t516;
    *(uint8_t*)0x7fff001fed76 = t517;
    *(uint8_t*)0x7fff001fed75 = t518;
    *(uint8_t*)0x7fff001fed74 = t519;
    *(uint8_t*)0x7fff001fed73 = t520;
    *(uint8_t*)0x7fff001fed72 = t521;
    *(uint8_t*)0x7fff001fed71 = t522;
    *(uint64_t*)0x7fff001fed70 = v5695;

    // 0x1408e7e97: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5644;

    // 0x1408e7ea1: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t523;
    *(uint8_t*)0x7fff001fedfe = t524;
    *(uint8_t*)0x7fff001fedfd = t525;
    *(uint8_t*)0x7fff001fedfc = t526;
    *(uint8_t*)0x7fff001fedfb = t527;
    *(uint8_t*)0x7fff001fedfa = t528;
    *(uint8_t*)0x7fff001fedf9 = t529;
    *(uint64_t*)0x7fff001fedf8 = v5798;

    // 0x1408e7edc: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t530;
    *(uint8_t*)0x7fff001fee06 = t531;
    *(uint8_t*)0x7fff001fee05 = t532;
    *(uint8_t*)0x7fff001fee04 = t533;
    *(uint8_t*)0x7fff001fee03 = t534;
    *(uint8_t*)0x7fff001fee02 = t535;
    *(uint8_t*)0x7fff001fee01 = t536;
    *(uint64_t*)0x7fff001fee00 = v5860;

    // 0x1408e7f32: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t537;
    *(uint8_t*)0x7fff001fedde = t538;
    *(uint8_t*)0x7fff001feddd = t539;
    *(uint8_t*)0x7fff001feddc = t540;
    *(uint8_t*)0x7fff001feddb = t541;
    *(uint8_t*)0x7fff001fedda = t542;
    *(uint8_t*)0x7fff001fedd9 = t543;
    *(uint64_t*)0x7fff001fedd8 = v6024;

    // 0x1408e7f3a: mov ecx, eax
    *(bytes<0>*)<sym> = t544;

    // 0x1408e7f40: and ecx, r15d
    *(bytes<0>*)<sym> = t545;

    // 0x1408e7f43: add ecx, ecx
    *(bytes<0>*)<sym> = t546;

    // 0x1408e7f45: lea r9d, [rax + r15]
    *(bytes<0>*)<sym> = t547;

    // 0x1408e7f4f: sub r9d, ecx
    *(bytes<0>*)<sym> = t548;

    // 0x1408e7f60: and ecx, esi
    *(bytes<0>*)<sym> = t549;

    // 0x1408e7f68: mov esi, r15d
    *(bytes<0>*)<sym> = t550;

    // 0x1408e7f6b: and esi, r10d
    *(bytes<0>*)<sym> = t551;

    // 0x1408e7f6e: and eax, r10d
    *(bytes<0>*)<sym> = t552;

    // 0x1408e7f71: and r9d, r10d
    *(bytes<0>*)<sym> = t553;

    // 0x1408e7f82: lea edi, [r8 + r13]
    *(bytes<0>*)<sym> = t554;

    // 0x1408e7f86: and r13d, r10d
    *(bytes<0>*)<sym> = t555;

    // 0x1408e7f8b: cmp esi, eax
    *(bytes<0>*)<sym> = t556;

    // 0x1408e7f92: cmp r9d, eax
    *(bytes<0>*)<sym> = t557;

    // 0x1408e7f99: add edi, ebx
    *(bytes<0>*)<sym> = t558;

    // 0x1408e7f9e: sub edi, ecx
    *(bytes<0>*)<sym> = t559;

    // 0x1408e7fa0: sub edi, esi
    *(bytes<0>*)<sym> = t560;

    // 0x1408e7fba: and edx, edi
    *(bytes<0>*)<sym> = t561;

    // 0x1408e7fbc: and r11d, r10d
    *(bytes<0>*)<sym> = t562;

    // 0x1408e7fbf: and r14d, r10d
    *(bytes<0>*)<sym> = t563;

    // 0x1408e7fd2: cmp r13d, r11d
    *(bytes<0>*)<sym> = t564;

    // 0x1408e7fd8: add r8d, ebx
    *(bytes<0>*)<sym> = t565;

    // 0x1408e7fde: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = t566;

    // 0x1408e7fe9: and r13d, ebx
    *(bytes<0>*)<sym> = t567;

    // 0x1408e7fec: or r13d, eax
    *(bytes<0>*)<sym> = t568;

    // 0x1408e7ff1: cmp r14d, r11d
    *(bytes<0>*)<sym> = t569;

    // 0x1408e7ff7: add ecx, esi
    *(bytes<0>*)<sym> = t570;

    // 0x1408e7ff9: neg ecx
    *(bytes<0>*)<sym> = t571;

    // 0x1408e7ffd: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t572;

    // 0x1408e8006: and ebx, esi
    *(bytes<0>*)<sym> = t573;

    // 0x1408e8008: or ebx, eax
    *(bytes<0>*)<sym> = t574;

    // 0x1408e800a: add ebx, edx
    *(bytes<0>*)<sym> = t575;

    // 0x1408e800c: add r12d, edi
    *(bytes<0>*)<sym> = t576;

    // 0x1408e800f: add r12d, r13d
    *(bytes<0>*)<sym> = t577;

    // 0x1408e8012: sub r12d, ebx
    *(bytes<0>*)<sym> = t578;

    // 0x1408e808f: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t579;
    *(uint8_t*)0x7fff001fee1e = t580;
    *(uint8_t*)0x7fff001fee1d = t581;
    *(uint8_t*)0x7fff001fee1c = t582;
    *(uint8_t*)0x7fff001fee1b = t583;
    *(uint8_t*)0x7fff001fee1a = t584;
    *(uint8_t*)0x7fff001fee19 = t585;
    *(uint64_t*)0x7fff001fee18 = v6570;

    // 0x1408e80aa: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6620;

    // 0x1408e80bc: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t586;
    *(uint8_t*)0x7fff001fee0e = t587;
    *(uint8_t*)0x7fff001fee0d = t588;
    *(uint8_t*)0x7fff001fee0c = t589;
    *(uint8_t*)0x7fff001fee0b = t590;
    *(uint8_t*)0x7fff001fee0a = t591;
    *(uint8_t*)0x7fff001fee09 = t592;
    *(uint64_t*)0x7fff001fee08 = v6652;

    // 0x1408e80ca: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t593;
    *(uint8_t*)0x7fff001fee16 = t594;
    *(uint8_t*)0x7fff001fee15 = t595;
    *(uint8_t*)0x7fff001fee14 = t596;
    *(uint8_t*)0x7fff001fee13 = t597;
    *(uint8_t*)0x7fff001fee12 = t598;
    *(uint8_t*)0x7fff001fee11 = t599;
    *(uint64_t*)0x7fff001fee10 = v6683;

    // 0x1408e80dc: or edx, r12d
    *(bytes<0>*)<sym> = t600;

    // 0x1408e80df: lea eax, [r14 + r12]
    *(bytes<0>*)<sym> = t600;

    // 0x1408e80e7: mov r8d, r12d
    *(bytes<0>*)<sym> = t600;

    // 0x1408e80ea: and r8d, r10d
    *(bytes<0>*)<sym> = t601;

    // 0x1408e80ed: and edi, r10d
    *(bytes<0>*)<sym> = t602;

    // 0x1408e8101: mov ebx, esi
    *(bytes<0>*)<sym> = t603;

    // 0x1408e8103: and ebx, r10d
    *(bytes<0>*)<sym> = t604;

    // 0x1408e8106: lea r9d, [r11 + rsi]
    *(bytes<0>*)<sym> = t603;

    // 0x1408e810a: or esi, r11d
    *(bytes<0>*)<sym> = t603;

    // 0x1408e810f: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408e8118: cmp eax, edi
    *(bytes<0>*)<sym> = t605;

    // 0x1408e8124: and r13d, r10d
    *(bytes<0>*)<sym> = t606;

    // 0x1408e812a: sub r9d, r8d
    *(bytes<0>*)<sym> = t607;

    // 0x1408e812d: and r10d, r9d
    *(bytes<0>*)<sym> = t608;

    // 0x1408e813b: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v6886;

    // 0x1408e8146: or edi, r12d
    *(bytes<0>*)<sym> = t609;

    // 0x1408e814c: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408e8168: mov qword ptr [r15 + rbx], r14
    *(uint8_t*)0x7fff001ff00f = 0xfe;
    *(uint8_t*)0x7fff001ff00e = 0x35;
    *(uint8_t*)0x7fff001ff00d = 0x73;
    *(uint8_t*)0x7fff001ff00c = 0x3f;
    *(uint8_t*)0x7fff001ff00b = 0x51;
    *(uint8_t*)0x7fff001ff00a = 0xdf;
    *(uint8_t*)0x7fff001ff009 = 0x71;
    *(uint64_t*)0x7fff001ff008 = v6942;

    // 0x1408e8171: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408e8182: cmp r10d, r13d
    *(bytes<0>*)<sym> = t610;

    // 0x1408e8190: mov qword ptr [r9], r10
    *(uint8_t*)0x7fff001fee47 = t611;
    *(uint8_t*)0x7fff001fee46 = t612;
    *(uint8_t*)0x7fff001fee45 = t613;
    *(uint8_t*)0x7fff001fee44 = t614;
    *(uint8_t*)0x7fff001fee43 = t615;
    *(uint8_t*)0x7fff001fee42 = t616;
    *(uint8_t*)0x7fff001fee41 = t617;
    *(uint64_t*)0x7fff001fee40 = v7010;

    // 0x1408e8197: mov qword ptr [r9 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t618;
    *(uint8_t*)0x7fff001fee4e = t619;
    *(uint8_t*)0x7fff001fee4d = t620;
    *(uint8_t*)0x7fff001fee4c = t621;
    *(uint8_t*)0x7fff001fee4b = t622;
    *(uint8_t*)0x7fff001fee4a = t623;
    *(uint8_t*)0x7fff001fee49 = t624;
    *(uint64_t*)0x7fff001fee48 = v7023;

    // 0x1408e819f: mov qword ptr [r9 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t625;
    *(uint8_t*)0x7fff001fee76 = t626;
    *(uint8_t*)0x7fff001fee75 = t627;
    *(uint8_t*)0x7fff001fee74 = t628;
    *(uint8_t*)0x7fff001fee73 = t629;
    *(uint8_t*)0x7fff001fee72 = t630;
    *(uint8_t*)0x7fff001fee71 = t631;
    *(uint64_t*)0x7fff001fee70 = v7036;

    // 0x1408e81a3: mov qword ptr [r9 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t632;
    *(uint8_t*)0x7fff001fee96 = t633;
    *(uint8_t*)0x7fff001fee95 = t634;
    *(uint8_t*)0x7fff001fee94 = t635;
    *(uint8_t*)0x7fff001fee93 = t636;
    *(uint8_t*)0x7fff001fee92 = t637;
    *(uint8_t*)0x7fff001fee91 = t638;
    *(uint64_t*)0x7fff001fee90 = v6592;

    // 0x1408e81ab: mov qword ptr [r9 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t639;
    *(uint8_t*)0x7fff001feece = t640;
    *(uint8_t*)0x7fff001feecd = t641;
    *(uint8_t*)0x7fff001feecc = t642;
    *(uint8_t*)0x7fff001feecb = t643;
    *(uint8_t*)0x7fff001feeca = t644;
    *(uint8_t*)0x7fff001feec9 = t645;
    *(uint64_t*)0x7fff001feec8 = v7060;

    // 0x1408e81b5: add esi, r8d
    *(bytes<0>*)<sym> = t646;

    // 0x1408e81b8: neg esi
    *(bytes<0>*)<sym> = t647;

    // 0x1408e81bc: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = t648;

    // 0x1408e81c5: and ecx, r8d
    *(bytes<0>*)<sym> = t649;

    // 0x1408e81c8: or ecx, edx
    *(bytes<0>*)<sym> = t650;

    // 0x1408e81ca: add ecx, edi
    *(bytes<0>*)<sym> = t651;

    // 0x1408e81d0: add edx, r12d
    *(bytes<0>*)<sym> = t609;

    // 0x1408e81d5: sub edx, ecx
    *(bytes<0>*)<sym> = t652;

    // 0x1408e81fd: mov qword ptr [r9 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t653;
    *(uint8_t*)0x7fff001fef2e = t654;
    *(uint8_t*)0x7fff001fef2d = t655;
    *(uint8_t*)0x7fff001fef2c = t656;
    *(uint8_t*)0x7fff001fef2b = t657;
    *(uint8_t*)0x7fff001fef2a = t658;
    *(uint8_t*)0x7fff001fef29 = t659;
    *(uint64_t*)0x7fff001fef28 = v7199;

    // 0x1408e823e: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7252;

    // 0x1408e829c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t660;
    *(uint8_t*)0x7fff001fee0e = t661;
    *(uint8_t*)0x7fff001fee0d = t662;
    *(uint8_t*)0x7fff001fee0c = t663;
    *(uint8_t*)0x7fff001fee0b = t664;
    *(uint8_t*)0x7fff001fee0a = t665;
    *(uint8_t*)0x7fff001fee09 = t666;
    *(uint64_t*)0x7fff001fee08 = v7335;

    // 0x1408e82bb: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t667;
    *(uint8_t*)0x7fff001fee16 = t668;
    *(uint8_t*)0x7fff001fee15 = t669;
    *(uint8_t*)0x7fff001fee14 = t670;
    *(uint8_t*)0x7fff001fee13 = t671;
    *(uint8_t*)0x7fff001fee12 = t672;
    *(uint8_t*)0x7fff001fee11 = t673;
    *(uint64_t*)0x7fff001fee10 = v7368;

    // 0x1408e82f6: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7425;

    // 0x1408e8357: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = t674;
    *(uint8_t*)0x7fff001fee2e = t675;
    *(uint8_t*)0x7fff001fee2d = t676;
    *(uint8_t*)0x7fff001fee2c = t677;
    *(uint8_t*)0x7fff001fee2b = t678;
    *(uint8_t*)0x7fff001fee2a = t679;
    *(uint8_t*)0x7fff001fee29 = t680;
    *(uint64_t*)0x7fff001fee28 = v7533;

    // 0x1408e8404: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t681;
    *(uint8_t*)0x7fff001fef36 = t682;
    *(uint8_t*)0x7fff001fef35 = t683;
    *(uint8_t*)0x7fff001fef34 = t684;
    *(uint8_t*)0x7fff001fef33 = t685;
    *(uint8_t*)0x7fff001fef32 = t686;
    *(uint8_t*)0x7fff001fef31 = t687;
    *(uint64_t*)0x7fff001fef30 = v7723;

    // 0x1408e8446: mov qword ptr [r11 + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t688;
    *(uint8_t*)0x7fff001fef46 = t689;
    *(uint8_t*)0x7fff001fef45 = t690;
    *(uint8_t*)0x7fff001fef44 = t691;
    *(uint8_t*)0x7fff001fef43 = t692;
    *(uint8_t*)0x7fff001fef42 = t693;
    *(uint8_t*)0x7fff001fef41 = t694;
    *(uint64_t*)0x7fff001fef40 = v7778;

    // 0x1408e8483: mov qword ptr [r11 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t695;
    *(uint8_t*)0x7fff001fef96 = t696;
    *(uint8_t*)0x7fff001fef95 = t697;
    *(uint8_t*)0x7fff001fef94 = t698;
    *(uint8_t*)0x7fff001fef93 = t699;
    *(uint8_t*)0x7fff001fef92 = t700;
    *(uint8_t*)0x7fff001fef91 = t701;
    *(uint64_t*)0x7fff001fef90 = v7840;

    // 0x1408e848e: mov qword ptr [r11 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t702;
    *(uint8_t*)0x7fff001fefb6 = t703;
    *(uint8_t*)0x7fff001fefb5 = t704;
    *(uint8_t*)0x7fff001fefb4 = t705;
    *(uint8_t*)0x7fff001fefb3 = t706;
    *(uint8_t*)0x7fff001fefb2 = t707;
    *(uint8_t*)0x7fff001fefb1 = t708;
    *(uint64_t*)0x7fff001fefb0 = v7859;

    // 0x1408e84a5: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t709;
    *(uint8_t*)0x7fff001fefde = t710;
    *(uint8_t*)0x7fff001fefdd = t711;
    *(uint8_t*)0x7fff001fefdc = t712;
    *(uint8_t*)0x7fff001fefdb = t713;
    *(uint8_t*)0x7fff001fefda = t714;
    *(uint8_t*)0x7fff001fefd9 = t715;
    *(uint64_t*)0x7fff001fefd8 = v7888;

    // 0x1408e84ce: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t716;
    *(uint8_t*)0x7fff001fefe6 = t717;
    *(uint8_t*)0x7fff001fefe5 = t718;
    *(uint8_t*)0x7fff001fefe4 = t719;
    *(uint8_t*)0x7fff001fefe3 = t720;
    *(uint8_t*)0x7fff001fefe2 = t721;
    *(uint8_t*)0x7fff001fefe1 = t722;
    *(uint64_t*)0x7fff001fefe0 = v7937;

    // 0x140455410: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x54;
    *(uint64_t*)0x7fff001fee38 = 0x140455415;

    // 0x14045541d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x54;
    *(uint64_t*)0x7fff001feff8 = 0x140455421;

    // 0xfe35733f51df717f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t723;
    *(uint8_t*)0xfe35733f51df717f = t723;

    // 0xfe35733f51df7181: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t724;
    *(uint8_t*)0xfe35733f51df717f = t724;

    // 0xfe35733f51df7183: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t725;
    *(uint8_t*)0xfe35733f51df717f = t725;

    // 0xfe35733f51df7185: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t726;
    *(uint8_t*)0xfe35733f51df717f = t726;

    // 0xfe35733f51df7187: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t727;
    *(uint8_t*)0xfe35733f51df717f = t727;

    // 0xfe35733f51df7189: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t728;
    *(uint8_t*)0xfe35733f51df717f = t728;

    // 0xfe35733f51df718b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t729;
    *(uint8_t*)0xfe35733f51df717f = t729;

    // 0xfe35733f51df718d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t730;
    *(uint8_t*)0xfe35733f51df717f = t730;

    // 0xfe35733f51df718f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t731;
    *(uint8_t*)0xfe35733f51df717f = t731;

    // 0xfe35733f51df7191: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t732;
    *(uint8_t*)0xfe35733f51df717f = t732;

    // 0xfe35733f51df7193: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t733;
    *(uint8_t*)0xfe35733f51df717f = t733;

    // 0xfe35733f51df7195: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t734;
    *(uint8_t*)0xfe35733f51df717f = t734;

    // 0xfe35733f51df7197: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t735;
    *(uint8_t*)0xfe35733f51df717f = t735;

    // 0xfe35733f51df7199: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t736;
    *(uint8_t*)0xfe35733f51df717f = t736;

    // 0xfe35733f51df719b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t737;
    *(uint8_t*)0xfe35733f51df717f = t737;

    // 0xfe35733f51df719d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t738;
    *(uint8_t*)0xfe35733f51df717f = t738;

    // 0xfe35733f51df719f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t739;
    *(uint8_t*)0xfe35733f51df717f = t739;

    // 0xfe35733f51df71a1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t740;
    *(uint8_t*)0xfe35733f51df717f = t740;

    // 0xfe35733f51df71a3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t741;
    *(uint8_t*)0xfe35733f51df717f = t741;

    // 0xfe35733f51df71a5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t742;
    *(uint8_t*)0xfe35733f51df717f = t742;

    // 0xfe35733f51df71a7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t743;
    *(uint8_t*)0xfe35733f51df717f = t743;

    // 0xfe35733f51df71a9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t744;
    *(uint8_t*)0xfe35733f51df717f = t744;

    // 0xfe35733f51df71ab: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t745;
    *(uint8_t*)0xfe35733f51df717f = t745;

    // 0xfe35733f51df71ad: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t746;
    *(uint8_t*)0xfe35733f51df717f = t746;

    // 0xfe35733f51df71af: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t747;
    *(uint8_t*)0xfe35733f51df717f = t747;

    // 0xfe35733f51df71b1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t748;
    *(uint8_t*)0xfe35733f51df717f = t748;

    // 0xfe35733f51df71b3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t749;
    *(uint8_t*)0xfe35733f51df717f = t749;

    // 0xfe35733f51df71b5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t750;
    *(uint8_t*)0xfe35733f51df717f = t750;

    // 0xfe35733f51df71b7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t751;
    *(uint8_t*)0xfe35733f51df717f = t751;

    // 0xfe35733f51df71b9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t752;
    *(uint8_t*)0xfe35733f51df717f = t752;

    // 0xfe35733f51df71bb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t753;
    *(uint8_t*)0xfe35733f51df717f = t753;

    // 0xfe35733f51df71bd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t754;
    *(uint8_t*)0xfe35733f51df717f = t754;

    // 0xfe35733f51df71bf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t755;
    *(uint8_t*)0xfe35733f51df717f = t755;

    // 0xfe35733f51df71c1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t756;
    *(uint8_t*)0xfe35733f51df717f = t756;

    // 0xfe35733f51df71c3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t757;
    *(uint8_t*)0xfe35733f51df717f = t757;

    // 0xfe35733f51df71c5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t758;
    *(uint8_t*)0xfe35733f51df717f = t758;

    // 0xfe35733f51df71c7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t759;
    *(uint8_t*)0xfe35733f51df717f = t759;

    // 0xfe35733f51df71c9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t760;
    *(uint8_t*)0xfe35733f51df717f = t760;

    // 0xfe35733f51df71cb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t761;
    *(uint8_t*)0xfe35733f51df717f = t761;

    // 0xfe35733f51df71cd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t762;
    *(uint8_t*)0xfe35733f51df717f = t762;

    // 0xfe35733f51df71cf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t763;
    *(uint8_t*)0xfe35733f51df717f = t763;

    // 0xfe35733f51df71d1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t764;
    *(uint8_t*)0xfe35733f51df717f = t764;

    // 0xfe35733f51df71d3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t765;
    *(uint8_t*)0xfe35733f51df717f = t765;
```
