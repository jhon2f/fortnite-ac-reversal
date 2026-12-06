# Devirtualized pseudocode — chain driver_14044e21c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044e21c` |
| seed | `0xd37ead2bb01e5a8e` |
| insns_emulated | `3619` |
| expected_insns | `963` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfe35733f51df85c3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 917 |
| raw mem_writes | 6222 |
| stmts after lifting | 2035 |
| constant-only writes before fold | 1100 |
| constant-only writes after fold  | 1100 |
| byte-stores coalesced | 93 |
| stmts killed by DCE | 550 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0xfe35733f51df717f
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xfe35733f51df85c5
```

## CSE common sub-expressions

```
    t1 = (v2872 - v2857)
    t2 = (v2874 - v2863)
    t3 = (v2901 + v2893)
    t4 = (v2863 + v2857)
    t5 = (v3008 + v3004)
    t6 = (v4283 ^ v4279)
    t7 = (v4285 * v4279)
    t8 = (v4296 >> 0x3c)
    t9 = (v4305 >> 0x20)
   t10 = (v4307 >> (zext<64>(extract<7:0>(v4298)) & 0x3f))
   t11 = (v4314 ^ v4292)
   t12 = (v4321 * v4279)
   t13 = (v4334 ^ v4332)
   t14 = (v4338 * v4332)
   t15 = (v4349 >> 0x3c)
   t16 = (v4358 >> 0x20)
   t17 = (v4360 >> (zext<64>(extract<7:0>(v4351)) & 0x3f))
   t18 = (v4367 ^ v4345)
   t19 = (v4374 * v4332)
   t20 = (v4381 ^ v4328)
   t21 = (v4394 ^ v4392)
   t22 = (v4396 * v4392)
   t23 = (v4407 >> 0x3c)
   t24 = (v4416 >> 0x20)
   t25 = (v4418 >> (zext<64>(extract<7:0>(v4409)) & 0x3f))
   t26 = (v4432 ^ v4385)
   t27 = (v4425 ^ v4403)
   t28 = (v4441 * v4392)
   t29 = (v4448 ^ v4328)
   t30 = (v4459 ^ v4452)
   t31 = (v4461 | v4434)
   t32 = (v4477 ^ v4475)
   t33 = (v4479 * v4475)
   t34 = (v4490 >> 0x3c)
   t35 = (v4499 >> 0x20)
   t36 = (v4501 >> (zext<64>(extract<7:0>(v4492)) & 0x3f))
   t37 = (v4508 ^ v4486)
   t38 = (v4515 * v4475)
   t39 = (v4522 ^ v4328)
   t40 = (v4533 ^ v4526)
   t41 = (v4535 | v4468)
   t42 = concat(extract<63:8>(v4542), ((v4547 == 0) ? 0x1 : 0x0))
   t43 = concat(extract<63:8>(v4486), 0x0)
   t44 = (v4591 ^ v4587)
   t45 = (v4593 * v4587)
   t46 = (v4604 >> 0x3c)
   t47 = (v4613 >> 0x20)
   t48 = (v4615 >> (zext<64>(extract<7:0>(v4606)) & 0x3f))
   t49 = (v4622 ^ v4600)
   t50 = (v4638 ^ v4636)
   t51 = (v4640 * v4636)
   t52 = (v4651 >> 0x3c)
   t53 = (v4660 >> 0x20)
   t54 = (v4662 >> (zext<64>(extract<7:0>(v4653)) & 0x3f))
   t55 = (v4629 * v4587)
   t56 = (v4669 ^ v4647)
   t57 = (v4680 * v4636)
   t58 = (v4687 ^ v4676)
   t59 = (v4700 ^ v4698)
   t60 = (v4704 * v4698)
   t61 = (v4715 >> 0x3c)
   t62 = (v4724 >> 0x20)
   t63 = (v4726 >> (zext<64>(extract<7:0>(v4717)) & 0x3f))
   t64 = (v4740 ^ v4691)
   t65 = (v4733 ^ v4711)
   t66 = (v4762 * v4698)
   t67 = (v4769 ^ v4676)
   t68 = (v4780 ^ v4773)
   t69 = (v4842 | v4782)
   t70 = concat(extract<63:8>(v4589), ((v4849 == 1) ? 0x1 : 0x0))
   t71 = (v4855 ^ v4853)
   t72 = (v4857 * v4853)
   t73 = (v4868 >> 0x3c)
   t74 = (v4877 >> 0x20)
   t75 = (v4879 >> (zext<64>(extract<7:0>(v4870)) & 0x3f))
   t76 = (v4886 ^ v4864)
   t77 = (v4925 * v4853)
   t78 = concat(0x0, (0x1 & ((v4849 == 1) ? 0x1 : 0x0)))
   t79 = (v4932 ^ v4676)
   t80 = (v4952 ^ v4945)
   t81 = concat(0x0, ((v4959 == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v4977)
   t83 = zext<?>(v4980)
   t84 = (v5003 ^ v5001)
   t85 = (v5005 * v5001)
   t86 = (v5016 >> 0x3c)
   t87 = (v5025 >> 0x20)
   t88 = (v5027 >> (zext<64>(extract<7:0>(v5018)) & 0x3f))
   t89 = (v5034 ^ v5012)
   t90 = (v5041 * v5001)
   t91 = (v5048 ^ v4676)
   t92 = (v5052 - v5059)
   t93 = (v5075 + v5067)
   t94 = (v5077 * v4988)
   t95 = (v5091 ^ v5089)
   t96 = (v5093 * v5089)
   t97 = (v5104 >> 0x3c)
   t98 = (v5113 >> 0x20)
   t99 = (v5115 >> (zext<64>(extract<7:0>(v5106)) & 0x3f))
  t100 = (v5085 + v5059)
  t101 = (v5122 ^ v5100)
  t102 = (v5137 * v5089)
  t103 = (v5150 ^ v5148)
  t104 = (v5152 * v5148)
  t105 = (v5163 >> 0x3c)
  t106 = (v5172 >> 0x20)
  t107 = (v5174 >> (zext<64>(extract<7:0>(v5165)) & 0x3f))
  t108 = (v5181 ^ v5159)
  t109 = (v5188 * v5148)
  t110 = (v5195 ^ v5144)
  t111 = (v5206 ^ v5199)
  t112 = (v5217 ^ v5215)
  t113 = (v5219 * v5215)
  t114 = (v5230 >> 0x3c)
  t115 = (v5239 >> 0x20)
  t116 = (v5241 >> (zext<64>(extract<7:0>(v5232)) & 0x3f))
  t117 = (v5248 ^ v5226)
  t118 = (v5255 * v5215)
  t119 = (v5262 ^ v5144)
  t120 = (v5275 ^ v5273)
  t121 = (v5277 * v5273)
  t122 = (v5288 >> 0x3c)
  t123 = (v5297 >> 0x20)
  t124 = (v5299 >> (zext<64>(extract<7:0>(v5290)) & 0x3f))
  t125 = (v5313 ^ v5266)
  t126 = (v5315 | v5208)
  t127 = (v5306 ^ v5284)
  t128 = (v5329 * v5273)
  t129 = (v5336 ^ v5144)
  t130 = (v5347 ^ v5340)
  t131 = (v5367 - v5129)
  t132 = (v5349 | v5322)
  t133 = concat(0x0, ((v5406 == 1) ? 0x1 : 0x0))
  t134 = (v5414 ^ v5412)
  t135 = (v5416 * v5412)
  t136 = (v5427 >> 0x3c)
  t137 = (v5436 >> 0x20)
  t138 = (v5438 >> (zext<64>(extract<7:0>(v5429)) & 0x3f))
  t139 = zext<?>(v5452)
  t140 = (v5445 ^ v5423)
  t141 = (v5473 * v5412)
  t142 = (v5480 ^ v5144)
  t143 = (v5484 - v5129)
  t144 = (v5491 - v5390)
  t145 = (v5507 + v5499)
  t146 = (v5521 ^ v5517)
  t147 = (v5523 * v5517)
  t148 = (v5534 >> 0x3c)
  t149 = (v5543 >> 0x20)
  t150 = (v5545 >> (zext<64>(extract<7:0>(v5536)) & 0x3f))
  t151 = (v5561 ^ v5559)
  t152 = (v5563 * v5559)
  t153 = (v5574 >> 0x3c)
  t154 = (v5583 >> 0x20)
  t155 = (v5585 >> (zext<64>(extract<7:0>(v5576)) & 0x3f))
  t156 = (v5552 ^ v5530)
  t157 = (v5599 * v5517)
  t158 = (v5592 ^ v5570)
  t159 = (v5610 * v5559)
  t160 = (v5509 * v5460)
  t161 = (v5390 + v5621)
  t162 = (v5625 + v5129)
  t163 = (v5646 - v5627)
  t164 = (v5627 + v2818)
  t165 = (v5617 ^ v5606)
  t166 = concat(0x0, ((v5711 == 1) ? 0x1 : 0x0))
  t167 = (v5717 ^ v5715)
  t168 = (v5719 * v5715)
  t169 = (v5730 >> 0x3c)
  t170 = (v5739 >> 0x20)
  t171 = (v5741 >> (zext<64>(extract<7:0>(v5732)) & 0x3f))
  t172 = (v5748 ^ v5726)
  t173 = (v5755 * v5715)
  t174 = (v5762 ^ v5606)
  t175 = concat(0x0, ((v5795 == 1) ? 0x1 : 0x0))
  t176 = (v5801 ^ v5799)
  t177 = (v5803 * v5799)
  t178 = (v5814 >> 0x3c)
  t179 = (v5823 >> 0x20)
  t180 = (v5825 >> (zext<64>(extract<7:0>(v5816)) & 0x3f))
  t181 = (v5832 ^ v5810)
  t182 = (v5839 * v5799)
  t183 = (v5846 ^ v5606)
  t184 = concat(0x0, ((v5872 == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v5876)
  t186 = (v5886 ^ v5884)
  t187 = (v5888 * v5884)
  t188 = (v5899 >> 0x3c)
  t189 = (v5908 >> 0x20)
  t190 = (v5910 >> (zext<64>(extract<7:0>(v5901)) & 0x3f))
  t191 = (v5917 ^ v5895)
  t192 = (v5931 * v5884)
  t193 = (v5938 ^ v5606)
  t194 = (v5949 - v5129)
  t195 = (v5951 - v5390)
  t196 = (v5959 - v5621)
  t197 = (v5983 + v5975)
  t198 = (v6016 | v4810)
  t199 = zext<?>(v6025)
  t200 = zext<?>(v6028)
  t201 = zext<?>(v6036)
  t202 = zext<?>(v6047)
  t203 = zext<?>(v6052)
  t204 = zext<?>(v6060)
  t205 = zext<?>(v6069)
  t206 = zext<?>(v6078)
  t207 = zext<?>(v6087)
  t208 = (v6095 >> 0x1f)
  t209 = (v6104 >> 0x1e)
  t210 = zext<?>(v6113)
  t211 = concat(0x0, ((v6130 == 1) ? 0x1 : 0x0))
  t212 = concat(0x0, (((~(v6147) & ~(v6151)) == 1) ? 0x1 : 0x0))
  t213 = zext<?>(v6155)
  t214 = zext<?>(v6166)
  t215 = zext<?>(v6171)
  t216 = zext<?>(v6179)
  t217 = zext<?>(v6188)
  t218 = zext<?>(v6197)
  t219 = (v6189 << 0x1f)
  t220 = (v6088 | v6205)
  t221 = (v6219 >> 0x3e)
  t222 = (v5519 >> 0x3d)
  t223 = concat(extract<63:8>(v6228), (extract<7:0>(v6228) & 0x2))
  t224 = concat(0x1dc2b5, ((v6244 == 1) ? 0x1 : 0x0))
  t225 = concat(extract<63:8>(v6156), ((v6257 == 1) ? 0x1 : 0x0))
  t226 = concat(0x0, (((v6130 == 1) ? 0x1 : 0x0) & ((v6257 == 1) ? 0x1 : 0x0)))
  t227 = concat(0x0, ((((v6130 == 1) ? 0x1 : 0x0) & ((v6257 == 1) ? 0x1 : 0x0)) | ((v6244 == 1) ? 0x1 : 0x0)))
  t228 = zext<?>(v6275)
  t229 = zext<?>(v6284)
  t230 = concat(extract<63:8>(v6285), ((v6298 == 1) ? 0x1 : 0x0))
  t231 = concat(0x0, ((((~(v6147) & ~(v6151)) == 1) ? 0x1 : 0x0) & ((v6298 == 1) ? 0x1 : 0x0)))
  t232 = concat(extract<63:8>(v6172), (((~(v6311) & ~(v6315)) == 1) ? 0x1 : 0x0))
  t233 = concat(extract<63:8>(v6172), ((((~(v6311) & ~(v6315)) == 1) ? 0x1 : 0x0) | ((((~(v6147) & ~(v6151)) == 1) ? 0x1 : 0x0) & ((v6298 == 1) ? 0x1 : 0x0))))
  t234 = concat(extract<63:8>(v6172), (((((~(v6311) & ~(v6315)) == 1) ? 0x1 : 0x0) | ((((~(v6147) & ~(v6151)) == 1) ? 0x1 : 0x0) & ((v6298 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6228) & 0x2)))
  t235 = concat(0x0, (((((v6130 == 1) ? 0x1 : 0x0) & ((v6257 == 1) ? 0x1 : 0x0)) | ((v6244 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6221)))
  t236 = concat(extract<63:8>(v6172), ~((((((~(v6311) & ~(v6315)) == 1) ? 0x1 : 0x0) | ((((~(v6147) & ~(v6151)) == 1) ? 0x1 : 0x0) & ((v6298 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6228) & 0x2))))
  t237 = concat(extract<63:8>(v6172), (~((((((~(v6311) & ~(v6315)) == 1) ? 0x1 : 0x0) | ((((~(v6147) & ~(v6151)) == 1) ? 0x1 : 0x0) & ((v6298 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6228) & 0x2))) + (((((v6130 == 1) ? 0x1 : 0x0) & ((v6257 == 1) ? 0x1 : 0x0)) | ((v6244 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6221))))
  t238 = (v6212 & v6351)
  t239 = zext<?>(v6361)
  t240 = (v6362 << 0x3e)
  t241 = (v6353 - v6371)
  t242 = (v6373 + v6364)
  t243 = (v6381 * v6018)
  t244 = (v6393 - v6371)
  t245 = (v6395 - v6389)
  t246 = (v6413 + v6389)
  t247 = (v6371 + v6417)
  t248 = -(v6417)
  t249 = (v6453 * v6446)
  t250 = (v6461 + v6433)
  t251 = (v6475 | v4782)
  t252 = (v6492 - v6490)
  t253 = concat(extract<63:8>(v6221), 0x0)
  t254 = (v6477 | v4742)
  t255 = concat(extract<63:8>(v6473), ((v6516 == 0) ? 0x1 : 0x0))
  t256 = concat(extract<63:8>(v6473), (((v6516 == 0) ? 0x1 : 0x0) & 0x84))
  t257 = zext<?>(v6561)
  t258 = (v6562 | v6411)
  t259 = (v6564 | v6446)
  t260 = (v6578 * v6571)
  t261 = (v6580 + v6490)
  t262 = (v6700 * v6437)
  t263 = (v6670 + v6708)
  t264 = (v6692 - v6708)
  t265 = (v6751 * v6490)
  t266 = (v6784 * v6571)
  t267 = (v7300 + v5942)
  t268 = zext<?>(v7316)
  t269 = zext<?>(v7319)
  t270 = (v7308 >> 0x20)
  t271 = zext<?>(v7377)
  t272 = (v7441 * v4981)
  t273 = (v7431 - v7449)
  t274 = (v7461 + v7453)
  t275 = (v7453 - v7471)
  t276 = (v7483 + v7475)
  t277 = (v7485 * v5453)
  t278 = (v7475 - v7493)
  t279 = (v7505 + v7497)
  t280 = (v7527 + v7519)
  t281 = (v7549 + v7449)
  t282 = (v7557 + v7471)
  t283 = (v7565 + v7493)
  t284 = (v7597 + v7589)
  t285 = (v7599 + v5997)
  t286 = extract<63:56>(v2048)
  t287 = extract<55:48>(v2048)
  t288 = extract<47:40>(v2048)
  t289 = extract<39:32>(v2048)
  t290 = extract<31:24>(v2048)
  t291 = extract<23:16>(v2048)
  t292 = extract<15:8>(v2048)
  t293 = extract<63:56>(v2050)
  t294 = extract<55:48>(v2050)
  t295 = extract<47:40>(v2050)
  t296 = extract<39:32>(v2050)
  t297 = extract<31:24>(v2050)
  t298 = extract<23:16>(v2050)
  t299 = extract<15:8>(v2050)
  t300 = extract<63:56>(v2054)
  t301 = extract<55:48>(v2054)
  t302 = extract<47:40>(v2054)
  t303 = extract<39:32>(v2054)
  t304 = extract<31:24>(v2054)
  t305 = extract<23:16>(v2054)
  t306 = extract<15:8>(v2054)
  t307 = extract<63:56>(v2058)
  t308 = extract<55:48>(v2058)
  t309 = extract<47:40>(v2058)
  t310 = extract<39:32>(v2058)
  t311 = extract<31:24>(v2058)
  t312 = extract<23:16>(v2058)
  t313 = extract<15:8>(v2058)
  t314 = extract<63:56>(v2056)
  t315 = extract<55:48>(v2056)
  t316 = extract<47:40>(v2056)
  t317 = extract<39:32>(v2056)
  t318 = extract<31:24>(v2056)
  t319 = extract<23:16>(v2056)
  t320 = extract<15:8>(v2056)
  t321 = extract<63:56>(v2051)
  t322 = extract<55:48>(v2051)
  t323 = extract<47:40>(v2051)
  t324 = extract<39:32>(v2051)
  t325 = extract<31:24>(v2051)
  t326 = extract<23:16>(v2051)
  t327 = extract<15:8>(v2051)
  t328 = extract<63:56>(v2053)
  t329 = extract<55:48>(v2053)
  t330 = extract<47:40>(v2053)
  t331 = extract<39:32>(v2053)
  t332 = extract<31:24>(v2053)
  t333 = extract<23:16>(v2053)
  t334 = extract<15:8>(v2053)
  t335 = extract<63:56>(v2055)
  t336 = extract<55:48>(v2055)
  t337 = extract<47:40>(v2055)
  t338 = extract<39:32>(v2055)
  t339 = extract<31:24>(v2055)
  t340 = extract<23:16>(v2055)
  t341 = extract<15:8>(v2055)
  t342 = extract<63:56>(v2057)
  t343 = extract<55:48>(v2057)
  t344 = extract<47:40>(v2057)
  t345 = extract<39:32>(v2057)
  t346 = extract<31:24>(v2057)
  t347 = extract<23:16>(v2057)
  t348 = extract<15:8>(v2057)
  t349 = extract<63:56>(v2403)
  t350 = extract<55:48>(v2403)
  t351 = extract<47:40>(v2403)
  t352 = extract<39:32>(v2403)
  t353 = extract<31:24>(v2403)
  t354 = extract<23:16>(v2403)
  t355 = extract<15:8>(v2403)
  t356 = extract<63:56>(v2059)
  t357 = extract<55:48>(v2059)
  t358 = extract<47:40>(v2059)
  t359 = extract<39:32>(v2059)
  t360 = extract<31:24>(v2059)
  t361 = extract<23:16>(v2059)
  t362 = extract<15:8>(v2059)
  t363 = extract<63:56>(v2049)
  t364 = extract<55:48>(v2049)
  t365 = extract<47:40>(v2049)
  t366 = extract<39:32>(v2049)
  t367 = extract<31:24>(v2049)
  t368 = extract<23:16>(v2049)
  t369 = extract<15:8>(v2049)
  t370 = extract<63:56>(v2831)
  t371 = extract<55:48>(v2831)
  t372 = extract<47:40>(v2831)
  t373 = extract<39:32>(v2831)
  t374 = extract<31:24>(v2831)
  t375 = extract<23:16>(v2831)
  t376 = extract<15:8>(v2831)
  t377 = extract<63:56>(v2844)
  t378 = extract<55:48>(v2844)
  t379 = extract<47:40>(v2844)
  t380 = extract<39:32>(v2844)
  t381 = extract<31:24>(v2844)
  t382 = extract<23:16>(v2844)
  t383 = extract<15:8>(v2844)
  t384 = extract<63:56>(v2857)
  t385 = extract<55:48>(v2857)
  t386 = extract<47:40>(v2857)
  t387 = extract<39:32>(v2857)
  t388 = extract<31:24>(v2857)
  t389 = extract<23:16>(v2857)
  t390 = extract<15:8>(v2857)
  t391 = extract<63:56>(v3024)
  t392 = extract<55:48>(v3024)
  t393 = extract<47:40>(v3024)
  t394 = extract<39:32>(v3024)
  t395 = extract<31:24>(v3024)
  t396 = extract<23:16>(v3024)
  t397 = extract<15:8>(v3024)
  t398 = extract<63:56>(v3037)
  t399 = extract<55:48>(v3037)
  t400 = extract<47:40>(v3037)
  t401 = extract<39:32>(v3037)
  t402 = extract<31:24>(v3037)
  t403 = extract<23:16>(v3037)
  t404 = extract<15:8>(v3037)
  t405 = extract<63:56>(v3078)
  t406 = extract<55:48>(v3078)
  t407 = extract<47:40>(v3078)
  t408 = extract<39:32>(v3078)
  t409 = extract<31:24>(v3078)
  t410 = extract<23:16>(v3078)
  t411 = extract<15:8>(v3078)
  t412 = extract<63:56>(v4742)
  t413 = extract<55:48>(v4742)
  t414 = extract<47:40>(v4742)
  t415 = extract<39:32>(v4742)
  t416 = extract<31:24>(v4742)
  t417 = extract<23:16>(v4742)
  t418 = extract<15:8>(v4742)
  t419 = extract<63:56>(v4782)
  t420 = extract<55:48>(v4782)
  t421 = extract<47:40>(v4782)
  t422 = extract<39:32>(v4782)
  t423 = extract<31:24>(v4782)
  t424 = extract<23:16>(v4782)
  t425 = extract<15:8>(v4782)
  t426 = extract<63:56>(v4954)
  t427 = extract<55:48>(v4954)
  t428 = extract<47:40>(v4954)
  t429 = extract<39:32>(v4954)
  t430 = extract<31:24>(v4954)
  t431 = extract<23:16>(v4954)
  t432 = extract<15:8>(v4954)
  t433 = (0x1 & ((v4849 == 1) ? 0x1 : 0x0))
  t434 = zext<?>(v4976)
  t435 = (extract<31:0>(v4974) & v4977)
  t436 = extract<63:56>(v4981)
  t437 = extract<55:48>(v4981)
  t438 = extract<47:40>(v4981)
  t439 = extract<39:32>(v4981)
  t440 = extract<31:24>(v4980)
  t441 = extract<23:16>(v4980)
  t442 = extract<15:8>(v4980)
  t443 = (extract<31:0>(v5410) & 0x1)
  t444 = extract<63:56>(v5453)
  t445 = extract<55:48>(v5453)
  t446 = extract<47:40>(v5453)
  t447 = extract<39:32>(v5453)
  t448 = extract<31:24>(v5452)
  t449 = extract<23:16>(v5452)
  t450 = extract<15:8>(v5452)
  t451 = (v5689 - v5696)
  t452 = (v5773 - v5780)
  t453 = (v5850 - v5857)
  t454 = (extract<31:0>(v5874) & extract<31:0>(v5797))
  t455 = extract<63:56>(v5997)
  t456 = extract<55:48>(v5997)
  t457 = extract<47:40>(v5997)
  t458 = extract<39:32>(v5997)
  t459 = extract<31:24>(v5997)
  t460 = extract<23:16>(v5997)
  t461 = extract<15:8>(v5997)
  t462 = extract<31:0>(v5519)
  t463 = (v6025 & 0x54da940)
  t464 = (v6028 + v6028)
  t465 = extract<31:0>((v5519 + v6045))
  t466 = (v6047 & 0x7fffffff)
  t467 = -(v6036)
  t468 = (v6060 + extract<31:0>(v5519))
  t469 = (v6069 + 0x454da940)
  t470 = (v6078 & 0x7fffffff)
  t471 = (extract<31:0>(v6106) & 0x3b856b21)
  t472 = (v6052 - 0x454da940)
  t473 = (v6087 - v6052)
  t474 = (extract<31:0>(v6097) + extract<31:0>(v6136))
  t475 = extract<31:0>((v6156 + v6164))
  t476 = (v6166 & 0x7fffffff)
  t477 = (v6166 - v6113)
  t478 = (v6179 - extract<31:0>(v6153))
  t479 = (0x7fffffff & v6188)
  t480 = (v6171 - 0x1dc2b590)
  t481 = (v6155 & 0x7fffffff)
  t482 = (v6113 + extract<31:0>(v6153))
  t483 = -(v6275)
  t484 = (v6284 & 0x7fffffff)
  t485 = (v6197 - v6171)
  t486 = (~((((((~(v6311) & ~(v6315)) == 1) ? 0x1 : 0x0) | ((((~(v6147) & ~(v6151)) == 1) ? 0x1 : 0x0) & ((v6298 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6228) & 0x2))) + (((((v6130 == 1) ? 0x1 : 0x0) & ((v6257 == 1) ? 0x1 : 0x0)) | ((v6244 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6221)))
  t487 = zext<?>(v6360)
  t488 = extract<63:56>(v6520)
  t489 = extract<55:48>(v6520)
  t490 = extract<47:40>(v6520)
  t491 = extract<39:32>(v6520)
  t492 = extract<31:24>(v6520)
  t493 = extract<23:16>(v6520)
  t494 = extract<15:8>(v6520)
  t495 = extract<63:56>(v6473)
  t496 = extract<55:48>(v6473)
  t497 = extract<47:40>(v6473)
  t498 = extract<39:32>(v6473)
  t499 = extract<31:24>(v6473)
  t500 = extract<23:16>(v6473)
  t501 = extract<15:8>(v6473)
  t502 = (((v6516 == 0) ? 0x1 : 0x0) & 0x84)
  t503 = zext<?>(v6560)
  t504 = extract<63:56>(v6584)
  t505 = extract<55:48>(v6584)
  t506 = extract<47:40>(v6584)
  t507 = extract<39:32>(v6584)
  t508 = extract<31:24>(v6584)
  t509 = extract<23:16>(v6584)
  t510 = extract<15:8>(v6584)
  t511 = extract<63:56>(v6732)
  t512 = extract<55:48>(v6732)
  t513 = extract<47:40>(v6732)
  t514 = extract<39:32>(v6732)
  t515 = extract<31:24>(v6732)
  t516 = extract<23:16>(v6732)
  t517 = extract<15:8>(v6732)
  t518 = extract<63:56>(v6761)
  t519 = extract<55:48>(v6761)
  t520 = extract<47:40>(v6761)
  t521 = extract<39:32>(v6761)
  t522 = extract<31:24>(v6761)
  t523 = extract<23:16>(v6761)
  t524 = extract<15:8>(v6761)
  t525 = extract<63:56>(v6796)
  t526 = extract<55:48>(v6796)
  t527 = extract<47:40>(v6796)
  t528 = extract<39:32>(v6796)
  t529 = extract<31:24>(v6796)
  t530 = extract<23:16>(v6796)
  t531 = extract<15:8>(v6796)
  t532 = extract<31:0>(v7308)
  t533 = (v7316 - 0xa3d9b0aa)
  t534 = (extract<31:0>(v7370) - 0x8a3fcb52)
  t535 = extract<7:0>(v7673)
  t536 = (0x2 * extract<7:0>(v7673))
  t537 = (0x3 * extract<7:0>(v7673))
  t538 = (0x4 * extract<7:0>(v7673))
  t539 = (0x5 * extract<7:0>(v7673))
  t540 = (0x6 * extract<7:0>(v7673))
  t541 = (0x7 * extract<7:0>(v7673))
  t542 = (0x8 * extract<7:0>(v7673))
  t543 = (0x9 * extract<7:0>(v7673))
  t544 = (0xa * extract<7:0>(v7673))
  t545 = (0xb * extract<7:0>(v7673))
  t546 = (0xc * extract<7:0>(v7673))
  t547 = (0xd * extract<7:0>(v7673))
  t548 = (0xe * extract<7:0>(v7673))
  t549 = (0xf * extract<7:0>(v7673))
  t550 = (0x10 * extract<7:0>(v7673))
  t551 = (0x11 * extract<7:0>(v7673))
  t552 = (0x12 * extract<7:0>(v7673))
  t553 = (0x13 * extract<7:0>(v7673))
  t554 = (0x14 * extract<7:0>(v7673))
  t555 = (0x15 * extract<7:0>(v7673))
  t556 = (0x16 * extract<7:0>(v7673))
  t557 = (0x17 * extract<7:0>(v7673))
  t558 = (0x18 * extract<7:0>(v7673))
  t559 = (0x19 * extract<7:0>(v7673))
  t560 = (0x1a * extract<7:0>(v7673))
  t561 = (0x1b * extract<7:0>(v7673))
  t562 = (0x1c * extract<7:0>(v7673))
  t563 = (0x1d * extract<7:0>(v7673))
  t564 = (0x1e * extract<7:0>(v7673))
  t565 = (0x1f * extract<7:0>(v7673))
  t566 = (0x20 * extract<7:0>(v7673))
  t567 = (0x21 * extract<7:0>(v7673))
  t568 = (0x22 * extract<7:0>(v7673))
  t569 = (0x23 * extract<7:0>(v7673))
  t570 = (0x24 * extract<7:0>(v7673))
  t571 = (0x25 * extract<7:0>(v7673))
  t572 = (0x26 * extract<7:0>(v7673))
  t573 = (0x27 * extract<7:0>(v7673))
  t574 = (0x28 * extract<7:0>(v7673))
  t575 = (0x29 * extract<7:0>(v7673))
  t576 = (0x2a * extract<7:0>(v7673))
  t577 = (0x2b * extract<7:0>(v7673))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142274ede: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e67c09: mov rbp, rsp
    rbp = v2796;

    // 0x140e67c13: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140e67c1b: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140e67c27: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140e67c33: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x140e67c3b: mov rsi, qword ptr [r12 + 0x1a8]
    rsi = v2757;

    // 0x140e67c57: mov rax, rbx
    rax = v2870;

    // 0x140e67c5a: sub rax, r8
    rax = t1;

    // 0x140e67c64: sub rax, rcx
    rax = t2;

    // 0x140e67c71: add rdx, rax
    rdx = t3;

    // 0x140e67c87: mov r9, rdi
    r9 = v2928;

    // 0x140e67c9d: mov r15, rdi
    r15 = v2949;

    // 0x140e67cb1: mov rdi, rsi
    rdi = v2859;

    // 0x140e67cbd: mov r11, r9
    r11 = v2930;

    // 0x140e67cc7: imul rdx, rax
    rdx = v2903;

    // 0x140e67ccb: add rcx, r8
    rcx = t4;

    // 0x140e67cce: add rcx, rdx
    rcx = t5;

    // 0x140e67cd1: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140e67cda: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140e67ce9: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140e67cf8: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140e67d04: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x140e67d0c: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140e67d18: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2742;

    // 0x140e67d3f: mov rdx, rsi
    rdx = v3095;

    // 0x140e67d42: mov r10, rsi
    r10 = v3095;

    // 0x140e67d5b: mov rcx, rdx
    rcx = v3149;

    // 0x140e67d62: or r13, rcx
    r13 = v3103;

    // 0x140e67d65: mov rcx, r10
    rcx = v3112;

    // 0x140e67d90: or r13, rcx
    r13 = v3217;

    // 0x140e67d97: mov rcx, r9
    rcx = v3050;

    // 0x140e67da0: imul rbx, rax
    rbx = v3252;

    // 0x140e67dd5: imul rdx, r15
    rdx = v3294;

    // 0x140e67de9: imul rsi, r11
    rsi = v3333;

    // 0x140e67e37: mov rax, r8
    rax = v3076;

    // 0x140e67e4b: mov rcx, rax
    rcx = v3469;

    // 0x140e67e4e: mov rdi, rdx
    rdi = v3470;

    // 0x140e67e6b: mov r8, rdx
    r8 = v3490;

    // 0x140e67e75: mov r12, rax
    r12 = v3489;

    // 0x140e67e78: add r12, rcx
    r12 = v3474;

    // 0x140e67ea5: mov rsi, r12
    rsi = v3509;

    // 0x140e67eac: mov r15, r12
    r15 = v3509;

    // 0x140e67eea: mov rax, r12
    rax = v3509;

    // 0x140e67f60: mov rax, rcx
    rax = v3868;

    // 0x140e67f80: imul rsi, qword ptr [rbp - 0x10]
    rsi = v3906;

    // 0x140e67f8f: mov rdi, r14
    rdi = v3091;

    // 0x140e67f99: mov rcx, rdi
    rcx = v3939;

    // 0x140e67fa0: mov r8, rdi
    r8 = v3939;

    // 0x140e67fb4: mov r11, r8
    r11 = v3983;

    // 0x140e67fc1: mov rdi, r14
    rdi = v3091;

    // 0x140e67fcb: mov rcx, rdi
    rcx = v4000;

    // 0x140e67fd2: mov rax, rdi
    rax = v4000;

    // 0x140e67fe9: mov r9, r14
    r9 = v3091;

    // 0x140e67ff3: mov rcx, r9
    rcx = v4047;

    // 0x140e67ffa: mov rdi, r9
    rdi = v4047;

    // 0x140e6801c: mov r10, r14
    r10 = v3091;

    // 0x140e68026: mov rcx, r10
    rcx = v4109;

    // 0x140e6802d: mov r8, r10
    r8 = v4109;

    // 0x140e68034: shr r8, cl
    r8 = v4124;

    // 0x140e6805f: mov rcx, r14
    rcx = v4174;

    // 0x140e68066: mov r10, r14
    r10 = v4174;

    // 0x140e680b2: mov r11, r8
    r11 = v4275;

    // 0x140e680bf: mov r14, qword ptr [rbp - 0x48]
    r14 = v3024;

    // 0x140e680c3: mov r10, r14
    r10 = v4281;

    // 0x140e680c6: xor r10, r9
    r10 = t6;

    // 0x140e680c9: imul r10, r9
    r10 = t7;

    // 0x140e680cd: mov rcx, r10
    rcx = v4292;

    // 0x140e680d0: shr rcx, 0x3c
    rcx = t8;

    // 0x140e680d4: mov r8, r10
    r8 = v4292;

    // 0x140e680d7: shr r8, 0x20
    r8 = t9;

    // 0x140e680db: shr r8, cl
    r8 = t10;

    // 0x140e680de: xor r8, r10
    r8 = t11;

    // 0x140e680e1: imul r8, r9
    r8 = t12;

    // 0x140e680ef: mov rbx, r14
    rbx = v4281;

    // 0x140e680f2: mov r15, r14
    r15 = v4281;

    // 0x140e680f5: xor rbx, r10
    rbx = t13;

    // 0x140e680f8: imul rbx, r10
    rbx = t14;

    // 0x140e680fc: mov rcx, rbx
    rcx = v4345;

    // 0x140e680ff: shr rcx, 0x3c
    rcx = t15;

    // 0x140e68103: mov r9, rbx
    r9 = v4345;

    // 0x140e68106: shr r9, 0x20
    r9 = t16;

    // 0x140e6810a: shr r9, cl
    r9 = t17;

    // 0x140e6810d: xor r9, rbx
    r9 = t18;

    // 0x140e68110: imul r9, r10
    r9 = t19;

    // 0x140e68114: xor r9, r8
    r9 = t20;

    // 0x140e68121: mov rbx, r14
    rbx = v4281;

    // 0x140e68124: xor rbx, r10
    rbx = t21;

    // 0x140e68127: imul rbx, r10
    rbx = t22;

    // 0x140e6812b: mov rcx, rbx
    rcx = v4403;

    // 0x140e6812e: shr rcx, 0x3c
    rcx = t23;

    // 0x140e68132: mov r14, rbx
    r14 = v4403;

    // 0x140e68135: shr r14, 0x20
    r14 = t24;

    // 0x140e68139: shr r14, cl
    r14 = t25;

    // 0x140e68146: xor rcx, r9
    rcx = t26;

    // 0x140e68149: xor r14, rbx
    r14 = t27;

    // 0x140e6814c: imul r14, r10
    r14 = t28;

    // 0x140e68150: xor r14, r8
    r14 = t29;

    // 0x140e6815d: xor r9, r14
    r9 = t30;

    // 0x140e68160: or r9, rcx
    r9 = t31;

    // 0x140e6816d: mov rbx, r15
    rbx = v4336;

    // 0x140e68170: xor rbx, r10
    rbx = t32;

    // 0x140e68173: imul rbx, r10
    rbx = t33;

    // 0x140e68177: mov rcx, rbx
    rcx = v4486;

    // 0x140e6817a: shr rcx, 0x3c
    rcx = t34;

    // 0x140e6817e: mov r14, rbx
    r14 = v4486;

    // 0x140e68181: shr r14, 0x20
    r14 = t35;

    // 0x140e68185: shr r14, cl
    r14 = t36;

    // 0x140e68188: xor r14, rbx
    r14 = t37;

    // 0x140e6818b: imul r14, r10
    r14 = t38;

    // 0x140e6818f: xor r14, r8
    r14 = t39;

    // 0x140e6819c: xor rcx, r14
    rcx = t40;

    // 0x140e6819f: or rcx, r9
    rcx = t41;

    // 0x140e681a2: setne cl
    rcx = t42;

    // 0x140e681a8: sete bl
    rbx = t43;

    // 0x140e681ab: and bl, cl
    rbx = t43;

    // 0x140e681c4: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3078;

    // 0x140e681c8: mov r8, rbx
    r8 = v4589;

    // 0x140e681cb: xor r8, rdi
    r8 = t44;

    // 0x140e681ce: imul r8, rdi
    r8 = t45;

    // 0x140e681d2: mov rcx, r8
    rcx = v4600;

    // 0x140e681d5: shr rcx, 0x3c
    rcx = t46;

    // 0x140e681d9: mov rsi, r8
    rsi = v4600;

    // 0x140e681dc: shr rsi, 0x20
    rsi = t47;

    // 0x140e681e0: shr rsi, cl
    rsi = t48;

    // 0x140e681e3: xor rsi, r8
    rsi = t49;

    // 0x140e681f0: mov r10, rbx
    r10 = v4589;

    // 0x140e681f3: xor r10, r9
    r10 = t50;

    // 0x140e681f6: imul r10, r9
    r10 = t51;

    // 0x140e681fa: mov rcx, r10
    rcx = v4647;

    // 0x140e681fd: shr rcx, 0x3c
    rcx = t52;

    // 0x140e68201: mov r8, r10
    r8 = v4647;

    // 0x140e68204: shr r8, 0x20
    r8 = t53;

    // 0x140e68208: shr r8, cl
    r8 = t54;

    // 0x140e6820b: imul rsi, rdi
    rsi = t55;

    // 0x140e6820f: xor r8, r10
    r8 = t56;

    // 0x140e68212: imul r8, r9
    r8 = t57;

    // 0x140e68216: xor r8, rsi
    r8 = t58;

    // 0x140e68223: mov r9, rbx
    r9 = v4589;

    // 0x140e68226: mov r14, rbx
    r14 = v4589;

    // 0x140e68229: xor r9, rdi
    r9 = t59;

    // 0x140e6822c: imul r9, rdi
    r9 = t60;

    // 0x140e68230: mov rcx, r9
    rcx = v4711;

    // 0x140e68233: shr rcx, 0x3c
    rcx = t61;

    // 0x140e68237: mov r10, r9
    r10 = v4711;

    // 0x140e6823a: shr r10, 0x20
    r10 = t62;

    // 0x140e6823e: shr r10, cl
    r10 = t63;

    // 0x140e6824b: xor rcx, r8
    rcx = t64;

    // 0x140e6824e: mov r8, rcx
    r8 = v4742;

    // 0x140e68255: xor r10, r9
    r10 = t65;

    // 0x140e68258: imul r10, rdi
    r10 = t66;

    // 0x140e6825c: xor r10, rsi
    r10 = t67;

    // 0x140e68269: xor r9, r10
    r9 = t68;

    // 0x140e68274: mov r12, qword ptr [rbp - 0x40]
    r12 = v2974;

    // 0x140e6827b: mov r11, qword ptr [rbp - 0x30]
    r11 = v2949;

    // 0x140e68290: sub rdi, rax
    rdi = v4828;

    // 0x140e68293: imul rdi, rcx
    rdi = v4830;

    // 0x140e68297: mov rcx, r8
    rcx = v4749;

    // 0x140e6829a: or rcx, r9
    rcx = t69;

    // 0x140e6829d: sete bl
    rbx = t70;

    // 0x140e682aa: mov r9, r14
    r9 = v4702;

    // 0x140e682ad: xor r9, r8
    r9 = t71;

    // 0x140e682b0: imul r9, r8
    r9 = t72;

    // 0x140e682b4: mov rcx, r9
    rcx = v4864;

    // 0x140e682b7: shr rcx, 0x3c
    rcx = t73;

    // 0x140e682bb: mov r10, r9
    r10 = v4864;

    // 0x140e682be: shr r10, 0x20
    r10 = t74;

    // 0x140e682c2: shr r10, cl
    r10 = t75;

    // 0x140e682c5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3224;

    // 0x140e682c9: mov r13, qword ptr [rbp - 0x20]
    r13 = v3260;

    // 0x140e682d9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3396;

    // 0x140e682dd: mov r13, qword ptr [rbp - 0x38]
    r13 = v3423;

    // 0x140e682e6: xor r10, r9
    r10 = t76;

    // 0x140e682e9: imul r10, r8
    r10 = t77;

    // 0x140e682ed: mov rcx, r11
    rcx = v4808;

    // 0x140e682f0: and cl, bl
    rcx = t78;

    // 0x140e682f2: xor r10, rsi
    r10 = t79;

    // 0x140e682ff: xor rdx, r10
    rdx = t80;

    // 0x140e6830b: sete dl
    rdx = t81;

    // 0x140e6830e: movzx ecx, cl
    rcx = t82;

    // 0x140e68311: and edx, ecx
    rdx = t83;

    // 0x140e68313: mov r10, rdx
    r10 = v4981;

    // 0x140e68324: mov r8, r14
    r8 = v4702;

    // 0x140e68327: xor r8, rdx
    r8 = t84;

    // 0x140e6832a: imul r8, rdx
    r8 = t85;

    // 0x140e6832e: mov rcx, r8
    rcx = v5012;

    // 0x140e68331: shr rcx, 0x3c
    rcx = t86;

    // 0x140e68335: mov r9, r8
    r9 = v5012;

    // 0x140e68338: shr r9, 0x20
    r9 = t87;

    // 0x140e6833c: shr r9, cl
    r9 = t88;

    // 0x140e6833f: xor r9, r8
    r9 = t89;

    // 0x140e68342: imul r9, rdx
    r9 = t90;

    // 0x140e68346: xor r9, rsi
    r9 = t91;

    // 0x140e68349: add rdi, rax
    rdi = v4838;

    // 0x140e6834c: sub r9, rdi
    r9 = t92;

    // 0x140e68359: add r14, r9
    r14 = t93;

    // 0x140e6835c: imul r14, r10
    r14 = t94;

    // 0x140e6836a: mov rsi, r15
    rsi = v4336;

    // 0x140e6836d: xor rsi, rdx
    rsi = t95;

    // 0x140e68370: imul rsi, rdx
    rsi = t96;

    // 0x140e68374: mov rcx, rsi
    rcx = v5100;

    // 0x140e68377: shr rcx, 0x3c
    rcx = t97;

    // 0x140e6837b: mov rax, rsi
    rax = v5100;

    // 0x140e6837e: shr rax, 0x20
    rax = t98;

    // 0x140e68382: shr rax, cl
    rax = t99;

    // 0x140e68385: add r14, rdi
    r14 = t100;

    // 0x140e68388: xor rax, rsi
    rax = t101;

    // 0x140e6838b: imul rax, rdx
    rax = t102;

    // 0x140e68399: mov rsi, r15
    rsi = v4336;

    // 0x140e6839c: xor rsi, rdx
    rsi = t103;

    // 0x140e6839f: imul rsi, rdx
    rsi = t104;

    // 0x140e683a3: mov rcx, rsi
    rcx = v5159;

    // 0x140e683a6: shr rcx, 0x3c
    rcx = t105;

    // 0x140e683aa: mov rdi, rsi
    rdi = v5159;

    // 0x140e683ad: shr rdi, 0x20
    rdi = t106;

    // 0x140e683b1: shr rdi, cl
    rdi = t107;

    // 0x140e683b4: xor rdi, rsi
    rdi = t108;

    // 0x140e683b7: imul rdi, rdx
    rdi = t109;

    // 0x140e683bb: xor rdi, rax
    rdi = t110;

    // 0x140e683c8: xor rdx, rdi
    rdx = t111;

    // 0x140e683d5: mov r8, r15
    r8 = v4336;

    // 0x140e683d8: xor r8, rdi
    r8 = t112;

    // 0x140e683db: imul r8, rdi
    r8 = t113;

    // 0x140e683df: mov rcx, r8
    rcx = v5226;

    // 0x140e683e2: shr rcx, 0x3c
    rcx = t114;

    // 0x140e683e6: mov rsi, r8
    rsi = v5226;

    // 0x140e683e9: shr rsi, 0x20
    rsi = t115;

    // 0x140e683ed: shr rsi, cl
    rsi = t116;

    // 0x140e683f0: xor rsi, r8
    rsi = t117;

    // 0x140e683f3: imul rsi, rdi
    rsi = t118;

    // 0x140e683f7: xor rsi, rax
    rsi = t119;

    // 0x140e68404: mov r8, r15
    r8 = v4336;

    // 0x140e68407: xor r8, rdi
    r8 = t120;

    // 0x140e6840a: imul r8, rdi
    r8 = t121;

    // 0x140e6840e: mov rcx, r8
    rcx = v5284;

    // 0x140e68411: shr rcx, 0x3c
    rcx = t122;

    // 0x140e68415: mov r9, r8
    r9 = v5284;

    // 0x140e68418: shr r9, 0x20
    r9 = t123;

    // 0x140e6841c: shr r9, cl
    r9 = t124;

    // 0x140e68429: xor rcx, rsi
    rcx = t125;

    // 0x140e6842c: or rcx, rdx
    rcx = t126;

    // 0x140e6842f: xor r9, r8
    r9 = t127;

    // 0x140e68432: imul r9, rdi
    r9 = t128;

    // 0x140e68436: xor r9, rax
    r9 = t129;

    // 0x140e68443: xor rdx, r9
    rdx = t130;

    // 0x140e68446: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2930;

    // 0x140e68459: sub r8, r14
    r8 = t131;

    // 0x140e68463: imul r8, rsi
    r8 = v5369;

    // 0x140e68469: or rdx, rcx
    rdx = t132;

    // 0x140e6846c: sete sil
    rsi = t133;

    // 0x140e68470: mov r10, rsi
    r10 = v5408;

    // 0x140e6847d: mov rsi, r15
    rsi = v4336;

    // 0x140e68480: xor rsi, rdx
    rsi = t134;

    // 0x140e68483: imul rsi, rdx
    rsi = t135;

    // 0x140e68487: mov rcx, rsi
    rcx = v5423;

    // 0x140e6848a: shr rcx, 0x3c
    rcx = t136;

    // 0x140e6848e: mov r9, rsi
    r9 = v5423;

    // 0x140e68491: shr r9, 0x20
    r9 = t137;

    // 0x140e68495: shr r9, cl
    r9 = t138;

    // 0x140e68498: and r10d, edi
    r10 = t139;

    // 0x140e6849b: mov r15, r10
    r15 = v5453;

    // 0x140e684a2: xor r9, rsi
    r9 = t140;

    // 0x140e684a5: imul r9, rdx
    r9 = t141;

    // 0x140e684a9: xor r9, rax
    r9 = t142;

    // 0x140e684ac: sub r9, r14
    r9 = t143;

    // 0x140e684af: sub r9, r8
    r9 = t144;

    // 0x140e684bc: add rdi, r9
    rdi = t145;

    // 0x140e684c9: mov r11, qword ptr [rbp - 0x98]
    r11 = v3037;

    // 0x140e684d0: mov rdx, r11
    rdx = v5519;

    // 0x140e684d3: xor rdx, rax
    rdx = t146;

    // 0x140e684d6: imul rdx, rax
    rdx = t147;

    // 0x140e684da: mov rcx, rdx
    rcx = v5530;

    // 0x140e684dd: shr rcx, 0x3c
    rcx = t148;

    // 0x140e684e1: mov r9, rdx
    r9 = v5530;

    // 0x140e684e4: shr r9, 0x20
    r9 = t149;

    // 0x140e684e8: shr r9, cl
    r9 = t150;

    // 0x140e684f5: mov r10, r11
    r10 = v5519;

    // 0x140e684f8: xor r10, rsi
    r10 = t151;

    // 0x140e684fb: imul r10, rsi
    r10 = t152;

    // 0x140e684ff: mov rcx, r10
    rcx = v5570;

    // 0x140e68502: shr rcx, 0x3c
    rcx = t153;

    // 0x140e68506: mov rbx, r10
    rbx = v5570;

    // 0x140e68509: shr rbx, 0x20
    rbx = t154;

    // 0x140e6850d: shr rbx, cl
    rbx = t155;

    // 0x140e68510: xor r9, rdx
    r9 = t156;

    // 0x140e68513: imul r9, rax
    r9 = t157;

    // 0x140e68517: xor rbx, r10
    rbx = t158;

    // 0x140e6851a: imul rbx, rsi
    rbx = t159;

    // 0x140e6851e: imul rdi, r15
    rdi = t160;

    // 0x140e68522: lea rax, [r8 + rdi]
    rax = t161;

    // 0x140e68526: add rax, r14
    rax = t162;

    // 0x140e68529: mov r15, qword ptr [rbp - 0x58]
    r15 = v3381;

    // 0x140e6853d: sub rsi, rax
    rsi = t163;

    // 0x140e68540: add rax, qword ptr [rbp - 0x68]
    rax = t164;

    // 0x140e6854f: add rax, rsi
    rax = v5656;

    // 0x140e68552: xor rbx, r9
    rbx = t165;

    // 0x140e68564: sete dl
    rdx = t166;

    // 0x140e68571: mov rbx, r11
    rbx = v5519;

    // 0x140e68574: xor rbx, r10
    rbx = t167;

    // 0x140e68577: imul rbx, r10
    rbx = t168;

    // 0x140e6857b: mov rcx, rbx
    rcx = v5726;

    // 0x140e6857e: shr rcx, 0x3c
    rcx = t169;

    // 0x140e68582: mov r12, rbx
    r12 = v5726;

    // 0x140e68585: shr r12, 0x20
    r12 = t170;

    // 0x140e68589: shr r12, cl
    r12 = t171;

    // 0x140e6858c: xor r12, rbx
    r12 = t172;

    // 0x140e6858f: imul r12, r10
    r12 = t173;

    // 0x140e68596: xor r12, r9
    r12 = t174;

    // 0x140e685a8: sete bl
    rbx = t175;

    // 0x140e685b5: mov r13, r11
    r13 = v5519;

    // 0x140e685b8: xor r13, r10
    r13 = t176;

    // 0x140e685bb: imul r13, r10
    r13 = t177;

    // 0x140e685bf: mov rcx, r13
    rcx = v5810;

    // 0x140e685c2: shr rcx, 0x3c
    rcx = t178;

    // 0x140e685c6: mov r12, r13
    r12 = v5810;

    // 0x140e685c9: shr r12, 0x20
    r12 = t179;

    // 0x140e685cd: shr r12, cl
    r12 = t180;

    // 0x140e685d0: xor r12, r13
    r12 = t181;

    // 0x140e685d3: imul r12, r10
    r12 = t182;

    // 0x140e685d7: xor r12, r9
    r12 = t183;

    // 0x140e685ea: sete r13b
    r13 = t184;

    // 0x140e685ee: and r13d, ebx
    r13 = t185;

    // 0x140e685fb: mov r12, r11
    r12 = v5519;

    // 0x140e685fe: xor r12, rbx
    r12 = t186;

    // 0x140e68601: imul r12, rbx
    r12 = t187;

    // 0x140e68605: mov rcx, r12
    rcx = v5895;

    // 0x140e68608: shr rcx, 0x3c
    rcx = t188;

    // 0x140e6860c: mov r10, r12
    r10 = v5895;

    // 0x140e6860f: shr r10, 0x20
    r10 = t189;

    // 0x140e68613: shr r10, cl
    r10 = t190;

    // 0x140e68619: xor r10, r12
    r10 = t191;

    // 0x140e6861c: imul r10, rbx
    r10 = t192;

    // 0x140e68620: xor r10, r9
    r10 = t193;

    // 0x140e68623: mov rdx, r10
    rdx = v5942;

    // 0x140e68626: sub rdx, r14
    rdx = t194;

    // 0x140e68629: sub rdx, r8
    rdx = t195;

    // 0x140e6862c: sub rdx, rdi
    rdx = t196;

    // 0x140e6862f: sub rdx, rsi
    rdx = v5967;

    // 0x140e6863c: add rcx, rdx
    rcx = t197;

    // 0x140e68643: add rcx, rax
    rcx = v5681;

    // 0x140e6864a: mov r15, qword ptr [rbp - 0x28]
    r15 = v4981;

    // 0x140e6864e: or r15, qword ptr [rbp - 0x60]
    r15 = t198;

    // 0x140e68652: mov edx, r11d
    rdx = t199;

    // 0x140e68655: and edx, 0x54da940
    rdx = t200;

    // 0x140e6865b: add edx, edx
    rdx = t201;

    // 0x140e68663: lea ebx, [r11 + r8]
    rbx = t202;

    // 0x140e6866c: and ebx, ecx
    rbx = t203;

    // 0x140e6866e: neg edx
    rdx = t204;

    // 0x140e68670: add edx, r11d
    rdx = t205;

    // 0x140e68673: add edx, 0x454da940
    rdx = t206;

    // 0x140e68679: and edx, ecx
    rdx = t207;

    // 0x140e6867b: mov r9, r11
    r9 = v5519;

    // 0x140e6867e: shr r9, 0x1f
    r9 = t208;

    // 0x140e68682: mov rdi, r11
    rdi = v5519;

    // 0x140e68685: shr rdi, 0x1e
    rdi = t209;

    // 0x140e68689: and edi, 0x3b856b21
    rdi = t210;

    // 0x140e68694: setb sil
    rsi = t211;

    // 0x140e6869d: seta r8b
    r8 = t212;

    // 0x140e686a1: add r9d, esi
    r9 = t213;

    // 0x140e686aa: lea r14d, [r9 + r12]
    r14 = t214;

    // 0x140e686ae: mov ebx, r14d
    rbx = t214;

    // 0x140e686b1: and ebx, ecx
    rbx = t215;

    // 0x140e686b3: sub r14d, edi
    r14 = t216;

    // 0x140e686b6: sub r14d, r8d
    r14 = t217;

    // 0x140e686b9: and ecx, r14d
    rcx = t218;

    // 0x140e686bc: shl r14, 0x1f
    r14 = t219;

    // 0x140e686c0: or rdx, r14
    rdx = t220;

    // 0x140e686c3: mov r14, r11
    r14 = v5519;

    // 0x140e686c6: shr r14, 0x3e
    r14 = t221;

    // 0x140e686ca: shr r11, 0x3d
    r11 = t222;

    // 0x140e686ce: and r11b, 2
    r11 = t223;

    // 0x140e686d5: setb r12b
    r12 = t224;

    // 0x140e686e0: sete r9b
    r9 = t225;

    // 0x140e686e4: and sil, r9b
    rsi = t226;

    // 0x140e686e7: or sil, r12b
    rsi = t227;

    // 0x140e686ea: add edi, r8d
    rdi = t228;

    // 0x140e686ed: neg edi
    rdi = t229;

    // 0x140e686f5: sete dil
    rdi = t230;

    // 0x140e686f9: and r8b, dil
    r8 = t231;

    // 0x140e686fe: seta bl
    rbx = t232;

    // 0x140e68701: or bl, r8b
    rbx = t233;

    // 0x140e68704: or bl, r11b
    rbx = t234;

    // 0x140e68707: add sil, r14b
    rsi = t235;

    // 0x140e6870a: not bl
    rbx = t236;

    // 0x140e6870c: add bl, sil
    rbx = t237;

    // 0x140e68719: and rdx, rax
    rdx = t238;

    // 0x140e6871c: movzx esi, bl
    rsi = t239;

    // 0x140e6871f: shl rsi, 0x3e
    rsi = t240;

    // 0x140e68723: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2831;

    // 0x140e6872a: sub rdx, rdi
    rdx = t241;

    // 0x140e6872d: add rdx, rsi
    rdx = t242;

    // 0x140e68730: imul rdx, r15
    rdx = t243;

    // 0x140e68734: mov r8, qword ptr [rbp - 0x48]
    r8 = v3024;

    // 0x140e68738: sub r8, rdi
    r8 = t244;

    // 0x140e6873b: sub r8, rdx
    r8 = t245;

    // 0x140e6873e: mov r11, qword ptr [rbp - 0x30]
    r11 = v5377;

    // 0x140e68742: imul r8, r11
    r8 = v6403;

    // 0x140e68746: add r8, rdx
    r8 = t246;

    // 0x140e68749: add rdi, r8
    rdi = t247;

    // 0x140e6874c: mov rsi, rdi
    rsi = v6425;

    // 0x140e6874f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5453;

    // 0x140e68753: or rdx, qword ptr [rbp - 0x20]
    rdx = v6435;

    // 0x140e68757: mov rdi, rdx
    rdi = v6437;

    // 0x140e6875a: or rdi, r13
    rdi = v6444;

    // 0x140e6875d: neg r8
    r8 = t248;

    // 0x140e68760: imul r8, rdi
    r8 = t249;

    // 0x140e68764: add r8, rsi
    r8 = t250;

    // 0x140e68767: mov rsi, r8
    rsi = v6465;

    // 0x140e6876a: mov rax, qword ptr [rbp - 0x38]
    rax = v4954;

    // 0x140e6876e: or rax, qword ptr [rbp - 0x78]
    rax = t251;

    // 0x140e68772: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2974;

    // 0x140e6877a: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2857;

    // 0x140e68781: mov r9, qword ptr [rbp - 0xe0]
    r9 = v2844;

    // 0x140e68788: sub r9, r8
    r9 = t252;

    // 0x140e6878b: mov r14b, byte ptr [rbp - 1]
    r14 = t253;

    // 0x140e68792: or rax, qword ptr [rbp - 0x80]
    rax = t254;

    // 0x140e68796: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x140e6879d: mov rax, qword ptr [rbp - 0x18]
    rax = v5997;

    // 0x140e687aa: setne sil
    rsi = t255;

    // 0x140e687ae: or sil, r14b
    rsi = t255;

    // 0x140e687b1: and sil, bl
    rsi = t256;

    // 0x140e687b4: movzx esi, sil
    rsi = t257;

    // 0x140e687b8: or rsi, r11
    rsi = t258;

    // 0x140e687bb: or rsi, rdi
    rsi = t259;

    // 0x140e687be: mov rdi, r9
    rdi = v6494;

    // 0x140e687c1: imul rdi, rsi
    rdi = t260;

    // 0x140e687c5: add rdi, r8
    rdi = t261;

    // 0x140e687d7: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3050;

    // 0x140e687e6: add rdi, r9
    rdi = v6605;

    // 0x140e687f1: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3076;

    // 0x140e687f8: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3095;

    // 0x140e687ff: sub r9, rdi
    r9 = v6636;

    // 0x140e6880a: mov rbx, r9
    rbx = v6646;

    // 0x140e6880d: mov r9, rdi
    r9 = v6634;

    // 0x140e68810: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3868;

    // 0x140e68817: sub r15, rax
    r15 = v6656;

    // 0x140e6881a: imul r15, r11
    r15 = v6658;

    // 0x140e6881e: add rax, r15
    rax = v6666;

    // 0x140e68821: add r15, rbx
    r15 = v6666;

    // 0x140e68838: imul r15, rdx
    r15 = t262;

    // 0x140e6883c: add rax, r15
    rax = t263;

    // 0x140e6883f: sub rdi, r15
    rdi = t264;

    // 0x140e68846: add rdi, rax
    rdi = v6712;

    // 0x140e6885b: imul rax, r8
    rax = t265;

    // 0x140e68863: add rax, r8
    rax = v6490;

    // 0x140e6886e: mov rax, qword ptr [rbp - 0x50]
    rax = v3078;

    // 0x140e68872: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4897;

    // 0x140e68879: sub rax, rcx
    rax = v6780;

    // 0x140e6887c: imul rax, rsi
    rax = t266;

    // 0x140e68880: add rax, rcx
    rax = v6792;

    // 0x140e6888b: mov r8, qword ptr [rbp - 0x40]
    r8 = v2974;

    // 0x140e68893: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4569;

    // 0x140e6896c: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2818;

    // 0x140e68a08: add rsi, r10
    rsi = t267;

    // 0x140e68a0b: mov edi, esi
    rdi = t268;

    // 0x140e68a0d: sub edi, eax
    rdi = t269;

    // 0x140e68a0f: sub edi, edx
    rdi = t269;

    // 0x140e68a25: shr rsi, 0x20
    rsi = t270;

    // 0x140e68a29: sub esi, eax
    rsi = t271;

    // 0x140e68a5f: add rdx, rsi
    rdx = v7417;

    // 0x140e68a62: imul rdx, qword ptr [rbp - 0x60]
    rdx = v7419;

    // 0x140e68a77: imul rdi, qword ptr [rbp - 0x28]
    rdi = t272;

    // 0x140e68a7c: sub rsi, rdi
    rsi = t273;

    // 0x140e68a89: add r8, rsi
    r8 = t274;

    // 0x140e68a8c: imul r8, r11
    r8 = v7463;

    // 0x140e68a90: sub rsi, r8
    rsi = t275;

    // 0x140e68a9d: add r9, rsi
    r9 = t276;

    // 0x140e68aa0: imul r9, qword ptr [rbp - 0x10]
    r9 = t277;

    // 0x140e68aa5: sub rsi, r9
    rsi = t278;

    // 0x140e68ab2: add r10, rsi
    r10 = t279;

    // 0x140e68aba: sub rsi, r10
    rsi = v7497;

    // 0x140e68ac7: add r11, rsi
    r11 = t280;

    // 0x140e68ace: add rax, qword ptr [rbp - 0x70]
    rax = v3063;

    // 0x140e68ad5: add rax, rdi
    rax = t281;

    // 0x140e68ad8: add rax, r8
    rax = t282;

    // 0x140e68adb: add rax, r9
    rax = t283;

    // 0x140e68ade: add rax, r10
    rax = v7573;

    // 0x140e68ae1: add rax, r11
    rax = v7581;

    // 0x140e68aee: add rdx, rax
    rdx = t284;

    // 0x140e68af1: add rdx, qword ptr [rbp - 0x18]
    rdx = t285;

    // 0x140e68afc: pop rbp
    rbp = v2057;

    // 0x1403f6c48: mov rsp, r12
    rsp = v6518;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6473;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6584;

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
    rax = v6732;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6761;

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
    rdx = v6796;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f6c58: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t286;
    *(uint8_t*)0x7fff001fee4e = t287;
    *(uint8_t*)0x7fff001fee4d = t288;
    *(uint8_t*)0x7fff001fee4c = t289;
    *(uint8_t*)0x7fff001fee4b = t290;
    *(uint8_t*)0x7fff001fee4a = t291;
    *(uint8_t*)0x7fff001fee49 = t292;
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
    *(uint8_t*)0x7fff001fee77 = t293;
    *(uint8_t*)0x7fff001fee76 = t294;
    *(uint8_t*)0x7fff001fee75 = t295;
    *(uint8_t*)0x7fff001fee74 = t296;
    *(uint8_t*)0x7fff001fee73 = t297;
    *(uint8_t*)0x7fff001fee72 = t298;
    *(uint8_t*)0x7fff001fee71 = t299;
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
    *(uint8_t*)0x7fff001fee97 = t300;
    *(uint8_t*)0x7fff001fee96 = t301;
    *(uint8_t*)0x7fff001fee95 = t302;
    *(uint8_t*)0x7fff001fee94 = t303;
    *(uint8_t*)0x7fff001fee93 = t304;
    *(uint8_t*)0x7fff001fee92 = t305;
    *(uint8_t*)0x7fff001fee91 = t306;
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
    *(uint8_t*)0x7fff001feecf = t307;
    *(uint8_t*)0x7fff001feece = t308;
    *(uint8_t*)0x7fff001feecd = t309;
    *(uint8_t*)0x7fff001feecc = t310;
    *(uint8_t*)0x7fff001feecb = t311;
    *(uint8_t*)0x7fff001feeca = t312;
    *(uint8_t*)0x7fff001feec9 = t313;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t314;
    *(uint8_t*)0x7fff001fee26 = t315;
    *(uint8_t*)0x7fff001fee25 = t316;
    *(uint8_t*)0x7fff001fee24 = t317;
    *(uint8_t*)0x7fff001fee23 = t318;
    *(uint8_t*)0x7fff001fee22 = t319;
    *(uint8_t*)0x7fff001fee21 = t320;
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
    *(uint8_t*)0x7fff001fef2f = t321;
    *(uint8_t*)0x7fff001fef2e = t322;
    *(uint8_t*)0x7fff001fef2d = t323;
    *(uint8_t*)0x7fff001fef2c = t324;
    *(uint8_t*)0x7fff001fef2b = t325;
    *(uint8_t*)0x7fff001fef2a = t326;
    *(uint8_t*)0x7fff001fef29 = t327;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t328;
    *(uint8_t*)0x7fff001fef3e = t329;
    *(uint8_t*)0x7fff001fef3d = t330;
    *(uint8_t*)0x7fff001fef3c = t331;
    *(uint8_t*)0x7fff001fef3b = t332;
    *(uint8_t*)0x7fff001fef3a = t333;
    *(uint8_t*)0x7fff001fef39 = t334;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t335;
    *(uint8_t*)0x7fff001fef46 = t336;
    *(uint8_t*)0x7fff001fef45 = t337;
    *(uint8_t*)0x7fff001fef44 = t338;
    *(uint8_t*)0x7fff001fef43 = t339;
    *(uint8_t*)0x7fff001fef42 = t340;
    *(uint8_t*)0x7fff001fef41 = t341;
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
    *(uint8_t*)0x7fff001fef67 = t342;
    *(uint8_t*)0x7fff001fef66 = t343;
    *(uint8_t*)0x7fff001fef65 = t344;
    *(uint8_t*)0x7fff001fef64 = t345;
    *(uint8_t*)0x7fff001fef63 = t346;
    *(uint8_t*)0x7fff001fef62 = t347;
    *(uint8_t*)0x7fff001fef61 = t348;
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
    *(uint8_t*)0x7fff001fef97 = t349;
    *(uint8_t*)0x7fff001fef96 = t350;
    *(uint8_t*)0x7fff001fef95 = t351;
    *(uint8_t*)0x7fff001fef94 = t352;
    *(uint8_t*)0x7fff001fef93 = t353;
    *(uint8_t*)0x7fff001fef92 = t354;
    *(uint8_t*)0x7fff001fef91 = t355;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t356;
    *(uint8_t*)0x7fff001fef9e = t357;
    *(uint8_t*)0x7fff001fef9d = t358;
    *(uint8_t*)0x7fff001fef9c = t359;
    *(uint8_t*)0x7fff001fef9b = t360;
    *(uint8_t*)0x7fff001fef9a = t361;
    *(uint8_t*)0x7fff001fef99 = t362;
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
    *(uint8_t*)0x7fff001fefb7 = t363;
    *(uint8_t*)0x7fff001fefb6 = t364;
    *(uint8_t*)0x7fff001fefb5 = t365;
    *(uint8_t*)0x7fff001fefb4 = t366;
    *(uint8_t*)0x7fff001fefb3 = t367;
    *(uint8_t*)0x7fff001fefb2 = t368;
    *(uint8_t*)0x7fff001fefb1 = t369;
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

    // 0x14044e233: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142274eef: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142274efd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142274f0f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x142274f24: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x140e67c08: push rbp
    *(uint8_t*)0x7fff001fee37 = t342;
    *(uint8_t*)0x7fff001fee36 = t343;
    *(uint8_t*)0x7fff001fee35 = t344;
    *(uint8_t*)0x7fff001fee34 = t345;
    *(uint8_t*)0x7fff001fee33 = t346;
    *(uint8_t*)0x7fff001fee32 = t347;
    *(uint8_t*)0x7fff001fee31 = t348;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e67c17: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xa;
    *(uint8_t*)0x7fff001fedce = 0x34;
    *(uint8_t*)0x7fff001fedcd = 0xa;
    *(uint8_t*)0x7fff001fedcc = 0x9e;
    *(uint8_t*)0x7fff001fedcb = 0x8;
    *(uint8_t*)0x7fff001fedca = 0x45;
    *(uint8_t*)0x7fff001fedc9 = 0xf;
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x140e67c20: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t370;
    *(uint8_t*)0x7fff001fed5e = t371;
    *(uint8_t*)0x7fff001fed5d = t372;
    *(uint8_t*)0x7fff001fed5c = t373;
    *(uint8_t*)0x7fff001fed5b = t374;
    *(uint8_t*)0x7fff001fed5a = t375;
    *(uint8_t*)0x7fff001fed59 = t376;
    *(uint64_t*)0x7fff001fed58 = v2831;

    // 0x140e67c2c: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t377;
    *(uint8_t*)0x7fff001fed56 = t378;
    *(uint8_t*)0x7fff001fed55 = t379;
    *(uint8_t*)0x7fff001fed54 = t380;
    *(uint8_t*)0x7fff001fed53 = t381;
    *(uint8_t*)0x7fff001fed52 = t382;
    *(uint8_t*)0x7fff001fed51 = t383;
    *(uint64_t*)0x7fff001fed50 = v2844;

    // 0x140e67c5d: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t384;
    *(uint8_t*)0x7fff001fed66 = t385;
    *(uint8_t*)0x7fff001fed65 = t386;
    *(uint8_t*)0x7fff001fed64 = t387;
    *(uint8_t*)0x7fff001fed63 = t388;
    *(uint8_t*)0x7fff001fed62 = t389;
    *(uint8_t*)0x7fff001fed61 = t390;
    *(uint64_t*)0x7fff001fed60 = v2857;

    // 0x140e67c80: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x63b46adcf9ee5fb8;

    // 0x140e67c96: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x9e45b38c0240067e;

    // 0x140e67ca0: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2949;

    // 0x140e67cae: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x9e45b38c0240067d;

    // 0x140e67cb7: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140e67cc0: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2930;

    // 0x140e67cd6: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t391;
    *(uint8_t*)0x7fff001fedee = t392;
    *(uint8_t*)0x7fff001feded = t393;
    *(uint8_t*)0x7fff001fedec = t394;
    *(uint8_t*)0x7fff001fedeb = t395;
    *(uint8_t*)0x7fff001fedea = t396;
    *(uint8_t*)0x7fff001fede9 = t397;
    *(uint64_t*)0x7fff001fede8 = v3024;

    // 0x140e67ce2: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t398;
    *(uint8_t*)0x7fff001fed9e = t399;
    *(uint8_t*)0x7fff001fed9d = t400;
    *(uint8_t*)0x7fff001fed9c = t401;
    *(uint8_t*)0x7fff001fed9b = t402;
    *(uint8_t*)0x7fff001fed9a = t403;
    *(uint8_t*)0x7fff001fed99 = t404;
    *(uint64_t*)0x7fff001fed98 = v3037;

    // 0x140e67cf1: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v3050;

    // 0x140e67d00: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v3063;

    // 0x140e67d14: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t405;
    *(uint8_t*)0x7fff001fede6 = t406;
    *(uint8_t*)0x7fff001fede5 = t407;
    *(uint8_t*)0x7fff001fede4 = t408;
    *(uint8_t*)0x7fff001fede3 = t409;
    *(uint8_t*)0x7fff001fede2 = t410;
    *(uint8_t*)0x7fff001fede1 = t411;
    *(uint64_t*)0x7fff001fede0 = v3078;

    // 0x140e67d45: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3095;

    // 0x140e67d52: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e67d6c: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e67d93: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3224;

    // 0x140e67da4: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v3260;

    // 0x140e67dfc: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0xdd;
    *(uint8_t*)0x7fff001fedf6 = 0x1;
    *(uint8_t*)0x7fff001fedf5 = 0x36;
    *(uint8_t*)0x7fff001fedf4 = 0x7b;
    *(uint8_t*)0x7fff001fedf3 = 0x14;
    *(uint8_t*)0x7fff001fedf2 = 0xb2;
    *(uint8_t*)0x7fff001fedf1 = 0x92;
    *(uint64_t*)0x7fff001fedf0 = v2974;

    // 0x140e67e00: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf4c3e79ddc1537c0;

    // 0x140e67e06: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3381;

    // 0x140e67e14: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3396;

    // 0x140e67e1f: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3423;

    // 0x140e67e30: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3076;

    // 0x140e67e6e: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x140e67ebd: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e67ec5: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e67f04: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e67f0a: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e67f20: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e67f2c: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e67f55: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xfe;
    *(uint8_t*)0x7fff001fed96 = 0x35;
    *(uint8_t*)0x7fff001fed95 = 0x73;
    *(uint8_t*)0x7fff001fed94 = 0x3f;
    *(uint8_t*)0x7fff001fed93 = 0x51;
    *(uint8_t*)0x7fff001fed92 = 0xdf;
    *(uint8_t*)0x7fff001fed91 = 0x71;
    *(uint64_t*)0x7fff001fed90 = v3868;

    // 0x140e68087: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0xc3;
    *(uint8_t*)0x7fff001fed8e = 0x7;
    *(uint8_t*)0x7fff001fed8d = 0xca;
    *(uint8_t*)0x7fff001fed8c = 0x8d;
    *(uint8_t*)0x7fff001fed8b = 0xb4;
    *(uint8_t*)0x7fff001fed8a = 0x1b;
    *(uint8_t*)0x7fff001fed89 = 0x42;
    *(uint64_t*)0x7fff001fed88 = v4223;

    // 0x140e680ab: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x80ab365a62367134;

    // 0x140e681b3: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4569;

    // 0x140e68251: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t412;
    *(uint8_t*)0x7fff001fedb6 = t413;
    *(uint8_t*)0x7fff001fedb5 = t414;
    *(uint8_t*)0x7fff001fedb4 = t415;
    *(uint8_t*)0x7fff001fedb3 = t416;
    *(uint8_t*)0x7fff001fedb2 = t417;
    *(uint8_t*)0x7fff001fedb1 = t418;
    *(uint64_t*)0x7fff001fedb0 = v4742;

    // 0x140e6826c: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t419;
    *(uint8_t*)0x7fff001fedbe = t420;
    *(uint8_t*)0x7fff001fedbd = t421;
    *(uint8_t*)0x7fff001fedbc = t422;
    *(uint8_t*)0x7fff001fedbb = t423;
    *(uint8_t*)0x7fff001fedba = t424;
    *(uint8_t*)0x7fff001fedb9 = t425;
    *(uint64_t*)0x7fff001fedb8 = v4782;

    // 0x140e68282: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4810;

    // 0x140e682d2: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4897;

    // 0x140e682e1: mov qword ptr [r13 + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0xfe;
    *(uint8_t*)0x7fff001ff00e = 0x35;
    *(uint8_t*)0x7fff001ff00d = 0x73;
    *(uint8_t*)0x7fff001ff00c = 0x3f;
    *(uint8_t*)0x7fff001ff00b = 0x51;
    *(uint8_t*)0x7fff001ff00a = 0xdf;
    *(uint8_t*)0x7fff001ff009 = 0x71;
    *(uint64_t*)0x7fff001ff008 = v3968;

    // 0x140e68302: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t426;
    *(uint8_t*)0x7fff001fedfe = t427;
    *(uint8_t*)0x7fff001fedfd = t428;
    *(uint8_t*)0x7fff001fedfc = t429;
    *(uint8_t*)0x7fff001fedfb = t430;
    *(uint8_t*)0x7fff001fedfa = t431;
    *(uint8_t*)0x7fff001fedf9 = t432;
    *(uint64_t*)0x7fff001fedf8 = v4954;

    // 0x140e6830e: movzx ecx, cl
    *(bytes<0>*)<sym> = t433;
    *(bytes<0>*)<sym> = t434;

    // 0x140e68311: and edx, ecx
    *(bytes<0>*)<sym> = t435;

    // 0x140e68316: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t436;
    *(uint8_t*)0x7fff001fee0e = t437;
    *(uint8_t*)0x7fff001fee0d = t438;
    *(uint8_t*)0x7fff001fee0c = t439;
    *(uint8_t*)0x7fff001fee0b = t440;
    *(uint8_t*)0x7fff001fee0a = t441;
    *(uint8_t*)0x7fff001fee09 = t442;
    *(uint64_t*)0x7fff001fee08 = v4981;

    // 0x140e6845f: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5377;

    // 0x140e68498: and r10d, edi
    *(bytes<0>*)<sym> = t443;

    // 0x140e6849e: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t444;
    *(uint8_t*)0x7fff001fee26 = t445;
    *(uint8_t*)0x7fff001fee25 = t446;
    *(uint8_t*)0x7fff001fee24 = t447;
    *(uint8_t*)0x7fff001fee23 = t448;
    *(uint8_t*)0x7fff001fee22 = t449;
    *(uint8_t*)0x7fff001fee21 = t450;
    *(uint64_t*)0x7fff001fee20 = v5453;

    // 0x140e68547: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5664;

    // 0x140e68561: cmp rbx, rcx
    *(bytes<0>*)<sym> = t451;

    // 0x140e685a5: cmp r12, rcx
    *(bytes<0>*)<sym> = t452;

    // 0x140e685e7: cmp r12, rcx
    *(bytes<0>*)<sym> = t453;

    // 0x140e685ee: and r13d, ebx
    *(bytes<0>*)<sym> = t454;

    // 0x140e68646: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t455;
    *(uint8_t*)0x7fff001fee1e = t456;
    *(uint8_t*)0x7fff001fee1d = t457;
    *(uint8_t*)0x7fff001fee1c = t458;
    *(uint8_t*)0x7fff001fee1b = t459;
    *(uint8_t*)0x7fff001fee1a = t460;
    *(uint8_t*)0x7fff001fee19 = t461;
    *(uint64_t*)0x7fff001fee18 = v5997;

    // 0x140e68652: mov edx, r11d
    *(bytes<0>*)<sym> = t462;

    // 0x140e68655: and edx, 0x54da940
    *(bytes<0>*)<sym> = t463;

    // 0x140e6865b: add edx, edx
    *(bytes<0>*)<sym> = t464;

    // 0x140e68663: lea ebx, [r11 + r8]
    *(bytes<0>*)<sym> = t465;

    // 0x140e6866c: and ebx, ecx
    *(bytes<0>*)<sym> = t466;

    // 0x140e6866e: neg edx
    *(bytes<0>*)<sym> = t467;

    // 0x140e68670: add edx, r11d
    *(bytes<0>*)<sym> = t468;

    // 0x140e68673: add edx, 0x454da940
    *(bytes<0>*)<sym> = t469;

    // 0x140e68679: and edx, ecx
    *(bytes<0>*)<sym> = t470;

    // 0x140e68689: and edi, 0x3b856b21
    *(bytes<0>*)<sym> = t471;

    // 0x140e68691: cmp ebx, r8d
    *(bytes<0>*)<sym> = t472;

    // 0x140e6869b: cmp edx, ebx
    *(bytes<0>*)<sym> = t473;

    // 0x140e686a1: add r9d, esi
    *(bytes<0>*)<sym> = t474;

    // 0x140e686aa: lea r14d, [r9 + r12]
    *(bytes<0>*)<sym> = t475;

    // 0x140e686b1: and ebx, ecx
    *(bytes<0>*)<sym> = t476;

    // 0x140e686b3: sub r14d, edi
    *(bytes<0>*)<sym> = t477;

    // 0x140e686b6: sub r14d, r8d
    *(bytes<0>*)<sym> = t478;

    // 0x140e686b9: and ecx, r14d
    *(bytes<0>*)<sym> = t479;

    // 0x140e686d2: cmp ebx, r12d
    *(bytes<0>*)<sym> = t480;

    // 0x140e686d9: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t481;

    // 0x140e686ea: add edi, r8d
    *(bytes<0>*)<sym> = t482;

    // 0x140e686ed: neg edi
    *(bytes<0>*)<sym> = t483;

    // 0x140e686ef: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = t484;

    // 0x140e686fc: cmp ecx, ebx
    *(bytes<0>*)<sym> = t485;

    // 0x140e6871c: movzx esi, bl
    *(bytes<0>*)<sym> = t486;
    *(bytes<0>*)<sym> = t487;

    // 0x140e687a1: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t488;
    *(uint8_t*)0x7fff001fee46 = t489;
    *(uint8_t*)0x7fff001fee45 = t490;
    *(uint8_t*)0x7fff001fee44 = t491;
    *(uint8_t*)0x7fff001fee43 = t492;
    *(uint8_t*)0x7fff001fee42 = t493;
    *(uint8_t*)0x7fff001fee41 = t494;
    *(uint64_t*)0x7fff001fee40 = v6520;

    // 0x140e687a5: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t495;
    *(uint8_t*)0x7fff001fee4e = t496;
    *(uint8_t*)0x7fff001fee4d = t497;
    *(uint8_t*)0x7fff001fee4c = t498;
    *(uint8_t*)0x7fff001fee4b = t499;
    *(uint8_t*)0x7fff001fee4a = t500;
    *(uint8_t*)0x7fff001fee49 = t501;
    *(uint64_t*)0x7fff001fee48 = v6473;

    // 0x140e687b4: movzx esi, sil
    *(bytes<0>*)<sym> = t502;
    *(bytes<0>*)<sym> = t503;

    // 0x140e687c8: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t504;
    *(uint8_t*)0x7fff001fee76 = t505;
    *(uint8_t*)0x7fff001fee75 = t506;
    *(uint8_t*)0x7fff001fee74 = t507;
    *(uint8_t*)0x7fff001fee73 = t508;
    *(uint8_t*)0x7fff001fee72 = t509;
    *(uint8_t*)0x7fff001fee71 = t510;
    *(uint64_t*)0x7fff001fee70 = v6584;

    // 0x140e687e9: mov qword ptr [r12 + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6615;

    // 0x140e68849: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t511;
    *(uint8_t*)0x7fff001fef36 = t512;
    *(uint8_t*)0x7fff001fef35 = t513;
    *(uint8_t*)0x7fff001fef34 = t514;
    *(uint8_t*)0x7fff001fef33 = t515;
    *(uint8_t*)0x7fff001fef32 = t516;
    *(uint8_t*)0x7fff001fef31 = t517;
    *(uint64_t*)0x7fff001fef30 = v6732;

    // 0x140e68866: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t518;
    *(uint8_t*)0x7fff001fef66 = t519;
    *(uint8_t*)0x7fff001fef65 = t520;
    *(uint8_t*)0x7fff001fef64 = t521;
    *(uint8_t*)0x7fff001fef63 = t522;
    *(uint8_t*)0x7fff001fef62 = t523;
    *(uint8_t*)0x7fff001fef61 = t524;
    *(uint64_t*)0x7fff001fef60 = v6761;

    // 0x140e68883: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t525;
    *(uint8_t*)0x7fff001fefb6 = t526;
    *(uint8_t*)0x7fff001fefb5 = t527;
    *(uint8_t*)0x7fff001fefb4 = t528;
    *(uint8_t*)0x7fff001fefb3 = t529;
    *(uint8_t*)0x7fff001fefb2 = t530;
    *(uint8_t*)0x7fff001fefb1 = t531;
    *(uint64_t*)0x7fff001fefb0 = v6796;

    // 0x140e688c4: mov dword ptr [r12 + 0x198], eax
    *(uint8_t*)0x7fff001fefdb = 0xe4;
    *(uint8_t*)0x7fff001fefda = 0xdd;
    *(uint8_t*)0x7fff001fefd9 = 0x3a;
    *(uint32_t*)0x7fff001fefd8 = 0xe4dd3ac1;

    // 0x140e688f6: mov dword ptr [r12 + 0x19c], eax
    *(uint8_t*)0x7fff001fefdf = 0x52;
    *(uint8_t*)0x7fff001fefde = 0x82;
    *(uint8_t*)0x7fff001fefdd = 0xc8;
    *(uint8_t*)0x7fff001fefdc = 0x94;
    *(uint32_t*)0x7fff001fefdc = 0x5282c894;

    // 0x140e68928: mov dword ptr [r12 + 0x1a0], eax
    *(uint8_t*)0x7fff001fefe3 = 0xd6;
    *(uint8_t*)0x7fff001fefe2 = 0xc6;
    *(uint8_t*)0x7fff001fefe1 = 0x51;
    *(uint32_t*)0x7fff001fefe0 = 0xd6c6514e;

    // 0x140e6895a: mov dword ptr [r12 + 0x1a4], eax
    *(uint8_t*)0x7fff001fefe7 = 0xb9;
    *(uint8_t*)0x7fff001fefe6 = 0xa3;
    *(uint8_t*)0x7fff001fefe5 = 0x35;
    *(uint8_t*)0x7fff001fefe4 = 0xd5;
    *(uint32_t*)0x7fff001fefe4 = 0xb9a335d5;

    // 0x140e68999: mov dword ptr [r12 + 0x1a8], edx
    *(uint8_t*)0x7fff001fefeb = 0x7e;
    *(uint8_t*)0x7fff001fefea = 0x10;
    *(uint8_t*)0x7fff001fefe9 = 0x2a;
    *(uint32_t*)0x7fff001fefe8 = 0x7e102adf;

    // 0x140e689d5: mov dword ptr [r12 + 0x1ac], esi
    *(uint8_t*)0x7fff001fefef = 0x49;
    *(uint8_t*)0x7fff001fefee = 0x9f;
    *(uint8_t*)0x7fff001fefed = 0x4f;
    *(uint8_t*)0x7fff001fefec = 0x1a;
    *(uint32_t*)0x7fff001fefec = 0x499f4f1a;

    // 0x140e68a0b: mov edi, esi
    *(bytes<0>*)<sym> = t532;

    // 0x140e68a0d: sub edi, eax
    *(bytes<0>*)<sym> = t533;

    // 0x140e68a19: mov dword ptr [r12 + 0x1b0], edi
    *(uint8_t*)0x7fff001feff3 = 0xa3;
    *(uint8_t*)0x7fff001feff2 = 0xd9;
    *(uint8_t*)0x7fff001feff1 = 0xb0;
    *(uint8_t*)0x7fff001feff0 = 0xaa;
    *(uint32_t*)0x7fff001feff0 = 0xa3d9b0aa;

    // 0x140e68a29: sub esi, eax
    *(bytes<0>*)<sym> = t534;

    // 0x140e68a31: mov dword ptr [r12 + 0x1b4], esi
    *(uint8_t*)0x7fff001feff7 = 0x8a;
    *(uint8_t*)0x7fff001feff6 = 0x3f;
    *(uint8_t*)0x7fff001feff5 = 0xcb;
    *(uint8_t*)0x7fff001feff4 = 0x52;
    *(uint32_t*)0x7fff001feff4 = 0x8a3fcb52;

    // 0x1403f6c4b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x6c;
    *(uint64_t*)0x7fff001fee38 = 0x1403f6c50;

    // 0x1403f6c58: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x6c;
    *(uint64_t*)0x7fff001feff8 = 0x1403f6c5c;

    // 0xfe35733f51df717f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t535;
    *(uint8_t*)0xfe35733f51df717f = t535;

    // 0xfe35733f51df7181: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t536;
    *(uint8_t*)0xfe35733f51df717f = t536;

    // 0xfe35733f51df7183: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t537;
    *(uint8_t*)0xfe35733f51df717f = t537;

    // 0xfe35733f51df7185: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t538;
    *(uint8_t*)0xfe35733f51df717f = t538;

    // 0xfe35733f51df7187: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t539;
    *(uint8_t*)0xfe35733f51df717f = t539;

    // 0xfe35733f51df7189: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t540;
    *(uint8_t*)0xfe35733f51df717f = t540;

    // 0xfe35733f51df718b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t541;
    *(uint8_t*)0xfe35733f51df717f = t541;

    // 0xfe35733f51df718d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t542;
    *(uint8_t*)0xfe35733f51df717f = t542;

    // 0xfe35733f51df718f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t543;
    *(uint8_t*)0xfe35733f51df717f = t543;

    // 0xfe35733f51df7191: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t544;
    *(uint8_t*)0xfe35733f51df717f = t544;

    // 0xfe35733f51df7193: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t545;
    *(uint8_t*)0xfe35733f51df717f = t545;

    // 0xfe35733f51df7195: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t546;
    *(uint8_t*)0xfe35733f51df717f = t546;

    // 0xfe35733f51df7197: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t547;
    *(uint8_t*)0xfe35733f51df717f = t547;

    // 0xfe35733f51df7199: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t548;
    *(uint8_t*)0xfe35733f51df717f = t548;

    // 0xfe35733f51df719b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t549;
    *(uint8_t*)0xfe35733f51df717f = t549;

    // 0xfe35733f51df719d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t550;
    *(uint8_t*)0xfe35733f51df717f = t550;

    // 0xfe35733f51df719f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t551;
    *(uint8_t*)0xfe35733f51df717f = t551;

    // 0xfe35733f51df71a1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t552;
    *(uint8_t*)0xfe35733f51df717f = t552;

    // 0xfe35733f51df71a3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t553;
    *(uint8_t*)0xfe35733f51df717f = t553;

    // 0xfe35733f51df71a5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t554;
    *(uint8_t*)0xfe35733f51df717f = t554;

    // 0xfe35733f51df71a7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t555;
    *(uint8_t*)0xfe35733f51df717f = t555;

    // 0xfe35733f51df71a9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t556;
    *(uint8_t*)0xfe35733f51df717f = t556;

    // 0xfe35733f51df71ab: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t557;
    *(uint8_t*)0xfe35733f51df717f = t557;

    // 0xfe35733f51df71ad: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t558;
    *(uint8_t*)0xfe35733f51df717f = t558;

    // 0xfe35733f51df71af: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t559;
    *(uint8_t*)0xfe35733f51df717f = t559;

    // 0xfe35733f51df71b1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t560;
    *(uint8_t*)0xfe35733f51df717f = t560;

    // 0xfe35733f51df71b3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t561;
    *(uint8_t*)0xfe35733f51df717f = t561;

    // 0xfe35733f51df71b5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t562;
    *(uint8_t*)0xfe35733f51df717f = t562;

    // 0xfe35733f51df71b7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t563;
    *(uint8_t*)0xfe35733f51df717f = t563;

    // 0xfe35733f51df71b9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t564;
    *(uint8_t*)0xfe35733f51df717f = t564;

    // 0xfe35733f51df71bb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t565;
    *(uint8_t*)0xfe35733f51df717f = t565;

    // 0xfe35733f51df71bd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t566;
    *(uint8_t*)0xfe35733f51df717f = t566;

    // 0xfe35733f51df71bf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t567;
    *(uint8_t*)0xfe35733f51df717f = t567;

    // 0xfe35733f51df71c1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t568;
    *(uint8_t*)0xfe35733f51df717f = t568;

    // 0xfe35733f51df71c3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t569;
    *(uint8_t*)0xfe35733f51df717f = t569;

    // 0xfe35733f51df71c5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t570;
    *(uint8_t*)0xfe35733f51df717f = t570;

    // 0xfe35733f51df71c7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t571;
    *(uint8_t*)0xfe35733f51df717f = t571;

    // 0xfe35733f51df71c9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t572;
    *(uint8_t*)0xfe35733f51df717f = t572;

    // 0xfe35733f51df71cb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t573;
    *(uint8_t*)0xfe35733f51df717f = t573;

    // 0xfe35733f51df71cd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t574;
    *(uint8_t*)0xfe35733f51df717f = t574;

    // 0xfe35733f51df71cf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t575;
    *(uint8_t*)0xfe35733f51df717f = t575;

    // 0xfe35733f51df71d1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t576;
    *(uint8_t*)0xfe35733f51df717f = t576;

    // 0xfe35733f51df71d3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t577;
    *(uint8_t*)0xfe35733f51df717f = t577;
```
