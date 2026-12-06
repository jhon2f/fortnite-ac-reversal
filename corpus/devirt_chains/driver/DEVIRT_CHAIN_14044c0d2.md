# Devirtualized pseudocode — chain driver_14044c0d2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044c0d2` |
| seed | `0xd7a0fa54bf41c849` |
| insns_emulated | `4000` |
| expected_insns | `1481` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9841cc8348e8fad4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1389 |
| raw mem_writes | 6538 |
| stmts after lifting | 3165 |
| constant-only writes before fold | 1927 |
| constant-only writes after fold  | 1927 |
| byte-stores coalesced | 160 |
| stmts killed by DCE | 1105 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.33 |

## Final register state (meta.final_regs)

```
   rax = 0x1aa2a1766816370
   rcx = 0x4d
   rdx = 0x1aa2a1766816370
   r12 = 0x7fff001ff030
   r13 = 0x1ffffffc0
   rsp = 0x7fff001fef88
   rip = 0x9841cc8348e8fad6
```

## CSE common sub-expressions

```
    t1 = (v3146 + v3049)
    t2 = (v3161 - v3153)
    t3 = (v3171 + v3163)
    t4 = concat(v1055, v1053, v1051, v1049, v1047, v1045, v1043, v1041)
    t5 = zext<?>(v3312)
    t6 = zext<?>(v3315)
    t7 = (v3323 >> 0x1c)
    t8 = concat(0x0, ((v3352 == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v3360)
   t10 = (v3369 << 0x1c)
   t11 = (v3316 | v3371)
   t12 = (v3385 >> 0x38)
   t13 = concat(0x622355515f455d, ((v3399 == 1) ? 0x1 : 0x0))
   t14 = concat(0x0, (((v3352 == 1) ? 0x1 : 0x0) & ((v3399 == 1) ? 0x1 : 0x0)))
   t15 = concat(0x0, ((((v3352 == 1) ? 0x1 : 0x0) & ((v3399 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3387)))
   t16 = (v3418 & v3378)
   t17 = zext<?>(v3428)
   t18 = (v3429 << 0x38)
   t19 = (v3420 | v3431)
   t20 = (0xc + v3310)
   t21 = (v3447 & v3445)
   t22 = (v3456 >> 0x23)
   t23 = zext<?>(v3475)
   t24 = (v3486 ^ v3484)
   t25 = (v3488 * v3484)
   t26 = (v3499 >> 0x3c)
   t27 = (v3508 >> 0x20)
   t28 = (v3510 >> (zext<64>(extract<7:0>(v3501)) & 0x3f))
   t29 = (v3476 << 0x23)
   t30 = (v3524 | v3449)
   t31 = (v3517 ^ v3495)
   t32 = (v3538 * v3484)
   t33 = (v3551 ^ v3549)
   t34 = (v3553 * v3549)
   t35 = (v3564 >> 0x3c)
   t36 = (v3573 >> 0x20)
   t37 = (v3575 >> (zext<64>(extract<7:0>(v3566)) & 0x3f))
   t38 = (v3582 ^ v3560)
   t39 = (v3589 * v3549)
   t40 = (v3545 ^ v3596)
   t41 = (v3611 ^ v3609)
   t42 = (v3626 * v3609)
   t43 = (v3637 >> 0x3c)
   t44 = (v3646 >> 0x20)
   t45 = (v3648 >> (zext<64>(extract<7:0>(v3639)) & 0x3f))
   t46 = (v3662 ^ v3600)
   t47 = (v3655 ^ v3633)
   t48 = (v3684 * v3609)
   t49 = (v3691 ^ v3607)
   t50 = (v3713 ^ v3695)
   t51 = (v3733 - v3531)
   t52 = (v3715 | v3671)
   t53 = concat(0x0, ((v3755 == 1) ? 0x1 : 0x0))
   t54 = (v3761 ^ v3759)
   t55 = (v3763 * v3759)
   t56 = (v3774 >> 0x3c)
   t57 = (v3783 >> 0x20)
   t58 = (v3785 >> (zext<64>(extract<7:0>(v3776)) & 0x3f))
   t59 = (v3792 ^ v3770)
   t60 = (v3799 * v3759)
   t61 = (v3806 ^ v3607)
   t62 = (v3817 ^ v3810)
   t63 = concat(0x0, ((v3824 == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v3841)
   t65 = (v3735 * v3842)
   t66 = (v3531 - v3438)
   t67 = (v3864 + v3860)
   t68 = (v3886 - v3438)
   t69 = (v3888 - v3880)
   t70 = (v3880 + v3438)
   t71 = zext<?>(v6268)
   t72 = (v6289 ^ v6287)
   t73 = (v6291 * v6287)
   t74 = (v6302 >> 0x3c)
   t75 = (v6311 >> 0x20)
   t76 = (v6313 >> (zext<64>(extract<7:0>(v6304)) & 0x3f))
   t77 = (v6320 ^ v6298)
   t78 = (v6327 * v6287)
   t79 = (v6334 ^ v3607)
   t80 = (v6338 - v6351)
   t81 = (v6367 + v6359)
   t82 = (v6369 * v6269)
   t83 = (v6385 ^ v6381)
   t84 = (v6387 * v6381)
   t85 = (v6398 >> 0x3c)
   t86 = (v6407 >> 0x20)
   t87 = (v6409 >> (zext<64>(extract<7:0>(v6400)) & 0x3f))
   t88 = (v6377 + v6351)
   t89 = (v6416 ^ v6394)
   t90 = (v6431 * v6381)
   t91 = (v6444 ^ v6442)
   t92 = (v6446 * v6442)
   t93 = (v6457 >> 0x3c)
   t94 = (v6466 >> 0x20)
   t95 = (v6468 >> (zext<64>(extract<7:0>(v6459)) & 0x3f))
   t96 = (v6475 ^ v6453)
   t97 = (v6482 * v6442)
   t98 = (v6504 - v6423)
   t99 = (v6489 ^ v6438)
  t100 = concat(0x0, ((v6553 == 1) ? 0x1 : 0x0))
  t101 = (v6572 ^ v6568)
  t102 = (v6574 * v6568)
  t103 = (v6585 >> 0x3c)
  t104 = (v6594 >> 0x20)
  t105 = (v6596 >> (zext<64>(extract<7:0>(v6587)) & 0x3f))
  t106 = (v6603 ^ v6581)
  t107 = (v6610 * v6568)
  t108 = (v6617 ^ v6438)
  t109 = concat(0xe94edab5c6a268, ((v6636 == 1) ? 0x1 : 0x0))
  t110 = (v6646 ^ v6644)
  t111 = (v6648 * v6644)
  t112 = (v6659 >> 0x3c)
  t113 = (v6668 >> 0x20)
  t114 = (v6670 >> (zext<64>(extract<7:0>(v6661)) & 0x3f))
  t115 = (v6677 ^ v6655)
  t116 = (v6684 * v6644)
  t117 = concat(0x0, (((v6553 == 1) ? 0x1 : 0x0) & ((v6636 == 1) ? 0x1 : 0x0)))
  t118 = (v6691 ^ v6438)
  t119 = concat(0x0, ((v6731 == 1) ? 0x1 : 0x0))
  t120 = (v6744 ^ v6742)
  t121 = (v6746 * v6742)
  t122 = (v6757 >> 0x3c)
  t123 = (v6766 >> 0x20)
  t124 = (v6768 >> (zext<64>(extract<7:0>(v6759)) & 0x3f))
  t125 = (v6775 ^ v6753)
  t126 = (v6782 * v6742)
  t127 = (v6789 ^ v6438)
  t128 = (v6813 - v6811)
  t129 = (v6863 + v6815)
  t130 = -(v6811)
  t131 = (v6937 + v6927)
  t132 = (v6423 + v2792)
  t133 = (v6977 + v6969)
  t134 = (v7041 - v7043)
  t135 = (v7045 + v7032)
  t136 = (v7061 + v7053)
  t137 = (v7084 | v5908)
  t138 = (v7063 * v7102)
  t139 = (v7115 - v7043)
  t140 = (v7124 - v7109)
  t141 = (v7140 + v7132)
  t142 = (v7043 + v7156)
  t143 = -(v7156)
  t144 = (v7243 - v7245)
  t145 = (v7247 * v7102)
  t146 = (v7280 - v7245)
  t147 = (v7289 - v7255)
  t148 = (v7287 + v7311)
  t149 = -(v7311)
  t150 = (v7397 | v3715)
  t151 = (v7399 | v3664)
  t152 = concat(0x0, ((v7420 == 0) ? 0x1 : 0x0))
  t153 = zext<?>(v7474)
  t154 = zext<?>(v7477)
  t155 = (v7389 * v7494)
  t156 = (v7512 + v7235)
  t157 = (v7580 * v7573)
  t158 = (v7586 + v7582)
  t159 = (v7588 * v2997)
  t160 = (v7651 - v7649)
  t161 = (v7653 + v7642)
  t162 = (v7669 - v7649)
  t163 = (v7671 * v7102)
  t164 = (v7661 - v7679)
  t165 = (v7691 + v7683)
  t166 = (v7649 + v7707)
  t167 = -(v7707)
  t168 = (v7806 * v7102)
  t169 = -(v7816)
  t170 = -(v7867)
  t171 = (v7903 + v7859)
  t172 = (v9231 + v8033)
  t173 = (v9268 - v9261)
  t174 = (v9278 + v9270)
  t175 = (v9280 * v7494)
  t176 = (v9294 + v9288)
  t177 = (v9356 * v9314)
  t178 = (v9369 - v9376)
  t179 = (v9386 + v9378)
  t180 = concat(extract<63:8>(v9249), 0x1)
  t181 = zext<?>(v9555)
  t182 = (v9556 * v9388)
  t183 = (v9569 - v9376)
  t184 = (v9573 - v9563)
  t185 = (v9571 + v9593)
  t186 = -(v9593)
  t187 = zext<?>(v9682)
  t188 = concat(extract<63:8>(v9683), 0x0)
  t189 = (v9930 * v9932)
  t190 = zext<?>(v9976)
  t191 = (v9979 * v9932)
  t192 = (v9977 + v9985)
  t193 = (v10009 - v10005)
  t194 = (v10017 * v7084)
  t195 = (v10048 + v9985)
  t196 = (v9932 * v9956)
  t197 = (v9964 + v10005)
  t198 = (v10055 - v10005)
  t199 = -(v10005)
  t200 = (v10083 + v10063)
  t201 = (v10067 + v10025)
  t202 = (v10075 - v10025)
  t203 = (v10091 - v10025)
  t204 = (v10194 + v10186)
  t205 = (v10455 + v7011)
  t206 = (v10527 * v10637)
  t207 = (v10643 >> 0x20)
  t208 = (v10652 >> 0x3c)
  t209 = (v10645 >> (zext<64>(extract<7:0>(v10654)) & 0x3f))
  t210 = (v10661 ^ v10639)
  t211 = (v10668 * v10637)
  t212 = (v10675 ^ v10631)
  t213 = (v10686 * v10679)
  t214 = (v10692 ^ v10631)
  t215 = (v10694 ^ v10688)
  t216 = zext<?>(v10708)
  t217 = zext<?>(v10711)
  t218 = (v10701 >> 0x7)
  t219 = (v10726 * v10679)
  t220 = (v10732 - v10728)
  t221 = extract<63:56>(v2048)
  t222 = extract<55:48>(v2048)
  t223 = extract<47:40>(v2048)
  t224 = extract<39:32>(v2048)
  t225 = extract<31:24>(v2048)
  t226 = extract<23:16>(v2048)
  t227 = extract<15:8>(v2048)
  t228 = extract<63:56>(v2050)
  t229 = extract<55:48>(v2050)
  t230 = extract<47:40>(v2050)
  t231 = extract<39:32>(v2050)
  t232 = extract<31:24>(v2050)
  t233 = extract<23:16>(v2050)
  t234 = extract<15:8>(v2050)
  t235 = extract<63:56>(v2054)
  t236 = extract<55:48>(v2054)
  t237 = extract<47:40>(v2054)
  t238 = extract<39:32>(v2054)
  t239 = extract<31:24>(v2054)
  t240 = extract<23:16>(v2054)
  t241 = extract<15:8>(v2054)
  t242 = extract<63:56>(v2058)
  t243 = extract<55:48>(v2058)
  t244 = extract<47:40>(v2058)
  t245 = extract<39:32>(v2058)
  t246 = extract<31:24>(v2058)
  t247 = extract<23:16>(v2058)
  t248 = extract<15:8>(v2058)
  t249 = extract<63:56>(v2056)
  t250 = extract<55:48>(v2056)
  t251 = extract<47:40>(v2056)
  t252 = extract<39:32>(v2056)
  t253 = extract<31:24>(v2056)
  t254 = extract<23:16>(v2056)
  t255 = extract<15:8>(v2056)
  t256 = extract<63:56>(v2051)
  t257 = extract<55:48>(v2051)
  t258 = extract<47:40>(v2051)
  t259 = extract<39:32>(v2051)
  t260 = extract<31:24>(v2051)
  t261 = extract<23:16>(v2051)
  t262 = extract<15:8>(v2051)
  t263 = extract<63:56>(v2053)
  t264 = extract<55:48>(v2053)
  t265 = extract<47:40>(v2053)
  t266 = extract<39:32>(v2053)
  t267 = extract<31:24>(v2053)
  t268 = extract<23:16>(v2053)
  t269 = extract<15:8>(v2053)
  t270 = extract<63:56>(v2055)
  t271 = extract<55:48>(v2055)
  t272 = extract<47:40>(v2055)
  t273 = extract<39:32>(v2055)
  t274 = extract<31:24>(v2055)
  t275 = extract<23:16>(v2055)
  t276 = extract<15:8>(v2055)
  t277 = extract<63:56>(v2057)
  t278 = extract<55:48>(v2057)
  t279 = extract<47:40>(v2057)
  t280 = extract<39:32>(v2057)
  t281 = extract<31:24>(v2057)
  t282 = extract<23:16>(v2057)
  t283 = extract<15:8>(v2057)
  t284 = extract<63:56>(v2403)
  t285 = extract<55:48>(v2403)
  t286 = extract<47:40>(v2403)
  t287 = extract<39:32>(v2403)
  t288 = extract<31:24>(v2403)
  t289 = extract<23:16>(v2403)
  t290 = extract<15:8>(v2403)
  t291 = extract<63:56>(v2059)
  t292 = extract<55:48>(v2059)
  t293 = extract<47:40>(v2059)
  t294 = extract<39:32>(v2059)
  t295 = extract<31:24>(v2059)
  t296 = extract<23:16>(v2059)
  t297 = extract<15:8>(v2059)
  t298 = extract<63:56>(v2049)
  t299 = extract<55:48>(v2049)
  t300 = extract<47:40>(v2049)
  t301 = extract<39:32>(v2049)
  t302 = extract<31:24>(v2049)
  t303 = extract<23:16>(v2049)
  t304 = extract<15:8>(v2049)
  t305 = extract<63:56>(v2805)
  t306 = extract<55:48>(v2805)
  t307 = extract<47:40>(v2805)
  t308 = extract<39:32>(v2805)
  t309 = extract<31:24>(v2805)
  t310 = extract<23:16>(v2805)
  t311 = extract<15:8>(v2805)
  t312 = extract<63:56>(v2997)
  t313 = extract<55:48>(v2997)
  t314 = extract<47:40>(v2997)
  t315 = extract<39:32>(v2997)
  t316 = extract<31:24>(v2997)
  t317 = extract<23:16>(v2997)
  t318 = extract<15:8>(v2997)
  t319 = extract<63:56>(v3023)
  t320 = extract<55:48>(v3023)
  t321 = extract<47:40>(v3023)
  t322 = extract<39:32>(v3023)
  t323 = extract<31:24>(v3023)
  t324 = extract<23:16>(v3023)
  t325 = extract<15:8>(v3023)
  t326 = extract<63:56>(v3049)
  t327 = extract<55:48>(v3049)
  t328 = extract<47:40>(v3049)
  t329 = extract<39:32>(v3049)
  t330 = extract<31:24>(v3049)
  t331 = extract<23:16>(v3049)
  t332 = extract<15:8>(v3049)
  t333 = extract<63:56>(v3062)
  t334 = extract<55:48>(v3062)
  t335 = extract<47:40>(v3062)
  t336 = extract<39:32>(v3062)
  t337 = extract<31:24>(v3062)
  t338 = extract<23:16>(v3062)
  t339 = extract<15:8>(v3062)
  t340 = extract<63:56>(v3075)
  t341 = extract<55:48>(v3075)
  t342 = extract<47:40>(v3075)
  t343 = extract<39:32>(v3075)
  t344 = extract<31:24>(v3075)
  t345 = extract<23:16>(v3075)
  t346 = extract<15:8>(v3075)
  t347 = extract<63:56>(v3088)
  t348 = extract<55:48>(v3088)
  t349 = extract<47:40>(v3088)
  t350 = extract<39:32>(v3088)
  t351 = extract<31:24>(v3088)
  t352 = extract<23:16>(v3088)
  t353 = extract<15:8>(v3088)
  t354 = extract<63:56>(v3127)
  t355 = extract<55:48>(v3127)
  t356 = extract<47:40>(v3127)
  t357 = extract<39:32>(v3127)
  t358 = extract<31:24>(v3127)
  t359 = extract<23:16>(v3127)
  t360 = extract<15:8>(v3127)
  t361 = extract<31:0>((0x1c + v2973))
  t362 = (v3312 & 0xfffffff)
  t363 = extract<63:56>(v2973)
  t364 = extract<55:48>(v2973)
  t365 = extract<47:40>(v2973)
  t366 = extract<39:32>(v2973)
  t367 = extract<31:24>(v2973)
  t368 = extract<23:16>(v2973)
  t369 = extract<15:8>(v2973)
  t370 = (v3315 - 0x1c)
  t371 = (extract<31:0>(v3336) + extract<31:0>(v3358))
  t372 = (v3360 & 0xfffffff)
  t373 = ((((v3352 == 1) ? 0x1 : 0x0) & ((v3399 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3387))
  t374 = zext<?>(v3427)
  t375 = (v3449 - 0xc)
  t376 = (extract<31:0>(v3460) + zext<?>(v3469))
  t377 = extract<63:56>(v3664)
  t378 = extract<55:48>(v3664)
  t379 = extract<47:40>(v3664)
  t380 = extract<39:32>(v3664)
  t381 = extract<31:24>(v3664)
  t382 = extract<23:16>(v3664)
  t383 = extract<15:8>(v3664)
  t384 = extract<63:56>(v3607)
  t385 = extract<55:48>(v3607)
  t386 = extract<47:40>(v3607)
  t387 = extract<39:32>(v3607)
  t388 = extract<31:24>(v3607)
  t389 = extract<23:16>(v3607)
  t390 = extract<15:8>(v3607)
  t391 = extract<63:56>(v3715)
  t392 = extract<55:48>(v3715)
  t393 = extract<47:40>(v3715)
  t394 = extract<39:32>(v3715)
  t395 = extract<31:24>(v3715)
  t396 = extract<23:16>(v3715)
  t397 = extract<15:8>(v3715)
  t398 = extract<63:56>(v3819)
  t399 = extract<55:48>(v3819)
  t400 = extract<47:40>(v3819)
  t401 = extract<39:32>(v3819)
  t402 = extract<31:24>(v3819)
  t403 = extract<23:16>(v3819)
  t404 = extract<15:8>(v3819)
  t405 = (extract<31:0>(v3839) & extract<31:0>(v3757))
  t406 = extract<63:56>(v3842)
  t407 = extract<55:48>(v3842)
  t408 = extract<47:40>(v3842)
  t409 = extract<39:32>(v3842)
  t410 = extract<31:24>(v3841)
  t411 = extract<23:16>(v3841)
  t412 = extract<15:8>(v3841)
  t413 = (v3841 & 0x1)
  t414 = extract<63:56>(v6269)
  t415 = extract<55:48>(v6269)
  t416 = extract<47:40>(v6269)
  t417 = extract<39:32>(v6269)
  t418 = extract<31:24>(v6268)
  t419 = extract<23:16>(v6268)
  t420 = extract<15:8>(v6268)
  t421 = (v6531 - v6538)
  t422 = (v6621 - v6628)
  t423 = ((v6636 == 1) ? 0x1 : 0x0)
  t424 = (v6709 - v6716)
  t425 = ((v6731 == 1) ? 0x1 : 0x0)
  t426 = extract<31:0>(v6733)
  t427 = extract<63:56>(v6793)
  t428 = extract<55:48>(v6793)
  t429 = extract<47:40>(v6793)
  t430 = extract<39:32>(v6793)
  t431 = extract<31:24>(v6793)
  t432 = extract<23:16>(v6793)
  t433 = extract<15:8>(v6793)
  t434 = extract<63:56>(v7011)
  t435 = extract<55:48>(v7011)
  t436 = extract<47:40>(v7011)
  t437 = extract<39:32>(v7011)
  t438 = extract<31:24>(v7011)
  t439 = extract<23:16>(v7011)
  t440 = extract<15:8>(v7011)
  t441 = extract<63:56>(v7084)
  t442 = extract<55:48>(v7084)
  t443 = extract<47:40>(v7084)
  t444 = extract<39:32>(v7084)
  t445 = extract<63:56>(v7195)
  t446 = extract<55:48>(v7195)
  t447 = extract<47:40>(v7195)
  t448 = extract<39:32>(v7195)
  t449 = extract<31:24>(v7195)
  t450 = extract<23:16>(v7195)
  t451 = extract<15:8>(v7195)
  t452 = extract<63:56>(v7350)
  t453 = extract<55:48>(v7350)
  t454 = extract<47:40>(v7350)
  t455 = extract<39:32>(v7350)
  t456 = extract<31:24>(v7350)
  t457 = extract<23:16>(v7350)
  t458 = extract<15:8>(v7350)
  t459 = ((v7420 == 0) ? 0x1 : 0x0)
  t460 = zext<?>(v7473)
  t461 = (v7474 & 0xe4)
  t462 = extract<63:56>(v7494)
  t463 = extract<55:48>(v7494)
  t464 = extract<47:40>(v7494)
  t465 = extract<39:32>(v7494)
  t466 = extract<31:24>(v7477)
  t467 = extract<23:16>(v7477)
  t468 = extract<15:8>(v7477)
  t469 = extract<63:56>(v7516)
  t470 = extract<55:48>(v7516)
  t471 = extract<47:40>(v7516)
  t472 = extract<39:32>(v7516)
  t473 = extract<31:24>(v7516)
  t474 = extract<23:16>(v7516)
  t475 = extract<15:8>(v7516)
  t476 = extract<63:56>(v7596)
  t477 = extract<55:48>(v7596)
  t478 = extract<47:40>(v7596)
  t479 = extract<39:32>(v7596)
  t480 = extract<31:24>(v7596)
  t481 = extract<23:16>(v7596)
  t482 = extract<15:8>(v7596)
  t483 = extract<63:56>(v7735)
  t484 = extract<55:48>(v7735)
  t485 = extract<47:40>(v7735)
  t486 = extract<39:32>(v7735)
  t487 = extract<31:24>(v7735)
  t488 = extract<23:16>(v7735)
  t489 = extract<15:8>(v7735)
  t490 = extract<63:56>(v7972)
  t491 = extract<55:48>(v7972)
  t492 = extract<47:40>(v7972)
  t493 = extract<39:32>(v7972)
  t494 = extract<31:24>(v7972)
  t495 = extract<23:16>(v7972)
  t496 = extract<15:8>(v7972)
  t497 = extract<63:56>(v8033)
  t498 = extract<55:48>(v8033)
  t499 = extract<47:40>(v8033)
  t500 = extract<39:32>(v8033)
  t501 = extract<31:24>(v8033)
  t502 = extract<23:16>(v8033)
  t503 = extract<15:8>(v8033)
  t504 = extract<63:56>(v9422)
  t505 = extract<55:48>(v9422)
  t506 = extract<47:40>(v9422)
  t507 = extract<39:32>(v9422)
  t508 = extract<31:24>(v9422)
  t509 = extract<23:16>(v9422)
  t510 = extract<15:8>(v9422)
  t511 = extract<63:56>(v9435)
  t512 = extract<55:48>(v9435)
  t513 = extract<47:40>(v9435)
  t514 = extract<39:32>(v9435)
  t515 = extract<31:24>(v9435)
  t516 = extract<23:16>(v9435)
  t517 = extract<15:8>(v9435)
  t518 = extract<63:56>(v9448)
  t519 = extract<55:48>(v9448)
  t520 = extract<47:40>(v9448)
  t521 = extract<39:32>(v9448)
  t522 = extract<31:24>(v9448)
  t523 = extract<23:16>(v9448)
  t524 = extract<15:8>(v9448)
  t525 = extract<63:56>(v9461)
  t526 = extract<55:48>(v9461)
  t527 = extract<47:40>(v9461)
  t528 = extract<39:32>(v9461)
  t529 = extract<31:24>(v9461)
  t530 = extract<23:16>(v9461)
  t531 = extract<15:8>(v9461)
  t532 = extract<63:56>(v9474)
  t533 = extract<55:48>(v9474)
  t534 = extract<47:40>(v9474)
  t535 = extract<39:32>(v9474)
  t536 = extract<31:24>(v9474)
  t537 = extract<23:16>(v9474)
  t538 = extract<15:8>(v9474)
  t539 = extract<63:56>(v9500)
  t540 = extract<55:48>(v9500)
  t541 = extract<47:40>(v9500)
  t542 = extract<39:32>(v9500)
  t543 = extract<31:24>(v9500)
  t544 = extract<23:16>(v9500)
  t545 = extract<15:8>(v9500)
  t546 = extract<63:56>(v9249)
  t547 = extract<55:48>(v9249)
  t548 = extract<47:40>(v9249)
  t549 = extract<39:32>(v9249)
  t550 = extract<31:24>(v9249)
  t551 = extract<23:16>(v9249)
  t552 = extract<15:8>(v9249)
  t553 = extract<63:56>(v9302)
  t554 = extract<55:48>(v9302)
  t555 = extract<47:40>(v9302)
  t556 = extract<39:32>(v9302)
  t557 = extract<31:24>(v9302)
  t558 = extract<23:16>(v9302)
  t559 = extract<15:8>(v9302)
  t560 = (0x1 | v6268)
  t561 = extract<63:56>(v9405)
  t562 = extract<55:48>(v9405)
  t563 = extract<47:40>(v9405)
  t564 = extract<39:32>(v9405)
  t565 = extract<31:24>(v9405)
  t566 = extract<23:16>(v9405)
  t567 = extract<15:8>(v9405)
  t568 = extract<63:56>(v9621)
  t569 = extract<55:48>(v9621)
  t570 = extract<47:40>(v9621)
  t571 = extract<39:32>(v9621)
  t572 = extract<31:24>(v9621)
  t573 = extract<23:16>(v9621)
  t574 = extract<15:8>(v9621)
  t575 = extract<31:0>(v3075)
  t576 = extract<63:56>(v10149)
  t577 = extract<55:48>(v10149)
  t578 = extract<47:40>(v10149)
  t579 = extract<39:32>(v10149)
  t580 = extract<31:24>(v10149)
  t581 = extract<23:16>(v10149)
  t582 = extract<15:8>(v10149)
  t583 = extract<63:56>(v10509)
  t584 = extract<55:48>(v10509)
  t585 = extract<47:40>(v10509)
  t586 = extract<39:32>(v10509)
  t587 = extract<31:24>(v10509)
  t588 = extract<23:16>(v10509)
  t589 = extract<15:8>(v10509)
  t590 = extract<63:56>(v10517)
  t591 = extract<55:48>(v10517)
  t592 = extract<47:40>(v10517)
  t593 = extract<39:32>(v10517)
  t594 = extract<31:24>(v10517)
  t595 = extract<23:16>(v10517)
  t596 = extract<15:8>(v10517)
  t597 = extract<63:56>(v10549)
  t598 = extract<55:48>(v10549)
  t599 = extract<47:40>(v10549)
  t600 = extract<39:32>(v10549)
  t601 = extract<31:24>(v10549)
  t602 = extract<23:16>(v10549)
  t603 = extract<15:8>(v10549)
  t604 = extract<63:56>(v10547)
  t605 = extract<55:48>(v10547)
  t606 = extract<47:40>(v10547)
  t607 = extract<39:32>(v10547)
  t608 = extract<31:24>(v10547)
  t609 = extract<23:16>(v10547)
  t610 = extract<15:8>(v10547)
  t611 = extract<31:0>(v10701)
  t612 = (v10708 & 0x7f)
  t613 = extract<31:24>(v10553)
  t614 = extract<23:16>(v10553)
  t615 = extract<15:8>(v10553)
  t616 = extract<31:0>(v10553)
  t617 = extract<7:0>(v10719)
  t618 = (0x2 * extract<7:0>(v10719))
  t619 = (0x3 * extract<7:0>(v10719))
  t620 = (0x4 * extract<7:0>(v10719))
  t621 = (0x5 * extract<7:0>(v10719))
  t622 = (0x6 * extract<7:0>(v10719))
  t623 = (0x7 * extract<7:0>(v10719))
  t624 = (0x8 * extract<7:0>(v10719))
  t625 = (0x9 * extract<7:0>(v10719))
  t626 = (0xa * extract<7:0>(v10719))
  t627 = (0xb * extract<7:0>(v10719))
  t628 = (0xc * extract<7:0>(v10719))
  t629 = (0xd * extract<7:0>(v10719))
  t630 = (0xe * extract<7:0>(v10719))
  t631 = (0xf * extract<7:0>(v10719))
  t632 = (0x10 * extract<7:0>(v10719))
  t633 = (0x11 * extract<7:0>(v10719))
  t634 = (0x12 * extract<7:0>(v10719))
  t635 = (0x13 * extract<7:0>(v10719))
  t636 = (0x14 * extract<7:0>(v10719))
  t637 = (0x15 * extract<7:0>(v10719))
  t638 = (0x16 * extract<7:0>(v10719))
  t639 = (0x17 * extract<7:0>(v10719))
  t640 = (0x18 * extract<7:0>(v10719))
  t641 = (0x19 * extract<7:0>(v10719))
  t642 = (0x1a * extract<7:0>(v10719))
  t643 = (0x1b * extract<7:0>(v10719))
  t644 = (0x1c * extract<7:0>(v10719))
  t645 = (0x1d * extract<7:0>(v10719))
  t646 = (0x1e * extract<7:0>(v10719))
  t647 = (0x1f * extract<7:0>(v10719))
  t648 = (0x20 * extract<7:0>(v10719))
  t649 = (0x21 * extract<7:0>(v10719))
  t650 = (0x22 * extract<7:0>(v10719))
  t651 = (0x23 * extract<7:0>(v10719))
  t652 = (0x24 * extract<7:0>(v10719))
  t653 = (0x25 * extract<7:0>(v10719))
  t654 = (0x26 * extract<7:0>(v10719))
  t655 = (0x27 * extract<7:0>(v10719))
  t656 = (0x28 * extract<7:0>(v10719))
  t657 = (0x29 * extract<7:0>(v10719))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14003e1fa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1409cc3d8: mov rbp, rsp
    rbp = v2770;

    // 0x1409cc3e2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1409cc3ed: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1409cc3f6: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1409cc3fe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1409cc429: mov r8, rdx
    r8 = v2853;

    // 0x1409cc445: mov r13, rdx
    r13 = v2885;

    // 0x1409cc472: mov rcx, rdi
    rcx = v2928;

    // 0x1409cc475: mov r10, rdi
    r10 = v2928;

    // 0x1409cc478: mov rdi, rsi
    rdi = v2818;

    // 0x1409cc492: mov r11, qword ptr [r12 + 0x30]
    r11 = v2050;

    // 0x1409cc497: imul rsi, rdx
    rsi = v2965;

    // 0x1409cc4a6: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1409cc4b5: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1409cc4c4: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1409cc4d3: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1409cc4df: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x1409cc4ee: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1409cc4fd: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1409cc50c: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1409cc539: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1409cc562: add rcx, rsi
    rcx = t1;

    // 0x1409cc565: mov rsi, r10
    rsi = v2932;

    // 0x1409cc568: sub rsi, rcx
    rsi = t2;

    // 0x1409cc575: add rdi, rsi
    rdi = t3;

    // 0x1409cc578: mov rsi, r8
    rsi = v2855;

    // 0x1409cc57b: or rsi, r13
    rsi = v2887;

    // 0x1409cc582: add rdi, rcx
    rdi = v3153;

    // 0x1409cc5a8: mov r10, r9
    r10 = v2995;

    // 0x1409cc5e9: mov r10, qword ptr [r9 + rcx]
    r10 = t4;

    // 0x1409cc5ed: lea ecx, [r11 + 0x1c]
    rcx = t5;

    // 0x1409cc5f1: and ecx, 0xfffffff
    rcx = t6;

    // 0x1409cc5f7: mov rdi, r11
    rdi = v2973;

    // 0x1409cc601: shr rdi, 0x1c
    rdi = t7;

    // 0x1409cc60a: setb sil
    rsi = t8;

    // 0x1409cc60e: add edi, esi
    rdi = t9;

    // 0x1409cc610: mov r9, rdi
    r9 = v3361;

    // 0x1409cc613: shl r9, 0x1c
    r9 = t10;

    // 0x1409cc617: or rcx, r9
    rcx = t11;

    // 0x1409cc61a: mov r9, r11
    r9 = v2973;

    // 0x1409cc61d: shr r9, 0x38
    r9 = t12;

    // 0x1409cc627: sete bl
    rbx = t13;

    // 0x1409cc62a: and sil, bl
    rsi = t14;

    // 0x1409cc62d: add sil, r9b
    rsi = t15;

    // 0x1409cc63a: and rdi, rcx
    rdi = t16;

    // 0x1409cc63d: movzx ecx, sil
    rcx = t17;

    // 0x1409cc641: shl rcx, 0x38
    rcx = t18;

    // 0x1409cc645: or rdi, rcx
    rdi = t19;

    // 0x1409cc648: lea rcx, [r10 + 0xc]
    rcx = t20;

    // 0x1409cc656: and rsi, rcx
    rsi = t21;

    // 0x1409cc659: mov r9, r10
    r9 = v3310;

    // 0x1409cc65c: mov r14, r10
    r14 = v3310;

    // 0x1409cc65f: shr r9, 0x23
    r9 = t22;

    // 0x1409cc667: adc r9d, 0
    r9 = t23;

    // 0x1409cc675: mov rbx, r10
    rbx = v3310;

    // 0x1409cc678: xor rbx, r11
    rbx = t24;

    // 0x1409cc67b: imul rbx, r11
    rbx = t25;

    // 0x1409cc67f: mov rcx, rbx
    rcx = v3495;

    // 0x1409cc682: shr rcx, 0x3c
    rcx = t26;

    // 0x1409cc686: mov r10, rbx
    r10 = v3495;

    // 0x1409cc689: shr r10, 0x20
    r10 = t27;

    // 0x1409cc68d: shr r10, cl
    r10 = t28;

    // 0x1409cc690: shl r9, 0x23
    r9 = t29;

    // 0x1409cc694: or r9, rsi
    r9 = t30;

    // 0x1409cc697: xor r10, rbx
    r10 = t31;

    // 0x1409cc69a: imul r10, r11
    r10 = t32;

    // 0x1409cc6a8: mov rbx, r14
    rbx = v3458;

    // 0x1409cc6ab: xor rbx, r11
    rbx = t33;

    // 0x1409cc6ae: imul rbx, r11
    rbx = t34;

    // 0x1409cc6b2: mov rcx, rbx
    rcx = v3560;

    // 0x1409cc6b5: shr rcx, 0x3c
    rcx = t35;

    // 0x1409cc6b9: mov rsi, rbx
    rsi = v3560;

    // 0x1409cc6bc: shr rsi, 0x20
    rsi = t36;

    // 0x1409cc6c0: shr rsi, cl
    rsi = t37;

    // 0x1409cc6c3: xor rsi, rbx
    rsi = t38;

    // 0x1409cc6c6: imul rsi, r11
    rsi = t39;

    // 0x1409cc6ca: xor r10, rsi
    r10 = t40;

    // 0x1409cc6cd: mov r8, rsi
    r8 = v3596;

    // 0x1409cc6da: mov rbx, r14
    rbx = v3458;

    // 0x1409cc6dd: mov rsi, r14
    rsi = v3458;

    // 0x1409cc6e4: xor rbx, r11
    rbx = t41;

    // 0x1409cc6e7: imul rbx, r11
    rbx = t42;

    // 0x1409cc6eb: mov rcx, rbx
    rcx = v3633;

    // 0x1409cc6ee: shr rcx, 0x3c
    rcx = t43;

    // 0x1409cc6f2: mov r14, rbx
    r14 = v3633;

    // 0x1409cc6f5: shr r14, 0x20
    r14 = t44;

    // 0x1409cc6f9: shr r14, cl
    r14 = t45;

    // 0x1409cc706: xor rcx, r10
    rcx = t46;

    // 0x1409cc709: mov r15, rcx
    r15 = v3664;

    // 0x1409cc713: xor r14, rbx
    r14 = t47;

    // 0x1409cc716: imul r14, r11
    r14 = t48;

    // 0x1409cc71a: xor r14, r8
    r14 = t49;

    // 0x1409cc72b: xor rcx, r14
    rcx = t50;

    // 0x1409cc73c: sub r10, r9
    r10 = t51;

    // 0x1409cc741: or rcx, r15
    rcx = t52;

    // 0x1409cc744: sete bl
    rbx = t53;

    // 0x1409cc751: mov r14, rsi
    r14 = v3613;

    // 0x1409cc754: xor r14, r11
    r14 = t54;

    // 0x1409cc757: imul r14, r11
    r14 = t55;

    // 0x1409cc75b: mov rcx, r14
    rcx = v3770;

    // 0x1409cc75e: shr rcx, 0x3c
    rcx = t56;

    // 0x1409cc762: mov r15, r14
    r15 = v3770;

    // 0x1409cc765: shr r15, 0x20
    r15 = t57;

    // 0x1409cc769: shr r15, cl
    r15 = t58;

    // 0x1409cc76c: xor r15, r14
    r15 = t59;

    // 0x1409cc76f: imul r15, r11
    r15 = t60;

    // 0x1409cc773: xor r15, r8
    r15 = t61;

    // 0x1409cc780: xor rcx, r15
    rcx = t62;

    // 0x1409cc78f: sete cl
    rcx = t63;

    // 0x1409cc792: and ecx, ebx
    rcx = t64;

    // 0x1409cc798: imul r10, rcx
    r10 = t65;

    // 0x1409cc79c: sub r9, rdi
    r9 = t66;

    // 0x1409cc79f: add r9, r10
    r9 = t67;

    // 0x1409cc7a2: imul r9, rdx
    r9 = v3872;

    // 0x1409cc7ad: mov r10, r15
    r10 = v3884;

    // 0x1409cc7b0: sub r10, rdi
    r10 = t68;

    // 0x1409cc7b3: mov rcx, rdx
    rcx = v2906;

    // 0x1409cc7b6: mov r8, rdx
    r8 = v2906;

    // 0x1409cc7bd: imul rcx, r10
    rcx = v3888;

    // 0x1409cc7c1: sub r10, r9
    r10 = t69;

    // 0x1409cc7c4: add r9, rdi
    r9 = t70;

    // 0x1409cc82d: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2820;

    // 0x1409cc8ba: mov r9, rdx
    r9 = v4083;

    // 0x1409cc8da: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2818;

    // 0x1409cc8e2: mov r10, rax
    r10 = v4282;

    // 0x1409cc8e5: mov rdx, rax
    rdx = v4282;

    // 0x1409cc927: mov rax, rcx
    rax = v4370;

    // 0x1409cc94b: mov r10, r9
    r10 = v4252;

    // 0x1409cc94e: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3010;

    // 0x1409cc958: mov rdx, r15
    rdx = v3884;

    // 0x1409cc9a9: mov rax, qword ptr [rbp - 0x10]
    rax = v3289;

    // 0x1409cc9b3: imul rax, r8
    rax = v4539;

    // 0x1409cca9d: mov rsi, rcx
    rsi = v4929;

    // 0x1409ccaa0: mov rdi, rcx
    rdi = v4929;

    // 0x1409ccaaa: mov rcx, rsi
    rcx = v4944;

    // 0x1409ccab1: mov r12, rsi
    r12 = v4944;

    // 0x1409ccacc: mov rsi, rdi
    rsi = v4935;

    // 0x1409ccad6: mov rcx, rsi
    rcx = v4995;

    // 0x1409ccadd: mov r15, rsi
    r15 = v4995;

    // 0x1409ccb08: mov rsi, rdi
    rsi = v4935;

    // 0x1409ccb0b: mov r8, rdi
    r8 = v4935;

    // 0x1409ccb19: mov rcx, rsi
    rcx = v5075;

    // 0x1409ccb20: mov r15, rsi
    r15 = v5075;

    // 0x1409ccb6d: mov rsi, r8
    rsi = v5055;

    // 0x1409ccb77: mov rcx, rsi
    rcx = v5197;

    // 0x1409ccb7e: mov r11, rsi
    r11 = v5197;

    // 0x1409ccbcb: add rax, r10
    rax = v5288;

    // 0x1409ccbd8: mov r13, qword ptr [rbp - 0x68]
    r13 = v2820;

    // 0x1409ccc10: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v2887;

    // 0x1409ccc1b: add rdx, rsi
    rdx = v5376;

    // 0x1409ccc3e: mov r10, r8
    r10 = v5411;

    // 0x1409ccc41: xor r10, rdi
    r10 = v5415;

    // 0x1409ccc48: mov rcx, r10
    rcx = v5426;

    // 0x1409ccc4f: mov r9, r10
    r9 = v5426;

    // 0x1409ccc63: mov rsi, r8
    rsi = v5411;

    // 0x1409ccc66: xor rsi, rdx
    rsi = v5455;

    // 0x1409ccc6d: mov rcx, rsi
    rcx = v5466;

    // 0x1409ccc74: mov r11, rsi
    r11 = v5466;

    // 0x1409ccca6: mov rsi, r8
    rsi = v5411;

    // 0x1409ccca9: xor rsi, rdx
    rsi = v5534;

    // 0x1409cccb0: mov rcx, rsi
    rcx = v5545;

    // 0x1409cccb7: mov r10, rsi
    r10 = v5545;

    // 0x1409ccce2: mov r10, r8
    r10 = v5411;

    // 0x1409ccce5: xor r10, rsi
    r10 = v5601;

    // 0x1409cccec: mov rcx, r10
    rcx = v5612;

    // 0x1409cccf3: mov r11, r10
    r11 = v5612;

    // 0x1409ccd31: xor r8, rdx
    r8 = v5699;

    // 0x1409ccd38: mov rcx, r8
    rcx = v5708;

    // 0x1409ccd3f: mov rsi, r8
    rsi = v5708;

    // 0x1409ccd65: mov r10, rdx
    r10 = v5772;

    // 0x1409ccd72: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3935;

    // 0x1409ccd79: mov rsi, rdi
    rsi = v5778;

    // 0x1409ccd7c: xor rsi, rdx
    rsi = v5776;

    // 0x1409ccd83: mov rcx, rsi
    rcx = v5789;

    // 0x1409ccd8a: mov r9, rsi
    r9 = v5789;

    // 0x1409ccd97: mov rax, r10
    rax = v5818;

    // 0x1409ccdb2: mov rsi, rdi
    rsi = v5778;

    // 0x1409ccdb5: xor rsi, rdx
    rsi = v5849;

    // 0x1409ccdbc: mov rcx, rsi
    rcx = v5860;

    // 0x1409ccdc3: mov r10, rsi
    r10 = v5860;

    // 0x1409ccddb: mov r15, qword ptr [rbp - 0x60]
    r15 = v2906;

    // 0x1409ccdf3: sub r8, r14
    r8 = v5926;

    // 0x1409ccdf6: imul r8, rax
    r8 = v5928;

    // 0x1409cce20: mov rsi, rdi
    rsi = v5778;

    // 0x1409cce23: xor rsi, rdx
    rsi = v5976;

    // 0x1409cce2a: mov rcx, rsi
    rcx = v5987;

    // 0x1409cce31: mov r11, rsi
    r11 = v5987;

    // 0x1409cce6d: mov rsi, rdi
    rsi = v5778;

    // 0x1409cce70: xor rsi, rdx
    rsi = v6070;

    // 0x1409cce77: mov rcx, rsi
    rcx = v6081;

    // 0x1409cce7e: mov r11, rsi
    r11 = v6081;

    // 0x1409cceb5: xor rdi, rdx
    rdi = v6157;

    // 0x1409ccebc: mov rcx, rdi
    rcx = v6166;

    // 0x1409ccec3: mov r11, rdi
    r11 = v6166;

    // 0x1409ccee3: add r8, r14
    r8 = v5936;

    // 0x1409ccee6: mov rcx, r11
    rcx = v6220;

    // 0x1409ccef9: mov r10, qword ptr [rbp - 0x48]
    r10 = v3842;

    // 0x1409ccefd: and r10d, r15d
    r10 = t71;

    // 0x1409ccf0e: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3458;

    // 0x1409ccf12: xor rsi, rdx
    rsi = t72;

    // 0x1409ccf15: imul rsi, rdx
    rsi = t73;

    // 0x1409ccf19: mov rcx, rsi
    rcx = v6298;

    // 0x1409ccf1c: shr rcx, 0x3c
    rcx = t74;

    // 0x1409ccf20: mov rdi, rsi
    rdi = v6298;

    // 0x1409ccf23: shr rdi, 0x20
    rdi = t75;

    // 0x1409ccf27: shr rdi, cl
    rdi = t76;

    // 0x1409ccf2a: xor rdi, rsi
    rdi = t77;

    // 0x1409ccf2d: imul rdi, rdx
    rdi = t78;

    // 0x1409ccf31: xor rdi, qword ptr [rbp - 0x40]
    rdi = t79;

    // 0x1409ccf39: mov r14, rax
    r14 = v6202;

    // 0x1409ccf3c: add r9, r8
    r9 = v6238;

    // 0x1409ccf3f: sub rdi, r9
    rdi = t80;

    // 0x1409ccf4c: add rdx, rdi
    rdx = t81;

    // 0x1409ccf4f: imul rdx, r10
    rdx = t82;

    // 0x1409ccf5d: mov r10, qword ptr [rbp - 0x148]
    r10 = v3127;

    // 0x1409ccf64: mov r8, r10
    r8 = v6383;

    // 0x1409ccf67: xor r8, rsi
    r8 = t83;

    // 0x1409ccf6a: imul r8, rsi
    r8 = t84;

    // 0x1409ccf6e: mov rcx, r8
    rcx = v6394;

    // 0x1409ccf71: shr rcx, 0x3c
    rcx = t85;

    // 0x1409ccf75: mov rdi, r8
    rdi = v6394;

    // 0x1409ccf78: shr rdi, 0x20
    rdi = t86;

    // 0x1409ccf7c: shr rdi, cl
    rdi = t87;

    // 0x1409ccf7f: add rdx, r9
    rdx = t88;

    // 0x1409ccf82: xor rdi, r8
    rdi = t89;

    // 0x1409ccf85: imul rdi, rsi
    rdi = t90;

    // 0x1409ccf93: mov r8, r10
    r8 = v6383;

    // 0x1409ccf96: xor r8, rsi
    r8 = t91;

    // 0x1409ccf99: imul r8, rsi
    r8 = t92;

    // 0x1409ccf9d: mov rcx, r8
    rcx = v6453;

    // 0x1409ccfa0: shr rcx, 0x3c
    rcx = t93;

    // 0x1409ccfa4: mov r9, r8
    r9 = v6453;

    // 0x1409ccfa7: shr r9, 0x20
    r9 = t94;

    // 0x1409ccfab: shr r9, cl
    r9 = t95;

    // 0x1409ccfae: xor r9, r8
    r9 = t96;

    // 0x1409ccfb1: imul r9, rsi
    r9 = t97;

    // 0x1409ccfb5: mov r11, qword ptr [rbp - 0xd8]
    r11 = v2887;

    // 0x1409ccfcc: sub r15, rdx
    r15 = t98;

    // 0x1409ccfda: xor r9, rdi
    r9 = t99;

    // 0x1409ccfec: sete bl
    rbx = t100;

    // 0x1409cd000: mov rax, r10
    rax = v6383;

    // 0x1409cd003: mov r9, r10
    r9 = v6383;

    // 0x1409cd006: xor r9, r8
    r9 = t101;

    // 0x1409cd009: imul r9, r8
    r9 = t102;

    // 0x1409cd00d: mov rcx, r9
    rcx = v6581;

    // 0x1409cd010: shr rcx, 0x3c
    rcx = t103;

    // 0x1409cd014: mov r10, r9
    r10 = v6581;

    // 0x1409cd017: shr r10, 0x20
    r10 = t104;

    // 0x1409cd01b: shr r10, cl
    r10 = t105;

    // 0x1409cd01e: xor r10, r9
    r10 = t106;

    // 0x1409cd021: imul r10, r8
    r10 = t107;

    // 0x1409cd025: xor r10, rdi
    r10 = t108;

    // 0x1409cd035: sete sil
    rsi = t109;

    // 0x1409cd047: mov r9, rax
    r9 = v6570;

    // 0x1409cd04a: xor r9, r8
    r9 = t110;

    // 0x1409cd04d: imul r9, r8
    r9 = t111;

    // 0x1409cd051: mov rcx, r9
    rcx = v6655;

    // 0x1409cd054: shr rcx, 0x3c
    rcx = t112;

    // 0x1409cd058: mov r10, r9
    r10 = v6655;

    // 0x1409cd05b: shr r10, 0x20
    r10 = t113;

    // 0x1409cd05f: shr r10, cl
    r10 = t114;

    // 0x1409cd062: xor r10, r9
    r10 = t115;

    // 0x1409cd065: imul r10, r8
    r10 = t116;

    // 0x1409cd069: and bl, sil
    rbx = t117;

    // 0x1409cd06f: xor r10, rdi
    r10 = t118;

    // 0x1409cd081: sete sil
    rsi = t119;

    // 0x1409cd095: mov r9, rax
    r9 = v6570;

    // 0x1409cd098: xor r9, r8
    r9 = t120;

    // 0x1409cd09b: imul r9, r8
    r9 = t121;

    // 0x1409cd09f: mov rcx, r9
    rcx = v6753;

    // 0x1409cd0a2: shr rcx, 0x3c
    rcx = t122;

    // 0x1409cd0a6: mov rax, r9
    rax = v6753;

    // 0x1409cd0a9: shr rax, 0x20
    rax = t123;

    // 0x1409cd0ad: shr rax, cl
    rax = t124;

    // 0x1409cd0b0: xor rax, r9
    rax = t125;

    // 0x1409cd0b3: imul rax, r8
    rax = t126;

    // 0x1409cd0b7: xor rax, rdi
    rax = t127;

    // 0x1409cd0c1: lea rdi, [rdx + r15]
    rdi = v6423;

    // 0x1409cd0c5: mov r8, rax
    r8 = v6793;

    // 0x1409cd0c8: sub r8, rdi
    r8 = t128;

    // 0x1409cd0d5: mov r10, qword ptr [rbp - 0x28]
    r10 = v4935;

    // 0x1409cd0e0: mov rcx, r10
    rcx = v6834;

    // 0x1409cd0e7: mov rax, r10
    rax = v6834;

    // 0x1409cd0fb: add rcx, r8
    rcx = t129;

    // 0x1409cd108: mov r9, rax
    r9 = v6884;

    // 0x1409cd11b: mov r8, rax
    r8 = v6906;

    // 0x1409cd11e: neg rdi
    rdi = t130;

    // 0x1409cd121: sub rdi, rcx
    rdi = v6919;

    // 0x1409cd131: add rax, rdi
    rax = t131;

    // 0x1409cd134: add rdx, qword ptr [rbp - 0x170]
    rdx = t132;

    // 0x1409cd13b: add rdx, r15
    rdx = v6953;

    // 0x1409cd13e: add rdx, rcx
    rdx = v6961;

    // 0x1409cd14b: add rcx, rdx
    rcx = t133;

    // 0x1409cd14e: mov r15, qword ptr [rbp - 0x10]
    r15 = v5298;

    // 0x1409cd15d: add rcx, rax
    rcx = v6979;

    // 0x1409cd171: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2818;

    // 0x1409cd175: mov rcx, rdi
    rcx = v7039;

    // 0x1409cd178: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2805;

    // 0x1409cd17c: sub rcx, rsi
    rcx = t134;

    // 0x1409cd17f: add rcx, rax
    rcx = t135;

    // 0x1409cd18c: add rdx, rcx
    rdx = t136;

    // 0x1409cd196: mov r10, r14
    r10 = v6349;

    // 0x1409cd199: or r10, qword ptr [rbp - 0x48]
    r10 = v6269;

    // 0x1409cd1a1: or r10, qword ptr [rbp - 0x130]
    r10 = t137;

    // 0x1409cd1a8: imul rdx, r10
    rdx = t138;

    // 0x1409cd1b9: mov r12, r13
    r12 = v5330;

    // 0x1409cd1bc: sub rcx, rsi
    rcx = t139;

    // 0x1409cd1bf: sub rcx, rdx
    rcx = t140;

    // 0x1409cd1cc: add r9, rcx
    r9 = t141;

    // 0x1409cd1cf: mov rax, qword ptr [rbp - 0x40]
    rax = v6514;

    // 0x1409cd1d7: add r9, rdx
    r9 = v7109;

    // 0x1409cd1da: add rsi, r9
    rsi = t142;

    // 0x1409cd1dd: neg r9
    r9 = t143;

    // 0x1409cd1e0: mov r13, r15
    r13 = v6989;

    // 0x1409cd1e3: mov r11, r8
    r11 = v6917;

    // 0x1409cd1e6: or r13, r8
    r13 = v6917;

    // 0x1409cd1ed: add r9, rsi
    r9 = v7164;

    // 0x1409cd20e: mov r8, rdi
    r8 = v7039;

    // 0x1409cd217: mov rdi, rdx
    rdi = v7235;

    // 0x1409cd21a: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2973;

    // 0x1409cd221: sub rdi, r9
    rdi = t144;

    // 0x1409cd224: imul rdi, r10
    rdi = t145;

    // 0x1409cd22b: mov r15, r12
    r15 = v7122;

    // 0x1409cd234: mov r12, qword ptr [rbp - 0x160]
    r12 = v4370;

    // 0x1409cd23e: mov rcx, r9
    rcx = v7245;

    // 0x1409cd241: sub r12, r9
    r12 = t146;

    // 0x1409cd244: sub r12, rdi
    r12 = t147;

    // 0x1409cd247: mov r9, rax
    r9 = v7150;

    // 0x1409cd24e: add r12, rdi
    r12 = v7255;

    // 0x1409cd251: add rcx, r12
    rcx = t148;

    // 0x1409cd254: neg r12
    r12 = t149;

    // 0x1409cd25f: add r12, rcx
    r12 = v7319;

    // 0x1409cd269: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2995;

    // 0x1409cd283: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3819;

    // 0x1409cd28a: or rsi, qword ptr [rbp - 0xa0]
    rsi = t150;

    // 0x1409cd291: mov rcx, r11
    rcx = v7182;

    // 0x1409cd294: or rcx, r9
    rcx = v7305;

    // 0x1409cd297: or rsi, qword ptr [rbp - 0xa8]
    rsi = t151;

    // 0x1409cd29e: setne bl
    rbx = t152;

    // 0x1409cd2a1: mov rdi, qword ptr [rbp - 0x158]
    rdi = v2853;

    // 0x1409cd2a8: or bl, dil
    rbx = t152;

    // 0x1409cd2c9: movzx edi, bl
    rdi = t153;

    // 0x1409cd2cc: and edi, esi
    rdi = t154;

    // 0x1409cd2ce: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6989;

    // 0x1409cd2d2: or rcx, rsi
    rcx = v7485;

    // 0x1409cd2d5: or rdi, rcx
    rdi = v7478;

    // 0x1409cd2df: imul rax, rdi
    rax = t155;

    // 0x1409cd2e3: add rax, rdx
    rax = t156;

    // 0x1409cd2ed: mov rdi, r9
    rdi = v7305;

    // 0x1409cd2f0: mov rdx, r9
    rdx = v7305;

    // 0x1409cd2f3: mov r9, qword ptr [rbp - 0x140]
    r9 = v5818;

    // 0x1409cd2fa: or rdx, r9
    rdx = v7539;

    // 0x1409cd2fd: or rdx, r11
    rdx = v7182;

    // 0x1409cd307: or rdx, rsi
    rdx = v7485;

    // 0x1409cd30a: or rdx, r10
    rdx = v7102;

    // 0x1409cd317: imul rsi, rdx
    rsi = t157;

    // 0x1409cd325: add rax, rsi
    rax = t158;

    // 0x1409cd328: imul rax, qword ptr [rbp - 0xc0]
    rax = t159;

    // 0x1409cd349: add rax, r8
    rax = v7225;

    // 0x1409cd360: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3023;

    // 0x1409cd367: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4282;

    // 0x1409cd36e: sub rsi, rdx
    rsi = t160;

    // 0x1409cd371: add rsi, rcx
    rsi = t161;

    // 0x1409cd374: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3062;

    // 0x1409cd37b: sub rcx, rdx
    rcx = t162;

    // 0x1409cd37e: imul rcx, r10
    rcx = t163;

    // 0x1409cd382: sub rsi, rcx
    rsi = t164;

    // 0x1409cd38f: add rax, rsi
    rax = t165;

    // 0x1409cd396: mov r8, rdi
    r8 = v7535;

    // 0x1409cd399: add rax, rcx
    rax = v7679;

    // 0x1409cd39c: add rdx, rax
    rdx = t166;

    // 0x1409cd39f: neg rax
    rax = t167;

    // 0x1409cd3a6: add rax, rdx
    rax = v7715;

    // 0x1409cd3ba: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3036;

    // 0x1409cd3c2: mov rsi, r9
    rsi = v7539;

    // 0x1409cd3d7: add rax, rcx
    rax = v7758;

    // 0x1409cd3da: mov r9, rax
    r9 = v7774;

    // 0x1409cd3f9: add rax, rdx
    rax = v7786;

    // 0x1409cd3fc: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3458;

    // 0x1409cd400: add rcx, rax
    rcx = v7804;

    // 0x1409cd403: mov rbx, rax
    rbx = v7796;

    // 0x1409cd406: imul rcx, r10
    rcx = t168;

    // 0x1409cd40a: mov rax, qword ptr [rbp - 0x80]
    rax = v4841;

    // 0x1409cd413: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4884;

    // 0x1409cd425: add r9, rcx
    r9 = v7816;

    // 0x1409cd428: sub rbx, rcx
    rbx = t169;

    // 0x1409cd42b: mov rsi, rcx
    rsi = v7816;

    // 0x1409cd452: sub rdx, rsi
    rdx = t170;

    // 0x1409cd455: add rdx, rcx
    rdx = v7916;

    // 0x1409cd458: add rax, rbx
    rax = t171;

    // 0x1409cd45f: add r9, rax
    r9 = v7851;

    // 0x1409cd462: sub rdx, rax
    rdx = v7924;

    // 0x1409cd465: sub rbx, rax
    rbx = v7859;

    // 0x1409cd46c: add r9, rdx
    r9 = v7944;

    // 0x1409cd480: mov r8, qword ptr [rbp - 0x28]
    r8 = v4935;

    // 0x1409cd484: mov rdi, r8
    rdi = v7993;

    // 0x1409cd48e: mov rcx, rdi
    rcx = v8004;

    // 0x1409cd495: mov rsi, rdi
    rsi = v8004;

    // 0x1409cd49f: sub rbx, rdx
    rbx = v7960;

    // 0x1409cd4b7: mov rcx, r8
    rcx = v8061;

    // 0x1409cd4be: mov r9, r8
    r9 = v8061;

    // 0x1409cd4f9: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4527;

    // 0x1409cd54c: mov rax, rcx
    rax = v8215;

    // 0x1409cd55c: mov rbx, rax
    rbx = v8253;

    // 0x1409cd5d1: mov rdi, rbx
    rdi = v8268;

    // 0x1409cd6aa: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8234;

    // 0x1409cd705: mov r11, qword ptr [rbp - 0x78]
    r11 = v8130;

    // 0x1409cd71e: mov rdi, r11
    rdi = v8875;

    // 0x1409cd721: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v4562;

    // 0x1409cd728: mov r12, qword ptr [rbp - 0x1c0]
    r12 = v5390;

    // 0x1409cd72f: mov r11, qword ptr [rbp - 0x190]
    r11 = v5668;

    // 0x1409cd809: add rax, qword ptr [rbp - 0x80]
    rax = t172;

    // 0x1409cd80d: mov r8, qword ptr [rbp - 0x10]
    r8 = v6989;

    // 0x1409cd815: add rax, qword ptr [rbp - 0x88]
    rax = v7972;

    // 0x1409cd826: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2820;

    // 0x1409cd82d: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v3049;

    // 0x1409cd834: sub rcx, rdx
    rcx = t173;

    // 0x1409cd841: add rsi, rcx
    rsi = t174;

    // 0x1409cd844: imul rsi, qword ptr [rbp - 0xa0]
    rsi = t175;

    // 0x1409cd859: add rcx, rsi
    rcx = t176;

    // 0x1409cd85c: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3075;

    // 0x1409cd863: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3935;

    // 0x1409cd86a: sub rdx, r11
    rdx = v9310;

    // 0x1409cd86d: mov r14, qword ptr [rbp - 0xc8]
    r14 = v7833;

    // 0x1409cd874: mov r10, qword ptr [rbp - 0x158]
    r10 = v2853;

    // 0x1409cd87b: or r14, r10
    r14 = v9324;

    // 0x1409cd87e: mov r9, qword ptr [rbp - 0x40]
    r9 = v6514;

    // 0x1409cd882: or r14, r9
    r14 = v9333;

    // 0x1409cd885: or r14, qword ptr [rbp - 0x138]
    r14 = v7182;

    // 0x1409cd88c: or r14, r8
    r14 = v9243;

    // 0x1409cd88f: or r14, qword ptr [rbp - 0x58]
    r14 = v7084;

    // 0x1409cd893: imul r14, rdx
    r14 = t177;

    // 0x1409cd8a4: mov rdi, qword ptr [rbp - 0x200]
    rdi = v3088;

    // 0x1409cd8ab: sub rdx, rdi
    rdx = t178;

    // 0x1409cd8b8: add rsi, rdx
    rsi = t179;

    // 0x1409cd8bb: mov rdx, qword ptr [rbp - 0x198]
    rdx = v6137;

    // 0x1409cd8c9: add r14, r11
    r14 = v9363;

    // 0x1409cd8d3: mov r12, qword ptr [rbp - 0x1d8]
    r12 = v2673;

    // 0x1409cd8da: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7011;

    // 0x1409cd8e2: mov rdx, qword ptr [rbp - 0x178]
    rdx = v7195;

    // 0x1409cd8ee: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7350;

    // 0x1409cd8fa: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v7516;

    // 0x1409cd906: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7596;

    // 0x1409cd915: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7621;

    // 0x1409cd924: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v7735;

    // 0x1409cd943: setne al
    rax = t180;

    // 0x1409cd946: or al, r10b
    rax = t180;

    // 0x1409cd94c: mov r10, qword ptr [rbp - 0x130]
    r10 = v5908;

    // 0x1409cd956: or eax, dword ptr [rbp - 0x48]
    rax = t181;

    // 0x1409cd959: imul rax, rsi
    rax = t182;

    // 0x1409cd95d: mov r13, qword ptr [rbp - 0x160]
    r13 = v4370;

    // 0x1409cd964: mov rcx, r13
    rcx = v9567;

    // 0x1409cd967: mov rdx, rdi
    rdx = v9376;

    // 0x1409cd96a: sub rcx, rdi
    rcx = t183;

    // 0x1409cd96d: sub rcx, rax
    rcx = t184;

    // 0x1409cd974: add rcx, rax
    rcx = v9563;

    // 0x1409cd977: add rdx, rcx
    rdx = t185;

    // 0x1409cd97a: neg rcx
    rcx = t186;

    // 0x1409cd982: add rcx, rdx
    rcx = v9601;

    // 0x1409cd985: mov rdx, qword ptr [rbp - 0x208]
    rdx = v3114;

    // 0x1409cd98c: mov r15, qword ptr [rbp - 0x1e0]
    r15 = v4130;

    // 0x1409cd9a0: mov r11, qword ptr [rbp - 0x210]
    r11 = v3101;

    // 0x1409cd9c3: mov r9, qword ptr [rbp - 0xd8]
    r9 = v2887;

    // 0x1409cd9ca: mov edx, dword ptr [rbp - 0x120]
    rdx = t187;

    // 0x1409cd9d0: and dl, r9b
    rdx = t188;

    // 0x1409cd9d3: and dl, byte ptr [rbp - 1]
    rdx = t188;

    // 0x1409cd9d9: mov rdi, qword ptr [rbp - 0x180]
    rdi = v6555;

    // 0x1409cd9e8: or rdi, rdx
    rdi = v9712;

    // 0x1409cd9eb: imul r11, rdi
    r11 = v9663;

    // 0x1409cd9ef: imul rdi, rax
    rdi = v9655;

    // 0x1409cd9f3: mov rbx, rdi
    rbx = v9730;

    // 0x1409cda40: mov rdx, r15
    rdx = v9631;

    // 0x1409cda87: add rbx, rdx
    rbx = v9848;

    // 0x1409cdab3: mov r9, qword ptr [rbp - 0x148]
    r9 = v3127;

    // 0x1409cdaba: imul rdx, r9
    rdx = t189;

    // 0x1409cdac8: mov rdi, qword ptr [rbp - 0x140]
    rdi = v5818;

    // 0x1409cdaef: mov r8, rdi
    r8 = v9952;

    // 0x1409cdaf6: add r8, rdx
    r8 = v9934;

    // 0x1409cdafd: mov ecx, dword ptr [rbp - 0x168]
    rcx = t190;

    // 0x1409cdb07: imul rdx, r9
    rdx = t191;

    // 0x1409cdb0b: add rdx, rdi
    rdx = v9981;

    // 0x1409cdb0e: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3935;

    // 0x1409cdb15: add rbx, rdx
    rbx = v9985;

    // 0x1409cdb18: mov r15, r10
    r15 = v9546;

    // 0x1409cdb1b: imul rbx, r10
    rbx = v9995;

    // 0x1409cdb1f: add rcx, rdx
    rcx = t192;

    // 0x1409cdb22: sub rcx, rbx
    rcx = t193;

    // 0x1409cdb25: imul rcx, qword ptr [rbp - 0x58]
    rcx = t194;

    // 0x1409cdb48: add r11, rdx
    r11 = t195;

    // 0x1409cdb4b: imul r9, r14
    r9 = t196;

    // 0x1409cdb4f: add r8, rbx
    r8 = t197;

    // 0x1409cdb52: sub r11, rbx
    r11 = t198;

    // 0x1409cdb55: sub rdi, rbx
    rdi = t199;

    // 0x1409cdb58: add rdi, r9
    rdi = t200;

    // 0x1409cdb5b: add r8, rcx
    r8 = t201;

    // 0x1409cdb5e: sub r11, rcx
    r11 = t202;

    // 0x1409cdb61: sub rdi, rcx
    rdi = t203;

    // 0x1409cdb64: mov r9, qword ptr [rbp - 0x40]
    r9 = v6514;

    // 0x1409cdb6c: add r8, r11
    r8 = v10099;

    // 0x1409cdb6f: sub rdi, r11
    rdi = v10115;

    // 0x1409cdb77: add rdi, r8
    rdi = v10129;

    // 0x1409cdb93: mov r8, qword ptr [rbp - 0x188]
    r8 = v6349;

    // 0x1409cdb9e: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v6793;

    // 0x1409cdba5: sub rdi, rcx
    rdi = v10184;

    // 0x1409cdbb2: add rdx, rdi
    rdx = t204;

    // 0x1409cdbb5: mov r10, qword ptr [rbp - 0x138]
    r10 = v7182;

    // 0x1409cdbc0: add rdx, rcx
    rdx = v10180;

    // 0x1409cdbc3: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v6884;

    // 0x1409cdbca: sub rdi, rdx
    rdi = v10218;

    // 0x1409cdbda: add rdx, qword ptr [rbp - 0x170]
    rdx = v2792;

    // 0x1409cdbee: mov r11, qword ptr [rbp - 0x10]
    r11 = v6989;

    // 0x1409cdbf6: add rdi, rcx
    rdi = v10248;

    // 0x1409cdc0b: lea rdx, [rsi + rcx]
    rdx = v10281;

    // 0x1409cdc0f: imul rdx, r15
    rdx = v10283;

    // 0x1409cdc27: sub rsi, rdi
    rsi = v10289;

    // 0x1409cdc32: sub rsi, rcx
    rsi = v10311;

    // 0x1409cdc46: sub rsi, r8
    rsi = v10331;

    // 0x1409cdc5a: sub rsi, r9
    rsi = v10353;

    // 0x1409cdc6e: add rax, qword ptr [rbp - 0xe8]
    rax = v3010;

    // 0x1409cdc78: add rax, rdi
    rax = v10405;

    // 0x1409cdc7b: add rax, rcx
    rax = v10413;

    // 0x1409cdc7e: add rax, r8
    rax = v10421;

    // 0x1409cdc81: add rax, r9
    rax = v10429;

    // 0x1409cdc84: add rax, r10
    rax = v10437;

    // 0x1409cdc94: add rcx, qword ptr [rbp - 0x60]
    rcx = t205;

    // 0x1409cdc9f: pop rbp
    rbp = v2057;

    // 0x1403b6cb2: mov rsp, r12
    rsp = v9420;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9435;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9448;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9461;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9474;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9500;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9249;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9302;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9405;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9621;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10149;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140215df1: mov rsi, r9
    rsi = v10527;

    // 0x140215df4: mov rdi, r8
    rdi = v10503;

    // 0x140215df7: mov r8, rcx
    r8 = v10497;

    // 0x140215e04: imul r9, rax
    r9 = t206;

    // 0x140215e08: mov r14, r9
    r14 = v10639;

    // 0x140215e0b: shr r14, 0x20
    r14 = t207;

    // 0x140215e0f: mov rcx, r9
    rcx = v10639;

    // 0x140215e12: shr rcx, 0x3c
    rcx = t208;

    // 0x140215e16: shr r14, cl
    r14 = t209;

    // 0x140215e19: xor r14, r9
    r14 = t210;

    // 0x140215e1c: imul r14, rax
    r14 = t211;

    // 0x140215e20: xor r14, rsi
    r14 = t212;

    // 0x140215e2d: imul rcx, r14
    rcx = t213;

    // 0x140215e3b: xor rax, rsi
    rax = t214;

    // 0x140215e3e: xor rax, rcx
    rax = t215;

    // 0x140215e41: mov ecx, eax
    rcx = t216;

    // 0x140215e43: and ecx, 0x7f
    rcx = t217;

    // 0x140215e46: shr rax, 7
    rax = t218;

    // 0x140215e54: imul r9, r14
    r9 = t219;

    // 0x140215e5f: sub r10, r9
    r10 = t220;

    // 0x140215e70: lea r9, [rsp + 0x40]
    r9 = 0x7fff001fefd0;

    // 0x140215e75: mov rdx, rax
    rdx = v10719;

    // 0x140215e78: call r10
    rsp = 0x7fff001fef88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t221;
    *(uint8_t*)0x7fff001fee4e = t222;
    *(uint8_t*)0x7fff001fee4d = t223;
    *(uint8_t*)0x7fff001fee4c = t224;
    *(uint8_t*)0x7fff001fee4b = t225;
    *(uint8_t*)0x7fff001fee4a = t226;
    *(uint8_t*)0x7fff001fee49 = t227;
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
    *(uint8_t*)0x7fff001fee77 = t228;
    *(uint8_t*)0x7fff001fee76 = t229;
    *(uint8_t*)0x7fff001fee75 = t230;
    *(uint8_t*)0x7fff001fee74 = t231;
    *(uint8_t*)0x7fff001fee73 = t232;
    *(uint8_t*)0x7fff001fee72 = t233;
    *(uint8_t*)0x7fff001fee71 = t234;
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
    *(uint8_t*)0x7fff001fee97 = t235;
    *(uint8_t*)0x7fff001fee96 = t236;
    *(uint8_t*)0x7fff001fee95 = t237;
    *(uint8_t*)0x7fff001fee94 = t238;
    *(uint8_t*)0x7fff001fee93 = t239;
    *(uint8_t*)0x7fff001fee92 = t240;
    *(uint8_t*)0x7fff001fee91 = t241;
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
    *(uint8_t*)0x7fff001feecf = t242;
    *(uint8_t*)0x7fff001feece = t243;
    *(uint8_t*)0x7fff001feecd = t244;
    *(uint8_t*)0x7fff001feecc = t245;
    *(uint8_t*)0x7fff001feecb = t246;
    *(uint8_t*)0x7fff001feeca = t247;
    *(uint8_t*)0x7fff001feec9 = t248;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t249;
    *(uint8_t*)0x7fff001fee26 = t250;
    *(uint8_t*)0x7fff001fee25 = t251;
    *(uint8_t*)0x7fff001fee24 = t252;
    *(uint8_t*)0x7fff001fee23 = t253;
    *(uint8_t*)0x7fff001fee22 = t254;
    *(uint8_t*)0x7fff001fee21 = t255;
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
    *(uint8_t*)0x7fff001fef2f = t256;
    *(uint8_t*)0x7fff001fef2e = t257;
    *(uint8_t*)0x7fff001fef2d = t258;
    *(uint8_t*)0x7fff001fef2c = t259;
    *(uint8_t*)0x7fff001fef2b = t260;
    *(uint8_t*)0x7fff001fef2a = t261;
    *(uint8_t*)0x7fff001fef29 = t262;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t263;
    *(uint8_t*)0x7fff001fef3e = t264;
    *(uint8_t*)0x7fff001fef3d = t265;
    *(uint8_t*)0x7fff001fef3c = t266;
    *(uint8_t*)0x7fff001fef3b = t267;
    *(uint8_t*)0x7fff001fef3a = t268;
    *(uint8_t*)0x7fff001fef39 = t269;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t270;
    *(uint8_t*)0x7fff001fef46 = t271;
    *(uint8_t*)0x7fff001fef45 = t272;
    *(uint8_t*)0x7fff001fef44 = t273;
    *(uint8_t*)0x7fff001fef43 = t274;
    *(uint8_t*)0x7fff001fef42 = t275;
    *(uint8_t*)0x7fff001fef41 = t276;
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
    *(uint8_t*)0x7fff001fef67 = t277;
    *(uint8_t*)0x7fff001fef66 = t278;
    *(uint8_t*)0x7fff001fef65 = t279;
    *(uint8_t*)0x7fff001fef64 = t280;
    *(uint8_t*)0x7fff001fef63 = t281;
    *(uint8_t*)0x7fff001fef62 = t282;
    *(uint8_t*)0x7fff001fef61 = t283;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t284;
    *(uint8_t*)0x7fff001fef96 = t285;
    *(uint8_t*)0x7fff001fef95 = t286;
    *(uint8_t*)0x7fff001fef94 = t287;
    *(uint8_t*)0x7fff001fef93 = t288;
    *(uint8_t*)0x7fff001fef92 = t289;
    *(uint8_t*)0x7fff001fef91 = t290;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t291;
    *(uint8_t*)0x7fff001fef9e = t292;
    *(uint8_t*)0x7fff001fef9d = t293;
    *(uint8_t*)0x7fff001fef9c = t294;
    *(uint8_t*)0x7fff001fef9b = t295;
    *(uint8_t*)0x7fff001fef9a = t296;
    *(uint8_t*)0x7fff001fef99 = t297;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t298;
    *(uint8_t*)0x7fff001fefb6 = t299;
    *(uint8_t*)0x7fff001fefb5 = t300;
    *(uint8_t*)0x7fff001fefb4 = t301;
    *(uint8_t*)0x7fff001fefb3 = t302;
    *(uint8_t*)0x7fff001fefb2 = t303;
    *(uint8_t*)0x7fff001fefb1 = t304;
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

    // 0x14044c0e9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14003e20b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14003e21c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1409cc3d7: push rbp
    *(uint8_t*)0x7fff001fee37 = t277;
    *(uint8_t*)0x7fff001fee36 = t278;
    *(uint8_t*)0x7fff001fee35 = t279;
    *(uint8_t*)0x7fff001fee34 = t280;
    *(uint8_t*)0x7fff001fee33 = t281;
    *(uint8_t*)0x7fff001fee32 = t282;
    *(uint8_t*)0x7fff001fee31 = t283;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1409cc3e6: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x26;
    *(uint8_t*)0x7fff001fecc6 = 0x9e;
    *(uint8_t*)0x7fff001fecc5 = 0xc5;
    *(uint8_t*)0x7fff001fecc4 = 0x54;
    *(uint8_t*)0x7fff001fecc3 = 0x8a;
    *(uint8_t*)0x7fff001fecc2 = 0xe2;
    *(uint8_t*)0x7fff001fecc1 = 0x15;
    *(uint64_t*)0x7fff001fecc0 = v2792;

    // 0x1409cc3f2: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t305;
    *(uint8_t*)0x7fff001fede6 = t306;
    *(uint8_t*)0x7fff001fede5 = t307;
    *(uint8_t*)0x7fff001fede4 = t308;
    *(uint8_t*)0x7fff001fede3 = t309;
    *(uint8_t*)0x7fff001fede2 = t310;
    *(uint8_t*)0x7fff001fede1 = t311;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x1409cc410: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd7feed9f89ee3d3d;

    // 0x1409cc413: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1409cc423: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x90713249803bd5b;

    // 0x1409cc42c: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v2853;

    // 0x1409cc43f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd7feed9f89ee3d3e;

    // 0x1409cc454: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x90713249803bd5c;

    // 0x1409cc467: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x62;
    *(uint8_t*)0x7fff001fedce = 0x23;
    *(uint8_t*)0x7fff001fedcd = 0x55;
    *(uint8_t*)0x7fff001fedcc = 0x51;
    *(uint8_t*)0x7fff001fedcb = 0x5f;
    *(uint8_t*)0x7fff001fedca = 0x45;
    *(uint8_t*)0x7fff001fedc9 = 0x5d;
    *(uint64_t*)0x7fff001fedc8 = v2820;

    // 0x1409cc47b: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x1409cc4ae: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t312;
    *(uint8_t*)0x7fff001fed76 = t313;
    *(uint8_t*)0x7fff001fed75 = t314;
    *(uint8_t*)0x7fff001fed74 = t315;
    *(uint8_t*)0x7fff001fed73 = t316;
    *(uint8_t*)0x7fff001fed72 = t317;
    *(uint8_t*)0x7fff001fed71 = t318;
    *(uint64_t*)0x7fff001fed70 = v2997;

    // 0x1409cc4bd: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3010;

    // 0x1409cc4cc: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t319;
    *(uint8_t*)0x7fff001fed66 = t320;
    *(uint8_t*)0x7fff001fed65 = t321;
    *(uint8_t*)0x7fff001fed64 = t322;
    *(uint8_t*)0x7fff001fed63 = t323;
    *(uint8_t*)0x7fff001fed62 = t324;
    *(uint8_t*)0x7fff001fed61 = t325;
    *(uint64_t*)0x7fff001fed60 = v3023;

    // 0x1409cc4db: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3036;

    // 0x1409cc4e7: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = t326;
    *(uint8_t*)0x7fff001fec3e = t327;
    *(uint8_t*)0x7fff001fec3d = t328;
    *(uint8_t*)0x7fff001fec3c = t329;
    *(uint8_t*)0x7fff001fec3b = t330;
    *(uint8_t*)0x7fff001fec3a = t331;
    *(uint8_t*)0x7fff001fec39 = t332;
    *(uint64_t*)0x7fff001fec38 = v3049;

    // 0x1409cc4f6: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t333;
    *(uint8_t*)0x7fff001fed6e = t334;
    *(uint8_t*)0x7fff001fed6d = t335;
    *(uint8_t*)0x7fff001fed6c = t336;
    *(uint8_t*)0x7fff001fed6b = t337;
    *(uint8_t*)0x7fff001fed6a = t338;
    *(uint8_t*)0x7fff001fed69 = t339;
    *(uint64_t*)0x7fff001fed68 = v3062;

    // 0x1409cc505: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t340;
    *(uint8_t*)0x7fff001fecce = t341;
    *(uint8_t*)0x7fff001feccd = t342;
    *(uint8_t*)0x7fff001feccc = t343;
    *(uint8_t*)0x7fff001feccb = t344;
    *(uint8_t*)0x7fff001fecca = t345;
    *(uint8_t*)0x7fff001fecc9 = t346;
    *(uint64_t*)0x7fff001fecc8 = v3075;

    // 0x1409cc514: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = t347;
    *(uint8_t*)0x7fff001fec36 = t348;
    *(uint8_t*)0x7fff001fec35 = t349;
    *(uint8_t*)0x7fff001fec34 = t350;
    *(uint8_t*)0x7fff001fec33 = t351;
    *(uint8_t*)0x7fff001fec32 = t352;
    *(uint8_t*)0x7fff001fec31 = t353;
    *(uint64_t*)0x7fff001fec30 = v3088;

    // 0x1409cc523: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v3101;

    // 0x1409cc532: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v3114;

    // 0x1409cc541: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t354;
    *(uint8_t*)0x7fff001fecee = t355;
    *(uint8_t*)0x7fff001feced = t356;
    *(uint8_t*)0x7fff001fecec = t357;
    *(uint8_t*)0x7fff001feceb = t358;
    *(uint8_t*)0x7fff001fecea = t359;
    *(uint8_t*)0x7fff001fece9 = t360;
    *(uint64_t*)0x7fff001fece8 = v3127;

    // 0x1409cc597: mov byte ptr [r8 + rdi], cl
    *(uint8_t*)0x71 = 0x1;

    // 0x1409cc5ab: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v2995;

    // 0x1409cc5e1: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3289;

    // 0x1409cc5ed: lea ecx, [r11 + 0x1c]
    *(bytes<0>*)<sym> = t361;

    // 0x1409cc5f1: and ecx, 0xfffffff
    *(bytes<0>*)<sym> = t362;

    // 0x1409cc5fa: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t363;
    *(uint8_t*)0x7fff001fed86 = t364;
    *(uint8_t*)0x7fff001fed85 = t365;
    *(uint8_t*)0x7fff001fed84 = t366;
    *(uint8_t*)0x7fff001fed83 = t367;
    *(uint8_t*)0x7fff001fed82 = t368;
    *(uint8_t*)0x7fff001fed81 = t369;
    *(uint64_t*)0x7fff001fed80 = v2973;

    // 0x1409cc607: cmp ecx, 0x1c
    *(bytes<0>*)<sym> = t370;

    // 0x1409cc60e: add edi, esi
    *(bytes<0>*)<sym> = t371;

    // 0x1409cc621: test edi, 0xfffffff
    *(bytes<0>*)<sym> = t372;

    // 0x1409cc63d: movzx ecx, sil
    *(bytes<0>*)<sym> = t373;
    *(bytes<0>*)<sym> = t374;

    // 0x1409cc663: cmp rsi, 0xc
    *(bytes<0>*)<sym> = t375;

    // 0x1409cc667: adc r9d, 0
    *(bytes<0>*)<sym> = t376;

    // 0x1409cc6e0: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = v1055;
    *(uint8_t*)0x7fff001fedfe = v1053;
    *(uint8_t*)0x7fff001fedfd = v1051;
    *(uint8_t*)0x7fff001fedfc = v1049;
    *(uint8_t*)0x7fff001fedfb = v1047;
    *(uint8_t*)0x7fff001fedfa = v1045;
    *(uint8_t*)0x7fff001fedf9 = v1043;
    *(uint64_t*)0x7fff001fedf8 = v3458;

    // 0x1409cc70c: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t377;
    *(uint8_t*)0x7fff001fed8e = t378;
    *(uint8_t*)0x7fff001fed8d = t379;
    *(uint8_t*)0x7fff001fed8c = t380;
    *(uint8_t*)0x7fff001fed8b = t381;
    *(uint8_t*)0x7fff001fed8a = t382;
    *(uint8_t*)0x7fff001fed89 = t383;
    *(uint64_t*)0x7fff001fed88 = v3664;

    // 0x1409cc71d: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t384;
    *(uint8_t*)0x7fff001fedf6 = t385;
    *(uint8_t*)0x7fff001fedf5 = t386;
    *(uint8_t*)0x7fff001fedf4 = t387;
    *(uint8_t*)0x7fff001fedf3 = t388;
    *(uint8_t*)0x7fff001fedf2 = t389;
    *(uint8_t*)0x7fff001fedf1 = t390;
    *(uint64_t*)0x7fff001fedf0 = v3607;

    // 0x1409cc72e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t391;
    *(uint8_t*)0x7fff001fed96 = t392;
    *(uint8_t*)0x7fff001fed95 = t393;
    *(uint8_t*)0x7fff001fed94 = t394;
    *(uint8_t*)0x7fff001fed93 = t395;
    *(uint8_t*)0x7fff001fed92 = t396;
    *(uint8_t*)0x7fff001fed91 = t397;
    *(uint64_t*)0x7fff001fed90 = v3715;

    // 0x1409cc783: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t398;
    *(uint8_t*)0x7fff001fed9e = t399;
    *(uint8_t*)0x7fff001fed9d = t400;
    *(uint8_t*)0x7fff001fed9c = t401;
    *(uint8_t*)0x7fff001fed9b = t402;
    *(uint8_t*)0x7fff001fed9a = t403;
    *(uint8_t*)0x7fff001fed99 = t404;
    *(uint64_t*)0x7fff001fed98 = v3819;

    // 0x1409cc792: and ecx, ebx
    *(bytes<0>*)<sym> = t405;

    // 0x1409cc794: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t406;
    *(uint8_t*)0x7fff001fedee = t407;
    *(uint8_t*)0x7fff001feded = t408;
    *(uint8_t*)0x7fff001fedec = t409;
    *(uint8_t*)0x7fff001fedeb = t410;
    *(uint8_t*)0x7fff001fedea = t411;
    *(uint8_t*)0x7fff001fede9 = t412;
    *(uint64_t*)0x7fff001fede8 = v3842;

    // 0x1409cc7b9: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v2906;

    // 0x1409cc7cf: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3935;

    // 0x1409cc80c: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409cc814: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409cc867: mov qword ptr [rbp - 0x1e0], rbx
    *(uint8_t*)0x7fff001fec57 = 0xf5;
    *(uint8_t*)0x7fff001fec56 = 0x64;
    *(uint8_t*)0x7fff001fec55 = 0x31;
    *(uint8_t*)0x7fff001fec54 = 0x8f;
    *(uint8_t*)0x7fff001fec53 = 0x69;
    *(uint8_t*)0x7fff001fec52 = 0xe5;
    *(uint8_t*)0x7fff001fec51 = 0x8e;
    *(uint64_t*)0x7fff001fec50 = v4130;

    // 0x1409cc87d: mov qword ptr [rbp - 0x1e8], r11
    *(uint8_t*)0x7fff001fec4f = 0xe8;
    *(uint8_t*)0x7fff001fec4e = 0x7f;
    *(uint8_t*)0x7fff001fec4d = 0x90;
    *(uint8_t*)0x7fff001fec4c = 0x79;
    *(uint8_t*)0x7fff001fec4b = 0xac;
    *(uint8_t*)0x7fff001fec4a = 0xea;
    *(uint8_t*)0x7fff001fec49 = 0x46;
    *(uint64_t*)0x7fff001fec48 = v4157;

    // 0x1409cc888: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v4176;

    // 0x1409cc88f: mov dword ptr [rcx + rdi], eax
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x1409cc8e8: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4282;

    // 0x1409cc8f2: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v4301;

    // 0x1409cc920: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x28;
    *(uint8_t*)0x7fff001fecd6 = 0xb8;
    *(uint8_t*)0x7fff001fecd5 = 0xc6;
    *(uint8_t*)0x7fff001fecd4 = 0x6a;
    *(uint8_t*)0x7fff001fecd3 = 0x37;
    *(uint8_t*)0x7fff001fecd2 = 0x3a;
    *(uint8_t*)0x7fff001fecd1 = 0xb2;
    *(uint64_t*)0x7fff001fecd0 = v4370;

    // 0x1409cc931: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2887;

    // 0x1409cc938: movdqu xmmword ptr [rax + r15], xmm0
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint8_t*)0x7fff001fec08 = 0x0;
    *(uint8_t*)0x7fff001fec07 = 0xe8;
    *(uint8_t*)0x7fff001fec06 = 0x7f;
    *(uint8_t*)0x7fff001fec05 = 0x90;
    *(uint8_t*)0x7fff001fec04 = 0x79;
    *(uint8_t*)0x7fff001fec03 = 0xac;
    *(uint8_t*)0x7fff001fec02 = 0xea;
    *(uint8_t*)0x7fff001fec01 = 0x46;
    *(uint128_t*)0x7fff001fec00 = 0xe87f9079acea4670;

    // 0x1409cc9b7: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4547;

    // 0x1409cc9be: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x7f;
    *(uint8_t*)0x7fff001fec64 = 0xff;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x1f;
    *(uint8_t*)0x7fff001fec61 = 0xf0;
    *(uint64_t*)0x7fff001fec60 = v4562;

    // 0x1409cc9d7: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4527;

    // 0x1409cc9fb: mov qword ptr [rbp - 0x1d8], r12
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x7f;
    *(uint8_t*)0x7fff001fec5c = 0xff;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x1f;
    *(uint8_t*)0x7fff001fec59 = 0xee;
    *(uint64_t*)0x7fff001fec58 = v2673;

    // 0x1409cca3c: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x70;

    // 0x1409cca42: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x20;

    // 0x1409cca49: mov dword ptr [rbp - 0x88], edi
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1409cca56: cmp r13d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409cca6f: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4841;

    // 0x1409cca7c: cmp eax, edx
    *(bytes<0>*)<sym> = 0x4000;

    // 0x1409cca81: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4884;

    // 0x1409ccb0e: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4935;

    // 0x1409ccb46: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x40f8;

    // 0x1409ccb5d: mov dword ptr [rbp - 0x128], edx
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed08 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x1409ccb9e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb0c0d2e9755cab6;

    // 0x1409ccba4: mov dword ptr [rbp - 0x124], edx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint32_t*)0x7fff001fed0c = 0x0;

    // 0x1409ccbc3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5298;

    // 0x1409ccc1e: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x1;
    *(uint8_t*)0x7fff001fec73 = 0x40;
    *(uint8_t*)0x7fff001fec72 = 0x21;
    *(uint8_t*)0x7fff001fec71 = 0x5d;
    *(uint64_t*)0x7fff001fec70 = v5390;

    // 0x1409ccd18: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5668;

    // 0x1409ccd5f: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x845c0fa1b98c4616;

    // 0x1409ccd9a: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5818;

    // 0x1409ccde2: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5908;

    // 0x1409cce0c: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0xc2;
    *(uint8_t*)0x7fff001fec86 = 0x2a;
    *(uint8_t*)0x7fff001fec85 = 0x79;
    *(uint8_t*)0x7fff001fec84 = 0x99;
    *(uint8_t*)0x7fff001fec83 = 0xd7;
    *(uint8_t*)0x7fff001fec82 = 0x2c;
    *(uint8_t*)0x7fff001fec81 = 0x21;
    *(uint64_t*)0x7fff001fec80 = v5956;

    // 0x1409cce58: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x67;
    *(uint8_t*)0x7fff001fec96 = 0x52;
    *(uint8_t*)0x7fff001fec95 = 0xae;
    *(uint8_t*)0x7fff001fec94 = 0x6f;
    *(uint8_t*)0x7fff001fec93 = 0xe5;
    *(uint8_t*)0x7fff001fec92 = 0xf;
    *(uint8_t*)0x7fff001fec91 = 0xb6;
    *(uint64_t*)0x7fff001fec90 = v6050;

    // 0x1409ccea1: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x1f;
    *(uint8_t*)0x7fff001fec9e = 0xaf;
    *(uint8_t*)0x7fff001fec9d = 0xf8;
    *(uint8_t*)0x7fff001fec9c = 0xf6;
    *(uint8_t*)0x7fff001fec9b = 0x1a;
    *(uint8_t*)0x7fff001fec9a = 0x29;
    *(uint8_t*)0x7fff001fec99 = 0xf8;
    *(uint64_t*)0x7fff001fec98 = v6137;

    // 0x1409ccedc: mov qword ptr [rbp - 0x1c8], r11
    *(uint8_t*)0x7fff001fec6f = 0x1f;
    *(uint8_t*)0x7fff001fec6e = 0xaf;
    *(uint8_t*)0x7fff001fec6d = 0xcc;
    *(uint8_t*)0x7fff001fec6c = 0xd1;
    *(uint8_t*)0x7fff001fec6b = 0x67;
    *(uint8_t*)0x7fff001fec6a = 0x46;
    *(uint8_t*)0x7fff001fec69 = 0xfe;
    *(uint64_t*)0x7fff001fec68 = v6220;

    // 0x1409ccefd: and r10d, r15d
    *(bytes<0>*)<sym> = t413;

    // 0x1409ccf00: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t414;
    *(uint8_t*)0x7fff001fedee = t415;
    *(uint8_t*)0x7fff001feded = t416;
    *(uint8_t*)0x7fff001fedec = t417;
    *(uint8_t*)0x7fff001fedeb = t418;
    *(uint8_t*)0x7fff001fedea = t419;
    *(uint8_t*)0x7fff001fede9 = t420;
    *(uint64_t*)0x7fff001fede8 = v6269;

    // 0x1409ccfd2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6514;

    // 0x1409ccfe9: cmp r9, rcx
    *(bytes<0>*)<sym> = t421;

    // 0x1409ccfef: mov qword ptr [rbp - 0x180], rbx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v6555;

    // 0x1409cd032: cmp r10, rcx
    *(bytes<0>*)<sym> = t422;

    // 0x1409cd039: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = t423;
    *(uint8_t*)0x7fff001fee2f = t423;

    // 0x1409cd07e: cmp r10, rcx
    *(bytes<0>*)<sym> = t424;

    // 0x1409cd085: mov dword ptr [rbp - 0x120], esi
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint8_t*)0x7fff001fed10 = t425;
    *(uint32_t*)0x7fff001fed10 = t426;

    // 0x1409cd0ba: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t427;
    *(uint8_t*)0x7fff001fec7e = t428;
    *(uint8_t*)0x7fff001fec7d = t429;
    *(uint8_t*)0x7fff001fec7c = t430;
    *(uint8_t*)0x7fff001fec7b = t431;
    *(uint8_t*)0x7fff001fec7a = t432;
    *(uint8_t*)0x7fff001fec79 = t433;
    *(uint64_t*)0x7fff001fec78 = v6793;

    // 0x1409cd10b: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x4e;
    *(uint8_t*)0x7fff001fec8e = 0xb4;
    *(uint8_t*)0x7fff001fec8d = 0x96;
    *(uint8_t*)0x7fff001fec8c = 0xc2;
    *(uint8_t*)0x7fff001fec8b = 0xcd;
    *(uint8_t*)0x7fff001fec8a = 0x4d;
    *(uint8_t*)0x7fff001fec89 = 0xb9;
    *(uint64_t*)0x7fff001fec88 = v6884;

    // 0x1409cd159: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6989;

    // 0x1409cd160: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t434;
    *(uint8_t*)0x7fff001fedd6 = t435;
    *(uint8_t*)0x7fff001fedd5 = t436;
    *(uint8_t*)0x7fff001fedd4 = t437;
    *(uint8_t*)0x7fff001fedd3 = t438;
    *(uint8_t*)0x7fff001fedd2 = t439;
    *(uint8_t*)0x7fff001fedd1 = t440;
    *(uint64_t*)0x7fff001fedd0 = v7011;

    // 0x1409cd18f: mov qword ptr [rbp - 0x188], r14
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v6349;

    // 0x1409cd19d: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t441;
    *(uint8_t*)0x7fff001fedde = t442;
    *(uint8_t*)0x7fff001feddd = t443;
    *(uint8_t*)0x7fff001feddc = t444;
    *(uint8_t*)0x7fff001feddb = t418;
    *(uint8_t*)0x7fff001fedda = t419;
    *(uint8_t*)0x7fff001fedd9 = t420;
    *(uint64_t*)0x7fff001fedd8 = v7084;

    // 0x1409cd1f0: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = t445;
    *(uint8_t*)0x7fff001fecbe = t446;
    *(uint8_t*)0x7fff001fecbd = t447;
    *(uint8_t*)0x7fff001fecbc = t448;
    *(uint8_t*)0x7fff001fecbb = t449;
    *(uint8_t*)0x7fff001fecba = t450;
    *(uint8_t*)0x7fff001fecb9 = t451;
    *(uint64_t*)0x7fff001fecb8 = v7195;

    // 0x1409cd25b: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7184;

    // 0x1409cd262: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = t452;
    *(uint8_t*)0x7fff001fed86 = t453;
    *(uint8_t*)0x7fff001fed85 = t454;
    *(uint8_t*)0x7fff001fed84 = t455;
    *(uint8_t*)0x7fff001fed83 = t456;
    *(uint8_t*)0x7fff001fed82 = t457;
    *(uint8_t*)0x7fff001fed81 = t458;
    *(uint64_t*)0x7fff001fed80 = v7350;

    // 0x1409cd2bb: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7442;

    // 0x1409cd2c9: movzx edi, bl
    *(bytes<0>*)<sym> = t459;
    *(bytes<0>*)<sym> = t460;

    // 0x1409cd2cc: and edi, esi
    *(bytes<0>*)<sym> = t461;

    // 0x1409cd2d8: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t462;
    *(uint8_t*)0x7fff001fed96 = t463;
    *(uint8_t*)0x7fff001fed95 = t464;
    *(uint8_t*)0x7fff001fed94 = t465;
    *(uint8_t*)0x7fff001fed93 = t466;
    *(uint8_t*)0x7fff001fed92 = t467;
    *(uint8_t*)0x7fff001fed91 = t468;
    *(uint64_t*)0x7fff001fed90 = v7494;

    // 0x1409cd2e6: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t469;
    *(uint8_t*)0x7fff001fed7e = t470;
    *(uint8_t*)0x7fff001fed7d = t471;
    *(uint8_t*)0x7fff001fed7c = t472;
    *(uint8_t*)0x7fff001fed7b = t473;
    *(uint8_t*)0x7fff001fed7a = t474;
    *(uint8_t*)0x7fff001fed79 = t475;
    *(uint64_t*)0x7fff001fed78 = v7516;

    // 0x1409cd300: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v7182;

    // 0x1409cd330: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t476;
    *(uint8_t*)0x7fff001fed76 = t477;
    *(uint8_t*)0x7fff001fed75 = t478;
    *(uint8_t*)0x7fff001fed74 = t479;
    *(uint8_t*)0x7fff001fed73 = t480;
    *(uint8_t*)0x7fff001fed72 = t481;
    *(uint8_t*)0x7fff001fed71 = t482;
    *(uint64_t*)0x7fff001fed70 = v7596;

    // 0x1409cd34c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v7621;

    // 0x1409cd3a9: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t483;
    *(uint8_t*)0x7fff001fed66 = t484;
    *(uint8_t*)0x7fff001fed65 = t485;
    *(uint8_t*)0x7fff001fed64 = t486;
    *(uint8_t*)0x7fff001fed63 = t487;
    *(uint8_t*)0x7fff001fed62 = t488;
    *(uint8_t*)0x7fff001fed61 = t489;
    *(uint64_t*)0x7fff001fed60 = v7735;

    // 0x1409cd41e: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7833;

    // 0x1409cd436: cmp ecx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0xe7;

    // 0x1409cd46f: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t490;
    *(uint8_t*)0x7fff001fedae = t491;
    *(uint8_t*)0x7fff001fedad = t492;
    *(uint8_t*)0x7fff001fedac = t493;
    *(uint8_t*)0x7fff001fedab = t494;
    *(uint8_t*)0x7fff001fedaa = t495;
    *(uint8_t*)0x7fff001feda9 = t496;
    *(uint64_t*)0x7fff001feda8 = v7972;

    // 0x1409cd4a2: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t497;
    *(uint8_t*)0x7fff001fedb6 = t498;
    *(uint8_t*)0x7fff001fedb5 = t499;
    *(uint8_t*)0x7fff001fedb4 = t500;
    *(uint8_t*)0x7fff001fedb3 = t501;
    *(uint8_t*)0x7fff001fedb2 = t502;
    *(uint8_t*)0x7fff001fedb1 = t503;
    *(uint64_t*)0x7fff001fedb0 = v8033;

    // 0x1409cd4f3: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x52;
    *(uint8_t*)0x7fff001fedbe = 0x39;
    *(uint8_t*)0x7fff001fedbd = 0x58;
    *(uint8_t*)0x7fff001fedbc = 0x66;
    *(uint8_t*)0x7fff001fedbb = 0xf0;
    *(uint8_t*)0x7fff001fedba = 0xc0;
    *(uint8_t*)0x7fff001fedb9 = 0xce;
    *(uint64_t*)0x7fff001fedb8 = v8130;

    // 0x1409cd517: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x35;
    *(uint8_t*)0x7fff001feda6 = 0x96;
    *(uint8_t*)0x7fff001feda5 = 0x9c;
    *(uint8_t*)0x7fff001feda4 = 0x8e;
    *(uint8_t*)0x7fff001feda3 = 0x6;
    *(uint8_t*)0x7fff001feda2 = 0x3a;
    *(uint8_t*)0x7fff001feda1 = 0xf9;
    *(uint64_t*)0x7fff001feda0 = v8112;

    // 0x1409cd548: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0xca;
    *(uint8_t*)0x7fff001fedfe = 0xb8;
    *(uint8_t*)0x7fff001fedfd = 0xd6;
    *(uint8_t*)0x7fff001fedfc = 0x97;
    *(uint8_t*)0x7fff001fedfb = 0x10;
    *(uint8_t*)0x7fff001fedfa = 0x42;
    *(uint8_t*)0x7fff001fedf9 = 0xd1;
    *(uint64_t*)0x7fff001fedf8 = v8234;

    // 0x1409cd55f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xad;
    *(uint8_t*)0x7fff001fedc6 = 0x28;
    *(uint8_t*)0x7fff001fedc5 = 0xe6;
    *(uint8_t*)0x7fff001fedc4 = 0x57;
    *(uint8_t*)0x7fff001fedc3 = 0xf;
    *(uint8_t*)0x7fff001fedc2 = 0x43;
    *(uint8_t*)0x7fff001fedc1 = 0x56;
    *(uint64_t*)0x7fff001fedc0 = v8253;

    // 0x1409cd587: mov dword ptr [rbp - 0x110], r10d
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x2;
    *(uint8_t*)0x7fff001fed20 = 0x6a;
    *(uint32_t*)0x7fff001fed20 = 0x26a;

    // 0x1409cd594: mov dword ptr [rbp - 0x114], ecx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x3;
    *(uint8_t*)0x7fff001fed1d = 0xa8;
    *(uint8_t*)0x7fff001fed1c = 0xa8;
    *(uint32_t*)0x7fff001fed1c = 0x3a8a8;

    // 0x1409cd59a: mov dword ptr [rbp - 0x18], edi
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x1;
    *(uint8_t*)0x7fff001fee18 = 0x84;
    *(uint32_t*)0x7fff001fee18 = 0x184;

    // 0x1409cd5a3: mov dword ptr [rbp - 0x10c], eax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0xb4;
    *(uint32_t*)0x7fff001fed24 = 0xb4;

    // 0x1409cd5e4: mov dword ptr [rbp - 0x11c], ecx
    *(uint8_t*)0x7fff001fed17 = 0xe4;
    *(uint8_t*)0x7fff001fed16 = 0xa;
    *(uint8_t*)0x7fff001fed15 = 0x4;
    *(uint8_t*)0x7fff001fed14 = 0x60;
    *(uint32_t*)0x7fff001fed14 = 0xe40a0460;

    // 0x1409cd5f5: mov dword ptr [rbp - 0xf8], r14d
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x2;
    *(uint8_t*)0x7fff001fed39 = 0xf8;
    *(uint8_t*)0x7fff001fed38 = 0xa8;
    *(uint32_t*)0x7fff001fed38 = 0x2f8a8;

    // 0x1409cd61b: mov dword ptr [rbp - 0x118], eax
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0xa0;
    *(uint8_t*)0x7fff001fed18 = 0x20;
    *(uint32_t*)0x7fff001fed18 = 0xa020;

    // 0x1409cd626: mov dword ptr [rbp - 0x108], esi
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x2;
    *(uint8_t*)0x7fff001fed28 = 0x75;
    *(uint32_t*)0x7fff001fed28 = 0x275;

    // 0x1409cd641: mov dword ptr [rbp - 0xf4], esi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0xd5;
    *(uint32_t*)0x7fff001fed3c = 0xd5;

    // 0x1409cd65c: mov dword ptr [rbp - 0x28], r9d
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0xd;
    *(uint8_t*)0x7fff001fee09 = 0xc8;
    *(uint32_t*)0x7fff001fee08 = 0xdc8a8;

    // 0x1409cd666: mov dword ptr [rbp - 0xfc], r11d
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0xbc;
    *(uint8_t*)0x7fff001fed34 = 0xc8;
    *(uint32_t*)0x7fff001fed34 = 0xbcc8;

    // 0x1409cd67b: mov dword ptr [rbp - 0xf0], r12d
    *(uint8_t*)0x7fff001fed43 = 0xf0;
    *(uint8_t*)0x7fff001fed42 = 0xc0;
    *(uint8_t*)0x7fff001fed41 = 0xce;
    *(uint8_t*)0x7fff001fed40 = 0x6a;
    *(uint32_t*)0x7fff001fed40 = 0xf0c0ce6a;

    // 0x1409cd68f: mov dword ptr [rbp - 0x100], r10d
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint8_t*)0x7fff001fed30 = 0x22;
    *(uint32_t*)0x7fff001fed30 = 0x22;

    // 0x1409cd699: mov dword ptr [rbp - 0x104], ecx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x74;
    *(uint32_t*)0x7fff001fed2c = 0x74;

    // 0x1409cd6a1: cmp eax, r9d
    *(bytes<0>*)<sym> = 0xe000;

    // 0x1409cd6a7: mov dword ptr [rbp - 0x14], ecx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint32_t*)0x7fff001fee1c = 0x1;

    // 0x1409cd6d5: shr dword ptr [rbp - 0x30], 0xa
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x13;

    // 0x1409cd6e1: shr dword ptr [rbp - 0x20], 0xa
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x6c;

    // 0x1409cd6eb: cmp dword ptr [rbp - 0x114], eax
    *(bytes<0>*)<sym> = 0xfff5e000;

    // 0x1409cd6f8: mov dword ptr [rbp - 0xec], r11d
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0xce;
    *(uint8_t*)0x7fff001fed44 = 0x6a;
    *(uint32_t*)0x7fff001fed44 = 0xce6a;

    // 0x1409cd70d: cmp edi, dword ptr [rbp - 0x150]
    *(bytes<0>*)<sym> = 0xce1a;

    // 0x1409cd717: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x20;

    // 0x1409cd736: mov qword ptr [r11 + rsi], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x21;
    *(uint8_t*)0x7fff001ff009 = 0x5d;
    *(uint64_t*)0x7fff001ff008 = v8887;

    // 0x1409cd776: cmp dword ptr [rbp - 0xf8], r8d
    *(bytes<0>*)<sym> = 0xfff53000;

    // 0x1409cd7ca: cmp ebx, dword ptr [rbp - 0xfc]
    *(bytes<0>*)<sym> = 0xb5800;

    // 0x1409cd7ee: cmp ebx, dword ptr [rbp - 0xec]
    *(bytes<0>*)<sym> = 0x1c14c8;

    // 0x1409cd8de: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t504;
    *(uint8_t*)0x7fff001fee46 = t505;
    *(uint8_t*)0x7fff001fee45 = t506;
    *(uint8_t*)0x7fff001fee44 = t507;
    *(uint8_t*)0x7fff001fee43 = t508;
    *(uint8_t*)0x7fff001fee42 = t509;
    *(uint8_t*)0x7fff001fee41 = t510;
    *(uint64_t*)0x7fff001fee40 = v9422;

    // 0x1409cd8e9: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t511;
    *(uint8_t*)0x7fff001fee4e = t512;
    *(uint8_t*)0x7fff001fee4d = t513;
    *(uint8_t*)0x7fff001fee4c = t514;
    *(uint8_t*)0x7fff001fee4b = t515;
    *(uint8_t*)0x7fff001fee4a = t516;
    *(uint8_t*)0x7fff001fee49 = t517;
    *(uint64_t*)0x7fff001fee48 = v9435;

    // 0x1409cd8f5: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t518;
    *(uint8_t*)0x7fff001fee76 = t519;
    *(uint8_t*)0x7fff001fee75 = t520;
    *(uint8_t*)0x7fff001fee74 = t521;
    *(uint8_t*)0x7fff001fee73 = t522;
    *(uint8_t*)0x7fff001fee72 = t523;
    *(uint8_t*)0x7fff001fee71 = t524;
    *(uint64_t*)0x7fff001fee70 = v9448;

    // 0x1409cd901: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t525;
    *(uint8_t*)0x7fff001fee8e = t526;
    *(uint8_t*)0x7fff001fee8d = t527;
    *(uint8_t*)0x7fff001fee8c = t528;
    *(uint8_t*)0x7fff001fee8b = t529;
    *(uint8_t*)0x7fff001fee8a = t530;
    *(uint8_t*)0x7fff001fee89 = t531;
    *(uint64_t*)0x7fff001fee88 = v9461;

    // 0x1409cd90d: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t532;
    *(uint8_t*)0x7fff001feece = t533;
    *(uint8_t*)0x7fff001feecd = t534;
    *(uint8_t*)0x7fff001feecc = t535;
    *(uint8_t*)0x7fff001feecb = t536;
    *(uint8_t*)0x7fff001feeca = t537;
    *(uint8_t*)0x7fff001feec9 = t538;
    *(uint64_t*)0x7fff001feec8 = v9474;

    // 0x1409cd91c: mov qword ptr [r12 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9487;

    // 0x1409cd92b: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t539;
    *(uint8_t*)0x7fff001fef2e = t540;
    *(uint8_t*)0x7fff001fef2d = t541;
    *(uint8_t*)0x7fff001fef2c = t542;
    *(uint8_t*)0x7fff001fef2b = t543;
    *(uint8_t*)0x7fff001fef2a = t544;
    *(uint8_t*)0x7fff001fef29 = t545;
    *(uint64_t*)0x7fff001fef28 = v9500;

    // 0x1409cd933: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t546;
    *(uint8_t*)0x7fff001fef36 = t547;
    *(uint8_t*)0x7fff001fef35 = t548;
    *(uint8_t*)0x7fff001fef34 = t549;
    *(uint8_t*)0x7fff001fef33 = t550;
    *(uint8_t*)0x7fff001fef32 = t551;
    *(uint8_t*)0x7fff001fef31 = t552;
    *(uint64_t*)0x7fff001fef30 = v9249;

    // 0x1409cd93b: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t553;
    *(uint8_t*)0x7fff001fef3e = t554;
    *(uint8_t*)0x7fff001fef3d = t555;
    *(uint8_t*)0x7fff001fef3c = t556;
    *(uint8_t*)0x7fff001fef3b = t557;
    *(uint8_t*)0x7fff001fef3a = t558;
    *(uint8_t*)0x7fff001fef39 = t559;
    *(uint64_t*)0x7fff001fef38 = v9302;

    // 0x1409cd956: or eax, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t560;

    // 0x1409cd9ca: mov edx, dword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = t426;

    // 0x1409cda7f: mov qword ptr [r12 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t561;
    *(uint8_t*)0x7fff001fef66 = t562;
    *(uint8_t*)0x7fff001fef65 = t563;
    *(uint8_t*)0x7fff001fef64 = t564;
    *(uint8_t*)0x7fff001fef63 = t565;
    *(uint8_t*)0x7fff001fef62 = t566;
    *(uint8_t*)0x7fff001fef61 = t567;
    *(uint64_t*)0x7fff001fef60 = v9405;

    // 0x1409cda8d: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t568;
    *(uint8_t*)0x7fff001fef96 = t569;
    *(uint8_t*)0x7fff001fef95 = t570;
    *(uint8_t*)0x7fff001fef94 = t571;
    *(uint8_t*)0x7fff001fef93 = t572;
    *(uint8_t*)0x7fff001fef92 = t573;
    *(uint8_t*)0x7fff001fef91 = t574;
    *(uint64_t*)0x7fff001fef90 = v9621;

    // 0x1409cda95: mov qword ptr [r12 + 0x168], r11
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9887;

    // 0x1409cda9d: mov qword ptr [r12 + 0x160], rbx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9879;

    // 0x1409cdafd: mov ecx, dword ptr [rbp - 0x168]
    *(bytes<0>*)<sym> = t575;

    // 0x1409cdb7a: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t576;
    *(uint8_t*)0x7fff001fefb6 = t577;
    *(uint8_t*)0x7fff001fefb5 = t578;
    *(uint8_t*)0x7fff001fefb4 = t579;
    *(uint8_t*)0x7fff001fefb3 = t580;
    *(uint8_t*)0x7fff001fefb2 = t581;
    *(uint8_t*)0x7fff001fefb1 = t582;
    *(uint64_t*)0x7fff001fefb0 = v10149;

    // 0x1409cdbf9: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v10262;

    // 0x1403b6cb5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x6c;
    *(uint64_t*)0x7fff001fee38 = 0x1403b6cba;

    // 0x1403b6cc2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x6c;
    *(uint64_t*)0x7fff001feff8 = 0x1403b6cc6;

    // 0x140215de8: push r14
    *(uint8_t*)0x7fff001feff7 = t583;
    *(uint8_t*)0x7fff001feff6 = t584;
    *(uint8_t*)0x7fff001feff5 = t585;
    *(uint8_t*)0x7fff001feff4 = t586;
    *(uint8_t*)0x7fff001feff3 = t587;
    *(uint8_t*)0x7fff001feff2 = t588;
    *(uint8_t*)0x7fff001feff1 = t589;
    *(uint64_t*)0x7fff001feff0 = v10509;

    // 0x140215dea: push rsi
    *(uint8_t*)0x7fff001fefef = t590;
    *(uint8_t*)0x7fff001fefee = t591;
    *(uint8_t*)0x7fff001fefed = t592;
    *(uint8_t*)0x7fff001fefec = t593;
    *(uint8_t*)0x7fff001fefeb = t594;
    *(uint8_t*)0x7fff001fefea = t595;
    *(uint8_t*)0x7fff001fefe9 = t596;
    *(uint64_t*)0x7fff001fefe8 = v10517;

    // 0x140215deb: push rdi
    *(uint8_t*)0x7fff001fefe7 = t597;
    *(uint8_t*)0x7fff001fefe6 = t598;
    *(uint8_t*)0x7fff001fefe5 = t599;
    *(uint8_t*)0x7fff001fefe4 = t600;
    *(uint8_t*)0x7fff001fefe3 = t601;
    *(uint8_t*)0x7fff001fefe2 = t602;
    *(uint8_t*)0x7fff001fefe1 = t603;
    *(uint64_t*)0x7fff001fefe0 = v10549;

    // 0x140215dec: push rbx
    *(uint8_t*)0x7fff001fefdf = t604;
    *(uint8_t*)0x7fff001fefde = t605;
    *(uint8_t*)0x7fff001fefdd = t606;
    *(uint8_t*)0x7fff001fefdc = t607;
    *(uint8_t*)0x7fff001fefdb = t608;
    *(uint8_t*)0x7fff001fefda = t609;
    *(uint8_t*)0x7fff001fefd9 = t610;
    *(uint64_t*)0x7fff001fefd8 = v10547;

    // 0x140215e41: mov ecx, eax
    *(bytes<0>*)<sym> = t611;

    // 0x140215e43: and ecx, 0x7f
    *(bytes<0>*)<sym> = t612;

    // 0x140215e62: mov dword ptr [rsp + 0x28], edx
    *(uint8_t*)0x7fff001fefbb = t613;
    *(uint8_t*)0x7fff001fefba = t614;
    *(uint8_t*)0x7fff001fefb9 = t615;
    *(uint32_t*)0x7fff001fefb8 = t616;

    // 0x140215e6b: mov qword ptr [rsp + 0x20], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xef;
    *(uint64_t*)0x7fff001fefb0 = v10749;

    // 0x140215e78: call r10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x21;
    *(uint8_t*)0x7fff001fef89 = 0x5e;
    *(uint64_t*)0x7fff001fef88 = 0x140215e7b;

    // 0x9841cc8348e8e7ea: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t617;
    *(uint8_t*)0x1aa2a1766816370 = t617;

    // 0x9841cc8348e8e7ec: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t618;
    *(uint8_t*)0x1aa2a1766816370 = t618;

    // 0x9841cc8348e8e7ee: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t619;
    *(uint8_t*)0x1aa2a1766816370 = t619;

    // 0x9841cc8348e8e7f0: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t620;
    *(uint8_t*)0x1aa2a1766816370 = t620;

    // 0x9841cc8348e8e7f2: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t621;
    *(uint8_t*)0x1aa2a1766816370 = t621;

    // 0x9841cc8348e8e7f4: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t622;
    *(uint8_t*)0x1aa2a1766816370 = t622;

    // 0x9841cc8348e8e7f6: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t623;
    *(uint8_t*)0x1aa2a1766816370 = t623;

    // 0x9841cc8348e8e7f8: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t624;
    *(uint8_t*)0x1aa2a1766816370 = t624;

    // 0x9841cc8348e8e7fa: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t625;
    *(uint8_t*)0x1aa2a1766816370 = t625;

    // 0x9841cc8348e8e7fc: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t626;
    *(uint8_t*)0x1aa2a1766816370 = t626;

    // 0x9841cc8348e8e7fe: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t627;
    *(uint8_t*)0x1aa2a1766816370 = t627;

    // 0x9841cc8348e8e800: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t628;
    *(uint8_t*)0x1aa2a1766816370 = t628;

    // 0x9841cc8348e8e802: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t629;
    *(uint8_t*)0x1aa2a1766816370 = t629;

    // 0x9841cc8348e8e804: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t630;
    *(uint8_t*)0x1aa2a1766816370 = t630;

    // 0x9841cc8348e8e806: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t631;
    *(uint8_t*)0x1aa2a1766816370 = t631;

    // 0x9841cc8348e8e808: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t632;
    *(uint8_t*)0x1aa2a1766816370 = t632;

    // 0x9841cc8348e8e80a: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t633;
    *(uint8_t*)0x1aa2a1766816370 = t633;

    // 0x9841cc8348e8e80c: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t634;
    *(uint8_t*)0x1aa2a1766816370 = t634;

    // 0x9841cc8348e8e80e: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t635;
    *(uint8_t*)0x1aa2a1766816370 = t635;

    // 0x9841cc8348e8e810: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t636;
    *(uint8_t*)0x1aa2a1766816370 = t636;

    // 0x9841cc8348e8e812: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t637;
    *(uint8_t*)0x1aa2a1766816370 = t637;

    // 0x9841cc8348e8e814: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t638;
    *(uint8_t*)0x1aa2a1766816370 = t638;

    // 0x9841cc8348e8e816: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t639;
    *(uint8_t*)0x1aa2a1766816370 = t639;

    // 0x9841cc8348e8e818: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t640;
    *(uint8_t*)0x1aa2a1766816370 = t640;

    // 0x9841cc8348e8e81a: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t641;
    *(uint8_t*)0x1aa2a1766816370 = t641;

    // 0x9841cc8348e8e81c: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t642;
    *(uint8_t*)0x1aa2a1766816370 = t642;

    // 0x9841cc8348e8e81e: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t643;
    *(uint8_t*)0x1aa2a1766816370 = t643;

    // 0x9841cc8348e8e820: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t644;
    *(uint8_t*)0x1aa2a1766816370 = t644;

    // 0x9841cc8348e8e822: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t645;
    *(uint8_t*)0x1aa2a1766816370 = t645;

    // 0x9841cc8348e8e824: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t646;
    *(uint8_t*)0x1aa2a1766816370 = t646;

    // 0x9841cc8348e8e826: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t647;
    *(uint8_t*)0x1aa2a1766816370 = t647;

    // 0x9841cc8348e8e828: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t648;
    *(uint8_t*)0x1aa2a1766816370 = t648;

    // 0x9841cc8348e8e82a: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t649;
    *(uint8_t*)0x1aa2a1766816370 = t649;

    // 0x9841cc8348e8e82c: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t650;
    *(uint8_t*)0x1aa2a1766816370 = t650;

    // 0x9841cc8348e8e82e: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t651;
    *(uint8_t*)0x1aa2a1766816370 = t651;

    // 0x9841cc8348e8e830: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t652;
    *(uint8_t*)0x1aa2a1766816370 = t652;

    // 0x9841cc8348e8e832: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t653;
    *(uint8_t*)0x1aa2a1766816370 = t653;

    // 0x9841cc8348e8e834: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t654;
    *(uint8_t*)0x1aa2a1766816370 = t654;

    // 0x9841cc8348e8e836: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t655;
    *(uint8_t*)0x1aa2a1766816370 = t655;

    // 0x9841cc8348e8e838: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t656;
    *(uint8_t*)0x1aa2a1766816370 = t656;

    // 0x9841cc8348e8e83a: add byte ptr [rax], al
    *(uint8_t*)0x1aa2a1766816370 = t657;
    *(uint8_t*)0x1aa2a1766816370 = t657;
```
