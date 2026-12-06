# Devirtualized pseudocode — chain driver_1404325df

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404325df` |
| seed | `0xfa772f53b987d17` |
| insns_emulated | `3279` |
| expected_insns | `674` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x834d4d7be9f4401c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 677 |
| raw mem_writes | 5970 |
| stmts after lifting | 1707 |
| constant-only writes before fold | 960 |
| constant-only writes after fold  | 960 |
| byte-stores coalesced | 88 |
| stmts killed by DCE | 449 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.73 |

## Final register state (meta.final_regs)

```
   rax = 0x834d4d7be9f42c7c
   rcx = 0x37d28b5f40438b79
   rdx = 0xe457a3918ce22a34
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x834d4d7be9f4401e
```

## CSE common sub-expressions

```
    t1 = (v3327 + v3308)
    t2 = (v3919 ^ v3917)
    t3 = (v3921 * v3917)
    t4 = (v3932 >> 0x3c)
    t5 = (v3941 >> 0x20)
    t6 = (v3943 >> (zext<64>(extract<7:0>(v3934)) & 0x3f))
    t7 = (v3950 ^ v3928)
    t8 = (v4000 * v3917)
    t9 = (v4013 ^ v4011)
   t10 = (v4015 * v4011)
   t11 = (v4026 >> 0x3c)
   t12 = (v4035 >> 0x20)
   t13 = (v4037 >> (zext<64>(extract<7:0>(v4028)) & 0x3f))
   t14 = (v4044 ^ v4022)
   t15 = (v4051 * v4011)
   t16 = (v4058 ^ v4007)
   t17 = (v4069 ^ v4062)
   t18 = (v4080 ^ v4078)
   t19 = (v4082 * v4078)
   t20 = (v4093 >> 0x3c)
   t21 = (v4102 >> 0x20)
   t22 = (v4104 >> (zext<64>(extract<7:0>(v4095)) & 0x3f))
   t23 = (v4111 ^ v4089)
   t24 = (v4118 * v4078)
   t25 = (v4125 ^ v4007)
   t26 = (v4136 ^ v4129)
   t27 = (v4138 | v4071)
   t28 = concat(extract<63:8>(v4071), ((v4176 == 1) ? 0x1 : 0x0))
   t29 = concat(extract<63:8>(v4071), (((v4176 == 1) ? 0x1 : 0x0) & 0x1))
   t30 = (v4189 ^ v4187)
   t31 = (v4191 * v4187)
   t32 = (v4202 >> 0x3c)
   t33 = (v4211 >> 0x20)
   t34 = (v4213 >> (zext<64>(extract<7:0>(v4204)) & 0x3f))
   t35 = (v4220 ^ v4198)
   t36 = (v4227 * v4187)
   t37 = (v4234 ^ v4007)
   t38 = concat(0x0, ((v4260 == 1) ? 0x1 : 0x0))
   t39 = (v4268 ^ v4266)
   t40 = (v4270 * v4266)
   t41 = (v4281 >> 0x3c)
   t42 = (v4290 >> 0x20)
   t43 = (v4292 >> (zext<64>(extract<7:0>(v4283)) & 0x3f))
   t44 = zext<?>(v4307)
   t45 = zext<?>(v4310)
   t46 = (v4299 ^ v4277)
   t47 = (v4318 * v4266)
   t48 = (v4325 ^ v4007)
   t49 = (v4329 - v3895)
   t50 = (v4344 - v4167)
   t51 = (v4360 + v4352)
   t52 = (v4362 * v4311)
   t53 = (v4411 + v4419)
   t54 = (v4444 & v3913)
   t55 = (v4446 + v4446)
   t56 = (v4461 + v3913)
   t57 = (v4463 - v4453)
   t58 = (v4483 & v4481)
   t59 = (v4471 & v4481)
   t60 = (v4499 >> 0x25)
   t61 = (v4508 >> 0x24)
   t62 = zext<?>(v4517)
   t63 = zext<?>(v4533)
   t64 = (v4473 & v4481)
   t65 = zext<?>(v4557)
   t66 = zext<?>(v4566)
   t67 = (v4567 << 0x25)
   t68 = (v4575 | v4542)
   t69 = (v4609 - v4582)
   t70 = zext<?>(v4625)
   t71 = zext<?>(v4628)
   t72 = zext<?>(v4638)
   t73 = zext<?>(v4641)
   t74 = zext<?>(v4649)
   t75 = zext<?>(v4658)
   t76 = zext<?>(v4667)
   t77 = zext<?>(v4675)
   t78 = zext<?>(v4684)
   t79 = zext<?>(v4693)
   t80 = zext<?>(v4702)
   t81 = (v4710 >> 0x1e)
   t82 = zext<?>(v4719)
   t83 = zext<?>(v4722)
   t84 = (v4730 >> 0x1d)
   t85 = zext<?>(v4739)
   t86 = concat(0x0, (((~(v4756) & ~(v4760)) == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v4772)
   t88 = zext<?>(v4783)
   t89 = zext<?>(v4792)
   t90 = (v4793 << 0x1e)
   t91 = (v4703 | v4803)
   t92 = zext<?>(v4817)
   t93 = (v4825 >> 0x3c)
   t94 = (v3913 >> 0x3b)
   t95 = concat(extract<63:8>(v4834), (extract<7:0>(v4834) & 0x4))
   t96 = zext<?>(v4848)
   t97 = zext<?>(v4856)
   t98 = concat(extract<63:8>(v4857), ((v4862 == 1) ? 0x1 : 0x0))
   t99 = concat(0x0, ((((~(v4756) & ~(v4760)) == 1) ? 0x1 : 0x0) & ((v4862 == 1) ? 0x1 : 0x0)))
  t100 = concat(extract<63:8>(v4857), (((~(v4875) & ~(v4879)) == 1) ? 0x1 : 0x0))
  t101 = concat(extract<63:8>(v4857), ((((~(v4875) & ~(v4879)) == 1) ? 0x1 : 0x0) | ((((~(v4756) & ~(v4760)) == 1) ? 0x1 : 0x0) & ((v4862 == 1) ? 0x1 : 0x0))))
  t102 = concat(extract<63:8>(v4857), (((((~(v4875) & ~(v4879)) == 1) ? 0x1 : 0x0) | ((((~(v4756) & ~(v4760)) == 1) ? 0x1 : 0x0) & ((v4862 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v4834) & 0x4)))
  t103 = concat(extract<63:8>(v4827), (extract<7:0>(v4827) + zext<?>(v4899)))
  t104 = concat(extract<63:8>(v4827), ((extract<7:0>(v4827) + zext<?>(v4899)) - (((((~(v4875) & ~(v4879)) == 1) ? 0x1 : 0x0) | ((((~(v4756) & ~(v4760)) == 1) ? 0x1 : 0x0) & ((v4862 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v4834) & 0x4))))
  t105 = concat(extract<63:8>(v4827), (((extract<7:0>(v4827) + zext<?>(v4899)) - (((((~(v4875) & ~(v4879)) == 1) ? 0x1 : 0x0) | ((((~(v4756) & ~(v4760)) == 1) ? 0x1 : 0x0) & ((v4862 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v4834) & 0x4))) + 0x2))
  t106 = zext<?>(v4930)
  t107 = (v4931 << 0x3c)
  t108 = (v4810 & v4940)
  t109 = (v4942 - v4582)
  t110 = (v4949 + v4933)
  t111 = (v4619 + v4582)
  t112 = (v4957 - v4619)
  t113 = (v4611 - v4619)
  t114 = (v4965 + v4985)
  t115 = (v4975 - v4985)
  t116 = (v4997 * v4423)
  t117 = (v5005 + v4989)
  t118 = (v5054 | v4423)
  t119 = (v5056 | v5076)
  t120 = (v5078 * v5046)
  t121 = (v5108 - v5101)
  t122 = (v5139 + v5126)
  t123 = (v5141 - v5101)
  t124 = (v5110 * v5177)
  t125 = (v5149 * v5177)
  t126 = (v5184 + v5118)
  t127 = (v5188 + v5118)
  t128 = (v5257 - v5126)
  t129 = (v5126 + v5267)
  t130 = (v5896 - v5282)
  t131 = (v5928 + v5921)
  t132 = (v5259 - v5267)
  t133 = (v5282 + v5954)
  t134 = (v5944 - v5954)
  t135 = (v5966 * v5974)
  t136 = (v5976 + v5958)
  t137 = (v6144 * v5974)
  t138 = (v6172 + v6152)
  t139 = (v6188 + v6180)
  t140 = (v6190 + v5803)
  t141 = (v6374 * v6372)
  t142 = (v6380 >> 0x20)
  t143 = (v6389 >> 0x3c)
  t144 = (v6382 >> (zext<64>(extract<7:0>(v6391)) & 0x3f))
  t145 = (v6398 ^ v6376)
  t146 = (v6405 * v6372)
  t147 = (v6412 ^ v6368)
  t148 = (v6436 * v6416)
  t149 = (v6442 ^ v6368)
  t150 = (v6444 ^ v6438)
  t151 = (v6416 * v6370)
  t152 = (v6462 - v6458)
  t153 = extract<63:56>(v2048)
  t154 = extract<55:48>(v2048)
  t155 = extract<47:40>(v2048)
  t156 = extract<39:32>(v2048)
  t157 = extract<31:24>(v2048)
  t158 = extract<23:16>(v2048)
  t159 = extract<15:8>(v2048)
  t160 = extract<63:56>(v2050)
  t161 = extract<55:48>(v2050)
  t162 = extract<47:40>(v2050)
  t163 = extract<39:32>(v2050)
  t164 = extract<31:24>(v2050)
  t165 = extract<23:16>(v2050)
  t166 = extract<15:8>(v2050)
  t167 = extract<63:56>(v2054)
  t168 = extract<55:48>(v2054)
  t169 = extract<47:40>(v2054)
  t170 = extract<39:32>(v2054)
  t171 = extract<31:24>(v2054)
  t172 = extract<23:16>(v2054)
  t173 = extract<15:8>(v2054)
  t174 = extract<63:56>(v2058)
  t175 = extract<55:48>(v2058)
  t176 = extract<47:40>(v2058)
  t177 = extract<39:32>(v2058)
  t178 = extract<31:24>(v2058)
  t179 = extract<23:16>(v2058)
  t180 = extract<15:8>(v2058)
  t181 = extract<63:56>(v2056)
  t182 = extract<55:48>(v2056)
  t183 = extract<47:40>(v2056)
  t184 = extract<39:32>(v2056)
  t185 = extract<31:24>(v2056)
  t186 = extract<23:16>(v2056)
  t187 = extract<15:8>(v2056)
  t188 = extract<63:56>(v2051)
  t189 = extract<55:48>(v2051)
  t190 = extract<47:40>(v2051)
  t191 = extract<39:32>(v2051)
  t192 = extract<31:24>(v2051)
  t193 = extract<23:16>(v2051)
  t194 = extract<15:8>(v2051)
  t195 = extract<63:56>(v2053)
  t196 = extract<55:48>(v2053)
  t197 = extract<47:40>(v2053)
  t198 = extract<39:32>(v2053)
  t199 = extract<31:24>(v2053)
  t200 = extract<23:16>(v2053)
  t201 = extract<15:8>(v2053)
  t202 = extract<63:56>(v2055)
  t203 = extract<55:48>(v2055)
  t204 = extract<47:40>(v2055)
  t205 = extract<39:32>(v2055)
  t206 = extract<31:24>(v2055)
  t207 = extract<23:16>(v2055)
  t208 = extract<15:8>(v2055)
  t209 = extract<63:56>(v2057)
  t210 = extract<55:48>(v2057)
  t211 = extract<47:40>(v2057)
  t212 = extract<39:32>(v2057)
  t213 = extract<31:24>(v2057)
  t214 = extract<23:16>(v2057)
  t215 = extract<15:8>(v2057)
  t216 = extract<63:56>(v2403)
  t217 = extract<55:48>(v2403)
  t218 = extract<47:40>(v2403)
  t219 = extract<39:32>(v2403)
  t220 = extract<31:24>(v2403)
  t221 = extract<23:16>(v2403)
  t222 = extract<15:8>(v2403)
  t223 = extract<63:56>(v2059)
  t224 = extract<55:48>(v2059)
  t225 = extract<47:40>(v2059)
  t226 = extract<39:32>(v2059)
  t227 = extract<31:24>(v2059)
  t228 = extract<23:16>(v2059)
  t229 = extract<15:8>(v2059)
  t230 = extract<63:56>(v2049)
  t231 = extract<55:48>(v2049)
  t232 = extract<47:40>(v2049)
  t233 = extract<39:32>(v2049)
  t234 = extract<31:24>(v2049)
  t235 = extract<23:16>(v2049)
  t236 = extract<15:8>(v2049)
  t237 = extract<63:56>(v3329)
  t238 = extract<55:48>(v3329)
  t239 = extract<47:40>(v3329)
  t240 = extract<39:32>(v3329)
  t241 = extract<31:24>(v3329)
  t242 = extract<23:16>(v3329)
  t243 = extract<15:8>(v3329)
  t244 = (v4238 - v4245)
  t245 = (((v4176 == 1) ? 0x1 : 0x0) & 0x1)
  t246 = zext<?>(v4306)
  t247 = (extract<31:0>(v4264) & v4307)
  t248 = extract<63:56>(v4425)
  t249 = extract<55:48>(v4425)
  t250 = extract<47:40>(v4425)
  t251 = extract<39:32>(v4425)
  t252 = extract<31:24>(v4425)
  t253 = extract<23:16>(v4425)
  t254 = extract<15:8>(v4425)
  t255 = (extract<31:0>(v4510) & 0x5285eb7)
  t256 = (v4492 - v4485)
  t257 = (extract<31:0>(v4501) + zext<?>(v4527))
  t258 = (v4492 - v4542)
  t259 = (v4533 - (v4517 + zext<?>(v4551)))
  t260 = (v4557 + 0x2942f5b)
  t261 = extract<31:0>(v3913)
  t262 = (v4625 & 0x3fffffff)
  t263 = (v4638 & 0x11c28307)
  t264 = (v4641 + v4641)
  t265 = (0x11c28307 + extract<31:0>(v3913))
  t266 = (v4658 & 0x3fffffff)
  t267 = -(v4649)
  t268 = (v4675 + extract<31:0>(v3913))
  t269 = (v4684 + 0x11c28307)
  t270 = (v4693 & 0x3fffffff)
  t271 = extract<31:0>(v4712)
  t272 = (v4719 & 0x3fffffff)
  t273 = (extract<31:0>(v4732) & 0x4d6aef6)
  t274 = (v4702 - v4667)
  t275 = (v4667 - v4628)
  t276 = ((extract<31:0>(v4712) + 0x26b577b) + zext<?>(v4766))
  t277 = (v4772 - v4739)
  t278 = (v4783 - extract<31:0>(v4762))
  t279 = (v4792 & 0x3fffffff)
  t280 = (v4772 & 0x3fffffff)
  t281 = (v4739 | extract<31:0>(v4762))
  t282 = (v4817 - v4848)
  t283 = (v4848 - v4722)
  t284 = (((extract<7:0>(v4827) + zext<?>(v4899)) - (((((~(v4875) & ~(v4879)) == 1) ? 0x1 : 0x0) | ((((~(v4756) & ~(v4760)) == 1) ? 0x1 : 0x0) & ((v4862 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v4834) & 0x4))) + 0x2)
  t285 = zext<?>(v4929)
  t286 = extract<63:56>(v5009)
  t287 = extract<55:48>(v5009)
  t288 = extract<47:40>(v5009)
  t289 = extract<39:32>(v5009)
  t290 = extract<31:24>(v5009)
  t291 = extract<23:16>(v5009)
  t292 = extract<15:8>(v5009)
  t293 = extract<63:56>(v4423)
  t294 = extract<55:48>(v4423)
  t295 = extract<47:40>(v4423)
  t296 = extract<39:32>(v4423)
  t297 = extract<31:24>(v4310)
  t298 = extract<23:16>(v4310)
  t299 = extract<15:8>(v4310)
  t300 = extract<63:56>(v5192)
  t301 = extract<55:48>(v5192)
  t302 = extract<47:40>(v5192)
  t303 = extract<39:32>(v5192)
  t304 = extract<31:24>(v5192)
  t305 = extract<23:16>(v5192)
  t306 = extract<15:8>(v5192)
  t307 = extract<63:56>(v5211)
  t308 = extract<55:48>(v5211)
  t309 = extract<47:40>(v5211)
  t310 = extract<39:32>(v5211)
  t311 = extract<31:24>(v5211)
  t312 = extract<23:16>(v5211)
  t313 = extract<15:8>(v5211)
  t314 = extract<63:56>(v5267)
  t315 = extract<55:48>(v5267)
  t316 = extract<47:40>(v5267)
  t317 = extract<39:32>(v5267)
  t318 = extract<31:24>(v5267)
  t319 = extract<23:16>(v5267)
  t320 = extract<15:8>(v5267)
  t321 = extract<63:56>(v5803)
  t322 = extract<55:48>(v5803)
  t323 = extract<47:40>(v5803)
  t324 = extract<39:32>(v5803)
  t325 = extract<31:24>(v5803)
  t326 = extract<23:16>(v5803)
  t327 = extract<15:8>(v5803)
  t328 = extract<63:56>(v5818)
  t329 = extract<55:48>(v5818)
  t330 = extract<47:40>(v5818)
  t331 = extract<39:32>(v5818)
  t332 = extract<31:24>(v5818)
  t333 = extract<23:16>(v5818)
  t334 = extract<15:8>(v5818)
  t335 = extract<63:56>(v5831)
  t336 = extract<55:48>(v5831)
  t337 = extract<47:40>(v5831)
  t338 = extract<39:32>(v5831)
  t339 = extract<31:24>(v5831)
  t340 = extract<23:16>(v5831)
  t341 = extract<15:8>(v5831)
  t342 = extract<63:56>(v5089)
  t343 = extract<55:48>(v5089)
  t344 = extract<47:40>(v5089)
  t345 = extract<39:32>(v5089)
  t346 = extract<31:24>(v5089)
  t347 = extract<23:16>(v5089)
  t348 = extract<15:8>(v5089)
  t349 = extract<63:56>(v5855)
  t350 = extract<55:48>(v5855)
  t351 = extract<47:40>(v5855)
  t352 = extract<39:32>(v5855)
  t353 = extract<31:24>(v5855)
  t354 = extract<23:16>(v5855)
  t355 = extract<15:8>(v5855)
  t356 = extract<63:56>(v5980)
  t357 = extract<55:48>(v5980)
  t358 = extract<47:40>(v5980)
  t359 = extract<39:32>(v5980)
  t360 = extract<31:24>(v5980)
  t361 = extract<23:16>(v5980)
  t362 = extract<15:8>(v5980)
  t363 = extract<63:56>(v6244)
  t364 = extract<55:48>(v6244)
  t365 = extract<47:40>(v6244)
  t366 = extract<39:32>(v6244)
  t367 = extract<31:24>(v6244)
  t368 = extract<23:16>(v6244)
  t369 = extract<15:8>(v6244)
  t370 = extract<63:56>(v6252)
  t371 = extract<55:48>(v6252)
  t372 = extract<47:40>(v6252)
  t373 = extract<39:32>(v6252)
  t374 = extract<31:24>(v6252)
  t375 = extract<23:16>(v6252)
  t376 = extract<15:8>(v6252)
  t377 = extract<63:56>(v6284)
  t378 = extract<55:48>(v6284)
  t379 = extract<47:40>(v6284)
  t380 = extract<39:32>(v6284)
  t381 = extract<31:24>(v6284)
  t382 = extract<23:16>(v6284)
  t383 = extract<15:8>(v6284)
  t384 = extract<63:56>(v6282)
  t385 = extract<55:48>(v6282)
  t386 = extract<47:40>(v6282)
  t387 = extract<39:32>(v6282)
  t388 = extract<31:24>(v6282)
  t389 = extract<23:16>(v6282)
  t390 = extract<15:8>(v6282)
  t391 = extract<63:56>(v6288)
  t392 = extract<55:48>(v6288)
  t393 = extract<47:40>(v6288)
  t394 = extract<39:32>(v6288)
  t395 = extract<31:24>(v6288)
  t396 = extract<23:16>(v6288)
  t397 = extract<15:8>(v6288)
  t398 = extract<7:0>(v6464)
  t399 = (0x2 * extract<7:0>(v6464))
  t400 = (0x3 * extract<7:0>(v6464))
  t401 = (0x4 * extract<7:0>(v6464))
  t402 = (0x5 * extract<7:0>(v6464))
  t403 = (0x6 * extract<7:0>(v6464))
  t404 = (0x7 * extract<7:0>(v6464))
  t405 = (0x8 * extract<7:0>(v6464))
  t406 = (0x9 * extract<7:0>(v6464))
  t407 = (0xa * extract<7:0>(v6464))
  t408 = (0xb * extract<7:0>(v6464))
  t409 = (0xc * extract<7:0>(v6464))
  t410 = (0xd * extract<7:0>(v6464))
  t411 = (0xe * extract<7:0>(v6464))
  t412 = (0xf * extract<7:0>(v6464))
  t413 = (0x10 * extract<7:0>(v6464))
  t414 = (0x11 * extract<7:0>(v6464))
  t415 = (0x12 * extract<7:0>(v6464))
  t416 = (0x13 * extract<7:0>(v6464))
  t417 = (0x14 * extract<7:0>(v6464))
  t418 = (0x15 * extract<7:0>(v6464))
  t419 = (0x16 * extract<7:0>(v6464))
  t420 = (0x17 * extract<7:0>(v6464))
  t421 = (0x18 * extract<7:0>(v6464))
  t422 = (0x19 * extract<7:0>(v6464))
  t423 = (0x1a * extract<7:0>(v6464))
  t424 = (0x1b * extract<7:0>(v6464))
  t425 = (0x1c * extract<7:0>(v6464))
  t426 = (0x1d * extract<7:0>(v6464))
  t427 = (0x1e * extract<7:0>(v6464))
  t428 = (0x1f * extract<7:0>(v6464))
  t429 = (0x20 * extract<7:0>(v6464))
  t430 = (0x21 * extract<7:0>(v6464))
  t431 = (0x22 * extract<7:0>(v6464))
  t432 = (0x23 * extract<7:0>(v6464))
  t433 = (0x24 * extract<7:0>(v6464))
  t434 = (0x25 * extract<7:0>(v6464))
  t435 = (0x26 * extract<7:0>(v6464))
  t436 = (0x27 * extract<7:0>(v6464))
  t437 = (0x28 * extract<7:0>(v6464))
  t438 = (0x29 * extract<7:0>(v6464))
  t439 = (0x2a * extract<7:0>(v6464))
  t440 = (0x2b * extract<7:0>(v6464))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141fb0ce3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d5039d: mov rbp, rsp
    rbp = v2770;

    // 0x140d503a7: mov r13, r12
    r13 = v2673;

    // 0x140d503aa: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x140d503b2: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140d503c1: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x140d503c9: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140d5040a: imul rax, rdx
    rax = v2861;

    // 0x140d50452: imul rdi, rsi
    rdi = v2933;

    // 0x140d50459: mov r14, r11
    r14 = v2794;

    // 0x140d50497: imul rdi, rsi
    rdi = v3021;

    // 0x140d504bf: mov r8, rbx
    r8 = v2809;

    // 0x140d504c2: xor r8, rax
    r8 = v3070;

    // 0x140d504c9: mov rcx, r8
    rcx = v3081;

    // 0x140d504d0: mov rdi, r8
    rdi = v3081;

    // 0x140d504e4: mov r10, rbx
    r10 = v2809;

    // 0x140d504e7: xor r10, r9
    r10 = v3110;

    // 0x140d504ee: mov rcx, r10
    rcx = v3121;

    // 0x140d504f5: mov r11, r10
    r11 = v3121;

    // 0x140d50517: mov r9, rbx
    r9 = v2809;

    // 0x140d5051a: xor r9, r8
    r9 = v3172;

    // 0x140d50521: mov rcx, r9
    rcx = v3183;

    // 0x140d50528: mov rax, r9
    rax = v3183;

    // 0x140d50546: mov r9, rbx
    r9 = v2809;

    // 0x140d50549: xor r9, r8
    r9 = v3230;

    // 0x140d50550: mov rcx, r9
    rcx = v3241;

    // 0x140d50557: mov r10, r9
    r10 = v3241;

    // 0x140d50596: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x140d5059b: add r8, rax
    r8 = t1;

    // 0x140d505cd: mov r10, rbx
    r10 = v2809;

    // 0x140d505d0: xor r10, r9
    r10 = v3392;

    // 0x140d505d7: mov rcx, r10
    rcx = v3403;

    // 0x140d505de: mov r11, r10
    r11 = v3403;

    // 0x140d5060a: mov r12, rcx
    r12 = v3464;

    // 0x140d5061e: mov r10, rbx
    r10 = v2809;

    // 0x140d50621: xor r10, r9
    r10 = v3484;

    // 0x140d50628: mov rcx, r10
    rcx = v3495;

    // 0x140d5062f: mov r8, r10
    r8 = v3495;

    // 0x140d50643: mov r14, rbx
    r14 = v2809;

    // 0x140d50646: xor r14, r11
    r14 = v3524;

    // 0x140d5064d: mov rcx, r14
    rcx = v3535;

    // 0x140d50654: mov rdi, r14
    rdi = v3535;

    // 0x140d50686: mov r9, rbx
    r9 = v2809;

    // 0x140d50689: xor r9, r8
    r9 = v3602;

    // 0x140d50690: mov rcx, r9
    rcx = v3613;

    // 0x140d50697: mov r11, r9
    r11 = v3613;

    // 0x140d506d4: sub r9, rax
    r9 = v3704;

    // 0x140d506d7: imul r9, r8
    r9 = v3706;

    // 0x140d506ec: mov r11, rbx
    r11 = v2809;

    // 0x140d506f3: xor r11, r10
    r11 = v3727;

    // 0x140d506fa: mov rcx, r11
    rcx = v3749;

    // 0x140d50701: mov r14, r11
    r14 = v3749;

    // 0x140d50708: shr r14, cl
    r14 = v3764;

    // 0x140d5073f: mov r8, rbx
    r8 = v2809;

    // 0x140d50742: xor r8, rdx
    r8 = v3826;

    // 0x140d50749: mov rcx, r8
    rcx = v3837;

    // 0x140d50750: mov r10, r8
    r10 = v3837;

    // 0x140d50768: add r9, rax
    r9 = v3714;

    // 0x140d5076b: mov rdi, r10
    rdi = v3877;

    // 0x140d50771: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x140d50778: mov rbx, r13
    rbx = v2792;

    // 0x140d50785: mov r10, rax
    r10 = v3913;

    // 0x140d50788: xor r10, r8
    r10 = t2;

    // 0x140d5078b: imul r10, r8
    r10 = t3;

    // 0x140d5078f: mov rcx, r10
    rcx = v3928;

    // 0x140d50792: shr rcx, 0x3c
    rcx = t4;

    // 0x140d50796: mov r13, r10
    r13 = v3928;

    // 0x140d50799: shr r13, 0x20
    r13 = t5;

    // 0x140d5079d: shr r13, cl
    r13 = t6;

    // 0x140d507c2: sub rdi, rdx
    rdi = v3984;

    // 0x140d507c5: xor r13, r10
    r13 = t7;

    // 0x140d507c8: imul r13, r8
    r13 = t8;

    // 0x140d507d6: mov r10, rax
    r10 = v3913;

    // 0x140d507d9: xor r10, r8
    r10 = t9;

    // 0x140d507dc: imul r10, r8
    r10 = t10;

    // 0x140d507e0: mov rcx, r10
    rcx = v4022;

    // 0x140d507e3: shr rcx, 0x3c
    rcx = t11;

    // 0x140d507e7: mov r11, r10
    r11 = v4022;

    // 0x140d507ea: shr r11, 0x20
    r11 = t12;

    // 0x140d507ee: shr r11, cl
    r11 = t13;

    // 0x140d507f1: xor r11, r10
    r11 = t14;

    // 0x140d507f4: imul r11, r8
    r11 = t15;

    // 0x140d507f8: xor r11, r13
    r11 = t16;

    // 0x140d50805: xor r8, r11
    r8 = t17;

    // 0x140d50812: mov r11, rax
    r11 = v3913;

    // 0x140d50815: xor r11, r10
    r11 = t18;

    // 0x140d50818: imul r11, r10
    r11 = t19;

    // 0x140d5081c: mov rcx, r11
    rcx = v4089;

    // 0x140d5081f: shr rcx, 0x3c
    rcx = t20;

    // 0x140d50823: mov r14, r11
    r14 = v4089;

    // 0x140d50826: shr r14, 0x20
    r14 = t21;

    // 0x140d5082a: shr r14, cl
    r14 = t22;

    // 0x140d5082d: xor r14, r11
    r14 = t23;

    // 0x140d50830: imul r14, r10
    r14 = t24;

    // 0x140d50834: xor r14, r13
    r14 = t25;

    // 0x140d50841: xor rcx, r14
    rcx = t26;

    // 0x140d50852: imul rdi, r10
    rdi = v3992;

    // 0x140d50856: or rcx, r8
    rcx = t27;

    // 0x140d50859: sete r8b
    r8 = t28;

    // 0x140d5085d: and r8b, sil
    r8 = t29;

    // 0x140d5086a: mov r10, rax
    r10 = v3913;

    // 0x140d5086d: xor r10, rsi
    r10 = t30;

    // 0x140d50870: imul r10, rsi
    r10 = t31;

    // 0x140d50874: mov rcx, r10
    rcx = v4198;

    // 0x140d50877: shr rcx, 0x3c
    rcx = t32;

    // 0x140d5087b: mov r11, r10
    r11 = v4198;

    // 0x140d5087e: shr r11, 0x20
    r11 = t33;

    // 0x140d50882: shr r11, cl
    r11 = t34;

    // 0x140d50885: xor r11, r10
    r11 = t35;

    // 0x140d50888: imul r11, rsi
    r11 = t36;

    // 0x140d5088c: xor r11, r13
    r11 = t37;

    // 0x140d5089e: sete sil
    rsi = t38;

    // 0x140d508a2: mov r14, rsi
    r14 = v4262;

    // 0x140d508af: mov r10, rax
    r10 = v3913;

    // 0x140d508b2: xor r10, rsi
    r10 = t39;

    // 0x140d508b5: imul r10, rsi
    r10 = t40;

    // 0x140d508b9: mov rcx, r10
    rcx = v4277;

    // 0x140d508bc: shr rcx, 0x3c
    rcx = t41;

    // 0x140d508c0: mov r11, r10
    r11 = v4277;

    // 0x140d508c3: shr r11, 0x20
    r11 = t42;

    // 0x140d508c7: shr r11, cl
    r11 = t43;

    // 0x140d508ca: movzx ecx, r8b
    rcx = t44;

    // 0x140d508ce: and r14d, ecx
    r14 = t45;

    // 0x140d508d1: xor r11, r10
    r11 = t46;

    // 0x140d508d4: imul r11, rsi
    r11 = t47;

    // 0x140d508d8: xor r11, r13
    r11 = t48;

    // 0x140d508db: sub r11, r9
    r11 = t49;

    // 0x140d508de: sub r11, rdx
    r11 = v4336;

    // 0x140d508e1: sub r11, rdi
    r11 = t50;

    // 0x140d508ee: add rcx, r11
    rcx = t51;

    // 0x140d508f1: mov r15, rbx
    r15 = v3915;

    // 0x140d508f4: mov rsi, qword ptr [rbx]
    rsi = v2710;

    // 0x140d508fe: add r9, rdx
    r9 = v4385;

    // 0x140d50911: imul rcx, r14
    rcx = t52;

    // 0x140d50915: mov r13, r14
    r13 = v4311;

    // 0x140d50918: add rdx, rcx
    rdx = t53;

    // 0x140d50929: and rcx, rax
    rcx = t54;

    // 0x140d5092c: add rcx, rcx
    rcx = t55;

    // 0x140d50939: add rdx, rax
    rdx = t56;

    // 0x140d5093c: mov rsi, rdx
    rsi = v4463;

    // 0x140d5093f: sub rdx, rcx
    rdx = t57;

    // 0x140d5094c: mov r8, rax
    r8 = v3913;

    // 0x140d5094f: and r8, rdi
    r8 = t58;

    // 0x140d50952: and rsi, rdi
    rsi = t59;

    // 0x140d50955: mov rcx, rax
    rcx = v3913;

    // 0x140d50958: shr rcx, 0x25
    rcx = t60;

    // 0x140d5095c: mov r9, rax
    r9 = v3913;

    // 0x140d5095f: shr r9, 0x24
    r9 = t61;

    // 0x140d50963: and r9d, 0x5285eb7
    r9 = t62;

    // 0x140d5096d: adc ecx, 0
    rcx = t63;

    // 0x140d50970: and rdx, rdi
    rdx = t64;

    // 0x140d50976: sbb ecx, r9d
    rcx = t65;

    // 0x140d50979: add ecx, 0x2942f5b
    rcx = t66;

    // 0x140d5097f: shl rcx, 0x25
    rcx = t67;

    // 0x140d50983: or rcx, rdx
    rcx = t68;

    // 0x140d50986: mov rdx, r12
    rdx = v3819;

    // 0x140d50989: or rdx, qword ptr [rbp - 0x38]
    rdx = v3686;

    // 0x140d50991: mov r12, qword ptr [rbx + 8]
    r12 = v2048;

    // 0x140d50995: sub r12, rcx
    r12 = t69;

    // 0x140d50998: imul rdx, r12
    rdx = v4611;

    // 0x140d509a1: mov r11d, eax
    r11 = t70;

    // 0x140d509a4: and r11d, ebx
    r11 = t71;

    // 0x140d509ad: mov esi, eax
    rsi = t72;

    // 0x140d509af: and esi, r14d
    rsi = t73;

    // 0x140d509b2: add esi, esi
    rsi = t74;

    // 0x140d509b4: add r14d, eax
    r14 = t75;

    // 0x140d509b7: and r14d, ebx
    r14 = t76;

    // 0x140d509ba: neg esi
    rsi = t77;

    // 0x140d509bc: add esi, eax
    rsi = t78;

    // 0x140d509be: add esi, 0x11c28307
    rsi = t79;

    // 0x140d509c4: and esi, ebx
    rsi = t80;

    // 0x140d509c6: mov rdi, rax
    rdi = v3913;

    // 0x140d509c9: shr rdi, 0x1e
    rdi = t81;

    // 0x140d509cd: mov r8d, edi
    r8 = t82;

    // 0x140d509d0: and r8d, ebx
    r8 = t83;

    // 0x140d509d3: mov r10, rax
    r10 = v3913;

    // 0x140d509d6: shr r10, 0x1d
    r10 = t84;

    // 0x140d509da: and r10d, 0x4d6aef6
    r10 = t85;

    // 0x140d509e7: seta r9b
    r9 = t86;

    // 0x140d509ee: adc edi, 0x26b577b
    rdi = t87;

    // 0x140d509f4: mov r11d, edi
    r11 = t87;

    // 0x140d509f7: sub r11d, r10d
    r11 = t88;

    // 0x140d509fa: sub r11d, r9d
    r11 = t89;

    // 0x140d509fd: mov r14d, r11d
    r14 = t89;

    // 0x140d50a00: shl r11, 0x1e
    r11 = t90;

    // 0x140d50a04: or rsi, r11
    rsi = t91;

    // 0x140d50a07: and r14d, ebx
    r14 = t92;

    // 0x140d50a0a: mov r11, rax
    r11 = v3913;

    // 0x140d50a0d: shr r11, 0x3c
    r11 = t93;

    // 0x140d50a11: shr rax, 0x3b
    rax = t94;

    // 0x140d50a15: and al, 4
    rax = t95;

    // 0x140d50a17: and edi, ebx
    rdi = t96;

    // 0x140d50a19: or r10d, r9d
    r10 = t97;

    // 0x140d50a1c: sete r10b
    r10 = t98;

    // 0x140d50a20: and r9b, r10b
    r9 = t99;

    // 0x140d50a26: seta r10b
    r10 = t100;

    // 0x140d50a2a: or r10b, r9b
    r10 = t101;

    // 0x140d50a2d: or r10b, al
    r10 = t102;

    // 0x140d50a33: adc r11b, 0
    r11 = t103;

    // 0x140d50a37: sub r11b, r10b
    r11 = t104;

    // 0x140d50a3a: add r11b, 2
    r11 = t105;

    // 0x140d50a3e: movzx eax, r11b
    rax = t106;

    // 0x140d50a42: shl rax, 0x3c
    rax = t107;

    // 0x140d50a50: and rsi, rdi
    rsi = t108;

    // 0x140d50a53: sub rsi, rcx
    rsi = t109;

    // 0x140d50a56: add rsi, rax
    rsi = t110;

    // 0x140d50a59: lea rax, [rdx + rcx]
    rax = t111;

    // 0x140d50a5d: sub rsi, rdx
    rsi = t112;

    // 0x140d50a60: sub r12, rdx
    r12 = t113;

    // 0x140d50a63: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4154;

    // 0x140d50a67: imul rsi, rdi
    rsi = v4967;

    // 0x140d50a6b: add rax, rsi
    rax = t114;

    // 0x140d50a6e: sub r12, rsi
    r12 = t115;

    // 0x140d50a71: imul r12, r13
    r12 = t116;

    // 0x140d50a75: add r12, rax
    r12 = t117;

    // 0x140d50a8a: mov r8, r15
    r8 = v4370;

    // 0x140d50a8d: mov rcx, qword ptr [r15 + 0x150]
    rcx = v2403;

    // 0x140d50a94: mov r15, qword ptr [rbp - 0x60]
    r15 = v2809;

    // 0x140d50a9b: sub rcx, rdx
    rcx = v5040;

    // 0x140d50a9e: mov r12, rdi
    r12 = v4983;

    // 0x140d50aa1: or r12, r13
    r12 = t118;

    // 0x140d50aa4: mov r10, r13
    r10 = v4423;

    // 0x140d50aab: mov r9, qword ptr [rbp - 0x28]
    r9 = v4591;

    // 0x140d50aaf: or r12, r9
    r12 = t119;

    // 0x140d50ab2: imul r12, rcx
    r12 = t120;

    // 0x140d50ab6: add r12, rdx
    r12 = v5085;

    // 0x140d50ac3: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2811;

    // 0x140d50aca: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3329;

    // 0x140d50ace: sub rsi, rcx
    rsi = t121;

    // 0x140d50ad4: mov r13, qword ptr [r8 + 0x158]
    r13 = v2059;

    // 0x140d50adf: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3308;

    // 0x140d50ae3: add rdx, r13
    rdx = t122;

    // 0x140d50ae6: sub rdx, rcx
    rdx = t123;

    // 0x140d50af6: or rcx, r10
    rcx = v5063;

    // 0x140d50af9: imul rsi, rcx
    rsi = t124;

    // 0x140d50afd: imul rdx, rcx
    rdx = t125;

    // 0x140d50b01: add rsi, rax
    rsi = t126;

    // 0x140d50b08: add rdx, rax
    rdx = t127;

    // 0x140d50b14: mov r14, r15
    r14 = v5042;

    // 0x140d50b1a: mov rsi, r15
    rsi = v5042;

    // 0x140d50b24: mov r8, qword ptr [r8 + 0x170]
    r8 = v2049;

    // 0x140d50b2b: sub r8, r13
    r8 = t128;

    // 0x140d50b2e: imul r9, r8
    r9 = v5259;

    // 0x140d50b36: add r13, r9
    r13 = t129;

    // 0x140d50b40: mov r9, rdi
    r9 = v5290;

    // 0x140d50b52: add r9, rax
    r9 = v5303;

    // 0x140d50b5c: mov r10, rax
    r10 = v5326;

    // 0x140d50b63: add r10, r9
    r10 = v5318;

    // 0x140d50bd4: mov rax, rcx
    rax = v5356;

    // 0x140d50bf6: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2974;

    // 0x140d50bfd: mov r9, qword ptr [rbp - 0x90]
    r9 = v3051;

    // 0x140d50c82: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4425;

    // 0x140d50c86: mov rax, qword ptr [rbp - 0x40]
    rax = v5038;

    // 0x140d50c8d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5009;

    // 0x140d50c95: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5192;

    // 0x140d50ca4: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5211;

    // 0x140d50caf: mov r12, rax
    r12 = v5805;

    // 0x140d50cda: sub rdx, r13
    rdx = t130;

    // 0x140d50cdd: add rdx, rax
    rdx = t131;

    // 0x140d50ce0: sub r8, qword ptr [rbp - 0x10]
    r8 = t132;

    // 0x140d50ce4: mov r9, qword ptr [rbp - 0x30]
    r9 = v4154;

    // 0x140d50ce8: imul rdx, r9
    rdx = v5936;

    // 0x140d50cec: add r13, rdx
    r13 = t133;

    // 0x140d50cef: sub r8, rdx
    r8 = t134;

    // 0x140d50cf2: mov r10, qword ptr [rbp - 0x48]
    r10 = v4423;

    // 0x140d50cf6: imul r8, r10
    r8 = t135;

    // 0x140d50cfa: add r8, r13
    r8 = t136;

    // 0x140d50d0f: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3348;

    // 0x140d50d19: imul rax, qword ptr [rbp - 0x38]
    rax = v6003;

    // 0x140d50d1e: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3877;

    // 0x140d50d28: mov rsi, rcx
    rsi = v6025;

    // 0x140d50d51: add rax, rcx
    rax = v6067;

    // 0x140d50d66: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3464;

    // 0x140d50d89: add rdx, rcx
    rdx = v6108;

    // 0x140d50d8c: imul rdx, qword ptr [rbp - 0x28]
    rdx = v6110;

    // 0x140d50da1: imul rsi, r9
    rsi = v6132;

    // 0x140d50da8: imul rcx, r10
    rcx = t137;

    // 0x140d50dac: add rax, qword ptr [rbp - 0xa8]
    rax = v2796;

    // 0x140d50db9: add rax, rcx
    rax = t138;

    // 0x140d50dc6: add rcx, rax
    rcx = t139;

    // 0x140d50dc9: add rcx, rdi
    rcx = t140;

    // 0x140d50dd3: pop rbp
    rbp = v2057;

    // 0x1403a0007: mov rsp, r12
    rsp = v5868;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5818;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5831;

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
    rax = v2406;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v5089;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v5855;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5980;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14024706f: mov rsi, r8
    rsi = v6238;

    // 0x140247072: mov rax, rcx
    rax = v6232;

    // 0x140247075: movabs r8, 0x52ace1b7ea6d7f45
    r8 = 0x52ace1b7ea6d7f45;

    // 0x14024707f: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140247089: mov r10, rcx
    r10 = v6232;

    // 0x14024708c: imul r10, r9
    r10 = t141;

    // 0x140247090: mov rbx, r10
    rbx = v6376;

    // 0x140247093: shr rbx, 0x20
    rbx = t142;

    // 0x140247097: mov rcx, r10
    rcx = v6376;

    // 0x14024709a: shr rcx, 0x3c
    rcx = t143;

    // 0x14024709e: shr rbx, cl
    rbx = t144;

    // 0x1402470a1: xor rbx, r10
    rbx = t145;

    // 0x1402470a4: imul rbx, r9
    rbx = t146;

    // 0x1402470a8: xor rbx, rax
    rbx = t147;

    // 0x1402470ae: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x1402470c1: imul rcx, rbx
    rcx = t148;

    // 0x1402470cf: xor rdi, rax
    rdi = t149;

    // 0x1402470d2: xor rdi, rcx
    rdi = t150;

    // 0x1402470d5: imul rbx, r8
    rbx = t151;

    // 0x1402470e0: sub rax, rbx
    rax = t152;

    // 0x1402470e3: mov rcx, rdi
    rcx = v6451;

    // 0x1402470e6: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t153;
    *(uint8_t*)0x7fff001fee4e = t154;
    *(uint8_t*)0x7fff001fee4d = t155;
    *(uint8_t*)0x7fff001fee4c = t156;
    *(uint8_t*)0x7fff001fee4b = t157;
    *(uint8_t*)0x7fff001fee4a = t158;
    *(uint8_t*)0x7fff001fee49 = t159;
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
    *(uint8_t*)0x7fff001fee77 = t160;
    *(uint8_t*)0x7fff001fee76 = t161;
    *(uint8_t*)0x7fff001fee75 = t162;
    *(uint8_t*)0x7fff001fee74 = t163;
    *(uint8_t*)0x7fff001fee73 = t164;
    *(uint8_t*)0x7fff001fee72 = t165;
    *(uint8_t*)0x7fff001fee71 = t166;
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
    *(uint8_t*)0x7fff001fee97 = t167;
    *(uint8_t*)0x7fff001fee96 = t168;
    *(uint8_t*)0x7fff001fee95 = t169;
    *(uint8_t*)0x7fff001fee94 = t170;
    *(uint8_t*)0x7fff001fee93 = t171;
    *(uint8_t*)0x7fff001fee92 = t172;
    *(uint8_t*)0x7fff001fee91 = t173;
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
    *(uint8_t*)0x7fff001feecf = t174;
    *(uint8_t*)0x7fff001feece = t175;
    *(uint8_t*)0x7fff001feecd = t176;
    *(uint8_t*)0x7fff001feecc = t177;
    *(uint8_t*)0x7fff001feecb = t178;
    *(uint8_t*)0x7fff001feeca = t179;
    *(uint8_t*)0x7fff001feec9 = t180;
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
    *(uint8_t*)0x7fff001fee27 = t181;
    *(uint8_t*)0x7fff001fee26 = t182;
    *(uint8_t*)0x7fff001fee25 = t183;
    *(uint8_t*)0x7fff001fee24 = t184;
    *(uint8_t*)0x7fff001fee23 = t185;
    *(uint8_t*)0x7fff001fee22 = t186;
    *(uint8_t*)0x7fff001fee21 = t187;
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
    *(uint8_t*)0x7fff001fef2f = t188;
    *(uint8_t*)0x7fff001fef2e = t189;
    *(uint8_t*)0x7fff001fef2d = t190;
    *(uint8_t*)0x7fff001fef2c = t191;
    *(uint8_t*)0x7fff001fef2b = t192;
    *(uint8_t*)0x7fff001fef2a = t193;
    *(uint8_t*)0x7fff001fef29 = t194;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t195;
    *(uint8_t*)0x7fff001fef3e = t196;
    *(uint8_t*)0x7fff001fef3d = t197;
    *(uint8_t*)0x7fff001fef3c = t198;
    *(uint8_t*)0x7fff001fef3b = t199;
    *(uint8_t*)0x7fff001fef3a = t200;
    *(uint8_t*)0x7fff001fef39 = t201;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t202;
    *(uint8_t*)0x7fff001fef46 = t203;
    *(uint8_t*)0x7fff001fef45 = t204;
    *(uint8_t*)0x7fff001fef44 = t205;
    *(uint8_t*)0x7fff001fef43 = t206;
    *(uint8_t*)0x7fff001fef42 = t207;
    *(uint8_t*)0x7fff001fef41 = t208;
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
    *(uint8_t*)0x7fff001fef67 = t209;
    *(uint8_t*)0x7fff001fef66 = t210;
    *(uint8_t*)0x7fff001fef65 = t211;
    *(uint8_t*)0x7fff001fef64 = t212;
    *(uint8_t*)0x7fff001fef63 = t213;
    *(uint8_t*)0x7fff001fef62 = t214;
    *(uint8_t*)0x7fff001fef61 = t215;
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
    *(uint8_t*)0x7fff001fef97 = t216;
    *(uint8_t*)0x7fff001fef96 = t217;
    *(uint8_t*)0x7fff001fef95 = t218;
    *(uint8_t*)0x7fff001fef94 = t219;
    *(uint8_t*)0x7fff001fef93 = t220;
    *(uint8_t*)0x7fff001fef92 = t221;
    *(uint8_t*)0x7fff001fef91 = t222;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t223;
    *(uint8_t*)0x7fff001fef9e = t224;
    *(uint8_t*)0x7fff001fef9d = t225;
    *(uint8_t*)0x7fff001fef9c = t226;
    *(uint8_t*)0x7fff001fef9b = t227;
    *(uint8_t*)0x7fff001fef9a = t228;
    *(uint8_t*)0x7fff001fef99 = t229;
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
    *(uint8_t*)0x7fff001fefb7 = t230;
    *(uint8_t*)0x7fff001fefb6 = t231;
    *(uint8_t*)0x7fff001fefb5 = t232;
    *(uint8_t*)0x7fff001fefb4 = t233;
    *(uint8_t*)0x7fff001fefb3 = t234;
    *(uint8_t*)0x7fff001fefb2 = t235;
    *(uint8_t*)0x7fff001fefb1 = t236;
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

    // 0x1404325f6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141fb0cf4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141fb0d05: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140d5039c: push rbp
    *(uint8_t*)0x7fff001fee37 = t209;
    *(uint8_t*)0x7fff001fee36 = t210;
    *(uint8_t*)0x7fff001fee35 = t211;
    *(uint8_t*)0x7fff001fee34 = t212;
    *(uint8_t*)0x7fff001fee33 = t213;
    *(uint8_t*)0x7fff001fee32 = t214;
    *(uint8_t*)0x7fff001fee31 = t215;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d503ba: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2796;

    // 0x140d503ea: cmp r15, rax
    *(bytes<0>*)<sym> = 0x8e2c93a532db7fb2;

    // 0x140d50418: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3a89ab694a45e05d;

    // 0x140d5042b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3a89ab694a45e05e;

    // 0x140d5045c: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v2794;

    // 0x140d50466: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x9b;
    *(uint8_t*)0x7fff001fed96 = 0x7f;
    *(uint8_t*)0x7fff001fed95 = 0xa5;
    *(uint8_t*)0x7fff001fed94 = 0x47;
    *(uint8_t*)0x7fff001fed93 = 0xab;
    *(uint8_t*)0x7fff001fed92 = 0x94;
    *(uint8_t*)0x7fff001fed91 = 0xf9;
    *(uint64_t*)0x7fff001fed90 = v2974;

    // 0x140d504ae: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x24;
    *(uint8_t*)0x7fff001feda1 = 0x70;
    *(uint64_t*)0x7fff001feda0 = v3051;

    // 0x140d50592: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3308;

    // 0x140d5059e: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t237;
    *(uint8_t*)0x7fff001fee1e = t238;
    *(uint8_t*)0x7fff001fee1d = t239;
    *(uint8_t*)0x7fff001fee1c = t240;
    *(uint8_t*)0x7fff001fee1b = t241;
    *(uint8_t*)0x7fff001fee1a = t242;
    *(uint8_t*)0x7fff001fee19 = t243;
    *(uint64_t*)0x7fff001fee18 = v3329;

    // 0x140d505a5: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0xf6;
    *(uint8_t*)0x7fff001fed9e = 0x9b;
    *(uint8_t*)0x7fff001fed9d = 0xe3;
    *(uint8_t*)0x7fff001fed9c = 0x33;
    *(uint8_t*)0x7fff001fed9b = 0x8c;
    *(uint8_t*)0x7fff001fed9a = 0x1b;
    *(uint8_t*)0x7fff001fed99 = 0xf5;
    *(uint64_t*)0x7fff001fed98 = v3348;

    // 0x140d505fc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc35d4689d274e2ce;

    // 0x140d5060d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3464;

    // 0x140d506bc: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0xfe;
    *(uint8_t*)0x7fff001fedde = 0x4a;
    *(uint8_t*)0x7fff001feddd = 0xf4;
    *(uint8_t*)0x7fff001feddc = 0xb9;
    *(uint8_t*)0x7fff001feddb = 0xde;
    *(uint8_t*)0x7fff001fedda = 0x61;
    *(uint8_t*)0x7fff001fedd9 = 0x36;
    *(uint64_t*)0x7fff001fedd8 = v2811;

    // 0x140d506c6: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3686;

    // 0x140d506ef: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2809;

    // 0x140d50722: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfd2f5c79577abd0a;

    // 0x140d50764: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0xf;
    *(uint8_t*)0x7fff001fedb6 = 0xfb;
    *(uint8_t*)0x7fff001fedb5 = 0x7e;
    *(uint8_t*)0x7fff001fedb4 = 0x9b;
    *(uint8_t*)0x7fff001fedb3 = 0xf6;
    *(uint8_t*)0x7fff001fedb2 = 0xb2;
    *(uint8_t*)0x7fff001fedb1 = 0x8;
    *(uint64_t*)0x7fff001fedb0 = v3877;

    // 0x140d507b1: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3819;

    // 0x140d5084e: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4154;

    // 0x140d5089b: cmp r11, rcx
    *(bytes<0>*)<sym> = t244;

    // 0x140d508ca: movzx ecx, r8b
    *(bytes<0>*)<sym> = t245;
    *(bytes<0>*)<sym> = t246;

    // 0x140d508ce: and r14d, ecx
    *(bytes<0>*)<sym> = t247;

    // 0x140d508f7: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x54;
    *(uint8_t*)0x7fff001fedbe = 0x52;
    *(uint8_t*)0x7fff001fedbd = 0x49;
    *(uint8_t*)0x7fff001fedbc = 0x88;
    *(uint8_t*)0x7fff001fedbb = 0x2;
    *(uint8_t*)0x7fff001fedba = 0xd2;
    *(uint8_t*)0x7fff001fedb9 = 0xc2;
    *(uint64_t*)0x7fff001fedb8 = v4372;

    // 0x140d5091b: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t248;
    *(uint8_t*)0x7fff001fedce = t249;
    *(uint8_t*)0x7fff001fedcd = t250;
    *(uint8_t*)0x7fff001fedcc = t251;
    *(uint8_t*)0x7fff001fedcb = t252;
    *(uint8_t*)0x7fff001fedca = t253;
    *(uint8_t*)0x7fff001fedc9 = t254;
    *(uint64_t*)0x7fff001fedc8 = v4425;

    // 0x140d50963: and r9d, 0x5285eb7
    *(bytes<0>*)<sym> = t255;

    // 0x140d5096a: cmp rsi, r8
    *(bytes<0>*)<sym> = t256;

    // 0x140d5096d: adc ecx, 0
    *(bytes<0>*)<sym> = t257;

    // 0x140d50973: cmp rsi, rdx
    *(bytes<0>*)<sym> = t258;

    // 0x140d50976: sbb ecx, r9d
    *(bytes<0>*)<sym> = t259;

    // 0x140d50979: add ecx, 0x2942f5b
    *(bytes<0>*)<sym> = t260;

    // 0x140d5098d: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4591;

    // 0x140d509a1: mov r11d, eax
    *(bytes<0>*)<sym> = t261;

    // 0x140d509a4: and r11d, ebx
    *(bytes<0>*)<sym> = t262;

    // 0x140d509ad: mov esi, eax
    *(bytes<0>*)<sym> = t261;

    // 0x140d509af: and esi, r14d
    *(bytes<0>*)<sym> = t263;

    // 0x140d509b2: add esi, esi
    *(bytes<0>*)<sym> = t264;

    // 0x140d509b4: add r14d, eax
    *(bytes<0>*)<sym> = t265;

    // 0x140d509b7: and r14d, ebx
    *(bytes<0>*)<sym> = t266;

    // 0x140d509ba: neg esi
    *(bytes<0>*)<sym> = t267;

    // 0x140d509bc: add esi, eax
    *(bytes<0>*)<sym> = t268;

    // 0x140d509be: add esi, 0x11c28307
    *(bytes<0>*)<sym> = t269;

    // 0x140d509c4: and esi, ebx
    *(bytes<0>*)<sym> = t270;

    // 0x140d509cd: mov r8d, edi
    *(bytes<0>*)<sym> = t271;

    // 0x140d509d0: and r8d, ebx
    *(bytes<0>*)<sym> = t272;

    // 0x140d509da: and r10d, 0x4d6aef6
    *(bytes<0>*)<sym> = t273;

    // 0x140d509e4: cmp esi, r14d
    *(bytes<0>*)<sym> = t274;

    // 0x140d509eb: cmp r14d, r11d
    *(bytes<0>*)<sym> = t275;

    // 0x140d509ee: adc edi, 0x26b577b
    *(bytes<0>*)<sym> = t276;

    // 0x140d509f7: sub r11d, r10d
    *(bytes<0>*)<sym> = t277;

    // 0x140d509fa: sub r11d, r9d
    *(bytes<0>*)<sym> = t278;

    // 0x140d50a07: and r14d, ebx
    *(bytes<0>*)<sym> = t279;

    // 0x140d50a17: and edi, ebx
    *(bytes<0>*)<sym> = t280;

    // 0x140d50a19: or r10d, r9d
    *(bytes<0>*)<sym> = t281;

    // 0x140d50a23: cmp r14d, edi
    *(bytes<0>*)<sym> = t282;

    // 0x140d50a30: cmp edi, r8d
    *(bytes<0>*)<sym> = t283;

    // 0x140d50a3e: movzx eax, r11b
    *(bytes<0>*)<sym> = t284;
    *(bytes<0>*)<sym> = t285;

    // 0x140d50a78: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t286;
    *(uint8_t*)0x7fff001fede6 = t287;
    *(uint8_t*)0x7fff001fede5 = t288;
    *(uint8_t*)0x7fff001fede4 = t289;
    *(uint8_t*)0x7fff001fede3 = t290;
    *(uint8_t*)0x7fff001fede2 = t291;
    *(uint8_t*)0x7fff001fede1 = t292;
    *(uint64_t*)0x7fff001fede0 = v5009;

    // 0x140d50aa7: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t293;
    *(uint8_t*)0x7fff001fedee = t294;
    *(uint8_t*)0x7fff001feded = t295;
    *(uint8_t*)0x7fff001fedec = t296;
    *(uint8_t*)0x7fff001fedeb = t297;
    *(uint8_t*)0x7fff001fedea = t298;
    *(uint8_t*)0x7fff001fede9 = t299;
    *(uint64_t*)0x7fff001fede8 = v4423;

    // 0x140d50adb: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v5038;

    // 0x140d50b04: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t300;
    *(uint8_t*)0x7fff001fee1e = t301;
    *(uint8_t*)0x7fff001fee1d = t302;
    *(uint8_t*)0x7fff001fee1c = t303;
    *(uint8_t*)0x7fff001fee1b = t304;
    *(uint8_t*)0x7fff001fee1a = t305;
    *(uint8_t*)0x7fff001fee19 = t306;
    *(uint64_t*)0x7fff001fee18 = v5192;

    // 0x140d50b0b: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t307;
    *(uint8_t*)0x7fff001fee16 = t308;
    *(uint8_t*)0x7fff001fee15 = t309;
    *(uint8_t*)0x7fff001fee14 = t310;
    *(uint8_t*)0x7fff001fee13 = t311;
    *(uint8_t*)0x7fff001fee12 = t312;
    *(uint8_t*)0x7fff001fee11 = t313;
    *(uint64_t*)0x7fff001fee10 = v5211;

    // 0x140d50b32: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t314;
    *(uint8_t*)0x7fff001fee26 = t315;
    *(uint8_t*)0x7fff001fee25 = t316;
    *(uint8_t*)0x7fff001fee24 = t317;
    *(uint8_t*)0x7fff001fee23 = t318;
    *(uint8_t*)0x7fff001fee22 = t319;
    *(uint8_t*)0x7fff001fee21 = t320;
    *(uint64_t*)0x7fff001fee20 = v5267;

    // 0x140d50b4e: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5303;

    // 0x140d50b99: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d50ba2: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d50bde: cmp qword ptr [rbp - 8], r9
    *(bytes<0>*)<sym> = v5303;

    // 0x140d50be6: cmp rcx, r9
    *(bytes<0>*)<sym> = v5356;

    // 0x140d50c04: mov qword ptr [rsi + rdi], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x24;
    *(uint8_t*)0x7fff001ff009 = 0x70;
    *(uint64_t*)0x7fff001ff008 = v5573;

    // 0x140d50c58: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d50c6a: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d50c74: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d50c80: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d50c8a: mov qword ptr [rax], rdi
    *(uint8_t*)0x7fff001fee47 = t321;
    *(uint8_t*)0x7fff001fee46 = t322;
    *(uint8_t*)0x7fff001fee45 = t323;
    *(uint8_t*)0x7fff001fee44 = t324;
    *(uint8_t*)0x7fff001fee43 = t325;
    *(uint8_t*)0x7fff001fee42 = t326;
    *(uint8_t*)0x7fff001fee41 = t327;
    *(uint64_t*)0x7fff001fee40 = v5803;

    // 0x140d50c91: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t328;
    *(uint8_t*)0x7fff001fee4e = t329;
    *(uint8_t*)0x7fff001fee4d = t330;
    *(uint8_t*)0x7fff001fee4c = t331;
    *(uint8_t*)0x7fff001fee4b = t332;
    *(uint8_t*)0x7fff001fee4a = t333;
    *(uint8_t*)0x7fff001fee49 = t334;
    *(uint64_t*)0x7fff001fee48 = v5818;

    // 0x140d50c99: mov qword ptr [rax + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t335;
    *(uint8_t*)0x7fff001fee76 = t336;
    *(uint8_t*)0x7fff001fee75 = t337;
    *(uint8_t*)0x7fff001fee74 = t338;
    *(uint8_t*)0x7fff001fee73 = t339;
    *(uint8_t*)0x7fff001fee72 = t340;
    *(uint8_t*)0x7fff001fee71 = t341;
    *(uint64_t*)0x7fff001fee70 = v5831;

    // 0x140d50c9d: mov qword ptr [rax + 0x150], r12
    *(uint8_t*)0x7fff001fef97 = t342;
    *(uint8_t*)0x7fff001fef96 = t343;
    *(uint8_t*)0x7fff001fef95 = t344;
    *(uint8_t*)0x7fff001fef94 = t345;
    *(uint8_t*)0x7fff001fef93 = t346;
    *(uint8_t*)0x7fff001fef92 = t347;
    *(uint8_t*)0x7fff001fef91 = t348;
    *(uint64_t*)0x7fff001fef90 = v5089;

    // 0x140d50ca8: mov qword ptr [rax + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t349;
    *(uint8_t*)0x7fff001fef9e = t350;
    *(uint8_t*)0x7fff001fef9d = t351;
    *(uint8_t*)0x7fff001fef9c = t352;
    *(uint8_t*)0x7fff001fef9b = t353;
    *(uint8_t*)0x7fff001fef9a = t354;
    *(uint8_t*)0x7fff001fef99 = t355;
    *(uint64_t*)0x7fff001fef98 = v5855;

    // 0x140d50cfd: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t356;
    *(uint8_t*)0x7fff001fefb6 = t357;
    *(uint8_t*)0x7fff001fefb5 = t358;
    *(uint8_t*)0x7fff001fefb4 = t359;
    *(uint8_t*)0x7fff001fefb3 = t360;
    *(uint8_t*)0x7fff001fefb2 = t361;
    *(uint8_t*)0x7fff001fefb1 = t362;
    *(uint64_t*)0x7fff001fefb0 = v5980;

    // 0x140d50d54: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6075;

    // 0x1403a000a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = 0x1403a000f;

    // 0x1403a0017: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint64_t*)0x7fff001feff8 = 0x1403a001b;

    // 0x140247066: push r14
    *(uint8_t*)0x7fff001feff7 = t363;
    *(uint8_t*)0x7fff001feff6 = t364;
    *(uint8_t*)0x7fff001feff5 = t365;
    *(uint8_t*)0x7fff001feff4 = t366;
    *(uint8_t*)0x7fff001feff3 = t367;
    *(uint8_t*)0x7fff001feff2 = t368;
    *(uint8_t*)0x7fff001feff1 = t369;
    *(uint64_t*)0x7fff001feff0 = v6244;

    // 0x140247068: push rsi
    *(uint8_t*)0x7fff001fefef = t370;
    *(uint8_t*)0x7fff001fefee = t371;
    *(uint8_t*)0x7fff001fefed = t372;
    *(uint8_t*)0x7fff001fefec = t373;
    *(uint8_t*)0x7fff001fefeb = t374;
    *(uint8_t*)0x7fff001fefea = t375;
    *(uint8_t*)0x7fff001fefe9 = t376;
    *(uint64_t*)0x7fff001fefe8 = v6252;

    // 0x140247069: push rdi
    *(uint8_t*)0x7fff001fefe7 = t377;
    *(uint8_t*)0x7fff001fefe6 = t378;
    *(uint8_t*)0x7fff001fefe5 = t379;
    *(uint8_t*)0x7fff001fefe4 = t380;
    *(uint8_t*)0x7fff001fefe3 = t381;
    *(uint8_t*)0x7fff001fefe2 = t382;
    *(uint8_t*)0x7fff001fefe1 = t383;
    *(uint64_t*)0x7fff001fefe0 = v6284;

    // 0x14024706a: push rbx
    *(uint8_t*)0x7fff001fefdf = t384;
    *(uint8_t*)0x7fff001fefde = t385;
    *(uint8_t*)0x7fff001fefdd = t386;
    *(uint8_t*)0x7fff001fefdc = t387;
    *(uint8_t*)0x7fff001fefdb = t388;
    *(uint8_t*)0x7fff001fefda = t389;
    *(uint8_t*)0x7fff001fefd9 = t390;
    *(uint64_t*)0x7fff001fefd8 = v6282;

    // 0x1402470ab: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001ff0f7 = t391;
    *(uint8_t*)0x7fff001ff0f6 = t392;
    *(uint8_t*)0x7fff001ff0f5 = t393;
    *(uint8_t*)0x7fff001ff0f4 = t394;
    *(uint8_t*)0x7fff001ff0f3 = t395;
    *(uint8_t*)0x7fff001ff0f2 = t396;
    *(uint8_t*)0x7fff001ff0f1 = t397;
    *(uint64_t*)0x7fff001ff0f0 = v6288;

    // 0x1402470e6: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x24;
    *(uint8_t*)0x7fff001fefa9 = 0x70;
    *(uint64_t*)0x7fff001fefa8 = 0x1402470e8;

    // 0x834d4d7be9f42c7c: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t398;
    *(uint8_t*)0x834d4d7be9f42c7c = t398;

    // 0x834d4d7be9f42c7e: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t399;
    *(uint8_t*)0x834d4d7be9f42c7c = t399;

    // 0x834d4d7be9f42c80: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t400;
    *(uint8_t*)0x834d4d7be9f42c7c = t400;

    // 0x834d4d7be9f42c82: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t401;
    *(uint8_t*)0x834d4d7be9f42c7c = t401;

    // 0x834d4d7be9f42c84: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t402;
    *(uint8_t*)0x834d4d7be9f42c7c = t402;

    // 0x834d4d7be9f42c86: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t403;
    *(uint8_t*)0x834d4d7be9f42c7c = t403;

    // 0x834d4d7be9f42c88: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t404;
    *(uint8_t*)0x834d4d7be9f42c7c = t404;

    // 0x834d4d7be9f42c8a: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t405;
    *(uint8_t*)0x834d4d7be9f42c7c = t405;

    // 0x834d4d7be9f42c8c: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t406;
    *(uint8_t*)0x834d4d7be9f42c7c = t406;

    // 0x834d4d7be9f42c8e: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t407;
    *(uint8_t*)0x834d4d7be9f42c7c = t407;

    // 0x834d4d7be9f42c90: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t408;
    *(uint8_t*)0x834d4d7be9f42c7c = t408;

    // 0x834d4d7be9f42c92: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t409;
    *(uint8_t*)0x834d4d7be9f42c7c = t409;

    // 0x834d4d7be9f42c94: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t410;
    *(uint8_t*)0x834d4d7be9f42c7c = t410;

    // 0x834d4d7be9f42c96: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t411;
    *(uint8_t*)0x834d4d7be9f42c7c = t411;

    // 0x834d4d7be9f42c98: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t412;
    *(uint8_t*)0x834d4d7be9f42c7c = t412;

    // 0x834d4d7be9f42c9a: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t413;
    *(uint8_t*)0x834d4d7be9f42c7c = t413;

    // 0x834d4d7be9f42c9c: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t414;
    *(uint8_t*)0x834d4d7be9f42c7c = t414;

    // 0x834d4d7be9f42c9e: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t415;
    *(uint8_t*)0x834d4d7be9f42c7c = t415;

    // 0x834d4d7be9f42ca0: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t416;
    *(uint8_t*)0x834d4d7be9f42c7c = t416;

    // 0x834d4d7be9f42ca2: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t417;
    *(uint8_t*)0x834d4d7be9f42c7c = t417;

    // 0x834d4d7be9f42ca4: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t418;
    *(uint8_t*)0x834d4d7be9f42c7c = t418;

    // 0x834d4d7be9f42ca6: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t419;
    *(uint8_t*)0x834d4d7be9f42c7c = t419;

    // 0x834d4d7be9f42ca8: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t420;
    *(uint8_t*)0x834d4d7be9f42c7c = t420;

    // 0x834d4d7be9f42caa: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t421;
    *(uint8_t*)0x834d4d7be9f42c7c = t421;

    // 0x834d4d7be9f42cac: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t422;
    *(uint8_t*)0x834d4d7be9f42c7c = t422;

    // 0x834d4d7be9f42cae: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t423;
    *(uint8_t*)0x834d4d7be9f42c7c = t423;

    // 0x834d4d7be9f42cb0: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t424;
    *(uint8_t*)0x834d4d7be9f42c7c = t424;

    // 0x834d4d7be9f42cb2: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t425;
    *(uint8_t*)0x834d4d7be9f42c7c = t425;

    // 0x834d4d7be9f42cb4: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t426;
    *(uint8_t*)0x834d4d7be9f42c7c = t426;

    // 0x834d4d7be9f42cb6: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t427;
    *(uint8_t*)0x834d4d7be9f42c7c = t427;

    // 0x834d4d7be9f42cb8: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t428;
    *(uint8_t*)0x834d4d7be9f42c7c = t428;

    // 0x834d4d7be9f42cba: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t429;
    *(uint8_t*)0x834d4d7be9f42c7c = t429;

    // 0x834d4d7be9f42cbc: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t430;
    *(uint8_t*)0x834d4d7be9f42c7c = t430;

    // 0x834d4d7be9f42cbe: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t431;
    *(uint8_t*)0x834d4d7be9f42c7c = t431;

    // 0x834d4d7be9f42cc0: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t432;
    *(uint8_t*)0x834d4d7be9f42c7c = t432;

    // 0x834d4d7be9f42cc2: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t433;
    *(uint8_t*)0x834d4d7be9f42c7c = t433;

    // 0x834d4d7be9f42cc4: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t434;
    *(uint8_t*)0x834d4d7be9f42c7c = t434;

    // 0x834d4d7be9f42cc6: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t435;
    *(uint8_t*)0x834d4d7be9f42c7c = t435;

    // 0x834d4d7be9f42cc8: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t436;
    *(uint8_t*)0x834d4d7be9f42c7c = t436;

    // 0x834d4d7be9f42cca: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t437;
    *(uint8_t*)0x834d4d7be9f42c7c = t437;

    // 0x834d4d7be9f42ccc: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t438;
    *(uint8_t*)0x834d4d7be9f42c7c = t438;

    // 0x834d4d7be9f42cce: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t439;
    *(uint8_t*)0x834d4d7be9f42c7c = t439;

    // 0x834d4d7be9f42cd0: add byte ptr [rax], al
    *(uint8_t*)0x834d4d7be9f42c7c = t440;
    *(uint8_t*)0x834d4d7be9f42c7c = t440;
```
