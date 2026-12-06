# Devirtualized pseudocode — chain driver_14043ab1f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043ab1f` |
| seed | `0xa4d65d5ee4c00b5b` |
| insns_emulated | `4000` |
| expected_insns | `954` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1750` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 915 |
| raw mem_writes | 7042 |
| stmts after lifting | 7957 |
| constant-only writes before fold | 6984 |
| constant-only writes after fold  | 6984 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 6466 |
| CSE duplicate RHS avoided | 20 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xc4
   rdx = 0x7fff001ff07c
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1752
```

## CSE common sub-expressions

```
    t1 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
    t2 = (v3697 - v3904)
    t3 = (v3914 + v3906)
    t4 = (v3933 - v3941)
    t5 = (v3953 + v3945)
    t6 = (v3941 + v3904)
    t7 = (v3971 + v3963)
    t8 = (v4066 + v3443)
    t9 = (v4068 + v4021)
   t10 = (v4129 ^ v4125)
   t11 = (v4131 * v4125)
   t12 = (v4142 >> 0x3c)
   t13 = (v4151 >> 0x20)
   t14 = (v4153 >> (zext<64>(extract<7:0>(v4144)) & 0x3f))
   t15 = (v4160 ^ v4138)
   t16 = (v4176 ^ v4174)
   t17 = (v4178 * v4174)
   t18 = (v4189 >> 0x3c)
   t19 = (v4198 >> 0x20)
   t20 = (v4200 >> (zext<64>(extract<7:0>(v4191)) & 0x3f))
   t21 = (v4167 * v4125)
   t22 = (v4207 ^ v4185)
   t23 = (v4218 * v4174)
   t24 = (v4214 ^ v4225)
   t25 = (v4238 ^ v4236)
   t26 = (v4240 * v4236)
   t27 = (v4251 >> 0x3c)
   t28 = (v4260 >> 0x20)
   t29 = (v4262 >> (zext<64>(extract<7:0>(v4253)) & 0x3f))
   t30 = (v4276 ^ v4229)
   t31 = (v4269 ^ v4247)
   t32 = (v4285 * v4236)
   t33 = (v4292 ^ v4225)
   t34 = (v4303 ^ v4296)
   t35 = (v4305 | v4278)
   t36 = concat(0x0, ((v4344 == 1) ? 0x1 : 0x0))
   t37 = (v4350 ^ v4348)
   t38 = (v4352 * v4348)
   t39 = (v4363 >> 0x3c)
   t40 = (v4372 >> 0x20)
   t41 = (v4374 >> (zext<64>(extract<7:0>(v4365)) & 0x3f))
   t42 = (v4381 ^ v4359)
   t43 = (v4388 * v4348)
   t44 = (v4395 ^ v4225)
   t45 = concat(0x0, ((v4414 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4420)
   t47 = (v4443 ^ v4441)
   t48 = (v4445 * v4441)
   t49 = (v4456 >> 0x3c)
   t50 = (v4465 >> 0x20)
   t51 = (v4467 >> (zext<64>(extract<7:0>(v4458)) & 0x3f))
   t52 = (v4474 ^ v4452)
   t53 = (v4481 * v4441)
   t54 = (v4488 ^ v4225)
   t55 = (v4492 - v4328)
   t56 = (v4507 + v4499)
   t57 = (v4509 * v4428)
   t58 = (v4517 + v4328)
   t59 = (v4736 - v4521)
   t60 = (v4949 - v4521)
   t61 = (v4951 - v4759)
   t62 = (v4971 ^ v4967)
   t63 = (v4973 * v4967)
   t64 = (v4984 >> 0x3c)
   t65 = (v4993 >> 0x20)
   t66 = (v4995 >> (zext<64>(extract<7:0>(v4986)) & 0x3f))
   t67 = (v5009 + v4959)
   t68 = (v5002 ^ v4980)
   t69 = (v5019 * v4967)
   t70 = (v5032 ^ v5030)
   t71 = (v5034 * v5030)
   t72 = (v5045 >> 0x3c)
   t73 = (v5054 >> 0x20)
   t74 = (v5056 >> (zext<64>(extract<7:0>(v5047)) & 0x3f))
   t75 = (v5063 ^ v5041)
   t76 = (v5070 * v5030)
   t77 = (v5026 ^ v5077)
   t78 = (v5090 ^ v5088)
   t79 = (v5092 * v5088)
   t80 = (v5103 >> 0x3c)
   t81 = (v5112 >> 0x20)
   t82 = (v5114 >> (zext<64>(extract<7:0>(v5105)) & 0x3f))
   t83 = (v5128 ^ v5081)
   t84 = (v5121 ^ v5099)
   t85 = (v5137 * v5088)
   t86 = (v5144 ^ v5077)
   t87 = (v5155 ^ v5148)
   t88 = (v5157 | v5130)
   t89 = (v5173 ^ v5171)
   t90 = (v5175 * v5171)
   t91 = (v5186 >> 0x3c)
   t92 = (v5195 >> 0x20)
   t93 = (v5197 >> (zext<64>(extract<7:0>(v5188)) & 0x3f))
   t94 = (v5204 ^ v5182)
   t95 = (v5211 * v5171)
   t96 = (v5218 ^ v5077)
   t97 = (v5229 ^ v5222)
   t98 = (v5253 + v4521)
   t99 = (v5257 - v5255)
  t100 = (v5231 | v5164)
  t101 = concat(0x0, ((v5296 == 1) ? 0x1 : 0x0))
  t102 = (v4969 ^ v5300)
  t103 = (v5302 * v5300)
  t104 = (v5313 >> 0x3c)
  t105 = (v5322 >> 0x20)
  t106 = (v5324 >> (zext<64>(extract<7:0>(v5315)) & 0x3f))
  t107 = (v5331 ^ v5309)
  t108 = (v5338 * v5300)
  t109 = (v5345 ^ v5077)
  t110 = (v5349 - v4521)
  t111 = (v5356 - v4759)
  t112 = (v5388 + v5380)
  t113 = (v5438 - v5430)
  t114 = (v4521 + v3339)
  t115 = (v5448 + v5253)
  t116 = (v5480 + v5472)
  t117 = (v5519 >> 0x12)
  t118 = (v5549 - v5521)
  t119 = (v5579 * v5551)
  t120 = (v5521 + v5594)
  t121 = (v5600 - v5607)
  t122 = (v5623 + v5615)
  t123 = (v5594 + v5635)
  t124 = (v5551 - v5639)
  t125 = (v5655 * v5547)
  t126 = (v5669 - v5607)
  t127 = (v5671 - v5635)
  t128 = (v5657 - v5607)
  t129 = (v5701 - v5635)
  t130 = (v5635 + v5607)
  t131 = (v5823 - v5821)
  t132 = (v5833 * v5825)
  t133 = (v5821 + v5835)
  t134 = (v5841 - v5848)
  t135 = (v5864 + v5856)
  t136 = (v5835 + v5874)
  t137 = (v5886 - v5878)
  t138 = (v5906 - v5848)
  t139 = (v5913 - v5874)
  t140 = (v5937 + v5929)
  t141 = (v5874 + v5848)
  t142 = (v6036 - v6034)
  t143 = (v6038 - v6027)
  t144 = (v6056 + v6054)
  t145 = zext<?>(v6142)
  t146 = zext<?>(v6147)
  t147 = zext<?>(v6155)
  t148 = zext<?>(v6160)
  t149 = zext<?>(v6179)
  t150 = zext<?>(v6182)
  t151 = zext<?>(v6190)
  t152 = zext<?>(v6198)
  t153 = (v6206 >> 0x1c)
  t154 = (v6145 >> 0x1c)
  t155 = zext<?>(v6222)
  t156 = zext<?>(v6225)
  t157 = zext<?>(v6233)
  t158 = zext<?>(v6236)
  t159 = concat(0x0, (((~(v6253) & ~(v6257)) == 1) ? 0x1 : 0x0))
  t160 = concat(0x0, (((~(v6270) & ~(v6274)) == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v6278)
  t162 = zext<?>(v6289)
  t163 = zext<?>(v6297)
  t164 = zext<?>(v6306)
  t165 = zext<?>(v6315)
  t166 = (v6307 << 0x1c)
  t167 = (v6199 | v6323)
  t168 = (v6337 >> 0x38)
  t169 = (v6140 >> 0x38)
  t170 = zext<?>(v6353)
  t171 = concat(extract<63:8>(v6354), (extract<7:0>(v6346) | extract<7:0>(v6339)))
  t172 = concat(extract<63:8>(v6226), (((~(v6365) & ~(v6369)) == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v6373)
  t174 = concat(extract<63:8>(v6374), ((v6387 == 1) ? 0x1 : 0x0))
  t175 = concat(0x0, ((((~(v6253) & ~(v6257)) == 1) ? 0x1 : 0x0) & ((v6387 == 1) ? 0x1 : 0x0)))
  t176 = concat(0x0, (((((~(v6253) & ~(v6257)) == 1) ? 0x1 : 0x0) & ((v6387 == 1) ? 0x1 : 0x0)) | (((~(v6365) & ~(v6369)) == 1) ? 0x1 : 0x0)))
  t177 = concat(extract<63:8>(v5813), (((~(v6407) & ~(v6411)) == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v6463)
  t179 = zext<?>(v6472)
  t180 = concat(extract<63:8>(v6226), ((v6486 == 1) ? 0x1 : 0x0))
  t181 = concat(extract<63:8>(v6490), (extract<7:0>(v6490) + extract<7:0>(v6339)))
  t182 = concat(extract<63:8>(v6490), ((extract<7:0>(v6490) + extract<7:0>(v6339)) + (((((~(v6253) & ~(v6257)) == 1) ? 0x1 : 0x0) & ((v6387 == 1) ? 0x1 : 0x0)) | (((~(v6365) & ~(v6369)) == 1) ? 0x1 : 0x0))))
  t183 = concat(0x0, ((((~(v6270) & ~(v6274)) == 1) ? 0x1 : 0x0) & ((v6486 == 1) ? 0x1 : 0x0)))
  t184 = concat(0x0, (((((~(v6270) & ~(v6274)) == 1) ? 0x1 : 0x0) & ((v6486 == 1) ? 0x1 : 0x0)) | (((~(v6407) & ~(v6411)) == 1) ? 0x1 : 0x0)))
  t185 = concat(0x0, ((((((~(v6270) & ~(v6274)) == 1) ? 0x1 : 0x0) & ((v6486 == 1) ? 0x1 : 0x0)) | (((~(v6407) & ~(v6411)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6346) | extract<7:0>(v6339))))
  t186 = concat(extract<63:8>(v6490), (((extract<7:0>(v6490) + extract<7:0>(v6339)) + (((((~(v6253) & ~(v6257)) == 1) ? 0x1 : 0x0) & ((v6387 == 1) ? 0x1 : 0x0)) | (((~(v6365) & ~(v6369)) == 1) ? 0x1 : 0x0))) - ((((((~(v6270) & ~(v6274)) == 1) ? 0x1 : 0x0) & ((v6486 == 1) ? 0x1 : 0x0)) | (((~(v6407) & ~(v6411)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6346) | extract<7:0>(v6339)))))
  t187 = (v6538 & v6330)
  t188 = zext<?>(v6548)
  t189 = (v6549 << 0x38)
  t190 = (v6540 | v6551)
  t191 = (v6565 * v6567)
  t192 = (v6567 - v6558)
  t193 = (v6581 * v5572)
  t194 = (v6558 + v6583)
  t195 = (v6606 - v6587)
  t196 = (v6608 + v6616)
  t197 = (v6583 + v6628)
  t198 = (v6573 - v6632)
  t199 = (v3506 & v4084)
  t200 = (v6656 - v6587)
  t201 = (v6658 - v6628)
  t202 = (v6587 + v6628)
  t203 = (v6569 - v6587)
  t204 = (v6708 - v6628)
  t205 = (v6814 | v6826)
  t206 = (v6835 | v6828)
  t207 = (v6855 * v6837)
  t208 = (v6861 + v6857)
  t209 = (v6905 & 0xffffffffffffff00)
  t210 = (v6914 | v6907)
  t211 = (v6923 * v6916)
  t212 = (v6929 * v6916)
  t213 = (v6903 + v6931)
  t214 = (v6828 * v6935)
  t215 = (v6599 + v6931)
  t216 = (v6947 - v6943)
  t217 = (v6955 + v6963)
  t218 = (v6943 + v6975)
  t219 = (v6925 + v6979)
  t220 = (v6935 - v6979)
  t221 = (v6999 * v6826)
  t222 = (v6822 - v7007)
  t223 = (v7030 + v7022)
  t224 = (v7022 - v7040)
  t225 = (v7052 + v7044)
  t226 = (v7076 + v7068)
  t227 = (v7100 + v7092)
  t228 = (v7134 * v3430)
  t229 = (v6931 - v6943)
  t230 = (v7140 + v7136)
  t231 = (v7148 - v6975)
  t232 = (v7207 * v6837)
  t233 = (v7213 + v7209)
  t234 = (v7215 * v3443)
  t235 = (v7242 - v7249)
  t236 = (v7259 + v7251)
  t237 = (v7294 - v7296)
  t238 = (v7306 * v7298)
  t239 = (v7312 - v7296)
  t240 = (v7314 - v7308)
  t241 = (v7296 + v7308)
  t242 = (v7308 + v7330)
  t243 = (v7298 - v7342)
  t244 = (v7375 >> 0x28)
  t245 = (v7377 - v7334)
  t246 = (v7334 + v7330)
  t247 = (v7384 - v7330)
  t248 = (v7554 + v7546)
  t249 = (v7568 + v7007)
  t250 = (v7576 + v7040)
  t251 = (v7624 + v7616)
  t252 = (v7626 + v5528)
  t253 = extract<63:56>(v2048)
  t254 = extract<55:48>(v2048)
  t255 = extract<47:40>(v2048)
  t256 = extract<39:32>(v2048)
  t257 = extract<31:24>(v2048)
  t258 = extract<23:16>(v2048)
  t259 = extract<15:8>(v2048)
  t260 = extract<63:56>(v2050)
  t261 = extract<55:48>(v2050)
  t262 = extract<47:40>(v2050)
  t263 = extract<39:32>(v2050)
  t264 = extract<31:24>(v2050)
  t265 = extract<23:16>(v2050)
  t266 = extract<15:8>(v2050)
  t267 = extract<63:56>(v2054)
  t268 = extract<55:48>(v2054)
  t269 = extract<47:40>(v2054)
  t270 = extract<39:32>(v2054)
  t271 = extract<31:24>(v2054)
  t272 = extract<23:16>(v2054)
  t273 = extract<15:8>(v2054)
  t274 = extract<63:56>(v2058)
  t275 = extract<55:48>(v2058)
  t276 = extract<47:40>(v2058)
  t277 = extract<39:32>(v2058)
  t278 = extract<31:24>(v2058)
  t279 = extract<23:16>(v2058)
  t280 = extract<15:8>(v2058)
  t281 = extract<63:56>(v2056)
  t282 = extract<55:48>(v2056)
  t283 = extract<47:40>(v2056)
  t284 = extract<39:32>(v2056)
  t285 = extract<31:24>(v2056)
  t286 = extract<23:16>(v2056)
  t287 = extract<15:8>(v2056)
  t288 = extract<63:56>(v2051)
  t289 = extract<55:48>(v2051)
  t290 = extract<47:40>(v2051)
  t291 = extract<39:32>(v2051)
  t292 = extract<31:24>(v2051)
  t293 = extract<23:16>(v2051)
  t294 = extract<15:8>(v2051)
  t295 = extract<63:56>(v2053)
  t296 = extract<55:48>(v2053)
  t297 = extract<47:40>(v2053)
  t298 = extract<39:32>(v2053)
  t299 = extract<31:24>(v2053)
  t300 = extract<23:16>(v2053)
  t301 = extract<15:8>(v2053)
  t302 = extract<63:56>(v2055)
  t303 = extract<55:48>(v2055)
  t304 = extract<47:40>(v2055)
  t305 = extract<39:32>(v2055)
  t306 = extract<31:24>(v2055)
  t307 = extract<23:16>(v2055)
  t308 = extract<15:8>(v2055)
  t309 = extract<63:56>(v2057)
  t310 = extract<55:48>(v2057)
  t311 = extract<47:40>(v2057)
  t312 = extract<39:32>(v2057)
  t313 = extract<31:24>(v2057)
  t314 = extract<23:16>(v2057)
  t315 = extract<15:8>(v2057)
  t316 = extract<63:56>(v2403)
  t317 = extract<55:48>(v2403)
  t318 = extract<47:40>(v2403)
  t319 = extract<39:32>(v2403)
  t320 = extract<31:24>(v2403)
  t321 = extract<23:16>(v2403)
  t322 = extract<15:8>(v2403)
  t323 = extract<63:56>(v2059)
  t324 = extract<55:48>(v2059)
  t325 = extract<47:40>(v2059)
  t326 = extract<39:32>(v2059)
  t327 = extract<31:24>(v2059)
  t328 = extract<23:16>(v2059)
  t329 = extract<15:8>(v2059)
  t330 = extract<63:56>(v2049)
  t331 = extract<55:48>(v2049)
  t332 = extract<47:40>(v2049)
  t333 = extract<39:32>(v2049)
  t334 = extract<31:24>(v2049)
  t335 = extract<23:16>(v2049)
  t336 = extract<15:8>(v2049)
  t337 = extract<63:56>(v3352)
  t338 = extract<55:48>(v3352)
  t339 = extract<47:40>(v3352)
  t340 = extract<39:32>(v3352)
  t341 = extract<31:24>(v3352)
  t342 = extract<23:16>(v3352)
  t343 = extract<15:8>(v3352)
  t344 = extract<63:56>(v3365)
  t345 = extract<55:48>(v3365)
  t346 = extract<47:40>(v3365)
  t347 = extract<39:32>(v3365)
  t348 = extract<31:24>(v3365)
  t349 = extract<23:16>(v3365)
  t350 = extract<15:8>(v3365)
  t351 = extract<63:56>(v3391)
  t352 = extract<55:48>(v3391)
  t353 = extract<47:40>(v3391)
  t354 = extract<39:32>(v3391)
  t355 = extract<31:24>(v3391)
  t356 = extract<23:16>(v3391)
  t357 = extract<15:8>(v3391)
  t358 = extract<63:56>(v3417)
  t359 = extract<55:48>(v3417)
  t360 = extract<47:40>(v3417)
  t361 = extract<39:32>(v3417)
  t362 = extract<31:24>(v3417)
  t363 = extract<23:16>(v3417)
  t364 = extract<15:8>(v3417)
  t365 = extract<63:56>(v3430)
  t366 = extract<55:48>(v3430)
  t367 = extract<47:40>(v3430)
  t368 = extract<39:32>(v3430)
  t369 = extract<31:24>(v3430)
  t370 = extract<23:16>(v3430)
  t371 = extract<15:8>(v3430)
  t372 = extract<63:56>(v3443)
  t373 = extract<55:48>(v3443)
  t374 = extract<47:40>(v3443)
  t375 = extract<39:32>(v3443)
  t376 = extract<31:24>(v3443)
  t377 = extract<23:16>(v3443)
  t378 = extract<15:8>(v3443)
  t379 = extract<63:56>(v3456)
  t380 = extract<55:48>(v3456)
  t381 = extract<47:40>(v3456)
  t382 = extract<39:32>(v3456)
  t383 = extract<31:24>(v3456)
  t384 = extract<23:16>(v3456)
  t385 = extract<15:8>(v3456)
  t386 = extract<63:56>(v3469)
  t387 = extract<55:48>(v3469)
  t388 = extract<47:40>(v3469)
  t389 = extract<39:32>(v3469)
  t390 = extract<31:24>(v3469)
  t391 = extract<23:16>(v3469)
  t392 = extract<15:8>(v3469)
  t393 = extract<63:56>(v3482)
  t394 = extract<55:48>(v3482)
  t395 = extract<47:40>(v3482)
  t396 = extract<39:32>(v3482)
  t397 = extract<31:24>(v3482)
  t398 = extract<23:16>(v3482)
  t399 = extract<15:8>(v3482)
  t400 = extract<63:56>(v3506)
  t401 = extract<55:48>(v3506)
  t402 = extract<47:40>(v3506)
  t403 = extract<39:32>(v3506)
  t404 = extract<31:24>(v3506)
  t405 = extract<23:16>(v3506)
  t406 = extract<15:8>(v3506)
  t407 = extract<63:56>(v3597)
  t408 = extract<55:48>(v3597)
  t409 = extract<47:40>(v3597)
  t410 = extract<39:32>(v3597)
  t411 = extract<31:24>(v3597)
  t412 = extract<23:16>(v3597)
  t413 = extract<15:8>(v3597)
  t414 = extract<63:56>(v3996)
  t415 = extract<55:48>(v3996)
  t416 = extract<47:40>(v3996)
  t417 = extract<39:32>(v3996)
  t418 = extract<31:24>(v3996)
  t419 = extract<23:16>(v3996)
  t420 = extract<15:8>(v3996)
  t421 = extract<63:56>(v4076)
  t422 = extract<55:48>(v4076)
  t423 = extract<47:40>(v4076)
  t424 = extract<39:32>(v4076)
  t425 = extract<31:24>(v4076)
  t426 = extract<23:16>(v4076)
  t427 = extract<15:8>(v4076)
  t428 = extract<63:56>((v3506 & v4084))
  t429 = extract<55:48>((v3506 & v4084))
  t430 = extract<47:40>((v3506 & v4084))
  t431 = extract<39:32>((v3506 & v4084))
  t432 = extract<31:24>((v3506 & v4084))
  t433 = extract<23:16>((v3506 & v4084))
  t434 = extract<15:8>((v3506 & v4084))
  t435 = (v4399 - v4406)
  t436 = (extract<31:0>(v4418) & extract<31:0>(v4346))
  t437 = extract<63:56>(v4421)
  t438 = extract<55:48>(v4421)
  t439 = extract<47:40>(v4421)
  t440 = extract<39:32>(v4421)
  t441 = extract<31:24>(v4420)
  t442 = extract<23:16>(v4420)
  t443 = extract<15:8>(v4420)
  t444 = extract<63:56>(v5528)
  t445 = extract<55:48>(v5528)
  t446 = extract<47:40>(v5528)
  t447 = extract<39:32>(v5528)
  t448 = extract<31:24>(v5528)
  t449 = extract<23:16>(v5528)
  t450 = extract<15:8>(v5528)
  t451 = extract<63:56>(v5572)
  t452 = extract<55:48>(v5572)
  t453 = extract<47:40>(v5572)
  t454 = extract<39:32>(v5572)
  t455 = extract<31:0>(v6140)
  t456 = (v6142 | extract<31:0>(v6145))
  t457 = extract<31:0>((v6140 + v6145))
  t458 = (v6155 - v6147)
  t459 = extract<31:0>(v6145)
  t460 = (v6179 & 0xfffffff)
  t461 = (v6155 & 0xfffffff)
  t462 = (v6160 & 0xfffffff)
  t463 = extract<31:0>(v6215)
  t464 = (v6222 & 0xfffffff)
  t465 = extract<31:0>((v6208 + v6215))
  t466 = (extract<31:0>(v6215) | extract<31:0>(v6208))
  t467 = (v6182 - v6190)
  t468 = (v6198 - v6190)
  t469 = (v6233 + extract<31:0>(v6259))
  t470 = (v6278 & 0xfffffff)
  t471 = (v6278 - v6236)
  t472 = (v6297 - extract<31:0>(v6276))
  t473 = (0xfffffff & v6306)
  t474 = extract<31:0>(v6346)
  t475 = (v6225 - v6289)
  t476 = (extract<31:0>(v6208) + extract<31:0>(v6259))
  t477 = (v6373 & 0xfffffff)
  t478 = (v6315 - v6289)
  t479 = extract<63:56>(v6415)
  t480 = extract<55:48>(v6415)
  t481 = extract<47:40>(v6415)
  t482 = extract<39:32>(v6415)
  t483 = extract<31:24>(v6415)
  t484 = extract<23:16>(v6415)
  t485 = extract<15:8>(v6415)
  t486 = extract<63:56>(v5813)
  t487 = extract<55:48>(v5813)
  t488 = extract<47:40>(v5813)
  t489 = extract<39:32>(v5813)
  t490 = extract<31:24>(v5813)
  t491 = extract<23:16>(v5813)
  t492 = extract<15:8>(v5813)
  t493 = extract<63:56>(v6017)
  t494 = extract<55:48>(v6017)
  t495 = extract<47:40>(v6017)
  t496 = extract<39:32>(v6017)
  t497 = extract<31:24>(v6017)
  t498 = extract<23:16>(v6017)
  t499 = extract<15:8>(v6017)
  t500 = (v6236 + extract<31:0>(v6276))
  t501 = -(v6463)
  t502 = (v6472 & 0xfffffff)
  t503 = (((extract<7:0>(v6490) + extract<7:0>(v6339)) + (((((~(v6253) & ~(v6257)) == 1) ? 0x1 : 0x0) & ((v6387 == 1) ? 0x1 : 0x0)) | (((~(v6365) & ~(v6369)) == 1) ? 0x1 : 0x0))) - ((((((~(v6270) & ~(v6274)) == 1) ? 0x1 : 0x0) & ((v6486 == 1) ? 0x1 : 0x0)) | (((~(v6407) & ~(v6411)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6346) | extract<7:0>(v6339))))
  t504 = zext<?>(v6547)
  t505 = extract<63:56>(v6764)
  t506 = extract<55:48>(v6764)
  t507 = extract<47:40>(v6764)
  t508 = extract<39:32>(v6764)
  t509 = extract<31:24>(v6764)
  t510 = extract<23:16>(v6764)
  t511 = extract<15:8>(v6764)
  t512 = extract<63:56>(v6837)
  t513 = extract<55:48>(v6837)
  t514 = extract<47:40>(v6837)
  t515 = extract<39:32>(v6837)
  t516 = extract<31:24>(v6837)
  t517 = extract<23:16>(v6837)
  t518 = extract<15:8>(v6837)
  t519 = extract<63:56>(v7007)
  t520 = extract<55:48>(v7007)
  t521 = extract<47:40>(v7007)
  t522 = extract<39:32>(v7007)
  t523 = extract<31:24>(v7007)
  t524 = extract<23:16>(v7007)
  t525 = extract<15:8>(v7007)
  t526 = extract<63:56>(v7186)
  t527 = extract<55:48>(v7186)
  t528 = extract<47:40>(v7186)
  t529 = extract<39:32>(v7186)
  t530 = extract<31:24>(v7186)
  t531 = extract<23:16>(v7186)
  t532 = extract<15:8>(v7186)
  t533 = extract<63:56>(v7223)
  t534 = extract<55:48>(v7223)
  t535 = extract<47:40>(v7223)
  t536 = extract<39:32>(v7223)
  t537 = extract<31:24>(v7223)
  t538 = extract<23:16>(v7223)
  t539 = extract<15:8>(v7223)
  t540 = extract<63:56>(v7275)
  t541 = extract<55:48>(v7275)
  t542 = extract<47:40>(v7275)
  t543 = extract<39:32>(v7275)
  t544 = extract<31:24>(v7275)
  t545 = extract<23:16>(v7275)
  t546 = extract<15:8>(v7275)
  t547 = extract<63:56>(v7462)
  t548 = extract<55:48>(v7462)
  t549 = extract<47:40>(v7462)
  t550 = extract<39:32>(v7462)
  t551 = extract<31:24>(v7462)
  t552 = extract<23:16>(v7462)
  t553 = extract<15:8>(v7462)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1416c6db7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fd8b6b: mov rbp, rsp
    rbp = v2770;

    // 0x140fd8b75: mov rax, r12
    rax = v2673;

    // 0x140fd8b78: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x140fd8b84: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140fd8b93: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x140fd8bcd: mov r8, r12
    r8 = v2851;

    // 0x140fd8bd0: xor r8, rdi
    r8 = v2853;

    // 0x140fd8bd7: mov rcx, r8
    rcx = v2864;

    // 0x140fd8bde: mov r9, r8
    r9 = v2864;

    // 0x140fd8bfc: mov rdi, r12
    rdi = v2851;

    // 0x140fd8bff: xor rdi, rsi
    rdi = v2912;

    // 0x140fd8c06: mov rcx, rdi
    rcx = v2923;

    // 0x140fd8c0d: mov r8, rdi
    r8 = v2923;

    // 0x140fd8c38: mov r8, r12
    r8 = v2851;

    // 0x140fd8c3b: xor r8, rsi
    r8 = v2979;

    // 0x140fd8c42: mov rcx, r8
    rcx = v2990;

    // 0x140fd8c49: mov r10, r8
    r10 = v2990;

    // 0x140fd8c6c: or rcx, rdi
    rcx = v2972;

    // 0x140fd8c81: mov r8, r12
    r8 = v2851;

    // 0x140fd8c84: xor r8, rdi
    r8 = v3073;

    // 0x140fd8c8b: mov rcx, r8
    rcx = v3084;

    // 0x140fd8c92: mov r10, r8
    r10 = v3084;

    // 0x140fd8cc8: imul rdx, rcx
    rdx = v2893;

    // 0x140fd8d07: mov rdi, rcx
    rdi = v3239;

    // 0x140fd8d0d: imul rdi, rsi
    rdi = v3249;

    // 0x140fd8d53: mov r10, rax
    r10 = v2792;

    // 0x140fd8d56: mov rdi, qword ptr [rax]
    rdi = v2710;

    // 0x140fd8d60: mov rax, qword ptr [rax + 8]
    rax = v2048;

    // 0x140fd8d6b: mov rdi, qword ptr [r10 + 0x30]
    rdi = v2050;

    // 0x140fd8d7e: mov rdi, qword ptr [r10 + 0x50]
    rdi = v2054;

    // 0x140fd8d86: mov rdi, qword ptr [r10 + 0xc0]
    rdi = v2390;

    // 0x140fd8d94: mov r8, qword ptr [r10 + 0xe8]
    r8 = v2051;

    // 0x140fd8da2: mov r8, qword ptr [r10 + 0xf8]
    r8 = v2053;

    // 0x140fd8db0: mov r14, qword ptr [r10 + 0x100]
    r14 = v2055;

    // 0x140fd8dbe: mov r8, qword ptr [r10 + 0x150]
    r8 = v2403;

    // 0x140fd8dcc: mov r8, qword ptr [r10 + 0x158]
    r8 = v2059;

    // 0x140fd8dd7: mov r8, qword ptr [r10 + 0x170]
    r8 = v2049;

    // 0x140fd8de9: mov r8, qword ptr [r10 + 0x120]
    r8 = v2057;

    // 0x140fd8e05: mov rsi, rdi
    rsi = v3404;

    // 0x140fd8e1b: mov r14, qword ptr [rbp - 0x10]
    r14 = v3155;

    // 0x140fd8e1f: imul rdi, r14
    rdi = v3559;

    // 0x140fd8e23: mov rdx, rcx
    rdx = v3239;

    // 0x140fd8e2c: mov r10, qword ptr [rbp - 8]
    r10 = v3224;

    // 0x140fd8e30: imul rdx, r10
    rdx = v3575;

    // 0x140fd8e34: mov rdx, qword ptr [rdx + rdi]
    rdx = v3443;

    // 0x140fd8e59: imul rsi, r14
    rsi = v3629;

    // 0x140fd8e69: imul rax, r10
    rax = v3649;

    // 0x140fd8e77: mov r8, qword ptr [rcx + rsi]
    r8 = t1;

    // 0x140fd8e9f: imul rdx, r14
    rdx = v3729;

    // 0x140fd8eeb: mov r15, qword ptr [rbp - 0x90]
    r15 = v2807;

    // 0x140fd8f00: add rdi, r14
    rdi = v3813;

    // 0x140fd8f06: imul rsi, r10
    rsi = v3768;

    // 0x140fd8f2a: mov rax, qword ptr [rbp - 0x98]
    rax = v3404;

    // 0x140fd8f35: sub r8, rdi
    r8 = t2;

    // 0x140fd8f42: add r14, r8
    r14 = t3;

    // 0x140fd8f55: imul r14, r10
    r14 = v3916;

    // 0x140fd8f59: sub r11, r14
    r11 = t4;

    // 0x140fd8f66: add rsi, r11
    rsi = t5;

    // 0x140fd8f69: add r14, rdi
    r14 = t6;

    // 0x140fd8f76: add rdi, r14
    rdi = t7;

    // 0x140fd8f81: add rdi, rsi
    rdi = v3973;

    // 0x140fd8fa3: xor r12, rsi
    r12 = v4028;

    // 0x140fd8faa: mov rcx, r12
    rcx = v4037;

    // 0x140fd8fb1: mov rdi, r12
    rdi = v4037;

    // 0x140fd8fc5: add rcx, qword ptr [rbp - 0xa8]
    rcx = t8;

    // 0x140fd8fcc: add rcx, rdx
    rcx = t9;

    // 0x140fd8fcf: mov r8, rcx
    r8 = v4076;

    // 0x140fd8ffa: mov r10, qword ptr [rbp - 0x48]
    r10 = v3469;

    // 0x140fd8ffe: mov rax, r10
    rax = v4127;

    // 0x140fd9001: xor rax, rdi
    rax = t10;

    // 0x140fd9004: imul rax, rdi
    rax = t11;

    // 0x140fd9008: mov rcx, rax
    rcx = v4138;

    // 0x140fd900b: shr rcx, 0x3c
    rcx = t12;

    // 0x140fd900f: mov rsi, rax
    rsi = v4138;

    // 0x140fd9012: shr rsi, 0x20
    rsi = t13;

    // 0x140fd9016: shr rsi, cl
    rsi = t14;

    // 0x140fd9019: xor rsi, rax
    rsi = t15;

    // 0x140fd9026: mov r11, r10
    r11 = v4127;

    // 0x140fd9029: xor r11, r9
    r11 = t16;

    // 0x140fd902c: imul r11, r9
    r11 = t17;

    // 0x140fd9030: mov rcx, r11
    rcx = v4185;

    // 0x140fd9033: shr rcx, 0x3c
    rcx = t18;

    // 0x140fd9037: mov rax, r11
    rax = v4185;

    // 0x140fd903a: shr rax, 0x20
    rax = t19;

    // 0x140fd903e: shr rax, cl
    rax = t20;

    // 0x140fd9041: imul rsi, rdi
    rsi = t21;

    // 0x140fd9045: xor rax, r11
    rax = t22;

    // 0x140fd9048: imul rax, r9
    rax = t23;

    // 0x140fd904c: xor rsi, rax
    rsi = t24;

    // 0x140fd9059: mov r9, r10
    r9 = v4127;

    // 0x140fd905c: xor r9, rdi
    r9 = t25;

    // 0x140fd905f: imul r9, rdi
    r9 = t26;

    // 0x140fd9063: mov rcx, r9
    rcx = v4247;

    // 0x140fd9066: shr rcx, 0x3c
    rcx = t27;

    // 0x140fd906a: mov r11, r9
    r11 = v4247;

    // 0x140fd906d: shr r11, 0x20
    r11 = t28;

    // 0x140fd9071: shr r11, cl
    r11 = t29;

    // 0x140fd907e: xor rcx, rsi
    rcx = t30;

    // 0x140fd9081: xor r11, r9
    r11 = t31;

    // 0x140fd9084: imul r11, rdi
    r11 = t32;

    // 0x140fd9088: xor r11, rax
    r11 = t33;

    // 0x140fd9095: xor rdi, r11
    rdi = t34;

    // 0x140fd909c: imul rdx, qword ptr [rbp - 0x10]
    rdx = v4117;

    // 0x140fd90a3: or rdi, rcx
    rdi = t35;

    // 0x140fd90a6: sete sil
    rsi = t36;

    // 0x140fd90b4: mov r9, r10
    r9 = v4127;

    // 0x140fd90b7: xor r9, rdi
    r9 = t37;

    // 0x140fd90ba: imul r9, rdi
    r9 = t38;

    // 0x140fd90be: mov rcx, r9
    rcx = v4359;

    // 0x140fd90c1: shr rcx, 0x3c
    rcx = t39;

    // 0x140fd90c5: mov r11, r9
    r11 = v4359;

    // 0x140fd90c8: shr r11, 0x20
    r11 = t40;

    // 0x140fd90cc: shr r11, cl
    r11 = t41;

    // 0x140fd90cf: xor r11, r9
    r11 = t42;

    // 0x140fd90d2: imul r11, rdi
    r11 = t43;

    // 0x140fd90d6: xor r11, rax
    r11 = t44;

    // 0x140fd90eb: sete cl
    rcx = t45;

    // 0x140fd90ee: and ecx, esi
    rcx = t46;

    // 0x140fd90f0: mov r8, rcx
    r8 = v4421;

    // 0x140fd9104: mov rdi, r10
    rdi = v4127;

    // 0x140fd9107: xor rdi, rsi
    rdi = t47;

    // 0x140fd910a: imul rdi, rsi
    rdi = t48;

    // 0x140fd910e: mov rcx, rdi
    rcx = v4452;

    // 0x140fd9111: shr rcx, 0x3c
    rcx = t49;

    // 0x140fd9115: mov r9, rdi
    r9 = v4452;

    // 0x140fd9118: shr r9, 0x20
    r9 = t50;

    // 0x140fd911c: shr r9, cl
    r9 = t51;

    // 0x140fd911f: xor r9, rdi
    r9 = t52;

    // 0x140fd9122: imul r9, rsi
    r9 = t53;

    // 0x140fd9126: xor r9, rax
    r9 = t54;

    // 0x140fd9129: sub r9, rdx
    r9 = t55;

    // 0x140fd9136: add rsi, r9
    rsi = t56;

    // 0x140fd9139: imul rsi, r8
    rsi = t57;

    // 0x140fd913d: add rsi, rdx
    rsi = t58;

    // 0x140fd914a: mov r9, r15
    r9 = v3821;

    // 0x140fd914d: xor r9, rdi
    r9 = v4529;

    // 0x140fd9154: mov rcx, r9
    rcx = v4540;

    // 0x140fd915b: mov rax, r9
    rax = v4540;

    // 0x140fd916f: mov r14, r15
    r14 = v3821;

    // 0x140fd9172: xor r14, r11
    r14 = v4569;

    // 0x140fd9179: mov rcx, r14
    rcx = v4580;

    // 0x140fd9180: mov rdx, r14
    rdx = v4580;

    // 0x140fd91b2: mov rdi, r15
    rdi = v3821;

    // 0x140fd91b5: xor rdi, rax
    rdi = v4647;

    // 0x140fd91bc: mov rcx, rdi
    rcx = v4658;

    // 0x140fd91c3: mov r11, rdi
    r11 = v4658;

    // 0x140fd91e4: mov rdi, qword ptr [rbp - 8]
    rdi = v3224;

    // 0x140fd91fa: sub r10, rsi
    r10 = t59;

    // 0x140fd9204: imul r10, rcx
    r10 = v4738;

    // 0x140fd9218: mov r11, r15
    r11 = v3821;

    // 0x140fd921b: xor r11, r9
    r11 = v4772;

    // 0x140fd9222: mov rcx, r11
    rcx = v4783;

    // 0x140fd9229: mov r14, r11
    r14 = v4783;

    // 0x140fd9254: mov rdi, r8
    rdi = v4854;

    // 0x140fd9261: mov r9, r15
    r9 = v3821;

    // 0x140fd9264: xor r9, r8
    r9 = v4858;

    // 0x140fd926b: mov rcx, r9
    rcx = v4869;

    // 0x140fd9272: mov r11, r9
    r11 = v4869;

    // 0x140fd9281: mov r12, rdi
    r12 = v4900;

    // 0x140fd9299: mov rax, r11
    rax = v4931;

    // 0x140fd929c: sub rax, rsi
    rax = t60;

    // 0x140fd929f: sub rax, r10
    rax = t61;

    // 0x140fd92ac: mov r13, qword ptr [rbp - 0x70]
    r13 = v3391;

    // 0x140fd92b0: mov r11, r13
    r11 = v4969;

    // 0x140fd92b3: xor r11, r9
    r11 = t62;

    // 0x140fd92b6: imul r11, r9
    r11 = t63;

    // 0x140fd92ba: mov rcx, r11
    rcx = v4980;

    // 0x140fd92bd: shr rcx, 0x3c
    rcx = t64;

    // 0x140fd92c1: mov r8, r11
    r8 = v4980;

    // 0x140fd92c4: shr r8, 0x20
    r8 = t65;

    // 0x140fd92c8: shr r8, cl
    r8 = t66;

    // 0x140fd92d5: add rdi, rax
    rdi = t67;

    // 0x140fd92d8: xor r8, r11
    r8 = t68;

    // 0x140fd92db: imul r8, r9
    r8 = t69;

    // 0x140fd92e9: mov r11, r13
    r11 = v4969;

    // 0x140fd92ec: xor r11, r9
    r11 = t70;

    // 0x140fd92ef: imul r11, r9
    r11 = t71;

    // 0x140fd92f3: mov rcx, r11
    rcx = v5041;

    // 0x140fd92f6: shr rcx, 0x3c
    rcx = t72;

    // 0x140fd92fa: mov rax, r11
    rax = v5041;

    // 0x140fd92fd: shr rax, 0x20
    rax = t73;

    // 0x140fd9301: shr rax, cl
    rax = t74;

    // 0x140fd9304: xor rax, r11
    rax = t75;

    // 0x140fd9307: imul rax, r9
    rax = t76;

    // 0x140fd930b: xor r8, rax
    r8 = t77;

    // 0x140fd9318: mov r11, r13
    r11 = v4969;

    // 0x140fd931b: xor r11, r9
    r11 = t78;

    // 0x140fd931e: imul r11, r9
    r11 = t79;

    // 0x140fd9322: mov rcx, r11
    rcx = v5099;

    // 0x140fd9325: shr rcx, 0x3c
    rcx = t80;

    // 0x140fd9329: mov r15, r11
    r15 = v5099;

    // 0x140fd932c: shr r15, 0x20
    r15 = t81;

    // 0x140fd9330: shr r15, cl
    r15 = t82;

    // 0x140fd933d: xor rcx, r8
    rcx = t83;

    // 0x140fd9340: xor r15, r11
    r15 = t84;

    // 0x140fd9343: imul r15, r9
    r15 = t85;

    // 0x140fd9347: xor r15, rax
    r15 = t86;

    // 0x140fd9354: xor r14, r15
    r14 = t87;

    // 0x140fd9357: or r14, rcx
    r14 = t88;

    // 0x140fd9364: mov r9, r13
    r9 = v4969;

    // 0x140fd9367: xor r9, r8
    r9 = t89;

    // 0x140fd936a: imul r9, r8
    r9 = t90;

    // 0x140fd936e: mov rcx, r9
    rcx = v5182;

    // 0x140fd9371: shr rcx, 0x3c
    rcx = t91;

    // 0x140fd9375: mov r11, r9
    r11 = v5182;

    // 0x140fd9378: shr r11, 0x20
    r11 = t92;

    // 0x140fd937c: shr r11, cl
    r11 = t93;

    // 0x140fd937f: xor r11, r9
    r11 = t94;

    // 0x140fd9382: imul r11, r8
    r11 = t95;

    // 0x140fd9386: xor r11, rax
    r11 = t96;

    // 0x140fd9393: xor rcx, r11
    rcx = t97;

    // 0x140fd939d: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3288;

    // 0x140fd93a4: lea r8, [r10 + rdi]
    r8 = v4759;

    // 0x140fd93a8: lea r11, [r8 + rsi]
    r11 = t98;

    // 0x140fd93b6: sub r9, r11
    r9 = t99;

    // 0x140fd93c7: or rcx, r14
    rcx = t100;

    // 0x140fd93ca: sete dl
    rdx = t101;

    // 0x140fd93d7: xor r13, r14
    r13 = t102;

    // 0x140fd93da: imul r13, r14
    r13 = t103;

    // 0x140fd93de: mov rcx, r13
    rcx = v5309;

    // 0x140fd93e1: shr rcx, 0x3c
    rcx = t104;

    // 0x140fd93e5: mov r12, r13
    r12 = v5309;

    // 0x140fd93e8: shr r12, 0x20
    r12 = t105;

    // 0x140fd93ec: shr r12, cl
    r12 = t106;

    // 0x140fd93ef: xor r12, r13
    r12 = t107;

    // 0x140fd93f2: imul r12, r14
    r12 = t108;

    // 0x140fd93f6: xor r12, rax
    r12 = t109;

    // 0x140fd93f9: sub r12, rsi
    r12 = t110;

    // 0x140fd93fc: sub r12, r10
    r12 = t111;

    // 0x140fd93ff: sub r12, rdi
    r12 = v5364;

    // 0x140fd9402: sub r12, r9
    r12 = v5372;

    // 0x140fd940f: add rcx, r12
    rcx = t112;

    // 0x140fd9412: mov rax, rbx
    rax = v5244;

    // 0x140fd9417: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3825;

    // 0x140fd9422: mov r10, rdx
    r10 = v5400;

    // 0x140fd9425: add r11, r9
    r11 = v5255;

    // 0x140fd9428: add r11, rcx
    r11 = v5422;

    // 0x140fd9435: sub rax, r11
    rax = t113;

    // 0x140fd9438: add rsi, qword ptr [rbp - 0xb0]
    rsi = t114;

    // 0x140fd943f: add rsi, r8
    rsi = t115;

    // 0x140fd9442: add rsi, r9
    rsi = v5456;

    // 0x140fd9445: add rsi, rcx
    rsi = v5464;

    // 0x140fd9452: add rcx, rsi
    rcx = t116;

    // 0x140fd9455: mov rsi, rcx
    rsi = v5482;

    // 0x140fd9460: mov rbx, rcx
    rbx = v5492;

    // 0x140fd9463: mov r12, qword ptr [rbp - 0x50]
    r12 = v2820;

    // 0x140fd9470: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3597;

    // 0x140fd9474: shr rdx, cl
    rdx = t117;

    // 0x140fd9477: add rsi, rax
    rsi = v5490;

    // 0x140fd947e: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3352;

    // 0x140fd9485: mov rcx, r8
    rcx = v5547;

    // 0x140fd9488: sub rcx, rdx
    rcx = t118;

    // 0x140fd948b: mov rax, qword ptr [rbp - 0xc8]
    rax = v3133;

    // 0x140fd9492: or rax, qword ptr [rbp - 0x28]
    rax = v3053;

    // 0x140fd949e: or rax, qword ptr [rbp - 0x88]
    rax = v4421;

    // 0x140fd94a5: mov rsi, rax
    rsi = v5572;

    // 0x140fd94a8: mov r14, rax
    r14 = v5572;

    // 0x140fd94af: imul rsi, rcx
    rsi = t119;

    // 0x140fd94c0: add rdx, rsi
    rdx = t120;

    // 0x140fd94c3: sub rdi, rdx
    rdi = t121;

    // 0x140fd94d0: add rax, rdi
    rax = t122;

    // 0x140fd94d3: mov r15, qword ptr [rbp - 0x58]
    r15 = v4746;

    // 0x140fd94d7: imul rax, r15
    rax = v5625;

    // 0x140fd94db: add rsi, rax
    rsi = t123;

    // 0x140fd94de: sub rcx, rsi
    rcx = t124;

    // 0x140fd94eb: imul rsi, r8
    rsi = t125;

    // 0x140fd94ef: mov rdi, rcx
    rdi = v5647;

    // 0x140fd94f2: mov r13, qword ptr [rbp - 0x60]
    r13 = v4900;

    // 0x140fd94fa: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3378;

    // 0x140fd9501: sub r8, rdx
    r8 = t126;

    // 0x140fd9504: sub r8, rax
    r8 = t127;

    // 0x140fd9507: sub r8, rdi
    r8 = v5679;

    // 0x140fd950a: mov r11, qword ptr [rbp - 8]
    r11 = v5267;

    // 0x140fd9512: sub rsi, rdx
    rsi = t128;

    // 0x140fd9515: sub rsi, rax
    rsi = t129;

    // 0x140fd9518: sub rsi, rdi
    rsi = v5709;

    // 0x140fd951b: add rdi, r8
    rdi = v5697;

    // 0x140fd951e: sub rsi, r8
    rsi = v5717;

    // 0x140fd9521: add rax, rdx
    rax = t130;

    // 0x140fd9524: sub rcx, rdi
    rcx = v5647;

    // 0x140fd9527: add rax, rdi
    rax = v5741;

    // 0x140fd952a: mov r9, r10
    r9 = v5420;

    // 0x140fd9535: sub rsi, rcx
    rsi = v5733;

    // 0x140fd9538: add rax, rcx
    rax = v5757;

    // 0x140fd9543: add rax, rsi
    rax = v5790;

    // 0x140fd9546: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3456;

    // 0x140fd954d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3365;

    // 0x140fd9551: sub rsi, r8
    rsi = t131;

    // 0x140fd9554: mov rcx, r14
    rcx = v5581;

    // 0x140fd9557: imul rcx, rsi
    rcx = t132;

    // 0x140fd9568: add r8, rcx
    r8 = t133;

    // 0x140fd956b: sub rdx, r8
    rdx = t134;

    // 0x140fd9578: add r10, rdx
    r10 = t135;

    // 0x140fd957b: imul r10, r15
    r10 = v5866;

    // 0x140fd957f: add rcx, r10
    rcx = t136;

    // 0x140fd9582: mov rdx, rsi
    rdx = v5825;

    // 0x140fd9585: sub rdx, rcx
    rdx = t137;

    // 0x140fd9588: mov rcx, rdx
    rcx = v5888;

    // 0x140fd958b: mov rdi, rdx
    rdi = v5888;

    // 0x140fd959f: sub rdx, r8
    rdx = t138;

    // 0x140fd95a2: sub rdx, r10
    rdx = t139;

    // 0x140fd95a5: sub rdx, rcx
    rdx = v5921;

    // 0x140fd95b2: add rsi, rdx
    rsi = t140;

    // 0x140fd95b5: add r10, r8
    r10 = t141;

    // 0x140fd95b8: sub rdi, rcx
    rdi = v5898;

    // 0x140fd95bb: add r10, rcx
    r10 = v5947;

    // 0x140fd95c2: sub rdi, rsi
    rdi = v5955;

    // 0x140fd95c5: add r10, rsi
    r10 = v5963;

    // 0x140fd95c8: mov rcx, r9
    rcx = v5765;

    // 0x140fd95cb: or rcx, rbx
    rcx = v5498;

    // 0x140fd95d2: mov r9, rcx
    r9 = v5993;

    // 0x140fd95d9: add r10, rdi
    r10 = v5983;

    // 0x140fd95e9: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2794;

    // 0x140fd95ed: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3391;

    // 0x140fd95f1: sub rdx, rdi
    rdx = t142;

    // 0x140fd95f4: sub rdx, rcx
    rdx = t143;

    // 0x140fd95f7: mov r8, rdx
    r8 = v6046;

    // 0x140fd9604: add rdx, r8
    rdx = t144;

    // 0x140fd9614: or r8, qword ptr [rbp - 0xd8]
    r8 = v3194;

    // 0x140fd961b: or r8, r11
    r8 = v5695;

    // 0x140fd961e: or r8, r13
    r8 = v5663;

    // 0x140fd9621: or r8, r9
    r8 = v6004;

    // 0x140fd963c: mov r12, qword ptr [rbp - 0x80]
    r12 = v3597;

    // 0x140fd9640: mov ecx, r12d
    rcx = t145;

    // 0x140fd9643: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3469;

    // 0x140fd9647: or ecx, esi
    rcx = t146;

    // 0x140fd9649: lea r13d, [r12 + rsi]
    r13 = t147;

    // 0x140fd964d: mov r11d, r13d
    r11 = t147;

    // 0x140fd9650: sub r13d, ecx
    r13 = t148;

    // 0x140fd9653: add r8, rdx
    r8 = v6121;

    // 0x140fd965b: mov edx, esi
    rdx = t149;

    // 0x140fd965d: and edx, edi
    rdx = t150;

    // 0x140fd965f: and r11d, edi
    r11 = t151;

    // 0x140fd9662: and r13d, edi
    r13 = t152;

    // 0x140fd9665: mov r9, r12
    r9 = v6140;

    // 0x140fd9668: shr r9, 0x1c
    r9 = t153;

    // 0x140fd966c: shr rsi, 0x1c
    rsi = t154;

    // 0x140fd9670: mov ebx, esi
    rbx = t155;

    // 0x140fd9672: and ebx, edi
    rbx = t156;

    // 0x140fd9674: lea r14d, [r9 + rsi]
    r14 = t157;

    // 0x140fd9678: or esi, r9d
    rsi = t158;

    // 0x140fd9680: seta cl
    rcx = t159;

    // 0x140fd9688: seta dl
    rdx = t160;

    // 0x140fd968b: add r14d, ecx
    r14 = t161;

    // 0x140fd968e: mov r15d, r14d
    r15 = t161;

    // 0x140fd9691: and r15d, edi
    r15 = t162;

    // 0x140fd9694: sub r14d, esi
    r14 = t163;

    // 0x140fd9697: sub r14d, edx
    r14 = t164;

    // 0x140fd969a: and edi, r14d
    rdi = t165;

    // 0x140fd969d: shl r14, 0x1c
    r14 = t166;

    // 0x140fd96a1: or r13, r14
    r13 = t167;

    // 0x140fd96a4: mov r11, qword ptr [rbp - 0x48]
    r11 = v3469;

    // 0x140fd96a8: shr r11, 0x38
    r11 = t168;

    // 0x140fd96ac: shr r12, 0x38
    r12 = t169;

    // 0x140fd96b0: mov r14d, r12d
    r14 = t170;

    // 0x140fd96b3: or r14b, r11b
    r14 = t171;

    // 0x140fd96b9: seta bl
    rbx = t172;

    // 0x140fd96bc: add r9d, ecx
    r9 = t173;

    // 0x140fd96c6: sete r9b
    r9 = t174;

    // 0x140fd96ca: and cl, r9b
    rcx = t175;

    // 0x140fd96cd: or cl, bl
    rcx = t176;

    // 0x140fd96d2: mov r15, qword ptr [rbp - 0x78]
    r15 = v3337;

    // 0x140fd96d6: mov r9, qword ptr [rbp - 0x30]
    r9 = v5528;

    // 0x140fd96e9: seta al
    rax = t177;

    // 0x140fd96ec: add esi, edx
    rsi = t178;

    // 0x140fd96ee: neg esi
    rsi = t179;

    // 0x140fd96f6: sete bl
    rbx = t180;

    // 0x140fd96f9: mov rsi, r12
    rsi = v6346;

    // 0x140fd96fc: add sil, r11b
    rsi = t181;

    // 0x140fd96ff: add sil, cl
    rsi = t182;

    // 0x140fd9702: and dl, bl
    rdx = t183;

    // 0x140fd9704: or dl, al
    rdx = t184;

    // 0x140fd9706: add dl, r14b
    rdx = t185;

    // 0x140fd9709: sub sil, dl
    rsi = t186;

    // 0x140fd9716: and rdx, r13
    rdx = t187;

    // 0x140fd9719: movzx eax, sil
    rax = t188;

    // 0x140fd971d: shl rax, 0x38
    rax = t189;

    // 0x140fd9721: or rdx, rax
    rdx = t190;

    // 0x140fd972e: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3417;

    // 0x140fd9735: imul rax, rcx
    rax = t191;

    // 0x140fd9739: sub rcx, rdx
    rcx = t192;

    // 0x140fd973c: mov rsi, rcx
    rsi = v6573;

    // 0x140fd973f: imul rsi, qword ptr [rbp - 0x28]
    rsi = t193;

    // 0x140fd9744: add rdx, rsi
    rdx = t194;

    // 0x140fd9751: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2820;

    // 0x140fd9758: mov r8, r14
    r8 = v6599;

    // 0x140fd975b: sub r8, rdx
    r8 = t195;

    // 0x140fd9768: add r8, r9
    r8 = t196;

    // 0x140fd976b: mov r12, qword ptr [rbp - 0x58]
    r12 = v4746;

    // 0x140fd976f: imul r8, r12
    r8 = v6618;

    // 0x140fd9773: add rsi, r8
    rsi = t197;

    // 0x140fd9776: sub rcx, rsi
    rcx = t198;

    // 0x140fd9779: mov rsi, rcx
    rsi = v6640;

    // 0x140fd977c: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4900;

    // 0x140fd9784: mov r11, qword ptr [rbp - 0x40]
    r11 = t199;

    // 0x140fd9788: sub r11, rdx
    r11 = t200;

    // 0x140fd978b: sub r11, r8
    r11 = t201;

    // 0x140fd978e: sub r11, rsi
    r11 = v6666;

    // 0x140fd9791: mov r13, qword ptr [rbp - 8]
    r13 = v5267;

    // 0x140fd9799: lea r9, [rdx + r8]
    r9 = t202;

    // 0x140fd97a1: add r9, r10
    r9 = v6688;

    // 0x140fd97a4: sub rcx, r10
    rcx = v6640;

    // 0x140fd97a7: sub rax, rdx
    rax = t203;

    // 0x140fd97aa: sub rax, r8
    rax = t204;

    // 0x140fd97ad: sub rax, rsi
    rax = v6716;

    // 0x140fd97b0: sub rax, r11
    rax = v6724;

    // 0x140fd97b8: add r9, rcx
    r9 = v6692;

    // 0x140fd97bb: sub rax, rcx
    rax = v6732;

    // 0x140fd97c3: add rax, r9
    rax = v6744;

    // 0x140fd97cd: mov r8, r15
    r8 = v6413;

    // 0x140fd97d0: mov rax, r12
    rax = v6626;

    // 0x140fd97d3: mov r15, r12
    r15 = v6626;

    // 0x140fd97d6: or rax, r13
    rax = v6785;

    // 0x140fd97d9: or rax, rbx
    rax = v6789;

    // 0x140fd97dc: mov r12, rbx
    r12 = v6650;

    // 0x140fd97df: or rax, qword ptr [rbp - 0x20]
    rax = v6796;

    // 0x140fd97ed: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3155;

    // 0x140fd97f1: imul rbx, rsi
    rbx = v6812;

    // 0x140fd97ff: imul r13, rsi
    r13 = v6820;

    // 0x140fd9803: mov r11, qword ptr [rbp - 0x88]
    r11 = v4421;

    // 0x140fd980a: or rsi, r11
    rsi = t205;

    // 0x140fd980d: mov rcx, rax
    rcx = v6805;

    // 0x140fd9810: or rcx, rsi
    rcx = t206;

    // 0x140fd9821: imul rax, rcx
    rax = t207;

    // 0x140fd982f: add rcx, rax
    rcx = t208;

    // 0x140fd9847: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3430;

    // 0x140fd984e: mov rcx, rdx
    rcx = v6903;

    // 0x140fd9851: and rcx, 0xffffffffffffff00
    rcx = t209;

    // 0x140fd985c: or r8, rcx
    r8 = t210;

    // 0x140fd9869: imul r10, r8
    r10 = t211;

    // 0x140fd9877: imul rax, r8
    rax = t212;

    // 0x140fd987b: add rdx, rax
    rdx = t213;

    // 0x140fd987e: imul rsi, rdx
    rsi = t214;

    // 0x140fd9882: add r14, rax
    r14 = t215;

    // 0x140fd9885: sub r14, rsi
    r14 = t216;

    // 0x140fd9892: add r14, rcx
    r14 = t217;

    // 0x140fd9895: mov r8, r15
    r8 = v6787;

    // 0x140fd9898: imul r14, r15
    r14 = v6965;

    // 0x140fd989c: lea rdi, [rsi + r14]
    rdi = t218;

    // 0x140fd98a0: add r10, rdi
    r10 = t219;

    // 0x140fd98a3: sub rdx, rdi
    rdx = t220;

    // 0x140fd98b3: imul rcx, r11
    rcx = t221;

    // 0x140fd98bb: sub r13, rcx
    r13 = t222;

    // 0x140fd98c8: add r15, r13
    r15 = t223;

    // 0x140fd98cb: imul r15, r8
    r15 = v7032;

    // 0x140fd98cf: sub r13, r15
    r13 = t224;

    // 0x140fd98dc: add r11, r13
    r11 = t225;

    // 0x140fd98df: mov rdi, r12
    rdi = v6803;

    // 0x140fd98e6: sub r13, r11
    r13 = v7044;

    // 0x140fd98f3: add r9, r13
    r9 = t226;

    // 0x140fd98f6: mov rcx, qword ptr [rbp - 8]
    rcx = v5267;

    // 0x140fd98fe: sub r13, r9
    r13 = v7068;

    // 0x140fd990b: add r8, r13
    r8 = t227;

    // 0x140fd990e: mov r12, qword ptr [rbp - 0x68]
    r12 = v5420;

    // 0x140fd9916: or r12, rcx
    r12 = v7086;

    // 0x140fd9919: or r12, rdi
    r12 = v7062;

    // 0x140fd992a: imul r12, qword ptr [rbp - 0xa0]
    r12 = t228;

    // 0x140fd9932: sub rax, rsi
    rax = t229;

    // 0x140fd9935: add rax, r12
    rax = t230;

    // 0x140fd9938: sub rax, r14
    rax = t231;

    // 0x140fd993b: add r10, rdx
    r10 = v6981;

    // 0x140fd993e: sub rax, rdx
    rax = v7156;

    // 0x140fd9941: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5498;

    // 0x140fd9949: add rax, r10
    rax = v7164;

    // 0x140fd994c: mov r12, qword ptr [rbp - 0x78]
    r12 = v3337;

    // 0x140fd9962: imul rax, qword ptr [rbp - 0x40]
    rax = t232;

    // 0x140fd9971: add rcx, rax
    rcx = t233;

    // 0x140fd9974: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t234;

    // 0x140fd998e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2820;

    // 0x140fd9995: mov r14, qword ptr [rbp - 0x48]
    r14 = v3469;

    // 0x140fd9999: sub rax, r14
    rax = t235;

    // 0x140fd99a6: add rcx, rax
    rcx = t236;

    // 0x140fd99ad: mov r10, rdx
    r10 = v7180;

    // 0x140fd99b0: add rcx, r14
    rcx = v7249;

    // 0x140fd99bb: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3482;

    // 0x140fd99c2: mov rax, qword ptr [rbp - 0xf8]
    rax = v3697;

    // 0x140fd99c9: sub rdx, rax
    rdx = t237;

    // 0x140fd99cc: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5572;

    // 0x140fd99d0: imul rcx, rdx
    rcx = t238;

    // 0x140fd99d4: mov r14, qword ptr [rbp - 0x38]
    r14 = v6121;

    // 0x140fd99d8: sub r14, rax
    r14 = t239;

    // 0x140fd99db: sub r14, rcx
    r14 = t240;

    // 0x140fd99de: imul r14, qword ptr [rbp - 0x58]
    r14 = v7322;

    // 0x140fd99e3: add rax, rcx
    rax = t241;

    // 0x140fd99e6: add rcx, r14
    rcx = t242;

    // 0x140fd99e9: sub rdx, rcx
    rdx = t243;

    // 0x140fd99ec: mov rcx, rsi
    rcx = v7240;

    // 0x140fd99f5: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4076;

    // 0x140fd99fc: shr rsi, cl
    rsi = t244;

    // 0x140fd99ff: sub rsi, rax
    rsi = t245;

    // 0x140fd9a02: add rax, r14
    rax = t246;

    // 0x140fd9a05: sub rsi, r14
    rsi = t247;

    // 0x140fd9a08: mov rcx, rdx
    rcx = v7350;

    // 0x140fd9a0f: sub rsi, rcx
    rsi = v7400;

    // 0x140fd9a17: add rax, rcx
    rax = v7392;

    // 0x140fd9a1a: sub rdx, rcx
    rdx = v7350;

    // 0x140fd9a1d: add rax, rsi
    rax = v7426;

    // 0x140fd9a20: sub rdx, rsi
    rdx = v7434;

    // 0x140fd9a28: add rdx, rax
    rdx = v7442;

    // 0x140fd9a52: sub rcx, rax
    rcx = v7495;

    // 0x140fd9a55: add rax, qword ptr [rbp - 0xb0]
    rax = v3339;

    // 0x140fd9a6d: add rdx, rcx
    rdx = v7515;

    // 0x140fd9a78: sub r13, r8
    r13 = v7092;

    // 0x140fd9a85: add rax, r13
    rax = t248;

    // 0x140fd9a93: add rbx, qword ptr [rbp - 0x10]
    rbx = t249;

    // 0x140fd9a97: add rbx, r15
    rbx = t250;

    // 0x140fd9a9a: add rbx, r11
    rbx = v7584;

    // 0x140fd9a9d: add rbx, r9
    rbx = v7592;

    // 0x140fd9aa0: add rbx, r8
    rbx = v7600;

    // 0x140fd9aa3: add rbx, rax
    rbx = v7608;

    // 0x140fd9ab0: add rax, rbx
    rax = t251;

    // 0x140fd9ab3: add rax, qword ptr [rbp - 0x30]
    rax = t252;

    // 0x140fd9abe: pop rbp
    rbp = v2057;

    // 0x140460de2: mov rsp, r12
    rsp = v7194;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5813;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6017;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6169;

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
    r9 = v6764;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6871;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7186;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7223;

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
    rdi = v7275;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7462;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140460df2: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t253;
    *(uint8_t*)0x7fff001fee4e = t254;
    *(uint8_t*)0x7fff001fee4d = t255;
    *(uint8_t*)0x7fff001fee4c = t256;
    *(uint8_t*)0x7fff001fee4b = t257;
    *(uint8_t*)0x7fff001fee4a = t258;
    *(uint8_t*)0x7fff001fee49 = t259;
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
    *(uint8_t*)0x7fff001fee77 = t260;
    *(uint8_t*)0x7fff001fee76 = t261;
    *(uint8_t*)0x7fff001fee75 = t262;
    *(uint8_t*)0x7fff001fee74 = t263;
    *(uint8_t*)0x7fff001fee73 = t264;
    *(uint8_t*)0x7fff001fee72 = t265;
    *(uint8_t*)0x7fff001fee71 = t266;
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
    *(uint8_t*)0x7fff001fee97 = t267;
    *(uint8_t*)0x7fff001fee96 = t268;
    *(uint8_t*)0x7fff001fee95 = t269;
    *(uint8_t*)0x7fff001fee94 = t270;
    *(uint8_t*)0x7fff001fee93 = t271;
    *(uint8_t*)0x7fff001fee92 = t272;
    *(uint8_t*)0x7fff001fee91 = t273;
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
    *(uint8_t*)0x7fff001feecf = t274;
    *(uint8_t*)0x7fff001feece = t275;
    *(uint8_t*)0x7fff001feecd = t276;
    *(uint8_t*)0x7fff001feecc = t277;
    *(uint8_t*)0x7fff001feecb = t278;
    *(uint8_t*)0x7fff001feeca = t279;
    *(uint8_t*)0x7fff001feec9 = t280;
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
    *(uint8_t*)0x7fff001fee27 = t281;
    *(uint8_t*)0x7fff001fee26 = t282;
    *(uint8_t*)0x7fff001fee25 = t283;
    *(uint8_t*)0x7fff001fee24 = t284;
    *(uint8_t*)0x7fff001fee23 = t285;
    *(uint8_t*)0x7fff001fee22 = t286;
    *(uint8_t*)0x7fff001fee21 = t287;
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
    *(uint8_t*)0x7fff001fef2f = t288;
    *(uint8_t*)0x7fff001fef2e = t289;
    *(uint8_t*)0x7fff001fef2d = t290;
    *(uint8_t*)0x7fff001fef2c = t291;
    *(uint8_t*)0x7fff001fef2b = t292;
    *(uint8_t*)0x7fff001fef2a = t293;
    *(uint8_t*)0x7fff001fef29 = t294;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t295;
    *(uint8_t*)0x7fff001fef3e = t296;
    *(uint8_t*)0x7fff001fef3d = t297;
    *(uint8_t*)0x7fff001fef3c = t298;
    *(uint8_t*)0x7fff001fef3b = t299;
    *(uint8_t*)0x7fff001fef3a = t300;
    *(uint8_t*)0x7fff001fef39 = t301;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t302;
    *(uint8_t*)0x7fff001fef46 = t303;
    *(uint8_t*)0x7fff001fef45 = t304;
    *(uint8_t*)0x7fff001fef44 = t305;
    *(uint8_t*)0x7fff001fef43 = t306;
    *(uint8_t*)0x7fff001fef42 = t307;
    *(uint8_t*)0x7fff001fef41 = t308;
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
    *(uint8_t*)0x7fff001fef67 = t309;
    *(uint8_t*)0x7fff001fef66 = t310;
    *(uint8_t*)0x7fff001fef65 = t311;
    *(uint8_t*)0x7fff001fef64 = t312;
    *(uint8_t*)0x7fff001fef63 = t313;
    *(uint8_t*)0x7fff001fef62 = t314;
    *(uint8_t*)0x7fff001fef61 = t315;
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
    *(uint8_t*)0x7fff001fef97 = t316;
    *(uint8_t*)0x7fff001fef96 = t317;
    *(uint8_t*)0x7fff001fef95 = t318;
    *(uint8_t*)0x7fff001fef94 = t319;
    *(uint8_t*)0x7fff001fef93 = t320;
    *(uint8_t*)0x7fff001fef92 = t321;
    *(uint8_t*)0x7fff001fef91 = t322;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t323;
    *(uint8_t*)0x7fff001fef9e = t324;
    *(uint8_t*)0x7fff001fef9d = t325;
    *(uint8_t*)0x7fff001fef9c = t326;
    *(uint8_t*)0x7fff001fef9b = t327;
    *(uint8_t*)0x7fff001fef9a = t328;
    *(uint8_t*)0x7fff001fef99 = t329;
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
    *(uint8_t*)0x7fff001fefb7 = t330;
    *(uint8_t*)0x7fff001fefb6 = t331;
    *(uint8_t*)0x7fff001fefb5 = t332;
    *(uint8_t*)0x7fff001fefb4 = t333;
    *(uint8_t*)0x7fff001fefb3 = t334;
    *(uint8_t*)0x7fff001fefb2 = t335;
    *(uint8_t*)0x7fff001fefb1 = t336;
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

    // 0x14043ab36: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1416c6dc8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1416c6dd9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140fd8b6a: push rbp
    *(uint8_t*)0x7fff001fee37 = t309;
    *(uint8_t*)0x7fff001fee36 = t310;
    *(uint8_t*)0x7fff001fee35 = t311;
    *(uint8_t*)0x7fff001fee34 = t312;
    *(uint8_t*)0x7fff001fee33 = t313;
    *(uint8_t*)0x7fff001fee32 = t314;
    *(uint8_t*)0x7fff001fee31 = t315;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fd8b80: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x140fd8b8c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2807;

    // 0x140fd8c6f: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3053;

    // 0x140fd8cb3: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3133;

    // 0x140fd8cc4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3155;

    // 0x140fd8cd8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc36331483feb1db;

    // 0x140fd8cdf: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3194;

    // 0x140fd8cf2: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc36331483feb1dc;

    // 0x140fd8cf9: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3224;

    // 0x140fd8d25: cmp rbx, r10
    *(bytes<0>*)<sym> = 0xb9ecfafc9f3c567a;

    // 0x140fd8d59: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x1a;
    *(uint8_t*)0x7fff001fed86 = 0x3f;
    *(uint8_t*)0x7fff001fed85 = 0x30;
    *(uint8_t*)0x7fff001fed84 = 0xdc;
    *(uint8_t*)0x7fff001fed83 = 0xf6;
    *(uint8_t*)0x7fff001fed82 = 0xeb;
    *(uint8_t*)0x7fff001fed81 = 0x95;
    *(uint64_t*)0x7fff001fed80 = v3339;

    // 0x140fd8d64: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t337;
    *(uint8_t*)0x7fff001fed76 = t338;
    *(uint8_t*)0x7fff001fed75 = t339;
    *(uint8_t*)0x7fff001fed74 = t340;
    *(uint8_t*)0x7fff001fed73 = t341;
    *(uint8_t*)0x7fff001fed72 = t342;
    *(uint8_t*)0x7fff001fed71 = t343;
    *(uint64_t*)0x7fff001fed70 = v3352;

    // 0x140fd8d6f: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t344;
    *(uint8_t*)0x7fff001fee16 = t345;
    *(uint8_t*)0x7fff001fee15 = t346;
    *(uint8_t*)0x7fff001fee14 = t347;
    *(uint8_t*)0x7fff001fee13 = t348;
    *(uint8_t*)0x7fff001fee12 = t349;
    *(uint8_t*)0x7fff001fee11 = t350;
    *(uint64_t*)0x7fff001fee10 = v3365;

    // 0x140fd8d77: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v3378;

    // 0x140fd8d82: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t351;
    *(uint8_t*)0x7fff001fedc6 = t352;
    *(uint8_t*)0x7fff001fedc5 = t353;
    *(uint8_t*)0x7fff001fedc4 = t354;
    *(uint8_t*)0x7fff001fedc3 = t355;
    *(uint8_t*)0x7fff001fedc2 = t356;
    *(uint8_t*)0x7fff001fedc1 = t357;
    *(uint64_t*)0x7fff001fedc0 = v3391;

    // 0x140fd8d8d: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3404;

    // 0x140fd8d9b: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t358;
    *(uint8_t*)0x7fff001fed4e = t359;
    *(uint8_t*)0x7fff001fed4d = t360;
    *(uint8_t*)0x7fff001fed4c = t361;
    *(uint8_t*)0x7fff001fed4b = t362;
    *(uint8_t*)0x7fff001fed4a = t363;
    *(uint8_t*)0x7fff001fed49 = t364;
    *(uint64_t*)0x7fff001fed48 = v3417;

    // 0x140fd8da9: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t365;
    *(uint8_t*)0x7fff001fed96 = t366;
    *(uint8_t*)0x7fff001fed95 = t367;
    *(uint8_t*)0x7fff001fed94 = t368;
    *(uint8_t*)0x7fff001fed93 = t369;
    *(uint8_t*)0x7fff001fed92 = t370;
    *(uint8_t*)0x7fff001fed91 = t371;
    *(uint64_t*)0x7fff001fed90 = v3430;

    // 0x140fd8db7: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t372;
    *(uint8_t*)0x7fff001fed8e = t373;
    *(uint8_t*)0x7fff001fed8d = t374;
    *(uint8_t*)0x7fff001fed8c = t375;
    *(uint8_t*)0x7fff001fed8b = t376;
    *(uint8_t*)0x7fff001fed8a = t377;
    *(uint8_t*)0x7fff001fed89 = t378;
    *(uint64_t*)0x7fff001fed88 = v3443;

    // 0x140fd8dc5: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t379;
    *(uint8_t*)0x7fff001fed66 = t380;
    *(uint8_t*)0x7fff001fed65 = t381;
    *(uint8_t*)0x7fff001fed64 = t382;
    *(uint8_t*)0x7fff001fed63 = t383;
    *(uint8_t*)0x7fff001fed62 = t384;
    *(uint8_t*)0x7fff001fed61 = t385;
    *(uint64_t*)0x7fff001fed60 = v3456;

    // 0x140fd8dd3: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t386;
    *(uint8_t*)0x7fff001fedee = t387;
    *(uint8_t*)0x7fff001feded = t388;
    *(uint8_t*)0x7fff001fedec = t389;
    *(uint8_t*)0x7fff001fedeb = t390;
    *(uint8_t*)0x7fff001fedea = t391;
    *(uint8_t*)0x7fff001fede9 = t392;
    *(uint64_t*)0x7fff001fede8 = v3469;

    // 0x140fd8dde: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v3337;

    // 0x140fd8de2: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t393;
    *(uint8_t*)0x7fff001fed36 = t394;
    *(uint8_t*)0x7fff001fed35 = t395;
    *(uint8_t*)0x7fff001fed34 = t396;
    *(uint8_t*)0x7fff001fed33 = t397;
    *(uint8_t*)0x7fff001fed32 = t398;
    *(uint8_t*)0x7fff001fed31 = t399;
    *(uint64_t*)0x7fff001fed30 = v3482;

    // 0x140fd8df0: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t400;
    *(uint8_t*)0x7fff001fedf6 = t401;
    *(uint8_t*)0x7fff001fedf5 = t402;
    *(uint8_t*)0x7fff001fedf4 = t403;
    *(uint8_t*)0x7fff001fedf3 = t404;
    *(uint8_t*)0x7fff001fedf2 = t405;
    *(uint8_t*)0x7fff001fedf1 = t406;
    *(uint64_t*)0x7fff001fedf0 = v3506;

    // 0x140fd8df4: mov qword ptr [rdx + rsi], r14
    *(uint8_t*)0x7fff001fed27 = t372;
    *(uint8_t*)0x7fff001fed26 = t373;
    *(uint8_t*)0x7fff001fed25 = t374;
    *(uint8_t*)0x7fff001fed24 = t375;
    *(uint8_t*)0x7fff001fed23 = t376;
    *(uint8_t*)0x7fff001fed22 = t377;
    *(uint8_t*)0x7fff001fed21 = t378;
    *(uint64_t*)0x7fff001fed20 = v3443;

    // 0x140fd8e38: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t407;
    *(uint8_t*)0x7fff001fedb6 = t408;
    *(uint8_t*)0x7fff001fedb5 = t409;
    *(uint8_t*)0x7fff001fedb4 = t410;
    *(uint8_t*)0x7fff001fedb3 = t411;
    *(uint8_t*)0x7fff001fedb2 = t412;
    *(uint8_t*)0x7fff001fedb1 = t413;
    *(uint64_t*)0x7fff001fedb0 = v3597;

    // 0x140fd8e7b: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = v1039;
    *(uint8_t*)0x7fff001fed3e = v1037;
    *(uint8_t*)0x7fff001fed3d = v1035;
    *(uint8_t*)0x7fff001fed3c = v1033;
    *(uint8_t*)0x7fff001fed3b = v1031;
    *(uint8_t*)0x7fff001fed3a = v1029;
    *(uint8_t*)0x7fff001fed39 = v1027;
    *(uint64_t*)0x7fff001fed38 = v3697;

    // 0x140fd8ef8: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3825;

    // 0x140fd8f79: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3288;

    // 0x140fd8f88: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = t414;
    *(uint8_t*)0x7fff001ff00e = t415;
    *(uint8_t*)0x7fff001ff00d = t416;
    *(uint8_t*)0x7fff001ff00c = t417;
    *(uint8_t*)0x7fff001ff00b = t418;
    *(uint8_t*)0x7fff001ff00a = t419;
    *(uint8_t*)0x7fff001ff009 = t420;
    *(uint64_t*)0x7fff001ff008 = v3996;

    // 0x140fd8fd2: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t421;
    *(uint8_t*)0x7fff001fed46 = t422;
    *(uint8_t*)0x7fff001fed45 = t423;
    *(uint8_t*)0x7fff001fed44 = t424;
    *(uint8_t*)0x7fff001fed43 = t425;
    *(uint8_t*)0x7fff001fed42 = t426;
    *(uint8_t*)0x7fff001fed41 = t427;
    *(uint64_t*)0x7fff001fed40 = v4076;

    // 0x140fd9098: and qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t428;
    *(uint8_t*)0x7fff001fedf6 = t429;
    *(uint8_t*)0x7fff001fedf5 = t430;
    *(uint8_t*)0x7fff001fedf4 = t431;
    *(uint8_t*)0x7fff001fedf3 = t432;
    *(uint8_t*)0x7fff001fedf2 = t433;
    *(uint8_t*)0x7fff001fedf1 = t434;
    *(uint64_t*)0x7fff001fedf0 = t199;

    // 0x140fd90e3: cmp r11, rcx
    *(bytes<0>*)<sym> = t435;

    // 0x140fd90ee: and ecx, esi
    *(bytes<0>*)<sym> = t436;

    // 0x140fd90f3: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t437;
    *(uint8_t*)0x7fff001fedae = t438;
    *(uint8_t*)0x7fff001fedad = t439;
    *(uint8_t*)0x7fff001fedac = t440;
    *(uint8_t*)0x7fff001fedab = t441;
    *(uint8_t*)0x7fff001fedaa = t442;
    *(uint8_t*)0x7fff001feda9 = t443;
    *(uint64_t*)0x7fff001feda8 = v4421;

    // 0x140fd91ea: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x6b;
    *(uint8_t*)0x7fff001fede6 = 0x2b;
    *(uint8_t*)0x7fff001fede5 = 0xbb;
    *(uint8_t*)0x7fff001fede4 = 0x76;
    *(uint8_t*)0x7fff001fede3 = 0xe0;
    *(uint8_t*)0x7fff001fede2 = 0x7;
    *(uint8_t*)0x7fff001fede1 = 0x46;
    *(uint64_t*)0x7fff001fede0 = v2820;

    // 0x140fd9200: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4746;

    // 0x140fd924d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x31c1174b93b6deff;

    // 0x140fd9284: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4900;

    // 0x140fd9292: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x8d;
    *(uint8_t*)0x7fff001fed56 = 0xc5;
    *(uint8_t*)0x7fff001fed55 = 0x66;
    *(uint8_t*)0x7fff001fed54 = 0xc2;
    *(uint8_t*)0x7fff001fed53 = 0x8a;
    *(uint8_t*)0x7fff001fed52 = 0x3;
    *(uint8_t*)0x7fff001fed51 = 0xf6;
    *(uint64_t*)0x7fff001fed50 = v4931;

    // 0x140fd93bd: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5267;

    // 0x140fd947a: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t444;
    *(uint8_t*)0x7fff001fee06 = t445;
    *(uint8_t*)0x7fff001fee05 = t446;
    *(uint8_t*)0x7fff001fee04 = t447;
    *(uint8_t*)0x7fff001fee03 = t448;
    *(uint8_t*)0x7fff001fee02 = t449;
    *(uint8_t*)0x7fff001fee01 = t450;
    *(uint64_t*)0x7fff001fee00 = v5528;

    // 0x140fd94ab: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t451;
    *(uint8_t*)0x7fff001fee0e = t452;
    *(uint8_t*)0x7fff001fee0d = t453;
    *(uint8_t*)0x7fff001fee0c = t454;
    *(uint8_t*)0x7fff001fee0b = t441;
    *(uint8_t*)0x7fff001fee0a = t442;
    *(uint8_t*)0x7fff001fee09 = t443;
    *(uint64_t*)0x7fff001fee08 = v5572;

    // 0x140fd952d: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5420;

    // 0x140fd953f: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5498;

    // 0x140fd95d5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5993;

    // 0x140fd9638: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v6121;

    // 0x140fd9640: mov ecx, r12d
    *(bytes<0>*)<sym> = t455;

    // 0x140fd9647: or ecx, esi
    *(bytes<0>*)<sym> = t456;

    // 0x140fd9649: lea r13d, [r12 + rsi]
    *(bytes<0>*)<sym> = t457;

    // 0x140fd9650: sub r13d, ecx
    *(bytes<0>*)<sym> = t458;

    // 0x140fd965b: mov edx, esi
    *(bytes<0>*)<sym> = t459;

    // 0x140fd965d: and edx, edi
    *(bytes<0>*)<sym> = t460;

    // 0x140fd965f: and r11d, edi
    *(bytes<0>*)<sym> = t461;

    // 0x140fd9662: and r13d, edi
    *(bytes<0>*)<sym> = t462;

    // 0x140fd9670: mov ebx, esi
    *(bytes<0>*)<sym> = t463;

    // 0x140fd9672: and ebx, edi
    *(bytes<0>*)<sym> = t464;

    // 0x140fd9674: lea r14d, [r9 + rsi]
    *(bytes<0>*)<sym> = t465;

    // 0x140fd9678: or esi, r9d
    *(bytes<0>*)<sym> = t466;

    // 0x140fd967d: cmp edx, r11d
    *(bytes<0>*)<sym> = t467;

    // 0x140fd9685: cmp r13d, r11d
    *(bytes<0>*)<sym> = t468;

    // 0x140fd968b: add r14d, ecx
    *(bytes<0>*)<sym> = t469;

    // 0x140fd9691: and r15d, edi
    *(bytes<0>*)<sym> = t470;

    // 0x140fd9694: sub r14d, esi
    *(bytes<0>*)<sym> = t471;

    // 0x140fd9697: sub r14d, edx
    *(bytes<0>*)<sym> = t472;

    // 0x140fd969a: and edi, r14d
    *(bytes<0>*)<sym> = t473;

    // 0x140fd96b0: mov r14d, r12d
    *(bytes<0>*)<sym> = t474;

    // 0x140fd96b6: cmp ebx, r15d
    *(bytes<0>*)<sym> = t475;

    // 0x140fd96bc: add r9d, ecx
    *(bytes<0>*)<sym> = t476;

    // 0x140fd96bf: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = t477;

    // 0x140fd96cf: cmp edi, r15d
    *(bytes<0>*)<sym> = t478;

    // 0x140fd96da: mov qword ptr [r15], r9
    *(uint8_t*)0x7fff001fee47 = t479;
    *(uint8_t*)0x7fff001fee46 = t480;
    *(uint8_t*)0x7fff001fee45 = t481;
    *(uint8_t*)0x7fff001fee44 = t482;
    *(uint8_t*)0x7fff001fee43 = t483;
    *(uint8_t*)0x7fff001fee42 = t484;
    *(uint8_t*)0x7fff001fee41 = t485;
    *(uint64_t*)0x7fff001fee40 = v6415;

    // 0x140fd96dd: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t486;
    *(uint8_t*)0x7fff001fee4e = t487;
    *(uint8_t*)0x7fff001fee4d = t488;
    *(uint8_t*)0x7fff001fee4c = t489;
    *(uint8_t*)0x7fff001fee4b = t490;
    *(uint8_t*)0x7fff001fee4a = t491;
    *(uint8_t*)0x7fff001fee49 = t492;
    *(uint64_t*)0x7fff001fee48 = v5813;

    // 0x140fd96e1: mov qword ptr [r15 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t493;
    *(uint8_t*)0x7fff001fee76 = t494;
    *(uint8_t*)0x7fff001fee75 = t495;
    *(uint8_t*)0x7fff001fee74 = t496;
    *(uint8_t*)0x7fff001fee73 = t497;
    *(uint8_t*)0x7fff001fee72 = t498;
    *(uint8_t*)0x7fff001fee71 = t499;
    *(uint64_t*)0x7fff001fee70 = v6017;

    // 0x140fd96e5: mov qword ptr [r15 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x7f;
    *(uint8_t*)0x7fff001fee94 = 0xff;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x1f;
    *(uint8_t*)0x7fff001fee91 = 0xf0;
    *(uint64_t*)0x7fff001fee90 = v6169;

    // 0x140fd96ec: add esi, edx
    *(bytes<0>*)<sym> = t500;

    // 0x140fd96ee: neg esi
    *(bytes<0>*)<sym> = t501;

    // 0x140fd96f0: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t502;

    // 0x140fd9719: movzx eax, sil
    *(bytes<0>*)<sym> = t503;
    *(bytes<0>*)<sym> = t504;

    // 0x140fd97c6: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t505;
    *(uint8_t*)0x7fff001fef2e = t506;
    *(uint8_t*)0x7fff001fef2d = t507;
    *(uint8_t*)0x7fff001fef2c = t508;
    *(uint8_t*)0x7fff001fef2b = t509;
    *(uint8_t*)0x7fff001fef2a = t510;
    *(uint8_t*)0x7fff001fef29 = t511;
    *(uint64_t*)0x7fff001fef28 = v6764;

    // 0x140fd9813: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t512;
    *(uint8_t*)0x7fff001fedf6 = t513;
    *(uint8_t*)0x7fff001fedf5 = t514;
    *(uint8_t*)0x7fff001fedf4 = t515;
    *(uint8_t*)0x7fff001fedf3 = t516;
    *(uint8_t*)0x7fff001fedf2 = t517;
    *(uint8_t*)0x7fff001fedf1 = t518;
    *(uint64_t*)0x7fff001fedf0 = v6837;

    // 0x140fd983a: mov qword ptr [r8 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6871;

    // 0x140fd98b7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t519;
    *(uint8_t*)0x7fff001fee26 = t520;
    *(uint8_t*)0x7fff001fee25 = t521;
    *(uint8_t*)0x7fff001fee24 = t522;
    *(uint8_t*)0x7fff001fee23 = t523;
    *(uint8_t*)0x7fff001fee22 = t524;
    *(uint8_t*)0x7fff001fee21 = t525;
    *(uint64_t*)0x7fff001fee20 = v7007;

    // 0x140fd9950: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t526;
    *(uint8_t*)0x7fff001fef3e = t527;
    *(uint8_t*)0x7fff001fef3d = t528;
    *(uint8_t*)0x7fff001fef3c = t529;
    *(uint8_t*)0x7fff001fef3b = t530;
    *(uint8_t*)0x7fff001fef3a = t531;
    *(uint8_t*)0x7fff001fef39 = t532;
    *(uint64_t*)0x7fff001fef38 = v7186;

    // 0x140fd997c: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t533;
    *(uint8_t*)0x7fff001fef46 = t534;
    *(uint8_t*)0x7fff001fef45 = t535;
    *(uint8_t*)0x7fff001fef44 = t536;
    *(uint8_t*)0x7fff001fef43 = t537;
    *(uint8_t*)0x7fff001fef42 = t538;
    *(uint8_t*)0x7fff001fef41 = t539;
    *(uint64_t*)0x7fff001fef40 = v7223;

    // 0x140fd99b3: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t540;
    *(uint8_t*)0x7fff001fef9e = t541;
    *(uint8_t*)0x7fff001fef9d = t542;
    *(uint8_t*)0x7fff001fef9c = t543;
    *(uint8_t*)0x7fff001fef9b = t544;
    *(uint8_t*)0x7fff001fef9a = t545;
    *(uint8_t*)0x7fff001fef99 = t546;
    *(uint64_t*)0x7fff001fef98 = v7275;

    // 0x140fd9a2b: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t547;
    *(uint8_t*)0x7fff001fefb6 = t548;
    *(uint8_t*)0x7fff001fefb5 = t549;
    *(uint8_t*)0x7fff001fefb4 = t550;
    *(uint8_t*)0x7fff001fefb3 = t551;
    *(uint8_t*)0x7fff001fefb2 = t552;
    *(uint8_t*)0x7fff001fefb1 = t553;
    *(uint64_t*)0x7fff001fefb0 = v7462;

    // 0x140fd9a70: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x36;
    *(uint8_t*)0x7fff001fefde = 0x9f;
    *(uint8_t*)0x7fff001fefdd = 0xe;
    *(uint8_t*)0x7fff001fefdc = 0xb5;
    *(uint8_t*)0x7fff001fefdb = 0x4e;
    *(uint8_t*)0x7fff001fefda = 0xd4;
    *(uint8_t*)0x7fff001fefd9 = 0xc3;
    *(uint64_t*)0x7fff001fefd8 = v7527;

    // 0x140460de5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xd;
    *(uint64_t*)0x7fff001fee38 = 0x140460dea;

    // 0x140460df2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xd;
    *(uint64_t*)0x7fff001feff8 = 0x140460df6;

    // 0x1750: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
