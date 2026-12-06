# Devirtualized pseudocode — chain driver_14049177c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049177c` |
| seed | `0xd6e75cb2f8d4296` |
| insns_emulated | `3970` |
| expected_insns | `1029` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25c46` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 996 |
| raw mem_writes | 6931 |
| stmts after lifting | 2327 |
| constant-only writes before fold | 1238 |
| constant-only writes after fold  | 1238 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 639 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25c48
```

## CSE common sub-expressions

```
    t1 = (v4269 ^ v4265)
    t2 = (v4271 * v4265)
    t3 = (v4282 >> 0x3c)
    t4 = (v4291 >> 0x20)
    t5 = (v4293 >> (zext<64>(extract<7:0>(v4284)) & 0x3f))
    t6 = (v4300 ^ v4278)
    t7 = (v4316 ^ v4314)
    t8 = (v4318 * v4314)
    t9 = (v4329 >> 0x3c)
   t10 = (v4338 >> 0x20)
   t11 = (v4340 >> (zext<64>(extract<7:0>(v4331)) & 0x3f))
   t12 = (v4307 * v4265)
   t13 = (v4347 ^ v4325)
   t14 = (v4358 * v4314)
   t15 = (v4354 ^ v4365)
   t16 = (v4378 ^ v4376)
   t17 = (v4380 * v4376)
   t18 = (v4391 >> 0x3c)
   t19 = (v4400 >> 0x20)
   t20 = (v4402 >> (zext<64>(extract<7:0>(v4393)) & 0x3f))
   t21 = (v4416 + v4369)
   t22 = (v4409 ^ v4387)
   t23 = (v4426 * v4376)
   t24 = (v4433 ^ v4365)
   t25 = (v4444 ^ v4437)
   t26 = (v4455 ^ v4453)
   t27 = (v4457 * v4453)
   t28 = (v4468 >> 0x3c)
   t29 = (v4477 >> 0x20)
   t30 = (v4479 >> (zext<64>(extract<7:0>(v4470)) & 0x3f))
   t31 = (v4486 ^ v4464)
   t32 = (v4493 * v4453)
   t33 = (v4500 ^ v4365)
   t34 = (v4511 ^ v4504)
   t35 = (v4513 | v4446)
   t36 = concat(0x0, ((v4542 == 1) ? 0x1 : 0x0))
   t37 = (v4267 ^ v4567)
   t38 = (v4569 * v4567)
   t39 = (v4580 >> 0x3c)
   t40 = (v4589 >> 0x20)
   t41 = (v4591 >> (zext<64>(extract<7:0>(v4582)) & 0x3f))
   t42 = (v4598 ^ v4576)
   t43 = (v4631 * v4567)
   t44 = (v4638 ^ v4365)
   t45 = concat(0x0, ((v4657 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4663)
   t47 = (v4664 * v4418)
   t48 = -(v4927)
   t49 = (v4950 - v4675)
   t50 = (v4952 + 0x126)
   t51 = (v5158 ^ v5154)
   t52 = (v5160 * v5154)
   t53 = (v5171 >> 0x3c)
   t54 = (v5180 >> 0x20)
   t55 = (v5182 >> (zext<64>(extract<7:0>(v5173)) & 0x3f))
   t56 = (v5189 ^ v5167)
   t57 = (v5214 * v5154)
   t58 = (v5227 ^ v5225)
   t59 = (v5229 * v5225)
   t60 = (v5240 >> 0x3c)
   t61 = (v5249 >> 0x20)
   t62 = (v5251 >> (zext<64>(extract<7:0>(v5242)) & 0x3f))
   t63 = (v5258 ^ v5236)
   t64 = (v5265 * v5225)
   t65 = (v5221 ^ v5272)
   t66 = (v5283 ^ v5276)
   t67 = (v5294 ^ v5292)
   t68 = (v5296 * v5292)
   t69 = (v5307 >> 0x3c)
   t70 = (v5316 >> 0x20)
   t71 = (v5318 >> (zext<64>(extract<7:0>(v5309)) & 0x3f))
   t72 = (v5325 ^ v5303)
   t73 = (v5332 * v5292)
   t74 = (v5339 ^ v5272)
   t75 = (v5350 ^ v5343)
   t76 = (v5359 - v4968)
   t77 = (v5369 + v5361)
   t78 = (v5371 + v5196)
   t79 = (v5410 + v5402)
   t80 = (v5352 | v5285)
   t81 = concat(extract<63:8>(v5285), ((v5442 == 1) ? 0x1 : 0x0))
   t82 = (v5156 ^ v5446)
   t83 = (v5450 * v5446)
   t84 = (v5461 >> 0x3c)
   t85 = (v5470 >> 0x20)
   t86 = (v5472 >> (zext<64>(extract<7:0>(v5463)) & 0x3f))
   t87 = (v5479 ^ v5457)
   t88 = (v5486 * v5446)
   t89 = concat(extract<63:8>(v5285), (((v5442 == 1) ? 0x1 : 0x0) & 0x1))
   t90 = (v5493 ^ v5272)
   t91 = concat(0x0, ((v5526 == 1) ? 0x1 : 0x0))
   t92 = (v5534 ^ v5532)
   t93 = (v5536 * v5532)
   t94 = (v5547 >> 0x3c)
   t95 = (v5556 >> 0x20)
   t96 = (v5558 >> (zext<64>(extract<7:0>(v5549)) & 0x3f))
   t97 = zext<?>(v5573)
   t98 = zext<?>(v5576)
   t99 = (v5565 ^ v5543)
  t100 = (v5595 * v5532)
  t101 = (v5602 ^ v5272)
  t102 = (v5402 + v5606)
  t103 = (v5624 - v5433)
  t104 = (v5634 + v5626)
  t105 = (v5636 * v5577)
  t106 = (v5433 + v5644)
  t107 = (v5661 - v5648)
  t108 = (v5671 + v5663)
  t109 = (v5402 + v6064)
  t110 = (v6082 - v5433)
  t111 = (v6090 - v5644)
  t112 = (v6098 - v5903)
  t113 = (v6114 + v6106)
  t114 = (v6124 + v6126)
  t115 = (v4968 + v6128)
  t116 = (v6144 + v5648)
  t117 = (v6152 + v5903)
  t118 = (v6160 + v6172)
  t119 = (v6231 * v6227)
  t120 = (v6237 * v6227)
  t121 = (v6233 + v6225)
  t122 = (v6251 | v5420)
  t123 = (v6260 * v6225)
  t124 = (v6262 + v6239)
  t125 = (v6266 * v6253)
  t126 = (v6243 + v6274)
  t127 = (v6239 - v6274)
  t128 = (v6326 - v6225)
  t129 = (v6280 + v6346)
  t130 = (v6288 - v6346)
  t131 = (v6389 - v6387)
  t132 = concat(extract<63:8>(v6350), 0x0)
  t133 = concat(extract<63:8>(v6350), 0x30)
  t134 = concat(extract<63:8>(v6450), 0x0)
  t135 = concat(extract<63:8>(v6387), 0x1)
  t136 = concat(extract<63:8>(v6387), 0x0)
  t137 = (v6518 | v6278)
  t138 = (v6575 * v6569)
  t139 = (v6655 * v6278)
  t140 = (v6641 + v6663)
  t141 = (v6651 - v6663)
  t142 = (v6683 + v6667)
  t143 = zext<?>(v6701)
  t144 = zext<?>(v6709)
  t145 = (v6724 * v6587)
  t146 = zext<?>(v6758)
  t147 = (v6793 >> 0x16)
  t148 = zext<?>(v6804)
  t149 = zext<?>(v6807)
  t150 = concat(0x0, (((~(v6824) & ~(v6828)) == 1) ? 0x1 : 0x0))
  t151 = concat(0x0, (((~(v6841) & ~(v6845)) == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v6849)
  t153 = zext<?>(v6860)
  t154 = zext<?>(v6868)
  t155 = zext<?>(v6877)
  t156 = zext<?>(v6886)
  t157 = (v6878 << 0x16)
  t158 = (v6915 >> 0x2c)
  t159 = zext<?>(v6926)
  t160 = concat(0x0, (((~(v6943) & ~(v6947)) == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v6951)
  t162 = concat(0x0, ((v6972 == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v6976)
  t164 = zext<?>(v6984)
  t165 = concat(0x0, (((~(v7001) & ~(v7005)) == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v7087)
  t167 = zext<?>(v7096)
  t168 = concat(0x0, ((v7117 == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v7121)
  t170 = zext<?>(v7129)
  t171 = zext<?>(v7137)
  t172 = zext<?>(v7146)
  t173 = zext<?>(v7155)
  t174 = zext<?>(v7164)
  t175 = (v6901 & v7173)
  t176 = (v7165 << 0x2c)
  t177 = (v7175 | v7182)
  t178 = (v7196 - v7189)
  t179 = (v7334 * v7324)
  t180 = (v7324 - v7341)
  t181 = (v7189 - v7345)
  t182 = (v7345 + v7371)
  t183 = (v7353 - v7371)
  t184 = (v7420 * v6569)
  t185 = (v7533 + v5606)
  t186 = (v7555 - v7551)
  t187 = (v7571 + v7563)
  t188 = (v7573 * v5577)
  t189 = (v7593 + v7581)
  t190 = (v7609 - v7601)
  t191 = (v7619 + v7601)
  t192 = (v7673 - v7671)
  t193 = (v7683 - v7521)
  t194 = (v7663 + v7685)
  t195 = (v7675 + v6064)
  t196 = (v7701 - v7709)
  t197 = (v7721 + v7713)
  t198 = (v7749 + v7741)
  t199 = (v7751 + v7709)
  t200 = (v7855 * v7275)
  t201 = (v7841 - v7863)
  t202 = (v7875 + v7867)
  t203 = (v7867 - v7885)
  t204 = (v7899 + v7897)
  t205 = (v7913 + v7863)
  t206 = (v7921 + v7885)
  t207 = (v7945 + v7937)
  t208 = (v7947 + v7009)
  t209 = (v8131 * v8129)
  t210 = (v8137 >> 0x20)
  t211 = (v8146 >> 0x3c)
  t212 = (v8139 >> (zext<64>(extract<7:0>(v8148)) & 0x3f))
  t213 = (v8155 ^ v8133)
  t214 = (v8164 * v8129)
  t215 = (v8171 ^ v8125)
  t216 = (v8127 << 0x30)
  t217 = (v8182 | v8021)
  t218 = (v8196 * v8175)
  t219 = -(v8198)
  t220 = (v8214 * v8175)
  t221 = (v8220 ^ v8125)
  t222 = (v8222 ^ v8216)
  t223 = (v8236 * v8175)
  t224 = (v8242 - v8238)
  t225 = extract<63:56>(v2048)
  t226 = extract<55:48>(v2048)
  t227 = extract<47:40>(v2048)
  t228 = extract<39:32>(v2048)
  t229 = extract<31:24>(v2048)
  t230 = extract<23:16>(v2048)
  t231 = extract<15:8>(v2048)
  t232 = extract<63:56>(v2050)
  t233 = extract<55:48>(v2050)
  t234 = extract<47:40>(v2050)
  t235 = extract<39:32>(v2050)
  t236 = extract<31:24>(v2050)
  t237 = extract<23:16>(v2050)
  t238 = extract<15:8>(v2050)
  t239 = extract<63:56>(v2054)
  t240 = extract<55:48>(v2054)
  t241 = extract<47:40>(v2054)
  t242 = extract<39:32>(v2054)
  t243 = extract<31:24>(v2054)
  t244 = extract<23:16>(v2054)
  t245 = extract<15:8>(v2054)
  t246 = extract<63:56>(v2058)
  t247 = extract<55:48>(v2058)
  t248 = extract<47:40>(v2058)
  t249 = extract<39:32>(v2058)
  t250 = extract<31:24>(v2058)
  t251 = extract<23:16>(v2058)
  t252 = extract<15:8>(v2058)
  t253 = extract<63:56>(v2056)
  t254 = extract<55:48>(v2056)
  t255 = extract<47:40>(v2056)
  t256 = extract<39:32>(v2056)
  t257 = extract<31:24>(v2056)
  t258 = extract<23:16>(v2056)
  t259 = extract<15:8>(v2056)
  t260 = extract<63:56>(v2051)
  t261 = extract<55:48>(v2051)
  t262 = extract<47:40>(v2051)
  t263 = extract<39:32>(v2051)
  t264 = extract<31:24>(v2051)
  t265 = extract<23:16>(v2051)
  t266 = extract<15:8>(v2051)
  t267 = extract<63:56>(v2053)
  t268 = extract<55:48>(v2053)
  t269 = extract<47:40>(v2053)
  t270 = extract<39:32>(v2053)
  t271 = extract<31:24>(v2053)
  t272 = extract<23:16>(v2053)
  t273 = extract<15:8>(v2053)
  t274 = extract<63:56>(v2055)
  t275 = extract<55:48>(v2055)
  t276 = extract<47:40>(v2055)
  t277 = extract<39:32>(v2055)
  t278 = extract<31:24>(v2055)
  t279 = extract<23:16>(v2055)
  t280 = extract<15:8>(v2055)
  t281 = extract<63:56>(v2057)
  t282 = extract<55:48>(v2057)
  t283 = extract<47:40>(v2057)
  t284 = extract<39:32>(v2057)
  t285 = extract<31:24>(v2057)
  t286 = extract<23:16>(v2057)
  t287 = extract<15:8>(v2057)
  t288 = extract<63:56>(v2403)
  t289 = extract<55:48>(v2403)
  t290 = extract<47:40>(v2403)
  t291 = extract<39:32>(v2403)
  t292 = extract<31:24>(v2403)
  t293 = extract<23:16>(v2403)
  t294 = extract<15:8>(v2403)
  t295 = extract<63:56>(v2059)
  t296 = extract<55:48>(v2059)
  t297 = extract<47:40>(v2059)
  t298 = extract<39:32>(v2059)
  t299 = extract<31:24>(v2059)
  t300 = extract<23:16>(v2059)
  t301 = extract<15:8>(v2059)
  t302 = extract<63:56>(v2049)
  t303 = extract<55:48>(v2049)
  t304 = extract<47:40>(v2049)
  t305 = extract<39:32>(v2049)
  t306 = extract<31:24>(v2049)
  t307 = extract<23:16>(v2049)
  t308 = extract<15:8>(v2049)
  t309 = extract<63:56>(v2805)
  t310 = extract<55:48>(v2805)
  t311 = extract<47:40>(v2805)
  t312 = extract<39:32>(v2805)
  t313 = extract<31:24>(v2805)
  t314 = extract<23:16>(v2805)
  t315 = extract<15:8>(v2805)
  t316 = extract<63:56>(v2818)
  t317 = extract<55:48>(v2818)
  t318 = extract<47:40>(v2818)
  t319 = extract<39:32>(v2818)
  t320 = extract<31:24>(v2818)
  t321 = extract<23:16>(v2818)
  t322 = extract<15:8>(v2818)
  t323 = extract<63:56>(v2831)
  t324 = extract<55:48>(v2831)
  t325 = extract<47:40>(v2831)
  t326 = extract<39:32>(v2831)
  t327 = extract<31:24>(v2831)
  t328 = extract<23:16>(v2831)
  t329 = extract<15:8>(v2831)
  t330 = extract<63:56>(v2965)
  t331 = extract<55:48>(v2965)
  t332 = extract<47:40>(v2965)
  t333 = extract<39:32>(v2965)
  t334 = extract<31:24>(v2965)
  t335 = extract<23:16>(v2965)
  t336 = extract<15:8>(v2965)
  t337 = extract<63:56>(v2991)
  t338 = extract<55:48>(v2991)
  t339 = extract<47:40>(v2991)
  t340 = extract<39:32>(v2991)
  t341 = extract<31:24>(v2991)
  t342 = extract<23:16>(v2991)
  t343 = extract<15:8>(v2991)
  t344 = extract<63:56>(v3017)
  t345 = extract<55:48>(v3017)
  t346 = extract<47:40>(v3017)
  t347 = extract<39:32>(v3017)
  t348 = extract<31:24>(v3017)
  t349 = extract<23:16>(v3017)
  t350 = extract<15:8>(v3017)
  t351 = extract<63:56>(v3030)
  t352 = extract<55:48>(v3030)
  t353 = extract<47:40>(v3030)
  t354 = extract<39:32>(v3030)
  t355 = extract<31:24>(v3030)
  t356 = extract<23:16>(v3030)
  t357 = extract<15:8>(v3030)
  t358 = extract<63:56>(v3043)
  t359 = extract<55:48>(v3043)
  t360 = extract<47:40>(v3043)
  t361 = extract<39:32>(v3043)
  t362 = extract<31:24>(v3043)
  t363 = extract<23:16>(v3043)
  t364 = extract<15:8>(v3043)
  t365 = (v4642 - v4649)
  t366 = (extract<31:0>(v4661) & extract<31:0>(v4565))
  t367 = extract<63:56>(v4675)
  t368 = extract<55:48>(v4675)
  t369 = extract<47:40>(v4675)
  t370 = extract<39:32>(v4675)
  t371 = extract<31:24>(v4675)
  t372 = extract<23:16>(v4675)
  t373 = extract<15:8>(v4675)
  t374 = extract<63:56>(v4929)
  t375 = extract<55:48>(v4929)
  t376 = extract<47:40>(v4929)
  t377 = extract<39:32>(v4929)
  t378 = extract<31:24>(v4929)
  t379 = extract<23:16>(v4929)
  t380 = extract<15:8>(v4929)
  t381 = (v5504 - v5511)
  t382 = (((v5442 == 1) ? 0x1 : 0x0) & 0x1)
  t383 = zext<?>(v5572)
  t384 = (extract<31:0>(v5530) & v5573)
  t385 = extract<63:56>(v5577)
  t386 = extract<55:48>(v5577)
  t387 = extract<47:40>(v5577)
  t388 = extract<39:32>(v5577)
  t389 = extract<31:24>(v5576)
  t390 = extract<23:16>(v5576)
  t391 = extract<15:8>(v5576)
  t392 = extract<63:56>(v5606)
  t393 = extract<55:48>(v5606)
  t394 = extract<47:40>(v5606)
  t395 = extract<39:32>(v5606)
  t396 = extract<31:24>(v5606)
  t397 = extract<23:16>(v5606)
  t398 = extract<15:8>(v5606)
  t399 = extract<63:56>(v5648)
  t400 = extract<55:48>(v5648)
  t401 = extract<47:40>(v5648)
  t402 = extract<39:32>(v5648)
  t403 = extract<31:24>(v5648)
  t404 = extract<23:16>(v5648)
  t405 = extract<15:8>(v5648)
  t406 = extract<63:56>(v6182)
  t407 = extract<55:48>(v6182)
  t408 = extract<47:40>(v6182)
  t409 = extract<39:32>(v6182)
  t410 = extract<31:24>(v6182)
  t411 = extract<23:16>(v6182)
  t412 = extract<15:8>(v6182)
  t413 = extract<63:56>(v6450)
  t414 = extract<55:48>(v6450)
  t415 = extract<47:40>(v6450)
  t416 = extract<39:32>(v6450)
  t417 = extract<31:24>(v6450)
  t418 = extract<23:16>(v6450)
  t419 = extract<15:8>(v6450)
  t420 = extract<63:56>(v6278)
  t421 = extract<55:48>(v6278)
  t422 = extract<47:40>(v6278)
  t423 = extract<39:32>(v6278)
  t424 = extract<31:24>(v6278)
  t425 = extract<23:16>(v6278)
  t426 = extract<15:8>(v6278)
  t427 = extract<63:56>(v6569)
  t428 = extract<55:48>(v6569)
  t429 = extract<47:40>(v6569)
  t430 = extract<39:32>(v6569)
  t431 = extract<31:24>(v6569)
  t432 = extract<23:16>(v6569)
  t433 = extract<15:8>(v6569)
  t434 = extract<63:56>(v6600)
  t435 = extract<55:48>(v6600)
  t436 = extract<47:40>(v6600)
  t437 = extract<39:32>(v6600)
  t438 = extract<31:24>(v6600)
  t439 = extract<23:16>(v6600)
  t440 = extract<15:8>(v6600)
  t441 = extract<31:0>(v6699)
  t442 = extract<63:56>(v6730)
  t443 = extract<55:48>(v6730)
  t444 = extract<47:40>(v6730)
  t445 = extract<39:32>(v6730)
  t446 = extract<31:24>(v6730)
  t447 = extract<23:16>(v6730)
  t448 = extract<15:8>(v6730)
  t449 = (v6709 & 0x3fffff)
  t450 = extract<31:0>(v6797)
  t451 = -(v6758)
  t452 = (v6804 + extract<31:0>(v6830))
  t453 = (v6849 & 0x3fffff)
  t454 = (v6849 - v6807)
  t455 = (v6868 - extract<31:0>(v6847))
  t456 = (0x3fffff & v6877)
  t457 = extract<31:0>(v6917)
  t458 = -(v6860)
  t459 = (extract<31:0>(v6797) + extract<31:0>(v6830))
  t460 = (v6951 & 0x3fffff)
  t461 = (extract<31:0>(v6974) & extract<31:0>(v6830))
  t462 = (v6976 | extract<31:0>(v6949))
  t463 = (v6886 - v6860)
  t464 = extract<63:56>(v7009)
  t465 = extract<55:48>(v7009)
  t466 = extract<47:40>(v7009)
  t467 = extract<39:32>(v7009)
  t468 = extract<31:24>(v7009)
  t469 = extract<23:16>(v7009)
  t470 = extract<15:8>(v7009)
  t471 = extract<63:56>(v6370)
  t472 = extract<55:48>(v6370)
  t473 = extract<47:40>(v6370)
  t474 = extract<39:32>(v6370)
  t475 = extract<31:24>(v6370)
  t476 = extract<23:16>(v6370)
  t477 = extract<15:8>(v6370)
  t478 = extract<63:56>(v7033)
  t479 = extract<55:48>(v7033)
  t480 = extract<47:40>(v7033)
  t481 = extract<39:32>(v7033)
  t482 = extract<31:24>(v7033)
  t483 = extract<23:16>(v7033)
  t484 = extract<15:8>(v7033)
  t485 = extract<63:56>(v7046)
  t486 = extract<55:48>(v7046)
  t487 = extract<47:40>(v7046)
  t488 = extract<39:32>(v7046)
  t489 = extract<31:24>(v7046)
  t490 = extract<23:16>(v7046)
  t491 = extract<15:8>(v7046)
  t492 = extract<63:56>(v7059)
  t493 = extract<55:48>(v7059)
  t494 = extract<47:40>(v7059)
  t495 = extract<39:32>(v7059)
  t496 = extract<31:24>(v7059)
  t497 = extract<23:16>(v7059)
  t498 = extract<15:8>(v7059)
  t499 = extract<63:56>(v6687)
  t500 = extract<55:48>(v6687)
  t501 = extract<47:40>(v6687)
  t502 = extract<39:32>(v6687)
  t503 = extract<31:24>(v6687)
  t504 = extract<23:16>(v6687)
  t505 = extract<15:8>(v6687)
  t506 = (v6807 + extract<31:0>(v6847))
  t507 = -(v7087)
  t508 = (v7096 & 0x3fffff)
  t509 = (extract<31:0>(v7119) & extract<31:0>(v6847))
  t510 = (v7121 | extract<31:0>(v7085))
  t511 = (v7129 + v6926)
  t512 = (v7146 + v6984)
  t513 = (v7155 - v7137)
  t514 = extract<63:56>(v7212)
  t515 = extract<55:48>(v7212)
  t516 = extract<47:40>(v7212)
  t517 = extract<39:32>(v7212)
  t518 = extract<31:24>(v7212)
  t519 = extract<23:16>(v7212)
  t520 = extract<15:8>(v7212)
  t521 = extract<63:56>(v7397)
  t522 = extract<55:48>(v7397)
  t523 = extract<47:40>(v7397)
  t524 = extract<39:32>(v7397)
  t525 = extract<31:24>(v7397)
  t526 = extract<23:16>(v7397)
  t527 = extract<15:8>(v7397)
  t528 = extract<63:56>(v7432)
  t529 = extract<55:48>(v7432)
  t530 = extract<47:40>(v7432)
  t531 = extract<39:32>(v7432)
  t532 = extract<31:24>(v7432)
  t533 = extract<23:16>(v7432)
  t534 = extract<15:8>(v7432)
  t535 = extract<63:56>(v7633)
  t536 = extract<55:48>(v7633)
  t537 = extract<47:40>(v7633)
  t538 = extract<39:32>(v7633)
  t539 = extract<31:24>(v7633)
  t540 = extract<23:16>(v7633)
  t541 = extract<15:8>(v7633)
  t542 = extract<63:56>(v7771)
  t543 = extract<55:48>(v7771)
  t544 = extract<47:40>(v7771)
  t545 = extract<39:32>(v7771)
  t546 = extract<31:24>(v7771)
  t547 = extract<23:16>(v7771)
  t548 = extract<15:8>(v7771)
  t549 = extract<63:56>(v8003)
  t550 = extract<55:48>(v8003)
  t551 = extract<47:40>(v8003)
  t552 = extract<39:32>(v8003)
  t553 = extract<31:24>(v8003)
  t554 = extract<23:16>(v8003)
  t555 = extract<15:8>(v8003)
  t556 = extract<63:56>(v8011)
  t557 = extract<55:48>(v8011)
  t558 = extract<47:40>(v8011)
  t559 = extract<39:32>(v8011)
  t560 = extract<31:24>(v8011)
  t561 = extract<23:16>(v8011)
  t562 = extract<15:8>(v8011)
  t563 = extract<63:56>(v8043)
  t564 = extract<55:48>(v8043)
  t565 = extract<47:40>(v8043)
  t566 = extract<39:32>(v8043)
  t567 = extract<31:24>(v8043)
  t568 = extract<23:16>(v8043)
  t569 = extract<15:8>(v8043)
  t570 = extract<63:56>(v8041)
  t571 = extract<55:48>(v8041)
  t572 = extract<47:40>(v8041)
  t573 = extract<39:32>(v8041)
  t574 = extract<31:24>(v8041)
  t575 = extract<23:16>(v8041)
  t576 = extract<15:8>(v8041)
  t577 = extract<7:0>(v8189)
  t578 = (0x2 * extract<7:0>(v8189))
  t579 = (0x3 * extract<7:0>(v8189))
  t580 = (0x4 * extract<7:0>(v8189))
  t581 = (0x5 * extract<7:0>(v8189))
  t582 = (0x6 * extract<7:0>(v8189))
  t583 = (0x7 * extract<7:0>(v8189))
  t584 = (0x8 * extract<7:0>(v8189))
  t585 = (0x9 * extract<7:0>(v8189))
  t586 = (0xa * extract<7:0>(v8189))
  t587 = (0xb * extract<7:0>(v8189))
  t588 = (0xc * extract<7:0>(v8189))
  t589 = (0xd * extract<7:0>(v8189))
  t590 = (0xe * extract<7:0>(v8189))
  t591 = (0xf * extract<7:0>(v8189))
  t592 = (0x10 * extract<7:0>(v8189))
  t593 = (0x11 * extract<7:0>(v8189))
  t594 = (0x12 * extract<7:0>(v8189))
  t595 = (0x13 * extract<7:0>(v8189))
  t596 = (0x14 * extract<7:0>(v8189))
  t597 = (0x15 * extract<7:0>(v8189))
  t598 = (0x16 * extract<7:0>(v8189))
  t599 = (0x17 * extract<7:0>(v8189))
  t600 = (0x18 * extract<7:0>(v8189))
  t601 = (0x19 * extract<7:0>(v8189))
  t602 = (0x1a * extract<7:0>(v8189))
  t603 = (0x1b * extract<7:0>(v8189))
  t604 = (0x1c * extract<7:0>(v8189))
  t605 = (0x1d * extract<7:0>(v8189))
  t606 = (0x1e * extract<7:0>(v8189))
  t607 = (0x1f * extract<7:0>(v8189))
  t608 = (0x20 * extract<7:0>(v8189))
  t609 = (0x21 * extract<7:0>(v8189))
  t610 = (0x22 * extract<7:0>(v8189))
  t611 = (0x23 * extract<7:0>(v8189))
  t612 = (0x24 * extract<7:0>(v8189))
  t613 = (0x25 * extract<7:0>(v8189))
  t614 = (0x26 * extract<7:0>(v8189))
  t615 = (0x27 * extract<7:0>(v8189))
  t616 = (0x28 * extract<7:0>(v8189))
  t617 = (0x29 * extract<7:0>(v8189))
  t618 = (0x2a * extract<7:0>(v8189))
  t619 = (0x2b * extract<7:0>(v8189))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14017be83: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140708d7c: mov rbp, rsp
    rbp = v2770;

    // 0x140708d86: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140708d91: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140708d9a: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140708da3: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140708dac: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140708db4: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140708df2: mov rsi, rcx
    rsi = v2844;

    // 0x140708df5: mov r14, rcx
    r14 = v2844;

    // 0x140708e16: imul rcx, r11
    rcx = v2936;

    // 0x140708e27: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140708e33: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140708e42: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x140708e51: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140708e60: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x140708e6f: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x140708e7b: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140708eb0: mov rcx, rsi
    rcx = v3067;

    // 0x140708ed7: mov r8, rsi
    r8 = v3067;

    // 0x140708f3e: imul r15, rdx
    r15 = v3267;

    // 0x140708faa: imul r12, r11
    r12 = v3371;

    // 0x140708fb1: imul rbx, r11
    rbx = v3324;

    // 0x140708fd1: mov r14, rbx
    r14 = v3455;

    // 0x140709006: mov rax, r12
    rax = v3527;

    // 0x14070900c: imul rax, rdx
    rax = v3531;

    // 0x140709055: mov rax, r12
    rax = v3527;

    // 0x14070905b: imul rax, rdx
    rax = v3651;

    // 0x1407090a1: mov rax, r13
    rax = v3767;

    // 0x1407090a7: imul rax, rdx
    rax = v3771;

    // 0x1407090d4: mov r14, qword ptr [rbp - 0x10]
    r14 = v2879;

    // 0x1407090d8: imul r10, r14
    r10 = v3815;

    // 0x140709101: mov rbx, r11
    rbx = v3879;

    // 0x140709120: mov r11, r15
    r11 = v3511;

    // 0x140709129: mov rbx, r13
    rbx = v3767;

    // 0x14070912c: mov rax, r13
    rax = v3767;

    // 0x140709132: imul rax, rdx
    rax = v3955;

    // 0x140709136: mov r15, rax
    r15 = v3963;

    // 0x14070914e: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2844;

    // 0x14070916e: imul r15, r14
    r15 = v4028;

    // 0x1407091a1: mov r8, rbx
    r8 = v3951;

    // 0x1407091a7: imul r8, rdx
    r8 = v4146;

    // 0x1407091db: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2978;

    // 0x14070921c: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3043;

    // 0x140709223: mov rax, r12
    rax = v4267;

    // 0x140709226: xor rax, rdi
    rax = t1;

    // 0x140709229: imul rax, rdi
    rax = t2;

    // 0x14070922d: mov rcx, rax
    rcx = v4278;

    // 0x140709230: shr rcx, 0x3c
    rcx = t3;

    // 0x140709234: mov r13, rax
    r13 = v4278;

    // 0x140709237: shr r13, 0x20
    r13 = t4;

    // 0x14070923b: shr r13, cl
    r13 = t5;

    // 0x14070923e: xor r13, rax
    r13 = t6;

    // 0x14070924b: mov r14, r12
    r14 = v4267;

    // 0x14070924e: xor r14, rax
    r14 = t7;

    // 0x140709251: imul r14, rax
    r14 = t8;

    // 0x140709255: mov rcx, r14
    rcx = v4325;

    // 0x140709258: shr rcx, 0x3c
    rcx = t9;

    // 0x14070925c: mov rdx, r14
    rdx = v4325;

    // 0x14070925f: shr rdx, 0x20
    rdx = t10;

    // 0x140709263: shr rdx, cl
    rdx = t11;

    // 0x140709266: imul r13, rdi
    r13 = t12;

    // 0x14070926a: xor rdx, r14
    rdx = t13;

    // 0x14070926d: imul rdx, rax
    rdx = t14;

    // 0x140709271: xor r13, rdx
    r13 = t15;

    // 0x14070927e: mov rax, r12
    rax = v4267;

    // 0x140709281: xor rax, rdi
    rax = t16;

    // 0x140709284: imul rax, rdi
    rax = t17;

    // 0x140709288: mov rcx, rax
    rcx = v4387;

    // 0x14070928b: shr rcx, 0x3c
    rcx = t18;

    // 0x14070928f: mov r14, rax
    r14 = v4387;

    // 0x140709292: shr r14, 0x20
    r14 = t19;

    // 0x140709296: shr r14, cl
    r14 = t20;

    // 0x1407092a3: add rbx, r13
    rbx = t21;

    // 0x1407092a6: xor r14, rax
    r14 = t22;

    // 0x1407092a9: imul r14, rdi
    r14 = t23;

    // 0x1407092ad: xor r14, rdx
    r14 = t24;

    // 0x1407092ba: xor rax, r14
    rax = t25;

    // 0x1407092c7: mov r14, r12
    r14 = v4267;

    // 0x1407092ca: xor r14, rdi
    r14 = t26;

    // 0x1407092cd: imul r14, rdi
    r14 = t27;

    // 0x1407092d1: mov rcx, r14
    rcx = v4464;

    // 0x1407092d4: shr rcx, 0x3c
    rcx = t28;

    // 0x1407092d8: mov r13, r14
    r13 = v4464;

    // 0x1407092db: shr r13, 0x20
    r13 = t29;

    // 0x1407092df: shr r13, cl
    r13 = t30;

    // 0x1407092e2: xor r13, r14
    r13 = t31;

    // 0x1407092e5: imul r13, rdi
    r13 = t32;

    // 0x1407092e9: xor r13, rdx
    r13 = t33;

    // 0x1407092f6: xor rcx, r13
    rcx = t34;

    // 0x1407092f9: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2879;

    // 0x1407092fd: imul r15, rdi
    r15 = v4193;

    // 0x140709301: imul r11, rdi
    r11 = v4230;

    // 0x140709308: or rcx, rax
    rcx = t35;

    // 0x14070930b: mov rax, qword ptr [rbp - 8]
    rax = v3963;

    // 0x140709313: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4044;

    // 0x140709326: sete r13b
    r13 = t36;

    // 0x140709334: xor r12, rsi
    r12 = t37;

    // 0x140709337: imul r12, rsi
    r12 = t38;

    // 0x14070933b: mov rcx, r12
    rcx = v4576;

    // 0x14070933e: shr rcx, 0x3c
    rcx = t39;

    // 0x140709342: mov r8, r12
    r8 = v4576;

    // 0x140709345: shr r8, 0x20
    r8 = t40;

    // 0x140709349: shr r8, cl
    r8 = t41;

    // 0x14070935f: xor r8, r12
    r8 = t42;

    // 0x140709362: imul r8, rsi
    r8 = t43;

    // 0x140709366: xor r8, rdx
    r8 = t44;

    // 0x14070937b: sete al
    rax = t45;

    // 0x14070937e: and eax, r13d
    rax = t46;

    // 0x140709381: imul rax, rbx
    rax = t47;

    // 0x140709385: mov r10, rax
    r10 = v4671;

    // 0x140709392: mov r9, qword ptr [rbp - 0x98]
    r9 = v3733;

    // 0x140709399: mov rsi, r9
    rsi = v4679;

    // 0x14070939c: xor rsi, rdx
    rsi = v4677;

    // 0x1407093a3: mov rcx, rsi
    rcx = v4690;

    // 0x1407093aa: mov rax, rsi
    rax = v4690;

    // 0x1407093b1: shr rax, cl
    rax = v4705;

    // 0x1407093c1: mov r8, r9
    r8 = v4679;

    // 0x1407093c4: xor r8, rdi
    r8 = v4726;

    // 0x1407093cb: mov rcx, r8
    rcx = v4737;

    // 0x1407093d2: mov rsi, r8
    rsi = v4737;

    // 0x1407093f4: mov rdi, r9
    rdi = v4679;

    // 0x1407093f7: xor rdi, rdx
    rdi = v4788;

    // 0x1407093fe: mov rcx, rdi
    rcx = v4799;

    // 0x140709405: mov r8, rdi
    r8 = v4799;

    // 0x14070940c: shr r8, cl
    r8 = v4814;

    // 0x14070941c: mov rsi, rcx
    rsi = v4830;

    // 0x14070943a: mov rdx, rcx
    rdx = v4870;

    // 0x140709444: mov r12, qword ptr [rbp - 0x30]
    r12 = v2846;

    // 0x14070945b: mov rcx, r10
    rcx = v4675;

    // 0x14070945e: neg rcx
    rcx = t48;

    // 0x140709461: mov r15, rcx
    r15 = v4929;

    // 0x140709475: sub r13, r10
    r13 = t49;

    // 0x140709478: add r13, 0x126
    r13 = t50;

    // 0x14070947f: imul r13, rdi
    r13 = v4960;

    // 0x140709483: mov rcx, rsi
    rcx = v4837;

    // 0x140709496: mov rdi, r9
    rdi = v4679;

    // 0x140709499: xor rdi, rsi
    rdi = v4983;

    // 0x1407094a0: mov rcx, rdi
    rcx = v4994;

    // 0x1407094a7: mov r8, rdi
    r8 = v4994;

    // 0x1407094d6: mov rdi, rcx
    rdi = v5075;

    // 0x1407094e3: mov rsi, r9
    rsi = v4679;

    // 0x1407094e6: xor rsi, rdx
    rsi = v5079;

    // 0x1407094ed: mov rcx, rsi
    rcx = v5090;

    // 0x1407094f4: mov r8, rsi
    r8 = v5090;

    // 0x140709503: mov r10, rdi
    r10 = v5121;

    // 0x140709511: mov r11, r8
    r11 = v5148;

    // 0x14070951e: mov r9, qword ptr [rbp - 0x60]
    r9 = v3030;

    // 0x140709522: mov rdi, r9
    rdi = v5156;

    // 0x140709525: xor rdi, rdx
    rdi = t51;

    // 0x140709528: imul rdi, rdx
    rdi = t52;

    // 0x14070952c: mov rcx, rdi
    rcx = v5167;

    // 0x14070952f: shr rcx, 0x3c
    rcx = t53;

    // 0x140709533: mov rsi, rdi
    rsi = v5167;

    // 0x140709536: shr rsi, 0x20
    rsi = t54;

    // 0x14070953a: shr rsi, cl
    rsi = t55;

    // 0x140709547: xor rsi, rdi
    rsi = t56;

    // 0x14070954a: imul rsi, rdx
    rsi = t57;

    // 0x140709558: mov rdi, r9
    rdi = v5156;

    // 0x14070955b: xor rdi, rax
    rdi = t58;

    // 0x14070955e: imul rdi, rax
    rdi = t59;

    // 0x140709562: mov rcx, rdi
    rcx = v5236;

    // 0x140709565: shr rcx, 0x3c
    rcx = t60;

    // 0x140709569: mov rdx, rdi
    rdx = v5236;

    // 0x14070956c: shr rdx, 0x20
    rdx = t61;

    // 0x140709570: shr rdx, cl
    rdx = t62;

    // 0x140709573: xor rdx, rdi
    rdx = t63;

    // 0x140709576: imul rdx, rax
    rdx = t64;

    // 0x14070957a: xor rsi, rdx
    rsi = t65;

    // 0x140709587: xor rax, rsi
    rax = t66;

    // 0x140709594: mov rdi, r9
    rdi = v5156;

    // 0x140709597: xor rdi, rsi
    rdi = t67;

    // 0x14070959a: imul rdi, rsi
    rdi = t68;

    // 0x14070959e: mov rcx, rdi
    rcx = v5303;

    // 0x1407095a1: shr rcx, 0x3c
    rcx = t69;

    // 0x1407095a5: mov r8, rdi
    r8 = v5303;

    // 0x1407095a8: shr r8, 0x20
    r8 = t70;

    // 0x1407095ac: shr r8, cl
    r8 = t71;

    // 0x1407095af: xor r8, rdi
    r8 = t72;

    // 0x1407095b2: imul r8, rsi
    r8 = t73;

    // 0x1407095b6: xor r8, rdx
    r8 = t74;

    // 0x1407095c3: xor rcx, r8
    rcx = t75;

    // 0x1407095c6: mov rsi, r15
    rsi = v4937;

    // 0x1407095c9: sub rsi, r13
    rsi = t76;

    // 0x1407095d6: add r15, rsi
    r15 = t77;

    // 0x1407095d9: add r15, r11
    r15 = t78;

    // 0x1407095ea: sub rsi, r15
    rsi = v5361;

    // 0x1407095f7: add r14, rsi
    r14 = t79;

    // 0x140709604: imul r14, rdi
    r14 = v5412;

    // 0x140709608: or rcx, rax
    rcx = t80;

    // 0x14070960b: sete al
    rax = t81;

    // 0x140709618: mov r8, r9
    r8 = v5156;

    // 0x14070961b: xor r9, rdi
    r9 = t82;

    // 0x14070961e: imul r9, rdi
    r9 = t83;

    // 0x140709622: mov rcx, r9
    rcx = v5457;

    // 0x140709625: shr rcx, 0x3c
    rcx = t84;

    // 0x140709629: mov r10, r9
    r10 = v5457;

    // 0x14070962c: shr r10, 0x20
    r10 = t85;

    // 0x140709630: shr r10, cl
    r10 = t86;

    // 0x140709633: xor r10, r9
    r10 = t87;

    // 0x140709636: imul r10, rdi
    r10 = t88;

    // 0x14070963a: and al, r11b
    rax = t89;

    // 0x14070963d: xor r10, rdx
    r10 = t90;

    // 0x14070964f: sete dil
    rdi = t91;

    // 0x140709653: mov r10, rdi
    r10 = v5528;

    // 0x140709660: mov r9, r8
    r9 = v5448;

    // 0x140709663: xor r9, rdi
    r9 = t92;

    // 0x140709666: imul r9, rdi
    r9 = t93;

    // 0x14070966a: mov rcx, r9
    rcx = v5543;

    // 0x14070966d: shr rcx, 0x3c
    rcx = t94;

    // 0x140709671: mov r11, r9
    r11 = v5543;

    // 0x140709674: shr r11, 0x20
    r11 = t95;

    // 0x140709678: shr r11, cl
    r11 = t96;

    // 0x14070967b: movzx eax, al
    rax = t97;

    // 0x14070967e: and r10d, eax
    r10 = t98;

    // 0x140709685: xor r11, r9
    r11 = t99;

    // 0x140709688: imul r11, rdi
    r11 = t100;

    // 0x14070968c: xor r11, rdx
    r11 = t101;

    // 0x140709696: lea rax, [rsi + r11]
    rax = t102;

    // 0x14070969a: sub rax, r14
    rax = t103;

    // 0x1407096a7: add rdi, rax
    rdi = t104;

    // 0x1407096aa: imul rdi, r10
    rdi = t105;

    // 0x1407096ae: lea rcx, [r14 + rdi]
    rcx = t106;

    // 0x1407096b6: mov rax, rsi
    rax = v5402;

    // 0x1407096b9: sub rax, rcx
    rax = t107;

    // 0x1407096c6: add r8, rax
    r8 = t108;

    // 0x1407096d3: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3004;

    // 0x1407096da: mov rax, r12
    rax = v5683;

    // 0x1407096dd: xor rax, r10
    rax = v5681;

    // 0x1407096e4: mov rcx, rax
    rcx = v5694;

    // 0x1407096eb: mov r9, rax
    r9 = v5694;

    // 0x140709702: mov rbx, r12
    rbx = v5683;

    // 0x140709705: xor rbx, r11
    rbx = v5730;

    // 0x14070970c: mov rcx, rbx
    rcx = v5741;

    // 0x140709713: mov rdx, rbx
    rdx = v5741;

    // 0x140709735: mov r11, r12
    r11 = v5683;

    // 0x140709738: xor r11, r10
    r11 = v5792;

    // 0x14070973f: mov rcx, r11
    rcx = v5803;

    // 0x140709746: mov rbx, r11
    rbx = v5803;

    // 0x140709774: mov rax, qword ptr [rbp - 0x30]
    rax = v2846;

    // 0x140709780: mov rax, qword ptr [rbp - 0x10]
    rax = v2879;

    // 0x140709792: imul r8, r10
    r8 = v5673;

    // 0x1407097aa: mov rax, r12
    rax = v5683;

    // 0x1407097ad: mov r11, r12
    r11 = v5683;

    // 0x1407097b0: xor r11, r10
    r11 = v5923;

    // 0x1407097b7: mov rcx, r11
    rcx = v5936;

    // 0x1407097be: mov r12, r11
    r12 = v5936;

    // 0x1407097e6: mov r12, r10
    r12 = v6000;

    // 0x1407097f3: mov r11, rax
    r11 = v5925;

    // 0x1407097f6: xor r11, r10
    r11 = v6004;

    // 0x1407097fd: mov rcx, r11
    rcx = v6015;

    // 0x140709804: mov rax, r11
    rax = v6015;

    // 0x140709823: add rsi, rax
    rsi = t109;

    // 0x140709826: sub rsi, r14
    rsi = t110;

    // 0x140709829: sub rsi, rdi
    rsi = t111;

    // 0x14070982c: sub rsi, r8
    rsi = t112;

    // 0x140709839: add rax, rsi
    rax = t113;

    // 0x14070983c: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2792;

    // 0x140709843: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4675;

    // 0x140709847: add rcx, rdx
    rcx = t114;

    // 0x14070984a: add r13, rcx
    r13 = t115;

    // 0x14070984d: add r13, r15
    r13 = v6136;

    // 0x140709850: add r13, qword ptr [rbp - 0x38]
    r13 = t116;

    // 0x140709854: add r13, r8
    r13 = t117;

    // 0x140709865: add r13, rcx
    r13 = t118;

    // 0x140709868: add r13, rax
    r13 = v6174;

    // 0x14070986f: mov rcx, qword ptr [rbp - 8]
    rcx = v4903;

    // 0x140709873: or rcx, qword ptr [rbp - 0x20]
    rcx = v6201;

    // 0x140709877: mov rax, rcx
    rax = v6203;

    // 0x14070987a: mov r10, rcx
    r10 = v6203;

    // 0x140709881: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2805;

    // 0x140709885: imul rax, rsi
    rax = v6225;

    // 0x140709893: imul rdx, rax
    rdx = t119;

    // 0x1407098a1: imul r13, rax
    r13 = t120;

    // 0x1407098a5: add rdx, rsi
    rdx = t121;

    // 0x1407098a8: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5577;

    // 0x1407098ac: or rdi, qword ptr [rbp - 0x90]
    rdi = t122;

    // 0x1407098bd: imul rax, rsi
    rax = t123;

    // 0x1407098c1: add rax, r13
    rax = t124;

    // 0x1407098c4: imul rax, rdi
    rax = t125;

    // 0x1407098c8: mov r11, rdi
    r11 = v6253;

    // 0x1407098cb: add rdx, rax
    rdx = t126;

    // 0x1407098ce: sub r13, rax
    r13 = t127;

    // 0x1407098d1: mov rax, qword ptr [rbp - 0x30]
    rax = v2846;

    // 0x1407098dd: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4550;

    // 0x1407098e4: mov rax, r8
    rax = v6315;

    // 0x1407098ea: mov rcx, r13
    rcx = v6288;

    // 0x1407098ed: sub rcx, rsi
    rcx = t128;

    // 0x1407098f0: add rcx, rax
    rcx = v6328;

    // 0x1407098f3: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5890;

    // 0x1407098fa: imul rcx, rdi
    rcx = v6336;

    // 0x1407098fe: add rdx, rcx
    rdx = t129;

    // 0x140709901: sub r13, rcx
    r13 = t130;

    // 0x140709908: add r13, rdx
    r13 = v6350;

    // 0x14070990b: mov r9, qword ptr [rbp - 0xe0]
    r9 = v5057;

    // 0x140709919: mov rax, qword ptr [rbp - 0x60]
    rax = v3030;

    // 0x14070991d: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2818;

    // 0x140709921: sub rcx, rax
    rcx = t131;

    // 0x140709924: mov dl, byte ptr [rbp - 0x58]
    rdx = t132;

    // 0x140709927: or dl, bl
    rdx = t133;

    // 0x140709936: or rdx, r12
    rdx = v6046;

    // 0x140709941: add rcx, rax
    rcx = v6387;

    // 0x140709948: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2831;

    // 0x14070994c: sub rsi, r8
    rsi = v6469;

    // 0x14070994f: mov cl, byte ptr [rbp - 0x48]
    rcx = t134;

    // 0x140709958: setne al
    rax = t135;

    // 0x14070995b: or al, cl
    rax = t135;

    // 0x14070995d: and al, bl
    rax = t136;

    // 0x14070995f: or r12, rdi
    r12 = v6344;

    // 0x140709962: mov rcx, r12
    rcx = v6511;

    // 0x140709970: or rcx, r11
    rcx = t137;

    // 0x14070997a: or rcx, rax
    rcx = v6542;

    // 0x14070997d: mov rdx, rcx
    rdx = v6562;

    // 0x140709980: mov rax, qword ptr [rbp - 0x68]
    rax = v2965;

    // 0x140709984: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3783;

    // 0x14070998b: sub rax, rcx
    rax = v6571;

    // 0x14070998e: imul rax, rdx
    rax = t138;

    // 0x140709992: mov r14, rdx
    r14 = v6569;

    // 0x140709999: add rax, rcx
    rax = v6583;

    // 0x1407099a0: mov rax, r10
    rax = v6212;

    // 0x1407099a3: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2978;

    // 0x1407099aa: imul rax, rdi
    rax = v6621;

    // 0x1407099bf: mov rdx, rcx
    rdx = v6633;

    // 0x1407099e1: imul rcx, r11
    rcx = t139;

    // 0x1407099e5: add rdx, rcx
    rdx = t140;

    // 0x1407099e8: sub r9, rcx
    r9 = t141;

    // 0x1407099eb: imul r9, r12
    r9 = v6675;

    // 0x1407099ef: add r9, rdx
    r9 = t142;

    // 0x1407099f2: mov rdx, r8
    rdx = v6315;

    // 0x1407099f7: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3017;

    // 0x1407099fe: or eax, ecx
    rax = t143;

    // 0x140709a00: lea ebx, [r8 + rcx]
    rbx = t144;

    // 0x140709a04: mov r10, rcx
    r10 = v6699;

    // 0x140709a07: mov ecx, ebx
    rcx = t144;

    // 0x140709a0b: mov rax, rsi
    rax = v6471;

    // 0x140709a0e: imul rax, r14
    rax = t145;

    // 0x140709a12: add rax, r8
    rax = v6726;

    // 0x140709a21: and ecx, eax
    rcx = t146;

    // 0x140709a25: mov rdi, rdx
    rdi = v6695;

    // 0x140709a38: mov rax, r10
    rax = v6712;

    // 0x140709a3b: mov r12, r10
    r12 = v6712;

    // 0x140709a3e: shr rax, 0x16
    rax = t147;

    // 0x140709a42: lea r10d, [rdi + rax]
    r10 = t148;

    // 0x140709a46: or edi, eax
    rdi = t149;

    // 0x140709a4d: seta sil
    rsi = t150;

    // 0x140709a56: seta r11b
    r11 = t151;

    // 0x140709a5a: add r10d, esi
    r10 = t152;

    // 0x140709a5d: mov r8d, r10d
    r8 = t152;

    // 0x140709a60: and r8d, r15d
    r8 = t153;

    // 0x140709a63: sub r10d, edi
    r10 = t154;

    // 0x140709a66: sub r10d, r11d
    r10 = t155;

    // 0x140709a69: and r15d, r10d
    r15 = t156;

    // 0x140709a6c: shl r10, 0x16
    r10 = t157;

    // 0x140709a70: or rbx, r10
    rbx = v6894;

    // 0x140709a77: mov r10, r12
    r10 = v6795;

    // 0x140709a7a: shr r10, 0x2c
    r10 = t158;

    // 0x140709a81: or r12d, r10d
    r12 = t159;

    // 0x140709a89: seta cl
    rcx = t160;

    // 0x140709a8c: add eax, esi
    rax = t161;

    // 0x140709a96: sete r14b
    r14 = t162;

    // 0x140709a9a: and r14d, esi
    r14 = t163;

    // 0x140709a9d: or r14d, ecx
    r14 = t164;

    // 0x140709aa5: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2673;

    // 0x140709aac: mov r15, qword ptr [rbp - 0x38]
    r15 = v6182;

    // 0x140709ab7: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6450;

    // 0x140709abf: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6730;

    // 0x140709ac7: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6600;

    // 0x140709ad9: mov r9, rcx
    r9 = v7007;

    // 0x140709adc: seta al
    rax = t165;

    // 0x140709adf: add edi, r11d
    rdi = t166;

    // 0x140709ae2: neg edi
    rdi = t167;

    // 0x140709aec: sete cl
    rcx = t168;

    // 0x140709aef: and ecx, r11d
    rcx = t169;

    // 0x140709af2: or ecx, eax
    rcx = t170;

    // 0x140709af4: add ecx, r12d
    rcx = t171;

    // 0x140709af7: add edx, r10d
    rdx = t172;

    // 0x140709afa: add edx, r14d
    rdx = t173;

    // 0x140709afd: sub edx, ecx
    rdx = t174;

    // 0x140709b09: and rbx, rax
    rbx = t175;

    // 0x140709b0c: shl rdx, 0x2c
    rdx = t176;

    // 0x140709b10: or rbx, rdx
    rbx = t177;

    // 0x140709b13: mov rax, qword ptr [rbp - 0x130]
    rax = v2991;

    // 0x140709b1a: sub rax, rbx
    rax = t178;

    // 0x140709b1d: mov r8, qword ptr [rbp - 0x50]
    r8 = v6428;

    // 0x140709b25: add rax, rbx
    rax = v7189;

    // 0x140709b2f: mov rdi, qword ptr [rbp - 8]
    rdi = v6203;

    // 0x140709b33: mov rax, rdi
    rax = v7231;

    // 0x140709b36: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3004;

    // 0x140709b4f: add rcx, rsi
    rcx = v7235;

    // 0x140709b6e: add rdx, rsi
    rdx = v7263;

    // 0x140709b71: mov r11, qword ptr [rbp - 0xd0]
    r11 = v6278;

    // 0x140709b7c: add rcx, rdx
    rcx = v7277;

    // 0x140709b7f: sub rsi, rdx
    rsi = v7263;

    // 0x140709b87: add rsi, rcx
    rsi = v7281;

    // 0x140709b91: mov rax, qword ptr [rbp - 0xc0]
    rax = v3017;

    // 0x140709b98: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3543;

    // 0x140709b9f: sub rax, rcx
    rax = v7320;

    // 0x140709ba2: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6549;

    // 0x140709ba6: or rdx, r11
    rdx = v7275;

    // 0x140709ba9: imul rdx, rax
    rdx = t179;

    // 0x140709bad: add rcx, rdx
    rcx = v7341;

    // 0x140709bb0: sub rax, rdx
    rax = t180;

    // 0x140709bb3: sub rbx, rcx
    rbx = t181;

    // 0x140709bb6: mov r14, qword ptr [rbp - 0x88]
    r14 = v5890;

    // 0x140709bbd: imul rbx, r14
    rbx = v7361;

    // 0x140709bc1: add rcx, rbx
    rcx = t182;

    // 0x140709bc4: sub rax, rbx
    rax = t183;

    // 0x140709bc7: mov r12, qword ptr [rbp - 0xd8]
    r12 = v6046;

    // 0x140709bd2: add rax, rcx
    rax = v7375;

    // 0x140709bdc: mov rax, qword ptr [rbp - 0x60]
    rax = v3030;

    // 0x140709be0: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3733;

    // 0x140709be7: sub rax, rcx
    rax = v7416;

    // 0x140709bea: imul rax, qword ptr [rbp - 0x48]
    rax = t184;

    // 0x140709bef: add rax, rcx
    rax = v7428;

    // 0x140709bf9: mov rax, qword ptr [rbp - 0xa8]
    rax = v3043;

    // 0x140709c00: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4605;

    // 0x140709c07: sub rax, rdx
    rax = v7451;

    // 0x140709c0e: add rax, rdx
    rax = v7453;

    // 0x140709c22: mov r10, qword ptr [rbp - 0x30]
    r10 = v2846;

    // 0x140709c39: imul rax, rdi
    rax = v7507;

    // 0x140709c3d: mov rbx, rdi
    rbx = v7231;

    // 0x140709c40: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2792;

    // 0x140709c47: mov rdx, r8
    rdx = v7521;

    // 0x140709c5d: imul rsi, qword ptr [rbp - 0x90]
    rsi = v7543;

    // 0x140709c65: add rdx, qword ptr [rbp - 0xf0]
    rdx = t185;

    // 0x140709c6c: sub rdx, rsi
    rdx = t186;

    // 0x140709c79: add rdi, rdx
    rdi = t187;

    // 0x140709c7c: imul rdi, qword ptr [rbp - 0x18]
    rdi = t188;

    // 0x140709c87: add rax, rdi
    rax = t189;

    // 0x140709c94: sub rcx, rax
    rcx = t190;

    // 0x140709ca1: add rdx, rax
    rdx = t191;

    // 0x140709ca8: add rdx, rcx
    rdx = v7621;

    // 0x140709ccc: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2844;

    // 0x140709cd3: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4929;

    // 0x140709cda: sub rsi, rdi
    rsi = t192;

    // 0x140709cdd: mov rax, rsi
    rax = v7675;

    // 0x140709ce0: sub rax, r8
    rax = t193;

    // 0x140709ce3: add rcx, rax
    rcx = t194;

    // 0x140709ce6: add rsi, qword ptr [rbp - 0x10]
    rsi = t195;

    // 0x140709cea: imul rcx, rbx
    rcx = v7693;

    // 0x140709cee: sub rsi, rcx
    rsi = t196;

    // 0x140709cfb: add rax, rsi
    rax = t197;

    // 0x140709d0e: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4675;

    // 0x140709d12: add rdx, rsi
    rdx = t198;

    // 0x140709d15: add rdx, rcx
    rdx = t199;

    // 0x140709d1c: add rdx, rax
    rdx = v7759;

    // 0x140709d3c: add rax, rsi
    rax = v7741;

    // 0x140709d56: mov rsi, rbx
    rsi = v7519;

    // 0x140709d59: imul rax, rbx
    rax = v7831;

    // 0x140709d67: imul rsi, rcx
    rsi = v7839;

    // 0x140709d7f: imul rcx, r11
    rcx = t200;

    // 0x140709d83: sub rsi, rcx
    rsi = t201;

    // 0x140709d90: add rdx, rsi
    rdx = t202;

    // 0x140709d93: imul rdx, r14
    rdx = v7877;

    // 0x140709d97: sub rsi, rdx
    rsi = t203;

    // 0x140709d9a: mov r8, rsi
    r8 = v7889;

    // 0x140709da7: add rsi, r8
    rsi = t204;

    // 0x140709db1: add rax, rcx
    rax = t205;

    // 0x140709db4: add rax, rdx
    rax = t206;

    // 0x140709db7: add rax, rsi
    rax = v7929;

    // 0x140709dc4: add rcx, rax
    rcx = t207;

    // 0x140709dc7: add rcx, r15
    rcx = t208;

    // 0x140709dca: mov r12, r9
    r12 = v7083;

    // 0x140709dd4: pop rbp
    rbp = v2057;

    // 0x140416958: mov rsp, r12
    rsp = v7963;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6370;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7033;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7046;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7059;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7212;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7301;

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
    rbx = v7397;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7432;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7467;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7997;

    // 0x14014ff7b: mov rax, rcx
    rax = v7991;

    // 0x14014ff88: mov r10, rsi
    r10 = v8125;

    // 0x14014ff8b: imul r10, r8
    r10 = t209;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8133;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t210;

    // 0x14014ff96: mov rcx, r10
    rcx = v8133;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t211;

    // 0x14014ff9d: shr rbx, cl
    rbx = t212;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8047;

    // 0x14014ffa3: xor rbx, r10
    rbx = t213;

    // 0x14014ffa6: imul rbx, r8
    rbx = t214;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t215;

    // 0x14014ffad: shl rax, 0x30
    rax = t216;

    // 0x14014ffb1: or rax, r9
    rax = t217;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t218;

    // 0x14014ffc9: neg rcx
    rcx = t219;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t220;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t221;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t222;

    // 0x14014fff8: imul rdx, rbx
    rdx = t223;

    // 0x140150003: sub r9, rdx
    r9 = t224;

    // 0x140150006: mov rdx, rax
    rdx = v8189;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t225;
    *(uint8_t*)0x7fff001fee4e = t226;
    *(uint8_t*)0x7fff001fee4d = t227;
    *(uint8_t*)0x7fff001fee4c = t228;
    *(uint8_t*)0x7fff001fee4b = t229;
    *(uint8_t*)0x7fff001fee4a = t230;
    *(uint8_t*)0x7fff001fee49 = t231;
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
    *(uint8_t*)0x7fff001fee77 = t232;
    *(uint8_t*)0x7fff001fee76 = t233;
    *(uint8_t*)0x7fff001fee75 = t234;
    *(uint8_t*)0x7fff001fee74 = t235;
    *(uint8_t*)0x7fff001fee73 = t236;
    *(uint8_t*)0x7fff001fee72 = t237;
    *(uint8_t*)0x7fff001fee71 = t238;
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
    *(uint8_t*)0x7fff001fee97 = t239;
    *(uint8_t*)0x7fff001fee96 = t240;
    *(uint8_t*)0x7fff001fee95 = t241;
    *(uint8_t*)0x7fff001fee94 = t242;
    *(uint8_t*)0x7fff001fee93 = t243;
    *(uint8_t*)0x7fff001fee92 = t244;
    *(uint8_t*)0x7fff001fee91 = t245;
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
    *(uint8_t*)0x7fff001feecf = t246;
    *(uint8_t*)0x7fff001feece = t247;
    *(uint8_t*)0x7fff001feecd = t248;
    *(uint8_t*)0x7fff001feecc = t249;
    *(uint8_t*)0x7fff001feecb = t250;
    *(uint8_t*)0x7fff001feeca = t251;
    *(uint8_t*)0x7fff001feec9 = t252;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t253;
    *(uint8_t*)0x7fff001fee26 = t254;
    *(uint8_t*)0x7fff001fee25 = t255;
    *(uint8_t*)0x7fff001fee24 = t256;
    *(uint8_t*)0x7fff001fee23 = t257;
    *(uint8_t*)0x7fff001fee22 = t258;
    *(uint8_t*)0x7fff001fee21 = t259;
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
    *(uint8_t*)0x7fff001fef2f = t260;
    *(uint8_t*)0x7fff001fef2e = t261;
    *(uint8_t*)0x7fff001fef2d = t262;
    *(uint8_t*)0x7fff001fef2c = t263;
    *(uint8_t*)0x7fff001fef2b = t264;
    *(uint8_t*)0x7fff001fef2a = t265;
    *(uint8_t*)0x7fff001fef29 = t266;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t267;
    *(uint8_t*)0x7fff001fef3e = t268;
    *(uint8_t*)0x7fff001fef3d = t269;
    *(uint8_t*)0x7fff001fef3c = t270;
    *(uint8_t*)0x7fff001fef3b = t271;
    *(uint8_t*)0x7fff001fef3a = t272;
    *(uint8_t*)0x7fff001fef39 = t273;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t274;
    *(uint8_t*)0x7fff001fef46 = t275;
    *(uint8_t*)0x7fff001fef45 = t276;
    *(uint8_t*)0x7fff001fef44 = t277;
    *(uint8_t*)0x7fff001fef43 = t278;
    *(uint8_t*)0x7fff001fef42 = t279;
    *(uint8_t*)0x7fff001fef41 = t280;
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
    *(uint8_t*)0x7fff001fef67 = t281;
    *(uint8_t*)0x7fff001fef66 = t282;
    *(uint8_t*)0x7fff001fef65 = t283;
    *(uint8_t*)0x7fff001fef64 = t284;
    *(uint8_t*)0x7fff001fef63 = t285;
    *(uint8_t*)0x7fff001fef62 = t286;
    *(uint8_t*)0x7fff001fef61 = t287;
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
    *(uint8_t*)0x7fff001fef97 = t288;
    *(uint8_t*)0x7fff001fef96 = t289;
    *(uint8_t*)0x7fff001fef95 = t290;
    *(uint8_t*)0x7fff001fef94 = t291;
    *(uint8_t*)0x7fff001fef93 = t292;
    *(uint8_t*)0x7fff001fef92 = t293;
    *(uint8_t*)0x7fff001fef91 = t294;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t295;
    *(uint8_t*)0x7fff001fef9e = t296;
    *(uint8_t*)0x7fff001fef9d = t297;
    *(uint8_t*)0x7fff001fef9c = t298;
    *(uint8_t*)0x7fff001fef9b = t299;
    *(uint8_t*)0x7fff001fef9a = t300;
    *(uint8_t*)0x7fff001fef99 = t301;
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
    *(uint8_t*)0x7fff001fefb7 = t302;
    *(uint8_t*)0x7fff001fefb6 = t303;
    *(uint8_t*)0x7fff001fefb5 = t304;
    *(uint8_t*)0x7fff001fefb4 = t305;
    *(uint8_t*)0x7fff001fefb3 = t306;
    *(uint8_t*)0x7fff001fefb2 = t307;
    *(uint8_t*)0x7fff001fefb1 = t308;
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

    // 0x140491793: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14017be94: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14017bea5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140708d7b: push rbp
    *(uint8_t*)0x7fff001fee37 = t281;
    *(uint8_t*)0x7fff001fee36 = t282;
    *(uint8_t*)0x7fff001fee35 = t283;
    *(uint8_t*)0x7fff001fee34 = t284;
    *(uint8_t*)0x7fff001fee33 = t285;
    *(uint8_t*)0x7fff001fee32 = t286;
    *(uint8_t*)0x7fff001fee31 = t287;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140708d8a: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x86;
    *(uint8_t*)0x7fff001fed6e = 0x6f;
    *(uint8_t*)0x7fff001fed6d = 0x24;
    *(uint8_t*)0x7fff001fed6c = 0xdd;
    *(uint8_t*)0x7fff001fed6b = 0x4f;
    *(uint8_t*)0x7fff001fed6a = 0x27;
    *(uint8_t*)0x7fff001fed69 = 0xc2;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x140708d96: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t309;
    *(uint8_t*)0x7fff001fede6 = t310;
    *(uint8_t*)0x7fff001fede5 = t311;
    *(uint8_t*)0x7fff001fede4 = t312;
    *(uint8_t*)0x7fff001fede3 = t313;
    *(uint8_t*)0x7fff001fede2 = t314;
    *(uint8_t*)0x7fff001fede1 = t315;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x140708d9f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t316;
    *(uint8_t*)0x7fff001fedc6 = t317;
    *(uint8_t*)0x7fff001fedc5 = t318;
    *(uint8_t*)0x7fff001fedc4 = t319;
    *(uint8_t*)0x7fff001fedc3 = t320;
    *(uint8_t*)0x7fff001fedc2 = t321;
    *(uint8_t*)0x7fff001fedc1 = t322;
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x140708da8: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t323;
    *(uint8_t*)0x7fff001fedbe = t324;
    *(uint8_t*)0x7fff001fedbd = t325;
    *(uint8_t*)0x7fff001fedbc = t326;
    *(uint8_t*)0x7fff001fedbb = t327;
    *(uint8_t*)0x7fff001fedba = t328;
    *(uint8_t*)0x7fff001fedb9 = t329;
    *(uint64_t*)0x7fff001fedb8 = v2831;

    // 0x140708dc6: cmp r9, rax
    *(bytes<0>*)<sym> = 0x52169a680c4056d;

    // 0x140708dda: cmp r9, rax
    *(bytes<0>*)<sym> = 0x52169a680c4056e;

    // 0x140708df8: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v2844;

    // 0x140708e02: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2907;

    // 0x140708e2f: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t330;
    *(uint8_t*)0x7fff001fedce = t331;
    *(uint8_t*)0x7fff001fedcd = t332;
    *(uint8_t*)0x7fff001fedcc = t333;
    *(uint8_t*)0x7fff001fedcb = t334;
    *(uint8_t*)0x7fff001fedca = t335;
    *(uint8_t*)0x7fff001fedc9 = t336;
    *(uint64_t*)0x7fff001fedc8 = v2965;

    // 0x140708e3b: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v2978;

    // 0x140708e4a: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t337;
    *(uint8_t*)0x7fff001fed06 = t338;
    *(uint8_t*)0x7fff001fed05 = t339;
    *(uint8_t*)0x7fff001fed04 = t340;
    *(uint8_t*)0x7fff001fed03 = t341;
    *(uint8_t*)0x7fff001fed02 = t342;
    *(uint8_t*)0x7fff001fed01 = t343;
    *(uint64_t*)0x7fff001fed00 = v2991;

    // 0x140708e59: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3004;

    // 0x140708e68: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t344;
    *(uint8_t*)0x7fff001fed76 = t345;
    *(uint8_t*)0x7fff001fed75 = t346;
    *(uint8_t*)0x7fff001fed74 = t347;
    *(uint8_t*)0x7fff001fed73 = t348;
    *(uint8_t*)0x7fff001fed72 = t349;
    *(uint8_t*)0x7fff001fed71 = t350;
    *(uint64_t*)0x7fff001fed70 = v3017;

    // 0x140708e77: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t351;
    *(uint8_t*)0x7fff001fedd6 = t352;
    *(uint8_t*)0x7fff001fedd5 = t353;
    *(uint8_t*)0x7fff001fedd4 = t354;
    *(uint8_t*)0x7fff001fedd3 = t355;
    *(uint8_t*)0x7fff001fedd2 = t356;
    *(uint8_t*)0x7fff001fedd1 = t357;
    *(uint64_t*)0x7fff001fedd0 = v3030;

    // 0x140708e83: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t358;
    *(uint8_t*)0x7fff001fed8e = t359;
    *(uint8_t*)0x7fff001fed8d = t360;
    *(uint8_t*)0x7fff001fed8c = t361;
    *(uint8_t*)0x7fff001fed8b = t362;
    *(uint8_t*)0x7fff001fed8a = t363;
    *(uint8_t*)0x7fff001fed89 = t364;
    *(uint64_t*)0x7fff001fed88 = v3043;

    // 0x140708e8a: mov dword ptr [rcx + r15], eax
    *(uint8_t*)0x1403374a3 = 0x0;
    *(uint8_t*)0x1403374a2 = 0x0;
    *(uint8_t*)0x1403374a1 = 0x0;
    *(uint8_t*)0x1403374a0 = 0x1;
    *(uint32_t*)0x1403374a0 = 0x1;

    // 0x140708ec3: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x48;

    // 0x140708ede: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140708f05: cmp r9, rax
    *(bytes<0>*)<sym> = 0x32c1dd5ff0f1e3c8;

    // 0x140708f1a: cmp r9, rax
    *(bytes<0>*)<sym> = 0x85837d267575d238;

    // 0x140708f20: mov dword ptr [rbp - 0x20], ebx
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x140708f2d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x85837d267575d237;

    // 0x140708f85: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x140708fa6: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2879;

    // 0x140708fb5: mov qword ptr [rbx + r10], r14
    *(uint8_t*)0x1403374af = 0x0;
    *(uint8_t*)0x1403374ae = 0x0;
    *(uint8_t*)0x1403374ad = 0x0;
    *(uint8_t*)0x1403374ac = 0x0;
    *(uint8_t*)0x1403374ab = 0x0;
    *(uint8_t*)0x1403374aa = 0x0;
    *(uint8_t*)0x1403374a9 = 0x0;
    *(uint64_t*)0x1403374a8 = v3404;

    // 0x140708fc7: cmp r10d, 0x50
    *(bytes<0>*)<sym> = 0x7000;

    // 0x140708fde: test ebx, 0x3fffff
    *(bytes<0>*)<sym> = 0x5c89;

    // 0x140709014: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3543;

    // 0x140709028: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x58;

    // 0x140709042: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140709065: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x60;

    // 0x14070907b: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14070908c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3733;

    // 0x1407090af: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3783;

    // 0x1407090e9: mov dword ptr [r10 + r13], eax
    *(uint8_t*)0x1403374b3 = 0x0;
    *(uint8_t*)0x1403374b2 = 0x0;
    *(uint8_t*)0x1403374b1 = 0x0;
    *(uint8_t*)0x1403374b0 = 0x0;
    *(uint32_t*)0x1403374b0 = 0x0;

    // 0x1407090f6: cmp r10d, 0x68
    *(bytes<0>*)<sym> = 0x7000;

    // 0x14070910d: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = 0x5c89;

    // 0x140709139: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3963;

    // 0x140709147: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0xf8;
    *(uint8_t*)0x7fff001fee06 = 0x75;
    *(uint8_t*)0x7fff001fee05 = 0xb5;
    *(uint8_t*)0x7fff001fee04 = 0xdd;
    *(uint8_t*)0x7fff001fee03 = 0x3e;
    *(uint8_t*)0x7fff001fee02 = 0xf4;
    *(uint8_t*)0x7fff001fee01 = 0x2e;
    *(uint64_t*)0x7fff001fee00 = v2846;

    // 0x140709172: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v4044;

    // 0x14070917f: cmp esi, edi
    *(bytes<0>*)<sym> = 0x70;

    // 0x140709190: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14070931b: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4550;

    // 0x140709350: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4605;

    // 0x14070935b: mov qword ptr [r11 + rax], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4257;

    // 0x140709373: cmp r8, rax
    *(bytes<0>*)<sym> = t365;

    // 0x14070937e: and eax, r13d
    *(bytes<0>*)<sym> = t366;

    // 0x14070941f: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4830;

    // 0x14070943d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xef;
    *(uint8_t*)0x7fff001fed4e = 0x80;
    *(uint8_t*)0x7fff001fed4d = 0x9f;
    *(uint8_t*)0x7fff001fed4c = 0x15;
    *(uint8_t*)0x7fff001fed4b = 0x55;
    *(uint8_t*)0x7fff001fed4a = 0x8a;
    *(uint8_t*)0x7fff001fed49 = 0xa4;
    *(uint64_t*)0x7fff001fed48 = v4870;

    // 0x140709453: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v4903;

    // 0x140709457: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t367;
    *(uint8_t*)0x7fff001fee0e = t368;
    *(uint8_t*)0x7fff001fee0d = t369;
    *(uint8_t*)0x7fff001fee0c = t370;
    *(uint8_t*)0x7fff001fee0b = t371;
    *(uint8_t*)0x7fff001fee0a = t372;
    *(uint8_t*)0x7fff001fee09 = t373;
    *(uint64_t*)0x7fff001fee08 = v4675;

    // 0x140709464: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t374;
    *(uint8_t*)0x7fff001fed36 = t375;
    *(uint8_t*)0x7fff001fed35 = t376;
    *(uint8_t*)0x7fff001fed34 = t377;
    *(uint8_t*)0x7fff001fed33 = t378;
    *(uint8_t*)0x7fff001fed32 = t379;
    *(uint8_t*)0x7fff001fed31 = t380;
    *(uint64_t*)0x7fff001fed30 = v4929;

    // 0x1407094cc: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0xee;
    *(uint8_t*)0x7fff001fed56 = 0x27;
    *(uint8_t*)0x7fff001fed55 = 0xef;
    *(uint8_t*)0x7fff001fed54 = 0x1c;
    *(uint8_t*)0x7fff001fed53 = 0x9d;
    *(uint8_t*)0x7fff001fed52 = 0x36;
    *(uint8_t*)0x7fff001fed51 = 0x21;
    *(uint64_t*)0x7fff001fed50 = v5057;

    // 0x140709506: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5121;

    // 0x140709540: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x89;
    *(uint8_t*)0x7fff001fed2e = 0x54;
    *(uint8_t*)0x7fff001fed2d = 0x87;
    *(uint8_t*)0x7fff001fed2c = 0xea;
    *(uint8_t*)0x7fff001fed2b = 0xe6;
    *(uint8_t*)0x7fff001fed2a = 0xf3;
    *(uint8_t*)0x7fff001fed29 = 0x83;
    *(uint64_t*)0x7fff001fed28 = v5196;

    // 0x1407095fd: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5420;

    // 0x14070964c: cmp r10, rcx
    *(bytes<0>*)<sym> = t381;

    // 0x14070967b: movzx eax, al
    *(bytes<0>*)<sym> = t382;
    *(bytes<0>*)<sym> = t383;

    // 0x14070967e: and r10d, eax
    *(bytes<0>*)<sym> = t384;

    // 0x140709681: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t385;
    *(uint8_t*)0x7fff001fee1e = t386;
    *(uint8_t*)0x7fff001fee1d = t387;
    *(uint8_t*)0x7fff001fee1c = t388;
    *(uint8_t*)0x7fff001fee1b = t389;
    *(uint8_t*)0x7fff001fee1a = t390;
    *(uint8_t*)0x7fff001fee19 = t391;
    *(uint64_t*)0x7fff001fee18 = v5577;

    // 0x14070968f: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t392;
    *(uint8_t*)0x7fff001fed46 = t393;
    *(uint8_t*)0x7fff001fed45 = t394;
    *(uint8_t*)0x7fff001fed44 = t395;
    *(uint8_t*)0x7fff001fed43 = t396;
    *(uint8_t*)0x7fff001fed42 = t397;
    *(uint8_t*)0x7fff001fed41 = t398;
    *(uint64_t*)0x7fff001fed40 = v5606;

    // 0x1407096b2: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t399;
    *(uint8_t*)0x7fff001fedfe = t400;
    *(uint8_t*)0x7fff001fedfd = t401;
    *(uint8_t*)0x7fff001fedfc = t402;
    *(uint8_t*)0x7fff001fedfb = t403;
    *(uint8_t*)0x7fff001fedfa = t404;
    *(uint8_t*)0x7fff001fedf9 = t405;
    *(uint64_t*)0x7fff001fedf8 = v5648;

    // 0x14070978b: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5890;

    // 0x1407097df: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x48159e029e2d8fcb;

    // 0x14070981f: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x78;
    *(uint8_t*)0x7fff001fee26 = 0xe9;
    *(uint8_t*)0x7fff001fee25 = 0x1;
    *(uint8_t*)0x7fff001fee24 = 0xb4;
    *(uint8_t*)0x7fff001fee23 = 0xab;
    *(uint8_t*)0x7fff001fee22 = 0xc8;
    *(uint8_t*)0x7fff001fee21 = 0x3e;
    *(uint64_t*)0x7fff001fee20 = v6064;

    // 0x14070986b: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t406;
    *(uint8_t*)0x7fff001fedfe = t407;
    *(uint8_t*)0x7fff001fedfd = t408;
    *(uint8_t*)0x7fff001fedfc = t409;
    *(uint8_t*)0x7fff001fedfb = t410;
    *(uint8_t*)0x7fff001fedfa = t411;
    *(uint8_t*)0x7fff001fedf9 = t412;
    *(uint64_t*)0x7fff001fedf8 = v6182;

    // 0x14070987d: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6203;

    // 0x14070992f: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6046;

    // 0x140709939: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6428;

    // 0x140709944: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t413;
    *(uint8_t*)0x7fff001fedc6 = t414;
    *(uint8_t*)0x7fff001fedc5 = t415;
    *(uint8_t*)0x7fff001fedc4 = t416;
    *(uint8_t*)0x7fff001fedc3 = t417;
    *(uint8_t*)0x7fff001fedc2 = t418;
    *(uint8_t*)0x7fff001fedc1 = t419;
    *(uint64_t*)0x7fff001fedc0 = v6450;

    // 0x140709965: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6511;

    // 0x140709969: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t420;
    *(uint8_t*)0x7fff001fed66 = t421;
    *(uint8_t*)0x7fff001fed65 = t422;
    *(uint8_t*)0x7fff001fed64 = t423;
    *(uint8_t*)0x7fff001fed63 = t424;
    *(uint8_t*)0x7fff001fed62 = t425;
    *(uint8_t*)0x7fff001fed61 = t426;
    *(uint64_t*)0x7fff001fed60 = v6278;

    // 0x140709976: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6549;

    // 0x140709995: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t427;
    *(uint8_t*)0x7fff001fedee = t428;
    *(uint8_t*)0x7fff001feded = t429;
    *(uint8_t*)0x7fff001fedec = t430;
    *(uint8_t*)0x7fff001fedeb = t431;
    *(uint8_t*)0x7fff001fedea = t432;
    *(uint8_t*)0x7fff001fede9 = t433;
    *(uint64_t*)0x7fff001fede8 = v6569;

    // 0x14070999c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t434;
    *(uint8_t*)0x7fff001fedce = t435;
    *(uint8_t*)0x7fff001fedcd = t436;
    *(uint8_t*)0x7fff001fedcc = t437;
    *(uint8_t*)0x7fff001fedcb = t438;
    *(uint8_t*)0x7fff001fedca = t439;
    *(uint8_t*)0x7fff001fedc9 = t440;
    *(uint64_t*)0x7fff001fedc8 = v6600;

    // 0x1407099fe: or eax, ecx
    *(bytes<0>*)<sym> = t441;

    // 0x140709a00: lea ebx, [r8 + rcx]
    *(bytes<0>*)<sym> = t441;

    // 0x140709a15: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t442;
    *(uint8_t*)0x7fff001fedbe = t443;
    *(uint8_t*)0x7fff001fedbd = t444;
    *(uint8_t*)0x7fff001fedbc = t445;
    *(uint8_t*)0x7fff001fedbb = t446;
    *(uint8_t*)0x7fff001fedba = t447;
    *(uint8_t*)0x7fff001fedb9 = t448;
    *(uint64_t*)0x7fff001fedb8 = v6730;

    // 0x140709a21: and ecx, eax
    *(bytes<0>*)<sym> = t449;

    // 0x140709a42: lea r10d, [rdi + rax]
    *(bytes<0>*)<sym> = t450;

    // 0x140709a46: or edi, eax
    *(bytes<0>*)<sym> = t450;

    // 0x140709a4a: cmp r8d, ecx
    *(bytes<0>*)<sym> = t451;

    // 0x140709a54: cmp ebx, ecx
    *(bytes<0>*)<sym> = t451;

    // 0x140709a5a: add r10d, esi
    *(bytes<0>*)<sym> = t452;

    // 0x140709a60: and r8d, r15d
    *(bytes<0>*)<sym> = t453;

    // 0x140709a63: sub r10d, edi
    *(bytes<0>*)<sym> = t454;

    // 0x140709a66: sub r10d, r11d
    *(bytes<0>*)<sym> = t455;

    // 0x140709a69: and r15d, r10d
    *(bytes<0>*)<sym> = t456;

    // 0x140709a81: or r12d, r10d
    *(bytes<0>*)<sym> = t457;

    // 0x140709a86: cmp r14d, r8d
    *(bytes<0>*)<sym> = t458;

    // 0x140709a8c: add eax, esi
    *(bytes<0>*)<sym> = t459;

    // 0x140709a91: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t460;

    // 0x140709a9a: and r14d, esi
    *(bytes<0>*)<sym> = t461;

    // 0x140709a9d: or r14d, ecx
    *(bytes<0>*)<sym> = t462;

    // 0x140709aa2: cmp r15d, r8d
    *(bytes<0>*)<sym> = t463;

    // 0x140709ab0: mov qword ptr [rcx], r15
    *(uint8_t*)0x7fff001fee47 = t464;
    *(uint8_t*)0x7fff001fee46 = t465;
    *(uint8_t*)0x7fff001fee45 = t466;
    *(uint8_t*)0x7fff001fee44 = t467;
    *(uint8_t*)0x7fff001fee43 = t468;
    *(uint8_t*)0x7fff001fee42 = t469;
    *(uint8_t*)0x7fff001fee41 = t470;
    *(uint64_t*)0x7fff001fee40 = v7009;

    // 0x140709ab3: mov qword ptr [rcx + 8], r13
    *(uint8_t*)0x7fff001fee4f = t471;
    *(uint8_t*)0x7fff001fee4e = t472;
    *(uint8_t*)0x7fff001fee4d = t473;
    *(uint8_t*)0x7fff001fee4c = t474;
    *(uint8_t*)0x7fff001fee4b = t475;
    *(uint8_t*)0x7fff001fee4a = t476;
    *(uint8_t*)0x7fff001fee49 = t477;
    *(uint64_t*)0x7fff001fee48 = v6370;

    // 0x140709abb: mov qword ptr [rcx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t478;
    *(uint8_t*)0x7fff001fee76 = t479;
    *(uint8_t*)0x7fff001fee75 = t480;
    *(uint8_t*)0x7fff001fee74 = t481;
    *(uint8_t*)0x7fff001fee73 = t482;
    *(uint8_t*)0x7fff001fee72 = t483;
    *(uint8_t*)0x7fff001fee71 = t484;
    *(uint64_t*)0x7fff001fee70 = v7033;

    // 0x140709ac3: mov qword ptr [rcx + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t485;
    *(uint8_t*)0x7fff001fee96 = t486;
    *(uint8_t*)0x7fff001fee95 = t487;
    *(uint8_t*)0x7fff001fee94 = t488;
    *(uint8_t*)0x7fff001fee93 = t489;
    *(uint8_t*)0x7fff001fee92 = t490;
    *(uint8_t*)0x7fff001fee91 = t491;
    *(uint64_t*)0x7fff001fee90 = v7046;

    // 0x140709acb: mov qword ptr [rcx + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t492;
    *(uint8_t*)0x7fff001feece = t493;
    *(uint8_t*)0x7fff001feecd = t494;
    *(uint8_t*)0x7fff001feecc = t495;
    *(uint8_t*)0x7fff001feecb = t496;
    *(uint8_t*)0x7fff001feeca = t497;
    *(uint8_t*)0x7fff001feec9 = t498;
    *(uint64_t*)0x7fff001feec8 = v7059;

    // 0x140709ad2: mov qword ptr [rcx + 0xa8], r9
    *(uint8_t*)0x7fff001feeef = t499;
    *(uint8_t*)0x7fff001feeee = t500;
    *(uint8_t*)0x7fff001feeed = t501;
    *(uint8_t*)0x7fff001feeec = t502;
    *(uint8_t*)0x7fff001feeeb = t503;
    *(uint8_t*)0x7fff001feeea = t504;
    *(uint8_t*)0x7fff001feee9 = t505;
    *(uint64_t*)0x7fff001feee8 = v6687;

    // 0x140709adf: add edi, r11d
    *(bytes<0>*)<sym> = t506;

    // 0x140709ae2: neg edi
    *(bytes<0>*)<sym> = t507;

    // 0x140709ae6: test edi, 0x3fffff
    *(bytes<0>*)<sym> = t508;

    // 0x140709aef: and ecx, r11d
    *(bytes<0>*)<sym> = t509;

    // 0x140709af2: or ecx, eax
    *(bytes<0>*)<sym> = t510;

    // 0x140709af4: add ecx, r12d
    *(bytes<0>*)<sym> = t511;

    // 0x140709af7: add edx, r10d
    *(bytes<0>*)<sym> = t457;

    // 0x140709afa: add edx, r14d
    *(bytes<0>*)<sym> = t512;

    // 0x140709afd: sub edx, ecx
    *(bytes<0>*)<sym> = t513;

    // 0x140709b28: mov qword ptr [r9 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t514;
    *(uint8_t*)0x7fff001fef2e = t515;
    *(uint8_t*)0x7fff001fef2d = t516;
    *(uint8_t*)0x7fff001fef2c = t517;
    *(uint8_t*)0x7fff001fef2b = t518;
    *(uint8_t*)0x7fff001fef2a = t519;
    *(uint8_t*)0x7fff001fef29 = t520;
    *(uint64_t*)0x7fff001fef28 = v7212;

    // 0x140709b8a: mov qword ptr [r9 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7301;

    // 0x140709bd5: mov qword ptr [r9 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t521;
    *(uint8_t*)0x7fff001fef96 = t522;
    *(uint8_t*)0x7fff001fef95 = t523;
    *(uint8_t*)0x7fff001fef94 = t524;
    *(uint8_t*)0x7fff001fef93 = t525;
    *(uint8_t*)0x7fff001fef92 = t526;
    *(uint8_t*)0x7fff001fef91 = t527;
    *(uint64_t*)0x7fff001fef90 = v7397;

    // 0x140709bf2: mov qword ptr [r9 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t528;
    *(uint8_t*)0x7fff001fef9e = t529;
    *(uint8_t*)0x7fff001fef9d = t530;
    *(uint8_t*)0x7fff001fef9c = t531;
    *(uint8_t*)0x7fff001fef9b = t532;
    *(uint8_t*)0x7fff001fef9a = t533;
    *(uint8_t*)0x7fff001fef99 = t534;
    *(uint64_t*)0x7fff001fef98 = v7432;

    // 0x140709c11: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7467;

    // 0x140709cab: mov qword ptr [r9 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t535;
    *(uint8_t*)0x7fff001fefde = t536;
    *(uint8_t*)0x7fff001fefdd = t537;
    *(uint8_t*)0x7fff001fefdc = t538;
    *(uint8_t*)0x7fff001fefdb = t539;
    *(uint8_t*)0x7fff001fefda = t540;
    *(uint8_t*)0x7fff001fefd9 = t541;
    *(uint64_t*)0x7fff001fefd8 = v7633;

    // 0x140709d1f: mov qword ptr [r9 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t542;
    *(uint8_t*)0x7fff001fefe6 = t543;
    *(uint8_t*)0x7fff001fefe5 = t544;
    *(uint8_t*)0x7fff001fefe4 = t545;
    *(uint8_t*)0x7fff001fefe3 = t546;
    *(uint8_t*)0x7fff001fefe2 = t547;
    *(uint8_t*)0x7fff001fefe1 = t548;
    *(uint64_t*)0x7fff001fefe0 = v7771;

    // 0x140709d45: mov qword ptr [r9 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7812;

    // 0x14041695b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x69;
    *(uint64_t*)0x7fff001fee38 = 0x140416960;

    // 0x140416968: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x69;
    *(uint64_t*)0x7fff001feff8 = 0x14041696c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t549;
    *(uint8_t*)0x7fff001feff6 = t550;
    *(uint8_t*)0x7fff001feff5 = t551;
    *(uint8_t*)0x7fff001feff4 = t552;
    *(uint8_t*)0x7fff001feff3 = t553;
    *(uint8_t*)0x7fff001feff2 = t554;
    *(uint8_t*)0x7fff001feff1 = t555;
    *(uint64_t*)0x7fff001feff0 = v8003;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t556;
    *(uint8_t*)0x7fff001fefee = t557;
    *(uint8_t*)0x7fff001fefed = t558;
    *(uint8_t*)0x7fff001fefec = t559;
    *(uint8_t*)0x7fff001fefeb = t560;
    *(uint8_t*)0x7fff001fefea = t561;
    *(uint8_t*)0x7fff001fefe9 = t562;
    *(uint64_t*)0x7fff001fefe8 = v8011;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t563;
    *(uint8_t*)0x7fff001fefe6 = t564;
    *(uint8_t*)0x7fff001fefe5 = t565;
    *(uint8_t*)0x7fff001fefe4 = t566;
    *(uint8_t*)0x7fff001fefe3 = t567;
    *(uint8_t*)0x7fff001fefe2 = t568;
    *(uint8_t*)0x7fff001fefe1 = t569;
    *(uint64_t*)0x7fff001fefe0 = v8043;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t570;
    *(uint8_t*)0x7fff001fefde = t571;
    *(uint8_t*)0x7fff001fefdd = t572;
    *(uint8_t*)0x7fff001fefdc = t573;
    *(uint8_t*)0x7fff001fefdb = t574;
    *(uint8_t*)0x7fff001fefda = t575;
    *(uint8_t*)0x7fff001fefd9 = t576;
    *(uint64_t*)0x7fff001fefd8 = v8041;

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
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;
```
