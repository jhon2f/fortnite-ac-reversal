# Devirtualized pseudocode — chain driver_1403d06af

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d06af` |
| seed | `0x72fb45fe4c655f87` |
| insns_emulated | `3427` |
| expected_insns | `901` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2101b73c49d66bc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 863 |
| raw mem_writes | 5950 |
| stmts after lifting | 1969 |
| constant-only writes before fold | 959 |
| constant-only writes after fold  | 959 |
| byte-stores coalesced | 94 |
| stmts killed by DCE | 451 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.84 |

## Final register state (meta.final_regs)

```
   rax = 0x2101b73c49d537c
   rcx = 0xc8
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x2101b73c49d66be
```

## CSE common sub-expressions

```
    t1 = (v2813 + v2796)
    t2 = (v2849 - v2839)
    t3 = (v2859 + v2851)
    t4 = (v2869 + v2839)
    t5 = (v4277 ^ v4275)
    t6 = (v4279 * v4275)
    t7 = (v4290 >> 0x3c)
    t8 = (v4299 >> 0x20)
    t9 = (v4301 >> (zext<64>(extract<7:0>(v4292)) & 0x3f))
   t10 = (v4317 ^ v4315)
   t11 = (v4319 * v4315)
   t12 = (v4330 >> 0x3c)
   t13 = (v4339 >> 0x20)
   t14 = (v4341 >> (zext<64>(extract<7:0>(v4332)) & 0x3f))
   t15 = (v4308 ^ v4286)
   t16 = (v4355 * v4275)
   t17 = (v4348 ^ v4326)
   t18 = (v4366 * v4315)
   t19 = (v4373 ^ v4362)
   t20 = (v4384 ^ v4377)
   t21 = (v4395 ^ v4393)
   t22 = (v4397 * v4393)
   t23 = (v4408 >> 0x3c)
   t24 = (v4417 >> 0x20)
   t25 = (v4419 >> (zext<64>(extract<7:0>(v4410)) & 0x3f))
   t26 = (v4426 ^ v4404)
   t27 = (v4433 * v4393)
   t28 = (v4440 ^ v4362)
   t29 = (v4451 ^ v4444)
   t30 = (v4453 | v4386)
   t31 = concat(extract<63:8>(v4386), ((v4503 == 1) ? 0x1 : 0x0))
   t32 = (v4604 ^ v4602)
   t33 = (v4606 * v4602)
   t34 = (v4617 >> 0x3c)
   t35 = (v4626 >> 0x20)
   t36 = (v4628 >> (zext<64>(extract<7:0>(v4619)) & 0x3f))
   t37 = (v4635 ^ v4613)
   t38 = (v4657 * v4602)
   t39 = concat(0x0, (0x1 & ((v4503 == 1) ? 0x1 : 0x0)))
   t40 = (v4664 ^ v4362)
   t41 = concat(0x0, ((v4697 == 1) ? 0x1 : 0x0))
   t42 = (v4273 ^ v4703)
   t43 = (v4705 * v4703)
   t44 = (v4716 >> 0x3c)
   t45 = (v4725 >> 0x20)
   t46 = (v4727 >> (zext<64>(extract<7:0>(v4718)) & 0x3f))
   t47 = zext<?>(v4742)
   t48 = zext<?>(v4745)
   t49 = (v4734 ^ v4712)
   t50 = (v4764 * v4703)
   t51 = (v4771 ^ v4362)
   t52 = (v4801 - v4793)
   t53 = (v4811 + v4803)
   t54 = (v4813 * v4746)
   t55 = (v4821 + v4793)
   t56 = (v4835 ^ v4833)
   t57 = (v4837 * v4833)
   t58 = (v4848 >> 0x3c)
   t59 = (v4857 >> 0x20)
   t60 = (v4859 >> (zext<64>(extract<7:0>(v4850)) & 0x3f))
   t61 = (v4875 ^ v4873)
   t62 = (v4877 * v4873)
   t63 = (v4888 >> 0x3c)
   t64 = (v4897 >> 0x20)
   t65 = (v4899 >> (zext<64>(extract<7:0>(v4890)) & 0x3f))
   t66 = (v4866 ^ v4844)
   t67 = (v4913 * v4833)
   t68 = (v4906 ^ v4884)
   t69 = (v4924 * v4873)
   t70 = (v4931 ^ v4920)
   t71 = (v4942 ^ v4935)
   t72 = (v4953 ^ v4951)
   t73 = (v4955 * v4951)
   t74 = (v4966 >> 0x3c)
   t75 = (v4975 >> 0x20)
   t76 = (v4977 >> (zext<64>(extract<7:0>(v4968)) & 0x3f))
   t77 = (v4984 ^ v4962)
   t78 = (v4991 * v4951)
   t79 = (v4998 ^ v4920)
   t80 = (v5009 ^ v5002)
   t81 = (v5020 ^ v5018)
   t82 = (v5033 * v5018)
   t83 = (v5044 >> 0x3c)
   t84 = (v5053 >> 0x20)
   t85 = (v5055 >> (zext<64>(extract<7:0>(v5046)) & 0x3f))
   t86 = (v5011 | v4944)
   t87 = (v5062 ^ v5040)
   t88 = (v5076 * v5018)
   t89 = (v5083 ^ v4920)
   t90 = (v5094 ^ v5087)
   t91 = (v5116 - v4825)
   t92 = (v5096 | v5069)
   t93 = concat(0x0, ((v5148 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v5154)
   t95 = (v5177 ^ v5175)
   t96 = (v5179 * v5175)
   t97 = (v5190 >> 0x3c)
   t98 = (v5199 >> 0x20)
   t99 = (v5201 >> (zext<64>(extract<7:0>(v5192)) & 0x3f))
  t100 = (v5208 ^ v5186)
  t101 = (v5215 * v5175)
  t102 = (v5222 ^ v4920)
  t103 = (v5226 - v4825)
  t104 = (v5233 - v5139)
  t105 = (v5249 + v5241)
  t106 = (v5263 ^ v5259)
  t107 = (v5265 * v5259)
  t108 = (v5276 >> 0x3c)
  t109 = (v5285 >> 0x20)
  t110 = (v5287 >> (zext<64>(extract<7:0>(v5278)) & 0x3f))
  t111 = (v5294 ^ v5272)
  t112 = (v5310 ^ v5308)
  t113 = (v5314 * v5308)
  t114 = (v5325 >> 0x3c)
  t115 = (v5334 >> 0x20)
  t116 = (v5336 >> (zext<64>(extract<7:0>(v5327)) & 0x3f))
  t117 = (v5301 * v5259)
  t118 = (v5343 ^ v5321)
  t119 = (v5354 * v5308)
  t120 = (v5350 ^ v5361)
  t121 = (v5374 ^ v5372)
  t122 = (v5376 * v5372)
  t123 = (v5387 >> 0x3c)
  t124 = (v5396 >> 0x20)
  t125 = (v5398 >> (zext<64>(extract<7:0>(v5389)) & 0x3f))
  t126 = (v5412 ^ v5365)
  t127 = (v5405 ^ v5383)
  t128 = (v5421 * v5372)
  t129 = (v5428 ^ v5361)
  t130 = (v5439 ^ v5432)
  t131 = (v5251 * v5162)
  t132 = (v5139 + v5448)
  t133 = (v5463 + v4825)
  t134 = (v5473 - v5465)
  t135 = (v5441 | v5414)
  t136 = concat(0xca92ff, ((v5505 == 1) ? 0x1 : 0x0))
  t137 = (v5520 ^ v5516)
  t138 = (v5522 * v5516)
  t139 = (v5533 >> 0x3c)
  t140 = (v5542 >> 0x20)
  t141 = (v5544 >> (zext<64>(extract<7:0>(v5535)) & 0x3f))
  t142 = (v5551 ^ v5529)
  t143 = (v5558 * v5516)
  t144 = (v5565 ^ v5361)
  t145 = concat(0x0, ((v5591 == 1) ? 0x1 : 0x0))
  t146 = (v5599 ^ v5597)
  t147 = (v5603 * v5597)
  t148 = (v5614 >> 0x3c)
  t149 = (v5623 >> 0x20)
  t150 = (v5625 >> (zext<64>(extract<7:0>(v5616)) & 0x3f))
  t151 = (v5632 ^ v5610)
  t152 = (v5659 * v5597)
  t153 = (v5666 ^ v5361)
  t154 = (v5688 - v4825)
  t155 = (v5690 - v5139)
  t156 = (v5698 - v5448)
  t157 = (v5722 + v5714)
  t158 = (v5465 + v4516)
  t159 = (v5748 + v5740)
  t160 = (v5790 - v5792)
  t161 = (v5783 + v5794)
  t162 = (v5810 + v5802)
  t163 = (v5822 + v5794)
  t164 = (v5837 | v4466)
  t165 = (v5812 * v5839)
  t166 = (v5829 - v5857)
  t167 = (v5869 + v5861)
  t168 = (v5879 + v5857)
  t169 = (v5857 + v5900)
  t170 = -(v5904)
  t171 = (v5920 * v5155)
  t172 = (v5881 + v5900)
  t173 = (v5937 + v5922)
  t174 = zext<?>(v5947)
  t175 = zext<?>(v5950)
  t176 = zext<?>(v5958)
  t177 = zext<?>(v5969)
  t178 = zext<?>(v5974)
  t179 = zext<?>(v5982)
  t180 = zext<?>(v5991)
  t181 = zext<?>(v5994)
  t182 = zext<?>(v6003)
  t183 = (v6011 >> 0x1d)
  t184 = (v6020 >> 0x1c)
  t185 = zext<?>(v6029)
  t186 = concat(0x0, ((v6046 == 1) ? 0x1 : 0x0))
  t187 = concat(0x0, (((~(v6063) & ~(v6067)) == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v6071)
  t189 = zext<?>(v6082)
  t190 = zext<?>(v6087)
  t191 = zext<?>(v6095)
  t192 = zext<?>(v6104)
  t193 = zext<?>(v6113)
  t194 = (v6105 << 0x1d)
  t195 = (v6004 | v6121)
  t196 = (v6135 >> 0x3a)
  t197 = (v6144 >> 0x39)
  t198 = concat(extract<63:8>(v6146), (extract<7:0>(v6146) & 0x23))
  t199 = concat(extract<63:8>(v6072), ((v6165 == 1) ? 0x1 : 0x0))
  t200 = concat(0x0, (((v6046 == 1) ? 0x1 : 0x0) & ((v6165 == 1) ? 0x1 : 0x0)))
  t201 = concat(extract<63:8>(v6072), ((v6178 == 1) ? 0x1 : 0x0))
  t202 = concat(extract<63:8>(v6072), (((v6178 == 1) ? 0x1 : 0x0) | (((v6046 == 1) ? 0x1 : 0x0) & ((v6165 == 1) ? 0x1 : 0x0))))
  t203 = zext<?>(v6193)
  t204 = zext<?>(v6202)
  t205 = concat(0x0, ((v6216 == 1) ? 0x1 : 0x0))
  t206 = concat(0x0, ((((~(v6063) & ~(v6067)) == 1) ? 0x1 : 0x0) & ((v6216 == 1) ? 0x1 : 0x0)))
  t207 = concat(0x0, (((~(v6229) & ~(v6233)) == 1) ? 0x1 : 0x0))
  t208 = concat(0x0, ((((~(v6229) & ~(v6233)) == 1) ? 0x1 : 0x0) | ((((~(v6063) & ~(v6067)) == 1) ? 0x1 : 0x0) & ((v6216 == 1) ? 0x1 : 0x0))))
  t209 = concat(0x0, (((((~(v6229) & ~(v6233)) == 1) ? 0x1 : 0x0) | ((((~(v6063) & ~(v6067)) == 1) ? 0x1 : 0x0) & ((v6216 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6146) & 0x23)))
  t210 = concat(extract<63:8>(v6072), ((((v6178 == 1) ? 0x1 : 0x0) | (((v6046 == 1) ? 0x1 : 0x0) & ((v6165 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6137)))
  t211 = (v6260 & v6128)
  t212 = concat(extract<63:8>(v6072), (((((v6178 == 1) ? 0x1 : 0x0) | (((v6046 == 1) ? 0x1 : 0x0) & ((v6165 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6137)) - (((((~(v6229) & ~(v6233)) == 1) ? 0x1 : 0x0) | ((((~(v6063) & ~(v6067)) == 1) ? 0x1 : 0x0) & ((v6216 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6146) & 0x23))))
  t213 = concat(extract<63:8>(v6072), ((((((v6178 == 1) ? 0x1 : 0x0) | (((v6046 == 1) ? 0x1 : 0x0) & ((v6165 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6137)) - (((((~(v6229) & ~(v6233)) == 1) ? 0x1 : 0x0) | ((((~(v6063) & ~(v6067)) == 1) ? 0x1 : 0x0) & ((v6216 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6146) & 0x23))) + 0x31))
  t214 = zext<?>(v6286)
  t215 = (v6287 << 0x3a)
  t216 = (v6262 | v6289)
  t217 = (v6350 - v6296)
  t218 = (v6360 + v6296)
  t219 = (v6296 - v5881)
  t220 = (v6383 - v5900)
  t221 = (v6391 - v6399)
  t222 = (v5912 - v6399)
  t223 = (v6479 * v6481)
  t224 = (v6511 * v6481)
  t225 = (v6307 + v6513)
  t226 = (v6529 + v6517)
  t227 = (v6481 * v6495)
  t228 = (v6543 * v6559)
  t229 = (v6503 + v6561)
  t230 = (v6551 - v6561)
  t231 = (v6646 * v6559)
  t232 = (v6666 - v6658)
  t233 = (v6654 + v6680)
  t234 = -(v6684)
  t235 = (v6702 * v6620)
  t236 = (v6706 | v6678)
  t237 = (v6740 * v6748)
  t238 = (v6730 - v6750)
  t239 = (v6762 + v6754)
  t240 = (v6778 | v6624)
  t241 = (v6792 * v6785)
  t242 = (v6794 + v6565)
  t243 = (v6316 - v6676)
  t244 = (v6676 + v6692)
  t245 = (v6832 - v6692)
  t246 = (v6842 - v6708)
  t247 = (v6858 + v6850)
  t248 = (v6840 + v6708)
  t249 = (v6704 - v6708)
  t250 = (v6959 * v5839)
  t251 = (v6933 - v6971)
  t252 = (v6987 * v6979)
  t253 = (v6995 - v6989)
  t254 = (v7003 - v6967)
  t255 = (v6979 - v6989)
  t256 = (v7023 + v6989)
  t257 = (v7090 * v6748)
  t258 = (v7102 - v7098)
  t259 = (v7112 + v7104)
  t260 = (v7098 + v7088)
  t261 = (v7130 + v7122)
  t262 = (v7180 + v4775)
  t263 = (v6754 - v6772)
  t264 = (v7209 + v7215)
  t265 = (v7223 * v6624)
  t266 = (v7215 - v7231)
  t267 = (v7243 + v7235)
  t268 = (v7265 + v6750)
  t269 = (v7273 + v6772)
  t270 = (v7281 + v7231)
  t271 = (v7305 + v7297)
  t272 = (v7307 + v5762)
  t273 = extract<63:56>(v2048)
  t274 = extract<55:48>(v2048)
  t275 = extract<47:40>(v2048)
  t276 = extract<39:32>(v2048)
  t277 = extract<31:24>(v2048)
  t278 = extract<23:16>(v2048)
  t279 = extract<15:8>(v2048)
  t280 = extract<63:56>(v2050)
  t281 = extract<55:48>(v2050)
  t282 = extract<47:40>(v2050)
  t283 = extract<39:32>(v2050)
  t284 = extract<31:24>(v2050)
  t285 = extract<23:16>(v2050)
  t286 = extract<15:8>(v2050)
  t287 = extract<63:56>(v2054)
  t288 = extract<55:48>(v2054)
  t289 = extract<47:40>(v2054)
  t290 = extract<39:32>(v2054)
  t291 = extract<31:24>(v2054)
  t292 = extract<23:16>(v2054)
  t293 = extract<15:8>(v2054)
  t294 = extract<63:56>(v2058)
  t295 = extract<55:48>(v2058)
  t296 = extract<47:40>(v2058)
  t297 = extract<39:32>(v2058)
  t298 = extract<31:24>(v2058)
  t299 = extract<23:16>(v2058)
  t300 = extract<15:8>(v2058)
  t301 = extract<63:56>(v2056)
  t302 = extract<55:48>(v2056)
  t303 = extract<47:40>(v2056)
  t304 = extract<39:32>(v2056)
  t305 = extract<31:24>(v2056)
  t306 = extract<23:16>(v2056)
  t307 = extract<15:8>(v2056)
  t308 = extract<63:56>(v2051)
  t309 = extract<55:48>(v2051)
  t310 = extract<47:40>(v2051)
  t311 = extract<39:32>(v2051)
  t312 = extract<31:24>(v2051)
  t313 = extract<23:16>(v2051)
  t314 = extract<15:8>(v2051)
  t315 = extract<63:56>(v2053)
  t316 = extract<55:48>(v2053)
  t317 = extract<47:40>(v2053)
  t318 = extract<39:32>(v2053)
  t319 = extract<31:24>(v2053)
  t320 = extract<23:16>(v2053)
  t321 = extract<15:8>(v2053)
  t322 = extract<63:56>(v2055)
  t323 = extract<55:48>(v2055)
  t324 = extract<47:40>(v2055)
  t325 = extract<39:32>(v2055)
  t326 = extract<31:24>(v2055)
  t327 = extract<23:16>(v2055)
  t328 = extract<15:8>(v2055)
  t329 = extract<63:56>(v2057)
  t330 = extract<55:48>(v2057)
  t331 = extract<47:40>(v2057)
  t332 = extract<39:32>(v2057)
  t333 = extract<31:24>(v2057)
  t334 = extract<23:16>(v2057)
  t335 = extract<15:8>(v2057)
  t336 = extract<63:56>(v2403)
  t337 = extract<55:48>(v2403)
  t338 = extract<47:40>(v2403)
  t339 = extract<39:32>(v2403)
  t340 = extract<31:24>(v2403)
  t341 = extract<23:16>(v2403)
  t342 = extract<15:8>(v2403)
  t343 = extract<63:56>(v2059)
  t344 = extract<55:48>(v2059)
  t345 = extract<47:40>(v2059)
  t346 = extract<39:32>(v2059)
  t347 = extract<31:24>(v2059)
  t348 = extract<23:16>(v2059)
  t349 = extract<15:8>(v2059)
  t350 = extract<63:56>(v2049)
  t351 = extract<55:48>(v2049)
  t352 = extract<47:40>(v2049)
  t353 = extract<39:32>(v2049)
  t354 = extract<31:24>(v2049)
  t355 = extract<23:16>(v2049)
  t356 = extract<15:8>(v2049)
  t357 = extract<63:56>(v2796)
  t358 = extract<55:48>(v2796)
  t359 = extract<47:40>(v2796)
  t360 = extract<39:32>(v2796)
  t361 = extract<31:24>(v2796)
  t362 = extract<23:16>(v2796)
  t363 = extract<15:8>(v2796)
  t364 = extract<63:56>(v2873)
  t365 = extract<55:48>(v2873)
  t366 = extract<47:40>(v2873)
  t367 = extract<39:32>(v2873)
  t368 = extract<31:24>(v2873)
  t369 = extract<23:16>(v2873)
  t370 = extract<15:8>(v2873)
  t371 = extract<63:56>(v4529)
  t372 = extract<55:48>(v4529)
  t373 = extract<47:40>(v4529)
  t374 = extract<39:32>(v4529)
  t375 = extract<31:24>(v4529)
  t376 = extract<23:16>(v4529)
  t377 = extract<15:8>(v4529)
  t378 = extract<63:56>(v4542)
  t379 = extract<55:48>(v4542)
  t380 = extract<47:40>(v4542)
  t381 = extract<39:32>(v4542)
  t382 = extract<31:24>(v4542)
  t383 = extract<23:16>(v4542)
  t384 = extract<15:8>(v4542)
  t385 = extract<63:56>(v4557)
  t386 = extract<55:48>(v4557)
  t387 = extract<47:40>(v4557)
  t388 = extract<39:32>(v4557)
  t389 = extract<31:24>(v4557)
  t390 = extract<23:16>(v4557)
  t391 = extract<15:8>(v4557)
  t392 = extract<63:56>(v4570)
  t393 = extract<55:48>(v4570)
  t394 = extract<47:40>(v4570)
  t395 = extract<39:32>(v4570)
  t396 = extract<31:24>(v4570)
  t397 = extract<23:16>(v4570)
  t398 = extract<15:8>(v4570)
  t399 = (v4675 - v4682)
  t400 = (0x1 & ((v4503 == 1) ? 0x1 : 0x0))
  t401 = zext<?>(v4741)
  t402 = (extract<31:0>(v4701) & v4742)
  t403 = extract<63:56>(v4746)
  t404 = extract<55:48>(v4746)
  t405 = extract<47:40>(v4746)
  t406 = extract<39:32>(v4746)
  t407 = extract<31:24>(v4745)
  t408 = extract<23:16>(v4745)
  t409 = extract<15:8>(v4745)
  t410 = extract<63:56>(v4775)
  t411 = extract<55:48>(v4775)
  t412 = extract<47:40>(v4775)
  t413 = extract<39:32>(v4775)
  t414 = extract<31:24>(v4775)
  t415 = extract<23:16>(v4775)
  t416 = extract<15:8>(v4775)
  t417 = extract<63:56>(v4555)
  t418 = extract<55:48>(v4555)
  t419 = extract<47:40>(v4555)
  t420 = extract<39:32>(v4555)
  t421 = extract<31:24>(v4555)
  t422 = extract<23:16>(v4555)
  t423 = extract<15:8>(v4555)
  t424 = (extract<31:0>(v5152) & 0x1)
  t425 = extract<63:56>(v5155)
  t426 = extract<55:48>(v5155)
  t427 = extract<47:40>(v5155)
  t428 = extract<39:32>(v5155)
  t429 = extract<31:24>(v5154)
  t430 = extract<23:16>(v5154)
  t431 = extract<15:8>(v5154)
  t432 = (v5569 - v5576)
  t433 = extract<63:56>(v5670)
  t434 = extract<55:48>(v5670)
  t435 = extract<47:40>(v5670)
  t436 = extract<39:32>(v5670)
  t437 = extract<31:24>(v5670)
  t438 = extract<23:16>(v5670)
  t439 = extract<15:8>(v5670)
  t440 = extract<63:56>(v5762)
  t441 = extract<55:48>(v5762)
  t442 = extract<47:40>(v5762)
  t443 = extract<39:32>(v5762)
  t444 = extract<31:24>(v5762)
  t445 = extract<23:16>(v5762)
  t446 = extract<15:8>(v5762)
  t447 = extract<63:56>(v5839)
  t448 = extract<55:48>(v5839)
  t449 = extract<47:40>(v5839)
  t450 = extract<39:32>(v5839)
  t451 = extract<31:24>(v5839)
  t452 = extract<23:16>(v5839)
  t453 = extract<15:8>(v5839)
  t454 = extract<63:56>(v5881)
  t455 = extract<55:48>(v5881)
  t456 = extract<47:40>(v5881)
  t457 = extract<39:32>(v5881)
  t458 = extract<31:24>(v5881)
  t459 = extract<23:16>(v5881)
  t460 = extract<15:8>(v5881)
  t461 = extract<63:56>(v5922)
  t462 = extract<55:48>(v5922)
  t463 = extract<47:40>(v5922)
  t464 = extract<39:32>(v5922)
  t465 = extract<31:24>(v5922)
  t466 = extract<23:16>(v5922)
  t467 = extract<15:8>(v5922)
  t468 = extract<31:0>(v5601)
  t469 = (v5947 & 0x567e193)
  t470 = (v5950 + v5950)
  t471 = extract<31:0>((v5601 + v5967))
  t472 = (v5969 & 0x1fffffff)
  t473 = -(v5958)
  t474 = extract<31:0>((v5601 + v5983))
  t475 = (v5991 + 0x1567e193)
  t476 = (v5994 & 0x1fffffff)
  t477 = (extract<31:0>(v6022) & 0xe08521f)
  t478 = (v5974 - 0x1567e193)
  t479 = (v6003 - v5974)
  t480 = (extract<31:0>(v6013) + extract<31:0>(v6052))
  t481 = extract<31:0>((v6072 + v6080))
  t482 = (v6082 & 0x1fffffff)
  t483 = (v6082 - v6029)
  t484 = (v6095 - extract<31:0>(v6069))
  t485 = (0x1fffffff & v6104)
  t486 = (v6071 & 0x1fffffff)
  t487 = (v6087 - 0x1704290f)
  t488 = (v6029 + extract<31:0>(v6069))
  t489 = -(v6193)
  t490 = (v6202 & 0x1fffffff)
  t491 = (v6113 - v6087)
  t492 = ((((((v6178 == 1) ? 0x1 : 0x0) | (((v6046 == 1) ? 0x1 : 0x0) & ((v6165 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6137)) - (((((~(v6229) & ~(v6233)) == 1) ? 0x1 : 0x0) | ((((~(v6063) & ~(v6067)) == 1) ? 0x1 : 0x0) & ((v6216 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6146) & 0x23))) + 0x31)
  t493 = zext<?>(v6285)
  t494 = extract<63:56>(v6364)
  t495 = extract<55:48>(v6364)
  t496 = extract<47:40>(v6364)
  t497 = extract<39:32>(v6364)
  t498 = extract<31:24>(v6364)
  t499 = extract<23:16>(v6364)
  t500 = extract<15:8>(v6364)
  t501 = extract<63:56>(v6453)
  t502 = extract<55:48>(v6453)
  t503 = extract<47:40>(v6453)
  t504 = extract<39:32>(v6453)
  t505 = extract<31:24>(v6453)
  t506 = extract<23:16>(v6453)
  t507 = extract<15:8>(v6453)
  t508 = extract<63:56>(v6443)
  t509 = extract<55:48>(v6443)
  t510 = extract<47:40>(v6443)
  t511 = extract<39:32>(v6443)
  t512 = extract<31:24>(v6443)
  t513 = extract<23:16>(v6443)
  t514 = extract<15:8>(v6443)
  t515 = extract<63:56>(v6573)
  t516 = extract<55:48>(v6573)
  t517 = extract<47:40>(v6573)
  t518 = extract<39:32>(v6573)
  t519 = extract<31:24>(v6573)
  t520 = extract<23:16>(v6573)
  t521 = extract<15:8>(v6573)
  t522 = extract<63:56>(v6624)
  t523 = extract<55:48>(v6624)
  t524 = extract<47:40>(v6624)
  t525 = extract<39:32>(v6624)
  t526 = extract<63:56>(v6712)
  t527 = extract<55:48>(v6712)
  t528 = extract<47:40>(v6712)
  t529 = extract<39:32>(v6712)
  t530 = extract<31:24>(v6712)
  t531 = extract<23:16>(v6712)
  t532 = extract<15:8>(v6712)
  t533 = extract<63:56>(v6798)
  t534 = extract<55:48>(v6798)
  t535 = extract<47:40>(v6798)
  t536 = extract<39:32>(v6798)
  t537 = extract<31:24>(v6798)
  t538 = extract<23:16>(v6798)
  t539 = extract<15:8>(v6798)
  t540 = extract<63:56>(v6819)
  t541 = extract<55:48>(v6819)
  t542 = extract<47:40>(v6819)
  t543 = extract<39:32>(v6819)
  t544 = extract<31:24>(v6819)
  t545 = extract<23:16>(v6819)
  t546 = extract<15:8>(v6819)
  t547 = extract<63:56>(v6910)
  t548 = extract<55:48>(v6910)
  t549 = extract<47:40>(v6910)
  t550 = extract<39:32>(v6910)
  t551 = extract<31:24>(v6910)
  t552 = extract<23:16>(v6910)
  t553 = extract<15:8>(v6910)
  t554 = extract<63:56>(v7067)
  t555 = extract<55:48>(v7067)
  t556 = extract<47:40>(v7067)
  t557 = extract<39:32>(v7067)
  t558 = extract<31:24>(v7067)
  t559 = extract<23:16>(v7067)
  t560 = extract<15:8>(v7067)
  t561 = extract<63:56>(v7146)
  t562 = extract<55:48>(v7146)
  t563 = extract<47:40>(v7146)
  t564 = extract<39:32>(v7146)
  t565 = extract<31:24>(v7146)
  t566 = extract<23:16>(v7146)
  t567 = extract<15:8>(v7146)
  t568 = extract<63:56>(v7188)
  t569 = extract<55:48>(v7188)
  t570 = extract<47:40>(v7188)
  t571 = extract<39:32>(v7188)
  t572 = extract<31:24>(v7188)
  t573 = extract<23:16>(v7188)
  t574 = extract<15:8>(v7188)
  t575 = extract<7:0>(v7383)
  t576 = (0x2 * extract<7:0>(v7383))
  t577 = (0x3 * extract<7:0>(v7383))
  t578 = (0x4 * extract<7:0>(v7383))
  t579 = (0x5 * extract<7:0>(v7383))
  t580 = (0x6 * extract<7:0>(v7383))
  t581 = (0x7 * extract<7:0>(v7383))
  t582 = (0x8 * extract<7:0>(v7383))
  t583 = (0x9 * extract<7:0>(v7383))
  t584 = (0xa * extract<7:0>(v7383))
  t585 = (0xb * extract<7:0>(v7383))
  t586 = (0xc * extract<7:0>(v7383))
  t587 = (0xd * extract<7:0>(v7383))
  t588 = (0xe * extract<7:0>(v7383))
  t589 = (0xf * extract<7:0>(v7383))
  t590 = (0x10 * extract<7:0>(v7383))
  t591 = (0x11 * extract<7:0>(v7383))
  t592 = (0x12 * extract<7:0>(v7383))
  t593 = (0x13 * extract<7:0>(v7383))
  t594 = (0x14 * extract<7:0>(v7383))
  t595 = (0x15 * extract<7:0>(v7383))
  t596 = (0x16 * extract<7:0>(v7383))
  t597 = (0x17 * extract<7:0>(v7383))
  t598 = (0x18 * extract<7:0>(v7383))
  t599 = (0x19 * extract<7:0>(v7383))
  t600 = (0x1a * extract<7:0>(v7383))
  t601 = (0x1b * extract<7:0>(v7383))
  t602 = (0x1c * extract<7:0>(v7383))
  t603 = (0x1d * extract<7:0>(v7383))
  t604 = (0x1e * extract<7:0>(v7383))
  t605 = (0x1f * extract<7:0>(v7383))
  t606 = (0x20 * extract<7:0>(v7383))
  t607 = (0x21 * extract<7:0>(v7383))
  t608 = (0x22 * extract<7:0>(v7383))
  t609 = (0x23 * extract<7:0>(v7383))
  t610 = (0x24 * extract<7:0>(v7383))
  t611 = (0x25 * extract<7:0>(v7383))
  t612 = (0x26 * extract<7:0>(v7383))
  t613 = (0x27 * extract<7:0>(v7383))
  t614 = (0x28 * extract<7:0>(v7383))
  t615 = (0x29 * extract<7:0>(v7383))
  t616 = (0x2a * extract<7:0>(v7383))
  t617 = (0x2b * extract<7:0>(v7383))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1419d8e10: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14246d541: mov rbp, rsp
    rbp = v2770;

    // 0x14246d54b: mov rbx, r12
    rbx = v2673;

    // 0x14246d54e: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14246d556: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x14246d562: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x14246d58b: add rcx, rdi
    rcx = t1;

    // 0x14246d595: mov rdx, rdi
    rdx = v2847;

    // 0x14246d598: sub rdx, rcx
    rdx = t2;

    // 0x14246d5a5: add r8, rdx
    r8 = t3;

    // 0x14246d5a8: imul r8, r13
    r8 = v2861;

    // 0x14246d5ac: add r8, rcx
    r8 = t4;

    // 0x14246d5d3: imul rcx, r13
    rcx = v2919;

    // 0x14246d5da: mov r9, rdi
    r9 = v2931;

    // 0x14246d601: mov r8, rsi
    r8 = v2809;

    // 0x14246d61b: imul rsi, rdi
    rsi = v3011;

    // 0x14246d65e: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14246d68b: mov rdi, rax
    rdi = v3103;

    // 0x14246d6a6: mov rax, rdi
    rax = v3168;

    // 0x14246d6ac: mov r8, rax
    r8 = v3179;

    // 0x14246d6af: mov r9, rdx
    r9 = v3180;

    // 0x14246d6bc: mov rax, rcx
    rax = v3161;

    // 0x14246d6c2: add rax, r8
    rax = v3184;

    // 0x14246d6d8: add rsi, rsi
    rsi = v3217;

    // 0x14246d6e5: lea r10, [rax + r8]
    r10 = v3232;

    // 0x14246d6e9: mov r8, r10
    r8 = v3234;

    // 0x14246d6ec: sub r10, rsi
    r10 = v3234;

    // 0x14246d6f2: mov rsi, rax
    rsi = v3197;

    // 0x14246d708: mov r9, rax
    r9 = v3197;

    // 0x14246d735: mov r10, rdx
    r10 = v3362;

    // 0x14246d742: mov rax, rdi
    rax = v3168;

    // 0x14246d748: mov r8, rax
    r8 = v3375;

    // 0x14246d75c: mov rax, rcx
    rax = v3161;

    // 0x14246d764: add rax, r8
    rax = v3380;

    // 0x14246d798: mov rsi, rax
    rsi = v3403;

    // 0x14246d7a4: mov r9, rax
    r9 = v3403;

    // 0x14246d7db: mov r15, rax
    r15 = v3403;

    // 0x14246d844: mov rcx, rax
    rcx = v3772;

    // 0x14246d847: mov rsi, r10
    rsi = v3369;

    // 0x14246d854: imul rcx, qword ptr [rbp - 0x10]
    rcx = v3805;

    // 0x14246d863: mov r14, qword ptr [rbp - 0x50]
    r14 = v2809;

    // 0x14246d86a: mov r10, rbx
    r10 = v2792;

    // 0x14246d86d: mov rax, qword ptr [rbx + 0xc0]
    rax = v2390;

    // 0x14246d899: add rax, rcx
    rax = v3877;

    // 0x14246d8aa: mov rsi, rcx
    rsi = v3897;

    // 0x14246d8ad: mov r11, rcx
    r11 = v3897;

    // 0x14246d8b7: mov rcx, rsi
    rcx = v3912;

    // 0x14246d8be: mov rdi, rsi
    rdi = v3912;

    // 0x14246d8d5: mov r9, r11
    r9 = v3903;

    // 0x14246d8df: mov rcx, r9
    rcx = v3959;

    // 0x14246d8e6: mov rsi, r9
    rsi = v3959;

    // 0x14246d908: mov r9, r11
    r9 = v3903;

    // 0x14246d90b: mov r15, r11
    r15 = v3903;

    // 0x14246d915: mov rcx, r9
    rcx = v4023;

    // 0x14246d91c: mov r11, r9
    r11 = v4023;

    // 0x14246d954: mov r9, r15
    r9 = v4014;

    // 0x14246d965: mov rcx, r9
    rcx = v4111;

    // 0x14246d96c: mov r11, r9
    r11 = v4111;

    // 0x14246d9a0: mov r9, r15
    r9 = v4014;

    // 0x14246d9aa: mov rcx, r9
    rcx = v4194;

    // 0x14246d9b1: mov r11, r9
    r11 = v4194;

    // 0x14246d9e0: mov rdi, qword ptr [r10 + 0x158]
    rdi = v2059;

    // 0x14246d9f1: mov r9, rdi
    r9 = v4273;

    // 0x14246d9f4: xor r9, rsi
    r9 = t5;

    // 0x14246d9f7: imul r9, rsi
    r9 = t6;

    // 0x14246d9fb: mov rcx, r9
    rcx = v4286;

    // 0x14246d9fe: shr rcx, 0x3c
    rcx = t7;

    // 0x14246da02: mov r8, r9
    r8 = v4286;

    // 0x14246da05: shr r8, 0x20
    r8 = t8;

    // 0x14246da09: shr r8, cl
    r8 = t9;

    // 0x14246da16: mov r15, rdi
    r15 = v4273;

    // 0x14246da19: xor r15, r11
    r15 = t10;

    // 0x14246da1c: imul r15, r11
    r15 = t11;

    // 0x14246da20: mov rcx, r15
    rcx = v4326;

    // 0x14246da23: shr rcx, 0x3c
    rcx = t12;

    // 0x14246da27: mov r12, r15
    r12 = v4326;

    // 0x14246da2a: shr r12, 0x20
    r12 = t13;

    // 0x14246da2e: shr r12, cl
    r12 = t14;

    // 0x14246da31: xor r8, r9
    r8 = t15;

    // 0x14246da34: imul r8, rsi
    r8 = t16;

    // 0x14246da38: xor r12, r15
    r12 = t17;

    // 0x14246da3b: imul r12, r11
    r12 = t18;

    // 0x14246da3f: xor r12, r8
    r12 = t19;

    // 0x14246da4c: xor r9, r12
    r9 = t20;

    // 0x14246da59: mov r11, rdi
    r11 = v4273;

    // 0x14246da5c: xor r11, rsi
    r11 = t21;

    // 0x14246da5f: imul r11, rsi
    r11 = t22;

    // 0x14246da63: mov rcx, r11
    rcx = v4404;

    // 0x14246da66: shr rcx, 0x3c
    rcx = t23;

    // 0x14246da6a: mov r15, r11
    r15 = v4404;

    // 0x14246da6d: shr r15, 0x20
    r15 = t24;

    // 0x14246da71: shr r15, cl
    r15 = t25;

    // 0x14246da74: xor r15, r11
    r15 = t26;

    // 0x14246da77: imul r15, rsi
    r15 = t27;

    // 0x14246da7b: xor r15, r8
    r15 = t28;

    // 0x14246da88: xor rcx, r15
    rcx = t29;

    // 0x14246daa3: sub rsi, rbx
    rsi = v4484;

    // 0x14246daa6: imul rsi, r11
    rsi = v4486;

    // 0x14246daaa: or rcx, r9
    rcx = t30;

    // 0x14246dab1: mov rcx, qword ptr [r10]
    rcx = v2710;

    // 0x14246dab8: mov rcx, qword ptr [r10 + 8]
    rcx = v2048;

    // 0x14246dac0: mov rcx, qword ptr [r10 + 0x30]
    rcx = v2050;

    // 0x14246dac8: mov r12, qword ptr [r10 + 0x50]
    r12 = v2054;

    // 0x14246dacc: mov rcx, qword ptr [r10 + 0x88]
    rcx = v2058;

    // 0x14246dad7: mov rcx, qword ptr [r10 + 0x170]
    rcx = v2049;

    // 0x14246daef: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2873;

    // 0x14246dafe: sete r9b
    r9 = t31;

    // 0x14246db0c: mov r14, rdi
    r14 = v4273;

    // 0x14246db0f: xor r14, r11
    r14 = t32;

    // 0x14246db12: imul r14, r11
    r14 = t33;

    // 0x14246db16: mov rcx, r14
    rcx = v4613;

    // 0x14246db19: shr rcx, 0x3c
    rcx = t34;

    // 0x14246db1d: mov r15, r14
    r15 = v4613;

    // 0x14246db20: shr r15, 0x20
    r15 = t35;

    // 0x14246db24: shr r15, cl
    r15 = t36;

    // 0x14246db27: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3023;

    // 0x14246db2b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3131;

    // 0x14246db33: xor r15, r14
    r15 = t37;

    // 0x14246db36: imul r15, r11
    r15 = t38;

    // 0x14246db3a: and r13b, r9b
    r13 = t39;

    // 0x14246db3d: xor r15, r8
    r15 = t40;

    // 0x14246db4f: sete cl
    rcx = t41;

    // 0x14246db52: mov rdx, rcx
    rdx = v4699;

    // 0x14246db5f: xor rdi, rax
    rdi = t42;

    // 0x14246db62: imul rdi, rax
    rdi = t43;

    // 0x14246db66: mov rcx, rdi
    rcx = v4712;

    // 0x14246db69: shr rcx, 0x3c
    rcx = t44;

    // 0x14246db6d: mov r9, rdi
    r9 = v4712;

    // 0x14246db70: shr r9, 0x20
    r9 = t45;

    // 0x14246db74: shr r9, cl
    r9 = t46;

    // 0x14246db77: movzx ecx, r13b
    rcx = t47;

    // 0x14246db7b: and edx, ecx
    rdx = t48;

    // 0x14246db81: xor r9, rdi
    r9 = t49;

    // 0x14246db84: imul r9, rax
    r9 = t50;

    // 0x14246db88: xor r9, r8
    r9 = t51;

    // 0x14246db92: add rsi, rbx
    rsi = v4494;

    // 0x14246db95: mov rcx, r9
    rcx = v4775;

    // 0x14246db98: sub rcx, rsi
    rcx = t52;

    // 0x14246dba5: add rax, rcx
    rax = t53;

    // 0x14246dba8: imul rax, rdx
    rax = t54;

    // 0x14246dbac: add rax, rsi
    rax = t55;

    // 0x14246dbb9: mov rdi, r12
    rdi = v4555;

    // 0x14246dbbc: xor rdi, rsi
    rdi = t56;

    // 0x14246dbbf: imul rdi, rsi
    rdi = t57;

    // 0x14246dbc3: mov rcx, rdi
    rcx = v4844;

    // 0x14246dbc6: shr rcx, 0x3c
    rcx = t58;

    // 0x14246dbca: mov rdx, rdi
    rdx = v4844;

    // 0x14246dbcd: shr rdx, 0x20
    rdx = t59;

    // 0x14246dbd1: shr rdx, cl
    rdx = t60;

    // 0x14246dbde: mov r9, r12
    r9 = v4555;

    // 0x14246dbe1: xor r9, r8
    r9 = t61;

    // 0x14246dbe4: imul r9, r8
    r9 = t62;

    // 0x14246dbe8: mov rcx, r9
    rcx = v4884;

    // 0x14246dbeb: shr rcx, 0x3c
    rcx = t63;

    // 0x14246dbef: mov r11, r9
    r11 = v4884;

    // 0x14246dbf2: shr r11, 0x20
    r11 = t64;

    // 0x14246dbf6: shr r11, cl
    r11 = t65;

    // 0x14246dbf9: xor rdx, rdi
    rdx = t66;

    // 0x14246dbfc: imul rdx, rsi
    rdx = t67;

    // 0x14246dc00: xor r11, r9
    r11 = t68;

    // 0x14246dc03: imul r11, r8
    r11 = t69;

    // 0x14246dc07: xor r11, rdx
    r11 = t70;

    // 0x14246dc14: xor rsi, r11
    rsi = t71;

    // 0x14246dc21: mov r8, r12
    r8 = v4555;

    // 0x14246dc24: xor r8, rdi
    r8 = t72;

    // 0x14246dc27: imul r8, rdi
    r8 = t73;

    // 0x14246dc2b: mov rcx, r8
    rcx = v4962;

    // 0x14246dc2e: shr rcx, 0x3c
    rcx = t74;

    // 0x14246dc32: mov r9, r8
    r9 = v4962;

    // 0x14246dc35: shr r9, 0x20
    r9 = t75;

    // 0x14246dc39: shr r9, cl
    r9 = t76;

    // 0x14246dc3c: xor r9, r8
    r9 = t77;

    // 0x14246dc3f: imul r9, rdi
    r9 = t78;

    // 0x14246dc43: xor r9, rdx
    r9 = t79;

    // 0x14246dc50: xor rdi, r9
    rdi = t80;

    // 0x14246dc5d: mov r9, r12
    r9 = v4555;

    // 0x14246dc67: xor r9, r8
    r9 = t81;

    // 0x14246dc6a: imul r9, r8
    r9 = t82;

    // 0x14246dc6e: mov rcx, r9
    rcx = v5040;

    // 0x14246dc71: shr rcx, 0x3c
    rcx = t83;

    // 0x14246dc75: mov r11, r9
    r11 = v5040;

    // 0x14246dc78: shr r11, 0x20
    r11 = t84;

    // 0x14246dc7c: shr r11, cl
    r11 = t85;

    // 0x14246dc7f: or rdi, rsi
    rdi = t86;

    // 0x14246dc82: xor r11, r9
    r11 = t87;

    // 0x14246dc85: imul r11, r8
    r11 = t88;

    // 0x14246dc89: xor r11, rdx
    r11 = t89;

    // 0x14246dc96: xor rcx, r11
    rcx = t90;

    // 0x14246dc99: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2958;

    // 0x14246dc9f: mov r13, qword ptr [rbp - 0x50]
    r13 = v2809;

    // 0x14246dcb0: sub r8, rax
    r8 = t91;

    // 0x14246dcbb: imul r8, r9
    r8 = v5118;

    // 0x14246dcbf: or rcx, rdi
    rcx = t92;

    // 0x14246dcc7: sete cl
    rcx = t93;

    // 0x14246dcca: and ecx, esi
    rcx = t94;

    // 0x14246dccc: mov r14, rcx
    r14 = v5155;

    // 0x14246dcdd: mov rdi, r12
    rdi = v4555;

    // 0x14246dce0: xor rdi, rsi
    rdi = t95;

    // 0x14246dce3: imul rdi, rsi
    rdi = t96;

    // 0x14246dce7: mov rcx, rdi
    rcx = v5186;

    // 0x14246dcea: shr rcx, 0x3c
    rcx = t97;

    // 0x14246dcee: mov r9, rdi
    r9 = v5186;

    // 0x14246dcf1: shr r9, 0x20
    r9 = t98;

    // 0x14246dcf5: shr r9, cl
    r9 = t99;

    // 0x14246dcf8: xor r9, rdi
    r9 = t100;

    // 0x14246dcfb: imul r9, rsi
    r9 = t101;

    // 0x14246dcff: xor r9, rdx
    r9 = t102;

    // 0x14246dd02: sub r9, rax
    r9 = t103;

    // 0x14246dd05: sub r9, r8
    r9 = t104;

    // 0x14246dd12: add rdi, r9
    rdi = t105;

    // 0x14246dd1f: mov r10, qword ptr [rbp - 0x48]
    r10 = v4557;

    // 0x14246dd23: mov rdx, r10
    rdx = v5261;

    // 0x14246dd26: xor rdx, r9
    rdx = t106;

    // 0x14246dd29: imul rdx, r9
    rdx = t107;

    // 0x14246dd2d: mov rcx, rdx
    rcx = v5272;

    // 0x14246dd30: shr rcx, 0x3c
    rcx = t108;

    // 0x14246dd34: mov rsi, rdx
    rsi = v5272;

    // 0x14246dd37: shr rsi, 0x20
    rsi = t109;

    // 0x14246dd3b: shr rsi, cl
    rsi = t110;

    // 0x14246dd3e: xor rsi, rdx
    rsi = t111;

    // 0x14246dd4b: mov rbx, r10
    rbx = v5261;

    // 0x14246dd4e: mov r12, r10
    r12 = v5261;

    // 0x14246dd51: xor rbx, r11
    rbx = t112;

    // 0x14246dd54: imul rbx, r11
    rbx = t113;

    // 0x14246dd58: mov rcx, rbx
    rcx = v5321;

    // 0x14246dd5b: shr rcx, 0x3c
    rcx = t114;

    // 0x14246dd5f: mov rdx, rbx
    rdx = v5321;

    // 0x14246dd62: shr rdx, 0x20
    rdx = t115;

    // 0x14246dd66: shr rdx, cl
    rdx = t116;

    // 0x14246dd69: imul rsi, r9
    rsi = t117;

    // 0x14246dd6d: xor rdx, rbx
    rdx = t118;

    // 0x14246dd70: imul rdx, r11
    rdx = t119;

    // 0x14246dd74: xor rsi, rdx
    rsi = t120;

    // 0x14246dd81: mov r11, r10
    r11 = v5261;

    // 0x14246dd84: xor r11, r9
    r11 = t121;

    // 0x14246dd87: imul r11, r9
    r11 = t122;

    // 0x14246dd8b: mov rcx, r11
    rcx = v5383;

    // 0x14246dd8e: shr rcx, 0x3c
    rcx = t123;

    // 0x14246dd92: mov rbx, r11
    rbx = v5383;

    // 0x14246dd95: shr rbx, 0x20
    rbx = t124;

    // 0x14246dd99: shr rbx, cl
    rbx = t125;

    // 0x14246dda6: xor rcx, rsi
    rcx = t126;

    // 0x14246dda9: xor rbx, r11
    rbx = t127;

    // 0x14246ddac: imul rbx, r9
    rbx = t128;

    // 0x14246ddb0: xor rbx, rdx
    rbx = t129;

    // 0x14246ddbd: xor r9, rbx
    r9 = t130;

    // 0x14246ddc0: imul rdi, r14
    rdi = t131;

    // 0x14246ddc7: mov r10, qword ptr [rbp - 0x18]
    r10 = v3073;

    // 0x14246ddce: lea rsi, [r8 + rdi]
    rsi = t132;

    // 0x14246ddd2: add rsi, rax
    rsi = t133;

    // 0x14246dddf: sub r15, rsi
    r15 = t134;

    // 0x14246ddee: or r9, rcx
    r9 = t135;

    // 0x14246ddf1: sete bl
    rbx = t136;

    // 0x14246de01: mov r10, r12
    r10 = v5312;

    // 0x14246de04: mov r14, r12
    r14 = v5312;

    // 0x14246de07: xor r14, r9
    r14 = t137;

    // 0x14246de0a: imul r14, r9
    r14 = t138;

    // 0x14246de0e: mov rcx, r14
    rcx = v5529;

    // 0x14246de11: shr rcx, 0x3c
    rcx = t139;

    // 0x14246de15: mov r12, r14
    r12 = v5529;

    // 0x14246de18: shr r12, 0x20
    r12 = t140;

    // 0x14246de1c: shr r12, cl
    r12 = t141;

    // 0x14246de1f: xor r12, r14
    r12 = t142;

    // 0x14246de22: imul r12, r9
    r12 = t143;

    // 0x14246de26: xor r12, rdx
    r12 = t144;

    // 0x14246de39: sete r9b
    r9 = t145;

    // 0x14246de3d: mov r11, r9
    r11 = v5593;

    // 0x14246de4a: mov r14, r10
    r14 = v5518;

    // 0x14246de4d: mov r12, r10
    r12 = v5518;

    // 0x14246de50: xor r14, r9
    r14 = t146;

    // 0x14246de53: imul r14, r9
    r14 = t147;

    // 0x14246de57: mov rcx, r14
    rcx = v5610;

    // 0x14246de5a: shr rcx, 0x3c
    rcx = t148;

    // 0x14246de5e: mov r10, r14
    r10 = v5610;

    // 0x14246de61: shr r10, 0x20
    r10 = t149;

    // 0x14246de65: shr r10, cl
    r10 = t150;

    // 0x14246de72: xor r10, r14
    r10 = t151;

    // 0x14246de75: imul r10, r9
    r10 = t152;

    // 0x14246de79: xor r10, rdx
    r10 = t153;

    // 0x14246de83: mov rcx, r10
    rcx = v5670;

    // 0x14246de86: sub rcx, rax
    rcx = t154;

    // 0x14246de89: sub rcx, r8
    rcx = t155;

    // 0x14246de8c: sub rcx, rdi
    rcx = t156;

    // 0x14246de8f: sub rcx, r15
    rcx = v5706;

    // 0x14246de9c: add rax, rcx
    rax = t157;

    // 0x14246de9f: add rsi, qword ptr [rbp - 0x80]
    rsi = t158;

    // 0x14246dea3: add rsi, r15
    rsi = v5732;

    // 0x14246deb0: add rcx, rsi
    rcx = t159;

    // 0x14246deb7: add rcx, rax
    rcx = v5750;

    // 0x14246decb: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2796;

    // 0x14246decf: mov r11, qword ptr [rbp - 0x20]
    r11 = v4529;

    // 0x14246ded3: sub rcx, r11
    rcx = t160;

    // 0x14246ded6: add rax, rcx
    rax = t161;

    // 0x14246dee3: add r8, rax
    r8 = t162;

    // 0x14246def3: add rax, rcx
    rax = t163;

    // 0x14246def6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4746;

    // 0x14246defa: or rcx, qword ptr [rbp - 0x78]
    rcx = t164;

    // 0x14246df02: imul r8, rcx
    r8 = t165;

    // 0x14246df06: sub rax, r8
    rax = t166;

    // 0x14246df13: add r14, rax
    r14 = t167;

    // 0x14246df16: mov rax, r11
    rax = v5792;

    // 0x14246df19: add rax, r8
    rax = t168;

    // 0x14246df20: imul r14, qword ptr [rbp - 0x38]
    r14 = v5871;

    // 0x14246df25: add r8, r14
    r8 = t169;

    // 0x14246df28: neg r8
    r8 = t170;

    // 0x14246df2b: mov rcx, r8
    rcx = v5912;

    // 0x14246df2e: imul rcx, qword ptr [rbp - 0x10]
    rcx = t171;

    // 0x14246df3a: lea r11, [rax + r14]
    r11 = t172;

    // 0x14246df3e: add r11, rcx
    r11 = t173;

    // 0x14246df41: mov eax, r12d
    rax = t174;

    // 0x14246df44: and eax, 0x567e193
    rax = t175;

    // 0x14246df49: add eax, eax
    rax = t176;

    // 0x14246df50: lea r15d, [r12 + rcx]
    r15 = t177;

    // 0x14246df5a: and r15d, r9d
    r15 = t178;

    // 0x14246df5d: neg eax
    rax = t179;

    // 0x14246df5f: lea r10d, [r12 + rax]
    r10 = t180;

    // 0x14246df63: add r10d, 0x1567e193
    r10 = t181;

    // 0x14246df6a: and r10d, r9d
    r10 = t182;

    // 0x14246df6d: mov rbx, r12
    rbx = v5601;

    // 0x14246df70: shr rbx, 0x1d
    rbx = t183;

    // 0x14246df74: mov rsi, r12
    rsi = v5601;

    // 0x14246df77: shr rsi, 0x1c
    rsi = t184;

    // 0x14246df7b: and esi, 0xe08521f
    rsi = t185;

    // 0x14246df86: setb dl
    rdx = t186;

    // 0x14246df8e: seta cl
    rcx = t187;

    // 0x14246df91: add ebx, edx
    rbx = t188;

    // 0x14246df99: lea r13d, [rbx + r15]
    r13 = t189;

    // 0x14246df9d: mov edi, r13d
    rdi = t189;

    // 0x14246dfa0: and edi, r9d
    rdi = t190;

    // 0x14246dfa3: sub r13d, esi
    r13 = t191;

    // 0x14246dfa6: sub r13d, ecx
    r13 = t192;

    // 0x14246dfa9: and r9d, r13d
    r9 = t193;

    // 0x14246dfac: shl r13, 0x1d
    r13 = t194;

    // 0x14246dfb0: or r10, r13
    r10 = t195;

    // 0x14246dfb3: mov r13, r12
    r13 = v5601;

    // 0x14246dfb6: shr r13, 0x3a
    r13 = t196;

    // 0x14246dfba: mov rax, r12
    rax = v5601;

    // 0x14246dfbd: shr rax, 0x39
    rax = t197;

    // 0x14246dfc1: and al, 0x23
    rax = t198;

    // 0x14246dfc9: sete bl
    rbx = t199;

    // 0x14246dfcc: and dl, bl
    rdx = t200;

    // 0x14246dfd1: setb bl
    rbx = t201;

    // 0x14246dfd4: or bl, dl
    rbx = t202;

    // 0x14246dfd6: add esi, ecx
    rsi = t203;

    // 0x14246dfd8: neg esi
    rsi = t204;

    // 0x14246dfe0: sete dl
    rdx = t205;

    // 0x14246dfe3: and cl, dl
    rcx = t206;

    // 0x14246dfe8: seta dl
    rdx = t207;

    // 0x14246dfeb: or dl, cl
    rdx = t208;

    // 0x14246dfed: add dl, al
    rdx = t209;

    // 0x14246dfef: add bl, r13b
    rbx = t210;

    // 0x14246dffc: and rcx, r10
    rcx = t211;

    // 0x14246dfff: sub bl, dl
    rbx = t212;

    // 0x14246e001: add bl, 0x31
    rbx = t213;

    // 0x14246e004: movzx eax, bl
    rax = t214;

    // 0x14246e007: shl rax, 0x3a
    rax = t215;

    // 0x14246e00b: or rcx, rax
    rcx = t216;

    // 0x14246e018: mov rax, qword ptr [rbp - 0x50]
    rax = v2809;

    // 0x14246e037: mov r9, qword ptr [rbp - 0x60]
    r9 = v5641;

    // 0x14246e03b: or rax, r9
    rax = v6334;

    // 0x14246e03e: mov rdi, r12
    rdi = v5601;

    // 0x14246e041: sub rdi, rcx
    rdi = t217;

    // 0x14246e044: imul rdi, rax
    rdi = v6352;

    // 0x14246e048: add rdi, rcx
    rdi = t218;

    // 0x14246e04f: sub rcx, qword ptr [rbp - 0x20]
    rcx = t219;

    // 0x14246e053: sub rcx, r14
    rcx = t220;

    // 0x14246e056: mov rax, qword ptr [rbp - 0x88]
    rax = v5922;

    // 0x14246e05d: sub rcx, rax
    rcx = t221;

    // 0x14246e060: sub r8, rax
    r8 = t222;

    // 0x14246e063: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5483;

    // 0x14246e06b: add r11, rcx
    r11 = v5939;

    // 0x14246e06e: sub r8, rcx
    r8 = v6409;

    // 0x14246e075: add r8, r11
    r8 = v6423;

    // 0x14246e078: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3828;

    // 0x14246e07c: mov rax, qword ptr [rbp - 0x18]
    rax = v5762;

    // 0x14246e095: mov rax, qword ptr [rbp - 0x58]
    rax = v4542;

    // 0x14246e099: imul rdi, rax
    rdi = t223;

    // 0x14246e09d: mov r10, qword ptr [rbp - 0x70]
    r10 = v4255;

    // 0x14246e0a1: mov r8, r10
    r8 = v6487;

    // 0x14246e0b2: mov r13, r8
    r13 = v6491;

    // 0x14246e0b9: add r13, rdi
    r13 = v6483;

    // 0x14246e0c0: imul rdi, rax
    rdi = t224;

    // 0x14246e0c4: add rsi, rdi
    rsi = t225;

    // 0x14246e0d5: add rcx, rsi
    rcx = t226;

    // 0x14246e0d8: imul rax, r9
    rax = t227;

    // 0x14246e0dc: add rcx, r8
    rcx = v6531;

    // 0x14246e0df: add rax, r8
    rax = v6539;

    // 0x14246e0e2: mov r9, qword ptr [rbp - 0x28]
    r9 = v5839;

    // 0x14246e0e6: imul rcx, r9
    rcx = t228;

    // 0x14246e0ea: add r13, rcx
    r13 = t229;

    // 0x14246e0ed: sub rax, rcx
    rax = t230;

    // 0x14246e113: add r12, rcx
    r12 = v6606;

    // 0x14246e116: imul r12, qword ptr [rbp - 0x78]
    r12 = v6608;

    // 0x14246e11b: mov r11, qword ptr [rbp - 0x10]
    r11 = v5155;

    // 0x14246e11f: mov rax, r11
    rax = v6620;

    // 0x14246e122: or rax, rbx
    rax = v6622;

    // 0x14246e129: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3103;

    // 0x14246e130: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3369;

    // 0x14246e137: sub r8, rdi
    r8 = v6644;

    // 0x14246e13a: imul r8, r9
    r8 = t231;

    // 0x14246e13e: add rdi, r8
    rdi = v6654;

    // 0x14246e141: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3772;

    // 0x14246e148: sub r9, rdi
    r9 = t232;

    // 0x14246e14b: mov rbx, rdi
    rbx = v6658;

    // 0x14246e14e: mov r10, qword ptr [rbp - 0x38]
    r10 = v5126;

    // 0x14246e152: imul r9, r10
    r9 = v6668;

    // 0x14246e156: add r8, r9
    r8 = t233;

    // 0x14246e159: mov r15, r9
    r15 = v6680;

    // 0x14246e15c: neg r8
    r8 = t234;

    // 0x14246e15f: mov r9, r8
    r9 = v6694;

    // 0x14246e162: mov r14, r8
    r14 = v6694;

    // 0x14246e165: mov rsi, r11
    rsi = v6620;

    // 0x14246e168: imul r9, r11
    r9 = t235;

    // 0x14246e16c: or rsi, r10
    rsi = t236;

    // 0x14246e183: mov r11, qword ptr [rbp - 0x40]
    r11 = v4746;

    // 0x14246e187: imul rdi, r11
    rdi = t237;

    // 0x14246e18b: sub rcx, rdi
    rcx = t238;

    // 0x14246e198: add r8, rcx
    r8 = t239;

    // 0x14246e19b: imul r8, r10
    r8 = v6764;

    // 0x14246e19f: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5641;

    // 0x14246e1a3: or r10, rsi
    r10 = v6678;

    // 0x14246e1a6: or r10, rax
    r10 = t240;

    // 0x14246e1a9: mov rax, qword ptr [rbp - 0x58]
    rax = v6573;

    // 0x14246e1ad: imul rax, r10
    rax = t241;

    // 0x14246e1b1: add rax, r13
    rax = t242;

    // 0x14246e1b4: mov r13, qword ptr [rbp - 0x68]
    r13 = v3828;

    // 0x14246e1bc: mov r10, qword ptr [rbp - 0x48]
    r10 = v6364;

    // 0x14246e1c7: sub rdx, rbx
    rdx = t243;

    // 0x14246e1ca: lea rax, [rbx + r15]
    rax = t244;

    // 0x14246e1ce: sub rdx, r15
    rdx = t245;

    // 0x14246e1d1: sub rdx, r9
    rdx = t246;

    // 0x14246e1de: add r10, rdx
    r10 = t247;

    // 0x14246e1e1: add rax, r9
    rax = t248;

    // 0x14246e1e4: sub r14, r9
    r14 = t249;

    // 0x14246e1e7: mov r15, qword ptr [rbp - 0x30]
    r15 = v5483;

    // 0x14246e1ef: add rax, r10
    rax = v6868;

    // 0x14246e1f2: sub r14, r10
    r14 = v6876;

    // 0x14246e1f9: add r14, rax
    r14 = v6890;

    // 0x14246e203: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4570;

    // 0x14246e20a: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4587;

    // 0x14246e211: sub r9, rbx
    r9 = v6929;

    // 0x14246e214: mov rax, r9
    rax = v6933;

    // 0x14246e217: mov r10, qword ptr [rbp - 0x70]
    r10 = v4255;

    // 0x14246e21f: add rbx, rax
    rbx = v6945;

    // 0x14246e222: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4014;

    // 0x14246e229: sub rdx, rbx
    rdx = v6957;

    // 0x14246e22c: imul rdx, qword ptr [rbp - 0x28]
    rdx = t250;

    // 0x14246e231: add rax, rdx
    rax = v6967;

    // 0x14246e234: sub r9, rax
    r9 = t251;

    // 0x14246e237: mov r14, qword ptr [rbp - 0x10]
    r14 = v6712;

    // 0x14246e23b: imul r14, r9
    r14 = t252;

    // 0x14246e23f: mov rax, qword ptr [rbp - 0x98]
    rax = v4555;

    // 0x14246e246: sub rax, rbx
    rax = v6993;

    // 0x14246e249: sub rax, r14
    rax = t253;

    // 0x14246e24c: sub rax, rdx
    rax = t254;

    // 0x14246e253: add rdx, rbx
    rdx = v6967;

    // 0x14246e256: sub r9, r14
    r9 = t255;

    // 0x14246e259: add rdx, r14
    rdx = t256;

    // 0x14246e25c: sub r9, rax
    r9 = v7031;

    // 0x14246e25f: add rdx, rax
    rdx = v7039;

    // 0x14246e266: add rdx, r9
    rdx = v7055;

    // 0x14246e27a: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4516;

    // 0x14246e281: imul rax, r11
    rax = t257;

    // 0x14246e285: mov r11, qword ptr [rbp - 0x90]
    r11 = v5670;

    // 0x14246e28c: sub r11, rax
    r11 = t258;

    // 0x14246e299: add rdx, r11
    rdx = t259;

    // 0x14246e29c: add rax, rbx
    rax = t260;

    // 0x14246e2a9: add r9, rax
    r9 = t261;

    // 0x14246e2b0: mov r14, rsi
    r14 = v6776;

    // 0x14246e2b3: add r9, rdx
    r9 = v7132;

    // 0x14246e2db: add rdx, qword ptr [rbp - 0xa0]
    rdx = t262;

    // 0x14246e2e2: mov rax, r10
    rax = v6943;

    // 0x14246e2fa: sub rcx, r8
    rcx = t263;

    // 0x14246e2fd: add rdx, rcx
    rdx = t264;

    // 0x14246e300: imul rdx, qword ptr [rbp - 0x20]
    rdx = t265;

    // 0x14246e305: sub rcx, rdx
    rcx = t266;

    // 0x14246e312: add rsi, rcx
    rsi = t267;

    // 0x14246e319: add rax, qword ptr [rbp - 0xd0]
    rax = v3830;

    // 0x14246e323: add rax, rdi
    rax = t268;

    // 0x14246e326: add rax, r8
    rax = t269;

    // 0x14246e329: add rax, rdx
    rax = t270;

    // 0x14246e32c: add rax, rsi
    rax = v7289;

    // 0x14246e339: add rcx, rax
    rcx = t271;

    // 0x14246e33c: add rcx, qword ptr [rbp - 0x18]
    rcx = t272;

    // 0x14246e340: mov r12, r13
    r12 = v6806;

    // 0x14246e34a: pop rbp
    rbp = v2057;

    // 0x14046a6d6: mov rsp, r12
    rsp = v7323;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6443;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6798;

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
    rsi = v6819;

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
    rax = v6910;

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
    rdx = v7067;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046a6e6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t273;
    *(uint8_t*)0x7fff001fee4e = t274;
    *(uint8_t*)0x7fff001fee4d = t275;
    *(uint8_t*)0x7fff001fee4c = t276;
    *(uint8_t*)0x7fff001fee4b = t277;
    *(uint8_t*)0x7fff001fee4a = t278;
    *(uint8_t*)0x7fff001fee49 = t279;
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
    *(uint8_t*)0x7fff001fee77 = t280;
    *(uint8_t*)0x7fff001fee76 = t281;
    *(uint8_t*)0x7fff001fee75 = t282;
    *(uint8_t*)0x7fff001fee74 = t283;
    *(uint8_t*)0x7fff001fee73 = t284;
    *(uint8_t*)0x7fff001fee72 = t285;
    *(uint8_t*)0x7fff001fee71 = t286;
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
    *(uint8_t*)0x7fff001fee97 = t287;
    *(uint8_t*)0x7fff001fee96 = t288;
    *(uint8_t*)0x7fff001fee95 = t289;
    *(uint8_t*)0x7fff001fee94 = t290;
    *(uint8_t*)0x7fff001fee93 = t291;
    *(uint8_t*)0x7fff001fee92 = t292;
    *(uint8_t*)0x7fff001fee91 = t293;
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
    *(uint8_t*)0x7fff001feecf = t294;
    *(uint8_t*)0x7fff001feece = t295;
    *(uint8_t*)0x7fff001feecd = t296;
    *(uint8_t*)0x7fff001feecc = t297;
    *(uint8_t*)0x7fff001feecb = t298;
    *(uint8_t*)0x7fff001feeca = t299;
    *(uint8_t*)0x7fff001feec9 = t300;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t301;
    *(uint8_t*)0x7fff001fee26 = t302;
    *(uint8_t*)0x7fff001fee25 = t303;
    *(uint8_t*)0x7fff001fee24 = t304;
    *(uint8_t*)0x7fff001fee23 = t305;
    *(uint8_t*)0x7fff001fee22 = t306;
    *(uint8_t*)0x7fff001fee21 = t307;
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
    *(uint8_t*)0x7fff001fef2f = t308;
    *(uint8_t*)0x7fff001fef2e = t309;
    *(uint8_t*)0x7fff001fef2d = t310;
    *(uint8_t*)0x7fff001fef2c = t311;
    *(uint8_t*)0x7fff001fef2b = t312;
    *(uint8_t*)0x7fff001fef2a = t313;
    *(uint8_t*)0x7fff001fef29 = t314;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t315;
    *(uint8_t*)0x7fff001fef3e = t316;
    *(uint8_t*)0x7fff001fef3d = t317;
    *(uint8_t*)0x7fff001fef3c = t318;
    *(uint8_t*)0x7fff001fef3b = t319;
    *(uint8_t*)0x7fff001fef3a = t320;
    *(uint8_t*)0x7fff001fef39 = t321;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t322;
    *(uint8_t*)0x7fff001fef46 = t323;
    *(uint8_t*)0x7fff001fef45 = t324;
    *(uint8_t*)0x7fff001fef44 = t325;
    *(uint8_t*)0x7fff001fef43 = t326;
    *(uint8_t*)0x7fff001fef42 = t327;
    *(uint8_t*)0x7fff001fef41 = t328;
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
    *(uint8_t*)0x7fff001fef67 = t329;
    *(uint8_t*)0x7fff001fef66 = t330;
    *(uint8_t*)0x7fff001fef65 = t331;
    *(uint8_t*)0x7fff001fef64 = t332;
    *(uint8_t*)0x7fff001fef63 = t333;
    *(uint8_t*)0x7fff001fef62 = t334;
    *(uint8_t*)0x7fff001fef61 = t335;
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
    *(uint8_t*)0x7fff001fef97 = t336;
    *(uint8_t*)0x7fff001fef96 = t337;
    *(uint8_t*)0x7fff001fef95 = t338;
    *(uint8_t*)0x7fff001fef94 = t339;
    *(uint8_t*)0x7fff001fef93 = t340;
    *(uint8_t*)0x7fff001fef92 = t341;
    *(uint8_t*)0x7fff001fef91 = t342;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t343;
    *(uint8_t*)0x7fff001fef9e = t344;
    *(uint8_t*)0x7fff001fef9d = t345;
    *(uint8_t*)0x7fff001fef9c = t346;
    *(uint8_t*)0x7fff001fef9b = t347;
    *(uint8_t*)0x7fff001fef9a = t348;
    *(uint8_t*)0x7fff001fef99 = t349;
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
    *(uint8_t*)0x7fff001fefb7 = t350;
    *(uint8_t*)0x7fff001fefb6 = t351;
    *(uint8_t*)0x7fff001fefb5 = t352;
    *(uint8_t*)0x7fff001fefb4 = t353;
    *(uint8_t*)0x7fff001fefb3 = t354;
    *(uint8_t*)0x7fff001fefb2 = t355;
    *(uint8_t*)0x7fff001fefb1 = t356;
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

    // 0x1403d06c6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1419d8e21: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1419d8e32: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14246d540: push rbp
    *(uint8_t*)0x7fff001fee37 = t329;
    *(uint8_t*)0x7fff001fee36 = t330;
    *(uint8_t*)0x7fff001fee35 = t331;
    *(uint8_t*)0x7fff001fee34 = t332;
    *(uint8_t*)0x7fff001fee33 = t333;
    *(uint8_t*)0x7fff001fee32 = t334;
    *(uint8_t*)0x7fff001fee31 = t335;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14246d55e: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t357;
    *(uint8_t*)0x7fff001fee0e = t358;
    *(uint8_t*)0x7fff001fee0d = t359;
    *(uint8_t*)0x7fff001fee0c = t360;
    *(uint8_t*)0x7fff001fee0b = t361;
    *(uint8_t*)0x7fff001fee0a = t362;
    *(uint8_t*)0x7fff001fee09 = t363;
    *(uint64_t*)0x7fff001fee08 = v2796;

    // 0x14246d584: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x2d90a3df939b309c;

    // 0x14246d5af: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t364;
    *(uint8_t*)0x7fff001fee06 = t365;
    *(uint8_t*)0x7fff001fee05 = t366;
    *(uint8_t*)0x7fff001fee04 = t367;
    *(uint8_t*)0x7fff001fee03 = t368;
    *(uint8_t*)0x7fff001fee02 = t369;
    *(uint8_t*)0x7fff001fee01 = t370;
    *(uint64_t*)0x7fff001fee00 = v2873;

    // 0x14246d5e9: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x1ee0fb4f81b58332;

    // 0x14246d5f0: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2958;

    // 0x14246d604: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x7d;
    *(uint8_t*)0x7fff001fede6 = 0x6e;
    *(uint8_t*)0x7fff001fede5 = 0x57;
    *(uint8_t*)0x7fff001fede4 = 0x56;
    *(uint8_t*)0x7fff001fede3 = 0xca;
    *(uint8_t*)0x7fff001fede2 = 0x92;
    *(uint8_t*)0x7fff001fede1 = 0xff;
    *(uint64_t*)0x7fff001fede0 = v2809;

    // 0x14246d622: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3023;

    // 0x14246d630: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xe5ccd6f8da86755f;

    // 0x14246d633: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14246d643: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xe5ccd6f8da867560;

    // 0x14246d64a: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3073;

    // 0x14246d67d: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3131;

    // 0x14246d68e: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3103;

    // 0x14246d71a: cmp r8, r9
    *(bytes<0>*)<sym> = v3287;

    // 0x14246d723: cmp r8, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x14246d7b5: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14246d7bc: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x1d537c;

    // 0x14246d7f6: cmp r12d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14246d805: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14246d819: cmp esi, edi
    *(bytes<0>*)<sym> = 0x2dcf12;

    // 0x14246d83d: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x2;
    *(uint8_t*)0x7fff001fed6e = 0x10;
    *(uint8_t*)0x7fff001fed6d = 0x1b;
    *(uint8_t*)0x7fff001fed6c = 0x73;
    *(uint8_t*)0x7fff001fed6b = 0xc4;
    *(uint8_t*)0x7fff001fed6a = 0x9d;
    *(uint8_t*)0x7fff001fed69 = 0x53;
    *(uint64_t*)0x7fff001fed68 = v3772;

    // 0x14246d84a: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0xe0;
    *(uint8_t*)0x7fff001fed76 = 0x19;
    *(uint8_t*)0x7fff001fed75 = 0xe6;
    *(uint8_t*)0x7fff001fed74 = 0xad;
    *(uint8_t*)0x7fff001fed73 = 0x66;
    *(uint8_t*)0x7fff001fed72 = 0x9d;
    *(uint8_t*)0x7fff001fed71 = 0x34;
    *(uint64_t*)0x7fff001fed70 = v3369;

    // 0x14246d874: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v3830;

    // 0x14246d957: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v4014;

    // 0x14246d9cf: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbf5cc5870c5171bc;

    // 0x14246d9dc: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4255;

    // 0x14246da95: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4466;

    // 0x14246daad: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v3828;

    // 0x14246dab4: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x9e;
    *(uint8_t*)0x7fff001fedb6 = 0x90;
    *(uint8_t*)0x7fff001fedb5 = 0xcb;
    *(uint8_t*)0x7fff001fedb4 = 0x2c;
    *(uint8_t*)0x7fff001fedb3 = 0x77;
    *(uint8_t*)0x7fff001fedb2 = 0x6e;
    *(uint8_t*)0x7fff001fedb1 = 0xac;
    *(uint64_t*)0x7fff001fedb0 = v4516;

    // 0x14246dabc: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t371;
    *(uint8_t*)0x7fff001fee16 = t372;
    *(uint8_t*)0x7fff001fee15 = t373;
    *(uint8_t*)0x7fff001fee14 = t374;
    *(uint8_t*)0x7fff001fee13 = t375;
    *(uint8_t*)0x7fff001fee12 = t376;
    *(uint8_t*)0x7fff001fee11 = t377;
    *(uint64_t*)0x7fff001fee10 = v4529;

    // 0x14246dac4: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t378;
    *(uint8_t*)0x7fff001fedde = t379;
    *(uint8_t*)0x7fff001feddd = t380;
    *(uint8_t*)0x7fff001feddc = t381;
    *(uint8_t*)0x7fff001feddb = t382;
    *(uint8_t*)0x7fff001fedda = t383;
    *(uint8_t*)0x7fff001fedd9 = t384;
    *(uint64_t*)0x7fff001fedd8 = v4542;

    // 0x14246dad3: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t385;
    *(uint8_t*)0x7fff001fedee = t386;
    *(uint8_t*)0x7fff001feded = t387;
    *(uint8_t*)0x7fff001fedec = t388;
    *(uint8_t*)0x7fff001fedeb = t389;
    *(uint8_t*)0x7fff001fedea = t390;
    *(uint8_t*)0x7fff001fede9 = t391;
    *(uint64_t*)0x7fff001fede8 = v4557;

    // 0x14246dade: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t392;
    *(uint8_t*)0x7fff001fed86 = t393;
    *(uint8_t*)0x7fff001fed85 = t394;
    *(uint8_t*)0x7fff001fed84 = t395;
    *(uint8_t*)0x7fff001fed83 = t396;
    *(uint8_t*)0x7fff001fed82 = t397;
    *(uint8_t*)0x7fff001fed81 = t398;
    *(uint64_t*)0x7fff001fed80 = v4570;

    // 0x14246daf7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4587;

    // 0x14246db2f: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0x2;
    *(uint8_t*)0x7fff001ff00e = 0x10;
    *(uint8_t*)0x7fff001ff00d = 0x1b;
    *(uint8_t*)0x7fff001ff00c = 0x73;
    *(uint8_t*)0x7fff001ff00b = 0xc4;
    *(uint8_t*)0x7fff001ff00a = 0x9d;
    *(uint8_t*)0x7fff001ff009 = 0x53;
    *(uint64_t*)0x7fff001ff008 = v3889;

    // 0x14246db4c: cmp r15, rax
    *(bytes<0>*)<sym> = t399;

    // 0x14246db77: movzx ecx, r13b
    *(bytes<0>*)<sym> = t400;
    *(bytes<0>*)<sym> = t401;

    // 0x14246db7b: and edx, ecx
    *(bytes<0>*)<sym> = t402;

    // 0x14246db7d: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t403;
    *(uint8_t*)0x7fff001fedf6 = t404;
    *(uint8_t*)0x7fff001fedf5 = t405;
    *(uint8_t*)0x7fff001fedf4 = t406;
    *(uint8_t*)0x7fff001fedf3 = t407;
    *(uint8_t*)0x7fff001fedf2 = t408;
    *(uint8_t*)0x7fff001fedf1 = t409;
    *(uint64_t*)0x7fff001fedf0 = v4746;

    // 0x14246db8b: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t410;
    *(uint8_t*)0x7fff001fed96 = t411;
    *(uint8_t*)0x7fff001fed95 = t412;
    *(uint8_t*)0x7fff001fed94 = t413;
    *(uint8_t*)0x7fff001fed93 = t414;
    *(uint8_t*)0x7fff001fed92 = t415;
    *(uint8_t*)0x7fff001fed91 = t416;
    *(uint64_t*)0x7fff001fed90 = v4775;

    // 0x14246dc60: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = t417;
    *(uint8_t*)0x7fff001fed9e = t418;
    *(uint8_t*)0x7fff001fed9d = t419;
    *(uint8_t*)0x7fff001fed9c = t420;
    *(uint8_t*)0x7fff001fed9b = t421;
    *(uint8_t*)0x7fff001fed9a = t422;
    *(uint8_t*)0x7fff001fed99 = t423;
    *(uint64_t*)0x7fff001fed98 = v4555;

    // 0x14246dcb7: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5126;

    // 0x14246dcca: and ecx, esi
    *(bytes<0>*)<sym> = t424;

    // 0x14246dccf: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t425;
    *(uint8_t*)0x7fff001fee26 = t426;
    *(uint8_t*)0x7fff001fee25 = t427;
    *(uint8_t*)0x7fff001fee24 = t428;
    *(uint8_t*)0x7fff001fee23 = t429;
    *(uint8_t*)0x7fff001fee22 = t430;
    *(uint8_t*)0x7fff001fee21 = t431;
    *(uint64_t*)0x7fff001fee20 = v5155;

    // 0x14246dde6: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5483;

    // 0x14246de36: cmp r12, rcx
    *(bytes<0>*)<sym> = t432;

    // 0x14246de6e: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5641;

    // 0x14246de7c: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t433;
    *(uint8_t*)0x7fff001feda6 = t434;
    *(uint8_t*)0x7fff001feda5 = t435;
    *(uint8_t*)0x7fff001feda4 = t436;
    *(uint8_t*)0x7fff001feda3 = t437;
    *(uint8_t*)0x7fff001feda2 = t438;
    *(uint8_t*)0x7fff001feda1 = t439;
    *(uint64_t*)0x7fff001feda0 = v5670;

    // 0x14246deba: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t440;
    *(uint8_t*)0x7fff001fee1e = t441;
    *(uint8_t*)0x7fff001fee1d = t442;
    *(uint8_t*)0x7fff001fee1c = t443;
    *(uint8_t*)0x7fff001fee1b = t444;
    *(uint8_t*)0x7fff001fee1a = t445;
    *(uint8_t*)0x7fff001fee19 = t446;
    *(uint64_t*)0x7fff001fee18 = v5762;

    // 0x14246defe: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t447;
    *(uint8_t*)0x7fff001fee0e = t448;
    *(uint8_t*)0x7fff001fee0d = t449;
    *(uint8_t*)0x7fff001fee0c = t450;
    *(uint8_t*)0x7fff001fee0b = t451;
    *(uint8_t*)0x7fff001fee0a = t452;
    *(uint8_t*)0x7fff001fee09 = t453;
    *(uint64_t*)0x7fff001fee08 = v5839;

    // 0x14246df1c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t454;
    *(uint8_t*)0x7fff001fee16 = t455;
    *(uint8_t*)0x7fff001fee15 = t456;
    *(uint8_t*)0x7fff001fee14 = t457;
    *(uint8_t*)0x7fff001fee13 = t458;
    *(uint8_t*)0x7fff001fee12 = t459;
    *(uint8_t*)0x7fff001fee11 = t460;
    *(uint64_t*)0x7fff001fee10 = v5881;

    // 0x14246df33: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t461;
    *(uint8_t*)0x7fff001fedae = t462;
    *(uint8_t*)0x7fff001fedad = t463;
    *(uint8_t*)0x7fff001fedac = t464;
    *(uint8_t*)0x7fff001fedab = t465;
    *(uint8_t*)0x7fff001fedaa = t466;
    *(uint8_t*)0x7fff001feda9 = t467;
    *(uint64_t*)0x7fff001feda8 = v5922;

    // 0x14246df41: mov eax, r12d
    *(bytes<0>*)<sym> = t468;

    // 0x14246df44: and eax, 0x567e193
    *(bytes<0>*)<sym> = t469;

    // 0x14246df49: add eax, eax
    *(bytes<0>*)<sym> = t470;

    // 0x14246df50: lea r15d, [r12 + rcx]
    *(bytes<0>*)<sym> = t471;

    // 0x14246df5a: and r15d, r9d
    *(bytes<0>*)<sym> = t472;

    // 0x14246df5d: neg eax
    *(bytes<0>*)<sym> = t473;

    // 0x14246df5f: lea r10d, [r12 + rax]
    *(bytes<0>*)<sym> = t474;

    // 0x14246df63: add r10d, 0x1567e193
    *(bytes<0>*)<sym> = t475;

    // 0x14246df6a: and r10d, r9d
    *(bytes<0>*)<sym> = t476;

    // 0x14246df7b: and esi, 0xe08521f
    *(bytes<0>*)<sym> = t477;

    // 0x14246df83: cmp r15d, ecx
    *(bytes<0>*)<sym> = t478;

    // 0x14246df8b: cmp r10d, r15d
    *(bytes<0>*)<sym> = t479;

    // 0x14246df91: add ebx, edx
    *(bytes<0>*)<sym> = t480;

    // 0x14246df99: lea r13d, [rbx + r15]
    *(bytes<0>*)<sym> = t481;

    // 0x14246dfa0: and edi, r9d
    *(bytes<0>*)<sym> = t482;

    // 0x14246dfa3: sub r13d, esi
    *(bytes<0>*)<sym> = t483;

    // 0x14246dfa6: sub r13d, ecx
    *(bytes<0>*)<sym> = t484;

    // 0x14246dfa9: and r9d, r13d
    *(bytes<0>*)<sym> = t485;

    // 0x14246dfc3: test ebx, 0x1fffffff
    *(bytes<0>*)<sym> = t486;

    // 0x14246dfce: cmp edi, r15d
    *(bytes<0>*)<sym> = t487;

    // 0x14246dfd6: add esi, ecx
    *(bytes<0>*)<sym> = t488;

    // 0x14246dfd8: neg esi
    *(bytes<0>*)<sym> = t489;

    // 0x14246dfda: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t490;

    // 0x14246dfe5: cmp r9d, edi
    *(bytes<0>*)<sym> = t491;

    // 0x14246e004: movzx eax, bl
    *(bytes<0>*)<sym> = t492;
    *(bytes<0>*)<sym> = t493;

    // 0x14246e04b: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t494;
    *(uint8_t*)0x7fff001fedee = t495;
    *(uint8_t*)0x7fff001feded = t496;
    *(uint8_t*)0x7fff001fedec = t497;
    *(uint8_t*)0x7fff001fedeb = t498;
    *(uint8_t*)0x7fff001fedea = t499;
    *(uint8_t*)0x7fff001fede9 = t500;
    *(uint64_t*)0x7fff001fede8 = v6364;

    // 0x14246e080: mov qword ptr [rcx], rax
    *(uint8_t*)0x7fff001fee47 = t501;
    *(uint8_t*)0x7fff001fee46 = t502;
    *(uint8_t*)0x7fff001fee45 = t503;
    *(uint8_t*)0x7fff001fee44 = t504;
    *(uint8_t*)0x7fff001fee43 = t505;
    *(uint8_t*)0x7fff001fee42 = t506;
    *(uint8_t*)0x7fff001fee41 = t507;
    *(uint64_t*)0x7fff001fee40 = v6453;

    // 0x14246e083: mov qword ptr [rcx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t508;
    *(uint8_t*)0x7fff001fee4e = t509;
    *(uint8_t*)0x7fff001fee4d = t510;
    *(uint8_t*)0x7fff001fee4c = t511;
    *(uint8_t*)0x7fff001fee4b = t512;
    *(uint8_t*)0x7fff001fee4a = t513;
    *(uint8_t*)0x7fff001fee49 = t514;
    *(uint64_t*)0x7fff001fee48 = v6443;

    // 0x14246e0f0: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t515;
    *(uint8_t*)0x7fff001fedde = t516;
    *(uint8_t*)0x7fff001feddd = t517;
    *(uint8_t*)0x7fff001feddc = t518;
    *(uint8_t*)0x7fff001feddb = t519;
    *(uint8_t*)0x7fff001fedda = t520;
    *(uint8_t*)0x7fff001fedd9 = t521;
    *(uint64_t*)0x7fff001fedd8 = v6573;

    // 0x14246e125: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t522;
    *(uint8_t*)0x7fff001fee16 = t523;
    *(uint8_t*)0x7fff001fee15 = t524;
    *(uint8_t*)0x7fff001fee14 = t525;
    *(uint8_t*)0x7fff001fee13 = t429;
    *(uint8_t*)0x7fff001fee12 = t430;
    *(uint8_t*)0x7fff001fee11 = t431;
    *(uint64_t*)0x7fff001fee10 = v6624;

    // 0x14246e16f: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t526;
    *(uint8_t*)0x7fff001fee26 = t527;
    *(uint8_t*)0x7fff001fee25 = t528;
    *(uint8_t*)0x7fff001fee24 = t529;
    *(uint8_t*)0x7fff001fee23 = t530;
    *(uint8_t*)0x7fff001fee22 = t531;
    *(uint8_t*)0x7fff001fee21 = t532;
    *(uint64_t*)0x7fff001fee20 = v6712;

    // 0x14246e1b8: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t533;
    *(uint8_t*)0x7fff001fee76 = t534;
    *(uint8_t*)0x7fff001fee75 = t535;
    *(uint8_t*)0x7fff001fee74 = t536;
    *(uint8_t*)0x7fff001fee73 = t537;
    *(uint8_t*)0x7fff001fee72 = t538;
    *(uint8_t*)0x7fff001fee71 = t539;
    *(uint64_t*)0x7fff001fee70 = v6798;

    // 0x14246e1c0: mov qword ptr [r13 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t540;
    *(uint8_t*)0x7fff001feece = t541;
    *(uint8_t*)0x7fff001feecd = t542;
    *(uint8_t*)0x7fff001feecc = t543;
    *(uint8_t*)0x7fff001feecb = t544;
    *(uint8_t*)0x7fff001feeca = t545;
    *(uint8_t*)0x7fff001feec9 = t546;
    *(uint64_t*)0x7fff001feec8 = v6819;

    // 0x14246e1fc: mov qword ptr [r13 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t547;
    *(uint8_t*)0x7fff001fef36 = t548;
    *(uint8_t*)0x7fff001fef35 = t549;
    *(uint8_t*)0x7fff001fef34 = t550;
    *(uint8_t*)0x7fff001fef33 = t551;
    *(uint8_t*)0x7fff001fef32 = t552;
    *(uint8_t*)0x7fff001fef31 = t553;
    *(uint64_t*)0x7fff001fef30 = v6910;

    // 0x14246e269: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t554;
    *(uint8_t*)0x7fff001fefb6 = t555;
    *(uint8_t*)0x7fff001fefb5 = t556;
    *(uint8_t*)0x7fff001fefb4 = t557;
    *(uint8_t*)0x7fff001fefb3 = t558;
    *(uint8_t*)0x7fff001fefb2 = t559;
    *(uint8_t*)0x7fff001fefb1 = t560;
    *(uint64_t*)0x7fff001fefb0 = v7067;

    // 0x14246e2b6: mov qword ptr [r13 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t561;
    *(uint8_t*)0x7fff001fefde = t562;
    *(uint8_t*)0x7fff001fefdd = t563;
    *(uint8_t*)0x7fff001fefdc = t564;
    *(uint8_t*)0x7fff001fefdb = t565;
    *(uint8_t*)0x7fff001fefda = t566;
    *(uint8_t*)0x7fff001fefd9 = t567;
    *(uint64_t*)0x7fff001fefd8 = v7146;

    // 0x14246e2c7: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x4e;
    *(uint8_t*)0x7fff001fefe6 = 0x47;
    *(uint8_t*)0x7fff001fefe5 = 0xa4;
    *(uint8_t*)0x7fff001fefe4 = 0x49;
    *(uint8_t*)0x7fff001fefe3 = 0xe9;
    *(uint8_t*)0x7fff001fefe2 = 0x67;
    *(uint8_t*)0x7fff001fefe1 = 0x93;
    *(uint64_t*)0x7fff001fefe0 = v7165;

    // 0x14246e2e5: mov qword ptr [r13 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t568;
    *(uint8_t*)0x7fff001fefee = t569;
    *(uint8_t*)0x7fff001fefed = t570;
    *(uint8_t*)0x7fff001fefec = t571;
    *(uint8_t*)0x7fff001fefeb = t572;
    *(uint8_t*)0x7fff001fefea = t573;
    *(uint8_t*)0x7fff001fefe9 = t574;
    *(uint64_t*)0x7fff001fefe8 = v7188;

    // 0x14046a6d9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xa6;
    *(uint64_t*)0x7fff001fee38 = 0x14046a6de;

    // 0x14046a6e6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xa6;
    *(uint64_t*)0x7fff001feff8 = 0x14046a6ea;

    // 0x2101b73c49d537c: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t575;
    *(uint8_t*)0x2101b73c49d537c = t575;

    // 0x2101b73c49d537e: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t576;
    *(uint8_t*)0x2101b73c49d537c = t576;

    // 0x2101b73c49d5380: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t577;
    *(uint8_t*)0x2101b73c49d537c = t577;

    // 0x2101b73c49d5382: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t578;
    *(uint8_t*)0x2101b73c49d537c = t578;

    // 0x2101b73c49d5384: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t579;
    *(uint8_t*)0x2101b73c49d537c = t579;

    // 0x2101b73c49d5386: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t580;
    *(uint8_t*)0x2101b73c49d537c = t580;

    // 0x2101b73c49d5388: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t581;
    *(uint8_t*)0x2101b73c49d537c = t581;

    // 0x2101b73c49d538a: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t582;
    *(uint8_t*)0x2101b73c49d537c = t582;

    // 0x2101b73c49d538c: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t583;
    *(uint8_t*)0x2101b73c49d537c = t583;

    // 0x2101b73c49d538e: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t584;
    *(uint8_t*)0x2101b73c49d537c = t584;

    // 0x2101b73c49d5390: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t585;
    *(uint8_t*)0x2101b73c49d537c = t585;

    // 0x2101b73c49d5392: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t586;
    *(uint8_t*)0x2101b73c49d537c = t586;

    // 0x2101b73c49d5394: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t587;
    *(uint8_t*)0x2101b73c49d537c = t587;

    // 0x2101b73c49d5396: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t588;
    *(uint8_t*)0x2101b73c49d537c = t588;

    // 0x2101b73c49d5398: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t589;
    *(uint8_t*)0x2101b73c49d537c = t589;

    // 0x2101b73c49d539a: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t590;
    *(uint8_t*)0x2101b73c49d537c = t590;

    // 0x2101b73c49d539c: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t591;
    *(uint8_t*)0x2101b73c49d537c = t591;

    // 0x2101b73c49d539e: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t592;
    *(uint8_t*)0x2101b73c49d537c = t592;

    // 0x2101b73c49d53a0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t593;
    *(uint8_t*)0x2101b73c49d537c = t593;

    // 0x2101b73c49d53a2: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t594;
    *(uint8_t*)0x2101b73c49d537c = t594;

    // 0x2101b73c49d53a4: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t595;
    *(uint8_t*)0x2101b73c49d537c = t595;

    // 0x2101b73c49d53a6: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t596;
    *(uint8_t*)0x2101b73c49d537c = t596;

    // 0x2101b73c49d53a8: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t597;
    *(uint8_t*)0x2101b73c49d537c = t597;

    // 0x2101b73c49d53aa: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t598;
    *(uint8_t*)0x2101b73c49d537c = t598;

    // 0x2101b73c49d53ac: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t599;
    *(uint8_t*)0x2101b73c49d537c = t599;

    // 0x2101b73c49d53ae: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t600;
    *(uint8_t*)0x2101b73c49d537c = t600;

    // 0x2101b73c49d53b0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t601;
    *(uint8_t*)0x2101b73c49d537c = t601;

    // 0x2101b73c49d53b2: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t602;
    *(uint8_t*)0x2101b73c49d537c = t602;

    // 0x2101b73c49d53b4: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t603;
    *(uint8_t*)0x2101b73c49d537c = t603;

    // 0x2101b73c49d53b6: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t604;
    *(uint8_t*)0x2101b73c49d537c = t604;

    // 0x2101b73c49d53b8: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t605;
    *(uint8_t*)0x2101b73c49d537c = t605;

    // 0x2101b73c49d53ba: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t606;
    *(uint8_t*)0x2101b73c49d537c = t606;

    // 0x2101b73c49d53bc: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t607;
    *(uint8_t*)0x2101b73c49d537c = t607;

    // 0x2101b73c49d53be: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t608;
    *(uint8_t*)0x2101b73c49d537c = t608;

    // 0x2101b73c49d53c0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t609;
    *(uint8_t*)0x2101b73c49d537c = t609;

    // 0x2101b73c49d53c2: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t610;
    *(uint8_t*)0x2101b73c49d537c = t610;

    // 0x2101b73c49d53c4: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t611;
    *(uint8_t*)0x2101b73c49d537c = t611;

    // 0x2101b73c49d53c6: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t612;
    *(uint8_t*)0x2101b73c49d537c = t612;

    // 0x2101b73c49d53c8: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t613;
    *(uint8_t*)0x2101b73c49d537c = t613;

    // 0x2101b73c49d53ca: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t614;
    *(uint8_t*)0x2101b73c49d537c = t614;

    // 0x2101b73c49d53cc: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t615;
    *(uint8_t*)0x2101b73c49d537c = t615;

    // 0x2101b73c49d53ce: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t616;
    *(uint8_t*)0x2101b73c49d537c = t616;

    // 0x2101b73c49d53d0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t617;
    *(uint8_t*)0x2101b73c49d537c = t617;
```
