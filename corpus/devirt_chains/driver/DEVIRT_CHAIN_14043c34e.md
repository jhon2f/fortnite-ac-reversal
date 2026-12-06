# Devirtualized pseudocode — chain driver_14043c34e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043c34e` |
| seed | `0x9b9ef2583db98979` |
| insns_emulated | `3275` |
| expected_insns | `594` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a3e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 597 |
| raw mem_writes | 6177 |
| stmts after lifting | 1694 |
| constant-only writes before fold | 916 |
| constant-only writes after fold  | 916 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 422 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a40
```

## CSE common sub-expressions

```
    t1 = -(v3449)
    t2 = (v3502 + v3483)
    t3 = (v4165 ^ v4163)
    t4 = (v4167 * v4163)
    t5 = (v4178 >> 0x3c)
    t6 = (v4187 >> 0x20)
    t7 = (v4189 >> (zext<64>(extract<7:0>(v4180)) & 0x3f))
    t8 = (v4196 ^ v4174)
    t9 = (v4212 ^ v4210)
   t10 = (v4214 * v4210)
   t11 = (v4225 >> 0x3c)
   t12 = (v4234 >> 0x20)
   t13 = (v4236 >> (zext<64>(extract<7:0>(v4227)) & 0x3f))
   t14 = (v4203 * v4163)
   t15 = (v4243 ^ v4221)
   t16 = (v4254 * v4210)
   t17 = (v4261 ^ v4250)
   t18 = (v4274 ^ v4272)
   t19 = (v4276 * v4272)
   t20 = (v4287 >> 0x3c)
   t21 = (v4296 >> 0x20)
   t22 = (v4298 >> (zext<64>(extract<7:0>(v4289)) & 0x3f))
   t23 = (v4312 ^ v4265)
   t24 = (v4305 ^ v4283)
   t25 = (v4321 * v4272)
   t26 = (v4328 ^ v4250)
   t27 = (v4339 ^ v4332)
   t28 = (v4341 | v4314)
   t29 = (v4357 ^ v4355)
   t30 = (v4359 * v4355)
   t31 = (v4370 >> 0x3c)
   t32 = (v4379 >> 0x20)
   t33 = (v4381 >> (zext<64>(extract<7:0>(v4372)) & 0x3f))
   t34 = (v4388 ^ v4366)
   t35 = (v4395 * v4355)
   t36 = (v4402 ^ v4250)
   t37 = (v4413 ^ v4406)
   t38 = (v4415 | v4348)
   t39 = concat(0x0, ((v4506 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v4619)
   t41 = (v4161 ^ v4629)
   t42 = (v4631 * v4629)
   t43 = (v4642 >> 0x3c)
   t44 = (v4651 >> 0x20)
   t45 = (v4653 >> (zext<64>(extract<7:0>(v4644)) & 0x3f))
   t46 = (v4660 ^ v4638)
   t47 = (v4667 * v4629)
   t48 = (v4674 ^ v4250)
   t49 = (v4698 - v4484)
   t50 = (v4714 + v4706)
   t51 = (v4716 * v4627)
   t52 = (v4732 + v4740)
   t53 = (v4794 + v4802)
   t54 = (v4814 - v4802)
   t55 = (v4816 * v4627)
   t56 = (v4835 + v4806)
   t57 = (v4523 - v4564)
   t58 = (v4867 * v4884)
   t59 = (v4902 + v4564)
   t60 = zext<?>(v4929)
   t61 = zext<?>(v4937)
   t62 = zext<?>(v4952)
   t63 = zext<?>(v4957)
   t64 = zext<?>(v4965)
   t65 = (v4989 >> 0x1e)
   t66 = zext<?>(v5000)
   t67 = zext<?>(v5003)
   t68 = zext<?>(v5011)
   t69 = zext<?>(v5014)
   t70 = concat(0x0, (((~(v5048) & ~(v5052)) == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v5066)
   t72 = zext<?>(v5082)
   t73 = zext<?>(v5091)
   t74 = (v5083 << 0x1e)
   t75 = (v5113 >> 0x3c)
   t76 = concat(0x0, extract<7:0>(v5115))
   t77 = (0x16c7c + (v5206 + v4744))
   t78 = concat(extract<63:8>(v5236), (((~(v5200) & ~(v5204)) == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v5251)
   t80 = zext<?>(v5260)
   t81 = concat(extract<63:8>(v5261), ((v5274 == 1) ? 0x1 : 0x0))
   t82 = concat(0x0, ((((~(v5048) & ~(v5052)) == 1) ? 0x1 : 0x0) & ((v5274 == 1) ? 0x1 : 0x0)))
   t83 = concat(0x0, (((((~(v5048) & ~(v5052)) == 1) ? 0x1 : 0x0) & ((v5274 == 1) ? 0x1 : 0x0)) | (((~(v5200) & ~(v5204)) == 1) ? 0x1 : 0x0)))
   t84 = concat(0x0, ((((((~(v5048) & ~(v5052)) == 1) ? 0x1 : 0x0) & ((v5274 == 1) ? 0x1 : 0x0)) | (((~(v5200) & ~(v5204)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5115)))
   t85 = concat(0x0, (extract<7:0>(v5115) - ((((((~(v5048) & ~(v5052)) == 1) ? 0x1 : 0x0) & ((v5274 == 1) ? 0x1 : 0x0)) | (((~(v5200) & ~(v5204)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5115))))
   t86 = (v5324 & v5106)
   t87 = zext<?>(v5334)
   t88 = (v5335 << 0x3c)
   t89 = (v5326 | v5337)
   t90 = (v5351 - v5344)
   t91 = (v5353 * v5361)
   t92 = (v5363 + v5344)
   t93 = (v5386 - v5344)
   t94 = (v5388 * v5361)
   t95 = (v5396 + v5344)
   t96 = (v5443 | v5450)
   t97 = (v5465 * v5452)
   t98 = (v5473 + v5463)
   t99 = (v5500 * v5361)
  t100 = (v5535 * v5361)
  t101 = (v5570 * v5361)
  t102 = (v5603 - v5601)
  t103 = (v5613 + v5605)
  t104 = (v5615 * v5450)
  t105 = (v5635 + v5643)
  t106 = (v5680 * v5450)
  t107 = (v5700 + v5688)
  t108 = (v5716 + v5708)
  t109 = (v5718 + v5208)
  t110 = (v5900 * v5898)
  t111 = (v5906 >> 0x20)
  t112 = (v5915 >> 0x3c)
  t113 = (v5908 >> (zext<64>(extract<7:0>(v5917)) & 0x3f))
  t114 = (v5924 ^ v5902)
  t115 = (v5933 * v5898)
  t116 = (v5940 ^ v5894)
  t117 = (v5896 << 0x30)
  t118 = (v5951 | v5790)
  t119 = (v5965 * v5944)
  t120 = -(v5967)
  t121 = (v5983 * v5944)
  t122 = (v5989 ^ v5894)
  t123 = (v5991 ^ v5985)
  t124 = (v6005 * v5944)
  t125 = (v6011 - v6007)
  t126 = extract<63:56>(v2048)
  t127 = extract<55:48>(v2048)
  t128 = extract<47:40>(v2048)
  t129 = extract<39:32>(v2048)
  t130 = extract<31:24>(v2048)
  t131 = extract<23:16>(v2048)
  t132 = extract<15:8>(v2048)
  t133 = extract<63:56>(v2050)
  t134 = extract<55:48>(v2050)
  t135 = extract<47:40>(v2050)
  t136 = extract<39:32>(v2050)
  t137 = extract<31:24>(v2050)
  t138 = extract<23:16>(v2050)
  t139 = extract<15:8>(v2050)
  t140 = extract<63:56>(v2054)
  t141 = extract<55:48>(v2054)
  t142 = extract<47:40>(v2054)
  t143 = extract<39:32>(v2054)
  t144 = extract<31:24>(v2054)
  t145 = extract<23:16>(v2054)
  t146 = extract<15:8>(v2054)
  t147 = extract<63:56>(v2058)
  t148 = extract<55:48>(v2058)
  t149 = extract<47:40>(v2058)
  t150 = extract<39:32>(v2058)
  t151 = extract<31:24>(v2058)
  t152 = extract<23:16>(v2058)
  t153 = extract<15:8>(v2058)
  t154 = extract<63:56>(v2056)
  t155 = extract<55:48>(v2056)
  t156 = extract<47:40>(v2056)
  t157 = extract<39:32>(v2056)
  t158 = extract<31:24>(v2056)
  t159 = extract<23:16>(v2056)
  t160 = extract<15:8>(v2056)
  t161 = extract<63:56>(v2051)
  t162 = extract<55:48>(v2051)
  t163 = extract<47:40>(v2051)
  t164 = extract<39:32>(v2051)
  t165 = extract<31:24>(v2051)
  t166 = extract<23:16>(v2051)
  t167 = extract<15:8>(v2051)
  t168 = extract<63:56>(v2053)
  t169 = extract<55:48>(v2053)
  t170 = extract<47:40>(v2053)
  t171 = extract<39:32>(v2053)
  t172 = extract<31:24>(v2053)
  t173 = extract<23:16>(v2053)
  t174 = extract<15:8>(v2053)
  t175 = extract<63:56>(v2055)
  t176 = extract<55:48>(v2055)
  t177 = extract<47:40>(v2055)
  t178 = extract<39:32>(v2055)
  t179 = extract<31:24>(v2055)
  t180 = extract<23:16>(v2055)
  t181 = extract<15:8>(v2055)
  t182 = extract<63:56>(v2057)
  t183 = extract<55:48>(v2057)
  t184 = extract<47:40>(v2057)
  t185 = extract<39:32>(v2057)
  t186 = extract<31:24>(v2057)
  t187 = extract<23:16>(v2057)
  t188 = extract<15:8>(v2057)
  t189 = extract<63:56>(v2403)
  t190 = extract<55:48>(v2403)
  t191 = extract<47:40>(v2403)
  t192 = extract<39:32>(v2403)
  t193 = extract<31:24>(v2403)
  t194 = extract<23:16>(v2403)
  t195 = extract<15:8>(v2403)
  t196 = extract<63:56>(v2059)
  t197 = extract<55:48>(v2059)
  t198 = extract<47:40>(v2059)
  t199 = extract<39:32>(v2059)
  t200 = extract<31:24>(v2059)
  t201 = extract<23:16>(v2059)
  t202 = extract<15:8>(v2059)
  t203 = extract<63:56>(v2049)
  t204 = extract<55:48>(v2049)
  t205 = extract<47:40>(v2049)
  t206 = extract<39:32>(v2049)
  t207 = extract<31:24>(v2049)
  t208 = extract<23:16>(v2049)
  t209 = extract<15:8>(v2049)
  t210 = extract<63:56>(v3449)
  t211 = extract<55:48>(v3449)
  t212 = extract<47:40>(v3449)
  t213 = extract<39:32>(v3449)
  t214 = extract<31:24>(v3449)
  t215 = extract<23:16>(v3449)
  t216 = extract<15:8>(v3449)
  t217 = extract<63:56>(v3483)
  t218 = extract<55:48>(v3483)
  t219 = extract<47:40>(v3483)
  t220 = extract<39:32>(v3483)
  t221 = extract<31:24>(v3483)
  t222 = extract<23:16>(v3483)
  t223 = extract<15:8>(v3483)
  t224 = extract<63:56>(v3504)
  t225 = extract<55:48>(v3504)
  t226 = extract<47:40>(v3504)
  t227 = extract<39:32>(v3504)
  t228 = extract<31:24>(v3504)
  t229 = extract<23:16>(v3504)
  t230 = extract<15:8>(v3504)
  t231 = extract<63:56>(v4525)
  t232 = extract<55:48>(v4525)
  t233 = extract<47:40>(v4525)
  t234 = extract<39:32>(v4525)
  t235 = extract<31:24>(v4525)
  t236 = extract<23:16>(v4525)
  t237 = extract<15:8>(v4525)
  t238 = extract<63:56>(v4538)
  t239 = extract<55:48>(v4538)
  t240 = extract<47:40>(v4538)
  t241 = extract<39:32>(v4538)
  t242 = extract<31:24>(v4538)
  t243 = extract<23:16>(v4538)
  t244 = extract<15:8>(v4538)
  t245 = extract<63:56>(v4551)
  t246 = extract<55:48>(v4551)
  t247 = extract<47:40>(v4551)
  t248 = extract<39:32>(v4551)
  t249 = extract<31:24>(v4551)
  t250 = extract<23:16>(v4551)
  t251 = extract<15:8>(v4551)
  t252 = extract<63:56>(v4566)
  t253 = extract<55:48>(v4566)
  t254 = extract<47:40>(v4566)
  t255 = extract<39:32>(v4566)
  t256 = extract<31:24>(v4566)
  t257 = extract<23:16>(v4566)
  t258 = extract<15:8>(v4566)
  t259 = (extract<31:0>(v4617) & 0x1)
  t260 = extract<63:56>(v4678)
  t261 = extract<55:48>(v4678)
  t262 = extract<47:40>(v4678)
  t263 = extract<39:32>(v4678)
  t264 = extract<31:24>(v4678)
  t265 = extract<23:16>(v4678)
  t266 = extract<15:8>(v4678)
  t267 = extract<63:56>(v4627)
  t268 = extract<55:48>(v4627)
  t269 = extract<47:40>(v4627)
  t270 = extract<39:32>(v4627)
  t271 = extract<31:24>(v4619)
  t272 = extract<23:16>(v4619)
  t273 = extract<15:8>(v4619)
  t274 = extract<63:56>(v4839)
  t275 = extract<55:48>(v4839)
  t276 = extract<47:40>(v4839)
  t277 = extract<39:32>(v4839)
  t278 = extract<31:24>(v4839)
  t279 = extract<23:16>(v4839)
  t280 = extract<15:8>(v4839)
  t281 = extract<63:56>(v4884)
  t282 = extract<55:48>(v4884)
  t283 = extract<47:40>(v4884)
  t284 = extract<39:32>(v4884)
  t285 = extract<63:56>(v4906)
  t286 = extract<55:48>(v4906)
  t287 = extract<47:40>(v4906)
  t288 = extract<39:32>(v4906)
  t289 = extract<31:24>(v4906)
  t290 = extract<23:16>(v4906)
  t291 = extract<15:8>(v4906)
  t292 = extract<31:0>(v4927)
  t293 = (v4952 & 0x3fffffff)
  t294 = (v4937 & 0x3fffffff)
  t295 = extract<31:0>(v4993)
  t296 = (v5000 & 0x3fffffff)
  t297 = -(v4965)
  t298 = (v5011 & 0x3fffffff)
  t299 = -(extract<31:0>(v5054))
  t300 = (0x3fffffff & v5082)
  t301 = (v5091 - v5066)
  t302 = extract<63:56>(v5208)
  t303 = extract<55:48>(v5208)
  t304 = extract<47:40>(v5208)
  t305 = extract<39:32>(v5208)
  t306 = extract<31:24>(v5208)
  t307 = extract<23:16>(v5208)
  t308 = extract<15:8>(v5208)
  t309 = extract<63:56>(v5223)
  t310 = extract<55:48>(v5223)
  t311 = extract<47:40>(v5223)
  t312 = extract<39:32>(v5223)
  t313 = extract<31:24>(v5223)
  t314 = extract<23:16>(v5223)
  t315 = extract<15:8>(v5223)
  t316 = extract<63:56>(v5236)
  t317 = extract<55:48>(v5236)
  t318 = extract<47:40>(v5236)
  t319 = extract<39:32>(v5236)
  t320 = extract<31:24>(v5236)
  t321 = extract<23:16>(v5236)
  t322 = extract<15:8>(v5236)
  t323 = (v5014 + extract<31:0>(v5054))
  t324 = -(v5251)
  t325 = (v5260 & 0x3fffffff)
  t326 = (extract<7:0>(v5115) - ((((((~(v5048) & ~(v5052)) == 1) ? 0x1 : 0x0) & ((v5274 == 1) ? 0x1 : 0x0)) | (((~(v5200) & ~(v5204)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5115)))
  t327 = zext<?>(v5333)
  t328 = extract<63:56>(v5367)
  t329 = extract<55:48>(v5367)
  t330 = extract<47:40>(v5367)
  t331 = extract<39:32>(v5367)
  t332 = extract<31:24>(v5367)
  t333 = extract<23:16>(v5367)
  t334 = extract<15:8>(v5367)
  t335 = extract<63:56>(v5400)
  t336 = extract<55:48>(v5400)
  t337 = extract<47:40>(v5400)
  t338 = extract<39:32>(v5400)
  t339 = extract<31:24>(v5400)
  t340 = extract<23:16>(v5400)
  t341 = extract<15:8>(v5400)
  t342 = extract<63:56>(v5477)
  t343 = extract<55:48>(v5477)
  t344 = extract<47:40>(v5477)
  t345 = extract<39:32>(v5477)
  t346 = extract<31:24>(v5477)
  t347 = extract<23:16>(v5477)
  t348 = extract<15:8>(v5477)
  t349 = extract<63:56>(v5512)
  t350 = extract<55:48>(v5512)
  t351 = extract<47:40>(v5512)
  t352 = extract<39:32>(v5512)
  t353 = extract<31:24>(v5512)
  t354 = extract<23:16>(v5512)
  t355 = extract<15:8>(v5512)
  t356 = extract<63:56>(v5547)
  t357 = extract<55:48>(v5547)
  t358 = extract<47:40>(v5547)
  t359 = extract<39:32>(v5547)
  t360 = extract<31:24>(v5547)
  t361 = extract<23:16>(v5547)
  t362 = extract<15:8>(v5547)
  t363 = extract<63:56>(v5582)
  t364 = extract<55:48>(v5582)
  t365 = extract<47:40>(v5582)
  t366 = extract<39:32>(v5582)
  t367 = extract<31:24>(v5582)
  t368 = extract<23:16>(v5582)
  t369 = extract<15:8>(v5582)
  t370 = extract<63:56>(v5647)
  t371 = extract<55:48>(v5647)
  t372 = extract<47:40>(v5647)
  t373 = extract<39:32>(v5647)
  t374 = extract<31:24>(v5647)
  t375 = extract<23:16>(v5647)
  t376 = extract<15:8>(v5647)
  t377 = extract<63:56>(v5772)
  t378 = extract<55:48>(v5772)
  t379 = extract<47:40>(v5772)
  t380 = extract<39:32>(v5772)
  t381 = extract<31:24>(v5772)
  t382 = extract<23:16>(v5772)
  t383 = extract<15:8>(v5772)
  t384 = extract<63:56>(v5780)
  t385 = extract<55:48>(v5780)
  t386 = extract<47:40>(v5780)
  t387 = extract<39:32>(v5780)
  t388 = extract<31:24>(v5780)
  t389 = extract<23:16>(v5780)
  t390 = extract<15:8>(v5780)
  t391 = extract<63:56>(v5812)
  t392 = extract<55:48>(v5812)
  t393 = extract<47:40>(v5812)
  t394 = extract<39:32>(v5812)
  t395 = extract<31:24>(v5812)
  t396 = extract<23:16>(v5812)
  t397 = extract<15:8>(v5812)
  t398 = extract<63:56>(v5810)
  t399 = extract<55:48>(v5810)
  t400 = extract<47:40>(v5810)
  t401 = extract<39:32>(v5810)
  t402 = extract<31:24>(v5810)
  t403 = extract<23:16>(v5810)
  t404 = extract<15:8>(v5810)
  t405 = extract<7:0>(v5958)
  t406 = (0x2 * extract<7:0>(v5958))
  t407 = (0x3 * extract<7:0>(v5958))
  t408 = (0x4 * extract<7:0>(v5958))
  t409 = (0x5 * extract<7:0>(v5958))
  t410 = (0x6 * extract<7:0>(v5958))
  t411 = (0x7 * extract<7:0>(v5958))
  t412 = (0x8 * extract<7:0>(v5958))
  t413 = (0x9 * extract<7:0>(v5958))
  t414 = (0xa * extract<7:0>(v5958))
  t415 = (0xb * extract<7:0>(v5958))
  t416 = (0xc * extract<7:0>(v5958))
  t417 = (0xd * extract<7:0>(v5958))
  t418 = (0xe * extract<7:0>(v5958))
  t419 = (0xf * extract<7:0>(v5958))
  t420 = (0x10 * extract<7:0>(v5958))
  t421 = (0x11 * extract<7:0>(v5958))
  t422 = (0x12 * extract<7:0>(v5958))
  t423 = (0x13 * extract<7:0>(v5958))
  t424 = (0x14 * extract<7:0>(v5958))
  t425 = (0x15 * extract<7:0>(v5958))
  t426 = (0x16 * extract<7:0>(v5958))
  t427 = (0x17 * extract<7:0>(v5958))
  t428 = (0x18 * extract<7:0>(v5958))
  t429 = (0x19 * extract<7:0>(v5958))
  t430 = (0x1a * extract<7:0>(v5958))
  t431 = (0x1b * extract<7:0>(v5958))
  t432 = (0x1c * extract<7:0>(v5958))
  t433 = (0x1d * extract<7:0>(v5958))
  t434 = (0x1e * extract<7:0>(v5958))
  t435 = (0x1f * extract<7:0>(v5958))
  t436 = (0x20 * extract<7:0>(v5958))
  t437 = (0x21 * extract<7:0>(v5958))
  t438 = (0x22 * extract<7:0>(v5958))
  t439 = (0x23 * extract<7:0>(v5958))
  t440 = (0x24 * extract<7:0>(v5958))
  t441 = (0x25 * extract<7:0>(v5958))
  t442 = (0x26 * extract<7:0>(v5958))
  t443 = (0x27 * extract<7:0>(v5958))
  t444 = (0x28 * extract<7:0>(v5958))
  t445 = (0x29 * extract<7:0>(v5958))
  t446 = (0x2a * extract<7:0>(v5958))
  t447 = (0x2b * extract<7:0>(v5958))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411530bd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e7fbcf: mov rbp, rsp
    rbp = v2770;

    // 0x140e7fbd9: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x140e7fbe1: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x140e7fbe9: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x140e7fc2b: mov rcx, r15
    rcx = v2792;

    // 0x140e7fc41: mov rbx, rax
    rbx = v2873;

    // 0x140e7fc4e: mov r8, rdi
    r8 = v2794;

    // 0x140e7fc51: mov r11, rdi
    r11 = v2794;

    // 0x140e7fc54: xor r8, rsi
    r8 = v2883;

    // 0x140e7fc5b: mov rcx, r8
    rcx = v2896;

    // 0x140e7fc62: mov r13, r8
    r13 = v2896;

    // 0x140e7fc79: xor rdi, r9
    rdi = v2932;

    // 0x140e7fc80: mov rcx, rdi
    rcx = v2941;

    // 0x140e7fc87: mov r8, rdi
    r8 = v2941;

    // 0x140e7fc95: mov r10, r11
    r10 = v2887;

    // 0x140e7fcac: xor r10, rsi
    r10 = v2994;

    // 0x140e7fcb3: mov rcx, r10
    rcx = v3003;

    // 0x140e7fcba: mov rdi, r10
    rdi = v3003;

    // 0x140e7fcd4: mov r8, r11
    r8 = v2887;

    // 0x140e7fcd7: imul rbx, r14
    rbx = v2881;

    // 0x140e7fd06: xor r8, rdi
    r8 = v3101;

    // 0x140e7fd0d: mov rcx, r8
    rcx = v3110;

    // 0x140e7fd14: mov r9, r8
    r9 = v3110;

    // 0x140e7fd35: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x140e7fd4b: mov rbx, rcx
    rbx = v3184;

    // 0x140e7fd5f: mov rsi, rdi
    rsi = v3167;

    // 0x140e7fdc7: mov r10, r14
    r10 = v2840;

    // 0x140e7fdca: imul rsi, r14
    rsi = v3309;

    // 0x140e7fdd8: mov r8, r11
    r8 = v2887;

    // 0x140e7fddf: mov r15, r11
    r15 = v2887;

    // 0x140e7fdf8: mov rcx, r9
    rcx = v3388;

    // 0x140e7fe06: mov rsi, r14
    rsi = v3401;

    // 0x140e7fe18: add rsi, rdx
    rsi = v3414;

    // 0x140e7fe1b: mov r11, rsi
    r11 = v3429;

    // 0x140e7fe1e: add rsi, rcx
    rsi = v3394;

    // 0x140e7fe21: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2673;

    // 0x140e7fe25: mov rcx, qword ptr [rdi + 0x150]
    rcx = v2403;

    // 0x140e7fe46: sub rdx, rcx
    rdx = t1;

    // 0x140e7fe4d: mov rcx, qword ptr [rdi + 8]
    rcx = v2048;

    // 0x140e7fe51: add rcx, rdx
    rcx = t2;

    // 0x140e7fe5f: imul r12, r10
    r12 = v3235;

    // 0x140e7fe67: imul rax, r10
    rax = v3262;

    // 0x140e7fe96: mov rax, rdi
    rax = v3447;

    // 0x140e7fec8: mov r15, qword ptr [rbp - 0x50]
    r15 = v2887;

    // 0x140e7fecc: mov r8, r15
    r8 = v3706;

    // 0x140e7fee4: mov r14, rdx
    r14 = v3573;

    // 0x140e7ff96: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2796;

    // 0x140e7ffa4: mov r9, rsi
    r9 = v4031;

    // 0x140e7ffbb: mov rdx, r15
    rdx = v3706;

    // 0x140e7ffc8: xor rdx, rsi
    rdx = v4090;

    // 0x140e7ffcf: mov rcx, rdx
    rcx = v4099;

    // 0x140e7ffd6: mov rdi, rdx
    rdi = v4099;

    // 0x140e7ffea: mov r10, rdi
    r10 = v4139;

    // 0x140e7fff4: mov r15, rax
    r15 = v3631;

    // 0x140e7fff7: mov r11, qword ptr [rax + 0x50]
    r11 = v2054;

    // 0x140e80005: mov rsi, r11
    rsi = v4161;

    // 0x140e80008: xor rsi, rdx
    rsi = t3;

    // 0x140e8000b: imul rsi, rdx
    rsi = t4;

    // 0x140e8000f: mov rcx, rsi
    rcx = v4174;

    // 0x140e80012: shr rcx, 0x3c
    rcx = t5;

    // 0x140e80016: mov rax, rsi
    rax = v4174;

    // 0x140e80019: shr rax, 0x20
    rax = t6;

    // 0x140e8001d: shr rax, cl
    rax = t7;

    // 0x140e80020: xor rax, rsi
    rax = t8;

    // 0x140e8002d: mov r8, r11
    r8 = v4161;

    // 0x140e80030: xor r8, rdi
    r8 = t9;

    // 0x140e80033: imul r8, rdi
    r8 = t10;

    // 0x140e80037: mov rcx, r8
    rcx = v4221;

    // 0x140e8003a: shr rcx, 0x3c
    rcx = t11;

    // 0x140e8003e: mov rsi, r8
    rsi = v4221;

    // 0x140e80041: shr rsi, 0x20
    rsi = t12;

    // 0x140e80045: shr rsi, cl
    rsi = t13;

    // 0x140e80048: imul rax, rdx
    rax = t14;

    // 0x140e8004c: xor rsi, r8
    rsi = t15;

    // 0x140e8004f: imul rsi, rdi
    rsi = t16;

    // 0x140e80053: xor rsi, rax
    rsi = t17;

    // 0x140e80060: mov rdi, r11
    rdi = v4161;

    // 0x140e80063: xor rdi, rdx
    rdi = t18;

    // 0x140e80066: imul rdi, rdx
    rdi = t19;

    // 0x140e8006a: mov rcx, rdi
    rcx = v4283;

    // 0x140e8006d: shr rcx, 0x3c
    rcx = t20;

    // 0x140e80071: mov r8, rdi
    r8 = v4283;

    // 0x140e80074: shr r8, 0x20
    r8 = t21;

    // 0x140e80078: shr r8, cl
    r8 = t22;

    // 0x140e80085: xor rcx, rsi
    rcx = t23;

    // 0x140e80088: xor r8, rdi
    r8 = t24;

    // 0x140e8008b: imul r8, rdx
    r8 = t25;

    // 0x140e8008f: xor r8, rax
    r8 = t26;

    // 0x140e8009c: xor rdx, r8
    rdx = t27;

    // 0x140e8009f: or rdx, rcx
    rdx = t28;

    // 0x140e800ac: mov rdi, r11
    rdi = v4161;

    // 0x140e800af: xor rdi, rsi
    rdi = t29;

    // 0x140e800b2: imul rdi, rsi
    rdi = t30;

    // 0x140e800b6: mov rcx, rdi
    rcx = v4366;

    // 0x140e800b9: shr rcx, 0x3c
    rcx = t31;

    // 0x140e800bd: mov r8, rdi
    r8 = v4366;

    // 0x140e800c0: shr r8, 0x20
    r8 = t32;

    // 0x140e800c4: shr r8, cl
    r8 = t33;

    // 0x140e800c7: xor r8, rdi
    r8 = t34;

    // 0x140e800ca: imul r8, rsi
    r8 = t35;

    // 0x140e800ce: xor r8, rax
    r8 = t36;

    // 0x140e800db: xor rcx, r8
    rcx = t37;

    // 0x140e800de: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3325;

    // 0x140e800e5: imul r14, rsi
    r14 = v4080;

    // 0x140e80102: mov r9, rbx
    r9 = v4040;

    // 0x140e8010b: mov rbx, rsi
    rbx = v4422;

    // 0x140e80118: sub rdi, r8
    rdi = v4474;

    // 0x140e8011b: imul rdi, r10
    rdi = v4476;

    // 0x140e8011f: mov r14, r10
    r14 = v4465;

    // 0x140e80129: or rcx, rdx
    rcx = t38;

    // 0x140e8012c: mov rcx, r15
    rcx = v4159;

    // 0x140e8012f: mov r10, qword ptr [r15]
    r10 = v2710;

    // 0x140e80139: mov r13, qword ptr [r15 + 0x30]
    r13 = v2050;

    // 0x140e8013d: mov rdx, qword ptr [r15 + 0x88]
    rdx = v2058;

    // 0x140e80148: mov rdx, qword ptr [r15 + 0xe8]
    rdx = v2051;

    // 0x140e80156: mov rdx, qword ptr [r15 + 0x120]
    rdx = v2057;

    // 0x140e80164: mov r15, qword ptr [r15 + 0x158]
    r15 = v2059;

    // 0x140e8016b: mov rdx, qword ptr [rcx + 0x170]
    rdx = v2049;

    // 0x140e8017d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3050;

    // 0x140e8018c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3534;

    // 0x140e80194: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3549;

    // 0x140e801a5: sete cl
    rcx = t39;

    // 0x140e801a8: and ecx, ebx
    rcx = t40;

    // 0x140e801aa: mov rbx, rcx
    rbx = v4620;

    // 0x140e801b7: xor r11, rdx
    r11 = t41;

    // 0x140e801ba: imul r11, rdx
    r11 = t42;

    // 0x140e801be: mov rcx, r11
    rcx = v4638;

    // 0x140e801c1: shr rcx, 0x3c
    rcx = t43;

    // 0x140e801c5: mov r12, r11
    r12 = v4638;

    // 0x140e801c8: shr r12, 0x20
    r12 = t44;

    // 0x140e801cc: shr r12, cl
    r12 = t45;

    // 0x140e801cf: xor r12, r11
    r12 = t46;

    // 0x140e801d2: imul r12, rdx
    r12 = t47;

    // 0x140e801d6: xor r12, rax
    r12 = t48;

    // 0x140e801dd: mov rax, r12
    rax = v4678;

    // 0x140e801e0: sub rax, r8
    rax = v4696;

    // 0x140e801e3: sub rax, rdi
    rax = t49;

    // 0x140e801f0: add rcx, rax
    rcx = t50;

    // 0x140e801f3: add r8, r10
    r8 = v4510;

    // 0x140e801f9: imul rcx, rbx
    rcx = t51;

    // 0x140e801fd: add r8, rcx
    r8 = t52;

    // 0x140e80200: mov rcx, r9
    rcx = v4461;

    // 0x140e8020b: mov rdx, rsi
    rdx = v4598;

    // 0x140e80220: add rdx, qword ptr [rbp - 0x20]
    rdx = v3483;

    // 0x140e80224: add rcx, qword ptr [rbp - 0x60]
    rcx = v3449;

    // 0x140e80228: imul rdx, r14
    rdx = v4786;

    // 0x140e8022c: add rcx, rdx
    rcx = t53;

    // 0x140e8022f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3504;

    // 0x140e80233: sub rdi, rdx
    rdi = t54;

    // 0x140e8023a: imul rdi, rbx
    rdi = t55;

    // 0x140e8023e: add rdi, rcx
    rdi = t56;

    // 0x140e8024a: sub r13, r15
    r13 = t57;

    // 0x140e80253: or rax, rbx
    rax = v4627;

    // 0x140e8025a: imul r13, rax
    r13 = t58;

    // 0x140e8025e: add r13, r15
    r13 = t59;

    // 0x140e80267: mov rdx, qword ptr [rbp - 8]
    rdx = v4525;

    // 0x140e8026b: or eax, edx
    rax = t60;

    // 0x140e8026d: lea r13d, [rsi + rdx]
    r13 = t61;

    // 0x140e80271: mov ecx, r13d
    rcx = t61;

    // 0x140e8027d: mov eax, edx
    rax = t62;

    // 0x140e8027f: mov r9, rdx
    r9 = v4927;

    // 0x140e80282: and eax, r11d
    rax = t63;

    // 0x140e80285: and ecx, r11d
    rcx = t64;

    // 0x140e8028b: mov rdx, rsi
    rdx = v4598;

    // 0x140e80292: mov rdi, r9
    rdi = v4955;

    // 0x140e80295: mov rbx, r9
    rbx = v4955;

    // 0x140e80298: shr rdi, 0x1e
    rdi = t65;

    // 0x140e8029c: mov r10d, edi
    r10 = t66;

    // 0x140e8029f: and r10d, r11d
    r10 = t67;

    // 0x140e802a2: lea r9d, [rdx + rdi]
    r9 = t68;

    // 0x140e802a6: or edi, edx
    rdi = t69;

    // 0x140e802b6: seta al
    rax = t70;

    // 0x140e802b9: add r9d, r15d
    r9 = t68;

    // 0x140e802bc: mov ecx, r9d
    rcx = t68;

    // 0x140e802bf: and ecx, r11d
    rcx = t71;

    // 0x140e802c5: sub r9d, eax
    r9 = t72;

    // 0x140e802c8: and r11d, r9d
    r11 = t73;

    // 0x140e802cb: shl r9, 0x1e
    r9 = t74;

    // 0x140e802cf: or r13, r9
    r13 = v5099;

    // 0x140e802d2: mov r9, rbx
    r9 = v4991;

    // 0x140e802d5: shr r9, 0x3c
    r9 = t75;

    // 0x140e802df: or bl, r9b
    rbx = t76;

    // 0x140e802f3: mov r14, qword ptr [rbp - 0xd0]
    r14 = v3331;

    // 0x140e802fa: mov r10, qword ptr [rbp - 0x78]
    r10 = v4428;

    // 0x140e80322: lea rdx, [r11 + r8 + 0x16c7c]
    rdx = t77;

    // 0x140e8032a: mov r12, qword ptr [rbp - 0x48]
    r12 = v2673;

    // 0x140e80332: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4839;

    // 0x140e8033b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4906;

    // 0x140e80344: seta cl
    rcx = t78;

    // 0x140e80347: add edi, eax
    rdi = t79;

    // 0x140e80349: neg edi
    rdi = t80;

    // 0x140e80351: sete dil
    rdi = t81;

    // 0x140e80355: add sil, r9b
    rsi = t76;

    // 0x140e80358: add sil, r15b
    rsi = t76;

    // 0x140e8035b: and al, dil
    rax = t82;

    // 0x140e8035e: or al, cl
    rax = t83;

    // 0x140e80360: add al, bl
    rax = t84;

    // 0x140e80362: sub sil, al
    rsi = t85;

    // 0x140e8036f: and rax, r13
    rax = t86;

    // 0x140e80372: movzx ecx, sil
    rcx = t87;

    // 0x140e80376: shl rcx, 0x3c
    rcx = t88;

    // 0x140e8037a: or rax, rcx
    rax = t89;

    // 0x140e8037d: mov rcx, qword ptr [rbp - 8]
    rcx = v4525;

    // 0x140e80381: sub rcx, rax
    rcx = t90;

    // 0x140e80384: mov r14, qword ptr [rbp - 0x38]
    r14 = v4884;

    // 0x140e80388: imul rcx, r14
    rcx = t91;

    // 0x140e8038c: add rcx, rax
    rcx = t92;

    // 0x140e80397: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4538;

    // 0x140e8039e: sub rcx, rax
    rcx = t93;

    // 0x140e803a1: imul rcx, r14
    rcx = t94;

    // 0x140e803a5: add rcx, rax
    rcx = t95;

    // 0x140e803ba: mov r8, qword ptr [rbp - 0x58]
    r8 = v3184;

    // 0x140e803cc: add rsi, rax
    rsi = v5427;

    // 0x140e803cf: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4465;

    // 0x140e803d6: imul rsi, rcx
    rsi = v5429;

    // 0x140e803da: or rcx, r8
    rcx = v5437;

    // 0x140e803dd: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4627;

    // 0x140e803e1: or rcx, rbx
    rcx = t96;

    // 0x140e803e4: mov r9, qword ptr [rbp - 0x50]
    r9 = v2887;

    // 0x140e803e8: mov rdi, r9
    rdi = v5459;

    // 0x140e803eb: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4031;

    // 0x140e803f5: imul rdi, rcx
    rdi = t97;

    // 0x140e803f9: add rdi, r10
    rdi = t98;

    // 0x140e80407: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4551;

    // 0x140e8040e: sub rdi, rcx
    rdi = v5498;

    // 0x140e80411: imul rdi, r14
    rdi = t99;

    // 0x140e80415: add rdi, rcx
    rdi = v5508;

    // 0x140e80420: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3449;

    // 0x140e80424: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4583;

    // 0x140e8042b: sub rcx, rdi
    rcx = v5531;

    // 0x140e8042e: imul rcx, r14
    rcx = t100;

    // 0x140e80432: add rcx, rdi
    rcx = v5543;

    // 0x140e8043d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4566;

    // 0x140e80444: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4602;

    // 0x140e80448: sub rcx, rdi
    rcx = v5566;

    // 0x140e8044b: imul rcx, r14
    rcx = t101;

    // 0x140e8044f: add rcx, rdi
    rcx = v5578;

    // 0x140e8045a: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4139;

    // 0x140e80461: mov r9, qword ptr [rbp - 0x18]
    r9 = v4678;

    // 0x140e80465: sub r9, rdi
    r9 = t102;

    // 0x140e80472: add rcx, r9
    rcx = t103;

    // 0x140e8047c: mov r9, rdi
    r9 = v5623;

    // 0x140e8048c: imul rcx, rbx
    rcx = t104;

    // 0x140e80490: add rdi, rcx
    rdi = t105;

    // 0x140e804af: imul rax, rbx
    rax = t106;

    // 0x140e804b3: add rcx, qword ptr [rbp - 0x68]
    rcx = v3167;

    // 0x140e804ba: add rcx, rax
    rcx = t107;

    // 0x140e804c7: add rax, rcx
    rax = t108;

    // 0x140e804ca: add rax, rdx
    rax = t109;

    // 0x140e804d4: pop rbp
    rbp = v2057;

    // 0x140483c53: mov rsp, r12
    rsp = v5210;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5223;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5236;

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
    rsi = v5367;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v5400;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5477;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v5512;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v5547;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5582;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v5766;

    // 0x14014ff7b: mov rax, rcx
    rax = v5760;

    // 0x14014ff88: mov r10, rsi
    r10 = v5894;

    // 0x14014ff8b: imul r10, r8
    r10 = t110;

    // 0x14014ff8f: mov rbx, r10
    rbx = v5902;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t111;

    // 0x14014ff96: mov rcx, r10
    rcx = v5902;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t112;

    // 0x14014ff9d: shr rbx, cl
    rbx = t113;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v5816;

    // 0x14014ffa3: xor rbx, r10
    rbx = t114;

    // 0x14014ffa6: imul rbx, r8
    rbx = t115;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t116;

    // 0x14014ffad: shl rax, 0x30
    rax = t117;

    // 0x14014ffb1: or rax, r9
    rax = t118;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t119;

    // 0x14014ffc9: neg rcx
    rcx = t120;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t121;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t122;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t123;

    // 0x14014fff8: imul rdx, rbx
    rdx = t124;

    // 0x140150003: sub r9, rdx
    r9 = t125;

    // 0x140150006: mov rdx, rax
    rdx = v5958;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t126;
    *(uint8_t*)0x7fff001fee4e = t127;
    *(uint8_t*)0x7fff001fee4d = t128;
    *(uint8_t*)0x7fff001fee4c = t129;
    *(uint8_t*)0x7fff001fee4b = t130;
    *(uint8_t*)0x7fff001fee4a = t131;
    *(uint8_t*)0x7fff001fee49 = t132;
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
    *(uint8_t*)0x7fff001fee77 = t133;
    *(uint8_t*)0x7fff001fee76 = t134;
    *(uint8_t*)0x7fff001fee75 = t135;
    *(uint8_t*)0x7fff001fee74 = t136;
    *(uint8_t*)0x7fff001fee73 = t137;
    *(uint8_t*)0x7fff001fee72 = t138;
    *(uint8_t*)0x7fff001fee71 = t139;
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
    *(uint8_t*)0x7fff001fee97 = t140;
    *(uint8_t*)0x7fff001fee96 = t141;
    *(uint8_t*)0x7fff001fee95 = t142;
    *(uint8_t*)0x7fff001fee94 = t143;
    *(uint8_t*)0x7fff001fee93 = t144;
    *(uint8_t*)0x7fff001fee92 = t145;
    *(uint8_t*)0x7fff001fee91 = t146;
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
    *(uint8_t*)0x7fff001feecf = t147;
    *(uint8_t*)0x7fff001feece = t148;
    *(uint8_t*)0x7fff001feecd = t149;
    *(uint8_t*)0x7fff001feecc = t150;
    *(uint8_t*)0x7fff001feecb = t151;
    *(uint8_t*)0x7fff001feeca = t152;
    *(uint8_t*)0x7fff001feec9 = t153;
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
    *(uint8_t*)0x7fff001fee27 = t154;
    *(uint8_t*)0x7fff001fee26 = t155;
    *(uint8_t*)0x7fff001fee25 = t156;
    *(uint8_t*)0x7fff001fee24 = t157;
    *(uint8_t*)0x7fff001fee23 = t158;
    *(uint8_t*)0x7fff001fee22 = t159;
    *(uint8_t*)0x7fff001fee21 = t160;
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
    *(uint8_t*)0x7fff001fef2f = t161;
    *(uint8_t*)0x7fff001fef2e = t162;
    *(uint8_t*)0x7fff001fef2d = t163;
    *(uint8_t*)0x7fff001fef2c = t164;
    *(uint8_t*)0x7fff001fef2b = t165;
    *(uint8_t*)0x7fff001fef2a = t166;
    *(uint8_t*)0x7fff001fef29 = t167;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t168;
    *(uint8_t*)0x7fff001fef3e = t169;
    *(uint8_t*)0x7fff001fef3d = t170;
    *(uint8_t*)0x7fff001fef3c = t171;
    *(uint8_t*)0x7fff001fef3b = t172;
    *(uint8_t*)0x7fff001fef3a = t173;
    *(uint8_t*)0x7fff001fef39 = t174;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t175;
    *(uint8_t*)0x7fff001fef46 = t176;
    *(uint8_t*)0x7fff001fef45 = t177;
    *(uint8_t*)0x7fff001fef44 = t178;
    *(uint8_t*)0x7fff001fef43 = t179;
    *(uint8_t*)0x7fff001fef42 = t180;
    *(uint8_t*)0x7fff001fef41 = t181;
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
    *(uint8_t*)0x7fff001fef67 = t182;
    *(uint8_t*)0x7fff001fef66 = t183;
    *(uint8_t*)0x7fff001fef65 = t184;
    *(uint8_t*)0x7fff001fef64 = t185;
    *(uint8_t*)0x7fff001fef63 = t186;
    *(uint8_t*)0x7fff001fef62 = t187;
    *(uint8_t*)0x7fff001fef61 = t188;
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
    *(uint8_t*)0x7fff001fef97 = t189;
    *(uint8_t*)0x7fff001fef96 = t190;
    *(uint8_t*)0x7fff001fef95 = t191;
    *(uint8_t*)0x7fff001fef94 = t192;
    *(uint8_t*)0x7fff001fef93 = t193;
    *(uint8_t*)0x7fff001fef92 = t194;
    *(uint8_t*)0x7fff001fef91 = t195;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t196;
    *(uint8_t*)0x7fff001fef9e = t197;
    *(uint8_t*)0x7fff001fef9d = t198;
    *(uint8_t*)0x7fff001fef9c = t199;
    *(uint8_t*)0x7fff001fef9b = t200;
    *(uint8_t*)0x7fff001fef9a = t201;
    *(uint8_t*)0x7fff001fef99 = t202;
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
    *(uint8_t*)0x7fff001fefb7 = t203;
    *(uint8_t*)0x7fff001fefb6 = t204;
    *(uint8_t*)0x7fff001fefb5 = t205;
    *(uint8_t*)0x7fff001fefb4 = t206;
    *(uint8_t*)0x7fff001fefb3 = t207;
    *(uint8_t*)0x7fff001fefb2 = t208;
    *(uint8_t*)0x7fff001fefb1 = t209;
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

    // 0x14043c365: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1411530ce: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1411530df: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e7fbce: push rbp
    *(uint8_t*)0x7fff001fee37 = t182;
    *(uint8_t*)0x7fff001fee36 = t183;
    *(uint8_t*)0x7fff001fee35 = t184;
    *(uint8_t*)0x7fff001fee34 = t185;
    *(uint8_t*)0x7fff001fee33 = t186;
    *(uint8_t*)0x7fff001fee32 = t187;
    *(uint8_t*)0x7fff001fee31 = t188;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e7fbf1: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x140e7fbff: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x927eb431096eacad;

    // 0x140e7fc13: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x927eb431096eacae;

    // 0x140e7fcdb: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v3050;

    // 0x140e7fd32: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xbaad0a186b0ed352;

    // 0x140e7fd3d: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v3167;

    // 0x140e7fd4e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3184;

    // 0x140e7fda0: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0xcb;
    *(uint8_t*)0x7fff001fedb6 = 0xa9;
    *(uint8_t*)0x7fff001fedb5 = 0xd2;
    *(uint8_t*)0x7fff001fedb4 = 0x49;
    *(uint8_t*)0x7fff001fedb3 = 0x89;
    *(uint8_t*)0x7fff001fedb2 = 0xd4;
    *(uint8_t*)0x7fff001fedb1 = 0x67;
    *(uint64_t*)0x7fff001fedb0 = v2796;

    // 0x140e7fdd1: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x84;
    *(uint8_t*)0x7fff001fed66 = 0xa3;
    *(uint8_t*)0x7fff001fed65 = 0xef;
    *(uint8_t*)0x7fff001fed64 = 0x8a;
    *(uint8_t*)0x7fff001fed63 = 0x18;
    *(uint8_t*)0x7fff001fed62 = 0x3f;
    *(uint8_t*)0x7fff001fed61 = 0x2a;
    *(uint64_t*)0x7fff001fed60 = v3331;

    // 0x140e7fddb: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2887;

    // 0x140e7fe14: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3414;

    // 0x140e7fe2c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t210;
    *(uint8_t*)0x7fff001fedd6 = t211;
    *(uint8_t*)0x7fff001fedd5 = t212;
    *(uint8_t*)0x7fff001fedd4 = t213;
    *(uint8_t*)0x7fff001fedd3 = t214;
    *(uint8_t*)0x7fff001fedd2 = t215;
    *(uint8_t*)0x7fff001fedd1 = t216;
    *(uint64_t*)0x7fff001fedd0 = v3449;

    // 0x140e7fe34: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3462;

    // 0x140e7fe49: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t217;
    *(uint8_t*)0x7fff001fee16 = t218;
    *(uint8_t*)0x7fff001fee15 = t219;
    *(uint8_t*)0x7fff001fee14 = t220;
    *(uint8_t*)0x7fff001fee13 = t221;
    *(uint8_t*)0x7fff001fee12 = t222;
    *(uint8_t*)0x7fff001fee11 = t223;
    *(uint64_t*)0x7fff001fee10 = v3483;

    // 0x140e7fe54: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t224;
    *(uint8_t*)0x7fff001fedf6 = t225;
    *(uint8_t*)0x7fff001fedf5 = t226;
    *(uint8_t*)0x7fff001fedf4 = t227;
    *(uint8_t*)0x7fff001fedf3 = t228;
    *(uint8_t*)0x7fff001fedf2 = t229;
    *(uint8_t*)0x7fff001fedf1 = t230;
    *(uint64_t*)0x7fff001fedf0 = v3504;

    // 0x140e7fe58: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3325;

    // 0x140e7fe63: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v3534;

    // 0x140e7fe6b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3549;

    // 0x140e7feaa: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e7feee: cmp qword ptr [rbp - 8], r11
    *(bytes<0>*)<sym> = v3414;

    // 0x140e7fef6: cmp rdx, r11
    *(bytes<0>*)<sym> = v3573;

    // 0x140e7ff20: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x3e6c66c;

    // 0x140e7ff52: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e7ff5e: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e7ff6a: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x364e532;

    // 0x140e7ffa7: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x55;
    *(uint8_t*)0x7fff001fed76 = 0x36;
    *(uint8_t*)0x7fff001fed75 = 0x4e;
    *(uint8_t*)0x7fff001fed74 = 0x53;
    *(uint8_t*)0x7fff001fed73 = 0x23;
    *(uint8_t*)0x7fff001fed72 = 0xe6;
    *(uint8_t*)0x7fff001fed71 = 0xc6;
    *(uint64_t*)0x7fff001fed70 = v4031;

    // 0x140e7ffed: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x52;
    *(uint8_t*)0x7fff001fed6e = 0xf8;
    *(uint8_t*)0x7fff001fed6d = 0x2f;
    *(uint8_t*)0x7fff001fed6c = 0x46;
    *(uint8_t*)0x7fff001fed6b = 0xc6;
    *(uint8_t*)0x7fff001fed6a = 0x13;
    *(uint8_t*)0x7fff001fed69 = 0xe7;
    *(uint64_t*)0x7fff001fed68 = v4139;

    // 0x140e800ec: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x14;
    *(uint8_t*)0x7fff001fedb9 = 0xff;
    *(uint64_t*)0x7fff001fedb8 = v4428;

    // 0x140e80122: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4465;

    // 0x140e80132: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x1;
    *(uint8_t*)0x7fff001fed9e = 0x3e;
    *(uint8_t*)0x7fff001fed9d = 0x49;
    *(uint8_t*)0x7fff001fed9c = 0xf5;
    *(uint8_t*)0x7fff001fed9b = 0xd7;
    *(uint8_t*)0x7fff001fed9a = 0x6;
    *(uint8_t*)0x7fff001fed99 = 0x24;
    *(uint64_t*)0x7fff001fed98 = v4510;

    // 0x140e80144: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t231;
    *(uint8_t*)0x7fff001fee2e = t232;
    *(uint8_t*)0x7fff001fee2d = t233;
    *(uint8_t*)0x7fff001fee2c = t234;
    *(uint8_t*)0x7fff001fee2b = t235;
    *(uint8_t*)0x7fff001fee2a = t236;
    *(uint8_t*)0x7fff001fee29 = t237;
    *(uint64_t*)0x7fff001fee28 = v4525;

    // 0x140e8014f: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t238;
    *(uint8_t*)0x7fff001feda6 = t239;
    *(uint8_t*)0x7fff001feda5 = t240;
    *(uint8_t*)0x7fff001feda4 = t241;
    *(uint8_t*)0x7fff001feda3 = t242;
    *(uint8_t*)0x7fff001feda2 = t243;
    *(uint8_t*)0x7fff001feda1 = t244;
    *(uint64_t*)0x7fff001feda0 = v4538;

    // 0x140e8015d: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t245;
    *(uint8_t*)0x7fff001fed86 = t246;
    *(uint8_t*)0x7fff001fed85 = t247;
    *(uint8_t*)0x7fff001fed84 = t248;
    *(uint8_t*)0x7fff001fed83 = t249;
    *(uint8_t*)0x7fff001fed82 = t250;
    *(uint8_t*)0x7fff001fed81 = t251;
    *(uint64_t*)0x7fff001fed80 = v4551;

    // 0x140e80172: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t252;
    *(uint8_t*)0x7fff001fed7e = t253;
    *(uint8_t*)0x7fff001fed7d = t254;
    *(uint8_t*)0x7fff001fed7c = t255;
    *(uint8_t*)0x7fff001fed7b = t256;
    *(uint8_t*)0x7fff001fed7a = t257;
    *(uint8_t*)0x7fff001fed79 = t258;
    *(uint64_t*)0x7fff001fed78 = v4566;

    // 0x140e80185: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4583;

    // 0x140e8019c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4602;

    // 0x140e801a8: and ecx, ebx
    *(bytes<0>*)<sym> = t259;

    // 0x140e801d9: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t260;
    *(uint8_t*)0x7fff001fee1e = t261;
    *(uint8_t*)0x7fff001fee1d = t262;
    *(uint8_t*)0x7fff001fee1c = t263;
    *(uint8_t*)0x7fff001fee1b = t264;
    *(uint8_t*)0x7fff001fee1a = t265;
    *(uint8_t*)0x7fff001fee19 = t266;
    *(uint64_t*)0x7fff001fee18 = v4678;

    // 0x140e80236: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t267;
    *(uint8_t*)0x7fff001fee26 = t268;
    *(uint8_t*)0x7fff001fee25 = t269;
    *(uint8_t*)0x7fff001fee24 = t270;
    *(uint8_t*)0x7fff001fee23 = t271;
    *(uint8_t*)0x7fff001fee22 = t272;
    *(uint8_t*)0x7fff001fee21 = t273;
    *(uint64_t*)0x7fff001fee20 = v4627;

    // 0x140e80241: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t274;
    *(uint8_t*)0x7fff001fedf6 = t275;
    *(uint8_t*)0x7fff001fedf5 = t276;
    *(uint8_t*)0x7fff001fedf4 = t277;
    *(uint8_t*)0x7fff001fedf3 = t278;
    *(uint8_t*)0x7fff001fedf2 = t279;
    *(uint8_t*)0x7fff001fedf1 = t280;
    *(uint64_t*)0x7fff001fedf0 = v4839;

    // 0x140e80256: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t281;
    *(uint8_t*)0x7fff001fedfe = t282;
    *(uint8_t*)0x7fff001fedfd = t283;
    *(uint8_t*)0x7fff001fedfc = t284;
    *(uint8_t*)0x7fff001fedfb = t271;
    *(uint8_t*)0x7fff001fedfa = t272;
    *(uint8_t*)0x7fff001fedf9 = t273;
    *(uint64_t*)0x7fff001fedf8 = v4884;

    // 0x140e80261: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t285;
    *(uint8_t*)0x7fff001fee0e = t286;
    *(uint8_t*)0x7fff001fee0d = t287;
    *(uint8_t*)0x7fff001fee0c = t288;
    *(uint8_t*)0x7fff001fee0b = t289;
    *(uint8_t*)0x7fff001fee0a = t290;
    *(uint8_t*)0x7fff001fee09 = t291;
    *(uint64_t*)0x7fff001fee08 = v4906;

    // 0x140e8026b: or eax, edx
    *(bytes<0>*)<sym> = t292;

    // 0x140e8026d: lea r13d, [rsi + rdx]
    *(bytes<0>*)<sym> = t292;

    // 0x140e8027d: mov eax, edx
    *(bytes<0>*)<sym> = t292;

    // 0x140e80282: and eax, r11d
    *(bytes<0>*)<sym> = t293;

    // 0x140e80285: and ecx, r11d
    *(bytes<0>*)<sym> = t294;

    // 0x140e8029c: mov r10d, edi
    *(bytes<0>*)<sym> = t295;

    // 0x140e8029f: and r10d, r11d
    *(bytes<0>*)<sym> = t296;

    // 0x140e802a2: lea r9d, [rdx + rdi]
    *(bytes<0>*)<sym> = t295;

    // 0x140e802a6: or edi, edx
    *(bytes<0>*)<sym> = t295;

    // 0x140e802ab: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e802b3: cmp r13d, ecx
    *(bytes<0>*)<sym> = t297;

    // 0x140e802bf: and ecx, r11d
    *(bytes<0>*)<sym> = t298;

    // 0x140e802c5: sub r9d, eax
    *(bytes<0>*)<sym> = t299;

    // 0x140e802c8: and r11d, r9d
    *(bytes<0>*)<sym> = t300;

    // 0x140e802e2: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e802fe: mov qword ptr [r12 + r14], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5154;

    // 0x140e80305: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e80315: cmp r11d, ecx
    *(bytes<0>*)<sym> = t301;

    // 0x140e8032e: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t302;
    *(uint8_t*)0x7fff001fee46 = t303;
    *(uint8_t*)0x7fff001fee45 = t304;
    *(uint8_t*)0x7fff001fee44 = t305;
    *(uint8_t*)0x7fff001fee43 = t306;
    *(uint8_t*)0x7fff001fee42 = t307;
    *(uint8_t*)0x7fff001fee41 = t308;
    *(uint64_t*)0x7fff001fee40 = v5208;

    // 0x140e80336: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t309;
    *(uint8_t*)0x7fff001fee4e = t310;
    *(uint8_t*)0x7fff001fee4d = t311;
    *(uint8_t*)0x7fff001fee4c = t312;
    *(uint8_t*)0x7fff001fee4b = t313;
    *(uint8_t*)0x7fff001fee4a = t314;
    *(uint8_t*)0x7fff001fee49 = t315;
    *(uint64_t*)0x7fff001fee48 = v5223;

    // 0x140e8033f: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t316;
    *(uint8_t*)0x7fff001fee76 = t317;
    *(uint8_t*)0x7fff001fee75 = t318;
    *(uint8_t*)0x7fff001fee74 = t319;
    *(uint8_t*)0x7fff001fee73 = t320;
    *(uint8_t*)0x7fff001fee72 = t321;
    *(uint8_t*)0x7fff001fee71 = t322;
    *(uint64_t*)0x7fff001fee70 = v5236;

    // 0x140e80347: add edi, eax
    *(bytes<0>*)<sym> = t323;

    // 0x140e80349: neg edi
    *(bytes<0>*)<sym> = t324;

    // 0x140e8034b: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t325;

    // 0x140e80372: movzx ecx, sil
    *(bytes<0>*)<sym> = t326;
    *(bytes<0>*)<sym> = t327;

    // 0x140e8038f: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t328;
    *(uint8_t*)0x7fff001feece = t329;
    *(uint8_t*)0x7fff001feecd = t330;
    *(uint8_t*)0x7fff001feecc = t331;
    *(uint8_t*)0x7fff001feecb = t332;
    *(uint8_t*)0x7fff001feeca = t333;
    *(uint8_t*)0x7fff001feec9 = t334;
    *(uint64_t*)0x7fff001feec8 = v5367;

    // 0x140e803a8: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t335;
    *(uint8_t*)0x7fff001fef2e = t336;
    *(uint8_t*)0x7fff001fef2d = t337;
    *(uint8_t*)0x7fff001fef2c = t338;
    *(uint8_t*)0x7fff001fef2b = t339;
    *(uint8_t*)0x7fff001fef2a = t340;
    *(uint8_t*)0x7fff001fef29 = t341;
    *(uint64_t*)0x7fff001fef28 = v5400;

    // 0x140e803fc: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t342;
    *(uint8_t*)0x7fff001fef36 = t343;
    *(uint8_t*)0x7fff001fef35 = t344;
    *(uint8_t*)0x7fff001fef34 = t345;
    *(uint8_t*)0x7fff001fef33 = t346;
    *(uint8_t*)0x7fff001fef32 = t347;
    *(uint8_t*)0x7fff001fef31 = t348;
    *(uint64_t*)0x7fff001fef30 = v5477;

    // 0x140e80418: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t349;
    *(uint8_t*)0x7fff001fef66 = t350;
    *(uint8_t*)0x7fff001fef65 = t351;
    *(uint8_t*)0x7fff001fef64 = t352;
    *(uint8_t*)0x7fff001fef63 = t353;
    *(uint8_t*)0x7fff001fef62 = t354;
    *(uint8_t*)0x7fff001fef61 = t355;
    *(uint64_t*)0x7fff001fef60 = v5512;

    // 0x140e80435: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t356;
    *(uint8_t*)0x7fff001fef96 = t357;
    *(uint8_t*)0x7fff001fef95 = t358;
    *(uint8_t*)0x7fff001fef94 = t359;
    *(uint8_t*)0x7fff001fef93 = t360;
    *(uint8_t*)0x7fff001fef92 = t361;
    *(uint8_t*)0x7fff001fef91 = t362;
    *(uint64_t*)0x7fff001fef90 = v5547;

    // 0x140e80452: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t363;
    *(uint8_t*)0x7fff001fefb6 = t364;
    *(uint8_t*)0x7fff001fefb5 = t365;
    *(uint8_t*)0x7fff001fefb4 = t366;
    *(uint8_t*)0x7fff001fefb3 = t367;
    *(uint8_t*)0x7fff001fefb2 = t368;
    *(uint8_t*)0x7fff001fefb1 = t369;
    *(uint64_t*)0x7fff001fefb0 = v5582;

    // 0x140e80493: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t370;
    *(uint8_t*)0x7fff001fefde = t371;
    *(uint8_t*)0x7fff001fefdd = t372;
    *(uint8_t*)0x7fff001fefdc = t373;
    *(uint8_t*)0x7fff001fefdb = t374;
    *(uint8_t*)0x7fff001fefda = t375;
    *(uint8_t*)0x7fff001fefd9 = t376;
    *(uint64_t*)0x7fff001fefd8 = v5647;

    // 0x140483c56: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x3c;
    *(uint64_t*)0x7fff001fee38 = 0x140483c5b;

    // 0x140483c63: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x3c;
    *(uint64_t*)0x7fff001feff8 = 0x140483c67;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t377;
    *(uint8_t*)0x7fff001feff6 = t378;
    *(uint8_t*)0x7fff001feff5 = t379;
    *(uint8_t*)0x7fff001feff4 = t380;
    *(uint8_t*)0x7fff001feff3 = t381;
    *(uint8_t*)0x7fff001feff2 = t382;
    *(uint8_t*)0x7fff001feff1 = t383;
    *(uint64_t*)0x7fff001feff0 = v5772;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t384;
    *(uint8_t*)0x7fff001fefee = t385;
    *(uint8_t*)0x7fff001fefed = t386;
    *(uint8_t*)0x7fff001fefec = t387;
    *(uint8_t*)0x7fff001fefeb = t388;
    *(uint8_t*)0x7fff001fefea = t389;
    *(uint8_t*)0x7fff001fefe9 = t390;
    *(uint64_t*)0x7fff001fefe8 = v5780;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t391;
    *(uint8_t*)0x7fff001fefe6 = t392;
    *(uint8_t*)0x7fff001fefe5 = t393;
    *(uint8_t*)0x7fff001fefe4 = t394;
    *(uint8_t*)0x7fff001fefe3 = t395;
    *(uint8_t*)0x7fff001fefe2 = t396;
    *(uint8_t*)0x7fff001fefe1 = t397;
    *(uint64_t*)0x7fff001fefe0 = v5812;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t398;
    *(uint8_t*)0x7fff001fefde = t399;
    *(uint8_t*)0x7fff001fefdd = t400;
    *(uint8_t*)0x7fff001fefdc = t401;
    *(uint8_t*)0x7fff001fefdb = t402;
    *(uint8_t*)0x7fff001fefda = t403;
    *(uint8_t*)0x7fff001fefd9 = t404;
    *(uint64_t*)0x7fff001fefd8 = v5810;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;
```
