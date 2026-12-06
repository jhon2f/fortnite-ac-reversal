# Devirtualized pseudocode — chain driver_14043be04

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043be04` |
| seed | `0x72a045a3047be438` |
| insns_emulated | `3676` |
| expected_insns | `1033` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb9146189b3632011` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 982 |
| raw mem_writes | 6269 |
| stmts after lifting | 2173 |
| constant-only writes before fold | 1160 |
| constant-only writes after fold  | 1160 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 615 |
| CSE duplicate RHS avoided | 95 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.60 |

## Final register state (meta.final_regs)

```
   rax = 0xb9146189b3630be7
   rcx = 0x14032baf0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb9146189b3632013
```

## CSE common sub-expressions

```
    t1 = (v4209 ^ v4205)
    t2 = (v4211 * v4205)
    t3 = (v4222 >> 0x3c)
    t4 = (v4231 >> 0x20)
    t5 = (v4233 >> (zext<64>(extract<7:0>(v4224)) & 0x3f))
    t6 = (v4240 ^ v4218)
    t7 = (v4256 ^ v4254)
    t8 = (v4258 * v4254)
    t9 = (v4269 >> 0x3c)
   t10 = (v4278 >> 0x20)
   t11 = (v4280 >> (zext<64>(extract<7:0>(v4271)) & 0x3f))
   t12 = (v4247 * v4205)
   t13 = (v4287 ^ v4265)
   t14 = (v4298 * v4254)
   t15 = (v4305 ^ v4294)
   t16 = (v4318 ^ v4316)
   t17 = (v4322 * v4316)
   t18 = (v4333 >> 0x3c)
   t19 = (v4342 >> 0x20)
   t20 = (v4344 >> (zext<64>(extract<7:0>(v4335)) & 0x3f))
   t21 = (v4358 + v4309)
   t22 = (v4351 ^ v4329)
   t23 = (v4368 * v4316)
   t24 = (v4375 ^ v4294)
   t25 = (v4386 ^ v4379)
   t26 = (v4397 ^ v4395)
   t27 = (v4399 * v4395)
   t28 = (v4410 >> 0x3c)
   t29 = (v4419 >> 0x20)
   t30 = (v4421 >> (zext<64>(extract<7:0>(v4412)) & 0x3f))
   t31 = (v4428 ^ v4406)
   t32 = (v4435 * v4395)
   t33 = (v4442 ^ v4294)
   t34 = (v4453 ^ v4446)
   t35 = (v4512 - v4177)
   t36 = (v4455 | v4388)
   t37 = concat(0x0, ((v4546 == 1) ? 0x1 : 0x0))
   t38 = (v4552 ^ v4550)
   t39 = (v4554 * v4550)
   t40 = (v4565 >> 0x3c)
   t41 = (v4574 >> 0x20)
   t42 = (v4576 >> (zext<64>(extract<7:0>(v4567)) & 0x3f))
   t43 = (v4583 ^ v4561)
   t44 = (v4590 * v4550)
   t45 = (v4597 ^ v4294)
   t46 = concat(0x0, ((v4616 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4622)
   t48 = (v4647 ^ v4643)
   t49 = (v4649 * v4643)
   t50 = (v4660 >> 0x3c)
   t51 = (v4669 >> 0x20)
   t52 = (v4671 >> (zext<64>(extract<7:0>(v4662)) & 0x3f))
   t53 = (v4678 ^ v4656)
   t54 = (v4694 ^ v4692)
   t55 = (v4696 * v4692)
   t56 = (v4707 >> 0x3c)
   t57 = (v4716 >> 0x20)
   t58 = (v4718 >> (zext<64>(extract<7:0>(v4709)) & 0x3f))
   t59 = (v4685 * v4643)
   t60 = (v4725 ^ v4703)
   t61 = (v4736 * v4692)
   t62 = (v4743 ^ v4732)
   t63 = (v4756 ^ v4754)
   t64 = (v4758 * v4754)
   t65 = (v4769 >> 0x3c)
   t66 = (v4778 >> 0x20)
   t67 = (v4780 >> (zext<64>(extract<7:0>(v4771)) & 0x3f))
   t68 = (v4794 ^ v4747)
   t69 = (v4787 ^ v4765)
   t70 = (v4803 * v4754)
   t71 = (v4810 ^ v4732)
   t72 = (v4821 ^ v4814)
   t73 = (v4360 * v4630)
   t74 = (v4854 - v4830)
   t75 = (v4823 | v4796)
   t76 = concat(extract<63:8>(v4630), ((v4873 == 1) ? 0x1 : 0x0))
   t77 = (v4879 ^ v4877)
   t78 = (v4881 * v4877)
   t79 = (v4892 >> 0x3c)
   t80 = (v4901 >> 0x20)
   t81 = (v4903 >> (zext<64>(extract<7:0>(v4894)) & 0x3f))
   t82 = (v4910 ^ v4888)
   t83 = (v4932 * v4877)
   t84 = concat(extract<63:8>(v4630), 0x0)
   t85 = (v4939 ^ v4732)
   t86 = concat(0x0, ((v4972 == 1) ? 0x1 : 0x0))
   t87 = (v4986 ^ v4984)
   t88 = (v4988 * v4984)
   t89 = (v4999 >> 0x3c)
   t90 = (v5008 >> 0x20)
   t91 = (v5010 >> (zext<64>(extract<7:0>(v5001)) & 0x3f))
   t92 = (v5017 ^ v4995)
   t93 = (v5046 * v4984)
   t94 = (v5053 ^ v4732)
   t95 = (v5083 - v5075)
   t96 = (v5133 + v5085)
   t97 = (v5544 - v5536)
   t98 = (v5554 + v5546)
   t99 = (v5848 - v5568)
  t100 = (v5904 * v5912)
  t101 = zext<?>(v5920)
  t102 = zext<?>(v5923)
  t103 = zext<?>(v5931)
  t104 = zext<?>(v5934)
  t105 = (v5964 >> 0x1d)
  t106 = zext<?>(v5973)
  t107 = zext<?>(v5976)
  t108 = concat(0x0, (((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v6001)
  t110 = zext<?>(v6010)
  t111 = zext<?>(v6019)
  t112 = (v6011 << 0x1d)
  t113 = (v5935 | v6027)
  t114 = (v5914 >> 0x3a)
  t115 = concat(extract<63:8>(v6050), (extract<7:0>(v6050) + 0x32))
  t116 = concat(extract<63:8>(v6020), (((~(v6067) & ~(v6071)) == 1) ? 0x1 : 0x0))
  t117 = concat(extract<63:8>(v6002), ((v6080 == 1) ? 0x1 : 0x0))
  t118 = concat(0x0, ((((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0) & ((v6080 == 1) ? 0x1 : 0x0)))
  t119 = concat(0x0, (((((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0) & ((v6080 == 1) ? 0x1 : 0x0)) | (((~(v6067) & ~(v6071)) == 1) ? 0x1 : 0x0)))
  t120 = concat(0x0, ((((((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0) & ((v6080 == 1) ? 0x1 : 0x0)) | (((~(v6067) & ~(v6071)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6050) + 0x32)))
  t121 = (v6106 & v6034)
  t122 = zext<?>(v6116)
  t123 = (v6117 << 0x3a)
  t124 = (v6108 | v6119)
  t125 = (v6135 ^ v6133)
  t126 = (v6137 * v6133)
  t127 = (v6148 >> 0x3c)
  t128 = (v6157 >> 0x20)
  t129 = (v6159 >> (zext<64>(extract<7:0>(v6150)) & 0x3f))
  t130 = (v6175 ^ v6173)
  t131 = (v6177 * v6173)
  t132 = (v6188 >> 0x3c)
  t133 = (v6197 >> 0x20)
  t134 = (v6199 >> (zext<64>(extract<7:0>(v6190)) & 0x3f))
  t135 = (v6166 ^ v6144)
  t136 = (v6213 * v6133)
  t137 = (v6206 ^ v6184)
  t138 = (v6224 * v6173)
  t139 = (v6220 ^ v6231)
  t140 = concat(extract<63:8>(v6235), ((v6250 == 1) ? 0x1 : 0x0))
  t141 = (v6256 ^ v6254)
  t142 = (v6258 * v6254)
  t143 = (v6269 >> 0x3c)
  t144 = (v6278 >> 0x20)
  t145 = (v6280 >> (zext<64>(extract<7:0>(v6271)) & 0x3f))
  t146 = (v6287 ^ v6265)
  t147 = (v6294 * v6254)
  t148 = concat(extract<63:8>(v6235), 0x0)
  t149 = (v6301 ^ v6231)
  t150 = concat(0x71f5b373dffb87, ((v6327 == 1) ? 0x1 : 0x0))
  t151 = (v6333 ^ v6331)
  t152 = (v6335 * v6331)
  t153 = (v6346 >> 0x3c)
  t154 = (v6355 >> 0x20)
  t155 = (v6357 >> (zext<64>(extract<7:0>(v6348)) & 0x3f))
  t156 = (v6364 ^ v6342)
  t157 = (v6371 * v6331)
  t158 = (v6378 ^ v6231)
  t159 = concat(0x0, ((v6404 == 1) ? 0x1 : 0x0))
  t160 = (v6126 ^ v6421)
  t161 = (v6423 * v6421)
  t162 = (v6434 >> 0x3c)
  t163 = (v6443 >> 0x20)
  t164 = (v6445 >> (zext<64>(extract<7:0>(v6436)) & 0x3f))
  t165 = (v6452 ^ v6430)
  t166 = (v6459 * v6421)
  t167 = (v6466 ^ v6231)
  t168 = (v6477 - v5568)
  t169 = (v6495 + v6487)
  t170 = (v5568 + v2881)
  t171 = (v6521 + v6513)
  t172 = (v6589 * v6591)
  t173 = (v6591 + v6597)
  t174 = (v6599 + v6581)
  t175 = (v6593 + v6581)
  t176 = (v6634 * v6607)
  t177 = (v6615 - v6652)
  t178 = (v6656 + v6597)
  t179 = (v6607 - v6652)
  t180 = (v6680 + v6652)
  t181 = (v6716 + v6708)
  t182 = (v6795 * v5912)
  t183 = (v7310 * v6634)
  t184 = (v7318 + v7308)
  t185 = (v7341 - v7322)
  t186 = (v7353 + v7345)
  t187 = -(v7322)
  t188 = (v7447 - v7445)
  t189 = (v7480 * v7482)
  t190 = (v7511 * v7513)
  t191 = (v6470 - v7719)
  t192 = (v7729 + v7721)
  t193 = (v7719 + v7544)
  t194 = (v7749 + v7747)
  t195 = (v7782 * v7784)
  t196 = (v7790 * v7784)
  t197 = (v7796 + v7792)
  t198 = (v7818 + v7810)
  t199 = (v7847 + v7839)
  t200 = (v7869 + v7861)
  t201 = (v7786 + v7658)
  t202 = (v7915 + v6535)
  t203 = (v7931 + v7923)
  t204 = extract<63:56>(v2048)
  t205 = extract<55:48>(v2048)
  t206 = extract<47:40>(v2048)
  t207 = extract<39:32>(v2048)
  t208 = extract<31:24>(v2048)
  t209 = extract<23:16>(v2048)
  t210 = extract<15:8>(v2048)
  t211 = extract<63:56>(v2050)
  t212 = extract<55:48>(v2050)
  t213 = extract<47:40>(v2050)
  t214 = extract<39:32>(v2050)
  t215 = extract<31:24>(v2050)
  t216 = extract<23:16>(v2050)
  t217 = extract<15:8>(v2050)
  t218 = extract<63:56>(v2054)
  t219 = extract<55:48>(v2054)
  t220 = extract<47:40>(v2054)
  t221 = extract<39:32>(v2054)
  t222 = extract<31:24>(v2054)
  t223 = extract<23:16>(v2054)
  t224 = extract<15:8>(v2054)
  t225 = extract<63:56>(v2058)
  t226 = extract<55:48>(v2058)
  t227 = extract<47:40>(v2058)
  t228 = extract<39:32>(v2058)
  t229 = extract<31:24>(v2058)
  t230 = extract<23:16>(v2058)
  t231 = extract<15:8>(v2058)
  t232 = extract<63:56>(v2056)
  t233 = extract<55:48>(v2056)
  t234 = extract<47:40>(v2056)
  t235 = extract<39:32>(v2056)
  t236 = extract<31:24>(v2056)
  t237 = extract<23:16>(v2056)
  t238 = extract<15:8>(v2056)
  t239 = extract<63:56>(v2051)
  t240 = extract<55:48>(v2051)
  t241 = extract<47:40>(v2051)
  t242 = extract<39:32>(v2051)
  t243 = extract<31:24>(v2051)
  t244 = extract<23:16>(v2051)
  t245 = extract<15:8>(v2051)
  t246 = extract<63:56>(v2053)
  t247 = extract<55:48>(v2053)
  t248 = extract<47:40>(v2053)
  t249 = extract<39:32>(v2053)
  t250 = extract<31:24>(v2053)
  t251 = extract<23:16>(v2053)
  t252 = extract<15:8>(v2053)
  t253 = extract<63:56>(v2055)
  t254 = extract<55:48>(v2055)
  t255 = extract<47:40>(v2055)
  t256 = extract<39:32>(v2055)
  t257 = extract<31:24>(v2055)
  t258 = extract<23:16>(v2055)
  t259 = extract<15:8>(v2055)
  t260 = extract<63:56>(v2057)
  t261 = extract<55:48>(v2057)
  t262 = extract<47:40>(v2057)
  t263 = extract<39:32>(v2057)
  t264 = extract<31:24>(v2057)
  t265 = extract<23:16>(v2057)
  t266 = extract<15:8>(v2057)
  t267 = extract<63:56>(v2403)
  t268 = extract<55:48>(v2403)
  t269 = extract<47:40>(v2403)
  t270 = extract<39:32>(v2403)
  t271 = extract<31:24>(v2403)
  t272 = extract<23:16>(v2403)
  t273 = extract<15:8>(v2403)
  t274 = extract<63:56>(v2059)
  t275 = extract<55:48>(v2059)
  t276 = extract<47:40>(v2059)
  t277 = extract<39:32>(v2059)
  t278 = extract<31:24>(v2059)
  t279 = extract<23:16>(v2059)
  t280 = extract<15:8>(v2059)
  t281 = extract<63:56>(v2049)
  t282 = extract<55:48>(v2049)
  t283 = extract<47:40>(v2049)
  t284 = extract<39:32>(v2049)
  t285 = extract<31:24>(v2049)
  t286 = extract<23:16>(v2049)
  t287 = extract<15:8>(v2049)
  t288 = extract<63:56>(v2983)
  t289 = extract<55:48>(v2983)
  t290 = extract<47:40>(v2983)
  t291 = extract<39:32>(v2983)
  t292 = extract<31:24>(v2983)
  t293 = extract<23:16>(v2983)
  t294 = extract<15:8>(v2983)
  t295 = extract<63:56>(v2998)
  t296 = extract<55:48>(v2998)
  t297 = extract<47:40>(v2998)
  t298 = extract<39:32>(v2998)
  t299 = extract<31:24>(v2998)
  t300 = extract<23:16>(v2998)
  t301 = extract<15:8>(v2998)
  t302 = extract<63:56>(v3011)
  t303 = extract<55:48>(v3011)
  t304 = extract<47:40>(v3011)
  t305 = extract<39:32>(v3011)
  t306 = extract<31:24>(v3011)
  t307 = extract<23:16>(v3011)
  t308 = extract<15:8>(v3011)
  t309 = extract<63:56>(v3037)
  t310 = extract<55:48>(v3037)
  t311 = extract<47:40>(v3037)
  t312 = extract<39:32>(v3037)
  t313 = extract<31:24>(v3037)
  t314 = extract<23:16>(v3037)
  t315 = extract<15:8>(v3037)
  t316 = extract<63:56>(v3063)
  t317 = extract<55:48>(v3063)
  t318 = extract<47:40>(v3063)
  t319 = extract<39:32>(v3063)
  t320 = extract<31:24>(v3063)
  t321 = extract<23:16>(v3063)
  t322 = extract<15:8>(v3063)
  t323 = extract<63:56>(v3076)
  t324 = extract<55:48>(v3076)
  t325 = extract<47:40>(v3076)
  t326 = extract<39:32>(v3076)
  t327 = extract<31:24>(v3076)
  t328 = extract<23:16>(v3076)
  t329 = extract<15:8>(v3076)
  t330 = extract<63:56>(v3089)
  t331 = extract<55:48>(v3089)
  t332 = extract<47:40>(v3089)
  t333 = extract<39:32>(v3089)
  t334 = extract<31:24>(v3089)
  t335 = extract<23:16>(v3089)
  t336 = extract<15:8>(v3089)
  t337 = extract<63:56>(v3102)
  t338 = extract<55:48>(v3102)
  t339 = extract<47:40>(v3102)
  t340 = extract<39:32>(v3102)
  t341 = extract<31:24>(v3102)
  t342 = extract<23:16>(v3102)
  t343 = extract<15:8>(v3102)
  t344 = extract<63:56>(v3115)
  t345 = extract<55:48>(v3115)
  t346 = extract<47:40>(v3115)
  t347 = extract<39:32>(v3115)
  t348 = extract<31:24>(v3115)
  t349 = extract<23:16>(v3115)
  t350 = extract<15:8>(v3115)
  t351 = extract<63:56>(v3564)
  t352 = extract<55:48>(v3564)
  t353 = extract<47:40>(v3564)
  t354 = extract<39:32>(v3564)
  t355 = extract<31:24>(v3564)
  t356 = extract<23:16>(v3564)
  t357 = extract<15:8>(v3564)
  t358 = (v4601 - v4608)
  t359 = (extract<31:0>(v4620) & extract<31:0>(v4548))
  t360 = extract<63:56>(v4623)
  t361 = extract<55:48>(v4623)
  t362 = extract<47:40>(v4623)
  t363 = extract<39:32>(v4623)
  t364 = extract<31:24>(v4622)
  t365 = extract<23:16>(v4622)
  t366 = extract<15:8>(v4622)
  t367 = (v4950 - v4957)
  t368 = extract<63:56>(v5057)
  t369 = extract<55:48>(v5057)
  t370 = extract<47:40>(v5057)
  t371 = extract<39:32>(v5057)
  t372 = extract<31:24>(v5057)
  t373 = extract<23:16>(v5057)
  t374 = extract<15:8>(v5057)
  t375 = extract<31:0>(v5914)
  t376 = (v5920 & 0x1fffffff)
  t377 = extract<31:0>((v4978 + v5914))
  t378 = (v5931 & 0x1fffffff)
  t379 = extract<31:0>(v5966)
  t380 = (v5973 & 0x1fffffff)
  t381 = (v5923 - v5934)
  t382 = (0x5b037ca8 + extract<31:0>(v5999))
  t383 = (extract<31:0>(v5966) + v6001)
  t384 = (0x1fffffff & v6010)
  t385 = (v5976 - v6019)
  t386 = (v6001 & 0x1fffffff)
  t387 = ((((((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0) & ((v6080 == 1) ? 0x1 : 0x0)) | (((~(v6067) & ~(v6071)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6050) + 0x32))
  t388 = zext<?>(v6115)
  t389 = (v6235 - v6242)
  t390 = (v6312 - v6319)
  t391 = (v6389 - v6396)
  t392 = extract<63:56>(v6535)
  t393 = extract<55:48>(v6535)
  t394 = extract<47:40>(v6535)
  t395 = extract<39:32>(v6535)
  t396 = extract<31:24>(v6535)
  t397 = extract<23:16>(v6535)
  t398 = extract<15:8>(v6535)
  t399 = extract<63:56>(v6634)
  t400 = extract<55:48>(v6634)
  t401 = extract<47:40>(v6634)
  t402 = extract<39:32>(v6634)
  t403 = extract<63:56>(v6543)
  t404 = extract<55:48>(v6543)
  t405 = extract<47:40>(v6543)
  t406 = extract<39:32>(v6543)
  t407 = extract<31:24>(v6543)
  t408 = extract<23:16>(v6543)
  t409 = extract<15:8>(v6543)
  t410 = extract<63:56>(v6743)
  t411 = extract<55:48>(v6743)
  t412 = extract<47:40>(v6743)
  t413 = extract<39:32>(v6743)
  t414 = extract<31:24>(v6743)
  t415 = extract<23:16>(v6743)
  t416 = extract<15:8>(v6743)
  t417 = extract<63:56>(v6830)
  t418 = extract<55:48>(v6830)
  t419 = extract<47:40>(v6830)
  t420 = extract<39:32>(v6830)
  t421 = extract<31:24>(v6830)
  t422 = extract<23:16>(v6830)
  t423 = extract<15:8>(v6830)
  t424 = extract<63:56>(v6901)
  t425 = extract<55:48>(v6901)
  t426 = extract<47:40>(v6901)
  t427 = extract<39:32>(v6901)
  t428 = extract<31:24>(v6901)
  t429 = extract<23:16>(v6901)
  t430 = extract<15:8>(v6901)
  t431 = extract<63:56>(v7285)
  t432 = extract<55:48>(v7285)
  t433 = extract<47:40>(v7285)
  t434 = extract<39:32>(v7285)
  t435 = extract<31:24>(v7285)
  t436 = extract<23:16>(v7285)
  t437 = extract<15:8>(v7285)
  t438 = extract<63:56>(v7395)
  t439 = extract<55:48>(v7395)
  t440 = extract<47:40>(v7395)
  t441 = extract<39:32>(v7395)
  t442 = extract<31:24>(v7395)
  t443 = extract<23:16>(v7395)
  t444 = extract<15:8>(v7395)
  t445 = extract<63:56>(v7430)
  t446 = extract<55:48>(v7430)
  t447 = extract<47:40>(v7430)
  t448 = extract<39:32>(v7430)
  t449 = extract<31:24>(v7430)
  t450 = extract<23:16>(v7430)
  t451 = extract<15:8>(v7430)
  t452 = extract<63:56>(v7461)
  t453 = extract<55:48>(v7461)
  t454 = extract<47:40>(v7461)
  t455 = extract<39:32>(v7461)
  t456 = extract<31:24>(v7461)
  t457 = extract<23:16>(v7461)
  t458 = extract<15:8>(v7461)
  t459 = extract<63:56>(v7492)
  t460 = extract<55:48>(v7492)
  t461 = extract<47:40>(v7492)
  t462 = extract<39:32>(v7492)
  t463 = extract<31:24>(v7492)
  t464 = extract<23:16>(v7492)
  t465 = extract<15:8>(v7492)
  t466 = extract<63:56>(v7523)
  t467 = extract<55:48>(v7523)
  t468 = extract<47:40>(v7523)
  t469 = extract<39:32>(v7523)
  t470 = extract<31:24>(v7523)
  t471 = extract<23:16>(v7523)
  t472 = extract<15:8>(v7523)
  t473 = extract<63:56>(v7763)
  t474 = extract<55:48>(v7763)
  t475 = extract<47:40>(v7763)
  t476 = extract<39:32>(v7763)
  t477 = extract<31:24>(v7763)
  t478 = extract<23:16>(v7763)
  t479 = extract<15:8>(v7763)
  t480 = extract<7:0>(v8001)
  t481 = (0x2 * extract<7:0>(v8001))
  t482 = (0x3 * extract<7:0>(v8001))
  t483 = (0x4 * extract<7:0>(v8001))
  t484 = (0x5 * extract<7:0>(v8001))
  t485 = (0x6 * extract<7:0>(v8001))
  t486 = (0x7 * extract<7:0>(v8001))
  t487 = (0x8 * extract<7:0>(v8001))
  t488 = (0x9 * extract<7:0>(v8001))
  t489 = (0xa * extract<7:0>(v8001))
  t490 = (0xb * extract<7:0>(v8001))
  t491 = (0xc * extract<7:0>(v8001))
  t492 = (0xd * extract<7:0>(v8001))
  t493 = (0xe * extract<7:0>(v8001))
  t494 = (0xf * extract<7:0>(v8001))
  t495 = (0x10 * extract<7:0>(v8001))
  t496 = (0x11 * extract<7:0>(v8001))
  t497 = (0x12 * extract<7:0>(v8001))
  t498 = (0x13 * extract<7:0>(v8001))
  t499 = (0x14 * extract<7:0>(v8001))
  t500 = (0x15 * extract<7:0>(v8001))
  t501 = (0x16 * extract<7:0>(v8001))
  t502 = (0x17 * extract<7:0>(v8001))
  t503 = (0x18 * extract<7:0>(v8001))
  t504 = (0x19 * extract<7:0>(v8001))
  t505 = (0x1a * extract<7:0>(v8001))
  t506 = (0x1b * extract<7:0>(v8001))
  t507 = (0x1c * extract<7:0>(v8001))
  t508 = (0x1d * extract<7:0>(v8001))
  t509 = (0x1e * extract<7:0>(v8001))
  t510 = (0x1f * extract<7:0>(v8001))
  t511 = (0x20 * extract<7:0>(v8001))
  t512 = (0x21 * extract<7:0>(v8001))
  t513 = (0x22 * extract<7:0>(v8001))
  t514 = (0x23 * extract<7:0>(v8001))
  t515 = (0x24 * extract<7:0>(v8001))
  t516 = (0x25 * extract<7:0>(v8001))
  t517 = (0x26 * extract<7:0>(v8001))
  t518 = (0x27 * extract<7:0>(v8001))
  t519 = (0x28 * extract<7:0>(v8001))
  t520 = (0x29 * extract<7:0>(v8001))
  t521 = (0x2a * extract<7:0>(v8001))
  t522 = (0x2b * extract<7:0>(v8001))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142bb1841: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141e0b90a: mov rbp, rsp
    rbp = v2770;

    // 0x141e0b914: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x141e0b91c: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141e0b93b: mov rdx, rcx
    rdx = v2807;

    // 0x141e0b972: mov r9, rsi
    r9 = v2866;

    // 0x141e0b979: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x141e0b9b2: mov rdx, rsi
    rdx = v2941;

    // 0x141e0b9b5: or rdx, r9
    rdx = v2954;

    // 0x141e0b9b8: imul rax, rdx
    rax = v2827;

    // 0x141e0b9c2: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141e0b9d0: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141e0b9dc: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x141e0b9eb: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141e0b9f7: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x141e0ba03: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141e0ba0f: mov r11, qword ptr [r12 + 0xf8]
    r11 = v2053;

    // 0x141e0ba1e: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x141e0ba2a: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2057;

    // 0x141e0ba39: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x141e0ba45: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x141e0ba6c: mov r8, rcx
    r8 = v2807;

    // 0x141e0ba7f: imul r9, rdx
    r9 = v3162;

    // 0x141e0baa4: mov r8, rcx
    r8 = v2807;

    // 0x141e0bab7: imul r9, rdx
    r9 = v3224;

    // 0x141e0badc: mov r8, rcx
    r8 = v2807;

    // 0x141e0baef: imul r9, rdx
    r9 = v3286;

    // 0x141e0bb14: mov rdi, rcx
    rdi = v2807;

    // 0x141e0bb27: imul r8, rdx
    r8 = v3348;

    // 0x141e0bb4c: mov rdi, rcx
    rdi = v2807;

    // 0x141e0bb5f: imul r8, rdx
    r8 = v3410;

    // 0x141e0bb84: mov rdi, rcx
    rdi = v2807;

    // 0x141e0bb97: imul r8, rdx
    r8 = v3472;

    // 0x141e0bbbc: mov rdi, rcx
    rdi = v2807;

    // 0x141e0bbcf: imul r8, rdx
    r8 = v3534;

    // 0x141e0bbe3: mov rax, qword ptr [rbp - 0x10]
    rax = v3102;

    // 0x141e0bbf8: mov rsi, rcx
    rsi = v2807;

    // 0x141e0bc0b: imul r15, rdx
    r15 = v3598;

    // 0x141e0bc2d: mov rsi, r13
    rsi = v2794;

    // 0x141e0bc51: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3024;

    // 0x141e0bc8e: sub rcx, rax
    rcx = v3751;

    // 0x141e0bca1: add r12, rax
    r12 = v3777;

    // 0x141e0bca9: add r12, rdx
    r12 = v3785;

    // 0x141e0bcb1: mov r10, qword ptr [rbp - 0x70]
    r10 = v3050;

    // 0x141e0bcb5: mov rsi, r10
    rsi = v3807;

    // 0x141e0bcbb: mov rdx, r10
    rdx = v3807;

    // 0x141e0bccc: mov rdi, r8
    rdi = v3834;

    // 0x141e0bcda: add rdi, r14
    rdi = v3847;

    // 0x141e0bce4: mov rcx, rbx
    rcx = v3859;

    // 0x141e0bceb: add rcx, rdi
    rcx = v3851;

    // 0x141e0bd0b: add rax, rax
    rax = v3898;

    // 0x141e0bd18: add rcx, r11
    rcx = v3913;

    // 0x141e0bd1b: mov r11, rcx
    r11 = v3915;

    // 0x141e0bd1e: sub rcx, rax
    rcx = v3915;

    // 0x141e0bd56: mov r8, r9
    r8 = v3889;

    // 0x141e0bd99: mov r14, qword ptr [rbp - 0x10]
    r14 = v3620;

    // 0x141e0bdaf: mov r11, r8
    r11 = v4155;

    // 0x141e0bdbc: mov r15, qword ptr [rbp - 0x48]
    r15 = v2794;

    // 0x141e0bdc3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3024;

    // 0x141e0bdeb: mov r10, qword ptr [rbp - 0x68]
    r10 = v3115;

    // 0x141e0bdef: mov rdi, r10
    rdi = v4207;

    // 0x141e0bdf2: xor rdi, rsi
    rdi = t1;

    // 0x141e0bdf5: imul rdi, rsi
    rdi = t2;

    // 0x141e0bdf9: mov rcx, rdi
    rcx = v4218;

    // 0x141e0bdfc: shr rcx, 0x3c
    rcx = t3;

    // 0x141e0be00: mov rax, rdi
    rax = v4218;

    // 0x141e0be03: shr rax, 0x20
    rax = t4;

    // 0x141e0be07: shr rax, cl
    rax = t5;

    // 0x141e0be0a: xor rax, rdi
    rax = t6;

    // 0x141e0be17: mov r9, r10
    r9 = v4207;

    // 0x141e0be1a: xor r9, r8
    r9 = t7;

    // 0x141e0be1d: imul r9, r8
    r9 = t8;

    // 0x141e0be21: mov rcx, r9
    rcx = v4265;

    // 0x141e0be24: shr rcx, 0x3c
    rcx = t9;

    // 0x141e0be28: mov rdi, r9
    rdi = v4265;

    // 0x141e0be2b: shr rdi, 0x20
    rdi = t10;

    // 0x141e0be2f: shr rdi, cl
    rdi = t11;

    // 0x141e0be32: imul rax, rsi
    rax = t12;

    // 0x141e0be36: xor rdi, r9
    rdi = t13;

    // 0x141e0be39: imul rdi, r8
    rdi = t14;

    // 0x141e0be3d: xor rdi, rax
    rdi = t15;

    // 0x141e0be4a: mov r8, r10
    r8 = v4207;

    // 0x141e0be4d: mov rbx, r10
    rbx = v4207;

    // 0x141e0be50: xor r8, rsi
    r8 = t16;

    // 0x141e0be53: imul r8, rsi
    r8 = t17;

    // 0x141e0be57: mov rcx, r8
    rcx = v4329;

    // 0x141e0be5a: shr rcx, 0x3c
    rcx = t18;

    // 0x141e0be5e: mov r10, r8
    r10 = v4329;

    // 0x141e0be61: shr r10, 0x20
    r10 = t19;

    // 0x141e0be65: shr r10, cl
    r10 = t20;

    // 0x141e0be72: add r9, rdi
    r9 = t21;

    // 0x141e0be75: xor r10, r8
    r10 = t22;

    // 0x141e0be78: imul r10, rsi
    r10 = t23;

    // 0x141e0be7c: xor r10, rax
    r10 = t24;

    // 0x141e0be89: xor rsi, r10
    rsi = t25;

    // 0x141e0be96: mov r8, rbx
    r8 = v4320;

    // 0x141e0be99: xor r8, rdi
    r8 = t26;

    // 0x141e0be9c: imul r8, rdi
    r8 = t27;

    // 0x141e0bea0: mov rcx, r8
    rcx = v4406;

    // 0x141e0bea3: shr rcx, 0x3c
    rcx = t28;

    // 0x141e0bea7: mov r10, r8
    r10 = v4406;

    // 0x141e0beaa: shr r10, 0x20
    r10 = t29;

    // 0x141e0beae: shr r10, cl
    r10 = t30;

    // 0x141e0beb1: xor r10, r8
    r10 = t31;

    // 0x141e0beb4: imul r10, rdi
    r10 = t32;

    // 0x141e0beb8: xor r10, rax
    r10 = t33;

    // 0x141e0bec5: xor rcx, r10
    rcx = t34;

    // 0x141e0becf: mov rdi, r14
    rdi = v4127;

    // 0x141e0bed5: mov r14, qword ptr [rbp - 0x18]
    r14 = v2911;

    // 0x141e0bedd: add rdi, r11
    rdi = v4162;

    // 0x141e0bee8: mov r11, qword ptr [rbp - 0x78]
    r11 = v3076;

    // 0x141e0beec: sub r11, r13
    r11 = t35;

    // 0x141e0beef: sub r11, rdx
    r11 = v4514;

    // 0x141e0bef9: or rcx, rsi
    rcx = t36;

    // 0x141e0befc: sete dil
    rdi = t37;

    // 0x141e0bf0a: mov r8, rbx
    r8 = v4320;

    // 0x141e0bf0d: xor r8, rsi
    r8 = t38;

    // 0x141e0bf10: imul r8, rsi
    r8 = t39;

    // 0x141e0bf14: mov rcx, r8
    rcx = v4561;

    // 0x141e0bf17: shr rcx, 0x3c
    rcx = t40;

    // 0x141e0bf1b: mov r10, r8
    r10 = v4561;

    // 0x141e0bf1e: shr r10, 0x20
    r10 = t41;

    // 0x141e0bf22: shr r10, cl
    r10 = t42;

    // 0x141e0bf25: xor r10, r8
    r10 = t43;

    // 0x141e0bf28: imul r10, rsi
    r10 = t44;

    // 0x141e0bf2c: xor r10, rax
    r10 = t45;

    // 0x141e0bf41: sete al
    rax = t46;

    // 0x141e0bf44: and eax, edi
    rax = t47;

    // 0x141e0bf46: mov rbx, rax
    rbx = v4623;

    // 0x141e0bf57: mov r10, qword ptr [rbp - 0x58]
    r10 = v3037;

    // 0x141e0bf5b: mov rsi, r10
    rsi = v4645;

    // 0x141e0bf5e: xor rsi, rax
    rsi = t48;

    // 0x141e0bf61: imul rsi, rax
    rsi = t49;

    // 0x141e0bf65: mov rcx, rsi
    rcx = v4656;

    // 0x141e0bf68: shr rcx, 0x3c
    rcx = t50;

    // 0x141e0bf6c: mov r13, rsi
    r13 = v4656;

    // 0x141e0bf6f: shr r13, 0x20
    r13 = t51;

    // 0x141e0bf73: shr r13, cl
    r13 = t52;

    // 0x141e0bf76: xor r13, rsi
    r13 = t53;

    // 0x141e0bf83: mov r8, r10
    r8 = v4645;

    // 0x141e0bf86: xor r8, rdi
    r8 = t54;

    // 0x141e0bf89: imul r8, rdi
    r8 = t55;

    // 0x141e0bf8d: mov rcx, r8
    rcx = v4703;

    // 0x141e0bf90: shr rcx, 0x3c
    rcx = t56;

    // 0x141e0bf94: mov rsi, r8
    rsi = v4703;

    // 0x141e0bf97: shr rsi, 0x20
    rsi = t57;

    // 0x141e0bf9b: shr rsi, cl
    rsi = t58;

    // 0x141e0bf9e: imul r13, rax
    r13 = t59;

    // 0x141e0bfa2: xor rsi, r8
    rsi = t60;

    // 0x141e0bfa5: imul rsi, rdi
    rsi = t61;

    // 0x141e0bfa9: xor rsi, r13
    rsi = t62;

    // 0x141e0bfb6: mov rdi, r10
    rdi = v4645;

    // 0x141e0bfb9: xor rdi, rax
    rdi = t63;

    // 0x141e0bfbc: imul rdi, rax
    rdi = t64;

    // 0x141e0bfc0: mov rcx, rdi
    rcx = v4765;

    // 0x141e0bfc3: shr rcx, 0x3c
    rcx = t65;

    // 0x141e0bfc7: mov r8, rdi
    r8 = v4765;

    // 0x141e0bfca: shr r8, 0x20
    r8 = t66;

    // 0x141e0bfce: shr r8, cl
    r8 = t67;

    // 0x141e0bfdb: xor rcx, rsi
    rcx = t68;

    // 0x141e0bfde: xor r8, rdi
    r8 = t69;

    // 0x141e0bfe1: imul r8, rax
    r8 = t70;

    // 0x141e0bfe5: xor r8, r13
    r8 = t71;

    // 0x141e0bff2: xor rsi, r8
    rsi = t72;

    // 0x141e0bff5: imul r9, rbx
    r9 = t73;

    // 0x141e0c00d: sub rax, r9
    rax = t74;

    // 0x141e0c014: or rsi, rcx
    rsi = t75;

    // 0x141e0c017: sete bl
    rbx = t76;

    // 0x141e0c024: mov rdi, r10
    rdi = v4645;

    // 0x141e0c027: xor rdi, rsi
    rdi = t77;

    // 0x141e0c02a: imul rdi, rsi
    rdi = t78;

    // 0x141e0c02e: mov rcx, rdi
    rcx = v4888;

    // 0x141e0c031: shr rcx, 0x3c
    rcx = t79;

    // 0x141e0c035: mov r8, rdi
    r8 = v4888;

    // 0x141e0c038: shr r8, 0x20
    r8 = t80;

    // 0x141e0c03c: shr r8, cl
    r8 = t81;

    // 0x141e0c049: mov r15, qword ptr [rbp - 0x10]
    r15 = v4489;

    // 0x141e0c051: xor r8, rdi
    r8 = t82;

    // 0x141e0c054: imul r8, rsi
    r8 = t83;

    // 0x141e0c058: and bl, r14b
    rbx = t84;

    // 0x141e0c05b: xor r8, r13
    r8 = t85;

    // 0x141e0c074: lea rcx, [rdx + rcx]
    rcx = v4974;

    // 0x141e0c078: mov r15, qword ptr [r11 + rcx]
    r15 = v3663;

    // 0x141e0c07c: sete sil
    rsi = t86;

    // 0x141e0c080: mov rdi, rsi
    rdi = v4980;

    // 0x141e0c08d: mov rsi, r10
    rsi = v4645;

    // 0x141e0c090: xor rsi, rdx
    rsi = t87;

    // 0x141e0c093: imul rsi, rdx
    rsi = t88;

    // 0x141e0c097: mov rcx, rsi
    rcx = v4995;

    // 0x141e0c09a: shr rcx, 0x3c
    rcx = t89;

    // 0x141e0c09e: mov r8, rsi
    r8 = v4995;

    // 0x141e0c0a1: shr r8, 0x20
    r8 = t90;

    // 0x141e0c0a5: shr r8, cl
    r8 = t91;

    // 0x141e0c0ad: mov r10, rdi
    r10 = v5026;

    // 0x141e0c0b4: xor r8, rsi
    r8 = t92;

    // 0x141e0c0b7: imul r8, rdx
    r8 = t93;

    // 0x141e0c0bb: xor r8, r13
    r8 = t94;

    // 0x141e0c0c5: add rax, r9
    rax = v4830;

    // 0x141e0c0c8: mov rsi, r8
    rsi = v5057;

    // 0x141e0c0cb: sub rsi, rax
    rsi = t95;

    // 0x141e0c0d8: mov r9, r15
    r9 = v4978;

    // 0x141e0c0e2: mov rcx, r9
    rcx = v5104;

    // 0x141e0c0e9: mov rdx, r9
    rdx = v5104;

    // 0x141e0c0fd: add r8, rsi
    r8 = t96;

    // 0x141e0c111: mov rdi, r15
    rdi = v4978;

    // 0x141e0c11b: mov rcx, rdi
    rcx = v5165;

    // 0x141e0c122: mov r9, rdi
    r9 = v5165;

    // 0x141e0c15d: mov r9, r15
    r9 = v4978;

    // 0x141e0c167: mov rcx, r9
    rcx = v5256;

    // 0x141e0c16e: mov r11, r9
    r11 = v5256;

    // 0x141e0c1ad: mov r9, r15
    r9 = v4978;

    // 0x141e0c1b7: mov rcx, r9
    rcx = v5352;

    // 0x141e0c1be: mov r11, r9
    r11 = v5352;

    // 0x141e0c1f6: mov r10, rdi
    r10 = v5443;

    // 0x141e0c203: mov r9, r15
    r9 = v4978;

    // 0x141e0c20d: mov rcx, r9
    rcx = v5458;

    // 0x141e0c214: mov r11, r9
    r11 = v5458;

    // 0x141e0c23a: add r8, rax
    r8 = v5075;

    // 0x141e0c23d: mov rax, r11
    rax = v5518;

    // 0x141e0c240: sub rax, r8
    rax = t97;

    // 0x141e0c24d: add rdx, rax
    rdx = t98;

    // 0x141e0c254: add rdx, r8
    rdx = v5536;

    // 0x141e0c261: mov rdi, r15
    rdi = v4978;

    // 0x141e0c26b: mov rcx, rdi
    rcx = v5587;

    // 0x141e0c272: mov rax, rdi
    rax = v5587;

    // 0x141e0c289: mov r9, r15
    r9 = v4978;

    // 0x141e0c293: mov rcx, r9
    rcx = v5634;

    // 0x141e0c29a: mov rdi, r9
    rdi = v5634;

    // 0x141e0c2bc: mov r8, r15
    r8 = v4978;

    // 0x141e0c2c6: mov rcx, r8
    rcx = v5696;

    // 0x141e0c2cd: mov r9, r8
    r9 = v5696;

    // 0x141e0c2d4: shr r9, cl
    r9 = v5711;

    // 0x141e0c308: mov r8, r15
    r8 = v4978;

    // 0x141e0c312: mov rcx, r8
    rcx = v5779;

    // 0x141e0c319: mov r9, r8
    r9 = v5779;

    // 0x141e0c33a: mov r8, qword ptr [rbp - 0x20]
    r8 = v2866;

    // 0x141e0c341: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2794;

    // 0x141e0c352: sub r10, rdx
    r10 = t99;

    // 0x141e0c377: mov r13, rdi
    r13 = v5839;

    // 0x141e0c387: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2998;

    // 0x141e0c38e: imul rax, r8
    rax = t100;

    // 0x141e0c398: mov r14d, eax
    r14 = t101;

    // 0x141e0c39b: and r14d, r9d
    r14 = t102;

    // 0x141e0c39e: lea ecx, [r15 + rax]
    rcx = t103;

    // 0x141e0c3a2: and ecx, r9d
    rcx = t104;

    // 0x141e0c3a5: mov r11, r15
    r11 = v4978;

    // 0x141e0c3a8: mov rbx, r15
    rbx = v4978;

    // 0x141e0c3b3: mov r15, rax
    r15 = v5914;

    // 0x141e0c3b6: shr r15, 0x1d
    r15 = t105;

    // 0x141e0c3ba: mov r12d, r15d
    r12 = t106;

    // 0x141e0c3bd: and r12d, r9d
    r12 = t107;

    // 0x141e0c3c5: seta dil
    rdi = t108;

    // 0x141e0c3c9: add r11d, edi
    r11 = t109;

    // 0x141e0c3cc: add r15d, r11d
    r15 = t110;

    // 0x141e0c3cf: and r9d, r15d
    r9 = t111;

    // 0x141e0c3d2: shl r15, 0x1d
    r15 = t112;

    // 0x141e0c3d6: or rcx, r15
    rcx = t113;

    // 0x141e0c3d9: mov r14, rbx
    r14 = v5944;

    // 0x141e0c3e0: shr rax, 0x3a
    rax = t114;

    // 0x141e0c3e4: add al, r14b
    rax = t115;

    // 0x141e0c3ea: seta r9b
    r9 = t116;

    // 0x141e0c3f5: sete r11b
    r11 = t117;

    // 0x141e0c3f9: and dil, r11b
    rdi = t118;

    // 0x141e0c3fc: or dil, r9b
    rdi = t119;

    // 0x141e0c3ff: add dil, al
    rdi = t120;

    // 0x141e0c40c: and r14, rcx
    r14 = t121;

    // 0x141e0c40f: movzx eax, dil
    rax = t122;

    // 0x141e0c413: shl rax, 0x3a
    rax = t123;

    // 0x141e0c417: or r14, rax
    r14 = t124;

    // 0x141e0c424: mov r11, r14
    r11 = v6126;

    // 0x141e0c427: xor r11, r9
    r11 = t125;

    // 0x141e0c42a: imul r11, r9
    r11 = t126;

    // 0x141e0c42e: mov rcx, r11
    rcx = v6144;

    // 0x141e0c431: shr rcx, 0x3c
    rcx = t127;

    // 0x141e0c435: mov rdi, r11
    rdi = v6144;

    // 0x141e0c438: shr rdi, 0x20
    rdi = t128;

    // 0x141e0c43c: shr rdi, cl
    rdi = t129;

    // 0x141e0c449: mov r12, r14
    r12 = v6126;

    // 0x141e0c44c: xor r12, r15
    r12 = t130;

    // 0x141e0c44f: imul r12, r15
    r12 = t131;

    // 0x141e0c453: mov rcx, r12
    rcx = v6184;

    // 0x141e0c456: shr rcx, 0x3c
    rcx = t132;

    // 0x141e0c45a: mov rax, r12
    rax = v6184;

    // 0x141e0c45d: shr rax, 0x20
    rax = t133;

    // 0x141e0c461: shr rax, cl
    rax = t134;

    // 0x141e0c464: xor rdi, r11
    rdi = t135;

    // 0x141e0c467: imul rdi, r9
    rdi = t136;

    // 0x141e0c46b: xor rax, r12
    rax = t137;

    // 0x141e0c46e: imul rax, r15
    rax = t138;

    // 0x141e0c472: xor rdi, rax
    rdi = t139;

    // 0x141e0c482: sete dil
    rdi = t140;

    // 0x141e0c490: mov r11, r14
    r11 = v6126;

    // 0x141e0c493: xor r11, r9
    r11 = t141;

    // 0x141e0c496: imul r11, r9
    r11 = t142;

    // 0x141e0c49a: mov rcx, r11
    rcx = v6265;

    // 0x141e0c49d: shr rcx, 0x3c
    rcx = t143;

    // 0x141e0c4a1: mov r15, r11
    r15 = v6265;

    // 0x141e0c4a4: shr r15, 0x20
    r15 = t144;

    // 0x141e0c4a8: shr r15, cl
    r15 = t145;

    // 0x141e0c4ab: xor r15, r11
    r15 = t146;

    // 0x141e0c4ae: imul r15, r9
    r15 = t147;

    // 0x141e0c4b2: and dil, sil
    rdi = t148;

    // 0x141e0c4b5: xor r15, rax
    r15 = t149;

    // 0x141e0c4c5: sete sil
    rsi = t150;

    // 0x141e0c4d3: mov r11, r14
    r11 = v6126;

    // 0x141e0c4d6: xor r11, r9
    r11 = t151;

    // 0x141e0c4d9: imul r11, r9
    r11 = t152;

    // 0x141e0c4dd: mov rcx, r11
    rcx = v6342;

    // 0x141e0c4e0: shr rcx, 0x3c
    rcx = t153;

    // 0x141e0c4e4: mov r15, r11
    r15 = v6342;

    // 0x141e0c4e7: shr r15, 0x20
    r15 = t154;

    // 0x141e0c4eb: shr r15, cl
    r15 = t155;

    // 0x141e0c4ee: xor r15, r11
    r15 = t156;

    // 0x141e0c4f1: imul r15, r9
    r15 = t157;

    // 0x141e0c4f8: xor r15, rax
    r15 = t158;

    // 0x141e0c50d: sete dil
    rdi = t159;

    // 0x141e0c517: mov r9, rdi
    r9 = v6412;

    // 0x141e0c524: xor r14, rsi
    r14 = t160;

    // 0x141e0c527: imul r14, rsi
    r14 = t161;

    // 0x141e0c52b: mov rcx, r14
    rcx = v6430;

    // 0x141e0c52e: shr rcx, 0x3c
    rcx = t162;

    // 0x141e0c532: mov r11, r14
    r11 = v6430;

    // 0x141e0c535: shr r11, 0x20
    r11 = t163;

    // 0x141e0c539: shr r11, cl
    r11 = t164;

    // 0x141e0c53c: xor r11, r14
    r11 = t165;

    // 0x141e0c53f: imul r11, rsi
    r11 = t166;

    // 0x141e0c543: xor r11, rax
    r11 = t167;

    // 0x141e0c546: mov rcx, r11
    rcx = v6470;

    // 0x141e0c549: sub rcx, rdx
    rcx = t168;

    // 0x141e0c54c: sub rcx, r10
    rcx = v6479;

    // 0x141e0c559: add rax, rcx
    rax = t169;

    // 0x141e0c55c: add rdx, qword ptr [rbp - 0x80]
    rdx = t170;

    // 0x141e0c560: add rdx, r10
    rdx = v6505;

    // 0x141e0c56d: add rcx, rdx
    rcx = t171;

    // 0x141e0c574: add rcx, rax
    rcx = v6523;

    // 0x141e0c577: mov rbx, rcx
    rbx = v6535;

    // 0x141e0c588: mov r15, r13
    r15 = v5900;

    // 0x141e0c58e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3024;

    // 0x141e0c592: mov r13, rdi
    r13 = v6567;

    // 0x141e0c598: mov rsi, r13
    rsi = v6571;

    // 0x141e0c5a8: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2983;

    // 0x141e0c5ac: imul rdx, rcx
    rdx = t172;

    // 0x141e0c5ba: add rcx, r14
    rcx = t173;

    // 0x141e0c5bd: add rcx, rsi
    rcx = t174;

    // 0x141e0c5c0: add rdx, rsi
    rdx = t175;

    // 0x141e0c5c3: mov r10, qword ptr [rbp - 0x50]
    r10 = v4836;

    // 0x141e0c5c7: mov rsi, r10
    rsi = v6623;

    // 0x141e0c5ca: or rsi, qword ptr [rbp - 0x60]
    rsi = v4623;

    // 0x141e0c5ce: or rsi, qword ptr [rbp - 0x10]
    rsi = v6627;

    // 0x141e0c5d6: imul rsi, rcx
    rsi = t176;

    // 0x141e0c5da: sub rdx, rsi
    rdx = t177;

    // 0x141e0c5dd: add rdx, r14
    rdx = t178;

    // 0x141e0c5e0: sub rcx, rsi
    rcx = t179;

    // 0x141e0c5e6: add rax, rsi
    rax = t180;

    // 0x141e0c5ee: sub rcx, rdx
    rcx = v6672;

    // 0x141e0c5f1: add rax, rdx
    rax = v6688;

    // 0x141e0c5fe: add rdx, rax
    rdx = t181;

    // 0x141e0c601: mov rdi, r9
    rdi = v6419;

    // 0x141e0c604: mov r14, r9
    r14 = v6419;

    // 0x141e0c607: mov rax, qword ptr [rbp - 0x38]
    rax = v5858;

    // 0x141e0c60b: or r14, rax
    r14 = v6730;

    // 0x141e0c612: add rdx, rcx
    rdx = v6718;

    // 0x141e0c615: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2673;

    // 0x141e0c623: mov rbx, r9
    rbx = v6751;

    // 0x141e0c638: add rcx, r8
    rcx = v5912;

    // 0x141e0c645: imul rdx, r8
    rdx = t182;

    // 0x141e0c657: add rsi, rdx
    rsi = v6797;

    // 0x141e0c665: add rsi, rcx
    rsi = v6787;

    // 0x141e0c676: mov rcx, r15
    rcx = v6558;

    // 0x141e0c689: or r15, rdi
    r15 = v6871;

    // 0x141e0c696: imul rcx, r15
    rcx = v6885;

    // 0x141e0c6a7: imul rdx, qword ptr [rbp - 0xe0]
    rdx = v3011;

    // 0x141e0c6d1: mov r9, qword ptr [rbp - 0xd8]
    r9 = v2792;

    // 0x141e0c6dc: sub rdx, rsi
    rdx = v6934;

    // 0x141e0c6e9: mov rax, qword ptr [rbp - 0x40]
    rax = v4978;

    // 0x141e0c6ed: mov r10, rax
    r10 = v6948;

    // 0x141e0c6f7: mov rcx, r10
    rcx = v6959;

    // 0x141e0c6fe: mov r12, r10
    r12 = v6959;

    // 0x141e0c72d: mov rcx, rax
    rcx = v7018;

    // 0x141e0c734: mov rdx, rax
    rdx = v7018;

    // 0x141e0c76c: mov rax, r9
    rax = v6932;

    // 0x141e0c77e: mov rcx, r9
    rcx = v6932;

    // 0x141e0c7a3: add r8, rsi
    r8 = v6926;

    // 0x141e0c7a6: add r9, r8
    r9 = v6932;

    // 0x141e0c7ac: mov r10, qword ptr [rbp - 0x18]
    r10 = v5489;

    // 0x141e0c7b4: add r9, rcx
    r9 = v7168;

    // 0x141e0c7b7: add rcx, r8
    rcx = v7160;

    // 0x141e0c7c1: add rcx, r9
    rcx = v7190;

    // 0x141e0c7cb: mov rax, qword ptr [rbp - 0xa0]
    rax = v5319;

    // 0x141e0c7d9: or rax, qword ptr [rbp - 0xa8]
    rax = v7239;

    // 0x141e0c7e7: or rax, r14
    rax = v7253;

    // 0x141e0c7ea: mov rcx, rax
    rcx = v7260;

    // 0x141e0c7f7: imul rax, rcx
    rax = v7269;

    // 0x141e0c808: imul rcx, qword ptr [rbp - 0x58]
    rcx = v3037;

    // 0x141e0c81e: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3050;

    // 0x141e0c826: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4162;

    // 0x141e0c830: imul rcx, qword ptr [rbp - 0x30]
    rcx = t183;

    // 0x141e0c835: add rcx, rsi
    rcx = t184;

    // 0x141e0c853: sub rdx, rcx
    rdx = t185;

    // 0x141e0c860: add rsi, rdx
    rsi = t186;

    // 0x141e0c867: sub rax, rcx
    rax = t187;

    // 0x141e0c86a: add rcx, rsi
    rcx = v7322;

    // 0x141e0c86d: sub rax, rsi
    rax = v7367;

    // 0x141e0c874: add rax, rcx
    rax = v7375;

    // 0x141e0c888: imul rax, r15
    rax = v7414;

    // 0x141e0c899: imul rcx, qword ptr [rbp - 0xf8]
    rcx = v3063;

    // 0x141e0c8a8: mov rax, qword ptr [rbp - 0x78]
    rax = v3076;

    // 0x141e0c8ac: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4978;

    // 0x141e0c8b0: sub rcx, rax
    rcx = t188;

    // 0x141e0c8b7: add rcx, rax
    rcx = v7445;

    // 0x141e0c8cb: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3089;

    // 0x141e0c8d2: imul rax, rcx
    rax = t189;

    // 0x141e0c8da: add rax, rcx
    rax = v7482;

    // 0x141e0c8ee: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3115;

    // 0x141e0c8f2: imul rax, rcx
    rax = t190;

    // 0x141e0c8fa: add rax, rcx
    rax = v7513;

    // 0x141e0c904: mov rcx, r13
    rcx = v6571;

    // 0x141e0c907: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2881;

    // 0x141e0c91b: mov r8, qword ptr [rbp - 0x10]
    r8 = v5026;

    // 0x141e0c923: sub r13, rdx
    r13 = v6571;

    // 0x141e0c93e: sub r13, rax
    r13 = v7570;

    // 0x141e0c94e: add rax, rdx
    rax = v7566;

    // 0x141e0c951: mov r15, qword ptr [rbp - 0x38]
    r15 = v5858;

    // 0x141e0c959: sub rcx, rax
    rcx = v7546;

    // 0x141e0c95c: sub rcx, rsi
    rcx = v7632;

    // 0x141e0c96c: mov r14, qword ptr [rbp - 0x28]
    r14 = v3024;

    // 0x141e0c970: add rax, rdi
    rax = v7544;

    // 0x141e0c976: add rax, rsi
    rax = v7668;

    // 0x141e0c986: mov r9, qword ptr [rbp - 0x90]
    r9 = v6726;

    // 0x141e0c991: add rcx, rdx
    rcx = v7686;

    // 0x141e0c99b: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5057;

    // 0x141e0c9a2: sub r11, rcx
    r11 = t191;

    // 0x141e0c9af: add rax, r11
    rax = t192;

    // 0x141e0c9b2: add rcx, rdi
    rcx = t193;

    // 0x141e0c9b5: mov rdx, rcx
    rdx = v7739;

    // 0x141e0c9c2: add rcx, rdx
    rcx = t194;

    // 0x141e0c9c9: add rcx, rax
    rcx = v7751;

    // 0x141e0c9dd: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4623;

    // 0x141e0c9e1: imul rax, rcx
    rax = t195;

    // 0x141e0c9ef: imul rdx, rcx
    rdx = t196;

    // 0x141e0c9fd: add rcx, rdx
    rcx = t197;

    // 0x141e0ca05: sub rdx, rcx
    rdx = v7792;

    // 0x141e0ca12: add rsi, rdx
    rsi = t198;

    // 0x141e0ca19: or r10, r15
    r10 = v7626;

    // 0x141e0ca1c: sub rdx, rsi
    rdx = v7810;

    // 0x141e0ca29: add rdi, rdx
    rdi = t199;

    // 0x141e0ca30: sub rdx, rdi
    rdx = v7839;

    // 0x141e0ca3d: add r8, rdx
    r8 = t200;

    // 0x141e0ca44: add rax, r14
    rax = t201;

    // 0x141e0ca47: add rax, rcx
    rax = v7883;

    // 0x141e0ca4a: add rax, rsi
    rax = v7891;

    // 0x141e0ca4d: add rax, rdi
    rax = v7899;

    // 0x141e0ca50: add rax, r8
    rax = v7907;

    // 0x141e0ca53: add rax, qword ptr [rbp - 0x20]
    rax = t202;

    // 0x141e0ca61: add rcx, rax
    rcx = t203;

    // 0x141e0ca64: mov r12, rbx
    r12 = v6775;

    // 0x141e0ca6e: pop rbp
    rbp = v2057;

    // 0x1403e37ca: mov rsp, r12
    rsp = v7941;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6743;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6830;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6901;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7285;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7395;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7430;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7461;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7492;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7523;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e37da: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t204;
    *(uint8_t*)0x7fff001fee4e = t205;
    *(uint8_t*)0x7fff001fee4d = t206;
    *(uint8_t*)0x7fff001fee4c = t207;
    *(uint8_t*)0x7fff001fee4b = t208;
    *(uint8_t*)0x7fff001fee4a = t209;
    *(uint8_t*)0x7fff001fee49 = t210;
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
    *(uint8_t*)0x7fff001fee77 = t211;
    *(uint8_t*)0x7fff001fee76 = t212;
    *(uint8_t*)0x7fff001fee75 = t213;
    *(uint8_t*)0x7fff001fee74 = t214;
    *(uint8_t*)0x7fff001fee73 = t215;
    *(uint8_t*)0x7fff001fee72 = t216;
    *(uint8_t*)0x7fff001fee71 = t217;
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
    *(uint8_t*)0x7fff001fee97 = t218;
    *(uint8_t*)0x7fff001fee96 = t219;
    *(uint8_t*)0x7fff001fee95 = t220;
    *(uint8_t*)0x7fff001fee94 = t221;
    *(uint8_t*)0x7fff001fee93 = t222;
    *(uint8_t*)0x7fff001fee92 = t223;
    *(uint8_t*)0x7fff001fee91 = t224;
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
    *(uint8_t*)0x7fff001feecf = t225;
    *(uint8_t*)0x7fff001feece = t226;
    *(uint8_t*)0x7fff001feecd = t227;
    *(uint8_t*)0x7fff001feecc = t228;
    *(uint8_t*)0x7fff001feecb = t229;
    *(uint8_t*)0x7fff001feeca = t230;
    *(uint8_t*)0x7fff001feec9 = t231;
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
    *(uint8_t*)0x7fff001fee27 = t232;
    *(uint8_t*)0x7fff001fee26 = t233;
    *(uint8_t*)0x7fff001fee25 = t234;
    *(uint8_t*)0x7fff001fee24 = t235;
    *(uint8_t*)0x7fff001fee23 = t236;
    *(uint8_t*)0x7fff001fee22 = t237;
    *(uint8_t*)0x7fff001fee21 = t238;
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
    *(uint8_t*)0x7fff001fef2f = t239;
    *(uint8_t*)0x7fff001fef2e = t240;
    *(uint8_t*)0x7fff001fef2d = t241;
    *(uint8_t*)0x7fff001fef2c = t242;
    *(uint8_t*)0x7fff001fef2b = t243;
    *(uint8_t*)0x7fff001fef2a = t244;
    *(uint8_t*)0x7fff001fef29 = t245;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t246;
    *(uint8_t*)0x7fff001fef3e = t247;
    *(uint8_t*)0x7fff001fef3d = t248;
    *(uint8_t*)0x7fff001fef3c = t249;
    *(uint8_t*)0x7fff001fef3b = t250;
    *(uint8_t*)0x7fff001fef3a = t251;
    *(uint8_t*)0x7fff001fef39 = t252;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t253;
    *(uint8_t*)0x7fff001fef46 = t254;
    *(uint8_t*)0x7fff001fef45 = t255;
    *(uint8_t*)0x7fff001fef44 = t256;
    *(uint8_t*)0x7fff001fef43 = t257;
    *(uint8_t*)0x7fff001fef42 = t258;
    *(uint8_t*)0x7fff001fef41 = t259;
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
    *(uint8_t*)0x7fff001fef67 = t260;
    *(uint8_t*)0x7fff001fef66 = t261;
    *(uint8_t*)0x7fff001fef65 = t262;
    *(uint8_t*)0x7fff001fef64 = t263;
    *(uint8_t*)0x7fff001fef63 = t264;
    *(uint8_t*)0x7fff001fef62 = t265;
    *(uint8_t*)0x7fff001fef61 = t266;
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
    *(uint8_t*)0x7fff001fef97 = t267;
    *(uint8_t*)0x7fff001fef96 = t268;
    *(uint8_t*)0x7fff001fef95 = t269;
    *(uint8_t*)0x7fff001fef94 = t270;
    *(uint8_t*)0x7fff001fef93 = t271;
    *(uint8_t*)0x7fff001fef92 = t272;
    *(uint8_t*)0x7fff001fef91 = t273;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t274;
    *(uint8_t*)0x7fff001fef9e = t275;
    *(uint8_t*)0x7fff001fef9d = t276;
    *(uint8_t*)0x7fff001fef9c = t277;
    *(uint8_t*)0x7fff001fef9b = t278;
    *(uint8_t*)0x7fff001fef9a = t279;
    *(uint8_t*)0x7fff001fef99 = t280;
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
    *(uint8_t*)0x7fff001fefb7 = t281;
    *(uint8_t*)0x7fff001fefb6 = t282;
    *(uint8_t*)0x7fff001fefb5 = t283;
    *(uint8_t*)0x7fff001fefb4 = t284;
    *(uint8_t*)0x7fff001fefb3 = t285;
    *(uint8_t*)0x7fff001fefb2 = t286;
    *(uint8_t*)0x7fff001fefb1 = t287;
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

    // 0x14043be1b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142bb1852: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142bb1863: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141e0b909: push rbp
    *(uint8_t*)0x7fff001fee37 = t260;
    *(uint8_t*)0x7fff001fee36 = t261;
    *(uint8_t*)0x7fff001fee35 = t262;
    *(uint8_t*)0x7fff001fee34 = t263;
    *(uint8_t*)0x7fff001fee33 = t264;
    *(uint8_t*)0x7fff001fee32 = t265;
    *(uint8_t*)0x7fff001fee31 = t266;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141e0b958: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x7179117c292ad93f;

    // 0x141e0b95b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141e0b96b: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x7179117c292ad940;

    // 0x141e0b975: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2866;

    // 0x141e0b97d: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0xc2;
    *(uint8_t*)0x7fff001fedb6 = 0x61;
    *(uint8_t*)0x7fff001fedb5 = 0xda;
    *(uint8_t*)0x7fff001fedb4 = 0x5d;
    *(uint8_t*)0x7fff001fedb3 = 0xec;
    *(uint8_t*)0x7fff001fedb2 = 0x78;
    *(uint8_t*)0x7fff001fedb1 = 0x4a;
    *(uint64_t*)0x7fff001fedb0 = v2881;

    // 0x141e0b98d: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xe57376f75a78ccfa;

    // 0x141e0b994: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2911;

    // 0x141e0b9a4: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xe57376f75a78ccf9;

    // 0x141e0b9ab: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2941;

    // 0x141e0b9c7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t288;
    *(uint8_t*)0x7fff001fee06 = t289;
    *(uint8_t*)0x7fff001fee05 = t290;
    *(uint8_t*)0x7fff001fee04 = t291;
    *(uint8_t*)0x7fff001fee03 = t292;
    *(uint8_t*)0x7fff001fee02 = t293;
    *(uint8_t*)0x7fff001fee01 = t294;
    *(uint64_t*)0x7fff001fee00 = v2983;

    // 0x141e0b9d5: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t295;
    *(uint8_t*)0x7fff001fed7e = t296;
    *(uint8_t*)0x7fff001fed7d = t297;
    *(uint8_t*)0x7fff001fed7c = t298;
    *(uint8_t*)0x7fff001fed7b = t299;
    *(uint8_t*)0x7fff001fed7a = t300;
    *(uint8_t*)0x7fff001fed79 = t301;
    *(uint64_t*)0x7fff001fed78 = v2998;

    // 0x141e0b9e4: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t302;
    *(uint8_t*)0x7fff001fed56 = t303;
    *(uint8_t*)0x7fff001fed55 = t304;
    *(uint8_t*)0x7fff001fed54 = t305;
    *(uint8_t*)0x7fff001fed53 = t306;
    *(uint8_t*)0x7fff001fed52 = t307;
    *(uint8_t*)0x7fff001fed51 = t308;
    *(uint64_t*)0x7fff001fed50 = v3011;

    // 0x141e0b9f3: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0x40;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x3d;
    *(uint64_t*)0x7fff001fee08 = v3024;

    // 0x141e0b9ff: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t309;
    *(uint8_t*)0x7fff001fedde = t310;
    *(uint8_t*)0x7fff001feddd = t311;
    *(uint8_t*)0x7fff001feddc = t312;
    *(uint8_t*)0x7fff001feddb = t313;
    *(uint8_t*)0x7fff001fedda = t314;
    *(uint8_t*)0x7fff001fedd9 = t315;
    *(uint64_t*)0x7fff001fedd8 = v3037;

    // 0x141e0ba0b: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3050;

    // 0x141e0ba17: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t316;
    *(uint8_t*)0x7fff001fed3e = t317;
    *(uint8_t*)0x7fff001fed3d = t318;
    *(uint8_t*)0x7fff001fed3c = t319;
    *(uint8_t*)0x7fff001fed3b = t320;
    *(uint8_t*)0x7fff001fed3a = t321;
    *(uint8_t*)0x7fff001fed39 = t322;
    *(uint64_t*)0x7fff001fed38 = v3063;

    // 0x141e0ba26: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t323;
    *(uint8_t*)0x7fff001fedbe = t324;
    *(uint8_t*)0x7fff001fedbd = t325;
    *(uint8_t*)0x7fff001fedbc = t326;
    *(uint8_t*)0x7fff001fedbb = t327;
    *(uint8_t*)0x7fff001fedba = t328;
    *(uint8_t*)0x7fff001fedb9 = t329;
    *(uint64_t*)0x7fff001fedb8 = v3076;

    // 0x141e0ba32: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t330;
    *(uint8_t*)0x7fff001fed4e = t331;
    *(uint8_t*)0x7fff001fed4d = t332;
    *(uint8_t*)0x7fff001fed4c = t333;
    *(uint8_t*)0x7fff001fed4b = t334;
    *(uint8_t*)0x7fff001fed4a = t335;
    *(uint8_t*)0x7fff001fed49 = t336;
    *(uint64_t*)0x7fff001fed48 = v3089;

    // 0x141e0ba41: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t337;
    *(uint8_t*)0x7fff001fee26 = t338;
    *(uint8_t*)0x7fff001fee25 = t339;
    *(uint8_t*)0x7fff001fee24 = t340;
    *(uint8_t*)0x7fff001fee23 = t341;
    *(uint8_t*)0x7fff001fee22 = t342;
    *(uint8_t*)0x7fff001fee21 = t343;
    *(uint64_t*)0x7fff001fee20 = v3102;

    // 0x141e0ba4d: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t344;
    *(uint8_t*)0x7fff001fedce = t345;
    *(uint8_t*)0x7fff001fedcd = t346;
    *(uint8_t*)0x7fff001fedcc = t347;
    *(uint8_t*)0x7fff001fedcb = t348;
    *(uint8_t*)0x7fff001fedca = t349;
    *(uint8_t*)0x7fff001fedc9 = t350;
    *(uint64_t*)0x7fff001fedc8 = v3115;

    // 0x141e0ba5b: mov qword ptr [rdi + r8], r9
    *(uint8_t*)0x7fff001fedaf = t323;
    *(uint8_t*)0x7fff001fedae = t324;
    *(uint8_t*)0x7fff001fedad = t325;
    *(uint8_t*)0x7fff001fedac = t326;
    *(uint8_t*)0x7fff001fedab = t327;
    *(uint8_t*)0x7fff001fedaa = t328;
    *(uint8_t*)0x7fff001feda9 = t329;
    *(uint64_t*)0x7fff001feda8 = v3076;

    // 0x141e0ba93: mov qword ptr [r8 + rdi], rax
    *(uint8_t*)0x7fff001fedaf = t295;
    *(uint8_t*)0x7fff001fedae = t296;
    *(uint8_t*)0x7fff001fedad = t297;
    *(uint8_t*)0x7fff001fedac = t298;
    *(uint8_t*)0x7fff001fedab = t299;
    *(uint8_t*)0x7fff001fedaa = t300;
    *(uint8_t*)0x7fff001feda9 = t301;
    *(uint64_t*)0x7fff001feda8 = v2998;

    // 0x141e0bacb: mov qword ptr [r8 + rdi], r11
    *(uint8_t*)0x7fff001fedaf = t316;
    *(uint8_t*)0x7fff001fedae = t317;
    *(uint8_t*)0x7fff001fedad = t318;
    *(uint8_t*)0x7fff001fedac = t319;
    *(uint8_t*)0x7fff001fedab = t320;
    *(uint8_t*)0x7fff001fedaa = t321;
    *(uint8_t*)0x7fff001feda9 = t322;
    *(uint64_t*)0x7fff001feda8 = v3063;

    // 0x141e0bb03: mov qword ptr [r8 + rdi], rsi
    *(uint64_t*)0x7fff001feda8 = v2996;

    // 0x141e0bb3b: mov qword ptr [rdi + rsi], r15
    *(uint8_t*)0x7fff001fedaf = t302;
    *(uint8_t*)0x7fff001fedae = t303;
    *(uint8_t*)0x7fff001fedad = t304;
    *(uint8_t*)0x7fff001fedac = t305;
    *(uint8_t*)0x7fff001fedab = t306;
    *(uint8_t*)0x7fff001fedaa = t307;
    *(uint8_t*)0x7fff001feda9 = t308;
    *(uint64_t*)0x7fff001feda8 = v3011;

    // 0x141e0bb73: mov qword ptr [rdi + rsi], r10
    *(uint8_t*)0x7fff001fedaf = t344;
    *(uint8_t*)0x7fff001fedae = t345;
    *(uint8_t*)0x7fff001fedad = t346;
    *(uint8_t*)0x7fff001fedac = t347;
    *(uint8_t*)0x7fff001fedab = t348;
    *(uint8_t*)0x7fff001fedaa = t349;
    *(uint8_t*)0x7fff001feda9 = t350;
    *(uint64_t*)0x7fff001feda8 = v3115;

    // 0x141e0bbab: mov qword ptr [rdi + rsi], rbx
    *(uint8_t*)0x7fff001fedaf = t330;
    *(uint8_t*)0x7fff001fedae = t331;
    *(uint8_t*)0x7fff001fedad = t332;
    *(uint8_t*)0x7fff001fedac = t333;
    *(uint8_t*)0x7fff001fedab = t334;
    *(uint8_t*)0x7fff001fedaa = t335;
    *(uint8_t*)0x7fff001feda9 = t336;
    *(uint64_t*)0x7fff001feda8 = v3089;

    // 0x141e0bbe7: mov qword ptr [rdi + rsi], rax
    *(uint8_t*)0x7fff001fedaf = t351;
    *(uint8_t*)0x7fff001fedae = t352;
    *(uint8_t*)0x7fff001fedad = t353;
    *(uint8_t*)0x7fff001fedac = t354;
    *(uint8_t*)0x7fff001fedab = t355;
    *(uint8_t*)0x7fff001fedaa = t356;
    *(uint8_t*)0x7fff001feda9 = t357;
    *(uint64_t*)0x7fff001feda8 = v3564;

    // 0x141e0bc1f: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3620;

    // 0x141e0bc30: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x52;
    *(uint8_t*)0x7fff001fedee = 0x81;
    *(uint8_t*)0x7fff001feded = 0xd0;
    *(uint8_t*)0x7fff001fedec = 0x96;
    *(uint8_t*)0x7fff001fedeb = 0xb1;
    *(uint8_t*)0x7fff001fedea = 0x7;
    *(uint8_t*)0x7fff001fede9 = 0x64;
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x141e0bc58: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x141e0bc62: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x141e0bd5f: cmp r14, rdi
    *(bytes<0>*)<sym> = v3847;

    // 0x141e0bd65: cmp r9, rdi
    *(bytes<0>*)<sym> = v3889;

    // 0x141e0bd8a: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e0bd93: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e0bd9d: mov qword ptr [r15 + r14], r13
    *(uint8_t*)0x7fff001fedaf = 0xcb;
    *(uint8_t*)0x7fff001fedae = 0x60;
    *(uint8_t*)0x7fff001fedad = 0x6f;
    *(uint8_t*)0x7fff001fedac = 0x95;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x20;
    *(uint8_t*)0x7fff001feda9 = 0x94;
    *(uint64_t*)0x7fff001feda8 = v3663;

    // 0x141e0bec8: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0xb9;
    *(uint8_t*)0x7fff001fed6e = 0x14;
    *(uint8_t*)0x7fff001fed6d = 0x61;
    *(uint8_t*)0x7fff001fed6c = 0x89;
    *(uint8_t*)0x7fff001fed6b = 0xb3;
    *(uint8_t*)0x7fff001fed6a = 0x63;
    *(uint8_t*)0x7fff001fed69 = 0xb;
    *(uint64_t*)0x7fff001fed68 = v4162;

    // 0x141e0bee0: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4489;

    // 0x141e0bf39: cmp r10, rax
    *(bytes<0>*)<sym> = t358;

    // 0x141e0bf44: and eax, edi
    *(bytes<0>*)<sym> = t359;

    // 0x141e0bf49: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t360;
    *(uint8_t*)0x7fff001fedd6 = t361;
    *(uint8_t*)0x7fff001fedd5 = t362;
    *(uint8_t*)0x7fff001fedd4 = t363;
    *(uint8_t*)0x7fff001fedd3 = t364;
    *(uint8_t*)0x7fff001fedd2 = t365;
    *(uint8_t*)0x7fff001fedd1 = t366;
    *(uint64_t*)0x7fff001fedd0 = v4623;

    // 0x141e0bfff: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4836;

    // 0x141e0c04d: mov qword ptr [rcx + r12], r15
    *(uint8_t*)0x7fff001ff00f = 0xb9;
    *(uint8_t*)0x7fff001ff00e = 0x14;
    *(uint8_t*)0x7fff001ff00d = 0x61;
    *(uint8_t*)0x7fff001ff00c = 0x89;
    *(uint8_t*)0x7fff001ff00b = 0xb3;
    *(uint8_t*)0x7fff001ff00a = 0x63;
    *(uint8_t*)0x7fff001ff009 = 0xb;
    *(uint64_t*)0x7fff001ff008 = v4919;

    // 0x141e0c06a: cmp r8, rcx
    *(bytes<0>*)<sym> = t367;

    // 0x141e0c0b0: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5026;

    // 0x141e0c0be: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t368;
    *(uint8_t*)0x7fff001fed76 = t369;
    *(uint8_t*)0x7fff001fed75 = t370;
    *(uint8_t*)0x7fff001fed74 = t371;
    *(uint8_t*)0x7fff001fed73 = t372;
    *(uint8_t*)0x7fff001fed72 = t373;
    *(uint8_t*)0x7fff001fed71 = t374;
    *(uint64_t*)0x7fff001fed70 = v5057;

    // 0x141e0c14c: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5232;

    // 0x141e0c195: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5319;

    // 0x141e0c1e4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1d7cc2f4f8763453;

    // 0x141e0c1eb: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5430;

    // 0x141e0c225: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5489;

    // 0x141e0c233: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0xc9;
    *(uint8_t*)0x7fff001fed86 = 0x52;
    *(uint8_t*)0x7fff001fed85 = 0xdc;
    *(uint8_t*)0x7fff001fed84 = 0xe4;
    *(uint8_t*)0x7fff001fed83 = 0xdc;
    *(uint8_t*)0x7fff001fed82 = 0x33;
    *(uint8_t*)0x7fff001fed81 = 0x21;
    *(uint64_t*)0x7fff001fed80 = v5518;

    // 0x141e0c358: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5858;

    // 0x141e0c398: mov r14d, eax
    *(bytes<0>*)<sym> = t375;

    // 0x141e0c39b: and r14d, r9d
    *(bytes<0>*)<sym> = t376;

    // 0x141e0c39e: lea ecx, [r15 + rax]
    *(bytes<0>*)<sym> = t377;

    // 0x141e0c3a2: and ecx, r9d
    *(bytes<0>*)<sym> = t378;

    // 0x141e0c3ab: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0xcb;
    *(uint8_t*)0x7fff001fedf6 = 0x60;
    *(uint8_t*)0x7fff001fedf5 = 0x6f;
    *(uint8_t*)0x7fff001fedf4 = 0x95;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x20;
    *(uint8_t*)0x7fff001fedf1 = 0x94;
    *(uint64_t*)0x7fff001fedf0 = v4978;

    // 0x141e0c3ba: mov r12d, r15d
    *(bytes<0>*)<sym> = t379;

    // 0x141e0c3bd: and r12d, r9d
    *(bytes<0>*)<sym> = t380;

    // 0x141e0c3c2: cmp r14d, ecx
    *(bytes<0>*)<sym> = t381;

    // 0x141e0c3c9: add r11d, edi
    *(bytes<0>*)<sym> = t382;

    // 0x141e0c3cc: add r15d, r11d
    *(bytes<0>*)<sym> = t383;

    // 0x141e0c3cf: and r9d, r15d
    *(bytes<0>*)<sym> = t384;

    // 0x141e0c3e7: cmp r12d, r9d
    *(bytes<0>*)<sym> = t385;

    // 0x141e0c3ee: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = t386;

    // 0x141e0c40f: movzx eax, dil
    *(bytes<0>*)<sym> = t387;
    *(bytes<0>*)<sym> = t388;

    // 0x141e0c47f: cmp rdi, rcx
    *(bytes<0>*)<sym> = t389;

    // 0x141e0c4c2: cmp r15, rcx
    *(bytes<0>*)<sym> = t390;

    // 0x141e0c505: cmp r15, rcx
    *(bytes<0>*)<sym> = t391;

    // 0x141e0c57a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t392;
    *(uint8_t*)0x7fff001fee16 = t393;
    *(uint8_t*)0x7fff001fee15 = t394;
    *(uint8_t*)0x7fff001fee14 = t395;
    *(uint8_t*)0x7fff001fee13 = t396;
    *(uint8_t*)0x7fff001fee12 = t397;
    *(uint8_t*)0x7fff001fee11 = t398;
    *(uint64_t*)0x7fff001fee10 = v6535;

    // 0x141e0c5d2: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t399;
    *(uint8_t*)0x7fff001fee06 = t400;
    *(uint8_t*)0x7fff001fee05 = t401;
    *(uint8_t*)0x7fff001fee04 = t402;
    *(uint8_t*)0x7fff001fee03 = t364;
    *(uint8_t*)0x7fff001fee02 = t365;
    *(uint8_t*)0x7fff001fee01 = t366;
    *(uint64_t*)0x7fff001fee00 = v6634;

    // 0x141e0c61c: mov qword ptr [r9], rbx
    *(uint8_t*)0x7fff001fee47 = t403;
    *(uint8_t*)0x7fff001fee46 = t404;
    *(uint8_t*)0x7fff001fee45 = t405;
    *(uint8_t*)0x7fff001fee44 = t406;
    *(uint8_t*)0x7fff001fee43 = t407;
    *(uint8_t*)0x7fff001fee42 = t408;
    *(uint8_t*)0x7fff001fee41 = t409;
    *(uint64_t*)0x7fff001fee40 = v6543;

    // 0x141e0c61f: mov qword ptr [r9 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t410;
    *(uint8_t*)0x7fff001fee4e = t411;
    *(uint8_t*)0x7fff001fee4d = t412;
    *(uint8_t*)0x7fff001fee4c = t413;
    *(uint8_t*)0x7fff001fee4b = t414;
    *(uint8_t*)0x7fff001fee4a = t415;
    *(uint8_t*)0x7fff001fee49 = t416;
    *(uint64_t*)0x7fff001fee48 = v6743;

    // 0x141e0c65e: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6726;

    // 0x141e0c668: mov qword ptr [r9 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t417;
    *(uint8_t*)0x7fff001fee96 = t418;
    *(uint8_t*)0x7fff001fee95 = t419;
    *(uint8_t*)0x7fff001fee94 = t420;
    *(uint8_t*)0x7fff001fee93 = t421;
    *(uint8_t*)0x7fff001fee92 = t422;
    *(uint8_t*)0x7fff001fee91 = t423;
    *(uint64_t*)0x7fff001fee90 = v6830;

    // 0x141e0c6af: mov qword ptr [r9 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t424;
    *(uint8_t*)0x7fff001feece = t425;
    *(uint8_t*)0x7fff001feecd = t426;
    *(uint8_t*)0x7fff001feecc = t427;
    *(uint8_t*)0x7fff001feecb = t428;
    *(uint8_t*)0x7fff001feeca = t429;
    *(uint8_t*)0x7fff001feec9 = t430;
    *(uint64_t*)0x7fff001feec8 = v6901;

    // 0x141e0c789: cmp r12, rax
    *(bytes<0>*)<sym> = 0xffffffff45a72a73;

    // 0x141e0c7c4: mov qword ptr [rbx + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7218;

    // 0x141e0c80d: mov qword ptr [rbx + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t431;
    *(uint8_t*)0x7fff001fef2e = t432;
    *(uint8_t*)0x7fff001fef2d = t433;
    *(uint8_t*)0x7fff001fef2c = t434;
    *(uint8_t*)0x7fff001fef2b = t435;
    *(uint8_t*)0x7fff001fef2a = t436;
    *(uint8_t*)0x7fff001fef29 = t437;
    *(uint64_t*)0x7fff001fef28 = v7285;

    // 0x141e0c877: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t438;
    *(uint8_t*)0x7fff001fef36 = t439;
    *(uint8_t*)0x7fff001fef35 = t440;
    *(uint8_t*)0x7fff001fef34 = t441;
    *(uint8_t*)0x7fff001fef33 = t442;
    *(uint8_t*)0x7fff001fef32 = t443;
    *(uint8_t*)0x7fff001fef31 = t444;
    *(uint64_t*)0x7fff001fef30 = v7395;

    // 0x141e0c8a1: mov qword ptr [rbx + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t445;
    *(uint8_t*)0x7fff001fef3e = t446;
    *(uint8_t*)0x7fff001fef3d = t447;
    *(uint8_t*)0x7fff001fef3c = t448;
    *(uint8_t*)0x7fff001fef3b = t449;
    *(uint8_t*)0x7fff001fef3a = t450;
    *(uint8_t*)0x7fff001fef39 = t451;
    *(uint64_t*)0x7fff001fef38 = v7430;

    // 0x141e0c8ba: mov qword ptr [rbx + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t452;
    *(uint8_t*)0x7fff001fef46 = t453;
    *(uint8_t*)0x7fff001fef45 = t454;
    *(uint8_t*)0x7fff001fef44 = t455;
    *(uint8_t*)0x7fff001fef43 = t456;
    *(uint8_t*)0x7fff001fef42 = t457;
    *(uint8_t*)0x7fff001fef41 = t458;
    *(uint64_t*)0x7fff001fef40 = v7461;

    // 0x141e0c8dd: mov qword ptr [rbx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t459;
    *(uint8_t*)0x7fff001fef66 = t460;
    *(uint8_t*)0x7fff001fef65 = t461;
    *(uint8_t*)0x7fff001fef64 = t462;
    *(uint8_t*)0x7fff001fef63 = t463;
    *(uint8_t*)0x7fff001fef62 = t464;
    *(uint8_t*)0x7fff001fef61 = t465;
    *(uint64_t*)0x7fff001fef60 = v7492;

    // 0x141e0c8fd: mov qword ptr [rbx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t466;
    *(uint8_t*)0x7fff001fef9e = t467;
    *(uint8_t*)0x7fff001fef9d = t468;
    *(uint8_t*)0x7fff001fef9c = t469;
    *(uint8_t*)0x7fff001fef9b = t470;
    *(uint8_t*)0x7fff001fef9a = t471;
    *(uint8_t*)0x7fff001fef99 = t472;
    *(uint64_t*)0x7fff001fef98 = v7523;

    // 0x141e0c994: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x40;
    *(uint8_t*)0x7fff001fefda = 0x48;
    *(uint8_t*)0x7fff001fefd9 = 0xcf;
    *(uint64_t*)0x7fff001fefd8 = v7700;

    // 0x141e0c9cc: mov qword ptr [rbx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t473;
    *(uint8_t*)0x7fff001fefe6 = t474;
    *(uint8_t*)0x7fff001fefe5 = t475;
    *(uint8_t*)0x7fff001fefe4 = t476;
    *(uint8_t*)0x7fff001fefe3 = t477;
    *(uint8_t*)0x7fff001fefe2 = t478;
    *(uint8_t*)0x7fff001fefe1 = t479;
    *(uint64_t*)0x7fff001fefe0 = v7763;

    // 0x1403e37cd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x37;
    *(uint64_t*)0x7fff001fee38 = 0x1403e37d2;

    // 0x1403e37da: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x37;
    *(uint64_t*)0x7fff001feff8 = 0x1403e37de;

    // 0xb9146189b3630be7: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t480;
    *(uint8_t*)0xb9146189b3630be7 = t480;

    // 0xb9146189b3630be9: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t481;
    *(uint8_t*)0xb9146189b3630be7 = t481;

    // 0xb9146189b3630beb: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t482;
    *(uint8_t*)0xb9146189b3630be7 = t482;

    // 0xb9146189b3630bed: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t483;
    *(uint8_t*)0xb9146189b3630be7 = t483;

    // 0xb9146189b3630bef: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t484;
    *(uint8_t*)0xb9146189b3630be7 = t484;

    // 0xb9146189b3630bf1: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t485;
    *(uint8_t*)0xb9146189b3630be7 = t485;

    // 0xb9146189b3630bf3: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t486;
    *(uint8_t*)0xb9146189b3630be7 = t486;

    // 0xb9146189b3630bf5: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t487;
    *(uint8_t*)0xb9146189b3630be7 = t487;

    // 0xb9146189b3630bf7: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t488;
    *(uint8_t*)0xb9146189b3630be7 = t488;

    // 0xb9146189b3630bf9: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t489;
    *(uint8_t*)0xb9146189b3630be7 = t489;

    // 0xb9146189b3630bfb: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t490;
    *(uint8_t*)0xb9146189b3630be7 = t490;

    // 0xb9146189b3630bfd: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t491;
    *(uint8_t*)0xb9146189b3630be7 = t491;

    // 0xb9146189b3630bff: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t492;
    *(uint8_t*)0xb9146189b3630be7 = t492;

    // 0xb9146189b3630c01: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t493;
    *(uint8_t*)0xb9146189b3630be7 = t493;

    // 0xb9146189b3630c03: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t494;
    *(uint8_t*)0xb9146189b3630be7 = t494;

    // 0xb9146189b3630c05: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t495;
    *(uint8_t*)0xb9146189b3630be7 = t495;

    // 0xb9146189b3630c07: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t496;
    *(uint8_t*)0xb9146189b3630be7 = t496;

    // 0xb9146189b3630c09: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t497;
    *(uint8_t*)0xb9146189b3630be7 = t497;

    // 0xb9146189b3630c0b: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t498;
    *(uint8_t*)0xb9146189b3630be7 = t498;

    // 0xb9146189b3630c0d: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t499;
    *(uint8_t*)0xb9146189b3630be7 = t499;

    // 0xb9146189b3630c0f: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t500;
    *(uint8_t*)0xb9146189b3630be7 = t500;

    // 0xb9146189b3630c11: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t501;
    *(uint8_t*)0xb9146189b3630be7 = t501;

    // 0xb9146189b3630c13: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t502;
    *(uint8_t*)0xb9146189b3630be7 = t502;

    // 0xb9146189b3630c15: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t503;
    *(uint8_t*)0xb9146189b3630be7 = t503;

    // 0xb9146189b3630c17: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t504;
    *(uint8_t*)0xb9146189b3630be7 = t504;

    // 0xb9146189b3630c19: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t505;
    *(uint8_t*)0xb9146189b3630be7 = t505;

    // 0xb9146189b3630c1b: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t506;
    *(uint8_t*)0xb9146189b3630be7 = t506;

    // 0xb9146189b3630c1d: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t507;
    *(uint8_t*)0xb9146189b3630be7 = t507;

    // 0xb9146189b3630c1f: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t508;
    *(uint8_t*)0xb9146189b3630be7 = t508;

    // 0xb9146189b3630c21: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t509;
    *(uint8_t*)0xb9146189b3630be7 = t509;

    // 0xb9146189b3630c23: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t510;
    *(uint8_t*)0xb9146189b3630be7 = t510;

    // 0xb9146189b3630c25: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t511;
    *(uint8_t*)0xb9146189b3630be7 = t511;

    // 0xb9146189b3630c27: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t512;
    *(uint8_t*)0xb9146189b3630be7 = t512;

    // 0xb9146189b3630c29: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t513;
    *(uint8_t*)0xb9146189b3630be7 = t513;

    // 0xb9146189b3630c2b: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t514;
    *(uint8_t*)0xb9146189b3630be7 = t514;

    // 0xb9146189b3630c2d: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t515;
    *(uint8_t*)0xb9146189b3630be7 = t515;

    // 0xb9146189b3630c2f: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t516;
    *(uint8_t*)0xb9146189b3630be7 = t516;

    // 0xb9146189b3630c31: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t517;
    *(uint8_t*)0xb9146189b3630be7 = t517;

    // 0xb9146189b3630c33: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t518;
    *(uint8_t*)0xb9146189b3630be7 = t518;

    // 0xb9146189b3630c35: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t519;
    *(uint8_t*)0xb9146189b3630be7 = t519;

    // 0xb9146189b3630c37: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t520;
    *(uint8_t*)0xb9146189b3630be7 = t520;

    // 0xb9146189b3630c39: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t521;
    *(uint8_t*)0xb9146189b3630be7 = t521;

    // 0xb9146189b3630c3b: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t522;
    *(uint8_t*)0xb9146189b3630be7 = t522;
```
