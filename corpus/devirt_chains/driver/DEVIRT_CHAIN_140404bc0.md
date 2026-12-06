# Devirtualized pseudocode — chain driver_140404bc0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140404bc0` |
| seed | `0x49f834f86ea7f1b6` |
| insns_emulated | `3529` |
| expected_insns | `901` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5aee002ee7809116` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 843 |
| raw mem_writes | 6279 |
| stmts after lifting | 2074 |
| constant-only writes before fold | 1182 |
| constant-only writes after fold  | 1182 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 547 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.32 |

## Final register state (meta.final_regs)

```
   rax = 0x5aee002ee7807d0a
   rcx = 0x7fff001ff070
   rdx = 0x38
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x5aee002ee7809118
```

## CSE common sub-expressions

```
    t1 = (v2965 + v2946)
    t2 = (v3054 + v3035)
    t3 = (v4026 ^ v4024)
    t4 = (v4028 * v4024)
    t5 = (v4039 >> 0x3c)
    t6 = (v4048 >> 0x20)
    t7 = (v4050 >> (zext<64>(extract<7:0>(v4041)) & 0x3f))
    t8 = (v4057 ^ v4035)
    t9 = (v4074 * v4024)
   t10 = (v4087 ^ v4085)
   t11 = (v4091 * v4085)
   t12 = (v4102 >> 0x3c)
   t13 = (v4111 >> 0x20)
   t14 = (v4113 >> (zext<64>(extract<7:0>(v4104)) & 0x3f))
   t15 = (v4120 ^ v4098)
   t16 = (v4127 * v4085)
   t17 = (v4134 ^ v4081)
   t18 = (v4147 ^ v4145)
   t19 = (v4149 * v4145)
   t20 = (v4160 >> 0x3c)
   t21 = (v4169 >> 0x20)
   t22 = (v4171 >> (zext<64>(extract<7:0>(v4162)) & 0x3f))
   t23 = (v4185 + v4138)
   t24 = (v4178 ^ v4156)
   t25 = (v4195 * v4145)
   t26 = (v4202 ^ v4081)
   t27 = (v4215 ^ v4213)
   t28 = (v4228 * v4213)
   t29 = (v4239 >> 0x3c)
   t30 = (v4248 >> 0x20)
   t31 = (v4250 >> (zext<64>(extract<7:0>(v4241)) & 0x3f))
   t32 = (v4264 ^ v4206)
   t33 = (v4257 ^ v4235)
   t34 = (v4273 * v4213)
   t35 = (v4280 ^ v4081)
   t36 = (v4291 ^ v4284)
   t37 = (v4293 | v4266)
   t38 = concat(0x0, ((v4337 == 1) ? 0x1 : 0x0))
   t39 = (v4343 ^ v4341)
   t40 = (v4345 * v4341)
   t41 = (v4356 >> 0x3c)
   t42 = (v4365 >> 0x20)
   t43 = (v4367 >> (zext<64>(extract<7:0>(v4358)) & 0x3f))
   t44 = (v4374 ^ v4352)
   t45 = (v4381 * v4341)
   t46 = (v4388 ^ v4081)
   t47 = concat(0x0, ((v4414 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v4462)
   t49 = (v4187 * v4470)
   t50 = (v4678 - v4652)
   t51 = (v4680 + 0x318fc)
   t52 = (v4888 - v4895)
   t53 = (v4911 + v4903)
   t54 = concat(extract<63:8>(v4652), 0x0)
   t55 = (v4951 ^ v4949)
   t56 = (v4953 * v4949)
   t57 = (v4964 >> 0x3c)
   t58 = (v4973 >> 0x20)
   t59 = (v4975 >> (zext<64>(extract<7:0>(v4966)) & 0x3f))
   t60 = (v4991 ^ v4989)
   t61 = (v4993 * v4989)
   t62 = (v5004 >> 0x3c)
   t63 = (v5013 >> 0x20)
   t64 = (v5015 >> (zext<64>(extract<7:0>(v5006)) & 0x3f))
   t65 = (v4982 ^ v4960)
   t66 = (v5029 * v4949)
   t67 = (v5022 ^ v5000)
   t68 = (v5040 * v4989)
   t69 = (v5047 ^ v5036)
   t70 = (v5058 ^ v5051)
   t71 = (v5069 ^ v5067)
   t72 = (v5071 * v5067)
   t73 = (v5082 >> 0x3c)
   t74 = (v5091 >> 0x20)
   t75 = (v5093 >> (zext<64>(extract<7:0>(v5084)) & 0x3f))
   t76 = (v5100 ^ v5078)
   t77 = (v5107 * v5067)
   t78 = (v5114 ^ v5036)
   t79 = (v5125 ^ v5118)
   t80 = (v5143 - v4947)
   t81 = (v5127 | v5060)
   t82 = concat(0x563fc9, ((v5177 == 1) ? 0x1 : 0x0))
   t83 = (v5183 ^ v5181)
   t84 = (v5185 * v5181)
   t85 = (v5196 >> 0x3c)
   t86 = (v5205 >> 0x20)
   t87 = (v5207 >> (zext<64>(extract<7:0>(v5198)) & 0x3f))
   t88 = (v5214 ^ v5192)
   t89 = (v5221 * v5181)
   t90 = (v5228 ^ v5036)
   t91 = concat(0x0, ((v5254 == 1) ? 0x1 : 0x0))
   t92 = (v5284 ^ v5282)
   t93 = (v5286 * v5282)
   t94 = (v5297 >> 0x3c)
   t95 = (v5306 >> 0x20)
   t96 = (v5308 >> (zext<64>(extract<7:0>(v5299)) & 0x3f))
   t97 = (v5315 ^ v5293)
   t98 = (v5322 * v5282)
   t99 = (v5329 ^ v5036)
  t100 = (v5351 - v4947)
  t101 = (v5395 + v5387)
  t102 = (v5407 ^ v5405)
  t103 = (v5409 * v5405)
  t104 = (v5420 >> 0x3c)
  t105 = (v5429 >> 0x20)
  t106 = (v5431 >> (zext<64>(extract<7:0>(v5422)) & 0x3f))
  t107 = (v5438 ^ v5416)
  t108 = (v5454 ^ v5452)
  t109 = (v5456 * v5452)
  t110 = (v5467 >> 0x3c)
  t111 = (v5476 >> 0x20)
  t112 = (v5478 >> (zext<64>(extract<7:0>(v5469)) & 0x3f))
  t113 = (v5445 * v5405)
  t114 = (v5485 ^ v5463)
  t115 = (v5496 * v5452)
  t116 = (v5532 - v5524)
  t117 = (v5503 ^ v5492)
  t118 = concat(0xddcc5a8563fc9, ((v5574 == 1) ? 0x1 : 0x0))
  t119 = (v5584 ^ v5582)
  t120 = (v5588 * v5582)
  t121 = (v5599 >> 0x3c)
  t122 = (v5608 >> 0x20)
  t123 = (v5610 >> (zext<64>(extract<7:0>(v5601)) & 0x3f))
  t124 = (v5617 ^ v5595)
  t125 = (v5624 * v5582)
  t126 = (v5631 ^ v5492)
  t127 = concat(0x0, ((v5657 == 1) ? 0x1 : 0x0))
  t128 = (v3865 ^ v5672)
  t129 = (v5685 * v5672)
  t130 = (v5696 >> 0x3c)
  t131 = (v5705 >> 0x20)
  t132 = (v5707 >> (zext<64>(extract<7:0>(v5698)) & 0x3f))
  t133 = (v5714 ^ v5692)
  t134 = (v5721 * v5672)
  t135 = zext<?>(v5732)
  t136 = concat(extract<63:8>(v5733), (((v5574 == 1) ? 0x1 : 0x0) & ((v5657 == 1) ? 0x1 : 0x0)))
  t137 = concat(extract<63:8>(v5733), 0x0)
  t138 = (v5728 ^ v5492)
  t139 = concat(0x0, ((v5771 == 1) ? 0x1 : 0x0))
  t140 = (v5586 ^ v5782)
  t141 = (v5784 * v5782)
  t142 = (v5795 >> 0x3c)
  t143 = (v5804 >> 0x20)
  t144 = (v5806 >> (zext<64>(extract<7:0>(v5797)) & 0x3f))
  t145 = (v5813 ^ v5791)
  t146 = (v5837 * v5782)
  t147 = (v5844 ^ v5492)
  t148 = (v5855 - v4947)
  t149 = (v5889 + v5881)
  t150 = (v5524 + v3826)
  t151 = (v5915 + v5907)
  t152 = (v5982 + v5980)
  t153 = (v5984 + v5972)
  t154 = (v6037 * v5986)
  t155 = (v6082 - v6050)
  t156 = (v6090 + v5980)
  t157 = (v5986 - v6050)
  t158 = (v6116 + v6050)
  t159 = (v6154 + v6146)
  t160 = (v6193 & v6189)
  t161 = (v6195 + v6195)
  t162 = (v6189 + v5982)
  t163 = (v6210 - v6202)
  t164 = (v6228 * v6030)
  t165 = (v6245 & v6243)
  t166 = (v6218 & v6243)
  t167 = (v6261 >> 0x26)
  t168 = (v6191 >> 0x25)
  t169 = zext<?>(v6277)
  t170 = (v6220 & v6243)
  t171 = concat(0x0, (((~(v6303) & ~(v6307)) == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v6311)
  t173 = zext<?>(v6327)
  t174 = zext<?>(v6336)
  t175 = zext<?>(v6345)
  t176 = (v6346 << 0x26)
  t177 = (v6354 | v6287)
  t178 = (v6368 + v6361)
  t179 = (v6370 - v6230)
  t180 = (v6392 + v6230)
  t181 = (v6410 + v6408)
  t182 = (v6447 - v6449)
  t183 = concat(extract<63:8>(v6408), 0x1)
  t184 = concat(extract<63:8>(v6424), 0x1)
  t185 = (v6537 + v6449)
  t186 = (v6550 - v6537)
  t187 = (v6568 + v6560)
  t188 = -(v6726)
  t189 = (v6771 * v6779)
  t190 = (v6769 + v6781)
  t191 = (v6785 - v6781)
  t192 = (v6361 - v6832)
  t193 = zext<?>(v6918)
  t194 = concat(extract<63:8>(v6919), (((v5771 == 1) ? 0x1 : 0x0) & ((v5574 == 1) ? 0x1 : 0x0)))
  t195 = concat(extract<63:8>(v6919), 0x0)
  t196 = (v7010 * v3056)
  t197 = (v7016 - v7012)
  t198 = (v7012 + v3015)
  t199 = (v7040 + v7032)
  t200 = (v5848 + v7078)
  t201 = (v7080 - v7071)
  t202 = (v7096 + v7088)
  t203 = (v7141 + v5333)
  t204 = (v7311 + v5940)
  t205 = extract<63:56>(v2048)
  t206 = extract<55:48>(v2048)
  t207 = extract<47:40>(v2048)
  t208 = extract<39:32>(v2048)
  t209 = extract<31:24>(v2048)
  t210 = extract<23:16>(v2048)
  t211 = extract<15:8>(v2048)
  t212 = extract<63:56>(v2050)
  t213 = extract<55:48>(v2050)
  t214 = extract<47:40>(v2050)
  t215 = extract<39:32>(v2050)
  t216 = extract<31:24>(v2050)
  t217 = extract<23:16>(v2050)
  t218 = extract<15:8>(v2050)
  t219 = extract<63:56>(v2054)
  t220 = extract<55:48>(v2054)
  t221 = extract<47:40>(v2054)
  t222 = extract<39:32>(v2054)
  t223 = extract<31:24>(v2054)
  t224 = extract<23:16>(v2054)
  t225 = extract<15:8>(v2054)
  t226 = extract<63:56>(v2058)
  t227 = extract<55:48>(v2058)
  t228 = extract<47:40>(v2058)
  t229 = extract<39:32>(v2058)
  t230 = extract<31:24>(v2058)
  t231 = extract<23:16>(v2058)
  t232 = extract<15:8>(v2058)
  t233 = extract<63:56>(v2056)
  t234 = extract<55:48>(v2056)
  t235 = extract<47:40>(v2056)
  t236 = extract<39:32>(v2056)
  t237 = extract<31:24>(v2056)
  t238 = extract<23:16>(v2056)
  t239 = extract<15:8>(v2056)
  t240 = extract<63:56>(v2051)
  t241 = extract<55:48>(v2051)
  t242 = extract<47:40>(v2051)
  t243 = extract<39:32>(v2051)
  t244 = extract<31:24>(v2051)
  t245 = extract<23:16>(v2051)
  t246 = extract<15:8>(v2051)
  t247 = extract<63:56>(v2053)
  t248 = extract<55:48>(v2053)
  t249 = extract<47:40>(v2053)
  t250 = extract<39:32>(v2053)
  t251 = extract<31:24>(v2053)
  t252 = extract<23:16>(v2053)
  t253 = extract<15:8>(v2053)
  t254 = extract<63:56>(v2055)
  t255 = extract<55:48>(v2055)
  t256 = extract<47:40>(v2055)
  t257 = extract<39:32>(v2055)
  t258 = extract<31:24>(v2055)
  t259 = extract<23:16>(v2055)
  t260 = extract<15:8>(v2055)
  t261 = extract<63:56>(v2057)
  t262 = extract<55:48>(v2057)
  t263 = extract<47:40>(v2057)
  t264 = extract<39:32>(v2057)
  t265 = extract<31:24>(v2057)
  t266 = extract<23:16>(v2057)
  t267 = extract<15:8>(v2057)
  t268 = extract<63:56>(v2403)
  t269 = extract<55:48>(v2403)
  t270 = extract<47:40>(v2403)
  t271 = extract<39:32>(v2403)
  t272 = extract<31:24>(v2403)
  t273 = extract<23:16>(v2403)
  t274 = extract<15:8>(v2403)
  t275 = extract<63:56>(v2059)
  t276 = extract<55:48>(v2059)
  t277 = extract<47:40>(v2059)
  t278 = extract<39:32>(v2059)
  t279 = extract<31:24>(v2059)
  t280 = extract<23:16>(v2059)
  t281 = extract<15:8>(v2059)
  t282 = extract<63:56>(v2049)
  t283 = extract<55:48>(v2049)
  t284 = extract<47:40>(v2049)
  t285 = extract<39:32>(v2049)
  t286 = extract<31:24>(v2049)
  t287 = extract<23:16>(v2049)
  t288 = extract<15:8>(v2049)
  t289 = extract<63:56>(v2967)
  t290 = extract<55:48>(v2967)
  t291 = extract<47:40>(v2967)
  t292 = extract<39:32>(v2967)
  t293 = extract<31:24>(v2967)
  t294 = extract<23:16>(v2967)
  t295 = extract<15:8>(v2967)
  t296 = extract<63:56>(v3056)
  t297 = extract<55:48>(v3056)
  t298 = extract<47:40>(v3056)
  t299 = extract<39:32>(v3056)
  t300 = extract<31:24>(v3056)
  t301 = extract<23:16>(v3056)
  t302 = extract<15:8>(v3056)
  t303 = extract<63:56>(v3839)
  t304 = extract<55:48>(v3839)
  t305 = extract<47:40>(v3839)
  t306 = extract<39:32>(v3839)
  t307 = extract<31:24>(v3839)
  t308 = extract<23:16>(v3839)
  t309 = extract<15:8>(v3839)
  t310 = extract<63:56>(v3852)
  t311 = extract<55:48>(v3852)
  t312 = extract<47:40>(v3852)
  t313 = extract<39:32>(v3852)
  t314 = extract<31:24>(v3852)
  t315 = extract<23:16>(v3852)
  t316 = extract<15:8>(v3852)
  t317 = extract<63:56>(v4089)
  t318 = extract<55:48>(v4089)
  t319 = extract<47:40>(v4089)
  t320 = extract<39:32>(v4089)
  t321 = extract<31:24>(v4089)
  t322 = extract<23:16>(v4089)
  t323 = extract<15:8>(v4089)
  t324 = (v4392 - v4399)
  t325 = (extract<31:0>(v4418) & extract<31:0>(v4339))
  t326 = extract<63:56>(v4463)
  t327 = extract<55:48>(v4463)
  t328 = extract<47:40>(v4463)
  t329 = extract<39:32>(v4463)
  t330 = extract<31:24>(v4462)
  t331 = extract<23:16>(v4462)
  t332 = extract<15:8>(v4462)
  t333 = (v5239 - v5246)
  t334 = extract<63:56>(v5333)
  t335 = extract<55:48>(v5333)
  t336 = extract<47:40>(v5333)
  t337 = extract<39:32>(v5333)
  t338 = extract<31:24>(v5333)
  t339 = extract<23:16>(v5333)
  t340 = extract<15:8>(v5333)
  t341 = extract<63:56>(v4947)
  t342 = extract<55:48>(v4947)
  t343 = extract<47:40>(v4947)
  t344 = extract<39:32>(v4947)
  t345 = extract<31:24>(v4947)
  t346 = extract<23:16>(v4947)
  t347 = extract<15:8>(v4947)
  t348 = (v5559 - v5566)
  t349 = ((v5574 == 1) ? 0x1 : 0x0)
  t350 = (v5635 - v5642)
  t351 = extract<63:56>(v3865)
  t352 = extract<55:48>(v3865)
  t353 = extract<47:40>(v3865)
  t354 = extract<39:32>(v3865)
  t355 = extract<31:24>(v3865)
  t356 = extract<23:16>(v3865)
  t357 = extract<15:8>(v3865)
  t358 = extract<31:0>(v5576)
  t359 = (v5749 - v5756)
  t360 = ((v5771 == 1) ? 0x1 : 0x0)
  t361 = extract<31:0>(v5773)
  t362 = extract<63:56>(v5940)
  t363 = extract<55:48>(v5940)
  t364 = extract<47:40>(v5940)
  t365 = extract<39:32>(v5940)
  t366 = extract<31:24>(v5940)
  t367 = extract<23:16>(v5940)
  t368 = extract<15:8>(v5940)
  t369 = extract<63:56>(v6030)
  t370 = extract<55:48>(v6030)
  t371 = extract<47:40>(v6030)
  t372 = extract<39:32>(v6030)
  t373 = (extract<31:0>(v6270) & 0x18d738c)
  t374 = (v6287 - v6254)
  t375 = (extract<31:0>(v6309) | v6277)
  t376 = (v6254 - v6247)
  t377 = (extract<31:0>(v6263) + zext<?>(v6321))
  t378 = (v6327 - v6311)
  t379 = (v6336 + 0x2c6b9c6)
  t380 = extract<63:56>(v6477)
  t381 = extract<55:48>(v6477)
  t382 = extract<47:40>(v6477)
  t383 = extract<39:32>(v6477)
  t384 = extract<31:24>(v6477)
  t385 = extract<23:16>(v6477)
  t386 = extract<15:8>(v6477)
  t387 = extract<63:56>(v6181)
  t388 = extract<55:48>(v6181)
  t389 = extract<47:40>(v6181)
  t390 = extract<39:32>(v6181)
  t391 = extract<31:24>(v6181)
  t392 = extract<23:16>(v6181)
  t393 = extract<15:8>(v6181)
  t394 = extract<63:56>(v6424)
  t395 = extract<55:48>(v6424)
  t396 = extract<47:40>(v6424)
  t397 = extract<39:32>(v6424)
  t398 = extract<31:24>(v6424)
  t399 = extract<23:16>(v6424)
  t400 = extract<15:8>(v6424)
  t401 = extract<63:56>(v6582)
  t402 = extract<55:48>(v6582)
  t403 = extract<47:40>(v6582)
  t404 = extract<39:32>(v6582)
  t405 = extract<31:24>(v6582)
  t406 = extract<23:16>(v6582)
  t407 = extract<15:8>(v6582)
  t408 = extract<63:56>(v6748)
  t409 = extract<55:48>(v6748)
  t410 = extract<47:40>(v6748)
  t411 = extract<39:32>(v6748)
  t412 = extract<31:24>(v6748)
  t413 = extract<23:16>(v6748)
  t414 = extract<15:8>(v6748)
  t415 = extract<63:56>(v6813)
  t416 = extract<55:48>(v6813)
  t417 = extract<47:40>(v6813)
  t418 = extract<39:32>(v6813)
  t419 = extract<31:24>(v6813)
  t420 = extract<23:16>(v6813)
  t421 = extract<15:8>(v6813)
  t422 = extract<63:56>(v6846)
  t423 = extract<55:48>(v6846)
  t424 = extract<47:40>(v6846)
  t425 = extract<39:32>(v6846)
  t426 = extract<31:24>(v6846)
  t427 = extract<23:16>(v6846)
  t428 = extract<15:8>(v6846)
  t429 = extract<63:56>(v7050)
  t430 = extract<55:48>(v7050)
  t431 = extract<47:40>(v7050)
  t432 = extract<39:32>(v7050)
  t433 = extract<31:24>(v7050)
  t434 = extract<23:16>(v7050)
  t435 = extract<15:8>(v7050)
  t436 = extract<7:0>(v7385)
  t437 = (0x2 * extract<7:0>(v7385))
  t438 = (0x3 * extract<7:0>(v7385))
  t439 = (0x4 * extract<7:0>(v7385))
  t440 = (0x5 * extract<7:0>(v7385))
  t441 = (0x6 * extract<7:0>(v7385))
  t442 = (0x7 * extract<7:0>(v7385))
  t443 = (0x8 * extract<7:0>(v7385))
  t444 = (0x9 * extract<7:0>(v7385))
  t445 = (0xa * extract<7:0>(v7385))
  t446 = (0xb * extract<7:0>(v7385))
  t447 = (0xc * extract<7:0>(v7385))
  t448 = (0xd * extract<7:0>(v7385))
  t449 = (0xe * extract<7:0>(v7385))
  t450 = (0xf * extract<7:0>(v7385))
  t451 = (0x10 * extract<7:0>(v7385))
  t452 = (0x11 * extract<7:0>(v7385))
  t453 = (0x12 * extract<7:0>(v7385))
  t454 = (0x13 * extract<7:0>(v7385))
  t455 = (0x14 * extract<7:0>(v7385))
  t456 = (0x15 * extract<7:0>(v7385))
  t457 = (0x16 * extract<7:0>(v7385))
  t458 = (0x17 * extract<7:0>(v7385))
  t459 = (0x18 * extract<7:0>(v7385))
  t460 = (0x19 * extract<7:0>(v7385))
  t461 = (0x1a * extract<7:0>(v7385))
  t462 = (0x1b * extract<7:0>(v7385))
  t463 = (0x1c * extract<7:0>(v7385))
  t464 = (0x1d * extract<7:0>(v7385))
  t465 = (0x1e * extract<7:0>(v7385))
  t466 = (0x1f * extract<7:0>(v7385))
  t467 = (0x20 * extract<7:0>(v7385))
  t468 = (0x21 * extract<7:0>(v7385))
  t469 = (0x22 * extract<7:0>(v7385))
  t470 = (0x23 * extract<7:0>(v7385))
  t471 = (0x24 * extract<7:0>(v7385))
  t472 = (0x25 * extract<7:0>(v7385))
  t473 = (0x26 * extract<7:0>(v7385))
  t474 = (0x27 * extract<7:0>(v7385))
  t475 = (0x28 * extract<7:0>(v7385))
  t476 = (0x29 * extract<7:0>(v7385))
  t477 = (0x2a * extract<7:0>(v7385))
  t478 = (0x2b * extract<7:0>(v7385))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140221e7d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c2fb04: mov rbp, rsp
    rbp = v2783;

    // 0x141c2fb0e: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141c2fb16: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v2744;

    // 0x141c2fb30: mov rsi, rcx
    rsi = v2826;

    // 0x141c2fb33: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141c2fb71: mov rcx, rdi
    rcx = v2805;

    // 0x141c2fba9: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141c2fbae: add rcx, r8
    rcx = t1;

    // 0x141c2fbfa: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141c2fc02: add rax, rcx
    rax = t2;

    // 0x141c2fc14: mov r8, rsi
    r8 = v2828;

    // 0x141c2fc4f: mov r9, rcx
    r9 = v3154;

    // 0x141c2fc56: mov rax, r10
    rax = v2843;

    // 0x141c2fc9f: sub rax, rcx
    rax = v3246;

    // 0x141c2fcb2: add rsi, rcx
    rsi = v3272;

    // 0x141c2fcb9: add rsi, rdx
    rsi = v3280;

    // 0x141c2fcc0: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x141c2fcd4: mov rcx, r13
    rcx = v3311;

    // 0x141c2fcef: mov rax, r15
    rax = v3353;

    // 0x141c2fd01: mov r8, r12
    r8 = v3377;

    // 0x141c2fd08: add r8, r11
    r8 = v3349;

    // 0x141c2fd0b: mov r14, r8
    r14 = v3390;

    // 0x141c2fd0e: add r8, rax
    r8 = v3359;

    // 0x141c2fd4a: mov r10, r8
    r10 = v3400;

    // 0x141c2fd8e: mov r13, qword ptr [rbp - 0x88]
    r13 = v3311;

    // 0x141c2fda9: mov rax, r13
    rax = v3611;

    // 0x141c2fdbc: mov r15, r9
    r15 = v3417;

    // 0x141c2fe05: mov rax, qword ptr [rbp - 0x70]
    rax = v2673;

    // 0x141c2fe09: mov rdx, qword ptr [rax]
    rdx = v2710;

    // 0x141c2fe10: mov rdx, qword ptr [rax + 8]
    rdx = v2048;

    // 0x141c2fe1b: mov rdx, qword ptr [rax + 0x88]
    rdx = v2058;

    // 0x141c2fe29: mov r14, qword ptr [rax + 0xe8]
    r14 = v2051;

    // 0x141c2fe30: mov r8, qword ptr [rax + 0x158]
    r8 = v2059;

    // 0x141c2fe53: mov rbx, qword ptr [rax + 0x198]
    rbx = v2729;

    // 0x141c2fe61: mov rax, qword ptr [rbp - 0x18]
    rax = v2880;

    // 0x141c2fe71: mov rax, qword ptr [rbp - 0x40]
    rax = v3035;

    // 0x141c2fe75: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3075;

    // 0x141c2fe79: add rax, qword ptr [rsi + rdx]
    rax = v3922;

    // 0x141c2fea9: mov r12, qword ptr [rbp - 0x30]
    r12 = v2807;

    // 0x141c2feba: mov r10, rcx
    r10 = v3977;

    // 0x141c2fece: mov rdi, r8
    rdi = v3867;

    // 0x141c2fed1: xor rdi, rdx
    rdi = t3;

    // 0x141c2fed4: imul rdi, rdx
    rdi = t4;

    // 0x141c2fed8: mov rcx, rdi
    rcx = v4035;

    // 0x141c2fedb: shr rcx, 0x3c
    rcx = t5;

    // 0x141c2fedf: mov rsi, rdi
    rsi = v4035;

    // 0x141c2fee2: shr rsi, 0x20
    rsi = t6;

    // 0x141c2fee6: shr rsi, cl
    rsi = t7;

    // 0x141c2fef6: xor rsi, rdi
    rsi = t8;

    // 0x141c2fef9: imul rsi, rdx
    rsi = t9;

    // 0x141c2ff07: mov rdx, r8
    rdx = v3867;

    // 0x141c2ff0a: mov r11, r8
    r11 = v3867;

    // 0x141c2ff0d: xor rdx, rax
    rdx = t10;

    // 0x141c2ff10: imul rdx, rax
    rdx = t11;

    // 0x141c2ff14: mov rcx, rdx
    rcx = v4098;

    // 0x141c2ff17: shr rcx, 0x3c
    rcx = t12;

    // 0x141c2ff1b: mov rdi, rdx
    rdi = v4098;

    // 0x141c2ff1e: shr rdi, 0x20
    rdi = t13;

    // 0x141c2ff22: shr rdi, cl
    rdi = t14;

    // 0x141c2ff25: xor rdi, rdx
    rdi = t15;

    // 0x141c2ff28: imul rdi, rax
    rdi = t16;

    // 0x141c2ff2c: xor rdi, rsi
    rdi = t17;

    // 0x141c2ff39: mov r9, r11
    r9 = v4089;

    // 0x141c2ff3c: xor r9, r8
    r9 = t18;

    // 0x141c2ff3f: imul r9, r8
    r9 = t19;

    // 0x141c2ff43: mov rcx, r9
    rcx = v4156;

    // 0x141c2ff46: shr rcx, 0x3c
    rcx = t20;

    // 0x141c2ff4a: mov rax, r9
    rax = v4156;

    // 0x141c2ff4d: shr rax, 0x20
    rax = t21;

    // 0x141c2ff51: shr rax, cl
    rax = t22;

    // 0x141c2ff5e: add rdx, rdi
    rdx = t23;

    // 0x141c2ff61: xor rax, r9
    rax = t24;

    // 0x141c2ff64: imul rax, r8
    rax = t25;

    // 0x141c2ff68: xor rax, rsi
    rax = t26;

    // 0x141c2ff75: mov r8, r11
    r8 = v4089;

    // 0x141c2ff7f: xor r8, rdi
    r8 = t27;

    // 0x141c2ff82: imul r8, rdi
    r8 = t28;

    // 0x141c2ff86: mov rcx, r8
    rcx = v4235;

    // 0x141c2ff89: shr rcx, 0x3c
    rcx = t29;

    // 0x141c2ff8d: mov r9, r8
    r9 = v4235;

    // 0x141c2ff90: shr r9, 0x20
    r9 = t30;

    // 0x141c2ff94: shr r9, cl
    r9 = t31;

    // 0x141c2ffa1: xor rcx, rax
    rcx = t32;

    // 0x141c2ffa4: xor r9, r8
    r9 = t33;

    // 0x141c2ffa7: imul r9, rdi
    r9 = t34;

    // 0x141c2ffab: xor r9, rsi
    r9 = t35;

    // 0x141c2ffb8: xor rdi, r9
    rdi = t36;

    // 0x141c2ffbb: mov r13, qword ptr [rbp - 0x58]
    r13 = v2828;

    // 0x141c2ffc3: add r15, r10
    r15 = v4011;

    // 0x141c2ffcc: or rdi, rcx
    rdi = t37;

    // 0x141c2ffcf: sete al
    rax = t38;

    // 0x141c2ffdc: mov r8, r11
    r8 = v4089;

    // 0x141c2ffdf: xor r8, rdi
    r8 = t39;

    // 0x141c2ffe2: imul r8, rdi
    r8 = t40;

    // 0x141c2ffe6: mov rcx, r8
    rcx = v4352;

    // 0x141c2ffe9: shr rcx, 0x3c
    rcx = t41;

    // 0x141c2ffed: mov r9, r8
    r9 = v4352;

    // 0x141c2fff0: shr r9, 0x20
    r9 = t42;

    // 0x141c2fff4: shr r9, cl
    r9 = t43;

    // 0x141c2fff7: xor r9, r8
    r9 = t44;

    // 0x141c2fffa: imul r9, rdi
    r9 = t45;

    // 0x141c2fffe: xor r9, rsi
    r9 = t46;

    // 0x141c30010: sete sil
    rsi = t47;

    // 0x141c30014: mov r10, rsi
    r10 = v4416;

    // 0x141c30021: mov r9, rbx
    r9 = v3895;

    // 0x141c30024: mov r8, rbx
    r8 = v3895;

    // 0x141c3002e: mov rcx, r8
    rcx = v4433;

    // 0x141c30035: mov rsi, r8
    rsi = v4433;

    // 0x141c3003f: and r10d, eax
    r10 = t48;

    // 0x141c30042: mov r11, r10
    r11 = v4463;

    // 0x141c3005a: mov rdi, rbx
    rdi = v3895;

    // 0x141c30064: mov rcx, rdi
    rcx = v4505;

    // 0x141c3006b: mov r8, rdi
    r8 = v4505;

    // 0x141c3008c: mov r10, rax
    r10 = v4554;

    // 0x141c300a0: mov rdi, rbx
    rdi = v3895;

    // 0x141c300aa: mov rcx, rdi
    rcx = v4585;

    // 0x141c300b1: mov r8, rdi
    r8 = v4585;

    // 0x141c300d9: imul rdx, r11
    rdx = t49;

    // 0x141c300e0: mov r11, qword ptr [rbp - 0x10]
    r11 = v3154;

    // 0x141c300f5: sub rax, rdx
    rax = t50;

    // 0x141c300f8: add rax, 0x318fc
    rax = t51;

    // 0x141c30102: mov rcx, r10
    rcx = v4561;

    // 0x141c30115: mov r10, r9
    r10 = v4422;

    // 0x141c3011f: mov r8, r9
    r8 = v4422;

    // 0x141c30129: mov rcx, r8
    rcx = v4735;

    // 0x141c30130: mov r9, r8
    r9 = v4735;

    // 0x141c30141: mov r8, r11
    r8 = v4658;

    // 0x141c3016d: mov r9, rdi
    r9 = v4817;

    // 0x141c3017e: mov r8, r10
    r8 = v4713;

    // 0x141c30188: mov rcx, r8
    rcx = v4848;

    // 0x141c3018f: mov r10, r8
    r10 = v4848;

    // 0x141c301a3: add rax, rdx
    rax = v4652;

    // 0x141c301a6: sub r10, rax
    r10 = t52;

    // 0x141c301b3: add rcx, r10
    rcx = t53;

    // 0x141c301ba: mov rsi, rcx
    rsi = v4921;

    // 0x141c301ca: seta dl
    rdx = t54;

    // 0x141c301cd: add rsi, rax
    rsi = v4895;

    // 0x141c301d0: mov r11, rsi
    r11 = v4939;

    // 0x141c301dd: mov rdi, r14
    rdi = v3865;

    // 0x141c301e0: xor rdi, rsi
    rdi = t55;

    // 0x141c301e3: imul rdi, rsi
    rdi = t56;

    // 0x141c301e7: mov rcx, rdi
    rcx = v4960;

    // 0x141c301ea: shr rcx, 0x3c
    rcx = t57;

    // 0x141c301ee: mov rax, rdi
    rax = v4960;

    // 0x141c301f1: shr rax, 0x20
    rax = t58;

    // 0x141c301f5: shr rax, cl
    rax = t59;

    // 0x141c30202: mov r10, r14
    r10 = v3865;

    // 0x141c30205: xor r10, r8
    r10 = t60;

    // 0x141c30208: imul r10, r8
    r10 = t61;

    // 0x141c3020c: mov rcx, r10
    rcx = v5000;

    // 0x141c3020f: shr rcx, 0x3c
    rcx = t62;

    // 0x141c30213: mov rbx, r10
    rbx = v5000;

    // 0x141c30216: shr rbx, 0x20
    rbx = t63;

    // 0x141c3021a: shr rbx, cl
    rbx = t64;

    // 0x141c3021d: xor rax, rdi
    rax = t65;

    // 0x141c30220: imul rax, rsi
    rax = t66;

    // 0x141c30224: xor rbx, r10
    rbx = t67;

    // 0x141c30227: imul rbx, r8
    rbx = t68;

    // 0x141c3022b: xor rbx, rax
    rbx = t69;

    // 0x141c30238: xor rsi, rbx
    rsi = t70;

    // 0x141c30245: mov r8, r14
    r8 = v3865;

    // 0x141c30248: xor r8, rdi
    r8 = t71;

    // 0x141c3024b: imul r8, rdi
    r8 = t72;

    // 0x141c3024f: mov rcx, r8
    rcx = v5078;

    // 0x141c30252: shr rcx, 0x3c
    rcx = t73;

    // 0x141c30256: mov r10, r8
    r10 = v5078;

    // 0x141c30259: shr r10, 0x20
    r10 = t74;

    // 0x141c3025d: shr r10, cl
    r10 = t75;

    // 0x141c30260: xor r10, r8
    r10 = t76;

    // 0x141c30263: imul r10, rdi
    r10 = t77;

    // 0x141c30267: xor r10, rax
    r10 = t78;

    // 0x141c30274: xor rcx, r10
    rcx = t79;

    // 0x141c30286: sub r8, r11
    r8 = t80;

    // 0x141c30294: mov r10, r8
    r10 = v5166;

    // 0x141c30297: or rcx, rsi
    rcx = t81;

    // 0x141c3029a: sete bl
    rbx = t82;

    // 0x141c302a7: mov rdi, r14
    rdi = v3865;

    // 0x141c302aa: xor rdi, rsi
    rdi = t83;

    // 0x141c302ad: imul rdi, rsi
    rdi = t84;

    // 0x141c302b1: mov rcx, rdi
    rcx = v5192;

    // 0x141c302b4: shr rcx, 0x3c
    rcx = t85;

    // 0x141c302b8: mov r8, rdi
    r8 = v5192;

    // 0x141c302bb: shr r8, 0x20
    r8 = t86;

    // 0x141c302bf: shr r8, cl
    r8 = t87;

    // 0x141c302c2: xor r8, rdi
    r8 = t88;

    // 0x141c302c5: imul r8, rsi
    r8 = t89;

    // 0x141c302cb: xor r8, rax
    r8 = t90;

    // 0x141c302e0: sete dl
    rdx = t91;

    // 0x141c302e8: mov r9, rdx
    r9 = v5262;

    // 0x141c302f9: mov rsi, r14
    rsi = v3865;

    // 0x141c302fc: xor rsi, rdx
    rsi = t92;

    // 0x141c302ff: imul rsi, rdx
    rsi = t93;

    // 0x141c30303: mov rcx, rsi
    rcx = v5293;

    // 0x141c30306: shr rcx, 0x3c
    rcx = t94;

    // 0x141c3030a: mov rdi, rsi
    rdi = v5293;

    // 0x141c3030d: shr rdi, 0x20
    rdi = t95;

    // 0x141c30311: shr rdi, cl
    rdi = t96;

    // 0x141c30314: xor rdi, rsi
    rdi = t97;

    // 0x141c30317: imul rdi, rdx
    rdi = t98;

    // 0x141c3031b: xor rdi, rax
    rdi = t99;

    // 0x141c30325: mov rax, rdi
    rax = v5333;

    // 0x141c30328: sub rax, r11
    rax = t100;

    // 0x141c3032b: mov r15, r11
    r15 = v4947;

    // 0x141c30335: mov rdi, r10
    rdi = v5170;

    // 0x141c3033f: sub rax, r10
    rax = v5353;

    // 0x141c3034c: add r11, rax
    r11 = t101;

    // 0x141c30359: mov rsi, r14
    rsi = v3865;

    // 0x141c3035c: xor rsi, rdx
    rsi = t102;

    // 0x141c3035f: imul rsi, rdx
    rsi = t103;

    // 0x141c30363: mov rcx, rsi
    rcx = v5416;

    // 0x141c30366: shr rcx, 0x3c
    rcx = t104;

    // 0x141c3036a: mov rax, rsi
    rax = v5416;

    // 0x141c3036d: shr rax, 0x20
    rax = t105;

    // 0x141c30371: shr rax, cl
    rax = t106;

    // 0x141c30374: xor rax, rsi
    rax = t107;

    // 0x141c30381: mov r8, r14
    r8 = v3865;

    // 0x141c30384: xor r8, rsi
    r8 = t108;

    // 0x141c30387: imul r8, rsi
    r8 = t109;

    // 0x141c3038b: mov rcx, r8
    rcx = v5463;

    // 0x141c3038e: shr rcx, 0x3c
    rcx = t110;

    // 0x141c30392: mov rbx, r8
    rbx = v5463;

    // 0x141c30395: shr rbx, 0x20
    rbx = t111;

    // 0x141c30399: shr rbx, cl
    rbx = t112;

    // 0x141c3039c: imul rax, rdx
    rax = t113;

    // 0x141c303a0: xor rbx, r8
    rbx = t114;

    // 0x141c303a3: imul rbx, rsi
    rbx = t115;

    // 0x141c303ae: mov r10, r13
    r10 = v4300;

    // 0x141c303b8: add rdx, r15
    rdx = v5361;

    // 0x141c303c5: sub rdi, rdx
    rdi = t116;

    // 0x141c303d3: xor rbx, rax
    rbx = t117;

    // 0x141c303e3: sete r12b
    r12 = t118;

    // 0x141c303f5: mov rbx, r14
    rbx = v3865;

    // 0x141c303f8: mov r9, r14
    r9 = v3865;

    // 0x141c303fb: xor rbx, r8
    rbx = t119;

    // 0x141c303fe: imul rbx, r8
    rbx = t120;

    // 0x141c30402: mov rcx, rbx
    rcx = v5595;

    // 0x141c30405: shr rcx, 0x3c
    rcx = t121;

    // 0x141c30409: mov r13, rbx
    r13 = v5595;

    // 0x141c3040c: shr r13, 0x20
    r13 = t122;

    // 0x141c30410: shr r13, cl
    r13 = t123;

    // 0x141c30413: xor r13, rbx
    r13 = t124;

    // 0x141c30416: imul r13, r8
    r13 = t125;

    // 0x141c3041a: xor r13, rax
    r13 = t126;

    // 0x141c3042d: sete r8b
    r8 = t127;

    // 0x141c30449: xor r14, r13
    r14 = t128;

    // 0x141c3044c: imul r14, r13
    r14 = t129;

    // 0x141c30450: mov rcx, r14
    rcx = v5692;

    // 0x141c30453: shr rcx, 0x3c
    rcx = t130;

    // 0x141c30457: mov rbx, r14
    rbx = v5692;

    // 0x141c3045a: shr rbx, 0x20
    rbx = t131;

    // 0x141c3045e: shr rbx, cl
    rbx = t132;

    // 0x141c30461: xor rbx, r14
    rbx = t133;

    // 0x141c30464: imul rbx, r13
    rbx = t134;

    // 0x141c30468: mov r13d, r12d
    r13 = t135;

    // 0x141c3046b: and r13b, r8b
    r13 = t136;

    // 0x141c3046e: and r13b, r10b
    r13 = t137;

    // 0x141c30471: xor rbx, rax
    rbx = t138;

    // 0x141c30483: sete sil
    rsi = t139;

    // 0x141c30494: xor r9, rbx
    r9 = t140;

    // 0x141c30497: imul r9, rbx
    r9 = t141;

    // 0x141c3049b: mov rcx, r9
    rcx = v5791;

    // 0x141c3049e: shr rcx, 0x3c
    rcx = t142;

    // 0x141c304a2: mov r15, r9
    r15 = v5791;

    // 0x141c304a5: shr r15, 0x20
    r15 = t143;

    // 0x141c304a9: shr r15, cl
    r15 = t144;

    // 0x141c304b6: mov r12, qword ptr [rbp - 0x20]
    r12 = v3292;

    // 0x141c304ba: mov r14, qword ptr [rbp - 0x38]
    r14 = v4306;

    // 0x141c304c2: xor r15, r9
    r15 = t145;

    // 0x141c304c5: imul r15, rbx
    r15 = t146;

    // 0x141c304c9: xor r15, rax
    r15 = t147;

    // 0x141c304cc: mov rax, r15
    rax = v5848;

    // 0x141c304cf: sub rax, qword ptr [rbp - 0x98]
    rax = t148;

    // 0x141c304d6: sub rax, qword ptr [rbp - 0xa0]
    rax = v5857;

    // 0x141c304dd: sub rax, r11
    rax = v5865;

    // 0x141c304e0: sub rax, rdi
    rax = v5873;

    // 0x141c304ed: add rcx, rax
    rcx = t149;

    // 0x141c304f0: add rdx, qword ptr [rbp - 0x80]
    rdx = t150;

    // 0x141c304f4: add rdx, rdi
    rdx = v5899;

    // 0x141c30501: add rax, rdx
    rax = t151;

    // 0x141c3050e: mov r12, rdx
    r12 = v5927;

    // 0x141c30511: add rax, rcx
    rax = v5917;

    // 0x141c30522: mov rax, qword ptr [rbp - 0x30]
    rax = v2807;

    // 0x141c30529: mov r8, qword ptr [rbp - 0x118]
    r8 = v2897;

    // 0x141c3053d: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3839;

    // 0x141c30544: lea rdi, [r14 + r10]
    rdi = t152;

    // 0x141c30548: add rdi, r8
    rdi = t153;

    // 0x141c3054b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5153;

    // 0x141c3054f: or rcx, qword ptr [rbp - 0x60]
    rcx = v5262;

    // 0x141c30557: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4463;

    // 0x141c3055b: or rsi, qword ptr [rbp - 0x28]
    rsi = v6014;

    // 0x141c3055f: or rsi, qword ptr [rbp - 0x68]
    rsi = v6016;

    // 0x141c30563: or rsi, rcx
    rsi = v6023;

    // 0x141c30566: mov r11, rsi
    r11 = v6030;

    // 0x141c3056d: imul r11, rdi
    r11 = t154;

    // 0x141c30579: mov r9, qword ptr [rbp - 0x78]
    r9 = v3901;

    // 0x141c30580: mov rax, r8
    rax = v5972;

    // 0x141c30583: add rax, r9
    rax = v6080;

    // 0x141c30586: sub rax, r11
    rax = t155;

    // 0x141c30589: add rax, r10
    rax = t156;

    // 0x141c3058c: sub rdi, r11
    rdi = t157;

    // 0x141c3058f: mov r8, qword ptr [rbp - 0x100]
    r8 = v2805;

    // 0x141c30599: add rdx, r11
    rdx = t158;

    // 0x141c3059c: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5542;

    // 0x141c305a4: sub rdi, rax
    rdi = v6106;

    // 0x141c305a7: add rdx, rax
    rdx = v6124;

    // 0x141c305b4: add r10, rdx
    r10 = t159;

    // 0x141c305b7: mov rdx, r12
    rdx = v5938;

    // 0x141c305c2: add r10, rdi
    r10 = v6156;

    // 0x141c305cf: mov rax, r14
    rax = v5982;

    // 0x141c305d2: mov rcx, r14
    rcx = v5982;

    // 0x141c305d5: and rcx, r13
    rcx = t160;

    // 0x141c305d8: add rcx, rcx
    rcx = t161;

    // 0x141c305db: add r13, r14
    r13 = t162;

    // 0x141c305de: mov r11, r13
    r11 = v6210;

    // 0x141c305e1: sub r13, rcx
    r13 = t163;

    // 0x141c305e4: mov r12, qword ptr [rbp - 0x120]
    r12 = v2967;

    // 0x141c305eb: imul r12, rsi
    r12 = t164;

    // 0x141c305ef: mov r14, rdx
    r14 = v6164;

    // 0x141c305f2: or r14, rbx
    r14 = v6132;

    // 0x141c305ff: mov rbx, rax
    rbx = v6191;

    // 0x141c30602: and rbx, rdx
    rbx = t165;

    // 0x141c30605: and r11, rdx
    r11 = t166;

    // 0x141c30608: mov rdi, rax
    rdi = v6191;

    // 0x141c3060b: shr rdi, 0x26
    rdi = t167;

    // 0x141c3060f: shr rax, 0x25
    rax = t168;

    // 0x141c30613: and eax, 0x18d738c
    rax = t169;

    // 0x141c30618: mov rcx, rax
    rcx = v6278;

    // 0x141c3061b: and r13, rdx
    r13 = t170;

    // 0x141c30623: seta al
    rax = t171;

    // 0x141c30626: or eax, ecx
    rax = t172;

    // 0x141c3062b: adc edi, 0
    rdi = t173;

    // 0x141c3062e: sub edi, eax
    rdi = t174;

    // 0x141c30630: add edi, 0x2c6b9c6
    rdi = t175;

    // 0x141c30636: shl rdi, 0x26
    rdi = t176;

    // 0x141c3063a: or rdi, r13
    rdi = t177;

    // 0x141c3063d: mov rax, qword ptr [rbp - 0x128]
    rax = v2946;

    // 0x141c30644: add rax, rdi
    rax = t178;

    // 0x141c30647: sub rax, r12
    rax = t179;

    // 0x141c3064a: mov rbx, rax
    rbx = v6378;

    // 0x141c3064d: mov rax, qword ptr [rbp - 0x138]
    rax = v2918;

    // 0x141c30654: mov r13, r8
    r13 = v6114;

    // 0x141c3065a: add rax, r12
    rax = t180;

    // 0x141c3065d: mov r11, rax
    r11 = v6400;

    // 0x141c3066a: add rax, r11
    rax = t181;

    // 0x141c30671: add rax, rbx
    rax = v6412;

    // 0x141c30674: mov r12, qword ptr [rbp - 0xc0]
    r12 = v4793;

    // 0x141c30682: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2807;

    // 0x141c3068a: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3852;

    // 0x141c30691: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4422;

    // 0x141c30698: sub r8, rsi
    r8 = t182;

    // 0x141c3069b: mov r11b, byte ptr [rbp - 2]
    r11 = t183;

    // 0x141c306a9: mov r12, qword ptr [rbp - 0x70]
    r12 = v2673;

    // 0x141c306ad: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5940;

    // 0x141c306bf: setne al
    rax = t184;

    // 0x141c306c2: or al, r11b
    rax = t184;

    // 0x141c306c5: and al, bl
    rax = t184;

    // 0x141c306ca: or rax, qword ptr [rbp - 0x10]
    rax = v6528;

    // 0x141c306ce: imul rax, r8
    rax = v6451;

    // 0x141c306e2: lea r11, [rax + rsi]
    r11 = t185;

    // 0x141c306e6: sub r10, rax
    r10 = t186;

    // 0x141c306f3: add rax, r10
    rax = t187;

    // 0x141c306fa: add rax, r11
    rax = v6558;

    // 0x141c30705: mov rax, qword ptr [rbp - 0x130]
    rax = v3212;

    // 0x141c30710: add rax, r13
    rax = v6390;

    // 0x141c3071b: mov r8, qword ptr [rbp - 0x78]
    r8 = v3901;

    // 0x141c3071f: mov rax, r8
    rax = v6626;

    // 0x141c3073f: and r11, rcx
    r11 = v6650;

    // 0x141c3074f: mov rax, r8
    rax = v6626;

    // 0x141c30758: mov rdx, rax
    rdx = v6686;

    // 0x141c30765: mov rax, qword ptr [rbp - 0xa8]
    rax = v3865;

    // 0x141c3076c: sub rdx, rax
    rdx = t188;

    // 0x141c3076f: add rdx, r13
    rdx = v6728;

    // 0x141c30776: add rdx, rax
    rdx = v6726;

    // 0x141c30781: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3311;

    // 0x141c30788: mov rax, qword ptr [rbp - 0xe8]
    rax = v3977;

    // 0x141c30792: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6030;

    // 0x141c30796: imul rdx, rbx
    rdx = t189;

    // 0x141c3079d: add rax, rdx
    rax = t190;

    // 0x141c307a0: sub r9, rdx
    r9 = t191;

    // 0x141c307a7: add r9, rax
    r9 = v6793;

    // 0x141c307b2: mov rax, qword ptr [rbp - 0xf0]
    rax = v4089;

    // 0x141c307b9: sub rdi, rax
    rdi = t192;

    // 0x141c307c0: add rdi, rax
    rdi = v6832;

    // 0x141c307d5: mov r11, qword ptr [rbp - 0x30]
    r11 = v2807;

    // 0x141c307dc: mov r10, qword ptr [rbp - 0x108]
    r10 = v3882;

    // 0x141c307e3: sub rax, r10
    rax = v6869;

    // 0x141c307f0: mov r8, qword ptr [rbp - 0x110]
    r8 = v3869;

    // 0x141c307f7: sbb rsi, r8
    rsi = v6886;

    // 0x141c30814: mov ecx, dword ptr [rbp - 0x44]
    rcx = t193;

    // 0x141c30817: and cl, byte ptr [rbp - 1]
    rcx = t194;

    // 0x141c3081a: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2828;

    // 0x141c3081e: and cl, dil
    rcx = t195;

    // 0x141c30824: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5659;

    // 0x141c3083c: add rdx, r10
    rdx = v6876;

    // 0x141c30852: mov rdx, rbx
    rdx = v6779;

    // 0x141c30855: imul rdx, qword ptr [rbp - 0x140]
    rdx = t196;

    // 0x141c3085d: mov rax, qword ptr [rbp - 0x40]
    rax = v3926;

    // 0x141c30861: sub rax, rdx
    rax = t197;

    // 0x141c30868: mov rcx, rax
    rcx = v7026;

    // 0x141c3086b: add rdx, qword ptr [rbp - 0x148]
    rdx = t198;

    // 0x141c3087c: add rax, rdx
    rax = t199;

    // 0x141c3087f: add rax, rcx
    rax = v7042;

    // 0x141c30897: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3826;

    // 0x141c3089b: add r15, rsi
    r15 = t200;

    // 0x141c3089e: sub r15, rax
    r15 = t201;

    // 0x141c308ab: add rcx, r15
    rcx = t202;

    // 0x141c308bb: mov r9, qword ptr [rbp - 0x38]
    r9 = v5938;

    // 0x141c308c3: add rdx, rcx
    rdx = v7108;

    // 0x141c308d8: add rax, qword ptr [rbp - 0xc8]
    rax = t203;

    // 0x141c308e4: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2830;

    // 0x141c308eb: mov rdx, rsi
    rdx = v7078;

    // 0x141c308fe: add rcx, rax
    rcx = v7169;

    // 0x141c30909: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4817;

    // 0x141c3090d: or rsi, qword ptr [rbp - 0x28]
    rsi = v4660;

    // 0x141c30937: add rax, rsi
    rax = v7217;

    // 0x141c3093f: sub rsi, rax
    rsi = v7213;

    // 0x141c3094c: add rdx, rsi
    rdx = v7239;

    // 0x141c30954: sub rsi, rdx
    rsi = v7231;

    // 0x141c30957: mov r8, rsi
    r8 = v7253;

    // 0x141c30964: add rsi, r8
    rsi = v7263;

    // 0x141c3096b: add rcx, rdi
    rcx = v7155;

    // 0x141c3096e: add rcx, rax
    rcx = v7277;

    // 0x141c30971: add rcx, rdx
    rcx = v7285;

    // 0x141c30974: add rcx, rsi
    rcx = v7293;

    // 0x141c30984: add rax, qword ptr [rbp - 0x20]
    rax = t204;

    // 0x141c3098f: pop rbp
    rbp = v2057;

    // 0x1403e1fc7: mov rsp, r12
    rsp = v6475;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6181;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6424;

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
    rsi = v6582;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6748;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6813;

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
    rdi = v6846;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7050;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e1fd7: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t205;
    *(uint8_t*)0x7fff001fee4e = t206;
    *(uint8_t*)0x7fff001fee4d = t207;
    *(uint8_t*)0x7fff001fee4c = t208;
    *(uint8_t*)0x7fff001fee4b = t209;
    *(uint8_t*)0x7fff001fee4a = t210;
    *(uint8_t*)0x7fff001fee49 = t211;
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
    *(uint8_t*)0x7fff001fee77 = t212;
    *(uint8_t*)0x7fff001fee76 = t213;
    *(uint8_t*)0x7fff001fee75 = t214;
    *(uint8_t*)0x7fff001fee74 = t215;
    *(uint8_t*)0x7fff001fee73 = t216;
    *(uint8_t*)0x7fff001fee72 = t217;
    *(uint8_t*)0x7fff001fee71 = t218;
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
    *(uint8_t*)0x7fff001fee97 = t219;
    *(uint8_t*)0x7fff001fee96 = t220;
    *(uint8_t*)0x7fff001fee95 = t221;
    *(uint8_t*)0x7fff001fee94 = t222;
    *(uint8_t*)0x7fff001fee93 = t223;
    *(uint8_t*)0x7fff001fee92 = t224;
    *(uint8_t*)0x7fff001fee91 = t225;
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
    *(uint8_t*)0x7fff001feecf = t226;
    *(uint8_t*)0x7fff001feece = t227;
    *(uint8_t*)0x7fff001feecd = t228;
    *(uint8_t*)0x7fff001feecc = t229;
    *(uint8_t*)0x7fff001feecb = t230;
    *(uint8_t*)0x7fff001feeca = t231;
    *(uint8_t*)0x7fff001feec9 = t232;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t233;
    *(uint8_t*)0x7fff001fee26 = t234;
    *(uint8_t*)0x7fff001fee25 = t235;
    *(uint8_t*)0x7fff001fee24 = t236;
    *(uint8_t*)0x7fff001fee23 = t237;
    *(uint8_t*)0x7fff001fee22 = t238;
    *(uint8_t*)0x7fff001fee21 = t239;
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
    *(uint8_t*)0x7fff001fef2f = t240;
    *(uint8_t*)0x7fff001fef2e = t241;
    *(uint8_t*)0x7fff001fef2d = t242;
    *(uint8_t*)0x7fff001fef2c = t243;
    *(uint8_t*)0x7fff001fef2b = t244;
    *(uint8_t*)0x7fff001fef2a = t245;
    *(uint8_t*)0x7fff001fef29 = t246;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t247;
    *(uint8_t*)0x7fff001fef3e = t248;
    *(uint8_t*)0x7fff001fef3d = t249;
    *(uint8_t*)0x7fff001fef3c = t250;
    *(uint8_t*)0x7fff001fef3b = t251;
    *(uint8_t*)0x7fff001fef3a = t252;
    *(uint8_t*)0x7fff001fef39 = t253;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t254;
    *(uint8_t*)0x7fff001fef46 = t255;
    *(uint8_t*)0x7fff001fef45 = t256;
    *(uint8_t*)0x7fff001fef44 = t257;
    *(uint8_t*)0x7fff001fef43 = t258;
    *(uint8_t*)0x7fff001fef42 = t259;
    *(uint8_t*)0x7fff001fef41 = t260;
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
    *(uint8_t*)0x7fff001fef67 = t261;
    *(uint8_t*)0x7fff001fef66 = t262;
    *(uint8_t*)0x7fff001fef65 = t263;
    *(uint8_t*)0x7fff001fef64 = t264;
    *(uint8_t*)0x7fff001fef63 = t265;
    *(uint8_t*)0x7fff001fef62 = t266;
    *(uint8_t*)0x7fff001fef61 = t267;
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
    *(uint8_t*)0x7fff001fef97 = t268;
    *(uint8_t*)0x7fff001fef96 = t269;
    *(uint8_t*)0x7fff001fef95 = t270;
    *(uint8_t*)0x7fff001fef94 = t271;
    *(uint8_t*)0x7fff001fef93 = t272;
    *(uint8_t*)0x7fff001fef92 = t273;
    *(uint8_t*)0x7fff001fef91 = t274;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t275;
    *(uint8_t*)0x7fff001fef9e = t276;
    *(uint8_t*)0x7fff001fef9d = t277;
    *(uint8_t*)0x7fff001fef9c = t278;
    *(uint8_t*)0x7fff001fef9b = t279;
    *(uint8_t*)0x7fff001fef9a = t280;
    *(uint8_t*)0x7fff001fef99 = t281;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t282;
    *(uint8_t*)0x7fff001fefb6 = t283;
    *(uint8_t*)0x7fff001fefb5 = t284;
    *(uint8_t*)0x7fff001fefb4 = t285;
    *(uint8_t*)0x7fff001fefb3 = t286;
    *(uint8_t*)0x7fff001fefb2 = t287;
    *(uint8_t*)0x7fff001fefb1 = t288;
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

    // 0x140404bd7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140221e8e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140221e9c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140221eb1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141c2fb03: push rbp
    *(uint8_t*)0x7fff001fee37 = t261;
    *(uint8_t*)0x7fff001fee36 = t262;
    *(uint8_t*)0x7fff001fee35 = t263;
    *(uint8_t*)0x7fff001fee34 = t264;
    *(uint8_t*)0x7fff001fee33 = t265;
    *(uint8_t*)0x7fff001fee32 = t266;
    *(uint8_t*)0x7fff001fee31 = t267;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c2fb2a: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x4272e2a040d3923a;

    // 0x141c2fb3b: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2830;

    // 0x141c2fb6d: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2880;

    // 0x141c2fb77: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xff;
    *(uint8_t*)0x7fff001fed1e = 0xff;
    *(uint8_t*)0x7fff001fed1d = 0x80;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0xff;
    *(uint8_t*)0x7fff001fed1a = 0xe0;
    *(uint8_t*)0x7fff001fed19 = 0x10;
    *(uint64_t*)0x7fff001fed18 = v2897;

    // 0x141c2fb8b: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0xc4;
    *(uint8_t*)0x7fff001fecfe = 0x4b;
    *(uint8_t*)0x7fff001fecfd = 0x2d;
    *(uint8_t*)0x7fff001fecfc = 0xeb;
    *(uint8_t*)0x7fff001fecfb = 0x17;
    *(uint8_t*)0x7fff001fecfa = 0xfd;
    *(uint8_t*)0x7fff001fecf9 = 0xf8;
    *(uint64_t*)0x7fff001fecf8 = v2918;

    // 0x141c2fba2: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0xff;
    *(uint8_t*)0x7fff001fed0e = 0xff;
    *(uint8_t*)0x7fff001fed0d = 0x80;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0xff;
    *(uint8_t*)0x7fff001fed0a = 0xe0;
    *(uint8_t*)0x7fff001fed09 = 0xf;
    *(uint64_t*)0x7fff001fed08 = v2946;

    // 0x141c2fbb1: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t289;
    *(uint8_t*)0x7fff001fed16 = t290;
    *(uint8_t*)0x7fff001fed15 = t291;
    *(uint8_t*)0x7fff001fed14 = t292;
    *(uint8_t*)0x7fff001fed13 = t293;
    *(uint8_t*)0x7fff001fed12 = t294;
    *(uint8_t*)0x7fff001fed11 = t295;
    *(uint64_t*)0x7fff001fed10 = v2967;

    // 0x141c2fbe2: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xdd;
    *(uint8_t*)0x7fff001fecee = 0x6d;
    *(uint8_t*)0x7fff001feced = 0x94;
    *(uint8_t*)0x7fff001fecec = 0xb5;
    *(uint8_t*)0x7fff001feceb = 0x55;
    *(uint8_t*)0x7fff001fecea = 0x25;
    *(uint8_t*)0x7fff001fece9 = 0x3a;
    *(uint64_t*)0x7fff001fece8 = v3015;

    // 0x141c2fbf6: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3035;

    // 0x141c2fc05: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t296;
    *(uint8_t*)0x7fff001fecf6 = t297;
    *(uint8_t*)0x7fff001fecf5 = t298;
    *(uint8_t*)0x7fff001fecf4 = t299;
    *(uint8_t*)0x7fff001fecf3 = t300;
    *(uint8_t*)0x7fff001fecf2 = t301;
    *(uint8_t*)0x7fff001fecf1 = t302;
    *(uint64_t*)0x7fff001fecf0 = v3056;

    // 0x141c2fc10: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3075;

    // 0x141c2fc17: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2828;

    // 0x141c2fc32: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xcea563abed3af25b;

    // 0x141c2fc35: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141c2fc45: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xcea563abed3af25c;

    // 0x141c2fc48: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0xd;
    *(uint8_t*)0x7fff001fee06 = 0xdc;
    *(uint8_t*)0x7fff001fee05 = 0xc5;
    *(uint8_t*)0x7fff001fee04 = 0xa8;
    *(uint8_t*)0x7fff001fee03 = 0x56;
    *(uint8_t*)0x7fff001fee02 = 0x3f;
    *(uint8_t*)0x7fff001fee01 = 0xc9;
    *(uint64_t*)0x7fff001fee00 = v2807;

    // 0x141c2fc52: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3154;

    // 0x141c2fc8b: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x51;
    *(uint8_t*)0x7fff001fed06 = 0xdd;
    *(uint8_t*)0x7fff001fed05 = 0x82;
    *(uint8_t*)0x7fff001fed04 = 0xa8;
    *(uint8_t*)0x7fff001fed03 = 0xb7;
    *(uint8_t*)0x7fff001fed02 = 0xf1;
    *(uint8_t*)0x7fff001fed01 = 0x20;
    *(uint64_t*)0x7fff001fed00 = v3212;

    // 0x141c2fc92: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v2805;

    // 0x141c2fcbc: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3292;

    // 0x141c2fcc8: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3311;

    // 0x141c2fcf6: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x141c2fd63: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c2fd68: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x7d0a;

    // 0x141c2fdc5: cmp r11, r14
    *(bytes<0>*)<sym> = v3349;

    // 0x141c2fdcc: cmp r9, r14
    *(bytes<0>*)<sym> = v3417;

    // 0x141c2fde9: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c2fe02: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x5dcf;

    // 0x141c2fe0c: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0xcd;
    *(uint8_t*)0x7fff001fedb6 = 0xa7;
    *(uint8_t*)0x7fff001fedb5 = 0xf1;
    *(uint8_t*)0x7fff001fedb4 = 0x1f;
    *(uint8_t*)0x7fff001fedb3 = 0xf9;
    *(uint8_t*)0x7fff001fedb2 = 0x84;
    *(uint8_t*)0x7fff001fedb1 = 0x51;
    *(uint64_t*)0x7fff001fedb0 = v3826;

    // 0x141c2fe14: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t303;
    *(uint8_t*)0x7fff001fed56 = t304;
    *(uint8_t*)0x7fff001fed55 = t305;
    *(uint8_t*)0x7fff001fed54 = t306;
    *(uint8_t*)0x7fff001fed53 = t307;
    *(uint8_t*)0x7fff001fed52 = t308;
    *(uint8_t*)0x7fff001fed51 = t309;
    *(uint64_t*)0x7fff001fed50 = v3839;

    // 0x141c2fe22: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t310;
    *(uint8_t*)0x7fff001fed3e = t311;
    *(uint8_t*)0x7fff001fed3d = t312;
    *(uint8_t*)0x7fff001fed3c = t313;
    *(uint8_t*)0x7fff001fed3b = t314;
    *(uint8_t*)0x7fff001fed3a = t315;
    *(uint8_t*)0x7fff001fed39 = t316;
    *(uint64_t*)0x7fff001fed38 = v3852;

    // 0x141c2fe3e: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3869;

    // 0x141c2fe4c: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3882;

    // 0x141c2fe69: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3901;

    // 0x141c2fe7d: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xff;
    *(uint8_t*)0x7fff001fedf6 = 0xff;
    *(uint8_t*)0x7fff001fedf5 = 0xff;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0xff;
    *(uint8_t*)0x7fff001fedf2 = 0xff;
    *(uint8_t*)0x7fff001fedf1 = 0xff;
    *(uint64_t*)0x7fff001fedf0 = v3926;

    // 0x141c2febd: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x5a;
    *(uint8_t*)0x7fff001fed4e = 0xee;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x2e;
    *(uint8_t*)0x7fff001fed4b = 0xe7;
    *(uint8_t*)0x7fff001fed4a = 0x80;
    *(uint8_t*)0x7fff001fed49 = 0x7d;
    *(uint64_t*)0x7fff001fed48 = v3977;

    // 0x141c2ff78: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t317;
    *(uint8_t*)0x7fff001fed46 = t318;
    *(uint8_t*)0x7fff001fed45 = t319;
    *(uint8_t*)0x7fff001fed44 = t320;
    *(uint8_t*)0x7fff001fed43 = t321;
    *(uint8_t*)0x7fff001fed42 = t322;
    *(uint8_t*)0x7fff001fed41 = t323;
    *(uint64_t*)0x7fff001fed40 = v4089;

    // 0x141c2ffc6: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v4306;

    // 0x141c3000d: cmp r9, rcx
    *(bytes<0>*)<sym> = t324;

    // 0x141c3003f: and r10d, eax
    *(bytes<0>*)<sym> = t325;

    // 0x141c30045: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t326;
    *(uint8_t*)0x7fff001fee1e = t327;
    *(uint8_t*)0x7fff001fee1d = t328;
    *(uint8_t*)0x7fff001fee1c = t329;
    *(uint8_t*)0x7fff001fee1b = t330;
    *(uint8_t*)0x7fff001fee1a = t331;
    *(uint8_t*)0x7fff001fee19 = t332;
    *(uint64_t*)0x7fff001fee18 = v4463;

    // 0x141c3008f: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x3d;
    *(uint8_t*)0x7fff001fed5e = 0xa4;
    *(uint8_t*)0x7fff001fed5d = 0xce;
    *(uint8_t*)0x7fff001fed5c = 0xa6;
    *(uint8_t*)0x7fff001fed5b = 0xe3;
    *(uint8_t*)0x7fff001fed5a = 0x3e;
    *(uint8_t*)0x7fff001fed59 = 0xbc;
    *(uint64_t*)0x7fff001fed58 = v4554;

    // 0x141c300d2: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x28;
    *(uint8_t*)0x7fff001fed66 = 0x1b;
    *(uint8_t*)0x7fff001fed65 = 0x6c;
    *(uint8_t*)0x7fff001fed64 = 0xac;
    *(uint8_t*)0x7fff001fed63 = 0x5d;
    *(uint8_t*)0x7fff001fed62 = 0xc4;
    *(uint8_t*)0x7fff001fed61 = 0xf8;
    *(uint64_t*)0x7fff001fed60 = v4634;

    // 0x141c300e7: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4660;

    // 0x141c30118: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x41;
    *(uint8_t*)0x7fff001fed7e = 0x54;
    *(uint8_t*)0x7fff001fed7d = 0x23;
    *(uint8_t*)0x7fff001fed7c = 0x18;
    *(uint8_t*)0x7fff001fed7b = 0xfd;
    *(uint8_t*)0x7fff001fed7a = 0x45;
    *(uint8_t*)0x7fff001fed79 = 0x1c;
    *(uint64_t*)0x7fff001fed78 = v4422;

    // 0x141c30157: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x1d;
    *(uint8_t*)0x7fff001fed76 = 0xd8;
    *(uint8_t*)0x7fff001fed75 = 0x23;
    *(uint8_t*)0x7fff001fed74 = 0xd2;
    *(uint8_t*)0x7fff001fed73 = 0xd3;
    *(uint8_t*)0x7fff001fed72 = 0x2b;
    *(uint8_t*)0x7fff001fed71 = 0x56;
    *(uint64_t*)0x7fff001fed70 = v4793;

    // 0x141c30170: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4817;

    // 0x141c301c7: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x9b5cec0f4f6ac1e4;

    // 0x141c3028c: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5153;

    // 0x141c302d8: cmp r8, rcx
    *(bytes<0>*)<sym> = t333;

    // 0x141c302eb: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5262;

    // 0x141c3031e: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t334;
    *(uint8_t*)0x7fff001fed6e = t335;
    *(uint8_t*)0x7fff001fed6d = t336;
    *(uint8_t*)0x7fff001fed6c = t337;
    *(uint8_t*)0x7fff001fed6b = t338;
    *(uint8_t*)0x7fff001fed6a = t339;
    *(uint8_t*)0x7fff001fed69 = t340;
    *(uint64_t*)0x7fff001fed68 = v5333;

    // 0x141c3032e: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t341;
    *(uint8_t*)0x7fff001fed9e = t342;
    *(uint8_t*)0x7fff001fed9d = t343;
    *(uint8_t*)0x7fff001fed9c = t344;
    *(uint8_t*)0x7fff001fed9b = t345;
    *(uint8_t*)0x7fff001fed9a = t346;
    *(uint8_t*)0x7fff001fed99 = t347;
    *(uint64_t*)0x7fff001fed98 = v4947;

    // 0x141c30338: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5170;

    // 0x141c303cb: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5542;

    // 0x141c303e0: cmp rbx, rcx
    *(bytes<0>*)<sym> = t348;

    // 0x141c303e7: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = t349;
    *(uint8_t*)0x7fff001fee2f = t349;

    // 0x141c3042a: cmp r13, rcx
    *(bytes<0>*)<sym> = t350;

    // 0x141c30431: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5659;

    // 0x141c30442: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t351;
    *(uint8_t*)0x7fff001fed8e = t352;
    *(uint8_t*)0x7fff001fed8d = t353;
    *(uint8_t*)0x7fff001fed8c = t354;
    *(uint8_t*)0x7fff001fed8b = t355;
    *(uint8_t*)0x7fff001fed8a = t356;
    *(uint8_t*)0x7fff001fed89 = t357;
    *(uint64_t*)0x7fff001fed88 = v3865;

    // 0x141c30468: mov r13d, r12d
    *(bytes<0>*)<sym> = t358;

    // 0x141c30480: cmp rbx, rcx
    *(bytes<0>*)<sym> = t359;

    // 0x141c30487: mov dword ptr [rbp - 0x44], esi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = t360;
    *(uint32_t*)0x7fff001fedec = t361;

    // 0x141c304be: mov qword ptr [rcx + r12], r14
    *(uint8_t*)0x7fff001ff00f = 0x5a;
    *(uint8_t*)0x7fff001ff00e = 0xee;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x2e;
    *(uint8_t*)0x7fff001ff00b = 0xe7;
    *(uint8_t*)0x7fff001ff00a = 0x80;
    *(uint8_t*)0x7fff001ff009 = 0x7d;
    *(uint64_t*)0x7fff001ff008 = v5824;

    // 0x141c30514: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t362;
    *(uint8_t*)0x7fff001fee16 = t363;
    *(uint8_t*)0x7fff001fee15 = t364;
    *(uint8_t*)0x7fff001fee14 = t365;
    *(uint8_t*)0x7fff001fee13 = t366;
    *(uint8_t*)0x7fff001fee12 = t367;
    *(uint8_t*)0x7fff001fee11 = t368;
    *(uint64_t*)0x7fff001fee10 = v5940;

    // 0x141c30553: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5996;

    // 0x141c30569: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t369;
    *(uint8_t*)0x7fff001fee1e = t370;
    *(uint8_t*)0x7fff001fee1d = t371;
    *(uint8_t*)0x7fff001fee1c = t372;
    *(uint8_t*)0x7fff001fee1b = t330;
    *(uint8_t*)0x7fff001fee1a = t331;
    *(uint8_t*)0x7fff001fee19 = t332;
    *(uint64_t*)0x7fff001fee18 = v6030;

    // 0x141c305ba: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5938;

    // 0x141c30613: and eax, 0x18d738c
    *(bytes<0>*)<sym> = t373;

    // 0x141c30620: cmp r13, r11
    *(bytes<0>*)<sym> = t374;

    // 0x141c30626: or eax, ecx
    *(bytes<0>*)<sym> = t375;

    // 0x141c30628: cmp r11, rbx
    *(bytes<0>*)<sym> = t376;

    // 0x141c3062b: adc edi, 0
    *(bytes<0>*)<sym> = t377;

    // 0x141c3062e: sub edi, eax
    *(bytes<0>*)<sym> = t378;

    // 0x141c30630: add edi, 0x2c6b9c6
    *(bytes<0>*)<sym> = t379;

    // 0x141c306b1: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t380;
    *(uint8_t*)0x7fff001fee46 = t381;
    *(uint8_t*)0x7fff001fee45 = t382;
    *(uint8_t*)0x7fff001fee44 = t383;
    *(uint8_t*)0x7fff001fee43 = t384;
    *(uint8_t*)0x7fff001fee42 = t385;
    *(uint8_t*)0x7fff001fee41 = t386;
    *(uint64_t*)0x7fff001fee40 = v6477;

    // 0x141c306b5: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t387;
    *(uint8_t*)0x7fff001fee4e = t388;
    *(uint8_t*)0x7fff001fee4d = t389;
    *(uint8_t*)0x7fff001fee4c = t390;
    *(uint8_t*)0x7fff001fee4b = t391;
    *(uint8_t*)0x7fff001fee4a = t392;
    *(uint8_t*)0x7fff001fee49 = t393;
    *(uint64_t*)0x7fff001fee48 = v6181;

    // 0x141c306ba: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t394;
    *(uint8_t*)0x7fff001fee76 = t395;
    *(uint8_t*)0x7fff001fee75 = t396;
    *(uint8_t*)0x7fff001fee74 = t397;
    *(uint8_t*)0x7fff001fee73 = t398;
    *(uint8_t*)0x7fff001fee72 = t399;
    *(uint8_t*)0x7fff001fee71 = t400;
    *(uint64_t*)0x7fff001fee70 = v6424;

    // 0x141c306fd: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t401;
    *(uint8_t*)0x7fff001feece = t402;
    *(uint8_t*)0x7fff001feecd = t403;
    *(uint8_t*)0x7fff001feecc = t404;
    *(uint8_t*)0x7fff001feecb = t405;
    *(uint8_t*)0x7fff001feeca = t406;
    *(uint8_t*)0x7fff001feec9 = t407;
    *(uint64_t*)0x7fff001feec8 = v6582;

    // 0x141c30713: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6607;

    // 0x141c30745: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c30755: cmp r11, rax
    *(bytes<0>*)<sym> = v6652;

    // 0x141c30779: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t408;
    *(uint8_t*)0x7fff001fef2e = t409;
    *(uint8_t*)0x7fff001fef2d = t410;
    *(uint8_t*)0x7fff001fef2c = t411;
    *(uint8_t*)0x7fff001fef2b = t412;
    *(uint8_t*)0x7fff001fef2a = t413;
    *(uint8_t*)0x7fff001fef29 = t414;
    *(uint64_t*)0x7fff001fef28 = v6748;

    // 0x141c307aa: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t415;
    *(uint8_t*)0x7fff001fef36 = t416;
    *(uint8_t*)0x7fff001fef35 = t417;
    *(uint8_t*)0x7fff001fef34 = t418;
    *(uint8_t*)0x7fff001fef33 = t419;
    *(uint8_t*)0x7fff001fef32 = t420;
    *(uint8_t*)0x7fff001fef31 = t421;
    *(uint64_t*)0x7fff001fef30 = v6813;

    // 0x141c307c3: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t422;
    *(uint8_t*)0x7fff001fef9e = t423;
    *(uint8_t*)0x7fff001fef9d = t424;
    *(uint8_t*)0x7fff001fef9c = t425;
    *(uint8_t*)0x7fff001fef9b = t426;
    *(uint8_t*)0x7fff001fef9a = t427;
    *(uint8_t*)0x7fff001fef99 = t428;
    *(uint64_t*)0x7fff001fef98 = v6846;

    // 0x141c30814: mov ecx, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t361;

    // 0x141c30842: mov qword ptr [r12 + 0x168], rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v6980;

    // 0x141c3084a: mov qword ptr [r12 + 0x160], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v6972;

    // 0x141c30882: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t429;
    *(uint8_t*)0x7fff001fefb6 = t430;
    *(uint8_t*)0x7fff001fefb5 = t431;
    *(uint8_t*)0x7fff001fefb4 = t432;
    *(uint8_t*)0x7fff001fefb3 = t433;
    *(uint8_t*)0x7fff001fefb2 = t434;
    *(uint8_t*)0x7fff001fefb1 = t435;
    *(uint64_t*)0x7fff001fefb0 = v7050;

    // 0x141c308c6: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x87;
    *(uint8_t*)0x7fff001fefde = 0x6b;
    *(uint8_t*)0x7fff001fefdd = 0x77;
    *(uint8_t*)0x7fff001fefdc = 0x4b;
    *(uint8_t*)0x7fff001fefdb = 0x77;
    *(uint8_t*)0x7fff001fefda = 0x86;
    *(uint8_t*)0x7fff001fefd9 = 0xd3;
    *(uint64_t*)0x7fff001fefd8 = v7122;

    // 0x141c30901: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3c;
    *(uint8_t*)0x7fff001fefe1 = 0xf7;
    *(uint64_t*)0x7fff001fefe0 = v7177;

    // 0x1403e1fca: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x1f;
    *(uint64_t*)0x7fff001fee38 = 0x1403e1fcf;

    // 0x1403e1fd7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x1f;
    *(uint64_t*)0x7fff001feff8 = 0x1403e1fdb;

    // 0x5aee002ee7807d0a: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t436;
    *(uint8_t*)0x5aee002ee7807d0a = t436;

    // 0x5aee002ee7807d0c: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t437;
    *(uint8_t*)0x5aee002ee7807d0a = t437;

    // 0x5aee002ee7807d0e: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t438;
    *(uint8_t*)0x5aee002ee7807d0a = t438;

    // 0x5aee002ee7807d10: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t439;
    *(uint8_t*)0x5aee002ee7807d0a = t439;

    // 0x5aee002ee7807d12: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t440;
    *(uint8_t*)0x5aee002ee7807d0a = t440;

    // 0x5aee002ee7807d14: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t441;
    *(uint8_t*)0x5aee002ee7807d0a = t441;

    // 0x5aee002ee7807d16: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t442;
    *(uint8_t*)0x5aee002ee7807d0a = t442;

    // 0x5aee002ee7807d18: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t443;
    *(uint8_t*)0x5aee002ee7807d0a = t443;

    // 0x5aee002ee7807d1a: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t444;
    *(uint8_t*)0x5aee002ee7807d0a = t444;

    // 0x5aee002ee7807d1c: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t445;
    *(uint8_t*)0x5aee002ee7807d0a = t445;

    // 0x5aee002ee7807d1e: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t446;
    *(uint8_t*)0x5aee002ee7807d0a = t446;

    // 0x5aee002ee7807d20: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t447;
    *(uint8_t*)0x5aee002ee7807d0a = t447;

    // 0x5aee002ee7807d22: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t448;
    *(uint8_t*)0x5aee002ee7807d0a = t448;

    // 0x5aee002ee7807d24: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t449;
    *(uint8_t*)0x5aee002ee7807d0a = t449;

    // 0x5aee002ee7807d26: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t450;
    *(uint8_t*)0x5aee002ee7807d0a = t450;

    // 0x5aee002ee7807d28: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t451;
    *(uint8_t*)0x5aee002ee7807d0a = t451;

    // 0x5aee002ee7807d2a: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t452;
    *(uint8_t*)0x5aee002ee7807d0a = t452;

    // 0x5aee002ee7807d2c: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t453;
    *(uint8_t*)0x5aee002ee7807d0a = t453;

    // 0x5aee002ee7807d2e: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t454;
    *(uint8_t*)0x5aee002ee7807d0a = t454;

    // 0x5aee002ee7807d30: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t455;
    *(uint8_t*)0x5aee002ee7807d0a = t455;

    // 0x5aee002ee7807d32: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t456;
    *(uint8_t*)0x5aee002ee7807d0a = t456;

    // 0x5aee002ee7807d34: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t457;
    *(uint8_t*)0x5aee002ee7807d0a = t457;

    // 0x5aee002ee7807d36: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t458;
    *(uint8_t*)0x5aee002ee7807d0a = t458;

    // 0x5aee002ee7807d38: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t459;
    *(uint8_t*)0x5aee002ee7807d0a = t459;

    // 0x5aee002ee7807d3a: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t460;
    *(uint8_t*)0x5aee002ee7807d0a = t460;

    // 0x5aee002ee7807d3c: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t461;
    *(uint8_t*)0x5aee002ee7807d0a = t461;

    // 0x5aee002ee7807d3e: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t462;
    *(uint8_t*)0x5aee002ee7807d0a = t462;

    // 0x5aee002ee7807d40: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t463;
    *(uint8_t*)0x5aee002ee7807d0a = t463;

    // 0x5aee002ee7807d42: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t464;
    *(uint8_t*)0x5aee002ee7807d0a = t464;

    // 0x5aee002ee7807d44: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t465;
    *(uint8_t*)0x5aee002ee7807d0a = t465;

    // 0x5aee002ee7807d46: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t466;
    *(uint8_t*)0x5aee002ee7807d0a = t466;

    // 0x5aee002ee7807d48: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t467;
    *(uint8_t*)0x5aee002ee7807d0a = t467;

    // 0x5aee002ee7807d4a: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t468;
    *(uint8_t*)0x5aee002ee7807d0a = t468;

    // 0x5aee002ee7807d4c: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t469;
    *(uint8_t*)0x5aee002ee7807d0a = t469;

    // 0x5aee002ee7807d4e: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t470;
    *(uint8_t*)0x5aee002ee7807d0a = t470;

    // 0x5aee002ee7807d50: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t471;
    *(uint8_t*)0x5aee002ee7807d0a = t471;

    // 0x5aee002ee7807d52: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t472;
    *(uint8_t*)0x5aee002ee7807d0a = t472;

    // 0x5aee002ee7807d54: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t473;
    *(uint8_t*)0x5aee002ee7807d0a = t473;

    // 0x5aee002ee7807d56: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t474;
    *(uint8_t*)0x5aee002ee7807d0a = t474;

    // 0x5aee002ee7807d58: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t475;
    *(uint8_t*)0x5aee002ee7807d0a = t475;

    // 0x5aee002ee7807d5a: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t476;
    *(uint8_t*)0x5aee002ee7807d0a = t476;

    // 0x5aee002ee7807d5c: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t477;
    *(uint8_t*)0x5aee002ee7807d0a = t477;

    // 0x5aee002ee7807d5e: add byte ptr [rax], al
    *(uint8_t*)0x5aee002ee7807d0a = t478;
    *(uint8_t*)0x5aee002ee7807d0a = t478;
```
