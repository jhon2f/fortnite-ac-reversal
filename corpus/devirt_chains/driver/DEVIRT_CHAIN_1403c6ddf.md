# Devirtualized pseudocode — chain driver_1403c6ddf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c6ddf` |
| seed | `0xc0c2f7267e933d51` |
| insns_emulated | `3546` |
| expected_insns | `1118` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2101b73c49d65f8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1039 |
| raw mem_writes | 6022 |
| stmts after lifting | 2413 |
| constant-only writes before fold | 1289 |
| constant-only writes after fold  | 1289 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 686 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.68 |

## Final register state (meta.final_regs)

```
   rax = 0x2101b73c49d537c
   rcx = 0x150
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x2101b73c49d65fa
```

## CSE common sub-expressions

```
    t1 = (v2928 - v2870)
    t2 = (v2951 - v2887)
    t3 = (v2961 + v2953)
    t4 = (v2973 + v2930)
    t5 = (v3102 * v2831)
    t6 = zext<?>(v3108)
    t7 = zext<?>(v3111)
    t8 = zext<?>(v3137)
    t9 = zext<?>(v3140)
   t10 = zext<?>(v3148)
   t11 = zext<?>(v3151)
   t12 = zext<?>(v3160)
   t13 = (v3186 >> 0x1f)
   t14 = zext<?>(v3195)
   t15 = zext<?>(v3198)
   t16 = concat(0x0, (((~(v3222) & ~(v3226)) == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v3230)
   t18 = zext<?>(v3243)
   t19 = concat(0x0, ((v3260 == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v3268)
   t21 = (v3277 << 0x1f)
   t22 = (v3161 | v3279)
   t23 = (v3300 >> 0x3e)
   t24 = concat(0x0, extract<7:0>(v3302))
   t25 = concat(extract<63:8>(v3244), (((~(v3319) & ~(v3323)) == 1) ? 0x1 : 0x0))
   t26 = concat(extract<63:8>(v3231), ((v3332 == 1) ? 0x1 : 0x0))
   t27 = concat(0x0, ((((~(v3222) & ~(v3226)) == 1) ? 0x1 : 0x0) & ((v3332 == 1) ? 0x1 : 0x0)))
   t28 = concat(0x0, (((((~(v3222) & ~(v3226)) == 1) ? 0x1 : 0x0) & ((v3332 == 1) ? 0x1 : 0x0)) | (((~(v3319) & ~(v3323)) == 1) ? 0x1 : 0x0)))
   t29 = concat(extract<63:8>(v3244), ((v3355 == 1) ? 0x1 : 0x0))
   t30 = concat(0x0, (((v3260 == 1) ? 0x1 : 0x0) & ((v3355 == 1) ? 0x1 : 0x0)))
   t31 = concat(0x0, ((((v3260 == 1) ? 0x1 : 0x0) & ((v3355 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3302)))
   t32 = concat(0x0, (((((v3260 == 1) ? 0x1 : 0x0) & ((v3355 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3302)) + (((((~(v3222) & ~(v3226)) == 1) ? 0x1 : 0x0) & ((v3332 == 1) ? 0x1 : 0x0)) | (((~(v3319) & ~(v3323)) == 1) ? 0x1 : 0x0))))
   t33 = zext<?>(v3383)
   t34 = (v3384 << 0x3e)
   t35 = (v3286 & v3393)
   t36 = (v3395 | v3386)
   t37 = (v3409 - v3402)
   t38 = (v2943 - v3429)
   t39 = (v3444 + v3436)
   t40 = (v3429 + v3458)
   t41 = (v3460 + v3454)
   t42 = zext<?>(v3480)
   t43 = zext<?>(v3483)
   t44 = zext<?>(v3491)
   t45 = zext<?>(v3494)
   t46 = zext<?>(v3503)
   t47 = zext<?>(v3545)
   t48 = zext<?>(v3548)
   t49 = zext<?>(v3564)
   t50 = zext<?>(v3573)
   t51 = (v3565 << 0x1f)
   t52 = (v3504 | v3581)
   t53 = concat(0x0, (extract<7:0>(v3302) + zext<?>(v3604)))
   t54 = concat(extract<63:8>(v3484), 0x0)
   t55 = (v3588 & v3659)
   t56 = zext<?>(v3669)
   t57 = (v3670 << 0x3e)
   t58 = (v3661 | v3672)
   t59 = (v3737 - v3679)
   t60 = (v3842 ^ v3840)
   t61 = (v3844 * v3840)
   t62 = (v3855 >> 0x3c)
   t63 = (v3864 >> 0x20)
   t64 = (v3866 >> (zext<64>(extract<7:0>(v3857)) & 0x3f))
   t65 = (v3873 ^ v3851)
   t66 = (v3898 * v3840)
   t67 = (v3913 ^ v3911)
   t68 = (v3915 * v3911)
   t69 = (v3926 >> 0x3c)
   t70 = (v3935 >> 0x20)
   t71 = (v3937 >> (zext<64>(extract<7:0>(v3928)) & 0x3f))
   t72 = (v3944 ^ v3922)
   t73 = (v3951 * v3911)
   t74 = (v3958 ^ v3909)
   t75 = (v3973 ^ v3971)
   t76 = (v3986 * v3971)
   t77 = (v3997 >> 0x3c)
   t78 = (v4006 >> 0x20)
   t79 = (v4008 >> (zext<64>(extract<7:0>(v3999)) & 0x3f))
   t80 = (v4022 ^ v3964)
   t81 = (v4015 ^ v3993)
   t82 = (v4031 * v3971)
   t83 = (v4038 ^ v3962)
   t84 = (v4060 ^ v4042)
   t85 = (v4071 - v4069)
   t86 = (v4062 | v4024)
   t87 = concat(0x0, ((v4093 == 1) ? 0x1 : 0x0))
   t88 = (v3104 ^ v4108)
   t89 = (v4110 * v4108)
   t90 = (v4121 >> 0x3c)
   t91 = (v4130 >> 0x20)
   t92 = (v4132 >> (zext<64>(extract<7:0>(v4123)) & 0x3f))
   t93 = (v4139 ^ v4117)
   t94 = (v4146 * v4108)
   t95 = (v4153 ^ v3962)
   t96 = (v4164 ^ v4157)
   t97 = concat(0x0, ((v4171 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v4188)
   t99 = (v4196 * v4073)
  t100 = (v4212 - v4200)
  t101 = (v4200 + v4069)
  t102 = (v4327 + v4073)
  t103 = (v4342 + v4334)
  t104 = (v4384 + v4073)
  t105 = (v4399 + v4391)
  t106 = (v4469 + v4073)
  t107 = (v4073 + v2973)
  t108 = (v4488 * v4198)
  t109 = (v4519 - v4515)
  t110 = (v4515 + v4069)
  t111 = (v4344 * v4198)
  t112 = (v4567 - v4563)
  t113 = (v4563 + v4069)
  t114 = (v4401 * v4198)
  t115 = (v4615 - v4611)
  t116 = (v4611 + v4069)
  t117 = (v4496 * v4198)
  t118 = (v4204 - v4659)
  t119 = (v4659 + v4069)
  t120 = (v4675 + v4671)
  t121 = (v4747 - v4659)
  t122 = (v4755 - v4671)
  t123 = (v4771 + v4763)
  t124 = (v5371 + v5369)
  t125 = (v5381 - v5373)
  t126 = (v5391 + v5383)
  t127 = (v5405 + v5369)
  t128 = (v5419 ^ v5415)
  t129 = (v5421 * v5415)
  t130 = (v5432 >> 0x3c)
  t131 = (v5441 >> 0x20)
  t132 = (v5443 >> (zext<64>(extract<7:0>(v5434)) & 0x3f))
  t133 = (v5407 + v5401)
  t134 = (v5450 ^ v5428)
  t135 = (v5476 * v5415)
  t136 = (v5489 ^ v5487)
  t137 = (v5491 * v5487)
  t138 = (v5502 >> 0x3c)
  t139 = (v5511 >> 0x20)
  t140 = (v5513 >> (zext<64>(extract<7:0>(v5504)) & 0x3f))
  t141 = (v5520 ^ v5498)
  t142 = (v5527 * v5487)
  t143 = (v5534 ^ v5483)
  t144 = (v5545 + v5538)
  t145 = (v5557 ^ v5555)
  t146 = (v5559 * v5555)
  t147 = (v5570 >> 0x3c)
  t148 = (v5579 >> 0x20)
  t149 = (v5581 >> (zext<64>(extract<7:0>(v5572)) & 0x3f))
  t150 = (v5588 ^ v5566)
  t151 = (v5595 * v5555)
  t152 = (v5602 ^ v5483)
  t153 = (v5615 ^ v5613)
  t154 = (v5617 * v5613)
  t155 = (v5628 >> 0x3c)
  t156 = (v5637 >> 0x20)
  t157 = (v5639 >> (zext<64>(extract<7:0>(v5630)) & 0x3f))
  t158 = (v5653 ^ v5606)
  t159 = (v5646 ^ v5624)
  t160 = (v5662 * v5613)
  t161 = (v5669 ^ v5483)
  t162 = (v5680 ^ v5673)
  t163 = (v5682 | v5655)
  t164 = concat(0x0, ((v5701 == 1) ? 0x1 : 0x0))
  t165 = (v5718 ^ v5716)
  t166 = (v5720 * v5716)
  t167 = (v5731 >> 0x3c)
  t168 = (v5740 >> 0x20)
  t169 = (v5742 >> (zext<64>(extract<7:0>(v5733)) & 0x3f))
  t170 = (v5749 ^ v5727)
  t171 = (v5766 * v5716)
  t172 = (v5773 ^ v5483)
  t173 = (v5784 ^ v5777)
  t174 = concat(0x0, ((v5791 == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v5808)
  t176 = (v5831 ^ v5829)
  t177 = (v5833 * v5829)
  t178 = (v5844 >> 0x3c)
  t179 = (v5853 >> 0x20)
  t180 = (v5855 >> (zext<64>(extract<7:0>(v5846)) & 0x3f))
  t181 = (v5862 ^ v5840)
  t182 = (v5869 * v5829)
  t183 = (v5876 ^ v3962)
  t184 = (v5547 * v5816)
  t185 = (v5902 - v5898)
  t186 = (v5912 + v5904)
  t187 = (v5914 * v4198)
  t188 = (v5964 + v5898)
  t189 = (v6062 - v5968)
  t190 = (v6427 - v5968)
  t191 = (v6429 - v6076)
  t192 = (v6498 + v6437)
  t193 = (v5968 + v6594)
  t194 = (v6596 + v6598)
  t195 = concat(extract<63:8>(v6684), 0x0)
  t196 = (v6882 - v5968)
  t197 = (v6884 - v6076)
  t198 = (v6908 + v6900)
  t199 = zext<?>(v6918)
  t200 = concat(extract<63:8>(v6919), 0x0)
  t201 = (v6598 + v5968)
  t202 = (v6975 - v6967)
  t203 = (v7174 + v7206)
  t204 = (v7362 - v5968)
  t205 = (v7369 - v6076)
  t206 = (v7393 - v7206)
  t207 = (v7409 + v7401)
  t208 = (v7444 - v7451)
  t209 = (v7461 + v7453)
  t210 = (v7463 * v7471)
  t211 = (v7451 + v7473)
  t212 = (v7485 - v7477)
  t213 = (v7487 * v7495)
  t214 = (v7473 + v7497)
  t215 = (v7509 - v7501)
  t216 = (v7528 - v7477)
  t217 = (v7530 + v7521)
  t218 = (v7538 - v7497)
  t219 = (v7566 - v7562)
  t220 = (v7582 + v7574)
  t221 = (v7497 + v7477)
  t222 = (v7592 + v7562)
  t223 = (v7608 + v7600)
  t224 = (v7610 + v7653)
  t225 = (v7687 | v7471)
  t226 = (v7689 * v7679)
  t227 = -(v7696)
  t228 = (v7700 + v7726)
  t229 = (v7708 - v7726)
  t230 = (v7738 + v5351)
  t231 = (v7754 + v7730)
  t232 = (v7887 | v5696)
  t233 = concat(0x0, ((v7894 == 0) ? 0x1 : 0x0))
  t234 = (v7905 | v4088)
  t235 = concat(0x0, ((v7912 == 0) ? 0x1 : 0x0))
  t236 = zext<?>(v7951)
  t237 = zext<?>(v7980)
  t238 = (v7798 * v7981)
  t239 = (v7981 * v7790)
  t240 = extract<127:64>((zext<?>(v7981) * 0x64e9c2a0bd83d9cc))
  t241 = (v7993 + v7988)
  t242 = (v7992 + v4287)
  t243 = (v7997 + zext<?>(v8007))
  t244 = (v8047 + v5880)
  t245 = (v8055 * v8063)
  t246 = (v8045 - v8065)
  t247 = (v8087 + v8079)
  t248 = (v8079 + v6409)
  t249 = (v8097 - v8107)
  t250 = (v8119 + v8111)
  t251 = (v8107 + v8065)
  t252 = (v8143 - v8129)
  t253 = (v8163 + v8161)
  t254 = (v8181 + v8173)
  t255 = (v8284 * v7471)
  t256 = (v8290 * v7471)
  t257 = (v8296 + v8292)
  t258 = (v8298 * v8063)
  t259 = (v8292 - v8306)
  t260 = (v8318 + v8310)
  t261 = (v8310 - v8328)
  t262 = (v8340 + v8332)
  t263 = (v8362 + v8354)
  t264 = (v8384 + v8376)
  t265 = (v8376 - v8394)
  t266 = (v8406 + v8398)
  t267 = (v8286 + v3009)
  t268 = (v8420 + v8306)
  t269 = (v8428 + v8328)
  t270 = (v8452 + v8394)
  t271 = (v8476 + v8468)
  t272 = (v8478 + v7432)
  t273 = zext<?>(v8576)
  t274 = extract<63:56>(v2048)
  t275 = extract<55:48>(v2048)
  t276 = extract<47:40>(v2048)
  t277 = extract<39:32>(v2048)
  t278 = extract<31:24>(v2048)
  t279 = extract<23:16>(v2048)
  t280 = extract<15:8>(v2048)
  t281 = extract<63:56>(v2050)
  t282 = extract<55:48>(v2050)
  t283 = extract<47:40>(v2050)
  t284 = extract<39:32>(v2050)
  t285 = extract<31:24>(v2050)
  t286 = extract<23:16>(v2050)
  t287 = extract<15:8>(v2050)
  t288 = extract<63:56>(v2054)
  t289 = extract<55:48>(v2054)
  t290 = extract<47:40>(v2054)
  t291 = extract<39:32>(v2054)
  t292 = extract<31:24>(v2054)
  t293 = extract<23:16>(v2054)
  t294 = extract<15:8>(v2054)
  t295 = extract<63:56>(v2058)
  t296 = extract<55:48>(v2058)
  t297 = extract<47:40>(v2058)
  t298 = extract<39:32>(v2058)
  t299 = extract<31:24>(v2058)
  t300 = extract<23:16>(v2058)
  t301 = extract<15:8>(v2058)
  t302 = extract<63:56>(v2056)
  t303 = extract<55:48>(v2056)
  t304 = extract<47:40>(v2056)
  t305 = extract<39:32>(v2056)
  t306 = extract<31:24>(v2056)
  t307 = extract<23:16>(v2056)
  t308 = extract<15:8>(v2056)
  t309 = extract<63:56>(v2051)
  t310 = extract<55:48>(v2051)
  t311 = extract<47:40>(v2051)
  t312 = extract<39:32>(v2051)
  t313 = extract<31:24>(v2051)
  t314 = extract<23:16>(v2051)
  t315 = extract<15:8>(v2051)
  t316 = extract<63:56>(v2053)
  t317 = extract<55:48>(v2053)
  t318 = extract<47:40>(v2053)
  t319 = extract<39:32>(v2053)
  t320 = extract<31:24>(v2053)
  t321 = extract<23:16>(v2053)
  t322 = extract<15:8>(v2053)
  t323 = extract<63:56>(v2055)
  t324 = extract<55:48>(v2055)
  t325 = extract<47:40>(v2055)
  t326 = extract<39:32>(v2055)
  t327 = extract<31:24>(v2055)
  t328 = extract<23:16>(v2055)
  t329 = extract<15:8>(v2055)
  t330 = extract<63:56>(v2057)
  t331 = extract<55:48>(v2057)
  t332 = extract<47:40>(v2057)
  t333 = extract<39:32>(v2057)
  t334 = extract<31:24>(v2057)
  t335 = extract<23:16>(v2057)
  t336 = extract<15:8>(v2057)
  t337 = extract<63:56>(v2403)
  t338 = extract<55:48>(v2403)
  t339 = extract<47:40>(v2403)
  t340 = extract<39:32>(v2403)
  t341 = extract<31:24>(v2403)
  t342 = extract<23:16>(v2403)
  t343 = extract<15:8>(v2403)
  t344 = extract<63:56>(v2059)
  t345 = extract<55:48>(v2059)
  t346 = extract<47:40>(v2059)
  t347 = extract<39:32>(v2059)
  t348 = extract<31:24>(v2059)
  t349 = extract<23:16>(v2059)
  t350 = extract<15:8>(v2059)
  t351 = extract<63:56>(v2049)
  t352 = extract<55:48>(v2049)
  t353 = extract<47:40>(v2049)
  t354 = extract<39:32>(v2049)
  t355 = extract<31:24>(v2049)
  t356 = extract<23:16>(v2049)
  t357 = extract<15:8>(v2049)
  t358 = extract<63:56>(v2831)
  t359 = extract<55:48>(v2831)
  t360 = extract<47:40>(v2831)
  t361 = extract<39:32>(v2831)
  t362 = extract<31:24>(v2831)
  t363 = extract<23:16>(v2831)
  t364 = extract<15:8>(v2831)
  t365 = extract<63:56>(v2844)
  t366 = extract<55:48>(v2844)
  t367 = extract<47:40>(v2844)
  t368 = extract<39:32>(v2844)
  t369 = extract<31:24>(v2844)
  t370 = extract<23:16>(v2844)
  t371 = extract<15:8>(v2844)
  t372 = extract<63:56>(v2870)
  t373 = extract<55:48>(v2870)
  t374 = extract<47:40>(v2870)
  t375 = extract<39:32>(v2870)
  t376 = extract<31:24>(v2870)
  t377 = extract<23:16>(v2870)
  t378 = extract<15:8>(v2870)
  t379 = extract<31:0>(v3104)
  t380 = (v3108 & 0x7fffffff)
  t381 = extract<31:24>(v3111)
  t382 = extract<23:16>(v3111)
  t383 = extract<15:8>(v3111)
  t384 = (v3137 & 0x7fffffff)
  t385 = (v3148 + 0x70)
  t386 = (v3151 & 0x7fffffff)
  t387 = extract<31:0>(v3188)
  t388 = (v3195 & 0x7fffffff)
  t389 = extract<31:24>(v3198)
  t390 = extract<23:16>(v3198)
  t391 = extract<15:8>(v3198)
  t392 = -(v3140)
  t393 = extract<31:0>((v3228 + v3188))
  t394 = (v3230 & 0x7fffffff)
  t395 = (v3160 - 0x70)
  t396 = (v3230 + extract<31:0>(v3266))
  t397 = -(v3243)
  t398 = (v3268 & 0x7fffffff)
  t399 = (((((v3260 == 1) ? 0x1 : 0x0) & ((v3355 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3302)) + (((((~(v3222) & ~(v3226)) == 1) ? 0x1 : 0x0) & ((v3332 == 1) ? 0x1 : 0x0)) | (((~(v3319) & ~(v3323)) == 1) ? 0x1 : 0x0)))
  t400 = zext<?>(v3382)
  t401 = (v3480 & 0x7fffffff)
  t402 = (v3491 + 0x70)
  t403 = (v3494 & 0x7fffffff)
  t404 = (v3545 & 0x7fffffff)
  t405 = (v3503 - v3483)
  t406 = (extract<31:0>(v3188) + zext<?>(v3558))
  t407 = (0x7fffffff & v3564)
  t408 = (v3573 - v3548)
  t409 = (extract<7:0>(v3302) + zext<?>(v3604))
  t410 = zext<?>(v3668)
  t411 = extract<63:56>(v3679)
  t412 = extract<55:48>(v3679)
  t413 = extract<47:40>(v3679)
  t414 = extract<39:32>(v3679)
  t415 = extract<31:24>(v3679)
  t416 = extract<23:16>(v3679)
  t417 = extract<15:8>(v3679)
  t418 = extract<63:56>(v3747)
  t419 = extract<55:48>(v3747)
  t420 = extract<47:40>(v3747)
  t421 = extract<39:32>(v3747)
  t422 = extract<31:24>(v3747)
  t423 = extract<23:16>(v3747)
  t424 = extract<15:8>(v3747)
  t425 = extract<63:56>(v3104)
  t426 = extract<55:48>(v3104)
  t427 = extract<47:40>(v3104)
  t428 = extract<39:32>(v3104)
  t429 = extract<31:24>(v3104)
  t430 = extract<23:16>(v3104)
  t431 = extract<15:8>(v3104)
  t432 = extract<63:56>(v3962)
  t433 = extract<55:48>(v3962)
  t434 = extract<47:40>(v3962)
  t435 = extract<39:32>(v3962)
  t436 = extract<31:24>(v3962)
  t437 = extract<23:16>(v3962)
  t438 = extract<15:8>(v3962)
  t439 = extract<63:56>(v4088)
  t440 = extract<55:48>(v4088)
  t441 = extract<47:40>(v4088)
  t442 = extract<39:32>(v4088)
  t443 = extract<31:24>(v4088)
  t444 = extract<23:16>(v4088)
  t445 = extract<15:8>(v4088)
  t446 = extract<63:56>(v4166)
  t447 = extract<55:48>(v4166)
  t448 = extract<47:40>(v4166)
  t449 = extract<39:32>(v4166)
  t450 = extract<31:24>(v4166)
  t451 = extract<23:16>(v4166)
  t452 = extract<15:8>(v4166)
  t453 = (extract<31:0>(v4186) & extract<31:0>(v4106))
  t454 = extract<63:56>(v4222)
  t455 = extract<55:48>(v4222)
  t456 = extract<47:40>(v4222)
  t457 = extract<39:32>(v4222)
  t458 = extract<31:24>(v4222)
  t459 = extract<23:16>(v4222)
  t460 = extract<15:8>(v4222)
  t461 = extract<63:56>(v4241)
  t462 = extract<55:48>(v4241)
  t463 = extract<47:40>(v4241)
  t464 = extract<39:32>(v4241)
  t465 = extract<31:24>(v4241)
  t466 = extract<23:16>(v4241)
  t467 = extract<15:8>(v4241)
  t468 = extract<63:56>(v4198)
  t469 = extract<55:48>(v4198)
  t470 = extract<47:40>(v4198)
  t471 = extract<39:32>(v4198)
  t472 = extract<31:24>(v4188)
  t473 = extract<23:16>(v4188)
  t474 = extract<15:8>(v4188)
  t475 = extract<63:56>(v4529)
  t476 = extract<55:48>(v4529)
  t477 = extract<47:40>(v4529)
  t478 = extract<39:32>(v4529)
  t479 = extract<31:24>(v4529)
  t480 = extract<23:16>(v4529)
  t481 = extract<15:8>(v4529)
  t482 = extract<63:56>(v4548)
  t483 = extract<55:48>(v4548)
  t484 = extract<47:40>(v4548)
  t485 = extract<39:32>(v4548)
  t486 = extract<31:24>(v4548)
  t487 = extract<23:16>(v4548)
  t488 = extract<15:8>(v4548)
  t489 = extract<63:56>(v4577)
  t490 = extract<55:48>(v4577)
  t491 = extract<47:40>(v4577)
  t492 = extract<39:32>(v4577)
  t493 = extract<31:24>(v4577)
  t494 = extract<23:16>(v4577)
  t495 = extract<15:8>(v4577)
  t496 = extract<63:56>(v4596)
  t497 = extract<55:48>(v4596)
  t498 = extract<47:40>(v4596)
  t499 = extract<39:32>(v4596)
  t500 = extract<31:24>(v4596)
  t501 = extract<23:16>(v4596)
  t502 = extract<15:8>(v4596)
  t503 = extract<63:56>(v4625)
  t504 = extract<55:48>(v4625)
  t505 = extract<47:40>(v4625)
  t506 = extract<39:32>(v4625)
  t507 = extract<31:24>(v4625)
  t508 = extract<23:16>(v4625)
  t509 = extract<15:8>(v4625)
  t510 = extract<63:56>(v4644)
  t511 = extract<55:48>(v4644)
  t512 = extract<47:40>(v4644)
  t513 = extract<39:32>(v4644)
  t514 = extract<31:24>(v4644)
  t515 = extract<23:16>(v4644)
  t516 = extract<15:8>(v4644)
  t517 = extract<63:56>(v4677)
  t518 = extract<55:48>(v4677)
  t519 = extract<47:40>(v4677)
  t520 = extract<39:32>(v4677)
  t521 = extract<31:24>(v4677)
  t522 = extract<23:16>(v4677)
  t523 = extract<15:8>(v4677)
  t524 = extract<63:56>(v4862)
  t525 = extract<55:48>(v4862)
  t526 = extract<47:40>(v4862)
  t527 = extract<39:32>(v4862)
  t528 = extract<31:24>(v4862)
  t529 = extract<23:16>(v4862)
  t530 = extract<15:8>(v4862)
  t531 = extract<63:56>(v5457)
  t532 = extract<55:48>(v5457)
  t533 = extract<47:40>(v5457)
  t534 = extract<39:32>(v5457)
  t535 = extract<31:24>(v5457)
  t536 = extract<23:16>(v5457)
  t537 = extract<15:8>(v5457)
  t538 = extract<63:56>(v5696)
  t539 = extract<55:48>(v5696)
  t540 = extract<47:40>(v5696)
  t541 = extract<39:32>(v5696)
  t542 = extract<31:24>(v5696)
  t543 = extract<23:16>(v5696)
  t544 = extract<15:8>(v5696)
  t545 = extract<63:56>(v5786)
  t546 = extract<55:48>(v5786)
  t547 = extract<47:40>(v5786)
  t548 = extract<39:32>(v5786)
  t549 = extract<31:24>(v5786)
  t550 = extract<23:16>(v5786)
  t551 = extract<15:8>(v5786)
  t552 = (extract<31:0>(v5806) & extract<31:0>(v5714))
  t553 = extract<63:56>(v5809)
  t554 = extract<55:48>(v5809)
  t555 = extract<47:40>(v5809)
  t556 = extract<39:32>(v5809)
  t557 = extract<31:24>(v5808)
  t558 = extract<23:16>(v5808)
  t559 = extract<15:8>(v5808)
  t560 = extract<63:56>(v5880)
  t561 = extract<55:48>(v5880)
  t562 = extract<47:40>(v5880)
  t563 = extract<39:32>(v5880)
  t564 = extract<31:24>(v5880)
  t565 = extract<23:16>(v5880)
  t566 = extract<15:8>(v5880)
  t567 = extract<63:56>(v6076)
  t568 = extract<55:48>(v6076)
  t569 = extract<47:40>(v6076)
  t570 = extract<39:32>(v6076)
  t571 = extract<31:24>(v6076)
  t572 = extract<23:16>(v6076)
  t573 = extract<15:8>(v6076)
  t574 = extract<63:56>(v6851)
  t575 = extract<55:48>(v6851)
  t576 = extract<47:40>(v6851)
  t577 = extract<39:32>(v6851)
  t578 = extract<31:24>(v6851)
  t579 = extract<23:16>(v6851)
  t580 = extract<15:8>(v6851)
  t581 = extract<31:0>(v6727)
  t582 = extract<63:56>(v7432)
  t583 = extract<55:48>(v7432)
  t584 = extract<47:40>(v7432)
  t585 = extract<39:32>(v7432)
  t586 = extract<31:24>(v7432)
  t587 = extract<23:16>(v7432)
  t588 = extract<15:8>(v7432)
  t589 = extract<63:56>(v7657)
  t590 = extract<55:48>(v7657)
  t591 = extract<47:40>(v7657)
  t592 = extract<39:32>(v7657)
  t593 = extract<31:24>(v7657)
  t594 = extract<23:16>(v7657)
  t595 = extract<15:8>(v7657)
  t596 = extract<63:56>(v7758)
  t597 = extract<55:48>(v7758)
  t598 = extract<47:40>(v7758)
  t599 = extract<39:32>(v7758)
  t600 = extract<31:24>(v7758)
  t601 = extract<23:16>(v7758)
  t602 = extract<15:8>(v7758)
  t603 = (extract<31:0>(v7949) & extract<31:0>(v7896))
  t604 = (0x1 | v7951)
  t605 = extract<63:56>(v8013)
  t606 = extract<55:48>(v8013)
  t607 = extract<47:40>(v8013)
  t608 = extract<39:32>(v8013)
  t609 = extract<31:24>(v8013)
  t610 = extract<23:16>(v8013)
  t611 = extract<15:8>(v8013)
  t612 = extract<63:56>(v8005)
  t613 = extract<55:48>(v8005)
  t614 = extract<47:40>(v8005)
  t615 = extract<39:32>(v8005)
  t616 = extract<31:24>(v8005)
  t617 = extract<23:16>(v8005)
  t618 = extract<15:8>(v8005)
  t619 = extract<63:56>(v8197)
  t620 = extract<55:48>(v8197)
  t621 = extract<47:40>(v8197)
  t622 = extract<39:32>(v8197)
  t623 = extract<31:24>(v8197)
  t624 = extract<23:16>(v8197)
  t625 = extract<15:8>(v8197)
  t626 = concat(v8022, v8023, v8024, v8025, v8026, v8027, v8028, v8029, v8033, v8034, v8035, v8036, v8037, v8038, v8039, v8040)
  t627 = extract<7:0>(v8554)
  t628 = (0x2 * extract<7:0>(v8554))
  t629 = (0x3 * extract<7:0>(v8554))
  t630 = (0x4 * extract<7:0>(v8554))
  t631 = (0x5 * extract<7:0>(v8554))
  t632 = (0x6 * extract<7:0>(v8554))
  t633 = (0x7 * extract<7:0>(v8554))
  t634 = (0x8 * extract<7:0>(v8554))
  t635 = (0x9 * extract<7:0>(v8554))
  t636 = (0xa * extract<7:0>(v8554))
  t637 = (0xb * extract<7:0>(v8554))
  t638 = (0xc * extract<7:0>(v8554))
  t639 = (0xd * extract<7:0>(v8554))
  t640 = (0xe * extract<7:0>(v8554))
  t641 = (0xf * extract<7:0>(v8554))
  t642 = (0x10 * extract<7:0>(v8554))
  t643 = (0x11 * extract<7:0>(v8554))
  t644 = (0x12 * extract<7:0>(v8554))
  t645 = (0x13 * extract<7:0>(v8554))
  t646 = (0x14 * extract<7:0>(v8554))
  t647 = (0x15 * extract<7:0>(v8554))
  t648 = (0x16 * extract<7:0>(v8554))
  t649 = (0x17 * extract<7:0>(v8554))
  t650 = (0x18 * extract<7:0>(v8554))
  t651 = (0x19 * extract<7:0>(v8554))
  t652 = (0x1a * extract<7:0>(v8554))
  t653 = (0x1b * extract<7:0>(v8554))
  t654 = (0x1c * extract<7:0>(v8554))
  t655 = (0x1d * extract<7:0>(v8554))
  t656 = (0x1e * extract<7:0>(v8554))
  t657 = (0x1f * extract<7:0>(v8554))
  t658 = (0x20 * extract<7:0>(v8554))
  t659 = (0x21 * extract<7:0>(v8554))
  t660 = (0x22 * extract<7:0>(v8554))
  t661 = (0x23 * extract<7:0>(v8554))
  t662 = (0x24 * extract<7:0>(v8554))
  t663 = (0x25 * extract<7:0>(v8554))
  t664 = (0x26 * extract<7:0>(v8554))
  t665 = (0x27 * extract<7:0>(v8554))
  t666 = (0x28 * extract<7:0>(v8554))
  t667 = (0x29 * extract<7:0>(v8554))
  t668 = (0x2a * extract<7:0>(v8554))
  t669 = (0x2b * extract<7:0>(v8554))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14113d0a4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141dc34b2: mov rbp, rsp
    rbp = v2796;

    // 0x141dc34bc: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141dc34c7: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x141dc34d3: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141dc34dc: mov rax, qword ptr [r12 + 0x90]
    rax = v2267;

    // 0x141dc34e8: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x141dc34f0: mov rdx, qword ptr [r12 + 0x1a8]
    rdx = v2757;

    // 0x141dc351d: mov r9, r8
    r9 = v2911;

    // 0x141dc352b: mov r8, r15
    r8 = v2926;

    // 0x141dc352e: mov rdx, rdi
    rdx = v2870;

    // 0x141dc3538: sub r8, rdi
    r8 = t1;

    // 0x141dc353b: mov rcx, r8
    rcx = v2943;

    // 0x141dc353e: sub rcx, rax
    rcx = t2;

    // 0x141dc354b: add rdi, rcx
    rdi = t3;

    // 0x141dc355f: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141dc356e: imul rdi, r9
    rdi = v2963;

    // 0x141dc3572: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141dc3581: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141dc35ab: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x141dc35ba: mov rax, qword ptr [r12 + 0x1a0]
    rax = v2742;

    // 0x141dc35c9: lea rax, [rcx + rdx]
    rax = t4;

    // 0x141dc35e5: imul rbx, rsi
    rbx = t5;

    // 0x141dc35e9: mov esi, ebx
    rsi = t6;

    // 0x141dc35eb: and esi, edx
    rsi = t7;

    // 0x141dc35f7: lea r12d, [r10 + rbx]
    r12 = t8;

    // 0x141dc35fb: and r12d, edx
    r12 = t9;

    // 0x141dc35fe: lea r14d, [r10 + rbx]
    r14 = t10;

    // 0x141dc3602: add r14d, 0x70
    r14 = t11;

    // 0x141dc3606: and r14d, edx
    r14 = t12;

    // 0x141dc3609: mov rdi, r10
    rdi = v3089;

    // 0x141dc3616: mov r11, rbx
    r11 = v3104;

    // 0x141dc3619: shr r11, 0x1f
    r11 = t13;

    // 0x141dc361d: mov ecx, r11d
    rcx = t14;

    // 0x141dc3620: and ecx, edx
    rcx = t15;

    // 0x141dc362b: seta r9b
    r9 = t16;

    // 0x141dc362f: lea esi, [r9 + r11]
    rsi = t17;

    // 0x141dc3633: add edi, esi
    rdi = t17;

    // 0x141dc3635: mov ecx, edi
    rcx = t17;

    // 0x141dc3637: and ecx, edx
    rcx = t18;

    // 0x141dc363f: setb al
    rax = t19;

    // 0x141dc3642: add edi, eax
    rdi = t20;

    // 0x141dc3644: mov r12, rdi
    r12 = v3269;

    // 0x141dc3647: shl r12, 0x1f
    r12 = t21;

    // 0x141dc364b: or r14, r12
    r14 = t22;

    // 0x141dc3652: mov r12, rbx
    r12 = v3104;

    // 0x141dc3655: shr r12, 0x3e
    r12 = t23;

    // 0x141dc3659: add r10b, r12b
    r10 = t24;

    // 0x141dc365f: seta cl
    rcx = t25;

    // 0x141dc3668: sete sil
    rsi = t26;

    // 0x141dc366c: and r9b, sil
    r9 = t27;

    // 0x141dc366f: or r9b, cl
    r9 = t28;

    // 0x141dc3678: sete cl
    rcx = t29;

    // 0x141dc367b: and al, cl
    rax = t30;

    // 0x141dc367d: add al, r10b
    rax = t31;

    // 0x141dc3680: add al, r9b
    rax = t32;

    // 0x141dc3683: movzx eax, al
    rax = t33;

    // 0x141dc3686: shl rax, 0x3e
    rax = t34;

    // 0x141dc3694: and r14, rcx
    r14 = t35;

    // 0x141dc3697: or r14, rax
    r14 = t36;

    // 0x141dc369a: mov rax, r15
    rax = v2926;

    // 0x141dc369d: sub rax, r14
    rax = t37;

    // 0x141dc36a0: mov r13, qword ptr [rbp - 0x48]
    r13 = v2911;

    // 0x141dc36a4: imul rax, r13
    rax = v3411;

    // 0x141dc36ba: sub r8, rax
    r8 = t38;

    // 0x141dc36c7: add rcx, r8
    rcx = t39;

    // 0x141dc36ca: imul rcx, r13
    rcx = v3446;

    // 0x141dc36ce: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2870;

    // 0x141dc36d5: add rax, r9
    rax = t40;

    // 0x141dc36d8: add rax, rcx
    rax = t41;

    // 0x141dc36e9: lea ecx, [rdi + rbx]
    rcx = t42;

    // 0x141dc36ec: and ecx, edx
    rcx = t43;

    // 0x141dc36ee: lea r14d, [rdi + rbx]
    r14 = t44;

    // 0x141dc36f2: add r14d, 0x70
    r14 = t45;

    // 0x141dc36f6: and r14d, edx
    r14 = t46;

    // 0x141dc36f9: mov rax, rdi
    rax = v3478;

    // 0x141dc370d: lea esi, [rax + r11]
    rsi = t47;

    // 0x141dc3711: and esi, edx
    rsi = t48;

    // 0x141dc3716: adc r11d, eax
    r11 = t49;

    // 0x141dc3719: and edx, r11d
    rdx = t50;

    // 0x141dc371c: shl r11, 0x1f
    r11 = t51;

    // 0x141dc3720: or r14, r11
    r14 = t52;

    // 0x141dc3729: adc dil, r12b
    rdi = t53;

    // 0x141dc372f: seta cl
    rcx = t54;

    // 0x141dc3740: add r8b, dil
    r8 = t53;

    // 0x141dc374d: and r14, rax
    r14 = t55;

    // 0x141dc3750: movzx eax, r8b
    rax = t56;

    // 0x141dc3754: shl rax, 0x3e
    rax = t57;

    // 0x141dc3758: or r14, rax
    r14 = t58;

    // 0x141dc3787: mov rdx, r15
    rdx = v2926;

    // 0x141dc378a: sub rdx, r14
    rdx = t59;

    // 0x141dc378d: imul rdx, r13
    rdx = v3739;

    // 0x141dc37c7: mov rdx, rbx
    rdx = v3104;

    // 0x141dc37ca: xor rdx, rax
    rdx = t60;

    // 0x141dc37cd: imul rdx, rax
    rdx = t61;

    // 0x141dc37d1: mov rcx, rdx
    rcx = v3851;

    // 0x141dc37d4: shr rcx, 0x3c
    rcx = t62;

    // 0x141dc37d8: mov rsi, rdx
    rsi = v3851;

    // 0x141dc37db: shr rsi, 0x20
    rsi = t63;

    // 0x141dc37df: shr rsi, cl
    rsi = t64;

    // 0x141dc37f0: xor rsi, rdx
    rsi = t65;

    // 0x141dc37f3: imul rsi, rax
    rsi = t66;

    // 0x141dc37f7: mov rdi, rsi
    rdi = v3905;

    // 0x141dc3804: mov rsi, rbx
    rsi = v3104;

    // 0x141dc3807: xor rsi, rdx
    rsi = t67;

    // 0x141dc380a: imul rsi, rdx
    rsi = t68;

    // 0x141dc380e: mov rcx, rsi
    rcx = v3922;

    // 0x141dc3811: shr rcx, 0x3c
    rcx = t69;

    // 0x141dc3815: mov rax, rsi
    rax = v3922;

    // 0x141dc3818: shr rax, 0x20
    rax = t70;

    // 0x141dc381c: shr rax, cl
    rax = t71;

    // 0x141dc381f: xor rax, rsi
    rax = t72;

    // 0x141dc3822: imul rax, rdx
    rax = t73;

    // 0x141dc3826: mov r8, rdi
    r8 = v3909;

    // 0x141dc3829: xor rax, rdi
    rax = t74;

    // 0x141dc3836: mov rsi, rbx
    rsi = v3104;

    // 0x141dc383d: xor rsi, rdx
    rsi = t75;

    // 0x141dc3840: imul rsi, rdx
    rsi = t76;

    // 0x141dc3844: mov rcx, rsi
    rcx = v3993;

    // 0x141dc3847: shr rcx, 0x3c
    rcx = t77;

    // 0x141dc384b: mov rdi, rsi
    rdi = v3993;

    // 0x141dc384e: shr rdi, 0x20
    rdi = t78;

    // 0x141dc3852: shr rdi, cl
    rdi = t79;

    // 0x141dc385f: xor rcx, rax
    rcx = t80;

    // 0x141dc3862: xor rdi, rsi
    rdi = t81;

    // 0x141dc3865: imul rdi, rdx
    rdi = t82;

    // 0x141dc3869: xor rdi, r8
    rdi = t83;

    // 0x141dc387a: xor rdx, rdi
    rdx = t84;

    // 0x141dc3884: mov r11, r9
    r11 = v3458;

    // 0x141dc3887: sub r11, r12
    r11 = t85;

    // 0x141dc388c: or rdx, rcx
    rdx = t86;

    // 0x141dc3896: sete al
    rax = t87;

    // 0x141dc38a3: xor rbx, rdx
    rbx = t88;

    // 0x141dc38a6: imul rbx, rdx
    rbx = t89;

    // 0x141dc38aa: mov rcx, rbx
    rcx = v4117;

    // 0x141dc38ad: shr rcx, 0x3c
    rcx = t90;

    // 0x141dc38b1: mov rdi, rbx
    rdi = v4117;

    // 0x141dc38b4: shr rdi, 0x20
    rdi = t91;

    // 0x141dc38b8: shr rdi, cl
    rdi = t92;

    // 0x141dc38bb: xor rdi, rbx
    rdi = t93;

    // 0x141dc38be: imul rdi, rdx
    rdi = t94;

    // 0x141dc38c2: xor rdi, r8
    rdi = t95;

    // 0x141dc38cf: xor rcx, rdi
    rcx = t96;

    // 0x141dc38de: sete cl
    rcx = t97;

    // 0x141dc38e1: and ecx, eax
    rcx = t98;

    // 0x141dc38e3: mov rax, rcx
    rax = v4189;

    // 0x141dc38e6: mov rdx, rcx
    rdx = v4189;

    // 0x141dc38e9: imul rax, r11
    rax = t99;

    // 0x141dc38f0: mov rcx, r15
    rcx = v4204;

    // 0x141dc38f3: sub rcx, rax
    rcx = t100;

    // 0x141dc38f6: add rax, r12
    rax = t101;

    // 0x141dc38fd: imul rcx, r13
    rcx = v4214;

    // 0x141dc390f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2872;

    // 0x141dc394b: add rax, r11
    rax = t102;

    // 0x141dc3958: add r8, rax
    r8 = t103;

    // 0x141dc3989: add rax, r11
    rax = t104;

    // 0x141dc3996: add rsi, rax
    rsi = t105;

    // 0x141dc39e6: add rax, r11
    rax = t106;

    // 0x141dc39e9: add r11, qword ptr [rbp - 0x10]
    r11 = t107;

    // 0x141dc39f1: imul rax, rdx
    rax = t108;

    // 0x141dc39f5: mov rdi, r15
    rdi = v4204;

    // 0x141dc39f8: sub rdi, rax
    rdi = t109;

    // 0x141dc39fb: add rax, r12
    rax = t110;

    // 0x141dc3a02: imul rdi, r13
    rdi = v4521;

    // 0x141dc3a0a: imul r8, rdx
    r8 = t111;

    // 0x141dc3a0e: mov rdi, r15
    rdi = v4204;

    // 0x141dc3a11: sub rdi, r8
    rdi = t112;

    // 0x141dc3a14: add r8, r12
    r8 = t113;

    // 0x141dc3a1e: imul rdi, r13
    rdi = v4569;

    // 0x141dc3a29: imul rsi, rdx
    rsi = t114;

    // 0x141dc3a2d: mov rdi, r15
    rdi = v4204;

    // 0x141dc3a30: sub rdi, rsi
    rdi = t115;

    // 0x141dc3a33: add rsi, r12
    rsi = t116;

    // 0x141dc3a3a: imul rdi, r13
    rdi = v4617;

    // 0x141dc3a45: imul r11, rdx
    r11 = t117;

    // 0x141dc3a49: sub r15, r11
    r15 = t118;

    // 0x141dc3a4c: imul r15, r13
    r15 = v4663;

    // 0x141dc3a50: lea rax, [r11 + r12]
    rax = t119;

    // 0x141dc3a54: add rax, r15
    rax = t120;

    // 0x141dc3a70: mov r8, rdx
    r8 = v4713;

    // 0x141dc3a77: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2992;

    // 0x141dc3a91: sub rdx, r11
    rdx = t121;

    // 0x141dc3a94: sub rdx, r15
    rdx = t122;

    // 0x141dc3aa1: add rax, rdx
    rax = t123;

    // 0x141dc3aa4: mov rbx, rax
    rbx = v4773;

    // 0x141dc3aa7: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3022;

    // 0x141dc3aab: mov rsi, rdi
    rsi = v4783;

    // 0x141dc3abc: mov rax, rsi
    rax = v4787;

    // 0x141dc3ac2: mov rcx, rax
    rcx = v4798;

    // 0x141dc3ada: mov r10, rdi
    r10 = v4783;

    // 0x141dc3aed: mov r11, rax
    r11 = v4837;

    // 0x141dc3af0: mov r9, rdx
    r9 = v4838;

    // 0x141dc3af9: imul rbx, r8
    rbx = v4781;

    // 0x141dc3b04: add r11, rcx
    r11 = v4803;

    // 0x141dc3b39: mov rax, r11
    rax = v4877;

    // 0x141dc3b46: mov rcx, r11
    rcx = v4877;

    // 0x141dc3b7c: mov r12, r11
    r12 = v4877;

    // 0x141dc3b8f: mov rdi, r11
    rdi = v4877;

    // 0x141dc3c1c: btr r10, 0x3f
    r10 = v5237;

    // 0x141dc3c21: or r10, rax
    r10 = v5349;

    // 0x141dc3c2b: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2870;

    // 0x141dc3c32: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4449;

    // 0x141dc3c39: add rdx, rcx
    rdx = t124;

    // 0x141dc3c3c: mov rax, r10
    rax = v5351;

    // 0x141dc3c3f: sub rax, rdx
    rax = t125;

    // 0x141dc3c4c: add rsi, rax
    rsi = t126;

    // 0x141dc3c4f: imul rsi, qword ptr [rbp - 0x10]
    rsi = v5393;

    // 0x141dc3c54: mov r8, qword ptr [rbp - 8]
    r8 = v4469;

    // 0x141dc3c58: add r8, rcx
    r8 = t127;

    // 0x141dc3c65: mov r10, qword ptr [rbp - 0x40]
    r10 = v2844;

    // 0x141dc3c69: mov rdi, r10
    rdi = v5417;

    // 0x141dc3c6c: xor rdi, rax
    rdi = t128;

    // 0x141dc3c6f: imul rdi, rax
    rdi = t129;

    // 0x141dc3c73: mov rcx, rdi
    rcx = v5428;

    // 0x141dc3c76: shr rcx, 0x3c
    rcx = t130;

    // 0x141dc3c7a: mov rdx, rdi
    rdx = v5428;

    // 0x141dc3c7d: shr rdx, 0x20
    rdx = t131;

    // 0x141dc3c81: shr rdx, cl
    rdx = t132;

    // 0x141dc3c84: add r8, rsi
    r8 = t133;

    // 0x141dc3c8b: xor rdx, rdi
    rdx = t134;

    // 0x141dc3c8e: imul rdx, rax
    rdx = t135;

    // 0x141dc3c9c: mov rsi, r10
    rsi = v5417;

    // 0x141dc3c9f: xor rsi, rax
    rsi = t136;

    // 0x141dc3ca2: imul rsi, rax
    rsi = t137;

    // 0x141dc3ca6: mov rcx, rsi
    rcx = v5498;

    // 0x141dc3ca9: shr rcx, 0x3c
    rcx = t138;

    // 0x141dc3cad: mov rdi, rsi
    rdi = v5498;

    // 0x141dc3cb0: shr rdi, 0x20
    rdi = t139;

    // 0x141dc3cb4: shr rdi, cl
    rdi = t140;

    // 0x141dc3cb7: xor rdi, rsi
    rdi = t141;

    // 0x141dc3cba: imul rdi, rax
    rdi = t142;

    // 0x141dc3cbe: xor rdi, rdx
    rdi = t143;

    // 0x141dc3ccb: add rax, rdi
    rax = t144;

    // 0x141dc3cd8: mov r8, r10
    r8 = v5417;

    // 0x141dc3cdb: xor r8, rdi
    r8 = t145;

    // 0x141dc3cde: imul r8, rdi
    r8 = t146;

    // 0x141dc3ce2: mov rcx, r8
    rcx = v5566;

    // 0x141dc3ce5: shr rcx, 0x3c
    rcx = t147;

    // 0x141dc3ce9: mov rsi, r8
    rsi = v5566;

    // 0x141dc3cec: shr rsi, 0x20
    rsi = t148;

    // 0x141dc3cf0: shr rsi, cl
    rsi = t149;

    // 0x141dc3cf3: xor rsi, r8
    rsi = t150;

    // 0x141dc3cf6: imul rsi, rdi
    rsi = t151;

    // 0x141dc3cfa: xor rsi, rdx
    rsi = t152;

    // 0x141dc3d07: mov r8, r10
    r8 = v5417;

    // 0x141dc3d0a: xor r8, rdi
    r8 = t153;

    // 0x141dc3d0d: imul r8, rdi
    r8 = t154;

    // 0x141dc3d11: mov rcx, r8
    rcx = v5624;

    // 0x141dc3d14: shr rcx, 0x3c
    rcx = t155;

    // 0x141dc3d18: mov r9, r8
    r9 = v5624;

    // 0x141dc3d1b: shr r9, 0x20
    r9 = t156;

    // 0x141dc3d1f: shr r9, cl
    r9 = t157;

    // 0x141dc3d2c: xor rcx, rsi
    rcx = t158;

    // 0x141dc3d2f: xor r9, r8
    r9 = t159;

    // 0x141dc3d32: imul r9, rdi
    r9 = t160;

    // 0x141dc3d36: xor r9, rdx
    r9 = t161;

    // 0x141dc3d43: xor rdi, r9
    rdi = t162;

    // 0x141dc3d48: or rdi, rcx
    rdi = t163;

    // 0x141dc3d52: sete sil
    rsi = t164;

    // 0x141dc3d60: mov r9, r10
    r9 = v5417;

    // 0x141dc3d63: xor r9, rdi
    r9 = t165;

    // 0x141dc3d66: imul r9, rdi
    r9 = t166;

    // 0x141dc3d6a: mov rcx, r9
    rcx = v5727;

    // 0x141dc3d6d: shr rcx, 0x3c
    rcx = t167;

    // 0x141dc3d71: mov r8, r9
    r8 = v5727;

    // 0x141dc3d74: shr r8, 0x20
    r8 = t168;

    // 0x141dc3d78: shr r8, cl
    r8 = t169;

    // 0x141dc3d7b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3679;

    // 0x141dc3d7f: mov r10, qword ptr [rbp - 0x98]
    r10 = v3747;

    // 0x141dc3d90: xor r8, r9
    r8 = t170;

    // 0x141dc3d93: imul r8, rdi
    r8 = t171;

    // 0x141dc3d97: xor r8, rdx
    r8 = t172;

    // 0x141dc3da4: xor rcx, r8
    rcx = t173;

    // 0x141dc3db3: sete cl
    rcx = t174;

    // 0x141dc3db6: and ecx, esi
    rcx = t175;

    // 0x141dc3db8: mov rdi, rcx
    rdi = v5809;

    // 0x141dc3dcc: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3104;

    // 0x141dc3dd0: xor rsi, rdx
    rsi = t176;

    // 0x141dc3dd3: imul rsi, rdx
    rsi = t177;

    // 0x141dc3dd7: mov rcx, rsi
    rcx = v5840;

    // 0x141dc3dda: shr rcx, 0x3c
    rcx = t178;

    // 0x141dc3dde: mov r8, rsi
    r8 = v5840;

    // 0x141dc3de1: shr r8, 0x20
    r8 = t179;

    // 0x141dc3de5: shr r8, cl
    r8 = t180;

    // 0x141dc3de8: xor r8, rsi
    r8 = t181;

    // 0x141dc3deb: imul r8, rdx
    r8 = t182;

    // 0x141dc3def: xor r8, qword ptr [rbp - 0x58]
    r8 = t183;

    // 0x141dc3dfa: imul rax, rdi
    rax = t184;

    // 0x141dc3dfe: mov rcx, r8
    rcx = v5880;

    // 0x141dc3e01: sub rcx, rax
    rcx = t185;

    // 0x141dc3e0e: add r14, rcx
    r14 = t186;

    // 0x141dc3e1b: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3074;

    // 0x141dc3e22: mov rdi, r8
    rdi = v5924;

    // 0x141dc3e2c: mov rcx, rdi
    rcx = v5935;

    // 0x141dc3e33: mov rdx, rdi
    rdx = v5935;

    // 0x141dc3e3d: imul r14, qword ptr [rbp - 0x18]
    r14 = t187;

    // 0x141dc3e42: add r14, rax
    r14 = t188;

    // 0x141dc3e56: mov rdi, r8
    rdi = v5924;

    // 0x141dc3e59: mov r9, r8
    r9 = v5924;

    // 0x141dc3e63: mov rcx, rdi
    rcx = v6000;

    // 0x141dc3e6a: mov rax, rdi
    rax = v6000;

    // 0x141dc3e7b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2872;

    // 0x141dc3e7f: mov r8, qword ptr [rbp - 0x48]
    r8 = v2911;

    // 0x141dc3e94: sub rsi, r14
    rsi = t189;

    // 0x141dc3e97: imul rsi, rcx
    rsi = v6064;

    // 0x141dc3e9b: mov r12, rsi
    r12 = v6072;

    // 0x141dc3ec4: mov rsi, r9
    rsi = v5991;

    // 0x141dc3ece: mov rcx, rsi
    rcx = v6124;

    // 0x141dc3ed5: mov rdi, rsi
    rdi = v6124;

    // 0x141dc3f18: mov rsi, r9
    rsi = v5991;

    // 0x141dc3f22: mov rcx, rsi
    rcx = v6202;

    // 0x141dc3f29: mov rdi, rsi
    rdi = v6202;

    // 0x141dc3f36: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4222;

    // 0x141dc3f3a: mov r10, qword ptr [rbp - 0x78]
    r10 = v4241;

    // 0x141dc3f7b: mov rdi, r9
    rdi = v5991;

    // 0x141dc3f85: mov rcx, rdi
    rcx = v6329;

    // 0x141dc3f8c: mov r8, rdi
    r8 = v6329;

    // 0x141dc3f96: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4529;

    // 0x141dc3f9a: mov r9, qword ptr [rbp - 0x68]
    r9 = v4548;

    // 0x141dc3fa3: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4363;

    // 0x141dc3faa: mov r9, qword ptr [rbp - 0x100]
    r9 = v4577;

    // 0x141dc3fb1: mov r10, qword ptr [rbp - 0xf8]
    r10 = v4596;

    // 0x141dc3fca: mov rax, r8
    rax = v6409;

    // 0x141dc3fcd: sub rax, r14
    rax = t190;

    // 0x141dc3fd0: sub rax, r12
    rax = t191;

    // 0x141dc3fe1: mov r10, qword ptr [rbp - 0x30]
    r10 = v2857;

    // 0x141dc3fe5: mov r8, r10
    r8 = v6458;

    // 0x141dc3fef: mov rcx, r8
    rcx = v6469;

    // 0x141dc3ff6: mov rsi, r8
    rsi = v6469;

    // 0x141dc400a: add r13, rax
    r13 = t192;

    // 0x141dc401e: mov r8, r10
    r8 = v6458;

    // 0x141dc4028: mov rcx, r8
    rcx = v6530;

    // 0x141dc402f: mov rax, r8
    rax = v6530;

    // 0x141dc404d: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2818;

    // 0x141dc4054: lea r11, [r14 + rcx]
    r11 = t193;

    // 0x141dc4058: lea r9, [r12 + r13]
    r9 = v6076;

    // 0x141dc4060: add r11, r9
    r11 = t194;

    // 0x141dc4085: mov rsi, r10
    rsi = v6458;

    // 0x141dc408f: mov rcx, rsi
    rcx = v6653;

    // 0x141dc4096: mov rdi, rsi
    rdi = v6653;

    // 0x141dc40a0: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4428;

    // 0x141dc40a7: mov r8, qword ptr [rbp - 0x80]
    r8 = v4625;

    // 0x141dc40ab: mov r12, qword ptr [rbp - 0x110]
    r12 = v4644;

    // 0x141dc40cd: sete r8b
    r8 = t195;

    // 0x141dc40e2: mov rsi, r10
    rsi = v6458;

    // 0x141dc40ec: mov rcx, rsi
    rcx = v6744;

    // 0x141dc40f3: mov rdi, rsi
    rdi = v6744;

    // 0x141dc4124: mov rsi, r10
    rsi = v6458;

    // 0x141dc412e: mov rcx, rsi
    rcx = v6818;

    // 0x141dc4135: mov r12, rsi
    r12 = v6818;

    // 0x141dc413c: shr r12, cl
    r12 = v6833;

    // 0x141dc413f: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4677;

    // 0x141dc4146: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4862;

    // 0x141dc414d: mov r10, qword ptr [rbp - 8]
    r10 = v5457;

    // 0x141dc415f: mov rax, r12
    rax = v6875;

    // 0x141dc4162: sub rax, r14
    rax = t196;

    // 0x141dc4165: sub rax, qword ptr [rbp - 0x28]
    rax = t197;

    // 0x141dc4169: sub rax, r13
    rax = v6892;

    // 0x141dc4176: add r13, rax
    r13 = t198;

    // 0x141dc4179: mov eax, r8d
    rax = t199;

    // 0x141dc417c: and al, r15b
    rax = t200;

    // 0x141dc417f: and al, bl
    rax = t200;

    // 0x141dc418f: add r9, r14
    r9 = t201;

    // 0x141dc4192: add r9, r13
    r9 = v6959;

    // 0x141dc419f: sub r10, r9
    r10 = t202;

    // 0x141dc41ac: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3022;

    // 0x141dc41b0: mov rax, rdi
    rax = v6987;

    // 0x141dc41b3: xor rax, r9
    rax = v6985;

    // 0x141dc41ba: mov rcx, rax
    rcx = v6998;

    // 0x141dc41c1: mov rdx, rax
    rdx = v6998;

    // 0x141dc41d5: mov rsi, rdi
    rsi = v6987;

    // 0x141dc41d8: mov r15, rdi
    r15 = v6987;

    // 0x141dc41db: xor rsi, r8
    rsi = v7027;

    // 0x141dc41e2: mov rcx, rsi
    rcx = v7040;

    // 0x141dc41e9: mov rdi, rsi
    rdi = v7040;

    // 0x141dc421b: mov rdx, r15
    rdx = v7031;

    // 0x141dc421e: xor rdx, rax
    rdx = v7107;

    // 0x141dc4225: mov rcx, rdx
    rcx = v7118;

    // 0x141dc422c: mov rsi, rdx
    rsi = v7118;

    // 0x141dc424d: add r11, r13
    r11 = v6611;

    // 0x141dc4250: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2872;

    // 0x141dc4254: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4713;

    // 0x141dc4261: imul r10, rcx
    r10 = v6977;

    // 0x141dc4265: add r11, r10
    r11 = t203;

    // 0x141dc4278: mov rsi, r15
    rsi = v7031;

    // 0x141dc427b: xor rsi, rax
    rsi = v7227;

    // 0x141dc4282: mov rcx, rsi
    rcx = v7238;

    // 0x141dc4289: mov r8, rsi
    r8 = v7238;

    // 0x141dc42bd: mov rsi, r15
    rsi = v7031;

    // 0x141dc42c0: xor rsi, rax
    rsi = v7311;

    // 0x141dc42c7: mov rcx, rsi
    rcx = v7322;

    // 0x141dc42ce: mov r8, rsi
    r8 = v7322;

    // 0x141dc42e2: sub r8, r14
    r8 = t204;

    // 0x141dc42e5: sub r8, qword ptr [rbp - 0x28]
    r8 = t205;

    // 0x141dc42e9: sub r8, qword ptr [rbp - 0x68]
    r8 = v7377;

    // 0x141dc42ed: sub r8, r13
    r8 = v7385;

    // 0x141dc42f0: sub r8, r10
    r8 = t206;

    // 0x141dc42fd: add r13, r8
    r13 = t207;

    // 0x141dc430a: add r13, r11
    r13 = v7210;

    // 0x141dc4317: mov r14, qword ptr [rbp - 0x20]
    r14 = v2872;

    // 0x141dc431e: mov r10, qword ptr [rbp - 0x140]
    r10 = v2831;

    // 0x141dc4325: sub rax, r10
    rax = t208;

    // 0x141dc4332: add rdi, rax
    rdi = t209;

    // 0x141dc4335: mov r15, qword ptr [rbp - 0xf0]
    r15 = v5809;

    // 0x141dc433c: imul rdi, r15
    rdi = t210;

    // 0x141dc4340: add r10, rdi
    r10 = t211;

    // 0x141dc434d: sub rcx, r10
    rcx = t212;

    // 0x141dc4350: mov r11, qword ptr [rbp - 0x18]
    r11 = v4198;

    // 0x141dc4354: imul rcx, r11
    rcx = t213;

    // 0x141dc4358: add rdi, rcx
    rdi = t214;

    // 0x141dc4365: sub rdx, rdi
    rdx = t215;

    // 0x141dc4375: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2870;

    // 0x141dc437c: sub rdi, r10
    rdi = t216;

    // 0x141dc437f: add rdi, rax
    rdi = t217;

    // 0x141dc4382: mov rax, qword ptr [rbp - 8]
    rax = v6937;

    // 0x141dc4386: or rax, qword ptr [rbp - 0x40]
    rax = v6044;

    // 0x141dc438a: or rax, qword ptr [rbp - 0x38]
    rax = v7548;

    // 0x141dc438e: imul rdx, rax
    rdx = v7511;

    // 0x141dc4392: sub rdi, rcx
    rdi = t218;

    // 0x141dc4395: sub rdi, rdx
    rdi = t219;

    // 0x141dc43a2: add r8, rdi
    r8 = t220;

    // 0x141dc43a5: add rcx, r10
    rcx = t221;

    // 0x141dc43a8: add rcx, rdx
    rcx = t222;

    // 0x141dc43b5: add rsi, rcx
    rsi = t223;

    // 0x141dc43b8: mov rdi, r9
    rdi = v7421;

    // 0x141dc43bb: or rdi, qword ptr [rbp - 0x30]
    rdi = v7193;

    // 0x141dc43c8: mov r10, qword ptr [rbp - 0x138]
    r10 = v3699;

    // 0x141dc43d2: imul r8, rdi
    r8 = v7584;

    // 0x141dc43d6: add rsi, r8
    rsi = t224;

    // 0x141dc43f5: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4363;

    // 0x141dc43fc: add rbx, rcx
    rbx = v7677;

    // 0x141dc43ff: mov r10, r11
    r10 = v7495;

    // 0x141dc4402: or r10, r15
    r10 = t225;

    // 0x141dc4405: imul r10, rbx
    r10 = t226;

    // 0x141dc4409: add r8, r10
    r8 = v7696;

    // 0x141dc440c: sub rcx, r10
    rcx = t227;

    // 0x141dc440f: mov r10, qword ptr [rbp - 0x50]
    r10 = v3022;

    // 0x141dc4413: add r10, rcx
    r10 = v7708;

    // 0x141dc4416: imul r10, rax
    r10 = v7718;

    // 0x141dc441a: add r8, r10
    r8 = t228;

    // 0x141dc441d: sub rcx, r10
    rcx = t229;

    // 0x141dc4420: add rcx, qword ptr [rbp - 0xa8]
    rcx = t230;

    // 0x141dc4427: imul rcx, rdi
    rcx = v7746;

    // 0x141dc442b: add rcx, r8
    rcx = t231;

    // 0x141dc442e: mov r8, qword ptr [rbp - 0x148]
    r8 = v3048;

    // 0x141dc4446: mov r11, qword ptr [rbp - 0x150]
    r11 = v3035;

    // 0x141dc4460: mov rax, qword ptr [rbp - 0x48]
    rax = v2911;

    // 0x141dc4464: mov r8, qword ptr [rbp - 0x10]
    r8 = v4713;

    // 0x141dc447a: mov r10, rax
    r10 = v7806;

    // 0x141dc449c: mov r10, qword ptr [rbp - 0x90]
    r10 = v5786;

    // 0x141dc44a3: or r10, qword ptr [rbp - 0xa0]
    r10 = t232;

    // 0x141dc44aa: setne bl
    rbx = t233;

    // 0x141dc44b0: mov r14, qword ptr [rbp - 0x128]
    r14 = v4166;

    // 0x141dc44b7: or r14, qword ptr [rbp - 0x130]
    r14 = t234;

    // 0x141dc44be: mov r14, qword ptr [rbp - 0x158]
    r14 = v2673;

    // 0x141dc44d3: setne r10b
    r10 = t235;

    // 0x141dc44d7: and r10d, ebx
    r10 = t236;

    // 0x141dc44e2: or eax, r10d
    rax = t237;

    // 0x141dc44e5: imul r11, rax
    r11 = t238;

    // 0x141dc44e9: mul rdi
    rax = t239;
    rdx = t240;

    // 0x141dc44ec: add rdx, r11
    rdx = t241;

    // 0x141dc44ef: add rax, qword ptr [rbp - 0xd8]
    rax = t242;

    // 0x141dc44f6: adc rdx, qword ptr [rbp - 0xd0]
    rdx = t243;

    // 0x141dc4515: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2818;

    // 0x141dc451f: add rax, qword ptr [rbp - 0x98]
    rax = t244;

    // 0x141dc4526: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4198;

    // 0x141dc452a: imul rax, rbx
    rax = t245;

    // 0x141dc453b: sub rdx, rax
    rdx = t246;

    // 0x141dc4548: add rdi, rdx
    rdi = t247;

    // 0x141dc454b: add rdx, qword ptr [rbp - 0x78]
    rdx = t248;

    // 0x141dc454f: mov r10, qword ptr [rbp - 0x40]
    r10 = v6044;

    // 0x141dc4553: imul rdi, r10
    rdi = v8089;

    // 0x141dc4557: sub rdx, rdi
    rdx = t249;

    // 0x141dc4564: add r8, rdx
    r8 = t250;

    // 0x141dc4567: add rdi, rax
    rdi = t251;

    // 0x141dc456a: mov r11, qword ptr [rbp - 0x38]
    r11 = v6572;

    // 0x141dc4572: mov rax, qword ptr [rbp - 0x160]
    rax = v3061;

    // 0x141dc4579: sub rax, rdi
    rax = t252;

    // 0x141dc457c: sub rax, r8
    rax = v8145;

    // 0x141dc457f: mov rdx, rax
    rdx = v8153;

    // 0x141dc458c: add rax, rdx
    rax = t253;

    // 0x141dc458f: add rdi, r8
    rdi = v8129;

    // 0x141dc459c: add rdx, rdi
    rdx = t254;

    // 0x141dc459f: mov rsi, qword ptr [rbp - 8]
    rsi = v6937;

    // 0x141dc45a7: add rdx, rax
    rdx = v8183;

    // 0x141dc45d0: add rdx, rax
    rdx = v8230;

    // 0x141dc45eb: add rcx, rax
    rcx = v8071;

    // 0x141dc45ff: imul rax, r15
    rax = t255;

    // 0x141dc460d: imul rdx, r15
    rdx = t256;

    // 0x141dc461b: add rcx, rdx
    rcx = t257;

    // 0x141dc461e: imul rcx, rbx
    rcx = t258;

    // 0x141dc4622: sub rdx, rcx
    rdx = t259;

    // 0x141dc462f: add rdi, rdx
    rdi = t260;

    // 0x141dc4632: imul rdi, r10
    rdi = v8320;

    // 0x141dc4636: sub rdx, rdi
    rdx = t261;

    // 0x141dc4643: add r8, rdx
    r8 = t262;

    // 0x141dc464a: sub rdx, r8
    rdx = v8332;

    // 0x141dc4657: add r10, rdx
    r10 = t263;

    // 0x141dc465e: sub rdx, r10
    rdx = v8354;

    // 0x141dc466b: add r11, rdx
    r11 = t264;

    // 0x141dc466e: imul r11, qword ptr [rbp - 0x30]
    r11 = v8386;

    // 0x141dc4673: sub rdx, r11
    rdx = t265;

    // 0x141dc4680: add rbx, rdx
    rbx = t266;

    // 0x141dc4687: add rax, qword ptr [rbp - 0xe8]
    rax = t267;

    // 0x141dc468e: add rax, rcx
    rax = t268;

    // 0x141dc4691: add rax, rdi
    rax = t269;

    // 0x141dc4694: add rax, r8
    rax = v8436;

    // 0x141dc4697: add rax, r10
    rax = v8444;

    // 0x141dc469a: add rax, r11
    rax = t270;

    // 0x141dc469d: add rax, rbx
    rax = v8460;

    // 0x141dc46aa: add rcx, rax
    rcx = t271;

    // 0x141dc46ad: add rcx, r13
    rcx = t272;

    // 0x141dc46b0: mov r12, r14
    r12 = v7914;

    // 0x141dc46ba: pop rbp
    rbp = v2057;

    // 0x1403e6503: mov rsp, r12
    rsp = v8494;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7657;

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
    rax = v7758;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t273;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e6513: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t274;
    *(uint8_t*)0x7fff001fee4e = t275;
    *(uint8_t*)0x7fff001fee4d = t276;
    *(uint8_t*)0x7fff001fee4c = t277;
    *(uint8_t*)0x7fff001fee4b = t278;
    *(uint8_t*)0x7fff001fee4a = t279;
    *(uint8_t*)0x7fff001fee49 = t280;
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
    *(uint8_t*)0x7fff001fee77 = t281;
    *(uint8_t*)0x7fff001fee76 = t282;
    *(uint8_t*)0x7fff001fee75 = t283;
    *(uint8_t*)0x7fff001fee74 = t284;
    *(uint8_t*)0x7fff001fee73 = t285;
    *(uint8_t*)0x7fff001fee72 = t286;
    *(uint8_t*)0x7fff001fee71 = t287;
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
    *(uint8_t*)0x7fff001fee97 = t288;
    *(uint8_t*)0x7fff001fee96 = t289;
    *(uint8_t*)0x7fff001fee95 = t290;
    *(uint8_t*)0x7fff001fee94 = t291;
    *(uint8_t*)0x7fff001fee93 = t292;
    *(uint8_t*)0x7fff001fee92 = t293;
    *(uint8_t*)0x7fff001fee91 = t294;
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
    *(uint8_t*)0x7fff001feecf = t295;
    *(uint8_t*)0x7fff001feece = t296;
    *(uint8_t*)0x7fff001feecd = t297;
    *(uint8_t*)0x7fff001feecc = t298;
    *(uint8_t*)0x7fff001feecb = t299;
    *(uint8_t*)0x7fff001feeca = t300;
    *(uint8_t*)0x7fff001feec9 = t301;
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
    *(uint8_t*)0x7fff001fee27 = t302;
    *(uint8_t*)0x7fff001fee26 = t303;
    *(uint8_t*)0x7fff001fee25 = t304;
    *(uint8_t*)0x7fff001fee24 = t305;
    *(uint8_t*)0x7fff001fee23 = t306;
    *(uint8_t*)0x7fff001fee22 = t307;
    *(uint8_t*)0x7fff001fee21 = t308;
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
    *(uint8_t*)0x7fff001fef2f = t309;
    *(uint8_t*)0x7fff001fef2e = t310;
    *(uint8_t*)0x7fff001fef2d = t311;
    *(uint8_t*)0x7fff001fef2c = t312;
    *(uint8_t*)0x7fff001fef2b = t313;
    *(uint8_t*)0x7fff001fef2a = t314;
    *(uint8_t*)0x7fff001fef29 = t315;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t316;
    *(uint8_t*)0x7fff001fef3e = t317;
    *(uint8_t*)0x7fff001fef3d = t318;
    *(uint8_t*)0x7fff001fef3c = t319;
    *(uint8_t*)0x7fff001fef3b = t320;
    *(uint8_t*)0x7fff001fef3a = t321;
    *(uint8_t*)0x7fff001fef39 = t322;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t323;
    *(uint8_t*)0x7fff001fef46 = t324;
    *(uint8_t*)0x7fff001fef45 = t325;
    *(uint8_t*)0x7fff001fef44 = t326;
    *(uint8_t*)0x7fff001fef43 = t327;
    *(uint8_t*)0x7fff001fef42 = t328;
    *(uint8_t*)0x7fff001fef41 = t329;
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
    *(uint8_t*)0x7fff001fef67 = t330;
    *(uint8_t*)0x7fff001fef66 = t331;
    *(uint8_t*)0x7fff001fef65 = t332;
    *(uint8_t*)0x7fff001fef64 = t333;
    *(uint8_t*)0x7fff001fef63 = t334;
    *(uint8_t*)0x7fff001fef62 = t335;
    *(uint8_t*)0x7fff001fef61 = t336;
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
    *(uint8_t*)0x7fff001fef97 = t337;
    *(uint8_t*)0x7fff001fef96 = t338;
    *(uint8_t*)0x7fff001fef95 = t339;
    *(uint8_t*)0x7fff001fef94 = t340;
    *(uint8_t*)0x7fff001fef93 = t341;
    *(uint8_t*)0x7fff001fef92 = t342;
    *(uint8_t*)0x7fff001fef91 = t343;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t344;
    *(uint8_t*)0x7fff001fef9e = t345;
    *(uint8_t*)0x7fff001fef9d = t346;
    *(uint8_t*)0x7fff001fef9c = t347;
    *(uint8_t*)0x7fff001fef9b = t348;
    *(uint8_t*)0x7fff001fef9a = t349;
    *(uint8_t*)0x7fff001fef99 = t350;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t351;
    *(uint8_t*)0x7fff001fefb6 = t352;
    *(uint8_t*)0x7fff001fefb5 = t353;
    *(uint8_t*)0x7fff001fefb4 = t354;
    *(uint8_t*)0x7fff001fefb3 = t355;
    *(uint8_t*)0x7fff001fefb2 = t356;
    *(uint8_t*)0x7fff001fefb1 = t357;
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

    // 0x1403c6df6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14113d0b5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14113d0c3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14113d0d5: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x14113d0ea: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x141dc34b1: push rbp
    *(uint8_t*)0x7fff001fee37 = t330;
    *(uint8_t*)0x7fff001fee36 = t331;
    *(uint8_t*)0x7fff001fee35 = t332;
    *(uint8_t*)0x7fff001fee34 = t333;
    *(uint8_t*)0x7fff001fee33 = t334;
    *(uint8_t*)0x7fff001fee32 = t335;
    *(uint8_t*)0x7fff001fee31 = t336;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141dc34c0: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x8d;
    *(uint8_t*)0x7fff001fed56 = 0xe7;
    *(uint8_t*)0x7fff001fed55 = 0x5d;
    *(uint8_t*)0x7fff001fed54 = 0x44;
    *(uint8_t*)0x7fff001fed53 = 0xee;
    *(uint8_t*)0x7fff001fed52 = 0xf2;
    *(uint8_t*)0x7fff001fed51 = 0x26;
    *(uint64_t*)0x7fff001fed50 = v2818;

    // 0x141dc34cc: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t358;
    *(uint8_t*)0x7fff001fecf6 = t359;
    *(uint8_t*)0x7fff001fecf5 = t360;
    *(uint8_t*)0x7fff001fecf4 = t361;
    *(uint8_t*)0x7fff001fecf3 = t362;
    *(uint8_t*)0x7fff001fecf2 = t363;
    *(uint8_t*)0x7fff001fecf1 = t364;
    *(uint64_t*)0x7fff001fecf0 = v2831;

    // 0x141dc34d8: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t365;
    *(uint8_t*)0x7fff001fedf6 = t366;
    *(uint8_t*)0x7fff001fedf5 = t367;
    *(uint8_t*)0x7fff001fedf4 = t368;
    *(uint8_t*)0x7fff001fedf3 = t369;
    *(uint8_t*)0x7fff001fedf2 = t370;
    *(uint8_t*)0x7fff001fedf1 = t371;
    *(uint64_t*)0x7fff001fedf0 = v2844;

    // 0x141dc34e4: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2857;

    // 0x141dc34f8: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0xf1;
    *(uint8_t*)0x7fff001fee16 = 0x6f;
    *(uint8_t*)0x7fff001fee15 = 0x6b;
    *(uint8_t*)0x7fff001fee14 = 0x1a;
    *(uint8_t*)0x7fff001fee13 = 0xb;
    *(uint8_t*)0x7fff001fee12 = 0xc8;
    *(uint8_t*)0x7fff001fee11 = 0xd1;
    *(uint64_t*)0x7fff001fee10 = v2872;

    // 0x141dc3516: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x8db184f1c1009f3c;

    // 0x141dc3520: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2911;

    // 0x141dc3531: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t372;
    *(uint8_t*)0x7fff001fed86 = t373;
    *(uint8_t*)0x7fff001fed85 = t374;
    *(uint8_t*)0x7fff001fed84 = t375;
    *(uint8_t*)0x7fff001fed83 = t376;
    *(uint8_t*)0x7fff001fed82 = t377;
    *(uint8_t*)0x7fff001fed81 = t378;
    *(uint64_t*)0x7fff001fed80 = v2870;

    // 0x141dc355b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2973;

    // 0x141dc3567: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v2992;

    // 0x141dc357a: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3009;

    // 0x141dc3589: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3022;

    // 0x141dc3595: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3035;

    // 0x141dc35a4: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3048;

    // 0x141dc35b3: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x6e;
    *(uint8_t*)0x7fff001fecd6 = 0xad;
    *(uint8_t*)0x7fff001fecd5 = 0xb6;
    *(uint8_t*)0x7fff001fecd4 = 0x5b;
    *(uint8_t*)0x7fff001fecd3 = 0x32;
    *(uint8_t*)0x7fff001fecd2 = 0xe1;
    *(uint8_t*)0x7fff001fecd1 = 0xe2;
    *(uint64_t*)0x7fff001fecd0 = v3061;

    // 0x141dc35c2: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xd2;
    *(uint8_t*)0x7fff001fed76 = 0xd9;
    *(uint8_t*)0x7fff001fed75 = 0x5f;
    *(uint8_t*)0x7fff001fed74 = 0xf2;
    *(uint8_t*)0x7fff001fed73 = 0x60;
    *(uint8_t*)0x7fff001fed72 = 0x30;
    *(uint8_t*)0x7fff001fed71 = 0x57;
    *(uint64_t*)0x7fff001fed70 = v3074;

    // 0x141dc35e9: mov esi, ebx
    *(bytes<0>*)<sym> = t379;

    // 0x141dc35eb: and esi, edx
    *(bytes<0>*)<sym> = t380;

    // 0x141dc35ed: mov dword ptr [rbp - 8], esi
    *(uint8_t*)0x7fff001fee2b = t381;
    *(uint8_t*)0x7fff001fee2a = t382;
    *(uint8_t*)0x7fff001fee29 = t383;
    *(uint32_t*)0x7fff001fee28 = v3111;

    // 0x141dc35f0: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x141dc35f7: lea r12d, [r10 + rbx]
    *(bytes<0>*)<sym> = t379;

    // 0x141dc35fb: and r12d, edx
    *(bytes<0>*)<sym> = t384;

    // 0x141dc35fe: lea r14d, [r10 + rbx]
    *(bytes<0>*)<sym> = t379;

    // 0x141dc3602: add r14d, 0x70
    *(bytes<0>*)<sym> = t385;

    // 0x141dc3606: and r14d, edx
    *(bytes<0>*)<sym> = t386;

    // 0x141dc361d: mov ecx, r11d
    *(bytes<0>*)<sym> = t387;

    // 0x141dc3620: and ecx, edx
    *(bytes<0>*)<sym> = t388;

    // 0x141dc3622: mov dword ptr [rbp - 0x18], ecx
    *(uint8_t*)0x7fff001fee1b = t389;
    *(uint8_t*)0x7fff001fee1a = t390;
    *(uint8_t*)0x7fff001fee19 = t391;
    *(uint32_t*)0x7fff001fee18 = v3198;

    // 0x141dc3628: cmp eax, r12d
    *(bytes<0>*)<sym> = t392;

    // 0x141dc362f: lea esi, [r9 + r11]
    *(bytes<0>*)<sym> = t393;

    // 0x141dc3637: and ecx, edx
    *(bytes<0>*)<sym> = t394;

    // 0x141dc363b: cmp r14d, 0x70
    *(bytes<0>*)<sym> = t395;

    // 0x141dc3642: add edi, eax
    *(bytes<0>*)<sym> = t396;

    // 0x141dc365c: cmp r13d, ecx
    *(bytes<0>*)<sym> = t397;

    // 0x141dc3662: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = t394;

    // 0x141dc3672: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = t398;

    // 0x141dc3683: movzx eax, al
    *(bytes<0>*)<sym> = t399;
    *(bytes<0>*)<sym> = t400;

    // 0x141dc36e9: lea ecx, [rdi + rbx]
    *(bytes<0>*)<sym> = t379;

    // 0x141dc36ec: and ecx, edx
    *(bytes<0>*)<sym> = t401;

    // 0x141dc36ee: lea r14d, [rdi + rbx]
    *(bytes<0>*)<sym> = t379;

    // 0x141dc36f2: add r14d, 0x70
    *(bytes<0>*)<sym> = t402;

    // 0x141dc36f6: and r14d, edx
    *(bytes<0>*)<sym> = t403;

    // 0x141dc3703: cmp dword ptr [rbp - 8], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dc370d: lea esi, [rax + r11]
    *(bytes<0>*)<sym> = t387;

    // 0x141dc3711: and esi, edx
    *(bytes<0>*)<sym> = t404;

    // 0x141dc3713: cmp r14d, ecx
    *(bytes<0>*)<sym> = t405;

    // 0x141dc3716: adc r11d, eax
    *(bytes<0>*)<sym> = t406;

    // 0x141dc3719: and edx, r11d
    *(bytes<0>*)<sym> = t407;

    // 0x141dc3727: cmp edx, esi
    *(bytes<0>*)<sym> = t408;

    // 0x141dc372c: cmp dword ptr [rbp - 0x18], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dc3732: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dc3750: movzx eax, r8b
    *(bytes<0>*)<sym> = t409;
    *(bytes<0>*)<sym> = t410;

    // 0x141dc375b: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t411;
    *(uint8_t*)0x7fff001fee0e = t412;
    *(uint8_t*)0x7fff001fee0d = t413;
    *(uint8_t*)0x7fff001fee0c = t414;
    *(uint8_t*)0x7fff001fee0b = t415;
    *(uint8_t*)0x7fff001fee0a = t416;
    *(uint8_t*)0x7fff001fee09 = t417;
    *(uint64_t*)0x7fff001fee08 = v3679;

    // 0x141dc376e: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3699;

    // 0x141dc3791: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t418;
    *(uint8_t*)0x7fff001fed9e = t419;
    *(uint8_t*)0x7fff001fed9d = t420;
    *(uint8_t*)0x7fff001fed9c = t421;
    *(uint8_t*)0x7fff001fed9b = t422;
    *(uint8_t*)0x7fff001fed9a = t423;
    *(uint8_t*)0x7fff001fed99 = t424;
    *(uint64_t*)0x7fff001fed98 = v3747;

    // 0x141dc37ae: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dc37b7: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dc3839: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t425;
    *(uint8_t*)0x7fff001fedd6 = t426;
    *(uint8_t*)0x7fff001fedd5 = t427;
    *(uint8_t*)0x7fff001fedd4 = t428;
    *(uint8_t*)0x7fff001fedd3 = t429;
    *(uint8_t*)0x7fff001fedd2 = t430;
    *(uint8_t*)0x7fff001fedd1 = t431;
    *(uint64_t*)0x7fff001fedd0 = v3104;

    // 0x141dc386c: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t432;
    *(uint8_t*)0x7fff001fedde = t433;
    *(uint8_t*)0x7fff001feddd = t434;
    *(uint8_t*)0x7fff001feddc = t435;
    *(uint8_t*)0x7fff001feddb = t436;
    *(uint8_t*)0x7fff001fedda = t437;
    *(uint8_t*)0x7fff001fedd9 = t438;
    *(uint64_t*)0x7fff001fedd8 = v3962;

    // 0x141dc388f: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t439;
    *(uint8_t*)0x7fff001fed06 = t440;
    *(uint8_t*)0x7fff001fed05 = t441;
    *(uint8_t*)0x7fff001fed04 = t442;
    *(uint8_t*)0x7fff001fed03 = t443;
    *(uint8_t*)0x7fff001fed02 = t444;
    *(uint8_t*)0x7fff001fed01 = t445;
    *(uint64_t*)0x7fff001fed00 = v4088;

    // 0x141dc38d2: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t446;
    *(uint8_t*)0x7fff001fed0e = t447;
    *(uint8_t*)0x7fff001fed0d = t448;
    *(uint8_t*)0x7fff001fed0c = t449;
    *(uint8_t*)0x7fff001fed0b = t450;
    *(uint8_t*)0x7fff001fed0a = t451;
    *(uint8_t*)0x7fff001fed09 = t452;
    *(uint64_t*)0x7fff001fed08 = v4166;

    // 0x141dc38e1: and ecx, eax
    *(bytes<0>*)<sym> = t453;

    // 0x141dc38f9: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t454;
    *(uint8_t*)0x7fff001fedfe = t455;
    *(uint8_t*)0x7fff001fedfd = t456;
    *(uint8_t*)0x7fff001fedfc = t457;
    *(uint8_t*)0x7fff001fedfb = t458;
    *(uint8_t*)0x7fff001fedfa = t459;
    *(uint8_t*)0x7fff001fedf9 = t460;
    *(uint64_t*)0x7fff001fedf8 = v4222;

    // 0x141dc3901: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t461;
    *(uint8_t*)0x7fff001fedbe = t462;
    *(uint8_t*)0x7fff001fedbd = t463;
    *(uint8_t*)0x7fff001fedbc = t464;
    *(uint8_t*)0x7fff001fedbb = t465;
    *(uint8_t*)0x7fff001fedba = t466;
    *(uint8_t*)0x7fff001fedb9 = t467;
    *(uint64_t*)0x7fff001fedb8 = v4241;

    // 0x141dc3916: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0xad;
    *(uint8_t*)0x7fff001fed16 = 0x77;
    *(uint8_t*)0x7fff001fed15 = 0x9;
    *(uint8_t*)0x7fff001fed14 = 0x41;
    *(uint8_t*)0x7fff001fed13 = 0x88;
    *(uint8_t*)0x7fff001fed12 = 0xac;
    *(uint8_t*)0x7fff001fed11 = 0x5f;
    *(uint64_t*)0x7fff001fed10 = v4260;

    // 0x141dc392c: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x9b;
    *(uint8_t*)0x7fff001fed5e = 0x16;
    *(uint8_t*)0x7fff001fed5d = 0x3d;
    *(uint8_t*)0x7fff001fed5c = 0x5f;
    *(uint8_t*)0x7fff001fed5b = 0x42;
    *(uint8_t*)0x7fff001fed5a = 0x7c;
    *(uint8_t*)0x7fff001fed59 = 0x26;
    *(uint64_t*)0x7fff001fed58 = v4287;

    // 0x141dc3937: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4306;

    // 0x141dc3975: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x5f;
    *(uint8_t*)0x7fff001fed6e = 0x10;
    *(uint8_t*)0x7fff001fed6d = 0x41;
    *(uint8_t*)0x7fff001fed6c = 0x61;
    *(uint8_t*)0x7fff001fed6b = 0x39;
    *(uint8_t*)0x7fff001fed6a = 0x8c;
    *(uint8_t*)0x7fff001fed69 = 0x1a;
    *(uint64_t*)0x7fff001fed68 = v4363;

    // 0x141dc39ba: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x71;
    *(uint8_t*)0x7fff001fedae = 0x13;
    *(uint8_t*)0x7fff001fedad = 0xbd;
    *(uint8_t*)0x7fff001fedac = 0x5f;
    *(uint8_t*)0x7fff001fedab = 0x7d;
    *(uint8_t*)0x7fff001fedaa = 0xaa;
    *(uint8_t*)0x7fff001feda9 = 0x7c;
    *(uint64_t*)0x7fff001feda8 = v4428;

    // 0x141dc39ce: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v4449;

    // 0x141dc39e2: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4469;

    // 0x141dc39ed: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t468;
    *(uint8_t*)0x7fff001fee1e = t469;
    *(uint8_t*)0x7fff001fee1d = t470;
    *(uint8_t*)0x7fff001fee1c = t471;
    *(uint8_t*)0x7fff001fee1b = t472;
    *(uint8_t*)0x7fff001fee1a = t473;
    *(uint8_t*)0x7fff001fee19 = t474;
    *(uint64_t*)0x7fff001fee18 = v4198;

    // 0x141dc39fe: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t475;
    *(uint8_t*)0x7fff001fedc6 = t476;
    *(uint8_t*)0x7fff001fedc5 = t477;
    *(uint8_t*)0x7fff001fedc4 = t478;
    *(uint8_t*)0x7fff001fedc3 = t479;
    *(uint8_t*)0x7fff001fedc2 = t480;
    *(uint8_t*)0x7fff001fedc1 = t481;
    *(uint64_t*)0x7fff001fedc0 = v4529;

    // 0x141dc3a06: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t482;
    *(uint8_t*)0x7fff001fedce = t483;
    *(uint8_t*)0x7fff001fedcd = t484;
    *(uint8_t*)0x7fff001fedcc = t485;
    *(uint8_t*)0x7fff001fedcb = t486;
    *(uint8_t*)0x7fff001fedca = t487;
    *(uint8_t*)0x7fff001fedc9 = t488;
    *(uint64_t*)0x7fff001fedc8 = v4548;

    // 0x141dc3a17: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t489;
    *(uint8_t*)0x7fff001fed36 = t490;
    *(uint8_t*)0x7fff001fed35 = t491;
    *(uint8_t*)0x7fff001fed34 = t492;
    *(uint8_t*)0x7fff001fed33 = t493;
    *(uint8_t*)0x7fff001fed32 = t494;
    *(uint8_t*)0x7fff001fed31 = t495;
    *(uint64_t*)0x7fff001fed30 = v4577;

    // 0x141dc3a22: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t496;
    *(uint8_t*)0x7fff001fed3e = t497;
    *(uint8_t*)0x7fff001fed3d = t498;
    *(uint8_t*)0x7fff001fed3c = t499;
    *(uint8_t*)0x7fff001fed3b = t500;
    *(uint8_t*)0x7fff001fed3a = t501;
    *(uint8_t*)0x7fff001fed39 = t502;
    *(uint64_t*)0x7fff001fed38 = v4596;

    // 0x141dc3a36: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t503;
    *(uint8_t*)0x7fff001fedb6 = t504;
    *(uint8_t*)0x7fff001fedb5 = t505;
    *(uint8_t*)0x7fff001fedb4 = t506;
    *(uint8_t*)0x7fff001fedb3 = t507;
    *(uint8_t*)0x7fff001fedb2 = t508;
    *(uint8_t*)0x7fff001fedb1 = t509;
    *(uint64_t*)0x7fff001fedb0 = v4625;

    // 0x141dc3a3e: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t510;
    *(uint8_t*)0x7fff001fed26 = t511;
    *(uint8_t*)0x7fff001fed25 = t512;
    *(uint8_t*)0x7fff001fed24 = t513;
    *(uint8_t*)0x7fff001fed23 = t514;
    *(uint8_t*)0x7fff001fed22 = t515;
    *(uint8_t*)0x7fff001fed21 = t516;
    *(uint64_t*)0x7fff001fed20 = v4644;

    // 0x141dc3a57: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t517;
    *(uint8_t*)0x7fff001fed1e = t518;
    *(uint8_t*)0x7fff001fed1d = t519;
    *(uint8_t*)0x7fff001fed1c = t520;
    *(uint8_t*)0x7fff001fed1b = t521;
    *(uint8_t*)0x7fff001fed1a = t522;
    *(uint8_t*)0x7fff001fed19 = t523;
    *(uint64_t*)0x7fff001fed18 = v4677;

    // 0x141dc3a6a: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x5cb4f317dd09dfc8;

    // 0x141dc3a73: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4713;

    // 0x141dc3afd: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t524;
    *(uint8_t*)0x7fff001fed2e = t525;
    *(uint8_t*)0x7fff001fed2d = t526;
    *(uint8_t*)0x7fff001fed2c = t527;
    *(uint8_t*)0x7fff001fed2b = t528;
    *(uint8_t*)0x7fff001fed2a = t529;
    *(uint8_t*)0x7fff001fed29 = t530;
    *(uint64_t*)0x7fff001fed28 = v4862;

    // 0x141dc3b56: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dc3b5c: cmp edi, esi
    *(bytes<0>*)<sym> = 0x1d537c;

    // 0x141dc3ba6: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dc3bb7: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dc3bbe: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x1b9e24;

    // 0x141dc3bf3: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0xffff7bfa;

    // 0x141dc3bfd: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dc3c24: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x2;
    *(uint8_t*)0x7fff001fed8e = 0x10;
    *(uint8_t*)0x7fff001fed8d = 0x1b;
    *(uint8_t*)0x7fff001fed8c = 0x73;
    *(uint8_t*)0x7fff001fed8b = 0xc4;
    *(uint8_t*)0x7fff001fed8a = 0x9d;
    *(uint8_t*)0x7fff001fed89 = 0x53;
    *(uint64_t*)0x7fff001fed88 = v5351;

    // 0x141dc3c87: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t531;
    *(uint8_t*)0x7fff001fee2e = t532;
    *(uint8_t*)0x7fff001fee2d = t533;
    *(uint8_t*)0x7fff001fee2c = t534;
    *(uint8_t*)0x7fff001fee2b = t535;
    *(uint8_t*)0x7fff001fee2a = t536;
    *(uint8_t*)0x7fff001fee29 = t537;
    *(uint64_t*)0x7fff001fee28 = v5457;

    // 0x141dc3d4b: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t538;
    *(uint8_t*)0x7fff001fed96 = t539;
    *(uint8_t*)0x7fff001fed95 = t540;
    *(uint8_t*)0x7fff001fed94 = t541;
    *(uint8_t*)0x7fff001fed93 = t542;
    *(uint8_t*)0x7fff001fed92 = t543;
    *(uint8_t*)0x7fff001fed91 = t544;
    *(uint64_t*)0x7fff001fed90 = v5696;

    // 0x141dc3da7: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t545;
    *(uint8_t*)0x7fff001feda6 = t546;
    *(uint8_t*)0x7fff001feda5 = t547;
    *(uint8_t*)0x7fff001feda4 = t548;
    *(uint8_t*)0x7fff001feda3 = t549;
    *(uint8_t*)0x7fff001feda2 = t550;
    *(uint8_t*)0x7fff001feda1 = t551;
    *(uint64_t*)0x7fff001feda0 = v5786;

    // 0x141dc3db6: and ecx, esi
    *(bytes<0>*)<sym> = t552;

    // 0x141dc3dbb: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t553;
    *(uint8_t*)0x7fff001fed46 = t554;
    *(uint8_t*)0x7fff001fed45 = t555;
    *(uint8_t*)0x7fff001fed44 = t556;
    *(uint8_t*)0x7fff001fed43 = t557;
    *(uint8_t*)0x7fff001fed42 = t558;
    *(uint8_t*)0x7fff001fed41 = t559;
    *(uint64_t*)0x7fff001fed40 = v5809;

    // 0x141dc3df3: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t560;
    *(uint8_t*)0x7fff001fed9e = t561;
    *(uint8_t*)0x7fff001fed9d = t562;
    *(uint8_t*)0x7fff001fed9c = t563;
    *(uint8_t*)0x7fff001fed9b = t564;
    *(uint8_t*)0x7fff001fed9a = t565;
    *(uint8_t*)0x7fff001fed99 = t566;
    *(uint64_t*)0x7fff001fed98 = v5880;

    // 0x141dc3e86: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6044;

    // 0x141dc3ead: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xfbc65a377a3cb1c9;

    // 0x141dc3eb7: mov dword ptr [rbp - 0x60], esi
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x141dc3ef3: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x233833cb4f88593f;

    // 0x141dc3f62: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x62ee4bfdb59ad809;

    // 0x141dc3f6b: mov dword ptr [rbp - 0xb4], esi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x141dc3f9e: movups xmmword ptr [r9 + rcx], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x9b163d5f427c2634;

    // 0x141dc3fb8: mov qword ptr [r10 + r9], rcx
    *(uint64_t*)0x7fff001fecb0 = v6381;

    // 0x141dc3fc6: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0xde;
    *(uint8_t*)0x7fff001fedbe = 0x4d;
    *(uint8_t*)0x7fff001fedbd = 0xc7;
    *(uint8_t*)0x7fff001fedbc = 0x19;
    *(uint8_t*)0x7fff001fedbb = 0x8a;
    *(uint8_t*)0x7fff001fedba = 0x92;
    *(uint8_t*)0x7fff001fedb9 = 0xcc;
    *(uint64_t*)0x7fff001fedb8 = v6409;

    // 0x141dc3fd3: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t567;
    *(uint8_t*)0x7fff001fee0e = t568;
    *(uint8_t*)0x7fff001fee0d = t569;
    *(uint8_t*)0x7fff001fee0c = t570;
    *(uint8_t*)0x7fff001fee0b = t571;
    *(uint8_t*)0x7fff001fee0a = t572;
    *(uint8_t*)0x7fff001fee09 = t573;
    *(uint64_t*)0x7fff001fee08 = v6076;

    // 0x141dc4045: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6572;

    // 0x141dc405c: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6590;

    // 0x141dc4070: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x336f63c37f55ddd8;

    // 0x141dc40b2: mov qword ptr [r12 + r8], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x71;
    *(uint8_t*)0x7fff001fecb6 = 0x13;
    *(uint8_t*)0x7fff001fecb5 = 0xbd;
    *(uint8_t*)0x7fff001fecb4 = 0x5f;
    *(uint8_t*)0x7fff001fecb3 = 0x7d;
    *(uint8_t*)0x7fff001fecb2 = 0xaa;
    *(uint8_t*)0x7fff001fecb1 = 0x7c;
    *(uint64_t*)0x7fff001fecb0 = v6682;

    // 0x141dc40ca: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf41cebd8389b1ed0;

    // 0x141dc4111: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x5b75d09063a3b5f8;

    // 0x141dc4151: mov qword ptr [rdi + rcx], r10
    *(uint8_t*)0x7fff001ff00f = t574;
    *(uint8_t*)0x7fff001ff00e = t575;
    *(uint8_t*)0x7fff001ff00d = t576;
    *(uint8_t*)0x7fff001ff00c = t577;
    *(uint8_t*)0x7fff001ff00b = t578;
    *(uint8_t*)0x7fff001ff00a = t579;
    *(uint8_t*)0x7fff001ff009 = t580;
    *(uint64_t*)0x7fff001ff008 = v6851;

    // 0x141dc4179: mov eax, r8d
    *(bytes<0>*)<sym> = t581;

    // 0x141dc4187: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6937;

    // 0x141dc425d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7193;

    // 0x141dc42ac: cmp r8, rax
    *(bytes<0>*)<sym> = 0x6bff678954f1d6;

    // 0x141dc44c5: mov qword ptr [r14], r13
    *(uint8_t*)0x7fff001fee47 = t582;
    *(uint8_t*)0x7fff001fee46 = t583;
    *(uint8_t*)0x7fff001fee45 = t584;
    *(uint8_t*)0x7fff001fee44 = t585;
    *(uint8_t*)0x7fff001fee43 = t586;
    *(uint8_t*)0x7fff001fee42 = t587;
    *(uint8_t*)0x7fff001fee41 = t588;
    *(uint64_t*)0x7fff001fee40 = v7432;

    // 0x141dc44c8: mov qword ptr [r14 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t589;
    *(uint8_t*)0x7fff001fee4e = t590;
    *(uint8_t*)0x7fff001fee4d = t591;
    *(uint8_t*)0x7fff001fee4c = t592;
    *(uint8_t*)0x7fff001fee4b = t593;
    *(uint8_t*)0x7fff001fee4a = t594;
    *(uint8_t*)0x7fff001fee49 = t595;
    *(uint64_t*)0x7fff001fee48 = v7657;

    // 0x141dc44cc: mov qword ptr [r14 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t596;
    *(uint8_t*)0x7fff001fef36 = t597;
    *(uint8_t*)0x7fff001fef35 = t598;
    *(uint8_t*)0x7fff001fef34 = t599;
    *(uint8_t*)0x7fff001fef33 = t600;
    *(uint8_t*)0x7fff001fef32 = t601;
    *(uint8_t*)0x7fff001fef31 = t602;
    *(uint64_t*)0x7fff001fef30 = v7758;

    // 0x141dc44d7: and r10d, ebx
    *(bytes<0>*)<sym> = t603;

    // 0x141dc44e2: or eax, r10d
    *(bytes<0>*)<sym> = t604;

    // 0x141dc44fd: mov qword ptr [r14 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t605;
    *(uint8_t*)0x7fff001fefae = t606;
    *(uint8_t*)0x7fff001fefad = t607;
    *(uint8_t*)0x7fff001fefac = t608;
    *(uint8_t*)0x7fff001fefab = t609;
    *(uint8_t*)0x7fff001fefaa = t610;
    *(uint8_t*)0x7fff001fefa9 = t611;
    *(uint64_t*)0x7fff001fefa8 = v8013;

    // 0x141dc4504: mov qword ptr [r14 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t612;
    *(uint8_t*)0x7fff001fefa6 = t613;
    *(uint8_t*)0x7fff001fefa5 = t614;
    *(uint8_t*)0x7fff001fefa4 = t615;
    *(uint8_t*)0x7fff001fefa3 = t616;
    *(uint8_t*)0x7fff001fefa2 = t617;
    *(uint8_t*)0x7fff001fefa1 = t618;
    *(uint64_t*)0x7fff001fefa0 = v8005;

    // 0x141dc45aa: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t619;
    *(uint8_t*)0x7fff001fefde = t620;
    *(uint8_t*)0x7fff001fefdd = t621;
    *(uint8_t*)0x7fff001fefdc = t622;
    *(uint8_t*)0x7fff001fefdb = t623;
    *(uint8_t*)0x7fff001fefda = t624;
    *(uint8_t*)0x7fff001fefd9 = t625;
    *(uint64_t*)0x7fff001fefd8 = v8197;

    // 0x141dc45d3: mov qword ptr [r14 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x2f;
    *(uint8_t*)0x7fff001fefe6 = 0x87;
    *(uint8_t*)0x7fff001fefe5 = 0xe2;
    *(uint8_t*)0x7fff001fefe4 = 0x19;
    *(uint8_t*)0x7fff001fefe3 = 0xa;
    *(uint8_t*)0x7fff001fefe2 = 0x3f;
    *(uint8_t*)0x7fff001fefe1 = 0xec;
    *(uint64_t*)0x7fff001fefe0 = v8232;

    // 0x141dc45ee: mov qword ptr [r14 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x4e;
    *(uint8_t*)0x7fff001fefee = 0x78;
    *(uint8_t*)0x7fff001fefed = 0xa9;
    *(uint8_t*)0x7fff001fefec = 0xb9;
    *(uint8_t*)0x7fff001fefeb = 0xc5;
    *(uint8_t*)0x7fff001fefea = 0x54;
    *(uint8_t*)0x7fff001fefe9 = 0xb7;
    *(uint64_t*)0x7fff001fefe8 = v8265;

    // 0x1403e6506: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x65;
    *(uint64_t*)0x7fff001fee38 = 0x1403e650b;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t626;

    // 0x1403e6513: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x65;
    *(uint64_t*)0x7fff001feff8 = 0x1403e6517;

    // 0x2101b73c49d537c: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t627;
    *(uint8_t*)0x2101b73c49d537c = t627;

    // 0x2101b73c49d537e: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t628;
    *(uint8_t*)0x2101b73c49d537c = t628;

    // 0x2101b73c49d5380: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t629;
    *(uint8_t*)0x2101b73c49d537c = t629;

    // 0x2101b73c49d5382: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t630;
    *(uint8_t*)0x2101b73c49d537c = t630;

    // 0x2101b73c49d5384: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t631;
    *(uint8_t*)0x2101b73c49d537c = t631;

    // 0x2101b73c49d5386: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t632;
    *(uint8_t*)0x2101b73c49d537c = t632;

    // 0x2101b73c49d5388: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t633;
    *(uint8_t*)0x2101b73c49d537c = t633;

    // 0x2101b73c49d538a: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t634;
    *(uint8_t*)0x2101b73c49d537c = t634;

    // 0x2101b73c49d538c: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t635;
    *(uint8_t*)0x2101b73c49d537c = t635;

    // 0x2101b73c49d538e: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t636;
    *(uint8_t*)0x2101b73c49d537c = t636;

    // 0x2101b73c49d5390: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t637;
    *(uint8_t*)0x2101b73c49d537c = t637;

    // 0x2101b73c49d5392: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t638;
    *(uint8_t*)0x2101b73c49d537c = t638;

    // 0x2101b73c49d5394: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t639;
    *(uint8_t*)0x2101b73c49d537c = t639;

    // 0x2101b73c49d5396: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t640;
    *(uint8_t*)0x2101b73c49d537c = t640;

    // 0x2101b73c49d5398: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t641;
    *(uint8_t*)0x2101b73c49d537c = t641;

    // 0x2101b73c49d539a: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t642;
    *(uint8_t*)0x2101b73c49d537c = t642;

    // 0x2101b73c49d539c: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t643;
    *(uint8_t*)0x2101b73c49d537c = t643;

    // 0x2101b73c49d539e: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t644;
    *(uint8_t*)0x2101b73c49d537c = t644;

    // 0x2101b73c49d53a0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t645;
    *(uint8_t*)0x2101b73c49d537c = t645;

    // 0x2101b73c49d53a2: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t646;
    *(uint8_t*)0x2101b73c49d537c = t646;

    // 0x2101b73c49d53a4: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t647;
    *(uint8_t*)0x2101b73c49d537c = t647;

    // 0x2101b73c49d53a6: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t648;
    *(uint8_t*)0x2101b73c49d537c = t648;

    // 0x2101b73c49d53a8: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t649;
    *(uint8_t*)0x2101b73c49d537c = t649;

    // 0x2101b73c49d53aa: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t650;
    *(uint8_t*)0x2101b73c49d537c = t650;

    // 0x2101b73c49d53ac: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t651;
    *(uint8_t*)0x2101b73c49d537c = t651;

    // 0x2101b73c49d53ae: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t652;
    *(uint8_t*)0x2101b73c49d537c = t652;

    // 0x2101b73c49d53b0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t653;
    *(uint8_t*)0x2101b73c49d537c = t653;

    // 0x2101b73c49d53b2: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t654;
    *(uint8_t*)0x2101b73c49d537c = t654;

    // 0x2101b73c49d53b4: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t655;
    *(uint8_t*)0x2101b73c49d537c = t655;

    // 0x2101b73c49d53b6: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t656;
    *(uint8_t*)0x2101b73c49d537c = t656;

    // 0x2101b73c49d53b8: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t657;
    *(uint8_t*)0x2101b73c49d537c = t657;

    // 0x2101b73c49d53ba: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t658;
    *(uint8_t*)0x2101b73c49d537c = t658;

    // 0x2101b73c49d53bc: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t659;
    *(uint8_t*)0x2101b73c49d537c = t659;

    // 0x2101b73c49d53be: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t660;
    *(uint8_t*)0x2101b73c49d537c = t660;

    // 0x2101b73c49d53c0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t661;
    *(uint8_t*)0x2101b73c49d537c = t661;

    // 0x2101b73c49d53c2: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t662;
    *(uint8_t*)0x2101b73c49d537c = t662;

    // 0x2101b73c49d53c4: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t663;
    *(uint8_t*)0x2101b73c49d537c = t663;

    // 0x2101b73c49d53c6: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t664;
    *(uint8_t*)0x2101b73c49d537c = t664;

    // 0x2101b73c49d53c8: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t665;
    *(uint8_t*)0x2101b73c49d537c = t665;

    // 0x2101b73c49d53ca: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t666;
    *(uint8_t*)0x2101b73c49d537c = t666;

    // 0x2101b73c49d53cc: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t667;
    *(uint8_t*)0x2101b73c49d537c = t667;

    // 0x2101b73c49d53ce: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t668;
    *(uint8_t*)0x2101b73c49d537c = t668;

    // 0x2101b73c49d53d0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t669;
    *(uint8_t*)0x2101b73c49d537c = t669;
```
