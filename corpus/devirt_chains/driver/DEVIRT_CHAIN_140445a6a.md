# Devirtualized pseudocode — chain driver_140445a6a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140445a6a` |
| seed | `0x469df067fadb38cf` |
| insns_emulated | `3554` |
| expected_insns | `901` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe019e6ad669d493a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 863 |
| raw mem_writes | 6203 |
| stmts after lifting | 1968 |
| constant-only writes before fold | 1001 |
| constant-only writes after fold  | 1001 |
| byte-stores coalesced | 94 |
| stmts killed by DCE | 469 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.36 |

## Final register state (meta.final_regs)

```
   rax = 0xe019e6ad669d34fc
   rcx = 0x150
   rdx = 0x600000000400
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe019e6ad669d493c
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
   t94 = (v5176 ^ v5174)
   t95 = (v5178 * v5174)
   t96 = (v5189 >> 0x3c)
   t97 = (v5198 >> 0x20)
   t98 = (v5200 >> (zext<64>(extract<7:0>(v5191)) & 0x3f))
   t99 = (v5207 ^ v5185)
  t100 = (v5214 * v5174)
  t101 = (v5221 ^ v4920)
  t102 = (v5225 - v4825)
  t103 = (v5248 + v5240)
  t104 = (v5262 ^ v5258)
  t105 = (v5264 * v5258)
  t106 = (v5275 >> 0x3c)
  t107 = (v5284 >> 0x20)
  t108 = (v5286 >> (zext<64>(extract<7:0>(v5277)) & 0x3f))
  t109 = (v5293 ^ v5271)
  t110 = (v5309 ^ v5307)
  t111 = (v5313 * v5307)
  t112 = (v5324 >> 0x3c)
  t113 = (v5333 >> 0x20)
  t114 = (v5335 >> (zext<64>(extract<7:0>(v5326)) & 0x3f))
  t115 = (v5300 * v5258)
  t116 = (v5342 ^ v5320)
  t117 = (v5353 * v5307)
  t118 = (v5349 ^ v5360)
  t119 = (v5373 ^ v5371)
  t120 = (v5375 * v5371)
  t121 = (v5386 >> 0x3c)
  t122 = (v5395 >> 0x20)
  t123 = (v5397 >> (zext<64>(extract<7:0>(v5388)) & 0x3f))
  t124 = (v5411 ^ v5364)
  t125 = (v5404 ^ v5382)
  t126 = (v5420 * v5371)
  t127 = (v5427 ^ v5360)
  t128 = (v5438 ^ v5431)
  t129 = (v5472 - v5464)
  t130 = (v5440 | v5413)
  t131 = concat(0x388af3, ((v5504 == 1) ? 0x1 : 0x0))
  t132 = (v5519 ^ v5515)
  t133 = (v5521 * v5515)
  t134 = (v5532 >> 0x3c)
  t135 = (v5541 >> 0x20)
  t136 = (v5543 >> (zext<64>(extract<7:0>(v5534)) & 0x3f))
  t137 = (v5550 ^ v5528)
  t138 = (v5557 * v5515)
  t139 = (v5564 ^ v5360)
  t140 = concat(0x0, ((v5590 == 1) ? 0x1 : 0x0))
  t141 = (v5598 ^ v5596)
  t142 = (v5602 * v5596)
  t143 = (v5613 >> 0x3c)
  t144 = (v5622 >> 0x20)
  t145 = (v5624 >> (zext<64>(extract<7:0>(v5615)) & 0x3f))
  t146 = (v5631 ^ v5609)
  t147 = (v5658 * v5596)
  t148 = (v5665 ^ v5360)
  t149 = (v5687 - v4825)
  t150 = (v5721 + v5713)
  t151 = (v5464 + v4516)
  t152 = (v5747 + v5739)
  t153 = (v5789 - v5791)
  t154 = (v5782 + v5793)
  t155 = (v5809 + v5801)
  t156 = (v5821 + v5793)
  t157 = (v5836 | v4466)
  t158 = (v5811 * v5838)
  t159 = (v5828 - v5856)
  t160 = (v5868 + v5860)
  t161 = (v5878 + v5856)
  t162 = -(v5903)
  t163 = zext<?>(v5946)
  t164 = zext<?>(v5949)
  t165 = zext<?>(v5957)
  t166 = zext<?>(v5968)
  t167 = zext<?>(v5973)
  t168 = zext<?>(v5981)
  t169 = zext<?>(v5990)
  t170 = zext<?>(v5993)
  t171 = zext<?>(v6002)
  t172 = (v6010 >> 0x1d)
  t173 = (v6019 >> 0x1c)
  t174 = zext<?>(v6028)
  t175 = concat(0x0, ((v6045 == 1) ? 0x1 : 0x0))
  t176 = concat(0x0, (((~(v6062) & ~(v6066)) == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v6070)
  t178 = zext<?>(v6081)
  t179 = zext<?>(v6086)
  t180 = zext<?>(v6094)
  t181 = zext<?>(v6103)
  t182 = zext<?>(v6112)
  t183 = (v6104 << 0x1d)
  t184 = (v6003 | v6120)
  t185 = (v6134 >> 0x3a)
  t186 = (v6143 >> 0x39)
  t187 = concat(extract<63:8>(v6145), (extract<7:0>(v6145) & 0x23))
  t188 = concat(extract<63:8>(v6071), ((v6164 == 1) ? 0x1 : 0x0))
  t189 = concat(0x0, (((v6045 == 1) ? 0x1 : 0x0) & ((v6164 == 1) ? 0x1 : 0x0)))
  t190 = concat(extract<63:8>(v6071), ((v6177 == 1) ? 0x1 : 0x0))
  t191 = concat(extract<63:8>(v6071), (((v6177 == 1) ? 0x1 : 0x0) | (((v6045 == 1) ? 0x1 : 0x0) & ((v6164 == 1) ? 0x1 : 0x0))))
  t192 = zext<?>(v6192)
  t193 = zext<?>(v6201)
  t194 = concat(0x0, ((v6215 == 1) ? 0x1 : 0x0))
  t195 = concat(0x0, ((((~(v6062) & ~(v6066)) == 1) ? 0x1 : 0x0) & ((v6215 == 1) ? 0x1 : 0x0)))
  t196 = concat(0x0, (((~(v6228) & ~(v6232)) == 1) ? 0x1 : 0x0))
  t197 = concat(0x0, ((((~(v6228) & ~(v6232)) == 1) ? 0x1 : 0x0) | ((((~(v6062) & ~(v6066)) == 1) ? 0x1 : 0x0) & ((v6215 == 1) ? 0x1 : 0x0))))
  t198 = concat(0x0, (((((~(v6228) & ~(v6232)) == 1) ? 0x1 : 0x0) | ((((~(v6062) & ~(v6066)) == 1) ? 0x1 : 0x0) & ((v6215 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6145) & 0x23)))
  t199 = concat(extract<63:8>(v6071), ((((v6177 == 1) ? 0x1 : 0x0) | (((v6045 == 1) ? 0x1 : 0x0) & ((v6164 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6136)))
  t200 = (v6259 & v6127)
  t201 = concat(extract<63:8>(v6071), (((((v6177 == 1) ? 0x1 : 0x0) | (((v6045 == 1) ? 0x1 : 0x0) & ((v6164 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6136)) - (((((~(v6228) & ~(v6232)) == 1) ? 0x1 : 0x0) | ((((~(v6062) & ~(v6066)) == 1) ? 0x1 : 0x0) & ((v6215 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6145) & 0x23))))
  t202 = concat(extract<63:8>(v6071), ((((((v6177 == 1) ? 0x1 : 0x0) | (((v6045 == 1) ? 0x1 : 0x0) & ((v6164 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6136)) - (((((~(v6228) & ~(v6232)) == 1) ? 0x1 : 0x0) | ((((~(v6062) & ~(v6066)) == 1) ? 0x1 : 0x0) & ((v6215 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6145) & 0x23))) + 0x31))
  t203 = zext<?>(v6285)
  t204 = (v6286 << 0x3a)
  t205 = (v6261 | v6288)
  t206 = (v6349 - v6295)
  t207 = (v6359 + v6295)
  t208 = (v6295 - v5880)
  t209 = (v6478 * v6480)
  t210 = (v6510 * v6480)
  t211 = (v6306 + v6512)
  t212 = (v6528 + v6516)
  t213 = (v6480 * v6494)
  t214 = (v6542 * v6558)
  t215 = (v6502 + v6560)
  t216 = (v6550 - v6560)
  t217 = (v6645 * v6558)
  t218 = (v6665 - v6657)
  t219 = -(v6683)
  t220 = (v6739 * v6747)
  t221 = (v6729 - v6749)
  t222 = (v6761 + v6753)
  t223 = (v6315 - v6675)
  t224 = (v6857 + v6849)
  t225 = (v6958 * v5838)
  t226 = (v6932 - v6970)
  t227 = (v7002 - v6966)
  t228 = (v7089 * v6747)
  t229 = (v7101 - v7097)
  t230 = (v7111 + v7103)
  t231 = (v7097 + v7087)
  t232 = (v7129 + v7121)
  t233 = (v7179 + v4775)
  t234 = (v7208 + v7214)
  t235 = (v7242 + v7234)
  t236 = (v7264 + v6749)
  t237 = (v7304 + v7296)
  t238 = (v7306 + v5761)
  t239 = extract<63:56>(v2048)
  t240 = extract<55:48>(v2048)
  t241 = extract<47:40>(v2048)
  t242 = extract<39:32>(v2048)
  t243 = extract<31:24>(v2048)
  t244 = extract<23:16>(v2048)
  t245 = extract<15:8>(v2048)
  t246 = extract<63:56>(v2050)
  t247 = extract<55:48>(v2050)
  t248 = extract<47:40>(v2050)
  t249 = extract<39:32>(v2050)
  t250 = extract<31:24>(v2050)
  t251 = extract<23:16>(v2050)
  t252 = extract<15:8>(v2050)
  t253 = extract<63:56>(v2054)
  t254 = extract<55:48>(v2054)
  t255 = extract<47:40>(v2054)
  t256 = extract<39:32>(v2054)
  t257 = extract<31:24>(v2054)
  t258 = extract<23:16>(v2054)
  t259 = extract<15:8>(v2054)
  t260 = extract<63:56>(v2058)
  t261 = extract<55:48>(v2058)
  t262 = extract<47:40>(v2058)
  t263 = extract<39:32>(v2058)
  t264 = extract<31:24>(v2058)
  t265 = extract<23:16>(v2058)
  t266 = extract<15:8>(v2058)
  t267 = extract<63:56>(v2056)
  t268 = extract<55:48>(v2056)
  t269 = extract<47:40>(v2056)
  t270 = extract<39:32>(v2056)
  t271 = extract<31:24>(v2056)
  t272 = extract<23:16>(v2056)
  t273 = extract<15:8>(v2056)
  t274 = extract<63:56>(v2051)
  t275 = extract<55:48>(v2051)
  t276 = extract<47:40>(v2051)
  t277 = extract<39:32>(v2051)
  t278 = extract<31:24>(v2051)
  t279 = extract<23:16>(v2051)
  t280 = extract<15:8>(v2051)
  t281 = extract<63:56>(v2053)
  t282 = extract<55:48>(v2053)
  t283 = extract<47:40>(v2053)
  t284 = extract<39:32>(v2053)
  t285 = extract<31:24>(v2053)
  t286 = extract<23:16>(v2053)
  t287 = extract<15:8>(v2053)
  t288 = extract<63:56>(v2055)
  t289 = extract<55:48>(v2055)
  t290 = extract<47:40>(v2055)
  t291 = extract<39:32>(v2055)
  t292 = extract<31:24>(v2055)
  t293 = extract<23:16>(v2055)
  t294 = extract<15:8>(v2055)
  t295 = extract<63:56>(v2057)
  t296 = extract<55:48>(v2057)
  t297 = extract<47:40>(v2057)
  t298 = extract<39:32>(v2057)
  t299 = extract<31:24>(v2057)
  t300 = extract<23:16>(v2057)
  t301 = extract<15:8>(v2057)
  t302 = extract<63:56>(v2403)
  t303 = extract<55:48>(v2403)
  t304 = extract<47:40>(v2403)
  t305 = extract<39:32>(v2403)
  t306 = extract<31:24>(v2403)
  t307 = extract<23:16>(v2403)
  t308 = extract<15:8>(v2403)
  t309 = extract<63:56>(v2059)
  t310 = extract<55:48>(v2059)
  t311 = extract<47:40>(v2059)
  t312 = extract<39:32>(v2059)
  t313 = extract<31:24>(v2059)
  t314 = extract<23:16>(v2059)
  t315 = extract<15:8>(v2059)
  t316 = extract<63:56>(v2049)
  t317 = extract<55:48>(v2049)
  t318 = extract<47:40>(v2049)
  t319 = extract<39:32>(v2049)
  t320 = extract<31:24>(v2049)
  t321 = extract<23:16>(v2049)
  t322 = extract<15:8>(v2049)
  t323 = extract<63:56>(v2796)
  t324 = extract<55:48>(v2796)
  t325 = extract<47:40>(v2796)
  t326 = extract<39:32>(v2796)
  t327 = extract<31:24>(v2796)
  t328 = extract<23:16>(v2796)
  t329 = extract<15:8>(v2796)
  t330 = extract<63:56>(v2873)
  t331 = extract<55:48>(v2873)
  t332 = extract<47:40>(v2873)
  t333 = extract<39:32>(v2873)
  t334 = extract<31:24>(v2873)
  t335 = extract<23:16>(v2873)
  t336 = extract<15:8>(v2873)
  t337 = extract<63:56>(v4529)
  t338 = extract<55:48>(v4529)
  t339 = extract<47:40>(v4529)
  t340 = extract<39:32>(v4529)
  t341 = extract<31:24>(v4529)
  t342 = extract<23:16>(v4529)
  t343 = extract<15:8>(v4529)
  t344 = extract<63:56>(v4542)
  t345 = extract<55:48>(v4542)
  t346 = extract<47:40>(v4542)
  t347 = extract<39:32>(v4542)
  t348 = extract<31:24>(v4542)
  t349 = extract<23:16>(v4542)
  t350 = extract<15:8>(v4542)
  t351 = extract<63:56>(v4557)
  t352 = extract<55:48>(v4557)
  t353 = extract<47:40>(v4557)
  t354 = extract<39:32>(v4557)
  t355 = extract<31:24>(v4557)
  t356 = extract<23:16>(v4557)
  t357 = extract<15:8>(v4557)
  t358 = extract<63:56>(v4570)
  t359 = extract<55:48>(v4570)
  t360 = extract<47:40>(v4570)
  t361 = extract<39:32>(v4570)
  t362 = extract<31:24>(v4570)
  t363 = extract<23:16>(v4570)
  t364 = extract<15:8>(v4570)
  t365 = (v4675 - v4682)
  t366 = (0x1 & ((v4503 == 1) ? 0x1 : 0x0))
  t367 = zext<?>(v4741)
  t368 = (extract<31:0>(v4701) & v4742)
  t369 = extract<63:56>(v4746)
  t370 = extract<55:48>(v4746)
  t371 = extract<47:40>(v4746)
  t372 = extract<39:32>(v4746)
  t373 = extract<31:24>(v4745)
  t374 = extract<23:16>(v4745)
  t375 = extract<15:8>(v4745)
  t376 = extract<63:56>(v4775)
  t377 = extract<55:48>(v4775)
  t378 = extract<47:40>(v4775)
  t379 = extract<39:32>(v4775)
  t380 = extract<31:24>(v4775)
  t381 = extract<23:16>(v4775)
  t382 = extract<15:8>(v4775)
  t383 = extract<63:56>(v4555)
  t384 = extract<55:48>(v4555)
  t385 = extract<47:40>(v4555)
  t386 = extract<39:32>(v4555)
  t387 = extract<31:24>(v4555)
  t388 = extract<23:16>(v4555)
  t389 = extract<15:8>(v4555)
  t390 = (v5568 - v5575)
  t391 = extract<63:56>(v5669)
  t392 = extract<55:48>(v5669)
  t393 = extract<47:40>(v5669)
  t394 = extract<39:32>(v5669)
  t395 = extract<31:24>(v5669)
  t396 = extract<23:16>(v5669)
  t397 = extract<15:8>(v5669)
  t398 = extract<63:56>(v5761)
  t399 = extract<55:48>(v5761)
  t400 = extract<47:40>(v5761)
  t401 = extract<39:32>(v5761)
  t402 = extract<31:24>(v5761)
  t403 = extract<23:16>(v5761)
  t404 = extract<15:8>(v5761)
  t405 = extract<63:56>(v5838)
  t406 = extract<55:48>(v5838)
  t407 = extract<47:40>(v5838)
  t408 = extract<39:32>(v5838)
  t409 = extract<31:24>(v5838)
  t410 = extract<23:16>(v5838)
  t411 = extract<15:8>(v5838)
  t412 = extract<63:56>(v5880)
  t413 = extract<55:48>(v5880)
  t414 = extract<47:40>(v5880)
  t415 = extract<39:32>(v5880)
  t416 = extract<31:24>(v5880)
  t417 = extract<23:16>(v5880)
  t418 = extract<15:8>(v5880)
  t419 = extract<31:0>(v5600)
  t420 = (v5946 & 0x567e193)
  t421 = (v5949 + v5949)
  t422 = extract<31:0>((v5600 + v5966))
  t423 = (v5968 & 0x1fffffff)
  t424 = -(v5957)
  t425 = extract<31:0>((v5600 + v5982))
  t426 = (v5990 + 0x1567e193)
  t427 = (v5993 & 0x1fffffff)
  t428 = (extract<31:0>(v6021) & 0xe08521f)
  t429 = (v5973 - 0x1567e193)
  t430 = (v6002 - v5973)
  t431 = (extract<31:0>(v6012) + extract<31:0>(v6051))
  t432 = extract<31:0>((v6071 + v6079))
  t433 = (v6081 & 0x1fffffff)
  t434 = (v6081 - v6028)
  t435 = (v6094 - extract<31:0>(v6068))
  t436 = (0x1fffffff & v6103)
  t437 = (v6070 & 0x1fffffff)
  t438 = (v6086 - 0x1704290f)
  t439 = (v6028 + extract<31:0>(v6068))
  t440 = -(v6192)
  t441 = (v6201 & 0x1fffffff)
  t442 = (v6112 - v6086)
  t443 = ((((((v6177 == 1) ? 0x1 : 0x0) | (((v6045 == 1) ? 0x1 : 0x0) & ((v6164 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6136)) - (((((~(v6228) & ~(v6232)) == 1) ? 0x1 : 0x0) | ((((~(v6062) & ~(v6066)) == 1) ? 0x1 : 0x0) & ((v6215 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6145) & 0x23))) + 0x31)
  t444 = zext<?>(v6284)
  t445 = extract<63:56>(v6363)
  t446 = extract<55:48>(v6363)
  t447 = extract<47:40>(v6363)
  t448 = extract<39:32>(v6363)
  t449 = extract<31:24>(v6363)
  t450 = extract<23:16>(v6363)
  t451 = extract<15:8>(v6363)
  t452 = extract<63:56>(v6452)
  t453 = extract<55:48>(v6452)
  t454 = extract<47:40>(v6452)
  t455 = extract<39:32>(v6452)
  t456 = extract<31:24>(v6452)
  t457 = extract<23:16>(v6452)
  t458 = extract<15:8>(v6452)
  t459 = extract<63:56>(v6442)
  t460 = extract<55:48>(v6442)
  t461 = extract<47:40>(v6442)
  t462 = extract<39:32>(v6442)
  t463 = extract<31:24>(v6442)
  t464 = extract<23:16>(v6442)
  t465 = extract<15:8>(v6442)
  t466 = extract<63:56>(v6572)
  t467 = extract<55:48>(v6572)
  t468 = extract<47:40>(v6572)
  t469 = extract<39:32>(v6572)
  t470 = extract<31:24>(v6572)
  t471 = extract<23:16>(v6572)
  t472 = extract<15:8>(v6572)
  t473 = extract<63:56>(v6797)
  t474 = extract<55:48>(v6797)
  t475 = extract<47:40>(v6797)
  t476 = extract<39:32>(v6797)
  t477 = extract<31:24>(v6797)
  t478 = extract<23:16>(v6797)
  t479 = extract<15:8>(v6797)
  t480 = extract<63:56>(v6818)
  t481 = extract<55:48>(v6818)
  t482 = extract<47:40>(v6818)
  t483 = extract<39:32>(v6818)
  t484 = extract<31:24>(v6818)
  t485 = extract<23:16>(v6818)
  t486 = extract<15:8>(v6818)
  t487 = extract<63:56>(v6909)
  t488 = extract<55:48>(v6909)
  t489 = extract<47:40>(v6909)
  t490 = extract<39:32>(v6909)
  t491 = extract<31:24>(v6909)
  t492 = extract<23:16>(v6909)
  t493 = extract<15:8>(v6909)
  t494 = extract<63:56>(v7066)
  t495 = extract<55:48>(v7066)
  t496 = extract<47:40>(v7066)
  t497 = extract<39:32>(v7066)
  t498 = extract<31:24>(v7066)
  t499 = extract<23:16>(v7066)
  t500 = extract<15:8>(v7066)
  t501 = extract<63:56>(v7145)
  t502 = extract<55:48>(v7145)
  t503 = extract<47:40>(v7145)
  t504 = extract<39:32>(v7145)
  t505 = extract<31:24>(v7145)
  t506 = extract<23:16>(v7145)
  t507 = extract<15:8>(v7145)
  t508 = extract<63:56>(v7187)
  t509 = extract<55:48>(v7187)
  t510 = extract<47:40>(v7187)
  t511 = extract<39:32>(v7187)
  t512 = extract<31:24>(v7187)
  t513 = extract<23:16>(v7187)
  t514 = extract<15:8>(v7187)
  t515 = extract<7:0>(v7382)
  t516 = (0x2 * extract<7:0>(v7382))
  t517 = (0x3 * extract<7:0>(v7382))
  t518 = (0x4 * extract<7:0>(v7382))
  t519 = (0x5 * extract<7:0>(v7382))
  t520 = (0x6 * extract<7:0>(v7382))
  t521 = (0x7 * extract<7:0>(v7382))
  t522 = (0x8 * extract<7:0>(v7382))
  t523 = (0x9 * extract<7:0>(v7382))
  t524 = (0xa * extract<7:0>(v7382))
  t525 = (0xb * extract<7:0>(v7382))
  t526 = (0xc * extract<7:0>(v7382))
  t527 = (0xd * extract<7:0>(v7382))
  t528 = (0xe * extract<7:0>(v7382))
  t529 = (0xf * extract<7:0>(v7382))
  t530 = (0x10 * extract<7:0>(v7382))
  t531 = (0x11 * extract<7:0>(v7382))
  t532 = (0x12 * extract<7:0>(v7382))
  t533 = (0x13 * extract<7:0>(v7382))
  t534 = (0x14 * extract<7:0>(v7382))
  t535 = (0x15 * extract<7:0>(v7382))
  t536 = (0x16 * extract<7:0>(v7382))
  t537 = (0x17 * extract<7:0>(v7382))
  t538 = (0x18 * extract<7:0>(v7382))
  t539 = (0x19 * extract<7:0>(v7382))
  t540 = (0x1a * extract<7:0>(v7382))
  t541 = (0x1b * extract<7:0>(v7382))
  t542 = (0x1c * extract<7:0>(v7382))
  t543 = (0x1d * extract<7:0>(v7382))
  t544 = (0x1e * extract<7:0>(v7382))
  t545 = (0x1f * extract<7:0>(v7382))
  t546 = (0x20 * extract<7:0>(v7382))
  t547 = (0x21 * extract<7:0>(v7382))
  t548 = (0x22 * extract<7:0>(v7382))
  t549 = (0x23 * extract<7:0>(v7382))
  t550 = (0x24 * extract<7:0>(v7382))
  t551 = (0x25 * extract<7:0>(v7382))
  t552 = (0x26 * extract<7:0>(v7382))
  t553 = (0x27 * extract<7:0>(v7382))
  t554 = (0x28 * extract<7:0>(v7382))
  t555 = (0x29 * extract<7:0>(v7382))
  t556 = (0x2a * extract<7:0>(v7382))
  t557 = (0x2b * extract<7:0>(v7382))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140ff5b12: mov rax, qword ptr [r12]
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

    // 0x14246d61f: add r9, rsi
    r9 = v2939;

    // 0x14246d65e: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14246d669: sub rdx, rsi
    rdx = v3105;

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

    // 0x14246d863: mov r14, qword ptr [rbp - 0x50]
    r14 = v2809;

    // 0x14246d86a: mov r10, rbx
    r10 = v2792;

    // 0x14246d86d: mov rax, qword ptr [rbx + 0xc0]
    rax = v2390;

    // 0x14246d881: sub rdx, rcx
    rdx = v3851;

    // 0x14246d891: add rcx, rsi
    rcx = v3792;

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

    // 0x14246dcbf: or rcx, rdi
    rcx = t92;

    // 0x14246dcc7: sete cl
    rcx = t93;

    // 0x14246dccc: mov r14, rcx
    r14 = v5154;

    // 0x14246dcdd: mov rdi, r12
    rdi = v4555;

    // 0x14246dce0: xor rdi, rsi
    rdi = t94;

    // 0x14246dce3: imul rdi, rsi
    rdi = t95;

    // 0x14246dce7: mov rcx, rdi
    rcx = v5185;

    // 0x14246dcea: shr rcx, 0x3c
    rcx = t96;

    // 0x14246dcee: mov r9, rdi
    r9 = v5185;

    // 0x14246dcf1: shr r9, 0x20
    r9 = t97;

    // 0x14246dcf5: shr r9, cl
    r9 = t98;

    // 0x14246dcf8: xor r9, rdi
    r9 = t99;

    // 0x14246dcfb: imul r9, rsi
    r9 = t100;

    // 0x14246dcff: xor r9, rdx
    r9 = t101;

    // 0x14246dd02: sub r9, rax
    r9 = t102;

    // 0x14246dd05: sub r9, r8
    r9 = v5232;

    // 0x14246dd12: add rdi, r9
    rdi = t103;

    // 0x14246dd1f: mov r10, qword ptr [rbp - 0x48]
    r10 = v4557;

    // 0x14246dd23: mov rdx, r10
    rdx = v5260;

    // 0x14246dd26: xor rdx, r9
    rdx = t104;

    // 0x14246dd29: imul rdx, r9
    rdx = t105;

    // 0x14246dd2d: mov rcx, rdx
    rcx = v5271;

    // 0x14246dd30: shr rcx, 0x3c
    rcx = t106;

    // 0x14246dd34: mov rsi, rdx
    rsi = v5271;

    // 0x14246dd37: shr rsi, 0x20
    rsi = t107;

    // 0x14246dd3b: shr rsi, cl
    rsi = t108;

    // 0x14246dd3e: xor rsi, rdx
    rsi = t109;

    // 0x14246dd4b: mov rbx, r10
    rbx = v5260;

    // 0x14246dd4e: mov r12, r10
    r12 = v5260;

    // 0x14246dd51: xor rbx, r11
    rbx = t110;

    // 0x14246dd54: imul rbx, r11
    rbx = t111;

    // 0x14246dd58: mov rcx, rbx
    rcx = v5320;

    // 0x14246dd5b: shr rcx, 0x3c
    rcx = t112;

    // 0x14246dd5f: mov rdx, rbx
    rdx = v5320;

    // 0x14246dd62: shr rdx, 0x20
    rdx = t113;

    // 0x14246dd66: shr rdx, cl
    rdx = t114;

    // 0x14246dd69: imul rsi, r9
    rsi = t115;

    // 0x14246dd6d: xor rdx, rbx
    rdx = t116;

    // 0x14246dd70: imul rdx, r11
    rdx = t117;

    // 0x14246dd74: xor rsi, rdx
    rsi = t118;

    // 0x14246dd81: mov r11, r10
    r11 = v5260;

    // 0x14246dd84: xor r11, r9
    r11 = t119;

    // 0x14246dd87: imul r11, r9
    r11 = t120;

    // 0x14246dd8b: mov rcx, r11
    rcx = v5382;

    // 0x14246dd8e: shr rcx, 0x3c
    rcx = t121;

    // 0x14246dd92: mov rbx, r11
    rbx = v5382;

    // 0x14246dd95: shr rbx, 0x20
    rbx = t122;

    // 0x14246dd99: shr rbx, cl
    rbx = t123;

    // 0x14246dda6: xor rcx, rsi
    rcx = t124;

    // 0x14246dda9: xor rbx, r11
    rbx = t125;

    // 0x14246ddac: imul rbx, r9
    rbx = t126;

    // 0x14246ddb0: xor rbx, rdx
    rbx = t127;

    // 0x14246ddbd: xor r9, rbx
    r9 = t128;

    // 0x14246ddc7: mov r10, qword ptr [rbp - 0x18]
    r10 = v3073;

    // 0x14246ddd2: add rsi, rax
    rsi = v4825;

    // 0x14246dddf: sub r15, rsi
    r15 = t129;

    // 0x14246ddee: or r9, rcx
    r9 = t130;

    // 0x14246ddf1: sete bl
    rbx = t131;

    // 0x14246de01: mov r10, r12
    r10 = v5311;

    // 0x14246de04: mov r14, r12
    r14 = v5311;

    // 0x14246de07: xor r14, r9
    r14 = t132;

    // 0x14246de0a: imul r14, r9
    r14 = t133;

    // 0x14246de0e: mov rcx, r14
    rcx = v5528;

    // 0x14246de11: shr rcx, 0x3c
    rcx = t134;

    // 0x14246de15: mov r12, r14
    r12 = v5528;

    // 0x14246de18: shr r12, 0x20
    r12 = t135;

    // 0x14246de1c: shr r12, cl
    r12 = t136;

    // 0x14246de1f: xor r12, r14
    r12 = t137;

    // 0x14246de22: imul r12, r9
    r12 = t138;

    // 0x14246de26: xor r12, rdx
    r12 = t139;

    // 0x14246de39: sete r9b
    r9 = t140;

    // 0x14246de3d: mov r11, r9
    r11 = v5592;

    // 0x14246de4a: mov r14, r10
    r14 = v5517;

    // 0x14246de4d: mov r12, r10
    r12 = v5517;

    // 0x14246de50: xor r14, r9
    r14 = t141;

    // 0x14246de53: imul r14, r9
    r14 = t142;

    // 0x14246de57: mov rcx, r14
    rcx = v5609;

    // 0x14246de5a: shr rcx, 0x3c
    rcx = t143;

    // 0x14246de5e: mov r10, r14
    r10 = v5609;

    // 0x14246de61: shr r10, 0x20
    r10 = t144;

    // 0x14246de65: shr r10, cl
    r10 = t145;

    // 0x14246de72: xor r10, r14
    r10 = t146;

    // 0x14246de75: imul r10, r9
    r10 = t147;

    // 0x14246de79: xor r10, rdx
    r10 = t148;

    // 0x14246de83: mov rcx, r10
    rcx = v5669;

    // 0x14246de86: sub rcx, rax
    rcx = t149;

    // 0x14246de89: sub rcx, r8
    rcx = v5689;

    // 0x14246de8c: sub rcx, rdi
    rcx = v5697;

    // 0x14246de8f: sub rcx, r15
    rcx = v5705;

    // 0x14246de9c: add rax, rcx
    rax = t150;

    // 0x14246de9f: add rsi, qword ptr [rbp - 0x80]
    rsi = t151;

    // 0x14246dea3: add rsi, r15
    rsi = v5731;

    // 0x14246deb0: add rcx, rsi
    rcx = t152;

    // 0x14246deb7: add rcx, rax
    rcx = v5749;

    // 0x14246decb: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2796;

    // 0x14246decf: mov r11, qword ptr [rbp - 0x20]
    r11 = v4529;

    // 0x14246ded3: sub rcx, r11
    rcx = t153;

    // 0x14246ded6: add rax, rcx
    rax = t154;

    // 0x14246dee3: add r8, rax
    r8 = t155;

    // 0x14246def3: add rax, rcx
    rax = t156;

    // 0x14246def6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4746;

    // 0x14246defa: or rcx, qword ptr [rbp - 0x78]
    rcx = t157;

    // 0x14246df02: imul r8, rcx
    r8 = t158;

    // 0x14246df06: sub rax, r8
    rax = t159;

    // 0x14246df13: add r14, rax
    r14 = t160;

    // 0x14246df16: mov rax, r11
    rax = v5791;

    // 0x14246df19: add rax, r8
    rax = t161;

    // 0x14246df25: add r8, r14
    r8 = v5856;

    // 0x14246df28: neg r8
    r8 = t162;

    // 0x14246df2b: mov rcx, r8
    rcx = v5911;

    // 0x14246df3a: lea r11, [rax + r14]
    r11 = v5880;

    // 0x14246df3e: add r11, rcx
    r11 = v5936;

    // 0x14246df41: mov eax, r12d
    rax = t163;

    // 0x14246df44: and eax, 0x567e193
    rax = t164;

    // 0x14246df49: add eax, eax
    rax = t165;

    // 0x14246df50: lea r15d, [r12 + rcx]
    r15 = t166;

    // 0x14246df5a: and r15d, r9d
    r15 = t167;

    // 0x14246df5d: neg eax
    rax = t168;

    // 0x14246df5f: lea r10d, [r12 + rax]
    r10 = t169;

    // 0x14246df63: add r10d, 0x1567e193
    r10 = t170;

    // 0x14246df6a: and r10d, r9d
    r10 = t171;

    // 0x14246df6d: mov rbx, r12
    rbx = v5600;

    // 0x14246df70: shr rbx, 0x1d
    rbx = t172;

    // 0x14246df74: mov rsi, r12
    rsi = v5600;

    // 0x14246df77: shr rsi, 0x1c
    rsi = t173;

    // 0x14246df7b: and esi, 0xe08521f
    rsi = t174;

    // 0x14246df86: setb dl
    rdx = t175;

    // 0x14246df8e: seta cl
    rcx = t176;

    // 0x14246df91: add ebx, edx
    rbx = t177;

    // 0x14246df99: lea r13d, [rbx + r15]
    r13 = t178;

    // 0x14246df9d: mov edi, r13d
    rdi = t178;

    // 0x14246dfa0: and edi, r9d
    rdi = t179;

    // 0x14246dfa3: sub r13d, esi
    r13 = t180;

    // 0x14246dfa6: sub r13d, ecx
    r13 = t181;

    // 0x14246dfa9: and r9d, r13d
    r9 = t182;

    // 0x14246dfac: shl r13, 0x1d
    r13 = t183;

    // 0x14246dfb0: or r10, r13
    r10 = t184;

    // 0x14246dfb3: mov r13, r12
    r13 = v5600;

    // 0x14246dfb6: shr r13, 0x3a
    r13 = t185;

    // 0x14246dfba: mov rax, r12
    rax = v5600;

    // 0x14246dfbd: shr rax, 0x39
    rax = t186;

    // 0x14246dfc1: and al, 0x23
    rax = t187;

    // 0x14246dfc9: sete bl
    rbx = t188;

    // 0x14246dfcc: and dl, bl
    rdx = t189;

    // 0x14246dfd1: setb bl
    rbx = t190;

    // 0x14246dfd4: or bl, dl
    rbx = t191;

    // 0x14246dfd6: add esi, ecx
    rsi = t192;

    // 0x14246dfd8: neg esi
    rsi = t193;

    // 0x14246dfe0: sete dl
    rdx = t194;

    // 0x14246dfe3: and cl, dl
    rcx = t195;

    // 0x14246dfe8: seta dl
    rdx = t196;

    // 0x14246dfeb: or dl, cl
    rdx = t197;

    // 0x14246dfed: add dl, al
    rdx = t198;

    // 0x14246dfef: add bl, r13b
    rbx = t199;

    // 0x14246dffc: and rcx, r10
    rcx = t200;

    // 0x14246dfff: sub bl, dl
    rbx = t201;

    // 0x14246e001: add bl, 0x31
    rbx = t202;

    // 0x14246e004: movzx eax, bl
    rax = t203;

    // 0x14246e007: shl rax, 0x3a
    rax = t204;

    // 0x14246e00b: or rcx, rax
    rcx = t205;

    // 0x14246e018: mov rax, qword ptr [rbp - 0x50]
    rax = v2809;

    // 0x14246e037: mov r9, qword ptr [rbp - 0x60]
    r9 = v5640;

    // 0x14246e03b: or rax, r9
    rax = v6333;

    // 0x14246e03e: mov rdi, r12
    rdi = v5600;

    // 0x14246e041: sub rdi, rcx
    rdi = t206;

    // 0x14246e044: imul rdi, rax
    rdi = v6351;

    // 0x14246e048: add rdi, rcx
    rdi = t207;

    // 0x14246e04f: sub rcx, qword ptr [rbp - 0x20]
    rcx = t208;

    // 0x14246e053: sub rcx, r14
    rcx = v6382;

    // 0x14246e056: mov rax, qword ptr [rbp - 0x88]
    rax = v5921;

    // 0x14246e05d: sub rcx, rax
    rcx = v6390;

    // 0x14246e060: sub r8, rax
    r8 = v5911;

    // 0x14246e063: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5482;

    // 0x14246e06b: add r11, rcx
    r11 = v5938;

    // 0x14246e06e: sub r8, rcx
    r8 = v6408;

    // 0x14246e075: add r8, r11
    r8 = v6422;

    // 0x14246e078: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3828;

    // 0x14246e07c: mov rax, qword ptr [rbp - 0x18]
    rax = v5761;

    // 0x14246e095: mov rax, qword ptr [rbp - 0x58]
    rax = v4542;

    // 0x14246e099: imul rdi, rax
    rdi = t209;

    // 0x14246e09d: mov r10, qword ptr [rbp - 0x70]
    r10 = v4255;

    // 0x14246e0a1: mov r8, r10
    r8 = v6486;

    // 0x14246e0b2: mov r13, r8
    r13 = v6490;

    // 0x14246e0b9: add r13, rdi
    r13 = v6482;

    // 0x14246e0c0: imul rdi, rax
    rdi = t210;

    // 0x14246e0c4: add rsi, rdi
    rsi = t211;

    // 0x14246e0d5: add rcx, rsi
    rcx = t212;

    // 0x14246e0d8: imul rax, r9
    rax = t213;

    // 0x14246e0dc: add rcx, r8
    rcx = v6530;

    // 0x14246e0df: add rax, r8
    rax = v6538;

    // 0x14246e0e2: mov r9, qword ptr [rbp - 0x28]
    r9 = v5838;

    // 0x14246e0e6: imul rcx, r9
    rcx = t214;

    // 0x14246e0ea: add r13, rcx
    r13 = t215;

    // 0x14246e0ed: sub rax, rcx
    rax = t216;

    // 0x14246e113: add r12, rcx
    r12 = v6605;

    // 0x14246e116: imul r12, qword ptr [rbp - 0x78]
    r12 = v6607;

    // 0x14246e11b: mov r11, qword ptr [rbp - 0x10]
    r11 = v5154;

    // 0x14246e11f: mov rax, r11
    rax = v6619;

    // 0x14246e122: or rax, rbx
    rax = v6416;

    // 0x14246e129: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3103;

    // 0x14246e130: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3369;

    // 0x14246e137: sub r8, rdi
    r8 = v6643;

    // 0x14246e13a: imul r8, r9
    r8 = t217;

    // 0x14246e13e: add rdi, r8
    rdi = v6653;

    // 0x14246e141: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3772;

    // 0x14246e148: sub r9, rdi
    r9 = t218;

    // 0x14246e14b: mov rbx, rdi
    rbx = v6657;

    // 0x14246e14e: mov r10, qword ptr [rbp - 0x38]
    r10 = v5126;

    // 0x14246e156: add r8, r9
    r8 = v6653;

    // 0x14246e159: mov r15, r9
    r15 = v6679;

    // 0x14246e15c: neg r8
    r8 = t219;

    // 0x14246e15f: mov r9, r8
    r9 = v6693;

    // 0x14246e162: mov r14, r8
    r14 = v6693;

    // 0x14246e165: mov rsi, r11
    rsi = v6619;

    // 0x14246e16c: or rsi, r10
    rsi = v6677;

    // 0x14246e183: mov r11, qword ptr [rbp - 0x40]
    r11 = v4746;

    // 0x14246e187: imul rdi, r11
    rdi = t220;

    // 0x14246e18b: sub rcx, rdi
    rcx = t221;

    // 0x14246e198: add r8, rcx
    r8 = t222;

    // 0x14246e19f: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5640;

    // 0x14246e1a3: or r10, rsi
    r10 = v6775;

    // 0x14246e1a6: or r10, rax
    r10 = v6623;

    // 0x14246e1a9: mov rax, qword ptr [rbp - 0x58]
    rax = v6572;

    // 0x14246e1b1: add rax, r13
    rax = v6564;

    // 0x14246e1b4: mov r13, qword ptr [rbp - 0x68]
    r13 = v3828;

    // 0x14246e1bc: mov r10, qword ptr [rbp - 0x48]
    r10 = v6363;

    // 0x14246e1c7: sub rdx, rbx
    rdx = t223;

    // 0x14246e1ca: lea rax, [rbx + r15]
    rax = v6675;

    // 0x14246e1ce: sub rdx, r15
    rdx = v6831;

    // 0x14246e1d1: sub rdx, r9
    rdx = v6841;

    // 0x14246e1de: add r10, rdx
    r10 = t224;

    // 0x14246e1e1: add rax, r9
    rax = v6839;

    // 0x14246e1e4: sub r14, r9
    r14 = v6703;

    // 0x14246e1e7: mov r15, qword ptr [rbp - 0x30]
    r15 = v5482;

    // 0x14246e1ef: add rax, r10
    rax = v6867;

    // 0x14246e1f2: sub r14, r10
    r14 = v6875;

    // 0x14246e1f9: add r14, rax
    r14 = v6889;

    // 0x14246e203: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4570;

    // 0x14246e20a: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4587;

    // 0x14246e211: sub r9, rbx
    r9 = v6928;

    // 0x14246e214: mov rax, r9
    rax = v6932;

    // 0x14246e217: mov r10, qword ptr [rbp - 0x70]
    r10 = v4255;

    // 0x14246e21f: add rbx, rax
    rbx = v6944;

    // 0x14246e222: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4014;

    // 0x14246e229: sub rdx, rbx
    rdx = v6956;

    // 0x14246e22c: imul rdx, qword ptr [rbp - 0x28]
    rdx = t225;

    // 0x14246e231: add rax, rdx
    rax = v6966;

    // 0x14246e234: sub r9, rax
    r9 = t226;

    // 0x14246e237: mov r14, qword ptr [rbp - 0x10]
    r14 = v6711;

    // 0x14246e23f: mov rax, qword ptr [rbp - 0x98]
    rax = v4555;

    // 0x14246e246: sub rax, rbx
    rax = v6992;

    // 0x14246e249: sub rax, r14
    rax = v6994;

    // 0x14246e24c: sub rax, rdx
    rax = t227;

    // 0x14246e253: add rdx, rbx
    rdx = v6966;

    // 0x14246e256: sub r9, r14
    r9 = v6978;

    // 0x14246e259: add rdx, r14
    rdx = v7022;

    // 0x14246e25c: sub r9, rax
    r9 = v7030;

    // 0x14246e25f: add rdx, rax
    rdx = v7038;

    // 0x14246e266: add rdx, r9
    rdx = v7054;

    // 0x14246e27a: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4516;

    // 0x14246e281: imul rax, r11
    rax = t228;

    // 0x14246e285: mov r11, qword ptr [rbp - 0x90]
    r11 = v5669;

    // 0x14246e28c: sub r11, rax
    r11 = t229;

    // 0x14246e299: add rdx, r11
    rdx = t230;

    // 0x14246e29c: add rax, rbx
    rax = t231;

    // 0x14246e2a9: add r9, rax
    r9 = t232;

    // 0x14246e2b0: mov r14, rsi
    r14 = v6775;

    // 0x14246e2b3: add r9, rdx
    r9 = v7131;

    // 0x14246e2db: add rdx, qword ptr [rbp - 0xa0]
    rdx = t233;

    // 0x14246e2e2: mov rax, r10
    rax = v6942;

    // 0x14246e2fa: sub rcx, r8
    rcx = v6753;

    // 0x14246e2fd: add rdx, rcx
    rdx = t234;

    // 0x14246e305: sub rcx, rdx
    rcx = v7214;

    // 0x14246e312: add rsi, rcx
    rsi = t235;

    // 0x14246e319: add rax, qword ptr [rbp - 0xd0]
    rax = v3830;

    // 0x14246e323: add rax, rdi
    rax = t236;

    // 0x14246e326: add rax, r8
    rax = v7272;

    // 0x14246e329: add rax, rdx
    rax = v7280;

    // 0x14246e32c: add rax, rsi
    rax = v7288;

    // 0x14246e339: add rcx, rax
    rcx = t237;

    // 0x14246e33c: add rcx, qword ptr [rbp - 0x18]
    rcx = t238;

    // 0x14246e340: mov r12, r13
    r12 = v6805;

    // 0x14246e34a: pop rbp
    rbp = v2057;

    // 0x140450d9c: mov rsp, r12
    rsp = v7322;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6442;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6797;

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
    rsi = v6818;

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
    rax = v6909;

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
    rdx = v7066;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140450dac: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t239;
    *(uint8_t*)0x7fff001fee4e = t240;
    *(uint8_t*)0x7fff001fee4d = t241;
    *(uint8_t*)0x7fff001fee4c = t242;
    *(uint8_t*)0x7fff001fee4b = t243;
    *(uint8_t*)0x7fff001fee4a = t244;
    *(uint8_t*)0x7fff001fee49 = t245;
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
    *(uint8_t*)0x7fff001fee77 = t246;
    *(uint8_t*)0x7fff001fee76 = t247;
    *(uint8_t*)0x7fff001fee75 = t248;
    *(uint8_t*)0x7fff001fee74 = t249;
    *(uint8_t*)0x7fff001fee73 = t250;
    *(uint8_t*)0x7fff001fee72 = t251;
    *(uint8_t*)0x7fff001fee71 = t252;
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
    *(uint8_t*)0x7fff001fee97 = t253;
    *(uint8_t*)0x7fff001fee96 = t254;
    *(uint8_t*)0x7fff001fee95 = t255;
    *(uint8_t*)0x7fff001fee94 = t256;
    *(uint8_t*)0x7fff001fee93 = t257;
    *(uint8_t*)0x7fff001fee92 = t258;
    *(uint8_t*)0x7fff001fee91 = t259;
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
    *(uint8_t*)0x7fff001feecf = t260;
    *(uint8_t*)0x7fff001feece = t261;
    *(uint8_t*)0x7fff001feecd = t262;
    *(uint8_t*)0x7fff001feecc = t263;
    *(uint8_t*)0x7fff001feecb = t264;
    *(uint8_t*)0x7fff001feeca = t265;
    *(uint8_t*)0x7fff001feec9 = t266;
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
    *(uint8_t*)0x7fff001fee27 = t267;
    *(uint8_t*)0x7fff001fee26 = t268;
    *(uint8_t*)0x7fff001fee25 = t269;
    *(uint8_t*)0x7fff001fee24 = t270;
    *(uint8_t*)0x7fff001fee23 = t271;
    *(uint8_t*)0x7fff001fee22 = t272;
    *(uint8_t*)0x7fff001fee21 = t273;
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
    *(uint8_t*)0x7fff001fef2f = t274;
    *(uint8_t*)0x7fff001fef2e = t275;
    *(uint8_t*)0x7fff001fef2d = t276;
    *(uint8_t*)0x7fff001fef2c = t277;
    *(uint8_t*)0x7fff001fef2b = t278;
    *(uint8_t*)0x7fff001fef2a = t279;
    *(uint8_t*)0x7fff001fef29 = t280;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t281;
    *(uint8_t*)0x7fff001fef3e = t282;
    *(uint8_t*)0x7fff001fef3d = t283;
    *(uint8_t*)0x7fff001fef3c = t284;
    *(uint8_t*)0x7fff001fef3b = t285;
    *(uint8_t*)0x7fff001fef3a = t286;
    *(uint8_t*)0x7fff001fef39 = t287;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t288;
    *(uint8_t*)0x7fff001fef46 = t289;
    *(uint8_t*)0x7fff001fef45 = t290;
    *(uint8_t*)0x7fff001fef44 = t291;
    *(uint8_t*)0x7fff001fef43 = t292;
    *(uint8_t*)0x7fff001fef42 = t293;
    *(uint8_t*)0x7fff001fef41 = t294;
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
    *(uint8_t*)0x7fff001fef67 = t295;
    *(uint8_t*)0x7fff001fef66 = t296;
    *(uint8_t*)0x7fff001fef65 = t297;
    *(uint8_t*)0x7fff001fef64 = t298;
    *(uint8_t*)0x7fff001fef63 = t299;
    *(uint8_t*)0x7fff001fef62 = t300;
    *(uint8_t*)0x7fff001fef61 = t301;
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
    *(uint8_t*)0x7fff001fef97 = t302;
    *(uint8_t*)0x7fff001fef96 = t303;
    *(uint8_t*)0x7fff001fef95 = t304;
    *(uint8_t*)0x7fff001fef94 = t305;
    *(uint8_t*)0x7fff001fef93 = t306;
    *(uint8_t*)0x7fff001fef92 = t307;
    *(uint8_t*)0x7fff001fef91 = t308;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t309;
    *(uint8_t*)0x7fff001fef9e = t310;
    *(uint8_t*)0x7fff001fef9d = t311;
    *(uint8_t*)0x7fff001fef9c = t312;
    *(uint8_t*)0x7fff001fef9b = t313;
    *(uint8_t*)0x7fff001fef9a = t314;
    *(uint8_t*)0x7fff001fef99 = t315;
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
    *(uint8_t*)0x7fff001fefb7 = t316;
    *(uint8_t*)0x7fff001fefb6 = t317;
    *(uint8_t*)0x7fff001fefb5 = t318;
    *(uint8_t*)0x7fff001fefb4 = t319;
    *(uint8_t*)0x7fff001fefb3 = t320;
    *(uint8_t*)0x7fff001fefb2 = t321;
    *(uint8_t*)0x7fff001fefb1 = t322;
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

    // 0x140445a81: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140ff5b23: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140ff5b34: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14246d540: push rbp
    *(uint8_t*)0x7fff001fee37 = t295;
    *(uint8_t*)0x7fff001fee36 = t296;
    *(uint8_t*)0x7fff001fee35 = t297;
    *(uint8_t*)0x7fff001fee34 = t298;
    *(uint8_t*)0x7fff001fee33 = t299;
    *(uint8_t*)0x7fff001fee32 = t300;
    *(uint8_t*)0x7fff001fee31 = t301;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14246d55e: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t323;
    *(uint8_t*)0x7fff001fee0e = t324;
    *(uint8_t*)0x7fff001fee0d = t325;
    *(uint8_t*)0x7fff001fee0c = t326;
    *(uint8_t*)0x7fff001fee0b = t327;
    *(uint8_t*)0x7fff001fee0a = t328;
    *(uint8_t*)0x7fff001fee09 = t329;
    *(uint64_t*)0x7fff001fee08 = v2796;

    // 0x14246d584: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x886110201932554;

    // 0x14246d5af: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t330;
    *(uint8_t*)0x7fff001fee06 = t331;
    *(uint8_t*)0x7fff001fee05 = t332;
    *(uint8_t*)0x7fff001fee04 = t333;
    *(uint8_t*)0x7fff001fee03 = t334;
    *(uint8_t*)0x7fff001fee02 = t335;
    *(uint8_t*)0x7fff001fee01 = t336;
    *(uint64_t*)0x7fff001fee00 = v2873;

    // 0x14246d5e9: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xf9d66871efad77ea;

    // 0x14246d5f0: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2958;

    // 0x14246d604: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x58;
    *(uint8_t*)0x7fff001fede6 = 0x63;
    *(uint8_t*)0x7fff001fede5 = 0xc4;
    *(uint8_t*)0x7fff001fede4 = 0x79;
    *(uint8_t*)0x7fff001fede3 = 0x38;
    *(uint8_t*)0x7fff001fede2 = 0x8a;
    *(uint8_t*)0x7fff001fede1 = 0xf3;
    *(uint64_t*)0x7fff001fede0 = v2809;

    // 0x14246d622: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3023;

    // 0x14246d630: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xc0c2441b487e6a17;

    // 0x14246d633: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14246d643: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xc0c2441b487e6a18;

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
    *(uint8_t*)0x7fff001fee17 = t337;
    *(uint8_t*)0x7fff001fee16 = t338;
    *(uint8_t*)0x7fff001fee15 = t339;
    *(uint8_t*)0x7fff001fee14 = t340;
    *(uint8_t*)0x7fff001fee13 = t341;
    *(uint8_t*)0x7fff001fee12 = t342;
    *(uint8_t*)0x7fff001fee11 = t343;
    *(uint64_t*)0x7fff001fee10 = v4529;

    // 0x14246dac4: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t344;
    *(uint8_t*)0x7fff001fedde = t345;
    *(uint8_t*)0x7fff001feddd = t346;
    *(uint8_t*)0x7fff001feddc = t347;
    *(uint8_t*)0x7fff001feddb = t348;
    *(uint8_t*)0x7fff001fedda = t349;
    *(uint8_t*)0x7fff001fedd9 = t350;
    *(uint64_t*)0x7fff001fedd8 = v4542;

    // 0x14246dad3: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t351;
    *(uint8_t*)0x7fff001fedee = t352;
    *(uint8_t*)0x7fff001feded = t353;
    *(uint8_t*)0x7fff001fedec = t354;
    *(uint8_t*)0x7fff001fedeb = t355;
    *(uint8_t*)0x7fff001fedea = t356;
    *(uint8_t*)0x7fff001fede9 = t357;
    *(uint64_t*)0x7fff001fede8 = v4557;

    // 0x14246dade: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t358;
    *(uint8_t*)0x7fff001fed86 = t359;
    *(uint8_t*)0x7fff001fed85 = t360;
    *(uint8_t*)0x7fff001fed84 = t361;
    *(uint8_t*)0x7fff001fed83 = t362;
    *(uint8_t*)0x7fff001fed82 = t363;
    *(uint8_t*)0x7fff001fed81 = t364;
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
    *(uint8_t*)0x7fff001ff00f = 0xe0;
    *(uint8_t*)0x7fff001ff00e = 0x19;
    *(uint8_t*)0x7fff001ff00d = 0xe6;
    *(uint8_t*)0x7fff001ff00c = 0xad;
    *(uint8_t*)0x7fff001ff00b = 0x66;
    *(uint8_t*)0x7fff001ff00a = 0x9d;
    *(uint8_t*)0x7fff001ff009 = 0x34;
    *(uint64_t*)0x7fff001ff008 = v3889;

    // 0x14246db4c: cmp r15, rax
    *(bytes<0>*)<sym> = t365;

    // 0x14246db77: movzx ecx, r13b
    *(bytes<0>*)<sym> = t366;
    *(bytes<0>*)<sym> = t367;

    // 0x14246db7b: and edx, ecx
    *(bytes<0>*)<sym> = t368;

    // 0x14246db7d: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t369;
    *(uint8_t*)0x7fff001fedf6 = t370;
    *(uint8_t*)0x7fff001fedf5 = t371;
    *(uint8_t*)0x7fff001fedf4 = t372;
    *(uint8_t*)0x7fff001fedf3 = t373;
    *(uint8_t*)0x7fff001fedf2 = t374;
    *(uint8_t*)0x7fff001fedf1 = t375;
    *(uint64_t*)0x7fff001fedf0 = v4746;

    // 0x14246db8b: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t376;
    *(uint8_t*)0x7fff001fed96 = t377;
    *(uint8_t*)0x7fff001fed95 = t378;
    *(uint8_t*)0x7fff001fed94 = t379;
    *(uint8_t*)0x7fff001fed93 = t380;
    *(uint8_t*)0x7fff001fed92 = t381;
    *(uint8_t*)0x7fff001fed91 = t382;
    *(uint64_t*)0x7fff001fed90 = v4775;

    // 0x14246dc60: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = t383;
    *(uint8_t*)0x7fff001fed9e = t384;
    *(uint8_t*)0x7fff001fed9d = t385;
    *(uint8_t*)0x7fff001fed9c = t386;
    *(uint8_t*)0x7fff001fed9b = t387;
    *(uint8_t*)0x7fff001fed9a = t388;
    *(uint8_t*)0x7fff001fed99 = t389;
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

    // 0x14246dccf: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5154;

    // 0x14246dde6: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5482;

    // 0x14246de36: cmp r12, rcx
    *(bytes<0>*)<sym> = t390;

    // 0x14246de6e: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5640;

    // 0x14246de7c: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t391;
    *(uint8_t*)0x7fff001feda6 = t392;
    *(uint8_t*)0x7fff001feda5 = t393;
    *(uint8_t*)0x7fff001feda4 = t394;
    *(uint8_t*)0x7fff001feda3 = t395;
    *(uint8_t*)0x7fff001feda2 = t396;
    *(uint8_t*)0x7fff001feda1 = t397;
    *(uint64_t*)0x7fff001feda0 = v5669;

    // 0x14246deba: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t398;
    *(uint8_t*)0x7fff001fee1e = t399;
    *(uint8_t*)0x7fff001fee1d = t400;
    *(uint8_t*)0x7fff001fee1c = t401;
    *(uint8_t*)0x7fff001fee1b = t402;
    *(uint8_t*)0x7fff001fee1a = t403;
    *(uint8_t*)0x7fff001fee19 = t404;
    *(uint64_t*)0x7fff001fee18 = v5761;

    // 0x14246defe: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t405;
    *(uint8_t*)0x7fff001fee0e = t406;
    *(uint8_t*)0x7fff001fee0d = t407;
    *(uint8_t*)0x7fff001fee0c = t408;
    *(uint8_t*)0x7fff001fee0b = t409;
    *(uint8_t*)0x7fff001fee0a = t410;
    *(uint8_t*)0x7fff001fee09 = t411;
    *(uint64_t*)0x7fff001fee08 = v5838;

    // 0x14246df1c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t412;
    *(uint8_t*)0x7fff001fee16 = t413;
    *(uint8_t*)0x7fff001fee15 = t414;
    *(uint8_t*)0x7fff001fee14 = t415;
    *(uint8_t*)0x7fff001fee13 = t416;
    *(uint8_t*)0x7fff001fee12 = t417;
    *(uint8_t*)0x7fff001fee11 = t418;
    *(uint64_t*)0x7fff001fee10 = v5880;

    // 0x14246df33: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5921;

    // 0x14246df41: mov eax, r12d
    *(bytes<0>*)<sym> = t419;

    // 0x14246df44: and eax, 0x567e193
    *(bytes<0>*)<sym> = t420;

    // 0x14246df49: add eax, eax
    *(bytes<0>*)<sym> = t421;

    // 0x14246df50: lea r15d, [r12 + rcx]
    *(bytes<0>*)<sym> = t422;

    // 0x14246df5a: and r15d, r9d
    *(bytes<0>*)<sym> = t423;

    // 0x14246df5d: neg eax
    *(bytes<0>*)<sym> = t424;

    // 0x14246df5f: lea r10d, [r12 + rax]
    *(bytes<0>*)<sym> = t425;

    // 0x14246df63: add r10d, 0x1567e193
    *(bytes<0>*)<sym> = t426;

    // 0x14246df6a: and r10d, r9d
    *(bytes<0>*)<sym> = t427;

    // 0x14246df7b: and esi, 0xe08521f
    *(bytes<0>*)<sym> = t428;

    // 0x14246df83: cmp r15d, ecx
    *(bytes<0>*)<sym> = t429;

    // 0x14246df8b: cmp r10d, r15d
    *(bytes<0>*)<sym> = t430;

    // 0x14246df91: add ebx, edx
    *(bytes<0>*)<sym> = t431;

    // 0x14246df99: lea r13d, [rbx + r15]
    *(bytes<0>*)<sym> = t432;

    // 0x14246dfa0: and edi, r9d
    *(bytes<0>*)<sym> = t433;

    // 0x14246dfa3: sub r13d, esi
    *(bytes<0>*)<sym> = t434;

    // 0x14246dfa6: sub r13d, ecx
    *(bytes<0>*)<sym> = t435;

    // 0x14246dfa9: and r9d, r13d
    *(bytes<0>*)<sym> = t436;

    // 0x14246dfc3: test ebx, 0x1fffffff
    *(bytes<0>*)<sym> = t437;

    // 0x14246dfce: cmp edi, r15d
    *(bytes<0>*)<sym> = t438;

    // 0x14246dfd6: add esi, ecx
    *(bytes<0>*)<sym> = t439;

    // 0x14246dfd8: neg esi
    *(bytes<0>*)<sym> = t440;

    // 0x14246dfda: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t441;

    // 0x14246dfe5: cmp r9d, edi
    *(bytes<0>*)<sym> = t442;

    // 0x14246e004: movzx eax, bl
    *(bytes<0>*)<sym> = t443;
    *(bytes<0>*)<sym> = t444;

    // 0x14246e04b: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t445;
    *(uint8_t*)0x7fff001fedee = t446;
    *(uint8_t*)0x7fff001feded = t447;
    *(uint8_t*)0x7fff001fedec = t448;
    *(uint8_t*)0x7fff001fedeb = t449;
    *(uint8_t*)0x7fff001fedea = t450;
    *(uint8_t*)0x7fff001fede9 = t451;
    *(uint64_t*)0x7fff001fede8 = v6363;

    // 0x14246e080: mov qword ptr [rcx], rax
    *(uint8_t*)0x7fff001fee47 = t452;
    *(uint8_t*)0x7fff001fee46 = t453;
    *(uint8_t*)0x7fff001fee45 = t454;
    *(uint8_t*)0x7fff001fee44 = t455;
    *(uint8_t*)0x7fff001fee43 = t456;
    *(uint8_t*)0x7fff001fee42 = t457;
    *(uint8_t*)0x7fff001fee41 = t458;
    *(uint64_t*)0x7fff001fee40 = v6452;

    // 0x14246e083: mov qword ptr [rcx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t459;
    *(uint8_t*)0x7fff001fee4e = t460;
    *(uint8_t*)0x7fff001fee4d = t461;
    *(uint8_t*)0x7fff001fee4c = t462;
    *(uint8_t*)0x7fff001fee4b = t463;
    *(uint8_t*)0x7fff001fee4a = t464;
    *(uint8_t*)0x7fff001fee49 = t465;
    *(uint64_t*)0x7fff001fee48 = v6442;

    // 0x14246e0f0: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t466;
    *(uint8_t*)0x7fff001fedde = t467;
    *(uint8_t*)0x7fff001feddd = t468;
    *(uint8_t*)0x7fff001feddc = t469;
    *(uint8_t*)0x7fff001feddb = t470;
    *(uint8_t*)0x7fff001fedda = t471;
    *(uint8_t*)0x7fff001fedd9 = t472;
    *(uint64_t*)0x7fff001fedd8 = v6572;

    // 0x14246e125: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6623;

    // 0x14246e16f: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6711;

    // 0x14246e1b8: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t473;
    *(uint8_t*)0x7fff001fee76 = t474;
    *(uint8_t*)0x7fff001fee75 = t475;
    *(uint8_t*)0x7fff001fee74 = t476;
    *(uint8_t*)0x7fff001fee73 = t477;
    *(uint8_t*)0x7fff001fee72 = t478;
    *(uint8_t*)0x7fff001fee71 = t479;
    *(uint64_t*)0x7fff001fee70 = v6797;

    // 0x14246e1c0: mov qword ptr [r13 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t480;
    *(uint8_t*)0x7fff001feece = t481;
    *(uint8_t*)0x7fff001feecd = t482;
    *(uint8_t*)0x7fff001feecc = t483;
    *(uint8_t*)0x7fff001feecb = t484;
    *(uint8_t*)0x7fff001feeca = t485;
    *(uint8_t*)0x7fff001feec9 = t486;
    *(uint64_t*)0x7fff001feec8 = v6818;

    // 0x14246e1fc: mov qword ptr [r13 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t487;
    *(uint8_t*)0x7fff001fef36 = t488;
    *(uint8_t*)0x7fff001fef35 = t489;
    *(uint8_t*)0x7fff001fef34 = t490;
    *(uint8_t*)0x7fff001fef33 = t491;
    *(uint8_t*)0x7fff001fef32 = t492;
    *(uint8_t*)0x7fff001fef31 = t493;
    *(uint64_t*)0x7fff001fef30 = v6909;

    // 0x14246e269: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t494;
    *(uint8_t*)0x7fff001fefb6 = t495;
    *(uint8_t*)0x7fff001fefb5 = t496;
    *(uint8_t*)0x7fff001fefb4 = t497;
    *(uint8_t*)0x7fff001fefb3 = t498;
    *(uint8_t*)0x7fff001fefb2 = t499;
    *(uint8_t*)0x7fff001fefb1 = t500;
    *(uint64_t*)0x7fff001fefb0 = v7066;

    // 0x14246e2b6: mov qword ptr [r13 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t501;
    *(uint8_t*)0x7fff001fefde = t502;
    *(uint8_t*)0x7fff001fefdd = t503;
    *(uint8_t*)0x7fff001fefdc = t504;
    *(uint8_t*)0x7fff001fefdb = t505;
    *(uint8_t*)0x7fff001fefda = t506;
    *(uint8_t*)0x7fff001fefd9 = t507;
    *(uint64_t*)0x7fff001fefd8 = v7145;

    // 0x14246e2c7: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x4e;
    *(uint8_t*)0x7fff001fefe6 = 0x47;
    *(uint8_t*)0x7fff001fefe5 = 0xa4;
    *(uint8_t*)0x7fff001fefe4 = 0x49;
    *(uint8_t*)0x7fff001fefe3 = 0xe9;
    *(uint8_t*)0x7fff001fefe2 = 0x67;
    *(uint8_t*)0x7fff001fefe1 = 0x93;
    *(uint64_t*)0x7fff001fefe0 = v7164;

    // 0x14246e2e5: mov qword ptr [r13 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t508;
    *(uint8_t*)0x7fff001fefee = t509;
    *(uint8_t*)0x7fff001fefed = t510;
    *(uint8_t*)0x7fff001fefec = t511;
    *(uint8_t*)0x7fff001fefeb = t512;
    *(uint8_t*)0x7fff001fefea = t513;
    *(uint8_t*)0x7fff001fefe9 = t514;
    *(uint64_t*)0x7fff001fefe8 = v7187;

    // 0x140450d9f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xd;
    *(uint64_t*)0x7fff001fee38 = 0x140450da4;

    // 0x140450dac: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xd;
    *(uint64_t*)0x7fff001feff8 = 0x140450db0;

    // 0xe019e6ad669d34fc: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t515;
    *(uint8_t*)0xe019e6ad669d34fc = t515;

    // 0xe019e6ad669d34fe: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t516;
    *(uint8_t*)0xe019e6ad669d34fc = t516;

    // 0xe019e6ad669d3500: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t517;
    *(uint8_t*)0xe019e6ad669d34fc = t517;

    // 0xe019e6ad669d3502: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t518;
    *(uint8_t*)0xe019e6ad669d34fc = t518;

    // 0xe019e6ad669d3504: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t519;
    *(uint8_t*)0xe019e6ad669d34fc = t519;

    // 0xe019e6ad669d3506: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t520;
    *(uint8_t*)0xe019e6ad669d34fc = t520;

    // 0xe019e6ad669d3508: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t521;
    *(uint8_t*)0xe019e6ad669d34fc = t521;

    // 0xe019e6ad669d350a: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t522;
    *(uint8_t*)0xe019e6ad669d34fc = t522;

    // 0xe019e6ad669d350c: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t523;
    *(uint8_t*)0xe019e6ad669d34fc = t523;

    // 0xe019e6ad669d350e: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t524;
    *(uint8_t*)0xe019e6ad669d34fc = t524;

    // 0xe019e6ad669d3510: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t525;
    *(uint8_t*)0xe019e6ad669d34fc = t525;

    // 0xe019e6ad669d3512: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t526;
    *(uint8_t*)0xe019e6ad669d34fc = t526;

    // 0xe019e6ad669d3514: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t527;
    *(uint8_t*)0xe019e6ad669d34fc = t527;

    // 0xe019e6ad669d3516: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t528;
    *(uint8_t*)0xe019e6ad669d34fc = t528;

    // 0xe019e6ad669d3518: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t529;
    *(uint8_t*)0xe019e6ad669d34fc = t529;

    // 0xe019e6ad669d351a: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t530;
    *(uint8_t*)0xe019e6ad669d34fc = t530;

    // 0xe019e6ad669d351c: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t531;
    *(uint8_t*)0xe019e6ad669d34fc = t531;

    // 0xe019e6ad669d351e: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t532;
    *(uint8_t*)0xe019e6ad669d34fc = t532;

    // 0xe019e6ad669d3520: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t533;
    *(uint8_t*)0xe019e6ad669d34fc = t533;

    // 0xe019e6ad669d3522: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t534;
    *(uint8_t*)0xe019e6ad669d34fc = t534;

    // 0xe019e6ad669d3524: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t535;
    *(uint8_t*)0xe019e6ad669d34fc = t535;

    // 0xe019e6ad669d3526: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t536;
    *(uint8_t*)0xe019e6ad669d34fc = t536;

    // 0xe019e6ad669d3528: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t537;
    *(uint8_t*)0xe019e6ad669d34fc = t537;

    // 0xe019e6ad669d352a: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t538;
    *(uint8_t*)0xe019e6ad669d34fc = t538;

    // 0xe019e6ad669d352c: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t539;
    *(uint8_t*)0xe019e6ad669d34fc = t539;

    // 0xe019e6ad669d352e: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t540;
    *(uint8_t*)0xe019e6ad669d34fc = t540;

    // 0xe019e6ad669d3530: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t541;
    *(uint8_t*)0xe019e6ad669d34fc = t541;

    // 0xe019e6ad669d3532: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t542;
    *(uint8_t*)0xe019e6ad669d34fc = t542;

    // 0xe019e6ad669d3534: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t543;
    *(uint8_t*)0xe019e6ad669d34fc = t543;

    // 0xe019e6ad669d3536: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t544;
    *(uint8_t*)0xe019e6ad669d34fc = t544;

    // 0xe019e6ad669d3538: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t545;
    *(uint8_t*)0xe019e6ad669d34fc = t545;

    // 0xe019e6ad669d353a: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t546;
    *(uint8_t*)0xe019e6ad669d34fc = t546;

    // 0xe019e6ad669d353c: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t547;
    *(uint8_t*)0xe019e6ad669d34fc = t547;

    // 0xe019e6ad669d353e: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t548;
    *(uint8_t*)0xe019e6ad669d34fc = t548;

    // 0xe019e6ad669d3540: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t549;
    *(uint8_t*)0xe019e6ad669d34fc = t549;

    // 0xe019e6ad669d3542: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t550;
    *(uint8_t*)0xe019e6ad669d34fc = t550;

    // 0xe019e6ad669d3544: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t551;
    *(uint8_t*)0xe019e6ad669d34fc = t551;

    // 0xe019e6ad669d3546: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t552;
    *(uint8_t*)0xe019e6ad669d34fc = t552;

    // 0xe019e6ad669d3548: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t553;
    *(uint8_t*)0xe019e6ad669d34fc = t553;

    // 0xe019e6ad669d354a: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t554;
    *(uint8_t*)0xe019e6ad669d34fc = t554;

    // 0xe019e6ad669d354c: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t555;
    *(uint8_t*)0xe019e6ad669d34fc = t555;

    // 0xe019e6ad669d354e: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t556;
    *(uint8_t*)0xe019e6ad669d34fc = t556;

    // 0xe019e6ad669d3550: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t557;
    *(uint8_t*)0xe019e6ad669d34fc = t557;
```
