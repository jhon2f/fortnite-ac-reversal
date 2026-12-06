# Devirtualized pseudocode — chain driver_1403f30b6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f30b6` |
| seed | `0x8bc0835c63a6ca17` |
| insns_emulated | `1317` |
| expected_insns | `1172` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1167 |
| raw mem_writes | 1611 |
| stmts after lifting | 2778 |
| constant-only writes before fold | 1566 |
| constant-only writes after fold  | 1566 |
| byte-stores coalesced | 161 |
| stmts killed by DCE | 941 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x284e605932263a14
   r13 = 0x0
   rsp = 0x7fff001fee00
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v3032 ^ v3030)
    t2 = (v3036 * v3030)
    t3 = (v3047 >> 0x3c)
    t4 = (v3056 >> 0x20)
    t5 = (v3058 >> (zext<64>(extract<7:0>(v3049)) & 0x3f))
    t6 = (v3065 ^ v3043)
    t7 = (v3072 * v3030)
    t8 = (v3085 ^ v3083)
    t9 = (v3089 * v3083)
   t10 = (v3100 >> 0x3c)
   t11 = (v3109 >> 0x20)
   t12 = (v3111 >> (zext<64>(extract<7:0>(v3102)) & 0x3f))
   t13 = (v3118 ^ v3096)
   t14 = (v3125 * v3083)
   t15 = (v3079 ^ v3132)
   t16 = (v3143 ^ v3136)
   t17 = (v3165 ^ v3163)
   t18 = (v3180 * v3163)
   t19 = (v3191 >> 0x3c)
   t20 = (v3200 >> 0x20)
   t21 = (v3202 >> (zext<64>(extract<7:0>(v3193)) & 0x3f))
   t22 = (v3209 ^ v3187)
   t23 = (v3216 * v3163)
   t24 = (v3223 ^ v3132)
   t25 = (v3249 ^ v3247)
   t26 = (v3251 * v3247)
   t27 = (v3262 >> 0x3c)
   t28 = (v3271 >> 0x20)
   t29 = (v3273 >> (zext<64>(extract<7:0>(v3264)) & 0x3f))
   t30 = (v3287 ^ v3240)
   t31 = (v3280 ^ v3258)
   t32 = (v3307 * v3247)
   t33 = (v3314 ^ v3227)
   t34 = (v3338 * v3325)
   t35 = (v3346 ^ v3344)
   t36 = (v3350 * v3344)
   t37 = (v3361 >> 0x3c)
   t38 = (v3370 >> 0x20)
   t39 = (v3372 >> (zext<64>(extract<7:0>(v3363)) & 0x3f))
   t40 = (v3386 ^ v3318)
   t41 = (v3379 ^ v3357)
   t42 = (v3406 * v3344)
   t43 = (v3419 ^ v3417)
   t44 = (v3421 * v3417)
   t45 = (v3432 >> 0x3c)
   t46 = (v3441 >> 0x20)
   t47 = (v3443 >> (zext<64>(extract<7:0>(v3434)) & 0x3f))
   t48 = (v3450 ^ v3428)
   t49 = (v3457 * v3417)
   t50 = (v3413 ^ v3464)
   t51 = (v3477 ^ v3468)
   t52 = (v3501 ^ v3499)
   t53 = (v3514 * v3499)
   t54 = (v3525 >> 0x3c)
   t55 = (v3534 >> 0x20)
   t56 = (v3536 >> (zext<64>(extract<7:0>(v3527)) & 0x3f))
   t57 = (v3543 ^ v3521)
   t58 = (v3550 * v3499)
   t59 = (v3557 ^ v3475)
   t60 = (v3581 ^ v3561)
   t61 = (v3649 | v3583)
   t62 = concat(extract<63:8>(v3583), ((v3656 == 1) ? 0x1 : 0x0))
   t63 = (v3662 ^ v3660)
   t64 = (v3664 * v3660)
   t65 = (v3675 >> 0x3c)
   t66 = (v3684 >> 0x20)
   t67 = (v3686 >> (zext<64>(extract<7:0>(v3677)) & 0x3f))
   t68 = (v3693 ^ v3671)
   t69 = (v3700 * v3660)
   t70 = concat(extract<63:8>(v3583), 0x0)
   t71 = (v3707 ^ v3568)
   t72 = (v3725 ^ v3718)
   t73 = concat(0x0, ((v3732 == 1) ? 0x1 : 0x0))
   t74 = (v3775 ^ v3773)
   t75 = (v3779 * v3773)
   t76 = (v3790 >> 0x3c)
   t77 = (v3799 >> 0x20)
   t78 = (v3801 >> (zext<64>(extract<7:0>(v3792)) & 0x3f))
   t79 = (v3817 ^ v3815)
   t80 = (v3819 * v3815)
   t81 = (v3830 >> 0x3c)
   t82 = (v3839 >> 0x20)
   t83 = (v3841 >> (zext<64>(extract<7:0>(v3832)) & 0x3f))
   t84 = (v3808 ^ v3786)
   t85 = (v3855 * v3773)
   t86 = (v3848 ^ v3826)
   t87 = (v3866 * v3815)
   t88 = (v3862 ^ v3873)
   t89 = (v3884 ^ v3877)
   t90 = (v3908 ^ v3893)
   t91 = (v3910 * v3893)
   t92 = (v3921 >> 0x3c)
   t93 = (v3930 >> 0x20)
   t94 = (v3932 >> (zext<64>(extract<7:0>(v3923)) & 0x3f))
   t95 = (v3939 ^ v3917)
   t96 = (v3946 * v3893)
   t97 = (v3953 ^ v3873)
   t98 = (v3975 ^ v3957)
   t99 = (v3977 | v3886)
  t100 = concat(extract<63:8>(v3886), ((v4000 == 1) ? 0x1 : 0x0))
  t101 = (v4006 ^ v4004)
  t102 = (v4008 * v4004)
  t103 = (v4019 >> 0x3c)
  t104 = (v4028 >> 0x20)
  t105 = (v4030 >> (zext<64>(extract<7:0>(v4021)) & 0x3f))
  t106 = (v4037 ^ v4015)
  t107 = (v4044 * v4004)
  t108 = concat(extract<63:8>(v3886), 0x0)
  t109 = (v4051 ^ v3873)
  t110 = concat(0x0, ((v4077 == 1) ? 0x1 : 0x0))
  t111 = concat(extract<63:8>(v4062), 0x1)
  t112 = (v3388 | v3289)
  t113 = (v4147 | v3145)
  t114 = concat(0x4666c9, ((v4159 == 0) ? 0x1 : 0x0))
  t115 = concat(0x4666c9, (((v4159 == 0) ? 0x1 : 0x0) | 0x1))
  t116 = concat(0x4666c9, ((((v4159 == 0) ? 0x1 : 0x0) | 0x1) & 0xb1))
  t117 = zext<?>(v4191)
  t118 = (v4215 * v4208)
  t119 = (v4234 + v4217)
  t120 = (v4244 * v4221)
  t121 = (v4250 + v4246)
  t122 = (v4236 * 0x600000000400)
  t123 = (v5668 * v5670)
  t124 = (v5660 + v5672)
  t125 = (v5684 * v5670)
  t126 = (v6087 ^ v6083)
  t127 = (v6089 * v6083)
  t128 = (v6100 >> 0x3c)
  t129 = (v6109 >> 0x20)
  t130 = (v6111 >> (zext<64>(extract<7:0>(v6102)) & 0x3f))
  t131 = (v6118 ^ v6096)
  t132 = (v6134 ^ v6132)
  t133 = (v6136 * v6132)
  t134 = (v6147 >> 0x3c)
  t135 = (v6156 >> 0x20)
  t136 = (v6158 >> (zext<64>(extract<7:0>(v6149)) & 0x3f))
  t137 = (v6125 * v6083)
  t138 = (v6165 ^ v6143)
  t139 = (v6176 * v6132)
  t140 = (v6183 ^ v6172)
  t141 = (v6196 ^ v6194)
  t142 = (v6198 * v6194)
  t143 = (v6209 >> 0x3c)
  t144 = (v6218 >> 0x20)
  t145 = (v6220 >> (zext<64>(extract<7:0>(v6211)) & 0x3f))
  t146 = (v6234 + v6187)
  t147 = (v6227 ^ v6205)
  t148 = (v6244 * v6194)
  t149 = (v6251 ^ v6172)
  t150 = (v6262 ^ v6255)
  t151 = (v6273 ^ v6271)
  t152 = (v6275 * v6271)
  t153 = (v6286 >> 0x3c)
  t154 = (v6295 >> 0x20)
  t155 = (v6297 >> (zext<64>(extract<7:0>(v6288)) & 0x3f))
  t156 = (v6304 ^ v6282)
  t157 = (v6311 * v6271)
  t158 = (v6318 ^ v6172)
  t159 = (v6329 ^ v6322)
  t160 = (v6331 | v6264)
  t161 = concat(0x0, ((v6350 == 1) ? 0x1 : 0x0))
  t162 = (v6360 ^ v6358)
  t163 = (v6362 * v6358)
  t164 = (v6373 >> 0x3c)
  t165 = (v6382 >> 0x20)
  t166 = (v6384 >> (zext<64>(extract<7:0>(v6375)) & 0x3f))
  t167 = (v6391 ^ v6369)
  t168 = (v6411 * v6358)
  t169 = (v6418 ^ v6172)
  t170 = concat(0x0, ((v6437 == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v6443)
  t172 = (v6462 | v3145)
  t173 = (v6236 * v6444)
  t174 = (v6486 - v6471)
  t175 = (v6464 | v3388)
  t176 = concat(0x0, ((v6507 == 1) ? 0x1 : 0x0))
  t177 = (v6524 ^ v6522)
  t178 = (v6526 * v6522)
  t179 = (v6537 >> 0x3c)
  t180 = (v6546 >> 0x20)
  t181 = (v6548 >> (zext<64>(extract<7:0>(v6539)) & 0x3f))
  t182 = (v6555 ^ v6533)
  t183 = (v6562 * v6522)
  t184 = (v6569 ^ v3132)
  t185 = (v6599 - v6591)
  t186 = (v6609 + v6601)
  t187 = (v6621 ^ v6619)
  t188 = (v6623 * v6619)
  t189 = (v6634 >> 0x3c)
  t190 = (v6643 >> 0x20)
  t191 = (v6645 >> (zext<64>(extract<7:0>(v6636)) & 0x3f))
  t192 = (v6652 ^ v6630)
  t193 = (v6671 * v6619)
  t194 = (v6678 ^ v3475)
  t195 = (v6700 - v6663)
  t196 = (v6714 - v6663)
  t197 = (v6734 ^ v6732)
  t198 = (v6736 * v6732)
  t199 = (v6747 >> 0x3c)
  t200 = (v6756 >> 0x20)
  t201 = (v6758 >> (zext<64>(extract<7:0>(v6749)) & 0x3f))
  t202 = (v6772 + v6724)
  t203 = (v6765 ^ v6743)
  t204 = (v6782 * v6732)
  t205 = (v6789 ^ v3873)
  t206 = (v6793 - v6663)
  t207 = (v6840 - v6808)
  t208 = (v6864 + v6856)
  t209 = (v6808 + v4294)
  t210 = (v6890 + v6882)
  t211 = (v6982 * v4208)
  t212 = (v6988 + v6984)
  t213 = (v6990 * v7004)
  t214 = (v7029 * v7031)
  t215 = (v7037 * v7031)
  t216 = (v7209 - v7216)
  t217 = (v7226 + v7218)
  t218 = (v7270 * v7272)
  t219 = (v7272 - v7262)
  t220 = (v7274 - v7262)
  t221 = (v7352 - v7216)
  t222 = (v7372 - v7216)
  t223 = (v7394 + v7384)
  t224 = (v7216 * v7366)
  t225 = (v7506 * v4208)
  t226 = (v7793 | v3479)
  t227 = (v7795 | v3583)
  t228 = concat(0x0, ((v7818 == 0) ? 0x1 : 0x0))
  t229 = concat(0x0, (((v7818 == 0) ? 0x1 : 0x0) | 0x1))
  t230 = concat(0x0, ((((v7818 == 0) ? 0x1 : 0x0) | 0x1) & 0xb1))
  t231 = zext<?>(v7950)
  t232 = (v7960 * v7962)
  t233 = (v7964 * v7953)
  t234 = (v7968 + v3348)
  t235 = (v7991 * v6444)
  t236 = (v7997 + v7993)
  t237 = (v8162 + v8170)
  t238 = (v7606 - v8191)
  t239 = (v8191 * v8203)
  t240 = (v8348 - v7962)
  t241 = (v8363 + v8355)
  t242 = (v8447 - v8377)
  t243 = (v8466 * v8468)
  t244 = (v8468 - v8377)
  t245 = (v8470 - v8377)
  t246 = (v8589 - v8587)
  t247 = (v8599 + v8591)
  t248 = (v8621 - v8613)
  t249 = (v8613 + v4294)
  t250 = (v8639 + v8631)
  t251 = (v8674 * v6444)
  t252 = (v8690 + v8682)
  t253 = (v8712 + v8704)
  t254 = (v8170 + v8726)
  t255 = (v8754 + v8746)
  t256 = (v8676 + v4346)
  t257 = (v8824 + v8816)
  t258 = (v8826 + v6906)
  t259 = extract<63:56>(v2048)
  t260 = extract<55:48>(v2048)
  t261 = extract<47:40>(v2048)
  t262 = extract<39:32>(v2048)
  t263 = extract<31:24>(v2048)
  t264 = extract<23:16>(v2048)
  t265 = extract<15:8>(v2048)
  t266 = extract<63:56>(v2050)
  t267 = extract<55:48>(v2050)
  t268 = extract<47:40>(v2050)
  t269 = extract<39:32>(v2050)
  t270 = extract<31:24>(v2050)
  t271 = extract<23:16>(v2050)
  t272 = extract<15:8>(v2050)
  t273 = extract<63:56>(v2054)
  t274 = extract<55:48>(v2054)
  t275 = extract<47:40>(v2054)
  t276 = extract<39:32>(v2054)
  t277 = extract<31:24>(v2054)
  t278 = extract<23:16>(v2054)
  t279 = extract<15:8>(v2054)
  t280 = extract<63:56>(v2058)
  t281 = extract<55:48>(v2058)
  t282 = extract<47:40>(v2058)
  t283 = extract<39:32>(v2058)
  t284 = extract<31:24>(v2058)
  t285 = extract<23:16>(v2058)
  t286 = extract<15:8>(v2058)
  t287 = extract<63:56>(v2056)
  t288 = extract<55:48>(v2056)
  t289 = extract<47:40>(v2056)
  t290 = extract<39:32>(v2056)
  t291 = extract<31:24>(v2056)
  t292 = extract<23:16>(v2056)
  t293 = extract<15:8>(v2056)
  t294 = extract<63:56>(v2051)
  t295 = extract<55:48>(v2051)
  t296 = extract<47:40>(v2051)
  t297 = extract<39:32>(v2051)
  t298 = extract<31:24>(v2051)
  t299 = extract<23:16>(v2051)
  t300 = extract<15:8>(v2051)
  t301 = extract<63:56>(v2053)
  t302 = extract<55:48>(v2053)
  t303 = extract<47:40>(v2053)
  t304 = extract<39:32>(v2053)
  t305 = extract<31:24>(v2053)
  t306 = extract<23:16>(v2053)
  t307 = extract<15:8>(v2053)
  t308 = extract<63:56>(v2055)
  t309 = extract<55:48>(v2055)
  t310 = extract<47:40>(v2055)
  t311 = extract<39:32>(v2055)
  t312 = extract<31:24>(v2055)
  t313 = extract<23:16>(v2055)
  t314 = extract<15:8>(v2055)
  t315 = extract<63:56>(v2057)
  t316 = extract<55:48>(v2057)
  t317 = extract<47:40>(v2057)
  t318 = extract<39:32>(v2057)
  t319 = extract<31:24>(v2057)
  t320 = extract<23:16>(v2057)
  t321 = extract<15:8>(v2057)
  t322 = extract<63:56>(v2403)
  t323 = extract<55:48>(v2403)
  t324 = extract<47:40>(v2403)
  t325 = extract<39:32>(v2403)
  t326 = extract<31:24>(v2403)
  t327 = extract<23:16>(v2403)
  t328 = extract<15:8>(v2403)
  t329 = extract<63:56>(v2059)
  t330 = extract<55:48>(v2059)
  t331 = extract<47:40>(v2059)
  t332 = extract<39:32>(v2059)
  t333 = extract<31:24>(v2059)
  t334 = extract<23:16>(v2059)
  t335 = extract<15:8>(v2059)
  t336 = extract<63:56>(v2049)
  t337 = extract<55:48>(v2049)
  t338 = extract<47:40>(v2049)
  t339 = extract<39:32>(v2049)
  t340 = extract<31:24>(v2049)
  t341 = extract<23:16>(v2049)
  t342 = extract<15:8>(v2049)
  t343 = extract<63:56>(v3145)
  t344 = extract<55:48>(v3145)
  t345 = extract<47:40>(v3145)
  t346 = extract<39:32>(v3145)
  t347 = extract<31:24>(v3145)
  t348 = extract<23:16>(v3145)
  t349 = extract<15:8>(v3145)
  t350 = extract<63:56>(v3087)
  t351 = extract<55:48>(v3087)
  t352 = extract<47:40>(v3087)
  t353 = extract<39:32>(v3087)
  t354 = extract<31:24>(v3087)
  t355 = extract<23:16>(v3087)
  t356 = extract<15:8>(v3087)
  t357 = extract<63:56>(v3132)
  t358 = extract<55:48>(v3132)
  t359 = extract<47:40>(v3132)
  t360 = extract<39:32>(v3132)
  t361 = extract<31:24>(v3132)
  t362 = extract<23:16>(v3132)
  t363 = extract<15:8>(v3132)
  t364 = extract<63:56>(v3289)
  t365 = extract<55:48>(v3289)
  t366 = extract<47:40>(v3289)
  t367 = extract<39:32>(v3289)
  t368 = extract<31:24>(v3289)
  t369 = extract<23:16>(v3289)
  t370 = extract<15:8>(v3289)
  t371 = extract<63:56>(v3325)
  t372 = extract<55:48>(v3325)
  t373 = extract<47:40>(v3325)
  t374 = extract<39:32>(v3325)
  t375 = extract<31:24>(v3325)
  t376 = extract<23:16>(v3325)
  t377 = extract<15:8>(v3325)
  t378 = extract<63:56>(v3388)
  t379 = extract<55:48>(v3388)
  t380 = extract<47:40>(v3388)
  t381 = extract<39:32>(v3388)
  t382 = extract<31:24>(v3388)
  t383 = extract<23:16>(v3388)
  t384 = extract<15:8>(v3388)
  t385 = extract<63:56>(v3479)
  t386 = extract<55:48>(v3479)
  t387 = extract<47:40>(v3479)
  t388 = extract<39:32>(v3479)
  t389 = extract<31:24>(v3479)
  t390 = extract<23:16>(v3479)
  t391 = extract<15:8>(v3479)
  t392 = extract<63:56>(v3348)
  t393 = extract<55:48>(v3348)
  t394 = extract<47:40>(v3348)
  t395 = extract<39:32>(v3348)
  t396 = extract<31:24>(v3348)
  t397 = extract<23:16>(v3348)
  t398 = extract<15:8>(v3348)
  t399 = extract<63:56>(v3475)
  t400 = extract<55:48>(v3475)
  t401 = extract<47:40>(v3475)
  t402 = extract<39:32>(v3475)
  t403 = extract<31:24>(v3475)
  t404 = extract<23:16>(v3475)
  t405 = extract<15:8>(v3475)
  t406 = extract<63:56>(v3583)
  t407 = extract<55:48>(v3583)
  t408 = extract<47:40>(v3583)
  t409 = extract<39:32>(v3583)
  t410 = extract<31:24>(v3583)
  t411 = extract<23:16>(v3583)
  t412 = extract<15:8>(v3583)
  t413 = extract<63:56>(v3727)
  t414 = extract<55:48>(v3727)
  t415 = extract<47:40>(v3727)
  t416 = extract<39:32>(v3727)
  t417 = extract<31:24>(v3727)
  t418 = extract<23:16>(v3727)
  t419 = extract<15:8>(v3727)
  t420 = extract<63:56>(v3777)
  t421 = extract<55:48>(v3777)
  t422 = extract<47:40>(v3777)
  t423 = extract<39:32>(v3777)
  t424 = extract<31:24>(v3777)
  t425 = extract<23:16>(v3777)
  t426 = extract<15:8>(v3777)
  t427 = extract<63:56>(v3873)
  t428 = extract<55:48>(v3873)
  t429 = extract<47:40>(v3873)
  t430 = extract<39:32>(v3873)
  t431 = extract<31:24>(v3873)
  t432 = extract<23:16>(v3873)
  t433 = extract<15:8>(v3873)
  t434 = (v4062 - v4069)
  t435 = ((((v4159 == 0) ? 0x1 : 0x0) | 0x1) & 0xb1)
  t436 = zext<?>(v4190)
  t437 = extract<63:56>(v4208)
  t438 = extract<55:48>(v4208)
  t439 = extract<47:40>(v4208)
  t440 = extract<39:32>(v4208)
  t441 = extract<31:24>(v4191)
  t442 = extract<23:16>(v4191)
  t443 = extract<15:8>(v4191)
  t444 = extract<63:56>(v4264)
  t445 = extract<55:48>(v4264)
  t446 = extract<47:40>(v4264)
  t447 = extract<39:32>(v4264)
  t448 = extract<31:24>(v4264)
  t449 = extract<23:16>(v4264)
  t450 = extract<15:8>(v4264)
  t451 = extract<63:56>(v4307)
  t452 = extract<55:48>(v4307)
  t453 = extract<47:40>(v4307)
  t454 = extract<39:32>(v4307)
  t455 = extract<31:24>(v4307)
  t456 = extract<23:16>(v4307)
  t457 = extract<15:8>(v4307)
  t458 = extract<63:56>(v4320)
  t459 = extract<55:48>(v4320)
  t460 = extract<47:40>(v4320)
  t461 = extract<39:32>(v4320)
  t462 = extract<31:24>(v4320)
  t463 = extract<23:16>(v4320)
  t464 = extract<15:8>(v4320)
  t465 = extract<63:56>(v4333)
  t466 = extract<55:48>(v4333)
  t467 = extract<47:40>(v4333)
  t468 = extract<39:32>(v4333)
  t469 = extract<31:24>(v4333)
  t470 = extract<23:16>(v4333)
  t471 = extract<15:8>(v4333)
  t472 = extract<63:56>(v4359)
  t473 = extract<55:48>(v4359)
  t474 = extract<47:40>(v4359)
  t475 = extract<39:32>(v4359)
  t476 = extract<31:24>(v4359)
  t477 = extract<23:16>(v4359)
  t478 = extract<15:8>(v4359)
  t479 = extract<63:56>(v4374)
  t480 = extract<55:48>(v4374)
  t481 = extract<47:40>(v4374)
  t482 = extract<39:32>(v4374)
  t483 = extract<31:24>(v4374)
  t484 = extract<23:16>(v4374)
  t485 = extract<15:8>(v4374)
  t486 = extract<63:56>(v4387)
  t487 = extract<55:48>(v4387)
  t488 = extract<47:40>(v4387)
  t489 = extract<39:32>(v4387)
  t490 = extract<31:24>(v4387)
  t491 = extract<23:16>(v4387)
  t492 = extract<15:8>(v4387)
  t493 = extract<63:56>(v4413)
  t494 = extract<55:48>(v4413)
  t495 = extract<47:40>(v4413)
  t496 = extract<39:32>(v4413)
  t497 = extract<31:24>(v4413)
  t498 = extract<23:16>(v4413)
  t499 = extract<15:8>(v4413)
  t500 = extract<63:56>(v5694)
  t501 = extract<55:48>(v5694)
  t502 = extract<47:40>(v5694)
  t503 = extract<39:32>(v5694)
  t504 = extract<31:24>(v5694)
  t505 = extract<23:16>(v5694)
  t506 = extract<15:8>(v5694)
  t507 = (v6422 - v6429)
  t508 = (extract<31:0>(v6441) & extract<31:0>(v6356))
  t509 = extract<63:56>(v6444)
  t510 = extract<55:48>(v6444)
  t511 = extract<47:40>(v6444)
  t512 = extract<39:32>(v6444)
  t513 = extract<31:24>(v6443)
  t514 = extract<23:16>(v6443)
  t515 = extract<15:8>(v6443)
  t516 = extract<63:56>(v6573)
  t517 = extract<55:48>(v6573)
  t518 = extract<47:40>(v6573)
  t519 = extract<39:32>(v6573)
  t520 = extract<31:24>(v6573)
  t521 = extract<23:16>(v6573)
  t522 = extract<15:8>(v6573)
  t523 = extract<63:56>(v6682)
  t524 = extract<55:48>(v6682)
  t525 = extract<47:40>(v6682)
  t526 = extract<39:32>(v6682)
  t527 = extract<31:24>(v6682)
  t528 = extract<23:16>(v6682)
  t529 = extract<15:8>(v6682)
  t530 = extract<63:56>(v6906)
  t531 = extract<55:48>(v6906)
  t532 = extract<47:40>(v6906)
  t533 = extract<39:32>(v6906)
  t534 = extract<31:24>(v6906)
  t535 = extract<23:16>(v6906)
  t536 = extract<15:8>(v6906)
  t537 = extract<63:56>(v7006)
  t538 = extract<55:48>(v7006)
  t539 = extract<47:40>(v7006)
  t540 = extract<39:32>(v7006)
  t541 = extract<31:24>(v7006)
  t542 = extract<23:16>(v7006)
  t543 = extract<15:8>(v7006)
  t544 = extract<63:56>(v7518)
  t545 = extract<55:48>(v7518)
  t546 = extract<47:40>(v7518)
  t547 = extract<39:32>(v7518)
  t548 = extract<31:24>(v7518)
  t549 = extract<23:16>(v7518)
  t550 = extract<15:8>(v7518)
  t551 = extract<63:56>(v7822)
  t552 = extract<55:48>(v7822)
  t553 = extract<47:40>(v7822)
  t554 = extract<39:32>(v7822)
  t555 = extract<31:24>(v7822)
  t556 = extract<23:16>(v7822)
  t557 = extract<15:8>(v7822)
  t558 = extract<63:56>(v7344)
  t559 = extract<55:48>(v7344)
  t560 = extract<47:40>(v7344)
  t561 = extract<39:32>(v7344)
  t562 = extract<31:24>(v7344)
  t563 = extract<23:16>(v7344)
  t564 = extract<15:8>(v7344)
  t565 = extract<63:56>(v7857)
  t566 = extract<55:48>(v7857)
  t567 = extract<47:40>(v7857)
  t568 = extract<39:32>(v7857)
  t569 = extract<31:24>(v7857)
  t570 = extract<23:16>(v7857)
  t571 = extract<15:8>(v7857)
  t572 = extract<63:56>(v7494)
  t573 = extract<55:48>(v7494)
  t574 = extract<47:40>(v7494)
  t575 = extract<39:32>(v7494)
  t576 = extract<31:24>(v7494)
  t577 = extract<23:16>(v7494)
  t578 = extract<15:8>(v7494)
  t579 = extract<63:56>(v7881)
  t580 = extract<55:48>(v7881)
  t581 = extract<47:40>(v7881)
  t582 = extract<39:32>(v7881)
  t583 = extract<31:24>(v7881)
  t584 = extract<23:16>(v7881)
  t585 = extract<15:8>(v7881)
  t586 = extract<63:56>(v7905)
  t587 = extract<55:48>(v7905)
  t588 = extract<47:40>(v7905)
  t589 = extract<39:32>(v7905)
  t590 = extract<31:24>(v7905)
  t591 = extract<23:16>(v7905)
  t592 = extract<15:8>(v7905)
  t593 = ((((v7818 == 0) ? 0x1 : 0x0) | 0x1) & 0xb1)
  t594 = zext<?>(v7949)
  t595 = extract<63:56>(v7972)
  t596 = extract<55:48>(v7972)
  t597 = extract<47:40>(v7972)
  t598 = extract<39:32>(v7972)
  t599 = extract<31:24>(v7972)
  t600 = extract<23:16>(v7972)
  t601 = extract<15:8>(v7972)
  t602 = extract<63:56>(v8325)
  t603 = extract<55:48>(v8325)
  t604 = extract<47:40>(v8325)
  t605 = extract<39:32>(v8325)
  t606 = extract<31:24>(v8325)
  t607 = extract<23:16>(v8325)
  t608 = extract<15:8>(v8325)
  t609 = extract<63:56>(v8568)
  t610 = extract<55:48>(v8568)
  t611 = extract<47:40>(v8568)
  t612 = extract<39:32>(v8568)
  t613 = extract<31:24>(v8568)
  t614 = extract<23:16>(v8568)
  t615 = extract<15:8>(v8568)
  t616 = extract<63:56>(v8653)
  t617 = extract<55:48>(v8653)
  t618 = extract<47:40>(v8653)
  t619 = extract<39:32>(v8653)
  t620 = extract<31:24>(v8653)
  t621 = extract<23:16>(v8653)
  t622 = extract<15:8>(v8653)
  t623 = extract<63:56>(v8906)
  t624 = extract<55:48>(v8906)
  t625 = extract<47:40>(v8906)
  t626 = extract<39:32>(v8906)
  t627 = extract<31:24>(v8906)
  t628 = extract<23:16>(v8906)
  t629 = extract<15:8>(v8906)
  t630 = extract<63:56>(v8882)
  t631 = extract<55:48>(v8882)
  t632 = extract<47:40>(v8882)
  t633 = extract<39:32>(v8882)
  t634 = extract<31:24>(v8882)
  t635 = extract<23:16>(v8882)
  t636 = extract<15:8>(v8882)
  t637 = extract<63:56>(v8904)
  t638 = extract<55:48>(v8904)
  t639 = extract<47:40>(v8904)
  t640 = extract<39:32>(v8904)
  t641 = extract<31:24>(v8904)
  t642 = extract<23:16>(v8904)
  t643 = extract<15:8>(v8904)
  t644 = extract<63:56>(v8880)
  t645 = extract<55:48>(v8880)
  t646 = extract<47:40>(v8880)
  t647 = extract<39:32>(v8880)
  t648 = extract<31:24>(v8880)
  t649 = extract<23:16>(v8880)
  t650 = extract<15:8>(v8880)
  t651 = extract<63:56>(v8890)
  t652 = extract<55:48>(v8890)
  t653 = extract<47:40>(v8890)
  t654 = extract<39:32>(v8890)
  t655 = extract<31:24>(v8890)
  t656 = extract<23:16>(v8890)
  t657 = extract<15:8>(v8890)
  t658 = extract<63:56>(v8922)
  t659 = extract<55:48>(v8922)
  t660 = extract<47:40>(v8922)
  t661 = extract<39:32>(v8922)
  t662 = extract<31:24>(v8922)
  t663 = extract<23:16>(v8922)
  t664 = extract<15:8>(v8922)
  t665 = extract<63:56>(v8920)
  t666 = extract<55:48>(v8920)
  t667 = extract<47:40>(v8920)
  t668 = extract<39:32>(v8920)
  t669 = extract<31:24>(v8920)
  t670 = extract<23:16>(v8920)
  t671 = extract<15:8>(v8920)
  t672 = extract<63:56>(v9137)
  t673 = extract<55:48>(v9137)
  t674 = extract<47:40>(v9137)
  t675 = extract<39:32>(v9137)
  t676 = extract<31:24>(v9137)
  t677 = extract<23:16>(v9137)
  t678 = extract<15:8>(v9137)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400b0358: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1413aa8ea: mov rbp, rsp
    rbp = v2770;

    // 0x1413aa8f4: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1413aa948: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1413aa98f: imul rax, rdx
    rax = v2946;

    // 0x1413aa9ba: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1413aa9d0: mov r8, rcx
    r8 = v3015;

    // 0x1413aa9d3: mov r9, rcx
    r9 = v3015;

    // 0x1413aa9d6: xor r8, rdi
    r8 = t1;

    // 0x1413aa9d9: imul r8, rdi
    r8 = t2;

    // 0x1413aa9dd: mov rcx, r8
    rcx = v3043;

    // 0x1413aa9e0: shr rcx, 0x3c
    rcx = t3;

    // 0x1413aa9e4: mov rsi, r8
    rsi = v3043;

    // 0x1413aa9e7: shr rsi, 0x20
    rsi = t4;

    // 0x1413aa9eb: shr rsi, cl
    rsi = t5;

    // 0x1413aa9ee: xor rsi, r8
    rsi = t6;

    // 0x1413aa9f1: imul rsi, rdi
    rsi = t7;

    // 0x1413aa9ff: mov r8, r9
    r8 = v3034;

    // 0x1413aaa02: mov r11, r9
    r11 = v3034;

    // 0x1413aaa05: xor r8, rdi
    r8 = t8;

    // 0x1413aaa08: imul r8, rdi
    r8 = t9;

    // 0x1413aaa0c: mov rcx, r8
    rcx = v3096;

    // 0x1413aaa0f: shr rcx, 0x3c
    rcx = t10;

    // 0x1413aaa13: mov r9, r8
    r9 = v3096;

    // 0x1413aaa16: shr r9, 0x20
    r9 = t11;

    // 0x1413aaa1a: shr r9, cl
    r9 = t12;

    // 0x1413aaa1d: xor r9, r8
    r9 = t13;

    // 0x1413aaa20: imul r9, rdi
    r9 = t14;

    // 0x1413aaa24: xor rsi, r9
    rsi = t15;

    // 0x1413aaa31: xor rcx, rsi
    rcx = t16;

    // 0x1413aaa42: mov r8, r11
    r8 = v3087;

    // 0x1413aaa45: mov rbx, r11
    rbx = v3087;

    // 0x1413aaa4c: xor r8, rsi
    r8 = t17;

    // 0x1413aaa4f: imul r8, rsi
    r8 = t18;

    // 0x1413aaa53: mov rcx, r8
    rcx = v3187;

    // 0x1413aaa56: shr rcx, 0x3c
    rcx = t19;

    // 0x1413aaa5a: mov rdi, r8
    rdi = v3187;

    // 0x1413aaa5d: shr rdi, 0x20
    rdi = t20;

    // 0x1413aaa61: shr rdi, cl
    rdi = t21;

    // 0x1413aaa64: xor rdi, r8
    rdi = t22;

    // 0x1413aaa67: imul rdi, rsi
    rdi = t23;

    // 0x1413aaa6b: mov r11, r9
    r11 = v3132;

    // 0x1413aaa75: xor rdi, r9
    rdi = t24;

    // 0x1413aaa82: mov r9, rbx
    r9 = v3167;

    // 0x1413aaa85: xor r9, r8
    r9 = t25;

    // 0x1413aaa88: imul r9, r8
    r9 = t26;

    // 0x1413aaa8c: mov rcx, r9
    rcx = v3258;

    // 0x1413aaa8f: shr rcx, 0x3c
    rcx = t27;

    // 0x1413aaa93: mov rsi, r9
    rsi = v3258;

    // 0x1413aaa96: shr rsi, 0x20
    rsi = t28;

    // 0x1413aaa9a: shr rsi, cl
    rsi = t29;

    // 0x1413aaaa7: xor rcx, rdi
    rcx = t30;

    // 0x1413aaaae: xor rsi, r9
    rsi = t31;

    // 0x1413aaab1: imul rsi, r8
    rsi = t32;

    // 0x1413aaab5: xor rsi, r11
    rsi = t33;

    // 0x1413aaab8: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1413aaad1: imul rdi, rcx
    rdi = t34;

    // 0x1413aaadf: mov r9, rdi
    r9 = v3340;

    // 0x1413aaae2: mov r11, rdi
    r11 = v3340;

    // 0x1413aaae5: xor r9, r8
    r9 = t35;

    // 0x1413aaae8: imul r9, r8
    r9 = t36;

    // 0x1413aaaec: mov rcx, r9
    rcx = v3357;

    // 0x1413aaaef: shr rcx, 0x3c
    rcx = t37;

    // 0x1413aaaf3: mov rdi, r9
    rdi = v3357;

    // 0x1413aaaf6: shr rdi, 0x20
    rdi = t38;

    // 0x1413aaafa: shr rdi, cl
    rdi = t39;

    // 0x1413aab07: xor rdx, rsi
    rdx = t40;

    // 0x1413aab11: xor rdi, r9
    rdi = t41;

    // 0x1413aab14: imul rdi, r8
    rdi = t42;

    // 0x1413aab22: mov r8, r11
    r8 = v3348;

    // 0x1413aab25: xor r8, rsi
    r8 = t43;

    // 0x1413aab28: imul r8, rsi
    r8 = t44;

    // 0x1413aab2c: mov rcx, r8
    rcx = v3428;

    // 0x1413aab2f: shr rcx, 0x3c
    rcx = t45;

    // 0x1413aab33: mov r9, r8
    r9 = v3428;

    // 0x1413aab36: shr r9, 0x20
    r9 = t46;

    // 0x1413aab3a: shr r9, cl
    r9 = t47;

    // 0x1413aab3d: xor r9, r8
    r9 = t48;

    // 0x1413aab40: imul r9, rsi
    r9 = t49;

    // 0x1413aab44: xor rdi, r9
    rdi = t50;

    // 0x1413aab47: mov rbx, r9
    rbx = v3464;

    // 0x1413aab54: xor rcx, rdi
    rcx = t51;

    // 0x1413aab57: mov r9, rcx
    r9 = v3479;

    // 0x1413aab6b: mov rdi, r11
    rdi = v3348;

    // 0x1413aab75: xor rdi, rsi
    rdi = t52;

    // 0x1413aab78: imul rdi, rsi
    rdi = t53;

    // 0x1413aab7c: mov rcx, rdi
    rcx = v3521;

    // 0x1413aab7f: shr rcx, 0x3c
    rcx = t54;

    // 0x1413aab83: mov r8, rdi
    r8 = v3521;

    // 0x1413aab86: shr r8, 0x20
    r8 = t55;

    // 0x1413aab8a: shr r8, cl
    r8 = t56;

    // 0x1413aab8d: xor r8, rdi
    r8 = t57;

    // 0x1413aab90: imul r8, rsi
    r8 = t58;

    // 0x1413aab94: xor r8, rbx
    r8 = t59;

    // 0x1413aab97: mov r14, rbx
    r14 = v3475;

    // 0x1413aabab: xor rsi, r8
    rsi = t60;

    // 0x1413aabb5: mov rax, r10
    rax = v2792;

    // 0x1413aabd0: mov rcx, r9
    rcx = v3486;

    // 0x1413aabd3: or rcx, rsi
    rcx = t61;

    // 0x1413aabd6: sete sil
    rsi = t62;

    // 0x1413aabe4: mov r8, r11
    r8 = v3348;

    // 0x1413aabe7: xor r8, rdi
    r8 = t63;

    // 0x1413aabea: imul r8, rdi
    r8 = t64;

    // 0x1413aabee: mov rcx, r8
    rcx = v3671;

    // 0x1413aabf1: shr rcx, 0x3c
    rcx = t65;

    // 0x1413aabf5: mov r9, r8
    r9 = v3671;

    // 0x1413aabf8: shr r9, 0x20
    r9 = t66;

    // 0x1413aabfc: shr r9, cl
    r9 = t67;

    // 0x1413aabff: xor r9, r8
    r9 = t68;

    // 0x1413aac02: imul r9, rdi
    r9 = t69;

    // 0x1413aac06: and sil, r15b
    rsi = t70;

    // 0x1413aac09: xor r9, r14
    r9 = t71;

    // 0x1413aac16: xor rcx, r9
    rcx = t72;

    // 0x1413aac25: sete dil
    rdi = t73;

    // 0x1413aac2f: mov r11, rdi
    r11 = v3751;

    // 0x1413aac39: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1413aac4b: mov r8, rcx
    r8 = v3771;

    // 0x1413aac4e: mov r14, rcx
    r14 = v3771;

    // 0x1413aac51: xor r8, rdi
    r8 = t74;

    // 0x1413aac54: imul r8, rdi
    r8 = t75;

    // 0x1413aac58: mov rcx, r8
    rcx = v3786;

    // 0x1413aac5b: shr rcx, 0x3c
    rcx = t76;

    // 0x1413aac5f: mov rsi, r8
    rsi = v3786;

    // 0x1413aac62: shr rsi, 0x20
    rsi = t77;

    // 0x1413aac66: shr rsi, cl
    rsi = t78;

    // 0x1413aac73: mov r10, r14
    r10 = v3777;

    // 0x1413aac76: xor r10, r9
    r10 = t79;

    // 0x1413aac79: imul r10, r9
    r10 = t80;

    // 0x1413aac7d: mov rcx, r10
    rcx = v3826;

    // 0x1413aac80: shr rcx, 0x3c
    rcx = t81;

    // 0x1413aac84: mov r15, r10
    r15 = v3826;

    // 0x1413aac87: shr r15, 0x20
    r15 = t82;

    // 0x1413aac8b: shr r15, cl
    r15 = t83;

    // 0x1413aac8e: xor rsi, r8
    rsi = t84;

    // 0x1413aac91: imul rsi, rdi
    rsi = t85;

    // 0x1413aac95: xor r15, r10
    r15 = t86;

    // 0x1413aac98: imul r15, r9
    r15 = t87;

    // 0x1413aac9c: xor rsi, r15
    rsi = t88;

    // 0x1413aaca9: xor rdi, rsi
    rdi = t89;

    // 0x1413aacb6: mov r10, r14
    r10 = v3777;

    // 0x1413aacc0: mov r8, r14
    r8 = v3777;

    // 0x1413aacc3: xor r8, rsi
    r8 = t90;

    // 0x1413aacc6: imul r8, rsi
    r8 = t91;

    // 0x1413aacca: mov rcx, r8
    rcx = v3917;

    // 0x1413aaccd: shr rcx, 0x3c
    rcx = t92;

    // 0x1413aacd1: mov r9, r8
    r9 = v3917;

    // 0x1413aacd4: shr r9, 0x20
    r9 = t93;

    // 0x1413aacd8: shr r9, cl
    r9 = t94;

    // 0x1413aacdb: xor r9, r8
    r9 = t95;

    // 0x1413aacde: imul r9, rsi
    r9 = t96;

    // 0x1413aace2: xor r9, r15
    r9 = t97;

    // 0x1413aacf6: xor rcx, r9
    rcx = t98;

    // 0x1413aacfb: mov r14, qword ptr [rbp - 0x48]
    r14 = v3017;

    // 0x1413aad02: or rcx, rdi
    rcx = t99;

    // 0x1413aad05: sete dil
    rdi = t100;

    // 0x1413aad13: mov r9, r10
    r9 = v3895;

    // 0x1413aad16: xor r9, r8
    r9 = t101;

    // 0x1413aad19: imul r9, r8
    r9 = t102;

    // 0x1413aad1d: mov rcx, r9
    rcx = v4015;

    // 0x1413aad20: shr rcx, 0x3c
    rcx = t103;

    // 0x1413aad24: mov r10, r9
    r10 = v4015;

    // 0x1413aad27: shr r10, 0x20
    r10 = t104;

    // 0x1413aad2b: shr r10, cl
    r10 = t105;

    // 0x1413aad2e: xor r10, r9
    r10 = t106;

    // 0x1413aad31: imul r10, r8
    r10 = t107;

    // 0x1413aad35: and dil, r14b
    rdi = t108;

    // 0x1413aad38: xor r10, r15
    r10 = t109;

    // 0x1413aad4e: sete r8b
    r8 = t110;

    // 0x1413aad67: mov rdi, r11
    rdi = v3758;

    // 0x1413aad6a: or rdi, rcx
    rdi = v4103;

    // 0x1413aad77: mov r10b, byte ptr [rbp - 0x28]
    r10 = t111;

    // 0x1413aad7e: or rdx, qword ptr [rbp - 0x58]
    rdx = t112;

    // 0x1413aad82: or rdx, qword ptr [rbp - 0x20]
    rdx = t113;

    // 0x1413aad86: setne bl
    rbx = t114;

    // 0x1413aad89: or bl, r10b
    rbx = t115;

    // 0x1413aad8c: and bl, cl
    rbx = t116;

    // 0x1413aad99: movzx edx, bl
    rdx = t117;

    // 0x1413aad9c: or rdx, rcx
    rdx = v4192;

    // 0x1413aad9f: or rdx, r8
    rdx = v4194;

    // 0x1413aada2: or rdx, rdi
    rdx = v4201;

    // 0x1413aadaf: imul rcx, rdx
    rcx = t118;

    // 0x1413aadb3: mov rsi, rdx
    rsi = v4208;

    // 0x1413aadc7: add rdx, rcx
    rdx = t119;

    // 0x1413aadd4: imul rcx, rsi
    rcx = t120;

    // 0x1413aade2: add rsi, rcx
    rsi = t121;

    // 0x1413aadf7: imul rdx, qword ptr [r12 + 0x48]
    rdx = t122;

    // 0x1413aae14: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1413aae1f: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1413aae2b: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1413aae34: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1413aae43: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1413aae52: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1413aae5e: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1413aae66: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1413aae75: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1413aae93: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1413aaea2: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2979;

    // 0x1413aaea6: mov rax, qword ptr [rbp - 0x80]
    rax = v2954;

    // 0x1413aaeae: mov r15, qword ptr [rbp - 0x10]
    r15 = v2866;

    // 0x1413aaeb2: mov rax, r15
    rax = v4449;

    // 0x1413aaed0: mov r10, qword ptr [rbp - 0x38]
    r10 = v2792;

    // 0x1413aaef4: mov rdx, rsi
    rdx = v4372;

    // 0x1413aaef7: mov r8, rsi
    r8 = v4372;

    // 0x1413aaf10: mov rdi, rdx
    rdi = v4555;

    // 0x1413aaf17: or rcx, rdi
    rcx = v4509;

    // 0x1413aaf1a: mov rdi, r8
    rdi = v4518;

    // 0x1413aaf45: or rdx, r8
    rdx = v4621;

    // 0x1413aaf48: mov rsi, r9
    rsi = v4453;

    // 0x1413aaf60: mov r9, r10
    r9 = v4476;

    // 0x1413aaf70: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2917;

    // 0x1413aaf88: imul rcx, qword ptr [rbp - 0x18]
    rcx = v4680;

    // 0x1413aaf9a: add r12, rax
    r12 = v4738;

    // 0x1413ab06e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4787;

    // 0x1413ab07c: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3017;

    // 0x1413ab0a2: mov r10, qword ptr [rbp - 0x38]
    r10 = v2792;

    // 0x1413ab0a9: mov r8, qword ptr [rbp - 0x50]
    r8 = v2917;

    // 0x1413ab0ad: mov rcx, r8
    rcx = v5207;

    // 0x1413ab0ca: mov r9, qword ptr [rbp - 0x10]
    r9 = v2866;

    // 0x1413ab0d8: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2891;

    // 0x1413ab0dc: imul rdx, rdi
    rdx = v5221;

    // 0x1413ab0f1: mov rcx, r8
    rcx = v5207;

    // 0x1413ab104: imul rdx, rdi
    rdx = v5306;

    // 0x1413ab129: mov rcx, r8
    rcx = v5207;

    // 0x1413ab13c: imul rdx, rdi
    rdx = v5376;

    // 0x1413ab161: mov rcx, r8
    rcx = v5207;

    // 0x1413ab174: imul rdx, rdi
    rdx = v5446;

    // 0x1413ab199: mov rcx, r8
    rcx = v5207;

    // 0x1413ab1ac: imul rdx, rdi
    rdx = v5516;

    // 0x1413ab1d1: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4455;

    // 0x1413ab1f8: mov r14, qword ptr [rbp - 0xf0]
    r14 = v2853;

    // 0x1413ab203: sub rdx, rcx
    rdx = v5603;

    // 0x1413ab213: mov r11, qword ptr [rbp - 0x60]
    r11 = v2834;

    // 0x1413ab21b: add rax, rcx
    rax = v5613;

    // 0x1413ab242: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4413;

    // 0x1413ab249: imul rcx, rsi
    rcx = t123;

    // 0x1413ab24d: add rdx, rcx
    rdx = t124;

    // 0x1413ab25a: imul rcx, rsi
    rcx = t125;

    // 0x1413ab262: add rdx, rcx
    rdx = v5686;

    // 0x1413ab265: lea rcx, [rax + rbp]
    rcx = v2782;

    // 0x1413ab2a9: mov rax, r8
    rax = v5207;

    // 0x1413ab2af: sub rax, rcx
    rax = v5777;

    // 0x1413ab2c2: add rdx, rcx
    rdx = v5803;

    // 0x1413ab2c9: add rdx, rsi
    rdx = v5811;

    // 0x1413ab2fa: add rax, rcx
    rax = v5833;

    // 0x1413ab31e: mov rcx, r8
    rcx = v5207;

    // 0x1413ab324: sub rcx, rsi
    rcx = v5912;

    // 0x1413ab327: mov rdi, rcx
    rdi = v5920;

    // 0x1413ab33e: add rax, rsi
    rax = v5944;

    // 0x1413ab341: add rax, rcx
    rax = v5952;

    // 0x1413ab37f: mov r15, r10
    r15 = v5198;

    // 0x1413ab385: sub rsi, rdi
    rsi = v6019;

    // 0x1413ab3a0: add rcx, rdi
    rcx = v6049;

    // 0x1413ab3b0: add r10, r8
    r10 = v6067;

    // 0x1413ab3bd: mov r12, qword ptr [rbp - 0xe0]
    r12 = v4374;

    // 0x1413ab3c4: mov r8, r12
    r8 = v6085;

    // 0x1413ab3c7: xor r8, rdi
    r8 = t126;

    // 0x1413ab3ca: imul r8, rdi
    r8 = t127;

    // 0x1413ab3ce: mov rcx, r8
    rcx = v6096;

    // 0x1413ab3d1: shr rcx, 0x3c
    rcx = t128;

    // 0x1413ab3d5: mov rsi, r8
    rsi = v6096;

    // 0x1413ab3d8: shr rsi, 0x20
    rsi = t129;

    // 0x1413ab3dc: shr rsi, cl
    rsi = t130;

    // 0x1413ab3df: xor rsi, r8
    rsi = t131;

    // 0x1413ab3ec: mov r11, r12
    r11 = v6085;

    // 0x1413ab3ef: xor r11, r8
    r11 = t132;

    // 0x1413ab3f2: imul r11, r8
    r11 = t133;

    // 0x1413ab3f6: mov rcx, r11
    rcx = v6143;

    // 0x1413ab3f9: shr rcx, 0x3c
    rcx = t134;

    // 0x1413ab3fd: mov r9, r11
    r9 = v6143;

    // 0x1413ab400: shr r9, 0x20
    r9 = t135;

    // 0x1413ab404: shr r9, cl
    r9 = t136;

    // 0x1413ab407: imul rsi, rdi
    rsi = t137;

    // 0x1413ab40b: xor r9, r11
    r9 = t138;

    // 0x1413ab40e: imul r9, r8
    r9 = t139;

    // 0x1413ab412: xor r9, rsi
    r9 = t140;

    // 0x1413ab41f: mov r11, r12
    r11 = v6085;

    // 0x1413ab422: xor r11, rdi
    r11 = t141;

    // 0x1413ab425: imul r11, rdi
    r11 = t142;

    // 0x1413ab429: mov rcx, r11
    rcx = v6205;

    // 0x1413ab42c: shr rcx, 0x3c
    rcx = t143;

    // 0x1413ab430: mov rbx, r11
    rbx = v6205;

    // 0x1413ab433: shr rbx, 0x20
    rbx = t144;

    // 0x1413ab437: shr rbx, cl
    rbx = t145;

    // 0x1413ab444: add r8, r9
    r8 = t146;

    // 0x1413ab447: xor rbx, r11
    rbx = t147;

    // 0x1413ab44a: imul rbx, rdi
    rbx = t148;

    // 0x1413ab44e: xor rbx, rsi
    rbx = t149;

    // 0x1413ab45b: xor r9, rbx
    r9 = t150;

    // 0x1413ab468: mov r11, r12
    r11 = v6085;

    // 0x1413ab46b: xor r11, rdi
    r11 = t151;

    // 0x1413ab46e: imul r11, rdi
    r11 = t152;

    // 0x1413ab472: mov rcx, r11
    rcx = v6282;

    // 0x1413ab475: shr rcx, 0x3c
    rcx = t153;

    // 0x1413ab479: mov rbx, r11
    rbx = v6282;

    // 0x1413ab47c: shr rbx, 0x20
    rbx = t154;

    // 0x1413ab480: shr rbx, cl
    rbx = t155;

    // 0x1413ab483: xor rbx, r11
    rbx = t156;

    // 0x1413ab486: imul rbx, rdi
    rbx = t157;

    // 0x1413ab48a: xor rbx, rsi
    rbx = t158;

    // 0x1413ab497: xor rcx, rbx
    rcx = t159;

    // 0x1413ab49c: or rcx, r9
    rcx = t160;

    // 0x1413ab4ad: sete dil
    rdi = t161;

    // 0x1413ab4bb: mov r11, r12
    r11 = v6085;

    // 0x1413ab4be: xor r11, rdx
    r11 = t162;

    // 0x1413ab4c1: imul r11, rdx
    r11 = t163;

    // 0x1413ab4c5: mov rcx, r11
    rcx = v6369;

    // 0x1413ab4c8: shr rcx, 0x3c
    rcx = t164;

    // 0x1413ab4cc: mov r9, r11
    r9 = v6369;

    // 0x1413ab4cf: shr r9, 0x20
    r9 = t165;

    // 0x1413ab4d3: shr r9, cl
    r9 = t166;

    // 0x1413ab4e4: xor r9, r11
    r9 = t167;

    // 0x1413ab4e7: imul r9, rdx
    r9 = t168;

    // 0x1413ab4eb: xor r9, rsi
    r9 = t169;

    // 0x1413ab500: sete al
    rax = t170;

    // 0x1413ab503: and eax, edi
    rax = t171;

    // 0x1413ab509: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3289;

    // 0x1413ab50d: or rcx, qword ptr [rbp - 0x20]
    rcx = t172;

    // 0x1413ab511: imul r8, rax
    r8 = t173;

    // 0x1413ab518: mov rax, r14
    rax = v5611;

    // 0x1413ab527: sub rdx, r8
    rdx = t174;

    // 0x1413ab52e: mov r9, rsi
    r9 = v6479;

    // 0x1413ab531: or rcx, qword ptr [rbp - 0xe8]
    rcx = t175;

    // 0x1413ab53d: sete cl
    rcx = t176;

    // 0x1413ab542: mov r10, rcx
    r10 = v6513;

    // 0x1413ab54f: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3087;

    // 0x1413ab553: xor rsi, rax
    rsi = t177;

    // 0x1413ab556: imul rsi, rax
    rsi = t178;

    // 0x1413ab55a: mov rcx, rsi
    rcx = v6533;

    // 0x1413ab55d: shr rcx, 0x3c
    rcx = t179;

    // 0x1413ab561: mov rdi, rsi
    rdi = v6533;

    // 0x1413ab564: shr rdi, 0x20
    rdi = t180;

    // 0x1413ab568: shr rdi, cl
    rdi = t181;

    // 0x1413ab56b: xor rdi, rsi
    rdi = t182;

    // 0x1413ab56e: imul rdi, rax
    rdi = t183;

    // 0x1413ab572: xor rdi, qword ptr [rbp - 0x108]
    rdi = t184;

    // 0x1413ab57d: add rdx, r8
    rdx = v6471;

    // 0x1413ab580: mov rcx, rdi
    rcx = v6573;

    // 0x1413ab583: sub rcx, rdx
    rcx = t185;

    // 0x1413ab590: add rax, rcx
    rax = t186;

    // 0x1413ab59d: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3348;

    // 0x1413ab5a4: xor rdi, rsi
    rdi = t187;

    // 0x1413ab5a7: imul rdi, rsi
    rdi = t188;

    // 0x1413ab5ab: mov rcx, rdi
    rcx = v6630;

    // 0x1413ab5ae: shr rcx, 0x3c
    rcx = t189;

    // 0x1413ab5b2: mov r8, rdi
    r8 = v6630;

    // 0x1413ab5b5: shr r8, 0x20
    r8 = t190;

    // 0x1413ab5b9: shr r8, cl
    r8 = t191;

    // 0x1413ab5c0: add rax, rdx
    rax = v6591;

    // 0x1413ab5c3: xor r8, rdi
    r8 = t192;

    // 0x1413ab5c6: imul r8, rsi
    r8 = t193;

    // 0x1413ab5ca: xor r8, qword ptr [rbp - 0x100]
    r8 = t194;

    // 0x1413ab5df: sub rdx, rax
    rdx = t195;

    // 0x1413ab5e7: mov rsi, r8
    rsi = v6682;

    // 0x1413ab5ea: sub rsi, rax
    rsi = t196;

    // 0x1413ab5ed: sub rsi, rdx
    rsi = v6716;

    // 0x1413ab5fa: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3777;

    // 0x1413ab601: xor r11, r8
    r11 = t197;

    // 0x1413ab604: imul r11, r8
    r11 = t198;

    // 0x1413ab608: mov rcx, r11
    rcx = v6743;

    // 0x1413ab60b: shr rcx, 0x3c
    rcx = t199;

    // 0x1413ab60f: mov rdi, r11
    rdi = v6743;

    // 0x1413ab612: shr rdi, 0x20
    rdi = t200;

    // 0x1413ab616: shr rdi, cl
    rdi = t201;

    // 0x1413ab623: add rcx, rsi
    rcx = t202;

    // 0x1413ab626: xor rdi, r11
    rdi = t203;

    // 0x1413ab629: imul rdi, r8
    rdi = t204;

    // 0x1413ab62d: xor rdi, qword ptr [rbp - 0xf8]
    rdi = t205;

    // 0x1413ab634: mov r12, qword ptr [rbp - 0x88]
    r12 = v3751;

    // 0x1413ab643: add rsi, rax
    rsi = v6663;

    // 0x1413ab646: sub rdi, rax
    rdi = t206;

    // 0x1413ab649: sub rdi, rdx
    rdi = v6816;

    // 0x1413ab64c: sub rdi, rcx
    rdi = v6824;

    // 0x1413ab659: sub rax, rsi
    rax = t207;

    // 0x1413ab65c: mov r15, qword ptr [rbp - 0x98]
    r15 = v4177;

    // 0x1413ab667: sub rdi, rax
    rdi = v6832;

    // 0x1413ab674: add rcx, rdi
    rcx = t208;

    // 0x1413ab677: add rsi, qword ptr [rbp - 0xc8]
    rsi = t209;

    // 0x1413ab67e: add rsi, rax
    rsi = v6874;

    // 0x1413ab68b: add rax, rsi
    rax = t210;

    // 0x1413ab68e: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4085;

    // 0x1413ab699: add rax, rcx
    rax = v6892;

    // 0x1413ab6a0: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2979;

    // 0x1413ab6a8: sub rcx, r13
    rcx = v6925;

    // 0x1413ab6af: add rcx, r13
    rcx = v6354;

    // 0x1413ab6c1: sub rax, rcx
    rax = v6960;

    // 0x1413ab6db: imul rax, qword ptr [rbp - 0xa0]
    rax = t211;

    // 0x1413ab6ed: add rdx, rax
    rdx = t212;

    // 0x1413ab6f0: mov r13, r10
    r13 = v6520;

    // 0x1413ab6f7: mov rax, qword ptr [rbp - 0x110]
    rax = v4387;

    // 0x1413ab6fe: imul rdx, rax
    rdx = t213;

    // 0x1413ab706: sub rax, rcx
    rax = v7004;

    // 0x1413ab713: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4307;

    // 0x1413ab71a: imul rsi, rdi
    rsi = t214;

    // 0x1413ab728: imul r10, rdi
    r10 = t215;

    // 0x1413ab72c: sub rdi, rcx
    rdi = v7031;

    // 0x1413ab72f: sub rsi, rcx
    rsi = v7033;

    // 0x1413ab732: sub r10, rcx
    r10 = v7039;

    // 0x1413ab735: add rcx, r8
    rcx = v7000;

    // 0x1413ab738: sub rax, r8
    rax = v7021;

    // 0x1413ab73b: sub rdi, r8
    rdi = v7043;

    // 0x1413ab73e: sub rsi, r8
    rsi = v7051;

    // 0x1413ab741: sub r10, r8
    r10 = v7059;

    // 0x1413ab749: add rcx, rax
    rcx = v7107;

    // 0x1413ab74c: sub rdi, rax
    rdi = v7083;

    // 0x1413ab74f: sub rsi, rax
    rsi = v7091;

    // 0x1413ab752: sub r10, rax
    r10 = v7099;

    // 0x1413ab759: add rcx, rdi
    rcx = v7143;

    // 0x1413ab75c: sub rsi, rdi
    rsi = v7127;

    // 0x1413ab75f: sub r10, rdi
    r10 = v7135;

    // 0x1413ab762: mov rdx, r15
    rdx = v6850;

    // 0x1413ab769: add rcx, rsi
    rcx = v7173;

    // 0x1413ab76c: sub r10, rsi
    r10 = v7163;

    // 0x1413ab76f: mov r8, rbx
    r8 = v6900;

    // 0x1413ab776: add r10, rcx
    r10 = v7177;

    // 0x1413ab787: mov rdi, qword ptr [rbp - 0x120]
    rdi = v4333;

    // 0x1413ab78e: sub rax, rdi
    rax = t216;

    // 0x1413ab79b: add rcx, rax
    rcx = t217;

    // 0x1413ab79e: mov rax, r13
    rax = v6998;

    // 0x1413ab7a1: mov r15, r9
    r15 = v6500;

    // 0x1413ab7a4: or rax, r9
    rax = v6500;

    // 0x1413ab7af: add rcx, rdi
    rcx = v7216;

    // 0x1413ab7bc: mov rax, qword ptr [rbp - 0x78]
    rax = v4320;

    // 0x1413ab7c0: imul rsi, rax
    rsi = t218;

    // 0x1413ab7c4: sub rax, rcx
    rax = t219;

    // 0x1413ab7c7: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v4118;

    // 0x1413ab7d2: sub rsi, rcx
    rsi = t220;

    // 0x1413ab7d5: add rcx, rax
    rcx = v7262;

    // 0x1413ab7d8: sub rsi, rax
    rsi = v7292;

    // 0x1413ab7db: mov rax, r8
    rax = v7193;

    // 0x1413ab7de: mov r14, r8
    r14 = v7193;

    // 0x1413ab7e1: or rax, rdx
    rax = v7171;

    // 0x1413ab7e8: mov r12, rdx
    r12 = v7171;

    // 0x1413ab7ef: add rsi, rcx
    rsi = v7300;

    // 0x1413ab7f2: mov r8, qword ptr [rbp - 0x30]
    r8 = v2979;

    // 0x1413ab7f6: sub r8, rdi
    r8 = t221;

    // 0x1413ab80b: mov r9, qword ptr [rbp - 0x10]
    r9 = v2866;

    // 0x1413ab813: sub rcx, rdi
    rcx = t222;

    // 0x1413ab816: sub rcx, r8
    rcx = v7376;

    // 0x1413ab819: mov rdx, r8
    rdx = v7362;

    // 0x1413ab826: add r8, rcx
    r8 = t223;

    // 0x1413ab82d: add r8, rdx
    r8 = v7392;

    // 0x1413ab830: lea rcx, [r8 + rdi]
    rcx = v7216;

    // 0x1413ab834: imul rdi, rax
    rdi = t224;

    // 0x1413ab838: sub rdi, r8
    rdi = v7418;

    // 0x1413ab83b: mov rax, r8
    rax = v7408;

    // 0x1413ab841: mov r8, rax
    r8 = v7432;

    // 0x1413ab848: add rcx, r8
    rcx = v7416;

    // 0x1413ab84b: sub rdi, r8
    rdi = v7422;

    // 0x1413ab84e: sub rax, r8
    rax = v7432;

    // 0x1413ab855: add rcx, rdi
    rcx = v7446;

    // 0x1413ab858: sub rax, rdi
    rax = v7462;

    // 0x1413ab85f: add rax, rcx
    rax = v7474;

    // 0x1413ab862: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4359;

    // 0x1413ab866: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6354;

    // 0x1413ab86a: sub rdx, rcx
    rdx = v7502;

    // 0x1413ab86d: imul rdx, qword ptr [rbp - 0xa0]
    rdx = t225;

    // 0x1413ab875: add rdx, rcx
    rdx = v7514;

    // 0x1413ab87c: mov r8, qword ptr [rbp - 0x128]
    r8 = v4372;

    // 0x1413ab883: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5241;

    // 0x1413ab887: sub rdx, r8
    rdx = v7539;

    // 0x1413ab89c: mov rdi, r9
    rdi = v7370;

    // 0x1413ab8a7: mov r9, rdx
    r9 = v7549;

    // 0x1413ab8aa: sub rcx, r12
    rcx = v7559;

    // 0x1413ab8d1: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2792;

    // 0x1413ab8df: add r12, r11
    r12 = v7614;

    // 0x1413ab8f3: add r11, r9
    r11 = v7565;

    // 0x1413ab8f9: mov rcx, r11
    rcx = v7671;

    // 0x1413ab8fc: sub rcx, r8
    rcx = v7679;

    // 0x1413ab8ff: add rcx, rdx
    rcx = v7645;

    // 0x1413ab907: add r12, rcx
    r12 = v7697;

    // 0x1413ab90a: sub r11, rcx
    r11 = v7671;

    // 0x1413ab911: mov rcx, r11
    rcx = v7709;

    // 0x1413ab91c: add r12, rcx
    r12 = v7723;

    // 0x1413ab91f: add rbx, r11
    rbx = v7709;

    // 0x1413ab922: sub rbx, rcx
    rbx = v7735;

    // 0x1413ab925: sub r11, rcx
    r11 = v7709;

    // 0x1413ab928: mov r8, qword ptr [rbp - 0x98]
    r8 = v4177;

    // 0x1413ab933: add r12, rbx
    r12 = v7761;

    // 0x1413ab936: sub r11, rbx
    r11 = v7751;

    // 0x1413ab941: add r11, r12
    r11 = v7765;

    // 0x1413ab944: mov r9, qword ptr [rbp - 0x140]
    r9 = v3727;

    // 0x1413ab94b: or r9, qword ptr [rbp - 0x148]
    r9 = t226;

    // 0x1413ab95a: or r9, qword ptr [rbp - 0x150]
    r9 = t227;

    // 0x1413ab961: mov r9, qword ptr [rbp - 0x80]
    r9 = v2673;

    // 0x1413ab965: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6906;

    // 0x1413ab974: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4264;

    // 0x1413ab986: mov rax, qword ptr [rbp - 0x28]
    rax = v7518;

    // 0x1413ab998: mov rax, qword ptr [rbp - 0x70]
    rax = v7006;

    // 0x1413ab9a3: mov rax, qword ptr [rbp - 0x138]
    rax = v4279;

    // 0x1413ab9b1: mov r10, r9
    r10 = v7820;

    // 0x1413ab9b4: setne al
    rax = t228;

    // 0x1413ab9b7: or al, cl
    rax = t229;

    // 0x1413ab9b9: and al, bl
    rax = t230;

    // 0x1413ab9bb: movzx eax, al
    rax = t231;

    // 0x1413ab9be: or rax, qword ptr [rbp - 0x78]
    rax = v7951;

    // 0x1413ab9cc: mov r11, qword ptr [rbp - 0x160]
    r11 = v3325;

    // 0x1413ab9d3: imul rcx, r11
    rcx = t232;

    // 0x1413ab9d7: imul rcx, rax
    rcx = t233;

    // 0x1413ab9db: add rcx, qword ptr [rbp - 0xb8]
    rcx = t234;

    // 0x1413ab9f3: imul rbx, qword ptr [rbp - 0x18]
    rbx = t235;

    // 0x1413aba02: add rdi, rbx
    rdi = t236;

    // 0x1413aba09: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4400;

    // 0x1413aba30: add rdx, rcx
    rdx = v8011;

    // 0x1413aba41: add rax, rsi
    rax = v8025;

    // 0x1413aba48: add rdx, rax
    rdx = v8051;

    // 0x1413aba4b: sub rsi, rax
    rsi = v8025;

    // 0x1413aba5c: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4118;

    // 0x1413aba67: add rdx, rcx
    rdx = v8079;

    // 0x1413aba6a: add rax, rsi
    rax = v8063;

    // 0x1413aba6d: sub rax, rcx
    rax = v8091;

    // 0x1413aba70: sub rsi, rcx
    rsi = v8063;

    // 0x1413aba73: mov r9, r8
    r9 = v7759;

    // 0x1413aba7a: add rdx, rax
    rdx = v8117;

    // 0x1413aba7d: sub rsi, rax
    rsi = v8107;

    // 0x1413aba80: mov r8, qword ptr [rbp - 0x90]
    r8 = v4085;

    // 0x1413aba8b: add rsi, rdx
    rsi = v8121;

    // 0x1413aba95: sub rbx, rdi
    rbx = v7993;

    // 0x1413abaa2: lea rax, [rbx + rcx]
    rax = t237;

    // 0x1413abaae: mov r15, r13
    r15 = v6998;

    // 0x1413abab1: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3777;

    // 0x1413abad8: add r15, r13
    r15 = v8191;

    // 0x1413abadb: sub r14, r13
    r14 = t238;

    // 0x1413abade: add r14, rdx
    r14 = v8217;

    // 0x1413abae1: mov rax, qword ptr [rbp - 0x40]
    rax = v4103;

    // 0x1413abae9: add r15, r14
    r15 = v8209;

    // 0x1413abaec: sub rdx, r14
    rdx = v8199;

    // 0x1413abaef: imul r13, rsi
    r13 = t239;

    // 0x1413abaf3: mov rsi, rdx
    rsi = v8247;

    // 0x1413abaf6: mov r12, qword ptr [rbp - 0x88]
    r12 = v3751;

    // 0x1413abb01: add r15, rsi
    r15 = v8239;

    // 0x1413abb04: add r13, rdx
    r13 = v8255;

    // 0x1413abb07: sub r13, rsi
    r13 = v8275;

    // 0x1413abb0a: sub rdx, rsi
    rdx = v8247;

    // 0x1413abb11: add r15, r13
    r15 = v8267;

    // 0x1413abb14: sub rdx, r13
    rdx = v8291;

    // 0x1413abb17: mov r13, r8
    r13 = v8137;

    // 0x1413abb1e: add rdx, r15
    rdx = v8303;

    // 0x1413abb32: mov r14, qword ptr [rbp - 0x38]
    r14 = v2792;

    // 0x1413abb39: sub rdx, r11
    rdx = t240;

    // 0x1413abb46: add rsi, rdx
    rsi = t241;

    // 0x1413abb4e: add rsi, r11
    rsi = v7962;

    // 0x1413abb93: sub r14, rsi
    r14 = t242;

    // 0x1413abba4: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4413;

    // 0x1413abbab: imul rdx, r8
    rdx = t243;

    // 0x1413abbaf: sub r8, rsi
    r8 = t244;

    // 0x1413abbb2: sub rdx, rsi
    rdx = t245;

    // 0x1413abbb5: add rsi, r14
    rsi = v8377;

    // 0x1413abbb8: sub r8, r14
    r8 = v8474;

    // 0x1413abbbb: sub rdx, r14
    rdx = v8482;

    // 0x1413abbbe: mov r11, r8
    r11 = v8498;

    // 0x1413abbc5: add rsi, r11
    rsi = v8490;

    // 0x1413abbc8: sub rdx, r11
    rdx = v8506;

    // 0x1413abbcb: sub r8, r11
    r8 = v8498;

    // 0x1413abbd2: add rsi, rdx
    rsi = v8520;

    // 0x1413abbd5: sub r8, rdx
    r8 = v8536;

    // 0x1413abbdc: add r8, rsi
    r8 = v8548;

    // 0x1413abbe6: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6573;

    // 0x1413abbea: mov r8, qword ptr [rbp - 0x50]
    r8 = v6682;

    // 0x1413abbee: sub r8, rsi
    r8 = t246;

    // 0x1413abbfb: add rdx, r8
    rdx = t247;

    // 0x1413abc02: add rdx, rsi
    rdx = v8587;

    // 0x1413abc0f: sub rsi, rdx
    rsi = t248;

    // 0x1413abc12: add rdx, qword ptr [rbp - 0xc8]
    rdx = t249;

    // 0x1413abc23: add r8, rdx
    r8 = t250;

    // 0x1413abc2a: add r8, rsi
    r8 = v8641;

    // 0x1413abc34: mov r15, r10
    r15 = v7931;

    // 0x1413abc41: imul rdx, qword ptr [rbp - 0x18]
    rdx = t251;

    // 0x1413abc46: mov r10, qword ptr [rbp - 0x30]
    r10 = v8174;

    // 0x1413abc4a: sub rbx, r10
    rbx = v8162;

    // 0x1413abc57: add rsi, rbx
    rsi = t252;

    // 0x1413abc5f: sub rbx, rsi
    rbx = v8682;

    // 0x1413abc6c: add r8, rbx
    r8 = t253;

    // 0x1413abc73: sub rbx, r8
    rbx = v8704;

    // 0x1413abc76: add rcx, rbx
    rcx = t254;

    // 0x1413abc7d: sub rbx, rcx
    rbx = v8726;

    // 0x1413abc8a: add r9, rbx
    r9 = t255;

    // 0x1413abc91: add rdx, qword ptr [rbp - 0xd0]
    rdx = t256;

    // 0x1413abc98: add rdx, rdi
    rdx = v8768;

    // 0x1413abc9b: add rdx, r10
    rdx = v8776;

    // 0x1413abc9e: add rdx, rsi
    rdx = v8784;

    // 0x1413abca1: add rdx, r8
    rdx = v8792;

    // 0x1413abca4: add rdx, rcx
    rdx = v8800;

    // 0x1413abca7: add rdx, r9
    rdx = v8808;

    // 0x1413abcb4: add rax, rdx
    rax = t257;

    // 0x1413abcb7: add rax, qword ptr [rbp - 0x20]
    rax = t258;

    // 0x1413abcbb: mov r12, r15
    r12 = v8672;

    // 0x1413abcc5: pop rbp
    rbp = v2057;

    // 0x1404979a4: mov rsp, r12
    rsp = v8842;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7199;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7344;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7857;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7494;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7881;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7785;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7905;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7918;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7972;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8143;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8325;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8568;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140043b58: mov rsi, r8
    rsi = v8876;

    // 0x140043b5b: mov rdi, rdx
    rdi = v8926;

    // 0x140043b5e: mov rbx, rcx
    rbx = v8870;

    // 0x140043b6b: mov rdx, rcx
    rdx = v8870;

    // 0x140043b72: mov r15, rdx
    r15 = v9145;

    // 0x140043b79: mov rcx, rdx
    rcx = v9145;

    // 0x140043b83: movabs r12, 0x284e605932263a14
    r12 = 0x284e605932263a14;

    // 0x140043b8d: xor r15, rdx
    r15 = v9167;

    // 0x140043b94: xor r15, rbx
    r15 = v9183;

    // 0x140043baf: xor r8, rax
    r8 = v9200;

    // 0x140043bb2: xor r13d, r13d
    r13 = 0x0;

    // 0x140043bb5: lea r14, [rsp + 0x30]
    r14 = 0x7fff001feec0;

    // 0x140043bba: mov rcx, r14
    rcx = v9216;

    // 0x14027c200: mov rax, rcx
    rax = v9218;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee00;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = 0x59b5d3d50ed97208;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t259;
    *(uint8_t*)0x7fff001fee4e = t260;
    *(uint8_t*)0x7fff001fee4d = t261;
    *(uint8_t*)0x7fff001fee4c = t262;
    *(uint8_t*)0x7fff001fee4b = t263;
    *(uint8_t*)0x7fff001fee4a = t264;
    *(uint8_t*)0x7fff001fee49 = t265;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t266;
    *(uint8_t*)0x7fff001fee76 = t267;
    *(uint8_t*)0x7fff001fee75 = t268;
    *(uint8_t*)0x7fff001fee74 = t269;
    *(uint8_t*)0x7fff001fee73 = t270;
    *(uint8_t*)0x7fff001fee72 = t271;
    *(uint8_t*)0x7fff001fee71 = t272;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t273;
    *(uint8_t*)0x7fff001fee96 = t274;
    *(uint8_t*)0x7fff001fee95 = t275;
    *(uint8_t*)0x7fff001fee94 = t276;
    *(uint8_t*)0x7fff001fee93 = t277;
    *(uint8_t*)0x7fff001fee92 = t278;
    *(uint8_t*)0x7fff001fee91 = t279;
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
    *(uint8_t*)0x7fff001feecf = t280;
    *(uint8_t*)0x7fff001feece = t281;
    *(uint8_t*)0x7fff001feecd = t282;
    *(uint8_t*)0x7fff001feecc = t283;
    *(uint8_t*)0x7fff001feecb = t284;
    *(uint8_t*)0x7fff001feeca = t285;
    *(uint8_t*)0x7fff001feec9 = t286;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t287;
    *(uint8_t*)0x7fff001fee26 = t288;
    *(uint8_t*)0x7fff001fee25 = t289;
    *(uint8_t*)0x7fff001fee24 = t290;
    *(uint8_t*)0x7fff001fee23 = t291;
    *(uint8_t*)0x7fff001fee22 = t292;
    *(uint8_t*)0x7fff001fee21 = t293;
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
    *(uint8_t*)0x7fff001fef2f = t294;
    *(uint8_t*)0x7fff001fef2e = t295;
    *(uint8_t*)0x7fff001fef2d = t296;
    *(uint8_t*)0x7fff001fef2c = t297;
    *(uint8_t*)0x7fff001fef2b = t298;
    *(uint8_t*)0x7fff001fef2a = t299;
    *(uint8_t*)0x7fff001fef29 = t300;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t301;
    *(uint8_t*)0x7fff001fef3e = t302;
    *(uint8_t*)0x7fff001fef3d = t303;
    *(uint8_t*)0x7fff001fef3c = t304;
    *(uint8_t*)0x7fff001fef3b = t305;
    *(uint8_t*)0x7fff001fef3a = t306;
    *(uint8_t*)0x7fff001fef39 = t307;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t308;
    *(uint8_t*)0x7fff001fef46 = t309;
    *(uint8_t*)0x7fff001fef45 = t310;
    *(uint8_t*)0x7fff001fef44 = t311;
    *(uint8_t*)0x7fff001fef43 = t312;
    *(uint8_t*)0x7fff001fef42 = t313;
    *(uint8_t*)0x7fff001fef41 = t314;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t315;
    *(uint8_t*)0x7fff001fef66 = t316;
    *(uint8_t*)0x7fff001fef65 = t317;
    *(uint8_t*)0x7fff001fef64 = t318;
    *(uint8_t*)0x7fff001fef63 = t319;
    *(uint8_t*)0x7fff001fef62 = t320;
    *(uint8_t*)0x7fff001fef61 = t321;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t322;
    *(uint8_t*)0x7fff001fef96 = t323;
    *(uint8_t*)0x7fff001fef95 = t324;
    *(uint8_t*)0x7fff001fef94 = t325;
    *(uint8_t*)0x7fff001fef93 = t326;
    *(uint8_t*)0x7fff001fef92 = t327;
    *(uint8_t*)0x7fff001fef91 = t328;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t329;
    *(uint8_t*)0x7fff001fef9e = t330;
    *(uint8_t*)0x7fff001fef9d = t331;
    *(uint8_t*)0x7fff001fef9c = t332;
    *(uint8_t*)0x7fff001fef9b = t333;
    *(uint8_t*)0x7fff001fef9a = t334;
    *(uint8_t*)0x7fff001fef99 = t335;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t336;
    *(uint8_t*)0x7fff001fefb6 = t337;
    *(uint8_t*)0x7fff001fefb5 = t338;
    *(uint8_t*)0x7fff001fefb4 = t339;
    *(uint8_t*)0x7fff001fefb3 = t340;
    *(uint8_t*)0x7fff001fefb2 = t341;
    *(uint8_t*)0x7fff001fefb1 = t342;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403f30cd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400b0369: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400b037a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1413aa8e9: push rbp
    *(uint8_t*)0x7fff001fee37 = t315;
    *(uint8_t*)0x7fff001fee36 = t316;
    *(uint8_t*)0x7fff001fee35 = t317;
    *(uint8_t*)0x7fff001fee34 = t318;
    *(uint8_t*)0x7fff001fee33 = t319;
    *(uint8_t*)0x7fff001fee32 = t320;
    *(uint8_t*)0x7fff001fee31 = t321;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1413aa913: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd6a2879f0656403d;

    // 0x1413aa916: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1413aa927: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd6a2879f0656403e;

    // 0x1413aa93a: cmp r10, rax
    *(bytes<0>*)<sym> = 0xebac15e851d11016;

    // 0x1413aa941: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2853;

    // 0x1413aa95a: cmp r10, rax
    *(bytes<0>*)<sym> = 0xebac15e851d11015;

    // 0x1413aa969: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2891;

    // 0x1413aa974: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2866;

    // 0x1413aa97b: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2917;

    // 0x1413aa993: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v2954;

    // 0x1413aa9a7: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2979;

    // 0x1413aa9b7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5ed557ec7a65db4c;

    // 0x1413aa9c2: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3017;

    // 0x1413aaa34: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t343;
    *(uint8_t*)0x7fff001fee16 = t344;
    *(uint8_t*)0x7fff001fee15 = t345;
    *(uint8_t*)0x7fff001fee14 = t346;
    *(uint8_t*)0x7fff001fee13 = t347;
    *(uint8_t*)0x7fff001fee12 = t348;
    *(uint8_t*)0x7fff001fee11 = t349;
    *(uint64_t*)0x7fff001fee10 = v3145;

    // 0x1413aaa48: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t350;
    *(uint8_t*)0x7fff001fedc6 = t351;
    *(uint8_t*)0x7fff001fedc5 = t352;
    *(uint8_t*)0x7fff001fedc4 = t353;
    *(uint8_t*)0x7fff001fedc3 = t354;
    *(uint8_t*)0x7fff001fedc2 = t355;
    *(uint8_t*)0x7fff001fedc1 = t356;
    *(uint64_t*)0x7fff001fedc0 = v3087;

    // 0x1413aaa6e: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t357;
    *(uint8_t*)0x7fff001fed2e = t358;
    *(uint8_t*)0x7fff001fed2d = t359;
    *(uint8_t*)0x7fff001fed2c = t360;
    *(uint8_t*)0x7fff001fed2b = t361;
    *(uint8_t*)0x7fff001fed2a = t362;
    *(uint8_t*)0x7fff001fed29 = t363;
    *(uint64_t*)0x7fff001fed28 = v3132;

    // 0x1413aaaaa: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t364;
    *(uint8_t*)0x7fff001fedde = t365;
    *(uint8_t*)0x7fff001feddd = t366;
    *(uint8_t*)0x7fff001feddc = t367;
    *(uint8_t*)0x7fff001feddb = t368;
    *(uint8_t*)0x7fff001fedda = t369;
    *(uint8_t*)0x7fff001fedd9 = t370;
    *(uint64_t*)0x7fff001fedd8 = v3289;

    // 0x1413aaac0: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t371;
    *(uint8_t*)0x7fff001fecd6 = t372;
    *(uint8_t*)0x7fff001fecd5 = t373;
    *(uint8_t*)0x7fff001fecd4 = t374;
    *(uint8_t*)0x7fff001fecd3 = t375;
    *(uint8_t*)0x7fff001fecd2 = t376;
    *(uint8_t*)0x7fff001fecd1 = t377;
    *(uint64_t*)0x7fff001fecd0 = v3325;

    // 0x1413aab0a: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t378;
    *(uint8_t*)0x7fff001fed4e = t379;
    *(uint8_t*)0x7fff001fed4d = t380;
    *(uint8_t*)0x7fff001fed4c = t381;
    *(uint8_t*)0x7fff001fed4b = t382;
    *(uint8_t*)0x7fff001fed4a = t383;
    *(uint8_t*)0x7fff001fed49 = t384;
    *(uint64_t*)0x7fff001fed48 = v3388;

    // 0x1413aab5a: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t385;
    *(uint8_t*)0x7fff001fecee = t386;
    *(uint8_t*)0x7fff001feced = t387;
    *(uint8_t*)0x7fff001fecec = t388;
    *(uint8_t*)0x7fff001feceb = t389;
    *(uint8_t*)0x7fff001fecea = t390;
    *(uint8_t*)0x7fff001fece9 = t391;
    *(uint64_t*)0x7fff001fece8 = v3479;

    // 0x1413aab6e: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t392;
    *(uint8_t*)0x7fff001fed7e = t393;
    *(uint8_t*)0x7fff001fed7d = t394;
    *(uint8_t*)0x7fff001fed7c = t395;
    *(uint8_t*)0x7fff001fed7b = t396;
    *(uint8_t*)0x7fff001fed7a = t397;
    *(uint8_t*)0x7fff001fed79 = t398;
    *(uint64_t*)0x7fff001fed78 = v3348;

    // 0x1413aab9a: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t399;
    *(uint8_t*)0x7fff001fed36 = t400;
    *(uint8_t*)0x7fff001fed35 = t401;
    *(uint8_t*)0x7fff001fed34 = t402;
    *(uint8_t*)0x7fff001fed33 = t403;
    *(uint8_t*)0x7fff001fed32 = t404;
    *(uint8_t*)0x7fff001fed31 = t405;
    *(uint64_t*)0x7fff001fed30 = v3475;

    // 0x1413aabae: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t406;
    *(uint8_t*)0x7fff001fece6 = t407;
    *(uint8_t*)0x7fff001fece5 = t408;
    *(uint8_t*)0x7fff001fece4 = t409;
    *(uint8_t*)0x7fff001fece3 = t410;
    *(uint8_t*)0x7fff001fece2 = t411;
    *(uint8_t*)0x7fff001fece1 = t412;
    *(uint64_t*)0x7fff001fece0 = v3583;

    // 0x1413aabc0: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xb0;

    // 0x1413aabc5: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x29;
    *(uint8_t*)0x7fff001fedfe = 0x1e;
    *(uint8_t*)0x7fff001fedfd = 0xc5;
    *(uint8_t*)0x7fff001fedfc = 0x40;
    *(uint8_t*)0x7fff001fedfb = 0x46;
    *(uint8_t*)0x7fff001fedfa = 0x66;
    *(uint8_t*)0x7fff001fedf9 = 0xc9;
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x1413aabc9: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v2834;

    // 0x1413aac19: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t413;
    *(uint8_t*)0x7fff001fecf6 = t414;
    *(uint8_t*)0x7fff001fecf5 = t415;
    *(uint8_t*)0x7fff001fecf4 = t416;
    *(uint8_t*)0x7fff001fecf3 = t417;
    *(uint8_t*)0x7fff001fecf2 = t418;
    *(uint8_t*)0x7fff001fecf1 = t419;
    *(uint64_t*)0x7fff001fecf0 = v3727;

    // 0x1413aac32: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3751;

    // 0x1413aacb9: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t420;
    *(uint8_t*)0x7fff001fed76 = t421;
    *(uint8_t*)0x7fff001fed75 = t422;
    *(uint8_t*)0x7fff001fed74 = t423;
    *(uint8_t*)0x7fff001fed73 = t424;
    *(uint8_t*)0x7fff001fed72 = t425;
    *(uint8_t*)0x7fff001fed71 = t426;
    *(uint64_t*)0x7fff001fed70 = v3777;

    // 0x1413aace5: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = t427;
    *(uint8_t*)0x7fff001fed3e = t428;
    *(uint8_t*)0x7fff001fed3d = t429;
    *(uint8_t*)0x7fff001fed3c = t430;
    *(uint8_t*)0x7fff001fed3b = t431;
    *(uint8_t*)0x7fff001fed3a = t432;
    *(uint8_t*)0x7fff001fed39 = t433;
    *(uint64_t*)0x7fff001fed38 = v3873;

    // 0x1413aad45: cmp r10, rcx
    *(bytes<0>*)<sym> = t434;

    // 0x1413aad59: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4085;

    // 0x1413aad63: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4103;

    // 0x1413aad6d: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4118;

    // 0x1413aad92: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4177;

    // 0x1413aad99: movzx edx, bl
    *(bytes<0>*)<sym> = t435;
    *(bytes<0>*)<sym> = t436;

    // 0x1413aadb6: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t437;
    *(uint8_t*)0x7fff001fed96 = t438;
    *(uint8_t*)0x7fff001fed95 = t439;
    *(uint8_t*)0x7fff001fed94 = t440;
    *(uint8_t*)0x7fff001fed93 = t441;
    *(uint8_t*)0x7fff001fed92 = t442;
    *(uint8_t*)0x7fff001fed91 = t443;
    *(uint64_t*)0x7fff001fed90 = v4208;

    // 0x1413aadfd: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t444;
    *(uint8_t*)0x7fff001fed06 = t445;
    *(uint8_t*)0x7fff001fed05 = t446;
    *(uint8_t*)0x7fff001fed04 = t447;
    *(uint8_t*)0x7fff001fed03 = t448;
    *(uint8_t*)0x7fff001fed02 = t449;
    *(uint8_t*)0x7fff001fed01 = t450;
    *(uint64_t*)0x7fff001fed00 = v4264;

    // 0x1413aae0d: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4279;

    // 0x1413aae18: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xea;
    *(uint8_t*)0x7fff001fed6e = 0x6e;
    *(uint8_t*)0x7fff001fed6d = 0xb8;
    *(uint8_t*)0x7fff001fed6c = 0x45;
    *(uint8_t*)0x7fff001fed6b = 0x5d;
    *(uint8_t*)0x7fff001fed6a = 0xa2;
    *(uint8_t*)0x7fff001fed69 = 0xf;
    *(uint64_t*)0x7fff001fed68 = v4294;

    // 0x1413aae24: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t451;
    *(uint8_t*)0x7fff001fed1e = t452;
    *(uint8_t*)0x7fff001fed1d = t453;
    *(uint8_t*)0x7fff001fed1c = t454;
    *(uint8_t*)0x7fff001fed1b = t455;
    *(uint8_t*)0x7fff001fed1a = t456;
    *(uint8_t*)0x7fff001fed19 = t457;
    *(uint64_t*)0x7fff001fed18 = v4307;

    // 0x1413aae30: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t458;
    *(uint8_t*)0x7fff001fedbe = t459;
    *(uint8_t*)0x7fff001fedbd = t460;
    *(uint8_t*)0x7fff001fedbc = t461;
    *(uint8_t*)0x7fff001fedbb = t462;
    *(uint8_t*)0x7fff001fedba = t463;
    *(uint8_t*)0x7fff001fedb9 = t464;
    *(uint64_t*)0x7fff001fedb8 = v4320;

    // 0x1413aae3c: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t465;
    *(uint8_t*)0x7fff001fed16 = t466;
    *(uint8_t*)0x7fff001fed15 = t467;
    *(uint8_t*)0x7fff001fed14 = t468;
    *(uint8_t*)0x7fff001fed13 = t469;
    *(uint8_t*)0x7fff001fed12 = t470;
    *(uint8_t*)0x7fff001fed11 = t471;
    *(uint64_t*)0x7fff001fed10 = v4333;

    // 0x1413aae4b: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v4346;

    // 0x1413aae5a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t472;
    *(uint8_t*)0x7fff001fee0e = t473;
    *(uint8_t*)0x7fff001fee0d = t474;
    *(uint8_t*)0x7fff001fee0c = t475;
    *(uint8_t*)0x7fff001fee0b = t476;
    *(uint8_t*)0x7fff001fee0a = t477;
    *(uint8_t*)0x7fff001fee09 = t478;
    *(uint64_t*)0x7fff001fee08 = v4359;

    // 0x1413aae6e: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t479;
    *(uint8_t*)0x7fff001fed56 = t480;
    *(uint8_t*)0x7fff001fed55 = t481;
    *(uint8_t*)0x7fff001fed54 = t482;
    *(uint8_t*)0x7fff001fed53 = t483;
    *(uint8_t*)0x7fff001fed52 = t484;
    *(uint8_t*)0x7fff001fed51 = t485;
    *(uint64_t*)0x7fff001fed50 = v4374;

    // 0x1413aae7d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t486;
    *(uint8_t*)0x7fff001fed26 = t487;
    *(uint8_t*)0x7fff001fed25 = t488;
    *(uint8_t*)0x7fff001fed24 = t489;
    *(uint8_t*)0x7fff001fed23 = t490;
    *(uint8_t*)0x7fff001fed22 = t491;
    *(uint8_t*)0x7fff001fed21 = t492;
    *(uint64_t*)0x7fff001fed20 = v4387;

    // 0x1413aae8c: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4400;

    // 0x1413aae9b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t493;
    *(uint8_t*)0x7fff001fed8e = t494;
    *(uint8_t*)0x7fff001fed8d = t495;
    *(uint8_t*)0x7fff001fed8c = t496;
    *(uint8_t*)0x7fff001fed8b = t497;
    *(uint8_t*)0x7fff001fed8a = t498;
    *(uint8_t*)0x7fff001fed89 = t499;
    *(uint64_t*)0x7fff001fed88 = v4413;

    // 0x1413aaebf: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3;
    *(uint64_t*)0x7fff001fed58 = v4455;

    // 0x1413aaefa: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4372;

    // 0x1413aaf07: cmp ecx, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413aaf24: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413aaf4f: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x1413aafb7: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v4787;

    // 0x1413aafe7: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413aaff2: cmp dx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413ab01d: cmp di, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413ab02a: test r9d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413ab03b: cmp bx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413ab04a: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413ab094: mov dword ptr [rcx + r12], eax
    *(uint32_t*)0x7fff001fecc0 = 0x6d2c841a;

    // 0x1413ab0d4: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xc7;
    *(uint8_t*)0x7fff001fedce = 0xe;
    *(uint8_t*)0x7fff001fedcd = 0x5;
    *(uint8_t*)0x7fff001fedcc = 0x27;
    *(uint8_t*)0x7fff001fedcb = 0xd1;
    *(uint8_t*)0x7fff001fedca = 0x77;
    *(uint8_t*)0x7fff001fedc9 = 0x9e;
    *(uint64_t*)0x7fff001fedc8 = v5241;

    // 0x1413ab1c0: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x1413ab277: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001fecc7 = t500;
    *(uint8_t*)0x7fff001fecc6 = t501;
    *(uint8_t*)0x7fff001fecc5 = t502;
    *(uint8_t*)0x7fff001fecc4 = t503;
    *(uint8_t*)0x7fff001fecc3 = t504;
    *(uint8_t*)0x7fff001fecc2 = t505;
    *(uint8_t*)0x7fff001fecc1 = t506;
    *(uint64_t*)0x7fff001fecc0 = v5694;

    // 0x1413ab4e0: mov qword ptr [rcx + rax], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x4;
    *(uint8_t*)0x7fff001ff009 = 0x3b;
    *(uint64_t*)0x7fff001ff008 = v6075;

    // 0x1413ab4f8: cmp r9, rax
    *(bytes<0>*)<sym> = t507;

    // 0x1413ab503: and eax, edi
    *(bytes<0>*)<sym> = t508;

    // 0x1413ab505: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t509;
    *(uint8_t*)0x7fff001fee1e = t510;
    *(uint8_t*)0x7fff001fee1d = t511;
    *(uint8_t*)0x7fff001fee1c = t512;
    *(uint8_t*)0x7fff001fee1b = t513;
    *(uint8_t*)0x7fff001fee1a = t514;
    *(uint8_t*)0x7fff001fee19 = t515;
    *(uint64_t*)0x7fff001fee18 = v6444;

    // 0x1413ab579: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t516;
    *(uint8_t*)0x7fff001fedde = t517;
    *(uint8_t*)0x7fff001feddd = t518;
    *(uint8_t*)0x7fff001feddc = t519;
    *(uint8_t*)0x7fff001feddb = t520;
    *(uint8_t*)0x7fff001fedda = t521;
    *(uint8_t*)0x7fff001fedd9 = t522;
    *(uint64_t*)0x7fff001fedd8 = v6573;

    // 0x1413ab5d1: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t523;
    *(uint8_t*)0x7fff001fede6 = t524;
    *(uint8_t*)0x7fff001fede5 = t525;
    *(uint8_t*)0x7fff001fede4 = t526;
    *(uint8_t*)0x7fff001fede3 = t527;
    *(uint8_t*)0x7fff001fede2 = t528;
    *(uint8_t*)0x7fff001fede1 = t529;
    *(uint64_t*)0x7fff001fede0 = v6682;

    // 0x1413ab69c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t530;
    *(uint8_t*)0x7fff001fee16 = t531;
    *(uint8_t*)0x7fff001fee15 = t532;
    *(uint8_t*)0x7fff001fee14 = t533;
    *(uint8_t*)0x7fff001fee13 = t534;
    *(uint8_t*)0x7fff001fee12 = t535;
    *(uint8_t*)0x7fff001fee11 = t536;
    *(uint64_t*)0x7fff001fee10 = v6906;

    // 0x1413ab6a4: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6354;

    // 0x1413ab702: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t537;
    *(uint8_t*)0x7fff001fedc6 = t538;
    *(uint8_t*)0x7fff001fedc5 = t539;
    *(uint8_t*)0x7fff001fedc4 = t540;
    *(uint8_t*)0x7fff001fedc3 = t541;
    *(uint8_t*)0x7fff001fedc2 = t542;
    *(uint8_t*)0x7fff001fedc1 = t543;
    *(uint64_t*)0x7fff001fedc0 = v7006;

    // 0x1413ab7a7: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7240;

    // 0x1413ab7e4: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7320;

    // 0x1413ab878: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t544;
    *(uint8_t*)0x7fff001fee0e = t545;
    *(uint8_t*)0x7fff001fee0d = t546;
    *(uint8_t*)0x7fff001fee0c = t547;
    *(uint8_t*)0x7fff001fee0b = t548;
    *(uint8_t*)0x7fff001fee0a = t549;
    *(uint8_t*)0x7fff001fee09 = t550;
    *(uint64_t*)0x7fff001fee08 = v7518;

    // 0x1413ab8ef: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x2;
    *(uint64_t*)0x7fff001fee20 = v7645;

    // 0x1413ab969: mov qword ptr [r9], rdx
    *(uint8_t*)0x7fff001fee47 = t551;
    *(uint8_t*)0x7fff001fee46 = t552;
    *(uint8_t*)0x7fff001fee45 = t553;
    *(uint8_t*)0x7fff001fee44 = t554;
    *(uint8_t*)0x7fff001fee43 = t555;
    *(uint8_t*)0x7fff001fee42 = t556;
    *(uint8_t*)0x7fff001fee41 = t557;
    *(uint64_t*)0x7fff001fee40 = v7822;

    // 0x1413ab96c: mov qword ptr [r9 + 8], r10
    *(uint64_t*)0x7fff001fee48 = v7199;

    // 0x1413ab970: mov qword ptr [r9 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t558;
    *(uint8_t*)0x7fff001fee76 = t559;
    *(uint8_t*)0x7fff001fee75 = t560;
    *(uint8_t*)0x7fff001fee74 = t561;
    *(uint8_t*)0x7fff001fee73 = t562;
    *(uint8_t*)0x7fff001fee72 = t563;
    *(uint8_t*)0x7fff001fee71 = t564;
    *(uint64_t*)0x7fff001fee70 = v7344;

    // 0x1413ab97b: mov qword ptr [r9 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t565;
    *(uint8_t*)0x7fff001fee8e = t566;
    *(uint8_t*)0x7fff001fee8d = t567;
    *(uint8_t*)0x7fff001fee8c = t568;
    *(uint8_t*)0x7fff001fee8b = t569;
    *(uint8_t*)0x7fff001fee8a = t570;
    *(uint8_t*)0x7fff001fee89 = t571;
    *(uint64_t*)0x7fff001fee88 = v7857;

    // 0x1413ab97f: mov qword ptr [r9 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t572;
    *(uint8_t*)0x7fff001feece = t573;
    *(uint8_t*)0x7fff001feecd = t574;
    *(uint8_t*)0x7fff001feecc = t575;
    *(uint8_t*)0x7fff001feecb = t576;
    *(uint8_t*)0x7fff001feeca = t577;
    *(uint8_t*)0x7fff001feec9 = t578;
    *(uint64_t*)0x7fff001feec8 = v7494;

    // 0x1413ab98a: mov qword ptr [r9 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t579;
    *(uint8_t*)0x7fff001fef2e = t580;
    *(uint8_t*)0x7fff001fef2d = t581;
    *(uint8_t*)0x7fff001fef2c = t582;
    *(uint8_t*)0x7fff001fef2b = t583;
    *(uint8_t*)0x7fff001fef2a = t584;
    *(uint8_t*)0x7fff001fef29 = t585;
    *(uint64_t*)0x7fff001fef28 = v7881;

    // 0x1413ab991: mov qword ptr [r9 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7785;

    // 0x1413ab99c: mov qword ptr [r9 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t586;
    *(uint8_t*)0x7fff001fef46 = t587;
    *(uint8_t*)0x7fff001fef45 = t588;
    *(uint8_t*)0x7fff001fef44 = t589;
    *(uint8_t*)0x7fff001fef43 = t590;
    *(uint8_t*)0x7fff001fef42 = t591;
    *(uint8_t*)0x7fff001fef41 = t592;
    *(uint64_t*)0x7fff001fef40 = v7905;

    // 0x1413ab9aa: mov qword ptr [r9 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7918;

    // 0x1413ab9bb: movzx eax, al
    *(bytes<0>*)<sym> = t593;
    *(bytes<0>*)<sym> = t594;

    // 0x1413ab9e2: mov qword ptr [r9 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t595;
    *(uint8_t*)0x7fff001fef66 = t596;
    *(uint8_t*)0x7fff001fef65 = t597;
    *(uint8_t*)0x7fff001fef64 = t598;
    *(uint8_t*)0x7fff001fef63 = t599;
    *(uint8_t*)0x7fff001fef62 = t600;
    *(uint8_t*)0x7fff001fef61 = t601;
    *(uint64_t*)0x7fff001fef60 = v7972;

    // 0x1413aba8e: mov qword ptr [r10 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8143;

    // 0x1413abaaa: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v8174;

    // 0x1413abb21: mov qword ptr [r10 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t602;
    *(uint8_t*)0x7fff001fef9e = t603;
    *(uint8_t*)0x7fff001fef9d = t604;
    *(uint8_t*)0x7fff001fef9c = t605;
    *(uint8_t*)0x7fff001fef9b = t606;
    *(uint8_t*)0x7fff001fef9a = t607;
    *(uint8_t*)0x7fff001fef99 = t608;
    *(uint64_t*)0x7fff001fef98 = v8325;

    // 0x1413abbdf: mov qword ptr [r10 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t609;
    *(uint8_t*)0x7fff001fefb6 = t610;
    *(uint8_t*)0x7fff001fefb5 = t611;
    *(uint8_t*)0x7fff001fefb4 = t612;
    *(uint8_t*)0x7fff001fefb3 = t613;
    *(uint8_t*)0x7fff001fefb2 = t614;
    *(uint8_t*)0x7fff001fefb1 = t615;
    *(uint64_t*)0x7fff001fefb0 = v8568;

    // 0x1413abc2d: mov qword ptr [r10 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t616;
    *(uint8_t*)0x7fff001fefde = t617;
    *(uint8_t*)0x7fff001fefdd = t618;
    *(uint8_t*)0x7fff001fefdc = t619;
    *(uint8_t*)0x7fff001fefdb = t620;
    *(uint8_t*)0x7fff001fefda = t621;
    *(uint8_t*)0x7fff001fefd9 = t622;
    *(uint64_t*)0x7fff001fefd8 = v8653;

    // 0x1404979a7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x79;
    *(uint64_t*)0x7fff001fee38 = 0x1404979ac;

    // 0x1404979b4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x79;
    *(uint64_t*)0x7fff001feff8 = 0x1404979b8;

    // 0x140043b16: push r15
    *(uint8_t*)0x7fff001feff7 = t623;
    *(uint8_t*)0x7fff001feff6 = t624;
    *(uint8_t*)0x7fff001feff5 = t625;
    *(uint8_t*)0x7fff001feff4 = t626;
    *(uint8_t*)0x7fff001feff3 = t627;
    *(uint8_t*)0x7fff001feff2 = t628;
    *(uint8_t*)0x7fff001feff1 = t629;
    *(uint64_t*)0x7fff001feff0 = v8906;

    // 0x140043b18: push r14
    *(uint8_t*)0x7fff001fefef = t630;
    *(uint8_t*)0x7fff001fefee = t631;
    *(uint8_t*)0x7fff001fefed = t632;
    *(uint8_t*)0x7fff001fefec = t633;
    *(uint8_t*)0x7fff001fefeb = t634;
    *(uint8_t*)0x7fff001fefea = t635;
    *(uint8_t*)0x7fff001fefe9 = t636;
    *(uint64_t*)0x7fff001fefe8 = v8882;

    // 0x140043b1a: push r13
    *(uint8_t*)0x7fff001fefe7 = t637;
    *(uint8_t*)0x7fff001fefe6 = t638;
    *(uint8_t*)0x7fff001fefe5 = t639;
    *(uint8_t*)0x7fff001fefe4 = t640;
    *(uint8_t*)0x7fff001fefe3 = t641;
    *(uint8_t*)0x7fff001fefe2 = t642;
    *(uint8_t*)0x7fff001fefe1 = t643;
    *(uint64_t*)0x7fff001fefe0 = v8904;

    // 0x140043b1c: push r12
    *(uint8_t*)0x7fff001fefdf = t644;
    *(uint8_t*)0x7fff001fefde = t645;
    *(uint8_t*)0x7fff001fefdd = t646;
    *(uint8_t*)0x7fff001fefdc = t647;
    *(uint8_t*)0x7fff001fefdb = t648;
    *(uint8_t*)0x7fff001fefda = t649;
    *(uint8_t*)0x7fff001fefd9 = t650;
    *(uint64_t*)0x7fff001fefd8 = v8880;

    // 0x140043b1e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t651;
    *(uint8_t*)0x7fff001fefd6 = t652;
    *(uint8_t*)0x7fff001fefd5 = t653;
    *(uint8_t*)0x7fff001fefd4 = t654;
    *(uint8_t*)0x7fff001fefd3 = t655;
    *(uint8_t*)0x7fff001fefd2 = t656;
    *(uint8_t*)0x7fff001fefd1 = t657;
    *(uint64_t*)0x7fff001fefd0 = v8890;

    // 0x140043b1f: push rdi
    *(uint8_t*)0x7fff001fefcf = t658;
    *(uint8_t*)0x7fff001fefce = t659;
    *(uint8_t*)0x7fff001fefcd = t660;
    *(uint8_t*)0x7fff001fefcc = t661;
    *(uint8_t*)0x7fff001fefcb = t662;
    *(uint8_t*)0x7fff001fefca = t663;
    *(uint8_t*)0x7fff001fefc9 = t664;
    *(uint64_t*)0x7fff001fefc8 = v8922;

    // 0x140043b20: push rbx
    *(uint8_t*)0x7fff001fefc7 = t665;
    *(uint8_t*)0x7fff001fefc6 = t666;
    *(uint8_t*)0x7fff001fefc5 = t667;
    *(uint8_t*)0x7fff001fefc4 = t668;
    *(uint8_t*)0x7fff001fefc3 = t669;
    *(uint8_t*)0x7fff001fefc2 = t670;
    *(uint8_t*)0x7fff001fefc1 = t671;
    *(uint64_t*)0x7fff001fefc0 = v8920;

    // 0x140043b28: movdqa xmmword ptr [rsp + 0x120], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x140043b32: movdqa xmmword ptr [rsp + 0x110], xmm9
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

    // 0x140043b3c: movdqa xmmword ptr [rsp + 0x100], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x140043b46: movdqa xmmword ptr [rsp + 0xf0], xmm7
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

    // 0x140043b4f: movdqa xmmword ptr [rsp + 0xe0], xmm6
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

    // 0x140043bbf: call 0x14027c200
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x4;
    *(uint8_t*)0x7fff001fee89 = 0x3b;
    *(uint64_t*)0x7fff001fee88 = 0x140043bc4;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = 0x59b5d3d50ed971c8;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = 0x59b5d3d50ed96ee8;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee87 = t672;
    *(uint8_t*)0x7fff001fee86 = t673;
    *(uint8_t*)0x7fff001fee85 = t674;
    *(uint8_t*)0x7fff001fee84 = t675;
    *(uint8_t*)0x7fff001fee83 = t676;
    *(uint8_t*)0x7fff001fee82 = t677;
    *(uint8_t*)0x7fff001fee81 = t678;
    *(uint64_t*)0x7fff001fee80 = v9137;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x1;
    *(uint8_t*)0x7fff001fee7b = 0x40;
    *(uint8_t*)0x7fff001fee7a = 0x27;
    *(uint8_t*)0x7fff001fee79 = 0xc3;
    *(uint64_t*)0x7fff001fee78 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee77 = 0x1;
    *(uint8_t*)0x7fff001fee76 = 0x1;
    *(uint8_t*)0x7fff001fee75 = 0x1;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x1;
    *(uint8_t*)0x7fff001fee72 = 0x1;
    *(uint8_t*)0x7fff001fee71 = 0x1;
    *(uint64_t*)0x7fff001fee70 = v9243;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee6f = 0x59;
    *(uint8_t*)0x7fff001fee6e = 0xb5;
    *(uint8_t*)0x7fff001fee6d = 0xd3;
    *(uint8_t*)0x7fff001fee6c = 0xd5;
    *(uint8_t*)0x7fff001fee6b = 0xe;
    *(uint8_t*)0x7fff001fee6a = 0xd9;
    *(uint8_t*)0x7fff001fee69 = 0x72;
    *(uint64_t*)0x7fff001fee68 = v9202;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v9245;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x7f;
    *(uint8_t*)0x7fff001fee5c = 0xff;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x1f;
    *(uint8_t*)0x7fff001fee59 = 0xee;
    *(uint64_t*)0x7fff001fee58 = v9218;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x7f;
    *(uint8_t*)0x7fff001fee54 = 0xff;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x1f;
    *(uint8_t*)0x7fff001fee51 = 0xee;
    *(uint64_t*)0x7fff001fee50 = v9239;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x27;
    *(uint8_t*)0x7fff001fee19 = 0xc3;
    *(uint64_t*)0x7fff001fee18 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9139;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x3;
    *(uint8_t*)0x7fff001fee01 = 0x6;
    *(uint32_t*)0x7fff001fee00 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee07 = 0x2;
    *(uint8_t*)0x7fff001fee06 = 0x10;
    *(uint8_t*)0x7fff001fee05 = 0x8;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee0b = 0x7f;
    *(uint8_t*)0x7fff001fee0a = 0xba;
    *(uint8_t*)0x7fff001fee09 = 0xe3;
    *(uint32_t*)0x7fff001fee08 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee0f = 0xbf;
    *(uint8_t*)0x7fff001fee0e = 0xeb;
    *(uint8_t*)0x7fff001fee0d = 0xfb;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint32_t*)0x7fff001fee0c = 0xbfebfbff;
```
