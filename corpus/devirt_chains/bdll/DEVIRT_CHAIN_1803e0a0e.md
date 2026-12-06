# Devirtualized pseudocode — chain bdll_1803e0a0e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e0a0e` |
| seed | `0x3912c53cc039e018` |
| insns_emulated | `3866` |
| expected_insns | `1163` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x153b3e3d00ecac94` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1123 |
| raw mem_writes | 6521 |
| stmts after lifting | 2534 |
| constant-only writes before fold | 1413 |
| constant-only writes after fold  | 1413 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 720 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x3e69b1b5cc6e75dc
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x153b3e3d00ecac96
```

## CSE common sub-expressions

```
    t1 = (v2794 - v2792)
    t2 = (v2967 * v2952)
    t3 = zext<?>(v2975)
    t4 = zext<?>(v2978)
    t5 = zext<?>(v2988)
    t6 = zext<?>(v2991)
    t7 = (v2999 >> 0x1d)
    t8 = (v3019 >> 0x1d)
    t9 = zext<?>(v3041)
   t10 = zext<?>(v3044)
   t11 = concat(0x0, (((~(v3061) & ~(v3065)) == 1) ? 0x1 : 0x0))
   t12 = zext<?>(v3069)
   t13 = zext<?>(v3078)
   t14 = (v3079 << 0x1d)
   t15 = (v2992 | v3089)
   t16 = (v2986 >> 0x3a)
   t17 = (v3110 >> 0x3a)
   t18 = concat(extract<63:8>(v3112), (extract<7:0>(v3112) + extract<7:0>(v3103)))
   t19 = zext<?>(v3127)
   t20 = concat(extract<63:8>(v3128), (((~(v3137) & ~(v3141)) == 1) ? 0x1 : 0x0))
   t21 = concat(extract<63:8>(v3242), ((v3305 == 1) ? 0x1 : 0x0))
   t22 = concat(0x0, ((((~(v3061) & ~(v3065)) == 1) ? 0x1 : 0x0) & ((v3305 == 1) ? 0x1 : 0x0)))
   t23 = concat(0x0, (((((~(v3061) & ~(v3065)) == 1) ? 0x1 : 0x0) & ((v3305 == 1) ? 0x1 : 0x0)) | (((~(v3137) & ~(v3141)) == 1) ? 0x1 : 0x0)))
   t24 = concat(0x0, ((((((~(v3061) & ~(v3065)) == 1) ? 0x1 : 0x0) & ((v3305 == 1) ? 0x1 : 0x0)) | (((~(v3137) & ~(v3141)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v3112) + extract<7:0>(v3103))))
   t25 = (v3331 & v3096)
   t26 = zext<?>(v3341)
   t27 = (v3342 << 0x3a)
   t28 = (v3333 | v3344)
   t29 = (v3390 - v3351)
   t30 = (v3443 ^ v3441)
   t31 = (v3445 * v3441)
   t32 = (v3456 >> 0x3c)
   t33 = (v3465 >> 0x20)
   t34 = (v3467 >> (zext<64>(extract<7:0>(v3458)) & 0x3f))
   t35 = (v3483 ^ v3481)
   t36 = (v3485 * v3481)
   t37 = (v3496 >> 0x3c)
   t38 = (v3505 >> 0x20)
   t39 = (v3507 >> (zext<64>(extract<7:0>(v3498)) & 0x3f))
   t40 = (v3474 ^ v3452)
   t41 = (v3521 * v3441)
   t42 = (v3514 ^ v3492)
   t43 = (v3532 * v3481)
   t44 = (v3528 ^ v3539)
   t45 = (v3550 + v3543)
   t46 = (v3562 ^ v3560)
   t47 = (v3564 * v3560)
   t48 = (v3575 >> 0x3c)
   t49 = (v3584 >> 0x20)
   t50 = (v3586 >> (zext<64>(extract<7:0>(v3577)) & 0x3f))
   t51 = (v3593 ^ v3571)
   t52 = (v3600 * v3560)
   t53 = (v3607 ^ v3539)
   t54 = (v3618 ^ v3611)
   t55 = (v3629 ^ v3627)
   t56 = (v3642 * v3627)
   t57 = (v3653 >> 0x3c)
   t58 = (v3662 >> 0x20)
   t59 = (v3664 >> (zext<64>(extract<7:0>(v3655)) & 0x3f))
   t60 = (v3671 ^ v3649)
   t61 = (v3678 * v3627)
   t62 = (v3685 ^ v3539)
   t63 = (v3696 ^ v3689)
   t64 = (v3705 - v3707)
   t65 = (v3698 | v3620)
   t66 = concat(0x0, ((v3759 == 1) ? 0x1 : 0x0))
   t67 = (v3765 ^ v3763)
   t68 = (v3767 * v3763)
   t69 = (v3778 >> 0x3c)
   t70 = (v3787 >> 0x20)
   t71 = (v3789 >> (zext<64>(extract<7:0>(v3780)) & 0x3f))
   t72 = (v3796 ^ v3774)
   t73 = (v3803 * v3763)
   t74 = (v3810 ^ v3539)
   t75 = concat(0x0, ((v3836 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v3884)
   t77 = (v3885 * v3552)
   t78 = (v3982 - v3892)
   t79 = (v4295 - v4287)
   t80 = (v4305 + v4297)
   t81 = (v4319 ^ v4315)
   t82 = (v4321 * v4315)
   t83 = (v4332 >> 0x3c)
   t84 = (v4341 >> 0x20)
   t85 = (v4343 >> (zext<64>(extract<7:0>(v4334)) & 0x3f))
   t86 = (v4350 ^ v4328)
   t87 = (v4366 ^ v4364)
   t88 = (v4368 * v4364)
   t89 = (v4379 >> 0x3c)
   t90 = (v4388 >> 0x20)
   t91 = (v4390 >> (zext<64>(extract<7:0>(v4381)) & 0x3f))
   t92 = (v4357 * v4315)
   t93 = (v4397 ^ v4375)
   t94 = (v4408 * v4364)
   t95 = (v4404 ^ v4415)
   t96 = concat(0x0, ((v4465 == 0) ? 0x1 : 0x0))
   t97 = concat(0x5b189c, ((v4465 == 1) ? 0x1 : 0x0))
   t98 = (v4488 ^ v4486)
   t99 = (v4490 * v4486)
  t100 = (v4501 >> 0x3c)
  t101 = (v4510 >> 0x20)
  t102 = (v4512 >> (zext<64>(extract<7:0>(v4503)) & 0x3f))
  t103 = (v4519 ^ v4497)
  t104 = (v4526 * v4486)
  t105 = (v4533 ^ v4415)
  t106 = concat(0x0, ((v4559 == 0) ? 0x1 : 0x0))
  t107 = concat(0x0, ((v4559 == 1) ? 0x1 : 0x0))
  t108 = (v4582 ^ v4580)
  t109 = (v4584 * v4580)
  t110 = (v4595 >> 0x3c)
  t111 = (v4604 >> 0x20)
  t112 = (v4606 >> (zext<64>(extract<7:0>(v4597)) & 0x3f))
  t113 = (v4613 ^ v4591)
  t114 = (v4620 * v4580)
  t115 = (v4627 ^ v4415)
  t116 = concat(0x0, ((v4653 == 0) ? 0x1 : 0x0))
  t117 = concat(extract<63:8>(v4591), ((v4653 == 1) ? 0x1 : 0x0))
  t118 = (v4317 ^ v4674)
  t119 = (v4676 * v4674)
  t120 = (v4687 >> 0x3c)
  t121 = (v4696 >> 0x20)
  t122 = (v4698 >> (zext<64>(extract<7:0>(v4689)) & 0x3f))
  t123 = (v4705 ^ v4683)
  t124 = (v4712 * v4674)
  t125 = (v4719 ^ v4415)
  t126 = (v4723 - v4741)
  t127 = (v4803 + v4753)
  t128 = zext<?>(v4875)
  t129 = concat(extract<63:8>(v4876), (((v4559 == 1) ? 0x1 : 0x0) & ((v4465 == 1) ? 0x1 : 0x0)))
  t130 = concat(extract<63:8>(v4876), ((((v4559 == 1) ? 0x1 : 0x0) & ((v4465 == 1) ? 0x1 : 0x0)) & ((v4653 == 1) ? 0x1 : 0x0)))
  t131 = zext<?>(v4893)
  t132 = -(v4929)
  t133 = (v5282 - v4942)
  t134 = (v5313 + v5305)
  t135 = (v6285 + v6281)
  t136 = (v6301 + v3162)
  t137 = (v6327 + v6350)
  t138 = (v6379 | v4467)
  t139 = (v6388 | v6381)
  t140 = (v6390 | v6406)
  t141 = (v6433 * v6424)
  t142 = (v6439 + v6435)
  t143 = (v6441 * v3175)
  t144 = (v6517 * v6519)
  t145 = (v6499 + v6519)
  t146 = (v6592 + v6503)
  t147 = (v6657 ^ v6659)
  t148 = (v6668 * v6670)
  t149 = (v6670 - v6661)
  t150 = (v6672 - v6661)
  t151 = (v6758 ^ v6659)
  t152 = (v6766 - v6661)
  t153 = (v6850 * v3190)
  t154 = zext<?>(v6858)
  t155 = (v6912 & v6908)
  t156 = zext<?>(v6921)
  t157 = zext<?>(v6926)
  t158 = zext<?>(v6934)
  t159 = zext<?>(v6942)
  t160 = (v6950 >> 0x1d)
  t161 = zext<?>(v6959)
  t162 = zext<?>(v6962)
  t163 = zext<?>(v6985)
  t164 = zext<?>(v6996)
  t165 = zext<?>(v7020)
  t166 = (v7012 << 0x1d)
  t167 = (v6943 | v7035)
  t168 = (v7049 & v6908)
  t169 = (v7042 >> 0x1a)
  t170 = (v7058 & v6908)
  t171 = (v7074 >> 0x1a)
  t172 = (v7076 & v6908)
  t173 = (v7072 >> 0x34)
  t174 = zext<?>(v7097)
  t175 = (v7051 * v6914)
  t176 = (v7102 * v7083)
  t177 = zext<?>(v7112)
  t178 = (v7117 * v6914)
  t179 = (v7123 << 0x1a)
  t180 = (v7132 << 0x1a)
  t181 = (v7134 + v7104)
  t182 = (v7141 + v7125)
  t183 = (v7149 & v7159)
  t184 = (v7151 & v7159)
  t185 = zext<?>(v7175)
  t186 = (v7108 >> 0x1a)
  t187 = zext<?>(v7191)
  t188 = (v7119 >> 0x1a)
  t189 = zext<?>(v7207)
  t190 = concat(0x0, (((~(v7225) & ~(v7229)) == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v7237)
  t192 = (v6852 >> 0x3a)
  t193 = (v7278 + v7276)
  t194 = zext<?>(v7339)
  t195 = zext<?>(v7342)
  t196 = zext<?>(v7350)
  t197 = zext<?>(v7358)
  t198 = zext<?>(v7366)
  t199 = zext<?>(v7371)
  t200 = zext<?>(v7388)
  t201 = (v7389 << 0x34)
  t202 = (v7397 | v7168)
  t203 = (v7411 * v7404)
  t204 = (v7417 * v7404)
  t205 = (v7413 + v7431)
  t206 = (v7419 + v7431)
  t207 = (v7431 + v3190)
  t208 = (v7739 - v7743)
  t209 = (v7753 + v7745)
  t210 = (v7786 - v7788)
  t211 = (v8075 - v8079)
  t212 = (v8089 + v8081)
  t213 = concat(0xcc1f6bcb6f8e6f, ((v4559 == 1) ? 0x1 : 0x0))
  t214 = concat(0xcc1f6bcb6f8e6f, (((v4559 == 1) ? 0x1 : 0x0) & ((v4653 == 1) ? 0x1 : 0x0)))
  t215 = concat(0xcc1f6bcb6f8e6f, ((((v4559 == 1) ? 0x1 : 0x0) & ((v4653 == 1) ? 0x1 : 0x0)) & ((v4465 == 1) ? 0x1 : 0x0)))
  t216 = zext<?>(v8179)
  t217 = (v8399 + v8391)
  t218 = (v8603 + v8605)
  t219 = (v8607 + 0x4c1d2)
  t220 = (v8657 + v8615)
  t221 = (v8849 * v8847)
  t222 = (v8855 >> 0x20)
  t223 = (v8864 >> 0x3c)
  t224 = (v8857 >> (zext<64>(extract<7:0>(v8866)) & 0x3f))
  t225 = (v8873 ^ v8851)
  t226 = (v8882 * v8847)
  t227 = (v8889 ^ v8845)
  t228 = (v8900 * v8893)
  t229 = -(v8902)
  t230 = (v8918 * v8893)
  t231 = -(v8920)
  t232 = (v8936 * v8893)
  t233 = -(v8938)
  t234 = (v8954 * v8893)
  t235 = (v8960 ^ v8845)
  t236 = (v8962 ^ v8956)
  t237 = (v8976 * v8893)
  t238 = (v8982 - v8978)
  t239 = extract<63:56>(v2059)
  t240 = extract<55:48>(v2059)
  t241 = extract<47:40>(v2059)
  t242 = extract<39:32>(v2059)
  t243 = extract<31:24>(v2059)
  t244 = extract<23:16>(v2059)
  t245 = extract<15:8>(v2059)
  t246 = extract<63:56>(v2050)
  t247 = extract<55:48>(v2050)
  t248 = extract<47:40>(v2050)
  t249 = extract<39:32>(v2050)
  t250 = extract<31:24>(v2050)
  t251 = extract<23:16>(v2050)
  t252 = extract<15:8>(v2050)
  t253 = extract<63:56>(v2056)
  t254 = extract<55:48>(v2056)
  t255 = extract<47:40>(v2056)
  t256 = extract<39:32>(v2056)
  t257 = extract<31:24>(v2056)
  t258 = extract<23:16>(v2056)
  t259 = extract<15:8>(v2056)
  t260 = extract<63:56>(v2048)
  t261 = extract<55:48>(v2048)
  t262 = extract<47:40>(v2048)
  t263 = extract<39:32>(v2048)
  t264 = extract<31:24>(v2048)
  t265 = extract<23:16>(v2048)
  t266 = extract<15:8>(v2048)
  t267 = extract<63:56>(v2049)
  t268 = extract<55:48>(v2049)
  t269 = extract<47:40>(v2049)
  t270 = extract<39:32>(v2049)
  t271 = extract<31:24>(v2049)
  t272 = extract<23:16>(v2049)
  t273 = extract<15:8>(v2049)
  t274 = extract<63:56>(v2055)
  t275 = extract<55:48>(v2055)
  t276 = extract<47:40>(v2055)
  t277 = extract<39:32>(v2055)
  t278 = extract<31:24>(v2055)
  t279 = extract<23:16>(v2055)
  t280 = extract<15:8>(v2055)
  t281 = extract<63:56>(v2054)
  t282 = extract<55:48>(v2054)
  t283 = extract<47:40>(v2054)
  t284 = extract<39:32>(v2054)
  t285 = extract<31:24>(v2054)
  t286 = extract<23:16>(v2054)
  t287 = extract<15:8>(v2054)
  t288 = extract<63:56>(v2051)
  t289 = extract<55:48>(v2051)
  t290 = extract<47:40>(v2051)
  t291 = extract<39:32>(v2051)
  t292 = extract<31:24>(v2051)
  t293 = extract<23:16>(v2051)
  t294 = extract<15:8>(v2051)
  t295 = extract<63:56>(v2247)
  t296 = extract<55:48>(v2247)
  t297 = extract<47:40>(v2247)
  t298 = extract<39:32>(v2247)
  t299 = extract<31:24>(v2247)
  t300 = extract<23:16>(v2247)
  t301 = extract<15:8>(v2247)
  t302 = extract<63:56>(v2058)
  t303 = extract<55:48>(v2058)
  t304 = extract<47:40>(v2058)
  t305 = extract<39:32>(v2058)
  t306 = extract<31:24>(v2058)
  t307 = extract<23:16>(v2058)
  t308 = extract<15:8>(v2058)
  t309 = extract<63:56>(v2053)
  t310 = extract<55:48>(v2053)
  t311 = extract<47:40>(v2053)
  t312 = extract<39:32>(v2053)
  t313 = extract<31:24>(v2053)
  t314 = extract<23:16>(v2053)
  t315 = extract<15:8>(v2053)
  t316 = extract<63:56>(v2057)
  t317 = extract<55:48>(v2057)
  t318 = extract<47:40>(v2057)
  t319 = extract<39:32>(v2057)
  t320 = extract<31:24>(v2057)
  t321 = extract<23:16>(v2057)
  t322 = extract<15:8>(v2057)
  t323 = extract<63:56>(v2952)
  t324 = extract<55:48>(v2952)
  t325 = extract<47:40>(v2952)
  t326 = extract<39:32>(v2952)
  t327 = extract<31:24>(v2952)
  t328 = extract<23:16>(v2952)
  t329 = extract<15:8>(v2952)
  t330 = extract<31:0>(v2969)
  t331 = (v2975 & 0x1fffffff)
  t332 = extract<31:0>((v2986 + v2969))
  t333 = (v2988 & 0x1fffffff)
  t334 = extract<63:56>(v2986)
  t335 = extract<55:48>(v2986)
  t336 = extract<47:40>(v2986)
  t337 = extract<39:32>(v2986)
  t338 = extract<31:24>(v2986)
  t339 = extract<23:16>(v2986)
  t340 = extract<15:8>(v2986)
  t341 = extract<63:56>(v2969)
  t342 = extract<55:48>(v2969)
  t343 = extract<47:40>(v2969)
  t344 = extract<39:32>(v2969)
  t345 = extract<31:24>(v2969)
  t346 = extract<23:16>(v2969)
  t347 = extract<15:8>(v2969)
  t348 = extract<31:0>(v3034)
  t349 = (v3041 & 0x1fffffff)
  t350 = (v2978 - v2991)
  t351 = (extract<31:0>(v3012) + extract<31:0>(v3067))
  t352 = (extract<31:0>(v3034) + v3069)
  t353 = (v3078 & 0x1fffffff)
  t354 = (v3044 - v3127)
  t355 = extract<63:56>(v3190)
  t356 = extract<55:48>(v3190)
  t357 = extract<47:40>(v3190)
  t358 = extract<39:32>(v3190)
  t359 = extract<31:24>(v3190)
  t360 = extract<23:16>(v3190)
  t361 = extract<15:8>(v3190)
  t362 = extract<63:56>(v3203)
  t363 = extract<55:48>(v3203)
  t364 = extract<47:40>(v3203)
  t365 = extract<39:32>(v3203)
  t366 = extract<31:24>(v3203)
  t367 = extract<23:16>(v3203)
  t368 = extract<15:8>(v3203)
  t369 = extract<63:56>(v3216)
  t370 = extract<55:48>(v3216)
  t371 = extract<47:40>(v3216)
  t372 = extract<39:32>(v3216)
  t373 = extract<31:24>(v3216)
  t374 = extract<23:16>(v3216)
  t375 = extract<15:8>(v3216)
  t376 = extract<63:56>(v3242)
  t377 = extract<55:48>(v3242)
  t378 = extract<47:40>(v3242)
  t379 = extract<39:32>(v3242)
  t380 = extract<31:24>(v3242)
  t381 = extract<23:16>(v3242)
  t382 = extract<15:8>(v3242)
  t383 = (v3069 & 0x1fffffff)
  t384 = ((((((~(v3061) & ~(v3065)) == 1) ? 0x1 : 0x0) & ((v3305 == 1) ? 0x1 : 0x0)) | (((~(v3137) & ~(v3141)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v3112) + extract<7:0>(v3103)))
  t385 = zext<?>(v3340)
  t386 = extract<63:56>(v3175)
  t387 = extract<55:48>(v3175)
  t388 = extract<47:40>(v3175)
  t389 = extract<39:32>(v3175)
  t390 = extract<31:24>(v3175)
  t391 = extract<23:16>(v3175)
  t392 = extract<15:8>(v3175)
  t393 = (v3814 - v3821)
  t394 = (extract<31:0>(v3840) & extract<31:0>(v3761))
  t395 = (v4443 - v4450)
  t396 = ((v4465 == 1) ? 0x1 : 0x0)
  t397 = (v4537 - v4544)
  t398 = ((v4559 == 1) ? 0x1 : 0x0)
  t399 = (v4631 - v4638)
  t400 = ((v4653 == 1) ? 0x1 : 0x0)
  t401 = extract<63:56>(v4723)
  t402 = extract<55:48>(v4723)
  t403 = extract<47:40>(v4723)
  t404 = extract<39:32>(v4723)
  t405 = extract<31:24>(v4723)
  t406 = extract<23:16>(v4723)
  t407 = extract<15:8>(v4723)
  t408 = extract<31:0>(v4574)
  t409 = ((((v4559 == 1) ? 0x1 : 0x0) & ((v4465 == 1) ? 0x1 : 0x0)) & ((v4653 == 1) ? 0x1 : 0x0))
  t410 = zext<?>(v4892)
  t411 = extract<63:56>(v4761)
  t412 = extract<55:48>(v4761)
  t413 = extract<47:40>(v4761)
  t414 = extract<39:32>(v4761)
  t415 = extract<31:24>(v4761)
  t416 = extract<23:16>(v4761)
  t417 = extract<15:8>(v4761)
  t418 = extract<63:56>(v4955)
  t419 = extract<55:48>(v4955)
  t420 = extract<47:40>(v4955)
  t421 = extract<39:32>(v4955)
  t422 = extract<31:24>(v4955)
  t423 = extract<23:16>(v4955)
  t424 = extract<15:8>(v4955)
  t425 = extract<63:56>(v6360)
  t426 = extract<55:48>(v6360)
  t427 = extract<47:40>(v6360)
  t428 = extract<39:32>(v6360)
  t429 = extract<31:24>(v6360)
  t430 = extract<23:16>(v6360)
  t431 = extract<15:8>(v6360)
  t432 = extract<63:56>(v6449)
  t433 = extract<55:48>(v6449)
  t434 = extract<47:40>(v6449)
  t435 = extract<39:32>(v6449)
  t436 = extract<31:24>(v6449)
  t437 = extract<23:16>(v6449)
  t438 = extract<15:8>(v6449)
  t439 = extract<63:56>(v6661)
  t440 = extract<55:48>(v6661)
  t441 = extract<47:40>(v6661)
  t442 = extract<39:32>(v6661)
  t443 = extract<31:24>(v6661)
  t444 = extract<23:16>(v6661)
  t445 = extract<15:8>(v6661)
  t446 = extract<31:0>(v6852)
  t447 = (v6921 & 0x1fffffff)
  t448 = (v6858 & 0x1fffffff)
  t449 = extract<31:0>(v6952)
  t450 = (v6959 & 0x1fffffff)
  t451 = extract<31:24>(v6962)
  t452 = extract<23:16>(v6962)
  t453 = extract<15:8>(v6962)
  t454 = (v6985 & 0x1fffffff)
  t455 = (0x1fffffff & v6985)
  t456 = extract<31:24>(v7020)
  t457 = extract<23:16>(v7020)
  t458 = extract<15:8>(v7020)
  t459 = (extract<31:0>(v7090) * extract<31:0>(v7051))
  t460 = (extract<31:0>(v7083) * extract<31:0>(v7065))
  t461 = (v7097 + v7112)
  t462 = (extract<31:0>(v7184) + v7175)
  t463 = (extract<31:0>(v7200) + v7191)
  t464 = (v7104 - v7161)
  t465 = (v7020 >> 0x17)
  t466 = extract<63:56>(v7280)
  t467 = extract<55:48>(v7280)
  t468 = extract<47:40>(v7280)
  t469 = extract<39:32>(v7280)
  t470 = extract<31:24>(v7280)
  t471 = extract<23:16>(v7280)
  t472 = extract<15:8>(v7280)
  t473 = extract<63:56>(v7295)
  t474 = extract<55:48>(v7295)
  t475 = extract<47:40>(v7295)
  t476 = extract<39:32>(v7295)
  t477 = extract<31:24>(v7295)
  t478 = extract<23:16>(v7295)
  t479 = extract<15:8>(v7295)
  t480 = extract<63:56>(v6608)
  t481 = extract<55:48>(v6608)
  t482 = extract<47:40>(v6608)
  t483 = extract<39:32>(v6608)
  t484 = extract<31:24>(v6608)
  t485 = extract<23:16>(v6608)
  t486 = extract<15:8>(v6608)
  t487 = extract<63:56>(v6842)
  t488 = extract<55:48>(v6842)
  t489 = extract<47:40>(v6842)
  t490 = extract<39:32>(v6842)
  t491 = extract<31:24>(v6842)
  t492 = extract<23:16>(v6842)
  t493 = extract<15:8>(v6842)
  t494 = extract<7:0>(v7330)
  t495 = zext<?>(v7338)
  t496 = (v7339 << 0x6)
  t497 = (v7342 | v7237)
  t498 = (v7350 & 0xfff)
  t499 = (extract<31:0>(v6914) * v7358)
  t500 = (v7366 + v7207)
  t501 = (v7168 - v7161)
  t502 = ((extract<31:0>(v7231) + v7371) + zext<?>(v7382))
  t503 = extract<63:56>(v7767)
  t504 = extract<55:48>(v7767)
  t505 = extract<47:40>(v7767)
  t506 = extract<39:32>(v7767)
  t507 = extract<31:24>(v7767)
  t508 = extract<23:16>(v7767)
  t509 = extract<15:8>(v7767)
  t510 = extract<63:56>(v7863)
  t511 = extract<55:48>(v7863)
  t512 = extract<47:40>(v7863)
  t513 = extract<39:32>(v7863)
  t514 = extract<31:24>(v7863)
  t515 = extract<23:16>(v7863)
  t516 = extract<15:8>(v7863)
  t517 = ((((v4559 == 1) ? 0x1 : 0x0) & ((v4653 == 1) ? 0x1 : 0x0)) & ((v4465 == 1) ? 0x1 : 0x0))
  t518 = zext<?>(v8178)
  t519 = extract<63:56>(v8103)
  t520 = extract<55:48>(v8103)
  t521 = extract<47:40>(v8103)
  t522 = extract<39:32>(v8103)
  t523 = extract<31:24>(v8103)
  t524 = extract<23:16>(v8103)
  t525 = extract<15:8>(v8103)
  t526 = extract<63:56>(v8721)
  t527 = extract<55:48>(v8721)
  t528 = extract<47:40>(v8721)
  t529 = extract<39:32>(v8721)
  t530 = extract<31:24>(v8721)
  t531 = extract<23:16>(v8721)
  t532 = extract<15:8>(v8721)
  t533 = extract<63:56>(v8725)
  t534 = extract<55:48>(v8725)
  t535 = extract<47:40>(v8725)
  t536 = extract<39:32>(v8725)
  t537 = extract<31:24>(v8725)
  t538 = extract<23:16>(v8725)
  t539 = extract<15:8>(v8725)
  t540 = extract<63:56>(v8741)
  t541 = extract<55:48>(v8741)
  t542 = extract<47:40>(v8741)
  t543 = extract<39:32>(v8741)
  t544 = extract<31:24>(v8741)
  t545 = extract<23:16>(v8741)
  t546 = extract<15:8>(v8741)
  t547 = extract<63:56>(v8699)
  t548 = extract<55:48>(v8699)
  t549 = extract<47:40>(v8699)
  t550 = extract<39:32>(v8699)
  t551 = extract<31:24>(v8699)
  t552 = extract<23:16>(v8699)
  t553 = extract<15:8>(v8699)
  t554 = extract<63:56>(v8733)
  t555 = extract<55:48>(v8733)
  t556 = extract<47:40>(v8733)
  t557 = extract<39:32>(v8733)
  t558 = extract<31:24>(v8733)
  t559 = extract<23:16>(v8733)
  t560 = extract<15:8>(v8733)
  t561 = extract<7:0>(v8978)
  t562 = (0x2 * extract<7:0>(v8978))
  t563 = (0x3 * extract<7:0>(v8978))
  t564 = (0x4 * extract<7:0>(v8978))
  t565 = (0x5 * extract<7:0>(v8978))
  t566 = (0x6 * extract<7:0>(v8978))
  t567 = (0x7 * extract<7:0>(v8978))
  t568 = (0x8 * extract<7:0>(v8978))
  t569 = (0x9 * extract<7:0>(v8978))
  t570 = (0xa * extract<7:0>(v8978))
  t571 = (0xb * extract<7:0>(v8978))
  t572 = (0xc * extract<7:0>(v8978))
  t573 = (0xd * extract<7:0>(v8978))
  t574 = (0xe * extract<7:0>(v8978))
  t575 = (0xf * extract<7:0>(v8978))
  t576 = (0x10 * extract<7:0>(v8978))
  t577 = (0x11 * extract<7:0>(v8978))
  t578 = (0x12 * extract<7:0>(v8978))
  t579 = (0x13 * extract<7:0>(v8978))
  t580 = (0x14 * extract<7:0>(v8978))
  t581 = (0x15 * extract<7:0>(v8978))
  t582 = (0x16 * extract<7:0>(v8978))
  t583 = (0x17 * extract<7:0>(v8978))
  t584 = (0x18 * extract<7:0>(v8978))
  t585 = (0x19 * extract<7:0>(v8978))
  t586 = (0x1a * extract<7:0>(v8978))
  t587 = (0x1b * extract<7:0>(v8978))
  t588 = (0x1c * extract<7:0>(v8978))
  t589 = (0x1d * extract<7:0>(v8978))
  t590 = (0x1e * extract<7:0>(v8978))
  t591 = (0x1f * extract<7:0>(v8978))
  t592 = (0x20 * extract<7:0>(v8978))
  t593 = (0x21 * extract<7:0>(v8978))
  t594 = (0x22 * extract<7:0>(v8978))
  t595 = (0x23 * extract<7:0>(v8978))
  t596 = (0x24 * extract<7:0>(v8978))
  t597 = (0x25 * extract<7:0>(v8978))
  t598 = (0x26 * extract<7:0>(v8978))
  t599 = (0x27 * extract<7:0>(v8978))
  t600 = (0x28 * extract<7:0>(v8978))
  t601 = (0x29 * extract<7:0>(v8978))
  t602 = (0x2a * extract<7:0>(v8978))
  t603 = (0x2b * extract<7:0>(v8978))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800c7f07: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18069dd47: mov rbp, rsp
    rbp = v2770;

    // 0x18069dd51: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2247;

    // 0x18069dd60: sub rcx, r13
    rcx = t1;

    // 0x18069dd63: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x18069ddc5: mov r14, rsi
    r14 = v2910;

    // 0x18069ddd3: mov r15, rdx
    r15 = v2931;

    // 0x18069dddd: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18069ddf4: imul r10, rax
    r10 = t2;

    // 0x18069ddfd: mov ebx, r10d
    rbx = t3;

    // 0x18069de00: and ebx, edi
    rbx = t4;

    // 0x18069de02: mov r11, qword ptr [r12 + 0x78]
    r11 = v2048;

    // 0x18069de07: lea edx, [r11 + r10]
    rdx = t5;

    // 0x18069de0b: and edx, edi
    rdx = t6;

    // 0x18069de0d: mov r8, r11
    r8 = v2986;

    // 0x18069de14: shr r8, 0x1d
    r8 = t7;

    // 0x18069de18: mov r9, r10
    r9 = v2969;

    // 0x18069de1b: mov rax, r10
    rax = v2969;

    // 0x18069de22: shr r9, 0x1d
    r9 = t8;

    // 0x18069de26: mov r10d, r9d
    r10 = t9;

    // 0x18069de29: and r10d, edi
    r10 = t10;

    // 0x18069de30: seta sil
    rsi = t11;

    // 0x18069de34: add r8d, esi
    r8 = t12;

    // 0x18069de37: add r9d, r8d
    r9 = t13;

    // 0x18069de3a: mov ebx, r9d
    rbx = t13;

    // 0x18069de3d: shl r9, 0x1d
    r9 = t14;

    // 0x18069de41: or rdx, r9
    rdx = t15;

    // 0x18069de44: shr r11, 0x3a
    r11 = t16;

    // 0x18069de48: mov r9, rax
    r9 = v3021;

    // 0x18069de4b: shr r9, 0x3a
    r9 = t17;

    // 0x18069de4f: add r9b, r11b
    r9 = t18;

    // 0x18069de52: and ebx, edi
    rbx = t19;

    // 0x18069de65: seta bl
    rbx = t20;

    // 0x18069de6f: mov r10, qword ptr [r12]
    r10 = v2710;

    // 0x18069de7a: mov rdi, qword ptr [r12 + 8]
    rdi = v2059;

    // 0x18069de7f: mov r10, qword ptr [r12 + 0x50]
    r10 = v2234;

    // 0x18069de8b: mov r11, qword ptr [r12 + 0x80]
    r11 = v2049;

    // 0x18069de9a: mov r11, qword ptr [r12 + 0xa0]
    r11 = v2055;

    // 0x18069dea9: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x18069deb8: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x18069dec7: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x18069df01: sete al
    rax = t21;

    // 0x18069df04: and sil, al
    rsi = t22;

    // 0x18069df07: or sil, bl
    rsi = t23;

    // 0x18069df0a: add sil, r9b
    rsi = t24;

    // 0x18069df17: and rax, rdx
    rax = t25;

    // 0x18069df1a: movzx ecx, sil
    rcx = t26;

    // 0x18069df1e: shl rcx, 0x3a
    rcx = t27;

    // 0x18069df22: or rax, rcx
    rax = t28;

    // 0x18069df32: mov r12, qword ptr [rbp - 0x28]
    r12 = v2804;

    // 0x18069df3d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2834;

    // 0x18069df41: or rcx, r15
    rcx = v3379;

    // 0x18069df4b: mov rdx, r8
    rdx = v3388;

    // 0x18069df4e: sub rdx, rax
    rdx = t29;

    // 0x18069df51: imul rdx, rcx
    rdx = v3392;

    // 0x18069df62: mov rsi, r10
    rsi = v3177;

    // 0x18069df82: mov r11, rdi
    r11 = v3175;

    // 0x18069df85: xor r11, r10
    r11 = t30;

    // 0x18069df88: imul r11, r10
    r11 = t31;

    // 0x18069df8c: mov rcx, r11
    rcx = v3452;

    // 0x18069df8f: shr rcx, 0x3c
    rcx = t32;

    // 0x18069df93: mov rsi, r11
    rsi = v3452;

    // 0x18069df96: shr rsi, 0x20
    rsi = t33;

    // 0x18069df9a: shr rsi, cl
    rsi = t34;

    // 0x18069dfa7: mov r14, rdi
    r14 = v3175;

    // 0x18069dfaa: xor r14, rbx
    r14 = t35;

    // 0x18069dfad: imul r14, rbx
    r14 = t36;

    // 0x18069dfb1: mov rcx, r14
    rcx = v3492;

    // 0x18069dfb4: shr rcx, 0x3c
    rcx = t37;

    // 0x18069dfb8: mov r8, r14
    r8 = v3492;

    // 0x18069dfbb: shr r8, 0x20
    r8 = t38;

    // 0x18069dfbf: shr r8, cl
    r8 = t39;

    // 0x18069dfc2: xor rsi, r11
    rsi = t40;

    // 0x18069dfc5: imul rsi, r10
    rsi = t41;

    // 0x18069dfc9: xor r8, r14
    r8 = t42;

    // 0x18069dfcc: imul r8, rbx
    r8 = t43;

    // 0x18069dfd0: xor rsi, r8
    rsi = t44;

    // 0x18069dfdd: add r10, rsi
    r10 = t45;

    // 0x18069dfea: mov r11, rdi
    r11 = v3175;

    // 0x18069dfed: xor r11, rsi
    r11 = t46;

    // 0x18069dff0: imul r11, rsi
    r11 = t47;

    // 0x18069dff4: mov rcx, r11
    rcx = v3571;

    // 0x18069dff7: shr rcx, 0x3c
    rcx = t48;

    // 0x18069dffb: mov rbx, r11
    rbx = v3571;

    // 0x18069dffe: shr rbx, 0x20
    rbx = t49;

    // 0x18069e002: shr rbx, cl
    rbx = t50;

    // 0x18069e005: xor rbx, r11
    rbx = t51;

    // 0x18069e008: imul rbx, rsi
    rbx = t52;

    // 0x18069e00c: xor rbx, r8
    rbx = t53;

    // 0x18069e019: xor r11, rbx
    r11 = t54;

    // 0x18069e026: mov rbx, rdi
    rbx = v3175;

    // 0x18069e02d: xor rbx, rsi
    rbx = t55;

    // 0x18069e030: imul rbx, rsi
    rbx = t56;

    // 0x18069e034: mov rcx, rbx
    rcx = v3649;

    // 0x18069e037: shr rcx, 0x3c
    rcx = t57;

    // 0x18069e03b: mov r14, rbx
    r14 = v3649;

    // 0x18069e03e: shr r14, 0x20
    r14 = t58;

    // 0x18069e042: shr r14, cl
    r14 = t59;

    // 0x18069e045: xor r14, rbx
    r14 = t60;

    // 0x18069e048: imul r14, rsi
    r14 = t61;

    // 0x18069e04c: xor r14, r8
    r14 = t62;

    // 0x18069e059: xor rcx, r14
    rcx = t63;

    // 0x18069e05c: mov r13, rdi
    r13 = v3175;

    // 0x18069e066: sub r13, rsi
    r13 = t64;

    // 0x18069e07b: or rcx, r11
    rcx = t65;

    // 0x18069e07e: sete bl
    rbx = t66;

    // 0x18069e08b: mov r14, rdi
    r14 = v3175;

    // 0x18069e08e: xor r14, r11
    r14 = t67;

    // 0x18069e091: imul r14, r11
    r14 = t68;

    // 0x18069e095: mov rcx, r14
    rcx = v3774;

    // 0x18069e098: shr rcx, 0x3c
    rcx = t69;

    // 0x18069e09c: mov r15, r14
    r15 = v3774;

    // 0x18069e09f: shr r15, 0x20
    r15 = t70;

    // 0x18069e0a3: shr r15, cl
    r15 = t71;

    // 0x18069e0a6: xor r15, r14
    r15 = t72;

    // 0x18069e0a9: imul r15, r11
    r15 = t73;

    // 0x18069e0ad: xor r15, r8
    r15 = t74;

    // 0x18069e0c4: sete r8b
    r8 = t75;

    // 0x18069e0d2: mov r11, rax
    r11 = v3838;

    // 0x18069e0d5: mov rsi, rax
    rsi = v3838;

    // 0x18069e0d8: xor r11, rdx
    r11 = v3842;

    // 0x18069e0df: mov rcx, r11
    rcx = v3855;

    // 0x18069e0e6: mov rax, r11
    rax = v3855;

    // 0x18069e0f0: and r8d, ebx
    r8 = t76;

    // 0x18069e0f3: imul r8, r10
    r8 = t77;

    // 0x18069e108: mov r10, rsi
    r10 = v3846;

    // 0x18069e10b: mov rdi, rsi
    rdi = v3846;

    // 0x18069e10e: xor r10, rdx
    r10 = v3907;

    // 0x18069e115: mov rcx, r10
    rcx = v3920;

    // 0x18069e11c: mov r11, r10
    r11 = v3920;

    // 0x18069e130: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2864;

    // 0x18069e148: sub rsi, r8
    rsi = t78;

    // 0x18069e16f: mov r11, rdi
    r11 = v3911;

    // 0x18069e172: xor r11, r10
    r11 = v4019;

    // 0x18069e179: mov rcx, r11
    rcx = v4030;

    // 0x18069e180: mov rbx, r11
    rbx = v4030;

    // 0x18069e187: shr rbx, cl
    rbx = v4045;

    // 0x18069e1bc: mov r11, rdi
    r11 = v3911;

    // 0x18069e1c3: xor r11, r10
    r11 = v4105;

    // 0x18069e1ca: mov rcx, r11
    rcx = v4127;

    // 0x18069e1d1: mov r14, r11
    r14 = v4127;

    // 0x18069e212: mov r11, rdi
    r11 = v3911;

    // 0x18069e215: xor r11, r10
    r11 = v4218;

    // 0x18069e21c: mov rcx, r11
    rcx = v4229;

    // 0x18069e223: mov rdx, r11
    rdx = v4229;

    // 0x18069e23e: add rsi, r8
    rsi = v3892;

    // 0x18069e241: mov rax, rdx
    rax = v4269;

    // 0x18069e244: sub rax, rsi
    rax = t79;

    // 0x18069e251: add rdi, rax
    rdi = t80;

    // 0x18069e25e: mov r9, qword ptr [rbp - 0x10]
    r9 = v2969;

    // 0x18069e262: mov r8, r9
    r8 = v4317;

    // 0x18069e265: xor r8, r10
    r8 = t81;

    // 0x18069e268: imul r8, r10
    r8 = t82;

    // 0x18069e26c: mov rcx, r8
    rcx = v4328;

    // 0x18069e26f: shr rcx, 0x3c
    rcx = t83;

    // 0x18069e273: mov rax, r8
    rax = v4328;

    // 0x18069e276: shr rax, 0x20
    rax = t84;

    // 0x18069e27a: shr rax, cl
    rax = t85;

    // 0x18069e27d: xor rax, r8
    rax = t86;

    // 0x18069e28a: mov r14, r9
    r14 = v4317;

    // 0x18069e28d: xor r14, r11
    r14 = t87;

    // 0x18069e290: imul r14, r11
    r14 = t88;

    // 0x18069e294: mov rcx, r14
    rcx = v4375;

    // 0x18069e297: shr rcx, 0x3c
    rcx = t89;

    // 0x18069e29b: mov r8, r14
    r8 = v4375;

    // 0x18069e29e: shr r8, 0x20
    r8 = t90;

    // 0x18069e2a2: shr r8, cl
    r8 = t91;

    // 0x18069e2a5: imul rax, r10
    rax = t92;

    // 0x18069e2a9: xor r8, r14
    r8 = t93;

    // 0x18069e2ac: imul r8, r11
    r8 = t94;

    // 0x18069e2c1: xor rax, r8
    rax = t95;

    // 0x18069e2d3: setne dl
    rdx = t96;

    // 0x18069e2da: sete bl
    rbx = t97;

    // 0x18069e2ea: mov r10, r9
    r10 = v4317;

    // 0x18069e2ed: xor r10, rax
    r10 = t98;

    // 0x18069e2f0: imul r10, rax
    r10 = t99;

    // 0x18069e2f4: mov rcx, r10
    rcx = v4497;

    // 0x18069e2f7: shr rcx, 0x3c
    rcx = t100;

    // 0x18069e2fb: mov r11, r10
    r11 = v4497;

    // 0x18069e2fe: shr r11, 0x20
    r11 = t101;

    // 0x18069e302: shr r11, cl
    r11 = t102;

    // 0x18069e305: xor r11, r10
    r11 = t103;

    // 0x18069e308: imul r11, rax
    r11 = t104;

    // 0x18069e30c: xor r11, r8
    r11 = t105;

    // 0x18069e31e: setne cl
    rcx = t106;

    // 0x18069e325: sete r12b
    r12 = t107;

    // 0x18069e337: mov r10, r9
    r10 = v4317;

    // 0x18069e33a: xor r10, rax
    r10 = t108;

    // 0x18069e33d: imul r10, rax
    r10 = t109;

    // 0x18069e341: mov rcx, r10
    rcx = v4591;

    // 0x18069e344: shr rcx, 0x3c
    rcx = t110;

    // 0x18069e348: mov r11, r10
    r11 = v4591;

    // 0x18069e34b: shr r11, 0x20
    r11 = t111;

    // 0x18069e34f: shr r11, cl
    r11 = t112;

    // 0x18069e352: xor r11, r10
    r11 = t113;

    // 0x18069e355: imul r11, rax
    r11 = t114;

    // 0x18069e359: xor r11, r8
    r11 = t115;

    // 0x18069e36b: setne cl
    rcx = t116;

    // 0x18069e372: sete r10b
    r10 = t117;

    // 0x18069e384: xor r9, rax
    r9 = t118;

    // 0x18069e387: imul r9, rax
    r9 = t119;

    // 0x18069e38b: mov rcx, r9
    rcx = v4683;

    // 0x18069e38e: shr rcx, 0x3c
    rcx = t120;

    // 0x18069e392: mov rdx, r9
    rdx = v4683;

    // 0x18069e395: shr rdx, 0x20
    rdx = t121;

    // 0x18069e399: shr rdx, cl
    rdx = t122;

    // 0x18069e39c: xor rdx, r9
    rdx = t123;

    // 0x18069e39f: imul rdx, rax
    rdx = t124;

    // 0x18069e3a3: xor rdx, r8
    rdx = t125;

    // 0x18069e3ad: add rdi, rsi
    rdi = v4287;

    // 0x18069e3bc: sub rdx, rdi
    rdx = t126;

    // 0x18069e3bf: mov r8, rdi
    r8 = v4741;

    // 0x18069e3cc: mov rdi, r14
    rdi = v4751;

    // 0x18069e3cf: xor rdi, rsi
    rdi = v4763;

    // 0x18069e3d6: mov rcx, rdi
    rcx = v4774;

    // 0x18069e3dd: mov rax, rdi
    rax = v4774;

    // 0x18069e3f1: add r11, rdx
    r11 = t127;

    // 0x18069e405: mov rdi, r14
    rdi = v4751;

    // 0x18069e408: xor rdi, rdx
    rdi = v4824;

    // 0x18069e40f: mov rcx, rdi
    rcx = v4835;

    // 0x18069e416: mov rsi, rdi
    rsi = v4835;

    // 0x18069e41d: shr rsi, cl
    rsi = v4850;

    // 0x18069e427: mov ecx, r12d
    rcx = t128;

    // 0x18069e42a: and cl, bl
    rcx = t129;

    // 0x18069e42c: and cl, r10b
    rcx = t130;

    // 0x18069e42f: movzx ecx, cl
    rcx = t131;

    // 0x18069e440: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2804;

    // 0x18069e444: mov r13, qword ptr [rbp - 0x80]
    r13 = v3377;

    // 0x18069e44b: lea rdx, [r8 + r11]
    rdx = v4761;

    // 0x18069e453: mov r10, r8
    r10 = v4761;

    // 0x18069e45a: neg rdx
    rdx = t132;

    // 0x18069e46f: mov r15, rdx
    r15 = v4987;

    // 0x18069e4a0: mov rdx, r14
    rdx = v4751;

    // 0x18069e4a3: xor rdx, rax
    rdx = v5039;

    // 0x18069e4aa: mov rcx, rdx
    rcx = v5050;

    // 0x18069e4b1: mov rdi, rdx
    rdi = v5050;

    // 0x18069e4ea: mov rdx, r14
    rdx = v4751;

    // 0x18069e4ed: xor rdx, rax
    rdx = v5125;

    // 0x18069e4f4: mov rcx, rdx
    rcx = v5136;

    // 0x18069e4fb: mov rdi, rdx
    rdi = v5136;

    // 0x18069e502: shr rdi, cl
    rdi = v5151;

    // 0x18069e526: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3732;

    // 0x18069e543: mov rdi, r14
    rdi = v4751;

    // 0x18069e546: xor rdi, rdx
    rdi = v5231;

    // 0x18069e54d: mov rcx, rdi
    rcx = v5242;

    // 0x18069e554: mov r9, rdi
    r9 = v5242;

    // 0x18069e568: sub r9, r10
    r9 = t133;

    // 0x18069e56b: sub r9, r11
    r9 = v5289;

    // 0x18069e56e: sub r9, r15
    r9 = v5297;

    // 0x18069e57b: add rcx, r9
    rcx = t134;

    // 0x18069e5ac: mov rax, r14
    rax = v4751;

    // 0x18069e5b3: mov r10, r8
    r10 = v5218;

    // 0x18069e5db: or r15, rcx
    r15 = v5475;

    // 0x18069e5e0: mov r12, r14
    r12 = v4751;

    // 0x18069e5e7: mov r9, r8
    r9 = v5218;

    // 0x18069e649: or rdi, r15
    rdi = v5664;

    // 0x18069e6a3: btr rdi, 0x3f
    rdi = v5671;

    // 0x18069e6a8: or rdi, rax
    rdi = v5833;

    // 0x18069e6b5: mov rsi, rdi
    rsi = v5843;

    // 0x18069e6b8: xor rsi, rdx
    rsi = v5850;

    // 0x18069e6bf: mov rcx, rsi
    rcx = v5861;

    // 0x18069e6c6: mov rax, rsi
    rax = v5861;

    // 0x18069e6dd: mov r9, rdi
    r9 = v5843;

    // 0x18069e6e0: xor rdi, rsi
    rdi = v5897;

    // 0x18069e6e7: mov rcx, rdi
    rcx = v5908;

    // 0x18069e6ee: mov r8, rdi
    r8 = v5908;

    // 0x18069e718: mov rdi, rdx
    rdi = v5976;

    // 0x18069e72c: mov rdx, r9
    rdx = v5899;

    // 0x18069e72f: xor rdx, rax
    rdx = v5991;

    // 0x18069e736: mov rcx, rdx
    rcx = v6002;

    // 0x18069e73d: mov rsi, rdx
    rsi = v6002;

    // 0x18069e775: mov rdx, r9
    rdx = v5899;

    // 0x18069e77f: xor rdx, rax
    rdx = v6077;

    // 0x18069e786: mov rcx, rdx
    rcx = v6099;

    // 0x18069e78d: mov rsi, rdx
    rsi = v6099;

    // 0x18069e7cc: mov rsi, r9
    rsi = v5899;

    // 0x18069e7cf: xor rsi, rdx
    rsi = v6190;

    // 0x18069e7d6: mov rcx, rsi
    rcx = v6201;

    // 0x18069e7dd: mov rdi, rsi
    rdi = v6201;

    // 0x18069e7f8: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4987;

    // 0x18069e7ff: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4955;

    // 0x18069e803: sub rcx, rsi
    rcx = v6261;

    // 0x18069e806: mov r8, qword ptr [rbp - 0x108]
    r8 = v5343;

    // 0x18069e80d: sub rcx, r8
    rcx = v6263;

    // 0x18069e810: mov rdx, rcx
    rdx = v6273;

    // 0x18069e820: add rcx, rdx
    rcx = t135;

    // 0x18069e823: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4761;

    // 0x18069e827: add rdx, qword ptr [rbp - 0xe8]
    rdx = t136;

    // 0x18069e82e: add rdx, qword ptr [rbp - 0x38]
    rdx = v6303;

    // 0x18069e832: add rdx, rsi
    rdx = v6311;

    // 0x18069e835: add rdx, r8
    rdx = v6319;

    // 0x18069e841: mov rsi, rax
    rsi = v6337;

    // 0x18069e84e: add rdx, rax
    rdx = t137;

    // 0x18069e851: add rdx, rcx
    rdx = v6352;

    // 0x18069e858: mov rax, qword ptr [rbp - 0x50]
    rax = v4561;

    // 0x18069e85c: or rax, qword ptr [rbp - 0x58]
    rax = t138;

    // 0x18069e860: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4655;

    // 0x18069e864: or rdx, rax
    rdx = t139;

    // 0x18069e867: mov rax, qword ptr [rbp - 0x18]
    rax = v5325;

    // 0x18069e86b: or rax, qword ptr [rbp - 0xc8]
    rax = v4974;

    // 0x18069e872: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2834;

    // 0x18069e876: or rdx, rcx
    rdx = t140;

    // 0x18069e879: or rdx, rax
    rdx = v6408;

    // 0x18069e87c: mov r11, rax
    r11 = v6399;

    // 0x18069e87f: or rdx, rsi
    rdx = v6415;

    // 0x18069e882: mov rbx, rsi
    rbx = v6348;

    // 0x18069e88f: imul rax, rdx
    rax = t141;

    // 0x18069e89d: add rdx, rax
    rdx = t142;

    // 0x18069e8a0: imul rdx, qword ptr [rbp - 0x68]
    rdx = t143;

    // 0x18069e8a9: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2804;

    // 0x18069e8b9: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4421;

    // 0x18069e8c0: or rax, rdi
    rax = v6479;

    // 0x18069e8cd: mov r15, rax
    r15 = v6488;

    // 0x18069e8d0: imul r15, rcx
    r15 = v6495;

    // 0x18069e8de: imul rax, rdx
    rax = v6503;

    // 0x18069e8ef: mov r10, qword ptr [rbp - 0x78]
    r10 = v2952;

    // 0x18069e8f3: imul rcx, r10
    rcx = t144;

    // 0x18069e8f7: add rcx, rax
    rcx = v6521;

    // 0x18069e8fa: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4896;

    // 0x18069e905: sub rax, rcx
    rax = v6509;

    // 0x18069e908: mov r9, rcx
    r9 = v6535;

    // 0x18069e90b: mov rcx, rbx
    rcx = v6431;

    // 0x18069e912: or rcx, r11
    rcx = v6422;

    // 0x18069e91d: add r15, r10
    r15 = t145;

    // 0x18069e920: add r15, r9
    r15 = v6584;

    // 0x18069e923: add r15, rdx
    r15 = t146;

    // 0x18069e926: add r15, rcx
    r15 = v6600;

    // 0x18069e94b: mov r10, rax
    r10 = v6638;

    // 0x18069e94e: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3216;

    // 0x18069e955: xor r10, rdx
    r10 = t147;

    // 0x18069e962: mov r14, qword ptr [rbp - 0x70]
    r14 = v2986;

    // 0x18069e966: imul rax, r14
    rax = t148;

    // 0x18069e96a: sub r14, r10
    r14 = t149;

    // 0x18069e96d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3964;

    // 0x18069e971: or rcx, rdi
    rcx = v6486;

    // 0x18069e97c: sub rax, r10
    rax = t150;

    // 0x18069e97f: sub rax, rcx
    rax = v6708;

    // 0x18069e986: add rax, rcx
    rax = v6704;

    // 0x18069e9a7: xor r13, rdx
    r13 = t151;

    // 0x18069e9ae: sub r13, r10
    r13 = t152;

    // 0x18069e9b1: mov rcx, r13
    rcx = v6784;

    // 0x18069e9b4: sub rcx, rax
    rcx = v6792;

    // 0x18069e9b7: sub r14, rax
    r14 = v6676;

    // 0x18069e9ba: add rax, r10
    rax = v6661;

    // 0x18069e9c1: add rax, rcx
    rax = v6810;

    // 0x18069e9c4: sub r14, rcx
    r14 = v6802;

    // 0x18069e9cb: add r14, rax
    r14 = v6822;

    // 0x18069e9d8: imul r10, qword ptr [rbp - 0xe0]
    r10 = t153;

    // 0x18069e9e0: mov rax, qword ptr [rbp - 0x60]
    rax = v3911;

    // 0x18069e9e4: lea r8d, [rax + r10]
    r8 = t154;

    // 0x18069e9ed: mov rcx, rax
    rcx = v6868;

    // 0x18069e9f0: mov eax, r8d
    rax = t154;

    // 0x18069e9f3: sub r8d, ecx
    r8 = t154;

    // 0x18069ea0c: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3242;

    // 0x18069ea13: mov rbx, r11
    rbx = v6910;

    // 0x18069ea16: and rbx, rcx
    rbx = t155;

    // 0x18069ea19: mov edx, r10d
    rdx = t156;

    // 0x18069ea21: and edx, esi
    rdx = t157;

    // 0x18069ea23: and eax, esi
    rax = t158;

    // 0x18069ea25: and r8d, esi
    r8 = t159;

    // 0x18069ea28: mov rdi, r10
    rdi = v6852;

    // 0x18069ea2b: shr rdi, 0x1d
    rdi = t160;

    // 0x18069ea2f: mov r9d, edi
    r9 = t161;

    // 0x18069ea32: and r9d, esi
    r9 = t162;

    // 0x18069ea3b: adc edi, 0
    rdi = t163;

    // 0x18069ea3e: mov r12d, edi
    r12 = t163;

    // 0x18069ea41: and r12d, esi
    r12 = t164;

    // 0x18069ea47: sbb edi, 0
    rdi = t163;

    // 0x18069ea4a: and esi, edi
    rsi = t165;

    // 0x18069ea4f: shl rdi, 0x1d
    rdi = t166;

    // 0x18069ea53: or r8, rdi
    r8 = t167;

    // 0x18069ea56: mov r9, r8
    r9 = v7042;

    // 0x18069ea59: and r9, rcx
    r9 = t168;

    // 0x18069ea5c: shr r8, 0x1a
    r8 = t169;

    // 0x18069ea60: and r8, rcx
    r8 = t170;

    // 0x18069ea63: mov rax, r11
    rax = v6910;

    // 0x18069ea66: mov rdx, r11
    rdx = v6910;

    // 0x18069ea69: shr rdx, 0x1a
    rdx = t171;

    // 0x18069ea6d: and rdx, rcx
    rdx = t172;

    // 0x18069ea70: shr rax, 0x34
    rax = t173;

    // 0x18069ea74: imul eax, r9d
    rax = t174;

    // 0x18069ea78: mov rdi, r9
    rdi = v7051;

    // 0x18069ea7b: imul r9, rbx
    r9 = t175;

    // 0x18069ea7f: imul rdi, rdx
    rdi = t176;

    // 0x18069ea83: imul edx, r8d
    rdx = t177;

    // 0x18069ea87: mov rsi, r8
    rsi = v7065;

    // 0x18069ea8a: imul rsi, rbx
    rsi = t178;

    // 0x18069ea8e: mov rcx, rsi
    rcx = v7119;

    // 0x18069ea91: shl rcx, 0x1a
    rcx = t179;

    // 0x18069ea95: mov r8, rdi
    r8 = v7108;

    // 0x18069ea98: shl r8, 0x1a
    r8 = t180;

    // 0x18069ea9c: add r8, r9
    r8 = t181;

    // 0x18069ea9f: mov r11, r8
    r11 = v7141;

    // 0x18069eaa2: add r8, rcx
    r8 = t182;

    // 0x18069eaaf: and r11, rcx
    r11 = t183;

    // 0x18069eab2: and r8, rcx
    r8 = t184;

    // 0x18069eab5: add eax, edx
    rax = t185;

    // 0x18069eab7: shr rdi, 0x1a
    rdi = t186;

    // 0x18069eabb: add edi, eax
    rdi = t187;

    // 0x18069eabd: shr rsi, 0x1a
    rsi = t188;

    // 0x18069eac1: add esi, edi
    rsi = t189;

    // 0x18069eac8: seta dl
    rdx = t190;

    // 0x18069eacb: mov ecx, dword ptr [rbp - 0x38]
    rcx = t165;

    // 0x18069eace: mov eax, ecx
    rax = t165;

    // 0x18069ead0: shr eax, 0x17
    rax = t191;

    // 0x18069ead3: shr r10, 0x3a
    r10 = t192;

    // 0x18069eadb: adc r10b, 0
    r10 = v7245;

    // 0x18069eae7: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6360;

    // 0x18069eaeb: lea rcx, [rcx + rdi]
    rcx = t193;

    // 0x18069eaef: mov r12, qword ptr [rbp - 0x128]
    r12 = v2673;

    // 0x18069eafa: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6449;

    // 0x18069eb0d: sbb r10b, 0
    r10 = v7260;

    // 0x18069eb11: movzx ecx, r10b
    rcx = t194;

    // 0x18069eb15: shl ecx, 6
    rcx = t195;

    // 0x18069eb18: or ecx, eax
    rcx = t196;

    // 0x18069eb1a: and ecx, 0xfff
    rcx = t197;

    // 0x18069eb20: imul ebx, ecx
    rbx = t198;

    // 0x18069eb23: add ebx, esi
    rbx = t199;

    // 0x18069eb28: adc edx, ebx
    rdx = t200;

    // 0x18069eb2a: shl rdx, 0x34
    rdx = t201;

    // 0x18069eb2e: or rdx, r8
    rdx = t202;

    // 0x18069eb3b: imul rcx, rdx
    rcx = t203;

    // 0x18069eb49: imul rsi, rdx
    rsi = t204;

    // 0x18069eb4d: mov rax, qword ptr [rbp - 0xd8]
    rax = v3177;

    // 0x18069eb54: mov r8, qword ptr [rbp - 0x60]
    r8 = v6890;

    // 0x18069eb69: add rcx, rax
    rcx = t205;

    // 0x18069eb6c: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6686;

    // 0x18069eb7e: mov r14, qword ptr [rbp - 0x28]
    r14 = v2804;

    // 0x18069eb85: add r8, rcx
    r8 = v7425;

    // 0x18069eb8b: add rsi, rax
    rsi = t206;

    // 0x18069eb8e: sub rsi, rcx
    rsi = v7480;

    // 0x18069eb91: mov r15, qword ptr [rbp - 0xa8]
    r15 = v4896;

    // 0x18069eb9c: sub rdi, rsi
    rdi = v7472;

    // 0x18069ebac: add rax, qword ptr [rbp - 0xe0]
    rax = t207;

    // 0x18069ebb3: sub rax, rcx
    rax = v7520;

    // 0x18069ebb6: add rcx, rdx
    rcx = v7427;

    // 0x18069ebb9: sub rax, rsi
    rax = v7528;

    // 0x18069ebbc: add rcx, rsi
    rcx = v7536;

    // 0x18069ebbf: mov r10, qword ptr [rbp - 0x50]
    r10 = v6422;

    // 0x18069ebc7: sub rax, r8
    rax = v7544;

    // 0x18069ebca: add rcx, r8
    rcx = v7552;

    // 0x18069ebda: mov r11, qword ptr [rbp - 0x40]
    r11 = v6431;

    // 0x18069ebec: mov r9, qword ptr [rbp - 0x118]
    r9 = v5899;

    // 0x18069ebf3: mov r8, r9
    r8 = v7600;

    // 0x18069ebf6: xor r8, rdi
    r8 = v7598;

    // 0x18069ebfd: mov rcx, r8
    rcx = v7611;

    // 0x18069ec04: mov rdx, r8
    rdx = v7611;

    // 0x18069ec0e: add rsi, rax
    rsi = v7584;

    // 0x18069ec2a: mov rdi, r9
    rdi = v7600;

    // 0x18069ec2d: xor rdi, rsi
    rdi = v7670;

    // 0x18069ec34: mov rcx, rdi
    rcx = v7681;

    // 0x18069ec3b: mov rax, rdi
    rax = v7681;

    // 0x18069ec6a: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3203;

    // 0x18069ec71: sub rdx, rsi
    rdx = t208;

    // 0x18069ec7e: add rcx, rdx
    rcx = t209;

    // 0x18069ec85: add rcx, rsi
    rcx = v7743;

    // 0x18069ec90: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3216;

    // 0x18069ec97: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6661;

    // 0x18069ec9b: sub rdx, rsi
    rdx = t210;

    // 0x18069ec9e: mov rcx, rbx
    rcx = v7447;

    // 0x18069eca1: mov r9, r15
    r9 = v7496;

    // 0x18069eca4: or rcx, r15
    rcx = v7496;

    // 0x18069ecab: add rsi, rcx
    rsi = v7788;

    // 0x18069ecae: sub r13, rcx
    r13 = v6784;

    // 0x18069ecb1: sub rdx, rcx
    rdx = v7790;

    // 0x18069ecb8: add rsi, r13
    rsi = v7813;

    // 0x18069ecbb: sub rdx, r13
    rdx = v7829;

    // 0x18069ecc2: mov r13, r11
    r13 = v7592;

    // 0x18069ecc5: add rdx, rsi
    rdx = v7841;

    // 0x18069ecda: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3229;

    // 0x18069ece5: mov r8, qword ptr [rbp - 0x78]
    r8 = v6618;

    // 0x18069ecfd: add r8, rcx
    r8 = v7890;

    // 0x18069ed0a: add r8, rdx
    r8 = v7914;

    // 0x18069ed0d: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6738;

    // 0x18069ed14: mov r11, r8
    r11 = v7942;

    // 0x18069ed43: add r11, rsi
    r11 = v7960;

    // 0x18069ed56: add rcx, qword ptr [rbp - 0x20]
    rcx = v6638;

    // 0x18069ed5a: add rcx, rdx
    rcx = v8017;

    // 0x18069ed5d: add rcx, rsi
    rcx = v8025;

    // 0x18069ed64: add rcx, rdi
    rcx = v8033;

    // 0x18069ed8a: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3242;

    // 0x18069ed91: sub rax, rdx
    rax = t211;

    // 0x18069ed9e: add rcx, rax
    rcx = t212;

    // 0x18069eda5: add rcx, rdx
    rcx = v8079;

    // 0x18069eda8: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3268;

    // 0x18069edc0: mov r8, qword ptr [rbp - 0x160]
    r8 = v3255;

    // 0x18069edda: mov al, byte ptr [rbp - 2]
    rax = t213;

    // 0x18069eddd: and al, byte ptr [rbp - 1]
    rax = t214;

    // 0x18069ede0: and al, byte ptr [rbp - 3]
    rax = t215;

    // 0x18069ede3: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2864;

    // 0x18069edf4: movzx r15d, al
    r15 = t216;

    // 0x18069edfd: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3377;

    // 0x18069ee20: mov r10, rdi
    r10 = v8191;

    // 0x18069ee4b: mov rax, qword ptr [rbp - 0x120]
    rax = v5976;

    // 0x18069ee64: add rdx, r8
    rdx = v8309;

    // 0x18069ee67: add rax, qword ptr [rbp - 0x170]
    rax = v2910;

    // 0x18069eea6: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4723;

    // 0x18069eead: sub rdx, rax
    rdx = v8389;

    // 0x18069eeba: add rcx, rdx
    rcx = t217;

    // 0x18069eec1: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3162;

    // 0x18069eec8: add rax, rsi
    rax = v8413;

    // 0x18069eecb: add rax, rcx
    rax = v8415;

    // 0x18069eeec: add rdx, rcx
    rdx = v8443;

    // 0x18069ef2f: mov rax, qword ptr [rbp - 0x30]
    rax = v6686;

    // 0x18069ef45: add rax, rdx
    rax = v8527;

    // 0x18069ef4c: sub rdx, rax
    rdx = v8523;

    // 0x18069ef4f: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4974;

    // 0x18069ef5a: sub rdx, rcx
    rdx = v8541;

    // 0x18069ef5d: mov rdi, rcx
    rdi = v8551;

    // 0x18069ef6a: add rcx, rdx
    rcx = v8565;

    // 0x18069ef72: sub rdx, rcx
    rdx = v8555;

    // 0x18069ef75: mov rsi, rdx
    rsi = v8579;

    // 0x18069ef82: add rdx, rsi
    rdx = v8589;

    // 0x18069ef89: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6360;

    // 0x18069ef8d: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3177;

    // 0x18069ef94: add rsi, r9
    rsi = t218;

    // 0x18069ef97: add rsi, 0x4c1d2
    rsi = t219;

    // 0x18069ef9e: add rax, r8
    rax = v8519;

    // 0x18069efa1: add rax, rdi
    rax = v8563;

    // 0x18069efa4: add rax, rcx
    rax = v8575;

    // 0x18069efa7: add rax, rdx
    rax = v8599;

    // 0x18069efb4: add rcx, rax
    rcx = v8655;

    // 0x18069efb7: add rcx, rsi
    rcx = t220;

    // 0x18069efc1: pop rbp
    rbp = v2057;

    // 0x1803eeb17: mov rsp, r12
    rsp = v7282;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7295;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6608;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6842;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7640;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7767;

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
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7863;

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
    rax = v8045;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8103;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v8713;

    // 0x180198970: mov r8, rcx
    r8 = v8713;

    // 0x180198973: imul r8, rax
    r8 = t221;

    // 0x180198977: mov r14, r8
    r14 = v8851;

    // 0x18019897a: shr r14, 0x20
    r14 = t222;

    // 0x18019897e: mov rcx, r8
    rcx = v8851;

    // 0x180198981: shr rcx, 0x3c
    rcx = t223;

    // 0x180198985: shr r14, cl
    r14 = t224;

    // 0x180198988: mov rsi, rdx
    rsi = v8715;

    // 0x18019898b: xor r14, r8
    r14 = t225;

    // 0x18019898e: imul r14, rax
    r14 = t226;

    // 0x180198992: xor r14, rdi
    r14 = t227;

    // 0x18019899f: imul rax, r14
    rax = t228;

    // 0x1801989aa: neg rax
    rax = t229;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t230;

    // 0x1801989c6: neg rax
    rax = t231;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t232;

    // 0x1801989e2: neg rax
    rax = t233;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t234;

    // 0x180198a01: xor r8, rdi
    r8 = t235;

    // 0x180198a04: xor r8, rax
    r8 = t236;

    // 0x180198a11: imul rax, r14
    rax = t237;

    // 0x180198a1c: sub r9, rax
    r9 = t238;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t239;
    *(uint8_t*)0x7fff001fee4e = t240;
    *(uint8_t*)0x7fff001fee4d = t241;
    *(uint8_t*)0x7fff001fee4c = t242;
    *(uint8_t*)0x7fff001fee4b = t243;
    *(uint8_t*)0x7fff001fee4a = t244;
    *(uint8_t*)0x7fff001fee49 = t245;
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
    *(uint8_t*)0x7fff001fee7f = t246;
    *(uint8_t*)0x7fff001fee7e = t247;
    *(uint8_t*)0x7fff001fee7d = t248;
    *(uint8_t*)0x7fff001fee7c = t249;
    *(uint8_t*)0x7fff001fee7b = t250;
    *(uint8_t*)0x7fff001fee7a = t251;
    *(uint8_t*)0x7fff001fee79 = t252;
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
    *(uint8_t*)0x7fff001fee27 = t253;
    *(uint8_t*)0x7fff001fee26 = t254;
    *(uint8_t*)0x7fff001fee25 = t255;
    *(uint8_t*)0x7fff001fee24 = t256;
    *(uint8_t*)0x7fff001fee23 = t257;
    *(uint8_t*)0x7fff001fee22 = t258;
    *(uint8_t*)0x7fff001fee21 = t259;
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
    *(uint8_t*)0x7fff001feebf = t260;
    *(uint8_t*)0x7fff001feebe = t261;
    *(uint8_t*)0x7fff001feebd = t262;
    *(uint8_t*)0x7fff001feebc = t263;
    *(uint8_t*)0x7fff001feebb = t264;
    *(uint8_t*)0x7fff001feeba = t265;
    *(uint8_t*)0x7fff001feeb9 = t266;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t267;
    *(uint8_t*)0x7fff001feec6 = t268;
    *(uint8_t*)0x7fff001feec5 = t269;
    *(uint8_t*)0x7fff001feec4 = t270;
    *(uint8_t*)0x7fff001feec3 = t271;
    *(uint8_t*)0x7fff001feec2 = t272;
    *(uint8_t*)0x7fff001feec1 = t273;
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
    *(uint8_t*)0x7fff001feee7 = t274;
    *(uint8_t*)0x7fff001feee6 = t275;
    *(uint8_t*)0x7fff001feee5 = t276;
    *(uint8_t*)0x7fff001feee4 = t277;
    *(uint8_t*)0x7fff001feee3 = t278;
    *(uint8_t*)0x7fff001feee2 = t279;
    *(uint8_t*)0x7fff001feee1 = t280;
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
    *(uint8_t*)0x7fff001feeff = t281;
    *(uint8_t*)0x7fff001feefe = t282;
    *(uint8_t*)0x7fff001feefd = t283;
    *(uint8_t*)0x7fff001feefc = t284;
    *(uint8_t*)0x7fff001feefb = t285;
    *(uint8_t*)0x7fff001feefa = t286;
    *(uint8_t*)0x7fff001feef9 = t287;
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
    *(uint8_t*)0x7fff001fef0f = t288;
    *(uint8_t*)0x7fff001fef0e = t289;
    *(uint8_t*)0x7fff001fef0d = t290;
    *(uint8_t*)0x7fff001fef0c = t291;
    *(uint8_t*)0x7fff001fef0b = t292;
    *(uint8_t*)0x7fff001fef0a = t293;
    *(uint8_t*)0x7fff001fef09 = t294;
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
    *(uint8_t*)0x7fff001fef37 = t295;
    *(uint8_t*)0x7fff001fef36 = t296;
    *(uint8_t*)0x7fff001fef35 = t297;
    *(uint8_t*)0x7fff001fef34 = t298;
    *(uint8_t*)0x7fff001fef33 = t299;
    *(uint8_t*)0x7fff001fef32 = t300;
    *(uint8_t*)0x7fff001fef31 = t301;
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
    *(uint8_t*)0x7fff001fef67 = t302;
    *(uint8_t*)0x7fff001fef66 = t303;
    *(uint8_t*)0x7fff001fef65 = t304;
    *(uint8_t*)0x7fff001fef64 = t305;
    *(uint8_t*)0x7fff001fef63 = t306;
    *(uint8_t*)0x7fff001fef62 = t307;
    *(uint8_t*)0x7fff001fef61 = t308;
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
    *(uint8_t*)0x7fff001fef7f = t309;
    *(uint8_t*)0x7fff001fef7e = t310;
    *(uint8_t*)0x7fff001fef7d = t311;
    *(uint8_t*)0x7fff001fef7c = t312;
    *(uint8_t*)0x7fff001fef7b = t313;
    *(uint8_t*)0x7fff001fef7a = t314;
    *(uint8_t*)0x7fff001fef79 = t315;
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
    *(uint8_t*)0x7fff001fefbf = t316;
    *(uint8_t*)0x7fff001fefbe = t317;
    *(uint8_t*)0x7fff001fefbd = t318;
    *(uint8_t*)0x7fff001fefbc = t319;
    *(uint8_t*)0x7fff001fefbb = t320;
    *(uint8_t*)0x7fff001fefba = t321;
    *(uint8_t*)0x7fff001fefb9 = t322;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e0a25: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800c7f18: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800c7f29: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18069dd46: push rbp
    *(uint8_t*)0x7fff001fee37 = t316;
    *(uint8_t*)0x7fff001fee36 = t317;
    *(uint8_t*)0x7fff001fee35 = t318;
    *(uint8_t*)0x7fff001fee34 = t319;
    *(uint8_t*)0x7fff001fee33 = t320;
    *(uint8_t*)0x7fff001fee32 = t321;
    *(uint8_t*)0x7fff001fee31 = t322;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18069dd6b: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x2b;
    *(uint8_t*)0x7fff001fee0e = 0x8;
    *(uint8_t*)0x7fff001fee0d = 0x62;
    *(uint8_t*)0x7fff001fee0c = 0xe2;
    *(uint8_t*)0x7fff001fee0b = 0xc7;
    *(uint8_t*)0x7fff001fee0a = 0x48;
    *(uint8_t*)0x7fff001fee09 = 0x34;
    *(uint64_t*)0x7fff001fee08 = v2804;

    // 0x18069dd7b: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xc12074004b114b07;

    // 0x18069dd81: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2834;

    // 0x18069dd91: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xc12074004b114b08;

    // 0x18069dd97: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2864;

    // 0x18069ddaf: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x99;
    *(uint8_t*)0x7fff001fecce = 0x5a;
    *(uint8_t*)0x7fff001feccd = 0x3b;
    *(uint8_t*)0x7fff001feccc = 0xc5;
    *(uint8_t*)0x7fff001feccb = 0xc1;
    *(uint8_t*)0x7fff001fecca = 0x10;
    *(uint8_t*)0x7fff001fecc9 = 0x36;
    *(uint64_t*)0x7fff001fecc8 = v2883;

    // 0x18069ddc8: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v2910;

    // 0x18069ddd6: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v2931;

    // 0x18069dde2: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t323;
    *(uint8_t*)0x7fff001fedbe = t324;
    *(uint8_t*)0x7fff001fedbd = t325;
    *(uint8_t*)0x7fff001fedbc = t326;
    *(uint8_t*)0x7fff001fedbb = t327;
    *(uint8_t*)0x7fff001fedba = t328;
    *(uint8_t*)0x7fff001fedb9 = t329;
    *(uint64_t*)0x7fff001fedb8 = v2952;

    // 0x18069ddfd: mov ebx, r10d
    *(bytes<0>*)<sym> = t330;

    // 0x18069de00: and ebx, edi
    *(bytes<0>*)<sym> = t331;

    // 0x18069de07: lea edx, [r11 + r10]
    *(bytes<0>*)<sym> = t332;

    // 0x18069de0b: and edx, edi
    *(bytes<0>*)<sym> = t333;

    // 0x18069de10: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t334;
    *(uint8_t*)0x7fff001fedc6 = t335;
    *(uint8_t*)0x7fff001fedc5 = t336;
    *(uint8_t*)0x7fff001fedc4 = t337;
    *(uint8_t*)0x7fff001fedc3 = t338;
    *(uint8_t*)0x7fff001fedc2 = t339;
    *(uint8_t*)0x7fff001fedc1 = t340;
    *(uint64_t*)0x7fff001fedc0 = v2986;

    // 0x18069de1e: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t341;
    *(uint8_t*)0x7fff001fee26 = t342;
    *(uint8_t*)0x7fff001fee25 = t343;
    *(uint8_t*)0x7fff001fee24 = t344;
    *(uint8_t*)0x7fff001fee23 = t345;
    *(uint8_t*)0x7fff001fee22 = t346;
    *(uint8_t*)0x7fff001fee21 = t347;
    *(uint64_t*)0x7fff001fee20 = v2969;

    // 0x18069de26: mov r10d, r9d
    *(bytes<0>*)<sym> = t348;

    // 0x18069de29: and r10d, edi
    *(bytes<0>*)<sym> = t349;

    // 0x18069de2e: cmp ebx, edx
    *(bytes<0>*)<sym> = t350;

    // 0x18069de34: add r8d, esi
    *(bytes<0>*)<sym> = t351;

    // 0x18069de37: add r9d, r8d
    *(bytes<0>*)<sym> = t352;

    // 0x18069de52: and ebx, edi
    *(bytes<0>*)<sym> = t353;

    // 0x18069de54: cmp r10d, ebx
    *(bytes<0>*)<sym> = t354;

    // 0x18069de68: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x18069de73: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0xe9;
    *(uint8_t*)0x7fff001fed4e = 0xeb;
    *(uint8_t*)0x7fff001fed4d = 0x6d;
    *(uint8_t*)0x7fff001fed4c = 0x65;
    *(uint8_t*)0x7fff001fed4b = 0x91;
    *(uint8_t*)0x7fff001fed4a = 0xc4;
    *(uint8_t*)0x7fff001fed49 = 0xd1;
    *(uint64_t*)0x7fff001fed48 = v3162;

    // 0x18069de84: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v3177;

    // 0x18069de93: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t355;
    *(uint8_t*)0x7fff001fed56 = t356;
    *(uint8_t*)0x7fff001fed55 = t357;
    *(uint8_t*)0x7fff001fed54 = t358;
    *(uint8_t*)0x7fff001fed53 = t359;
    *(uint8_t*)0x7fff001fed52 = t360;
    *(uint8_t*)0x7fff001fed51 = t361;
    *(uint64_t*)0x7fff001fed50 = v3190;

    // 0x18069dea2: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = t362;
    *(uint8_t*)0x7fff001fecee = t363;
    *(uint8_t*)0x7fff001feced = t364;
    *(uint8_t*)0x7fff001fecec = t365;
    *(uint8_t*)0x7fff001feceb = t366;
    *(uint8_t*)0x7fff001fecea = t367;
    *(uint8_t*)0x7fff001fece9 = t368;
    *(uint64_t*)0x7fff001fece8 = v3203;

    // 0x18069deb1: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t369;
    *(uint8_t*)0x7fff001fed76 = t370;
    *(uint8_t*)0x7fff001fed75 = t371;
    *(uint8_t*)0x7fff001fed74 = t372;
    *(uint8_t*)0x7fff001fed73 = t373;
    *(uint8_t*)0x7fff001fed72 = t374;
    *(uint8_t*)0x7fff001fed71 = t375;
    *(uint64_t*)0x7fff001fed70 = v3216;

    // 0x18069dec0: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3229;

    // 0x18069decf: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t376;
    *(uint8_t*)0x7fff001fed66 = t377;
    *(uint8_t*)0x7fff001fed65 = t378;
    *(uint8_t*)0x7fff001fed64 = t379;
    *(uint8_t*)0x7fff001fed63 = t380;
    *(uint8_t*)0x7fff001fed62 = t381;
    *(uint8_t*)0x7fff001fed61 = t382;
    *(uint64_t*)0x7fff001fed60 = v3242;

    // 0x18069dede: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3255;

    // 0x18069deed: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3268;

    // 0x18069def4: movdqu xmmword ptr [rcx + r13], xmm0
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x18069defa: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = t383;

    // 0x18069df1a: movzx ecx, sil
    *(bytes<0>*)<sym> = t384;
    *(bytes<0>*)<sym> = t385;

    // 0x18069df36: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa3b353f7918fc108;

    // 0x18069e029: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t386;
    *(uint8_t*)0x7fff001fedce = t387;
    *(uint8_t*)0x7fff001fedcd = t388;
    *(uint8_t*)0x7fff001fedcc = t389;
    *(uint8_t*)0x7fff001fedcb = t390;
    *(uint8_t*)0x7fff001fedca = t391;
    *(uint8_t*)0x7fff001fedc9 = t392;
    *(uint64_t*)0x7fff001fedc8 = v3175;

    // 0x18069e069: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3377;

    // 0x18069e075: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3732;

    // 0x18069e0bd: cmp r15, rcx
    *(bytes<0>*)<sym> = t393;

    // 0x18069e0f0: and r8d, ebx
    *(bytes<0>*)<sym> = t394;

    // 0x18069e13a: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3964;

    // 0x18069e15c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd1c997dd6697e135;

    // 0x18069e162: mov byte ptr [rbp - 4], dl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x18069e1a1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x6445f9d3908e3092;

    // 0x18069e1ab: mov dword ptr [rbp - 0x9c], r10d
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x18069e1bf: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3911;

    // 0x18069e1f9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x886e8d341f894a75;

    // 0x18069e202: mov dword ptr [rbp - 0x98], edx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x18069e237: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x5;
    *(uint8_t*)0x7fff001fecf6 = 0x70;
    *(uint8_t*)0x7fff001fecf5 = 0x21;
    *(uint8_t*)0x7fff001fecf4 = 0x20;
    *(uint8_t*)0x7fff001fecf3 = 0x35;
    *(uint8_t*)0x7fff001fecf2 = 0x4c;
    *(uint8_t*)0x7fff001fecf1 = 0x12;
    *(uint64_t*)0x7fff001fecf0 = v4269;

    // 0x18069e2b6: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4421;

    // 0x18069e2d0: cmp rax, rcx
    *(bytes<0>*)<sym> = t395;

    // 0x18069e2d6: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4467;

    // 0x18069e2dd: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = t396;
    *(uint8_t*)0x7fff001fee2d = t396;

    // 0x18069e31b: cmp r11, rax
    *(bytes<0>*)<sym> = t397;

    // 0x18069e321: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4561;

    // 0x18069e329: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = t398;
    *(uint8_t*)0x7fff001fee2e = t398;

    // 0x18069e368: cmp r11, rax
    *(bytes<0>*)<sym> = t399;

    // 0x18069e36e: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4655;

    // 0x18069e376: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = t400;
    *(uint8_t*)0x7fff001fee2f = t400;

    // 0x18069e3a6: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t401;
    *(uint8_t*)0x7fff001fecfe = t402;
    *(uint8_t*)0x7fff001fecfd = t403;
    *(uint8_t*)0x7fff001fecfc = t404;
    *(uint8_t*)0x7fff001fecfb = t405;
    *(uint8_t*)0x7fff001fecfa = t406;
    *(uint8_t*)0x7fff001fecf9 = t407;
    *(uint64_t*)0x7fff001fecf8 = v4723;

    // 0x18069e427: mov ecx, r12d
    *(bytes<0>*)<sym> = t408;

    // 0x18069e42f: movzx ecx, cl
    *(bytes<0>*)<sym> = t409;
    *(bytes<0>*)<sym> = t410;

    // 0x18069e435: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4896;

    // 0x18069e44f: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4914;

    // 0x18069e456: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t411;
    *(uint8_t*)0x7fff001fee26 = t412;
    *(uint8_t*)0x7fff001fee25 = t413;
    *(uint8_t*)0x7fff001fee24 = t414;
    *(uint8_t*)0x7fff001fee23 = t415;
    *(uint8_t*)0x7fff001fee22 = t416;
    *(uint8_t*)0x7fff001fee21 = t417;
    *(uint64_t*)0x7fff001fee20 = v4761;

    // 0x18069e45d: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t418;
    *(uint8_t*)0x7fff001fedf6 = t419;
    *(uint8_t*)0x7fff001fedf5 = t420;
    *(uint8_t*)0x7fff001fedf4 = t421;
    *(uint8_t*)0x7fff001fedf3 = t422;
    *(uint8_t*)0x7fff001fedf2 = t423;
    *(uint8_t*)0x7fff001fedf1 = t424;
    *(uint64_t*)0x7fff001fedf0 = v4955;

    // 0x18069e464: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4974;

    // 0x18069e472: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4987;

    // 0x18069e488: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xb7e223a3a90f461f;

    // 0x18069e490: mov dword ptr [rbp - 0x94], edx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x18069e4d1: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x7a5af5c16e932d76;

    // 0x18069e4da: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x18069e523: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x663a9eaa18371be5;

    // 0x18069e533: mov dword ptr [rbp - 0x8c], edx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x18069e583: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5325;

    // 0x18069e58b: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5343;

    // 0x18069e5bc: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069e5c4: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069e5f0: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069e609: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069e616: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069e669: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069e675: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069e689: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069e712: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069e71b: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5976;

    // 0x18069e75d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069e765: mov dword ptr [rbp - 0x88], ecx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x1;
    *(uint32_t*)0x7fff001feda8 = 0x1;

    // 0x18069e778: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5899;

    // 0x18069e7b4: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069e7bc: mov dword ptr [rbp - 0x84], edx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint32_t*)0x7fff001fedac = 0x1;

    // 0x18069e7f1: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0xfb;
    *(uint8_t*)0x7fff001fed06 = 0x42;
    *(uint8_t*)0x7fff001fed05 = 0x9;
    *(uint8_t*)0x7fff001fed04 = 0x25;
    *(uint8_t*)0x7fff001fed03 = 0x12;
    *(uint8_t*)0x7fff001fed02 = 0xa1;
    *(uint8_t*)0x7fff001fed01 = 0xfa;
    *(uint64_t*)0x7fff001fed00 = v6241;

    // 0x18069e854: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t425;
    *(uint8_t*)0x7fff001fee26 = t426;
    *(uint8_t*)0x7fff001fee25 = t427;
    *(uint8_t*)0x7fff001fee24 = t428;
    *(uint8_t*)0x7fff001fee23 = t429;
    *(uint8_t*)0x7fff001fee22 = t430;
    *(uint8_t*)0x7fff001fee21 = t431;
    *(uint64_t*)0x7fff001fee20 = v6360;

    // 0x18069e8a5: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t432;
    *(uint8_t*)0x7fff001fedde = t433;
    *(uint8_t*)0x7fff001feddd = t434;
    *(uint8_t*)0x7fff001feddc = t435;
    *(uint8_t*)0x7fff001feddb = t436;
    *(uint8_t*)0x7fff001fedda = t437;
    *(uint8_t*)0x7fff001fedd9 = t438;
    *(uint64_t*)0x7fff001fedd8 = v6449;

    // 0x18069e90e: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6431;

    // 0x18069e915: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6422;

    // 0x18069e936: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x7a;
    *(uint8_t*)0x7fff001fedbe = 0x4b;
    *(uint8_t*)0x7fff001fedbd = 0xe2;
    *(uint8_t*)0x7fff001fedbc = 0xdd;
    *(uint8_t*)0x7fff001fedbb = 0x87;
    *(uint8_t*)0x7fff001fedba = 0xf;
    *(uint8_t*)0x7fff001fedb9 = 0xbf;
    *(uint64_t*)0x7fff001fedb8 = v6618;

    // 0x18069e947: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x64;
    *(uint8_t*)0x7fff001fee16 = 0x74;
    *(uint8_t*)0x7fff001fee15 = 0xba;
    *(uint8_t*)0x7fff001fee14 = 0xc1;
    *(uint8_t*)0x7fff001fee13 = 0x88;
    *(uint8_t*)0x7fff001fee12 = 0x2d;
    *(uint8_t*)0x7fff001fee11 = 0x30;
    *(uint64_t*)0x7fff001fee10 = v6638;

    // 0x18069e974: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6686;

    // 0x18069e996: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xef;
    *(uint8_t*)0x7fff001fedc6 = 0x2e;
    *(uint8_t*)0x7fff001fedc5 = 0xba;
    *(uint8_t*)0x7fff001fedc4 = 0xd4;
    *(uint8_t*)0x7fff001fedc3 = 0x7d;
    *(uint8_t*)0x7fff001fedc2 = 0x7b;
    *(uint8_t*)0x7fff001fedc1 = 0x5a;
    *(uint64_t*)0x7fff001fedc0 = v6738;

    // 0x18069e9aa: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t439;
    *(uint8_t*)0x7fff001fedce = t440;
    *(uint8_t*)0x7fff001fedcd = t441;
    *(uint8_t*)0x7fff001fedcc = t442;
    *(uint8_t*)0x7fff001fedcb = t443;
    *(uint8_t*)0x7fff001fedca = t444;
    *(uint8_t*)0x7fff001fedc9 = t445;
    *(uint64_t*)0x7fff001fedc8 = v6661;

    // 0x18069e9e4: lea r8d, [rax + r10]
    *(bytes<0>*)<sym> = t446;

    // 0x18069ea03: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x34;
    *(uint8_t*)0x7fff001fedd6 = 0x67;
    *(uint8_t*)0x7fff001fedd5 = 0xca;
    *(uint8_t*)0x7fff001fedd4 = 0xc7;
    *(uint8_t*)0x7fff001fedd3 = 0x6e;
    *(uint8_t*)0x7fff001fedd2 = 0x1;
    *(uint8_t*)0x7fff001fedd1 = 0x4e;
    *(uint64_t*)0x7fff001fedd0 = v6890;

    // 0x18069ea19: mov edx, r10d
    *(bytes<0>*)<sym> = t446;

    // 0x18069ea21: and edx, esi
    *(bytes<0>*)<sym> = t447;

    // 0x18069ea23: and eax, esi
    *(bytes<0>*)<sym> = t448;

    // 0x18069ea25: and r8d, esi
    *(bytes<0>*)<sym> = t448;

    // 0x18069ea2f: mov r9d, edi
    *(bytes<0>*)<sym> = t449;

    // 0x18069ea32: and r9d, esi
    *(bytes<0>*)<sym> = t450;

    // 0x18069ea35: mov dword ptr [rbp - 0x48], r9d
    *(uint8_t*)0x7fff001fedeb = t451;
    *(uint8_t*)0x7fff001fedea = t452;
    *(uint8_t*)0x7fff001fede9 = t453;
    *(uint32_t*)0x7fff001fede8 = v6962;

    // 0x18069ea39: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069ea3b: adc edi, 0
    *(bytes<0>*)<sym> = t449;

    // 0x18069ea41: and r12d, esi
    *(bytes<0>*)<sym> = t454;

    // 0x18069ea44: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069ea4a: and esi, edi
    *(bytes<0>*)<sym> = t455;

    // 0x18069ea4c: mov dword ptr [rbp - 0x38], esi
    *(uint8_t*)0x7fff001fedfb = t456;
    *(uint8_t*)0x7fff001fedfa = t457;
    *(uint8_t*)0x7fff001fedf9 = t458;
    *(uint32_t*)0x7fff001fedf8 = v7020;

    // 0x18069ea74: imul eax, r9d
    *(bytes<0>*)<sym> = t459;

    // 0x18069ea83: imul edx, r8d
    *(bytes<0>*)<sym> = t460;

    // 0x18069eab5: add eax, edx
    *(bytes<0>*)<sym> = t461;

    // 0x18069eabb: add edi, eax
    *(bytes<0>*)<sym> = t462;

    // 0x18069eac1: add esi, edi
    *(bytes<0>*)<sym> = t463;

    // 0x18069eac5: cmp r9, r11
    *(bytes<0>*)<sym> = t464;

    // 0x18069ead0: shr eax, 0x17
    *(bytes<0>*)<sym> = t465;

    // 0x18069ead7: cmp r12d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069eadf: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069eaf6: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t466;
    *(uint8_t*)0x7fff001fee46 = t467;
    *(uint8_t*)0x7fff001fee45 = t468;
    *(uint8_t*)0x7fff001fee44 = t469;
    *(uint8_t*)0x7fff001fee43 = t470;
    *(uint8_t*)0x7fff001fee42 = t471;
    *(uint8_t*)0x7fff001fee41 = t472;
    *(uint64_t*)0x7fff001fee40 = v7280;

    // 0x18069eafe: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t473;
    *(uint8_t*)0x7fff001fee4e = t474;
    *(uint8_t*)0x7fff001fee4d = t475;
    *(uint8_t*)0x7fff001fee4c = t476;
    *(uint8_t*)0x7fff001fee4b = t477;
    *(uint8_t*)0x7fff001fee4a = t478;
    *(uint8_t*)0x7fff001fee49 = t479;
    *(uint64_t*)0x7fff001fee48 = v7295;

    // 0x18069eb03: mov qword ptr [r12 + 0x38], r15
    *(uint8_t*)0x7fff001fee7f = t480;
    *(uint8_t*)0x7fff001fee7e = t481;
    *(uint8_t*)0x7fff001fee7d = t482;
    *(uint8_t*)0x7fff001fee7c = t483;
    *(uint8_t*)0x7fff001fee7b = t484;
    *(uint8_t*)0x7fff001fee7a = t485;
    *(uint8_t*)0x7fff001fee79 = t486;
    *(uint64_t*)0x7fff001fee78 = v6608;

    // 0x18069eb08: mov qword ptr [r12 + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t487;
    *(uint8_t*)0x7fff001feebe = t488;
    *(uint8_t*)0x7fff001feebd = t489;
    *(uint8_t*)0x7fff001feebc = t490;
    *(uint8_t*)0x7fff001feebb = t491;
    *(uint8_t*)0x7fff001feeba = t492;
    *(uint8_t*)0x7fff001feeb9 = t493;
    *(uint64_t*)0x7fff001feeb8 = v6842;

    // 0x18069eb11: movzx ecx, r10b
    *(bytes<0>*)<sym> = t494;
    *(bytes<0>*)<sym> = t495;

    // 0x18069eb15: shl ecx, 6
    *(bytes<0>*)<sym> = t496;

    // 0x18069eb18: or ecx, eax
    *(bytes<0>*)<sym> = t497;

    // 0x18069eb1a: and ecx, 0xfff
    *(bytes<0>*)<sym> = t498;

    // 0x18069eb20: imul ebx, ecx
    *(bytes<0>*)<sym> = t499;

    // 0x18069eb23: add ebx, esi
    *(bytes<0>*)<sym> = t500;

    // 0x18069eb25: cmp r8, r11
    *(bytes<0>*)<sym> = t501;

    // 0x18069eb28: adc edx, ebx
    *(bytes<0>*)<sym> = t502;

    // 0x18069ec11: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x1;
    *(uint8_t*)0x7fff001feec3 = 0x80;
    *(uint8_t*)0x7fff001feec2 = 0x31;
    *(uint8_t*)0x7fff001feec1 = 0xfb;
    *(uint64_t*)0x7fff001feec0 = v7640;

    // 0x18069ec88: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t503;
    *(uint8_t*)0x7fff001feee6 = t504;
    *(uint8_t*)0x7fff001feee5 = t505;
    *(uint8_t*)0x7fff001feee4 = t506;
    *(uint8_t*)0x7fff001feee3 = t507;
    *(uint8_t*)0x7fff001feee2 = t508;
    *(uint8_t*)0x7fff001feee1 = t509;
    *(uint64_t*)0x7fff001feee0 = v7767;

    // 0x18069ecc8: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t510;
    *(uint8_t*)0x7fff001fef66 = t511;
    *(uint8_t*)0x7fff001fef65 = t512;
    *(uint8_t*)0x7fff001fef64 = t513;
    *(uint8_t*)0x7fff001fef63 = t514;
    *(uint8_t*)0x7fff001fef62 = t515;
    *(uint8_t*)0x7fff001fef61 = t516;
    *(uint64_t*)0x7fff001fef60 = v7863;

    // 0x18069ed67: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x64;
    *(uint8_t*)0x7fff001fefb6 = 0x74;
    *(uint8_t*)0x7fff001fefb5 = 0xba;
    *(uint8_t*)0x7fff001fefb4 = 0xc1;
    *(uint8_t*)0x7fff001fefb3 = 0x88;
    *(uint8_t*)0x7fff001fefb2 = 0x2d;
    *(uint8_t*)0x7fff001fefb1 = 0x30;
    *(uint64_t*)0x7fff001fefb0 = v8045;

    // 0x18069edf4: movzx r15d, al
    *(bytes<0>*)<sym> = t517;
    *(bytes<0>*)<sym> = t518;

    // 0x18069ee75: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t519;
    *(uint8_t*)0x7fff001fefbe = t520;
    *(uint8_t*)0x7fff001fefbd = t521;
    *(uint8_t*)0x7fff001fefbc = t522;
    *(uint8_t*)0x7fff001fefbb = t523;
    *(uint8_t*)0x7fff001fefba = t524;
    *(uint8_t*)0x7fff001fefb9 = t525;
    *(uint64_t*)0x7fff001fefb8 = v8103;

    // 0x18069ee7d: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8326;

    // 0x18069ee85: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v8334;

    // 0x18069eeef: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8455;

    // 0x18069ef0b: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8484;

    // 0x1803eeb1a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xeb;
    *(uint64_t*)0x7fff001fee38 = 0x1803eeb1f;

    // 0x1803eeb27: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xeb;
    *(uint64_t*)0x7fff001feff8 = 0x1803eeb2c;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t526;
    *(uint8_t*)0x7fff001feff6 = t527;
    *(uint8_t*)0x7fff001feff5 = t528;
    *(uint8_t*)0x7fff001feff4 = t529;
    *(uint8_t*)0x7fff001feff3 = t530;
    *(uint8_t*)0x7fff001feff2 = t531;
    *(uint8_t*)0x7fff001feff1 = t532;
    *(uint64_t*)0x7fff001feff0 = v8721;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t533;
    *(uint8_t*)0x7fff001fefee = t534;
    *(uint8_t*)0x7fff001fefed = t535;
    *(uint8_t*)0x7fff001fefec = t536;
    *(uint8_t*)0x7fff001fefeb = t537;
    *(uint8_t*)0x7fff001fefea = t538;
    *(uint8_t*)0x7fff001fefe9 = t539;
    *(uint64_t*)0x7fff001fefe8 = v8725;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t540;
    *(uint8_t*)0x7fff001fefe6 = t541;
    *(uint8_t*)0x7fff001fefe5 = t542;
    *(uint8_t*)0x7fff001fefe4 = t543;
    *(uint8_t*)0x7fff001fefe3 = t544;
    *(uint8_t*)0x7fff001fefe2 = t545;
    *(uint8_t*)0x7fff001fefe1 = t546;
    *(uint64_t*)0x7fff001fefe0 = v8741;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t547;
    *(uint8_t*)0x7fff001fefde = t548;
    *(uint8_t*)0x7fff001fefdd = t549;
    *(uint8_t*)0x7fff001fefdc = t550;
    *(uint8_t*)0x7fff001fefdb = t551;
    *(uint8_t*)0x7fff001fefda = t552;
    *(uint8_t*)0x7fff001fefd9 = t553;
    *(uint64_t*)0x7fff001fefd8 = v8699;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t554;
    *(uint8_t*)0x7fff001fefd6 = t555;
    *(uint8_t*)0x7fff001fefd5 = t556;
    *(uint8_t*)0x7fff001fefd4 = t557;
    *(uint8_t*)0x7fff001fefd3 = t558;
    *(uint8_t*)0x7fff001fefd2 = t559;
    *(uint8_t*)0x7fff001fefd1 = t560;
    *(uint64_t*)0x7fff001fefd0 = v8733;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x153b3e3d00ec984a: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t561;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t561;

    // 0x153b3e3d00ec984c: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t562;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t562;

    // 0x153b3e3d00ec984e: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t563;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t563;

    // 0x153b3e3d00ec9850: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t564;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t564;

    // 0x153b3e3d00ec9852: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t565;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t565;

    // 0x153b3e3d00ec9854: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t566;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t566;

    // 0x153b3e3d00ec9856: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t567;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t567;

    // 0x153b3e3d00ec9858: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t568;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t568;

    // 0x153b3e3d00ec985a: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t569;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t569;

    // 0x153b3e3d00ec985c: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t570;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t570;

    // 0x153b3e3d00ec985e: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t571;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t571;

    // 0x153b3e3d00ec9860: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t572;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t572;

    // 0x153b3e3d00ec9862: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t573;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t573;

    // 0x153b3e3d00ec9864: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t574;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t574;

    // 0x153b3e3d00ec9866: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t575;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t575;

    // 0x153b3e3d00ec9868: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t576;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t576;

    // 0x153b3e3d00ec986a: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t577;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t577;

    // 0x153b3e3d00ec986c: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t578;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t578;

    // 0x153b3e3d00ec986e: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t579;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t579;

    // 0x153b3e3d00ec9870: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t580;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t580;

    // 0x153b3e3d00ec9872: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t581;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t581;

    // 0x153b3e3d00ec9874: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t582;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t582;

    // 0x153b3e3d00ec9876: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t583;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t583;

    // 0x153b3e3d00ec9878: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t584;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t584;

    // 0x153b3e3d00ec987a: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t585;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t585;

    // 0x153b3e3d00ec987c: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t586;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t586;

    // 0x153b3e3d00ec987e: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t587;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t587;

    // 0x153b3e3d00ec9880: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t588;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t588;

    // 0x153b3e3d00ec9882: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t589;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t589;

    // 0x153b3e3d00ec9884: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t590;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t590;

    // 0x153b3e3d00ec9886: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t591;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t591;

    // 0x153b3e3d00ec9888: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t592;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t592;

    // 0x153b3e3d00ec988a: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t593;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t593;

    // 0x153b3e3d00ec988c: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t594;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t594;

    // 0x153b3e3d00ec988e: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t595;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t595;

    // 0x153b3e3d00ec9890: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t596;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t596;

    // 0x153b3e3d00ec9892: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t597;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t597;

    // 0x153b3e3d00ec9894: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t598;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t598;

    // 0x153b3e3d00ec9896: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t599;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t599;

    // 0x153b3e3d00ec9898: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t600;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t600;

    // 0x153b3e3d00ec989a: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t601;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t601;

    // 0x153b3e3d00ec989c: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t602;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t602;

    // 0x153b3e3d00ec989e: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t603;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t603;
```
