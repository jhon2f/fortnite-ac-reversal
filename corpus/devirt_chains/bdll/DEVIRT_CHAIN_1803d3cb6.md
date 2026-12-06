# Devirtualized pseudocode — chain bdll_1803d3cb6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d3cb6` |
| seed | `0xff7bb882fd7ec150` |
| insns_emulated | `3543` |
| expected_insns | `904` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x41c2d9bf8ed02cb4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 901 |
| raw mem_writes | 6341 |
| stmts after lifting | 2280 |
| constant-only writes before fold | 1147 |
| constant-only writes after fold  | 1147 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 514 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.69 |

## Final register state (meta.final_regs)

```
   rax = 0x41c2d9bf8ed018fe
   rcx = 0x29442b89c69d0f8e
   rdx = 0x855166c4d3aaac1c
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x41c2d9bf8ed02cb6
```

## CSE common sub-expressions

```
    t1 = (v2830 - v2826)
    t2 = (v3103 & v3101)
    t3 = (0x10 + v2826)
    t4 = (v3112 & v3101)
    t5 = (v2826 >> 0x2a)
    t6 = zext<?>(v3136)
    t7 = (v3137 << 0x2a)
    t8 = (v3145 | v3114)
    t9 = (v3204 - v3159)
   t10 = (v3434 ^ v3430)
   t11 = (v3436 * v3430)
   t12 = (v3447 >> 0x3c)
   t13 = (v3456 >> 0x20)
   t14 = (v3458 >> (zext<64>(extract<7:0>(v3449)) & 0x3f))
   t15 = (v3465 ^ v3443)
   t16 = (v3035 ^ v3479)
   t17 = (v3481 * v3479)
   t18 = (v3492 >> 0x3c)
   t19 = (v3501 >> 0x20)
   t20 = (v3503 >> (zext<64>(extract<7:0>(v3494)) & 0x3f))
   t21 = (v3472 * v3430)
   t22 = (v3510 ^ v3488)
   t23 = (v3521 * v3479)
   t24 = (v3528 ^ v3517)
   t25 = (v3541 ^ v3539)
   t26 = (v3543 * v3539)
   t27 = (v3554 >> 0x3c)
   t28 = (v3563 >> 0x20)
   t29 = (v3565 >> (zext<64>(extract<7:0>(v3556)) & 0x3f))
   t30 = (v3579 + v3532)
   t31 = (v3572 ^ v3550)
   t32 = (v3589 * v3539)
   t33 = (v3596 ^ v3517)
   t34 = (v3607 ^ v3600)
   t35 = (v3618 ^ v3616)
   t36 = (v3631 * v3616)
   t37 = (v3642 >> 0x3c)
   t38 = (v3651 >> 0x20)
   t39 = (v3653 >> (zext<64>(extract<7:0>(v3644)) & 0x3f))
   t40 = (v3660 ^ v3638)
   t41 = (v3667 * v3616)
   t42 = (v3674 ^ v3517)
   t43 = (v3685 ^ v3678)
   t44 = (v3687 | v3609)
   t45 = concat(0x0, ((v3721 == 1) ? 0x1 : 0x0))
   t46 = (v3727 ^ v3725)
   t47 = (v3729 * v3725)
   t48 = (v3740 >> 0x3c)
   t49 = (v3749 >> 0x20)
   t50 = (v3751 >> (zext<64>(extract<7:0>(v3742)) & 0x3f))
   t51 = (v3758 ^ v3736)
   t52 = (v3765 * v3725)
   t53 = (v3772 ^ v3517)
   t54 = concat(0x0, ((v3798 == 1) ? 0x1 : 0x0))
   t55 = (v3806 ^ v3804)
   t56 = (v3808 * v3804)
   t57 = (v3819 >> 0x3c)
   t58 = (v3828 >> 0x20)
   t59 = (v3830 >> (zext<64>(extract<7:0>(v3821)) & 0x3f))
   t60 = zext<?>(v3844)
   t61 = (v3837 ^ v3815)
   t62 = (v3863 * v3804)
   t63 = (v3876 ^ v3874)
   t64 = (v3878 * v3874)
   t65 = (v3889 >> 0x3c)
   t66 = (v3898 >> 0x20)
   t67 = (v3900 >> (zext<64>(extract<7:0>(v3891)) & 0x3f))
   t68 = (v3907 ^ v3885)
   t69 = (v3914 * v3874)
   t70 = (v3581 * v3845)
   t71 = (v3960 - v3925)
   t72 = (v3921 ^ v3870)
   t73 = (v3981 ^ v3974)
   t74 = concat(0x0, ((v3995 == 1) ? 0x1 : 0x0))
   t75 = (v4019 ^ v4017)
   t76 = (v4023 * v4017)
   t77 = (v4034 >> 0x3c)
   t78 = (v4043 >> 0x20)
   t79 = (v4045 >> (zext<64>(extract<7:0>(v4036)) & 0x3f))
   t80 = (v4052 ^ v4030)
   t81 = (v4059 * v4017)
   t82 = (v4066 ^ v3870)
   t83 = (v4077 ^ v4070)
   t84 = concat(0x0, ((v4091 == 1) ? 0x1 : 0x0))
   t85 = (v4121 ^ v4119)
   t86 = (v4136 * v4119)
   t87 = (v4147 >> 0x3c)
   t88 = (v4156 >> 0x20)
   t89 = (v4158 >> (zext<64>(extract<7:0>(v4149)) & 0x3f))
   t90 = (v4165 ^ v4143)
   t91 = (v4172 * v4119)
   t92 = zext<?>(v4183)
   t93 = concat(extract<63:8>(v4184), (((v3995 == 1) ? 0x1 : 0x0) & ((v4091 == 1) ? 0x1 : 0x0)))
   t94 = (v4179 ^ v3870)
   t95 = (v4209 ^ v4202)
   t96 = concat(0x0, ((v4223 == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v4238)
   t98 = (v4123 ^ v4248)
   t99 = (v4250 * v4248)
  t100 = (v4261 >> 0x3c)
  t101 = (v4270 >> 0x20)
  t102 = (v4272 >> (zext<64>(extract<7:0>(v4263)) & 0x3f))
  t103 = (v4279 ^ v4257)
  t104 = (v4286 * v4248)
  t105 = (v4293 ^ v3870)
  t106 = (v4297 - v4304)
  t107 = (v4320 + v4312)
  t108 = (v4381 ^ v4377)
  t109 = (v4383 * v4377)
  t110 = (v4394 >> 0x3c)
  t111 = (v4403 >> 0x20)
  t112 = (v4405 >> (zext<64>(extract<7:0>(v4396)) & 0x3f))
  t113 = (v4412 ^ v4390)
  t114 = (v4427 * v4377)
  t115 = (v4440 ^ v4438)
  t116 = (v4442 * v4438)
  t117 = (v4453 >> 0x3c)
  t118 = (v4462 >> 0x20)
  t119 = (v4464 >> (zext<64>(extract<7:0>(v4455)) & 0x3f))
  t120 = (v4471 ^ v4449)
  t121 = (v4478 * v4438)
  t122 = (v4485 ^ v4434)
  t123 = (v4496 ^ v4489)
  t124 = (v4507 ^ v4505)
  t125 = (v4509 * v4505)
  t126 = (v4520 >> 0x3c)
  t127 = (v4529 >> 0x20)
  t128 = (v4531 >> (zext<64>(extract<7:0>(v4522)) & 0x3f))
  t129 = (v4538 ^ v4516)
  t130 = (v4545 * v4505)
  t131 = (v4552 ^ v4434)
  t132 = (v4565 ^ v4563)
  t133 = (v4567 * v4563)
  t134 = (v4578 >> 0x3c)
  t135 = (v4587 >> 0x20)
  t136 = (v4589 >> (zext<64>(extract<7:0>(v4580)) & 0x3f))
  t137 = (v4603 ^ v4556)
  t138 = (v4605 | v4498)
  t139 = (v4596 ^ v4574)
  t140 = (v4619 * v4563)
  t141 = (v4626 ^ v4434)
  t142 = (v4637 ^ v4630)
  t143 = (v4673 - v4419)
  t144 = (v4639 | v4612)
  t145 = concat(0x0, ((v4712 == 1) ? 0x1 : 0x0))
  t146 = (v4379 ^ v4716)
  t147 = (v4718 * v4716)
  t148 = (v4729 >> 0x3c)
  t149 = (v4738 >> 0x20)
  t150 = (v4740 >> (zext<64>(extract<7:0>(v4731)) & 0x3f))
  t151 = (v4747 ^ v4725)
  t152 = (v4754 * v4716)
  t153 = (v4761 ^ v4434)
  t154 = (v4783 - v4419)
  t155 = (v4805 ^ v4801)
  t156 = (v4807 * v4801)
  t157 = (v4818 >> 0x3c)
  t158 = (v4827 >> 0x20)
  t159 = (v4829 >> (zext<64>(extract<7:0>(v4820)) & 0x3f))
  t160 = (v4843 + v4793)
  t161 = (v4836 ^ v4814)
  t162 = (v4853 * v4801)
  t163 = (v4866 ^ v4864)
  t164 = (v4868 * v4864)
  t165 = (v4879 >> 0x3c)
  t166 = (v4888 >> 0x20)
  t167 = (v4890 >> (zext<64>(extract<7:0>(v4881)) & 0x3f))
  t168 = (v4897 ^ v4875)
  t169 = (v4904 * v4864)
  t170 = (v4961 - v4959)
  t171 = (v4860 ^ v4911)
  t172 = (v5011 ^ v5009)
  t173 = (v5013 * v5009)
  t174 = (v5024 >> 0x3c)
  t175 = (v5033 >> 0x20)
  t176 = (v5035 >> (zext<64>(extract<7:0>(v5026)) & 0x3f))
  t177 = (v5042 ^ v5020)
  t178 = (v5066 * v5009)
  t179 = (v5073 ^ v4911)
  t180 = concat(extract<63:8>(v5053), ((v5092 == 1) ? 0x1 : 0x0))
  t181 = (v5102 ^ v5100)
  t182 = (v5104 * v5100)
  t183 = (v5115 >> 0x3c)
  t184 = (v5124 >> 0x20)
  t185 = (v5126 >> (zext<64>(extract<7:0>(v5117)) & 0x3f))
  t186 = (v5133 ^ v5111)
  t187 = (v5140 * v5100)
  t188 = (v5147 ^ v4911)
  t189 = concat(extract<63:8>(v4875), ((v5166 == 1) ? 0x1 : 0x0))
  t190 = (v4803 ^ v5180)
  t191 = (v5182 * v5180)
  t192 = (v5193 >> 0x3c)
  t193 = (v5202 >> 0x20)
  t194 = (v5204 >> (zext<64>(extract<7:0>(v5195)) & 0x3f))
  t195 = (v5211 ^ v5189)
  t196 = (v5218 * v5180)
  t197 = (v5225 ^ v4911)
  t198 = (v5247 - v4419)
  t199 = (v5281 + v5273)
  t200 = zext<?>(v5291)
  t201 = concat(extract<63:8>(v5292), (((v5092 == 1) ? 0x1 : 0x0) & ((v5003 == 1) ? 0x1 : 0x0)))
  t202 = concat(extract<63:8>(v5292), ((((v5092 == 1) ? 0x1 : 0x0) & ((v5003 == 1) ? 0x1 : 0x0)) & ((v5166 == 1) ? 0x1 : 0x0)))
  t203 = zext<?>(v5309)
  t204 = (v5352 - v5344)
  t205 = (v4419 + v2813)
  t206 = (v5394 + v5386)
  t207 = (v5464 - v5466)
  t208 = (v5468 - v5455)
  t209 = (v5484 + v5476)
  t210 = (v5630 >> 0x2)
  t211 = (v5675 - v5632)
  t212 = (v5692 + v5632)
  t213 = (v5721 - v5713)
  t214 = (v5723 + v5731)
  t215 = (v5847 & v5843)
  t216 = (v5849 + v5849)
  t217 = (v5843 + v5845)
  t218 = (v5864 - v5856)
  t219 = (v5882 & v5884)
  t220 = (v5872 & v5884)
  t221 = (v5874 & v5884)
  t222 = (v5907 >> 0x2a)
  t223 = (v5916 >> 0x29)
  t224 = zext<?>(v5925)
  t225 = concat(0x0, (((~(v5942) & ~(v5946)) == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v5950)
  t227 = zext<?>(v5966)
  t228 = zext<?>(v5975)
  t229 = zext<?>(v5984)
  t230 = (v5985 << 0x2a)
  t231 = (v5993 | v5900)
  t232 = zext<?>(v6011)
  t233 = zext<?>(v6014)
  t234 = zext<?>(v6022)
  t235 = zext<?>(v6025)
  t236 = zext<?>(v6033)
  t237 = zext<?>(v6036)
  t238 = zext<?>(v6044)
  t239 = zext<?>(v6053)
  t240 = zext<?>(v6056)
  t241 = zext<?>(v6065)
  t242 = (v6073 - v6000)
  t243 = concat(0x0, (((~(v6096) & ~(v6100)) == 1) ? 0x1 : 0x0))
  t244 = concat(0x0, (((~(v6113) & ~(v6117)) == 1) ? 0x1 : 0x0))
  t245 = zext<?>(v6121)
  t246 = zext<?>(v6124)
  t247 = (v6133 << 0x1a)
  t248 = (v6066 | v6135)
  t249 = zext<?>(v6149)
  t250 = zext<?>(v6157)
  t251 = concat(0x0, (((~(v6175) & ~(v6179)) == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v6190)
  t253 = zext<?>(v6193)
  t254 = concat(0x0, ((v6200 == 1) ? 0x1 : 0x0))
  t255 = zext<?>(v6204)
  t256 = zext<?>(v6212)
  t257 = concat(extract<63:16>(v6213), (extract<15:0>(v6212) - zext<?>(v6222)))
  t258 = (v6236 & v6142)
  t259 = zext<?>(v6245)
  t260 = (v6246 << 0x34)
  t261 = (v6238 | v6254)
  t262 = (v6261 - v6000)
  t263 = (v6326 | v3990)
  t264 = (v6337 - v6335)
  t265 = concat(extract<63:8>(v6298), 0x1)
  t266 = (v6328 | v4218)
  t267 = concat(0x0, ((v6363 == 0) ? 0x1 : 0x0))
  t268 = concat(0x0, (((v6363 == 0) ? 0x1 : 0x0) | 0x1))
  t269 = concat(0x0, ((((v6363 == 0) ? 0x1 : 0x0) | 0x1) & 0x41))
  t270 = zext<?>(v6443)
  t271 = (v6446 * v6339)
  t272 = (v6457 * v6459)
  t273 = (v6477 - v6000)
  t274 = (v6453 + v6335)
  t275 = zext<?>(v6606)
  t276 = zext<?>(v6618)
  t277 = concat(0x21048bae71364f, ((v5166 == 1) ? 0x1 : 0x0))
  t278 = concat(0x21048bae71364f, (((v5166 == 1) ? 0x1 : 0x0) & ((v5003 == 1) ? 0x1 : 0x0)))
  t279 = concat(0x21048bae71364f, ((((v5166 == 1) ? 0x1 : 0x0) & ((v5003 == 1) ? 0x1 : 0x0)) & ((v5092 == 1) ? 0x1 : 0x0)))
  t280 = zext<?>(v6813)
  t281 = zext<?>(v6816)
  t282 = (v6996 * v6998)
  t283 = (v7004 + v7000)
  t284 = (v7026 + v7018)
  t285 = (v7048 + v7040)
  t286 = (v7164 + v5229)
  t287 = (v7134 + v4765)
  t288 = (v7252 * v6998)
  t289 = (v7266 + v7258)
  t290 = (v7288 + v7280)
  t291 = (v7310 + v7302)
  t292 = (v7254 + v7152)
  t293 = (v7380 + v7372)
  t294 = (v7382 + v5432)
  t295 = (v7602 * v7600)
  t296 = (v7608 >> 0x20)
  t297 = (v7617 >> 0x3c)
  t298 = (v7610 >> (zext<64>(extract<7:0>(v7619)) & 0x3f))
  t299 = (v7626 ^ v7604)
  t300 = (v7633 * v7600)
  t301 = (v7640 ^ v7442)
  t302 = (v7668 * v7644)
  t303 = (v7674 ^ v7442)
  t304 = (v7676 ^ v7670)
  t305 = (v7690 * v7644)
  t306 = (v7696 ^ v7692)
  t307 = (v7644 * v7598)
  t308 = (v7735 - v7731)
  t309 = extract<63:56>(v2059)
  t310 = extract<55:48>(v2059)
  t311 = extract<47:40>(v2059)
  t312 = extract<39:32>(v2059)
  t313 = extract<31:24>(v2059)
  t314 = extract<23:16>(v2059)
  t315 = extract<15:8>(v2059)
  t316 = extract<63:56>(v2050)
  t317 = extract<55:48>(v2050)
  t318 = extract<47:40>(v2050)
  t319 = extract<39:32>(v2050)
  t320 = extract<31:24>(v2050)
  t321 = extract<23:16>(v2050)
  t322 = extract<15:8>(v2050)
  t323 = extract<63:56>(v2056)
  t324 = extract<55:48>(v2056)
  t325 = extract<47:40>(v2056)
  t326 = extract<39:32>(v2056)
  t327 = extract<31:24>(v2056)
  t328 = extract<23:16>(v2056)
  t329 = extract<15:8>(v2056)
  t330 = extract<63:56>(v2048)
  t331 = extract<55:48>(v2048)
  t332 = extract<47:40>(v2048)
  t333 = extract<39:32>(v2048)
  t334 = extract<31:24>(v2048)
  t335 = extract<23:16>(v2048)
  t336 = extract<15:8>(v2048)
  t337 = extract<63:56>(v2049)
  t338 = extract<55:48>(v2049)
  t339 = extract<47:40>(v2049)
  t340 = extract<39:32>(v2049)
  t341 = extract<31:24>(v2049)
  t342 = extract<23:16>(v2049)
  t343 = extract<15:8>(v2049)
  t344 = extract<63:56>(v2055)
  t345 = extract<55:48>(v2055)
  t346 = extract<47:40>(v2055)
  t347 = extract<39:32>(v2055)
  t348 = extract<31:24>(v2055)
  t349 = extract<23:16>(v2055)
  t350 = extract<15:8>(v2055)
  t351 = extract<63:56>(v2054)
  t352 = extract<55:48>(v2054)
  t353 = extract<47:40>(v2054)
  t354 = extract<39:32>(v2054)
  t355 = extract<31:24>(v2054)
  t356 = extract<23:16>(v2054)
  t357 = extract<15:8>(v2054)
  t358 = extract<63:56>(v2051)
  t359 = extract<55:48>(v2051)
  t360 = extract<47:40>(v2051)
  t361 = extract<39:32>(v2051)
  t362 = extract<31:24>(v2051)
  t363 = extract<23:16>(v2051)
  t364 = extract<15:8>(v2051)
  t365 = extract<63:56>(v2247)
  t366 = extract<55:48>(v2247)
  t367 = extract<47:40>(v2247)
  t368 = extract<39:32>(v2247)
  t369 = extract<31:24>(v2247)
  t370 = extract<23:16>(v2247)
  t371 = extract<15:8>(v2247)
  t372 = extract<63:56>(v2058)
  t373 = extract<55:48>(v2058)
  t374 = extract<47:40>(v2058)
  t375 = extract<39:32>(v2058)
  t376 = extract<31:24>(v2058)
  t377 = extract<23:16>(v2058)
  t378 = extract<15:8>(v2058)
  t379 = extract<63:56>(v2053)
  t380 = extract<55:48>(v2053)
  t381 = extract<47:40>(v2053)
  t382 = extract<39:32>(v2053)
  t383 = extract<31:24>(v2053)
  t384 = extract<23:16>(v2053)
  t385 = extract<15:8>(v2053)
  t386 = extract<63:56>(v2057)
  t387 = extract<55:48>(v2057)
  t388 = extract<47:40>(v2057)
  t389 = extract<39:32>(v2057)
  t390 = extract<31:24>(v2057)
  t391 = extract<23:16>(v2057)
  t392 = extract<15:8>(v2057)
  t393 = extract<63:56>(v2940)
  t394 = extract<55:48>(v2940)
  t395 = extract<47:40>(v2940)
  t396 = extract<39:32>(v2940)
  t397 = extract<31:24>(v2940)
  t398 = extract<23:16>(v2940)
  t399 = extract<15:8>(v2940)
  t400 = extract<63:56>(v2970)
  t401 = extract<55:48>(v2970)
  t402 = extract<47:40>(v2970)
  t403 = extract<39:32>(v2970)
  t404 = extract<31:24>(v2970)
  t405 = extract<23:16>(v2970)
  t406 = extract<15:8>(v2970)
  t407 = extract<63:56>(v2996)
  t408 = extract<55:48>(v2996)
  t409 = extract<47:40>(v2996)
  t410 = extract<39:32>(v2996)
  t411 = extract<31:24>(v2996)
  t412 = extract<23:16>(v2996)
  t413 = extract<15:8>(v2996)
  t414 = extract<63:56>(v3009)
  t415 = extract<55:48>(v3009)
  t416 = extract<47:40>(v3009)
  t417 = extract<39:32>(v3009)
  t418 = extract<31:24>(v3009)
  t419 = extract<23:16>(v3009)
  t420 = extract<15:8>(v3009)
  t421 = extract<63:56>(v3022)
  t422 = extract<55:48>(v3022)
  t423 = extract<47:40>(v3022)
  t424 = extract<39:32>(v3022)
  t425 = extract<31:24>(v3022)
  t426 = extract<23:16>(v3022)
  t427 = extract<15:8>(v3022)
  t428 = (v3114 - v3105)
  t429 = (extract<31:0>(v3121) + zext<?>(v3130))
  t430 = extract<63:56>(v3152)
  t431 = extract<55:48>(v3152)
  t432 = extract<47:40>(v3152)
  t433 = extract<39:32>(v3152)
  t434 = extract<31:24>(v3152)
  t435 = extract<23:16>(v3152)
  t436 = extract<15:8>(v3152)
  t437 = extract<63:56>(v3432)
  t438 = extract<55:48>(v3432)
  t439 = extract<47:40>(v3432)
  t440 = extract<39:32>(v3432)
  t441 = extract<31:24>(v3432)
  t442 = extract<23:16>(v3432)
  t443 = extract<15:8>(v3432)
  t444 = (v3776 - v3783)
  t445 = (extract<31:0>(v3802) & extract<31:0>(v3723))
  t446 = extract<63:56>(v3845)
  t447 = extract<55:48>(v3845)
  t448 = extract<47:40>(v3845)
  t449 = extract<39:32>(v3845)
  t450 = extract<31:24>(v3844)
  t451 = extract<23:16>(v3844)
  t452 = extract<15:8>(v3844)
  t453 = extract<63:56>(v3990)
  t454 = extract<55:48>(v3990)
  t455 = extract<47:40>(v3990)
  t456 = extract<39:32>(v3990)
  t457 = extract<31:24>(v3990)
  t458 = extract<23:16>(v3990)
  t459 = extract<15:8>(v3990)
  t460 = ((v3995 == 1) ? 0x1 : 0x0)
  t461 = extract<31:0>(v4008)
  t462 = extract<63:56>(v4086)
  t463 = extract<55:48>(v4086)
  t464 = extract<47:40>(v4086)
  t465 = extract<39:32>(v4086)
  t466 = extract<31:24>(v4086)
  t467 = extract<23:16>(v4086)
  t468 = extract<15:8>(v4086)
  t469 = extract<63:56>(v4021)
  t470 = extract<55:48>(v4021)
  t471 = extract<47:40>(v4021)
  t472 = extract<39:32>(v4021)
  t473 = extract<31:24>(v4021)
  t474 = extract<23:16>(v4021)
  t475 = extract<15:8>(v4021)
  t476 = extract<63:56>(v4218)
  t477 = extract<55:48>(v4218)
  t478 = extract<47:40>(v4218)
  t479 = extract<39:32>(v4218)
  t480 = extract<31:24>(v4218)
  t481 = extract<23:16>(v4218)
  t482 = extract<15:8>(v4218)
  t483 = extract<31:0>(v4236)
  t484 = ((v4223 == 1) ? 0x1 : 0x0)
  t485 = extract<63:56>(v4765)
  t486 = extract<55:48>(v4765)
  t487 = extract<47:40>(v4765)
  t488 = extract<39:32>(v4765)
  t489 = extract<31:24>(v4765)
  t490 = extract<23:16>(v4765)
  t491 = extract<15:8>(v4765)
  t492 = (v4988 - v4995)
  t493 = ((v5003 == 1) ? 0x1 : 0x0)
  t494 = (v5077 - v5084)
  t495 = ((v5092 == 1) ? 0x1 : 0x0)
  t496 = (v5151 - v5158)
  t497 = ((v5166 == 1) ? 0x1 : 0x0)
  t498 = extract<63:56>(v5229)
  t499 = extract<55:48>(v5229)
  t500 = extract<47:40>(v5229)
  t501 = extract<39:32>(v5229)
  t502 = extract<31:24>(v5229)
  t503 = extract<23:16>(v5229)
  t504 = extract<15:8>(v5229)
  t505 = extract<31:0>(v5094)
  t506 = ((((v5092 == 1) ? 0x1 : 0x0) & ((v5003 == 1) ? 0x1 : 0x0)) & ((v5166 == 1) ? 0x1 : 0x0))
  t507 = zext<?>(v5308)
  t508 = extract<63:56>(v5432)
  t509 = extract<55:48>(v5432)
  t510 = extract<47:40>(v5432)
  t511 = extract<39:32>(v5432)
  t512 = extract<31:24>(v5432)
  t513 = extract<23:16>(v5432)
  t514 = extract<15:8>(v5432)
  t515 = (extract<31:0>(v5918) & 0x6d4d2)
  t516 = (v5900 - v5893)
  t517 = (extract<31:0>(v5948) | v5925)
  t518 = (v5893 - v5886)
  t519 = (extract<31:0>(v5909) + zext<?>(v5960))
  t520 = (v5966 - v5950)
  t521 = (v5975 + 0x236a69)
  t522 = extract<31:0>(v6009)
  t523 = (v6011 & 0x3ffffff)
  t524 = (v6022 | 0xf)
  t525 = extract<31:0>((0xf + v5462))
  t526 = (v6033 & 0x3ffffff)
  t527 = -(v6025)
  t528 = extract<31:0>((v5462 + v6045))
  t529 = (v6053 + 0xf)
  t530 = (v6056 & 0x3ffffff)
  t531 = (v6014 - v6036)
  t532 = (v6065 - v6036)
  t533 = extract<31:0>(v6102)
  t534 = (v6121 - extract<31:0>(v6119))
  t535 = (extract<31:0>(v6009) >> 0x1a)
  t536 = (extract<31:0>(v6102) + v6149)
  t537 = (v6124 - v6157)
  t538 = extract<31:0>(v6119)
  t539 = (v6190 + v6149)
  t540 = (extract<31:0>(v6202) & extract<31:0>(v6119))
  t541 = (v6204 | extract<31:0>(v6181))
  t542 = (v6157 - v6149)
  t543 = -(extract<31:0>(v6228))
  t544 = extract<63:56>(v6365)
  t545 = extract<55:48>(v6365)
  t546 = extract<47:40>(v6365)
  t547 = extract<39:32>(v6365)
  t548 = extract<31:24>(v6365)
  t549 = extract<23:16>(v6365)
  t550 = extract<15:8>(v6365)
  t551 = extract<63:56>(v5696)
  t552 = extract<55:48>(v5696)
  t553 = extract<47:40>(v5696)
  t554 = extract<39:32>(v5696)
  t555 = extract<31:24>(v5696)
  t556 = extract<23:16>(v5696)
  t557 = extract<15:8>(v5696)
  t558 = extract<63:56>(v6318)
  t559 = extract<55:48>(v6318)
  t560 = extract<47:40>(v6318)
  t561 = extract<39:32>(v6318)
  t562 = extract<31:24>(v6318)
  t563 = extract<23:16>(v6318)
  t564 = extract<15:8>(v6318)
  t565 = ((((v6363 == 0) ? 0x1 : 0x0) | 0x1) & 0x41)
  t566 = zext<?>(v6442)
  t567 = extract<63:56>(v6491)
  t568 = extract<55:48>(v6491)
  t569 = extract<47:40>(v6491)
  t570 = extract<39:32>(v6491)
  t571 = extract<31:24>(v6491)
  t572 = extract<23:16>(v6491)
  t573 = extract<15:8>(v6491)
  t574 = (extract<31:0>(v6616) & extract<31:0>(v4008))
  t575 = extract<63:56>(v6510)
  t576 = extract<55:48>(v6510)
  t577 = extract<47:40>(v6510)
  t578 = extract<39:32>(v6510)
  t579 = extract<31:24>(v6510)
  t580 = extract<23:16>(v6510)
  t581 = extract<15:8>(v6510)
  t582 = ((((v5166 == 1) ? 0x1 : 0x0) & ((v5003 == 1) ? 0x1 : 0x0)) & ((v5092 == 1) ? 0x1 : 0x0))
  t583 = zext<?>(v6812)
  t584 = (v6813 | 0xfffffd5f)
  t585 = extract<63:56>(v6469)
  t586 = extract<55:48>(v6469)
  t587 = extract<47:40>(v6469)
  t588 = extract<39:32>(v6469)
  t589 = extract<31:24>(v6469)
  t590 = extract<23:16>(v6469)
  t591 = extract<15:8>(v6469)
  t592 = extract<63:56>(v6923)
  t593 = extract<55:48>(v6923)
  t594 = extract<47:40>(v6923)
  t595 = extract<39:32>(v6923)
  t596 = extract<31:24>(v6923)
  t597 = extract<23:16>(v6923)
  t598 = extract<15:8>(v6923)
  t599 = extract<63:56>(v7233)
  t600 = extract<55:48>(v7233)
  t601 = extract<47:40>(v7233)
  t602 = extract<39:32>(v7233)
  t603 = extract<31:24>(v7233)
  t604 = extract<23:16>(v7233)
  t605 = extract<15:8>(v7233)
  t606 = extract<63:56>(v7448)
  t607 = extract<55:48>(v7448)
  t608 = extract<47:40>(v7448)
  t609 = extract<39:32>(v7448)
  t610 = extract<31:24>(v7448)
  t611 = extract<23:16>(v7448)
  t612 = extract<15:8>(v7448)
  t613 = extract<63:56>(v7452)
  t614 = extract<55:48>(v7452)
  t615 = extract<47:40>(v7452)
  t616 = extract<39:32>(v7452)
  t617 = extract<31:24>(v7452)
  t618 = extract<23:16>(v7452)
  t619 = extract<15:8>(v7452)
  t620 = extract<63:56>(v7472)
  t621 = extract<55:48>(v7472)
  t622 = extract<47:40>(v7472)
  t623 = extract<39:32>(v7472)
  t624 = extract<31:24>(v7472)
  t625 = extract<23:16>(v7472)
  t626 = extract<15:8>(v7472)
  t627 = extract<63:56>(v7468)
  t628 = extract<55:48>(v7468)
  t629 = extract<47:40>(v7468)
  t630 = extract<39:32>(v7468)
  t631 = extract<31:24>(v7468)
  t632 = extract<23:16>(v7468)
  t633 = extract<15:8>(v7468)
  t634 = extract<63:56>(v7460)
  t635 = extract<55:48>(v7460)
  t636 = extract<47:40>(v7460)
  t637 = extract<39:32>(v7460)
  t638 = extract<31:24>(v7460)
  t639 = extract<23:16>(v7460)
  t640 = extract<15:8>(v7460)
  t641 = extract<7:0>(v7737)
  t642 = (0x2 * extract<7:0>(v7737))
  t643 = (0x3 * extract<7:0>(v7737))
  t644 = (0x4 * extract<7:0>(v7737))
  t645 = (0x5 * extract<7:0>(v7737))
  t646 = (0x6 * extract<7:0>(v7737))
  t647 = (0x7 * extract<7:0>(v7737))
  t648 = (0x8 * extract<7:0>(v7737))
  t649 = (0x9 * extract<7:0>(v7737))
  t650 = (0xa * extract<7:0>(v7737))
  t651 = (0xb * extract<7:0>(v7737))
  t652 = (0xc * extract<7:0>(v7737))
  t653 = (0xd * extract<7:0>(v7737))
  t654 = (0xe * extract<7:0>(v7737))
  t655 = (0xf * extract<7:0>(v7737))
  t656 = (0x10 * extract<7:0>(v7737))
  t657 = (0x11 * extract<7:0>(v7737))
  t658 = (0x12 * extract<7:0>(v7737))
  t659 = (0x13 * extract<7:0>(v7737))
  t660 = (0x14 * extract<7:0>(v7737))
  t661 = (0x15 * extract<7:0>(v7737))
  t662 = (0x16 * extract<7:0>(v7737))
  t663 = (0x17 * extract<7:0>(v7737))
  t664 = (0x18 * extract<7:0>(v7737))
  t665 = (0x19 * extract<7:0>(v7737))
  t666 = (0x1a * extract<7:0>(v7737))
  t667 = (0x1b * extract<7:0>(v7737))
  t668 = (0x1c * extract<7:0>(v7737))
  t669 = (0x1d * extract<7:0>(v7737))
  t670 = (0x1e * extract<7:0>(v7737))
  t671 = (0x1f * extract<7:0>(v7737))
  t672 = (0x20 * extract<7:0>(v7737))
  t673 = (0x21 * extract<7:0>(v7737))
  t674 = (0x22 * extract<7:0>(v7737))
  t675 = (0x23 * extract<7:0>(v7737))
  t676 = (0x24 * extract<7:0>(v7737))
  t677 = (0x25 * extract<7:0>(v7737))
  t678 = (0x26 * extract<7:0>(v7737))
  t679 = (0x27 * extract<7:0>(v7737))
  t680 = (0x28 * extract<7:0>(v7737))
  t681 = (0x29 * extract<7:0>(v7737))
  t682 = (0x2a * extract<7:0>(v7737))
  t683 = (0x2b * extract<7:0>(v7737))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18150d4b0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181753207: mov rbp, rsp
    rbp = v2791;

    // 0x181753211: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18175321c: mov r14, qword ptr [r12 + 0x120]
    r14 = v2058;

    // 0x18175322b: mov rax, rcx
    rax = v2828;

    // 0x18175322e: mov rbx, rcx
    rbx = v2828;

    // 0x181753231: sub rax, r14
    rax = t1;

    // 0x181753234: mov rdi, qword ptr [r12 + 0x1a8]
    rdi = v2752;

    // 0x181753266: mov r8, rcx
    r8 = v2870;

    // 0x1817532a1: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x1817532c2: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1817532ce: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1817532da: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1817532e3: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1817532f2: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x181753301: mov r9, qword ptr [r12 + 0xb8]
    r9 = v2054;

    // 0x181753309: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x181753311: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2247;

    // 0x18175335e: mov rax, r14
    rax = v2826;

    // 0x181753361: and rax, rdx
    rax = t2;

    // 0x181753364: lea rcx, [r14 + 0x10]
    rcx = t3;

    // 0x181753368: and rcx, rdx
    rcx = t4;

    // 0x18175336b: shr r14, 0x2a
    r14 = t5;

    // 0x181753372: adc r14d, 0
    r14 = t6;

    // 0x181753376: shl r14, 0x2a
    r14 = t7;

    // 0x18175337a: or r14, rcx
    r14 = t8;

    // 0x18175337d: mov rdx, r14
    rdx = v3152;

    // 0x1817533a2: mov r14, rbx
    r14 = v2832;

    // 0x1817533a5: mov rax, rbx
    rax = v2832;

    // 0x1817533a8: sub rax, rdx
    rax = t9;

    // 0x1817533b3: mov rbx, r8
    rbx = v2876;

    // 0x1817533e1: mov r13, rcx
    r13 = v3278;

    // 0x1817533f5: mov r12, rdi
    r12 = v2842;

    // 0x181753420: mov rcx, rsi
    rcx = v3080;

    // 0x181753433: imul rdx, rcx
    rdx = v3335;

    // 0x181753437: mov rcx, r10
    rcx = v3037;

    // 0x181753450: mov r14, rax
    r14 = v3420;

    // 0x18175345d: mov r8, r9
    r8 = v3035;

    // 0x181753460: mov rdx, r9
    rdx = v3035;

    // 0x181753463: xor rdx, rax
    rdx = t10;

    // 0x181753466: imul rdx, rax
    rdx = t11;

    // 0x18175346a: mov rcx, rdx
    rcx = v3443;

    // 0x18175346d: shr rcx, 0x3c
    rcx = t12;

    // 0x181753471: mov rsi, rdx
    rsi = v3443;

    // 0x181753474: shr rsi, 0x20
    rsi = t13;

    // 0x181753478: shr rsi, cl
    rsi = t14;

    // 0x18175347b: xor rsi, rdx
    rsi = t15;

    // 0x181753488: xor r9, rdi
    r9 = t16;

    // 0x18175348b: imul r9, rdi
    r9 = t17;

    // 0x18175348f: mov rcx, r9
    rcx = v3488;

    // 0x181753492: shr rcx, 0x3c
    rcx = t18;

    // 0x181753496: mov rdx, r9
    rdx = v3488;

    // 0x181753499: shr rdx, 0x20
    rdx = t19;

    // 0x18175349d: shr rdx, cl
    rdx = t20;

    // 0x1817534a0: imul rsi, rax
    rsi = t21;

    // 0x1817534a4: xor rdx, r9
    rdx = t22;

    // 0x1817534a7: imul rdx, rdi
    rdx = t23;

    // 0x1817534ab: xor rdx, rsi
    rdx = t24;

    // 0x1817534b8: mov r9, r8
    r9 = v3432;

    // 0x1817534bb: xor r9, rdi
    r9 = t25;

    // 0x1817534be: imul r9, rdi
    r9 = t26;

    // 0x1817534c2: mov rcx, r9
    rcx = v3550;

    // 0x1817534c5: shr rcx, 0x3c
    rcx = t27;

    // 0x1817534c9: mov r10, r9
    r10 = v3550;

    // 0x1817534cc: shr r10, 0x20
    r10 = t28;

    // 0x1817534d0: shr r10, cl
    r10 = t29;

    // 0x1817534dd: add r15, rdx
    r15 = t30;

    // 0x1817534e0: xor r10, r9
    r10 = t31;

    // 0x1817534e3: imul r10, rdi
    r10 = t32;

    // 0x1817534e7: xor r10, rsi
    r10 = t33;

    // 0x1817534f4: xor rdi, r10
    rdi = t34;

    // 0x181753501: mov r9, r8
    r9 = v3432;

    // 0x18175350b: xor r9, rdx
    r9 = t35;

    // 0x18175350e: imul r9, rdx
    r9 = t36;

    // 0x181753512: mov rcx, r9
    rcx = v3638;

    // 0x181753515: shr rcx, 0x3c
    rcx = t37;

    // 0x181753519: mov r10, r9
    r10 = v3638;

    // 0x18175351c: shr r10, 0x20
    r10 = t38;

    // 0x181753520: shr r10, cl
    r10 = t39;

    // 0x181753523: xor r10, r9
    r10 = t40;

    // 0x181753526: imul r10, rdx
    r10 = t41;

    // 0x18175352a: xor r10, rsi
    r10 = t42;

    // 0x181753537: xor rcx, r10
    rcx = t43;

    // 0x181753544: or rcx, rdi
    rcx = t44;

    // 0x181753547: sete dl
    rdx = t45;

    // 0x181753554: mov r9, r8
    r9 = v3432;

    // 0x181753557: xor r9, rdi
    r9 = t46;

    // 0x18175355a: imul r9, rdi
    r9 = t47;

    // 0x18175355e: mov rcx, r9
    rcx = v3736;

    // 0x181753561: shr rcx, 0x3c
    rcx = t48;

    // 0x181753565: mov r10, r9
    r10 = v3736;

    // 0x181753568: shr r10, 0x20
    r10 = t49;

    // 0x18175356c: shr r10, cl
    r10 = t50;

    // 0x18175356f: xor r10, r9
    r10 = t51;

    // 0x181753572: imul r10, rdi
    r10 = t52;

    // 0x181753576: xor r10, rsi
    r10 = t53;

    // 0x181753588: sete sil
    rsi = t54;

    // 0x18175358c: mov r8, rsi
    r8 = v3800;

    // 0x181753599: mov rdi, r11
    rdi = v3039;

    // 0x18175359c: xor rdi, rsi
    rdi = t55;

    // 0x18175359f: imul rdi, rsi
    rdi = t56;

    // 0x1817535a3: mov rcx, rdi
    rcx = v3815;

    // 0x1817535a6: shr rcx, 0x3c
    rcx = t57;

    // 0x1817535aa: mov r9, rdi
    r9 = v3815;

    // 0x1817535ad: shr r9, 0x20
    r9 = t58;

    // 0x1817535b1: shr r9, cl
    r9 = t59;

    // 0x1817535b4: and r8d, edx
    r8 = t60;

    // 0x1817535be: xor r9, rdi
    r9 = t61;

    // 0x1817535c1: imul r9, rsi
    r9 = t62;

    // 0x1817535cf: mov rsi, r11
    rsi = v3039;

    // 0x1817535d2: xor rsi, rdx
    rsi = t63;

    // 0x1817535d5: imul rsi, rdx
    rsi = t64;

    // 0x1817535d9: mov rcx, rsi
    rcx = v3885;

    // 0x1817535dc: shr rcx, 0x3c
    rcx = t65;

    // 0x1817535e0: mov r10, rsi
    r10 = v3885;

    // 0x1817535e3: shr r10, 0x20
    r10 = t66;

    // 0x1817535e7: shr r10, cl
    r10 = t67;

    // 0x1817535ea: xor r10, rsi
    r10 = t68;

    // 0x1817535ed: imul r10, rdx
    r10 = t69;

    // 0x1817535f1: imul r15, r8
    r15 = t70;

    // 0x18175360f: sub rdi, r15
    rdi = t71;

    // 0x181753616: xor r10, r9
    r10 = t72;

    // 0x181753626: xor rax, r10
    rax = t73;

    // 0x181753630: sete r14b
    r14 = t74;

    // 0x181753642: mov rsi, r11
    rsi = v3039;

    // 0x181753645: mov rax, r11
    rax = v3039;

    // 0x181753648: xor rsi, rdx
    rsi = t75;

    // 0x18175364b: imul rsi, rdx
    rsi = t76;

    // 0x18175364f: mov rcx, rsi
    rcx = v4030;

    // 0x181753652: shr rcx, 0x3c
    rcx = t77;

    // 0x181753656: mov r10, rsi
    r10 = v4030;

    // 0x181753659: shr r10, 0x20
    r10 = t78;

    // 0x18175365d: shr r10, cl
    r10 = t79;

    // 0x181753660: xor r10, rsi
    r10 = t80;

    // 0x181753663: imul r10, rdx
    r10 = t81;

    // 0x181753667: xor r10, r9
    r10 = t82;

    // 0x181753676: xor rdx, r10
    rdx = t83;

    // 0x181753680: sete cl
    rcx = t84;

    // 0x181753683: mov r11, rcx
    r11 = v4104;

    // 0x181753697: mov rsi, rax
    rsi = v4021;

    // 0x18175369a: mov rdx, rax
    rdx = v4021;

    // 0x1817536a1: xor rsi, r8
    rsi = t85;

    // 0x1817536a4: imul rsi, r8
    rsi = t86;

    // 0x1817536a8: mov rcx, rsi
    rcx = v4143;

    // 0x1817536ab: shr rcx, 0x3c
    rcx = t87;

    // 0x1817536af: mov r10, rsi
    r10 = v4143;

    // 0x1817536b2: shr r10, 0x20
    r10 = t88;

    // 0x1817536b6: shr r10, cl
    r10 = t89;

    // 0x1817536b9: xor r10, rsi
    r10 = t90;

    // 0x1817536bc: imul r10, r8
    r10 = t91;

    // 0x1817536c0: mov ecx, r14d
    rcx = t92;

    // 0x1817536c3: and cl, r11b
    rcx = t93;

    // 0x1817536cb: xor r10, r9
    r10 = t94;

    // 0x1817536da: xor rcx, r10
    rcx = t95;

    // 0x1817536e4: sete al
    rax = t96;

    // 0x1817536e7: mov ebx, eax
    rbx = t97;

    // 0x1817536f6: xor rdx, rax
    rdx = t98;

    // 0x1817536f9: imul rdx, rax
    rdx = t99;

    // 0x1817536fd: mov rcx, rdx
    rcx = v4257;

    // 0x181753700: shr rcx, 0x3c
    rcx = t100;

    // 0x181753704: mov r11, rdx
    r11 = v4257;

    // 0x181753707: shr r11, 0x20
    r11 = t101;

    // 0x18175370b: shr r11, cl
    r11 = t102;

    // 0x18175370e: xor r11, rdx
    r11 = t103;

    // 0x181753711: imul r11, rax
    r11 = t104;

    // 0x181753715: xor r11, r9
    r11 = t105;

    // 0x181753718: add rdi, r15
    rdi = v3925;

    // 0x18175371b: sub r11, rdi
    r11 = t106;

    // 0x181753728: add r8, r11
    r8 = t107;

    // 0x181753745: mov r13, r12
    r13 = v3302;

    // 0x18175375b: mov r14, qword ptr [rbp - 0x80]
    r14 = v2996;

    // 0x18175375f: mov rsi, r14
    rsi = v4379;

    // 0x181753762: xor rsi, rax
    rsi = t108;

    // 0x181753765: imul rsi, rax
    rsi = t109;

    // 0x181753769: mov rcx, rsi
    rcx = v4390;

    // 0x18175376c: shr rcx, 0x3c
    rcx = t110;

    // 0x181753770: mov r10, rsi
    r10 = v4390;

    // 0x181753773: shr r10, 0x20
    r10 = t111;

    // 0x181753777: shr r10, cl
    r10 = t112;

    // 0x18175377a: add r8, rdi
    r8 = v4304;

    // 0x18175377d: xor r10, rsi
    r10 = t113;

    // 0x181753780: imul r10, rax
    r10 = t114;

    // 0x18175378e: mov rsi, r14
    rsi = v4379;

    // 0x181753791: xor rsi, rax
    rsi = t115;

    // 0x181753794: imul rsi, rax
    rsi = t116;

    // 0x181753798: mov rcx, rsi
    rcx = v4449;

    // 0x18175379b: shr rcx, 0x3c
    rcx = t117;

    // 0x18175379f: mov rdi, rsi
    rdi = v4449;

    // 0x1817537a2: shr rdi, 0x20
    rdi = t118;

    // 0x1817537a6: shr rdi, cl
    rdi = t119;

    // 0x1817537a9: xor rdi, rsi
    rdi = t120;

    // 0x1817537ac: imul rdi, rax
    rdi = t121;

    // 0x1817537b0: xor rdi, r10
    rdi = t122;

    // 0x1817537bd: xor rax, rdi
    rax = t123;

    // 0x1817537ca: mov r9, r14
    r9 = v4379;

    // 0x1817537cd: xor r9, rdi
    r9 = t124;

    // 0x1817537d0: imul r9, rdi
    r9 = t125;

    // 0x1817537d4: mov rcx, r9
    rcx = v4516;

    // 0x1817537d7: shr rcx, 0x3c
    rcx = t126;

    // 0x1817537db: mov rsi, r9
    rsi = v4516;

    // 0x1817537de: shr rsi, 0x20
    rsi = t127;

    // 0x1817537e2: shr rsi, cl
    rsi = t128;

    // 0x1817537e5: xor rsi, r9
    rsi = t129;

    // 0x1817537e8: imul rsi, rdi
    rsi = t130;

    // 0x1817537ec: xor rsi, r10
    rsi = t131;

    // 0x1817537f9: mov r9, r14
    r9 = v4379;

    // 0x1817537fc: xor r9, rdi
    r9 = t132;

    // 0x1817537ff: imul r9, rdi
    r9 = t133;

    // 0x181753803: mov rcx, r9
    rcx = v4574;

    // 0x181753806: shr rcx, 0x3c
    rcx = t134;

    // 0x18175380a: mov r11, r9
    r11 = v4574;

    // 0x18175380d: shr r11, 0x20
    r11 = t135;

    // 0x181753811: shr r11, cl
    r11 = t136;

    // 0x18175381e: xor rcx, rsi
    rcx = t137;

    // 0x181753821: or rcx, rax
    rcx = t138;

    // 0x181753824: xor r11, r9
    r11 = t139;

    // 0x181753827: imul r11, rdi
    r11 = t140;

    // 0x18175382b: xor r11, r10
    r11 = t141;

    // 0x181753838: xor rax, r11
    rax = t142;

    // 0x181753853: sub r15, r8
    r15 = t143;

    // 0x181753866: or rax, rcx
    rax = t144;

    // 0x181753869: sete bl
    rbx = t145;

    // 0x181753876: xor r14, rax
    r14 = t146;

    // 0x181753879: imul r14, rax
    r14 = t147;

    // 0x18175387d: mov rcx, r14
    rcx = v4725;

    // 0x181753880: shr rcx, 0x3c
    rcx = t148;

    // 0x181753884: mov rdx, r14
    rdx = v4725;

    // 0x181753887: shr rdx, 0x20
    rdx = t149;

    // 0x18175388b: shr rdx, cl
    rdx = t150;

    // 0x18175388e: xor rdx, r14
    rdx = t151;

    // 0x181753891: imul rdx, rax
    rdx = t152;

    // 0x181753895: xor rdx, r10
    rdx = t153;

    // 0x18175389f: mov rax, rdx
    rax = v4765;

    // 0x1817538a2: sub rax, r8
    rax = t154;

    // 0x1817538a5: sub rax, r15
    rax = v4785;

    // 0x1817538b2: mov r9, qword ptr [rbp - 0x90]
    r9 = v3009;

    // 0x1817538b9: mov r11, r9
    r11 = v4803;

    // 0x1817538bc: xor r11, rsi
    r11 = t155;

    // 0x1817538bf: imul r11, rsi
    r11 = t156;

    // 0x1817538c3: mov rcx, r11
    rcx = v4814;

    // 0x1817538c6: shr rcx, 0x3c
    rcx = t157;

    // 0x1817538ca: mov r10, r11
    r10 = v4814;

    // 0x1817538cd: shr r10, 0x20
    r10 = t158;

    // 0x1817538d1: shr r10, cl
    r10 = t159;

    // 0x1817538de: add rdi, rax
    rdi = t160;

    // 0x1817538e1: xor r10, r11
    r10 = t161;

    // 0x1817538e4: imul r10, rsi
    r10 = t162;

    // 0x1817538f2: mov r11, r9
    r11 = v4803;

    // 0x1817538f5: xor r11, rsi
    r11 = t163;

    // 0x1817538f8: imul r11, rsi
    r11 = t164;

    // 0x1817538fc: mov rcx, r11
    rcx = v4875;

    // 0x1817538ff: shr rcx, 0x3c
    rcx = t165;

    // 0x181753903: mov rdx, r11
    rdx = v4875;

    // 0x181753906: shr rdx, 0x20
    rdx = t166;

    // 0x18175390a: shr rdx, cl
    rdx = t167;

    // 0x18175390d: xor rdx, r11
    rdx = t168;

    // 0x181753910: imul rdx, rsi
    rdx = t169;

    // 0x18175392d: lea rsi, [r8 + rax]
    rsi = v4419;

    // 0x18175393b: sub r14, rsi
    r14 = t170;

    // 0x181753949: xor r10, rdx
    r10 = t171;

    // 0x181753967: mov rax, r9
    rax = v4803;

    // 0x18175396a: xor rax, r10
    rax = t172;

    // 0x18175396d: imul rax, r10
    rax = t173;

    // 0x181753971: mov rcx, rax
    rcx = v5020;

    // 0x181753974: shr rcx, 0x3c
    rcx = t174;

    // 0x181753978: mov rbx, rax
    rbx = v5020;

    // 0x18175397b: shr rbx, 0x20
    rbx = t175;

    // 0x18175397f: shr rbx, cl
    rbx = t176;

    // 0x181753982: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3183;

    // 0x181753986: mov r13, qword ptr [rbp - 0x10]
    r13 = v3214;

    // 0x18175398a: mov r12, qword ptr [rbp - 0x30]
    r12 = v3152;

    // 0x181753993: xor rbx, rax
    rbx = t177;

    // 0x181753996: imul rbx, r10
    rbx = t178;

    // 0x18175399a: xor rbx, rdx
    rbx = t179;

    // 0x1817539aa: sete r12b
    r12 = t180;

    // 0x1817539bc: mov r10, r9
    r10 = v4803;

    // 0x1817539bf: xor r10, rax
    r10 = t181;

    // 0x1817539c2: imul r10, rax
    r10 = t182;

    // 0x1817539c6: mov rcx, r10
    rcx = v5111;

    // 0x1817539c9: shr rcx, 0x3c
    rcx = t183;

    // 0x1817539cd: mov rbx, r10
    rbx = v5111;

    // 0x1817539d0: shr rbx, 0x20
    rbx = t184;

    // 0x1817539d4: shr rbx, cl
    rbx = t185;

    // 0x1817539d7: xor rbx, r10
    rbx = t186;

    // 0x1817539da: imul rbx, rax
    rbx = t187;

    // 0x1817539de: xor rbx, rdx
    rbx = t188;

    // 0x1817539f5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3694;

    // 0x1817539fd: sete r11b
    r11 = t189;

    // 0x181753a0f: xor r9, rax
    r9 = t190;

    // 0x181753a12: imul r9, rax
    r9 = t191;

    // 0x181753a16: mov rcx, r9
    rcx = v5189;

    // 0x181753a19: shr rcx, 0x3c
    rcx = t192;

    // 0x181753a1d: mov rbx, r9
    rbx = v5189;

    // 0x181753a20: shr rbx, 0x20
    rbx = t193;

    // 0x181753a24: shr rbx, cl
    rbx = t194;

    // 0x181753a27: xor rbx, r9
    rbx = t195;

    // 0x181753a2a: imul rbx, rax
    rbx = t196;

    // 0x181753a2e: xor rbx, rdx
    rbx = t197;

    // 0x181753a35: mov rcx, rbx
    rcx = v5229;

    // 0x181753a38: sub rcx, r8
    rcx = t198;

    // 0x181753a3b: sub rcx, r15
    rcx = v5249;

    // 0x181753a3e: sub rcx, rdi
    rcx = v5257;

    // 0x181753a41: sub rcx, r14
    rcx = v5265;

    // 0x181753a4e: add rax, rcx
    rax = t199;

    // 0x181753a51: mov ecx, r12d
    rcx = t200;

    // 0x181753a54: and cl, byte ptr [rbp - 1]
    rcx = t201;

    // 0x181753a57: and cl, r11b
    rcx = t202;

    // 0x181753a5a: movzx r12d, cl
    r12 = t203;

    // 0x181753a5e: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3278;

    // 0x181753a6d: add rsi, r14
    rsi = v4959;

    // 0x181753a70: add rsi, rax
    rsi = v5336;

    // 0x181753a7d: sub rcx, rsi
    rcx = t204;

    // 0x181753a80: add r8, qword ptr [rbp - 0xc0]
    r8 = t205;

    // 0x181753a87: add r8, qword ptr [rbp - 0x20]
    r8 = v5362;

    // 0x181753a8b: add r8, r14
    r8 = v5370;

    // 0x181753a8e: add r8, rax
    r8 = v5378;

    // 0x181753a9b: add rsi, r8
    rsi = t206;

    // 0x181753a9e: mov rax, qword ptr [rbp - 0xb8]
    rax = v3363;

    // 0x181753aae: mov r11, rax
    r11 = v5413;

    // 0x181753ab5: add rsi, rcx
    rsi = v5396;

    // 0x181753ac6: mov r8, qword ptr [rbp - 0x40]
    r8 = v4363;

    // 0x181753acd: mov r15, qword ptr [rbp - 0xf0]
    r15 = v2940;

    // 0x181753ad4: mov rdx, r15
    rdx = v5462;

    // 0x181753ad7: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3037;

    // 0x181753ade: sub rdx, rsi
    rdx = t207;

    // 0x181753ae1: sub rdx, rcx
    rdx = t208;

    // 0x181753aee: add rax, rdx
    rax = t209;

    // 0x181753af1: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3942;

    // 0x181753af5: or rdi, qword ptr [rbp - 0x28]
    rdi = v4332;

    // 0x181753b09: mov r9, qword ptr [rbp - 0x50]
    r9 = v4971;

    // 0x181753b0d: mov rbx, r9
    rbx = v5521;

    // 0x181753b10: mov r10, qword ptr [rbp - 0x88]
    r10 = v4683;

    // 0x181753b17: or rbx, r10
    rbx = v5525;

    // 0x181753b1a: or r12, r11
    r12 = v5419;

    // 0x181753b1d: mov r14, qword ptr [rbp - 0x78]
    r14 = v4915;

    // 0x181753b21: or rbx, r14
    rbx = v5541;

    // 0x181753b24: or rbx, r12
    rbx = v5534;

    // 0x181753b27: mov rcx, rbx
    rcx = v5550;

    // 0x181753b2a: or rcx, rdi
    rcx = v5496;

    // 0x181753b39: add rsi, rax
    rsi = v5513;

    // 0x181753b40: mov rdx, r8
    rdx = v5453;

    // 0x181753b4b: mov rax, r15
    rax = v5462;

    // 0x181753b4e: shr rax, cl
    rax = t210;

    // 0x181753b65: or r11, qword ptr [rbp - 0x100]
    r11 = v3248;

    // 0x181753b6c: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2970;

    // 0x181753b73: sub rcx, rax
    rcx = t211;

    // 0x181753b76: or r11, r12
    r11 = v5668;

    // 0x181753b79: imul r11, rcx
    r11 = v5677;

    // 0x181753b7d: add r11, rax
    r11 = t212;

    // 0x181753b94: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2996;

    // 0x181753b98: sub rdx, rax
    rdx = t213;

    // 0x181753ba5: add rdx, rcx
    rdx = t214;

    // 0x181753ba8: or r10, r14
    r10 = v5541;

    // 0x181753bab: or r10, rdi
    r10 = v5496;

    // 0x181753bae: mov r8, r10
    r8 = v5748;

    // 0x181753bb8: sub r13, r8
    r13 = v5761;

    // 0x181753bbe: sub rdx, r8
    rdx = v5733;

    // 0x181753bc1: add r8, rax
    r8 = v5713;

    // 0x181753bc8: sub rdx, r13
    rdx = v5785;

    // 0x181753bcb: add r8, r13
    r8 = v5793;

    // 0x181753bdf: add r14, rdx
    r14 = v5823;

    // 0x181753bec: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3432;

    // 0x181753bf3: mov rcx, rdi
    rcx = v5845;

    // 0x181753bf6: and rcx, r13
    rcx = t215;

    // 0x181753bf9: add rcx, rcx
    rcx = t216;

    // 0x181753bfc: add r13, rdi
    r13 = t217;

    // 0x181753bff: mov rdx, r13
    rdx = v5864;

    // 0x181753c02: sub r13, rcx
    r13 = t218;

    // 0x181753c05: mov rsi, rdi
    rsi = v5845;

    // 0x181753c12: and rsi, rax
    rsi = t219;

    // 0x181753c15: and rdx, rax
    rdx = t220;

    // 0x181753c18: and r13, rax
    r13 = t221;

    // 0x181753c1b: mov r9, rdi
    r9 = v5845;

    // 0x181753c1e: shr r9, 0x2a
    r9 = t222;

    // 0x181753c22: mov rax, rdi
    rax = v5845;

    // 0x181753c25: shr rax, 0x29
    rax = t223;

    // 0x181753c29: and eax, 0x6d4d2
    rax = t224;

    // 0x181753c33: seta cl
    rcx = t225;

    // 0x181753c36: or ecx, eax
    rcx = t226;

    // 0x181753c3b: adc r9d, 0
    r9 = t227;

    // 0x181753c3f: sub r9d, ecx
    r9 = t228;

    // 0x181753c42: add r9d, 0x236a69
    r9 = t229;

    // 0x181753c49: shl r9, 0x2a
    r9 = t230;

    // 0x181753c4d: or r9, r13
    r9 = t231;

    // 0x181753c55: mov r8, r15
    r8 = v5462;

    // 0x181753c58: mov ecx, r8d
    rcx = t232;

    // 0x181753c5b: and ecx, eax
    rcx = t233;

    // 0x181753c5d: mov edx, r8d
    rdx = t234;

    // 0x181753c60: or edx, 0xf
    rdx = t235;

    // 0x181753c63: lea esi, [r15 + 0xf]
    rsi = t236;

    // 0x181753c67: and esi, eax
    rsi = t237;

    // 0x181753c69: neg edx
    rdx = t238;

    // 0x181753c6b: lea r13d, [r15 + rdx]
    r13 = t239;

    // 0x181753c6f: add r13d, 0xf
    r13 = t240;

    // 0x181753c73: and r13d, eax
    r13 = t241;

    // 0x181753c76: mov r15, qword ptr [rbp - 0x90]
    r15 = v3009;

    // 0x181753c7d: sub r15, r9
    r15 = t242;

    // 0x181753c88: seta al
    rax = t243;

    // 0x181753c90: seta dil
    rdi = t244;

    // 0x181753c94: mov edx, eax
    rdx = t245;

    // 0x181753c96: sub edx, edi
    rdx = t246;

    // 0x181753c98: mov rsi, rdx
    rsi = v6125;

    // 0x181753c9b: shl rsi, 0x1a
    rsi = t247;

    // 0x181753c9f: or r13, rsi
    r13 = t248;

    // 0x181753ca2: shr r8d, 0x1a
    r8 = t249;

    // 0x181753ca6: add eax, r8d
    rax = t250;

    // 0x181753cad: seta sil
    rsi = t251;

    // 0x181753cb3: mov ecx, edi
    rcx = t252;

    // 0x181753cb5: add ecx, r8d
    rcx = t253;

    // 0x181753cb8: sete dl
    rdx = t254;

    // 0x181753cbb: and edx, edi
    rdx = t255;

    // 0x181753cbd: or edx, esi
    rdx = t256;

    // 0x181753cc2: sbb dx, 0
    rdx = t257;

    // 0x181753cd0: and rax, r13
    rax = t258;

    // 0x181753cd3: neg edx
    rdx = t259;

    // 0x181753cd5: shl rdx, 0x34
    rdx = t260;

    // 0x181753cd9: or rax, rdx
    rax = t261;

    // 0x181753cdc: sub rax, r9
    rax = t262;

    // 0x181753cdf: sub rax, r10
    rax = v6268;

    // 0x181753ce2: sub r15, r10
    r15 = v6075;

    // 0x181753ce5: lea rcx, [r10 + r9]
    rcx = v6000;

    // 0x181753cee: add rcx, rax
    rcx = v6292;

    // 0x181753cf1: sub r15, rax
    r15 = v6284;

    // 0x181753cf8: add r15, rcx
    r15 = v6298;

    // 0x181753cfb: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4086;

    // 0x181753d02: or rdi, qword ptr [rbp - 0xe0]
    rdi = t263;

    // 0x181753d09: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3080;

    // 0x181753d10: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3022;

    // 0x181753d17: sub rsi, rdx
    rsi = t264;

    // 0x181753d1a: mov cl, byte ptr [rbp - 4]
    rcx = t265;

    // 0x181753d1d: mov r10, qword ptr [rbp - 0xc8]
    r10 = v5648;

    // 0x181753d27: or rdi, qword ptr [rbp - 0xd0]
    rdi = t266;

    // 0x181753d2e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5432;

    // 0x181753d32: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2673;

    // 0x181753d3c: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5592;

    // 0x181753d53: setne al
    rax = t267;

    // 0x181753d56: or al, cl
    rax = t268;

    // 0x181753d58: and al, r10b
    rax = t269;

    // 0x181753d5b: movzx r12d, al
    r12 = t270;

    // 0x181753d5f: or r12, rbx
    r12 = v6444;

    // 0x181753d62: imul r12, rsi
    r12 = t271;

    // 0x181753d70: mov rax, qword ptr [rbp - 0xa0]
    rax = v3432;

    // 0x181753d77: imul rcx, rax
    rcx = t272;

    // 0x181753d80: add rcx, rax
    rcx = v6459;

    // 0x181753d83: mov rax, qword ptr [rbp - 0x60]
    rax = v4021;

    // 0x181753d87: sub rax, r9
    rax = t273;

    // 0x181753d8f: add rax, r9
    rax = v6000;

    // 0x181753d96: add r12, rdx
    r12 = t274;

    // 0x181753d99: mov rbx, rdx
    rbx = v6335;

    // 0x181753d9c: mov rax, qword ptr [rbp - 0x138]
    rax = v2880;

    // 0x181753da3: mov rsi, rax
    rsi = v6520;

    // 0x181753dbc: mov r10, qword ptr [rbp - 0x128]
    r10 = v3054;

    // 0x181753dc3: mov rdi, r10
    rdi = v6544;

    // 0x181753dc9: mov r13, qword ptr [rbp - 0x130]
    r13 = v3041;

    // 0x181753dd0: mov r8, r13
    r8 = v6556;

    // 0x181753de6: mov r14, qword ptr [rbp - 0x40]
    r14 = v4363;

    // 0x181753df1: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3229;

    // 0x181753dfa: mov r11d, dword ptr [rbp - 0x68]
    r11 = t275;

    // 0x181753e01: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4104;

    // 0x181753e08: and r9d, dword ptr [rbp - 0x6c]
    r9 = t276;

    // 0x181753e12: mov r11, r9
    r11 = v6633;

    // 0x181753e28: or rax, rdx
    rax = v6658;

    // 0x181753e4a: add r13, rdx
    r13 = v6680;

    // 0x181753e50: mov rdx, r9
    rdx = v6633;

    // 0x181753e5b: sub rsi, r11
    rsi = v6524;

    // 0x181753e5e: mov r10, r15
    r10 = v6536;

    // 0x181753e61: sbb r10, rdx
    r10 = v6718;

    // 0x181753e6a: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2673;

    // 0x181753e96: mov r9, r10
    r9 = v6777;

    // 0x181753e9d: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3363;

    // 0x181753ea8: mov al, byte ptr [rbp - 2]
    rax = t277;

    // 0x181753eab: and al, byte ptr [rbp - 1]
    rax = t278;

    // 0x181753eae: and al, byte ptr [rbp - 3]
    rax = t279;

    // 0x181753eb1: movzx eax, al
    rax = t280;

    // 0x181753eb4: or eax, r10d
    rax = t281;

    // 0x181753eba: mov rbx, qword ptr [rbp - 0x78]
    rbx = v4915;

    // 0x181753ec0: sub rdi, rsi
    rdi = v6570;

    // 0x181753ec3: sbb r8, r9
    r8 = v6578;

    // 0x181753ec6: sub rdi, r11
    rdi = v6840;

    // 0x181753ec9: sbb r8, rdx
    r8 = v6848;

    // 0x181753ed4: add rsi, qword ptr [rbp - 0x140]
    rsi = v2900;

    // 0x181753ee9: add rsi, r11
    rsi = v6706;

    // 0x181753eef: mov rax, qword ptr [rbp - 0x60]
    rax = v6491;

    // 0x181753efa: add rsi, rdi
    rsi = v6876;

    // 0x181753f0e: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2813;

    // 0x181753f15: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3080;

    // 0x181753f36: mov r14, qword ptr [rbp - 0x118]
    r14 = v3845;

    // 0x181753f3d: imul rdx, r14
    rdx = t282;

    // 0x181753f4b: add rcx, rdx
    rcx = t283;

    // 0x181753f53: sub rdx, rcx
    rdx = v7000;

    // 0x181753f60: add rsi, rdx
    rsi = t284;

    // 0x181753f6b: sub rdx, rsi
    rdx = v7018;

    // 0x181753f78: add rdi, rdx
    rdi = t285;

    // 0x181753f7b: mov r8, rbx
    r8 = v6831;

    // 0x181753f82: mov r15, qword ptr [rbp - 0x30]
    r15 = v5314;

    // 0x181753f86: or r8, r15
    r8 = v7064;

    // 0x181753f8d: add r8, r10
    r8 = v6974;

    // 0x181753faa: mov r12, qword ptr [rbp - 0x10]
    r12 = v5413;

    // 0x181753fb2: add r9, rax
    r9 = v7097;

    // 0x181753fc6: mov r8, r10
    r8 = v6974;

    // 0x181753fcc: mov rbx, qword ptr [rbp - 0x150]
    rbx = v3067;

    // 0x181753fd6: mov r11, qword ptr [rbp - 0x158]
    r11 = v2983;

    // 0x181753fed: add r10, qword ptr [rbp - 0x38]
    r10 = t286;

    // 0x181753ff5: add rbx, r10
    rbx = v7142;

    // 0x181753ff8: sub r8, r10
    r8 = v7144;

    // 0x18175400c: add r9, rbx
    r9 = v7184;

    // 0x181754016: add rax, qword ptr [rbp - 0x108]
    rax = t287;

    // 0x18175402e: imul rax, r14
    rax = t288;

    // 0x181754032: sub rdx, rdi
    rdx = v7040;

    // 0x18175403f: add r8, rdx
    r8 = t289;

    // 0x181754047: sub rdx, r8
    rdx = v7258;

    // 0x181754054: add r9, rdx
    r9 = t290;

    // 0x18175405b: sub rdx, r9
    rdx = v7280;

    // 0x181754068: add r10, rdx
    r10 = t291;

    // 0x18175406f: add rax, r11
    rax = t292;

    // 0x181754072: add rax, rcx
    rax = v7324;

    // 0x181754075: add rax, rsi
    rax = v7332;

    // 0x181754078: add rax, rdi
    rax = v7340;

    // 0x18175407b: add rax, r8
    rax = v7348;

    // 0x18175407e: add rax, r9
    rax = v7356;

    // 0x181754081: add rax, r10
    rax = v7364;

    // 0x18175408e: add rcx, rax
    rcx = t293;

    // 0x181754091: add rcx, qword ptr [rbp - 0x18]
    rcx = t294;

    // 0x181754095: mov r12, r13
    r12 = v6744;

    // 0x18175409f: pop rbp
    rbp = v2057;

    // 0x1803c07a6: mov rsp, r12
    rsp = v7398;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6380;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5696;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5835;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6318;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6510;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6469;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6923;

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
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18006d77f: mov rsi, rcx
    rsi = v7440;

    // 0x18006d796: mov r8, rdx
    r8 = v7442;

    // 0x18006d799: imul r8, rax
    r8 = t295;

    // 0x18006d79d: mov r15, r8
    r15 = v7604;

    // 0x18006d7a0: shr r15, 0x20
    r15 = t296;

    // 0x18006d7a4: mov rcx, r8
    rcx = v7604;

    // 0x18006d7a7: shr rcx, 0x3c
    rcx = t297;

    // 0x18006d7ab: shr r15, cl
    r15 = t298;

    // 0x18006d7ae: xor r15, r8
    r15 = t299;

    // 0x18006d7b1: imul r15, rax
    r15 = t300;

    // 0x18006d7b5: xor r15, rdx
    r15 = t301;

    // 0x18006d7d3: imul rax, r15
    rax = t302;

    // 0x18006d7e1: xor rdi, rdx
    rdi = t303;

    // 0x18006d7e4: xor rdi, rax
    rdi = t304;

    // 0x18006d7f1: imul rax, r15
    rax = t305;

    // 0x18006d7ff: xor rbx, rax
    rbx = t306;

    // 0x18006d83f: and r8d, 0x1ff
    r8 = 0x0;

    // 0x18006d846: shr r9, 9
    r9 = 0x0;

    // 0x18006d84a: imul r15, r14
    r15 = t307;

    // 0x18006d855: sub rax, r15
    rax = t308;

    // 0x18006d858: mov rcx, rdi
    rcx = v7683;

    // 0x18006d85b: mov rdx, rbx
    rdx = v7698;

    // 0x18006d862: pop rbx
    rbx = v7460;

    // 0x18006d863: pop rdi
    rdi = v7426;

    // 0x18006d864: pop rsi
    rsi = v7468;

    // 0x18006d865: pop r12
    r12 = v7462;

    // 0x18006d867: pop r13
    r13 = v7472;

    // 0x18006d869: pop r14
    r14 = v7452;

    // 0x18006d86b: pop r15
    r15 = v7448;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t309;
    *(uint8_t*)0x7fff001fee4e = t310;
    *(uint8_t*)0x7fff001fee4d = t311;
    *(uint8_t*)0x7fff001fee4c = t312;
    *(uint8_t*)0x7fff001fee4b = t313;
    *(uint8_t*)0x7fff001fee4a = t314;
    *(uint8_t*)0x7fff001fee49 = t315;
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
    *(uint8_t*)0x7fff001fee7f = t316;
    *(uint8_t*)0x7fff001fee7e = t317;
    *(uint8_t*)0x7fff001fee7d = t318;
    *(uint8_t*)0x7fff001fee7c = t319;
    *(uint8_t*)0x7fff001fee7b = t320;
    *(uint8_t*)0x7fff001fee7a = t321;
    *(uint8_t*)0x7fff001fee79 = t322;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t323;
    *(uint8_t*)0x7fff001fee26 = t324;
    *(uint8_t*)0x7fff001fee25 = t325;
    *(uint8_t*)0x7fff001fee24 = t326;
    *(uint8_t*)0x7fff001fee23 = t327;
    *(uint8_t*)0x7fff001fee22 = t328;
    *(uint8_t*)0x7fff001fee21 = t329;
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
    *(uint8_t*)0x7fff001feebf = t330;
    *(uint8_t*)0x7fff001feebe = t331;
    *(uint8_t*)0x7fff001feebd = t332;
    *(uint8_t*)0x7fff001feebc = t333;
    *(uint8_t*)0x7fff001feebb = t334;
    *(uint8_t*)0x7fff001feeba = t335;
    *(uint8_t*)0x7fff001feeb9 = t336;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t337;
    *(uint8_t*)0x7fff001feec6 = t338;
    *(uint8_t*)0x7fff001feec5 = t339;
    *(uint8_t*)0x7fff001feec4 = t340;
    *(uint8_t*)0x7fff001feec3 = t341;
    *(uint8_t*)0x7fff001feec2 = t342;
    *(uint8_t*)0x7fff001feec1 = t343;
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
    *(uint8_t*)0x7fff001feee7 = t344;
    *(uint8_t*)0x7fff001feee6 = t345;
    *(uint8_t*)0x7fff001feee5 = t346;
    *(uint8_t*)0x7fff001feee4 = t347;
    *(uint8_t*)0x7fff001feee3 = t348;
    *(uint8_t*)0x7fff001feee2 = t349;
    *(uint8_t*)0x7fff001feee1 = t350;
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
    *(uint8_t*)0x7fff001feeff = t351;
    *(uint8_t*)0x7fff001feefe = t352;
    *(uint8_t*)0x7fff001feefd = t353;
    *(uint8_t*)0x7fff001feefc = t354;
    *(uint8_t*)0x7fff001feefb = t355;
    *(uint8_t*)0x7fff001feefa = t356;
    *(uint8_t*)0x7fff001feef9 = t357;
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
    *(uint8_t*)0x7fff001fef0f = t358;
    *(uint8_t*)0x7fff001fef0e = t359;
    *(uint8_t*)0x7fff001fef0d = t360;
    *(uint8_t*)0x7fff001fef0c = t361;
    *(uint8_t*)0x7fff001fef0b = t362;
    *(uint8_t*)0x7fff001fef0a = t363;
    *(uint8_t*)0x7fff001fef09 = t364;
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
    *(uint8_t*)0x7fff001fef37 = t365;
    *(uint8_t*)0x7fff001fef36 = t366;
    *(uint8_t*)0x7fff001fef35 = t367;
    *(uint8_t*)0x7fff001fef34 = t368;
    *(uint8_t*)0x7fff001fef33 = t369;
    *(uint8_t*)0x7fff001fef32 = t370;
    *(uint8_t*)0x7fff001fef31 = t371;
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
    *(uint8_t*)0x7fff001fef67 = t372;
    *(uint8_t*)0x7fff001fef66 = t373;
    *(uint8_t*)0x7fff001fef65 = t374;
    *(uint8_t*)0x7fff001fef64 = t375;
    *(uint8_t*)0x7fff001fef63 = t376;
    *(uint8_t*)0x7fff001fef62 = t377;
    *(uint8_t*)0x7fff001fef61 = t378;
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
    *(uint8_t*)0x7fff001fef7f = t379;
    *(uint8_t*)0x7fff001fef7e = t380;
    *(uint8_t*)0x7fff001fef7d = t381;
    *(uint8_t*)0x7fff001fef7c = t382;
    *(uint8_t*)0x7fff001fef7b = t383;
    *(uint8_t*)0x7fff001fef7a = t384;
    *(uint8_t*)0x7fff001fef79 = t385;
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t386;
    *(uint8_t*)0x7fff001fefbe = t387;
    *(uint8_t*)0x7fff001fefbd = t388;
    *(uint8_t*)0x7fff001fefbc = t389;
    *(uint8_t*)0x7fff001fefbb = t390;
    *(uint8_t*)0x7fff001fefba = t391;
    *(uint8_t*)0x7fff001fefb9 = t392;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d3ccd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18150d4c1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18150d4cc: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0x291f7ce1d09b541e4fd752129f7e015e;

    // 0x18150d4e2: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x181753206: push rbp
    *(uint8_t*)0x7fff001fee37 = t386;
    *(uint8_t*)0x7fff001fee36 = t387;
    *(uint8_t*)0x7fff001fee35 = t388;
    *(uint8_t*)0x7fff001fee34 = t389;
    *(uint8_t*)0x7fff001fee33 = t390;
    *(uint8_t*)0x7fff001fee32 = t391;
    *(uint8_t*)0x7fff001fee31 = t392;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181753215: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x35;
    *(uint8_t*)0x7fff001fed76 = 0xb8;
    *(uint8_t*)0x7fff001fed75 = 0xa9;
    *(uint8_t*)0x7fff001fed74 = 0xe1;
    *(uint8_t*)0x7fff001fed73 = 0x98;
    *(uint8_t*)0x7fff001fed72 = 0x9e;
    *(uint8_t*)0x7fff001fed71 = 0x8;
    *(uint64_t*)0x7fff001fed70 = v2813;

    // 0x181753246: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf1f801d2da05838d;

    // 0x181753249: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x181753257: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf1f801d2da05838e;

    // 0x181753276: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0xbe;
    *(uint8_t*)0x7fff001fecfe = 0x87;
    *(uint8_t*)0x7fff001fecfd = 0xfe;
    *(uint8_t*)0x7fff001fecfc = 0x79;
    *(uint8_t*)0x7fff001fecfb = 0xd6;
    *(uint8_t*)0x7fff001fecfa = 0xe9;
    *(uint8_t*)0x7fff001fecf9 = 0xcf;
    *(uint64_t*)0x7fff001fecf8 = v2880;

    // 0x18175328a: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2900;

    // 0x18175329a: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v2921;

    // 0x1817532a6: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t393;
    *(uint8_t*)0x7fff001fed46 = t394;
    *(uint8_t*)0x7fff001fed45 = t395;
    *(uint8_t*)0x7fff001fed44 = t396;
    *(uint8_t*)0x7fff001fed43 = t397;
    *(uint8_t*)0x7fff001fed42 = t398;
    *(uint8_t*)0x7fff001fed41 = t399;
    *(uint64_t*)0x7fff001fed40 = v2940;

    // 0x1817532bb: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x1817532c7: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t400;
    *(uint8_t*)0x7fff001fed26 = t401;
    *(uint8_t*)0x7fff001fed25 = t402;
    *(uint8_t*)0x7fff001fed24 = t403;
    *(uint8_t*)0x7fff001fed23 = t404;
    *(uint8_t*)0x7fff001fed22 = t405;
    *(uint8_t*)0x7fff001fed21 = t406;
    *(uint64_t*)0x7fff001fed20 = v2970;

    // 0x1817532d3: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x7f;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xb6;
    *(uint64_t*)0x7fff001fecd8 = v2983;

    // 0x1817532df: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t407;
    *(uint8_t*)0x7fff001fedb6 = t408;
    *(uint8_t*)0x7fff001fedb5 = t409;
    *(uint8_t*)0x7fff001fedb4 = t410;
    *(uint8_t*)0x7fff001fedb3 = t411;
    *(uint8_t*)0x7fff001fedb2 = t412;
    *(uint8_t*)0x7fff001fedb1 = t413;
    *(uint64_t*)0x7fff001fedb0 = v2996;

    // 0x1817532eb: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t414;
    *(uint8_t*)0x7fff001feda6 = t415;
    *(uint8_t*)0x7fff001feda5 = t416;
    *(uint8_t*)0x7fff001feda4 = t417;
    *(uint8_t*)0x7fff001feda3 = t418;
    *(uint8_t*)0x7fff001feda2 = t419;
    *(uint8_t*)0x7fff001feda1 = t420;
    *(uint64_t*)0x7fff001feda0 = v3009;

    // 0x1817532fa: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t421;
    *(uint8_t*)0x7fff001fed16 = t422;
    *(uint8_t*)0x7fff001fed15 = t423;
    *(uint8_t*)0x7fff001fed14 = t424;
    *(uint8_t*)0x7fff001fed13 = t425;
    *(uint8_t*)0x7fff001fed12 = t426;
    *(uint8_t*)0x7fff001fed11 = t427;
    *(uint64_t*)0x7fff001fed10 = v3022;

    // 0x181753321: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3041;

    // 0x181753330: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3054;

    // 0x18175333f: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x29;
    *(uint8_t*)0x7fff001fece6 = 0x1f;
    *(uint8_t*)0x7fff001fece5 = 0x7c;
    *(uint8_t*)0x7fff001fece4 = 0xe1;
    *(uint8_t*)0x7fff001fece3 = 0xd0;
    *(uint8_t*)0x7fff001fece2 = 0x9b;
    *(uint8_t*)0x7fff001fece1 = 0x54;
    *(uint64_t*)0x7fff001fece0 = v3067;

    // 0x18175334e: movdqu xmmword ptr [rax + r14], xmm0
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x18175336f: cmp rcx, rax
    *(bytes<0>*)<sym> = t428;

    // 0x181753372: adc r14d, 0
    *(bytes<0>*)<sym> = t429;

    // 0x181753380: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t430;
    *(uint8_t*)0x7fff001fee06 = t431;
    *(uint8_t*)0x7fff001fee05 = t432;
    *(uint8_t*)0x7fff001fee04 = t433;
    *(uint8_t*)0x7fff001fee03 = t434;
    *(uint8_t*)0x7fff001fee02 = t435;
    *(uint8_t*)0x7fff001fee01 = t436;
    *(uint64_t*)0x7fff001fee00 = v3152;

    // 0x18175339e: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3183;

    // 0x1817533af: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3214;

    // 0x1817533c2: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x52281aaac2baa4b1;

    // 0x1817533c8: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3248;

    // 0x1817533db: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x52281aaac2baa4b2;

    // 0x1817533e4: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3278;

    // 0x1817533ff: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v3037;

    // 0x181753419: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x4f;
    *(uint8_t*)0x7fff001fed86 = 0xd7;
    *(uint8_t*)0x7fff001fed85 = 0x52;
    *(uint8_t*)0x7fff001fed84 = 0x12;
    *(uint8_t*)0x7fff001fed83 = 0x9f;
    *(uint8_t*)0x7fff001fed82 = 0x7e;
    *(uint8_t*)0x7fff001fed81 = 0x1;
    *(uint64_t*)0x7fff001fed80 = v3080;

    // 0x181753429: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0xdf;
    *(uint8_t*)0x7fff001fed7a = 0x7f;
    *(uint8_t*)0x7fff001fed79 = 0xf9;
    *(uint64_t*)0x7fff001fed78 = v3363;

    // 0x181753504: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t437;
    *(uint8_t*)0x7fff001fed96 = t438;
    *(uint8_t*)0x7fff001fed95 = t439;
    *(uint8_t*)0x7fff001fed94 = t440;
    *(uint8_t*)0x7fff001fed93 = t441;
    *(uint8_t*)0x7fff001fed92 = t442;
    *(uint8_t*)0x7fff001fed91 = t443;
    *(uint64_t*)0x7fff001fed90 = v3432;

    // 0x18175353e: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v3694;

    // 0x181753585: cmp r10, rcx
    *(bytes<0>*)<sym> = t444;

    // 0x1817535b4: and r8d, edx
    *(bytes<0>*)<sym> = t445;

    // 0x1817535b7: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t446;
    *(uint8_t*)0x7fff001fed1e = t447;
    *(uint8_t*)0x7fff001fed1d = t448;
    *(uint8_t*)0x7fff001fed1c = t449;
    *(uint8_t*)0x7fff001fed1b = t450;
    *(uint8_t*)0x7fff001fed1a = t451;
    *(uint8_t*)0x7fff001fed19 = t452;
    *(uint64_t*)0x7fff001fed18 = v3845;

    // 0x1817535f8: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3229;

    // 0x181753601: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3942;

    // 0x181753629: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t453;
    *(uint8_t*)0x7fff001fed56 = t454;
    *(uint8_t*)0x7fff001fed55 = t455;
    *(uint8_t*)0x7fff001fed54 = t456;
    *(uint8_t*)0x7fff001fed53 = t457;
    *(uint8_t*)0x7fff001fed52 = t458;
    *(uint8_t*)0x7fff001fed51 = t459;
    *(uint64_t*)0x7fff001fed50 = v3990;

    // 0x181753634: mov dword ptr [rbp - 0x6c], r14d
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = t460;
    *(uint32_t*)0x7fff001fedc4 = t461;

    // 0x181753679: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t462;
    *(uint8_t*)0x7fff001fed5e = t463;
    *(uint8_t*)0x7fff001fed5d = t464;
    *(uint8_t*)0x7fff001fed5c = t465;
    *(uint8_t*)0x7fff001fed5b = t466;
    *(uint8_t*)0x7fff001fed5a = t467;
    *(uint8_t*)0x7fff001fed59 = t468;
    *(uint64_t*)0x7fff001fed58 = v4086;

    // 0x181753686: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4104;

    // 0x18175369d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t469;
    *(uint8_t*)0x7fff001fedd6 = t470;
    *(uint8_t*)0x7fff001fedd5 = t471;
    *(uint8_t*)0x7fff001fedd4 = t472;
    *(uint8_t*)0x7fff001fedd3 = t473;
    *(uint8_t*)0x7fff001fedd2 = t474;
    *(uint8_t*)0x7fff001fedd1 = t475;
    *(uint64_t*)0x7fff001fedd0 = v4021;

    // 0x1817536c0: mov ecx, r14d
    *(bytes<0>*)<sym> = t461;

    // 0x1817536dd: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t476;
    *(uint8_t*)0x7fff001fed66 = t477;
    *(uint8_t*)0x7fff001fed65 = t478;
    *(uint8_t*)0x7fff001fed64 = t479;
    *(uint8_t*)0x7fff001fed63 = t480;
    *(uint8_t*)0x7fff001fed62 = t481;
    *(uint8_t*)0x7fff001fed61 = t482;
    *(uint64_t*)0x7fff001fed60 = v4218;

    // 0x1817536e7: mov ebx, eax
    *(bytes<0>*)<sym> = t483;

    // 0x1817536e9: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = t484;
    *(uint32_t*)0x7fff001fedc8 = t483;

    // 0x181753731: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4332;

    // 0x181753748: cmp r12, rax
    *(bytes<0>*)<sym> = 0x7b0a10c9b6a70094;

    // 0x18175383e: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x1e;
    *(uint8_t*)0x7fff001fedf6 = 0xc;
    *(uint8_t*)0x7fff001fedf5 = 0xd;
    *(uint8_t*)0x7fff001fedf4 = 0xa;
    *(uint8_t*)0x7fff001fedf3 = 0xfd;
    *(uint8_t*)0x7fff001fedf2 = 0xd0;
    *(uint8_t*)0x7fff001fedf1 = 0x6c;
    *(uint64_t*)0x7fff001fedf0 = v4363;

    // 0x181753845: mov dword ptr [rbp - 0x64], r12d
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x181753859: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4683;

    // 0x181753898: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t485;
    *(uint8_t*)0x7fff001fed2e = t486;
    *(uint8_t*)0x7fff001fed2d = t487;
    *(uint8_t*)0x7fff001fed2c = t488;
    *(uint8_t*)0x7fff001fed2b = t489;
    *(uint8_t*)0x7fff001fed2a = t490;
    *(uint8_t*)0x7fff001fed29 = t491;
    *(uint64_t*)0x7fff001fed28 = v4765;

    // 0x181753917: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4915;

    // 0x181753929: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4946;

    // 0x181753941: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4971;

    // 0x181753956: cmp r10, rcx
    *(bytes<0>*)<sym> = t492;

    // 0x181753959: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t493;
    *(uint8_t*)0x7fff001fee2f = t493;

    // 0x18175398e: mov qword ptr [r13 + r12], rcx
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v5049;

    // 0x1817539a7: cmp rbx, rax
    *(bytes<0>*)<sym> = t494;

    // 0x1817539ae: mov byte ptr [rbp - 3], r12b
    *(uint8_t*)0x7fff001fee2d = t495;
    *(uint8_t*)0x7fff001fee2d = t495;

    // 0x1817539eb: cmp rbx, rax
    *(bytes<0>*)<sym> = t496;

    // 0x181753a01: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fee2e = t497;
    *(uint8_t*)0x7fff001fee2e = t497;

    // 0x181753a31: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t498;
    *(uint8_t*)0x7fff001fedfe = t499;
    *(uint8_t*)0x7fff001fedfd = t500;
    *(uint8_t*)0x7fff001fedfc = t501;
    *(uint8_t*)0x7fff001fedfb = t502;
    *(uint8_t*)0x7fff001fedfa = t503;
    *(uint8_t*)0x7fff001fedf9 = t504;
    *(uint64_t*)0x7fff001fedf8 = v5229;

    // 0x181753a51: mov ecx, r12d
    *(bytes<0>*)<sym> = t505;

    // 0x181753a5a: movzx r12d, cl
    *(bytes<0>*)<sym> = t506;
    *(bytes<0>*)<sym> = t507;

    // 0x181753a69: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5314;

    // 0x181753ab1: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5413;

    // 0x181753ab8: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t508;
    *(uint8_t*)0x7fff001fee1e = t509;
    *(uint8_t*)0x7fff001fee1d = t510;
    *(uint8_t*)0x7fff001fee1c = t511;
    *(uint8_t*)0x7fff001fee1b = t512;
    *(uint8_t*)0x7fff001fee1a = t513;
    *(uint8_t*)0x7fff001fee19 = t514;
    *(uint64_t*)0x7fff001fee18 = v5432;

    // 0x181753b2d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5559;

    // 0x181753b31: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5496;

    // 0x181753b3c: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xf0;
    *(uint64_t*)0x7fff001fee10 = v5592;

    // 0x181753b5a: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5648;

    // 0x181753c29: and eax, 0x6d4d2
    *(bytes<0>*)<sym> = t515;

    // 0x181753c30: cmp r13, rdx
    *(bytes<0>*)<sym> = t516;

    // 0x181753c36: or ecx, eax
    *(bytes<0>*)<sym> = t517;

    // 0x181753c38: cmp rdx, rsi
    *(bytes<0>*)<sym> = t518;

    // 0x181753c3b: adc r9d, 0
    *(bytes<0>*)<sym> = t519;

    // 0x181753c3f: sub r9d, ecx
    *(bytes<0>*)<sym> = t520;

    // 0x181753c42: add r9d, 0x236a69
    *(bytes<0>*)<sym> = t521;

    // 0x181753c58: mov ecx, r8d
    *(bytes<0>*)<sym> = t522;

    // 0x181753c5b: and ecx, eax
    *(bytes<0>*)<sym> = t523;

    // 0x181753c5d: mov edx, r8d
    *(bytes<0>*)<sym> = t522;

    // 0x181753c60: or edx, 0xf
    *(bytes<0>*)<sym> = t524;

    // 0x181753c63: lea esi, [r15 + 0xf]
    *(bytes<0>*)<sym> = t525;

    // 0x181753c67: and esi, eax
    *(bytes<0>*)<sym> = t526;

    // 0x181753c69: neg edx
    *(bytes<0>*)<sym> = t527;

    // 0x181753c6b: lea r13d, [r15 + rdx]
    *(bytes<0>*)<sym> = t528;

    // 0x181753c6f: add r13d, 0xf
    *(bytes<0>*)<sym> = t529;

    // 0x181753c73: and r13d, eax
    *(bytes<0>*)<sym> = t530;

    // 0x181753c86: cmp ecx, esi
    *(bytes<0>*)<sym> = t531;

    // 0x181753c8d: cmp r13d, esi
    *(bytes<0>*)<sym> = t532;

    // 0x181753c94: mov edx, eax
    *(bytes<0>*)<sym> = t533;

    // 0x181753c96: sub edx, edi
    *(bytes<0>*)<sym> = t534;

    // 0x181753ca2: shr r8d, 0x1a
    *(bytes<0>*)<sym> = t535;

    // 0x181753ca6: add eax, r8d
    *(bytes<0>*)<sym> = t536;

    // 0x181753cab: cmp edx, eax
    *(bytes<0>*)<sym> = t537;

    // 0x181753cb3: mov ecx, edi
    *(bytes<0>*)<sym> = t538;

    // 0x181753cb5: add ecx, r8d
    *(bytes<0>*)<sym> = t539;

    // 0x181753cbb: and edx, edi
    *(bytes<0>*)<sym> = t540;

    // 0x181753cbd: or edx, esi
    *(bytes<0>*)<sym> = t541;

    // 0x181753cbf: cmp eax, r8d
    *(bytes<0>*)<sym> = t542;

    // 0x181753cd3: neg edx
    *(bytes<0>*)<sym> = t543;

    // 0x181753d39: mov qword ptr [r8], rdi
    *(uint8_t*)0x7fff001fee47 = t544;
    *(uint8_t*)0x7fff001fee46 = t545;
    *(uint8_t*)0x7fff001fee45 = t546;
    *(uint8_t*)0x7fff001fee44 = t547;
    *(uint8_t*)0x7fff001fee43 = t548;
    *(uint8_t*)0x7fff001fee42 = t549;
    *(uint8_t*)0x7fff001fee41 = t550;
    *(uint64_t*)0x7fff001fee40 = v6365;

    // 0x181753d40: mov qword ptr [r8 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v6380;

    // 0x181753d44: mov qword ptr [r8 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t551;
    *(uint8_t*)0x7fff001fee7e = t552;
    *(uint8_t*)0x7fff001fee7d = t553;
    *(uint8_t*)0x7fff001fee7c = t554;
    *(uint8_t*)0x7fff001fee7b = t555;
    *(uint8_t*)0x7fff001fee7a = t556;
    *(uint8_t*)0x7fff001fee79 = t557;
    *(uint64_t*)0x7fff001fee78 = v5696;

    // 0x181753d48: mov qword ptr [r8 + 0x78], r14
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xf0;
    *(uint64_t*)0x7fff001feeb8 = v5835;

    // 0x181753d4c: mov qword ptr [r8 + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = t558;
    *(uint8_t*)0x7fff001feec6 = t559;
    *(uint8_t*)0x7fff001feec5 = t560;
    *(uint8_t*)0x7fff001feec4 = t561;
    *(uint8_t*)0x7fff001feec3 = t562;
    *(uint8_t*)0x7fff001feec2 = t563;
    *(uint8_t*)0x7fff001feec1 = t564;
    *(uint64_t*)0x7fff001feec0 = v6318;

    // 0x181753d5b: movzx r12d, al
    *(bytes<0>*)<sym> = t565;
    *(bytes<0>*)<sym> = t566;

    // 0x181753d92: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t567;
    *(uint8_t*)0x7fff001fedd6 = t568;
    *(uint8_t*)0x7fff001fedd5 = t569;
    *(uint8_t*)0x7fff001fedd4 = t570;
    *(uint8_t*)0x7fff001fedd3 = t571;
    *(uint8_t*)0x7fff001fedd2 = t572;
    *(uint8_t*)0x7fff001fedd1 = t573;
    *(uint64_t*)0x7fff001fedd0 = v6491;

    // 0x181753dfa: mov r11d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t483;

    // 0x181753e08: and r9d, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t574;

    // 0x181753e71: mov qword ptr [r13 + 0xa0], r12
    *(uint8_t*)0x7fff001feee7 = t575;
    *(uint8_t*)0x7fff001feee6 = t576;
    *(uint8_t*)0x7fff001feee5 = t577;
    *(uint8_t*)0x7fff001feee4 = t578;
    *(uint8_t*)0x7fff001feee3 = t579;
    *(uint8_t*)0x7fff001feee2 = t580;
    *(uint8_t*)0x7fff001feee1 = t581;
    *(uint64_t*)0x7fff001feee0 = v6510;

    // 0x181753eb1: movzx eax, al
    *(bytes<0>*)<sym> = t582;
    *(bytes<0>*)<sym> = t583;

    // 0x181753eb4: or eax, r10d
    *(bytes<0>*)<sym> = t584;

    // 0x181753ee2: mov qword ptr [r13 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t585;
    *(uint8_t*)0x7fff001feefe = t586;
    *(uint8_t*)0x7fff001feefd = t587;
    *(uint8_t*)0x7fff001feefc = t588;
    *(uint8_t*)0x7fff001feefb = t589;
    *(uint8_t*)0x7fff001feefa = t590;
    *(uint8_t*)0x7fff001feef9 = t591;
    *(uint64_t*)0x7fff001feef8 = v6469;

    // 0x181753ef3: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t592;
    *(uint8_t*)0x7fff001fef36 = t593;
    *(uint8_t*)0x7fff001fef35 = t594;
    *(uint8_t*)0x7fff001fef34 = t595;
    *(uint8_t*)0x7fff001fef33 = t596;
    *(uint8_t*)0x7fff001fef32 = t597;
    *(uint8_t*)0x7fff001fef31 = t598;
    *(uint64_t*)0x7fff001fef30 = v6923;

    // 0x181753f00: mov qword ptr [r13 + 0x180], rsi
    *(uint64_t*)0x7fff001fefc0 = v6936;

    // 0x181753f07: mov qword ptr [r13 + 0x188], r9
    *(uint64_t*)0x7fff001fefc8 = v6944;

    // 0x181753fb5: mov qword ptr [r13 + 0x198], r9
    *(uint64_t*)0x7fff001fefd8 = v7111;

    // 0x18175400f: mov qword ptr [r13 + 0x1a0], r9
    *(uint64_t*)0x7fff001fefe0 = v7214;

    // 0x18175401d: mov qword ptr [r13 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t599;
    *(uint8_t*)0x7fff001fefee = t600;
    *(uint8_t*)0x7fff001fefed = t601;
    *(uint8_t*)0x7fff001fefec = t602;
    *(uint8_t*)0x7fff001fefeb = t603;
    *(uint8_t*)0x7fff001fefea = t604;
    *(uint8_t*)0x7fff001fefe9 = t605;
    *(uint64_t*)0x7fff001fefe8 = v7233;

    // 0x1803c07a9: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x7;
    *(uint64_t*)0x7fff001fee38 = 0x1803c07ae;

    // 0x1803c07b6: call 0x18006d770
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x7;
    *(uint64_t*)0x7fff001feff8 = 0x1803c07bb;

    // 0x18006d770: push r15
    *(uint8_t*)0x7fff001feff7 = t606;
    *(uint8_t*)0x7fff001feff6 = t607;
    *(uint8_t*)0x7fff001feff5 = t608;
    *(uint8_t*)0x7fff001feff4 = t609;
    *(uint8_t*)0x7fff001feff3 = t610;
    *(uint8_t*)0x7fff001feff2 = t611;
    *(uint8_t*)0x7fff001feff1 = t612;
    *(uint64_t*)0x7fff001feff0 = v7448;

    // 0x18006d772: push r14
    *(uint8_t*)0x7fff001fefef = t613;
    *(uint8_t*)0x7fff001fefee = t614;
    *(uint8_t*)0x7fff001fefed = t615;
    *(uint8_t*)0x7fff001fefec = t616;
    *(uint8_t*)0x7fff001fefeb = t617;
    *(uint8_t*)0x7fff001fefea = t618;
    *(uint8_t*)0x7fff001fefe9 = t619;
    *(uint64_t*)0x7fff001fefe8 = v7452;

    // 0x18006d774: push r13
    *(uint8_t*)0x7fff001fefe7 = t620;
    *(uint8_t*)0x7fff001fefe6 = t621;
    *(uint8_t*)0x7fff001fefe5 = t622;
    *(uint8_t*)0x7fff001fefe4 = t623;
    *(uint8_t*)0x7fff001fefe3 = t624;
    *(uint8_t*)0x7fff001fefe2 = t625;
    *(uint8_t*)0x7fff001fefe1 = t626;
    *(uint64_t*)0x7fff001fefe0 = v7472;

    // 0x18006d776: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7462;

    // 0x18006d778: push rsi
    *(uint8_t*)0x7fff001fefd7 = t627;
    *(uint8_t*)0x7fff001fefd6 = t628;
    *(uint8_t*)0x7fff001fefd5 = t629;
    *(uint8_t*)0x7fff001fefd4 = t630;
    *(uint8_t*)0x7fff001fefd3 = t631;
    *(uint8_t*)0x7fff001fefd2 = t632;
    *(uint8_t*)0x7fff001fefd1 = t633;
    *(uint64_t*)0x7fff001fefd0 = v7468;

    // 0x18006d779: push rdi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x7f;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x1f;
    *(uint8_t*)0x7fff001fefc9 = 0xf0;
    *(uint64_t*)0x7fff001fefc8 = v7426;

    // 0x18006d77a: push rbx
    *(uint8_t*)0x7fff001fefc7 = t634;
    *(uint8_t*)0x7fff001fefc6 = t635;
    *(uint8_t*)0x7fff001fefc5 = t636;
    *(uint8_t*)0x7fff001fefc4 = t637;
    *(uint8_t*)0x7fff001fefc3 = t638;
    *(uint8_t*)0x7fff001fefc2 = t639;
    *(uint8_t*)0x7fff001fefc1 = t640;
    *(uint64_t*)0x7fff001fefc0 = v7460;

    // 0x18006d7bf: mov qword ptr [rcx], 0
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = 0x0;

    // 0x18006d802: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x41c2d9bf8ed018fe: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t641;
    *(uint8_t*)0x41c2d9bf8ed018fe = t641;

    // 0x41c2d9bf8ed01900: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t642;
    *(uint8_t*)0x41c2d9bf8ed018fe = t642;

    // 0x41c2d9bf8ed01902: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t643;
    *(uint8_t*)0x41c2d9bf8ed018fe = t643;

    // 0x41c2d9bf8ed01904: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t644;
    *(uint8_t*)0x41c2d9bf8ed018fe = t644;

    // 0x41c2d9bf8ed01906: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t645;
    *(uint8_t*)0x41c2d9bf8ed018fe = t645;

    // 0x41c2d9bf8ed01908: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t646;
    *(uint8_t*)0x41c2d9bf8ed018fe = t646;

    // 0x41c2d9bf8ed0190a: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t647;
    *(uint8_t*)0x41c2d9bf8ed018fe = t647;

    // 0x41c2d9bf8ed0190c: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t648;
    *(uint8_t*)0x41c2d9bf8ed018fe = t648;

    // 0x41c2d9bf8ed0190e: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t649;
    *(uint8_t*)0x41c2d9bf8ed018fe = t649;

    // 0x41c2d9bf8ed01910: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t650;
    *(uint8_t*)0x41c2d9bf8ed018fe = t650;

    // 0x41c2d9bf8ed01912: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t651;
    *(uint8_t*)0x41c2d9bf8ed018fe = t651;

    // 0x41c2d9bf8ed01914: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t652;
    *(uint8_t*)0x41c2d9bf8ed018fe = t652;

    // 0x41c2d9bf8ed01916: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t653;
    *(uint8_t*)0x41c2d9bf8ed018fe = t653;

    // 0x41c2d9bf8ed01918: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t654;
    *(uint8_t*)0x41c2d9bf8ed018fe = t654;

    // 0x41c2d9bf8ed0191a: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t655;
    *(uint8_t*)0x41c2d9bf8ed018fe = t655;

    // 0x41c2d9bf8ed0191c: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t656;
    *(uint8_t*)0x41c2d9bf8ed018fe = t656;

    // 0x41c2d9bf8ed0191e: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t657;
    *(uint8_t*)0x41c2d9bf8ed018fe = t657;

    // 0x41c2d9bf8ed01920: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t658;
    *(uint8_t*)0x41c2d9bf8ed018fe = t658;

    // 0x41c2d9bf8ed01922: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t659;
    *(uint8_t*)0x41c2d9bf8ed018fe = t659;

    // 0x41c2d9bf8ed01924: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t660;
    *(uint8_t*)0x41c2d9bf8ed018fe = t660;

    // 0x41c2d9bf8ed01926: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t661;
    *(uint8_t*)0x41c2d9bf8ed018fe = t661;

    // 0x41c2d9bf8ed01928: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t662;
    *(uint8_t*)0x41c2d9bf8ed018fe = t662;

    // 0x41c2d9bf8ed0192a: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t663;
    *(uint8_t*)0x41c2d9bf8ed018fe = t663;

    // 0x41c2d9bf8ed0192c: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t664;
    *(uint8_t*)0x41c2d9bf8ed018fe = t664;

    // 0x41c2d9bf8ed0192e: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t665;
    *(uint8_t*)0x41c2d9bf8ed018fe = t665;

    // 0x41c2d9bf8ed01930: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t666;
    *(uint8_t*)0x41c2d9bf8ed018fe = t666;

    // 0x41c2d9bf8ed01932: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t667;
    *(uint8_t*)0x41c2d9bf8ed018fe = t667;

    // 0x41c2d9bf8ed01934: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t668;
    *(uint8_t*)0x41c2d9bf8ed018fe = t668;

    // 0x41c2d9bf8ed01936: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t669;
    *(uint8_t*)0x41c2d9bf8ed018fe = t669;

    // 0x41c2d9bf8ed01938: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t670;
    *(uint8_t*)0x41c2d9bf8ed018fe = t670;

    // 0x41c2d9bf8ed0193a: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t671;
    *(uint8_t*)0x41c2d9bf8ed018fe = t671;

    // 0x41c2d9bf8ed0193c: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t672;
    *(uint8_t*)0x41c2d9bf8ed018fe = t672;

    // 0x41c2d9bf8ed0193e: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t673;
    *(uint8_t*)0x41c2d9bf8ed018fe = t673;

    // 0x41c2d9bf8ed01940: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t674;
    *(uint8_t*)0x41c2d9bf8ed018fe = t674;

    // 0x41c2d9bf8ed01942: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t675;
    *(uint8_t*)0x41c2d9bf8ed018fe = t675;

    // 0x41c2d9bf8ed01944: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t676;
    *(uint8_t*)0x41c2d9bf8ed018fe = t676;

    // 0x41c2d9bf8ed01946: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t677;
    *(uint8_t*)0x41c2d9bf8ed018fe = t677;

    // 0x41c2d9bf8ed01948: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t678;
    *(uint8_t*)0x41c2d9bf8ed018fe = t678;

    // 0x41c2d9bf8ed0194a: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t679;
    *(uint8_t*)0x41c2d9bf8ed018fe = t679;

    // 0x41c2d9bf8ed0194c: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t680;
    *(uint8_t*)0x41c2d9bf8ed018fe = t680;

    // 0x41c2d9bf8ed0194e: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t681;
    *(uint8_t*)0x41c2d9bf8ed018fe = t681;

    // 0x41c2d9bf8ed01950: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t682;
    *(uint8_t*)0x41c2d9bf8ed018fe = t682;

    // 0x41c2d9bf8ed01952: add byte ptr [rax], al
    *(uint8_t*)0x41c2d9bf8ed018fe = t683;
    *(uint8_t*)0x41c2d9bf8ed018fe = t683;
```
