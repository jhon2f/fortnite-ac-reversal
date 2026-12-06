# Devirtualized pseudocode — chain driver_1403f5dfb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f5dfb` |
| seed | `0xa8110bcee06b3041` |
| insns_emulated | `3620` |
| expected_insns | `1003` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x48a3cba9b102c3ac` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 970 |
| raw mem_writes | 6320 |
| stmts after lifting | 2326 |
| constant-only writes before fold | 1150 |
| constant-only writes after fold  | 1150 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 560 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x48a3cba9b102aff4
   rcx = 0x16cf02de9838241a
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x48a3cba9b102c3ae
```

## CSE common sub-expressions

```
    t1 = (v3105 + v3235)
    t2 = (v4116 ^ v4112)
    t3 = (v4118 * v4112)
    t4 = (v4129 >> 0x3c)
    t5 = (v4138 >> 0x20)
    t6 = (v4140 >> (zext<64>(extract<7:0>(v4131)) & 0x3f))
    t7 = (v4147 ^ v4125)
    t8 = (v4163 ^ v4161)
    t9 = (v4165 * v4161)
   t10 = (v4176 >> 0x3c)
   t11 = (v4185 >> 0x20)
   t12 = (v4187 >> (zext<64>(extract<7:0>(v4178)) & 0x3f))
   t13 = (v4154 * v4112)
   t14 = (v4194 ^ v4172)
   t15 = (v4205 * v4161)
   t16 = (v4212 ^ v4201)
   t17 = (v4225 ^ v4223)
   t18 = (v4227 * v4223)
   t19 = (v4238 >> 0x3c)
   t20 = (v4247 >> 0x20)
   t21 = (v4249 >> (zext<64>(extract<7:0>(v4240)) & 0x3f))
   t22 = (v4263 + v4216)
   t23 = (v4256 ^ v4234)
   t24 = (v4273 * v4223)
   t25 = (v4280 ^ v4201)
   t26 = (v4291 ^ v4284)
   t27 = (v4302 ^ v4300)
   t28 = (v4304 * v4300)
   t29 = (v4315 >> 0x3c)
   t30 = (v4324 >> 0x20)
   t31 = (v4326 >> (zext<64>(extract<7:0>(v4317)) & 0x3f))
   t32 = (v4333 ^ v4311)
   t33 = (v4340 * v4300)
   t34 = (v4347 ^ v4201)
   t35 = (v4358 ^ v4351)
   t36 = (v4360 | v4293)
   t37 = concat(0x0, ((v4439 == 1) ? 0x1 : 0x0))
   t38 = (v4445 ^ v4443)
   t39 = (v4447 * v4443)
   t40 = (v4458 >> 0x3c)
   t41 = (v4467 >> 0x20)
   t42 = (v4469 >> (zext<64>(extract<7:0>(v4460)) & 0x3f))
   t43 = (v4476 ^ v4454)
   t44 = (v4483 * v4443)
   t45 = (v4490 ^ v4201)
   t46 = concat(0x0, ((v4509 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4515)
   t48 = (v4540 ^ v4536)
   t49 = (v4542 * v4536)
   t50 = (v4553 >> 0x3c)
   t51 = (v4562 >> 0x20)
   t52 = (v4564 >> (zext<64>(extract<7:0>(v4555)) & 0x3f))
   t53 = (v4571 ^ v4549)
   t54 = (v4587 ^ v4585)
   t55 = (v4589 * v4585)
   t56 = (v4600 >> 0x3c)
   t57 = (v4609 >> 0x20)
   t58 = (v4611 >> (zext<64>(extract<7:0>(v4602)) & 0x3f))
   t59 = (v4578 * v4536)
   t60 = (v4618 ^ v4596)
   t61 = (v4629 * v4585)
   t62 = (v4625 ^ v4636)
   t63 = (v4649 ^ v4647)
   t64 = (v4651 * v4647)
   t65 = (v4662 >> 0x3c)
   t66 = (v4671 >> 0x20)
   t67 = (v4673 >> (zext<64>(extract<7:0>(v4664)) & 0x3f))
   t68 = (v4687 ^ v4640)
   t69 = (v4680 ^ v4658)
   t70 = (v4696 * v4647)
   t71 = (v4703 ^ v4636)
   t72 = (v4714 ^ v4707)
   t73 = (v4716 | v4689)
   t74 = (v4732 ^ v4730)
   t75 = (v4736 * v4730)
   t76 = (v4747 >> 0x3c)
   t77 = (v4756 >> 0x20)
   t78 = (v4758 >> (zext<64>(extract<7:0>(v4749)) & 0x3f))
   t79 = (v4765 ^ v4743)
   t80 = (v4772 * v4730)
   t81 = (v4779 ^ v4636)
   t82 = (v4790 ^ v4783)
   t83 = (v4265 * v4523)
   t84 = (v4827 - v4799)
   t85 = (v4792 | v4723)
   t86 = concat(0x0, ((v4846 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v4852)
   t88 = (v4875 ^ v4873)
   t89 = (v4877 * v4873)
   t90 = (v4888 >> 0x3c)
   t91 = (v4897 >> 0x20)
   t92 = (v4899 >> (zext<64>(extract<7:0>(v4890)) & 0x3f))
   t93 = (v4906 ^ v4884)
   t94 = (v4913 * v4873)
   t95 = (v4920 ^ v4636)
   t96 = (v4837 + v4799)
   t97 = (v4924 - v4931)
   t98 = (v4947 + v4939)
   t99 = (v4949 * v4860)
  t100 = (v4957 + v4931)
  t101 = (v4973 ^ v4969)
  t102 = (v4975 * v4969)
  t103 = (v4986 >> 0x3c)
  t104 = (v4995 >> 0x20)
  t105 = (v4997 >> (zext<64>(extract<7:0>(v4988)) & 0x3f))
  t106 = (v5013 ^ v5011)
  t107 = (v5017 * v5011)
  t108 = (v5028 >> 0x3c)
  t109 = (v5037 >> 0x20)
  t110 = (v5039 >> (zext<64>(extract<7:0>(v5030)) & 0x3f))
  t111 = (v5004 ^ v4982)
  t112 = (v5053 * v4969)
  t113 = (v5046 ^ v5024)
  t114 = (v5064 * v5011)
  t115 = (v5060 ^ v5071)
  t116 = (v5082 ^ v5075)
  t117 = (v5093 ^ v5091)
  t118 = (v5095 * v5091)
  t119 = (v5106 >> 0x3c)
  t120 = (v5115 >> 0x20)
  t121 = (v5117 >> (zext<64>(extract<7:0>(v5108)) & 0x3f))
  t122 = (v5124 ^ v5102)
  t123 = (v5131 * v5091)
  t124 = (v5138 ^ v5071)
  t125 = (v5149 ^ v5142)
  t126 = (v5169 - v4961)
  t127 = (v5151 | v5084)
  t128 = concat(0x0, ((v5201 == 1) ? 0x1 : 0x0))
  t129 = (v5207 ^ v5205)
  t130 = (v5209 * v5205)
  t131 = (v5220 >> 0x3c)
  t132 = (v5229 >> 0x20)
  t133 = (v5231 >> (zext<64>(extract<7:0>(v5222)) & 0x3f))
  t134 = (v5238 ^ v5216)
  t135 = (v5252 * v5205)
  t136 = (v5259 ^ v5071)
  t137 = concat(0x0, ((v5278 == 1) ? 0x1 : 0x0))
  t138 = (v5015 ^ v5304)
  t139 = (v5306 * v5304)
  t140 = (v5317 >> 0x3c)
  t141 = (v5326 >> 0x20)
  t142 = (v5328 >> (zext<64>(extract<7:0>(v5319)) & 0x3f))
  t143 = (v5335 ^ v5313)
  t144 = (v5342 * v5304)
  t145 = (v5349 ^ v5071)
  t146 = (v5353 - v4961)
  t147 = (v5378 ^ v5376)
  t148 = (v5380 * v5376)
  t149 = (v5391 >> 0x3c)
  t150 = (v5400 >> 0x20)
  t151 = (v5402 >> (zext<64>(extract<7:0>(v5393)) & 0x3f))
  t152 = (v5416 + v5368)
  t153 = (v5409 ^ v5387)
  t154 = (v5426 * v5376)
  t155 = (v5439 ^ v5437)
  t156 = (v5441 * v5437)
  t157 = (v5452 >> 0x3c)
  t158 = (v5461 >> 0x20)
  t159 = (v5463 >> (zext<64>(extract<7:0>(v5454)) & 0x3f))
  t160 = (v5470 ^ v5448)
  t161 = (v5477 * v5437)
  t162 = (v5433 ^ v5484)
  t163 = (v5497 ^ v5495)
  t164 = (v5499 * v5495)
  t165 = (v5510 >> 0x3c)
  t166 = (v5519 >> 0x20)
  t167 = (v5521 >> (zext<64>(extract<7:0>(v5512)) & 0x3f))
  t168 = (v5535 ^ v5488)
  t169 = (v5528 ^ v5506)
  t170 = (v5544 * v5495)
  t171 = (v5551 ^ v5484)
  t172 = (v5562 ^ v5555)
  t173 = (v5564 | v5537)
  t174 = (v5580 ^ v5578)
  t175 = (v5582 * v5578)
  t176 = (v5593 >> 0x3c)
  t177 = (v5602 >> 0x20)
  t178 = (v5604 >> (zext<64>(extract<7:0>(v5595)) & 0x3f))
  t179 = (v5611 ^ v5589)
  t180 = (v5618 * v5578)
  t181 = (v5625 ^ v5484)
  t182 = (v5636 ^ v5629)
  t183 = (v5668 - v5660)
  t184 = (v5638 | v5571)
  t185 = concat(0x0, ((v5707 == 1) ? 0x1 : 0x0))
  t186 = (v4114 ^ v5711)
  t187 = (v5713 * v5711)
  t188 = (v5724 >> 0x3c)
  t189 = (v5733 >> 0x20)
  t190 = (v5735 >> (zext<64>(extract<7:0>(v5726)) & 0x3f))
  t191 = (v5742 ^ v5720)
  t192 = (v5756 * v5711)
  t193 = (v5763 ^ v5484)
  t194 = (v5785 - v4961)
  t195 = (v5819 + v5811)
  t196 = (v5660 + v2805)
  t197 = (v5845 + v5837)
  t198 = (v5893 - v5891)
  t199 = (v5916 * v5895)
  t200 = zext<?>(v5926)
  t201 = zext<?>(v5929)
  t202 = zext<?>(v5937)
  t203 = zext<?>(v5946)
  t204 = zext<?>(v5951)
  t205 = zext<?>(v5959)
  t206 = zext<?>(v5968)
  t207 = zext<?>(v5977)
  t208 = zext<?>(v5986)
  t209 = (v5994 >> 0x1f)
  t210 = (v6003 >> 0x1e)
  t211 = zext<?>(v6014)
  t212 = concat(0x0, ((v6031 == 1) ? 0x1 : 0x0))
  t213 = concat(0x0, (((~(v6048) & ~(v6052)) == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v6056)
  t215 = zext<?>(v6067)
  t216 = zext<?>(v6072)
  t217 = zext<?>(v6081)
  t218 = (v6082 << 0x1f)
  t219 = (v5987 | v6092)
  t220 = zext<?>(v6108)
  t221 = zext<?>(v6116)
  t222 = (v6005 >> 0x3e)
  t223 = concat(extract<63:8>(v6057), ((v6136 == 1) ? 0x1 : 0x0))
  t224 = concat(0x0, (((v6031 == 1) ? 0x1 : 0x0) & ((v6136 == 1) ? 0x1 : 0x0)))
  t225 = concat(extract<63:8>(v6057), ((v6149 == 1) ? 0x1 : 0x0))
  t226 = concat(extract<63:8>(v6057), (((v6149 == 1) ? 0x1 : 0x0) | (((v6031 == 1) ? 0x1 : 0x0) & ((v6136 == 1) ? 0x1 : 0x0))))
  t227 = concat(extract<63:8>(v6057), ((((v6149 == 1) ? 0x1 : 0x0) | (((v6031 == 1) ? 0x1 : 0x0) & ((v6136 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6124)))
  t228 = concat(extract<63:8>(v6109), (((~(v6174) & ~(v6178)) == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v6182)
  t230 = zext<?>(v6190)
  t231 = concat(extract<63:8>(v6191), ((v6204 == 1) ? 0x1 : 0x0))
  t232 = concat(0x0, ((((~(v6048) & ~(v6052)) == 1) ? 0x1 : 0x0) & ((v6204 == 1) ? 0x1 : 0x0)))
  t233 = concat(0x0, (((((~(v6048) & ~(v6052)) == 1) ? 0x1 : 0x0) & ((v6204 == 1) ? 0x1 : 0x0)) | (((~(v6174) & ~(v6178)) == 1) ? 0x1 : 0x0)))
  t234 = concat(extract<63:8>(v6057), (((((v6149 == 1) ? 0x1 : 0x0) | (((v6031 == 1) ? 0x1 : 0x0) & ((v6136 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6124)) - (((((~(v6048) & ~(v6052)) == 1) ? 0x1 : 0x0) & ((v6204 == 1) ? 0x1 : 0x0)) | (((~(v6174) & ~(v6178)) == 1) ? 0x1 : 0x0))))
  t235 = zext<?>(v6231)
  t236 = (v6232 << 0x3e)
  t237 = (v6099 & v6241)
  t238 = (v5918 + v5891)
  t239 = (v6243 - v6250)
  t240 = (v6252 + v6234)
  t241 = (v6268 - v5918)
  t242 = (v6250 + v6278)
  t243 = (v6270 - v6278)
  t244 = (v6290 * v6345)
  t245 = (v6363 + v6282)
  t246 = (v6463 - v3029)
  t247 = (v5914 * v6465)
  t248 = (v7045 + v7043)
  t249 = (v7012 - v7047)
  t250 = (v7049 + v7036)
  t251 = (v7065 - v7045)
  t252 = (v7047 + v7077)
  t253 = (v7067 - v7077)
  t254 = (v7089 * v6345)
  t255 = (v7097 + v7081)
  t256 = (v6940 - v7162)
  t257 = (v6932 - v7195)
  t258 = (v7228 - v3264)
  t259 = (v7238 + v7230)
  t260 = (v7257 - v7250)
  t261 = (v7267 + v7259)
  t262 = (v7277 * v7279)
  t263 = (v7285 * v7279)
  t264 = (v7291 * v7279)
  t265 = (v7279 | v7075)
  t266 = (v7297 | v7304)
  t267 = (v7315 * v7240)
  t268 = (v7322 + v3284)
  t269 = (v7358 * v7347)
  t270 = (v7372 * v7043)
  t271 = (v7374 - v7356)
  t272 = (v7356 + v7366)
  t273 = (v7378 - v7366)
  t274 = (v7425 - v7043)
  t275 = (v7370 * v7043)
  t276 = (v7504 - v7502)
  t277 = (v7539 - v7537)
  t278 = (v7608 * v3243)
  t279 = (v7619 - v7615)
  t280 = (v7615 + v7629)
  t281 = (v7639 + v7631)
  t282 = (v7672 - v7281)
  t283 = (v7688 + v7680)
  t284 = (v7269 - v7281)
  t285 = (v7704 - v7700)
  t286 = (v7712 * v6345)
  t287 = (v7281 + v7250)
  t288 = (v7724 + v7700)
  t289 = (v7740 + v7732)
  t290 = (v7742 + v7720)
  t291 = (v7803 + v5767)
  t292 = (v7858 | v7698)
  t293 = (v7867 + v7293)
  t294 = (v7869 * v7860)
  t295 = (v7293 - v7877)
  t296 = (v7889 + v7881)
  t297 = (v7911 + v7903)
  t298 = (v7287 + v7819)
  t299 = (v7925 + v7877)
  t300 = (v7957 + v7949)
  t301 = (v7959 + v5872)
  t302 = (v8145 * v8143)
  t303 = (v8151 >> 0x20)
  t304 = (v8160 >> 0x3c)
  t305 = (v8153 >> (zext<64>(extract<7:0>(v8162)) & 0x3f))
  t306 = (v8169 ^ v8147)
  t307 = (v8176 * v8143)
  t308 = (v8183 ^ v8139)
  t309 = (v8207 * v8187)
  t310 = (v8213 ^ v8139)
  t311 = (v8215 ^ v8209)
  t312 = (v8187 * v8141)
  t313 = (v8233 - v8229)
  t314 = extract<63:56>(v2048)
  t315 = extract<55:48>(v2048)
  t316 = extract<47:40>(v2048)
  t317 = extract<39:32>(v2048)
  t318 = extract<31:24>(v2048)
  t319 = extract<23:16>(v2048)
  t320 = extract<15:8>(v2048)
  t321 = extract<63:56>(v2050)
  t322 = extract<55:48>(v2050)
  t323 = extract<47:40>(v2050)
  t324 = extract<39:32>(v2050)
  t325 = extract<31:24>(v2050)
  t326 = extract<23:16>(v2050)
  t327 = extract<15:8>(v2050)
  t328 = extract<63:56>(v2054)
  t329 = extract<55:48>(v2054)
  t330 = extract<47:40>(v2054)
  t331 = extract<39:32>(v2054)
  t332 = extract<31:24>(v2054)
  t333 = extract<23:16>(v2054)
  t334 = extract<15:8>(v2054)
  t335 = extract<63:56>(v2058)
  t336 = extract<55:48>(v2058)
  t337 = extract<47:40>(v2058)
  t338 = extract<39:32>(v2058)
  t339 = extract<31:24>(v2058)
  t340 = extract<23:16>(v2058)
  t341 = extract<15:8>(v2058)
  t342 = extract<63:56>(v2056)
  t343 = extract<55:48>(v2056)
  t344 = extract<47:40>(v2056)
  t345 = extract<39:32>(v2056)
  t346 = extract<31:24>(v2056)
  t347 = extract<23:16>(v2056)
  t348 = extract<15:8>(v2056)
  t349 = extract<63:56>(v2051)
  t350 = extract<55:48>(v2051)
  t351 = extract<47:40>(v2051)
  t352 = extract<39:32>(v2051)
  t353 = extract<31:24>(v2051)
  t354 = extract<23:16>(v2051)
  t355 = extract<15:8>(v2051)
  t356 = extract<63:56>(v2053)
  t357 = extract<55:48>(v2053)
  t358 = extract<47:40>(v2053)
  t359 = extract<39:32>(v2053)
  t360 = extract<31:24>(v2053)
  t361 = extract<23:16>(v2053)
  t362 = extract<15:8>(v2053)
  t363 = extract<63:56>(v2055)
  t364 = extract<55:48>(v2055)
  t365 = extract<47:40>(v2055)
  t366 = extract<39:32>(v2055)
  t367 = extract<31:24>(v2055)
  t368 = extract<23:16>(v2055)
  t369 = extract<15:8>(v2055)
  t370 = extract<63:56>(v2057)
  t371 = extract<55:48>(v2057)
  t372 = extract<47:40>(v2057)
  t373 = extract<39:32>(v2057)
  t374 = extract<31:24>(v2057)
  t375 = extract<23:16>(v2057)
  t376 = extract<15:8>(v2057)
  t377 = extract<63:56>(v2403)
  t378 = extract<55:48>(v2403)
  t379 = extract<47:40>(v2403)
  t380 = extract<39:32>(v2403)
  t381 = extract<31:24>(v2403)
  t382 = extract<23:16>(v2403)
  t383 = extract<15:8>(v2403)
  t384 = extract<63:56>(v2059)
  t385 = extract<55:48>(v2059)
  t386 = extract<47:40>(v2059)
  t387 = extract<39:32>(v2059)
  t388 = extract<31:24>(v2059)
  t389 = extract<23:16>(v2059)
  t390 = extract<15:8>(v2059)
  t391 = extract<63:56>(v2049)
  t392 = extract<55:48>(v2049)
  t393 = extract<47:40>(v2049)
  t394 = extract<39:32>(v2049)
  t395 = extract<31:24>(v2049)
  t396 = extract<23:16>(v2049)
  t397 = extract<15:8>(v2049)
  t398 = extract<63:56>(v2818)
  t399 = extract<55:48>(v2818)
  t400 = extract<47:40>(v2818)
  t401 = extract<39:32>(v2818)
  t402 = extract<31:24>(v2818)
  t403 = extract<23:16>(v2818)
  t404 = extract<15:8>(v2818)
  t405 = extract<63:56>(v2831)
  t406 = extract<55:48>(v2831)
  t407 = extract<47:40>(v2831)
  t408 = extract<39:32>(v2831)
  t409 = extract<31:24>(v2831)
  t410 = extract<23:16>(v2831)
  t411 = extract<15:8>(v2831)
  t412 = extract<63:56>(v2975)
  t413 = extract<55:48>(v2975)
  t414 = extract<47:40>(v2975)
  t415 = extract<39:32>(v2975)
  t416 = extract<31:24>(v2975)
  t417 = extract<23:16>(v2975)
  t418 = extract<15:8>(v2975)
  t419 = extract<63:56>(v2988)
  t420 = extract<55:48>(v2988)
  t421 = extract<47:40>(v2988)
  t422 = extract<39:32>(v2988)
  t423 = extract<31:24>(v2988)
  t424 = extract<23:16>(v2988)
  t425 = extract<15:8>(v2988)
  t426 = extract<63:56>(v3014)
  t427 = extract<55:48>(v3014)
  t428 = extract<47:40>(v3014)
  t429 = extract<39:32>(v3014)
  t430 = extract<31:24>(v3014)
  t431 = extract<23:16>(v3014)
  t432 = extract<15:8>(v3014)
  t433 = extract<63:56>(v3029)
  t434 = extract<55:48>(v3029)
  t435 = extract<47:40>(v3029)
  t436 = extract<39:32>(v3029)
  t437 = extract<31:24>(v3029)
  t438 = extract<23:16>(v3029)
  t439 = extract<15:8>(v3029)
  t440 = extract<63:56>(v3042)
  t441 = extract<55:48>(v3042)
  t442 = extract<47:40>(v3042)
  t443 = extract<39:32>(v3042)
  t444 = extract<31:24>(v3042)
  t445 = extract<23:16>(v3042)
  t446 = extract<15:8>(v3042)
  t447 = extract<63:56>(v3055)
  t448 = extract<55:48>(v3055)
  t449 = extract<47:40>(v3055)
  t450 = extract<39:32>(v3055)
  t451 = extract<31:24>(v3055)
  t452 = extract<23:16>(v3055)
  t453 = extract<15:8>(v3055)
  t454 = extract<63:56>(v3068)
  t455 = extract<55:48>(v3068)
  t456 = extract<47:40>(v3068)
  t457 = extract<39:32>(v3068)
  t458 = extract<31:24>(v3068)
  t459 = extract<23:16>(v3068)
  t460 = extract<15:8>(v3068)
  t461 = extract<63:56>(v3243)
  t462 = extract<55:48>(v3243)
  t463 = extract<47:40>(v3243)
  t464 = extract<39:32>(v3243)
  t465 = extract<31:24>(v3243)
  t466 = extract<23:16>(v3243)
  t467 = extract<15:8>(v3243)
  t468 = (v4494 - v4501)
  t469 = (extract<31:0>(v4513) & extract<31:0>(v4441))
  t470 = extract<63:56>(v4516)
  t471 = extract<55:48>(v4516)
  t472 = extract<47:40>(v4516)
  t473 = extract<39:32>(v4516)
  t474 = extract<31:24>(v4515)
  t475 = extract<23:16>(v4515)
  t476 = extract<15:8>(v4515)
  t477 = (extract<31:0>(v4850) & 0x1)
  t478 = extract<63:56>(v4853)
  t479 = extract<55:48>(v4853)
  t480 = extract<47:40>(v4853)
  t481 = extract<39:32>(v4853)
  t482 = extract<31:24>(v4852)
  t483 = extract<23:16>(v4852)
  t484 = extract<15:8>(v4852)
  t485 = (v5263 - v5270)
  t486 = extract<63:56>(v5767)
  t487 = extract<55:48>(v5767)
  t488 = extract<47:40>(v5767)
  t489 = extract<39:32>(v5767)
  t490 = extract<31:24>(v5767)
  t491 = extract<23:16>(v5767)
  t492 = extract<15:8>(v5767)
  t493 = extract<63:56>(v5872)
  t494 = extract<55:48>(v5872)
  t495 = extract<47:40>(v5872)
  t496 = extract<39:32>(v5872)
  t497 = extract<31:24>(v5872)
  t498 = extract<23:16>(v5872)
  t499 = extract<15:8>(v5872)
  t500 = extract<63:56>(v5895)
  t501 = extract<55:48>(v5895)
  t502 = extract<47:40>(v5895)
  t503 = extract<39:32>(v5895)
  t504 = extract<31:24>(v5895)
  t505 = extract<23:16>(v5895)
  t506 = extract<15:8>(v5895)
  t507 = extract<31:0>(v5924)
  t508 = (v5926 & 0x1c1acd0a)
  t509 = (v5929 + v5929)
  t510 = extract<31:0>((v5924 + v5922))
  t511 = (v5946 & 0x7fffffff)
  t512 = -(v5937)
  t513 = (v5959 + extract<31:0>(v5924))
  t514 = (v5968 + 0x1c1acd0a)
  t515 = (v5977 & 0x7fffffff)
  t516 = (extract<31:0>(v6007) & 0x2eb1dcae)
  t517 = (v5951 - 0x1c1acd0a)
  t518 = (v5986 - v5951)
  t519 = (extract<31:0>(v5996) + extract<31:0>(v6037))
  t520 = extract<31:0>((v6057 + v6065))
  t521 = (v6067 - v6014)
  t522 = (v6072 - extract<31:0>(v6054))
  t523 = (v6067 & 0x7fffffff)
  t524 = (v6081 & 0x7fffffff)
  t525 = (v6056 & 0x7fffffff)
  t526 = (v6108 - 0x1758ee57)
  t527 = (v6116 - v6108)
  t528 = (v6014 | extract<31:0>(v6054))
  t529 = -(v6182)
  t530 = (v6190 & 0x7fffffff)
  t531 = (((((v6149 == 1) ? 0x1 : 0x0) | (((v6031 == 1) ? 0x1 : 0x0) & ((v6136 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6124)) - (((((~(v6048) & ~(v6052)) == 1) ? 0x1 : 0x0) & ((v6204 == 1) ? 0x1 : 0x0)) | (((~(v6174) & ~(v6178)) == 1) ? 0x1 : 0x0)))
  t532 = zext<?>(v6230)
  t533 = extract<63:56>(v6309)
  t534 = extract<55:48>(v6309)
  t535 = extract<47:40>(v6309)
  t536 = extract<39:32>(v6309)
  t537 = extract<63:56>(v6345)
  t538 = extract<55:48>(v6345)
  t539 = extract<47:40>(v6345)
  t540 = extract<39:32>(v6345)
  t541 = extract<63:56>(v6367)
  t542 = extract<55:48>(v6367)
  t543 = extract<47:40>(v6367)
  t544 = extract<39:32>(v6367)
  t545 = extract<31:24>(v6367)
  t546 = extract<23:16>(v6367)
  t547 = extract<15:8>(v6367)
  t548 = extract<63:56>(v6465)
  t549 = extract<55:48>(v6465)
  t550 = extract<47:40>(v6465)
  t551 = extract<39:32>(v6465)
  t552 = extract<31:24>(v6465)
  t553 = extract<23:16>(v6465)
  t554 = extract<15:8>(v6465)
  t555 = extract<63:56>(v6484)
  t556 = extract<55:48>(v6484)
  t557 = extract<47:40>(v6484)
  t558 = extract<39:32>(v6484)
  t559 = extract<31:24>(v6484)
  t560 = extract<23:16>(v6484)
  t561 = extract<15:8>(v6484)
  t562 = extract<63:56>(v6957)
  t563 = extract<55:48>(v6957)
  t564 = extract<47:40>(v6957)
  t565 = extract<39:32>(v6957)
  t566 = extract<31:24>(v6957)
  t567 = extract<23:16>(v6957)
  t568 = extract<15:8>(v6957)
  t569 = extract<63:56>(v6972)
  t570 = extract<55:48>(v6972)
  t571 = extract<47:40>(v6972)
  t572 = extract<39:32>(v6972)
  t573 = extract<31:24>(v6972)
  t574 = extract<23:16>(v6972)
  t575 = extract<15:8>(v6972)
  t576 = extract<63:56>(v7101)
  t577 = extract<55:48>(v7101)
  t578 = extract<47:40>(v7101)
  t579 = extract<39:32>(v7101)
  t580 = extract<31:24>(v7101)
  t581 = extract<23:16>(v7101)
  t582 = extract<15:8>(v7101)
  t583 = extract<63:56>(v7176)
  t584 = extract<55:48>(v7176)
  t585 = extract<47:40>(v7176)
  t586 = extract<39:32>(v7176)
  t587 = extract<31:24>(v7176)
  t588 = extract<23:16>(v7176)
  t589 = extract<15:8>(v7176)
  t590 = extract<63:56>(v7209)
  t591 = extract<55:48>(v7209)
  t592 = extract<47:40>(v7209)
  t593 = extract<39:32>(v7209)
  t594 = extract<31:24>(v7209)
  t595 = extract<23:16>(v7209)
  t596 = extract<15:8>(v7209)
  t597 = extract<63:56>(v7326)
  t598 = extract<55:48>(v7326)
  t599 = extract<47:40>(v7326)
  t600 = extract<39:32>(v7326)
  t601 = extract<31:24>(v7326)
  t602 = extract<23:16>(v7326)
  t603 = extract<15:8>(v7326)
  t604 = extract<63:56>(v7406)
  t605 = extract<55:48>(v7406)
  t606 = extract<47:40>(v7406)
  t607 = extract<39:32>(v7406)
  t608 = extract<31:24>(v7406)
  t609 = extract<23:16>(v7406)
  t610 = extract<15:8>(v7406)
  t611 = extract<63:56>(v7483)
  t612 = extract<55:48>(v7483)
  t613 = extract<47:40>(v7483)
  t614 = extract<39:32>(v7483)
  t615 = extract<31:24>(v7483)
  t616 = extract<23:16>(v7483)
  t617 = extract<15:8>(v7483)
  t618 = extract<63:56>(v7518)
  t619 = extract<55:48>(v7518)
  t620 = extract<47:40>(v7518)
  t621 = extract<39:32>(v7518)
  t622 = extract<31:24>(v7518)
  t623 = extract<23:16>(v7518)
  t624 = extract<15:8>(v7518)
  t625 = extract<63:56>(v7553)
  t626 = extract<55:48>(v7553)
  t627 = extract<47:40>(v7553)
  t628 = extract<39:32>(v7553)
  t629 = extract<31:24>(v7553)
  t630 = extract<23:16>(v7553)
  t631 = extract<15:8>(v7553)
  t632 = extract<63:56>(v7653)
  t633 = extract<55:48>(v7653)
  t634 = extract<47:40>(v7653)
  t635 = extract<39:32>(v7653)
  t636 = extract<31:24>(v7653)
  t637 = extract<23:16>(v7653)
  t638 = extract<15:8>(v7653)
  t639 = extract<63:56>(v7750)
  t640 = extract<55:48>(v7750)
  t641 = extract<47:40>(v7750)
  t642 = extract<39:32>(v7750)
  t643 = extract<31:24>(v7750)
  t644 = extract<23:16>(v7750)
  t645 = extract<15:8>(v7750)
  t646 = extract<63:56>(v8015)
  t647 = extract<55:48>(v8015)
  t648 = extract<47:40>(v8015)
  t649 = extract<39:32>(v8015)
  t650 = extract<31:24>(v8015)
  t651 = extract<23:16>(v8015)
  t652 = extract<15:8>(v8015)
  t653 = extract<63:56>(v8023)
  t654 = extract<55:48>(v8023)
  t655 = extract<47:40>(v8023)
  t656 = extract<39:32>(v8023)
  t657 = extract<31:24>(v8023)
  t658 = extract<23:16>(v8023)
  t659 = extract<15:8>(v8023)
  t660 = extract<63:56>(v8055)
  t661 = extract<55:48>(v8055)
  t662 = extract<47:40>(v8055)
  t663 = extract<39:32>(v8055)
  t664 = extract<31:24>(v8055)
  t665 = extract<23:16>(v8055)
  t666 = extract<15:8>(v8055)
  t667 = extract<63:56>(v8053)
  t668 = extract<55:48>(v8053)
  t669 = extract<47:40>(v8053)
  t670 = extract<39:32>(v8053)
  t671 = extract<31:24>(v8053)
  t672 = extract<23:16>(v8053)
  t673 = extract<15:8>(v8053)
  t674 = extract<63:56>(v8009)
  t675 = extract<55:48>(v8009)
  t676 = extract<47:40>(v8009)
  t677 = extract<39:32>(v8009)
  t678 = extract<31:24>(v8009)
  t679 = extract<23:16>(v8009)
  t680 = extract<15:8>(v8009)
  t681 = extract<7:0>(v8235)
  t682 = (0x2 * extract<7:0>(v8235))
  t683 = (0x3 * extract<7:0>(v8235))
  t684 = (0x4 * extract<7:0>(v8235))
  t685 = (0x5 * extract<7:0>(v8235))
  t686 = (0x6 * extract<7:0>(v8235))
  t687 = (0x7 * extract<7:0>(v8235))
  t688 = (0x8 * extract<7:0>(v8235))
  t689 = (0x9 * extract<7:0>(v8235))
  t690 = (0xa * extract<7:0>(v8235))
  t691 = (0xb * extract<7:0>(v8235))
  t692 = (0xc * extract<7:0>(v8235))
  t693 = (0xd * extract<7:0>(v8235))
  t694 = (0xe * extract<7:0>(v8235))
  t695 = (0xf * extract<7:0>(v8235))
  t696 = (0x10 * extract<7:0>(v8235))
  t697 = (0x11 * extract<7:0>(v8235))
  t698 = (0x12 * extract<7:0>(v8235))
  t699 = (0x13 * extract<7:0>(v8235))
  t700 = (0x14 * extract<7:0>(v8235))
  t701 = (0x15 * extract<7:0>(v8235))
  t702 = (0x16 * extract<7:0>(v8235))
  t703 = (0x17 * extract<7:0>(v8235))
  t704 = (0x18 * extract<7:0>(v8235))
  t705 = (0x19 * extract<7:0>(v8235))
  t706 = (0x1a * extract<7:0>(v8235))
  t707 = (0x1b * extract<7:0>(v8235))
  t708 = (0x1c * extract<7:0>(v8235))
  t709 = (0x1d * extract<7:0>(v8235))
  t710 = (0x1e * extract<7:0>(v8235))
  t711 = (0x1f * extract<7:0>(v8235))
  t712 = (0x20 * extract<7:0>(v8235))
  t713 = (0x21 * extract<7:0>(v8235))
  t714 = (0x22 * extract<7:0>(v8235))
  t715 = (0x23 * extract<7:0>(v8235))
  t716 = (0x24 * extract<7:0>(v8235))
  t717 = (0x25 * extract<7:0>(v8235))
  t718 = (0x26 * extract<7:0>(v8235))
  t719 = (0x27 * extract<7:0>(v8235))
  t720 = (0x28 * extract<7:0>(v8235))
  t721 = (0x29 * extract<7:0>(v8235))
  t722 = (0x2a * extract<7:0>(v8235))
  t723 = (0x2b * extract<7:0>(v8235))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426b5229: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142b27b8c: mov rbp, rsp
    rbp = v2783;

    // 0x142b27b96: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142b27ba1: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142b27baa: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142b27bb3: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x142b27bbb: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x142b27bfd: mov rdi, rsi
    rdi = v2904;

    // 0x142b27c07: mov rax, r13
    rax = v2908;

    // 0x142b27c0d: mov rdx, rax
    rdx = v2912;

    // 0x142b27c2c: imul rsi, rdi
    rsi = v2932;

    // 0x142b27c30: mov r9, rdi
    r9 = v2906;

    // 0x142b27c39: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x142b27c42: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x142b27c4e: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x142b27c5d: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x142b27c6c: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x142b27c74: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x142b27c80: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x142b27c8f: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x142b27c9e: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x142b27cad: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x142b27cc3: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x142b27ce6: mov rdx, rax
    rdx = v2912;

    // 0x142b27cf9: imul rsi, r9
    rsi = v3141;

    // 0x142b27d51: add rdi, r15
    rdi = t1;

    // 0x142b27d83: imul r14, r9
    r14 = v3197;

    // 0x142b27dd5: mov rdi, r11
    rdi = v2846;

    // 0x142b27def: sub rax, rcx
    rax = v3421;

    // 0x142b27e02: add r14, rcx
    r14 = v3447;

    // 0x142b27e09: add r14, rdx
    r14 = v3455;

    // 0x142b27e0c: mov rsi, r10
    rsi = v3027;

    // 0x142b27e1d: mov rax, rsi
    rax = v3477;

    // 0x142b27e23: mov rcx, rax
    rcx = v3488;

    // 0x142b27e38: mov rdx, r10
    rdx = v3027;

    // 0x142b27e5c: add rax, rcx
    rax = v3493;

    // 0x142b27e6b: mov r11, rax
    r11 = v3559;

    // 0x142b27e71: add r11, r11
    r11 = v3579;

    // 0x142b27e74: lea rcx, [rax + rsi]
    rcx = v3575;

    // 0x142b27e78: mov r10, rcx
    r10 = v3594;

    // 0x142b27e7b: sub rcx, r11
    rcx = v3594;

    // 0x142b27e81: mov r11, rax
    r11 = v3559;

    // 0x142b27ef1: imul rcx, r9
    rcx = v3767;

    // 0x142b27f1c: add rdx, rcx
    rdx = v3814;

    // 0x142b27fa8: mov rax, qword ptr [rax + r13]
    rax = v3284;

    // 0x142b27fb7: mov rax, qword ptr [rdx + r13]
    rax = v3284;

    // 0x142b28036: mov r15, qword ptr [rbp - 0x58]
    r15 = v2975;

    // 0x142b2803a: mov rsi, r15
    rsi = v4114;

    // 0x142b2803d: xor rsi, rax
    rsi = t2;

    // 0x142b28040: imul rsi, rax
    rsi = t3;

    // 0x142b28044: mov rcx, rsi
    rcx = v4125;

    // 0x142b28047: shr rcx, 0x3c
    rcx = t4;

    // 0x142b2804b: mov rdx, rsi
    rdx = v4125;

    // 0x142b2804e: shr rdx, 0x20
    rdx = t5;

    // 0x142b28052: shr rdx, cl
    rdx = t6;

    // 0x142b28055: xor rdx, rsi
    rdx = t7;

    // 0x142b28062: mov r11, r15
    r11 = v4114;

    // 0x142b28065: xor r11, r10
    r11 = t8;

    // 0x142b28068: imul r11, r10
    r11 = t9;

    // 0x142b2806c: mov rcx, r11
    rcx = v4172;

    // 0x142b2806f: shr rcx, 0x3c
    rcx = t10;

    // 0x142b28073: mov rsi, r11
    rsi = v4172;

    // 0x142b28076: shr rsi, 0x20
    rsi = t11;

    // 0x142b2807a: shr rsi, cl
    rsi = t12;

    // 0x142b2807d: imul rdx, rax
    rdx = t13;

    // 0x142b28081: xor rsi, r11
    rsi = t14;

    // 0x142b28084: imul rsi, r10
    rsi = t15;

    // 0x142b28088: xor rsi, rdx
    rsi = t16;

    // 0x142b28095: mov r11, r15
    r11 = v4114;

    // 0x142b28098: xor r11, r10
    r11 = t17;

    // 0x142b2809b: imul r11, r10
    r11 = t18;

    // 0x142b2809f: mov rcx, r11
    rcx = v4234;

    // 0x142b280a2: shr rcx, 0x3c
    rcx = t19;

    // 0x142b280a6: mov rbx, r11
    rbx = v4234;

    // 0x142b280a9: shr rbx, 0x20
    rbx = t20;

    // 0x142b280ad: shr rbx, cl
    rbx = t21;

    // 0x142b280ba: add rax, rsi
    rax = t22;

    // 0x142b280bd: xor rbx, r11
    rbx = t23;

    // 0x142b280c0: imul rbx, r10
    rbx = t24;

    // 0x142b280c4: xor rbx, rdx
    rbx = t25;

    // 0x142b280d1: xor r10, rbx
    r10 = t26;

    // 0x142b280de: mov r11, r15
    r11 = v4114;

    // 0x142b280e1: xor r11, rsi
    r11 = t27;

    // 0x142b280e4: imul r11, rsi
    r11 = t28;

    // 0x142b280e8: mov rcx, r11
    rcx = v4311;

    // 0x142b280eb: shr rcx, 0x3c
    rcx = t29;

    // 0x142b280ef: mov rbx, r11
    rbx = v4311;

    // 0x142b280f2: shr rbx, 0x20
    rbx = t30;

    // 0x142b280f6: shr rbx, cl
    rbx = t31;

    // 0x142b280f9: xor rbx, r11
    rbx = t32;

    // 0x142b280fc: imul rbx, rsi
    rbx = t33;

    // 0x142b28100: xor rbx, rdx
    rbx = t34;

    // 0x142b2810d: xor rcx, rbx
    rcx = t35;

    // 0x142b2813b: or rcx, r10
    rcx = t36;

    // 0x142b2813e: sete sil
    rsi = t37;

    // 0x142b2814c: mov r11, r15
    r11 = v4114;

    // 0x142b2814f: xor r11, r10
    r11 = t38;

    // 0x142b28152: imul r11, r10
    r11 = t39;

    // 0x142b28156: mov rcx, r11
    rcx = v4454;

    // 0x142b28159: shr rcx, 0x3c
    rcx = t40;

    // 0x142b2815d: mov rbx, r11
    rbx = v4454;

    // 0x142b28160: shr rbx, 0x20
    rbx = t41;

    // 0x142b28164: shr rbx, cl
    rbx = t42;

    // 0x142b28167: xor rbx, r11
    rbx = t43;

    // 0x142b2816a: imul rbx, r10
    rbx = t44;

    // 0x142b2816e: xor rbx, rdx
    rbx = t45;

    // 0x142b28183: sete cl
    rcx = t46;

    // 0x142b28186: and ecx, esi
    rcx = t47;

    // 0x142b28188: mov rdi, rcx
    rdi = v4516;

    // 0x142b28199: mov r8, qword ptr [rbp - 0x28]
    r8 = v2988;

    // 0x142b2819d: mov rdx, r8
    rdx = v4538;

    // 0x142b281a0: xor rdx, r10
    rdx = t48;

    // 0x142b281a3: imul rdx, r10
    rdx = t49;

    // 0x142b281a7: mov rcx, rdx
    rcx = v4549;

    // 0x142b281aa: shr rcx, 0x3c
    rcx = t50;

    // 0x142b281ae: mov rsi, rdx
    rsi = v4549;

    // 0x142b281b1: shr rsi, 0x20
    rsi = t51;

    // 0x142b281b5: shr rsi, cl
    rsi = t52;

    // 0x142b281b8: xor rsi, rdx
    rsi = t53;

    // 0x142b281c5: mov rbx, r8
    rbx = v4538;

    // 0x142b281c8: xor rbx, r11
    rbx = t54;

    // 0x142b281cb: imul rbx, r11
    rbx = t55;

    // 0x142b281cf: mov rcx, rbx
    rcx = v4596;

    // 0x142b281d2: shr rcx, 0x3c
    rcx = t56;

    // 0x142b281d6: mov rdx, rbx
    rdx = v4596;

    // 0x142b281d9: shr rdx, 0x20
    rdx = t57;

    // 0x142b281dd: shr rdx, cl
    rdx = t58;

    // 0x142b281e0: imul rsi, r10
    rsi = t59;

    // 0x142b281e4: xor rdx, rbx
    rdx = t60;

    // 0x142b281e7: imul rdx, r11
    rdx = t61;

    // 0x142b281eb: xor rsi, rdx
    rsi = t62;

    // 0x142b281f8: mov r11, r8
    r11 = v4538;

    // 0x142b281fb: xor r11, r10
    r11 = t63;

    // 0x142b281fe: imul r11, r10
    r11 = t64;

    // 0x142b28202: mov rcx, r11
    rcx = v4658;

    // 0x142b28205: shr rcx, 0x3c
    rcx = t65;

    // 0x142b28209: mov rbx, r11
    rbx = v4658;

    // 0x142b2820c: shr rbx, 0x20
    rbx = t66;

    // 0x142b28210: shr rbx, cl
    rbx = t67;

    // 0x142b2821d: xor rcx, rsi
    rcx = t68;

    // 0x142b28220: xor rbx, r11
    rbx = t69;

    // 0x142b28223: imul rbx, r10
    rbx = t70;

    // 0x142b28227: xor rbx, rdx
    rbx = t71;

    // 0x142b28234: xor r10, rbx
    r10 = t72;

    // 0x142b28237: or r10, rcx
    r10 = t73;

    // 0x142b28244: mov r11, r8
    r11 = v4538;

    // 0x142b28247: mov r9, r8
    r9 = v4538;

    // 0x142b2824a: xor r11, rsi
    r11 = t74;

    // 0x142b2824d: imul r11, rsi
    r11 = t75;

    // 0x142b28251: mov rcx, r11
    rcx = v4743;

    // 0x142b28254: shr rcx, 0x3c
    rcx = t76;

    // 0x142b28258: mov rbx, r11
    rbx = v4743;

    // 0x142b2825b: shr rbx, 0x20
    rbx = t77;

    // 0x142b2825f: shr rbx, cl
    rbx = t78;

    // 0x142b28262: xor rbx, r11
    rbx = t79;

    // 0x142b28265: imul rbx, rsi
    rbx = t80;

    // 0x142b28269: xor rbx, rdx
    rbx = t81;

    // 0x142b28276: xor rcx, rbx
    rcx = t82;

    // 0x142b28279: imul rax, rdi
    rax = t83;

    // 0x142b2827d: mov r13, qword ptr [rbp - 0x30]
    r13 = v3400;

    // 0x142b28284: mov r8, qword ptr [rbp - 0x18]
    r8 = v2957;

    // 0x142b28299: sub rsi, rax
    rsi = t84;

    // 0x142b2829c: imul rsi, rdi
    rsi = v4829;

    // 0x142b282a0: or rcx, r10
    rcx = t85;

    // 0x142b282a8: sete cl
    rcx = t86;

    // 0x142b282ab: and ecx, r8d
    rcx = t87;

    // 0x142b282ae: mov r8, rcx
    r8 = v4853;

    // 0x142b282bf: mov r10, r9
    r10 = v4734;

    // 0x142b282c2: xor r10, rdi
    r10 = t88;

    // 0x142b282c5: imul r10, rdi
    r10 = t89;

    // 0x142b282c9: mov rcx, r10
    rcx = v4884;

    // 0x142b282cc: shr rcx, 0x3c
    rcx = t90;

    // 0x142b282d0: mov r11, r10
    r11 = v4884;

    // 0x142b282d3: shr r11, 0x20
    r11 = t91;

    // 0x142b282d7: shr r11, cl
    r11 = t92;

    // 0x142b282da: xor r11, r10
    r11 = t93;

    // 0x142b282dd: imul r11, rdi
    r11 = t94;

    // 0x142b282e1: xor r11, rdx
    r11 = t95;

    // 0x142b282e4: add rsi, rax
    rsi = t96;

    // 0x142b282e7: sub r11, rsi
    r11 = t97;

    // 0x142b282f4: add rax, r11
    rax = t98;

    // 0x142b282f7: imul rax, r8
    rax = t99;

    // 0x142b282fb: add rax, rsi
    rax = t100;

    // 0x142b28308: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3029;

    // 0x142b2830c: mov r10, rdx
    r10 = v4971;

    // 0x142b2830f: xor r10, rdi
    r10 = t101;

    // 0x142b28312: imul r10, rdi
    r10 = t102;

    // 0x142b28316: mov rcx, r10
    rcx = v4982;

    // 0x142b28319: shr rcx, 0x3c
    rcx = t103;

    // 0x142b2831d: mov rsi, r10
    rsi = v4982;

    // 0x142b28320: shr rsi, 0x20
    rsi = t104;

    // 0x142b28324: shr rsi, cl
    rsi = t105;

    // 0x142b28331: mov rbx, rdx
    rbx = v4971;

    // 0x142b28334: mov r8, rdx
    r8 = v4971;

    // 0x142b28337: xor rbx, r11
    rbx = t106;

    // 0x142b2833a: imul rbx, r11
    rbx = t107;

    // 0x142b2833e: mov rcx, rbx
    rcx = v5024;

    // 0x142b28341: shr rcx, 0x3c
    rcx = t108;

    // 0x142b28345: mov rdx, rbx
    rdx = v5024;

    // 0x142b28348: shr rdx, 0x20
    rdx = t109;

    // 0x142b2834c: shr rdx, cl
    rdx = t110;

    // 0x142b2834f: xor rsi, r10
    rsi = t111;

    // 0x142b28352: imul rsi, rdi
    rsi = t112;

    // 0x142b28356: xor rdx, rbx
    rdx = t113;

    // 0x142b28359: imul rdx, r11
    rdx = t114;

    // 0x142b2835d: xor rsi, rdx
    rsi = t115;

    // 0x142b2836a: xor rdi, rsi
    rdi = t116;

    // 0x142b28377: mov r10, r8
    r10 = v5015;

    // 0x142b2837a: xor r10, rsi
    r10 = t117;

    // 0x142b2837d: imul r10, rsi
    r10 = t118;

    // 0x142b28381: mov rcx, r10
    rcx = v5102;

    // 0x142b28384: shr rcx, 0x3c
    rcx = t119;

    // 0x142b28388: mov r11, r10
    r11 = v5102;

    // 0x142b2838b: shr r11, 0x20
    r11 = t120;

    // 0x142b2838f: shr r11, cl
    r11 = t121;

    // 0x142b28392: xor r11, r10
    r11 = t122;

    // 0x142b28395: imul r11, rsi
    r11 = t123;

    // 0x142b28399: xor r11, rdx
    r11 = t124;

    // 0x142b283a6: xor rcx, r11
    rcx = t125;

    // 0x142b283ac: mov r9, qword ptr [rbp - 8]
    r9 = v3335;

    // 0x142b283bd: sub rbx, rax
    rbx = t126;

    // 0x142b283cc: or rcx, rdi
    rcx = t127;

    // 0x142b283cf: sete sil
    rsi = t128;

    // 0x142b283dd: mov r10, r8
    r10 = v5015;

    // 0x142b283e0: xor r10, rdi
    r10 = t129;

    // 0x142b283e3: imul r10, rdi
    r10 = t130;

    // 0x142b283e7: mov rcx, r10
    rcx = v5216;

    // 0x142b283ea: shr rcx, 0x3c
    rcx = t131;

    // 0x142b283ee: mov r11, r10
    r11 = v5216;

    // 0x142b283f1: shr r11, 0x20
    r11 = t132;

    // 0x142b283f5: shr r11, cl
    r11 = t133;

    // 0x142b283fb: xor r11, r10
    r11 = t134;

    // 0x142b283fe: imul r11, rdi
    r11 = t135;

    // 0x142b28402: xor r11, rdx
    r11 = t136;

    // 0x142b28418: sete r9b
    r9 = t137;

    // 0x142b28431: xor r8, rdi
    r8 = t138;

    // 0x142b28434: imul r8, rdi
    r8 = t139;

    // 0x142b28438: mov rcx, r8
    rcx = v5313;

    // 0x142b2843b: shr rcx, 0x3c
    rcx = t140;

    // 0x142b2843f: mov rsi, r8
    rsi = v5313;

    // 0x142b28442: shr rsi, 0x20
    rsi = t141;

    // 0x142b28446: shr rsi, cl
    rsi = t142;

    // 0x142b28449: xor rsi, r8
    rsi = t143;

    // 0x142b2844c: imul rsi, rdi
    rsi = t144;

    // 0x142b28450: xor rsi, rdx
    rsi = t145;

    // 0x142b28453: sub rsi, rax
    rsi = t146;

    // 0x142b28456: sub rsi, rbx
    rsi = v5360;

    // 0x142b28463: mov r10, r15
    r10 = v4114;

    // 0x142b28466: xor r10, r8
    r10 = t147;

    // 0x142b28469: imul r10, r8
    r10 = t148;

    // 0x142b2846d: mov rcx, r10
    rcx = v5387;

    // 0x142b28470: shr rcx, 0x3c
    rcx = t149;

    // 0x142b28474: mov rdi, r10
    rdi = v5387;

    // 0x142b28477: shr rdi, 0x20
    rdi = t150;

    // 0x142b2847b: shr rdi, cl
    rdi = t151;

    // 0x142b28488: add rdx, rsi
    rdx = t152;

    // 0x142b2848b: xor rdi, r10
    rdi = t153;

    // 0x142b2848e: imul rdi, r8
    rdi = t154;

    // 0x142b2849c: mov r10, r15
    r10 = v4114;

    // 0x142b2849f: xor r10, r8
    r10 = t155;

    // 0x142b284a2: imul r10, r8
    r10 = t156;

    // 0x142b284a6: mov rcx, r10
    rcx = v5448;

    // 0x142b284a9: shr rcx, 0x3c
    rcx = t157;

    // 0x142b284ad: mov rsi, r10
    rsi = v5448;

    // 0x142b284b0: shr rsi, 0x20
    rsi = t158;

    // 0x142b284b4: shr rsi, cl
    rsi = t159;

    // 0x142b284b7: xor rsi, r10
    rsi = t160;

    // 0x142b284ba: imul rsi, r8
    rsi = t161;

    // 0x142b284be: xor rdi, rsi
    rdi = t162;

    // 0x142b284cb: mov r10, r15
    r10 = v4114;

    // 0x142b284ce: xor r10, r8
    r10 = t163;

    // 0x142b284d1: imul r10, r8
    r10 = t164;

    // 0x142b284d5: mov rcx, r10
    rcx = v5506;

    // 0x142b284d8: shr rcx, 0x3c
    rcx = t165;

    // 0x142b284dc: mov r11, r10
    r11 = v5506;

    // 0x142b284df: shr r11, 0x20
    r11 = t166;

    // 0x142b284e3: shr r11, cl
    r11 = t167;

    // 0x142b284f0: xor rcx, rdi
    rcx = t168;

    // 0x142b284f3: xor r11, r10
    r11 = t169;

    // 0x142b284f6: imul r11, r8
    r11 = t170;

    // 0x142b284fa: xor r11, rsi
    r11 = t171;

    // 0x142b28507: xor r10, r11
    r10 = t172;

    // 0x142b2850a: or r10, rcx
    r10 = t173;

    // 0x142b28517: mov r8, r15
    r8 = v4114;

    // 0x142b2851a: xor r8, rdi
    r8 = t174;

    // 0x142b2851d: imul r8, rdi
    r8 = t175;

    // 0x142b28521: mov rcx, r8
    rcx = v5589;

    // 0x142b28524: shr rcx, 0x3c
    rcx = t176;

    // 0x142b28528: mov r11, r8
    r11 = v5589;

    // 0x142b2852b: shr r11, 0x20
    r11 = t177;

    // 0x142b2852f: shr r11, cl
    r11 = t178;

    // 0x142b28532: xor r11, r8
    r11 = t179;

    // 0x142b28535: imul r11, rdi
    r11 = t180;

    // 0x142b28539: xor r11, rsi
    r11 = t181;

    // 0x142b28546: xor rcx, r11
    rcx = t182;

    // 0x142b28557: add rdi, rax
    rdi = v4961;

    // 0x142b28564: sub r8, rdi
    r8 = t183;

    // 0x142b28576: or rcx, r10
    rcx = t184;

    // 0x142b28579: sete r9b
    r9 = t185;

    // 0x142b28587: xor r15, r10
    r15 = t186;

    // 0x142b2858a: imul r15, r10
    r15 = t187;

    // 0x142b2858e: mov rcx, r15
    rcx = v5720;

    // 0x142b28591: shr rcx, 0x3c
    rcx = t188;

    // 0x142b28595: mov r14, r15
    r14 = v5720;

    // 0x142b28598: shr r14, 0x20
    r14 = t189;

    // 0x142b2859c: shr r14, cl
    r14 = t190;

    // 0x142b285a2: xor r14, r15
    r14 = t191;

    // 0x142b285a5: imul r14, r10
    r14 = t192;

    // 0x142b285a9: xor r14, rsi
    r14 = t193;

    // 0x142b285b3: mov rcx, r14
    rcx = v5767;

    // 0x142b285b6: sub rcx, rax
    rcx = t194;

    // 0x142b285b9: sub rcx, rbx
    rcx = v5787;

    // 0x142b285bc: sub rcx, rdx
    rcx = v5795;

    // 0x142b285bf: sub rcx, r8
    rcx = v5803;

    // 0x142b285cc: add rax, rcx
    rax = t195;

    // 0x142b285cf: add rdi, qword ptr [rbp - 0xa0]
    rdi = t196;

    // 0x142b285d6: add rdi, r8
    rdi = v5829;

    // 0x142b285e3: add rcx, rdi
    rcx = t197;

    // 0x142b285ea: mov r12, r9
    r12 = v5749;

    // 0x142b285f1: add rcx, rax
    rcx = v5847;

    // 0x142b285f8: mov r14, qword ptr [rbp - 0x90]
    r14 = v2940;

    // 0x142b285ff: mov rax, qword ptr [rbp - 0x10]
    rax = v2818;

    // 0x142b28603: sub rax, r14
    rax = t198;

    // 0x142b2860a: mov r13, qword ptr [rbp - 0x50]
    r13 = v4516;

    // 0x142b2860e: mov r9, r13
    r9 = v5914;

    // 0x142b28611: imul r9, rax
    r9 = t199;

    // 0x142b2861a: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2988;

    // 0x142b2861e: mov ecx, edi
    rcx = t200;

    // 0x142b28620: and ecx, esi
    rcx = t201;

    // 0x142b28622: add ecx, ecx
    rcx = t202;

    // 0x142b28624: lea ebx, [rdi + rsi]
    rbx = t203;

    // 0x142b2862c: and ebx, eax
    rbx = t204;

    // 0x142b2862e: neg ecx
    rcx = t205;

    // 0x142b28630: add ecx, edi
    rcx = t206;

    // 0x142b28632: add ecx, 0x1c1acd0a
    rcx = t207;

    // 0x142b28638: and ecx, eax
    rcx = t208;

    // 0x142b2863a: mov r8, rdi
    r8 = v5924;

    // 0x142b2863d: shr r8, 0x1f
    r8 = t209;

    // 0x142b28641: mov rdx, rdi
    rdx = v5924;

    // 0x142b28644: mov rax, rdi
    rax = v5924;

    // 0x142b28647: shr rdx, 0x1e
    rdx = t210;

    // 0x142b2864b: and edx, 0x2eb1dcae
    rdx = t211;

    // 0x142b28655: setb dil
    rdi = t212;

    // 0x142b2865d: seta sil
    rsi = t213;

    // 0x142b28661: add r8d, edi
    r8 = t214;

    // 0x142b2866a: lea r10d, [r8 + r15]
    r10 = t215;

    // 0x142b2866e: mov ebx, r10d
    rbx = t215;

    // 0x142b28671: sub r10d, edx
    r10 = t216;

    // 0x142b28674: sub r10d, esi
    r10 = t217;

    // 0x142b28677: mov r11d, r10d
    r11 = t217;

    // 0x142b2867a: shl r10, 0x1f
    r10 = t218;

    // 0x142b2867e: or rcx, r10
    rcx = t219;

    // 0x142b28687: and ebx, r10d
    rbx = t220;

    // 0x142b2868a: and r11d, r10d
    r11 = t221;

    // 0x142b2868d: shr rax, 0x3e
    rax = t222;

    // 0x142b28698: sete r8b
    r8 = t223;

    // 0x142b2869c: and dil, r8b
    rdi = t224;

    // 0x142b286a2: setb r8b
    r8 = t225;

    // 0x142b286a6: or r8b, dil
    r8 = t226;

    // 0x142b286a9: add r8b, al
    r8 = t227;

    // 0x142b286af: seta bl
    rbx = t228;

    // 0x142b286b2: or edx, esi
    rdx = t229;

    // 0x142b286b4: neg edx
    rdx = t230;

    // 0x142b286bc: sete dl
    rdx = t231;

    // 0x142b286bf: and sil, dl
    rsi = t232;

    // 0x142b286c2: or sil, bl
    rsi = t233;

    // 0x142b286c5: sub r8b, sil
    r8 = t234;

    // 0x142b286c8: movzx esi, r8b
    rsi = t235;

    // 0x142b286cc: shl rsi, 0x3e
    rsi = t236;

    // 0x142b286da: and rcx, rax
    rcx = t237;

    // 0x142b286dd: lea rdx, [r9 + r14]
    rdx = t238;

    // 0x142b286e1: sub rcx, rdx
    rcx = t239;

    // 0x142b286e4: add rcx, rsi
    rcx = t240;

    // 0x142b286e7: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5895;

    // 0x142b286eb: sub rsi, r9
    rsi = t241;

    // 0x142b286ee: imul rcx, qword ptr [rbp - 0x40]
    rcx = v6260;

    // 0x142b286f3: add rdx, rcx
    rdx = t242;

    // 0x142b286f6: sub rsi, rcx
    rsi = t243;

    // 0x142b286f9: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5678;

    // 0x142b286fd: or rcx, qword ptr [rbp - 0x80]
    rcx = v5179;

    // 0x142b28701: mov rax, qword ptr [rbp - 8]
    rax = v5286;

    // 0x142b28705: or rax, qword ptr [rbp - 0x18]
    rax = v4853;

    // 0x142b28710: or rcx, r12
    rcx = v5859;

    // 0x142b2871a: or rax, rcx
    rax = v6309;

    // 0x142b28721: imul rsi, rax
    rsi = t244;

    // 0x142b28725: add rsi, rdx
    rsi = t245;

    // 0x142b28731: mov r14, qword ptr [rbp - 0x88]
    r14 = v3027;

    // 0x142b28738: mov r8, r14
    r8 = v6388;

    // 0x142b2873e: mov rax, r14
    rax = v6388;

    // 0x142b2874f: mov rcx, rdi
    rcx = v6415;

    // 0x142b2875d: mov r10, rdx
    r10 = v6428;

    // 0x142b2876b: add r10, r15
    r10 = v6441;

    // 0x142b2876e: mov r9, r10
    r9 = v6445;

    // 0x142b28771: add r10, rcx
    r10 = v6421;

    // 0x142b28774: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2831;

    // 0x142b28778: sub rcx, qword ptr [rbp - 0x38]
    rcx = t246;

    // 0x142b28780: imul r13, rcx
    r13 = t247;

    // 0x142b28807: mov rax, rcx
    rax = v6508;

    // 0x142b28894: mov rax, qword ptr [rbp - 0x20]
    rax = v4367;

    // 0x142b28898: mov rax, qword ptr [rax + r11]
    rax = v3284;

    // 0x142b2889c: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4382;

    // 0x142b288a3: mov rdi, qword ptr [rcx + r11]
    rdi = v3284;

    // 0x142b288a7: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4397;

    // 0x142b288ae: mov rcx, qword ptr [rcx + r11]
    rcx = v3284;

    // 0x142b288b2: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4412;

    // 0x142b288b9: mov r11, qword ptr [rbx + r11]
    r11 = v3284;

    // 0x142b288c1: mov r11, qword ptr [rbp - 0x78]
    r11 = v5872;

    // 0x142b288c5: mov r13, qword ptr [rbp - 0xe0]
    r13 = v2673;

    // 0x142b288d0: mov r11, qword ptr [rbp - 0x10]
    r11 = v6367;

    // 0x142b288fe: mov r9, qword ptr [rbp - 0x38]
    r9 = v3029;

    // 0x142b28902: mov r10, qword ptr [rbp - 0xa8]
    r10 = v6484;

    // 0x142b28909: lea r8, [r10 + r9]
    r8 = t248;

    // 0x142b2890d: sub rsi, r8
    rsi = t249;

    // 0x142b28910: add rsi, rdx
    rsi = t250;

    // 0x142b28913: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6465;

    // 0x142b28917: sub rdx, r10
    rdx = t251;

    // 0x142b2891a: mov r10, qword ptr [rbp - 0x40]
    r10 = v4809;

    // 0x142b2891e: imul rsi, r10
    rsi = v7057;

    // 0x142b28922: add r8, rsi
    r8 = t252;

    // 0x142b28925: sub rdx, rsi
    rdx = t253;

    // 0x142b28928: imul rdx, qword ptr [rbp - 0x68]
    rdx = t254;

    // 0x142b2892d: add rdx, r8
    rdx = t255;

    // 0x142b28934: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2940;

    // 0x142b2893e: mov r15, qword ptr [rbp - 0x60]
    r15 = v5678;

    // 0x142b28942: or r15, qword ptr [rbp - 0x70]
    r15 = v5749;

    // 0x142b2894a: add rdi, rdx
    rdi = v7120;

    // 0x142b28951: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2975;

    // 0x142b28955: sub rcx, rdx
    rcx = t256;

    // 0x142b2895c: add rcx, rdx
    rcx = v7162;

    // 0x142b28963: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2988;

    // 0x142b28967: sub rax, rcx
    rax = t257;

    // 0x142b2896e: add rax, rcx
    rax = v7195;

    // 0x142b28978: mov rax, qword ptr [rbp - 0x110]
    rax = v3014;

    // 0x142b2897f: sub rax, qword ptr [rbp - 0x100]
    rax = t258;

    // 0x142b28990: add rsi, rax
    rsi = t259;

    // 0x142b289a1: mov rax, qword ptr [rbp - 0x118]
    rax = v3068;

    // 0x142b289a8: sub rax, r12
    rax = t260;

    // 0x142b289b5: add rbx, rax
    rbx = t261;

    // 0x142b289b8: mov r14, rbx
    r14 = v7269;

    // 0x142b289bb: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4516;

    // 0x142b289bf: imul r14, rdi
    r14 = t262;

    // 0x142b289cd: imul rdx, rdi
    rdx = t263;

    // 0x142b289db: imul r11, rdi
    r11 = t264;

    // 0x142b289df: or rdi, r10
    rdi = t265;

    // 0x142b289e2: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6309;

    // 0x142b289e9: or rdi, rcx
    rdi = t266;

    // 0x142b289ec: mov rax, qword ptr [rbp - 0xb0]
    rax = v6327;

    // 0x142b289f3: or rax, rdi
    rax = v7306;

    // 0x142b289f6: imul rax, rsi
    rax = t267;

    // 0x142b289fa: add rax, qword ptr [rbp - 0x120]
    rax = t268;

    // 0x142b28a08: mov rax, qword ptr [rbp - 0x80]
    rax = v5179;

    // 0x142b28a0c: or rdi, rax
    rdi = v7306;

    // 0x142b28a0f: mov r10, qword ptr [rbp - 0x88]
    r10 = v3027;

    // 0x142b28a16: mov r8, qword ptr [rbp - 0x108]
    r8 = v3722;

    // 0x142b28a20: imul r10, rdi
    r10 = t269;

    // 0x142b28a32: imul rdi, r9
    rdi = t270;

    // 0x142b28a36: sub rdi, r8
    rdi = t271;

    // 0x142b28a39: add r8, r10
    r8 = t272;

    // 0x142b28a3c: sub rdi, r10
    rdi = t273;

    // 0x142b28a43: add rdi, r8
    rdi = v7386;

    // 0x142b28a4d: mov r8, qword ptr [rbp - 0x138]
    r8 = v3081;

    // 0x142b28a54: sub r8, r9
    r8 = t274;

    // 0x142b28a57: mov rdi, qword ptr [rbp - 8]
    rdi = v5286;

    // 0x142b28a5b: or rdi, rax
    rdi = v7345;

    // 0x142b28a66: imul rsi, r9
    rsi = t275;

    // 0x142b28a6a: sub rsi, r8
    rsi = v7459;

    // 0x142b28a71: add rsi, r8
    rsi = v7455;

    // 0x142b28a74: add rsi, r9
    rsi = v7043;

    // 0x142b28a7e: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3042;

    // 0x142b28a85: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3984;

    // 0x142b28a8c: sub rdi, rsi
    rdi = t276;

    // 0x142b28a93: add rdi, rsi
    rdi = v7502;

    // 0x142b28a9d: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3055;

    // 0x142b28aa4: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3967;

    // 0x142b28aab: sub rdi, rsi
    rdi = t277;

    // 0x142b28ab2: add rdi, rsi
    rdi = v7537;

    // 0x142b28ac6: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3400;

    // 0x142b28ad7: or rdi, qword ptr [rbp - 0x150]
    rdi = v2874;

    // 0x142b28ade: or rdi, rax
    rdi = v7345;

    // 0x142b28ae1: or rdi, rcx
    rdi = v7304;

    // 0x142b28ae4: imul rdi, qword ptr [rbp - 0x128]
    rdi = t278;

    // 0x142b28aec: mov r10, qword ptr [rbp - 0xf8]
    r10 = v4001;

    // 0x142b28af3: sub r10, rdi
    r10 = t279;

    // 0x142b28af6: mov r9, qword ptr [rbp - 0x130]
    r9 = v3214;

    // 0x142b28afd: add rdi, r9
    rdi = t280;

    // 0x142b28b0a: add r8, rdi
    r8 = t281;

    // 0x142b28b11: add r8, r10
    r8 = v7641;

    // 0x142b28b1e: sub r9, r14
    r9 = t282;

    // 0x142b28b2b: add rdi, r9
    rdi = t283;

    // 0x142b28b2e: mov r9, qword ptr [rbp - 0x40]
    r9 = v4809;

    // 0x142b28b32: imul rdi, r9
    rdi = v7690;

    // 0x142b28b36: sub rbx, r14
    rbx = t284;

    // 0x142b28b39: sub rbx, rdi
    rbx = t285;

    // 0x142b28b3c: imul rbx, qword ptr [rbp - 0x68]
    rbx = t286;

    // 0x142b28b41: add r14, r12
    r14 = t287;

    // 0x142b28b44: add r14, rdi
    r14 = t288;

    // 0x142b28b51: add rcx, r14
    rcx = t289;

    // 0x142b28b54: add rcx, rbx
    rcx = t290;

    // 0x142b28b5e: mov rax, qword ptr [rbp - 0x20]
    rax = v6944;

    // 0x142b28b87: add rcx, qword ptr [rbp - 0xc0]
    rcx = t291;

    // 0x142b28b93: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2805;

    // 0x142b28b9a: mov r8, qword ptr [rbp - 0x98]
    r8 = v3001;

    // 0x142b28bb1: add rsi, rcx
    rsi = v7831;

    // 0x142b28bbb: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4853;

    // 0x142b28bbf: or rsi, r9
    rsi = t292;

    // 0x142b28bcc: add rcx, r11
    rcx = t293;

    // 0x142b28bcf: imul rcx, rsi
    rcx = t294;

    // 0x142b28bd3: sub r11, rcx
    r11 = t295;

    // 0x142b28be0: add rsi, r11
    rsi = t296;

    // 0x142b28be8: sub r11, rsi
    r11 = v7881;

    // 0x142b28bf5: add rdi, r11
    rdi = t297;

    // 0x142b28bfc: add rdx, r8
    rdx = t298;

    // 0x142b28bff: add rdx, rcx
    rdx = t299;

    // 0x142b28c02: add rdx, rsi
    rdx = v7933;

    // 0x142b28c05: add rdx, rdi
    rdx = v7941;

    // 0x142b28c12: add rcx, rdx
    rcx = t300;

    // 0x142b28c15: add rcx, qword ptr [rbp - 0x78]
    rcx = t301;

    // 0x142b28c19: mov r12, r13
    r12 = v6959;

    // 0x142b28c23: pop rbp
    rbp = v2057;

    // 0x1404065e1: mov rsp, r12
    rsp = v7975;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6972;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7101;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7143;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7176;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7209;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7326;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7483;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7518;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7553;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7653;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7750;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v8059;

    // 0x14001603c: mov rax, rcx
    rax = v8003;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v8003;

    // 0x140016056: imul r10, r9
    r10 = t302;

    // 0x14001605a: mov rbx, r10
    rbx = v8147;

    // 0x14001605d: shr rbx, 0x20
    rbx = t303;

    // 0x140016061: mov rcx, r10
    rcx = v8147;

    // 0x140016064: shr rcx, 0x3c
    rcx = t304;

    // 0x140016068: shr rbx, cl
    rbx = t305;

    // 0x14001606b: xor rbx, r10
    rbx = t306;

    // 0x14001606e: imul rbx, r9
    rbx = t307;

    // 0x140016072: xor rbx, rax
    rbx = t308;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t309;

    // 0x140016099: xor rdi, rax
    rdi = t310;

    // 0x14001609c: xor rdi, rcx
    rdi = t311;

    // 0x14001609f: imul rbx, rdx
    rbx = t312;

    // 0x1400160aa: sub rax, rbx
    rax = t313;

    // 0x1400160ad: mov rcx, rdi
    rcx = v8222;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t314;
    *(uint8_t*)0x7fff001fee4e = t315;
    *(uint8_t*)0x7fff001fee4d = t316;
    *(uint8_t*)0x7fff001fee4c = t317;
    *(uint8_t*)0x7fff001fee4b = t318;
    *(uint8_t*)0x7fff001fee4a = t319;
    *(uint8_t*)0x7fff001fee49 = t320;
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
    *(uint8_t*)0x7fff001fee77 = t321;
    *(uint8_t*)0x7fff001fee76 = t322;
    *(uint8_t*)0x7fff001fee75 = t323;
    *(uint8_t*)0x7fff001fee74 = t324;
    *(uint8_t*)0x7fff001fee73 = t325;
    *(uint8_t*)0x7fff001fee72 = t326;
    *(uint8_t*)0x7fff001fee71 = t327;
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
    *(uint8_t*)0x7fff001fee97 = t328;
    *(uint8_t*)0x7fff001fee96 = t329;
    *(uint8_t*)0x7fff001fee95 = t330;
    *(uint8_t*)0x7fff001fee94 = t331;
    *(uint8_t*)0x7fff001fee93 = t332;
    *(uint8_t*)0x7fff001fee92 = t333;
    *(uint8_t*)0x7fff001fee91 = t334;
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
    *(uint8_t*)0x7fff001feecf = t335;
    *(uint8_t*)0x7fff001feece = t336;
    *(uint8_t*)0x7fff001feecd = t337;
    *(uint8_t*)0x7fff001feecc = t338;
    *(uint8_t*)0x7fff001feecb = t339;
    *(uint8_t*)0x7fff001feeca = t340;
    *(uint8_t*)0x7fff001feec9 = t341;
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
    *(uint8_t*)0x7fff001fee27 = t342;
    *(uint8_t*)0x7fff001fee26 = t343;
    *(uint8_t*)0x7fff001fee25 = t344;
    *(uint8_t*)0x7fff001fee24 = t345;
    *(uint8_t*)0x7fff001fee23 = t346;
    *(uint8_t*)0x7fff001fee22 = t347;
    *(uint8_t*)0x7fff001fee21 = t348;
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
    *(uint8_t*)0x7fff001fef2f = t349;
    *(uint8_t*)0x7fff001fef2e = t350;
    *(uint8_t*)0x7fff001fef2d = t351;
    *(uint8_t*)0x7fff001fef2c = t352;
    *(uint8_t*)0x7fff001fef2b = t353;
    *(uint8_t*)0x7fff001fef2a = t354;
    *(uint8_t*)0x7fff001fef29 = t355;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t356;
    *(uint8_t*)0x7fff001fef3e = t357;
    *(uint8_t*)0x7fff001fef3d = t358;
    *(uint8_t*)0x7fff001fef3c = t359;
    *(uint8_t*)0x7fff001fef3b = t360;
    *(uint8_t*)0x7fff001fef3a = t361;
    *(uint8_t*)0x7fff001fef39 = t362;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t363;
    *(uint8_t*)0x7fff001fef46 = t364;
    *(uint8_t*)0x7fff001fef45 = t365;
    *(uint8_t*)0x7fff001fef44 = t366;
    *(uint8_t*)0x7fff001fef43 = t367;
    *(uint8_t*)0x7fff001fef42 = t368;
    *(uint8_t*)0x7fff001fef41 = t369;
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
    *(uint8_t*)0x7fff001fef67 = t370;
    *(uint8_t*)0x7fff001fef66 = t371;
    *(uint8_t*)0x7fff001fef65 = t372;
    *(uint8_t*)0x7fff001fef64 = t373;
    *(uint8_t*)0x7fff001fef63 = t374;
    *(uint8_t*)0x7fff001fef62 = t375;
    *(uint8_t*)0x7fff001fef61 = t376;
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
    *(uint8_t*)0x7fff001fef97 = t377;
    *(uint8_t*)0x7fff001fef96 = t378;
    *(uint8_t*)0x7fff001fef95 = t379;
    *(uint8_t*)0x7fff001fef94 = t380;
    *(uint8_t*)0x7fff001fef93 = t381;
    *(uint8_t*)0x7fff001fef92 = t382;
    *(uint8_t*)0x7fff001fef91 = t383;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t384;
    *(uint8_t*)0x7fff001fef9e = t385;
    *(uint8_t*)0x7fff001fef9d = t386;
    *(uint8_t*)0x7fff001fef9c = t387;
    *(uint8_t*)0x7fff001fef9b = t388;
    *(uint8_t*)0x7fff001fef9a = t389;
    *(uint8_t*)0x7fff001fef99 = t390;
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
    *(uint8_t*)0x7fff001fefb7 = t391;
    *(uint8_t*)0x7fff001fefb6 = t392;
    *(uint8_t*)0x7fff001fefb5 = t393;
    *(uint8_t*)0x7fff001fefb4 = t394;
    *(uint8_t*)0x7fff001fefb3 = t395;
    *(uint8_t*)0x7fff001fefb2 = t396;
    *(uint8_t*)0x7fff001fefb1 = t397;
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

    // 0x1403f5e12: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426b523a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426b5248: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1426b525d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142b27b8b: push rbp
    *(uint8_t*)0x7fff001fee37 = t370;
    *(uint8_t*)0x7fff001fee36 = t371;
    *(uint8_t*)0x7fff001fee35 = t372;
    *(uint8_t*)0x7fff001fee34 = t373;
    *(uint8_t*)0x7fff001fee33 = t374;
    *(uint8_t*)0x7fff001fee32 = t375;
    *(uint8_t*)0x7fff001fee31 = t376;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142b27b9a: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xd1;
    *(uint8_t*)0x7fff001fed96 = 0x11;
    *(uint8_t*)0x7fff001fed95 = 0x33;
    *(uint8_t*)0x7fff001fed94 = 0x74;
    *(uint8_t*)0x7fff001fed93 = 0x7b;
    *(uint8_t*)0x7fff001fed92 = 0x9e;
    *(uint8_t*)0x7fff001fed91 = 0xb9;
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x142b27ba6: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t398;
    *(uint8_t*)0x7fff001fee26 = t399;
    *(uint8_t*)0x7fff001fee25 = t400;
    *(uint8_t*)0x7fff001fee24 = t401;
    *(uint8_t*)0x7fff001fee23 = t402;
    *(uint8_t*)0x7fff001fee22 = t403;
    *(uint8_t*)0x7fff001fee21 = t404;
    *(uint64_t*)0x7fff001fee20 = v2818;

    // 0x142b27baf: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t405;
    *(uint8_t*)0x7fff001fedee = t406;
    *(uint8_t*)0x7fff001feded = t407;
    *(uint8_t*)0x7fff001fedec = t408;
    *(uint8_t*)0x7fff001fedeb = t409;
    *(uint8_t*)0x7fff001fedea = t410;
    *(uint8_t*)0x7fff001fede9 = t411;
    *(uint64_t*)0x7fff001fede8 = v2831;

    // 0x142b27bdc: cmp r11, rax
    *(bytes<0>*)<sym> = 0x89955c8cc3e15e5;

    // 0x142b27be3: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2874;

    // 0x142b27bf6: cmp r11, rax
    *(bytes<0>*)<sym> = 0x89955c8cc3e15e6;

    // 0x142b27c25: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v2940;

    // 0x142b27c3e: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t412;
    *(uint8_t*)0x7fff001fedde = t413;
    *(uint8_t*)0x7fff001feddd = t414;
    *(uint8_t*)0x7fff001feddc = t415;
    *(uint8_t*)0x7fff001feddb = t416;
    *(uint8_t*)0x7fff001fedda = t417;
    *(uint8_t*)0x7fff001fedd9 = t418;
    *(uint64_t*)0x7fff001fedd8 = v2975;

    // 0x142b27c4a: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t419;
    *(uint8_t*)0x7fff001fee0e = t420;
    *(uint8_t*)0x7fff001fee0d = t421;
    *(uint8_t*)0x7fff001fee0c = t422;
    *(uint8_t*)0x7fff001fee0b = t423;
    *(uint8_t*)0x7fff001fee0a = t424;
    *(uint8_t*)0x7fff001fee09 = t425;
    *(uint64_t*)0x7fff001fee08 = v2988;

    // 0x142b27c56: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3001;

    // 0x142b27c65: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t426;
    *(uint8_t*)0x7fff001fed26 = t427;
    *(uint8_t*)0x7fff001fed25 = t428;
    *(uint8_t*)0x7fff001fed24 = t429;
    *(uint8_t*)0x7fff001fed23 = t430;
    *(uint8_t*)0x7fff001fed22 = t431;
    *(uint8_t*)0x7fff001fed21 = t432;
    *(uint64_t*)0x7fff001fed20 = v3014;

    // 0x142b27c7c: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t433;
    *(uint8_t*)0x7fff001fedfe = t434;
    *(uint8_t*)0x7fff001fedfd = t435;
    *(uint8_t*)0x7fff001fedfc = t436;
    *(uint8_t*)0x7fff001fedfb = t437;
    *(uint8_t*)0x7fff001fedfa = t438;
    *(uint8_t*)0x7fff001fedf9 = t439;
    *(uint64_t*)0x7fff001fedf8 = v3029;

    // 0x142b27c88: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t440;
    *(uint8_t*)0x7fff001fecf6 = t441;
    *(uint8_t*)0x7fff001fecf5 = t442;
    *(uint8_t*)0x7fff001fecf4 = t443;
    *(uint8_t*)0x7fff001fecf3 = t444;
    *(uint8_t*)0x7fff001fecf2 = t445;
    *(uint8_t*)0x7fff001fecf1 = t446;
    *(uint64_t*)0x7fff001fecf0 = v3042;

    // 0x142b27c97: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t447;
    *(uint8_t*)0x7fff001fecee = t448;
    *(uint8_t*)0x7fff001feced = t449;
    *(uint8_t*)0x7fff001fecec = t450;
    *(uint8_t*)0x7fff001feceb = t451;
    *(uint8_t*)0x7fff001fecea = t452;
    *(uint8_t*)0x7fff001fece9 = t453;
    *(uint64_t*)0x7fff001fece8 = v3055;

    // 0x142b27ca6: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t454;
    *(uint8_t*)0x7fff001fed1e = t455;
    *(uint8_t*)0x7fff001fed1d = t456;
    *(uint8_t*)0x7fff001fed1c = t457;
    *(uint8_t*)0x7fff001fed1b = t458;
    *(uint8_t*)0x7fff001fed1a = t459;
    *(uint8_t*)0x7fff001fed19 = t460;
    *(uint64_t*)0x7fff001fed18 = v3068;

    // 0x142b27cb5: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x142b27cbc: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x9d;
    *(uint8_t*)0x7fff001fecfe = 0xb;
    *(uint8_t*)0x7fff001fecfd = 0x53;
    *(uint8_t*)0x7fff001fecfc = 0xbf;
    *(uint8_t*)0x7fff001fecfb = 0xdc;
    *(uint8_t*)0x7fff001fecfa = 0xad;
    *(uint8_t*)0x7fff001fecf9 = 0x43;
    *(uint64_t*)0x7fff001fecf8 = v3081;

    // 0x142b27cd5: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fecdf = t412;
    *(uint8_t*)0x7fff001fecde = t413;
    *(uint8_t*)0x7fff001fecdd = t414;
    *(uint8_t*)0x7fff001fecdc = t415;
    *(uint8_t*)0x7fff001fecdb = t416;
    *(uint8_t*)0x7fff001fecda = t417;
    *(uint8_t*)0x7fff001fecd9 = t418;
    *(uint64_t*)0x7fff001fecd8 = v2975;

    // 0x142b27d3d: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x5;
    *(uint8_t*)0x7fff001fed06 = 0xa2;
    *(uint8_t*)0x7fff001fed05 = 0xb3;
    *(uint8_t*)0x7fff001fed04 = 0xb2;
    *(uint8_t*)0x7fff001fed03 = 0x9f;
    *(uint8_t*)0x7fff001fed02 = 0x1e;
    *(uint8_t*)0x7fff001fed01 = 0x20;
    *(uint64_t*)0x7fff001fed00 = v3214;

    // 0x142b27d54: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t461;
    *(uint8_t*)0x7fff001fed0e = t462;
    *(uint8_t*)0x7fff001fed0d = t463;
    *(uint8_t*)0x7fff001fed0c = t464;
    *(uint8_t*)0x7fff001fed0b = t465;
    *(uint8_t*)0x7fff001fed0a = t466;
    *(uint8_t*)0x7fff001fed09 = t467;
    *(uint64_t*)0x7fff001fed08 = v3243;

    // 0x142b27d68: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x16;
    *(uint8_t*)0x7fff001fed36 = 0x2c;
    *(uint8_t*)0x7fff001fed35 = 0x2e;
    *(uint8_t*)0x7fff001fed34 = 0x66;
    *(uint8_t*)0x7fff001fed33 = 0x49;
    *(uint8_t*)0x7fff001fed32 = 0x53;
    *(uint8_t*)0x7fff001fed31 = 0x14;
    *(uint64_t*)0x7fff001fed30 = v3264;

    // 0x142b27d7c: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0xf9;
    *(uint8_t*)0x7fff001fed16 = 0xb4;
    *(uint8_t*)0x7fff001fed15 = 0x4f;
    *(uint8_t*)0x7fff001fed14 = 0x35;
    *(uint8_t*)0x7fff001fed13 = 0x7e;
    *(uint8_t*)0x7fff001fed12 = 0xe4;
    *(uint8_t*)0x7fff001fed11 = 0x37;
    *(uint64_t*)0x7fff001fed10 = v3284;

    // 0x142b27d87: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2957;

    // 0x142b27d98: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xe3dff4caa3b0fb9e;

    // 0x142b27d9f: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v3335;

    // 0x142b27dad: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x7fff001fecdf = 0xf9;
    *(uint8_t*)0x7fff001fecde = 0xb4;
    *(uint8_t*)0x7fff001fecdd = 0x4f;
    *(uint8_t*)0x7fff001fecdc = 0x35;
    *(uint8_t*)0x7fff001fecdb = 0x7e;
    *(uint8_t*)0x7fff001fecda = 0xe4;
    *(uint8_t*)0x7fff001fecd9 = 0x37;
    *(uint64_t*)0x7fff001fecd8 = v3284;

    // 0x142b27dd8: cmp r11, rax
    *(bytes<0>*)<sym> = 0x83ee9e5729e13a84;

    // 0x142b27e3b: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3027;

    // 0x142b27ea6: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b27eae: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b27ec6: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x92;
    *(uint8_t*)0x7fff001fed2e = 0x3a;
    *(uint8_t*)0x7fff001fed2d = 0xce;
    *(uint8_t*)0x7fff001fed2c = 0x79;
    *(uint8_t*)0x7fff001fed2b = 0x2e;
    *(uint8_t*)0x7fff001fed2a = 0xcd;
    *(uint8_t*)0x7fff001fed29 = 0xb7;
    *(uint64_t*)0x7fff001fed28 = v3722;

    // 0x142b27f29: mov qword ptr [rax + r14], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v3826;

    // 0x142b27fac: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xf9;
    *(uint8_t*)0x7fff001fed46 = 0xb4;
    *(uint8_t*)0x7fff001fed45 = 0x4f;
    *(uint8_t*)0x7fff001fed44 = 0x35;
    *(uint8_t*)0x7fff001fed43 = 0x7e;
    *(uint8_t*)0x7fff001fed42 = 0xe4;
    *(uint8_t*)0x7fff001fed41 = 0x37;
    *(uint64_t*)0x7fff001fed40 = v3967;

    // 0x142b27fbb: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xf9;
    *(uint8_t*)0x7fff001fed4e = 0xb4;
    *(uint8_t*)0x7fff001fed4d = 0x4f;
    *(uint8_t*)0x7fff001fed4c = 0x35;
    *(uint8_t*)0x7fff001fed4b = 0x7e;
    *(uint8_t*)0x7fff001fed4a = 0xe4;
    *(uint8_t*)0x7fff001fed49 = 0x37;
    *(uint64_t*)0x7fff001fed48 = v3984;

    // 0x142b27fca: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0xf9;
    *(uint8_t*)0x7fff001fed3e = 0xb3;
    *(uint8_t*)0x7fff001fed3d = 0xcf;
    *(uint8_t*)0x7fff001fed3c = 0x36;
    *(uint8_t*)0x7fff001fed3b = 0x7e;
    *(uint8_t*)0x7fff001fed3a = 0xc4;
    *(uint8_t*)0x7fff001fed39 = 0x47;
    *(uint64_t*)0x7fff001fed38 = v4001;

    // 0x142b27ffb: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x1e;
    *(uint8_t*)0x7fff001fee06 = 0xae;
    *(uint8_t*)0x7fff001fee05 = 0xc8;
    *(uint8_t*)0x7fff001fee04 = 0x35;
    *(uint8_t*)0x7fff001fee03 = 0x47;
    *(uint8_t*)0x7fff001fee02 = 0x8;
    *(uint8_t*)0x7fff001fee01 = 0xa0;
    *(uint64_t*)0x7fff001fee00 = v3400;

    // 0x142b28114: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v4367;

    // 0x142b2811c: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4382;

    // 0x142b28127: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4397;

    // 0x142b28132: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4412;

    // 0x142b2817b: cmp rbx, rcx
    *(bytes<0>*)<sym> = t468;

    // 0x142b28186: and ecx, esi
    *(bytes<0>*)<sym> = t469;

    // 0x142b2818b: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t470;
    *(uint8_t*)0x7fff001fede6 = t471;
    *(uint8_t*)0x7fff001fede5 = t472;
    *(uint8_t*)0x7fff001fede4 = t473;
    *(uint8_t*)0x7fff001fede3 = t474;
    *(uint8_t*)0x7fff001fede2 = t475;
    *(uint8_t*)0x7fff001fede1 = t476;
    *(uint64_t*)0x7fff001fede0 = v4516;

    // 0x142b2828b: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4809;

    // 0x142b282ab: and ecx, r8d
    *(bytes<0>*)<sym> = t477;

    // 0x142b282b1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t478;
    *(uint8_t*)0x7fff001fee1e = t479;
    *(uint8_t*)0x7fff001fee1d = t480;
    *(uint8_t*)0x7fff001fee1c = t481;
    *(uint8_t*)0x7fff001fee1b = t482;
    *(uint8_t*)0x7fff001fee1a = t483;
    *(uint8_t*)0x7fff001fee19 = t484;
    *(uint64_t*)0x7fff001fee18 = v4853;

    // 0x142b283c4: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5179;

    // 0x142b2840f: cmp r11, rcx
    *(bytes<0>*)<sym> = t485;

    // 0x142b28423: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v5286;

    // 0x142b2856b: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5678;

    // 0x142b285ac: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t486;
    *(uint8_t*)0x7fff001fed76 = t487;
    *(uint8_t*)0x7fff001fed75 = t488;
    *(uint8_t*)0x7fff001fed74 = t489;
    *(uint8_t*)0x7fff001fed73 = t490;
    *(uint8_t*)0x7fff001fed72 = t491;
    *(uint8_t*)0x7fff001fed71 = t492;
    *(uint64_t*)0x7fff001fed70 = v5767;

    // 0x142b285ed: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5749;

    // 0x142b285f4: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t493;
    *(uint8_t*)0x7fff001fedbe = t494;
    *(uint8_t*)0x7fff001fedbd = t495;
    *(uint8_t*)0x7fff001fedbc = t496;
    *(uint8_t*)0x7fff001fedbb = t497;
    *(uint8_t*)0x7fff001fedba = t498;
    *(uint8_t*)0x7fff001fedb9 = t499;
    *(uint64_t*)0x7fff001fedb8 = v5872;

    // 0x142b28606: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t500;
    *(uint8_t*)0x7fff001fee26 = t501;
    *(uint8_t*)0x7fff001fee25 = t502;
    *(uint8_t*)0x7fff001fee24 = t503;
    *(uint8_t*)0x7fff001fee23 = t504;
    *(uint8_t*)0x7fff001fee22 = t505;
    *(uint8_t*)0x7fff001fee21 = t506;
    *(uint64_t*)0x7fff001fee20 = v5895;

    // 0x142b2861e: mov ecx, edi
    *(bytes<0>*)<sym> = t507;

    // 0x142b28620: and ecx, esi
    *(bytes<0>*)<sym> = t508;

    // 0x142b28622: add ecx, ecx
    *(bytes<0>*)<sym> = t509;

    // 0x142b28624: lea ebx, [rdi + rsi]
    *(bytes<0>*)<sym> = t510;

    // 0x142b2862c: and ebx, eax
    *(bytes<0>*)<sym> = t511;

    // 0x142b2862e: neg ecx
    *(bytes<0>*)<sym> = t512;

    // 0x142b28630: add ecx, edi
    *(bytes<0>*)<sym> = t513;

    // 0x142b28632: add ecx, 0x1c1acd0a
    *(bytes<0>*)<sym> = t514;

    // 0x142b28638: and ecx, eax
    *(bytes<0>*)<sym> = t515;

    // 0x142b2864b: and edx, 0x2eb1dcae
    *(bytes<0>*)<sym> = t516;

    // 0x142b28653: cmp ebx, esi
    *(bytes<0>*)<sym> = t517;

    // 0x142b2865b: cmp ecx, ebx
    *(bytes<0>*)<sym> = t518;

    // 0x142b28661: add r8d, edi
    *(bytes<0>*)<sym> = t519;

    // 0x142b2866a: lea r10d, [r8 + r15]
    *(bytes<0>*)<sym> = t520;

    // 0x142b28671: sub r10d, edx
    *(bytes<0>*)<sym> = t521;

    // 0x142b28674: sub r10d, esi
    *(bytes<0>*)<sym> = t522;

    // 0x142b28687: and ebx, r10d
    *(bytes<0>*)<sym> = t523;

    // 0x142b2868a: and r11d, r10d
    *(bytes<0>*)<sym> = t524;

    // 0x142b28691: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t525;

    // 0x142b2869f: cmp ebx, r15d
    *(bytes<0>*)<sym> = t526;

    // 0x142b286ac: cmp r11d, ebx
    *(bytes<0>*)<sym> = t527;

    // 0x142b286b2: or edx, esi
    *(bytes<0>*)<sym> = t528;

    // 0x142b286b4: neg edx
    *(bytes<0>*)<sym> = t529;

    // 0x142b286b6: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t530;

    // 0x142b286c8: movzx esi, r8b
    *(bytes<0>*)<sym> = t531;
    *(bytes<0>*)<sym> = t532;

    // 0x142b28709: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t533;
    *(uint8_t*)0x7fff001fed7e = t534;
    *(uint8_t*)0x7fff001fed7d = t535;
    *(uint8_t*)0x7fff001fed7c = t536;
    *(uint8_t*)0x7fff001fed7b = t482;
    *(uint8_t*)0x7fff001fed7a = t483;
    *(uint8_t*)0x7fff001fed79 = t484;
    *(uint64_t*)0x7fff001fed78 = v6309;

    // 0x142b28713: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6327;

    // 0x142b2871d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t537;
    *(uint8_t*)0x7fff001fedce = t538;
    *(uint8_t*)0x7fff001fedcd = t539;
    *(uint8_t*)0x7fff001fedcc = t540;
    *(uint8_t*)0x7fff001fedcb = t482;
    *(uint8_t*)0x7fff001fedca = t483;
    *(uint8_t*)0x7fff001fedc9 = t484;
    *(uint64_t*)0x7fff001fedc8 = v6345;

    // 0x142b28728: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t541;
    *(uint8_t*)0x7fff001fee26 = t542;
    *(uint8_t*)0x7fff001fee25 = t543;
    *(uint8_t*)0x7fff001fee24 = t544;
    *(uint8_t*)0x7fff001fee23 = t545;
    *(uint8_t*)0x7fff001fee22 = t546;
    *(uint8_t*)0x7fff001fee21 = t547;
    *(uint64_t*)0x7fff001fee20 = v6367;

    // 0x142b2877c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t548;
    *(uint8_t*)0x7fff001fedee = t549;
    *(uint8_t*)0x7fff001feded = t550;
    *(uint8_t*)0x7fff001fedec = t551;
    *(uint8_t*)0x7fff001fedeb = t552;
    *(uint8_t*)0x7fff001fedea = t553;
    *(uint8_t*)0x7fff001fede9 = t554;
    *(uint64_t*)0x7fff001fede8 = v6465;

    // 0x142b28784: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = t555;
    *(uint8_t*)0x7fff001fed8e = t556;
    *(uint8_t*)0x7fff001fed8d = t557;
    *(uint8_t*)0x7fff001fed8c = t558;
    *(uint8_t*)0x7fff001fed8b = t559;
    *(uint8_t*)0x7fff001fed8a = t560;
    *(uint8_t*)0x7fff001fed89 = t561;
    *(uint64_t*)0x7fff001fed88 = v6484;

    // 0x142b287cd: cmp r13d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b287d6: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b28810: cmp r15, r9
    *(bytes<0>*)<sym> = v6441;

    // 0x142b28816: cmp rcx, r9
    *(bytes<0>*)<sym> = v6508;

    // 0x142b28863: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b28875: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b2887f: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b2888b: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b288bd: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0xf9;
    *(uint8_t*)0x7fff001fee16 = 0xb4;
    *(uint8_t*)0x7fff001fee15 = 0x4f;
    *(uint8_t*)0x7fff001fee14 = 0x35;
    *(uint8_t*)0x7fff001fee13 = 0x7e;
    *(uint8_t*)0x7fff001fee12 = 0xe4;
    *(uint8_t*)0x7fff001fee11 = 0x37;
    *(uint64_t*)0x7fff001fee10 = v6944;

    // 0x142b288cc: mov qword ptr [r13], r11
    *(uint8_t*)0x7fff001fee47 = t562;
    *(uint8_t*)0x7fff001fee46 = t563;
    *(uint8_t*)0x7fff001fee45 = t564;
    *(uint8_t*)0x7fff001fee44 = t565;
    *(uint8_t*)0x7fff001fee43 = t566;
    *(uint8_t*)0x7fff001fee42 = t567;
    *(uint8_t*)0x7fff001fee41 = t568;
    *(uint64_t*)0x7fff001fee40 = v6957;

    // 0x142b288d4: mov qword ptr [r13 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t569;
    *(uint8_t*)0x7fff001fee4e = t570;
    *(uint8_t*)0x7fff001fee4d = t571;
    *(uint8_t*)0x7fff001fee4c = t572;
    *(uint8_t*)0x7fff001fee4b = t573;
    *(uint8_t*)0x7fff001fee4a = t574;
    *(uint8_t*)0x7fff001fee49 = t575;
    *(uint64_t*)0x7fff001fee48 = v6972;

    // 0x142b28930: mov qword ptr [r13 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t576;
    *(uint8_t*)0x7fff001fee76 = t577;
    *(uint8_t*)0x7fff001fee75 = t578;
    *(uint8_t*)0x7fff001fee74 = t579;
    *(uint8_t*)0x7fff001fee73 = t580;
    *(uint8_t*)0x7fff001fee72 = t581;
    *(uint8_t*)0x7fff001fee71 = t582;
    *(uint64_t*)0x7fff001fee70 = v7101;

    // 0x142b2894d: mov qword ptr [r13 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7143;

    // 0x142b2895f: mov qword ptr [r13 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t583;
    *(uint8_t*)0x7fff001fee96 = t584;
    *(uint8_t*)0x7fff001fee95 = t585;
    *(uint8_t*)0x7fff001fee94 = t586;
    *(uint8_t*)0x7fff001fee93 = t587;
    *(uint8_t*)0x7fff001fee92 = t588;
    *(uint8_t*)0x7fff001fee91 = t589;
    *(uint64_t*)0x7fff001fee90 = v7176;

    // 0x142b28971: mov qword ptr [r13 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t590;
    *(uint8_t*)0x7fff001feece = t591;
    *(uint8_t*)0x7fff001feecd = t592;
    *(uint8_t*)0x7fff001feecc = t593;
    *(uint8_t*)0x7fff001feecb = t594;
    *(uint8_t*)0x7fff001feeca = t595;
    *(uint8_t*)0x7fff001feec9 = t596;
    *(uint64_t*)0x7fff001feec8 = v7209;

    // 0x142b28a01: mov qword ptr [r13 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t597;
    *(uint8_t*)0x7fff001fef2e = t598;
    *(uint8_t*)0x7fff001fef2d = t599;
    *(uint8_t*)0x7fff001fef2c = t600;
    *(uint8_t*)0x7fff001fef2b = t601;
    *(uint8_t*)0x7fff001fef2a = t602;
    *(uint8_t*)0x7fff001fef29 = t603;
    *(uint64_t*)0x7fff001fef28 = v7326;

    // 0x142b28a46: mov qword ptr [r13 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t604;
    *(uint8_t*)0x7fff001fef36 = t605;
    *(uint8_t*)0x7fff001fef35 = t606;
    *(uint8_t*)0x7fff001fef34 = t607;
    *(uint8_t*)0x7fff001fef33 = t608;
    *(uint8_t*)0x7fff001fef32 = t609;
    *(uint8_t*)0x7fff001fef31 = t610;
    *(uint64_t*)0x7fff001fef30 = v7406;

    // 0x142b28a5e: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7437;

    // 0x142b28a77: mov qword ptr [r13 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t611;
    *(uint8_t*)0x7fff001fef46 = t612;
    *(uint8_t*)0x7fff001fef45 = t613;
    *(uint8_t*)0x7fff001fef44 = t614;
    *(uint8_t*)0x7fff001fef43 = t615;
    *(uint8_t*)0x7fff001fef42 = t616;
    *(uint8_t*)0x7fff001fef41 = t617;
    *(uint64_t*)0x7fff001fef40 = v7483;

    // 0x142b28a96: mov qword ptr [r13 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t618;
    *(uint8_t*)0x7fff001fef66 = t619;
    *(uint8_t*)0x7fff001fef65 = t620;
    *(uint8_t*)0x7fff001fef64 = t621;
    *(uint8_t*)0x7fff001fef63 = t622;
    *(uint8_t*)0x7fff001fef62 = t623;
    *(uint8_t*)0x7fff001fef61 = t624;
    *(uint64_t*)0x7fff001fef60 = v7518;

    // 0x142b28ab5: mov qword ptr [r13 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t625;
    *(uint8_t*)0x7fff001fef96 = t626;
    *(uint8_t*)0x7fff001fef95 = t627;
    *(uint8_t*)0x7fff001fef94 = t628;
    *(uint8_t*)0x7fff001fef93 = t629;
    *(uint8_t*)0x7fff001fef92 = t630;
    *(uint8_t*)0x7fff001fef91 = t631;
    *(uint64_t*)0x7fff001fef90 = v7553;

    // 0x142b28b14: mov qword ptr [r13 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t632;
    *(uint8_t*)0x7fff001fef9e = t633;
    *(uint8_t*)0x7fff001fef9d = t634;
    *(uint8_t*)0x7fff001fef9c = t635;
    *(uint8_t*)0x7fff001fef9b = t636;
    *(uint8_t*)0x7fff001fef9a = t637;
    *(uint8_t*)0x7fff001fef99 = t638;
    *(uint64_t*)0x7fff001fef98 = v7653;

    // 0x142b28b57: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t639;
    *(uint8_t*)0x7fff001fefb6 = t640;
    *(uint8_t*)0x7fff001fefb5 = t641;
    *(uint8_t*)0x7fff001fefb4 = t642;
    *(uint8_t*)0x7fff001fefb3 = t643;
    *(uint8_t*)0x7fff001fefb2 = t644;
    *(uint8_t*)0x7fff001fefb1 = t645;
    *(uint64_t*)0x7fff001fefb0 = v7750;

    // 0x142b28b62: mov qword ptr [r13 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7769;

    // 0x142b28b76: mov qword ptr [r13 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7784;

    // 0x142b28bb4: mov qword ptr [r13 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v7839;

    // 0x1404065e4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x65;
    *(uint64_t*)0x7fff001fee38 = 0x1404065e9;

    // 0x1404065f1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x65;
    *(uint64_t*)0x7fff001feff8 = 0x1404065f5;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t646;
    *(uint8_t*)0x7fff001feff6 = t647;
    *(uint8_t*)0x7fff001feff5 = t648;
    *(uint8_t*)0x7fff001feff4 = t649;
    *(uint8_t*)0x7fff001feff3 = t650;
    *(uint8_t*)0x7fff001feff2 = t651;
    *(uint8_t*)0x7fff001feff1 = t652;
    *(uint64_t*)0x7fff001feff0 = v8015;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t653;
    *(uint8_t*)0x7fff001fefee = t654;
    *(uint8_t*)0x7fff001fefed = t655;
    *(uint8_t*)0x7fff001fefec = t656;
    *(uint8_t*)0x7fff001fefeb = t657;
    *(uint8_t*)0x7fff001fefea = t658;
    *(uint8_t*)0x7fff001fefe9 = t659;
    *(uint64_t*)0x7fff001fefe8 = v8023;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t660;
    *(uint8_t*)0x7fff001fefe6 = t661;
    *(uint8_t*)0x7fff001fefe5 = t662;
    *(uint8_t*)0x7fff001fefe4 = t663;
    *(uint8_t*)0x7fff001fefe3 = t664;
    *(uint8_t*)0x7fff001fefe2 = t665;
    *(uint8_t*)0x7fff001fefe1 = t666;
    *(uint64_t*)0x7fff001fefe0 = v8055;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t667;
    *(uint8_t*)0x7fff001fefde = t668;
    *(uint8_t*)0x7fff001fefdd = t669;
    *(uint8_t*)0x7fff001fefdc = t670;
    *(uint8_t*)0x7fff001fefdb = t671;
    *(uint8_t*)0x7fff001fefda = t672;
    *(uint8_t*)0x7fff001fefd9 = t673;
    *(uint64_t*)0x7fff001fefd8 = v8053;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff03f = t674;
    *(uint8_t*)0x7fff001ff03e = t675;
    *(uint8_t*)0x7fff001ff03d = t676;
    *(uint8_t*)0x7fff001ff03c = t677;
    *(uint8_t*)0x7fff001ff03b = t678;
    *(uint8_t*)0x7fff001ff03a = t679;
    *(uint8_t*)0x7fff001ff039 = t680;
    *(uint64_t*)0x7fff001ff038 = v8009;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0x48a3cba9b102aff4: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t681;
    *(uint8_t*)0x48a3cba9b102aff4 = t681;

    // 0x48a3cba9b102aff6: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t682;
    *(uint8_t*)0x48a3cba9b102aff4 = t682;

    // 0x48a3cba9b102aff8: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t683;
    *(uint8_t*)0x48a3cba9b102aff4 = t683;

    // 0x48a3cba9b102affa: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t684;
    *(uint8_t*)0x48a3cba9b102aff4 = t684;

    // 0x48a3cba9b102affc: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t685;
    *(uint8_t*)0x48a3cba9b102aff4 = t685;

    // 0x48a3cba9b102affe: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t686;
    *(uint8_t*)0x48a3cba9b102aff4 = t686;

    // 0x48a3cba9b102b000: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t687;
    *(uint8_t*)0x48a3cba9b102aff4 = t687;

    // 0x48a3cba9b102b002: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t688;
    *(uint8_t*)0x48a3cba9b102aff4 = t688;

    // 0x48a3cba9b102b004: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t689;
    *(uint8_t*)0x48a3cba9b102aff4 = t689;

    // 0x48a3cba9b102b006: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t690;
    *(uint8_t*)0x48a3cba9b102aff4 = t690;

    // 0x48a3cba9b102b008: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t691;
    *(uint8_t*)0x48a3cba9b102aff4 = t691;

    // 0x48a3cba9b102b00a: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t692;
    *(uint8_t*)0x48a3cba9b102aff4 = t692;

    // 0x48a3cba9b102b00c: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t693;
    *(uint8_t*)0x48a3cba9b102aff4 = t693;

    // 0x48a3cba9b102b00e: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t694;
    *(uint8_t*)0x48a3cba9b102aff4 = t694;

    // 0x48a3cba9b102b010: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t695;
    *(uint8_t*)0x48a3cba9b102aff4 = t695;

    // 0x48a3cba9b102b012: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t696;
    *(uint8_t*)0x48a3cba9b102aff4 = t696;

    // 0x48a3cba9b102b014: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t697;
    *(uint8_t*)0x48a3cba9b102aff4 = t697;

    // 0x48a3cba9b102b016: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t698;
    *(uint8_t*)0x48a3cba9b102aff4 = t698;

    // 0x48a3cba9b102b018: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t699;
    *(uint8_t*)0x48a3cba9b102aff4 = t699;

    // 0x48a3cba9b102b01a: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t700;
    *(uint8_t*)0x48a3cba9b102aff4 = t700;

    // 0x48a3cba9b102b01c: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t701;
    *(uint8_t*)0x48a3cba9b102aff4 = t701;

    // 0x48a3cba9b102b01e: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t702;
    *(uint8_t*)0x48a3cba9b102aff4 = t702;

    // 0x48a3cba9b102b020: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t703;
    *(uint8_t*)0x48a3cba9b102aff4 = t703;

    // 0x48a3cba9b102b022: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t704;
    *(uint8_t*)0x48a3cba9b102aff4 = t704;

    // 0x48a3cba9b102b024: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t705;
    *(uint8_t*)0x48a3cba9b102aff4 = t705;

    // 0x48a3cba9b102b026: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t706;
    *(uint8_t*)0x48a3cba9b102aff4 = t706;

    // 0x48a3cba9b102b028: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t707;
    *(uint8_t*)0x48a3cba9b102aff4 = t707;

    // 0x48a3cba9b102b02a: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t708;
    *(uint8_t*)0x48a3cba9b102aff4 = t708;

    // 0x48a3cba9b102b02c: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t709;
    *(uint8_t*)0x48a3cba9b102aff4 = t709;

    // 0x48a3cba9b102b02e: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t710;
    *(uint8_t*)0x48a3cba9b102aff4 = t710;

    // 0x48a3cba9b102b030: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t711;
    *(uint8_t*)0x48a3cba9b102aff4 = t711;

    // 0x48a3cba9b102b032: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t712;
    *(uint8_t*)0x48a3cba9b102aff4 = t712;

    // 0x48a3cba9b102b034: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t713;
    *(uint8_t*)0x48a3cba9b102aff4 = t713;

    // 0x48a3cba9b102b036: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t714;
    *(uint8_t*)0x48a3cba9b102aff4 = t714;

    // 0x48a3cba9b102b038: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t715;
    *(uint8_t*)0x48a3cba9b102aff4 = t715;

    // 0x48a3cba9b102b03a: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t716;
    *(uint8_t*)0x48a3cba9b102aff4 = t716;

    // 0x48a3cba9b102b03c: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t717;
    *(uint8_t*)0x48a3cba9b102aff4 = t717;

    // 0x48a3cba9b102b03e: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t718;
    *(uint8_t*)0x48a3cba9b102aff4 = t718;

    // 0x48a3cba9b102b040: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t719;
    *(uint8_t*)0x48a3cba9b102aff4 = t719;

    // 0x48a3cba9b102b042: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t720;
    *(uint8_t*)0x48a3cba9b102aff4 = t720;

    // 0x48a3cba9b102b044: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t721;
    *(uint8_t*)0x48a3cba9b102aff4 = t721;

    // 0x48a3cba9b102b046: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t722;
    *(uint8_t*)0x48a3cba9b102aff4 = t722;

    // 0x48a3cba9b102b048: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t723;
    *(uint8_t*)0x48a3cba9b102aff4 = t723;
```
