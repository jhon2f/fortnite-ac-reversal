# Devirtualized pseudocode — chain driver_14045fb1b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045fb1b` |
| seed | `0xfcd141ffaf4df9cd` |
| insns_emulated | `4000` |
| expected_insns | `1075` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x165e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1015 |
| raw mem_writes | 6917 |
| stmts after lifting | 7932 |
| constant-only writes before fold | 6930 |
| constant-only writes after fold  | 6930 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 6318 |
| CSE duplicate RHS avoided | 37 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff090
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1660
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3065)
    t2 = (v2805 - v3063)
    t3 = (v3909 ^ v3907)
    t4 = (v3911 * v3907)
    t5 = (v3922 >> 0x3c)
    t6 = (v3948 >> 0x3a)
    t7 = zext<?>(v3959)
    t8 = (v3952 >> (zext<64>(extract<7:0>(v3924)) & 0x3f))
    t9 = (v3962 ^ v3918)
   t10 = (v3978 ^ v3976)
   t11 = (v3980 * v3976)
   t12 = (v3991 >> 0x3c)
   t13 = (v4000 >> 0x3a)
   t14 = zext<?>(v4011)
   t15 = (v4004 >> (zext<64>(extract<7:0>(v3993)) & 0x3f))
   t16 = (v3969 * v3907)
   t17 = (v4014 ^ v3987)
   t18 = (v4025 * v3976)
   t19 = (v4032 ^ v4021)
   t20 = (v4045 ^ v4043)
   t21 = (v4047 * v4043)
   t22 = (v4058 >> 0x3c)
   t23 = (v4067 >> 0x3a)
   t24 = zext<?>(v4078)
   t25 = (v4071 >> (zext<64>(extract<7:0>(v4060)) & 0x3f))
   t26 = (v4088 + v4036)
   t27 = (v4081 ^ v4054)
   t28 = (v4098 * v4043)
   t29 = (v4105 ^ v4021)
   t30 = (v4118 ^ v4116)
   t31 = (v4120 * v4116)
   t32 = (v4131 >> 0x3c)
   t33 = (v4140 >> 0x3a)
   t34 = zext<?>(v4151)
   t35 = (v4144 >> (zext<64>(extract<7:0>(v4133)) & 0x3f))
   t36 = (v4161 ^ v4109)
   t37 = (v4154 ^ v4127)
   t38 = (v4170 * v4116)
   t39 = (v4177 ^ v4021)
   t40 = (v4188 ^ v4181)
   t41 = (v4190 | v4163)
   t42 = concat(0x0, ((v4209 == 1) ? 0x1 : 0x0))
   t43 = (v3068 ^ v4213)
   t44 = (v4215 * v4213)
   t45 = (v4226 >> 0x3c)
   t46 = (v4235 >> 0x3a)
   t47 = zext<?>(v4246)
   t48 = (v4239 >> (zext<64>(extract<7:0>(v4228)) & 0x3f))
   t49 = (v4249 ^ v4222)
   t50 = (v4256 * v4213)
   t51 = (v4263 ^ v4021)
   t52 = concat(0x0, ((v4289 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v4358)
   t54 = (v4090 * v4359)
   t55 = (v4573 - v4532)
   t56 = (v4583 + v4532)
   t57 = (v4763 - v4770)
   t58 = (v4786 + v4778)
   t59 = (v4804 ^ v4800)
   t60 = (v4806 * v4800)
   t61 = (v4817 >> 0x3c)
   t62 = zext<?>(v4854)
   t63 = (v4847 >> (zext<64>(extract<7:0>(v4819)) & 0x3f))
   t64 = (v4874 ^ v4872)
   t65 = (v4876 * v4872)
   t66 = (v4887 >> 0x3c)
   t67 = zext<?>(v4907)
   t68 = (v4900 >> (zext<64>(extract<7:0>(v4889)) & 0x3f))
   t69 = (v4857 ^ v4813)
   t70 = (v4917 * v4800)
   t71 = (v4910 ^ v4883)
   t72 = (v4928 * v4872)
   t73 = (v4924 ^ v4935)
   t74 = (v4948 ^ v4946)
   t75 = (v4950 * v4946)
   t76 = (v4961 >> 0x3c)
   t77 = zext<?>(v4981)
   t78 = (v4974 >> (zext<64>(extract<7:0>(v4963)) & 0x3f))
   t79 = (v4991 ^ v4939)
   t80 = (v4984 ^ v4957)
   t81 = (v5000 * v4946)
   t82 = (v5007 ^ v4935)
   t83 = (v5018 ^ v5011)
   t84 = (v5040 - v4864)
   t85 = (v5020 | v4993)
   t86 = concat(0x0, ((v5074 == 1) ? 0x1 : 0x0))
   t87 = (v5098 ^ v5096)
   t88 = (v5100 * v5096)
   t89 = (v5111 >> 0x3c)
   t90 = zext<?>(v5131)
   t91 = (v5124 >> (zext<64>(extract<7:0>(v5113)) & 0x3f))
   t92 = (v5134 ^ v5107)
   t93 = (v5141 * v5096)
   t94 = (v5148 ^ v4935)
   t95 = (v5159 ^ v5152)
   t96 = concat(0x0, ((v5166 == 1) ? 0x1 : 0x0))
   t97 = (v5205 ^ v5203)
   t98 = (v5207 * v5203)
   t99 = (v5218 >> 0x3c)
  t100 = zext<?>(v5238)
  t101 = (v5231 >> (zext<64>(extract<7:0>(v5220)) & 0x3f))
  t102 = (v5241 ^ v5214)
  t103 = (v5248 * v5203)
  t104 = (v5255 ^ v4935)
  t105 = (v5259 - v4864)
  t106 = (v5295 + v5274)
  t107 = (v5307 ^ v5305)
  t108 = (v5309 * v5305)
  t109 = (v5320 >> 0x3c)
  t110 = (v5359 >> 0x34)
  t111 = zext<?>(v5370)
  t112 = (v5363 >> (zext<64>(extract<7:0>(v5322)) & 0x3f))
  t113 = (v5373 ^ v5316)
  t114 = (v5389 ^ v5387)
  t115 = (v5391 * v5387)
  t116 = (v5402 >> 0x3c)
  t117 = (v5411 >> 0x34)
  t118 = zext<?>(v5422)
  t119 = (v5415 >> (zext<64>(extract<7:0>(v5404)) & 0x3f))
  t120 = (v5380 * v5305)
  t121 = (v5425 ^ v5398)
  t122 = (v5436 * v5387)
  t123 = (v5432 ^ v5443)
  t124 = (v5456 ^ v5454)
  t125 = (v5458 * v5454)
  t126 = (v5469 >> 0x3c)
  t127 = (v5478 >> 0x34)
  t128 = zext<?>(v5489)
  t129 = (v5482 >> (zext<64>(extract<7:0>(v5471)) & 0x3f))
  t130 = (v5499 ^ v5447)
  t131 = (v5492 ^ v5465)
  t132 = (v5508 * v5454)
  t133 = (v5515 ^ v5443)
  t134 = (v5526 ^ v5519)
  t135 = (v5560 - v5552)
  t136 = (v5528 | v5501)
  t137 = concat(0x3fa030a3b1b240, ((v5592 == 1) ? 0x1 : 0x0))
  t138 = (v5598 ^ v5596)
  t139 = (v5600 * v5596)
  t140 = (v5611 >> 0x3c)
  t141 = (v5620 >> 0x34)
  t142 = zext<?>(v5631)
  t143 = (v5624 >> (zext<64>(extract<7:0>(v5613)) & 0x3f))
  t144 = (v5634 ^ v5607)
  t145 = (v5648 * v5596)
  t146 = (v5655 ^ v5443)
  t147 = concat(0x0, ((v5681 == 1) ? 0x1 : 0x0))
  t148 = (v5689 ^ v5687)
  t149 = (v5691 * v5687)
  t150 = (v5702 >> 0x3c)
  t151 = (v5711 >> 0x34)
  t152 = zext<?>(v5722)
  t153 = (v5715 >> (zext<64>(extract<7:0>(v5704)) & 0x3f))
  t154 = (v5725 ^ v5698)
  t155 = (v5752 * v5687)
  t156 = (v5759 ^ v5443)
  t157 = (v5763 - v4864)
  t158 = (v5813 + v5805)
  t159 = (v5552 + v2883)
  t160 = (v5839 + v5831)
  t161 = zext<?>(v5872)
  t162 = zext<?>(v5877)
  t163 = zext<?>(v5885)
  t164 = zext<?>(v5894)
  t165 = zext<?>(v5901)
  t166 = (v5917 >> 0x1d)
  t167 = zext<?>(v5926)
  t168 = zext<?>(v5945)
  t169 = zext<?>(v5953)
  t170 = (v5961 >> 0x1e)
  t171 = zext<?>(v5981)
  t172 = concat(0x0, (((~(v6000) & ~(v6004)) == 1) ? 0x1 : 0x0))
  t173 = concat(0x0, (((~(v6017) & ~(v6021)) == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v6025)
  t175 = zext<?>(v6036)
  t176 = zext<?>(v6044)
  t177 = zext<?>(v6053)
  t178 = zext<?>(v6062)
  t179 = (v6054 << 0x1e)
  t180 = (v5954 | v6070)
  t181 = (v6093 >> 0x3b)
  t182 = (v6109 >> 0x3c)
  t183 = concat(0x0, (((~(v6127) & ~(v6131)) == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v6135)
  t185 = concat(extract<63:8>(v6136), ((v6149 == 1) ? 0x1 : 0x0))
  t186 = concat(0x0, ((((~(v6000) & ~(v6004)) == 1) ? 0x1 : 0x0) & ((v6149 == 1) ? 0x1 : 0x0)))
  t187 = concat(0x0, (((((~(v6000) & ~(v6004)) == 1) ? 0x1 : 0x0) & ((v6149 == 1) ? 0x1 : 0x0)) | (((~(v6127) & ~(v6131)) == 1) ? 0x1 : 0x0)))
  t188 = concat(extract<63:8>(v6037), (((~(v6169) & ~(v6173)) == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v6194)
  t190 = zext<?>(v6203)
  t191 = concat(extract<63:8>(v6204), ((v6217 == 1) ? 0x1 : 0x0))
  t192 = concat(0x0, ((((~(v6017) & ~(v6021)) == 1) ? 0x1 : 0x0) & ((v6217 == 1) ? 0x1 : 0x0)))
  t193 = concat(0x0, (((((~(v6017) & ~(v6021)) == 1) ? 0x1 : 0x0) & ((v6217 == 1) ? 0x1 : 0x0)) | (((~(v6169) & ~(v6173)) == 1) ? 0x1 : 0x0)))
  t194 = concat(0x0, extract<7:0>(v6111))
  t195 = concat(0x0, (extract<7:0>(v6111) + (((((~(v6000) & ~(v6004)) == 1) ? 0x1 : 0x0) & ((v6149 == 1) ? 0x1 : 0x0)) | (((~(v6127) & ~(v6131)) == 1) ? 0x1 : 0x0))))
  t196 = concat(0x0, ((extract<7:0>(v6111) + (((((~(v6000) & ~(v6004)) == 1) ? 0x1 : 0x0) & ((v6149 == 1) ? 0x1 : 0x0)) | (((~(v6127) & ~(v6131)) == 1) ? 0x1 : 0x0))) - (((((~(v6017) & ~(v6021)) == 1) ? 0x1 : 0x0) & ((v6217 == 1) ? 0x1 : 0x0)) | (((~(v6169) & ~(v6173)) == 1) ? 0x1 : 0x0))))
  t197 = (v6267 & v6077)
  t198 = zext<?>(v6277)
  t199 = (v6278 << 0x3c)
  t200 = (v6269 | v6280)
  t201 = -(v6287)
  t202 = (v6315 + v6287)
  t203 = (v6327 - v6319)
  t204 = zext<?>(v6376)
  t205 = zext<?>(v6379)
  t206 = zext<?>(v6387)
  t207 = zext<?>(v6396)
  t208 = zext<?>(v6401)
  t209 = zext<?>(v6409)
  t210 = zext<?>(v6418)
  t211 = zext<?>(v6427)
  t212 = zext<?>(v6436)
  t213 = (v6444 >> 0x16)
  t214 = (v6453 >> 0x15)
  t215 = zext<?>(v6462)
  t216 = concat(0x0, ((v6479 == 1) ? 0x1 : 0x0))
  t217 = concat(0x0, (((~(v6496) & ~(v6500)) == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v6504)
  t219 = zext<?>(v6515)
  t220 = zext<?>(v6520)
  t221 = zext<?>(v6529)
  t222 = (v6530 << 0x16)
  t223 = (v6437 | v6540)
  t224 = zext<?>(v6556)
  t225 = zext<?>(v6564)
  t226 = (v4802 >> 0x2c)
  t227 = (v6572 >> 0x2b)
  t228 = zext<?>(v6588)
  t229 = concat(0x0, ((v6608 == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v6612)
  t231 = concat(0x0, ((v6629 == 1) ? 0x1 : 0x0))
  t232 = zext<?>(v6637)
  t233 = concat(0x0, (((~(v6654) & ~(v6658)) == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v6669)
  t235 = concat(0x0, ((v6675 == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v6679)
  t237 = zext<?>(v6687)
  t238 = zext<?>(v6695)
  t239 = zext<?>(v6704)
  t240 = zext<?>(v6713)
  t241 = zext<?>(v6722)
  t242 = (v6723 << 0x2c)
  t243 = (v6547 & v6738)
  t244 = (v6740 - v6319)
  t245 = (v6747 + v6731)
  t246 = (v7540 - v7542)
  t247 = (v7552 + v7542)
  t248 = (v7653 - v7655)
  t249 = (v7657 - v7644)
  t250 = (v7673 + v7665)
  t251 = (v7720 | v5069)
  t252 = concat(0x7fff001ff0, ((v7727 == 0) ? 0x1 : 0x0))
  t253 = concat(0x7fff001ff0, (((v7727 == 0) ? 0x1 : 0x0) | 0x1))
  t254 = concat(0x7fff001ff0, ((((v7727 == 0) ? 0x1 : 0x0) | 0x1) & 0x1f))
  t255 = zext<?>(v7842)
  t256 = (v7847 * v7675)
  t257 = (v7854 + v7868)
  t258 = -(v7651)
  t259 = (v7868 - v7651)
  t260 = (v7905 + v7651)
  t261 = (v7909 - v7905)
  t262 = (v7927 * v7929)
  t263 = (v7935 + v7931)
  t264 = (v7949 - v7917)
  t265 = (v7929 * v7959)
  t266 = (v7931 - v7945)
  t267 = (v7959 + v7965)
  t268 = (v8058 + v5763)
  t269 = (v8111 + v8103)
  t270 = (v8133 + v8125)
  t271 = (v8155 + v8147)
  t272 = (v8177 + v8169)
  t273 = (v7961 + v3037)
  t274 = (v8191 + v7945)
  t275 = (v8247 + v8239)
  t276 = (v8249 + v5853)
  t277 = extract<63:56>(v2048)
  t278 = extract<55:48>(v2048)
  t279 = extract<47:40>(v2048)
  t280 = extract<39:32>(v2048)
  t281 = extract<31:24>(v2048)
  t282 = extract<23:16>(v2048)
  t283 = extract<15:8>(v2048)
  t284 = extract<63:56>(v2050)
  t285 = extract<55:48>(v2050)
  t286 = extract<47:40>(v2050)
  t287 = extract<39:32>(v2050)
  t288 = extract<31:24>(v2050)
  t289 = extract<23:16>(v2050)
  t290 = extract<15:8>(v2050)
  t291 = extract<63:56>(v2054)
  t292 = extract<55:48>(v2054)
  t293 = extract<47:40>(v2054)
  t294 = extract<39:32>(v2054)
  t295 = extract<31:24>(v2054)
  t296 = extract<23:16>(v2054)
  t297 = extract<15:8>(v2054)
  t298 = extract<63:56>(v2058)
  t299 = extract<55:48>(v2058)
  t300 = extract<47:40>(v2058)
  t301 = extract<39:32>(v2058)
  t302 = extract<31:24>(v2058)
  t303 = extract<23:16>(v2058)
  t304 = extract<15:8>(v2058)
  t305 = extract<63:56>(v2056)
  t306 = extract<55:48>(v2056)
  t307 = extract<47:40>(v2056)
  t308 = extract<39:32>(v2056)
  t309 = extract<31:24>(v2056)
  t310 = extract<23:16>(v2056)
  t311 = extract<15:8>(v2056)
  t312 = extract<63:56>(v2051)
  t313 = extract<55:48>(v2051)
  t314 = extract<47:40>(v2051)
  t315 = extract<39:32>(v2051)
  t316 = extract<31:24>(v2051)
  t317 = extract<23:16>(v2051)
  t318 = extract<15:8>(v2051)
  t319 = extract<63:56>(v2053)
  t320 = extract<55:48>(v2053)
  t321 = extract<47:40>(v2053)
  t322 = extract<39:32>(v2053)
  t323 = extract<31:24>(v2053)
  t324 = extract<23:16>(v2053)
  t325 = extract<15:8>(v2053)
  t326 = extract<63:56>(v2055)
  t327 = extract<55:48>(v2055)
  t328 = extract<47:40>(v2055)
  t329 = extract<39:32>(v2055)
  t330 = extract<31:24>(v2055)
  t331 = extract<23:16>(v2055)
  t332 = extract<15:8>(v2055)
  t333 = extract<63:56>(v2057)
  t334 = extract<55:48>(v2057)
  t335 = extract<47:40>(v2057)
  t336 = extract<39:32>(v2057)
  t337 = extract<31:24>(v2057)
  t338 = extract<23:16>(v2057)
  t339 = extract<15:8>(v2057)
  t340 = extract<63:56>(v2403)
  t341 = extract<55:48>(v2403)
  t342 = extract<47:40>(v2403)
  t343 = extract<39:32>(v2403)
  t344 = extract<31:24>(v2403)
  t345 = extract<23:16>(v2403)
  t346 = extract<15:8>(v2403)
  t347 = extract<63:56>(v2059)
  t348 = extract<55:48>(v2059)
  t349 = extract<47:40>(v2059)
  t350 = extract<39:32>(v2059)
  t351 = extract<31:24>(v2059)
  t352 = extract<23:16>(v2059)
  t353 = extract<15:8>(v2059)
  t354 = extract<63:56>(v2049)
  t355 = extract<55:48>(v2049)
  t356 = extract<47:40>(v2049)
  t357 = extract<39:32>(v2049)
  t358 = extract<31:24>(v2049)
  t359 = extract<23:16>(v2049)
  t360 = extract<15:8>(v2049)
  t361 = extract<63:56>(v2985)
  t362 = extract<55:48>(v2985)
  t363 = extract<47:40>(v2985)
  t364 = extract<39:32>(v2985)
  t365 = extract<31:24>(v2985)
  t366 = extract<23:16>(v2985)
  t367 = extract<15:8>(v2985)
  t368 = extract<63:56>(v3011)
  t369 = extract<55:48>(v3011)
  t370 = extract<47:40>(v3011)
  t371 = extract<39:32>(v3011)
  t372 = extract<31:24>(v3011)
  t373 = extract<23:16>(v3011)
  t374 = extract<15:8>(v3011)
  t375 = extract<63:56>(v3024)
  t376 = extract<55:48>(v3024)
  t377 = extract<47:40>(v3024)
  t378 = extract<39:32>(v3024)
  t379 = extract<31:24>(v3024)
  t380 = extract<23:16>(v3024)
  t381 = extract<15:8>(v3024)
  t382 = extract<31:0>(v2055)
  t383 = extract<63:56>(v3070)
  t384 = extract<55:48>(v3070)
  t385 = extract<47:40>(v3070)
  t386 = extract<39:32>(v3070)
  t387 = extract<31:24>(v3070)
  t388 = extract<23:16>(v3070)
  t389 = extract<15:8>(v3070)
  t390 = extract<63:56>(v3083)
  t391 = extract<55:48>(v3083)
  t392 = extract<47:40>(v3083)
  t393 = extract<39:32>(v3083)
  t394 = extract<31:24>(v3083)
  t395 = extract<23:16>(v3083)
  t396 = extract<15:8>(v3083)
  t397 = extract<63:56>(v3096)
  t398 = extract<55:48>(v3096)
  t399 = extract<47:40>(v3096)
  t400 = extract<39:32>(v3096)
  t401 = extract<31:24>(v3096)
  t402 = extract<23:16>(v3096)
  t403 = extract<15:8>(v3096)
  t404 = extract<7:0>(v2055)
  t405 = extract<63:56>(v3670)
  t406 = extract<55:48>(v3670)
  t407 = extract<47:40>(v3670)
  t408 = extract<39:32>(v3670)
  t409 = extract<31:24>(v3670)
  t410 = extract<23:16>(v3670)
  t411 = extract<15:8>(v3670)
  t412 = extract<31:0>(v3924)
  t413 = extract<31:0>(v3993)
  t414 = extract<31:0>(v4060)
  t415 = extract<31:0>(v4133)
  t416 = extract<31:0>(v4228)
  t417 = (v4267 - v4274)
  t418 = (extract<31:0>(v4293) & extract<31:0>(v4211))
  t419 = extract<63:56>(v4359)
  t420 = extract<55:48>(v4359)
  t421 = extract<47:40>(v4359)
  t422 = extract<39:32>(v4359)
  t423 = extract<31:24>(v4358)
  t424 = extract<23:16>(v4358)
  t425 = extract<15:8>(v4358)
  t426 = extract<31:0>(v4819)
  t427 = extract<31:0>(v4889)
  t428 = extract<31:0>(v4963)
  t429 = extract<63:56>(v5069)
  t430 = extract<55:48>(v5069)
  t431 = extract<47:40>(v5069)
  t432 = extract<39:32>(v5069)
  t433 = extract<31:24>(v5069)
  t434 = extract<23:16>(v5069)
  t435 = extract<15:8>(v5069)
  t436 = extract<31:0>(v5113)
  t437 = extract<63:56>(v5161)
  t438 = extract<55:48>(v5161)
  t439 = extract<47:40>(v5161)
  t440 = extract<39:32>(v5161)
  t441 = extract<31:24>(v5161)
  t442 = extract<23:16>(v5161)
  t443 = extract<15:8>(v5161)
  t444 = extract<31:0>(v5220)
  t445 = extract<31:0>(v5322)
  t446 = extract<31:0>(v5404)
  t447 = extract<31:0>(v5471)
  t448 = extract<31:0>(v5613)
  t449 = (v5659 - v5666)
  t450 = extract<31:0>(v5704)
  t451 = extract<63:56>(v5763)
  t452 = extract<55:48>(v5763)
  t453 = extract<47:40>(v5763)
  t454 = extract<39:32>(v5763)
  t455 = extract<31:24>(v5763)
  t456 = extract<23:16>(v5763)
  t457 = extract<15:8>(v5763)
  t458 = extract<63:56>(v5853)
  t459 = extract<55:48>(v5853)
  t460 = extract<47:40>(v5853)
  t461 = extract<39:32>(v5853)
  t462 = extract<31:24>(v5853)
  t463 = extract<23:16>(v5853)
  t464 = extract<15:8>(v5853)
  t465 = extract<31:0>(v4802)
  t466 = (v5872 & 0x400)
  t467 = (v5877 + v5877)
  t468 = extract<31:0>((v4802 + v5875))
  t469 = (v5894 - v5885)
  t470 = (extract<31:0>(v5919) & 0x30000)
  t471 = (v5894 & 0x3fffffff)
  t472 = (v5901 & 0x3fffffff)
  t473 = extract<31:0>((v5963 + v5974))
  t474 = (0x400 - v5945)
  t475 = (v5953 - v5945)
  t476 = (v5981 + extract<31:0>(v6006))
  t477 = (v6025 & 0x3fffffff)
  t478 = (v6025 - v5926)
  t479 = (v6044 - extract<31:0>(v6023))
  t480 = (0x3fffffff & v6053)
  t481 = (0x18000 - v6036)
  t482 = (extract<31:0>(v5963) + extract<31:0>(v6006))
  t483 = (v6135 & 0x3fffffff)
  t484 = (v6062 - v6036)
  t485 = (v5926 + extract<31:0>(v6023))
  t486 = -(v6194)
  t487 = (v6203 & 0x3fffffff)
  t488 = ((extract<7:0>(v6111) + (((((~(v6000) & ~(v6004)) == 1) ? 0x1 : 0x0) & ((v6149 == 1) ? 0x1 : 0x0)) | (((~(v6127) & ~(v6131)) == 1) ? 0x1 : 0x0))) - (((((~(v6017) & ~(v6021)) == 1) ? 0x1 : 0x0) & ((v6217 == 1) ? 0x1 : 0x0)) | (((~(v6169) & ~(v6173)) == 1) ? 0x1 : 0x0)))
  t489 = zext<?>(v6276)
  t490 = extract<63:56>(v6287)
  t491 = extract<55:48>(v6287)
  t492 = extract<47:40>(v6287)
  t493 = extract<39:32>(v6287)
  t494 = extract<31:24>(v6287)
  t495 = extract<23:16>(v6287)
  t496 = extract<15:8>(v6287)
  t497 = extract<63:56>(v6329)
  t498 = extract<55:48>(v6329)
  t499 = extract<47:40>(v6329)
  t500 = extract<39:32>(v6329)
  t501 = extract<31:24>(v6329)
  t502 = extract<23:16>(v6329)
  t503 = extract<15:8>(v6329)
  t504 = (v6376 & 0xe8065)
  t505 = (v6379 + v6379)
  t506 = extract<31:0>((v4802 + v6374))
  t507 = (v6396 & 0x3fffff)
  t508 = -(v6387)
  t509 = (v6409 + extract<31:0>(v4802))
  t510 = (v6418 + 0xe8065)
  t511 = (v6427 & 0x3fffff)
  t512 = (extract<31:0>(v6455) & 0x3511a)
  t513 = (v6401 - 0xe8065)
  t514 = (v6436 - v6401)
  t515 = (extract<31:0>(v6446) + extract<31:0>(v6485))
  t516 = extract<31:0>((v6505 + v6513))
  t517 = (v6515 - v6462)
  t518 = (v6520 - extract<31:0>(v6502))
  t519 = (v6515 & 0x3fffff)
  t520 = (v6529 & 0x3fffff)
  t521 = (extract<31:0>(v6581) & 0xc3047)
  t522 = (v6504 & 0x3fffff)
  t523 = (extract<31:0>(v6610) & extract<31:0>(v6485))
  t524 = (v6556 - 0x21a88d)
  t525 = (extract<31:0>(v6635) | v6612)
  t526 = (v6564 - v6556)
  t527 = (v6462 | extract<31:0>(v6502))
  t528 = (extract<31:0>(v6677) & extract<31:0>(v6502))
  t529 = (v6679 | extract<31:0>(v6660))
  t530 = (v6687 + v6588)
  t531 = (v6637 + extract<31:0>(v6574))
  t532 = (v6704 - v6695)
  t533 = (v6713 + 0x61823)
  t534 = extract<63:56>(v6833)
  t535 = extract<55:48>(v6833)
  t536 = extract<47:40>(v6833)
  t537 = extract<39:32>(v6833)
  t538 = extract<31:24>(v6833)
  t539 = extract<23:16>(v6833)
  t540 = extract<15:8>(v6833)
  t541 = extract<63:56>(v7731)
  t542 = extract<55:48>(v7731)
  t543 = extract<47:40>(v7731)
  t544 = extract<39:32>(v7731)
  t545 = extract<31:24>(v7731)
  t546 = extract<23:16>(v7731)
  t547 = extract<15:8>(v7731)
  t548 = extract<63:56>(v7744)
  t549 = extract<55:48>(v7744)
  t550 = extract<47:40>(v7744)
  t551 = extract<39:32>(v7744)
  t552 = extract<31:24>(v7744)
  t553 = extract<23:16>(v7744)
  t554 = extract<15:8>(v7744)
  t555 = extract<63:56>(v7556)
  t556 = extract<55:48>(v7556)
  t557 = extract<47:40>(v7556)
  t558 = extract<39:32>(v7556)
  t559 = extract<31:24>(v7556)
  t560 = extract<23:16>(v7556)
  t561 = extract<15:8>(v7556)
  t562 = ((((v7727 == 0) ? 0x1 : 0x0) | 0x1) & 0x1f)
  t563 = zext<?>(v7841)
  t564 = extract<63:56>(v7876)
  t565 = extract<55:48>(v7876)
  t566 = extract<47:40>(v7876)
  t567 = extract<39:32>(v7876)
  t568 = extract<31:24>(v7876)
  t569 = extract<23:16>(v7876)
  t570 = extract<15:8>(v7876)
  t571 = extract<63:56>(v8039)
  t572 = extract<55:48>(v8039)
  t573 = extract<47:40>(v8039)
  t574 = extract<39:32>(v8039)
  t575 = extract<31:24>(v8039)
  t576 = extract<23:16>(v8039)
  t577 = extract<15:8>(v8039)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400a579b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1421f035f: mov rbp, rsp
    rbp = v2770;

    // 0x1421f0369: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1421f0371: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1421f038d: mov rax, rcx
    rax = v2805;

    // 0x1421f0393: mov rdx, rax
    rdx = v2809;

    // 0x1421f03cb: mov r10, r8
    r10 = v2868;

    // 0x1421f03d2: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1421f0410: mov rdx, r8
    rdx = v2943;

    // 0x1421f0413: or rdx, r10
    rdx = v2870;

    // 0x1421f041d: add r9, rdi
    r9 = v2969;

    // 0x1421f0420: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x1421f0432: mov r15, qword ptr [r12 + 0x50]
    r15 = v2054;

    // 0x1421f043e: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x1421f044d: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1421f045c: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1421f0468: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v2053;

    // 0x1421f0470: mov r11d, dword ptr [r12 + 0x100]
    r11 = t1;

    // 0x1421f0478: mov r10, qword ptr [r12 + 0x120]
    r10 = v2057;

    // 0x1421f0480: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x1421f048f: mov r14, qword ptr [r12 + 0x170]
    r14 = v2049;

    // 0x1421f049e: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x1421f04a7: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x1421f04ca: mov r14, rax
    r14 = v2809;

    // 0x1421f04e4: add r9, r15
    r9 = v3157;

    // 0x1421f051f: mov r14, rax
    r14 = v2809;

    // 0x1421f0539: add r9, r15
    r9 = v3246;

    // 0x1421f0557: mov r11, rax
    r11 = v2809;

    // 0x1421f0571: add r9, r14
    r9 = v3304;

    // 0x1421f058f: mov r11, rax
    r11 = v2809;

    // 0x1421f05a9: add r9, r14
    r9 = v3366;

    // 0x1421f05eb: mov r11, rax
    r11 = v2809;

    // 0x1421f060c: add r9, r14
    r9 = v3466;

    // 0x1421f0621: sub rcx, rbx
    rcx = t2;

    // 0x1421f065d: mov r12, qword ptr [rbp - 0x18]
    r12 = v2913;

    // 0x1421f0661: imul r9, r12
    r9 = v3561;

    // 0x1421f0678: mov r11, r9
    r11 = v3575;

    // 0x1421f06b4: add r8, r9
    r8 = v3109;

    // 0x1421f06be: mov r9, qword ptr [rbp - 0x10]
    r9 = v2868;

    // 0x1421f06e1: sub rax, rdx
    rax = v3725;

    // 0x1421f06f4: add r11, rdx
    r11 = v3751;

    // 0x1421f06fb: add r11, rdi
    r11 = v3759;

    // 0x1421f070f: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3037;

    // 0x1421f0739: imul rdi, r12
    rdi = v3819;

    // 0x1421f0761: add rcx, rax
    rcx = v3884;

    // 0x1421f0772: mov r9, r10
    r9 = v3068;

    // 0x1421f0775: xor r9, rdi
    r9 = t3;

    // 0x1421f0778: imul r9, rdi
    r9 = t4;

    // 0x1421f077c: mov rdx, r9
    rdx = v3918;

    // 0x1421f077f: shr rdx, 0x3c
    rdx = t5;

    // 0x1421f0789: mov r15, r9
    r15 = v3918;

    // 0x1421f078e: shr r15, cl
    r15 = t6;

    // 0x1421f0791: mov ecx, edx
    rcx = t7;

    // 0x1421f0793: shr r15, cl
    r15 = t8;

    // 0x1421f0796: xor r15, r9
    r15 = t9;

    // 0x1421f07a3: mov r14, r10
    r14 = v3068;

    // 0x1421f07a6: xor r14, r11
    r14 = t10;

    // 0x1421f07a9: imul r14, r11
    r14 = t11;

    // 0x1421f07ad: mov rdx, r14
    rdx = v3987;

    // 0x1421f07b0: shr rdx, 0x3c
    rdx = t12;

    // 0x1421f07b4: mov r9, r14
    r9 = v3987;

    // 0x1421f07b9: shr r9, cl
    r9 = t13;

    // 0x1421f07bc: mov ecx, edx
    rcx = t14;

    // 0x1421f07be: shr r9, cl
    r9 = t15;

    // 0x1421f07c1: imul r15, rdi
    r15 = t16;

    // 0x1421f07c5: xor r9, r14
    r9 = t17;

    // 0x1421f07c8: imul r9, r11
    r9 = t18;

    // 0x1421f07cc: xor r9, r15
    r9 = t19;

    // 0x1421f07d9: mov r13, r10
    r13 = v3068;

    // 0x1421f07dc: xor r13, r14
    r13 = t20;

    // 0x1421f07df: imul r13, r14
    r13 = t21;

    // 0x1421f07e3: mov rdx, r13
    rdx = v4054;

    // 0x1421f07e6: shr rdx, 0x3c
    rdx = t22;

    // 0x1421f07ea: mov rdi, r13
    rdi = v4054;

    // 0x1421f07ef: shr rdi, cl
    rdi = t23;

    // 0x1421f07f2: mov ecx, edx
    rcx = t24;

    // 0x1421f07f4: shr rdi, cl
    rdi = t25;

    // 0x1421f0801: add r11, r9
    r11 = t26;

    // 0x1421f0804: xor rdi, r13
    rdi = t27;

    // 0x1421f0807: imul rdi, r14
    rdi = t28;

    // 0x1421f080b: xor rdi, r15
    rdi = t29;

    // 0x1421f0818: mov r14, r10
    r14 = v3068;

    // 0x1421f081b: xor r14, r9
    r14 = t30;

    // 0x1421f081e: imul r14, r9
    r14 = t31;

    // 0x1421f0822: mov rdx, r14
    rdx = v4127;

    // 0x1421f0825: shr rdx, 0x3c
    rdx = t32;

    // 0x1421f0829: mov r13, r14
    r13 = v4127;

    // 0x1421f082e: shr r13, cl
    r13 = t33;

    // 0x1421f0831: mov ecx, edx
    rcx = t34;

    // 0x1421f0833: shr r13, cl
    r13 = t35;

    // 0x1421f0840: xor rcx, rdi
    rcx = t36;

    // 0x1421f0843: xor r13, r14
    r13 = t37;

    // 0x1421f0846: imul r13, r9
    r13 = t38;

    // 0x1421f084a: xor r13, r15
    r13 = t39;

    // 0x1421f0857: xor rdx, r13
    rdx = t40;

    // 0x1421f085c: or rdx, rcx
    rdx = t41;

    // 0x1421f085f: sete dil
    rdi = t42;

    // 0x1421f086d: xor r10, r9
    r10 = t43;

    // 0x1421f0870: imul r10, r9
    r10 = t44;

    // 0x1421f0874: mov rdx, r10
    rdx = v4222;

    // 0x1421f0877: shr rdx, 0x3c
    rdx = t45;

    // 0x1421f087b: mov r14, r10
    r14 = v4222;

    // 0x1421f0880: shr r14, cl
    r14 = t46;

    // 0x1421f0883: mov ecx, edx
    rcx = t47;

    // 0x1421f0885: shr r14, cl
    r14 = t48;

    // 0x1421f0888: xor r14, r10
    r14 = t49;

    // 0x1421f088b: imul r14, r9
    r14 = t50;

    // 0x1421f088f: xor r14, r15
    r14 = t51;

    // 0x1421f08a1: sete cl
    rcx = t52;

    // 0x1421f08a4: mov r8, rcx
    r8 = v4291;

    // 0x1421f08b1: mov r10, qword ptr [rbp - 0x60]
    r10 = v3050;

    // 0x1421f08b5: mov r14, r10
    r14 = v4297;

    // 0x1421f08b8: xor r14, r15
    r14 = v4295;

    // 0x1421f08bf: mov rdx, r14
    rdx = v4308;

    // 0x1421f08cc: mov r9, r14
    r9 = v4308;

    // 0x1421f08d9: and r8d, edi
    r8 = t53;

    // 0x1421f08ed: mov r13, r10
    r13 = v4297;

    // 0x1421f08f0: mov rbx, r10
    rbx = v4297;

    // 0x1421f08f3: xor r13, rdi
    r13 = v4377;

    // 0x1421f08fa: mov rdx, r13
    rdx = v4390;

    // 0x1421f0901: mov r10, r13
    r10 = v4390;

    // 0x1421f0929: mov r14, rbx
    r14 = v4381;

    // 0x1421f092c: xor r14, rdi
    r14 = v4452;

    // 0x1421f0933: mov rdx, r14
    rdx = v4463;

    // 0x1421f093a: mov r15, r14
    r15 = v4463;

    // 0x1421f096b: imul r11, r8
    r11 = t54;

    // 0x1421f097b: mov r8, rsi
    r8 = v2794;

    // 0x1421f097e: mov rsi, r12
    rsi = v3569;

    // 0x1421f0991: sub r9, r11
    r9 = t55;

    // 0x1421f0994: imul r9, rdi
    r9 = v4575;

    // 0x1421f09a9: mov r15, rbx
    r15 = v4381;

    // 0x1421f09ac: xor r15, r14
    r15 = v4596;

    // 0x1421f09b3: mov rdx, r15
    rdx = v4607;

    // 0x1421f09ba: mov r13, r15
    r13 = v4607;

    // 0x1421f09d1: mov r12, rsi
    r12 = v4651;

    // 0x1421f09e9: mov rsi, rdx
    rsi = v4684;

    // 0x1421f09f6: mov r14, rbx
    r14 = v4381;

    // 0x1421f09f9: xor r14, rdi
    r14 = v4688;

    // 0x1421f0a00: mov rdx, r14
    rdx = v4699;

    // 0x1421f0a07: mov r15, r14
    r15 = v4699;

    // 0x1421f0a28: add r9, r11
    r9 = t56;

    // 0x1421f0a2b: sub r15, r9
    r15 = t57;

    // 0x1421f0a38: add rbx, r15
    rbx = t58;

    // 0x1421f0a49: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3024;

    // 0x1421f0a50: mov r11, r12
    r11 = v4802;

    // 0x1421f0a53: xor r11, r10
    r11 = t59;

    // 0x1421f0a56: imul r11, r10
    r11 = t60;

    // 0x1421f0a5a: mov rdx, r11
    rdx = v4813;

    // 0x1421f0a5d: shr rdx, 0x3c
    rdx = t61;

    // 0x1421f0a68: mov rdi, r11
    rdi = v4813;

    // 0x1421f0a6d: shr rdi, cl
    rdi = v4843;

    // 0x1421f0a70: mov ecx, edx
    rcx = t62;

    // 0x1421f0a72: shr rdi, cl
    rdi = t63;

    // 0x1421f0a75: add rbx, r9
    rbx = v4770;

    // 0x1421f0a82: mov r15, r12
    r15 = v4802;

    // 0x1421f0a85: xor r15, r14
    r15 = t64;

    // 0x1421f0a88: imul r15, r14
    r15 = t65;

    // 0x1421f0a8c: mov rdx, r15
    rdx = v4883;

    // 0x1421f0a8f: shr rdx, 0x3c
    rdx = t66;

    // 0x1421f0a93: mov r9, r15
    r9 = v4883;

    // 0x1421f0a98: shr r9, cl
    r9 = v4896;

    // 0x1421f0a9b: mov ecx, edx
    rcx = t67;

    // 0x1421f0a9d: shr r9, cl
    r9 = t68;

    // 0x1421f0aa0: xor rdi, r11
    rdi = t69;

    // 0x1421f0aa3: imul rdi, r10
    rdi = t70;

    // 0x1421f0aa7: xor r9, r15
    r9 = t71;

    // 0x1421f0aaa: imul r9, r14
    r9 = t72;

    // 0x1421f0aae: xor rdi, r9
    rdi = t73;

    // 0x1421f0abb: mov r11, r12
    r11 = v4802;

    // 0x1421f0abe: xor r11, r10
    r11 = t74;

    // 0x1421f0ac1: imul r11, r10
    r11 = t75;

    // 0x1421f0ac5: mov rdx, r11
    rdx = v4957;

    // 0x1421f0ac8: shr rdx, 0x3c
    rdx = t76;

    // 0x1421f0acc: mov r14, r11
    r14 = v4957;

    // 0x1421f0ad1: shr r14, cl
    r14 = v4970;

    // 0x1421f0ad4: mov ecx, edx
    rcx = t77;

    // 0x1421f0ad6: shr r14, cl
    r14 = t78;

    // 0x1421f0ae3: xor rcx, rdi
    rcx = t79;

    // 0x1421f0ae6: xor r14, r11
    r14 = t80;

    // 0x1421f0ae9: imul r14, r10
    r14 = t81;

    // 0x1421f0aed: xor r14, r9
    r14 = t82;

    // 0x1421f0afa: xor rsi, r14
    rsi = t83;

    // 0x1421f0b00: mov r15, r8
    r15 = v4551;

    // 0x1421f0b03: mov r8, qword ptr [rbp - 0x10]
    r8 = v2868;

    // 0x1421f0b14: sub rdi, rbx
    rdi = t84;

    // 0x1421f0b22: mov r10, rdi
    r10 = v5063;

    // 0x1421f0b25: or rsi, rcx
    rsi = t85;

    // 0x1421f0b2f: sete dil
    rdi = t86;

    // 0x1421f0b40: mov r11, r12
    r11 = v4802;

    // 0x1421f0b43: xor r11, rsi
    r11 = t87;

    // 0x1421f0b46: imul r11, rsi
    r11 = t88;

    // 0x1421f0b4a: mov rdx, r11
    rdx = v5107;

    // 0x1421f0b4d: shr rdx, 0x3c
    rdx = t89;

    // 0x1421f0b51: mov r14, r11
    r14 = v5107;

    // 0x1421f0b56: shr r14, cl
    r14 = v5120;

    // 0x1421f0b59: mov ecx, edx
    rcx = t90;

    // 0x1421f0b5b: shr r14, cl
    r14 = t91;

    // 0x1421f0b5e: xor r14, r11
    r14 = t92;

    // 0x1421f0b61: imul r14, rsi
    r14 = t93;

    // 0x1421f0b65: xor r14, r9
    r14 = t94;

    // 0x1421f0b72: xor rcx, r14
    rcx = t95;

    // 0x1421f0b81: sete dl
    rdx = t96;

    // 0x1421f0b98: mov rdi, r12
    rdi = v4802;

    // 0x1421f0b9b: xor rdi, rsi
    rdi = t97;

    // 0x1421f0b9e: imul rdi, rsi
    rdi = t98;

    // 0x1421f0ba2: mov rdx, rdi
    rdx = v5214;

    // 0x1421f0ba5: shr rdx, 0x3c
    rdx = t99;

    // 0x1421f0ba9: mov r14, rdi
    r14 = v5214;

    // 0x1421f0bae: shr r14, cl
    r14 = v5227;

    // 0x1421f0bb1: mov ecx, edx
    rcx = t100;

    // 0x1421f0bb3: shr r14, cl
    r14 = t101;

    // 0x1421f0bb6: xor r14, rdi
    r14 = t102;

    // 0x1421f0bb9: imul r14, rsi
    r14 = t103;

    // 0x1421f0bbd: xor r14, r9
    r14 = t104;

    // 0x1421f0bc0: sub r14, rbx
    r14 = t105;

    // 0x1421f0bc3: sub r14, r10
    r14 = v5266;

    // 0x1421f0bc6: mov r8, r10
    r8 = v5067;

    // 0x1421f0bd7: add r11, r14
    r11 = t106;

    // 0x1421f0be4: mov r9, r12
    r9 = v4802;

    // 0x1421f0be7: xor r9, rdi
    r9 = t107;

    // 0x1421f0bea: imul r9, rdi
    r9 = t108;

    // 0x1421f0bee: mov rdx, r9
    rdx = v5316;

    // 0x1421f0bf1: shr rdx, 0x3c
    rdx = t109;

    // 0x1421f0bf8: mov r10, r15
    r10 = v5029;

    // 0x1421f0c06: mov rsi, r9
    rsi = v5316;

    // 0x1421f0c0b: shr rsi, cl
    rsi = t110;

    // 0x1421f0c0e: mov ecx, edx
    rcx = t111;

    // 0x1421f0c10: shr rsi, cl
    rsi = t112;

    // 0x1421f0c13: xor rsi, r9
    rsi = t113;

    // 0x1421f0c20: mov r15, r12
    r15 = v4802;

    // 0x1421f0c23: xor r15, r14
    r15 = t114;

    // 0x1421f0c26: imul r15, r14
    r15 = t115;

    // 0x1421f0c2a: mov rdx, r15
    rdx = v5398;

    // 0x1421f0c2d: shr rdx, 0x3c
    rdx = t116;

    // 0x1421f0c31: mov r9, r15
    r9 = v5398;

    // 0x1421f0c36: shr r9, cl
    r9 = t117;

    // 0x1421f0c39: mov ecx, edx
    rcx = t118;

    // 0x1421f0c3b: shr r9, cl
    r9 = t119;

    // 0x1421f0c3e: imul rsi, rdi
    rsi = t120;

    // 0x1421f0c42: xor r9, r15
    r9 = t121;

    // 0x1421f0c45: imul r9, r14
    r9 = t122;

    // 0x1421f0c49: xor rsi, r9
    rsi = t123;

    // 0x1421f0c56: mov r14, r12
    r14 = v4802;

    // 0x1421f0c59: xor r14, rdi
    r14 = t124;

    // 0x1421f0c5c: imul r14, rdi
    r14 = t125;

    // 0x1421f0c60: mov rdx, r14
    rdx = v5465;

    // 0x1421f0c63: shr rdx, 0x3c
    rdx = t126;

    // 0x1421f0c67: mov r15, r14
    r15 = v5465;

    // 0x1421f0c6c: shr r15, cl
    r15 = t127;

    // 0x1421f0c6f: mov ecx, edx
    rcx = t128;

    // 0x1421f0c71: shr r15, cl
    r15 = t129;

    // 0x1421f0c7e: xor rcx, rsi
    rcx = t130;

    // 0x1421f0c81: xor r15, r14
    r15 = t131;

    // 0x1421f0c84: imul r15, rdi
    r15 = t132;

    // 0x1421f0c88: xor r15, r9
    r15 = t133;

    // 0x1421f0c95: xor rdx, r15
    rdx = t134;

    // 0x1421f0ca0: mov r10, qword ptr [rbp - 0x20]
    r10 = v3712;

    // 0x1421f0cab: add rdi, rbx
    rdi = v4864;

    // 0x1421f0cb8: sub rsi, rdi
    rsi = t135;

    // 0x1421f0cc7: or rdx, rcx
    rdx = t136;

    // 0x1421f0cca: sete r13b
    r13 = t137;

    // 0x1421f0cd8: mov rdx, r12
    rdx = v4802;

    // 0x1421f0cdb: xor rdx, r8
    rdx = t138;

    // 0x1421f0cde: imul rdx, r8
    rdx = t139;

    // 0x1421f0ce2: mov r14, rdx
    r14 = v5607;

    // 0x1421f0ce5: shr r14, 0x3c
    r14 = t140;

    // 0x1421f0ce9: mov r15, rdx
    r15 = v5607;

    // 0x1421f0cee: shr r15, cl
    r15 = t141;

    // 0x1421f0cf1: mov ecx, r14d
    rcx = t142;

    // 0x1421f0cf4: shr r15, cl
    r15 = t143;

    // 0x1421f0cfa: xor r15, rdx
    r15 = t144;

    // 0x1421f0cfd: imul r15, r8
    r15 = t145;

    // 0x1421f0d01: xor r15, r9
    r15 = t146;

    // 0x1421f0d13: sete dl
    rdx = t147;

    // 0x1421f0d16: mov r15, rdx
    r15 = v5683;

    // 0x1421f0d23: mov r14, r12
    r14 = v4802;

    // 0x1421f0d26: xor r14, r10
    r14 = t148;

    // 0x1421f0d29: imul r14, r10
    r14 = t149;

    // 0x1421f0d2d: mov rdx, r14
    rdx = v5698;

    // 0x1421f0d30: shr rdx, 0x3c
    rdx = t150;

    // 0x1421f0d34: mov r8, r14
    r8 = v5698;

    // 0x1421f0d39: shr r8, cl
    r8 = t151;

    // 0x1421f0d3c: mov ecx, edx
    rcx = t152;

    // 0x1421f0d3e: shr r8, cl
    r8 = t153;

    // 0x1421f0d4c: xor r8, r14
    r8 = t154;

    // 0x1421f0d4f: imul r8, r10
    r8 = t155;

    // 0x1421f0d53: xor r8, r9
    r8 = t156;

    // 0x1421f0d5d: sub r8, rbx
    r8 = t157;

    // 0x1421f0d60: sub r8, qword ptr [rbp - 0x48]
    r8 = v5781;

    // 0x1421f0d64: sub r8, r11
    r8 = v5789;

    // 0x1421f0d67: sub r8, rsi
    r8 = v5797;

    // 0x1421f0d74: add rcx, r8
    rcx = t158;

    // 0x1421f0d77: add rdi, qword ptr [rbp - 0x90]
    rdi = t159;

    // 0x1421f0d7e: add rdi, rsi
    rdi = v5823;

    // 0x1421f0d8b: add rax, rdi
    rax = t160;

    // 0x1421f0d92: add rax, rcx
    rax = v5841;

    // 0x1421f0d99: mov ecx, r12d
    rcx = t161;

    // 0x1421f0d9c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2998;

    // 0x1421f0da0: and ecx, edx
    rcx = t162;

    // 0x1421f0da2: add ecx, ecx
    rcx = t163;

    // 0x1421f0da4: lea eax, [r12 + rdx]
    rax = t164;

    // 0x1421f0da8: mov rsi, rdx
    rsi = v5875;

    // 0x1421f0dab: mov ebx, eax
    rbx = t164;

    // 0x1421f0dad: sub eax, ecx
    rax = t165;

    // 0x1421f0db3: mov rcx, r12
    rcx = v4802;

    // 0x1421f0db6: shr rcx, 0x1d
    rcx = t166;

    // 0x1421f0dba: and ecx, edx
    rcx = t167;

    // 0x1421f0dc1: mov rdx, rsi
    rdx = v5897;

    // 0x1421f0dc6: and ebx, edi
    rbx = t168;

    // 0x1421f0dc8: and eax, edi
    rax = t169;

    // 0x1421f0dca: mov r9, r12
    r9 = v4802;

    // 0x1421f0dcd: shr r9, 0x1e
    r9 = t170;

    // 0x1421f0dd1: mov r10, rdx
    r10 = v5936;

    // 0x1421f0dd4: mov r13, rdx
    r13 = v5936;

    // 0x1421f0ddb: lea r8d, [r9 + r10]
    r8 = t171;

    // 0x1421f0de6: seta dl
    rdx = t172;

    // 0x1421f0ded: seta sil
    rsi = t173;

    // 0x1421f0df1: add r8d, edx
    r8 = t174;

    // 0x1421f0df4: mov ebx, r8d
    rbx = t174;

    // 0x1421f0df7: and ebx, edi
    rbx = t175;

    // 0x1421f0df9: sub r8d, ecx
    r8 = t176;

    // 0x1421f0dfc: sub r8d, esi
    r8 = t177;

    // 0x1421f0dff: and edi, r8d
    rdi = t178;

    // 0x1421f0e02: shl r8, 0x1e
    r8 = t179;

    // 0x1421f0e06: or rax, r8
    rax = t180;

    // 0x1421f0e09: mov r8, r13
    r8 = v5972;

    // 0x1421f0e10: mov r11, r12
    r11 = v4802;

    // 0x1421f0e13: shr r11, 0x3b
    r11 = t181;

    // 0x1421f0e1a: mov r14, r12
    r14 = v4802;

    // 0x1421f0e1d: shr r14, 0x3c
    r14 = t182;

    // 0x1421f0e28: seta r8b
    r8 = t183;

    // 0x1421f0e2c: add r9d, edx
    r9 = t184;

    // 0x1421f0e36: sete r9b
    r9 = t185;

    // 0x1421f0e3a: and dl, r9b
    rdx = t186;

    // 0x1421f0e3d: or dl, r8b
    rdx = t187;

    // 0x1421f0e42: seta bl
    rbx = t188;

    // 0x1421f0e4f: mov r8, qword ptr [rbp - 0x40]
    r8 = v3771;

    // 0x1421f0e53: mov r9, qword ptr [rbp - 0x38]
    r9 = v3888;

    // 0x1421f0e5b: add ecx, esi
    rcx = t189;

    // 0x1421f0e5d: neg ecx
    rcx = t190;

    // 0x1421f0e65: sete cl
    rcx = t191;

    // 0x1421f0e68: and sil, cl
    rsi = t192;

    // 0x1421f0e6b: or sil, bl
    rsi = t193;

    // 0x1421f0e6e: add sil, r11b
    rsi = t193;

    // 0x1421f0e71: add r13b, r14b
    r13 = t194;

    // 0x1421f0e74: add r13b, dl
    r13 = t195;

    // 0x1421f0e77: sub r13b, sil
    r13 = t196;

    // 0x1421f0e84: and rdx, rax
    rdx = t197;

    // 0x1421f0e87: movzx eax, r13b
    rax = t198;

    // 0x1421f0e8b: shl rax, 0x3c
    rax = t199;

    // 0x1421f0e8f: or rdx, rax
    rdx = t200;

    // 0x1421f0e99: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3495;

    // 0x1421f0e9d: sub rcx, rdx
    rcx = t201;

    // 0x1421f0ea0: imul rcx, qword ptr [rbp - 0x70]
    rcx = v6307;

    // 0x1421f0ea5: add rcx, rdx
    rcx = t202;

    // 0x1421f0ea8: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2985;

    // 0x1421f0eac: sub rdx, rcx
    rdx = t203;

    // 0x1421f0eb3: mov rax, qword ptr [rbp - 0x18]
    rax = v4734;

    // 0x1421f0ebb: mov r13, qword ptr [rbp - 0x10]
    r13 = v5185;

    // 0x1421f0ebf: or r13, qword ptr [rbp - 0x68]
    r13 = v5050;

    // 0x1421f0ecd: mov edx, r12d
    rdx = t204;

    // 0x1421f0ed0: and edx, r8d
    rdx = t205;

    // 0x1421f0ed3: add edx, edx
    rdx = t206;

    // 0x1421f0ed5: lea r11d, [r12 + r8]
    r11 = t207;

    // 0x1421f0ede: and r11d, esi
    r11 = t208;

    // 0x1421f0ee1: neg edx
    rdx = t209;

    // 0x1421f0ee3: add edx, r12d
    rdx = t210;

    // 0x1421f0ee6: add edx, 0xe8065
    rdx = t211;

    // 0x1421f0eec: and edx, esi
    rdx = t212;

    // 0x1421f0eee: mov r10, r12
    r10 = v4802;

    // 0x1421f0ef1: shr r10, 0x16
    r10 = t213;

    // 0x1421f0ef5: mov rsi, r12
    rsi = v4802;

    // 0x1421f0ef8: shr rsi, 0x15
    rsi = t214;

    // 0x1421f0efc: and esi, 0x3511a
    rsi = t215;

    // 0x1421f0f07: setb dil
    rdi = t216;

    // 0x1421f0f11: seta r9b
    r9 = t217;

    // 0x1421f0f15: add r10d, edi
    r10 = t218;

    // 0x1421f0f1e: lea r8d, [r10 + r14]
    r8 = t219;

    // 0x1421f0f22: mov r11d, r8d
    r11 = t219;

    // 0x1421f0f25: sub r8d, esi
    r8 = t220;

    // 0x1421f0f28: sub r8d, r9d
    r8 = t221;

    // 0x1421f0f2b: mov r15d, r8d
    r15 = t221;

    // 0x1421f0f2e: shl r8, 0x16
    r8 = t222;

    // 0x1421f0f32: or rdx, r8
    rdx = t223;

    // 0x1421f0f3b: and r11d, r8d
    r11 = t224;

    // 0x1421f0f3e: and r15d, r8d
    r15 = t225;

    // 0x1421f0f41: mov rbx, r12
    rbx = v4802;

    // 0x1421f0f44: shr r12, 0x2c
    r12 = t226;

    // 0x1421f0f48: shr rbx, 0x2b
    rbx = t227;

    // 0x1421f0f4c: and ebx, 0xc3047
    rbx = t228;

    // 0x1421f0f5c: sete r8b
    r8 = t229;

    // 0x1421f0f60: and r8d, edi
    r8 = t230;

    // 0x1421f0f68: setb dil
    rdi = t231;

    // 0x1421f0f6c: or edi, r8d
    rdi = t232;

    // 0x1421f0f75: seta r8b
    r8 = t233;

    // 0x1421f0f7c: or esi, r9d
    rsi = t234;

    // 0x1421f0f7f: sete r10b
    r10 = t235;

    // 0x1421f0f83: and r10d, r9d
    r10 = t236;

    // 0x1421f0f86: or r10d, r8d
    r10 = t237;

    // 0x1421f0f89: add r10d, ebx
    r10 = t238;

    // 0x1421f0f8c: add edi, r12d
    rdi = t239;

    // 0x1421f0f8f: sub edi, r10d
    rdi = t240;

    // 0x1421f0f92: add edi, 0x61823
    rdi = t241;

    // 0x1421f0f98: shl rdi, 0x2c
    rdi = t242;

    // 0x1421f0fa6: and rdx, rsi
    rdx = t243;

    // 0x1421f0fa9: sub rdx, rcx
    rdx = t244;

    // 0x1421f0fac: add rdx, rdi
    rdx = t245;

    // 0x1421f0faf: add rcx, rax
    rcx = v6319;

    // 0x1421f0fb2: sub rdx, rax
    rdx = v6755;

    // 0x1421f0fb5: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6329;

    // 0x1421f0fb9: sub rsi, rax
    rsi = v6779;

    // 0x1421f0fc0: add rcx, rdx
    rcx = v6763;

    // 0x1421f0fc3: sub rsi, rdx
    rsi = v6781;

    // 0x1421f0fc6: mov rax, qword ptr [rbp - 0x20]
    rax = v5734;

    // 0x1421f0fca: or rax, qword ptr [rbp - 0x58]
    rax = v5570;

    // 0x1421f0fd6: add rsi, rcx
    rsi = v6793;

    // 0x1421f0fea: or r11, qword ptr [rbp - 0xd8]
    r11 = v2943;

    // 0x1421f0ff1: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3050;

    // 0x1421f0ff5: mov rsi, rdi
    rsi = v6879;

    // 0x1421f1006: mov rax, rsi
    rax = v6883;

    // 0x1421f100c: mov rcx, rax
    rcx = v6894;

    // 0x1421f1024: mov r8, rdi
    r8 = v6879;

    // 0x1421f103c: mov r15, r11
    r15 = v6872;

    // 0x1421f103f: or r15, qword ptr [rbp - 0x18]
    r15 = v4734;

    // 0x1421f1048: add rax, rcx
    rax = v6899;

    // 0x1421f1075: mov r13, rax
    r13 = v6967;

    // 0x1421f107c: mov r8, rax
    r8 = v6967;

    // 0x1421f10c5: mov rbx, rax
    rbx = v6967;

    // 0x1421f1125: add rcx, qword ptr [rbp - 0xd0]
    rcx = v7329;

    // 0x1421f114a: sub rcx, r15
    rcx = v7359;

    // 0x1421f1152: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3096;

    // 0x1421f1156: sub rdx, r15
    rdx = v7389;

    // 0x1421f1159: sub rdx, rcx
    rdx = v7391;

    // 0x1421f115c: add r15, r14
    r15 = v7369;

    // 0x1421f115f: add r15, rcx
    r15 = v7385;

    // 0x1421f1167: add r15, rdx
    r15 = v7423;

    // 0x1421f1178: mov rax, qword ptr [rbp - 0x60]
    rax = v3050;

    // 0x1421f117c: mov rdx, rax
    rdx = v7448;

    // 0x1421f1183: add rdx, qword ptr [rbp - 0xf8]
    rdx = v3401;

    // 0x1421f118a: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5570;

    // 0x1421f118e: mov rsi, rbx
    rsi = v7464;

    // 0x1421f1191: mov r9, qword ptr [rbp - 0x68]
    r9 = v5050;

    // 0x1421f1195: or rsi, r9
    rsi = v7468;

    // 0x1421f1198: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5185;

    // 0x1421f119c: mov r12, qword ptr [rbp - 0x20]
    r12 = v5734;

    // 0x1421f11a0: or rdi, r12
    rdi = v7479;

    // 0x1421f11a3: mov r8, qword ptr [rbp - 0x18]
    r8 = v4734;

    // 0x1421f11a7: or rsi, r8
    rsi = v7488;

    // 0x1421f11aa: or rsi, rdi
    rsi = v7481;

    // 0x1421f11ad: mov r10, qword ptr [rbp - 0x70]
    r10 = v4555;

    // 0x1421f11b1: imul rdx, r10
    rdx = v7456;

    // 0x1421f11c3: or rsi, r10
    rsi = v7504;

    // 0x1421f11c6: mov r13, qword ptr [rbp - 0x78]
    r13 = v2998;

    // 0x1421f11ca: mov r15, qword ptr [rbp - 0x98]
    r15 = v6287;

    // 0x1421f11d1: sub r13, r15
    r13 = t246;

    // 0x1421f11d4: imul r13, rsi
    r13 = v7544;

    // 0x1421f11d8: add r13, r15
    r13 = t247;

    // 0x1421f11db: or r11, r9
    r11 = v7468;

    // 0x1421f11de: or r11, rbx
    r11 = v7464;

    // 0x1421f11e1: or r11, r8
    r11 = v7488;

    // 0x1421f11e4: or r11, rdi
    r11 = v7481;

    // 0x1421f11e7: mov r15, qword ptr [rbp - 0x110]
    r15 = v3011;

    // 0x1421f11ee: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3495;

    // 0x1421f11f2: sub r15, rsi
    r15 = v7592;

    // 0x1421f11f9: add r15, rsi
    r15 = v7594;

    // 0x1421f1212: add rsi, rdx
    rsi = v7506;

    // 0x1421f1215: add rcx, rsi
    rcx = v7626;

    // 0x1421f1229: mov r10, qword ptr [rbp - 0x108]
    r10 = v3070;

    // 0x1421f1230: mov rdi, r10
    rdi = v7651;

    // 0x1421f1233: mov r8, qword ptr [rbp - 0xe8]
    r8 = v2792;

    // 0x1421f123a: sub rdi, r8
    rdi = t248;

    // 0x1421f123d: sub rdi, rdx
    rdi = t249;

    // 0x1421f124a: add rsi, rdi
    rsi = t250;

    // 0x1421f125f: add rdi, r8
    rdi = v7655;

    // 0x1421f1262: add r11, r14
    r11 = v7369;

    // 0x1421f1268: mov rax, qword ptr [rbp - 0x50]
    rax = v6852;

    // 0x1421f126e: mov r12, qword ptr [rbp - 0xb8]
    r12 = v5161;

    // 0x1421f1275: or r12, qword ptr [rbp - 0xc0]
    r12 = t251;

    // 0x1421f127c: mov r12, qword ptr [rbp - 0x100]
    r12 = v2673;

    // 0x1421f1283: mov r9, qword ptr [rbp - 0x48]
    r9 = v5853;

    // 0x1421f128b: mov r9, qword ptr [rbp - 0x30]
    r9 = v6833;

    // 0x1421f1294: mov r9, qword ptr [rbp - 0x28]
    r9 = v7427;

    // 0x1421f12bf: setne cl
    rcx = t252;

    // 0x1421f12c2: or cl, bl
    rcx = t253;

    // 0x1421f12c4: and cl, al
    rcx = t254;

    // 0x1421f12c6: movzx edi, cl
    rdi = t255;

    // 0x1421f12c9: mov r11, qword ptr [rbp - 0x38]
    r11 = v6811;

    // 0x1421f12cd: or rdi, r11
    rdi = v7843;

    // 0x1421f12d0: imul rdi, rsi
    rdi = t256;

    // 0x1421f12e4: add rdi, rcx
    rdi = t257;

    // 0x1421f12ef: sub r14, r10
    r14 = t258;

    // 0x1421f12f2: mov r8, qword ptr [rbp - 0x70]
    r8 = v4555;

    // 0x1421f12f6: imul r14, r8
    r14 = v7895;

    // 0x1421f12fa: sub rcx, r10
    rcx = t259;

    // 0x1421f12fd: lea rdi, [r14 + r10]
    rdi = t260;

    // 0x1421f1301: sub rcx, r14
    rcx = t261;

    // 0x1421f130e: mov rax, qword ptr [rbp - 0xc8]
    rax = v4359;

    // 0x1421f1315: imul rsi, rax
    rsi = t262;

    // 0x1421f1323: add rdx, rsi
    rdx = t263;

    // 0x1421f1326: imul rdx, r8
    rdx = v7937;

    // 0x1421f132a: mov r10, qword ptr [rbp - 0x118]
    r10 = v3083;

    // 0x1421f1331: sub r10, rdi
    r10 = t264;

    // 0x1421f133e: imul rax, r8
    rax = t265;

    // 0x1421f1342: sub rsi, rdx
    rsi = t266;

    // 0x1421f1345: add r8, rsi
    r8 = t267;

    // 0x1421f1348: mov r9, qword ptr [rbp - 0x18]
    r9 = v4734;

    // 0x1421f1354: sub rcx, r9
    rcx = v7919;

    // 0x1421f135c: add rdi, r9
    rdi = v7917;

    // 0x1421f135f: sub r10, r9
    r10 = v7951;

    // 0x1421f1362: add rdi, rcx
    rdi = v8003;

    // 0x1421f1365: sub r10, rcx
    r10 = v8011;

    // 0x1421f136c: add r10, rdi
    r10 = v8019;

    // 0x1421f1381: add rcx, qword ptr [rbp - 0xb0]
    rcx = t268;

    // 0x1421f1399: mov r11, qword ptr [rbp - 0x20]
    r11 = v5734;

    // 0x1421f13a1: add rdi, rcx
    rdi = v8070;

    // 0x1421f13ac: sub rsi, r8
    rsi = v7965;

    // 0x1421f13b9: add rcx, rsi
    rcx = t269;

    // 0x1421f13c1: sub rsi, rcx
    rsi = v8103;

    // 0x1421f13ce: add rdi, rsi
    rdi = t270;

    // 0x1421f13d6: sub rsi, rdi
    rsi = v8125;

    // 0x1421f13e3: add r9, rsi
    r9 = t271;

    // 0x1421f13eb: sub rsi, r9
    rsi = v8147;

    // 0x1421f13f8: add r10, rsi
    r10 = t272;

    // 0x1421f13ff: add rax, qword ptr [rbp - 0x88]
    rax = t273;

    // 0x1421f1406: add rax, rdx
    rax = t274;

    // 0x1421f1409: add rax, r8
    rax = v8199;

    // 0x1421f140c: add rax, rcx
    rax = v8207;

    // 0x1421f140f: add rax, rdi
    rax = v8215;

    // 0x1421f1412: add rax, r9
    rax = v8223;

    // 0x1421f1415: add rax, r10
    rax = v8231;

    // 0x1421f1422: add rcx, rax
    rcx = t275;

    // 0x1421f1425: add rcx, qword ptr [rbp - 0x48]
    rcx = t276;

    // 0x1421f1430: pop rbp
    rbp = v2057;

    // 0x14047576c: mov rsp, r12
    rsp = v7729;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7744;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7757;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7556;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7608;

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
    r9 = v7701;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7634;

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
    rdi = v7876;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8039;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14047577c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t277;
    *(uint8_t*)0x7fff001fee4e = t278;
    *(uint8_t*)0x7fff001fee4d = t279;
    *(uint8_t*)0x7fff001fee4c = t280;
    *(uint8_t*)0x7fff001fee4b = t281;
    *(uint8_t*)0x7fff001fee4a = t282;
    *(uint8_t*)0x7fff001fee49 = t283;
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
    *(uint8_t*)0x7fff001fee77 = t284;
    *(uint8_t*)0x7fff001fee76 = t285;
    *(uint8_t*)0x7fff001fee75 = t286;
    *(uint8_t*)0x7fff001fee74 = t287;
    *(uint8_t*)0x7fff001fee73 = t288;
    *(uint8_t*)0x7fff001fee72 = t289;
    *(uint8_t*)0x7fff001fee71 = t290;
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
    *(uint8_t*)0x7fff001fee97 = t291;
    *(uint8_t*)0x7fff001fee96 = t292;
    *(uint8_t*)0x7fff001fee95 = t293;
    *(uint8_t*)0x7fff001fee94 = t294;
    *(uint8_t*)0x7fff001fee93 = t295;
    *(uint8_t*)0x7fff001fee92 = t296;
    *(uint8_t*)0x7fff001fee91 = t297;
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
    *(uint8_t*)0x7fff001feecf = t298;
    *(uint8_t*)0x7fff001feece = t299;
    *(uint8_t*)0x7fff001feecd = t300;
    *(uint8_t*)0x7fff001feecc = t301;
    *(uint8_t*)0x7fff001feecb = t302;
    *(uint8_t*)0x7fff001feeca = t303;
    *(uint8_t*)0x7fff001feec9 = t304;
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
    *(uint8_t*)0x7fff001fee27 = t305;
    *(uint8_t*)0x7fff001fee26 = t306;
    *(uint8_t*)0x7fff001fee25 = t307;
    *(uint8_t*)0x7fff001fee24 = t308;
    *(uint8_t*)0x7fff001fee23 = t309;
    *(uint8_t*)0x7fff001fee22 = t310;
    *(uint8_t*)0x7fff001fee21 = t311;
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
    *(uint8_t*)0x7fff001fef2f = t312;
    *(uint8_t*)0x7fff001fef2e = t313;
    *(uint8_t*)0x7fff001fef2d = t314;
    *(uint8_t*)0x7fff001fef2c = t315;
    *(uint8_t*)0x7fff001fef2b = t316;
    *(uint8_t*)0x7fff001fef2a = t317;
    *(uint8_t*)0x7fff001fef29 = t318;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t319;
    *(uint8_t*)0x7fff001fef3e = t320;
    *(uint8_t*)0x7fff001fef3d = t321;
    *(uint8_t*)0x7fff001fef3c = t322;
    *(uint8_t*)0x7fff001fef3b = t323;
    *(uint8_t*)0x7fff001fef3a = t324;
    *(uint8_t*)0x7fff001fef39 = t325;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t326;
    *(uint8_t*)0x7fff001fef46 = t327;
    *(uint8_t*)0x7fff001fef45 = t328;
    *(uint8_t*)0x7fff001fef44 = t329;
    *(uint8_t*)0x7fff001fef43 = t330;
    *(uint8_t*)0x7fff001fef42 = t331;
    *(uint8_t*)0x7fff001fef41 = t332;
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
    *(uint8_t*)0x7fff001fef67 = t333;
    *(uint8_t*)0x7fff001fef66 = t334;
    *(uint8_t*)0x7fff001fef65 = t335;
    *(uint8_t*)0x7fff001fef64 = t336;
    *(uint8_t*)0x7fff001fef63 = t337;
    *(uint8_t*)0x7fff001fef62 = t338;
    *(uint8_t*)0x7fff001fef61 = t339;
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
    *(uint8_t*)0x7fff001fef97 = t340;
    *(uint8_t*)0x7fff001fef96 = t341;
    *(uint8_t*)0x7fff001fef95 = t342;
    *(uint8_t*)0x7fff001fef94 = t343;
    *(uint8_t*)0x7fff001fef93 = t344;
    *(uint8_t*)0x7fff001fef92 = t345;
    *(uint8_t*)0x7fff001fef91 = t346;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t347;
    *(uint8_t*)0x7fff001fef9e = t348;
    *(uint8_t*)0x7fff001fef9d = t349;
    *(uint8_t*)0x7fff001fef9c = t350;
    *(uint8_t*)0x7fff001fef9b = t351;
    *(uint8_t*)0x7fff001fef9a = t352;
    *(uint8_t*)0x7fff001fef99 = t353;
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
    *(uint8_t*)0x7fff001fefb7 = t354;
    *(uint8_t*)0x7fff001fefb6 = t355;
    *(uint8_t*)0x7fff001fefb5 = t356;
    *(uint8_t*)0x7fff001fefb4 = t357;
    *(uint8_t*)0x7fff001fefb3 = t358;
    *(uint8_t*)0x7fff001fefb2 = t359;
    *(uint8_t*)0x7fff001fefb1 = t360;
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

    // 0x14045fb32: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400a57ac: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400a57bd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1421f035e: push rbp
    *(uint8_t*)0x7fff001fee37 = t333;
    *(uint8_t*)0x7fff001fee36 = t334;
    *(uint8_t*)0x7fff001fee35 = t335;
    *(uint8_t*)0x7fff001fee34 = t336;
    *(uint8_t*)0x7fff001fee33 = t337;
    *(uint8_t*)0x7fff001fee32 = t338;
    *(uint8_t*)0x7fff001fee31 = t339;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1421f03b0: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xf07bf4366f0ad493;

    // 0x1421f03b3: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1421f03c4: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xf07bf4366f0ad494;

    // 0x1421f03ce: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2868;

    // 0x1421f03d6: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0xaf;
    *(uint8_t*)0x7fff001feda6 = 0x71;
    *(uint8_t*)0x7fff001feda5 = 0xaa;
    *(uint8_t*)0x7fff001feda4 = 0xc;
    *(uint8_t*)0x7fff001feda3 = 0x9d;
    *(uint8_t*)0x7fff001feda2 = 0x9;
    *(uint8_t*)0x7fff001feda1 = 0x37;
    *(uint64_t*)0x7fff001feda0 = v2883;

    // 0x1421f03ea: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x22aa000dba681190;

    // 0x1421f03f1: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2913;

    // 0x1421f0402: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x22aa000dba68118f;

    // 0x1421f0409: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2943;

    // 0x1421f0425: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t361;
    *(uint8_t*)0x7fff001fee06 = t362;
    *(uint8_t*)0x7fff001fee05 = t363;
    *(uint8_t*)0x7fff001fee04 = t364;
    *(uint8_t*)0x7fff001fee03 = t365;
    *(uint8_t*)0x7fff001fee02 = t366;
    *(uint8_t*)0x7fff001fee01 = t367;
    *(uint64_t*)0x7fff001fee00 = v2985;

    // 0x1421f042e: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v2998;

    // 0x1421f0437: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = t368;
    *(uint8_t*)0x7fff001fed26 = t369;
    *(uint8_t*)0x7fff001fed25 = t370;
    *(uint8_t*)0x7fff001fed24 = t371;
    *(uint8_t*)0x7fff001fed23 = t372;
    *(uint8_t*)0x7fff001fed22 = t373;
    *(uint8_t*)0x7fff001fed21 = t374;
    *(uint64_t*)0x7fff001fed20 = v3011;

    // 0x1421f0446: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t375;
    *(uint8_t*)0x7fff001fed96 = t376;
    *(uint8_t*)0x7fff001fed95 = t377;
    *(uint8_t*)0x7fff001fed94 = t378;
    *(uint8_t*)0x7fff001fed93 = t379;
    *(uint8_t*)0x7fff001fed92 = t380;
    *(uint8_t*)0x7fff001fed91 = t381;
    *(uint64_t*)0x7fff001fed90 = v3024;

    // 0x1421f0455: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3037;

    // 0x1421f0464: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3050;

    // 0x1421f0470: mov r11d, dword ptr [r12 + 0x100]
    *(bytes<0>*)<sym> = t382;

    // 0x1421f0488: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t383;
    *(uint8_t*)0x7fff001fed2e = t384;
    *(uint8_t*)0x7fff001fed2d = t385;
    *(uint8_t*)0x7fff001fed2c = t386;
    *(uint8_t*)0x7fff001fed2b = t387;
    *(uint8_t*)0x7fff001fed2a = t388;
    *(uint8_t*)0x7fff001fed29 = t389;
    *(uint64_t*)0x7fff001fed28 = v3070;

    // 0x1421f0497: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = t390;
    *(uint8_t*)0x7fff001fed1e = t391;
    *(uint8_t*)0x7fff001fed1d = t392;
    *(uint8_t*)0x7fff001fed1c = t393;
    *(uint8_t*)0x7fff001fed1b = t394;
    *(uint8_t*)0x7fff001fed1a = t395;
    *(uint8_t*)0x7fff001fed19 = t396;
    *(uint64_t*)0x7fff001fed18 = v3083;

    // 0x1421f04a3: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t397;
    *(uint8_t*)0x7fff001fee0e = t398;
    *(uint8_t*)0x7fff001fee0d = t399;
    *(uint8_t*)0x7fff001fee0c = t400;
    *(uint8_t*)0x7fff001fee0b = t401;
    *(uint8_t*)0x7fff001fee0a = t402;
    *(uint8_t*)0x7fff001fee09 = t403;
    *(uint64_t*)0x7fff001fee08 = v3096;

    // 0x1421f04b9: mov qword ptr [r14 + r9], r15
    *(uint8_t*)0x7fff001ff047 = t368;
    *(uint8_t*)0x7fff001ff046 = t369;
    *(uint8_t*)0x7fff001ff045 = t370;
    *(uint8_t*)0x7fff001ff044 = t371;
    *(uint8_t*)0x7fff001ff043 = t372;
    *(uint8_t*)0x7fff001ff042 = t373;
    *(uint8_t*)0x7fff001ff041 = t374;
    *(uint64_t*)0x7fff001ff040 = v3011;

    // 0x1421f050e: mov qword ptr [r14 + r9], r15
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x7f;
    *(uint8_t*)0x7fff001ff03c = 0xff;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x1f;
    *(uint8_t*)0x7fff001ff039 = 0xf0;
    *(uint64_t*)0x7fff001ff038 = v3192;

    // 0x1421f0546: mov dword ptr [r14 + r9], r11d
    *(uint8_t*)0x7fff001ff033 = t330;
    *(uint8_t*)0x7fff001ff032 = t331;
    *(uint8_t*)0x7fff001ff031 = t332;
    *(uint8_t*)0x7fff001ff030 = t404;
    *(uint32_t*)0x7fff001ff030 = v3065;

    // 0x1421f057e: mov qword ptr [r11 + r9], rdi
    *(uint8_t*)0x7fff001ff02f = t383;
    *(uint8_t*)0x7fff001ff02e = t384;
    *(uint8_t*)0x7fff001ff02d = t385;
    *(uint8_t*)0x7fff001ff02c = t386;
    *(uint8_t*)0x7fff001ff02b = t387;
    *(uint8_t*)0x7fff001ff02a = t388;
    *(uint8_t*)0x7fff001ff029 = t389;
    *(uint64_t*)0x7fff001ff028 = v3070;

    // 0x1421f05c9: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v3401;

    // 0x1421f05da: mov qword ptr [r11 + r9], rdi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v3401;

    // 0x1421f0605: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x1421f061d: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3495;

    // 0x1421f0649: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x1421f0695: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0xe4;
    *(uint8_t*)0x7fff001fed56 = 0xbc;
    *(uint8_t*)0x7fff001fed55 = 0x71;
    *(uint8_t*)0x7fff001fed54 = 0xc;
    *(uint8_t*)0x7fff001fed53 = 0xc0;
    *(uint8_t*)0x7fff001fed52 = 0xb2;
    *(uint8_t*)0x7fff001fed51 = 0x18;
    *(uint64_t*)0x7fff001fed50 = v3614;

    // 0x1421f06a9: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3634;

    // 0x1421f06b0: add qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t397;
    *(uint8_t*)0x7fff001fee0e = t398;
    *(uint8_t*)0x7fff001fee0d = t399;
    *(uint8_t*)0x7fff001fee0c = t400;
    *(uint8_t*)0x7fff001fee0b = t401;
    *(uint8_t*)0x7fff001fee0a = t402;
    *(uint8_t*)0x7fff001fee09 = t403;
    *(uint64_t*)0x7fff001fee08 = v3096;

    // 0x1421f06b7: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t405;
    *(uint8_t*)0x7fff001fed46 = t406;
    *(uint8_t*)0x7fff001fed45 = t407;
    *(uint8_t*)0x7fff001fed44 = t408;
    *(uint8_t*)0x7fff001fed43 = t409;
    *(uint8_t*)0x7fff001fed42 = t410;
    *(uint8_t*)0x7fff001fed41 = t411;
    *(uint64_t*)0x7fff001fed40 = v3670;

    // 0x1421f06d3: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0xe706f92d3390b4a4;

    // 0x1421f06da: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3712;

    // 0x1421f06fe: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3771;

    // 0x1421f0764: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3888;

    // 0x1421f0791: mov ecx, edx
    *(bytes<0>*)<sym> = t412;

    // 0x1421f07bc: mov ecx, edx
    *(bytes<0>*)<sym> = t413;

    // 0x1421f07f2: mov ecx, edx
    *(bytes<0>*)<sym> = t414;

    // 0x1421f0831: mov ecx, edx
    *(bytes<0>*)<sym> = t415;

    // 0x1421f0883: mov ecx, edx
    *(bytes<0>*)<sym> = t416;

    // 0x1421f089e: cmp r14, rax
    *(bytes<0>*)<sym> = t417;

    // 0x1421f08d9: and r8d, edi
    *(bytes<0>*)<sym> = t418;

    // 0x1421f08dc: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t419;
    *(uint8_t*)0x7fff001fed6e = t420;
    *(uint8_t*)0x7fff001fed6d = t421;
    *(uint8_t*)0x7fff001fed6c = t422;
    *(uint8_t*)0x7fff001fed6b = t423;
    *(uint8_t*)0x7fff001fed6a = t424;
    *(uint8_t*)0x7fff001fed69 = t425;
    *(uint64_t*)0x7fff001fed68 = v4359;

    // 0x1421f0983: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4555;

    // 0x1421f09e3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf18e8271f1655406;

    // 0x1421f0a1a: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4734;

    // 0x1421f0a70: mov ecx, edx
    *(bytes<0>*)<sym> = t426;

    // 0x1421f0a9b: mov ecx, edx
    *(bytes<0>*)<sym> = t427;

    // 0x1421f0ad4: mov ecx, edx
    *(bytes<0>*)<sym> = t428;

    // 0x1421f0b1a: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5050;

    // 0x1421f0b28: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t429;
    *(uint8_t*)0x7fff001fed76 = t430;
    *(uint8_t*)0x7fff001fed75 = t431;
    *(uint8_t*)0x7fff001fed74 = t432;
    *(uint8_t*)0x7fff001fed73 = t433;
    *(uint8_t*)0x7fff001fed72 = t434;
    *(uint8_t*)0x7fff001fed71 = t435;
    *(uint64_t*)0x7fff001fed70 = v5069;

    // 0x1421f0b59: mov ecx, edx
    *(bytes<0>*)<sym> = t436;

    // 0x1421f0b75: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t437;
    *(uint8_t*)0x7fff001fed7e = t438;
    *(uint8_t*)0x7fff001fed7d = t439;
    *(uint8_t*)0x7fff001fed7c = t440;
    *(uint8_t*)0x7fff001fed7b = t441;
    *(uint8_t*)0x7fff001fed7a = t442;
    *(uint8_t*)0x7fff001fed79 = t443;
    *(uint64_t*)0x7fff001fed78 = v5161;

    // 0x1421f0b8a: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5185;

    // 0x1421f0bb1: mov ecx, edx
    *(bytes<0>*)<sym> = t444;

    // 0x1421f0bc9: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v5067;

    // 0x1421f0bfb: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0xa0;
    *(uint8_t*)0x7fff001fed8e = 0x6;
    *(uint8_t*)0x7fff001fed8d = 0x45;
    *(uint8_t*)0x7fff001fed8c = 0xde;
    *(uint8_t*)0x7fff001fed8b = 0x84;
    *(uint8_t*)0x7fff001fed8a = 0xe8;
    *(uint8_t*)0x7fff001fed89 = 0x16;
    *(uint64_t*)0x7fff001fed88 = v5029;

    // 0x1421f0c0e: mov ecx, edx
    *(bytes<0>*)<sym> = t445;

    // 0x1421f0c39: mov ecx, edx
    *(bytes<0>*)<sym> = t446;

    // 0x1421f0c6f: mov ecx, edx
    *(bytes<0>*)<sym> = t447;

    // 0x1421f0cbf: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5570;

    // 0x1421f0cf1: mov ecx, r14d
    *(bytes<0>*)<sym> = t448;

    // 0x1421f0d10: cmp r15, rcx
    *(bytes<0>*)<sym> = t449;

    // 0x1421f0d3c: mov ecx, edx
    *(bytes<0>*)<sym> = t450;

    // 0x1421f0d48: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5734;

    // 0x1421f0d56: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t451;
    *(uint8_t*)0x7fff001fed86 = t452;
    *(uint8_t*)0x7fff001fed85 = t453;
    *(uint8_t*)0x7fff001fed84 = t454;
    *(uint8_t*)0x7fff001fed83 = t455;
    *(uint8_t*)0x7fff001fed82 = t456;
    *(uint8_t*)0x7fff001fed81 = t457;
    *(uint64_t*)0x7fff001fed80 = v5763;

    // 0x1421f0d95: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t458;
    *(uint8_t*)0x7fff001fedee = t459;
    *(uint8_t*)0x7fff001feded = t460;
    *(uint8_t*)0x7fff001fedec = t461;
    *(uint8_t*)0x7fff001fedeb = t462;
    *(uint8_t*)0x7fff001fedea = t463;
    *(uint8_t*)0x7fff001fede9 = t464;
    *(uint64_t*)0x7fff001fede8 = v5853;

    // 0x1421f0d99: mov ecx, r12d
    *(bytes<0>*)<sym> = t465;

    // 0x1421f0da0: and ecx, edx
    *(bytes<0>*)<sym> = t466;

    // 0x1421f0da2: add ecx, ecx
    *(bytes<0>*)<sym> = t467;

    // 0x1421f0da4: lea eax, [r12 + rdx]
    *(bytes<0>*)<sym> = t468;

    // 0x1421f0dad: sub eax, ecx
    *(bytes<0>*)<sym> = t469;

    // 0x1421f0dba: and ecx, edx
    *(bytes<0>*)<sym> = t470;

    // 0x1421f0dc6: and ebx, edi
    *(bytes<0>*)<sym> = t471;

    // 0x1421f0dc8: and eax, edi
    *(bytes<0>*)<sym> = t472;

    // 0x1421f0ddb: lea r8d, [r9 + r10]
    *(bytes<0>*)<sym> = t473;

    // 0x1421f0de4: cmp esi, ebx
    *(bytes<0>*)<sym> = t474;

    // 0x1421f0deb: cmp eax, ebx
    *(bytes<0>*)<sym> = t475;

    // 0x1421f0df1: add r8d, edx
    *(bytes<0>*)<sym> = t476;

    // 0x1421f0df7: and ebx, edi
    *(bytes<0>*)<sym> = t477;

    // 0x1421f0df9: sub r8d, ecx
    *(bytes<0>*)<sym> = t478;

    // 0x1421f0dfc: sub r8d, esi
    *(bytes<0>*)<sym> = t479;

    // 0x1421f0dff: and edi, r8d
    *(bytes<0>*)<sym> = t480;

    // 0x1421f0e25: cmp r10d, ebx
    *(bytes<0>*)<sym> = t481;

    // 0x1421f0e2c: add r9d, edx
    *(bytes<0>*)<sym> = t482;

    // 0x1421f0e2f: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t483;

    // 0x1421f0e40: cmp edi, ebx
    *(bytes<0>*)<sym> = t484;

    // 0x1421f0e57: mov qword ptr [rdi + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v6181;

    // 0x1421f0e5b: add ecx, esi
    *(bytes<0>*)<sym> = t485;

    // 0x1421f0e5d: neg ecx
    *(bytes<0>*)<sym> = t486;

    // 0x1421f0e5f: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t487;

    // 0x1421f0e87: movzx eax, r13b
    *(bytes<0>*)<sym> = t488;
    *(bytes<0>*)<sym> = t489;

    // 0x1421f0e92: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t490;
    *(uint8_t*)0x7fff001fed9e = t491;
    *(uint8_t*)0x7fff001fed9d = t492;
    *(uint8_t*)0x7fff001fed9c = t493;
    *(uint8_t*)0x7fff001fed9b = t494;
    *(uint8_t*)0x7fff001fed9a = t495;
    *(uint8_t*)0x7fff001fed99 = t496;
    *(uint64_t*)0x7fff001fed98 = v6287;

    // 0x1421f0eaf: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t497;
    *(uint8_t*)0x7fff001fee06 = t498;
    *(uint8_t*)0x7fff001fee05 = t499;
    *(uint8_t*)0x7fff001fee04 = t500;
    *(uint8_t*)0x7fff001fee03 = t501;
    *(uint8_t*)0x7fff001fee02 = t502;
    *(uint8_t*)0x7fff001fee01 = t503;
    *(uint64_t*)0x7fff001fee00 = v6329;

    // 0x1421f0ec3: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6356;

    // 0x1421f0ecd: mov edx, r12d
    *(bytes<0>*)<sym> = t465;

    // 0x1421f0ed0: and edx, r8d
    *(bytes<0>*)<sym> = t504;

    // 0x1421f0ed3: add edx, edx
    *(bytes<0>*)<sym> = t505;

    // 0x1421f0ed5: lea r11d, [r12 + r8]
    *(bytes<0>*)<sym> = t506;

    // 0x1421f0ede: and r11d, esi
    *(bytes<0>*)<sym> = t507;

    // 0x1421f0ee1: neg edx
    *(bytes<0>*)<sym> = t508;

    // 0x1421f0ee3: add edx, r12d
    *(bytes<0>*)<sym> = t509;

    // 0x1421f0ee6: add edx, 0xe8065
    *(bytes<0>*)<sym> = t510;

    // 0x1421f0eec: and edx, esi
    *(bytes<0>*)<sym> = t511;

    // 0x1421f0efc: and esi, 0x3511a
    *(bytes<0>*)<sym> = t512;

    // 0x1421f0f04: cmp r11d, r8d
    *(bytes<0>*)<sym> = t513;

    // 0x1421f0f0e: cmp edx, r11d
    *(bytes<0>*)<sym> = t514;

    // 0x1421f0f15: add r10d, edi
    *(bytes<0>*)<sym> = t515;

    // 0x1421f0f1e: lea r8d, [r10 + r14]
    *(bytes<0>*)<sym> = t516;

    // 0x1421f0f25: sub r8d, esi
    *(bytes<0>*)<sym> = t517;

    // 0x1421f0f28: sub r8d, r9d
    *(bytes<0>*)<sym> = t518;

    // 0x1421f0f3b: and r11d, r8d
    *(bytes<0>*)<sym> = t519;

    // 0x1421f0f3e: and r15d, r8d
    *(bytes<0>*)<sym> = t520;

    // 0x1421f0f4c: and ebx, 0xc3047
    *(bytes<0>*)<sym> = t521;

    // 0x1421f0f55: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = t522;

    // 0x1421f0f60: and r8d, edi
    *(bytes<0>*)<sym> = t523;

    // 0x1421f0f65: cmp r11d, r14d
    *(bytes<0>*)<sym> = t524;

    // 0x1421f0f6c: or edi, r8d
    *(bytes<0>*)<sym> = t525;

    // 0x1421f0f72: cmp r15d, r11d
    *(bytes<0>*)<sym> = t526;

    // 0x1421f0f7c: or esi, r9d
    *(bytes<0>*)<sym> = t527;

    // 0x1421f0f83: and r10d, r9d
    *(bytes<0>*)<sym> = t528;

    // 0x1421f0f86: or r10d, r8d
    *(bytes<0>*)<sym> = t529;

    // 0x1421f0f89: add r10d, ebx
    *(bytes<0>*)<sym> = t530;

    // 0x1421f0f8c: add edi, r12d
    *(bytes<0>*)<sym> = t531;

    // 0x1421f0f8f: sub edi, r10d
    *(bytes<0>*)<sym> = t532;

    // 0x1421f0f92: add edi, 0x61823
    *(bytes<0>*)<sym> = t533;

    // 0x1421f0fce: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6811;

    // 0x1421f0fd9: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t534;
    *(uint8_t*)0x7fff001fee06 = t535;
    *(uint8_t*)0x7fff001fee05 = t536;
    *(uint8_t*)0x7fff001fee04 = t537;
    *(uint8_t*)0x7fff001fee03 = t538;
    *(uint8_t*)0x7fff001fee02 = t539;
    *(uint8_t*)0x7fff001fee01 = t540;
    *(uint64_t*)0x7fff001fee00 = v6833;

    // 0x1421f0fe2: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6852;

    // 0x1421f108d: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421f1097: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421f10d9: test r13d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421f10e9: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421f10f3: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421f1102: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421f116a: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7427;

    // 0x1421f1287: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t541;
    *(uint8_t*)0x7fff001fee46 = t542;
    *(uint8_t*)0x7fff001fee45 = t543;
    *(uint8_t*)0x7fff001fee44 = t544;
    *(uint8_t*)0x7fff001fee43 = t545;
    *(uint8_t*)0x7fff001fee42 = t546;
    *(uint8_t*)0x7fff001fee41 = t547;
    *(uint64_t*)0x7fff001fee40 = v7731;

    // 0x1421f128f: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t548;
    *(uint8_t*)0x7fff001fee4e = t549;
    *(uint8_t*)0x7fff001fee4d = t550;
    *(uint8_t*)0x7fff001fee4c = t551;
    *(uint8_t*)0x7fff001fee4b = t552;
    *(uint8_t*)0x7fff001fee4a = t553;
    *(uint8_t*)0x7fff001fee49 = t554;
    *(uint64_t*)0x7fff001fee48 = v7744;

    // 0x1421f1298: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v7757;

    // 0x1421f129d: mov qword ptr [r12 + 0x48], r13
    *(uint8_t*)0x7fff001fee8f = t555;
    *(uint8_t*)0x7fff001fee8e = t556;
    *(uint8_t*)0x7fff001fee8d = t557;
    *(uint8_t*)0x7fff001fee8c = t558;
    *(uint8_t*)0x7fff001fee8b = t559;
    *(uint8_t*)0x7fff001fee8a = t560;
    *(uint8_t*)0x7fff001fee89 = t561;
    *(uint64_t*)0x7fff001fee88 = v7556;

    // 0x1421f12a2: mov qword ptr [r12 + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v7608;

    // 0x1421f12a7: mov qword ptr [r12 + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7693;

    // 0x1421f12af: mov qword ptr [r12 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v7701;

    // 0x1421f12b7: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xf0;
    *(uint64_t*)0x7fff001fef30 = v7634;

    // 0x1421f12c6: movzx edi, cl
    *(bytes<0>*)<sym> = t562;
    *(bytes<0>*)<sym> = t563;

    // 0x1421f12e7: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t564;
    *(uint8_t*)0x7fff001fef9e = t565;
    *(uint8_t*)0x7fff001fef9d = t566;
    *(uint8_t*)0x7fff001fef9c = t567;
    *(uint8_t*)0x7fff001fef9b = t568;
    *(uint8_t*)0x7fff001fef9a = t569;
    *(uint8_t*)0x7fff001fef99 = t570;
    *(uint64_t*)0x7fff001fef98 = v7876;

    // 0x1421f136f: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t571;
    *(uint8_t*)0x7fff001fefb6 = t572;
    *(uint8_t*)0x7fff001fefb5 = t573;
    *(uint8_t*)0x7fff001fefb4 = t574;
    *(uint8_t*)0x7fff001fefb3 = t575;
    *(uint8_t*)0x7fff001fefb2 = t576;
    *(uint8_t*)0x7fff001fefb1 = t577;
    *(uint64_t*)0x7fff001fefb0 = v8039;

    // 0x1421f13a4: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0xf4;
    *(uint8_t*)0x7fff001fefde = 0x15;
    *(uint8_t*)0x7fff001fefdd = 0xd7;
    *(uint8_t*)0x7fff001fefdc = 0x53;
    *(uint8_t*)0x7fff001fefdb = 0xc6;
    *(uint8_t*)0x7fff001fefda = 0x4e;
    *(uint8_t*)0x7fff001fefd9 = 0xc7;
    *(uint64_t*)0x7fff001fefd8 = v8084;

    // 0x14047576f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x57;
    *(uint64_t*)0x7fff001fee38 = 0x140475774;

    // 0x14047577c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x57;
    *(uint64_t*)0x7fff001feff8 = 0x140475780;

    // 0x165e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff090 = 0x0;
```
