# Devirtualized pseudocode — chain bdll_1803dbd1a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803dbd1a` |
| seed | `0xa980b24d2c2495ff` |
| insns_emulated | `3773` |
| expected_insns | `1039` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681b2d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1038 |
| raw mem_writes | 6494 |
| stmts after lifting | 2414 |
| constant-only writes before fold | 1288 |
| constant-only writes after fold  | 1288 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 717 |
| CSE duplicate RHS avoided | 89 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.70 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x4
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681b2f
```

## CSE common sub-expressions

```
    t1 = -(v2849)
    t2 = (v2864 - v2798)
    t3 = (v2895 + v2883)
    t4 = concat(extract<63:8>(v2247), 0x1)
    t5 = (v2967 + v2974)
    t6 = (v2987 + v2883)
    t7 = (v2995 - v2913)
    t8 = (v3011 + v3003)
    t9 = (v2903 - v2913)
   t10 = (v2798 + v2851)
   t11 = (v3079 + v2913)
   t12 = zext<?>(v3346)
   t13 = concat(extract<63:8>(v3347), 0x1)
   t14 = zext<?>(v3398)
   t15 = (v3413 >> 0x14)
   t16 = zext<?>(v3440)
   t17 = zext<?>(v3443)
   t18 = zext<?>(v3451)
   t19 = zext<?>(v3459)
   t20 = (v3467 >> 0x15)
   t21 = zext<?>(v3485)
   t22 = zext<?>(v3488)
   t23 = (v3566 << 0x15)
   t24 = (v3460 | v3576)
   t25 = (v3610 >> 0x29)
   t26 = zext<?>(v3637)
   t27 = zext<?>(v3647)
   t28 = (v3675 >> 0x2a)
   t29 = zext<?>(v3684)
   t30 = zext<?>(v3693)
   t31 = concat(0x0, (((~(v3710) & ~(v3714)) == 1) ? 0x1 : 0x0))
   t32 = zext<?>(v3758)
   t33 = (v3817 & v3583)
   t34 = zext<?>(v3842)
   t35 = zext<?>(v3853)
   t36 = zext<?>(v3877)
   t37 = (v3869 << 0x2a)
   t38 = (v3819 | v3885)
   t39 = (v3899 >> 0x3f)
   t40 = zext<?>(v3919)
   t41 = (v3147 >> 0x3e)
   t42 = concat(extract<63:8>(v3920), (((~(v3957) & ~(v3961)) == 1) ? 0x1 : 0x0))
   t43 = concat(0x0, ((v3992 == 1) ? 0x1 : 0x0))
   t44 = concat(0x0, (((v3992 == 1) ? 0x1 : 0x0) & (((~(v3710) & ~(v3714)) == 1) ? 0x1 : 0x0)))
   t45 = concat(0x0, ((((v3992 == 1) ? 0x1 : 0x0) & (((~(v3710) & ~(v3714)) == 1) ? 0x1 : 0x0)) | (((~(v3957) & ~(v3961)) == 1) ? 0x1 : 0x0)))
   t46 = concat(0x0, (((((v3992 == 1) ? 0x1 : 0x0) & (((~(v3710) & ~(v3714)) == 1) ? 0x1 : 0x0)) | (((~(v3957) & ~(v3961)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3901)))
   t47 = concat(extract<63:8>(v3920), 0x0)
   t48 = concat(extract<63:8>(v3979), 0x1)
   t49 = concat(extract<63:8>(v3979), 0x0)
   t50 = concat(extract<63:8>(v3979), (((((v3992 == 1) ? 0x1 : 0x0) & (((~(v3710) & ~(v3714)) == 1) ? 0x1 : 0x0)) | (((~(v3957) & ~(v3961)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3901)))
   t51 = zext<?>(v4088)
   t52 = (v4089 << 0x3f)
   t53 = ((extract<0:0>((v3892 >> 0x3f)) == 0) ? v3892 : (v3892 & (v3892 - 0x8000000000000000)))
   t54 = (v4099 | v4091)
   t55 = (v4136 - v4134)
   t56 = (v4150 + v4138)
   t57 = (v4167 + v4157)
   t58 = (v4179 + v4165)
   t59 = (v4194 + v4186)
   t60 = zext<?>(v4248)
   t61 = zext<?>(v4255)
   t62 = zext<?>(v4293)
   t63 = zext<?>(v4303)
   t64 = zext<?>(v4333)
   t65 = zext<?>(v4343)
   t66 = zext<?>(v4366)
   t67 = concat(0x0, (((~(v4383) & ~(v4387)) == 1) ? 0x1 : 0x0))
   t68 = concat(0x0, ((v4403 == 0) ? 0x1 : 0x0))
   t69 = zext<?>(v4407)
   t70 = zext<?>(v4416)
   t71 = zext<?>(v4419)
   t72 = zext<?>(v4428)
   t73 = zext<?>(v4437)
   t74 = zext<?>(v4445)
   t75 = zext<?>(v4460)
   t76 = zext<?>(v4469)
   t77 = zext<?>(v4479)
   t78 = concat(extract<63:8>(v4438), (((~(v4489) & ~(v4493)) == 1) ? 0x1 : 0x0))
   t79 = concat(extract<63:8>(v4344), ((v4502 == 1) ? 0x1 : 0x0))
   t80 = concat(0x0, ((((~(v4383) & ~(v4387)) == 1) ? 0x1 : 0x0) & ((v4502 == 1) ? 0x1 : 0x0)))
   t81 = concat(0x0, (((((~(v4383) & ~(v4387)) == 1) ? 0x1 : 0x0) & ((v4502 == 1) ? 0x1 : 0x0)) | (((~(v4489) & ~(v4493)) == 1) ? 0x1 : 0x0)))
   t82 = concat(extract<63:8>(v4461), ((v4525 == 0) ? 0x1 : 0x0))
   t83 = concat(extract<63:8>(v4438), ((v4525 == 1) ? 0x1 : 0x0))
   t84 = concat(0x0, (((v4403 == 0) ? 0x1 : 0x0) & ((v4525 == 1) ? 0x1 : 0x0)))
   t85 = concat(0x0, ((((v4403 == 0) ? 0x1 : 0x0) & ((v4525 == 1) ? 0x1 : 0x0)) | ((v4525 == 0) ? 0x1 : 0x0)))
   t86 = concat(0x0, (((((v4403 == 0) ? 0x1 : 0x0) & ((v4525 == 1) ? 0x1 : 0x0)) | ((v4525 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4479)))
   t87 = concat(0x0, ((((((~(v4383) & ~(v4387)) == 1) ? 0x1 : 0x0) & ((v4502 == 1) ? 0x1 : 0x0)) | (((~(v4489) & ~(v4493)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4469)))
   t88 = concat(0x0, (((((((~(v4383) & ~(v4387)) == 1) ? 0x1 : 0x0) & ((v4502 == 1) ? 0x1 : 0x0)) | (((~(v4489) & ~(v4493)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4469)) - (((((v4403 == 0) ? 0x1 : 0x0) & ((v4525 == 1) ? 0x1 : 0x0)) | ((v4525 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4479))))
   t89 = zext<?>(v4570)
   t90 = zext<?>(v4573)
   t91 = zext<?>(v4581)
   t92 = zext<?>(v4589)
   t93 = zext<?>(v4597)
   t94 = zext<?>(v4607)
   t95 = (v4608 * 0x39)
   t96 = zext<?>(v4619)
   t97 = (v4620 * 0x1c80000)
   t98 = (v4627 + v4615)
   t99 = (v4684 - v4677)
  t100 = (v4686 + v4694)
  t101 = (v4667 + v4696)
  t102 = (v4710 + v4696)
  t103 = (v4717 - v4727)
  t104 = (v4739 + v4731)
  t105 = (v4751 + v4758)
  t106 = (v4760 + v4698)
  t107 = (v4768 - v4727)
  t108 = (v4798 + v4790)
  t109 = (v4677 + v2792)
  t110 = (v4808 + v4727)
  t111 = (v5007 - v5000)
  t112 = (v5017 + v5009)
  t113 = (v6439 ^ v6435)
  t114 = (v6441 * v6435)
  t115 = (v6452 >> 0x3c)
  t116 = (v6461 >> 0x20)
  t117 = (v6463 >> (zext<64>(extract<7:0>(v6454)) & 0x3f))
  t118 = (v6470 ^ v6448)
  t119 = (v6486 ^ v6484)
  t120 = (v6488 * v6484)
  t121 = (v6499 >> 0x3c)
  t122 = (v6508 >> 0x20)
  t123 = (v6510 >> (zext<64>(extract<7:0>(v6501)) & 0x3f))
  t124 = (v6477 * v6435)
  t125 = (v6517 ^ v6495)
  t126 = (v6528 * v6484)
  t127 = (v6535 ^ v6524)
  t128 = (v6548 ^ v6546)
  t129 = (v6550 * v6546)
  t130 = (v6561 >> 0x3c)
  t131 = (v6570 >> 0x20)
  t132 = (v6572 >> (zext<64>(extract<7:0>(v6563)) & 0x3f))
  t133 = (v6586 ^ v6539)
  t134 = (v6579 ^ v6557)
  t135 = (v6595 * v6546)
  t136 = (v6602 ^ v6524)
  t137 = (v6613 ^ v6606)
  t138 = (v6615 | v6588)
  t139 = concat(0xfe5719, ((v6690 == 1) ? 0x1 : 0x0))
  t140 = (v6696 ^ v6694)
  t141 = (v6698 * v6694)
  t142 = (v6709 >> 0x3c)
  t143 = (v6718 >> 0x20)
  t144 = (v6720 >> (zext<64>(extract<7:0>(v6711)) & 0x3f))
  t145 = (v6727 ^ v6705)
  t146 = (v6741 * v6694)
  t147 = (v6748 ^ v6524)
  t148 = concat(0x0, ((v6774 == 1) ? 0x1 : 0x0))
  t149 = (v6437 ^ v6778)
  t150 = (v6780 * v6778)
  t151 = (v6791 >> 0x3c)
  t152 = (v6800 >> 0x20)
  t153 = (v6802 >> (zext<64>(extract<7:0>(v6793)) & 0x3f))
  t154 = (v6809 ^ v6787)
  t155 = (v6825 * v6778)
  t156 = (v6832 ^ v6524)
  t157 = (v6836 - v6162)
  t158 = (v6875 + v6867)
  t159 = (v6936 - v6934)
  t160 = (v6987 - v6934)
  t161 = (v6989 - v6970)
  t162 = (v6934 + v7009)
  t163 = (v6938 - v7009)
  t164 = -(v7045)
  t165 = concat(extract<63:8>(v7037), 0x0)
  t166 = zext<?>(v7095)
  t167 = concat(extract<63:8>(v7096), 0xb2)
  t168 = concat(extract<63:8>(v7096), 0x1)
  t169 = concat(extract<63:8>(v7096), 0x0)
  t170 = (v7189 - v7191)
  t171 = (v7191 + v7201)
  t172 = (v7215 - v7205)
  t173 = (v7217 - v7205)
  t174 = (v7249 - v7205)
  t175 = -(v7319)
  t176 = (v7365 - v7363)
  t177 = (v7570 * v7572)
  t178 = zext<?>(v7614)
  t179 = (v7704 + v2792)
  t180 = (v7777 + v7769)
  t181 = (v7799 - v7787)
  t182 = (v8332 * v8330)
  t183 = (v8338 >> 0x20)
  t184 = (v8347 >> 0x3c)
  t185 = (v8340 >> (zext<64>(extract<7:0>(v8349)) & 0x3f))
  t186 = (v8334 ^ v8356)
  t187 = (v8394 * v8330)
  t188 = (v8401 ^ v8168)
  t189 = (v8456 * v8405)
  t190 = (v8462 ^ v8458)
  t191 = zext<?>(v8484)
  t192 = (v8494 * v8405)
  t193 = (v8500 ^ v8496)
  t194 = (((~(v8549) & ~(v8553)) == 1) ? v8502 : v8545)
  t195 = (v8557 * v8405)
  t196 = (v8563 ^ v8168)
  t197 = (v8576 ^ v8559)
  t198 = (v8590 * v8405)
  t199 = (v8596 - v8592)
  t200 = extract<63:56>(v2059)
  t201 = extract<55:48>(v2059)
  t202 = extract<47:40>(v2059)
  t203 = extract<39:32>(v2059)
  t204 = extract<31:24>(v2059)
  t205 = extract<23:16>(v2059)
  t206 = extract<15:8>(v2059)
  t207 = extract<63:56>(v2050)
  t208 = extract<55:48>(v2050)
  t209 = extract<47:40>(v2050)
  t210 = extract<39:32>(v2050)
  t211 = extract<31:24>(v2050)
  t212 = extract<23:16>(v2050)
  t213 = extract<15:8>(v2050)
  t214 = extract<63:56>(v2056)
  t215 = extract<55:48>(v2056)
  t216 = extract<47:40>(v2056)
  t217 = extract<39:32>(v2056)
  t218 = extract<31:24>(v2056)
  t219 = extract<23:16>(v2056)
  t220 = extract<15:8>(v2056)
  t221 = extract<63:56>(v2048)
  t222 = extract<55:48>(v2048)
  t223 = extract<47:40>(v2048)
  t224 = extract<39:32>(v2048)
  t225 = extract<31:24>(v2048)
  t226 = extract<23:16>(v2048)
  t227 = extract<15:8>(v2048)
  t228 = extract<63:56>(v2049)
  t229 = extract<55:48>(v2049)
  t230 = extract<47:40>(v2049)
  t231 = extract<39:32>(v2049)
  t232 = extract<31:24>(v2049)
  t233 = extract<23:16>(v2049)
  t234 = extract<15:8>(v2049)
  t235 = extract<63:56>(v2055)
  t236 = extract<55:48>(v2055)
  t237 = extract<47:40>(v2055)
  t238 = extract<39:32>(v2055)
  t239 = extract<31:24>(v2055)
  t240 = extract<23:16>(v2055)
  t241 = extract<15:8>(v2055)
  t242 = extract<63:56>(v2054)
  t243 = extract<55:48>(v2054)
  t244 = extract<47:40>(v2054)
  t245 = extract<39:32>(v2054)
  t246 = extract<31:24>(v2054)
  t247 = extract<23:16>(v2054)
  t248 = extract<15:8>(v2054)
  t249 = extract<63:56>(v2051)
  t250 = extract<55:48>(v2051)
  t251 = extract<47:40>(v2051)
  t252 = extract<39:32>(v2051)
  t253 = extract<31:24>(v2051)
  t254 = extract<23:16>(v2051)
  t255 = extract<15:8>(v2051)
  t256 = extract<63:56>(v2247)
  t257 = extract<55:48>(v2247)
  t258 = extract<47:40>(v2247)
  t259 = extract<39:32>(v2247)
  t260 = extract<31:24>(v2247)
  t261 = extract<23:16>(v2247)
  t262 = extract<15:8>(v2247)
  t263 = extract<63:56>(v2058)
  t264 = extract<55:48>(v2058)
  t265 = extract<47:40>(v2058)
  t266 = extract<39:32>(v2058)
  t267 = extract<31:24>(v2058)
  t268 = extract<23:16>(v2058)
  t269 = extract<15:8>(v2058)
  t270 = extract<63:56>(v2053)
  t271 = extract<55:48>(v2053)
  t272 = extract<47:40>(v2053)
  t273 = extract<39:32>(v2053)
  t274 = extract<31:24>(v2053)
  t275 = extract<23:16>(v2053)
  t276 = extract<15:8>(v2053)
  t277 = extract<63:56>(v2057)
  t278 = extract<55:48>(v2057)
  t279 = extract<47:40>(v2057)
  t280 = extract<39:32>(v2057)
  t281 = extract<31:24>(v2057)
  t282 = extract<23:16>(v2057)
  t283 = extract<15:8>(v2057)
  t284 = extract<63:56>(v2792)
  t285 = extract<55:48>(v2792)
  t286 = extract<47:40>(v2792)
  t287 = extract<39:32>(v2792)
  t288 = extract<31:24>(v2792)
  t289 = extract<23:16>(v2792)
  t290 = extract<15:8>(v2792)
  t291 = extract<63:56>(v2864)
  t292 = extract<55:48>(v2864)
  t293 = extract<47:40>(v2864)
  t294 = extract<39:32>(v2864)
  t295 = extract<31:24>(v2864)
  t296 = extract<23:16>(v2864)
  t297 = extract<15:8>(v2864)
  t298 = extract<63:56>(v2974)
  t299 = extract<55:48>(v2974)
  t300 = extract<47:40>(v2974)
  t301 = extract<39:32>(v2974)
  t302 = extract<31:24>(v2974)
  t303 = extract<23:16>(v2974)
  t304 = extract<15:8>(v2974)
  t305 = extract<63:56>(v3149)
  t306 = extract<55:48>(v3149)
  t307 = extract<47:40>(v3149)
  t308 = extract<39:32>(v3149)
  t309 = extract<31:24>(v3149)
  t310 = extract<23:16>(v3149)
  t311 = extract<15:8>(v3149)
  t312 = extract<63:56>(v3175)
  t313 = extract<55:48>(v3175)
  t314 = extract<47:40>(v3175)
  t315 = extract<39:32>(v3175)
  t316 = extract<31:24>(v3175)
  t317 = extract<23:16>(v3175)
  t318 = extract<15:8>(v3175)
  t319 = extract<63:56>(v3188)
  t320 = extract<55:48>(v3188)
  t321 = extract<47:40>(v3188)
  t322 = extract<39:32>(v3188)
  t323 = extract<31:24>(v3188)
  t324 = extract<23:16>(v3188)
  t325 = extract<15:8>(v3188)
  t326 = extract<63:56>(v3201)
  t327 = extract<55:48>(v3201)
  t328 = extract<47:40>(v3201)
  t329 = extract<39:32>(v3201)
  t330 = extract<31:24>(v3201)
  t331 = extract<23:16>(v3201)
  t332 = extract<15:8>(v3201)
  t333 = extract<63:56>(v3227)
  t334 = extract<55:48>(v3227)
  t335 = extract<47:40>(v3227)
  t336 = extract<39:32>(v3227)
  t337 = extract<31:24>(v3227)
  t338 = extract<23:16>(v3227)
  t339 = extract<15:8>(v3227)
  t340 = extract<63:56>(v3240)
  t341 = extract<55:48>(v3240)
  t342 = extract<47:40>(v3240)
  t343 = extract<39:32>(v3240)
  t344 = extract<31:24>(v3240)
  t345 = extract<23:16>(v3240)
  t346 = extract<15:8>(v3240)
  t347 = extract<63:56>(v3266)
  t348 = extract<55:48>(v3266)
  t349 = extract<47:40>(v3266)
  t350 = extract<39:32>(v3266)
  t351 = extract<31:24>(v3266)
  t352 = extract<23:16>(v3266)
  t353 = extract<15:8>(v3266)
  t354 = extract<63:56>(v3292)
  t355 = extract<55:48>(v3292)
  t356 = extract<47:40>(v3292)
  t357 = extract<39:32>(v3292)
  t358 = extract<31:24>(v3292)
  t359 = extract<23:16>(v3292)
  t360 = extract<15:8>(v3292)
  t361 = extract<31:0>(v2927)
  t362 = extract<31:0>(v3147)
  t363 = (v3440 & 0x1fffff)
  t364 = (v3398 & 0x1fffff)
  t365 = extract<31:0>(v3469)
  t366 = (extract<31:0>(v3469) & 0x1fffff)
  t367 = (v3485 & 0x1fffff)
  t368 = extract<31:0>(v3677)
  t369 = (extract<31:0>(v3677) & 0x1fffff)
  t370 = (v3488 - v3637)
  t371 = extract<31:0>(v3716)
  t372 = (v3684 + v3758)
  t373 = (v3842 & 0x1fffff)
  t374 = (0x1fffff & v3842)
  t375 = extract<31:0>(v3901)
  t376 = (v3693 - v3853)
  t377 = (v3758 & 0x1fffff)
  t378 = (((((v3992 == 1) ? 0x1 : 0x0) & (((~(v3710) & ~(v3714)) == 1) ? 0x1 : 0x0)) | (((~(v3957) & ~(v3961)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3901))
  t379 = zext<?>(v4087)
  t380 = extract<63:56>(v4101)
  t381 = extract<55:48>(v4101)
  t382 = extract<47:40>(v4101)
  t383 = extract<39:32>(v4101)
  t384 = extract<31:24>(v4101)
  t385 = extract<23:16>(v4101)
  t386 = extract<15:8>(v4101)
  t387 = extract<31:0>(v4101)
  t388 = (v4248 & 0x1fff)
  t389 = -(v4255)
  t390 = (v4248 >> 0xd)
  t391 = (v4333 & 0x1fff)
  t392 = extract<63:56>(v4322)
  t393 = extract<55:48>(v4322)
  t394 = extract<47:40>(v4322)
  t395 = extract<39:32>(v4322)
  t396 = (v4255 >> 0xd)
  t397 = extract<15:0>(v4293)
  t398 = (v4303 & 0x1fff)
  t399 = (v4366 + extract<31:0>(v4405))
  t400 = extract<31:0>(v4389)
  t401 = (v4416 - v4407)
  t402 = (v4333 + v4419)
  t403 = (0x1fff & v4428)
  t404 = (v4428 << 0xd)
  t405 = -(v4407)
  t406 = (v4248 >> 0x1a)
  t407 = (v4255 >> 0x1a)
  t408 = (extract<15:0>(v4343) - extract<15:0>(v4437))
  t409 = (v4419 & 0x1fff)
  t410 = (v4460 & 0x1fff)
  t411 = (((((((~(v4383) & ~(v4387)) == 1) ? 0x1 : 0x0) & ((v4502 == 1) ? 0x1 : 0x0)) | (((~(v4489) & ~(v4493)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4469)) - (((((v4403 == 0) ? 0x1 : 0x0) & ((v4525 == 1) ? 0x1 : 0x0)) | ((v4525 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4479)))
  t412 = zext<?>(v4569)
  t413 = (v4570 << 0x1a)
  t414 = (v4445 & 0x3ffffff)
  t415 = (v4581 | v4573)
  t416 = (v4589 >> 0x17)
  t417 = (v4597 & 0x7ffff)
  t418 = (v4597 >> 0x13)
  t419 = extract<63:56>(v4631)
  t420 = extract<55:48>(v4631)
  t421 = extract<47:40>(v4631)
  t422 = extract<39:32>(v4631)
  t423 = extract<31:24>(v4631)
  t424 = extract<23:16>(v4631)
  t425 = extract<15:8>(v4631)
  t426 = (v6752 - v6759)
  t427 = extract<63:56>(v7065)
  t428 = extract<55:48>(v7065)
  t429 = extract<47:40>(v7065)
  t430 = extract<39:32>(v7065)
  t431 = extract<31:24>(v7065)
  t432 = extract<23:16>(v7065)
  t433 = extract<15:8>(v7065)
  t434 = extract<31:0>(v7093)
  t435 = extract<63:56>(v7399)
  t436 = extract<55:48>(v7399)
  t437 = extract<47:40>(v7399)
  t438 = extract<39:32>(v7399)
  t439 = extract<31:24>(v7399)
  t440 = extract<23:16>(v7399)
  t441 = extract<15:8>(v7399)
  t442 = extract<63:56>(v7347)
  t443 = extract<55:48>(v7347)
  t444 = extract<47:40>(v7347)
  t445 = extract<39:32>(v7347)
  t446 = extract<31:24>(v7347)
  t447 = extract<23:16>(v7347)
  t448 = extract<15:8>(v7347)
  t449 = extract<63:56>(v7472)
  t450 = extract<55:48>(v7472)
  t451 = extract<47:40>(v7472)
  t452 = extract<39:32>(v7472)
  t453 = extract<31:24>(v7472)
  t454 = extract<23:16>(v7472)
  t455 = extract<15:8>(v7472)
  t456 = extract<63:56>(v7551)
  t457 = extract<55:48>(v7551)
  t458 = extract<47:40>(v7551)
  t459 = extract<39:32>(v7551)
  t460 = extract<31:24>(v7551)
  t461 = extract<23:16>(v7551)
  t462 = extract<15:8>(v7551)
  t463 = extract<31:0>(v4631)
  t464 = extract<63:56>(v7834)
  t465 = extract<55:48>(v7834)
  t466 = extract<47:40>(v7834)
  t467 = extract<39:32>(v7834)
  t468 = extract<31:24>(v7834)
  t469 = extract<23:16>(v7834)
  t470 = extract<15:8>(v7834)
  t471 = extract<63:56>(v8162)
  t472 = extract<55:48>(v8162)
  t473 = extract<47:40>(v8162)
  t474 = extract<39:32>(v8162)
  t475 = extract<31:24>(v8162)
  t476 = extract<23:16>(v8162)
  t477 = extract<15:8>(v8162)
  t478 = extract<63:56>(v8166)
  t479 = extract<55:48>(v8166)
  t480 = extract<47:40>(v8166)
  t481 = extract<39:32>(v8166)
  t482 = extract<31:24>(v8166)
  t483 = extract<23:16>(v8166)
  t484 = extract<15:8>(v8166)
  t485 = extract<63:56>(v8186)
  t486 = extract<55:48>(v8186)
  t487 = extract<47:40>(v8186)
  t488 = extract<39:32>(v8186)
  t489 = extract<31:24>(v8186)
  t490 = extract<23:16>(v8186)
  t491 = extract<15:8>(v8186)
  t492 = extract<63:56>(v8182)
  t493 = extract<55:48>(v8182)
  t494 = extract<47:40>(v8182)
  t495 = extract<39:32>(v8182)
  t496 = extract<31:24>(v8182)
  t497 = extract<23:16>(v8182)
  t498 = extract<15:8>(v8182)
  t499 = extract<63:56>(v8140)
  t500 = extract<55:48>(v8140)
  t501 = extract<47:40>(v8140)
  t502 = extract<39:32>(v8140)
  t503 = extract<31:24>(v8140)
  t504 = extract<23:16>(v8140)
  t505 = extract<15:8>(v8140)
  t506 = extract<63:56>(v8196)
  t507 = extract<55:48>(v8196)
  t508 = extract<47:40>(v8196)
  t509 = extract<39:32>(v8196)
  t510 = extract<31:24>(v8196)
  t511 = extract<23:16>(v8196)
  t512 = extract<15:8>(v8196)
  t513 = extract<63:56>(v8174)
  t514 = extract<55:48>(v8174)
  t515 = extract<47:40>(v8174)
  t516 = extract<39:32>(v8174)
  t517 = extract<31:24>(v8174)
  t518 = extract<23:16>(v8174)
  t519 = extract<15:8>(v8174)
  t520 = extract<63:56>(v8322)
  t521 = extract<55:48>(v8322)
  t522 = extract<47:40>(v8322)
  t523 = extract<39:32>(v8322)
  t524 = extract<31:24>(v8322)
  t525 = extract<23:16>(v8322)
  t526 = extract<15:8>(v8322)
  t527 = extract<63:56>(v8324)
  t528 = extract<55:48>(v8324)
  t529 = extract<47:40>(v8324)
  t530 = extract<39:32>(v8324)
  t531 = extract<31:24>(v8324)
  t532 = extract<23:16>(v8324)
  t533 = extract<15:8>(v8324)
  t534 = extract<31:0>(v8464)
  t535 = -(v8511)
  t536 = extract<63:56>(v8168)
  t537 = extract<55:48>(v8168)
  t538 = extract<47:40>(v8168)
  t539 = extract<39:32>(v8168)
  t540 = extract<31:24>(v8168)
  t541 = extract<23:16>(v8168)
  t542 = extract<15:8>(v8168)
  t543 = extract<7:0>(v8592)
  t544 = (0x2 * extract<7:0>(v8592))
  t545 = (0x3 * extract<7:0>(v8592))
  t546 = (0x4 * extract<7:0>(v8592))
  t547 = (0x5 * extract<7:0>(v8592))
  t548 = (0x6 * extract<7:0>(v8592))
  t549 = (0x7 * extract<7:0>(v8592))
  t550 = (0x8 * extract<7:0>(v8592))
  t551 = (0x9 * extract<7:0>(v8592))
  t552 = (0xa * extract<7:0>(v8592))
  t553 = (0xb * extract<7:0>(v8592))
  t554 = (0xc * extract<7:0>(v8592))
  t555 = (0xd * extract<7:0>(v8592))
  t556 = (0xe * extract<7:0>(v8592))
  t557 = (0xf * extract<7:0>(v8592))
  t558 = (0x10 * extract<7:0>(v8592))
  t559 = (0x11 * extract<7:0>(v8592))
  t560 = (0x12 * extract<7:0>(v8592))
  t561 = (0x13 * extract<7:0>(v8592))
  t562 = (0x14 * extract<7:0>(v8592))
  t563 = (0x15 * extract<7:0>(v8592))
  t564 = (0x16 * extract<7:0>(v8592))
  t565 = (0x17 * extract<7:0>(v8592))
  t566 = (0x18 * extract<7:0>(v8592))
  t567 = (0x19 * extract<7:0>(v8592))
  t568 = (0x1a * extract<7:0>(v8592))
  t569 = (0x1b * extract<7:0>(v8592))
  t570 = (0x1c * extract<7:0>(v8592))
  t571 = (0x1d * extract<7:0>(v8592))
  t572 = (0x1e * extract<7:0>(v8592))
  t573 = (0x1f * extract<7:0>(v8592))
  t574 = (0x20 * extract<7:0>(v8592))
  t575 = (0x21 * extract<7:0>(v8592))
  t576 = (0x22 * extract<7:0>(v8592))
  t577 = (0x23 * extract<7:0>(v8592))
  t578 = (0x24 * extract<7:0>(v8592))
  t579 = (0x25 * extract<7:0>(v8592))
  t580 = (0x26 * extract<7:0>(v8592))
  t581 = (0x27 * extract<7:0>(v8592))
  t582 = (0x28 * extract<7:0>(v8592))
  t583 = (0x29 * extract<7:0>(v8592))
  t584 = (0x2a * extract<7:0>(v8592))
  t585 = (0x2b * extract<7:0>(v8592))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c80442: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18057957a: mov rbp, rsp
    rbp = v2770;

    // 0x180579584: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x18057958c: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1805795c9: mov rsi, rdx
    rsi = v2792;

    // 0x1805795cc: mov r8, rdx
    r8 = v2792;

    // 0x1805795d3: neg rsi
    rsi = t1;

    // 0x1805795da: sub rsi, rax
    rsi = t2;

    // 0x1805795f1: add rcx, rsi
    rcx = t3;

    // 0x1805795f4: mov rdx, rdi
    rdx = v2836;

    // 0x1805795f7: imul rdx, rcx
    rdx = v2903;

    // 0x180579608: setb bl
    rbx = t4;

    // 0x180579622: mov r10, r9
    r10 = v2950;

    // 0x180579636: mov r9, qword ptr [r12 + 0x138]
    r9 = v2053;

    // 0x180579645: add rdi, r9
    rdi = t5;

    // 0x180579648: add rdi, rsi
    rdi = t6;

    // 0x18057964b: sub rdi, rdx
    rdi = t7;

    // 0x180579658: add rsi, rdi
    rsi = t8;

    // 0x180579680: mov rdi, r11
    rdi = v2794;

    // 0x18057968e: sub rcx, rdx
    rcx = t9;

    // 0x180579691: add rax, r8
    rax = t10;

    // 0x180579694: add rax, rdx
    rax = t11;

    // 0x180579697: sub rcx, rsi
    rcx = v3071;

    // 0x18057969a: add rax, rsi
    rax = v3087;

    // 0x1805796a5: add rax, rcx
    rax = v3103;

    // 0x1805796a8: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1805796b3: mov r11, qword ptr [r12 + 8]
    r11 = v2059;

    // 0x1805796b8: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1805796c4: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1805796d0: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1805796dc: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1805796eb: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1805796fa: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180579706: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180579715: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180579730: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18057973c: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18057974b: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180579778: mov rcx, r14
    rcx = v2891;

    // 0x18057978b: mov ecx, ebx
    rcx = t12;

    // 0x18057978d: or cl, r9b
    rcx = t13;

    // 0x180579793: imul rsi, rcx
    rsi = v3338;

    // 0x1805797a5: lea r14d, [rdx + r11]
    r14 = t14;

    // 0x1805797a9: mov rbx, rdx
    rbx = v3307;

    // 0x1805797ac: mov eax, r14d
    rax = t14;

    // 0x1805797af: sub r14d, ecx
    r14 = t14;

    // 0x1805797b2: mov rsi, r11
    rsi = v3147;

    // 0x1805797b5: shr rsi, 0x14
    rsi = t15;

    // 0x1805797b9: mov rcx, rdx
    rcx = v3307;

    // 0x1805797c8: mov edi, r11d
    rdi = t16;

    // 0x1805797cb: and edi, r8d
    rdi = t17;

    // 0x1805797ce: and eax, r8d
    rax = t18;

    // 0x1805797d1: and r14d, r8d
    r14 = t19;

    // 0x1805797d4: mov rdx, r11
    rdx = v3147;

    // 0x1805797d7: shr rdx, 0x15
    rdx = t20;

    // 0x1805797db: mov rcx, rbx
    rcx = v3401;

    // 0x1805797e2: lea r9d, [rcx + rdx]
    r9 = t21;

    // 0x1805797e6: and edx, r8d
    rdx = t22;

    // 0x180579805: add r9d, r12d
    r9 = t21;

    // 0x180579808: mov r10d, r9d
    r10 = t21;

    // 0x18057980b: sub r9d, esi
    r9 = t21;

    // 0x18057980e: sub r9d, edi
    r9 = t21;

    // 0x180579811: mov r15d, r9d
    r15 = t21;

    // 0x180579814: shl r9, 0x15
    r9 = t23;

    // 0x180579818: or r14, r9
    r14 = t24;

    // 0x18057981f: mov rax, rbx
    rax = v3401;

    // 0x180579826: mov rdi, r11
    rdi = v3147;

    // 0x180579829: shr rdi, 0x29
    rdi = t25;

    // 0x180579833: and r10d, r8d
    r10 = t26;

    // 0x180579836: mov r9d, r15d
    r9 = t21;

    // 0x180579839: and r9d, r8d
    r9 = t27;

    // 0x18057983c: mov rax, rbx
    rax = v3401;

    // 0x180579847: mov r15, r11
    r15 = v3147;

    // 0x18057984a: shr r15, 0x2a
    r15 = t28;

    // 0x18057984e: add eax, r15d
    rax = t29;

    // 0x180579851: and r15d, r8d
    r15 = t30;

    // 0x18057985a: seta r13b
    r13 = t31;

    // 0x180579876: or edx, r13d
    rdx = t32;

    // 0x18057989f: and r9, r14
    r9 = t33;

    // 0x1805798a9: add eax, edx
    rax = t34;

    // 0x1805798ab: mov r10d, eax
    r10 = t34;

    // 0x1805798ae: and r10d, r8d
    r10 = t35;

    // 0x1805798b1: sub eax, dword ptr [rbp - 0x30]
    rax = t34;

    // 0x1805798b4: sub eax, esi
    rax = t34;

    // 0x1805798b6: and r8d, eax
    r8 = t36;

    // 0x1805798b9: shl rax, 0x2a
    rax = t37;

    // 0x1805798bd: or r9, rax
    r9 = t38;

    // 0x1805798c0: mov rax, r11
    rax = v3147;

    // 0x1805798c3: shr rax, 0x3f
    rax = t39;

    // 0x1805798c7: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3401;

    // 0x1805798cb: mov r14, rcx
    r14 = v3908;

    // 0x1805798d2: xor eax, r14d
    rax = t40;

    // 0x1805798d9: shr r11, 0x3e
    r11 = t41;

    // 0x1805798e0: xor r11d, eax
    r11 = t40;

    // 0x1805798e6: seta al
    rax = t42;

    // 0x1805798ed: or r13b, dil
    r13 = t31;

    // 0x1805798f0: add edx, dword ptr [rbp - 0x70]
    rdx = t32;

    // 0x1805798f9: sete cl
    rcx = t43;

    // 0x1805798fc: and cl, r13b
    rcx = t44;

    // 0x1805798ff: or cl, al
    rcx = t45;

    // 0x180579901: xor cl, r11b
    rcx = t46;

    // 0x180579907: seta al
    rax = t47;

    // 0x18057991b: sete dl
    rdx = t48;

    // 0x18057991e: and dl, r12b
    rdx = t49;

    // 0x180579921: or dl, al
    rdx = t49;

    // 0x180579923: xor dl, cl
    rdx = t50;

    // 0x180579925: movzx eax, dl
    rax = t51;

    // 0x180579928: shl rax, 0x3f
    rax = t52;

    // 0x18057992c: btr r9, 0x3f
    r9 = t53;

    // 0x180579931: or r9, rax
    r9 = t54;

    // 0x180579942: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3362;

    // 0x180579951: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3240;

    // 0x180579955: sub rcx, r12
    rcx = t55;

    // 0x180579962: mov r13, qword ptr [rbp - 0x88]
    r13 = v2794;

    // 0x18057996c: add rax, rcx
    rax = t56;

    // 0x18057996f: mov rdx, rcx
    rdx = v4138;

    // 0x18057997c: add rcx, rax
    rcx = t57;

    // 0x18057998c: add rax, rdx
    rax = t58;

    // 0x180579999: add rdx, rax
    rdx = t59;

    // 0x1805799be: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3069;

    // 0x1805799c6: mov eax, dword ptr [rcx + r12]
    rax = t60;

    // 0x1805799ce: mov r10d, dword ptr [rdx + r12]
    r10 = t61;

    // 0x1805799d2: mov rdx, rdi
    rdx = v4223;

    // 0x1805799eb: mov r9d, eax
    r9 = t60;

    // 0x1805799ee: and r9d, r8d
    r9 = t62;

    // 0x1805799f1: mov r15d, r10d
    r15 = t61;

    // 0x1805799f4: neg r15d
    r15 = t63;

    // 0x1805799f7: mov r11d, eax
    r11 = t60;

    // 0x1805799fd: mov rdi, r10
    rdi = v4256;

    // 0x180579a03: mov esi, eax
    rsi = t60;

    // 0x180579a05: shr esi, 0xd
    rsi = t64;

    // 0x180579a08: mov r10d, esi
    r10 = t64;

    // 0x180579a0b: and r10d, r8d
    r10 = t65;

    // 0x180579a0e: mov ebx, edi
    rbx = t61;

    // 0x180579a10: mov r14, rdi
    r14 = v4322;

    // 0x180579a17: shr ebx, 0xd
    rbx = t66;

    // 0x180579a20: seta dil
    rdi = t67;

    // 0x180579a2e: setne r9b
    r9 = t68;

    // 0x180579a32: add ebx, r9d
    rbx = t69;

    // 0x180579a35: mov r15d, edi
    r15 = t70;

    // 0x180579a38: sub r15d, ebx
    r15 = t71;

    // 0x180579a3b: add esi, r15d
    rsi = t72;

    // 0x180579a3e: and r8d, esi
    r8 = t73;

    // 0x180579a41: shl esi, 0xd
    rsi = t74;

    // 0x180579a44: or esi, r11d
    rsi = t74;

    // 0x180579a47: neg ebx
    rbx = t75;

    // 0x180579a49: shr eax, 0x1a
    rax = t76;

    // 0x180579a4c: mov r11d, r14d
    r11 = t61;

    // 0x180579a4f: shr r11d, 0x1a
    r11 = t77;

    // 0x180579a57: seta r8b
    r8 = t78;

    // 0x180579a62: sete r10b
    r10 = t79;

    // 0x180579a66: and dil, r10b
    rdi = t80;

    // 0x180579a69: or dil, r8b
    rdi = t81;

    // 0x180579a72: setne bl
    rbx = t82;

    // 0x180579a75: sete r8b
    r8 = t83;

    // 0x180579a79: and r9b, r8b
    r9 = t84;

    // 0x180579a7c: or r9b, bl
    r9 = t85;

    // 0x180579a7f: add r9b, r11b
    r9 = t86;

    // 0x180579a82: add dil, al
    rdi = t87;

    // 0x180579a85: sub dil, r9b
    rdi = t88;

    // 0x180579a88: movzx eax, dil
    rax = t89;

    // 0x180579a8c: shl eax, 0x1a
    rax = t90;

    // 0x180579a8f: and esi, 0x3ffffff
    rsi = t91;

    // 0x180579a95: or esi, eax
    rsi = t92;

    // 0x180579a97: shr esi, cl
    rsi = t93;

    // 0x180579a99: mov eax, esi
    rax = t93;

    // 0x180579a9b: and eax, 0x7ffff
    rax = t94;

    // 0x180579aa0: imul rax, rax, 0x39
    rax = t95;

    // 0x180579aa4: shr esi, 0x13
    rsi = t96;

    // 0x180579aa7: imul rcx, rsi, 0x1c80000
    rcx = t97;

    // 0x180579aae: add rcx, rax
    rcx = t98;

    // 0x180579ac3: mov r14, r13
    r14 = v4148;

    // 0x180579ae3: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2864;

    // 0x180579ae7: sub rdx, r15
    rdx = t99;

    // 0x180579aea: mov r10, qword ptr [rbp - 0x38]
    r10 = v3214;

    // 0x180579aee: lea rcx, [rdx + r10]
    rcx = t100;

    // 0x180579af2: mov rsi, rdx
    rsi = v4686;

    // 0x180579af5: add rax, rcx
    rax = t101;

    // 0x180579b05: add rdx, rcx
    rdx = t102;

    // 0x180579b08: mov r13, qword ptr [rbp - 0x40]
    r13 = v2836;

    // 0x180579b0c: imul rax, r13
    rax = v4700;

    // 0x180579b10: sub rdx, rax
    rdx = t103;

    // 0x180579b1d: add rcx, rdx
    rcx = t104;

    // 0x180579b2d: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3266;

    // 0x180579b31: add rdx, rdi
    rdx = t105;

    // 0x180579b34: add rdx, rsi
    rdx = t106;

    // 0x180579b37: mov r11, qword ptr [rbp - 0x10]
    r11 = v2950;

    // 0x180579b3f: sub rdx, rax
    rdx = t107;

    // 0x180579b42: sub rdx, rcx
    rdx = v4782;

    // 0x180579b4f: add rsi, rdx
    rsi = t108;

    // 0x180579b52: add r15, qword ptr [rbp - 0x80]
    r15 = t109;

    // 0x180579b56: add r15, rax
    r15 = t110;

    // 0x180579b59: add r15, rcx
    r15 = v4816;

    // 0x180579b5c: mov r9, qword ptr [rbp - 0x18]
    r9 = v3069;

    // 0x180579b64: add r15, rsi
    r15 = v4824;

    // 0x180579b67: mov rcx, r10
    rcx = v4694;

    // 0x180579b7d: mov rsi, rcx
    rsi = v4848;

    // 0x180579b8d: imul rcx, r13
    rcx = v4877;

    // 0x180579bcb: add r12, rdx
    r12 = v4941;

    // 0x180579bd2: sub rax, rdx
    rax = v4949;

    // 0x180579bef: mov rcx, rdi
    rcx = v4758;

    // 0x180579bf2: sub rcx, rax
    rcx = t111;

    // 0x180579bff: add rsi, rcx
    rsi = t112;

    // 0x180579c16: sub rcx, rsi
    rcx = v5040;

    // 0x180579c26: add rsi, rax
    rsi = v5000;

    // 0x180579c3a: mov rdx, r9
    rdx = v4832;

    // 0x180579c3d: add r8, rdi
    r8 = v5076;

    // 0x180579c4a: mov r10, qword ptr [rbp - 0x78]
    r10 = v3401;

    // 0x180579c4e: mov rdi, r10
    rdi = v5100;

    // 0x180579c51: xor rdi, rax
    rdi = v5098;

    // 0x180579c58: mov rcx, rdi
    rcx = v5111;

    // 0x180579c5f: mov rsi, rdi
    rsi = v5111;

    // 0x180579c76: mov r9, r10
    r9 = v5100;

    // 0x180579c79: mov rbx, r10
    rbx = v5100;

    // 0x180579c7c: xor r9, rdi
    r9 = v5147;

    // 0x180579c83: mov rcx, r9
    rcx = v5160;

    // 0x180579c8a: mov r10, r9
    r10 = v5160;

    // 0x180579c9f: mov r11, r10
    r11 = v5200;

    // 0x180579cac: mov rdi, rbx
    rdi = v5151;

    // 0x180579caf: xor rdi, rax
    rdi = v5206;

    // 0x180579cb6: mov rcx, rdi
    rcx = v5217;

    // 0x180579cbd: mov r10, rdi
    r10 = v5217;

    // 0x180579ce8: mov rdi, rbx
    rdi = v5151;

    // 0x180579ceb: xor rdi, rax
    rdi = v5273;

    // 0x180579cf2: mov rcx, rdi
    rcx = v5284;

    // 0x180579cf9: mov r10, rdi
    r10 = v5284;

    // 0x180579d00: shr r10, cl
    r10 = v5299;

    // 0x180579d45: mov r10, rbx
    r10 = v5151;

    // 0x180579d48: xor r10, r9
    r10 = v5388;

    // 0x180579d4f: mov rcx, r10
    rcx = v5399;

    // 0x180579d56: mov r11, r10
    r11 = v5399;

    // 0x180579d7d: mov rbx, rsi
    rbx = v5463;

    // 0x180579d8a: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3279;

    // 0x180579d91: mov r10, rdx
    r10 = v5469;

    // 0x180579d94: xor r10, r9
    r10 = v5467;

    // 0x180579d9b: mov rcx, r10
    rcx = v5480;

    // 0x180579da2: mov rsi, r10
    rsi = v5480;

    // 0x180579dc6: mov r10, rdx
    r10 = v5469;

    // 0x180579dc9: xor r10, r9
    r10 = v5538;

    // 0x180579dd0: mov rcx, r10
    rcx = v5549;

    // 0x180579dd7: mov rdi, r10
    rdi = v5549;

    // 0x180579dde: shr rdi, cl
    rdi = v5564;

    // 0x180579df5: mov r10, rdx
    r10 = v5469;

    // 0x180579df8: xor r10, r9
    r10 = v5596;

    // 0x180579dff: mov rcx, r10
    rcx = v5607;

    // 0x180579e06: mov r11, r10
    r11 = v5607;

    // 0x180579e0d: shr r11, cl
    r11 = v5622;

    // 0x180579e48: sub r9, rax
    r9 = v5685;

    // 0x180579e52: imul r9, rdi
    r9 = v5687;

    // 0x180579e6d: mov r10, rdx
    r10 = v5469;

    // 0x180579e70: xor r10, rdi
    r10 = v5732;

    // 0x180579e77: mov rcx, r10
    rcx = v5743;

    // 0x180579e7e: mov r11, r10
    r11 = v5743;

    // 0x180579ec9: mov rbx, rdi
    rbx = v5838;

    // 0x180579eda: mov r10, rdx
    r10 = v5469;

    // 0x180579edd: xor r10, rdi
    r10 = v5858;

    // 0x180579ee4: mov rcx, r10
    rcx = v5869;

    // 0x180579eeb: mov r11, r10
    r11 = v5869;

    // 0x180579eff: add r9, rax
    r9 = v5708;

    // 0x180579f16: add rax, r9
    rax = v5916;

    // 0x180579f19: mov r15, rax
    r15 = v5946;

    // 0x180579f26: mov r10, rdx
    r10 = v5469;

    // 0x180579f29: xor r10, r9
    r10 = v5956;

    // 0x180579f30: mov rcx, r10
    rcx = v5967;

    // 0x180579f37: mov rsi, r10
    rsi = v5967;

    // 0x180579f4b: mov rbx, rdx
    rbx = v5469;

    // 0x180579f4e: xor rbx, r11
    rbx = v5996;

    // 0x180579f55: mov rcx, rbx
    rcx = v6007;

    // 0x180579f5c: mov rax, rbx
    rax = v6007;

    // 0x180579f8e: mov r9, rdx
    r9 = v5469;

    // 0x180579f91: xor r9, rsi
    r9 = v6074;

    // 0x180579f98: mov rcx, r9
    rcx = v6085;

    // 0x180579f9f: mov r11, r9
    r11 = v6085;

    // 0x180579fc0: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2950;

    // 0x180579fd6: mov r13, r15
    r13 = v5954;

    // 0x180579ffb: mov r11, rdx
    r11 = v5469;

    // 0x180579ffe: mov r10, rdx
    r10 = v5469;

    // 0x18057a001: xor r10, rsi
    r10 = v6201;

    // 0x18057a008: mov rcx, r10
    rcx = v6214;

    // 0x18057a00f: mov r15, r10
    r15 = v6214;

    // 0x18057a019: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4961;

    // 0x18057a04f: mov r10, rdx
    r10 = v6307;

    // 0x18057a060: mov rsi, r11
    rsi = v6203;

    // 0x18057a063: xor rsi, rdx
    rsi = v6327;

    // 0x18057a06a: mov rcx, rsi
    rcx = v6338;

    // 0x18057a071: mov rdi, rsi
    rdi = v6338;

    // 0x18057a089: mov rax, rdi
    rax = v6378;

    // 0x18057a096: sub rax, r9
    rax = v6398;

    // 0x18057a0b0: mov r11, qword ptr [rbp - 0x20]
    r11 = v4322;

    // 0x18057a0b4: mov r8, r11
    r8 = v6437;

    // 0x18057a0b7: xor r8, rax
    r8 = t113;

    // 0x18057a0ba: imul r8, rax
    r8 = t114;

    // 0x18057a0be: mov rcx, r8
    rcx = v6448;

    // 0x18057a0c1: shr rcx, 0x3c
    rcx = t115;

    // 0x18057a0c5: mov rdx, r8
    rdx = v6448;

    // 0x18057a0c8: shr rdx, 0x20
    rdx = t116;

    // 0x18057a0cc: shr rdx, cl
    rdx = t117;

    // 0x18057a0cf: xor rdx, r8
    rdx = t118;

    // 0x18057a0dc: mov r15, r11
    r15 = v6437;

    // 0x18057a0df: xor r15, rbx
    r15 = t119;

    // 0x18057a0e2: imul r15, rbx
    r15 = t120;

    // 0x18057a0e6: mov rcx, r15
    rcx = v6495;

    // 0x18057a0e9: shr rcx, 0x3c
    rcx = t121;

    // 0x18057a0ed: mov r8, r15
    r8 = v6495;

    // 0x18057a0f0: shr r8, 0x20
    r8 = t122;

    // 0x18057a0f4: shr r8, cl
    r8 = t123;

    // 0x18057a0f7: imul rdx, rax
    rdx = t124;

    // 0x18057a0fb: xor r8, r15
    r8 = t125;

    // 0x18057a0fe: imul r8, rbx
    r8 = t126;

    // 0x18057a102: xor r8, rdx
    r8 = t127;

    // 0x18057a10f: mov rbx, r11
    rbx = v6437;

    // 0x18057a112: xor rbx, rax
    rbx = t128;

    // 0x18057a115: imul rbx, rax
    rbx = t129;

    // 0x18057a119: mov rcx, rbx
    rcx = v6557;

    // 0x18057a11c: shr rcx, 0x3c
    rcx = t130;

    // 0x18057a120: mov r15, rbx
    r15 = v6557;

    // 0x18057a123: shr r15, 0x20
    r15 = t131;

    // 0x18057a127: shr r15, cl
    r15 = t132;

    // 0x18057a134: xor rcx, r8
    rcx = t133;

    // 0x18057a137: xor r15, rbx
    r15 = t134;

    // 0x18057a13a: imul r15, rax
    r15 = t135;

    // 0x18057a13e: xor r15, rdx
    r15 = t136;

    // 0x18057a14b: xor r8, r15
    r8 = t137;

    // 0x18057a152: mov rax, r14
    rax = v4656;

    // 0x18057a15d: mov r15, qword ptr [rbp - 0x18]
    r15 = v3069;

    // 0x18057a168: add r12, r13
    r12 = v6162;

    // 0x18057a187: or r8, rcx
    r8 = t138;

    // 0x18057a18a: sete bl
    rbx = t139;

    // 0x18057a197: mov rax, r11
    rax = v6437;

    // 0x18057a19a: xor rax, r8
    rax = t140;

    // 0x18057a19d: imul rax, r8
    rax = t141;

    // 0x18057a1a1: mov rcx, rax
    rcx = v6705;

    // 0x18057a1a4: shr rcx, 0x3c
    rcx = t142;

    // 0x18057a1a8: mov r14, rax
    r14 = v6705;

    // 0x18057a1ab: shr r14, 0x20
    r14 = t143;

    // 0x18057a1af: shr r14, cl
    r14 = t144;

    // 0x18057a1b5: xor r14, rax
    r14 = t145;

    // 0x18057a1b8: imul r14, r8
    r14 = t146;

    // 0x18057a1bc: xor r14, rdx
    r14 = t147;

    // 0x18057a1cf: sete r15b
    r15 = t148;

    // 0x18057a1dd: xor r11, rax
    r11 = t149;

    // 0x18057a1e0: imul r11, rax
    r11 = t150;

    // 0x18057a1e4: mov rcx, r11
    rcx = v6787;

    // 0x18057a1e7: shr rcx, 0x3c
    rcx = t151;

    // 0x18057a1eb: mov r14, r11
    r14 = v6787;

    // 0x18057a1ee: shr r14, 0x20
    r14 = t152;

    // 0x18057a1f2: shr r14, cl
    r14 = t153;

    // 0x18057a1fb: xor r14, r11
    r14 = t154;

    // 0x18057a1fe: imul r14, rax
    r14 = t155;

    // 0x18057a202: xor r14, rdx
    r14 = t156;

    // 0x18057a205: sub r14, qword ptr [rbp - 0xa0]
    r14 = t157;

    // 0x18057a20c: sub r14, r9
    r14 = v6843;

    // 0x18057a20f: sub r14, rdi
    r14 = v6851;

    // 0x18057a212: sub r14, r13
    r14 = v6859;

    // 0x18057a21f: add rax, r14
    rax = t158;

    // 0x18057a229: add r12, r13
    r12 = v6885;

    // 0x18057a23d: add rcx, rax
    rcx = v6903;

    // 0x18057a244: mov rax, qword ptr [rbp - 0xd8]
    rax = v3149;

    // 0x18057a24b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3266;

    // 0x18057a24f: sub rcx, rax
    rcx = t159;

    // 0x18057a252: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5838;

    // 0x18057a256: or rdi, qword ptr [rbp - 0x38]
    rdi = v5695;

    // 0x18057a25a: mov rdx, rdi
    rdx = v6948;

    // 0x18057a25d: mov r8, rdi
    r8 = v6948;

    // 0x18057a264: imul rdx, rcx
    rdx = v6938;

    // 0x18057a268: mov r12, qword ptr [rbp - 0x10]
    r12 = v6307;

    // 0x18057a26c: mov r11, r12
    r11 = v6974;

    // 0x18057a26f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6164;

    // 0x18057a273: or r11, rdi
    r11 = v6978;

    // 0x18057a276: mov r9, qword ptr [rbp - 0x80]
    r9 = v2792;

    // 0x18057a27a: sub r9, rax
    r9 = t160;

    // 0x18057a27d: sub r9, rdx
    r9 = t161;

    // 0x18057a284: add r9, rdx
    r9 = v6970;

    // 0x18057a287: add rax, r9
    rax = t162;

    // 0x18057a28a: sub rcx, r9
    rcx = t163;

    // 0x18057a291: add rax, rcx
    rax = v7017;

    // 0x18057a294: add rcx, r9
    rcx = v7009;

    // 0x18057a297: neg rcx
    rcx = t164;

    // 0x18057a29e: add rcx, rax
    rcx = v7037;

    // 0x18057a2ab: mov al, byte ptr [rbp - 3]
    rax = t165;

    // 0x18057a2ae: mov edx, eax
    rdx = t166;

    // 0x18057a2b0: or dl, sil
    rdx = t167;

    // 0x18057a2ba: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3175;

    // 0x18057a2c1: mov r10, qword ptr [rbp - 0x28]
    r10 = v5774;

    // 0x18057a2c5: sub r14, r10
    r14 = v7119;

    // 0x18057a2c8: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5814;

    // 0x18057a2d6: setne dl
    rdx = t168;

    // 0x18057a2d9: or dl, al
    rdx = t168;

    // 0x18057a2db: and dl, sil
    rdx = t169;

    // 0x18057a2f4: mov r13, qword ptr [rbp - 0x100]
    r13 = v2974;

    // 0x18057a2fb: mov rbx, r13
    rbx = v7187;

    // 0x18057a2fe: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3188;

    // 0x18057a305: sub rbx, rcx
    rbx = t170;

    // 0x18057a308: imul rbx, r8
    rbx = v7193;

    // 0x18057a30c: add rcx, rbx
    rcx = t171;

    // 0x18057a319: mov r12, qword ptr [rbp - 0xf8]
    r12 = v3253;

    // 0x18057a324: sub r12, rcx
    r12 = t172;

    // 0x18057a32b: sub r14, rcx
    r14 = t173;

    // 0x18057a32e: sub r14, r12
    r14 = v7233;

    // 0x18057a331: mov rax, qword ptr [rbp - 0x68]
    rax = v4223;

    // 0x18057a335: sub rax, rcx
    rax = t174;

    // 0x18057a338: sub rax, r12
    rax = v7251;

    // 0x18057a33b: add rbx, r12
    rbx = v7201;

    // 0x18057a33e: add r12, rcx
    r12 = v7205;

    // 0x18057a341: mov r8, qword ptr [rbp - 0x10]
    r8 = v6307;

    // 0x18057a349: sub rax, r14
    rax = v7259;

    // 0x18057a34c: add rbx, r14
    rbx = v7267;

    // 0x18057a34f: add r12, r14
    r12 = v7275;

    // 0x18057a352: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6668;

    // 0x18057a35d: add rbx, rax
    rbx = v7297;

    // 0x18057a360: add r12, rax
    r12 = v7305;

    // 0x18057a363: neg rbx
    rbx = t175;

    // 0x18057a36a: add r12, rbx
    r12 = v7327;

    // 0x18057a36d: add r9, r10
    r9 = v7121;

    // 0x18057a370: mov r14, qword ptr [rbp - 0x110]
    r14 = v3201;

    // 0x18057a377: mov rax, qword ptr [rbp - 0x108]
    rax = v3227;

    // 0x18057a37e: sub rax, r14
    rax = t176;

    // 0x18057a381: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v6283;

    // 0x18057a38f: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v2673;

    // 0x18057a396: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6915;

    // 0x18057a39d: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7065;

    // 0x18057a3b0: mov r12, rbx
    r12 = v7384;

    // 0x18057a3ca: add r9, r14
    r9 = v7363;

    // 0x18057a3df: mov rax, qword ptr [rbp - 0x78]
    rax = v3401;

    // 0x18057a3f5: add rsi, r13
    rsi = v7187;

    // 0x18057a3f8: or r11, rcx
    r11 = v7313;

    // 0x18057a3fb: mov r9, r11
    r9 = v7513;

    // 0x18057a3fe: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6948;

    // 0x18057a402: or r9, rdi
    r9 = v7522;

    // 0x18057a405: or r9, r15
    r9 = v7524;

    // 0x18057a408: mov r14, qword ptr [rbp - 0xd0]
    r14 = v5509;

    // 0x18057a40f: or r9, r14
    r9 = v7531;

    // 0x18057a412: imul r9, rsi
    r9 = v7505;

    // 0x18057a416: add r9, rdx
    r9 = v7547;

    // 0x18057a42b: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4101;

    // 0x18057a42f: imul rdx, rsi
    rdx = t177;

    // 0x18057a433: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3279;

    // 0x18057a43a: sub rsi, rbx
    rsi = v7572;

    // 0x18057a43d: mov r10, qword ptr [rbp - 0x40]
    r10 = v6164;

    // 0x18057a445: add rbx, rsi
    rbx = v7590;

    // 0x18057a448: sub rdx, rbx
    rdx = v7574;

    // 0x18057a44f: mov r9d, dword ptr [rbp - 0x60]
    r9 = t178;

    // 0x18057a453: sub r9, rbx
    r9 = v7615;

    // 0x18057a456: add rbx, rdx
    rbx = v7610;

    // 0x18057a459: sub r9, rdx
    r9 = v7617;

    // 0x18057a45c: add rdx, rsi
    rdx = v7590;

    // 0x18057a463: mov r8, rcx
    r8 = v7313;

    // 0x18057a466: add rbx, r9
    rbx = v7649;

    // 0x18057a469: add rdx, r9
    rdx = v7649;

    // 0x18057a473: add rdx, rbx
    rdx = v7655;

    // 0x18057a48f: add r9, qword ptr [rbp - 0x80]
    r9 = t179;

    // 0x18057a4a1: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3292;

    // 0x18057a4a8: mov rax, qword ptr [rbp - 0x28]
    rax = v5774;

    // 0x18057a4ac: sub rcx, rax
    rcx = v7729;

    // 0x18057a4d3: sub r9, rax
    r9 = v7711;

    // 0x18057a4d6: sub r9, r14
    r9 = v7761;

    // 0x18057a4e3: add r13, r9
    r13 = t180;

    // 0x18057a4e6: imul r13, rdi
    r13 = v7779;

    // 0x18057a4ea: add rax, r14
    rax = v7757;

    // 0x18057a4ed: sub rcx, r14
    rcx = v7733;

    // 0x18057a4f0: add rax, r13
    rax = v7787;

    // 0x18057a4f3: sub rcx, r13
    rcx = t181;

    // 0x18057a4f6: or r11, r15
    r11 = v6818;

    // 0x18057a4fd: add rcx, rax
    rcx = v7807;

    // 0x18057a508: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6378;

    // 0x18057a50c: sub rcx, rbx
    rcx = v7853;

    // 0x18057a51c: add rbx, qword ptr [rbp - 0x98]
    rbx = v3134;

    // 0x18057a530: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6307;

    // 0x18057a538: add rdi, rax
    rdi = v7883;

    // 0x18057a543: add rdx, qword ptr [rbp - 0x120]
    rdx = v3162;

    // 0x18057a554: add rax, rsi
    rax = v7924;

    // 0x18057a557: imul rax, qword ptr [rbp - 0x38]
    rax = v7926;

    // 0x18057a571: sub rsi, rdi
    rsi = v7938;

    // 0x18057a585: sub rsi, r9
    rsi = v7960;

    // 0x18057a599: sub rsi, r10
    rsi = v7982;

    // 0x18057a5ad: sub rsi, r11
    rsi = v8004;

    // 0x18057a5c4: add rax, rdi
    rax = v8048;

    // 0x18057a5c7: add rax, r9
    rax = v8056;

    // 0x18057a5ca: add rax, r10
    rax = v8064;

    // 0x18057a5cd: add rax, r11
    rax = v8072;

    // 0x18057a5d0: add rax, rbx
    rax = v8080;

    // 0x18057a5eb: pop rbp
    rbp = v2057;

    // 0x1803ca7e9: mov rsp, r12
    rsp = v7434;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7399;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7355;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7347;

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
    r9 = v7472;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7551;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7683;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7834;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v8146;

    // 0x180019c53: mov rbp, rdx
    rbp = v8156;

    // 0x180019c56: mov rsi, rcx
    rsi = v8154;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v5090;

    // 0x180019c6b: mov rdi, r9
    rdi = v8168;

    // 0x180019c6e: imul rdi, rdx
    rdi = t182;

    // 0x180019c72: mov r8, rdi
    r8 = v8334;

    // 0x180019c75: shr r8, 0x20
    r8 = t183;

    // 0x180019c79: mov rcx, rdi
    rcx = v8334;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t184;

    // 0x180019c80: shr r8, cl
    r8 = t185;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v8373;

    // 0x180019c97: sub rcx, r12
    rcx = v8375;

    // 0x180019ca3: xor rdi, r8
    rdi = t186;

    // 0x180019ca6: imul rdi, rdx
    rdi = t187;

    // 0x180019caa: xor rdi, r9
    rdi = t188;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v8371;

    // 0x180019cb8: sub rcx, r13
    rcx = v8425;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v8328;

    // 0x180019cc4: sub rax, r13
    rax = v8373;

    // 0x180019cd1: imul rcx, rdi
    rcx = t189;

    // 0x180019cdf: xor r15, rcx
    r15 = t190;

    // 0x180019ce7: mov rbp, rax
    rbp = v8448;

    // 0x180019cea: mov ecx, r15d
    rcx = t191;

    // 0x180019cfa: imul rcx, rdi
    rcx = t192;

    // 0x180019d08: xor rdx, rcx
    rdx = t193;

    // 0x180019d0b: mov rcx, rdx
    rcx = v8502;

    // 0x180019d0e: xor rcx, rbp
    rcx = v8509;

    // 0x180019d11: add rbp, rax
    rbp = v8448;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v8446;

    // 0x180019d23: cmova rbp, rdx
    rbp = t194;

    // 0x180019d31: imul rax, rdi
    rax = t195;

    // 0x180019d44: xor rcx, r9
    rcx = t196;

    // 0x180019d47: xor rcx, rax
    rcx = t197;

    // 0x180019d54: imul rax, rdi
    rax = t198;

    // 0x180019d5f: sub r8, rax
    r8 = t199;

    // 0x180019d62: mov rdx, rbp
    rdx = v8555;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t200;
    *(uint8_t*)0x7fff001fee4e = t201;
    *(uint8_t*)0x7fff001fee4d = t202;
    *(uint8_t*)0x7fff001fee4c = t203;
    *(uint8_t*)0x7fff001fee4b = t204;
    *(uint8_t*)0x7fff001fee4a = t205;
    *(uint8_t*)0x7fff001fee49 = t206;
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
    *(uint8_t*)0x7fff001fee7f = t207;
    *(uint8_t*)0x7fff001fee7e = t208;
    *(uint8_t*)0x7fff001fee7d = t209;
    *(uint8_t*)0x7fff001fee7c = t210;
    *(uint8_t*)0x7fff001fee7b = t211;
    *(uint8_t*)0x7fff001fee7a = t212;
    *(uint8_t*)0x7fff001fee79 = t213;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t214;
    *(uint8_t*)0x7fff001fee26 = t215;
    *(uint8_t*)0x7fff001fee25 = t216;
    *(uint8_t*)0x7fff001fee24 = t217;
    *(uint8_t*)0x7fff001fee23 = t218;
    *(uint8_t*)0x7fff001fee22 = t219;
    *(uint8_t*)0x7fff001fee21 = t220;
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
    *(uint8_t*)0x7fff001feebf = t221;
    *(uint8_t*)0x7fff001feebe = t222;
    *(uint8_t*)0x7fff001feebd = t223;
    *(uint8_t*)0x7fff001feebc = t224;
    *(uint8_t*)0x7fff001feebb = t225;
    *(uint8_t*)0x7fff001feeba = t226;
    *(uint8_t*)0x7fff001feeb9 = t227;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t228;
    *(uint8_t*)0x7fff001feec6 = t229;
    *(uint8_t*)0x7fff001feec5 = t230;
    *(uint8_t*)0x7fff001feec4 = t231;
    *(uint8_t*)0x7fff001feec3 = t232;
    *(uint8_t*)0x7fff001feec2 = t233;
    *(uint8_t*)0x7fff001feec1 = t234;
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
    *(uint8_t*)0x7fff001feee7 = t235;
    *(uint8_t*)0x7fff001feee6 = t236;
    *(uint8_t*)0x7fff001feee5 = t237;
    *(uint8_t*)0x7fff001feee4 = t238;
    *(uint8_t*)0x7fff001feee3 = t239;
    *(uint8_t*)0x7fff001feee2 = t240;
    *(uint8_t*)0x7fff001feee1 = t241;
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
    *(uint8_t*)0x7fff001feeff = t242;
    *(uint8_t*)0x7fff001feefe = t243;
    *(uint8_t*)0x7fff001feefd = t244;
    *(uint8_t*)0x7fff001feefc = t245;
    *(uint8_t*)0x7fff001feefb = t246;
    *(uint8_t*)0x7fff001feefa = t247;
    *(uint8_t*)0x7fff001feef9 = t248;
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
    *(uint8_t*)0x7fff001fef0f = t249;
    *(uint8_t*)0x7fff001fef0e = t250;
    *(uint8_t*)0x7fff001fef0d = t251;
    *(uint8_t*)0x7fff001fef0c = t252;
    *(uint8_t*)0x7fff001fef0b = t253;
    *(uint8_t*)0x7fff001fef0a = t254;
    *(uint8_t*)0x7fff001fef09 = t255;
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
    *(uint8_t*)0x7fff001fef37 = t256;
    *(uint8_t*)0x7fff001fef36 = t257;
    *(uint8_t*)0x7fff001fef35 = t258;
    *(uint8_t*)0x7fff001fef34 = t259;
    *(uint8_t*)0x7fff001fef33 = t260;
    *(uint8_t*)0x7fff001fef32 = t261;
    *(uint8_t*)0x7fff001fef31 = t262;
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
    *(uint8_t*)0x7fff001fef67 = t263;
    *(uint8_t*)0x7fff001fef66 = t264;
    *(uint8_t*)0x7fff001fef65 = t265;
    *(uint8_t*)0x7fff001fef64 = t266;
    *(uint8_t*)0x7fff001fef63 = t267;
    *(uint8_t*)0x7fff001fef62 = t268;
    *(uint8_t*)0x7fff001fef61 = t269;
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
    *(uint8_t*)0x7fff001fef7f = t270;
    *(uint8_t*)0x7fff001fef7e = t271;
    *(uint8_t*)0x7fff001fef7d = t272;
    *(uint8_t*)0x7fff001fef7c = t273;
    *(uint8_t*)0x7fff001fef7b = t274;
    *(uint8_t*)0x7fff001fef7a = t275;
    *(uint8_t*)0x7fff001fef79 = t276;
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
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t277;
    *(uint8_t*)0x7fff001fefbe = t278;
    *(uint8_t*)0x7fff001fefbd = t279;
    *(uint8_t*)0x7fff001fefbc = t280;
    *(uint8_t*)0x7fff001fefbb = t281;
    *(uint8_t*)0x7fff001fefba = t282;
    *(uint8_t*)0x7fff001fefb9 = t283;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803dbd31: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c80453: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c80464: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180579579: push rbp
    *(uint8_t*)0x7fff001fee37 = t277;
    *(uint8_t*)0x7fff001fee36 = t278;
    *(uint8_t*)0x7fff001fee35 = t279;
    *(uint8_t*)0x7fff001fee34 = t280;
    *(uint8_t*)0x7fff001fee33 = t281;
    *(uint8_t*)0x7fff001fee32 = t282;
    *(uint8_t*)0x7fff001fee31 = t283;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805795ab: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x25c49458aa527cd3;

    // 0x1805795ae: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1805795be: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x25c49458aa527cd4;

    // 0x1805795c5: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2836;

    // 0x1805795cf: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t284;
    *(uint8_t*)0x7fff001fedb6 = t285;
    *(uint8_t*)0x7fff001fedb5 = t286;
    *(uint8_t*)0x7fff001fedb4 = t287;
    *(uint8_t*)0x7fff001fedb3 = t288;
    *(uint8_t*)0x7fff001fedb2 = t289;
    *(uint8_t*)0x7fff001fedb1 = t290;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x1805795d6: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t291;
    *(uint8_t*)0x7fff001fedde = t292;
    *(uint8_t*)0x7fff001feddd = t293;
    *(uint8_t*)0x7fff001feddc = t294;
    *(uint8_t*)0x7fff001feddb = t295;
    *(uint8_t*)0x7fff001fedda = t296;
    *(uint8_t*)0x7fff001fedd9 = t297;
    *(uint64_t*)0x7fff001fedd8 = v2864;

    // 0x180579605: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xdb83c0811c70c9cd;

    // 0x18057960b: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x18057961b: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xdb83c0811c70c9ce;

    // 0x180579625: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2950;

    // 0x18057963e: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t298;
    *(uint8_t*)0x7fff001fed36 = t299;
    *(uint8_t*)0x7fff001fed35 = t300;
    *(uint8_t*)0x7fff001fed34 = t301;
    *(uint8_t*)0x7fff001fed33 = t302;
    *(uint8_t*)0x7fff001fed32 = t303;
    *(uint8_t*)0x7fff001fed31 = t304;
    *(uint64_t*)0x7fff001fed30 = v2974;

    // 0x180579669: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xc13c54ea0c82b613;

    // 0x18057966c: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18057967d: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xc13c54ea0c82b614;

    // 0x180579683: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x71;
    *(uint8_t*)0x7fff001fedae = 0x2a;
    *(uint8_t*)0x7fff001fedad = 0xdd;
    *(uint8_t*)0x7fff001fedac = 0x15;
    *(uint8_t*)0x7fff001fedab = 0xfe;
    *(uint8_t*)0x7fff001fedaa = 0x57;
    *(uint8_t*)0x7fff001feda9 = 0x19;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x1805796a1: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3069;

    // 0x1805796ac: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xbc;
    *(uint8_t*)0x7fff001fed9e = 0x4;
    *(uint8_t*)0x7fff001fed9d = 0x42;
    *(uint8_t*)0x7fff001fed9c = 0xce;
    *(uint8_t*)0x7fff001fed9b = 0x51;
    *(uint8_t*)0x7fff001fed9a = 0x5b;
    *(uint8_t*)0x7fff001fed99 = 0x5f;
    *(uint64_t*)0x7fff001fed98 = v3134;

    // 0x1805796bd: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t305;
    *(uint8_t*)0x7fff001fed5e = t306;
    *(uint8_t*)0x7fff001fed5d = t307;
    *(uint8_t*)0x7fff001fed5c = t308;
    *(uint8_t*)0x7fff001fed5b = t309;
    *(uint8_t*)0x7fff001fed5a = t310;
    *(uint8_t*)0x7fff001fed59 = t311;
    *(uint64_t*)0x7fff001fed58 = v3149;

    // 0x1805796c9: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v3162;

    // 0x1805796d5: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t312;
    *(uint8_t*)0x7fff001fed4e = t313;
    *(uint8_t*)0x7fff001fed4d = t314;
    *(uint8_t*)0x7fff001fed4c = t315;
    *(uint8_t*)0x7fff001fed4b = t316;
    *(uint8_t*)0x7fff001fed4a = t317;
    *(uint8_t*)0x7fff001fed49 = t318;
    *(uint64_t*)0x7fff001fed48 = v3175;

    // 0x1805796e4: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t319;
    *(uint8_t*)0x7fff001fed46 = t320;
    *(uint8_t*)0x7fff001fed45 = t321;
    *(uint8_t*)0x7fff001fed44 = t322;
    *(uint8_t*)0x7fff001fed43 = t323;
    *(uint8_t*)0x7fff001fed42 = t324;
    *(uint8_t*)0x7fff001fed41 = t325;
    *(uint64_t*)0x7fff001fed40 = v3188;

    // 0x1805796f3: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t326;
    *(uint8_t*)0x7fff001fed26 = t327;
    *(uint8_t*)0x7fff001fed25 = t328;
    *(uint8_t*)0x7fff001fed24 = t329;
    *(uint8_t*)0x7fff001fed23 = t330;
    *(uint8_t*)0x7fff001fed22 = t331;
    *(uint8_t*)0x7fff001fed21 = t332;
    *(uint64_t*)0x7fff001fed20 = v3201;

    // 0x180579702: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3214;

    // 0x18057970e: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t333;
    *(uint8_t*)0x7fff001fed2e = t334;
    *(uint8_t*)0x7fff001fed2d = t335;
    *(uint8_t*)0x7fff001fed2c = t336;
    *(uint8_t*)0x7fff001fed2b = t337;
    *(uint8_t*)0x7fff001fed2a = t338;
    *(uint8_t*)0x7fff001fed29 = t339;
    *(uint64_t*)0x7fff001fed28 = v3227;

    // 0x18057971d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t340;
    *(uint8_t*)0x7fff001fedce = t341;
    *(uint8_t*)0x7fff001fedcd = t342;
    *(uint8_t*)0x7fff001fedcc = t343;
    *(uint8_t*)0x7fff001fedcb = t344;
    *(uint8_t*)0x7fff001fedca = t345;
    *(uint8_t*)0x7fff001fedc9 = t346;
    *(uint64_t*)0x7fff001fedc8 = v3240;

    // 0x180579729: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v3253;

    // 0x180579738: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t347;
    *(uint8_t*)0x7fff001fedee = t348;
    *(uint8_t*)0x7fff001feded = t349;
    *(uint8_t*)0x7fff001fedec = t350;
    *(uint8_t*)0x7fff001fedeb = t351;
    *(uint8_t*)0x7fff001fedea = t352;
    *(uint8_t*)0x7fff001fede9 = t353;
    *(uint64_t*)0x7fff001fede8 = v3266;

    // 0x180579744: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3279;

    // 0x180579753: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t354;
    *(uint8_t*)0x7fff001fed1e = t355;
    *(uint8_t*)0x7fff001fed1d = t356;
    *(uint8_t*)0x7fff001fed1c = t357;
    *(uint8_t*)0x7fff001fed1b = t358;
    *(uint8_t*)0x7fff001fed1a = t359;
    *(uint8_t*)0x7fff001fed19 = t360;
    *(uint64_t*)0x7fff001fed18 = v3292;

    // 0x18057978b: mov ecx, ebx
    *(bytes<0>*)<sym> = t361;

    // 0x18057979a: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3362;

    // 0x1805797a5: lea r14d, [rdx + r11]
    *(bytes<0>*)<sym> = t362;

    // 0x1805797c8: mov edi, r11d
    *(bytes<0>*)<sym> = t362;

    // 0x1805797cb: and edi, r8d
    *(bytes<0>*)<sym> = t363;

    // 0x1805797ce: and eax, r8d
    *(bytes<0>*)<sym> = t364;

    // 0x1805797d1: and r14d, r8d
    *(bytes<0>*)<sym> = t364;

    // 0x1805797e2: lea r9d, [rcx + rdx]
    *(bytes<0>*)<sym> = t365;

    // 0x1805797e6: and edx, r8d
    *(bytes<0>*)<sym> = t366;

    // 0x1805797e9: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x1805797f3: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805797fb: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180579802: mov dword ptr [rbp - 0x28], edi
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x18057981b: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3401;

    // 0x18057982f: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3619;

    // 0x180579833: and r10d, r8d
    *(bytes<0>*)<sym> = t367;

    // 0x180579839: and r9d, r8d
    *(bytes<0>*)<sym> = t367;

    // 0x180579843: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3657;

    // 0x18057984e: add eax, r15d
    *(bytes<0>*)<sym> = t368;

    // 0x180579851: and r15d, r8d
    *(bytes<0>*)<sym> = t369;

    // 0x180579857: cmp edx, r10d
    *(bytes<0>*)<sym> = t370;

    // 0x18057985e: mov dword ptr [rbp - 0x20], r12d
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x180579867: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180579876: or edx, r13d
    *(bytes<0>*)<sym> = t371;

    // 0x18057987c: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18057988c: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805798a9: add eax, edx
    *(bytes<0>*)<sym> = t372;

    // 0x1805798ae: and r10d, r8d
    *(bytes<0>*)<sym> = t373;

    // 0x1805798b6: and r8d, eax
    *(bytes<0>*)<sym> = t374;

    // 0x1805798d2: xor eax, r14d
    *(bytes<0>*)<sym> = t375;

    // 0x1805798e3: cmp r15d, r10d
    *(bytes<0>*)<sym> = t376;

    // 0x1805798f3: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t377;

    // 0x180579904: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180579915: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180579925: movzx eax, dl
    *(bytes<0>*)<sym> = t378;
    *(bytes<0>*)<sym> = t379;

    // 0x180579934: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t380;
    *(uint8_t*)0x7fff001fedc6 = t381;
    *(uint8_t*)0x7fff001fedc5 = t382;
    *(uint8_t*)0x7fff001fedc4 = t383;
    *(uint8_t*)0x7fff001fedc3 = t384;
    *(uint8_t*)0x7fff001fedc2 = t385;
    *(uint8_t*)0x7fff001fedc1 = t386;
    *(uint64_t*)0x7fff001fedc0 = v4101;

    // 0x180579946: mov qword ptr [rax + rcx], r9
    *(uint8_t*)0x7fff001fed0f = t380;
    *(uint8_t*)0x7fff001fed0e = t381;
    *(uint8_t*)0x7fff001fed0d = t382;
    *(uint8_t*)0x7fff001fed0c = t383;
    *(uint8_t*)0x7fff001fed0b = t384;
    *(uint8_t*)0x7fff001fed0a = t385;
    *(uint8_t*)0x7fff001fed09 = t386;
    *(uint64_t*)0x7fff001fed08 = v4101;

    // 0x1805799ba: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x9d;
    *(uint8_t*)0x7fff001fedce = 0xdc;
    *(uint8_t*)0x7fff001fedcd = 0x85;
    *(uint8_t*)0x7fff001fedcc = 0xfa;
    *(uint8_t*)0x7fff001fedcb = 0x5c;
    *(uint8_t*)0x7fff001fedca = 0x6b;
    *(uint8_t*)0x7fff001fedc9 = 0xb8;
    *(uint64_t*)0x7fff001fedc8 = v4223;

    // 0x1805799c6: mov eax, dword ptr [rcx + r12]
    *(bytes<0>*)<sym> = t387;

    // 0x1805799ce: mov r10d, dword ptr [rdx + r12]
    *(bytes<0>*)<sym> = t387;

    // 0x1805799ee: and r9d, r8d
    *(bytes<0>*)<sym> = t388;

    // 0x1805799f4: neg r15d
    *(bytes<0>*)<sym> = t389;

    // 0x180579a05: shr esi, 0xd
    *(bytes<0>*)<sym> = t390;

    // 0x180579a0b: and r10d, r8d
    *(bytes<0>*)<sym> = t391;

    // 0x180579a13: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t392;
    *(uint8_t*)0x7fff001fee16 = t393;
    *(uint8_t*)0x7fff001fee15 = t394;
    *(uint8_t*)0x7fff001fee14 = t395;
    *(uint8_t*)0x7fff001fee13 = t384;
    *(uint8_t*)0x7fff001fee12 = t385;
    *(uint8_t*)0x7fff001fee11 = t386;
    *(uint64_t*)0x7fff001fee10 = v4322;

    // 0x180579a17: shr ebx, 0xd
    *(bytes<0>*)<sym> = t396;

    // 0x180579a1c: cmp r9w, r11w
    *(bytes<0>*)<sym> = t397;

    // 0x180579a27: test r15d, 0x1fff
    *(bytes<0>*)<sym> = t398;

    // 0x180579a32: add ebx, r9d
    *(bytes<0>*)<sym> = t399;

    // 0x180579a35: mov r15d, edi
    *(bytes<0>*)<sym> = t400;

    // 0x180579a38: sub r15d, ebx
    *(bytes<0>*)<sym> = t401;

    // 0x180579a3b: add esi, r15d
    *(bytes<0>*)<sym> = t402;

    // 0x180579a3e: and r8d, esi
    *(bytes<0>*)<sym> = t403;

    // 0x180579a41: shl esi, 0xd
    *(bytes<0>*)<sym> = t404;

    // 0x180579a47: neg ebx
    *(bytes<0>*)<sym> = t405;

    // 0x180579a49: shr eax, 0x1a
    *(bytes<0>*)<sym> = t406;

    // 0x180579a4f: shr r11d, 0x1a
    *(bytes<0>*)<sym> = t407;

    // 0x180579a53: cmp r10w, r8w
    *(bytes<0>*)<sym> = t408;

    // 0x180579a5b: test r15d, 0x1fff
    *(bytes<0>*)<sym> = t409;

    // 0x180579a6c: test ebx, 0x1fff
    *(bytes<0>*)<sym> = t410;

    // 0x180579a88: movzx eax, dil
    *(bytes<0>*)<sym> = t411;
    *(bytes<0>*)<sym> = t412;

    // 0x180579a8c: shl eax, 0x1a
    *(bytes<0>*)<sym> = t413;

    // 0x180579a8f: and esi, 0x3ffffff
    *(bytes<0>*)<sym> = t414;

    // 0x180579a95: or esi, eax
    *(bytes<0>*)<sym> = t415;

    // 0x180579a97: shr esi, cl
    *(bytes<0>*)<sym> = t416;

    // 0x180579a9b: and eax, 0x7ffff
    *(bytes<0>*)<sym> = t417;

    // 0x180579aa4: shr esi, 0x13
    *(bytes<0>*)<sym> = t418;

    // 0x180579ab1: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t419;
    *(uint8_t*)0x7fff001fedd6 = t420;
    *(uint8_t*)0x7fff001fedd5 = t421;
    *(uint8_t*)0x7fff001fedd4 = t422;
    *(uint8_t*)0x7fff001fedd3 = t423;
    *(uint8_t*)0x7fff001fedd2 = t424;
    *(uint8_t*)0x7fff001fedd1 = t425;
    *(uint64_t*)0x7fff001fedd0 = v4631;

    // 0x180579bce: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v4961;

    // 0x180579d21: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0xc7;
    *(uint8_t*)0x7fff001fedde = 0x6e;
    *(uint8_t*)0x7fff001feddd = 0x7b;
    *(uint8_t*)0x7fff001feddc = 0x5f;
    *(uint8_t*)0x7fff001feddb = 0x14;
    *(uint8_t*)0x7fff001fedda = 0xb7;
    *(uint8_t*)0x7fff001fedd9 = 0x8b;
    *(uint64_t*)0x7fff001fedd8 = v5344;

    // 0x180579d76: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf93b995a2fd9b70a;

    // 0x180579dae: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5509;

    // 0x180579e4e: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5695;

    // 0x180579e59: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x77;
    *(uint8_t*)0x7fff001fed6e = 0xd5;
    *(uint8_t*)0x7fff001fed6d = 0xbf;
    *(uint8_t*)0x7fff001fed6c = 0xdf;
    *(uint8_t*)0x7fff001fed6b = 0xfb;
    *(uint8_t*)0x7fff001fed6a = 0x6b;
    *(uint8_t*)0x7fff001fed69 = 0xdf;
    *(uint64_t*)0x7fff001fed68 = v5712;

    // 0x180579e96: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5774;

    // 0x180579eb4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xc1;
    *(uint8_t*)0x7fff001fed76 = 0x7c;
    *(uint8_t*)0x7fff001fed75 = 0xc5;
    *(uint8_t*)0x7fff001fed74 = 0x64;
    *(uint8_t*)0x7fff001fed73 = 0xf9;
    *(uint8_t*)0x7fff001fed72 = 0xf4;
    *(uint8_t*)0x7fff001fed71 = 0xb5;
    *(uint64_t*)0x7fff001fed70 = v5814;

    // 0x180579ecc: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5838;

    // 0x180579fdc: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6164;

    // 0x180579fe7: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0xbf;
    *(uint8_t*)0x7fff001fed7e = 0xb5;
    *(uint8_t*)0x7fff001fed7d = 0xdf;
    *(uint8_t*)0x7fff001fed7c = 0xfd;
    *(uint8_t*)0x7fff001fed7b = 0xfb;
    *(uint8_t*)0x7fff001fed7a = 0xde;
    *(uint8_t*)0x7fff001fed79 = 0x69;
    *(uint64_t*)0x7fff001fed78 = v6181;

    // 0x18057a01d: mov qword ptr [r12 + rcx], r8
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v5090;

    // 0x18057a03b: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xb7;
    *(uint8_t*)0x7fff001fed86 = 0x7b;
    *(uint8_t*)0x7fff001fed85 = 0xf0;
    *(uint8_t*)0x7fff001fed84 = 0x6d;
    *(uint8_t*)0x7fff001fed83 = 0xf4;
    *(uint8_t*)0x7fff001fed82 = 0xc2;
    *(uint8_t*)0x7fff001fed81 = 0x79;
    *(uint64_t*)0x7fff001fed80 = v6283;

    // 0x18057a052: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6307;

    // 0x18057a085: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0xb5;
    *(uint8_t*)0x7fff001fede6 = 0xeb;
    *(uint8_t*)0x7fff001fede5 = 0x7a;
    *(uint8_t*)0x7fff001fede4 = 0x92;
    *(uint8_t*)0x7fff001fede3 = 0xb3;
    *(uint8_t*)0x7fff001fede2 = 0x9f;
    *(uint8_t*)0x7fff001fede1 = 0x5a;
    *(uint64_t*)0x7fff001fede0 = v6378;

    // 0x18057a08f: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0xdc;
    *(uint8_t*)0x7fff001fed96 = 0x80;
    *(uint8_t*)0x7fff001fed95 = 0x97;
    *(uint8_t*)0x7fff001fed94 = 0xb;
    *(uint8_t*)0x7fff001fed93 = 0x65;
    *(uint8_t*)0x7fff001fed92 = 0x20;
    *(uint8_t*)0x7fff001fed91 = 0x4d;
    *(uint64_t*)0x7fff001fed90 = v6162;

    // 0x18057a180: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6668;

    // 0x18057a1cc: cmp r14, rax
    *(bytes<0>*)<sym> = t426;

    // 0x18057a240: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xce;
    *(uint8_t*)0x7fff001fee1e = 0x49;
    *(uint8_t*)0x7fff001fee1d = 0xe;
    *(uint8_t*)0x7fff001fee1c = 0x59;
    *(uint8_t*)0x7fff001fee1b = 0x2c;
    *(uint8_t*)0x7fff001fee1a = 0xf9;
    *(uint8_t*)0x7fff001fee19 = 0xd1;
    *(uint64_t*)0x7fff001fee18 = v6915;

    // 0x18057a260: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6948;

    // 0x18057a2a1: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t427;
    *(uint8_t*)0x7fff001fedee = t428;
    *(uint8_t*)0x7fff001feded = t429;
    *(uint8_t*)0x7fff001fedec = t430;
    *(uint8_t*)0x7fff001fedeb = t431;
    *(uint8_t*)0x7fff001fedea = t432;
    *(uint8_t*)0x7fff001fede9 = t433;
    *(uint64_t*)0x7fff001fede8 = v7065;

    // 0x18057a2ae: mov edx, eax
    *(bytes<0>*)<sym> = t434;

    // 0x18057a39a: mov qword ptr [rbx], rdi
    *(uint8_t*)0x7fff001fee47 = 0xce;
    *(uint8_t*)0x7fff001fee46 = 0x49;
    *(uint8_t*)0x7fff001fee45 = 0xe;
    *(uint8_t*)0x7fff001fee44 = 0x59;
    *(uint8_t*)0x7fff001fee43 = 0x2c;
    *(uint8_t*)0x7fff001fee42 = 0xf9;
    *(uint8_t*)0x7fff001fee41 = 0xd1;
    *(uint64_t*)0x7fff001fee40 = v7386;

    // 0x18057a3a1: mov qword ptr [rbx + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t435;
    *(uint8_t*)0x7fff001fee7e = t436;
    *(uint8_t*)0x7fff001fee7d = t437;
    *(uint8_t*)0x7fff001fee7c = t438;
    *(uint8_t*)0x7fff001fee7b = t439;
    *(uint8_t*)0x7fff001fee7a = t440;
    *(uint8_t*)0x7fff001fee79 = t441;
    *(uint64_t*)0x7fff001fee78 = v7399;

    // 0x18057a3a5: mov qword ptr [rbx + 0x78], r9
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v7355;

    // 0x18057a3a9: mov qword ptr [rbx + 0x80], r12
    *(uint8_t*)0x7fff001feec7 = t442;
    *(uint8_t*)0x7fff001feec6 = t443;
    *(uint8_t*)0x7fff001feec5 = t444;
    *(uint8_t*)0x7fff001feec4 = t445;
    *(uint8_t*)0x7fff001feec3 = t446;
    *(uint8_t*)0x7fff001feec2 = t447;
    *(uint8_t*)0x7fff001feec1 = t448;
    *(uint64_t*)0x7fff001feec0 = v7347;

    // 0x18057a3cd: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t449;
    *(uint8_t*)0x7fff001fef0e = t450;
    *(uint8_t*)0x7fff001fef0d = t451;
    *(uint8_t*)0x7fff001fef0c = t452;
    *(uint8_t*)0x7fff001fef0b = t453;
    *(uint8_t*)0x7fff001fef0a = t454;
    *(uint8_t*)0x7fff001fef09 = t455;
    *(uint64_t*)0x7fff001fef08 = v7472;

    // 0x18057a419: mov qword ptr [r12 + 0x138], r9
    *(uint8_t*)0x7fff001fef7f = t456;
    *(uint8_t*)0x7fff001fef7e = t457;
    *(uint8_t*)0x7fff001fef7d = t458;
    *(uint8_t*)0x7fff001fef7c = t459;
    *(uint8_t*)0x7fff001fef7b = t460;
    *(uint8_t*)0x7fff001fef7a = t461;
    *(uint8_t*)0x7fff001fef79 = t462;
    *(uint64_t*)0x7fff001fef78 = v7551;

    // 0x18057a44f: mov r9d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t463;

    // 0x18057a476: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v7683;

    // 0x18057a500: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t464;
    *(uint8_t*)0x7fff001fefbe = t465;
    *(uint8_t*)0x7fff001fefbd = t466;
    *(uint8_t*)0x7fff001fefbc = t467;
    *(uint8_t*)0x7fff001fefbb = t468;
    *(uint8_t*)0x7fff001fefba = t469;
    *(uint8_t*)0x7fff001fefb9 = t470;
    *(uint64_t*)0x7fff001fefb8 = v7834;

    // 0x18057a53b: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v7897;

    // 0x1803ca7ec: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xa7;
    *(uint64_t*)0x7fff001fee38 = 0x1803ca7f1;

    // 0x1803ca7f9: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xa7;
    *(uint64_t*)0x7fff001feff8 = 0x1803ca7fe;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t471;
    *(uint8_t*)0x7fff001feff6 = t472;
    *(uint8_t*)0x7fff001feff5 = t473;
    *(uint8_t*)0x7fff001feff4 = t474;
    *(uint8_t*)0x7fff001feff3 = t475;
    *(uint8_t*)0x7fff001feff2 = t476;
    *(uint8_t*)0x7fff001feff1 = t477;
    *(uint64_t*)0x7fff001feff0 = v8162;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t478;
    *(uint8_t*)0x7fff001fefee = t479;
    *(uint8_t*)0x7fff001fefed = t480;
    *(uint8_t*)0x7fff001fefec = t481;
    *(uint8_t*)0x7fff001fefeb = t482;
    *(uint8_t*)0x7fff001fefea = t483;
    *(uint8_t*)0x7fff001fefe9 = t484;
    *(uint64_t*)0x7fff001fefe8 = v8166;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t485;
    *(uint8_t*)0x7fff001fefe6 = t486;
    *(uint8_t*)0x7fff001fefe5 = t487;
    *(uint8_t*)0x7fff001fefe4 = t488;
    *(uint8_t*)0x7fff001fefe3 = t489;
    *(uint8_t*)0x7fff001fefe2 = t490;
    *(uint8_t*)0x7fff001fefe1 = t491;
    *(uint64_t*)0x7fff001fefe0 = v8186;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8176;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t492;
    *(uint8_t*)0x7fff001fefd6 = t493;
    *(uint8_t*)0x7fff001fefd5 = t494;
    *(uint8_t*)0x7fff001fefd4 = t495;
    *(uint8_t*)0x7fff001fefd3 = t496;
    *(uint8_t*)0x7fff001fefd2 = t497;
    *(uint8_t*)0x7fff001fefd1 = t498;
    *(uint64_t*)0x7fff001fefd0 = v8182;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t499;
    *(uint8_t*)0x7fff001fefce = t500;
    *(uint8_t*)0x7fff001fefcd = t501;
    *(uint8_t*)0x7fff001fefcc = t502;
    *(uint8_t*)0x7fff001fefcb = t503;
    *(uint8_t*)0x7fff001fefca = t504;
    *(uint8_t*)0x7fff001fefc9 = t505;
    *(uint64_t*)0x7fff001fefc8 = v8140;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t506;
    *(uint8_t*)0x7fff001fefc6 = t507;
    *(uint8_t*)0x7fff001fefc5 = t508;
    *(uint8_t*)0x7fff001fefc4 = t509;
    *(uint8_t*)0x7fff001fefc3 = t510;
    *(uint8_t*)0x7fff001fefc2 = t511;
    *(uint8_t*)0x7fff001fefc1 = t512;
    *(uint64_t*)0x7fff001fefc0 = v8196;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t513;
    *(uint8_t*)0x7fff001fefbe = t514;
    *(uint8_t*)0x7fff001fefbd = t515;
    *(uint8_t*)0x7fff001fefbc = t516;
    *(uint8_t*)0x7fff001fefbb = t517;
    *(uint8_t*)0x7fff001fefba = t518;
    *(uint8_t*)0x7fff001fefb9 = t519;
    *(uint64_t*)0x7fff001fefb8 = v8174;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v8328;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v8328;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t520;
    *(uint8_t*)0x7fff001fefb6 = t521;
    *(uint8_t*)0x7fff001fefb5 = t522;
    *(uint8_t*)0x7fff001fefb4 = t523;
    *(uint8_t*)0x7fff001fefb3 = t524;
    *(uint8_t*)0x7fff001fefb2 = t525;
    *(uint8_t*)0x7fff001fefb1 = t526;
    *(uint64_t*)0x7fff001fefb0 = v8322;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8427;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t527;
    *(uint8_t*)0x7fff001fef86 = t528;
    *(uint8_t*)0x7fff001fef85 = t529;
    *(uint8_t*)0x7fff001fef84 = t530;
    *(uint8_t*)0x7fff001fef83 = t531;
    *(uint8_t*)0x7fff001fef82 = t532;
    *(uint8_t*)0x7fff001fef81 = t533;
    *(uint64_t*)0x7fff001fef80 = v8324;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t534;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffffc;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8446;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t535;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t536;
    *(uint8_t*)0x7fff001fefa6 = t537;
    *(uint8_t*)0x7fff001fefa5 = t538;
    *(uint8_t*)0x7fff001fefa4 = t539;
    *(uint8_t*)0x7fff001fefa3 = t540;
    *(uint8_t*)0x7fff001fefa2 = t541;
    *(uint8_t*)0x7fff001fefa1 = t542;
    *(uint64_t*)0x7fff001fefa0 = v8168;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;
```
