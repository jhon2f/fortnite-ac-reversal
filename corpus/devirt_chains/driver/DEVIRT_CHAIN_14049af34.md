# Devirtualized pseudocode — chain driver_14049af34

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049af34` |
| seed | `0x955130403b4af4ad` |
| insns_emulated | `3985` |
| expected_insns | `1065` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25c1c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1030 |
| raw mem_writes | 6950 |
| stmts after lifting | 2422 |
| constant-only writes before fold | 1287 |
| constant-only writes after fold  | 1287 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 739 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25c1e
```

## CSE common sub-expressions

```
    t1 = (v3115 ^ v3113)
    t2 = (v3117 * v3113)
    t3 = (v3128 >> 0x3c)
    t4 = (v3154 >> 0x3c)
    t5 = zext<?>(v3165)
    t6 = (v3158 >> (zext<64>(extract<7:0>(v3130)) & 0x3f))
    t7 = (v3168 ^ v3124)
    t8 = (v3175 * v3113)
    t9 = (v3188 ^ v3186)
   t10 = (v3190 * v3186)
   t11 = (v3201 >> 0x3c)
   t12 = (v3210 >> 0x3c)
   t13 = zext<?>(v3221)
   t14 = (v3214 >> (zext<64>(extract<7:0>(v3203)) & 0x3f))
   t15 = (v3224 ^ v3197)
   t16 = (v3231 * v3186)
   t17 = (v3182 ^ v3238)
   t18 = (v3270 ^ v3263)
   t19 = concat(0x0, ((v3284 == 0) ? 0x1 : 0x0))
   t20 = (v3312 ^ v3310)
   t21 = (v3325 * v3310)
   t22 = (v3336 >> 0x3c)
   t23 = (v3345 >> 0x3c)
   t24 = zext<?>(v3360)
   t25 = (v3353 >> (zext<64>(extract<7:0>(v3338)) & 0x3f))
   t26 = (v3363 ^ v3332)
   t27 = (v3370 * v3310)
   t28 = (v3377 ^ v3238)
   t29 = (v3399 ^ v3381)
   t30 = concat(0x0, ((v3413 == 0) ? 0x1 : 0x0))
   t31 = (v3430 ^ v3428)
   t32 = (v3432 * v3428)
   t33 = (v3443 >> 0x3c)
   t34 = (v3452 >> 0x3c)
   t35 = zext<?>(v3463)
   t36 = (v3456 >> (zext<64>(extract<7:0>(v3445)) & 0x3f))
   t37 = (v3466 ^ v3439)
   t38 = (v3473 * v3428)
   t39 = (v3480 ^ v3238)
   t40 = concat(0x0, ((v3513 == 1) ? 0x1 : 0x0))
   t41 = concat(0x0, ((v3513 == 0) ? 0x1 : 0x0))
   t42 = (v3556 ^ v3554)
   t43 = (v3558 * v3554)
   t44 = (v3569 >> 0x3c)
   t45 = (v3595 >> 0x2)
   t46 = zext<?>(v3606)
   t47 = (v3599 >> (zext<64>(extract<7:0>(v3571)) & 0x3f))
   t48 = (v3609 ^ v3565)
   t49 = (v3616 * v3554)
   t50 = (v3629 ^ v3627)
   t51 = (v3631 * v3627)
   t52 = (v3642 >> 0x3c)
   t53 = (v3651 >> 0x2)
   t54 = zext<?>(v3662)
   t55 = (v3655 >> (zext<64>(extract<7:0>(v3644)) & 0x3f))
   t56 = (v3665 ^ v3638)
   t57 = (v3672 * v3627)
   t58 = (v3679 ^ v3623)
   t59 = (v3690 ^ v3683)
   t60 = (v3701 ^ v3699)
   t61 = (v3716 * v3699)
   t62 = (v3727 >> 0x3c)
   t63 = (v3736 >> 0x2)
   t64 = zext<?>(v3753)
   t65 = (v3746 >> (zext<64>(extract<7:0>(v3729)) & 0x3f))
   t66 = (v3756 ^ v3723)
   t67 = (v3763 * v3699)
   t68 = (v3770 ^ v3623)
   t69 = (v3792 ^ v3785)
   t70 = (v3794 | v3692)
   t71 = concat(extract<63:8>(v3692), ((v3821 == 1) ? 0x1 : 0x0))
   t72 = (v3703 ^ v3825)
   t73 = (v3827 * v3825)
   t74 = (v3838 >> 0x3c)
   t75 = (v3847 >> 0x2)
   t76 = zext<?>(v3858)
   t77 = (v3851 >> (zext<64>(extract<7:0>(v3840)) & 0x3f))
   t78 = (v3861 ^ v3834)
   t79 = (v3868 * v3825)
   t80 = concat(extract<63:8>(v3692), (((v3821 == 1) ? 0x1 : 0x0) & 0x1))
   t81 = (v3875 ^ v3623)
   t82 = concat(0x0, ((v3901 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v3908)
   t84 = zext<?>(v3911)
   t85 = (v4297 | v4290)
   t86 = (v3426 | v4299)
   t87 = (v4306 | v3912)
   t88 = (v4364 | v4346)
   t89 = (v4378 * v4371)
   t90 = (v4384 + v4380)
   t91 = (v4405 * v4371)
   t92 = (v4411 + v4407)
   t93 = (v4806 * 0x600000000400)
   t94 = (v4841 * v2055)
   t95 = (v6287 | v3279)
   t96 = concat(extract<63:8>(v6289), ((v6294 == 1) ? 0x1 : 0x0))
   t97 = concat(0x0, (0x1 & ((v6294 == 1) ? 0x1 : 0x0)))
   t98 = zext<?>(v6306)
   t99 = (v6311 ^ v6309)
  t100 = (v6313 * v6309)
  t101 = (v6324 >> 0x3c)
  t102 = concat(extract<63:8>(v6289), 0x7c)
  t103 = (v6333 >> 0x3c)
  t104 = zext<?>(v6344)
  t105 = (v6337 >> (zext<64>(extract<7:0>(v6326)) & 0x3f))
  t106 = zext<?>(v6356)
  t107 = (v6347 ^ v6320)
  t108 = (v6364 * v6309)
  t109 = (v6371 ^ v3238)
  t110 = (v6401 - v6393)
  t111 = (v6411 + v6403)
  t112 = (v6413 * v6357)
  t113 = (v6429 ^ v6427)
  t114 = (v6431 * v6427)
  t115 = (v6442 >> 0x3c)
  t116 = concat(extract<63:8>(v6438), 0xc2)
  t117 = (v6451 >> 0x2)
  t118 = zext<?>(v6464)
  t119 = (v6457 >> (zext<64>(extract<7:0>(v6444)) & 0x3f))
  t120 = (v6421 + v6393)
  t121 = (v6467 ^ v6453)
  t122 = (v6482 * v6427)
  t123 = (v6489 ^ v3623)
  t124 = (v6500 - v6474)
  t125 = (v6493 - v6474)
  t126 = (v6516 - v6512)
  t127 = concat(extract<63:8>(v6465), 0x20)
  t128 = (v6576 + v6524)
  t129 = (v6578 * v6615)
  t130 = (v6512 + v6617)
  t131 = (v6621 + v6474)
  t132 = (v6631 - v6474)
  t133 = (v6633 - v6512)
  t134 = (v6641 - v6617)
  t135 = (v6657 - v6623)
  t136 = (v6649 - v6669)
  t137 = (v6681 + v6673)
  t138 = (v6623 + v5509)
  t139 = (v6691 + v6669)
  t140 = (v6707 + v6699)
  t141 = (v6862 | v6510)
  t142 = (v7018 * v7020)
  t143 = (v7026 * v7022)
  t144 = (v7028 + v7020)
  t145 = (v7040 - v7020)
  t146 = (v7050 * v7022)
  t147 = (v7052 + v7042)
  t148 = (v7064 | v6860)
  t149 = (v7056 * v7066)
  t150 = (v7084 + v7032)
  t151 = (v6425 * v7096)
  t152 = (v7102 * v7098)
  t153 = (v7108 * v7098)
  t154 = zext<?>(v7129)
  t155 = zext<?>(v7137)
  t156 = (v7104 + v7096)
  t157 = zext<?>(v7160)
  t158 = zext<?>(v7163)
  t159 = zext<?>(v7171)
  t160 = (v7186 >> 0x1d)
  t161 = zext<?>(v7195)
  t162 = zext<?>(v7198)
  t163 = zext<?>(v7215)
  t164 = zext<?>(v7218)
  t165 = concat(0x0, (((~(v7252) & ~(v7256)) == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v7270)
  t167 = zext<?>(v7286)
  t168 = zext<?>(v7295)
  t169 = (v7287 << 0x1d)
  t170 = (v7127 >> 0x3a)
  t171 = concat(0x0, extract<7:0>(v7324))
  t172 = concat(extract<63:8>(v7199), 0x0)
  t173 = concat(extract<63:8>(v7426), (((~(v7383) & ~(v7387)) == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v7443)
  t175 = zext<?>(v7452)
  t176 = concat(0x7fff001fee, ((v7466 == 1) ? 0x1 : 0x0))
  t177 = concat(0x0, ((((~(v7252) & ~(v7256)) == 1) ? 0x1 : 0x0) & ((v7466 == 1) ? 0x1 : 0x0)))
  t178 = concat(0x0, (((((~(v7252) & ~(v7256)) == 1) ? 0x1 : 0x0) & ((v7466 == 1) ? 0x1 : 0x0)) | (((~(v7383) & ~(v7387)) == 1) ? 0x1 : 0x0)))
  t179 = concat(0x0, ((((((~(v7252) & ~(v7256)) == 1) ? 0x1 : 0x0) & ((v7466 == 1) ? 0x1 : 0x0)) | (((~(v7383) & ~(v7387)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7324)))
  t180 = concat(0x0, (extract<7:0>(v7324) - ((((((~(v7252) & ~(v7256)) == 1) ? 0x1 : 0x0) & ((v7466 == 1) ? 0x1 : 0x0)) | (((~(v7383) & ~(v7387)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7324))))
  t181 = (v7516 & v7310)
  t182 = (v7518 - v5537)
  t183 = (v7525 + v7110)
  t184 = zext<?>(v7542)
  t185 = (v7543 << 0x3a)
  t186 = (v7533 + v7545)
  t187 = (v7552 * v7560)
  t188 = (v7562 + v7150)
  t189 = (v7607 * v7615)
  t190 = (v7593 + v7617)
  t191 = (v7625 - v7617)
  t192 = (v7641 * v7560)
  t193 = (v7649 + v7633)
  t194 = -(v7674)
  t195 = (v7684 + v7674)
  t196 = (v7722 - v7720)
  t197 = (v7732 + v7724)
  t198 = (v7734 * v7615)
  t199 = (v7780 * v7615)
  t200 = (v7764 * v7792)
  t201 = (v7798 * v7794)
  t202 = (v7800 + v7792)
  t203 = -(v7792)
  t204 = (v7822 * v7794)
  t205 = (v7824 + v7814)
  t206 = (v7828 * v7560)
  t207 = (v7836 + v7804)
  t208 = (v7863 + v7766)
  t209 = (v7879 - v7871)
  t210 = (v7891 + v7889)
  t211 = (v7770 - v7788)
  t212 = (v7969 + v7961)
  t213 = (v7961 - v7979)
  t214 = (v7991 + v7983)
  t215 = (v7993 * v3912)
  t216 = (v7983 - v8001)
  t217 = (v8013 + v8005)
  t218 = (v8005 - v8023)
  t219 = (v8035 + v8027)
  t220 = (v8057 + v7788)
  t221 = (v8065 + v7979)
  t222 = (v8073 + v8001)
  t223 = (v8081 + v8023)
  t224 = (v8105 + v8097)
  t225 = (v8107 + v6723)
  t226 = (v8291 * v8289)
  t227 = (v8297 >> 0x20)
  t228 = (v8306 >> 0x3c)
  t229 = (v8299 >> (zext<64>(extract<7:0>(v8308)) & 0x3f))
  t230 = (v8315 ^ v8293)
  t231 = (v8324 * v8289)
  t232 = (v8331 ^ v8285)
  t233 = (v8356 * v8335)
  t234 = -(v8358)
  t235 = (v8374 * v8335)
  t236 = (v8380 ^ v8285)
  t237 = (v8382 ^ v8376)
  t238 = (v8396 * v8335)
  t239 = (v8402 - v8398)
  t240 = extract<63:56>(v2048)
  t241 = extract<55:48>(v2048)
  t242 = extract<47:40>(v2048)
  t243 = extract<39:32>(v2048)
  t244 = extract<31:24>(v2048)
  t245 = extract<23:16>(v2048)
  t246 = extract<15:8>(v2048)
  t247 = extract<63:56>(v2050)
  t248 = extract<55:48>(v2050)
  t249 = extract<47:40>(v2050)
  t250 = extract<39:32>(v2050)
  t251 = extract<31:24>(v2050)
  t252 = extract<23:16>(v2050)
  t253 = extract<15:8>(v2050)
  t254 = extract<63:56>(v2054)
  t255 = extract<55:48>(v2054)
  t256 = extract<47:40>(v2054)
  t257 = extract<39:32>(v2054)
  t258 = extract<31:24>(v2054)
  t259 = extract<23:16>(v2054)
  t260 = extract<15:8>(v2054)
  t261 = extract<63:56>(v2058)
  t262 = extract<55:48>(v2058)
  t263 = extract<47:40>(v2058)
  t264 = extract<39:32>(v2058)
  t265 = extract<31:24>(v2058)
  t266 = extract<23:16>(v2058)
  t267 = extract<15:8>(v2058)
  t268 = extract<63:56>(v2056)
  t269 = extract<55:48>(v2056)
  t270 = extract<47:40>(v2056)
  t271 = extract<39:32>(v2056)
  t272 = extract<31:24>(v2056)
  t273 = extract<23:16>(v2056)
  t274 = extract<15:8>(v2056)
  t275 = extract<63:56>(v2051)
  t276 = extract<55:48>(v2051)
  t277 = extract<47:40>(v2051)
  t278 = extract<39:32>(v2051)
  t279 = extract<31:24>(v2051)
  t280 = extract<23:16>(v2051)
  t281 = extract<15:8>(v2051)
  t282 = extract<63:56>(v2053)
  t283 = extract<55:48>(v2053)
  t284 = extract<47:40>(v2053)
  t285 = extract<39:32>(v2053)
  t286 = extract<31:24>(v2053)
  t287 = extract<23:16>(v2053)
  t288 = extract<15:8>(v2053)
  t289 = extract<63:56>(v2055)
  t290 = extract<55:48>(v2055)
  t291 = extract<47:40>(v2055)
  t292 = extract<39:32>(v2055)
  t293 = extract<31:24>(v2055)
  t294 = extract<23:16>(v2055)
  t295 = extract<15:8>(v2055)
  t296 = extract<63:56>(v2057)
  t297 = extract<55:48>(v2057)
  t298 = extract<47:40>(v2057)
  t299 = extract<39:32>(v2057)
  t300 = extract<31:24>(v2057)
  t301 = extract<23:16>(v2057)
  t302 = extract<15:8>(v2057)
  t303 = extract<63:56>(v2403)
  t304 = extract<55:48>(v2403)
  t305 = extract<47:40>(v2403)
  t306 = extract<39:32>(v2403)
  t307 = extract<31:24>(v2403)
  t308 = extract<23:16>(v2403)
  t309 = extract<15:8>(v2403)
  t310 = extract<63:56>(v2059)
  t311 = extract<55:48>(v2059)
  t312 = extract<47:40>(v2059)
  t313 = extract<39:32>(v2059)
  t314 = extract<31:24>(v2059)
  t315 = extract<23:16>(v2059)
  t316 = extract<15:8>(v2059)
  t317 = extract<63:56>(v2049)
  t318 = extract<55:48>(v2049)
  t319 = extract<47:40>(v2049)
  t320 = extract<39:32>(v2049)
  t321 = extract<31:24>(v2049)
  t322 = extract<23:16>(v2049)
  t323 = extract<15:8>(v2049)
  t324 = extract<31:0>(v3130)
  t325 = extract<31:0>(v3203)
  t326 = extract<63:56>(v3279)
  t327 = extract<55:48>(v3279)
  t328 = extract<47:40>(v3279)
  t329 = extract<39:32>(v3279)
  t330 = extract<31:24>(v3279)
  t331 = extract<23:16>(v3279)
  t332 = extract<15:8>(v3279)
  t333 = extract<63:56>(v3111)
  t334 = extract<55:48>(v3111)
  t335 = extract<47:40>(v3111)
  t336 = extract<39:32>(v3111)
  t337 = extract<31:24>(v3111)
  t338 = extract<23:16>(v3111)
  t339 = extract<15:8>(v3111)
  t340 = extract<31:0>(v3338)
  t341 = extract<63:56>(v3238)
  t342 = extract<55:48>(v3238)
  t343 = extract<47:40>(v3238)
  t344 = extract<39:32>(v3238)
  t345 = extract<31:24>(v3238)
  t346 = extract<23:16>(v3238)
  t347 = extract<15:8>(v3238)
  t348 = extract<63:56>(v3408)
  t349 = extract<55:48>(v3408)
  t350 = extract<47:40>(v3408)
  t351 = extract<39:32>(v3408)
  t352 = extract<31:24>(v3408)
  t353 = extract<23:16>(v3408)
  t354 = extract<15:8>(v3408)
  t355 = extract<31:0>(v3445)
  t356 = (v3484 - v3491)
  t357 = extract<31:0>(v3571)
  t358 = extract<31:0>(v3644)
  t359 = extract<63:56>(v3541)
  t360 = extract<55:48>(v3541)
  t361 = extract<47:40>(v3541)
  t362 = extract<39:32>(v3541)
  t363 = extract<31:24>(v3541)
  t364 = extract<23:16>(v3541)
  t365 = extract<15:8>(v3541)
  t366 = extract<31:0>(v3729)
  t367 = extract<63:56>(v3623)
  t368 = extract<55:48>(v3623)
  t369 = extract<47:40>(v3623)
  t370 = extract<39:32>(v3623)
  t371 = extract<31:24>(v3623)
  t372 = extract<23:16>(v3623)
  t373 = extract<15:8>(v3623)
  t374 = extract<31:0>(v3840)
  t375 = (v3886 - v3893)
  t376 = (((v3821 == 1) ? 0x1 : 0x0) & 0x1)
  t377 = zext<?>(v3907)
  t378 = (extract<31:0>(v3905) & v3908)
  t379 = extract<63:56>(v3912)
  t380 = extract<55:48>(v3912)
  t381 = extract<47:40>(v3912)
  t382 = extract<39:32>(v3912)
  t383 = extract<31:24>(v3911)
  t384 = extract<23:16>(v3911)
  t385 = extract<15:8>(v3911)
  t386 = extract<63:56>(v4386)
  t387 = extract<55:48>(v4386)
  t388 = extract<47:40>(v4386)
  t389 = extract<39:32>(v4386)
  t390 = extract<31:24>(v4386)
  t391 = extract<23:16>(v4386)
  t392 = extract<15:8>(v4386)
  t393 = extract<63:56>(v4413)
  t394 = extract<55:48>(v4413)
  t395 = extract<47:40>(v4413)
  t396 = extract<39:32>(v4413)
  t397 = extract<31:24>(v4413)
  t398 = extract<23:16>(v4413)
  t399 = extract<15:8>(v4413)
  t400 = extract<63:56>(v4810)
  t401 = extract<55:48>(v4810)
  t402 = extract<47:40>(v4810)
  t403 = extract<39:32>(v4810)
  t404 = extract<31:24>(v4810)
  t405 = extract<23:16>(v4810)
  t406 = extract<15:8>(v4810)
  t407 = extract<63:56>(v4843)
  t408 = extract<55:48>(v4843)
  t409 = extract<47:40>(v4843)
  t410 = extract<39:32>(v4843)
  t411 = extract<31:24>(v4843)
  t412 = extract<23:16>(v4843)
  t413 = extract<15:8>(v4843)
  t414 = extract<63:56>(v5524)
  t415 = extract<55:48>(v5524)
  t416 = extract<47:40>(v5524)
  t417 = extract<39:32>(v5524)
  t418 = extract<31:24>(v5524)
  t419 = extract<23:16>(v5524)
  t420 = extract<15:8>(v5524)
  t421 = extract<63:56>(v5537)
  t422 = extract<55:48>(v5537)
  t423 = extract<47:40>(v5537)
  t424 = extract<39:32>(v5537)
  t425 = extract<31:24>(v5537)
  t426 = extract<23:16>(v5537)
  t427 = extract<15:8>(v5537)
  t428 = extract<63:56>(v5550)
  t429 = extract<55:48>(v5550)
  t430 = extract<47:40>(v5550)
  t431 = extract<39:32>(v5550)
  t432 = extract<31:24>(v5550)
  t433 = extract<23:16>(v5550)
  t434 = extract<15:8>(v5550)
  t435 = extract<63:56>(v5563)
  t436 = extract<55:48>(v5563)
  t437 = extract<47:40>(v5563)
  t438 = extract<39:32>(v5563)
  t439 = extract<31:24>(v5563)
  t440 = extract<23:16>(v5563)
  t441 = extract<15:8>(v5563)
  t442 = extract<63:56>(v5576)
  t443 = extract<55:48>(v5576)
  t444 = extract<47:40>(v5576)
  t445 = extract<39:32>(v5576)
  t446 = extract<31:24>(v5576)
  t447 = extract<23:16>(v5576)
  t448 = extract<15:8>(v5576)
  t449 = (0x1 & ((v6294 == 1) ? 0x1 : 0x0))
  t450 = zext<?>(v6305)
  t451 = extract<31:0>(v6326)
  t452 = (extract<31:0>(v6354) & v6306)
  t453 = extract<63:56>(v6375)
  t454 = extract<55:48>(v6375)
  t455 = extract<47:40>(v6375)
  t456 = extract<39:32>(v6375)
  t457 = extract<31:24>(v6375)
  t458 = extract<23:16>(v6375)
  t459 = extract<15:8>(v6375)
  t460 = extract<31:0>(v6444)
  t461 = extract<63:56>(v6723)
  t462 = extract<55:48>(v6723)
  t463 = extract<47:40>(v6723)
  t464 = extract<39:32>(v6723)
  t465 = extract<31:24>(v6723)
  t466 = extract<23:16>(v6723)
  t467 = extract<15:8>(v6723)
  t468 = extract<63:56>(v6425)
  t469 = extract<55:48>(v6425)
  t470 = extract<47:40>(v6425)
  t471 = extract<39:32>(v6425)
  t472 = extract<31:24>(v6356)
  t473 = extract<23:16>(v6356)
  t474 = extract<15:8>(v6356)
  t475 = extract<63:56>(v7066)
  t476 = extract<55:48>(v7066)
  t477 = extract<47:40>(v7066)
  t478 = extract<39:32>(v7066)
  t479 = extract<31:24>(v7066)
  t480 = extract<23:16>(v7066)
  t481 = extract<15:8>(v7066)
  t482 = extract<63:56>(v7110)
  t483 = extract<55:48>(v7110)
  t484 = extract<47:40>(v7110)
  t485 = extract<39:32>(v7110)
  t486 = extract<31:24>(v7110)
  t487 = extract<23:16>(v7110)
  t488 = extract<15:8>(v7110)
  t489 = extract<31:0>(v7127)
  t490 = (v7160 & 0x1fffffff)
  t491 = (v7137 & 0x1fffffff)
  t492 = extract<31:0>(v7188)
  t493 = (v7195 & 0x1fffffff)
  t494 = -(v7171)
  t495 = (v7215 & 0x1fffffff)
  t496 = -(extract<31:0>(v7258))
  t497 = (0x1fffffff & v7286)
  t498 = (v7295 - v7270)
  t499 = extract<63:56>(v7391)
  t500 = extract<55:48>(v7391)
  t501 = extract<47:40>(v7391)
  t502 = extract<39:32>(v7391)
  t503 = extract<31:24>(v7391)
  t504 = extract<23:16>(v7391)
  t505 = extract<15:8>(v7391)
  t506 = extract<63:56>(v7088)
  t507 = extract<55:48>(v7088)
  t508 = extract<47:40>(v7088)
  t509 = extract<39:32>(v7088)
  t510 = extract<31:24>(v7088)
  t511 = extract<23:16>(v7088)
  t512 = extract<15:8>(v7088)
  t513 = extract<63:56>(v7426)
  t514 = extract<55:48>(v7426)
  t515 = extract<47:40>(v7426)
  t516 = extract<39:32>(v7426)
  t517 = extract<31:24>(v7426)
  t518 = extract<23:16>(v7426)
  t519 = extract<15:8>(v7426)
  t520 = (v7218 + extract<31:0>(v7258))
  t521 = -(v7443)
  t522 = (v7452 & 0x1fffffff)
  t523 = (extract<7:0>(v7324) - ((((((~(v7252) & ~(v7256)) == 1) ? 0x1 : 0x0) & ((v7466 == 1) ? 0x1 : 0x0)) | (((~(v7383) & ~(v7387)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7324)))
  t524 = zext<?>(v7541)
  t525 = extract<63:56>(v7566)
  t526 = extract<55:48>(v7566)
  t527 = extract<47:40>(v7566)
  t528 = extract<39:32>(v7566)
  t529 = extract<31:24>(v7566)
  t530 = extract<23:16>(v7566)
  t531 = extract<15:8>(v7566)
  t532 = extract<63:56>(v7653)
  t533 = extract<55:48>(v7653)
  t534 = extract<47:40>(v7653)
  t535 = extract<39:32>(v7653)
  t536 = extract<31:24>(v7653)
  t537 = extract<23:16>(v7653)
  t538 = extract<15:8>(v7653)
  t539 = extract<63:56>(v7688)
  t540 = extract<55:48>(v7688)
  t541 = extract<47:40>(v7688)
  t542 = extract<39:32>(v7688)
  t543 = extract<31:24>(v7688)
  t544 = extract<23:16>(v7688)
  t545 = extract<15:8>(v7688)
  t546 = extract<63:56>(v7707)
  t547 = extract<55:48>(v7707)
  t548 = extract<47:40>(v7707)
  t549 = extract<39:32>(v7707)
  t550 = extract<31:24>(v7707)
  t551 = extract<23:16>(v7707)
  t552 = extract<15:8>(v7707)
  t553 = extract<63:56>(v7840)
  t554 = extract<55:48>(v7840)
  t555 = extract<47:40>(v7840)
  t556 = extract<39:32>(v7840)
  t557 = extract<31:24>(v7840)
  t558 = extract<23:16>(v7840)
  t559 = extract<15:8>(v7840)
  t560 = extract<63:56>(v7907)
  t561 = extract<55:48>(v7907)
  t562 = extract<47:40>(v7907)
  t563 = extract<39:32>(v7907)
  t564 = extract<31:24>(v7907)
  t565 = extract<23:16>(v7907)
  t566 = extract<15:8>(v7907)
  t567 = extract<63:56>(v8163)
  t568 = extract<55:48>(v8163)
  t569 = extract<47:40>(v8163)
  t570 = extract<39:32>(v8163)
  t571 = extract<31:24>(v8163)
  t572 = extract<23:16>(v8163)
  t573 = extract<15:8>(v8163)
  t574 = extract<63:56>(v8171)
  t575 = extract<55:48>(v8171)
  t576 = extract<47:40>(v8171)
  t577 = extract<39:32>(v8171)
  t578 = extract<31:24>(v8171)
  t579 = extract<23:16>(v8171)
  t580 = extract<15:8>(v8171)
  t581 = extract<63:56>(v8203)
  t582 = extract<55:48>(v8203)
  t583 = extract<47:40>(v8203)
  t584 = extract<39:32>(v8203)
  t585 = extract<31:24>(v8203)
  t586 = extract<23:16>(v8203)
  t587 = extract<15:8>(v8203)
  t588 = extract<63:56>(v8201)
  t589 = extract<55:48>(v8201)
  t590 = extract<47:40>(v8201)
  t591 = extract<39:32>(v8201)
  t592 = extract<31:24>(v8201)
  t593 = extract<23:16>(v8201)
  t594 = extract<15:8>(v8201)
  t595 = extract<7:0>(v8349)
  t596 = (0x2 * extract<7:0>(v8349))
  t597 = (0x3 * extract<7:0>(v8349))
  t598 = (0x4 * extract<7:0>(v8349))
  t599 = (0x5 * extract<7:0>(v8349))
  t600 = (0x6 * extract<7:0>(v8349))
  t601 = (0x7 * extract<7:0>(v8349))
  t602 = (0x8 * extract<7:0>(v8349))
  t603 = (0x9 * extract<7:0>(v8349))
  t604 = (0xa * extract<7:0>(v8349))
  t605 = (0xb * extract<7:0>(v8349))
  t606 = (0xc * extract<7:0>(v8349))
  t607 = (0xd * extract<7:0>(v8349))
  t608 = (0xe * extract<7:0>(v8349))
  t609 = (0xf * extract<7:0>(v8349))
  t610 = (0x10 * extract<7:0>(v8349))
  t611 = (0x11 * extract<7:0>(v8349))
  t612 = (0x12 * extract<7:0>(v8349))
  t613 = (0x13 * extract<7:0>(v8349))
  t614 = (0x14 * extract<7:0>(v8349))
  t615 = (0x15 * extract<7:0>(v8349))
  t616 = (0x16 * extract<7:0>(v8349))
  t617 = (0x17 * extract<7:0>(v8349))
  t618 = (0x18 * extract<7:0>(v8349))
  t619 = (0x19 * extract<7:0>(v8349))
  t620 = (0x1a * extract<7:0>(v8349))
  t621 = (0x1b * extract<7:0>(v8349))
  t622 = (0x1c * extract<7:0>(v8349))
  t623 = (0x1d * extract<7:0>(v8349))
  t624 = (0x1e * extract<7:0>(v8349))
  t625 = (0x1f * extract<7:0>(v8349))
  t626 = (0x20 * extract<7:0>(v8349))
  t627 = (0x21 * extract<7:0>(v8349))
  t628 = (0x22 * extract<7:0>(v8349))
  t629 = (0x23 * extract<7:0>(v8349))
  t630 = (0x24 * extract<7:0>(v8349))
  t631 = (0x25 * extract<7:0>(v8349))
  t632 = (0x26 * extract<7:0>(v8349))
  t633 = (0x27 * extract<7:0>(v8349))
  t634 = (0x28 * extract<7:0>(v8349))
  t635 = (0x29 * extract<7:0>(v8349))
  t636 = (0x2a * extract<7:0>(v8349))
  t637 = (0x2b * extract<7:0>(v8349))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400eadff: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14209e2ce: mov rbp, rsp
    rbp = v2770;

    // 0x14209e2d8: mov r13, r12
    r13 = v2673;

    // 0x14209e2db: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14209e2ea: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14209e304: mov r8, rdx
    r8 = v2826;

    // 0x14209e312: mov rdx, rcx
    rdx = v2794;

    // 0x14209e328: mov rdi, rdx
    rdi = v2845;

    // 0x14209e33c: imul rax, r8
    rax = v2885;

    // 0x14209e340: mov rdx, rax
    rdx = v2893;

    // 0x14209e37d: imul rdx, rax
    rdx = v2967;

    // 0x14209e3de: imul rsi, rax
    rsi = v3078;

    // 0x14209e3e5: mov r10, rsi
    r10 = v3090;

    // 0x14209e3ec: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14209e3fb: mov r8, rax
    r8 = v3111;

    // 0x14209e3fe: xor r8, rdi
    r8 = t1;

    // 0x14209e401: imul r8, rdi
    r8 = t2;

    // 0x14209e405: mov rsi, r8
    rsi = v3124;

    // 0x14209e408: shr rsi, 0x3c
    rsi = t3;

    // 0x14209e415: mov rdx, r8
    rdx = v3124;

    // 0x14209e41a: shr rdx, cl
    rdx = t4;

    // 0x14209e41d: mov ecx, esi
    rcx = t5;

    // 0x14209e41f: shr rdx, cl
    rdx = t6;

    // 0x14209e422: xor rdx, r8
    rdx = t7;

    // 0x14209e425: imul rdx, rdi
    rdx = t8;

    // 0x14209e433: mov r8, rax
    r8 = v3111;

    // 0x14209e436: xor r8, rdi
    r8 = t9;

    // 0x14209e439: imul r8, rdi
    r8 = t10;

    // 0x14209e43d: mov rsi, r8
    rsi = v3197;

    // 0x14209e440: shr rsi, 0x3c
    rsi = t11;

    // 0x14209e444: mov r9, r8
    r9 = v3197;

    // 0x14209e449: shr r9, cl
    r9 = t12;

    // 0x14209e44c: mov ecx, esi
    rcx = t13;

    // 0x14209e44e: shr r9, cl
    r9 = t14;

    // 0x14209e451: xor r9, r8
    r9 = t15;

    // 0x14209e454: imul r9, rdi
    r9 = t16;

    // 0x14209e458: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14209e467: xor rdx, r9
    rdx = t17;

    // 0x14209e476: xor rcx, rdx
    rcx = t18;

    // 0x14209e480: setne sil
    rsi = t19;

    // 0x14209e492: mov rdi, rax
    rdi = v3111;

    // 0x14209e499: xor rdi, rdx
    rdi = t20;

    // 0x14209e49c: imul rdi, rdx
    rdi = t21;

    // 0x14209e4a0: mov rsi, rdi
    rsi = v3332;

    // 0x14209e4a3: shr rsi, 0x3c
    rsi = t22;

    // 0x14209e4a7: mov r8, rdi
    r8 = v3332;

    // 0x14209e4af: shr r8, cl
    r8 = t23;

    // 0x14209e4b2: mov ecx, esi
    rcx = t24;

    // 0x14209e4b4: shr r8, cl
    r8 = t25;

    // 0x14209e4b7: xor r8, rdi
    r8 = t26;

    // 0x14209e4ba: imul r8, rdx
    r8 = t27;

    // 0x14209e4be: xor r8, r9
    r8 = t28;

    // 0x14209e4d5: xor rcx, r8
    rcx = t29;

    // 0x14209e4df: setne r12b
    r12 = t30;

    // 0x14209e4ed: mov rdi, rax
    rdi = v3111;

    // 0x14209e4f0: xor rdi, rdx
    rdi = t31;

    // 0x14209e4f3: imul rdi, rdx
    rdi = t32;

    // 0x14209e4f7: mov rsi, rdi
    rsi = v3439;

    // 0x14209e4fa: shr rsi, 0x3c
    rsi = t33;

    // 0x14209e4fe: mov r8, rdi
    r8 = v3439;

    // 0x14209e503: shr r8, cl
    r8 = t34;

    // 0x14209e506: mov ecx, esi
    rcx = t35;

    // 0x14209e508: shr r8, cl
    r8 = t36;

    // 0x14209e50b: xor r8, rdi
    r8 = t37;

    // 0x14209e50e: imul r8, rdx
    r8 = t38;

    // 0x14209e512: xor r8, r9
    r8 = t39;

    // 0x14209e526: sete al
    rax = t40;

    // 0x14209e530: setne dl
    rdx = t41;

    // 0x14209e537: mov rax, qword ptr [r13 + 0x158]
    rax = v2059;

    // 0x14209e54f: mov rdi, rax
    rdi = v3541;

    // 0x14209e552: xor rdi, rdx
    rdi = t42;

    // 0x14209e555: imul rdi, rdx
    rdi = t43;

    // 0x14209e559: mov rsi, rdi
    rsi = v3565;

    // 0x14209e55c: shr rsi, 0x3c
    rsi = t44;

    // 0x14209e569: mov r14, rdi
    r14 = v3565;

    // 0x14209e56e: shr r14, cl
    r14 = t45;

    // 0x14209e571: mov ecx, esi
    rcx = t46;

    // 0x14209e573: shr r14, cl
    r14 = t47;

    // 0x14209e576: xor r14, rdi
    r14 = t48;

    // 0x14209e579: imul r14, rdx
    r14 = t49;

    // 0x14209e587: mov rdi, rax
    rdi = v3541;

    // 0x14209e58a: xor rdi, rdx
    rdi = t50;

    // 0x14209e58d: imul rdi, rdx
    rdi = t51;

    // 0x14209e591: mov rsi, rdi
    rsi = v3638;

    // 0x14209e594: shr rsi, 0x3c
    rsi = t52;

    // 0x14209e598: mov r8, rdi
    r8 = v3638;

    // 0x14209e59d: shr r8, cl
    r8 = t53;

    // 0x14209e5a0: mov ecx, esi
    rcx = t54;

    // 0x14209e5a2: shr r8, cl
    r8 = t55;

    // 0x14209e5a5: xor r8, rdi
    r8 = t56;

    // 0x14209e5a8: imul r8, rdx
    r8 = t57;

    // 0x14209e5ac: xor r8, r14
    r8 = t58;

    // 0x14209e5b9: xor rdx, r8
    rdx = t59;

    // 0x14209e5c6: mov r8, rax
    r8 = v3541;

    // 0x14209e5c9: mov rdi, rax
    rdi = v3541;

    // 0x14209e5d3: xor r8, r9
    r8 = t60;

    // 0x14209e5d6: imul r8, r9
    r8 = t61;

    // 0x14209e5da: mov rsi, r8
    rsi = v3723;

    // 0x14209e5dd: shr rsi, 0x3c
    rsi = t62;

    // 0x14209e5e1: mov r10, r8
    r10 = v3723;

    // 0x14209e5eb: shr r10, cl
    r10 = t63;

    // 0x14209e5ee: mov ecx, esi
    rcx = t64;

    // 0x14209e5f0: shr r10, cl
    r10 = t65;

    // 0x14209e5f3: xor r10, r8
    r10 = t66;

    // 0x14209e5f6: imul r10, r9
    r10 = t67;

    // 0x14209e601: xor r10, r14
    r10 = t68;

    // 0x14209e60e: xor rcx, r10
    rcx = t69;

    // 0x14209e614: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2826;

    // 0x14209e61f: or rcx, rdx
    rcx = t70;

    // 0x14209e622: sete dl
    rdx = t71;

    // 0x14209e62f: xor rdi, r11
    rdi = t72;

    // 0x14209e632: imul rdi, r11
    rdi = t73;

    // 0x14209e636: mov rsi, rdi
    rsi = v3834;

    // 0x14209e639: shr rsi, 0x3c
    rsi = t74;

    // 0x14209e63d: mov r10, rdi
    r10 = v3834;

    // 0x14209e642: shr r10, cl
    r10 = t75;

    // 0x14209e645: mov ecx, esi
    rcx = t76;

    // 0x14209e647: shr r10, cl
    r10 = t77;

    // 0x14209e64a: xor r10, rdi
    r10 = t78;

    // 0x14209e64d: imul r10, r11
    r10 = t79;

    // 0x14209e651: and dl, bl
    rdx = t80;

    // 0x14209e653: xor r10, r14
    r10 = t81;

    // 0x14209e668: sete al
    rax = t82;

    // 0x14209e66b: movzx ecx, dl
    rcx = t83;

    // 0x14209e66e: and eax, ecx
    rax = t84;

    // 0x14209e677: mov r14, qword ptr [r13 + 0xf0]
    r14 = v2406;

    // 0x14209e688: mov r8, r14
    r8 = v3930;

    // 0x14209e68b: xor r8, rsi
    r8 = v3932;

    // 0x14209e692: mov rdi, r8
    rdi = v3943;

    // 0x14209e6a0: mov rdx, r8
    rdx = v3943;

    // 0x14209e6be: mov r8, r14
    r8 = v3930;

    // 0x14209e6c1: xor r8, rsi
    r8 = v4004;

    // 0x14209e6c8: mov rdi, r8
    rdi = v4015;

    // 0x14209e6cf: mov r9, r8
    r9 = v4015;

    // 0x14209e6fd: mov r8, r14
    r8 = v3930;

    // 0x14209e700: xor r8, r11
    r8 = v4075;

    // 0x14209e707: mov rdi, r8
    rdi = v4086;

    // 0x14209e70e: mov r10, r8
    r10 = v4086;

    // 0x14209e72a: mov r11, r9
    r11 = v4055;

    // 0x14209e744: mov r9, qword ptr [rbp - 0x20]
    r9 = v2927;

    // 0x14209e75c: mov rdi, r14
    rdi = v3930;

    // 0x14209e75f: xor rdi, r8
    rdi = v4185;

    // 0x14209e766: mov rax, rdi
    rax = v4196;

    // 0x14209e76d: mov r10, rdi
    r10 = v4196;

    // 0x14209e7a9: mov rax, qword ptr [rbp - 0x38]
    rax = v3297;

    // 0x14209e7ad: or rax, qword ptr [rbp - 0x40]
    rax = v4288;

    // 0x14209e7b1: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3528;

    // 0x14209e7b5: or rdx, rax
    rdx = t85;

    // 0x14209e7b8: or r12, rdx
    r12 = t86;

    // 0x14209e7cd: or rdx, rax
    rdx = v4313;

    // 0x14209e7d0: or rdx, rcx
    rdx = v4339;

    // 0x14209e7d7: or r12, qword ptr [rbp - 0xb0]
    r12 = t87;

    // 0x14209e7de: or r12, rdx
    r12 = t88;

    // 0x14209e7eb: imul rax, r12
    rax = t89;

    // 0x14209e7f9: add rcx, rax
    rcx = t90;

    // 0x14209e80a: imul rax, r12
    rax = t91;

    // 0x14209e818: add rcx, rax
    rcx = t92;

    // 0x14209e82c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2845;

    // 0x14209e857: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2893;

    // 0x14209e865: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2826;

    // 0x14209e869: imul rcx, rdx
    rcx = v4453;

    // 0x14209e898: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3090;

    // 0x14209e8bc: imul r10, rdx
    r10 = v4576;

    // 0x14209e8d4: mov rdi, r9
    rdi = v4167;

    // 0x14209e8d7: imul rcx, r9
    rcx = v4615;

    // 0x14209e8e7: mov rbx, r14
    rbx = v3930;

    // 0x14209e8f9: mov r10, r11
    r10 = v4669;

    // 0x14209e90b: add r10, rcx
    r10 = v4682;

    // 0x14209e90e: mov rdx, rbx
    rdx = v4658;

    // 0x14209e926: mov rsi, r15
    rsi = v4732;

    // 0x14209e92d: add rsi, r10
    rsi = v4697;

    // 0x14209e94a: mov r12, rsi
    r12 = v4745;

    // 0x14209e950: add r12, r12
    r12 = v4773;

    // 0x14209e953: add rsi, rax
    rsi = v4769;

    // 0x14209e956: mov r9, rsi
    r9 = v4788;

    // 0x14209e959: sub rsi, r12
    rsi = v4788;

    // 0x14209e95c: mov rax, qword ptr [rbp - 0x38]
    rax = v4386;

    // 0x14209e960: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2792;

    // 0x14209e967: imul rax, qword ptr [rcx + 0x48]
    rax = t93;

    // 0x14209e980: mov rax, qword ptr [rbp - 0x40]
    rax = v4413;

    // 0x14209e984: imul rax, qword ptr [rcx + 0x100]
    rax = t94;

    // 0x14209e990: imul r13, rdi
    r13 = v4536;

    // 0x14209e9a2: mov rax, rbx
    rax = v4658;

    // 0x14209e9a9: mov rcx, rax
    rcx = v4892;

    // 0x14209e9c5: mov rdi, r8
    rdi = v4762;

    // 0x14209e9c8: mov r13, r8
    r13 = v4762;

    // 0x14209ea0a: add rdx, rcx
    rdx = v4973;

    // 0x14209ea0d: add rdx, r15
    rdx = v4934;

    // 0x14209ea10: add rbx, r11
    rbx = v4941;

    // 0x14209ea13: add rbx, r8
    rbx = v4967;

    // 0x14209ea16: add rbx, rdx
    rbx = v4991;

    // 0x14209ea26: mov rax, r13
    rax = v4925;

    // 0x14209ea69: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4658;

    // 0x14209ea70: mov r9, rcx
    r9 = v5159;

    // 0x14209ea76: mov r14, rcx
    r14 = v5159;

    // 0x14209ea79: mov r13, rcx
    r13 = v5159;

    // 0x14209ea8a: mov r10, rsi
    r10 = v5188;

    // 0x14209ea98: add r10, rcx
    r10 = v5201;

    // 0x14209eaa2: mov r15, r11
    r15 = v5213;

    // 0x14209eaa9: add r15, r10
    r15 = v5205;

    // 0x14209eaca: mov rdi, r15
    rdi = v5226;

    // 0x14209ead0: mov rax, r15
    rax = v5226;

    // 0x14209ead3: add r15, rdx
    r15 = v5261;

    // 0x14209ead6: add rdi, rdi
    rdi = v5265;

    // 0x14209ead9: mov rdx, r15
    rdx = v5274;

    // 0x14209eadc: sub r15, rdi
    r15 = v5274;

    // 0x14209eb0a: add r8, rdi
    r8 = v5340;

    // 0x14209eb11: add rsi, r8
    rsi = v5348;

    // 0x14209eb18: mov rdi, r13
    rdi = v5172;

    // 0x14209eb26: add rdi, r11
    rdi = v5371;

    // 0x14209eb29: add rdi, rsi
    rdi = v5363;

    // 0x14209eb2c: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5243;

    // 0x14209eb30: mov r8, rsi
    r8 = v5407;

    // 0x14209eb47: mov rcx, rsi
    rcx = v5407;

    // 0x14209eb68: mov rax, qword ptr [rbp - 0xa8]
    rax = v2792;

    // 0x14209eb6f: mov rdx, qword ptr [rax]
    rdx = v2710;

    // 0x14209eb76: mov r10, qword ptr [rax + 8]
    r10 = v2048;

    // 0x14209eb7a: mov rdx, qword ptr [rax + 0x30]
    rdx = v2050;

    // 0x14209eb85: mov rdx, qword ptr [rax + 0xe8]
    rdx = v2051;

    // 0x14209eb90: mov rdx, qword ptr [rax + 0xf8]
    rdx = v2053;

    // 0x14209eb9e: mov rdx, qword ptr [rax + 0x150]
    rdx = v2403;

    // 0x14209ebac: mov rdx, qword ptr [rax + 0x170]
    rdx = v2049;

    // 0x14209ebba: mov rax, qword ptr [rbp - 0x98]
    rax = v2975;

    // 0x14209ebc1: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4482;

    // 0x14209ebd3: mov rax, qword ptr [rbp - 0x88]
    rax = v4507;

    // 0x14209ebda: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4858;

    // 0x14209ec04: mov rax, r8
    rax = v5654;

    // 0x14209ec07: mov r8, qword ptr [rbp - 0x58]
    r8 = v5139;

    // 0x14209ec15: imul rax, qword ptr [rbp - 0x68]
    rax = v5676;

    // 0x14209ec24: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2807;

    // 0x14209ec2b: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2794;

    // 0x14209ec48: imul rsi, qword ptr [rbp - 0x18]
    rsi = v5738;

    // 0x14209ec76: imul rdx, qword ptr [rbp - 0x20]
    rdx = v5801;

    // 0x14209ec88: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4637;

    // 0x14209ec9a: mov r12, r13
    r12 = v5172;

    // 0x14209ec9d: mov rdx, r13
    rdx = v5172;

    // 0x14209eca0: xor rdx, rax
    rdx = v5836;

    // 0x14209eca7: mov r8, rdx
    r8 = v5849;

    // 0x14209ecb6: mov r15, rdx
    r15 = v5849;

    // 0x14209ecd5: mov rdx, r13
    rdx = v5172;

    // 0x14209ecd8: xor rdx, rax
    rdx = v5908;

    // 0x14209ecdf: mov r8, rdx
    r8 = v5919;

    // 0x14209ece6: mov rsi, rdx
    rsi = v5919;

    // 0x14209ecf7: mov r14, rsi
    r14 = v5952;

    // 0x14209ed04: mov r11, r13
    r11 = v5172;

    // 0x14209ed07: xor r11, rsi
    r11 = v5961;

    // 0x14209ed0e: mov r8, r11
    r8 = v5972;

    // 0x14209ed15: mov rdx, r11
    rdx = v5972;

    // 0x14209ed3b: mov rsi, r13
    rsi = v5172;

    // 0x14209ed3e: xor rsi, rax
    rsi = v6027;

    // 0x14209ed45: mov r8, rsi
    r8 = v6038;

    // 0x14209ed4c: mov r11, rsi
    r11 = v6038;

    // 0x14209eda4: mov r11, r13
    r11 = v5172;

    // 0x14209eda7: xor r11, rsi
    r11 = v6151;

    // 0x14209edae: mov r8, r11
    r8 = v6162;

    // 0x14209edb5: mov r14, r11
    r14 = v6162;

    // 0x14209ede8: mov r15, rcx
    r15 = v6227;

    // 0x14209edef: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2807;

    // 0x14209edf3: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3046;

    // 0x14209ee07: sub rsi, rax
    rsi = v6273;

    // 0x14209ee0a: imul rsi, rcx
    rsi = v6275;

    // 0x14209ee0e: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3408;

    // 0x14209ee15: or rcx, qword ptr [rbp - 0xa0]
    rcx = t95;

    // 0x14209ee1c: sete cl
    rcx = t96;

    // 0x14209ee1f: and dl, cl
    rdx = t97;

    // 0x14209ee21: movzx edx, dl
    rdx = t98;

    // 0x14209ee2e: mov r11, qword ptr [rbp - 0x70]
    r11 = v3111;

    // 0x14209ee32: xor r11, r8
    r11 = t99;

    // 0x14209ee35: imul r11, r8
    r11 = t100;

    // 0x14209ee39: mov rdi, r11
    rdi = v6320;

    // 0x14209ee3c: shr rdi, 0x3c
    rdi = t101;

    // 0x14209ee40: mov r14, r11
    r14 = v6320;

    // 0x14209ee43: mov cl, byte ptr [rbp - 3]
    rcx = t102;

    // 0x14209ee46: shr r14, cl
    r14 = t103;

    // 0x14209ee49: mov ecx, edi
    rcx = t104;

    // 0x14209ee4b: shr r14, cl
    r14 = t105;

    // 0x14209ee4e: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3515;

    // 0x14209ee55: and edi, edx
    rdi = t106;

    // 0x14209ee57: xor r14, r11
    r14 = t107;

    // 0x14209ee5a: imul r14, r8
    r14 = t108;

    // 0x14209ee5e: xor r14, qword ptr [rbp - 0x130]
    r14 = t109;

    // 0x14209ee69: add rsi, rax
    rsi = v6283;

    // 0x14209ee6c: mov rcx, r14
    rcx = v6375;

    // 0x14209ee6f: sub rcx, rsi
    rcx = t110;

    // 0x14209ee7c: add rax, rcx
    rax = t111;

    // 0x14209ee7f: imul rax, rdi
    rax = t112;

    // 0x14209ee83: mov r14, rdi
    r14 = v6357;

    // 0x14209ee90: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3541;

    // 0x14209ee97: xor rcx, rdi
    rcx = t113;

    // 0x14209ee9a: imul rcx, rdi
    rcx = t114;

    // 0x14209ee9e: mov rdx, rcx
    rdx = v6438;

    // 0x14209eea1: shr rdx, 0x3c
    rdx = t115;

    // 0x14209eea5: mov r8, rcx
    r8 = v6438;

    // 0x14209eea8: mov r11, rcx
    r11 = v6438;

    // 0x14209eeab: mov cl, byte ptr [rbp - 2]
    rcx = t116;

    // 0x14209eeae: shr r8, cl
    r8 = t117;

    // 0x14209eeb1: mov ecx, edx
    rcx = t118;

    // 0x14209eeb3: shr r8, cl
    r8 = t119;

    // 0x14209eeb6: add rax, rsi
    rax = t120;

    // 0x14209eeb9: xor r8, r11
    r8 = t121;

    // 0x14209eebc: imul r8, rdi
    r8 = t122;

    // 0x14209eec0: xor r8, qword ptr [rbp - 0x118]
    r8 = t123;

    // 0x14209eed1: sub rsi, rax
    rsi = t124;

    // 0x14209eed4: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4313;

    // 0x14209eedb: imul rsi, r13
    rsi = v6502;

    // 0x14209eedf: sub r8, rax
    r8 = t125;

    // 0x14209eee2: sub r8, rsi
    r8 = t126;

    // 0x14209eeef: mov r11, r12
    r11 = v5838;

    // 0x14209eef2: xor r11, rdi
    r11 = v6532;

    // 0x14209eef9: mov rdx, r11
    rdx = v6543;

    // 0x14209ef00: mov r12, r11
    r12 = v6543;

    // 0x14209ef03: mov cl, byte ptr [rbp - 1]
    rcx = t127;

    // 0x14209ef0b: shr r12, cl
    r12 = v6560;

    // 0x14209ef18: add rcx, r8
    rcx = t128;

    // 0x14209ef30: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3912;

    // 0x14209ef37: imul rcx, r11
    rcx = t129;

    // 0x14209ef3b: lea rdx, [rsi + rcx]
    rdx = t130;

    // 0x14209ef3f: add rdx, rax
    rdx = t131;

    // 0x14209ef42: mov rdi, r12
    rdi = v6597;

    // 0x14209ef45: sub rdi, rax
    rdi = t132;

    // 0x14209ef48: sub rdi, rsi
    rdi = t133;

    // 0x14209ef4b: sub rdi, rcx
    rdi = t134;

    // 0x14209ef58: sub rax, rdx
    rax = t135;

    // 0x14209ef5b: mov r8, qword ptr [rbp - 0x60]
    r8 = v4326;

    // 0x14209ef5f: imul rax, r8
    rax = v6659;

    // 0x14209ef63: sub rdi, rax
    rdi = t136;

    // 0x14209ef70: add rcx, rdi
    rcx = t137;

    // 0x14209ef73: add rdx, qword ptr [rbp - 0x10]
    rdx = t138;

    // 0x14209ef77: add rdx, rax
    rdx = t139;

    // 0x14209ef84: add rax, rdx
    rax = t140;

    // 0x14209ef87: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4270;

    // 0x14209ef92: add rax, rcx
    rax = v6709;

    // 0x14209ef9d: add rbx, qword ptr [rbp - 0xf8]
    rbx = v4925;

    // 0x14209efa4: sub r10, rbx
    r10 = v5522;

    // 0x14209efab: add r10, rbx
    r10 = v6749;

    // 0x14209efb2: add r9, qword ptr [rbp - 0x48]
    r9 = v5243;

    // 0x14209efc4: sub r9, r10
    r9 = v6784;

    // 0x14209efcc: sub rax, r10
    rax = v6794;

    // 0x14209efcf: sub rax, r9
    rax = v6810;

    // 0x14209efd6: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2807;

    // 0x14209efe2: mov r15, qword ptr [rbp - 0xe0]
    r15 = v5593;

    // 0x14209efe9: mov rdx, r15
    rdx = v6849;

    // 0x14209efef: mov rsi, r11
    rsi = v6615;

    // 0x14209eff2: mov rcx, r11
    rcx = v6615;

    // 0x14209eff5: or rcx, r13
    rcx = t141;

    // 0x14209eff8: sub rdx, r10
    rdx = v6853;

    // 0x14209effb: sub rdx, r9
    rdx = v6871;

    // 0x14209effe: sub rdx, rax
    rdx = v6879;

    // 0x14209f005: mov rcx, rbx
    rcx = v6830;

    // 0x14209f00e: mov rbx, r15
    rbx = v6849;

    // 0x14209f011: mov r11, r15
    r11 = v6849;

    // 0x14209f017: sub rbx, r10
    rbx = v6920;

    // 0x14209f01e: sub rbx, r9
    rbx = v6927;

    // 0x14209f021: add rcx, rax
    rcx = v6826;

    // 0x14209f024: sub rbx, rax
    rbx = v6937;

    // 0x14209f027: add rcx, rdx
    rcx = v6895;

    // 0x14209f02a: sub rbx, rdx
    rbx = v6953;

    // 0x14209f02d: or rdi, r8
    rdi = v6667;

    // 0x14209f038: add rbx, rcx
    rbx = v6961;

    // 0x14209f042: mov rax, r14
    rax = v6425;

    // 0x14209f045: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5524;

    // 0x14209f04c: imul rax, rdi
    rax = t142;

    // 0x14209f05a: imul rcx, rax
    rcx = t143;

    // 0x14209f05e: add rcx, rdi
    rcx = t144;

    // 0x14209f061: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3111;

    // 0x14209f065: sub rdx, rdi
    rdx = t145;

    // 0x14209f072: imul r10, rax
    r10 = t146;

    // 0x14209f076: add r10, rdx
    r10 = t147;

    // 0x14209f079: mov rax, qword ptr [rbp - 0x30]
    rax = v4346;

    // 0x14209f07d: or rax, rsi
    rax = t148;

    // 0x14209f084: imul r10, rax
    r10 = t149;

    // 0x14209f088: add r10, rcx
    r10 = t150;

    // 0x14209f08b: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5537;

    // 0x14209f08f: imul r14, rcx
    r14 = t151;

    // 0x14209f09d: imul r12, r14
    r12 = t152;

    // 0x14209f0ab: imul rdx, r14
    rdx = t153;

    // 0x14209f0b6: mov r15, qword ptr [rbp - 0xf0]
    r15 = v5563;

    // 0x14209f0bd: or eax, r15d
    rax = t154;

    // 0x14209f0c0: lea esi, [r11 + r15]
    rsi = t155;

    // 0x14209f0c4: mov edx, esi
    rdx = t155;

    // 0x14209f0c8: add r12, rcx
    r12 = t156;

    // 0x14209f0d0: mov eax, r15d
    rax = t157;

    // 0x14209f0d3: and eax, ecx
    rax = t158;

    // 0x14209f0d5: and edx, ecx
    rdx = t159;

    // 0x14209f0d9: mov r9, r15
    r9 = v7127;

    // 0x14209f0dc: shr r9, 0x1d
    r9 = t160;

    // 0x14209f0e0: mov r8d, r9d
    r8 = t161;

    // 0x14209f0e3: and r8d, ecx
    r8 = t162;

    // 0x14209f0e6: mov r14, r11
    r14 = v6918;

    // 0x14209f0ed: lea edi, [r14 + r9]
    rdi = t163;

    // 0x14209f0f1: or r9d, r14d
    r9 = t164;

    // 0x14209f101: seta al
    rax = t165;

    // 0x14209f104: add edi, r13d
    rdi = t163;

    // 0x14209f107: mov edx, edi
    rdx = t163;

    // 0x14209f109: and edx, ecx
    rdx = t166;

    // 0x14209f10e: sub edi, eax
    rdi = t167;

    // 0x14209f110: and ecx, edi
    rcx = t168;

    // 0x14209f112: shl rdi, 0x1d
    rdi = t169;

    // 0x14209f116: or rsi, rdi
    rsi = v7303;

    // 0x14209f11d: shr r15, 0x3a
    r15 = t170;

    // 0x14209f124: or dil, r15b
    rdi = t171;

    // 0x14209f12a: seta r8b
    r8 = t172;

    // 0x14209f144: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2792;

    // 0x14209f14b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6723;

    // 0x14209f15a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4810;

    // 0x14209f162: mov rbx, rdx
    rbx = v7389;

    // 0x14209f165: seta cl
    rcx = t173;

    // 0x14209f168: add r9d, eax
    r9 = t174;

    // 0x14209f16b: neg r9d
    r9 = t175;

    // 0x14209f175: sete dl
    rdx = t176;

    // 0x14209f178: add r11b, r15b
    r11 = t171;

    // 0x14209f17b: add r11b, r13b
    r11 = t171;

    // 0x14209f17e: and al, dl
    rax = t177;

    // 0x14209f180: or al, cl
    rax = t178;

    // 0x14209f182: add al, dil
    rax = t179;

    // 0x14209f185: sub r11b, al
    r11 = t180;

    // 0x14209f192: and rax, rsi
    rax = t181;

    // 0x14209f195: sub rax, qword ptr [rbp - 0x50]
    rax = t182;

    // 0x14209f199: add rax, qword ptr [rbp - 0x70]
    rax = t183;

    // 0x14209f19d: movzx ecx, r11b
    rcx = t184;

    // 0x14209f1a1: shl rcx, 0x3a
    rcx = t185;

    // 0x14209f1a5: add rax, rcx
    rax = t186;

    // 0x14209f1a8: mov r15, qword ptr [rbp - 0x30]
    r15 = v7066;

    // 0x14209f1ac: imul rax, r15
    rax = t187;

    // 0x14209f1b0: add rax, r12
    rax = t188;

    // 0x14209f1ba: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5676;

    // 0x14209f1c1: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6255;

    // 0x14209f1c5: imul rsi, rdi
    rsi = v7585;

    // 0x14209f1e2: mov r8, qword ptr [rbp - 0xb8]
    r8 = v6425;

    // 0x14209f1e9: imul rax, r8
    rax = t189;

    // 0x14209f1ed: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4658;

    // 0x14209f1f4: mov rcx, rdx
    rcx = v7621;

    // 0x14209f1fa: add rsi, rax
    rsi = t190;

    // 0x14209f1fd: sub rcx, rax
    rcx = t191;

    // 0x14209f200: imul rcx, r15
    rcx = t192;

    // 0x14209f204: add rcx, rsi
    rcx = t193;

    // 0x14209f20e: mov rax, rdx
    rax = v7621;

    // 0x14209f211: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5550;

    // 0x14209f218: sub rax, rcx
    rax = t194;

    // 0x14209f21b: imul rax, qword ptr [rbp - 0x28]
    rax = v7676;

    // 0x14209f220: add rax, rcx
    rax = t195;

    // 0x14209f22a: mov rax, qword ptr [rbp - 0x40]
    rax = v4843;

    // 0x14209f235: mov r11, qword ptr [rbp - 0x80]
    r11 = v6107;

    // 0x14209f239: mov rax, qword ptr [rbp - 0x68]
    rax = v6375;

    // 0x14209f23d: sub rax, r11
    rax = t196;

    // 0x14209f24a: add rsi, rax
    rsi = t197;

    // 0x14209f257: mov r14, qword ptr [rbp - 0x78]
    r14 = v6227;

    // 0x14209f269: add rax, rcx
    rax = v7750;

    // 0x14209f26c: imul rax, rdi
    rax = v7752;

    // 0x14209f270: mov rdi, r8
    rdi = v7615;

    // 0x14209f273: imul rsi, r8
    rsi = t198;

    // 0x14209f287: imul rdx, r8
    rdx = t199;

    // 0x14209f28b: mov r9, qword ptr [rbp - 0x110]
    r9 = v5576;

    // 0x14209f292: imul rdi, r9
    rdi = t200;

    // 0x14209f2a0: imul r8, rdi
    r8 = t201;

    // 0x14209f2a4: add r8, r9
    r8 = t202;

    // 0x14209f2a7: mov r10, qword ptr [rbp - 0x98]
    r10 = v5610;

    // 0x14209f2ae: sub r10, r9
    r10 = t203;

    // 0x14209f2bb: imul r9, rdi
    r9 = t204;

    // 0x14209f2bf: add r9, r10
    r9 = t205;

    // 0x14209f2c2: imul r9, r15
    r9 = t206;

    // 0x14209f2c6: add r9, r8
    r9 = t207;

    // 0x14209f2d0: mov r8, qword ptr [rbp - 0x10]
    r8 = v5509;

    // 0x14209f2d4: mov rdi, r11
    rdi = v7720;

    // 0x14209f2da: add rdi, rsi
    rdi = t208;

    // 0x14209f2e7: sub rsi, rdi
    rsi = t209;

    // 0x14209f2ea: mov r9, rdi
    r9 = v7871;

    // 0x14209f2f7: add rdi, r9
    rdi = t210;

    // 0x14209f2fa: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4270;

    // 0x14209f305: add rdi, rsi
    rdi = v7893;

    // 0x14209f338: sub rcx, rdx
    rcx = t211;

    // 0x14209f345: add rdi, rcx
    rdi = t212;

    // 0x14209f348: imul rdi, qword ptr [rbp - 0xc8]
    rdi = v7971;

    // 0x14209f350: sub rcx, rdi
    rcx = t213;

    // 0x14209f35d: add r8, rcx
    r8 = t214;

    // 0x14209f360: imul r8, qword ptr [rbp - 0xb0]
    r8 = t215;

    // 0x14209f368: sub rcx, r8
    rcx = t216;

    // 0x14209f375: add r9, rcx
    r9 = t217;

    // 0x14209f378: imul r9, qword ptr [rbp - 0x60]
    r9 = v8015;

    // 0x14209f37d: sub rcx, r9
    rcx = t218;

    // 0x14209f38a: add r10, rcx
    r10 = t219;

    // 0x14209f391: add rsi, qword ptr [rbp - 0xd8]
    rsi = v2794;

    // 0x14209f39b: add rsi, rdx
    rsi = t220;

    // 0x14209f39e: add rsi, rdi
    rsi = t221;

    // 0x14209f3a1: add rsi, r8
    rsi = t222;

    // 0x14209f3a4: add rsi, r9
    rsi = t223;

    // 0x14209f3a7: add rsi, r10
    rsi = v8089;

    // 0x14209f3b4: add rax, rsi
    rax = t224;

    // 0x14209f3b7: add rax, qword ptr [rbp - 0x18]
    rax = t225;

    // 0x14209f3bb: mov r12, rbx
    r12 = v7439;

    // 0x14209f3c5: pop rbp
    rbp = v2057;

    // 0x1404727e0: mov rsp, r12
    rsp = v8123;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6999;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7088;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7426;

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
    r9 = v7566;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7653;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7688;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7707;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7840;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8157;

    // 0x14014ff7b: mov rax, rcx
    rax = v8151;

    // 0x14014ff88: mov r10, rsi
    r10 = v8285;

    // 0x14014ff8b: imul r10, r8
    r10 = t226;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8293;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t227;

    // 0x14014ff96: mov rcx, r10
    rcx = v8293;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t228;

    // 0x14014ff9d: shr rbx, cl
    rbx = t229;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8207;

    // 0x14014ffa3: xor rbx, r10
    rbx = t230;

    // 0x14014ffa6: imul rbx, r8
    rbx = t231;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t232;

    // 0x14014ffb1: or rax, r9
    rax = v8181;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t233;

    // 0x14014ffc9: neg rcx
    rcx = t234;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t235;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t236;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t237;

    // 0x14014fff8: imul rdx, rbx
    rdx = t238;

    // 0x140150003: sub r9, rdx
    r9 = t239;

    // 0x140150006: mov rdx, rax
    rdx = v8349;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t240;
    *(uint8_t*)0x7fff001fee4e = t241;
    *(uint8_t*)0x7fff001fee4d = t242;
    *(uint8_t*)0x7fff001fee4c = t243;
    *(uint8_t*)0x7fff001fee4b = t244;
    *(uint8_t*)0x7fff001fee4a = t245;
    *(uint8_t*)0x7fff001fee49 = t246;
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
    *(uint8_t*)0x7fff001fee77 = t247;
    *(uint8_t*)0x7fff001fee76 = t248;
    *(uint8_t*)0x7fff001fee75 = t249;
    *(uint8_t*)0x7fff001fee74 = t250;
    *(uint8_t*)0x7fff001fee73 = t251;
    *(uint8_t*)0x7fff001fee72 = t252;
    *(uint8_t*)0x7fff001fee71 = t253;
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
    *(uint8_t*)0x7fff001fee97 = t254;
    *(uint8_t*)0x7fff001fee96 = t255;
    *(uint8_t*)0x7fff001fee95 = t256;
    *(uint8_t*)0x7fff001fee94 = t257;
    *(uint8_t*)0x7fff001fee93 = t258;
    *(uint8_t*)0x7fff001fee92 = t259;
    *(uint8_t*)0x7fff001fee91 = t260;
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
    *(uint8_t*)0x7fff001feecf = t261;
    *(uint8_t*)0x7fff001feece = t262;
    *(uint8_t*)0x7fff001feecd = t263;
    *(uint8_t*)0x7fff001feecc = t264;
    *(uint8_t*)0x7fff001feecb = t265;
    *(uint8_t*)0x7fff001feeca = t266;
    *(uint8_t*)0x7fff001feec9 = t267;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t268;
    *(uint8_t*)0x7fff001fee26 = t269;
    *(uint8_t*)0x7fff001fee25 = t270;
    *(uint8_t*)0x7fff001fee24 = t271;
    *(uint8_t*)0x7fff001fee23 = t272;
    *(uint8_t*)0x7fff001fee22 = t273;
    *(uint8_t*)0x7fff001fee21 = t274;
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
    *(uint8_t*)0x7fff001fef2f = t275;
    *(uint8_t*)0x7fff001fef2e = t276;
    *(uint8_t*)0x7fff001fef2d = t277;
    *(uint8_t*)0x7fff001fef2c = t278;
    *(uint8_t*)0x7fff001fef2b = t279;
    *(uint8_t*)0x7fff001fef2a = t280;
    *(uint8_t*)0x7fff001fef29 = t281;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t282;
    *(uint8_t*)0x7fff001fef3e = t283;
    *(uint8_t*)0x7fff001fef3d = t284;
    *(uint8_t*)0x7fff001fef3c = t285;
    *(uint8_t*)0x7fff001fef3b = t286;
    *(uint8_t*)0x7fff001fef3a = t287;
    *(uint8_t*)0x7fff001fef39 = t288;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t289;
    *(uint8_t*)0x7fff001fef46 = t290;
    *(uint8_t*)0x7fff001fef45 = t291;
    *(uint8_t*)0x7fff001fef44 = t292;
    *(uint8_t*)0x7fff001fef43 = t293;
    *(uint8_t*)0x7fff001fef42 = t294;
    *(uint8_t*)0x7fff001fef41 = t295;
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
    *(uint8_t*)0x7fff001fef67 = t296;
    *(uint8_t*)0x7fff001fef66 = t297;
    *(uint8_t*)0x7fff001fef65 = t298;
    *(uint8_t*)0x7fff001fef64 = t299;
    *(uint8_t*)0x7fff001fef63 = t300;
    *(uint8_t*)0x7fff001fef62 = t301;
    *(uint8_t*)0x7fff001fef61 = t302;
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
    *(uint8_t*)0x7fff001fef97 = t303;
    *(uint8_t*)0x7fff001fef96 = t304;
    *(uint8_t*)0x7fff001fef95 = t305;
    *(uint8_t*)0x7fff001fef94 = t306;
    *(uint8_t*)0x7fff001fef93 = t307;
    *(uint8_t*)0x7fff001fef92 = t308;
    *(uint8_t*)0x7fff001fef91 = t309;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t310;
    *(uint8_t*)0x7fff001fef9e = t311;
    *(uint8_t*)0x7fff001fef9d = t312;
    *(uint8_t*)0x7fff001fef9c = t313;
    *(uint8_t*)0x7fff001fef9b = t314;
    *(uint8_t*)0x7fff001fef9a = t315;
    *(uint8_t*)0x7fff001fef99 = t316;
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
    *(uint8_t*)0x7fff001fefb7 = t317;
    *(uint8_t*)0x7fff001fefb6 = t318;
    *(uint8_t*)0x7fff001fefb5 = t319;
    *(uint8_t*)0x7fff001fefb4 = t320;
    *(uint8_t*)0x7fff001fefb3 = t321;
    *(uint8_t*)0x7fff001fefb2 = t322;
    *(uint8_t*)0x7fff001fefb1 = t323;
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

    // 0x14049af4b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400eae10: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400eae21: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14209e2cd: push rbp
    *(uint8_t*)0x7fff001fee37 = t296;
    *(uint8_t*)0x7fff001fee36 = t297;
    *(uint8_t*)0x7fff001fee35 = t298;
    *(uint8_t*)0x7fff001fee34 = t299;
    *(uint8_t*)0x7fff001fee33 = t300;
    *(uint8_t*)0x7fff001fee32 = t301;
    *(uint8_t*)0x7fff001fee31 = t302;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14209e2e3: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v2794;

    // 0x14209e2fe: cmp r15, rax
    *(bytes<0>*)<sym> = 0x22a26ae99a65fa96;

    // 0x14209e307: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2826;

    // 0x14209e32b: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2845;

    // 0x14209e343: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2893;

    // 0x14209e353: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x145219bb93b6f458;

    // 0x14209e359: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2927;

    // 0x14209e381: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v2975;

    // 0x14209e3a1: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x2f6b309791bc0bd3;

    // 0x14209e3a7: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3016;

    // 0x14209e3b7: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x2f6b309791bc0bd4;

    // 0x14209e3bd: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3046;

    // 0x14209e3e8: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3090;

    // 0x14209e41d: mov ecx, esi
    *(bytes<0>*)<sym> = t324;

    // 0x14209e44c: mov ecx, esi
    *(bytes<0>*)<sym> = t325;

    // 0x14209e463: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3244;

    // 0x14209e479: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t326;
    *(uint8_t*)0x7fff001fed96 = t327;
    *(uint8_t*)0x7fff001fed95 = t328;
    *(uint8_t*)0x7fff001fed94 = t329;
    *(uint8_t*)0x7fff001fed93 = t330;
    *(uint8_t*)0x7fff001fed92 = t331;
    *(uint8_t*)0x7fff001fed91 = t332;
    *(uint64_t*)0x7fff001fed90 = v3279;

    // 0x14209e484: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3297;

    // 0x14209e495: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t333;
    *(uint8_t*)0x7fff001fedc6 = t334;
    *(uint8_t*)0x7fff001fedc5 = t335;
    *(uint8_t*)0x7fff001fedc4 = t336;
    *(uint8_t*)0x7fff001fedc3 = t337;
    *(uint8_t*)0x7fff001fedc2 = t338;
    *(uint8_t*)0x7fff001fedc1 = t339;
    *(uint64_t*)0x7fff001fedc0 = v3111;

    // 0x14209e4aa: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x7c;

    // 0x14209e4b2: mov ecx, esi
    *(bytes<0>*)<sym> = t340;

    // 0x14209e4c1: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t341;
    *(uint8_t*)0x7fff001fed06 = t342;
    *(uint8_t*)0x7fff001fed05 = t343;
    *(uint8_t*)0x7fff001fed04 = t344;
    *(uint8_t*)0x7fff001fed03 = t345;
    *(uint8_t*)0x7fff001fed02 = t346;
    *(uint8_t*)0x7fff001fed01 = t347;
    *(uint64_t*)0x7fff001fed00 = v3238;

    // 0x14209e4d8: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t348;
    *(uint8_t*)0x7fff001fed0e = t349;
    *(uint8_t*)0x7fff001fed0d = t350;
    *(uint8_t*)0x7fff001fed0c = t351;
    *(uint8_t*)0x7fff001fed0b = t352;
    *(uint8_t*)0x7fff001fed0a = t353;
    *(uint8_t*)0x7fff001fed09 = t354;
    *(uint64_t*)0x7fff001fed08 = v3408;

    // 0x14209e506: mov ecx, esi
    *(bytes<0>*)<sym> = t355;

    // 0x14209e523: cmp r8, rcx
    *(bytes<0>*)<sym> = t356;

    // 0x14209e529: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3515;

    // 0x14209e533: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3528;

    // 0x14209e53e: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x14209e571: mov ecx, esi
    *(bytes<0>*)<sym> = t357;

    // 0x14209e5a0: mov ecx, esi
    *(bytes<0>*)<sym> = t358;

    // 0x14209e5cc: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t359;
    *(uint8_t*)0x7fff001fed16 = t360;
    *(uint8_t*)0x7fff001fed15 = t361;
    *(uint8_t*)0x7fff001fed14 = t362;
    *(uint8_t*)0x7fff001fed13 = t363;
    *(uint8_t*)0x7fff001fed12 = t364;
    *(uint8_t*)0x7fff001fed11 = t365;
    *(uint64_t*)0x7fff001fed10 = v3541;

    // 0x14209e5e6: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0xc2;

    // 0x14209e5ee: mov ecx, esi
    *(bytes<0>*)<sym> = t366;

    // 0x14209e5fa: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = t367;
    *(uint8_t*)0x7fff001fed1e = t368;
    *(uint8_t*)0x7fff001fed1d = t369;
    *(uint8_t*)0x7fff001fed1c = t370;
    *(uint8_t*)0x7fff001fed1b = t371;
    *(uint8_t*)0x7fff001fed1a = t372;
    *(uint8_t*)0x7fff001fed19 = t373;
    *(uint64_t*)0x7fff001fed18 = v3623;

    // 0x14209e645: mov ecx, esi
    *(bytes<0>*)<sym> = t374;

    // 0x14209e660: cmp r10, rcx
    *(bytes<0>*)<sym> = t375;

    // 0x14209e66b: movzx ecx, dl
    *(bytes<0>*)<sym> = t376;
    *(bytes<0>*)<sym> = t377;

    // 0x14209e66e: and eax, ecx
    *(bytes<0>*)<sym> = t378;

    // 0x14209e670: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t379;
    *(uint8_t*)0x7fff001fed86 = t380;
    *(uint8_t*)0x7fff001fed85 = t381;
    *(uint8_t*)0x7fff001fed84 = t382;
    *(uint8_t*)0x7fff001fed83 = t383;
    *(uint8_t*)0x7fff001fed82 = t384;
    *(uint8_t*)0x7fff001fed81 = t385;
    *(uint64_t*)0x7fff001fed80 = v3912;

    // 0x14209e715: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x20;

    // 0x14209e72d: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x9e;
    *(uint8_t*)0x7fff001fed2e = 0xe;
    *(uint8_t*)0x7fff001fed2d = 0xc;
    *(uint8_t*)0x7fff001fed2c = 0x57;
    *(uint8_t*)0x7fff001fed2b = 0xd6;
    *(uint8_t*)0x7fff001fed2a = 0xa9;
    *(uint8_t*)0x7fff001fed29 = 0x51;
    *(uint64_t*)0x7fff001fed28 = v4055;

    // 0x14209e791: cmp r10, rax
    *(bytes<0>*)<sym> = 0xae024bc8b950489d;

    // 0x14209e7a2: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4270;

    // 0x14209e7bf: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4313;

    // 0x14209e7c9: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4326;

    // 0x14209e7d3: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4346;

    // 0x14209e7fc: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t386;
    *(uint8_t*)0x7fff001fedfe = t387;
    *(uint8_t*)0x7fff001fedfd = t388;
    *(uint8_t*)0x7fff001fedfc = t389;
    *(uint8_t*)0x7fff001fedfb = t390;
    *(uint8_t*)0x7fff001fedfa = t391;
    *(uint8_t*)0x7fff001fedf9 = t392;
    *(uint64_t*)0x7fff001fedf8 = v4386;

    // 0x14209e81b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t393;
    *(uint8_t*)0x7fff001fedf6 = t394;
    *(uint8_t*)0x7fff001fedf5 = t395;
    *(uint8_t*)0x7fff001fedf4 = t396;
    *(uint8_t*)0x7fff001fedf3 = t397;
    *(uint8_t*)0x7fff001fedf2 = t398;
    *(uint8_t*)0x7fff001fedf1 = t399;
    *(uint64_t*)0x7fff001fedf0 = v4413;

    // 0x14209e85e: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v4482;

    // 0x14209e870: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4507;

    // 0x14209e891: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2807;

    // 0x14209e8de: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v4637;

    // 0x14209e907: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4682;

    // 0x14209e911: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4658;

    // 0x14209e96c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t400;
    *(uint8_t*)0x7fff001fedfe = t401;
    *(uint8_t*)0x7fff001fedfd = t402;
    *(uint8_t*)0x7fff001fedfc = t403;
    *(uint8_t*)0x7fff001fedfb = t404;
    *(uint8_t*)0x7fff001fedfa = t405;
    *(uint8_t*)0x7fff001fedf9 = t406;
    *(uint64_t*)0x7fff001fedf8 = v4810;

    // 0x14209e98c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t407;
    *(uint8_t*)0x7fff001fedf6 = t408;
    *(uint8_t*)0x7fff001fedf5 = t409;
    *(uint8_t*)0x7fff001fedf4 = t410;
    *(uint8_t*)0x7fff001fedf3 = t411;
    *(uint8_t*)0x7fff001fedf2 = t412;
    *(uint8_t*)0x7fff001fedf1 = t413;
    *(uint64_t*)0x7fff001fedf0 = v4843;

    // 0x14209e994: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v4858;

    // 0x14209e99b: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x14209e9d9: cmp qword ptr [rbp - 0x10], r10
    *(bytes<0>*)<sym> = v4682;

    // 0x14209ea19: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4925;

    // 0x14209ea20: cmp r13, r10
    *(bytes<0>*)<sym> = v4925;

    // 0x14209ea4c: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14209ea60: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0xeb;
    *(uint8_t*)0x7fff001fedde = 0x4b;
    *(uint8_t*)0x7fff001feddd = 0x40;
    *(uint8_t*)0x7fff001feddc = 0x64;
    *(uint8_t*)0x7fff001feddb = 0x2f;
    *(uint8_t*)0x7fff001fedda = 0x32;
    *(uint8_t*)0x7fff001fedd9 = 0x5f;
    *(uint64_t*)0x7fff001fedd8 = v5139;

    // 0x14209eabc: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5243;

    // 0x14209eaf5: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14209eb3a: cmp rcx, r10
    *(bytes<0>*)<sym> = v5201;

    // 0x14209eb41: cmp rsi, r10
    *(bytes<0>*)<sym> = v5407;

    // 0x14209eb65: cmp rdx, rax
    *(bytes<0>*)<sym> = v5309;

    // 0x14209eb72: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x70;
    *(uint8_t*)0x7fff001fee26 = 0xde;
    *(uint8_t*)0x7fff001fee25 = 0xe9;
    *(uint8_t*)0x7fff001fee24 = 0x28;
    *(uint8_t*)0x7fff001fee23 = 0x9d;
    *(uint8_t*)0x7fff001fee22 = 0x3b;
    *(uint8_t*)0x7fff001fee21 = 0x2;
    *(uint64_t*)0x7fff001fee20 = v5509;

    // 0x14209eb7e: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t414;
    *(uint8_t*)0x7fff001fed4e = t415;
    *(uint8_t*)0x7fff001fed4d = t416;
    *(uint8_t*)0x7fff001fed4c = t417;
    *(uint8_t*)0x7fff001fed4b = t418;
    *(uint8_t*)0x7fff001fed4a = t419;
    *(uint8_t*)0x7fff001fed49 = t420;
    *(uint64_t*)0x7fff001fed48 = v5524;

    // 0x14209eb8c: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t421;
    *(uint8_t*)0x7fff001fede6 = t422;
    *(uint8_t*)0x7fff001fede5 = t423;
    *(uint8_t*)0x7fff001fede4 = t424;
    *(uint8_t*)0x7fff001fede3 = t425;
    *(uint8_t*)0x7fff001fede2 = t426;
    *(uint8_t*)0x7fff001fede1 = t427;
    *(uint64_t*)0x7fff001fede0 = v5537;

    // 0x14209eb97: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t428;
    *(uint8_t*)0x7fff001fed36 = t429;
    *(uint8_t*)0x7fff001fed35 = t430;
    *(uint8_t*)0x7fff001fed34 = t431;
    *(uint8_t*)0x7fff001fed33 = t432;
    *(uint8_t*)0x7fff001fed32 = t433;
    *(uint8_t*)0x7fff001fed31 = t434;
    *(uint64_t*)0x7fff001fed30 = v5550;

    // 0x14209eba5: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t435;
    *(uint8_t*)0x7fff001fed46 = t436;
    *(uint8_t*)0x7fff001fed45 = t437;
    *(uint8_t*)0x7fff001fed44 = t438;
    *(uint8_t*)0x7fff001fed43 = t439;
    *(uint8_t*)0x7fff001fed42 = t440;
    *(uint8_t*)0x7fff001fed41 = t441;
    *(uint64_t*)0x7fff001fed40 = v5563;

    // 0x14209ebb3: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t442;
    *(uint8_t*)0x7fff001fed26 = t443;
    *(uint8_t*)0x7fff001fed25 = t444;
    *(uint8_t*)0x7fff001fed24 = t445;
    *(uint8_t*)0x7fff001fed23 = t446;
    *(uint8_t*)0x7fff001fed22 = t447;
    *(uint8_t*)0x7fff001fed21 = t448;
    *(uint64_t*)0x7fff001fed20 = v5576;

    // 0x14209ebcc: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5593;

    // 0x14209ebe2: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5610;

    // 0x14209ebfd: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0xb0;
    *(uint8_t*)0x7fff001feda6 = 0xc9;
    *(uint8_t*)0x7fff001feda5 = 0x11;
    *(uint8_t*)0x7fff001feda4 = 0x65;
    *(uint8_t*)0x7fff001feda3 = 0x81;
    *(uint8_t*)0x7fff001feda2 = 0xc6;
    *(uint8_t*)0x7fff001feda1 = 0xf1;
    *(uint64_t*)0x7fff001feda0 = v5654;

    // 0x14209ec0e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xc5;
    *(uint8_t*)0x7fff001fedae = 0x7d;
    *(uint8_t*)0x7fff001fedad = 0xd1;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x52;
    *(uint8_t*)0x7fff001fedaa = 0x94;
    *(uint8_t*)0x7fff001feda9 = 0x91;
    *(uint64_t*)0x7fff001feda8 = v5676;

    // 0x14209ec8c: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5813;

    // 0x14209ed81: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x98;
    *(uint8_t*)0x7fff001fedb6 = 0x8c;
    *(uint8_t*)0x7fff001fedb5 = 0xfd;
    *(uint8_t*)0x7fff001fedb4 = 0x86;
    *(uint8_t*)0x7fff001fedb3 = 0x51;
    *(uint8_t*)0x7fff001fedb2 = 0xbc;
    *(uint8_t*)0x7fff001fedb1 = 0xaf;
    *(uint64_t*)0x7fff001fedb0 = v6107;

    // 0x14209edd7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8b9e58f0757a09f7;

    // 0x14209edeb: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6227;

    // 0x14209edf9: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6255;

    // 0x14209ee21: movzx edx, dl
    *(bytes<0>*)<sym> = t449;
    *(bytes<0>*)<sym> = t450;

    // 0x14209ee49: mov ecx, edi
    *(bytes<0>*)<sym> = t451;

    // 0x14209ee55: and edi, edx
    *(bytes<0>*)<sym> = t452;

    // 0x14209ee65: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t453;
    *(uint8_t*)0x7fff001fedce = t454;
    *(uint8_t*)0x7fff001fedcd = t455;
    *(uint8_t*)0x7fff001fedcc = t456;
    *(uint8_t*)0x7fff001fedcb = t457;
    *(uint8_t*)0x7fff001fedca = t458;
    *(uint8_t*)0x7fff001fedc9 = t459;
    *(uint64_t*)0x7fff001fedc8 = v6375;

    // 0x14209eeb1: mov ecx, edx
    *(bytes<0>*)<sym> = t460;

    // 0x14209ef29: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x5a;
    *(uint8_t*)0x7fff001fed96 = 0xf0;
    *(uint8_t*)0x7fff001fed95 = 0xf;
    *(uint8_t*)0x7fff001fed94 = 0xa6;
    *(uint8_t*)0x7fff001fed93 = 0xd6;
    *(uint8_t*)0x7fff001fed92 = 0x30;
    *(uint8_t*)0x7fff001fed91 = 0x7e;
    *(uint64_t*)0x7fff001fed90 = v6597;

    // 0x14209ef95: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t461;
    *(uint8_t*)0x7fff001fee1e = t462;
    *(uint8_t*)0x7fff001fee1d = t463;
    *(uint8_t*)0x7fff001fee1c = t464;
    *(uint8_t*)0x7fff001fee1b = t465;
    *(uint8_t*)0x7fff001fee1a = t466;
    *(uint8_t*)0x7fff001fee19 = t467;
    *(uint64_t*)0x7fff001fee18 = v6723;

    // 0x14209f030: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6977;

    // 0x14209f03b: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t468;
    *(uint8_t*)0x7fff001fed7e = t469;
    *(uint8_t*)0x7fff001fed7d = t470;
    *(uint8_t*)0x7fff001fed7c = t471;
    *(uint8_t*)0x7fff001fed7b = t472;
    *(uint8_t*)0x7fff001fed7a = t473;
    *(uint8_t*)0x7fff001fed79 = t474;
    *(uint64_t*)0x7fff001fed78 = v6425;

    // 0x14209f080: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t475;
    *(uint8_t*)0x7fff001fee06 = t476;
    *(uint8_t*)0x7fff001fee05 = t477;
    *(uint8_t*)0x7fff001fee04 = t478;
    *(uint8_t*)0x7fff001fee03 = t479;
    *(uint8_t*)0x7fff001fee02 = t480;
    *(uint8_t*)0x7fff001fee01 = t481;
    *(uint64_t*)0x7fff001fee00 = v7066;

    // 0x14209f0af: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t482;
    *(uint8_t*)0x7fff001fedc6 = t483;
    *(uint8_t*)0x7fff001fedc5 = t484;
    *(uint8_t*)0x7fff001fedc4 = t485;
    *(uint8_t*)0x7fff001fedc3 = t486;
    *(uint8_t*)0x7fff001fedc2 = t487;
    *(uint8_t*)0x7fff001fedc1 = t488;
    *(uint64_t*)0x7fff001fedc0 = v7110;

    // 0x14209f0bd: or eax, r15d
    *(bytes<0>*)<sym> = t489;

    // 0x14209f0c0: lea esi, [r11 + r15]
    *(bytes<0>*)<sym> = t489;

    // 0x14209f0d0: mov eax, r15d
    *(bytes<0>*)<sym> = t489;

    // 0x14209f0d3: and eax, ecx
    *(bytes<0>*)<sym> = t490;

    // 0x14209f0d5: and edx, ecx
    *(bytes<0>*)<sym> = t491;

    // 0x14209f0e0: mov r8d, r9d
    *(bytes<0>*)<sym> = t492;

    // 0x14209f0e3: and r8d, ecx
    *(bytes<0>*)<sym> = t493;

    // 0x14209f0ed: lea edi, [r14 + r9]
    *(bytes<0>*)<sym> = t492;

    // 0x14209f0f1: or r9d, r14d
    *(bytes<0>*)<sym> = t492;

    // 0x14209f0f7: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14209f0ff: cmp esi, edx
    *(bytes<0>*)<sym> = t494;

    // 0x14209f109: and edx, ecx
    *(bytes<0>*)<sym> = t495;

    // 0x14209f10e: sub edi, eax
    *(bytes<0>*)<sym> = t496;

    // 0x14209f110: and ecx, edi
    *(bytes<0>*)<sym> = t497;

    // 0x14209f127: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14209f131: test r14d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14209f142: cmp ecx, edx
    *(bytes<0>*)<sym> = t498;

    // 0x14209f14f: mov qword ptr [rdx], rcx
    *(uint8_t*)0x7fff001fee47 = t499;
    *(uint8_t*)0x7fff001fee46 = t500;
    *(uint8_t*)0x7fff001fee45 = t501;
    *(uint8_t*)0x7fff001fee44 = t502;
    *(uint8_t*)0x7fff001fee43 = t503;
    *(uint8_t*)0x7fff001fee42 = t504;
    *(uint8_t*)0x7fff001fee41 = t505;
    *(uint64_t*)0x7fff001fee40 = v7391;

    // 0x14209f152: mov qword ptr [rdx + 8], rbx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6999;

    // 0x14209f156: mov qword ptr [rdx + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t506;
    *(uint8_t*)0x7fff001fee76 = t507;
    *(uint8_t*)0x7fff001fee75 = t508;
    *(uint8_t*)0x7fff001fee74 = t509;
    *(uint8_t*)0x7fff001fee73 = t510;
    *(uint8_t*)0x7fff001fee72 = t511;
    *(uint8_t*)0x7fff001fee71 = t512;
    *(uint64_t*)0x7fff001fee70 = v7088;

    // 0x14209f15e: mov qword ptr [rdx + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t513;
    *(uint8_t*)0x7fff001fee8e = t514;
    *(uint8_t*)0x7fff001fee8d = t515;
    *(uint8_t*)0x7fff001fee8c = t516;
    *(uint8_t*)0x7fff001fee8b = t517;
    *(uint8_t*)0x7fff001fee8a = t518;
    *(uint8_t*)0x7fff001fee89 = t519;
    *(uint64_t*)0x7fff001fee88 = v7426;

    // 0x14209f168: add r9d, eax
    *(bytes<0>*)<sym> = t520;

    // 0x14209f16b: neg r9d
    *(bytes<0>*)<sym> = t521;

    // 0x14209f16e: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = t522;

    // 0x14209f19d: movzx ecx, r11b
    *(bytes<0>*)<sym> = t523;
    *(bytes<0>*)<sym> = t524;

    // 0x14209f1b3: mov qword ptr [rbx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t525;
    *(uint8_t*)0x7fff001fef2e = t526;
    *(uint8_t*)0x7fff001fef2d = t527;
    *(uint8_t*)0x7fff001fef2c = t528;
    *(uint8_t*)0x7fff001fef2b = t529;
    *(uint8_t*)0x7fff001fef2a = t530;
    *(uint8_t*)0x7fff001fef29 = t531;
    *(uint64_t*)0x7fff001fef28 = v7566;

    // 0x14209f207: mov qword ptr [rbx + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t532;
    *(uint8_t*)0x7fff001fef36 = t533;
    *(uint8_t*)0x7fff001fef35 = t534;
    *(uint8_t*)0x7fff001fef34 = t535;
    *(uint8_t*)0x7fff001fef33 = t536;
    *(uint8_t*)0x7fff001fef32 = t537;
    *(uint8_t*)0x7fff001fef31 = t538;
    *(uint64_t*)0x7fff001fef30 = v7653;

    // 0x14209f223: mov qword ptr [rbx + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t539;
    *(uint8_t*)0x7fff001fef3e = t540;
    *(uint8_t*)0x7fff001fef3d = t541;
    *(uint8_t*)0x7fff001fef3c = t542;
    *(uint8_t*)0x7fff001fef3b = t543;
    *(uint8_t*)0x7fff001fef3a = t544;
    *(uint8_t*)0x7fff001fef39 = t545;
    *(uint64_t*)0x7fff001fef38 = v7688;

    // 0x14209f22e: mov qword ptr [rbx + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t546;
    *(uint8_t*)0x7fff001fef46 = t547;
    *(uint8_t*)0x7fff001fef45 = t548;
    *(uint8_t*)0x7fff001fef44 = t549;
    *(uint8_t*)0x7fff001fef43 = t550;
    *(uint8_t*)0x7fff001fef42 = t551;
    *(uint8_t*)0x7fff001fef41 = t552;
    *(uint64_t*)0x7fff001fef40 = v7707;

    // 0x14209f2c9: mov qword ptr [rbx + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t553;
    *(uint8_t*)0x7fff001fefb6 = t554;
    *(uint8_t*)0x7fff001fefb5 = t555;
    *(uint8_t*)0x7fff001fefb4 = t556;
    *(uint8_t*)0x7fff001fefb3 = t557;
    *(uint8_t*)0x7fff001fefb2 = t558;
    *(uint8_t*)0x7fff001fefb1 = t559;
    *(uint64_t*)0x7fff001fefb0 = v7840;

    // 0x14209f308: mov qword ptr [rbx + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t560;
    *(uint8_t*)0x7fff001fefde = t561;
    *(uint8_t*)0x7fff001fefdd = t562;
    *(uint8_t*)0x7fff001fefdc = t563;
    *(uint8_t*)0x7fff001fefdb = t564;
    *(uint8_t*)0x7fff001fefda = t565;
    *(uint8_t*)0x7fff001fefd9 = t566;
    *(uint64_t*)0x7fff001fefd8 = v7907;

    // 0x14209f323: mov qword ptr [rbx + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v7936;

    // 0x1404727e3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x27;
    *(uint64_t*)0x7fff001fee38 = 0x1404727e8;

    // 0x1404727f0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x27;
    *(uint64_t*)0x7fff001feff8 = 0x1404727f4;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t567;
    *(uint8_t*)0x7fff001feff6 = t568;
    *(uint8_t*)0x7fff001feff5 = t569;
    *(uint8_t*)0x7fff001feff4 = t570;
    *(uint8_t*)0x7fff001feff3 = t571;
    *(uint8_t*)0x7fff001feff2 = t572;
    *(uint8_t*)0x7fff001feff1 = t573;
    *(uint64_t*)0x7fff001feff0 = v8163;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t574;
    *(uint8_t*)0x7fff001fefee = t575;
    *(uint8_t*)0x7fff001fefed = t576;
    *(uint8_t*)0x7fff001fefec = t577;
    *(uint8_t*)0x7fff001fefeb = t578;
    *(uint8_t*)0x7fff001fefea = t579;
    *(uint8_t*)0x7fff001fefe9 = t580;
    *(uint64_t*)0x7fff001fefe8 = v8171;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t581;
    *(uint8_t*)0x7fff001fefe6 = t582;
    *(uint8_t*)0x7fff001fefe5 = t583;
    *(uint8_t*)0x7fff001fefe4 = t584;
    *(uint8_t*)0x7fff001fefe3 = t585;
    *(uint8_t*)0x7fff001fefe2 = t586;
    *(uint8_t*)0x7fff001fefe1 = t587;
    *(uint64_t*)0x7fff001fefe0 = v8203;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t588;
    *(uint8_t*)0x7fff001fefde = t589;
    *(uint8_t*)0x7fff001fefdd = t590;
    *(uint8_t*)0x7fff001fefdc = t591;
    *(uint8_t*)0x7fff001fefdb = t592;
    *(uint8_t*)0x7fff001fefda = t593;
    *(uint8_t*)0x7fff001fefd9 = t594;
    *(uint64_t*)0x7fff001fefd8 = v8201;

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
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;
```
