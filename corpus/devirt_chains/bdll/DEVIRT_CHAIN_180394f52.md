# Devirtualized pseudocode — chain bdll_180394f52

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180394f52` |
| seed | `0xacaadc13983ad472` |
| insns_emulated | `3351` |
| expected_insns | `834` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa11fa8de61d1966d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 834 |
| raw mem_writes | 5944 |
| stmts after lifting | 2040 |
| constant-only writes before fold | 1027 |
| constant-only writes after fold  | 1027 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 526 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0xec10867ad859a13a
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xa11fa8de61d1966f
```

## CSE common sub-expressions

```
    t1 = (v2906 - v2928)
    t2 = (v2930 + v2921)
    t3 = (v2946 + v2938)
    t4 = (v3253 ^ v3251)
    t5 = (v3255 * v3251)
    t6 = (v3266 >> 0x3c)
    t7 = (v3275 >> 0x20)
    t8 = (v3277 >> (zext<64>(extract<7:0>(v3268)) & 0x3f))
    t9 = (v3284 ^ v3262)
   t10 = (v3312 * v3251)
   t11 = (v3325 ^ v3323)
   t12 = (v3327 * v3323)
   t13 = (v3338 >> 0x3c)
   t14 = (v3347 >> 0x20)
   t15 = (v3349 >> (zext<64>(extract<7:0>(v3340)) & 0x3f))
   t16 = (v3356 ^ v3334)
   t17 = (v3363 * v3323)
   t18 = (v3319 ^ v3370)
   t19 = (v3381 + v3374)
   t20 = (v3393 ^ v3391)
   t21 = (v3395 * v3391)
   t22 = (v3406 >> 0x3c)
   t23 = (v3415 >> 0x20)
   t24 = (v3417 >> (zext<64>(extract<7:0>(v3408)) & 0x3f))
   t25 = (v3424 ^ v3402)
   t26 = (v3431 * v3391)
   t27 = (v3438 ^ v3370)
   t28 = (v3451 ^ v3449)
   t29 = (v3453 * v3449)
   t30 = (v3464 >> 0x3c)
   t31 = (v3473 >> 0x20)
   t32 = (v3475 >> (zext<64>(extract<7:0>(v3466)) & 0x3f))
   t33 = (v3489 ^ v3442)
   t34 = (v3482 ^ v3460)
   t35 = (v3498 * v3449)
   t36 = (v3505 ^ v3370)
   t37 = (v3516 ^ v3509)
   t38 = (v3518 | v3491)
   t39 = concat(0x0, ((v3592 == 1) ? 0x1 : 0x0))
   t40 = (v2818 ^ v3596)
   t41 = (v3598 * v3596)
   t42 = (v3609 >> 0x3c)
   t43 = (v3618 >> 0x20)
   t44 = (v3620 >> (zext<64>(extract<7:0>(v3611)) & 0x3f))
   t45 = (v3627 ^ v3605)
   t46 = (v3643 * v3596)
   t47 = (v3650 ^ v3370)
   t48 = concat(0x0, ((v3669 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3675)
   t50 = (v3676 * v3383)
   t51 = -(v3973)
   t52 = (v3996 - v3687)
   t53 = (v3998 + 0x46f50)
   t54 = (v4213 - v4014)
   t55 = (v4225 + v4215)
   t56 = (v4281 ^ v4277)
   t57 = (v4283 * v4277)
   t58 = (v4294 >> 0x3c)
   t59 = (v4303 >> 0x20)
   t60 = (v4305 >> (zext<64>(extract<7:0>(v4296)) & 0x3f))
   t61 = (v4312 ^ v4290)
   t62 = (v4334 * v4277)
   t63 = (v4347 ^ v4345)
   t64 = (v4351 * v4345)
   t65 = (v4362 >> 0x3c)
   t66 = (v4371 >> 0x20)
   t67 = (v4373 >> (zext<64>(extract<7:0>(v4364)) & 0x3f))
   t68 = (v4380 ^ v4358)
   t69 = (v4387 * v4345)
   t70 = (v4341 ^ v4394)
   t71 = (v4405 ^ v4398)
   t72 = (v4416 ^ v4414)
   t73 = (v4418 * v4414)
   t74 = (v4429 >> 0x3c)
   t75 = (v4438 >> 0x20)
   t76 = (v4440 >> (zext<64>(extract<7:0>(v4431)) & 0x3f))
   t77 = (v4447 ^ v4425)
   t78 = (v4454 * v4414)
   t79 = (v4461 ^ v4394)
   t80 = (v4474 ^ v4472)
   t81 = (v4476 * v4472)
   t82 = (v4487 >> 0x3c)
   t83 = (v4496 >> 0x20)
   t84 = (v4498 >> (zext<64>(extract<7:0>(v4489)) & 0x3f))
   t85 = (v4512 ^ v4465)
   t86 = (v4514 | v4407)
   t87 = (v4505 ^ v4483)
   t88 = (v4528 * v4472)
   t89 = (v4535 ^ v4394)
   t90 = (v4546 ^ v4539)
   t91 = (v4583 + v4575)
   t92 = (v4548 | v4521)
   t93 = concat(0x0, ((v4602 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v4642)
   t95 = (v4665 ^ v4663)
   t96 = (v4667 * v4663)
   t97 = (v4678 >> 0x3c)
   t98 = (v4687 >> 0x20)
   t99 = (v4689 >> (zext<64>(extract<7:0>(v4680)) & 0x3f))
  t100 = (v4696 ^ v4674)
  t101 = (v4703 * v4663)
  t102 = (v4710 ^ v4394)
  t103 = (v4575 + v4714)
  t104 = (v4732 - v4593)
  t105 = (v4742 + v4734)
  t106 = (v4744 * v4650)
  t107 = (v4593 + v4752)
  t108 = (v4769 - v4756)
  t109 = (v4779 + v4771)
  t110 = (v4575 + v5165)
  t111 = (v5183 - v4593)
  t112 = (v5191 - v4752)
  t113 = (v5215 + v5207)
  t114 = (v5225 + v5227)
  t115 = (v5237 + v5229)
  t116 = (v5247 + v4756)
  t117 = (v5263 + v5288)
  t118 = zext<?>(v5319)
  t119 = zext<?>(v5322)
  t120 = zext<?>(v5330)
  t121 = zext<?>(v5333)
  t122 = zext<?>(v5341)
  t123 = zext<?>(v5350)
  t124 = zext<?>(v5353)
  t125 = zext<?>(v5361)
  t126 = zext<?>(v5370)
  t127 = zext<?>(v5373)
  t128 = zext<?>(v5382)
  t129 = (v5390 >> 0x1c)
  t130 = zext<?>(v5399)
  t131 = zext<?>(v5402)
  t132 = (v5410 >> 0x1b)
  t133 = zext<?>(v5421)
  t134 = concat(0x0, (((~(v5438) & ~(v5442)) == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v5454)
  t136 = zext<?>(v5465)
  t137 = zext<?>(v5474)
  t138 = (v5475 << 0x1c)
  t139 = (v5383 | v5485)
  t140 = zext<?>(v5499)
  t141 = zext<?>(v5507)
  t142 = (v5515 >> 0x38)
  t143 = (v5524 >> 0x37)
  t144 = concat(extract<63:8>(v5526), (extract<7:0>(v5526) & 0x7d))
  t145 = concat(extract<63:8>(v5500), (((~(v5542) & ~(v5546)) == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v5550)
  t147 = zext<?>(v5559)
  t148 = concat(extract<63:8>(v5560), ((v5573 == 1) ? 0x1 : 0x0))
  t149 = concat(0x0, ((((~(v5438) & ~(v5442)) == 1) ? 0x1 : 0x0) & ((v5573 == 1) ? 0x1 : 0x0)))
  t150 = concat(0x0, (((((~(v5438) & ~(v5442)) == 1) ? 0x1 : 0x0) & ((v5573 == 1) ? 0x1 : 0x0)) | (((~(v5542) & ~(v5546)) == 1) ? 0x1 : 0x0)))
  t151 = concat(0x0, ((((((~(v5438) & ~(v5442)) == 1) ? 0x1 : 0x0) & ((v5573 == 1) ? 0x1 : 0x0)) | (((~(v5542) & ~(v5546)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5526) & 0x7d)))
  t152 = concat(extract<63:8>(v5517), (extract<7:0>(v5517) + zext<?>(v5601)))
  t153 = concat(extract<63:8>(v5517), ((extract<7:0>(v5517) + zext<?>(v5601)) - ((((((~(v5438) & ~(v5442)) == 1) ? 0x1 : 0x0) & ((v5573 == 1) ? 0x1 : 0x0)) | (((~(v5542) & ~(v5546)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5526) & 0x7d))))
  t154 = (v5623 & v5492)
  t155 = concat(extract<63:8>(v5517), (((extract<7:0>(v5517) + zext<?>(v5601)) - ((((((~(v5438) & ~(v5442)) == 1) ? 0x1 : 0x0) & ((v5573 == 1) ? 0x1 : 0x0)) | (((~(v5542) & ~(v5546)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5526) & 0x7d))) + 0x3e))
  t156 = zext<?>(v5641)
  t157 = (v5642 << 0x38)
  t158 = (v5625 | v5644)
  t159 = (v5682 | v5689)
  t160 = (v5707 - v5651)
  t161 = (v5709 * v5700)
  t162 = (v5741 - v5651)
  t163 = (v5743 - v5717)
  t164 = (v5717 + v5651)
  t165 = (v5797 - v5651)
  t166 = (v5689 | v5680)
  t167 = zext<?>(v5829)
  t168 = zext<?>(v5834)
  t169 = zext<?>(v5844)
  t170 = zext<?>(v5847)
  t171 = zext<?>(v5855)
  t172 = zext<?>(v5864)
  t173 = zext<?>(v5873)
  t174 = zext<?>(v5881)
  t175 = zext<?>(v5890)
  t176 = zext<?>(v5893)
  t177 = zext<?>(v5902)
  t178 = (v5910 >> 0x1e)
  t179 = zext<?>(v5919)
  t180 = zext<?>(v5922)
  t181 = (v5930 >> 0x1d)
  t182 = zext<?>(v5939)
  t183 = concat(0x0, (((~(v5956) & ~(v5960)) == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v5972)
  t185 = zext<?>(v5983)
  t186 = zext<?>(v5992)
  t187 = (v5993 << 0x1e)
  t188 = (v5903 | v6003)
  t189 = zext<?>(v6019)
  t190 = zext<?>(v6027)
  t191 = (v6035 >> 0x3c)
  t192 = (v5412 >> 0x3b)
  t193 = concat(extract<63:8>(v6044), (extract<7:0>(v6044) & 0x6))
  t194 = concat(0x3fffff, (((~(v6060) & ~(v6064)) == 1) ? 0x1 : 0x0))
  t195 = zext<?>(v6068)
  t196 = zext<?>(v6076)
  t197 = concat(extract<63:8>(v6020), ((v6090 == 1) ? 0x1 : 0x0))
  t198 = concat(0x0, ((((~(v5956) & ~(v5960)) == 1) ? 0x1 : 0x0) & ((v6090 == 1) ? 0x1 : 0x0)))
  t199 = concat(0x0, (((((~(v5956) & ~(v5960)) == 1) ? 0x1 : 0x0) & ((v6090 == 1) ? 0x1 : 0x0)) | (((~(v6060) & ~(v6064)) == 1) ? 0x1 : 0x0)))
  t200 = concat(0x0, ((((((~(v5956) & ~(v5960)) == 1) ? 0x1 : 0x0) & ((v6090 == 1) ? 0x1 : 0x0)) | (((~(v6060) & ~(v6064)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6044) & 0x6)))
  t201 = concat(extract<63:8>(v6037), (extract<7:0>(v6037) + zext<?>(v6117)))
  t202 = concat(extract<63:8>(v6037), ((extract<7:0>(v6037) + zext<?>(v6117)) - ((((((~(v5956) & ~(v5960)) == 1) ? 0x1 : 0x0) & ((v6090 == 1) ? 0x1 : 0x0)) | (((~(v6060) & ~(v6064)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6044) & 0x6))))
  t203 = (v6167 & v6010)
  t204 = concat(extract<63:8>(v6037), (((extract<7:0>(v6037) + zext<?>(v6117)) - ((((((~(v5956) & ~(v5960)) == 1) ? 0x1 : 0x0) & ((v6090 == 1) ? 0x1 : 0x0)) | (((~(v6060) & ~(v6064)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6044) & 0x6))) + 0x3))
  t205 = zext<?>(v6185)
  t206 = (v6186 << 0x3c)
  t207 = (v6169 | v6188)
  t208 = (v6195 - v5651)
  t209 = (v6212 * v5822)
  t210 = (v6210 + v6230)
  t211 = (v6222 - v6230)
  t212 = (v6296 - v6298)
  t213 = (v6314 * v5822)
  t214 = (v6330 + v6332)
  t215 = (v6322 - v6332)
  t216 = (v6288 + v6298)
  t217 = (v6375 - v6383)
  t218 = (v6385 * v5822)
  t219 = (v6397 - v6383)
  t220 = (v6383 + v6393)
  t221 = (v6399 - v6393)
  t222 = (v6486 * v6469)
  t223 = (v6499 + v6493)
  t224 = (v6581 * v6589)
  t225 = (v6597 - v6591)
  t226 = (v6615 + v6613)
  t227 = (v6591 + v6571)
  t228 = (v6633 + v6625)
  t229 = (v6666 + v4714)
  t230 = (v6687 - v6685)
  t231 = (v6668 + v6689)
  t232 = (v6678 + v6689)
  t233 = (v6697 * v6589)
  t234 = (v6535 + v6713)
  t235 = (v6705 - v6719)
  t236 = (v6735 + v6727)
  t237 = (v6755 + v6747)
  t238 = (v6757 + v6713)
  t239 = (v6905 * v6589)
  t240 = (v6895 - v6913)
  t241 = (v6927 + v6925)
  t242 = (v6957 + v6913)
  t243 = (v6981 + v6973)
  t244 = (v6983 + v6123)
  t245 = (v7177 * v7175)
  t246 = (v7183 >> 0x20)
  t247 = (v7192 >> 0x3c)
  t248 = (v7185 >> (zext<64>(extract<7:0>(v7194)) & 0x3f))
  t249 = (v7201 ^ v7179)
  t250 = (v7210 * v7175)
  t251 = (v7217 ^ v7173)
  t252 = (v7228 * v7221)
  t253 = -(v7230)
  t254 = (v7246 * v7221)
  t255 = -(v7248)
  t256 = (v7264 * v7221)
  t257 = -(v7266)
  t258 = (v7282 * v7221)
  t259 = (v7288 ^ v7173)
  t260 = (v7290 ^ v7284)
  t261 = (v7304 * v7221)
  t262 = (v7310 - v7306)
  t263 = extract<63:56>(v2059)
  t264 = extract<55:48>(v2059)
  t265 = extract<47:40>(v2059)
  t266 = extract<39:32>(v2059)
  t267 = extract<31:24>(v2059)
  t268 = extract<23:16>(v2059)
  t269 = extract<15:8>(v2059)
  t270 = extract<63:56>(v2050)
  t271 = extract<55:48>(v2050)
  t272 = extract<47:40>(v2050)
  t273 = extract<39:32>(v2050)
  t274 = extract<31:24>(v2050)
  t275 = extract<23:16>(v2050)
  t276 = extract<15:8>(v2050)
  t277 = extract<63:56>(v2056)
  t278 = extract<55:48>(v2056)
  t279 = extract<47:40>(v2056)
  t280 = extract<39:32>(v2056)
  t281 = extract<31:24>(v2056)
  t282 = extract<23:16>(v2056)
  t283 = extract<15:8>(v2056)
  t284 = extract<63:56>(v2048)
  t285 = extract<55:48>(v2048)
  t286 = extract<47:40>(v2048)
  t287 = extract<39:32>(v2048)
  t288 = extract<31:24>(v2048)
  t289 = extract<23:16>(v2048)
  t290 = extract<15:8>(v2048)
  t291 = extract<63:56>(v2049)
  t292 = extract<55:48>(v2049)
  t293 = extract<47:40>(v2049)
  t294 = extract<39:32>(v2049)
  t295 = extract<31:24>(v2049)
  t296 = extract<23:16>(v2049)
  t297 = extract<15:8>(v2049)
  t298 = extract<63:56>(v2055)
  t299 = extract<55:48>(v2055)
  t300 = extract<47:40>(v2055)
  t301 = extract<39:32>(v2055)
  t302 = extract<31:24>(v2055)
  t303 = extract<23:16>(v2055)
  t304 = extract<15:8>(v2055)
  t305 = extract<63:56>(v2054)
  t306 = extract<55:48>(v2054)
  t307 = extract<47:40>(v2054)
  t308 = extract<39:32>(v2054)
  t309 = extract<31:24>(v2054)
  t310 = extract<23:16>(v2054)
  t311 = extract<15:8>(v2054)
  t312 = extract<63:56>(v2051)
  t313 = extract<55:48>(v2051)
  t314 = extract<47:40>(v2051)
  t315 = extract<39:32>(v2051)
  t316 = extract<31:24>(v2051)
  t317 = extract<23:16>(v2051)
  t318 = extract<15:8>(v2051)
  t319 = extract<63:56>(v2247)
  t320 = extract<55:48>(v2247)
  t321 = extract<47:40>(v2247)
  t322 = extract<39:32>(v2247)
  t323 = extract<31:24>(v2247)
  t324 = extract<23:16>(v2247)
  t325 = extract<15:8>(v2247)
  t326 = extract<63:56>(v2058)
  t327 = extract<55:48>(v2058)
  t328 = extract<47:40>(v2058)
  t329 = extract<39:32>(v2058)
  t330 = extract<31:24>(v2058)
  t331 = extract<23:16>(v2058)
  t332 = extract<15:8>(v2058)
  t333 = extract<63:56>(v2053)
  t334 = extract<55:48>(v2053)
  t335 = extract<47:40>(v2053)
  t336 = extract<39:32>(v2053)
  t337 = extract<31:24>(v2053)
  t338 = extract<23:16>(v2053)
  t339 = extract<15:8>(v2053)
  t340 = extract<63:56>(v2057)
  t341 = extract<55:48>(v2057)
  t342 = extract<47:40>(v2057)
  t343 = extract<39:32>(v2057)
  t344 = extract<31:24>(v2057)
  t345 = extract<23:16>(v2057)
  t346 = extract<15:8>(v2057)
  t347 = extract<63:56>(v2805)
  t348 = extract<55:48>(v2805)
  t349 = extract<47:40>(v2805)
  t350 = extract<39:32>(v2805)
  t351 = extract<31:24>(v2805)
  t352 = extract<23:16>(v2805)
  t353 = extract<15:8>(v2805)
  t354 = extract<63:56>(v2833)
  t355 = extract<55:48>(v2833)
  t356 = extract<47:40>(v2833)
  t357 = extract<39:32>(v2833)
  t358 = extract<31:24>(v2833)
  t359 = extract<23:16>(v2833)
  t360 = extract<15:8>(v2833)
  t361 = extract<63:56>(v2846)
  t362 = extract<55:48>(v2846)
  t363 = extract<47:40>(v2846)
  t364 = extract<39:32>(v2846)
  t365 = extract<31:24>(v2846)
  t366 = extract<23:16>(v2846)
  t367 = extract<15:8>(v2846)
  t368 = extract<63:56>(v2906)
  t369 = extract<55:48>(v2906)
  t370 = extract<47:40>(v2906)
  t371 = extract<39:32>(v2906)
  t372 = extract<31:24>(v2906)
  t373 = extract<23:16>(v2906)
  t374 = extract<15:8>(v2906)
  t375 = extract<63:56>(v2962)
  t376 = extract<55:48>(v2962)
  t377 = extract<47:40>(v2962)
  t378 = extract<39:32>(v2962)
  t379 = extract<31:24>(v2962)
  t380 = extract<23:16>(v2962)
  t381 = extract<15:8>(v2962)
  t382 = (v3654 - v3661)
  t383 = (extract<31:0>(v3673) & extract<31:0>(v3594))
  t384 = extract<63:56>(v3687)
  t385 = extract<55:48>(v3687)
  t386 = extract<47:40>(v3687)
  t387 = extract<39:32>(v3687)
  t388 = extract<31:24>(v3687)
  t389 = extract<23:16>(v3687)
  t390 = extract<15:8>(v3687)
  t391 = extract<63:56>(v3975)
  t392 = extract<55:48>(v3975)
  t393 = extract<47:40>(v3975)
  t394 = extract<39:32>(v3975)
  t395 = extract<31:24>(v3975)
  t396 = extract<23:16>(v3975)
  t397 = extract<15:8>(v3975)
  t398 = extract<63:56>(v4014)
  t399 = extract<55:48>(v4014)
  t400 = extract<47:40>(v4014)
  t401 = extract<39:32>(v4014)
  t402 = extract<31:24>(v4014)
  t403 = extract<23:16>(v4014)
  t404 = extract<15:8>(v4014)
  t405 = (extract<31:0>(v4640) & 0x1)
  t406 = extract<63:56>(v4643)
  t407 = extract<55:48>(v4643)
  t408 = extract<47:40>(v4643)
  t409 = extract<39:32>(v4643)
  t410 = extract<31:24>(v4642)
  t411 = extract<23:16>(v4642)
  t412 = extract<15:8>(v4642)
  t413 = extract<63:56>(v4714)
  t414 = extract<55:48>(v4714)
  t415 = extract<47:40>(v4714)
  t416 = extract<39:32>(v4714)
  t417 = extract<31:24>(v4714)
  t418 = extract<23:16>(v4714)
  t419 = extract<15:8>(v4714)
  t420 = extract<63:56>(v4756)
  t421 = extract<55:48>(v4756)
  t422 = extract<47:40>(v4756)
  t423 = extract<39:32>(v4756)
  t424 = extract<31:24>(v4756)
  t425 = extract<23:16>(v4756)
  t426 = extract<15:8>(v4756)
  t427 = extract<63:56>(v5298)
  t428 = extract<55:48>(v5298)
  t429 = extract<47:40>(v5298)
  t430 = extract<39:32>(v5298)
  t431 = extract<31:24>(v5298)
  t432 = extract<23:16>(v5298)
  t433 = extract<15:8>(v5298)
  t434 = extract<31:0>(v4349)
  t435 = (v5319 & 0xfffffff)
  t436 = (v5330 & 0x4941e38)
  t437 = (v5333 + v5333)
  t438 = extract<31:0>((0xc941e38 + v4349))
  t439 = (v5350 & 0xfffffff)
  t440 = -(v5341)
  t441 = extract<31:0>((v5362 + v4349))
  t442 = (v5370 + 0xc941e38)
  t443 = (v5373 & 0xfffffff)
  t444 = extract<31:0>(v5392)
  t445 = (v5399 & 0xfffffff)
  t446 = (extract<31:0>(v5414) & 0xc1ec089)
  t447 = (v5382 - v5353)
  t448 = (v5353 - v5322)
  t449 = ((extract<31:0>(v5392) + 0xe0f6044) + zext<?>(v5448))
  t450 = (v5454 - v5421)
  t451 = (v5465 - extract<31:0>(v5444))
  t452 = (v5474 & 0xfffffff)
  t453 = (v5454 & 0xfffffff)
  t454 = (v5499 - v5507)
  t455 = (v5421 + extract<31:0>(v5444))
  t456 = -(v5550)
  t457 = (v5559 & 0xfffffff)
  t458 = (v5507 - v5402)
  t459 = (((extract<7:0>(v5517) + zext<?>(v5601)) - ((((((~(v5438) & ~(v5442)) == 1) ? 0x1 : 0x0) & ((v5573 == 1) ? 0x1 : 0x0)) | (((~(v5542) & ~(v5546)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5526) & 0x7d))) + 0x3e)
  t460 = zext<?>(v5640)
  t461 = extract<63:56>(v5771)
  t462 = extract<55:48>(v5771)
  t463 = extract<47:40>(v5771)
  t464 = extract<39:32>(v5771)
  t465 = extract<31:24>(v5771)
  t466 = extract<23:16>(v5771)
  t467 = extract<15:8>(v5771)
  t468 = extract<63:56>(v5799)
  t469 = extract<55:48>(v5799)
  t470 = extract<47:40>(v5799)
  t471 = extract<39:32>(v5799)
  t472 = extract<31:24>(v5799)
  t473 = extract<23:16>(v5799)
  t474 = extract<15:8>(v5799)
  t475 = extract<31:0>(v5412)
  t476 = (v5829 & 0x3fffffff)
  t477 = (v5844 & 0x1222805b)
  t478 = (v5847 + v5847)
  t479 = (0x1222805b + extract<31:0>(v5412))
  t480 = (v5864 & 0x3fffffff)
  t481 = -(v5855)
  t482 = extract<31:0>((v5412 + v5882))
  t483 = (v5890 + 0x1222805b)
  t484 = (v5893 & 0x3fffffff)
  t485 = extract<31:0>(v5912)
  t486 = (v5919 & 0x3fffffff)
  t487 = (extract<31:0>(v5932) & 0x22abc500)
  t488 = (v5902 - v5873)
  t489 = (v5873 - v5834)
  t490 = ((extract<31:0>(v5912) + 0x1155e280) + zext<?>(v5966))
  t491 = (v5972 - v5939)
  t492 = (v5983 - extract<31:0>(v5962))
  t493 = (v5992 & 0x3fffffff)
  t494 = (v5972 & 0x3fffffff)
  t495 = (v6019 - v6027)
  t496 = (v5939 | extract<31:0>(v5962))
  t497 = -(v6068)
  t498 = (v6076 & 0x3fffffff)
  t499 = (v6027 - v5922)
  t500 = extract<63:56>(v6123)
  t501 = extract<55:48>(v6123)
  t502 = extract<47:40>(v6123)
  t503 = extract<39:32>(v6123)
  t504 = extract<31:24>(v6123)
  t505 = extract<23:16>(v6123)
  t506 = extract<15:8>(v6123)
  t507 = extract<63:56>(v6146)
  t508 = extract<55:48>(v6146)
  t509 = extract<47:40>(v6146)
  t510 = extract<39:32>(v6146)
  t511 = extract<31:24>(v6146)
  t512 = extract<23:16>(v6146)
  t513 = extract<15:8>(v6146)
  t514 = (((extract<7:0>(v6037) + zext<?>(v6117)) - ((((((~(v5956) & ~(v5960)) == 1) ? 0x1 : 0x0) & ((v6090 == 1) ? 0x1 : 0x0)) | (((~(v6060) & ~(v6064)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6044) & 0x6))) + 0x3)
  t515 = zext<?>(v6184)
  t516 = extract<63:56>(v6256)
  t517 = extract<55:48>(v6256)
  t518 = extract<47:40>(v6256)
  t519 = extract<39:32>(v6256)
  t520 = extract<31:24>(v6256)
  t521 = extract<23:16>(v6256)
  t522 = extract<15:8>(v6256)
  t523 = extract<63:56>(v6356)
  t524 = extract<55:48>(v6356)
  t525 = extract<47:40>(v6356)
  t526 = extract<39:32>(v6356)
  t527 = extract<31:24>(v6356)
  t528 = extract<23:16>(v6356)
  t529 = extract<15:8>(v6356)
  t530 = extract<63:56>(v6427)
  t531 = extract<55:48>(v6427)
  t532 = extract<47:40>(v6427)
  t533 = extract<39:32>(v6427)
  t534 = extract<31:24>(v6427)
  t535 = extract<23:16>(v6427)
  t536 = extract<15:8>(v6427)
  t537 = extract<63:56>(v6507)
  t538 = extract<55:48>(v6507)
  t539 = extract<47:40>(v6507)
  t540 = extract<39:32>(v6507)
  t541 = extract<31:24>(v6507)
  t542 = extract<23:16>(v6507)
  t543 = extract<15:8>(v6507)
  t544 = extract<63:56>(v6647)
  t545 = extract<55:48>(v6647)
  t546 = extract<47:40>(v6647)
  t547 = extract<39:32>(v6647)
  t548 = extract<31:24>(v6647)
  t549 = extract<23:16>(v6647)
  t550 = extract<15:8>(v6647)
  t551 = extract<63:56>(v6777)
  t552 = extract<55:48>(v6777)
  t553 = extract<47:40>(v6777)
  t554 = extract<39:32>(v6777)
  t555 = extract<31:24>(v6777)
  t556 = extract<23:16>(v6777)
  t557 = extract<15:8>(v6777)
  t558 = extract<63:56>(v7049)
  t559 = extract<55:48>(v7049)
  t560 = extract<47:40>(v7049)
  t561 = extract<39:32>(v7049)
  t562 = extract<31:24>(v7049)
  t563 = extract<23:16>(v7049)
  t564 = extract<15:8>(v7049)
  t565 = extract<63:56>(v7053)
  t566 = extract<55:48>(v7053)
  t567 = extract<47:40>(v7053)
  t568 = extract<39:32>(v7053)
  t569 = extract<31:24>(v7053)
  t570 = extract<23:16>(v7053)
  t571 = extract<15:8>(v7053)
  t572 = extract<63:56>(v7069)
  t573 = extract<55:48>(v7069)
  t574 = extract<47:40>(v7069)
  t575 = extract<39:32>(v7069)
  t576 = extract<31:24>(v7069)
  t577 = extract<23:16>(v7069)
  t578 = extract<15:8>(v7069)
  t579 = extract<63:56>(v7027)
  t580 = extract<55:48>(v7027)
  t581 = extract<47:40>(v7027)
  t582 = extract<39:32>(v7027)
  t583 = extract<31:24>(v7027)
  t584 = extract<23:16>(v7027)
  t585 = extract<15:8>(v7027)
  t586 = extract<63:56>(v7061)
  t587 = extract<55:48>(v7061)
  t588 = extract<47:40>(v7061)
  t589 = extract<39:32>(v7061)
  t590 = extract<31:24>(v7061)
  t591 = extract<23:16>(v7061)
  t592 = extract<15:8>(v7061)
  t593 = extract<7:0>(v7306)
  t594 = (0x2 * extract<7:0>(v7306))
  t595 = (0x3 * extract<7:0>(v7306))
  t596 = (0x4 * extract<7:0>(v7306))
  t597 = (0x5 * extract<7:0>(v7306))
  t598 = (0x6 * extract<7:0>(v7306))
  t599 = (0x7 * extract<7:0>(v7306))
  t600 = (0x8 * extract<7:0>(v7306))
  t601 = (0x9 * extract<7:0>(v7306))
  t602 = (0xa * extract<7:0>(v7306))
  t603 = (0xb * extract<7:0>(v7306))
  t604 = (0xc * extract<7:0>(v7306))
  t605 = (0xd * extract<7:0>(v7306))
  t606 = (0xe * extract<7:0>(v7306))
  t607 = (0xf * extract<7:0>(v7306))
  t608 = (0x10 * extract<7:0>(v7306))
  t609 = (0x11 * extract<7:0>(v7306))
  t610 = (0x12 * extract<7:0>(v7306))
  t611 = (0x13 * extract<7:0>(v7306))
  t612 = (0x14 * extract<7:0>(v7306))
  t613 = (0x15 * extract<7:0>(v7306))
  t614 = (0x16 * extract<7:0>(v7306))
  t615 = (0x17 * extract<7:0>(v7306))
  t616 = (0x18 * extract<7:0>(v7306))
  t617 = (0x19 * extract<7:0>(v7306))
  t618 = (0x1a * extract<7:0>(v7306))
  t619 = (0x1b * extract<7:0>(v7306))
  t620 = (0x1c * extract<7:0>(v7306))
  t621 = (0x1d * extract<7:0>(v7306))
  t622 = (0x1e * extract<7:0>(v7306))
  t623 = (0x1f * extract<7:0>(v7306))
  t624 = (0x20 * extract<7:0>(v7306))
  t625 = (0x21 * extract<7:0>(v7306))
  t626 = (0x22 * extract<7:0>(v7306))
  t627 = (0x23 * extract<7:0>(v7306))
  t628 = (0x24 * extract<7:0>(v7306))
  t629 = (0x25 * extract<7:0>(v7306))
  t630 = (0x26 * extract<7:0>(v7306))
  t631 = (0x27 * extract<7:0>(v7306))
  t632 = (0x28 * extract<7:0>(v7306))
  t633 = (0x29 * extract<7:0>(v7306))
  t634 = (0x2a * extract<7:0>(v7306))
  t635 = (0x2b * extract<7:0>(v7306))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181295cd1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180790695: mov rbp, rsp
    rbp = v2770;

    // 0x18079069f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1807906a7: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1807906b3: mov r9, qword ptr [r12 + 0x38]
    r9 = v2050;

    // 0x1807906b8: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1807906c4: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1807906cd: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1807906d5: mov rdx, r12
    rdx = v2673;

    // 0x1807906e6: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180790700: mov rdi, rcx
    rdi = v2891;

    // 0x180790707: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180790727: sub rcx, r8
    rcx = t1;

    // 0x18079072a: add rcx, rax
    rcx = t2;

    // 0x180790737: add r12, rcx
    r12 = t3;

    // 0x18079073a: mov rcx, qword ptr [rdx + 0xc0]
    rcx = v2398;

    // 0x180790745: mov rax, qword ptr [rdx + 0xf0]
    rax = v2247;

    // 0x180790753: mov rax, qword ptr [rdx + 0x170]
    rax = v2411;

    // 0x18079083a: mov r15, r9
    r15 = v2818;

    // 0x18079083d: xor r15, r8
    r15 = t4;

    // 0x180790840: imul r15, r8
    r15 = t5;

    // 0x180790844: mov rcx, r15
    rcx = v3262;

    // 0x180790847: shr rcx, 0x3c
    rcx = t6;

    // 0x18079084b: mov r14, r15
    r14 = v3262;

    // 0x18079084e: shr r14, 0x20
    r14 = t7;

    // 0x180790852: shr r14, cl
    r14 = t8;

    // 0x180790866: xor r14, r15
    r14 = t9;

    // 0x180790869: imul r14, r8
    r14 = t10;

    // 0x180790877: mov r15, r9
    r15 = v2818;

    // 0x18079087a: xor r15, rdi
    r15 = t11;

    // 0x18079087d: imul r15, rdi
    r15 = t12;

    // 0x180790881: mov rcx, r15
    rcx = v3334;

    // 0x180790884: shr rcx, 0x3c
    rcx = t13;

    // 0x180790888: mov r8, r15
    r8 = v3334;

    // 0x18079088b: shr r8, 0x20
    r8 = t14;

    // 0x18079088f: shr r8, cl
    r8 = t15;

    // 0x180790892: xor r8, r15
    r8 = t16;

    // 0x180790895: imul r8, rdi
    r8 = t17;

    // 0x180790899: xor r14, r8
    r14 = t18;

    // 0x1807908a6: add rdi, r14
    rdi = t19;

    // 0x1807908b3: mov r13, r9
    r13 = v2818;

    // 0x1807908b6: xor r13, r15
    r13 = t20;

    // 0x1807908b9: imul r13, r15
    r13 = t21;

    // 0x1807908bd: mov rcx, r13
    rcx = v3402;

    // 0x1807908c0: shr rcx, 0x3c
    rcx = t22;

    // 0x1807908c4: mov r14, r13
    r14 = v3402;

    // 0x1807908c7: shr r14, 0x20
    r14 = t23;

    // 0x1807908cb: shr r14, cl
    r14 = t24;

    // 0x1807908ce: xor r14, r13
    r14 = t25;

    // 0x1807908d1: imul r14, r15
    r14 = t26;

    // 0x1807908d5: xor r14, r8
    r14 = t27;

    // 0x1807908e2: mov rdx, r9
    rdx = v2818;

    // 0x1807908e5: xor rdx, r15
    rdx = t28;

    // 0x1807908e8: imul rdx, r15
    rdx = t29;

    // 0x1807908ec: mov rcx, rdx
    rcx = v3460;

    // 0x1807908ef: shr rcx, 0x3c
    rcx = t30;

    // 0x1807908f3: mov r13, rdx
    r13 = v3460;

    // 0x1807908f6: shr r13, 0x20
    r13 = t31;

    // 0x1807908fa: shr r13, cl
    r13 = t32;

    // 0x180790907: xor rcx, r14
    rcx = t33;

    // 0x18079090a: xor r13, rdx
    r13 = t34;

    // 0x18079090d: imul r13, r15
    r13 = t35;

    // 0x180790911: xor r13, r8
    r13 = t36;

    // 0x18079091e: xor rdx, r13
    rdx = t37;

    // 0x180790921: mov rax, qword ptr [rbp - 0x28]
    rax = v2891;

    // 0x180790925: mov r13, qword ptr [rbp - 0x10]
    r13 = v3131;

    // 0x18079093d: mov rsi, qword ptr [rbp - 8]
    rsi = v3293;

    // 0x18079094c: or rdx, rcx
    rdx = t38;

    // 0x18079094f: sete r14b
    r14 = t39;

    // 0x18079095d: xor r9, rdx
    r9 = t40;

    // 0x180790960: imul r9, rdx
    r9 = t41;

    // 0x180790964: mov rcx, r9
    rcx = v3605;

    // 0x180790967: shr rcx, 0x3c
    rcx = t42;

    // 0x18079096b: mov r15, r9
    r15 = v3605;

    // 0x18079096e: shr r15, 0x20
    r15 = t43;

    // 0x180790972: shr r15, cl
    r15 = t44;

    // 0x18079097d: xor r15, r9
    r15 = t45;

    // 0x180790980: imul r15, rdx
    r15 = t46;

    // 0x180790984: xor r15, r8
    r15 = t47;

    // 0x180790999: sete cl
    rcx = t48;

    // 0x18079099c: and ecx, r14d
    rcx = t49;

    // 0x18079099f: imul rcx, rdi
    rcx = t50;

    // 0x1807909a3: mov r15, rcx
    r15 = v3683;

    // 0x1807909b0: mov rbx, r10
    rbx = v2872;

    // 0x1807909d6: mov rax, qword ptr [rbp - 0x60]
    rax = v2975;

    // 0x1807909da: mov r8, rax
    r8 = v3726;

    // 0x1807909dd: xor r8, r10
    r8 = v3724;

    // 0x1807909e4: mov rcx, r8
    rcx = v3737;

    // 0x1807909eb: mov rdi, r8
    rdi = v3737;

    // 0x180790a02: mov r11, rax
    r11 = v3726;

    // 0x180790a05: xor r11, r9
    r11 = v3773;

    // 0x180790a0c: mov rcx, r11
    rcx = v3784;

    // 0x180790a13: mov r8, r11
    r8 = v3784;

    // 0x180790a35: mov r10, rax
    r10 = v3726;

    // 0x180790a38: xor r10, r9
    r10 = v3835;

    // 0x180790a3f: mov rcx, r10
    rcx = v3846;

    // 0x180790a46: mov r11, r10
    r11 = v3846;

    // 0x180790a95: mov r9, r15
    r9 = v3687;

    // 0x180790a98: neg r9
    r9 = t51;

    // 0x180790a9b: mov r14, r9
    r14 = v3975;

    // 0x180790aaf: sub r12, r15
    r12 = t52;

    // 0x180790ab2: add r12, 0x46f50
    r12 = t53;

    // 0x180790ab9: imul r12, r10
    r12 = v4006;

    // 0x180790ad2: mov r10, rax
    r10 = v3726;

    // 0x180790ad5: xor r10, r9
    r10 = v4038;

    // 0x180790adc: mov rcx, r10
    rcx = v4049;

    // 0x180790ae3: mov r11, r10
    r11 = v4049;

    // 0x180790b0d: mov rsi, rdi
    rsi = v4120;

    // 0x180790b1a: mov r9, rax
    r9 = v3726;

    // 0x180790b1d: xor r9, rdi
    r9 = v4124;

    // 0x180790b24: mov rcx, r9
    rcx = v4135;

    // 0x180790b2b: mov rax, r9
    rax = v4135;

    // 0x180790b4f: mov r10, r14
    r10 = v3983;

    // 0x180790b52: sub r10, r12
    r10 = t54;

    // 0x180790b62: add rcx, r10
    rcx = t55;

    // 0x180790b69: mov r8, rcx
    r8 = v4241;

    // 0x180790b8f: mov rax, qword ptr [rbp - 0xa0]
    rax = v2805;

    // 0x180790b96: mov r11, rax
    r11 = v4279;

    // 0x180790b99: xor r11, r9
    r11 = t56;

    // 0x180790b9c: imul r11, r9
    r11 = t57;

    // 0x180790ba0: mov rcx, r11
    rcx = v4290;

    // 0x180790ba3: shr rcx, 0x3c
    rcx = t58;

    // 0x180790ba7: mov rdi, r11
    rdi = v4290;

    // 0x180790baa: shr rdi, 0x20
    rdi = t59;

    // 0x180790bae: shr rdi, cl
    rdi = t60;

    // 0x180790bb5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3161;

    // 0x180790bbe: xor rdi, r11
    rdi = t61;

    // 0x180790bc1: imul rdi, r9
    rdi = t62;

    // 0x180790bcf: mov r9, rax
    r9 = v4279;

    // 0x180790bd2: mov r13, rax
    r13 = v4279;

    // 0x180790bd5: xor r9, rsi
    r9 = t63;

    // 0x180790bd8: imul r9, rsi
    r9 = t64;

    // 0x180790bdc: mov rcx, r9
    rcx = v4358;

    // 0x180790bdf: shr rcx, 0x3c
    rcx = t65;

    // 0x180790be3: mov rax, r9
    rax = v4358;

    // 0x180790be6: shr rax, 0x20
    rax = t66;

    // 0x180790bea: shr rax, cl
    rax = t67;

    // 0x180790bed: xor rax, r9
    rax = t68;

    // 0x180790bf0: imul rax, rsi
    rax = t69;

    // 0x180790bf4: xor rdi, rax
    rdi = t70;

    // 0x180790c01: xor rsi, rdi
    rsi = t71;

    // 0x180790c0e: mov r11, r13
    r11 = v4349;

    // 0x180790c11: xor r11, r9
    r11 = t72;

    // 0x180790c14: imul r11, r9
    r11 = t73;

    // 0x180790c18: mov rcx, r11
    rcx = v4425;

    // 0x180790c1b: shr rcx, 0x3c
    rcx = t74;

    // 0x180790c1f: mov rdi, r11
    rdi = v4425;

    // 0x180790c22: shr rdi, 0x20
    rdi = t75;

    // 0x180790c26: shr rdi, cl
    rdi = t76;

    // 0x180790c29: xor rdi, r11
    rdi = t77;

    // 0x180790c2c: imul rdi, r9
    rdi = t78;

    // 0x180790c30: xor rdi, rax
    rdi = t79;

    // 0x180790c3d: mov r11, r13
    r11 = v4349;

    // 0x180790c40: xor r11, r9
    r11 = t80;

    // 0x180790c43: imul r11, r9
    r11 = t81;

    // 0x180790c47: mov rcx, r11
    rcx = v4483;

    // 0x180790c4a: shr rcx, 0x3c
    rcx = t82;

    // 0x180790c4e: mov r14, r11
    r14 = v4483;

    // 0x180790c51: shr r14, 0x20
    r14 = t83;

    // 0x180790c55: shr r14, cl
    r14 = t84;

    // 0x180790c62: xor rcx, rdi
    rcx = t85;

    // 0x180790c65: or rcx, rsi
    rcx = t86;

    // 0x180790c68: xor r14, r11
    r14 = t87;

    // 0x180790c6b: imul r14, r9
    r14 = t88;

    // 0x180790c6f: xor r14, rax
    r14 = t89;

    // 0x180790c7c: xor rsi, r14
    rsi = t90;

    // 0x180790c7f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3924;

    // 0x180790c89: sub r10, r8
    r10 = v4215;

    // 0x180790c96: add r12, r10
    r12 = t91;

    // 0x180790c99: imul r12, rdi
    r12 = v4585;

    // 0x180790c9d: or rsi, rcx
    rsi = t92;

    // 0x180790ca0: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3533;

    // 0x180790ca4: mov rsi, qword ptr [rsi + r15]
    rsi = v4321;

    // 0x180790caf: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3548;

    // 0x180790cb3: mov rsi, qword ptr [rsi + r15]
    rsi = v4321;

    // 0x180790cbb: mov rsi, qword ptr [rbp - 8]
    rsi = v3565;

    // 0x180790cbf: mov rbx, qword ptr [rsi + r15]
    rbx = v4321;

    // 0x180790cc8: sete cl
    rcx = t93;

    // 0x180790ccb: and ecx, edx
    rcx = t94;

    // 0x180790ccd: mov r8, rcx
    r8 = v4643;

    // 0x180790cde: mov rsi, r13
    rsi = v4349;

    // 0x180790ce1: xor rsi, rdx
    rsi = t95;

    // 0x180790ce4: imul rsi, rdx
    rsi = t96;

    // 0x180790ce8: mov rcx, rsi
    rcx = v4674;

    // 0x180790ceb: shr rcx, 0x3c
    rcx = t97;

    // 0x180790cef: mov r9, rsi
    r9 = v4674;

    // 0x180790cf2: shr r9, 0x20
    r9 = t98;

    // 0x180790cf6: shr r9, cl
    r9 = t99;

    // 0x180790cf9: xor r9, rsi
    r9 = t100;

    // 0x180790cfc: imul r9, rdx
    r9 = t101;

    // 0x180790d00: xor r9, rax
    r9 = t102;

    // 0x180790d07: lea rax, [r10 + r9]
    rax = t103;

    // 0x180790d0b: sub rax, r12
    rax = t104;

    // 0x180790d18: add rdi, rax
    rdi = t105;

    // 0x180790d1b: imul rdi, r8
    rdi = t106;

    // 0x180790d1f: lea rcx, [r12 + rdi]
    rcx = t107;

    // 0x180790d27: mov rax, r10
    rax = v4575;

    // 0x180790d2a: sub rax, rcx
    rax = t108;

    // 0x180790d37: add r8, rax
    r8 = t109;

    // 0x180790d44: mov rdx, rbx
    rdx = v4636;

    // 0x180790d4e: mov rcx, rbx
    rcx = v4800;

    // 0x180790d55: mov r9, rbx
    r9 = v4800;

    // 0x180790d69: mov r15, rdx
    r15 = v4791;

    // 0x180790d73: mov rcx, r15
    rcx = v4840;

    // 0x180790d7a: mov rax, r15
    rax = v4840;

    // 0x180790dac: mov rbx, rdx
    rbx = v4791;

    // 0x180790db6: mov rcx, rbx
    rcx = v4918;

    // 0x180790dbd: mov r14, rbx
    r14 = v4918;

    // 0x180790dde: mov r9, qword ptr [rbp - 0x28]
    r9 = v2891;

    // 0x180790de5: mov r15, qword ptr [rbp - 0x50]
    r15 = v3691;

    // 0x180790e0a: mov r11, rdx
    r11 = v4791;

    // 0x180790e0d: mov rsi, rdx
    rsi = v4791;

    // 0x180790e1e: mov rcx, r11
    rcx = v5044;

    // 0x180790e25: mov r14, r11
    r14 = v5044;

    // 0x180790e53: mov rbx, rdx
    rbx = v5107;

    // 0x180790e67: mov rcx, rsi
    rcx = v5125;

    // 0x180790e6e: mov rdx, rsi
    rdx = v5125;

    // 0x180790e86: add r10, rdx
    r10 = t110;

    // 0x180790e89: sub r10, r12
    r10 = t111;

    // 0x180790e8c: sub r10, rdi
    r10 = t112;

    // 0x180790e8f: sub r10, r8
    r10 = v5199;

    // 0x180790e9c: add rax, r10
    rax = t113;

    // 0x180790e9f: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2792;

    // 0x180790ea3: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3687;

    // 0x180790ea7: add rcx, rdx
    rcx = t114;

    // 0x180790eaa: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4014;

    // 0x180790eae: add rdx, rcx
    rdx = t115;

    // 0x180790eb1: add rdx, qword ptr [rbp - 0x88]
    rdx = v5239;

    // 0x180790eb8: add rdx, qword ptr [rbp - 0x80]
    rdx = t116;

    // 0x180790ebc: add rdx, r8
    rdx = v5255;

    // 0x180790ec3: mov r11, rbx
    r11 = v5114;

    // 0x180790ed7: add rdx, rcx
    rdx = t117;

    // 0x180790eda: add rdx, rax
    rdx = v5290;

    // 0x180790ee6: mov ebx, r13d
    rbx = t118;

    // 0x180790ee9: and ebx, edx
    rbx = t119;

    // 0x180790eeb: mov eax, r13d
    rax = t120;

    // 0x180790eee: and eax, 0x4941e38
    rax = t121;

    // 0x180790ef3: add eax, eax
    rax = t122;

    // 0x180790ef5: lea r9d, [r13 + 0xc941e38]
    r9 = t123;

    // 0x180790efc: and r9d, edx
    r9 = t124;

    // 0x180790eff: neg eax
    rax = t125;

    // 0x180790f01: lea ecx, [rax + r13]
    rcx = t126;

    // 0x180790f05: add ecx, 0xc941e38
    rcx = t127;

    // 0x180790f0b: and ecx, edx
    rcx = t128;

    // 0x180790f0d: mov rax, r13
    rax = v4349;

    // 0x180790f10: shr rax, 0x1c
    rax = t129;

    // 0x180790f14: mov esi, eax
    rsi = t130;

    // 0x180790f16: and esi, edx
    rsi = t131;

    // 0x180790f18: mov r8, r13
    r8 = v4349;

    // 0x180790f1b: mov r10, r13
    r10 = v4349;

    // 0x180790f1e: shr r8, 0x1b
    r8 = t132;

    // 0x180790f22: and r8d, 0xc1ec089
    r8 = t133;

    // 0x180790f2e: seta dil
    rdi = t134;

    // 0x180790f35: adc eax, 0xe0f6044
    rax = t135;

    // 0x180790f3a: mov r9d, eax
    r9 = t135;

    // 0x180790f3d: sub r9d, r8d
    r9 = t136;

    // 0x180790f40: sub r9d, edi
    r9 = t137;

    // 0x180790f43: mov ebx, r9d
    rbx = t137;

    // 0x180790f46: shl r9, 0x1c
    r9 = t138;

    // 0x180790f4a: or rcx, r9
    rcx = t139;

    // 0x180790f4d: and ebx, edx
    rbx = t140;

    // 0x180790f4f: and eax, edx
    rax = t141;

    // 0x180790f51: mov rdx, r13
    rdx = v4349;

    // 0x180790f54: shr rdx, 0x38
    rdx = t142;

    // 0x180790f58: mov r9, r13
    r9 = v4349;

    // 0x180790f5b: shr r9, 0x37
    r9 = t143;

    // 0x180790f5f: and r9b, 0x7d
    r9 = t144;

    // 0x180790f65: seta bl
    rbx = t145;

    // 0x180790f68: add r8d, edi
    r8 = t146;

    // 0x180790f6b: neg r8d
    r8 = t147;

    // 0x180790f75: sete r8b
    r8 = t148;

    // 0x180790f79: and dil, r8b
    rdi = t149;

    // 0x180790f7c: or dil, bl
    rdi = t150;

    // 0x180790f7f: add dil, r9b
    rdi = t151;

    // 0x180790f84: adc dl, 0
    rdx = t152;

    // 0x180790f87: sub dl, dil
    rdx = t153;

    // 0x180790f94: and rsi, rcx
    rsi = t154;

    // 0x180790f97: add dl, 0x3e
    rdx = t155;

    // 0x180790f9a: movzx eax, dl
    rax = t156;

    // 0x180790f9d: shl rax, 0x38
    rax = t157;

    // 0x180790fa1: or rsi, rax
    rsi = t158;

    // 0x180790fb4: mov r8, r9
    r8 = v5671;

    // 0x180790fb7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4557;

    // 0x180790fbb: or r8, rdx
    r8 = v5680;

    // 0x180790fbe: mov r13, qword ptr [rbp - 0x20]
    r13 = v4643;

    // 0x180790fc2: or r8, r13
    r8 = t159;

    // 0x180790fc5: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4166;

    // 0x180790fc9: or r8, rcx
    r8 = v5691;

    // 0x180790fcc: mov rax, r10
    rax = v5412;

    // 0x180790fcf: sub rax, rsi
    rax = t160;

    // 0x180790fd2: imul rax, r8
    rax = t161;

    // 0x180790fd6: mov rdi, r11
    rdi = v5275;

    // 0x180790fd9: or rdi, qword ptr [rbp - 8]
    rdi = v4987;

    // 0x180790fe1: mov r11, qword ptr [rbp - 0x18]
    r11 = v4621;

    // 0x180790fe5: sub r11, rsi
    r11 = t162;

    // 0x180790fe8: sub r11, rax
    r11 = t163;

    // 0x180790feb: add rax, rsi
    rax = t164;

    // 0x180790ff2: add r11, rax
    r11 = v5759;

    // 0x180790ff9: or r9, rcx
    r9 = v5698;

    // 0x180790ffc: mov r12, qword ptr [rbp - 0x48]
    r12 = v2833;

    // 0x180791000: sub r12, rsi
    r12 = t165;

    // 0x18079100b: or r13, rdx
    r13 = t166;

    // 0x18079100e: mov r15d, r10d
    r15 = t167;

    // 0x180791016: and r15d, edx
    r15 = t168;

    // 0x18079101e: mov ecx, r10d
    rcx = t169;

    // 0x180791021: and ecx, eax
    rcx = t170;

    // 0x180791023: add ecx, ecx
    rcx = t171;

    // 0x180791025: add eax, r10d
    rax = t172;

    // 0x180791028: and eax, edx
    rax = t173;

    // 0x18079102a: neg ecx
    rcx = t174;

    // 0x18079102c: lea edi, [r10 + rcx]
    rdi = t175;

    // 0x180791030: add edi, 0x1222805b
    rdi = t176;

    // 0x180791036: and edi, edx
    rdi = t177;

    // 0x180791038: mov rbx, r10
    rbx = v5412;

    // 0x18079103b: shr rbx, 0x1e
    rbx = t178;

    // 0x18079103f: mov r11d, ebx
    r11 = t179;

    // 0x180791042: and r11d, edx
    r11 = t180;

    // 0x180791045: mov r14, r10
    r14 = v5412;

    // 0x180791048: shr r14, 0x1d
    r14 = t181;

    // 0x18079104c: and r14d, 0x22abc500
    r14 = t182;

    // 0x180791057: seta cl
    rcx = t183;

    // 0x18079105d: adc ebx, 0x1155e280
    rbx = t184;

    // 0x180791063: mov eax, ebx
    rax = t184;

    // 0x180791065: sub eax, r14d
    rax = t185;

    // 0x180791068: sub eax, ecx
    rax = t186;

    // 0x18079106a: mov edx, eax
    rdx = t186;

    // 0x18079106c: shl rax, 0x1e
    rax = t187;

    // 0x180791070: or rdi, rax
    rdi = t188;

    // 0x180791078: and edx, eax
    rdx = t189;

    // 0x18079107a: and ebx, eax
    rbx = t190;

    // 0x18079107c: mov r15, r10
    r15 = v5412;

    // 0x18079107f: shr r15, 0x3c
    r15 = t191;

    // 0x180791083: shr r10, 0x3b
    r10 = t192;

    // 0x180791087: and r10b, 6
    r10 = t193;

    // 0x18079108d: seta al
    rax = t194;

    // 0x180791090: or r14d, ecx
    r14 = t195;

    // 0x180791093: neg r14d
    r14 = t196;

    // 0x18079109d: sete dl
    rdx = t197;

    // 0x1807910a0: and cl, dl
    rcx = t198;

    // 0x1807910a2: or cl, al
    rcx = t199;

    // 0x1807910a4: or cl, r10b
    rcx = t200;

    // 0x1807910aa: mov r11, qword ptr [rbp - 0x40]
    r11 = v5298;

    // 0x1807910ae: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v2673;

    // 0x1807910b8: adc r15b, 0
    r15 = t201;

    // 0x1807910bc: mov rax, qword ptr [rbp - 0x18]
    rax = v5771;

    // 0x1807910c4: sub r15b, cl
    r15 = t202;

    // 0x1807910d1: and rax, rdi
    rax = t203;

    // 0x1807910d4: add r15b, 3
    r15 = t204;

    // 0x1807910d8: movzx ecx, r15b
    rcx = t205;

    // 0x1807910dc: shl rcx, 0x3c
    rcx = t206;

    // 0x1807910e0: or rax, rcx
    rax = t207;

    // 0x1807910e3: sub rax, rsi
    rax = t208;

    // 0x1807910e6: lea rcx, [r12 + rsi]
    rcx = v5651;

    // 0x1807910ea: sub rax, r12
    rax = v6202;

    // 0x1807910ed: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5799;

    // 0x1807910f1: sub rdx, r12
    rdx = v6220;

    // 0x1807910f4: imul rax, r13
    rax = t209;

    // 0x1807910f8: add rcx, rax
    rcx = t210;

    // 0x1807910fb: sub rdx, rax
    rdx = t211;

    // 0x1807910fe: mov r14, qword ptr [rbp - 0x38]
    r14 = v5723;

    // 0x180791106: add rdx, rcx
    rdx = v6234;

    // 0x180791117: mov r10, qword ptr [rbp - 0x50]
    r10 = v3691;

    // 0x18079112b: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2846;

    // 0x180791132: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2906;

    // 0x180791139: sub rsi, rdi
    rsi = t212;

    // 0x180791140: mov rcx, rax
    rcx = v6288;

    // 0x180791143: sub rcx, r9
    rcx = v6312;

    // 0x180791146: sub rsi, r9
    rsi = v6300;

    // 0x180791149: lea rdx, [r9 + rdi]
    rdx = v6298;

    // 0x18079114d: imul rcx, r13
    rcx = t213;

    // 0x180791151: add rdx, rcx
    rdx = t214;

    // 0x180791154: sub rsi, rcx
    rsi = t215;

    // 0x18079115b: add rsi, rdx
    rsi = v6336;

    // 0x180791165: add rax, rdi
    rax = t216;

    // 0x180791168: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2962;

    // 0x18079116f: sub rax, rcx
    rax = t217;

    // 0x180791172: imul rax, r13
    rax = t218;

    // 0x180791176: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4606;

    // 0x18079117d: sub rdx, rcx
    rdx = t219;

    // 0x180791180: add rcx, rax
    rcx = t220;

    // 0x180791183: sub rdx, rax
    rdx = t221;

    // 0x18079118a: add rdx, rcx
    rdx = v6407;

    // 0x18079119e: mov rdi, r10
    rdi = v6277;

    // 0x1807911a4: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2975;

    // 0x1807911b8: or r8, qword ptr [rbp - 8]
    r8 = v5700;

    // 0x1807911bc: mov r9, qword ptr [rbp - 0x90]
    r9 = v5114;

    // 0x1807911c3: or r8, r9
    r8 = v6477;

    // 0x1807911c6: imul r8, rcx
    r8 = t222;

    // 0x1807911d7: add rcx, r8
    rcx = t223;

    // 0x1807911ee: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2792;

    // 0x1807911f2: mov rcx, rsi
    rcx = v6535;

    // 0x18079120c: mov r15, qword ptr [rbp - 0x58]
    r15 = v4166;

    // 0x180791214: add rdx, rax
    rdx = v6528;

    // 0x180791224: mov r10, qword ptr [rbp - 0x20]
    r10 = v4643;

    // 0x180791228: imul rax, r10
    rax = t224;

    // 0x18079122c: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4791;

    // 0x180791236: sub rcx, rax
    rcx = t225;

    // 0x180791239: mov r8, rcx
    r8 = v6605;

    // 0x180791246: add rcx, r8
    rcx = t226;

    // 0x180791249: add rax, rdx
    rax = t227;

    // 0x180791256: add rdx, rax
    rdx = t228;

    // 0x18079125d: add rdx, rcx
    rdx = v6635;

    // 0x180791271: add rax, qword ptr [rbp - 0x30]
    rax = t229;

    // 0x180791282: mov r8, qword ptr [rbp - 0xe8]
    r8 = v2820;

    // 0x180791289: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3975;

    // 0x180791290: sub rdx, r8
    rdx = t230;

    // 0x180791293: add rax, rdx
    rax = t231;

    // 0x180791296: add rcx, rdx
    rcx = t232;

    // 0x180791299: imul rax, r10
    rax = t233;

    // 0x1807912a1: add rsi, rax
    rsi = t234;

    // 0x1807912a4: sub rcx, rsi
    rcx = t235;

    // 0x1807912b1: add rsi, rcx
    rsi = t236;

    // 0x1807912c1: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3687;

    // 0x1807912c5: add rdx, rcx
    rdx = t237;

    // 0x1807912c8: add rdx, rax
    rdx = t238;

    // 0x1807912cf: add rdx, rsi
    rdx = v6765;

    // 0x1807912eb: add rax, rcx
    rax = v6747;

    // 0x180791305: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3944;

    // 0x18079130c: imul rax, rdi
    rax = v6837;

    // 0x18079131a: imul rdi, rcx
    rdi = v6845;

    // 0x180791336: sub rdi, rcx
    rdi = v6847;

    // 0x180791346: imul rdx, qword ptr [rbp - 0x10]
    rdx = v6883;

    // 0x18079135b: imul rsi, r10
    rsi = t239;

    // 0x18079135f: sub rdi, rsi
    rdi = t240;

    // 0x180791362: mov r9, rdi
    r9 = v6917;

    // 0x18079136f: add rdi, r9
    rdi = t241;

    // 0x180791379: add rax, rcx
    rax = v6941;

    // 0x18079137f: add rax, rsi
    rax = t242;

    // 0x180791382: add rax, rdi
    rax = v6965;

    // 0x18079138f: add rcx, rax
    rcx = t243;

    // 0x180791392: add rcx, r11
    rcx = t244;

    // 0x180791395: mov r12, rbx
    r12 = v6125;

    // 0x18079139f: pop rbp
    rbp = v2057;

    // 0x1803a25bb: mov rsp, r12
    rsp = v6999;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6146;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6256;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6356;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6427;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6507;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1801987f6: mov rdi, rcx
    rdi = v7041;

    // 0x180198803: mov r8, rcx
    r8 = v7041;

    // 0x180198806: imul r8, rax
    r8 = t245;

    // 0x18019880a: mov r14, r8
    r14 = v7179;

    // 0x18019880d: shr r14, 0x20
    r14 = t246;

    // 0x180198811: mov rcx, r8
    rcx = v7179;

    // 0x180198814: shr rcx, 0x3c
    rcx = t247;

    // 0x180198818: shr r14, cl
    r14 = t248;

    // 0x18019881b: mov rsi, rdx
    rsi = v7043;

    // 0x18019881e: xor r14, r8
    r14 = t249;

    // 0x180198821: imul r14, rax
    r14 = t250;

    // 0x180198825: xor r14, rdi
    r14 = t251;

    // 0x180198832: imul rax, r14
    rax = t252;

    // 0x18019883d: neg rax
    rax = t253;

    // 0x180198840: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019884e: imul rax, r14
    rax = t254;

    // 0x180198859: neg rax
    rax = t255;

    // 0x18019885c: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019886a: imul rax, r14
    rax = t256;

    // 0x180198875: neg rax
    rax = t257;

    // 0x180198878: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180198886: imul rax, r14
    rax = t258;

    // 0x180198894: xor r8, rdi
    r8 = t259;

    // 0x180198897: xor r8, rax
    r8 = t260;

    // 0x1801988a4: imul rax, r14
    rax = t261;

    // 0x1801988af: sub r9, rax
    r9 = t262;

    // 0x1801988b2: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t263;
    *(uint8_t*)0x7fff001fee4e = t264;
    *(uint8_t*)0x7fff001fee4d = t265;
    *(uint8_t*)0x7fff001fee4c = t266;
    *(uint8_t*)0x7fff001fee4b = t267;
    *(uint8_t*)0x7fff001fee4a = t268;
    *(uint8_t*)0x7fff001fee49 = t269;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t270;
    *(uint8_t*)0x7fff001fee7e = t271;
    *(uint8_t*)0x7fff001fee7d = t272;
    *(uint8_t*)0x7fff001fee7c = t273;
    *(uint8_t*)0x7fff001fee7b = t274;
    *(uint8_t*)0x7fff001fee7a = t275;
    *(uint8_t*)0x7fff001fee79 = t276;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t277;
    *(uint8_t*)0x7fff001fee26 = t278;
    *(uint8_t*)0x7fff001fee25 = t279;
    *(uint8_t*)0x7fff001fee24 = t280;
    *(uint8_t*)0x7fff001fee23 = t281;
    *(uint8_t*)0x7fff001fee22 = t282;
    *(uint8_t*)0x7fff001fee21 = t283;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t284;
    *(uint8_t*)0x7fff001feebe = t285;
    *(uint8_t*)0x7fff001feebd = t286;
    *(uint8_t*)0x7fff001feebc = t287;
    *(uint8_t*)0x7fff001feebb = t288;
    *(uint8_t*)0x7fff001feeba = t289;
    *(uint8_t*)0x7fff001feeb9 = t290;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t291;
    *(uint8_t*)0x7fff001feec6 = t292;
    *(uint8_t*)0x7fff001feec5 = t293;
    *(uint8_t*)0x7fff001feec4 = t294;
    *(uint8_t*)0x7fff001feec3 = t295;
    *(uint8_t*)0x7fff001feec2 = t296;
    *(uint8_t*)0x7fff001feec1 = t297;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t298;
    *(uint8_t*)0x7fff001feee6 = t299;
    *(uint8_t*)0x7fff001feee5 = t300;
    *(uint8_t*)0x7fff001feee4 = t301;
    *(uint8_t*)0x7fff001feee3 = t302;
    *(uint8_t*)0x7fff001feee2 = t303;
    *(uint8_t*)0x7fff001feee1 = t304;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t305;
    *(uint8_t*)0x7fff001feefe = t306;
    *(uint8_t*)0x7fff001feefd = t307;
    *(uint8_t*)0x7fff001feefc = t308;
    *(uint8_t*)0x7fff001feefb = t309;
    *(uint8_t*)0x7fff001feefa = t310;
    *(uint8_t*)0x7fff001feef9 = t311;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t312;
    *(uint8_t*)0x7fff001fef0e = t313;
    *(uint8_t*)0x7fff001fef0d = t314;
    *(uint8_t*)0x7fff001fef0c = t315;
    *(uint8_t*)0x7fff001fef0b = t316;
    *(uint8_t*)0x7fff001fef0a = t317;
    *(uint8_t*)0x7fff001fef09 = t318;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t319;
    *(uint8_t*)0x7fff001fef36 = t320;
    *(uint8_t*)0x7fff001fef35 = t321;
    *(uint8_t*)0x7fff001fef34 = t322;
    *(uint8_t*)0x7fff001fef33 = t323;
    *(uint8_t*)0x7fff001fef32 = t324;
    *(uint8_t*)0x7fff001fef31 = t325;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t326;
    *(uint8_t*)0x7fff001fef66 = t327;
    *(uint8_t*)0x7fff001fef65 = t328;
    *(uint8_t*)0x7fff001fef64 = t329;
    *(uint8_t*)0x7fff001fef63 = t330;
    *(uint8_t*)0x7fff001fef62 = t331;
    *(uint8_t*)0x7fff001fef61 = t332;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t333;
    *(uint8_t*)0x7fff001fef7e = t334;
    *(uint8_t*)0x7fff001fef7d = t335;
    *(uint8_t*)0x7fff001fef7c = t336;
    *(uint8_t*)0x7fff001fef7b = t337;
    *(uint8_t*)0x7fff001fef7a = t338;
    *(uint8_t*)0x7fff001fef79 = t339;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t340;
    *(uint8_t*)0x7fff001fefbe = t341;
    *(uint8_t*)0x7fff001fefbd = t342;
    *(uint8_t*)0x7fff001fefbc = t343;
    *(uint8_t*)0x7fff001fefbb = t344;
    *(uint8_t*)0x7fff001fefba = t345;
    *(uint8_t*)0x7fff001fefb9 = t346;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180394f69: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181295ce2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181295cf3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180790694: push rbp
    *(uint8_t*)0x7fff001fee37 = t340;
    *(uint8_t*)0x7fff001fee36 = t341;
    *(uint8_t*)0x7fff001fee35 = t342;
    *(uint8_t*)0x7fff001fee34 = t343;
    *(uint8_t*)0x7fff001fee33 = t344;
    *(uint8_t*)0x7fff001fee32 = t345;
    *(uint8_t*)0x7fff001fee31 = t346;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1807906a3: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x81;
    *(uint8_t*)0x7fff001fedc6 = 0xba;
    *(uint8_t*)0x7fff001fedc5 = 0x9;
    *(uint8_t*)0x7fff001fedc4 = 0xcc;
    *(uint8_t*)0x7fff001fedc3 = 0xf;
    *(uint8_t*)0x7fff001fedc2 = 0xf6;
    *(uint8_t*)0x7fff001fedc1 = 0x22;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x1807906ac: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t347;
    *(uint8_t*)0x7fff001fed96 = t348;
    *(uint8_t*)0x7fff001fed95 = t349;
    *(uint8_t*)0x7fff001fed94 = t350;
    *(uint8_t*)0x7fff001fed93 = t351;
    *(uint8_t*)0x7fff001fed92 = t352;
    *(uint8_t*)0x7fff001fed91 = t353;
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x1807906bd: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x7f;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xb6;
    *(uint64_t*)0x7fff001fed48 = v2820;

    // 0x1807906c9: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t354;
    *(uint8_t*)0x7fff001fedee = t355;
    *(uint8_t*)0x7fff001feded = t356;
    *(uint8_t*)0x7fff001fedec = t357;
    *(uint8_t*)0x7fff001fedeb = t358;
    *(uint8_t*)0x7fff001fedea = t359;
    *(uint8_t*)0x7fff001fede9 = t360;
    *(uint64_t*)0x7fff001fede8 = v2833;

    // 0x1807906d8: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x1807906df: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t361;
    *(uint8_t*)0x7fff001fed56 = t362;
    *(uint8_t*)0x7fff001fed55 = t363;
    *(uint8_t*)0x7fff001fed54 = t364;
    *(uint8_t*)0x7fff001fed53 = t365;
    *(uint8_t*)0x7fff001fed52 = t366;
    *(uint8_t*)0x7fff001fed51 = t367;
    *(uint64_t*)0x7fff001fed50 = v2846;

    // 0x1807906fa: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf98c5369b5d41134;

    // 0x180790703: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2891;

    // 0x18079070f: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t368;
    *(uint8_t*)0x7fff001fed66 = t369;
    *(uint8_t*)0x7fff001fed65 = t370;
    *(uint8_t*)0x7fff001fed64 = t371;
    *(uint8_t*)0x7fff001fed63 = t372;
    *(uint8_t*)0x7fff001fed62 = t373;
    *(uint8_t*)0x7fff001fed61 = t374;
    *(uint64_t*)0x7fff001fed60 = v2906;

    // 0x18079074c: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t375;
    *(uint8_t*)0x7fff001fed5e = t376;
    *(uint8_t*)0x7fff001fed5d = t377;
    *(uint8_t*)0x7fff001fed5c = t378;
    *(uint8_t*)0x7fff001fed5b = t379;
    *(uint8_t*)0x7fff001fed5a = t380;
    *(uint8_t*)0x7fff001fed59 = t381;
    *(uint64_t*)0x7fff001fed58 = v2962;

    // 0x18079075a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2975;

    // 0x180790775: cmp bx, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x18079078d: cmp si, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807907c4: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3131;

    // 0x1807907e2: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3161;

    // 0x180790862: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3293;

    // 0x180790931: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v3533;

    // 0x180790939: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3548;

    // 0x180790945: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3565;

    // 0x180790979: mov dword ptr [r12 + rax], r11d
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x180790991: cmp r15, rcx
    *(bytes<0>*)<sym> = t382;

    // 0x18079099c: and ecx, r14d
    *(bytes<0>*)<sym> = t383;

    // 0x1807909b3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3cfe0c1abc67f1f9;

    // 0x1807909c6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3cfe0c1abc67f1fa;

    // 0x180790a76: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x87;
    *(uint8_t*)0x7fff001fede6 = 0x5f;
    *(uint8_t*)0x7fff001fede5 = 0xce;
    *(uint8_t*)0x7fff001fede4 = 0x3a;
    *(uint8_t*)0x7fff001fede3 = 0x6f;
    *(uint8_t*)0x7fff001fede2 = 0x35;
    *(uint8_t*)0x7fff001fede1 = 0x60;
    *(uint64_t*)0x7fff001fede0 = v3691;

    // 0x180790a80: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3924;

    // 0x180790a8a: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3944;

    // 0x180790a91: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t384;
    *(uint8_t*)0x7fff001fedce = t385;
    *(uint8_t*)0x7fff001fedcd = t386;
    *(uint8_t*)0x7fff001fedcc = t387;
    *(uint8_t*)0x7fff001fedcb = t388;
    *(uint8_t*)0x7fff001fedca = t389;
    *(uint8_t*)0x7fff001fedc9 = t390;
    *(uint64_t*)0x7fff001fedc8 = v3687;

    // 0x180790a9e: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t391;
    *(uint8_t*)0x7fff001fed7e = t392;
    *(uint8_t*)0x7fff001fed7d = t393;
    *(uint8_t*)0x7fff001fed7c = t394;
    *(uint8_t*)0x7fff001fed7b = t395;
    *(uint8_t*)0x7fff001fed7a = t396;
    *(uint8_t*)0x7fff001fed79 = t397;
    *(uint64_t*)0x7fff001fed78 = v3975;

    // 0x180790abd: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t398;
    *(uint8_t*)0x7fff001fedf6 = t399;
    *(uint8_t*)0x7fff001fedf5 = t400;
    *(uint8_t*)0x7fff001fedf4 = t401;
    *(uint8_t*)0x7fff001fedf3 = t402;
    *(uint8_t*)0x7fff001fedf2 = t403;
    *(uint8_t*)0x7fff001fedf1 = t404;
    *(uint64_t*)0x7fff001fedf0 = v4014;

    // 0x180790b06: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xaba37d8d5ea7c28a;

    // 0x180790b3a: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4166;

    // 0x180790b48: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xf1;
    *(uint8_t*)0x7fff001fed86 = 0x2b;
    *(uint8_t*)0x7fff001fed85 = 0xc6;
    *(uint8_t*)0x7fff001fed84 = 0x7b;
    *(uint8_t*)0x7fff001fed83 = 0x75;
    *(uint8_t*)0x7fff001fed82 = 0xc3;
    *(uint8_t*)0x7fff001fed81 = 0x1b;
    *(uint64_t*)0x7fff001fed80 = v4195;

    // 0x180790b6c: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4241;

    // 0x180790b7f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x56c6fbd2c669e7c;

    // 0x180790bb9: mov qword ptr [r13 + r15], rcx
    *(uint8_t*)0x7fff001fedbf = 0x1a;
    *(uint8_t*)0x7fff001fedbe = 0xa3;
    *(uint8_t*)0x7fff001fedbd = 0xec;
    *(uint8_t*)0x7fff001fedbc = 0x53;
    *(uint8_t*)0x7fff001fedbb = 0x73;
    *(uint8_t*)0x7fff001fedba = 0xf2;
    *(uint8_t*)0x7fff001fedb9 = 0x16;
    *(uint64_t*)0x7fff001fedb8 = v4321;

    // 0x180790c85: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4557;

    // 0x180790ca8: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x1a;
    *(uint8_t*)0x7fff001fed8e = 0xa3;
    *(uint8_t*)0x7fff001fed8d = 0xec;
    *(uint8_t*)0x7fff001fed8c = 0x53;
    *(uint8_t*)0x7fff001fed8b = 0x73;
    *(uint8_t*)0x7fff001fed8a = 0xf2;
    *(uint8_t*)0x7fff001fed89 = 0x16;
    *(uint64_t*)0x7fff001fed88 = v4606;

    // 0x180790cb7: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4621;

    // 0x180790ccb: and ecx, edx
    *(bytes<0>*)<sym> = t405;

    // 0x180790cd0: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t406;
    *(uint8_t*)0x7fff001fee16 = t407;
    *(uint8_t*)0x7fff001fee15 = t408;
    *(uint8_t*)0x7fff001fee14 = t409;
    *(uint8_t*)0x7fff001fee13 = t410;
    *(uint8_t*)0x7fff001fee12 = t411;
    *(uint8_t*)0x7fff001fee11 = t412;
    *(uint64_t*)0x7fff001fee10 = v4643;

    // 0x180790d03: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t413;
    *(uint8_t*)0x7fff001fee06 = t414;
    *(uint8_t*)0x7fff001fee05 = t415;
    *(uint8_t*)0x7fff001fee04 = t416;
    *(uint8_t*)0x7fff001fee03 = t417;
    *(uint8_t*)0x7fff001fee02 = t418;
    *(uint8_t*)0x7fff001fee01 = t419;
    *(uint64_t*)0x7fff001fee00 = v4714;

    // 0x180790d23: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t420;
    *(uint8_t*)0x7fff001fedb6 = t421;
    *(uint8_t*)0x7fff001fedb5 = t422;
    *(uint8_t*)0x7fff001fedb4 = t423;
    *(uint8_t*)0x7fff001fedb3 = t424;
    *(uint8_t*)0x7fff001fedb2 = t425;
    *(uint8_t*)0x7fff001fedb1 = t426;
    *(uint64_t*)0x7fff001fedb0 = v4756;

    // 0x180790def: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4987;

    // 0x180790e10: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x1a;
    *(uint8_t*)0x7fff001fed9e = 0xa3;
    *(uint8_t*)0x7fff001fed9d = 0xec;
    *(uint8_t*)0x7fff001fed9c = 0x53;
    *(uint8_t*)0x7fff001fed9b = 0x73;
    *(uint8_t*)0x7fff001fed9a = 0xf2;
    *(uint8_t*)0x7fff001fed99 = 0x16;
    *(uint64_t*)0x7fff001fed98 = v4791;

    // 0x180790e43: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x91f6d79e2e84b0e1;

    // 0x180790e82: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x41;
    *(uint8_t*)0x7fff001fee0e = 0xf6;
    *(uint8_t*)0x7fff001fee0d = 0xb2;
    *(uint8_t*)0x7fff001fee0c = 0xe;
    *(uint8_t*)0x7fff001fee0b = 0xea;
    *(uint8_t*)0x7fff001fee0a = 0x16;
    *(uint8_t*)0x7fff001fee09 = 0x78;
    *(uint64_t*)0x7fff001fee08 = v5165;

    // 0x180790ec6: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5114;

    // 0x180790edd: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t427;
    *(uint8_t*)0x7fff001fedf6 = t428;
    *(uint8_t*)0x7fff001fedf5 = t429;
    *(uint8_t*)0x7fff001fedf4 = t430;
    *(uint8_t*)0x7fff001fedf3 = t431;
    *(uint8_t*)0x7fff001fedf2 = t432;
    *(uint8_t*)0x7fff001fedf1 = t433;
    *(uint64_t*)0x7fff001fedf0 = v5298;

    // 0x180790ee6: mov ebx, r13d
    *(bytes<0>*)<sym> = t434;

    // 0x180790ee9: and ebx, edx
    *(bytes<0>*)<sym> = t435;

    // 0x180790eeb: mov eax, r13d
    *(bytes<0>*)<sym> = t434;

    // 0x180790eee: and eax, 0x4941e38
    *(bytes<0>*)<sym> = t436;

    // 0x180790ef3: add eax, eax
    *(bytes<0>*)<sym> = t437;

    // 0x180790ef5: lea r9d, [r13 + 0xc941e38]
    *(bytes<0>*)<sym> = t438;

    // 0x180790efc: and r9d, edx
    *(bytes<0>*)<sym> = t439;

    // 0x180790eff: neg eax
    *(bytes<0>*)<sym> = t440;

    // 0x180790f01: lea ecx, [rax + r13]
    *(bytes<0>*)<sym> = t441;

    // 0x180790f05: add ecx, 0xc941e38
    *(bytes<0>*)<sym> = t442;

    // 0x180790f0b: and ecx, edx
    *(bytes<0>*)<sym> = t443;

    // 0x180790f14: mov esi, eax
    *(bytes<0>*)<sym> = t444;

    // 0x180790f16: and esi, edx
    *(bytes<0>*)<sym> = t445;

    // 0x180790f22: and r8d, 0xc1ec089
    *(bytes<0>*)<sym> = t446;

    // 0x180790f2b: cmp ecx, r9d
    *(bytes<0>*)<sym> = t447;

    // 0x180790f32: cmp r9d, ebx
    *(bytes<0>*)<sym> = t448;

    // 0x180790f35: adc eax, 0xe0f6044
    *(bytes<0>*)<sym> = t449;

    // 0x180790f3d: sub r9d, r8d
    *(bytes<0>*)<sym> = t450;

    // 0x180790f40: sub r9d, edi
    *(bytes<0>*)<sym> = t451;

    // 0x180790f4d: and ebx, edx
    *(bytes<0>*)<sym> = t452;

    // 0x180790f4f: and eax, edx
    *(bytes<0>*)<sym> = t453;

    // 0x180790f63: cmp ebx, eax
    *(bytes<0>*)<sym> = t454;

    // 0x180790f68: add r8d, edi
    *(bytes<0>*)<sym> = t455;

    // 0x180790f6b: neg r8d
    *(bytes<0>*)<sym> = t456;

    // 0x180790f6e: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = t457;

    // 0x180790f82: cmp eax, esi
    *(bytes<0>*)<sym> = t458;

    // 0x180790f9a: movzx eax, dl
    *(bytes<0>*)<sym> = t459;
    *(bytes<0>*)<sym> = t460;

    // 0x180790fdd: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5723;

    // 0x180790ff5: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t461;
    *(uint8_t*)0x7fff001fee1e = t462;
    *(uint8_t*)0x7fff001fee1d = t463;
    *(uint8_t*)0x7fff001fee1c = t464;
    *(uint8_t*)0x7fff001fee1b = t465;
    *(uint8_t*)0x7fff001fee1a = t466;
    *(uint8_t*)0x7fff001fee19 = t467;
    *(uint64_t*)0x7fff001fee18 = v5771;

    // 0x180791003: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t468;
    *(uint8_t*)0x7fff001fedee = t469;
    *(uint8_t*)0x7fff001feded = t470;
    *(uint8_t*)0x7fff001fedec = t471;
    *(uint8_t*)0x7fff001fedeb = t472;
    *(uint8_t*)0x7fff001fedea = t473;
    *(uint8_t*)0x7fff001fede9 = t474;
    *(uint64_t*)0x7fff001fede8 = v5799;

    // 0x18079100e: mov r15d, r10d
    *(bytes<0>*)<sym> = t475;

    // 0x180791016: and r15d, edx
    *(bytes<0>*)<sym> = t476;

    // 0x18079101e: mov ecx, r10d
    *(bytes<0>*)<sym> = t475;

    // 0x180791021: and ecx, eax
    *(bytes<0>*)<sym> = t477;

    // 0x180791023: add ecx, ecx
    *(bytes<0>*)<sym> = t478;

    // 0x180791025: add eax, r10d
    *(bytes<0>*)<sym> = t479;

    // 0x180791028: and eax, edx
    *(bytes<0>*)<sym> = t480;

    // 0x18079102a: neg ecx
    *(bytes<0>*)<sym> = t481;

    // 0x18079102c: lea edi, [r10 + rcx]
    *(bytes<0>*)<sym> = t482;

    // 0x180791030: add edi, 0x1222805b
    *(bytes<0>*)<sym> = t483;

    // 0x180791036: and edi, edx
    *(bytes<0>*)<sym> = t484;

    // 0x18079103f: mov r11d, ebx
    *(bytes<0>*)<sym> = t485;

    // 0x180791042: and r11d, edx
    *(bytes<0>*)<sym> = t486;

    // 0x18079104c: and r14d, 0x22abc500
    *(bytes<0>*)<sym> = t487;

    // 0x180791055: cmp edi, eax
    *(bytes<0>*)<sym> = t488;

    // 0x18079105a: cmp eax, r15d
    *(bytes<0>*)<sym> = t489;

    // 0x18079105d: adc ebx, 0x1155e280
    *(bytes<0>*)<sym> = t490;

    // 0x180791065: sub eax, r14d
    *(bytes<0>*)<sym> = t491;

    // 0x180791068: sub eax, ecx
    *(bytes<0>*)<sym> = t492;

    // 0x180791078: and edx, eax
    *(bytes<0>*)<sym> = t493;

    // 0x18079107a: and ebx, eax
    *(bytes<0>*)<sym> = t494;

    // 0x18079108b: cmp edx, ebx
    *(bytes<0>*)<sym> = t495;

    // 0x180791090: or r14d, ecx
    *(bytes<0>*)<sym> = t496;

    // 0x180791093: neg r14d
    *(bytes<0>*)<sym> = t497;

    // 0x180791096: test r14d, 0x3fffffff
    *(bytes<0>*)<sym> = t498;

    // 0x1807910a7: cmp ebx, r11d
    *(bytes<0>*)<sym> = t499;

    // 0x1807910b5: mov qword ptr [rbx], r11
    *(uint8_t*)0x7fff001fee47 = t500;
    *(uint8_t*)0x7fff001fee46 = t501;
    *(uint8_t*)0x7fff001fee45 = t502;
    *(uint8_t*)0x7fff001fee44 = t503;
    *(uint8_t*)0x7fff001fee43 = t504;
    *(uint8_t*)0x7fff001fee42 = t505;
    *(uint8_t*)0x7fff001fee41 = t506;
    *(uint64_t*)0x7fff001fee40 = v6123;

    // 0x1807910c0: mov qword ptr [rbx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t507;
    *(uint8_t*)0x7fff001fee4e = t508;
    *(uint8_t*)0x7fff001fee4d = t509;
    *(uint8_t*)0x7fff001fee4c = t510;
    *(uint8_t*)0x7fff001fee4b = t511;
    *(uint8_t*)0x7fff001fee4a = t512;
    *(uint8_t*)0x7fff001fee49 = t513;
    *(uint64_t*)0x7fff001fee48 = v6146;

    // 0x1807910d8: movzx ecx, r15b
    *(bytes<0>*)<sym> = t514;
    *(bytes<0>*)<sym> = t515;

    // 0x180791109: mov qword ptr [rbx + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t516;
    *(uint8_t*)0x7fff001feebe = t517;
    *(uint8_t*)0x7fff001feebd = t518;
    *(uint8_t*)0x7fff001feebc = t519;
    *(uint8_t*)0x7fff001feebb = t520;
    *(uint8_t*)0x7fff001feeba = t521;
    *(uint8_t*)0x7fff001feeb9 = t522;
    *(uint64_t*)0x7fff001feeb8 = v6256;

    // 0x18079115e: mov qword ptr [rbx + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t523;
    *(uint8_t*)0x7fff001feec6 = t524;
    *(uint8_t*)0x7fff001feec5 = t525;
    *(uint8_t*)0x7fff001feec4 = t526;
    *(uint8_t*)0x7fff001feec3 = t527;
    *(uint8_t*)0x7fff001feec2 = t528;
    *(uint8_t*)0x7fff001feec1 = t529;
    *(uint64_t*)0x7fff001feec0 = v6356;

    // 0x18079118d: mov qword ptr [rbx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t530;
    *(uint8_t*)0x7fff001fef36 = t531;
    *(uint8_t*)0x7fff001fef35 = t532;
    *(uint8_t*)0x7fff001fef34 = t533;
    *(uint8_t*)0x7fff001fef33 = t534;
    *(uint8_t*)0x7fff001fef32 = t535;
    *(uint8_t*)0x7fff001fef31 = t536;
    *(uint64_t*)0x7fff001fef30 = v6427;

    // 0x1807911da: mov qword ptr [rbx + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t537;
    *(uint8_t*)0x7fff001fefb6 = t538;
    *(uint8_t*)0x7fff001fefb5 = t539;
    *(uint8_t*)0x7fff001fefb4 = t540;
    *(uint8_t*)0x7fff001fefb3 = t541;
    *(uint8_t*)0x7fff001fefb2 = t542;
    *(uint8_t*)0x7fff001fefb1 = t543;
    *(uint64_t*)0x7fff001fefb0 = v6507;

    // 0x180791260: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t544;
    *(uint8_t*)0x7fff001fefde = t545;
    *(uint8_t*)0x7fff001fefdd = t546;
    *(uint8_t*)0x7fff001fefdc = t547;
    *(uint8_t*)0x7fff001fefdb = t548;
    *(uint8_t*)0x7fff001fefda = t549;
    *(uint8_t*)0x7fff001fefd9 = t550;
    *(uint64_t*)0x7fff001fefd8 = v6647;

    // 0x1807912d2: mov qword ptr [rbx + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t551;
    *(uint8_t*)0x7fff001fefe6 = t552;
    *(uint8_t*)0x7fff001fefe5 = t553;
    *(uint8_t*)0x7fff001fefe4 = t554;
    *(uint8_t*)0x7fff001fefe3 = t555;
    *(uint8_t*)0x7fff001fefe2 = t556;
    *(uint8_t*)0x7fff001fefe1 = t557;
    *(uint64_t*)0x7fff001fefe0 = v6777;

    // 0x1807912f4: mov qword ptr [rbx + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v6818;

    // 0x1803a25be: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x25;
    *(uint64_t*)0x7fff001fee38 = 0x1803a25c3;

    // 0x1803a25cb: call 0x1801987eb
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x25;
    *(uint64_t*)0x7fff001feff8 = 0x1803a25d0;

    // 0x1801987eb: push r15
    *(uint8_t*)0x7fff001feff7 = t558;
    *(uint8_t*)0x7fff001feff6 = t559;
    *(uint8_t*)0x7fff001feff5 = t560;
    *(uint8_t*)0x7fff001feff4 = t561;
    *(uint8_t*)0x7fff001feff3 = t562;
    *(uint8_t*)0x7fff001feff2 = t563;
    *(uint8_t*)0x7fff001feff1 = t564;
    *(uint64_t*)0x7fff001feff0 = v7049;

    // 0x1801987ed: push r14
    *(uint8_t*)0x7fff001fefef = t565;
    *(uint8_t*)0x7fff001fefee = t566;
    *(uint8_t*)0x7fff001fefed = t567;
    *(uint8_t*)0x7fff001fefec = t568;
    *(uint8_t*)0x7fff001fefeb = t569;
    *(uint8_t*)0x7fff001fefea = t570;
    *(uint8_t*)0x7fff001fefe9 = t571;
    *(uint64_t*)0x7fff001fefe8 = v7053;

    // 0x1801987ef: push rsi
    *(uint8_t*)0x7fff001fefe7 = t572;
    *(uint8_t*)0x7fff001fefe6 = t573;
    *(uint8_t*)0x7fff001fefe5 = t574;
    *(uint8_t*)0x7fff001fefe4 = t575;
    *(uint8_t*)0x7fff001fefe3 = t576;
    *(uint8_t*)0x7fff001fefe2 = t577;
    *(uint8_t*)0x7fff001fefe1 = t578;
    *(uint64_t*)0x7fff001fefe0 = v7069;

    // 0x1801987f0: push rdi
    *(uint8_t*)0x7fff001fefdf = t579;
    *(uint8_t*)0x7fff001fefde = t580;
    *(uint8_t*)0x7fff001fefdd = t581;
    *(uint8_t*)0x7fff001fefdc = t582;
    *(uint8_t*)0x7fff001fefdb = t583;
    *(uint8_t*)0x7fff001fefda = t584;
    *(uint8_t*)0x7fff001fefd9 = t585;
    *(uint64_t*)0x7fff001fefd8 = v7027;

    // 0x1801987f1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t586;
    *(uint8_t*)0x7fff001fefd6 = t587;
    *(uint8_t*)0x7fff001fefd5 = t588;
    *(uint8_t*)0x7fff001fefd4 = t589;
    *(uint8_t*)0x7fff001fefd3 = t590;
    *(uint8_t*)0x7fff001fefd2 = t591;
    *(uint8_t*)0x7fff001fefd1 = t592;
    *(uint64_t*)0x7fff001fefd0 = v7061;

    // 0x1801988b2: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x88;
    *(uint64_t*)0x7fff001fefa8 = 0x1801988b5;

    // 0xa11fa8de61d18397: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t593;
    *(uint8_t*)0xec10867ad859a13a = t593;

    // 0xa11fa8de61d18399: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t594;
    *(uint8_t*)0xec10867ad859a13a = t594;

    // 0xa11fa8de61d1839b: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t595;
    *(uint8_t*)0xec10867ad859a13a = t595;

    // 0xa11fa8de61d1839d: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t596;
    *(uint8_t*)0xec10867ad859a13a = t596;

    // 0xa11fa8de61d1839f: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t597;
    *(uint8_t*)0xec10867ad859a13a = t597;

    // 0xa11fa8de61d183a1: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t598;
    *(uint8_t*)0xec10867ad859a13a = t598;

    // 0xa11fa8de61d183a3: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t599;
    *(uint8_t*)0xec10867ad859a13a = t599;

    // 0xa11fa8de61d183a5: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t600;
    *(uint8_t*)0xec10867ad859a13a = t600;

    // 0xa11fa8de61d183a7: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t601;
    *(uint8_t*)0xec10867ad859a13a = t601;

    // 0xa11fa8de61d183a9: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t602;
    *(uint8_t*)0xec10867ad859a13a = t602;

    // 0xa11fa8de61d183ab: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t603;
    *(uint8_t*)0xec10867ad859a13a = t603;

    // 0xa11fa8de61d183ad: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t604;
    *(uint8_t*)0xec10867ad859a13a = t604;

    // 0xa11fa8de61d183af: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t605;
    *(uint8_t*)0xec10867ad859a13a = t605;

    // 0xa11fa8de61d183b1: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t606;
    *(uint8_t*)0xec10867ad859a13a = t606;

    // 0xa11fa8de61d183b3: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t607;
    *(uint8_t*)0xec10867ad859a13a = t607;

    // 0xa11fa8de61d183b5: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t608;
    *(uint8_t*)0xec10867ad859a13a = t608;

    // 0xa11fa8de61d183b7: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t609;
    *(uint8_t*)0xec10867ad859a13a = t609;

    // 0xa11fa8de61d183b9: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t610;
    *(uint8_t*)0xec10867ad859a13a = t610;

    // 0xa11fa8de61d183bb: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t611;
    *(uint8_t*)0xec10867ad859a13a = t611;

    // 0xa11fa8de61d183bd: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t612;
    *(uint8_t*)0xec10867ad859a13a = t612;

    // 0xa11fa8de61d183bf: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t613;
    *(uint8_t*)0xec10867ad859a13a = t613;

    // 0xa11fa8de61d183c1: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t614;
    *(uint8_t*)0xec10867ad859a13a = t614;

    // 0xa11fa8de61d183c3: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t615;
    *(uint8_t*)0xec10867ad859a13a = t615;

    // 0xa11fa8de61d183c5: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t616;
    *(uint8_t*)0xec10867ad859a13a = t616;

    // 0xa11fa8de61d183c7: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t617;
    *(uint8_t*)0xec10867ad859a13a = t617;

    // 0xa11fa8de61d183c9: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t618;
    *(uint8_t*)0xec10867ad859a13a = t618;

    // 0xa11fa8de61d183cb: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t619;
    *(uint8_t*)0xec10867ad859a13a = t619;

    // 0xa11fa8de61d183cd: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t620;
    *(uint8_t*)0xec10867ad859a13a = t620;

    // 0xa11fa8de61d183cf: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t621;
    *(uint8_t*)0xec10867ad859a13a = t621;

    // 0xa11fa8de61d183d1: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t622;
    *(uint8_t*)0xec10867ad859a13a = t622;

    // 0xa11fa8de61d183d3: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t623;
    *(uint8_t*)0xec10867ad859a13a = t623;

    // 0xa11fa8de61d183d5: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t624;
    *(uint8_t*)0xec10867ad859a13a = t624;

    // 0xa11fa8de61d183d7: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t625;
    *(uint8_t*)0xec10867ad859a13a = t625;

    // 0xa11fa8de61d183d9: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t626;
    *(uint8_t*)0xec10867ad859a13a = t626;

    // 0xa11fa8de61d183db: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t627;
    *(uint8_t*)0xec10867ad859a13a = t627;

    // 0xa11fa8de61d183dd: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t628;
    *(uint8_t*)0xec10867ad859a13a = t628;

    // 0xa11fa8de61d183df: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t629;
    *(uint8_t*)0xec10867ad859a13a = t629;

    // 0xa11fa8de61d183e1: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t630;
    *(uint8_t*)0xec10867ad859a13a = t630;

    // 0xa11fa8de61d183e3: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t631;
    *(uint8_t*)0xec10867ad859a13a = t631;

    // 0xa11fa8de61d183e5: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t632;
    *(uint8_t*)0xec10867ad859a13a = t632;

    // 0xa11fa8de61d183e7: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t633;
    *(uint8_t*)0xec10867ad859a13a = t633;

    // 0xa11fa8de61d183e9: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t634;
    *(uint8_t*)0xec10867ad859a13a = t634;

    // 0xa11fa8de61d183eb: add byte ptr [rax], al
    *(uint8_t*)0xec10867ad859a13a = t635;
    *(uint8_t*)0xec10867ad859a13a = t635;
```
