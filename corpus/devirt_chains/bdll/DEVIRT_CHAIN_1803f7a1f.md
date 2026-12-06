# Devirtualized pseudocode — chain bdll_1803f7a1f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f7a1f` |
| seed | `0x9afd6b67642ad5f3` |
| insns_emulated | `865` |
| expected_insns | `6981` |
| halt_reason | `cpu_fault=3 (disasm='cvtsi2ss xmm0, rax' va=0x1803ca556)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803ca556` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 755 |
| raw mem_writes | 1046 |
| stmts after lifting | 1801 |
| constant-only writes before fold | 987 |
| constant-only writes after fold  | 987 |
| byte-stores coalesced | 98 |
| stmts killed by DCE | 433 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x1803ca549
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fee38
   rip = 0x1803ca556
```

## CSE common sub-expressions

```
    t1 = (v2815 - v2884)
    t2 = (0x40 + v3161)
    t3 = (v3176 & v3174)
    t4 = (v3185 >> 0x22)
    t5 = zext<?>(v3202)
    t6 = (v3203 << 0x22)
    t7 = (v3211 | v3178)
    t8 = -(v3225)
    t9 = (v3345 + v3225)
   t10 = (v3459 >> 0x23)
   t11 = (0x28 + v3240)
   t12 = (v3468 & v3370)
   t13 = zext<?>(v3485)
   t14 = zext<?>(v3488)
   t15 = (v3489 << 0x23)
   t16 = (v3470 - v3309)
   t17 = (v3504 + v3497)
   t18 = (v3240 + 0x50)
   t19 = (v3535 & v3370)
   t20 = zext<?>(v3558)
   t21 = (v3559 << 0x23)
   t22 = (v3543 - v3309)
   t23 = (v3574 + v3567)
   t24 = (v3594 ^ v3592)
   t25 = (v3596 * v3592)
   t26 = (v3607 >> 0x3c)
   t27 = (v3616 >> 0x20)
   t28 = (v3618 >> (zext<64>(extract<7:0>(v3609)) & 0x3f))
   t29 = (v3625 ^ v3603)
   t30 = (v3641 ^ v3639)
   t31 = (v3643 * v3639)
   t32 = (v3654 >> 0x3c)
   t33 = (v3663 >> 0x20)
   t34 = (v3665 >> (zext<64>(extract<7:0>(v3656)) & 0x3f))
   t35 = (v3632 * v3592)
   t36 = (v3672 ^ v3650)
   t37 = (v3683 * v3639)
   t38 = (v3696 ^ v3694)
   t39 = (v3698 * v3694)
   t40 = (v3709 >> 0x3c)
   t41 = (v3718 >> 0x20)
   t42 = (v3720 >> (zext<64>(extract<7:0>(v3711)) & 0x3f))
   t43 = (v3727 ^ v3705)
   t44 = (v3734 * v3694)
   t45 = (v3741 ^ v3679)
   t46 = (v3752 ^ v3745)
   t47 = (v3763 ^ v3761)
   t48 = (v3765 * v3761)
   t49 = (v3776 >> 0x3c)
   t50 = (v3785 >> 0x20)
   t51 = (v3787 >> (zext<64>(extract<7:0>(v3778)) & 0x3f))
   t52 = (v3794 ^ v3772)
   t53 = (v3801 * v3761)
   t54 = (v3808 ^ v3679)
   t55 = (v3819 ^ v3812)
   t56 = (v3690 ^ v3679)
   t57 = (v3861 + v3843)
   t58 = (v3821 | v3754)
   t59 = concat(0x0, ((v3883 == 1) ? 0x1 : 0x0))
   t60 = (v3242 ^ v3887)
   t61 = (v3889 * v3887)
   t62 = (v3900 >> 0x3c)
   t63 = (v3909 >> 0x20)
   t64 = (v3911 >> (zext<64>(extract<7:0>(v3902)) & 0x3f))
   t65 = (v3918 ^ v3896)
   t66 = (v3925 * v3887)
   t67 = (v3932 ^ v3679)
   t68 = concat(0x0, ((v3951 == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v3957)
   t70 = (v3863 * v3958)
   t71 = (v3980 - v3976)
   t72 = (v3982 + 0xf6e0)
   t73 = (v4002 ^ v3998)
   t74 = (v4004 * v3998)
   t75 = (v4015 >> 0x3c)
   t76 = (v4024 >> 0x20)
   t77 = (v4026 >> (zext<64>(extract<7:0>(v4017)) & 0x3f))
   t78 = (v4040 + v3976)
   t79 = (v4033 ^ v4011)
   t80 = (v4052 * v3998)
   t81 = (v4065 ^ v4063)
   t82 = (v4067 * v4063)
   t83 = (v4078 >> 0x3c)
   t84 = (v4087 >> 0x20)
   t85 = (v4089 >> (zext<64>(extract<7:0>(v4080)) & 0x3f))
   t86 = (v4096 ^ v4074)
   t87 = (v4103 * v4063)
   t88 = (v4149 - v4044)
   t89 = (v4059 ^ v4110)
   t90 = concat(0x7fff001fee, ((v4202 == 1) ? 0x1 : 0x0))
   t91 = (v4212 ^ v4210)
   t92 = (v4216 * v4210)
   t93 = (v4227 >> 0x3c)
   t94 = (v4236 >> 0x20)
   t95 = (v4238 >> (zext<64>(extract<7:0>(v4229)) & 0x3f))
   t96 = (v4245 ^ v4223)
   t97 = (v4252 * v4210)
   t98 = (v4259 ^ v4110)
   t99 = concat(0x0, ((v4278 == 1) ? 0x1 : 0x0))
  t100 = (v4288 ^ v4286)
  t101 = (v4290 * v4286)
  t102 = (v4301 >> 0x3c)
  t103 = (v4310 >> 0x20)
  t104 = (v4312 >> (zext<64>(extract<7:0>(v4303)) & 0x3f))
  t105 = (v4319 ^ v4297)
  t106 = (v4341 * v4286)
  t107 = (v4348 ^ v4110)
  t108 = concat(0xdd6762cc04454, ((v4367 == 1) ? 0x1 : 0x0))
  t109 = (v4377 ^ v4375)
  t110 = (v4379 * v4375)
  t111 = (v4390 >> 0x3c)
  t112 = (v4399 >> 0x20)
  t113 = (v4401 >> (zext<64>(extract<7:0>(v4392)) & 0x3f))
  t114 = (v4408 ^ v4386)
  t115 = (v4428 * v4375)
  t116 = (v4435 ^ v4110)
  t117 = (v4457 - v4044)
  t118 = (v4459 - v4467)
  t119 = (v4477 + v4469)
  t120 = concat(0x0, (((v4278 == 1) ? 0x1 : 0x0) & ((v4202 == 1) ? 0x1 : 0x0)))
  t121 = concat(0x0, ((((v4278 == 1) ? 0x1 : 0x0) & ((v4202 == 1) ? 0x1 : 0x0)) & ((v4367 == 1) ? 0x1 : 0x0)))
  t122 = zext<?>(v4504)
  t123 = zext<?>(v4507)
  t124 = (v4479 * v4508)
  t125 = (v4467 + v4526)
  t126 = (v4552 + v4044)
  t127 = (v4573 - v4565)
  t128 = (v4565 + v4596)
  t129 = (v4722 - v4672)
  t130 = (v5125 - v4044)
  t131 = (v5127 - v4172)
  t132 = (v5135 - v4526)
  t133 = (v5143 - v4596)
  t134 = (v5167 + v5159)
  t135 = (v4044 + v3227)
  t136 = (v5177 + v4552)
  t137 = (v5185 + v4596)
  t138 = (v5209 + v5201)
  t139 = (v5266 - v5268)
  t140 = (v5268 + v5366)
  t141 = (v5458 - v5370)
  t142 = -(v5526)
  t143 = -(v5657)
  t144 = (v5667 * v3958)
  t145 = (v5657 + v5669)
  t146 = -(v5673)
  t147 = (v5669 + v5689)
  t148 = (v5659 - v5693)
  t149 = (v5673 + v5689)
  t150 = (v5709 - v5689)
  t151 = (v5727 | v4159)
  t152 = (v5729 * v5701)
  t153 = (v5719 - v5736)
  t154 = (v5717 + v5736)
  t155 = (v5701 - v5736)
  t156 = (v5761 + v5757)
  t157 = (v5769 - v5757)
  t158 = concat(0xd653a382dad41a, ((v4367 == 1) ? 0x1 : 0x0))
  t159 = concat(0xd653a382dad41a, (((v4367 == 1) ? 0x1 : 0x0) & ((v4202 == 1) ? 0x1 : 0x0)))
  t160 = concat(0xd653a382dad41a, ((((v4367 == 1) ? 0x1 : 0x0) & ((v4202 == 1) ? 0x1 : 0x0)) & ((v4278 == 1) ? 0x1 : 0x0)))
  t161 = zext<?>(v6078)
  t162 = zext<?>(v6081)
  t163 = (v6053 * v6082)
  t164 = (v6045 * v6082)
  t165 = (v5943 + v6093)
  t166 = ((v5953 + v6089) + zext<?>(v6099))
  t167 = (v6142 - v6093)
  t168 = (v6152 - (v6089 + zext<?>(v6162)))
  t169 = (v6176 + v6160)
  t170 = ((v6186 + v6168) + zext<?>(v6180))
  t171 = (v6097 + v6200)
  t172 = ((v6105 + v6196) + zext<?>(v6206))
  t173 = (v6013 - v6093)
  t174 = (v6021 - (v6089 + zext<?>(v6264)))
  t175 = (v6262 - v6200)
  t176 = (v6270 - (v6196 + zext<?>(v6280)))
  t177 = (v6212 + zext<?>(v6304))
  t178 = (v6357 * v6365)
  t179 = (v6379 - v6371)
  t180 = (v6409 - v6389)
  t181 = (v6389 + v6393)
  t182 = (v6411 - v6393)
  t183 = (v6435 - v6419)
  t184 = (v6419 + v6447)
  t185 = (v6427 - v6447)
  t186 = (v6467 - v6451)
  t187 = (v6469 * v6477)
  t188 = (v6451 + v6479)
  t189 = (v6459 - v6479)
  t190 = (v6491 + v6499)
  t191 = (v6501 + 0x66cf0)
  t192 = (v6483 + v6513)
  t193 = (v6491 - v6513)
  t194 = (v6525 + v6499)
  t195 = (v6533 + 0x126c1)
  t196 = (v6563 - v6555)
  t197 = (v6600 + v3843)
  t198 = (v6608 * v6365)
  t199 = (v6620 - v6616)
  t200 = (v6630 + v6622)
  t201 = (v6622 + v4439)
  t202 = (v6616 + v6648)
  t203 = (v6640 - v6648)
  t204 = (v6668 - v6652)
  t205 = (v6652 + v6678)
  t206 = (v6660 - v6678)
  t207 = (v6698 + v6690)
  t208 = (v6700 * v6477)
  t209 = (v6708 + v6682)
  t210 = (v6720 - v6712)
  t211 = (v6866 | v6365)
  t212 = (v6875 * v6868)
  t213 = (v6868 * v6881)
  t214 = (v6887 + v6883)
  t215 = (v6883 - v6897)
  t216 = (v6909 + v6901)
  t217 = (v6911 * v6477)
  t218 = (v6901 - v6919)
  t219 = (v6931 + v6923)
  t220 = (v6923 - v6941)
  t221 = (v6955 + v6953)
  t222 = (v6977 + v6969)
  t223 = (v6877 + v3244)
  t224 = (v6991 + v6897)
  t225 = (v6999 + v6919)
  t226 = (v7007 + v6941)
  t227 = (v7039 + v7031)
  t228 = (v7041 + v5234)
  t229 = extract<63:56>(v2059)
  t230 = extract<55:48>(v2059)
  t231 = extract<47:40>(v2059)
  t232 = extract<39:32>(v2059)
  t233 = extract<31:24>(v2059)
  t234 = extract<23:16>(v2059)
  t235 = extract<15:8>(v2059)
  t236 = extract<63:56>(v2050)
  t237 = extract<55:48>(v2050)
  t238 = extract<47:40>(v2050)
  t239 = extract<39:32>(v2050)
  t240 = extract<31:24>(v2050)
  t241 = extract<23:16>(v2050)
  t242 = extract<15:8>(v2050)
  t243 = extract<63:56>(v2056)
  t244 = extract<55:48>(v2056)
  t245 = extract<47:40>(v2056)
  t246 = extract<39:32>(v2056)
  t247 = extract<31:24>(v2056)
  t248 = extract<23:16>(v2056)
  t249 = extract<15:8>(v2056)
  t250 = extract<63:56>(v2048)
  t251 = extract<55:48>(v2048)
  t252 = extract<47:40>(v2048)
  t253 = extract<39:32>(v2048)
  t254 = extract<31:24>(v2048)
  t255 = extract<23:16>(v2048)
  t256 = extract<15:8>(v2048)
  t257 = extract<63:56>(v2049)
  t258 = extract<55:48>(v2049)
  t259 = extract<47:40>(v2049)
  t260 = extract<39:32>(v2049)
  t261 = extract<31:24>(v2049)
  t262 = extract<23:16>(v2049)
  t263 = extract<15:8>(v2049)
  t264 = extract<63:56>(v2055)
  t265 = extract<55:48>(v2055)
  t266 = extract<47:40>(v2055)
  t267 = extract<39:32>(v2055)
  t268 = extract<31:24>(v2055)
  t269 = extract<23:16>(v2055)
  t270 = extract<15:8>(v2055)
  t271 = extract<63:56>(v2054)
  t272 = extract<55:48>(v2054)
  t273 = extract<47:40>(v2054)
  t274 = extract<39:32>(v2054)
  t275 = extract<31:24>(v2054)
  t276 = extract<23:16>(v2054)
  t277 = extract<15:8>(v2054)
  t278 = extract<63:56>(v2051)
  t279 = extract<55:48>(v2051)
  t280 = extract<47:40>(v2051)
  t281 = extract<39:32>(v2051)
  t282 = extract<31:24>(v2051)
  t283 = extract<23:16>(v2051)
  t284 = extract<15:8>(v2051)
  t285 = extract<63:56>(v2247)
  t286 = extract<55:48>(v2247)
  t287 = extract<47:40>(v2247)
  t288 = extract<39:32>(v2247)
  t289 = extract<31:24>(v2247)
  t290 = extract<23:16>(v2247)
  t291 = extract<15:8>(v2247)
  t292 = extract<63:56>(v2058)
  t293 = extract<55:48>(v2058)
  t294 = extract<47:40>(v2058)
  t295 = extract<39:32>(v2058)
  t296 = extract<31:24>(v2058)
  t297 = extract<23:16>(v2058)
  t298 = extract<15:8>(v2058)
  t299 = extract<63:56>(v2053)
  t300 = extract<55:48>(v2053)
  t301 = extract<47:40>(v2053)
  t302 = extract<39:32>(v2053)
  t303 = extract<31:24>(v2053)
  t304 = extract<23:16>(v2053)
  t305 = extract<15:8>(v2053)
  t306 = extract<63:56>(v2057)
  t307 = extract<55:48>(v2057)
  t308 = extract<47:40>(v2057)
  t309 = extract<39:32>(v2057)
  t310 = extract<31:24>(v2057)
  t311 = extract<23:16>(v2057)
  t312 = extract<15:8>(v2057)
  t313 = extract<63:56>(v3161)
  t314 = extract<55:48>(v3161)
  t315 = extract<47:40>(v3161)
  t316 = extract<39:32>(v3161)
  t317 = extract<31:24>(v3161)
  t318 = extract<23:16>(v3161)
  t319 = extract<15:8>(v3161)
  t320 = (v3178 - 0x40)
  t321 = (extract<31:0>(v3187) + zext<?>(v3196))
  t322 = extract<63:56>(v3257)
  t323 = extract<55:48>(v3257)
  t324 = extract<47:40>(v3257)
  t325 = extract<39:32>(v3257)
  t326 = extract<31:24>(v3257)
  t327 = extract<23:16>(v3257)
  t328 = extract<15:8>(v3257)
  t329 = extract<63:56>(v3225)
  t330 = extract<55:48>(v3225)
  t331 = extract<47:40>(v3225)
  t332 = extract<39:32>(v3225)
  t333 = extract<31:24>(v3225)
  t334 = extract<23:16>(v3225)
  t335 = extract<15:8>(v3225)
  t336 = extract<63:56>(v3349)
  t337 = extract<55:48>(v3349)
  t338 = extract<47:40>(v3349)
  t339 = extract<39:32>(v3349)
  t340 = extract<31:24>(v3349)
  t341 = extract<23:16>(v3349)
  t342 = extract<15:8>(v3349)
  t343 = (v3470 - 0x28)
  t344 = extract<31:0>(v3461)
  t345 = (v3485 + zext<?>(v3479))
  t346 = (v3543 - 0x50)
  t347 = (extract<31:0>(v3461) + zext<?>(v3552))
  t348 = extract<63:56>(v3828)
  t349 = extract<55:48>(v3828)
  t350 = extract<47:40>(v3828)
  t351 = extract<39:32>(v3828)
  t352 = extract<31:24>(v3828)
  t353 = extract<23:16>(v3828)
  t354 = extract<15:8>(v3828)
  t355 = extract<63:56>(v3843)
  t356 = extract<55:48>(v3843)
  t357 = extract<47:40>(v3843)
  t358 = extract<39:32>(v3843)
  t359 = extract<31:24>(v3843)
  t360 = extract<23:16>(v3843)
  t361 = extract<15:8>(v3843)
  t362 = (v3936 - v3943)
  t363 = (extract<31:0>(v3955) & extract<31:0>(v3885))
  t364 = extract<63:56>(v3958)
  t365 = extract<55:48>(v3958)
  t366 = extract<47:40>(v3958)
  t367 = extract<39:32>(v3958)
  t368 = extract<31:24>(v3957)
  t369 = extract<23:16>(v3957)
  t370 = extract<15:8>(v3957)
  t371 = extract<63:56>(v4172)
  t372 = extract<55:48>(v4172)
  t373 = extract<47:40>(v4172)
  t374 = extract<39:32>(v4172)
  t375 = extract<31:24>(v4172)
  t376 = extract<23:16>(v4172)
  t377 = extract<15:8>(v4172)
  t378 = (v4187 - v4194)
  t379 = ((v4202 == 1) ? 0x1 : 0x0)
  t380 = (v4263 - v4270)
  t381 = ((v4278 == 1) ? 0x1 : 0x0)
  t382 = extract<63:56>(v4328)
  t383 = extract<55:48>(v4328)
  t384 = extract<47:40>(v4328)
  t385 = extract<39:32>(v4328)
  t386 = extract<31:24>(v4328)
  t387 = extract<23:16>(v4328)
  t388 = extract<15:8>(v4328)
  t389 = (v4352 - v4359)
  t390 = ((v4367 == 1) ? 0x1 : 0x0)
  t391 = extract<63:56>(v4439)
  t392 = extract<55:48>(v4439)
  t393 = extract<47:40>(v4439)
  t394 = extract<39:32>(v4439)
  t395 = extract<31:24>(v4439)
  t396 = extract<23:16>(v4439)
  t397 = extract<15:8>(v4439)
  t398 = ((((v4278 == 1) ? 0x1 : 0x0) & ((v4202 == 1) ? 0x1 : 0x0)) & ((v4367 == 1) ? 0x1 : 0x0))
  t399 = zext<?>(v4503)
  t400 = (v4504 & 0x1)
  t401 = extract<63:56>(v4508)
  t402 = extract<55:48>(v4508)
  t403 = extract<47:40>(v4508)
  t404 = extract<39:32>(v4508)
  t405 = extract<31:24>(v4507)
  t406 = extract<23:16>(v4507)
  t407 = extract<15:8>(v4507)
  t408 = extract<63:56>(v4526)
  t409 = extract<55:48>(v4526)
  t410 = extract<47:40>(v4526)
  t411 = extract<39:32>(v4526)
  t412 = extract<31:24>(v4526)
  t413 = extract<23:16>(v4526)
  t414 = extract<15:8>(v4526)
  t415 = extract<63:56>(v4552)
  t416 = extract<55:48>(v4552)
  t417 = extract<47:40>(v4552)
  t418 = extract<39:32>(v4552)
  t419 = extract<31:24>(v4552)
  t420 = extract<23:16>(v4552)
  t421 = extract<15:8>(v4552)
  t422 = extract<63:56>(v5234)
  t423 = extract<55:48>(v5234)
  t424 = extract<47:40>(v5234)
  t425 = extract<39:32>(v5234)
  t426 = extract<31:24>(v5234)
  t427 = extract<23:16>(v5234)
  t428 = extract<15:8>(v5234)
  t429 = extract<63:56>(v5242)
  t430 = extract<55:48>(v5242)
  t431 = extract<47:40>(v5242)
  t432 = extract<39:32>(v5242)
  t433 = extract<31:24>(v5242)
  t434 = extract<23:16>(v5242)
  t435 = extract<15:8>(v5242)
  t436 = extract<63:56>(v5548)
  t437 = extract<55:48>(v5548)
  t438 = extract<47:40>(v5548)
  t439 = extract<39:32>(v5548)
  t440 = extract<31:24>(v5548)
  t441 = extract<23:16>(v5548)
  t442 = extract<15:8>(v5548)
  t443 = ((((v4367 == 1) ? 0x1 : 0x0) & ((v4202 == 1) ? 0x1 : 0x0)) & ((v4278 == 1) ? 0x1 : 0x0))
  t444 = zext<?>(v6077)
  t445 = (v6078 & 0x1)
  t446 = extract<63:56>(v5797)
  t447 = extract<55:48>(v5797)
  t448 = extract<47:40>(v5797)
  t449 = extract<39:32>(v5797)
  t450 = extract<31:24>(v5797)
  t451 = extract<23:16>(v5797)
  t452 = extract<15:8>(v5797)
  t453 = extract<63:56>(v6302)
  t454 = extract<55:48>(v6302)
  t455 = extract<47:40>(v6302)
  t456 = extract<39:32>(v6302)
  t457 = extract<31:24>(v6302)
  t458 = extract<23:16>(v6302)
  t459 = extract<15:8>(v6302)
  t460 = extract<63:56>(v6310)
  t461 = extract<55:48>(v6310)
  t462 = extract<47:40>(v6310)
  t463 = extract<39:32>(v6310)
  t464 = extract<31:24>(v6310)
  t465 = extract<23:16>(v6310)
  t466 = extract<15:8>(v6310)
  t467 = extract<63:56>(v6579)
  t468 = extract<55:48>(v6579)
  t469 = extract<47:40>(v6579)
  t470 = extract<39:32>(v6579)
  t471 = extract<31:24>(v6579)
  t472 = extract<23:16>(v6579)
  t473 = extract<15:8>(v6579)
  t474 = extract<63:56>(v6734)
  t475 = extract<55:48>(v6734)
  t476 = extract<47:40>(v6734)
  t477 = extract<39:32>(v6734)
  t478 = extract<31:24>(v6734)
  t479 = extract<23:16>(v6734)
  t480 = extract<15:8>(v6734)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801bc604: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1801bc619: movaps xmm0, xmmword ptr [rip - 0x6a730]
    zmm0 = 0x1874f65114097d355daf480f90673003;

    // 0x1812bc14f: mov rbp, rsp
    rbp = v2791;

    // 0x1812bc159: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1812bc161: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1812bc169: mov r13, qword ptr [r12 + 0x1a8]
    r13 = v2752;

    // 0x1812bc195: mov r11, rsi
    r11 = v2850;

    // 0x1812bc1b3: sub rcx, r8
    rcx = t1;

    // 0x1812bc1b6: imul rcx, rsi
    rcx = v2886;

    // 0x1812bc1ba: mov r14, rsi
    r14 = v2882;

    // 0x1812bc1e3: mov rsi, rdx
    rsi = v2938;

    // 0x1812bc204: imul rdx, rsi
    rdx = v2978;

    // 0x1812bc211: imul r8, r11
    r8 = v3006;

    // 0x1812bc215: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x1812bc227: mov rdi, r15
    rdi = v3018;

    // 0x1812bc234: mov rsi, r15
    rsi = v3018;

    // 0x1812bc254: add r11, rbx
    r11 = v3093;

    // 0x1812bc266: imul r11, r14
    r11 = v3133;

    // 0x1812bc26d: mov r8, qword ptr [r12 + 0xb8]
    r8 = v2054;

    // 0x1812bc27c: lea rax, [r8 + 0x40]
    rax = t2;

    // 0x1812bc28a: and rdx, rax
    rdx = t3;

    // 0x1812bc28d: mov rax, r8
    rax = v3161;

    // 0x1812bc290: shr rax, 0x22
    rax = t4;

    // 0x1812bc298: adc eax, 0
    rax = t5;

    // 0x1812bc29b: shl rax, 0x22
    rax = t6;

    // 0x1812bc29f: or rax, rdx
    rax = t7;

    // 0x1812bc2a2: mov r8, rax
    r8 = v3218;

    // 0x1812bc2a5: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1812bc2b0: mov r11, qword ptr [r12 + 8]
    r11 = v2059;

    // 0x1812bc2b5: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1812bc2ba: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x1812bc2c6: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x1812bc30f: sub rcx, r8
    rcx = t8;

    // 0x1812bc312: mov rbx, r14
    rbx = v2898;

    // 0x1812bc315: imul rcx, r14
    rcx = v3335;

    // 0x1812bc319: add rcx, r8
    rcx = t9;

    // 0x1812bc33e: add rcx, rsi
    rcx = v3402;

    // 0x1812bc341: imul rcx, r14
    rcx = v3410;

    // 0x1812bc34c: mov r9, r13
    r9 = v2817;

    // 0x1812bc35e: mov rcx, r11
    rcx = v3240;

    // 0x1812bc361: shr rcx, 0x23
    rcx = t10;

    // 0x1812bc365: lea r15, [r11 + 0x28]
    r15 = t11;

    // 0x1812bc369: and r15, r8
    r15 = t12;

    // 0x1812bc370: mov esi, ecx
    rsi = t13;

    // 0x1812bc372: adc esi, 0
    rsi = t14;

    // 0x1812bc375: shl rsi, 0x23
    rsi = t15;

    // 0x1812bc379: sub r15, rdx
    r15 = t16;

    // 0x1812bc37c: add r15, rsi
    r15 = t17;

    // 0x1812bc37f: imul r15, r14
    r15 = v3512;

    // 0x1812bc387: add r11, 0x50
    r11 = t18;

    // 0x1812bc38b: and r11, r8
    r11 = t19;

    // 0x1812bc392: adc ecx, 0
    rcx = t20;

    // 0x1812bc395: shl rcx, 0x23
    rcx = t21;

    // 0x1812bc399: sub r11, rdx
    r11 = t22;

    // 0x1812bc39c: add r11, rcx
    r11 = t23;

    // 0x1812bc39f: mov r13, r11
    r13 = v3582;

    // 0x1812bc3ac: mov r8, rax
    r8 = v3242;

    // 0x1812bc3af: xor r8, rdi
    r8 = t24;

    // 0x1812bc3b2: imul r8, rdi
    r8 = t25;

    // 0x1812bc3b6: mov rcx, r8
    rcx = v3603;

    // 0x1812bc3b9: shr rcx, 0x3c
    rcx = t26;

    // 0x1812bc3bd: mov rsi, r8
    rsi = v3603;

    // 0x1812bc3c0: shr rsi, 0x20
    rsi = t27;

    // 0x1812bc3c4: shr rsi, cl
    rsi = t28;

    // 0x1812bc3c7: xor rsi, r8
    rsi = t29;

    // 0x1812bc3d4: mov r11, rax
    r11 = v3242;

    // 0x1812bc3d7: xor r11, r8
    r11 = t30;

    // 0x1812bc3da: imul r11, r8
    r11 = t31;

    // 0x1812bc3de: mov rcx, r11
    rcx = v3650;

    // 0x1812bc3e1: shr rcx, 0x3c
    rcx = t32;

    // 0x1812bc3e5: mov rdx, r11
    rdx = v3650;

    // 0x1812bc3e8: shr rdx, 0x20
    rdx = t33;

    // 0x1812bc3ec: shr rdx, cl
    rdx = t34;

    // 0x1812bc3ef: imul rsi, rdi
    rsi = t35;

    // 0x1812bc3f3: xor rdx, r11
    rdx = t36;

    // 0x1812bc3f6: imul rdx, r8
    rdx = t37;

    // 0x1812bc404: mov r8, rax
    r8 = v3242;

    // 0x1812bc407: xor r8, rdi
    r8 = t38;

    // 0x1812bc40a: imul r8, rdi
    r8 = t39;

    // 0x1812bc40e: mov rcx, r8
    rcx = v3705;

    // 0x1812bc411: shr rcx, 0x3c
    rcx = t40;

    // 0x1812bc415: mov r14, r8
    r14 = v3705;

    // 0x1812bc418: shr r14, 0x20
    r14 = t41;

    // 0x1812bc41c: shr r14, cl
    r14 = t42;

    // 0x1812bc41f: xor r14, r8
    r14 = t43;

    // 0x1812bc422: imul r14, rdi
    r14 = t44;

    // 0x1812bc426: xor r14, rsi
    r14 = t45;

    // 0x1812bc433: xor r11, r14
    r11 = t46;

    // 0x1812bc440: mov r8, rax
    r8 = v3242;

    // 0x1812bc443: xor r8, rdi
    r8 = t47;

    // 0x1812bc446: imul r8, rdi
    r8 = t48;

    // 0x1812bc44a: mov rcx, r8
    rcx = v3772;

    // 0x1812bc44d: shr rcx, 0x3c
    rcx = t49;

    // 0x1812bc451: mov r14, r8
    r14 = v3772;

    // 0x1812bc454: shr r14, 0x20
    r14 = t50;

    // 0x1812bc458: shr r14, cl
    r14 = t51;

    // 0x1812bc45b: xor r14, r8
    r14 = t52;

    // 0x1812bc45e: imul r14, rdi
    r14 = t53;

    // 0x1812bc462: xor r14, rsi
    r14 = t54;

    // 0x1812bc46f: xor rcx, r14
    rcx = t55;

    // 0x1812bc472: imul r13, rbx
    r13 = v3590;

    // 0x1812bc47d: xor rdx, rsi
    rdx = t56;

    // 0x1812bc491: add rdi, rdx
    rdi = t57;

    // 0x1812bc497: or rcx, r11
    rcx = t58;

    // 0x1812bc49a: sete r8b
    r8 = t59;

    // 0x1812bc4a8: xor rax, r11
    rax = t60;

    // 0x1812bc4ab: imul rax, r11
    rax = t61;

    // 0x1812bc4af: mov rcx, rax
    rcx = v3896;

    // 0x1812bc4b2: shr rcx, 0x3c
    rcx = t62;

    // 0x1812bc4b6: mov r14, rax
    r14 = v3896;

    // 0x1812bc4b9: shr r14, 0x20
    r14 = t63;

    // 0x1812bc4bd: shr r14, cl
    r14 = t64;

    // 0x1812bc4c0: xor r14, rax
    r14 = t65;

    // 0x1812bc4c3: imul r14, r11
    r14 = t66;

    // 0x1812bc4c7: xor r14, rsi
    r14 = t67;

    // 0x1812bc4dc: sete al
    rax = t68;

    // 0x1812bc4df: and eax, r8d
    rax = t69;

    // 0x1812bc4e9: imul rdi, rax
    rdi = t70;

    // 0x1812bc4f7: sub r8, rdi
    r8 = t71;

    // 0x1812bc4fa: add r8, 0xf6e0
    r8 = t72;

    // 0x1812bc50b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3257;

    // 0x1812bc50f: mov r11, rdx
    r11 = v4000;

    // 0x1812bc512: xor r11, rsi
    r11 = t73;

    // 0x1812bc515: imul r11, rsi
    r11 = t74;

    // 0x1812bc519: mov rcx, r11
    rcx = v4011;

    // 0x1812bc51c: shr rcx, 0x3c
    rcx = t75;

    // 0x1812bc520: mov rax, r11
    rax = v4011;

    // 0x1812bc523: shr rax, 0x20
    rax = t76;

    // 0x1812bc527: shr rax, cl
    rax = t77;

    // 0x1812bc52a: imul r8, qword ptr [rbp - 0x50]
    r8 = v3990;

    // 0x1812bc52f: add r8, rdi
    r8 = t78;

    // 0x1812bc532: xor rax, r11
    rax = t79;

    // 0x1812bc535: imul rax, rsi
    rax = t80;

    // 0x1812bc543: mov r11, rdx
    r11 = v4000;

    // 0x1812bc546: xor r11, rdi
    r11 = t81;

    // 0x1812bc549: imul r11, rdi
    r11 = t82;

    // 0x1812bc54d: mov rcx, r11
    rcx = v4074;

    // 0x1812bc550: shr rcx, 0x3c
    rcx = t83;

    // 0x1812bc554: mov rsi, r11
    rsi = v4074;

    // 0x1812bc557: shr rsi, 0x20
    rsi = t84;

    // 0x1812bc55b: shr rsi, cl
    rsi = t85;

    // 0x1812bc55e: xor rsi, r11
    rsi = t86;

    // 0x1812bc561: imul rsi, rdi
    rsi = t87;

    // 0x1812bc565: mov r13, qword ptr [rbp - 0x48]
    r13 = v2850;

    // 0x1812bc56f: mov r14, r9
    r14 = v3435;

    // 0x1812bc584: sub rdi, r8
    rdi = t88;

    // 0x1812bc591: imul rdi, rcx
    rdi = v4151;

    // 0x1812bc599: xor rax, rsi
    rax = t89;

    // 0x1812bc5a9: sete r12b
    r12 = t90;

    // 0x1812bc5bb: mov rdi, rdx
    rdi = v4000;

    // 0x1812bc5be: mov r9, rdx
    r9 = v4000;

    // 0x1812bc5c1: xor rdi, rax
    rdi = t91;

    // 0x1812bc5c4: imul rdi, rax
    rdi = t92;

    // 0x1812bc5c8: mov rcx, rdi
    rcx = v4223;

    // 0x1812bc5cb: shr rcx, 0x3c
    rcx = t93;

    // 0x1812bc5cf: mov r11, rdi
    r11 = v4223;

    // 0x1812bc5d2: shr r11, 0x20
    r11 = t94;

    // 0x1812bc5d6: shr r11, cl
    r11 = t95;

    // 0x1812bc5d9: xor r11, rdi
    r11 = t96;

    // 0x1812bc5dc: imul r11, rax
    r11 = t97;

    // 0x1812bc5e0: xor r11, rsi
    r11 = t98;

    // 0x1812bc5f0: sete bl
    rbx = t99;

    // 0x1812bc600: mov rdi, rdx
    rdi = v4000;

    // 0x1812bc603: xor rdi, rax
    rdi = t100;

    // 0x1812bc606: imul rdi, rax
    rdi = t101;

    // 0x1812bc60a: mov rcx, rdi
    rcx = v4297;

    // 0x1812bc60d: shr rcx, 0x3c
    rcx = t102;

    // 0x1812bc611: mov r11, rdi
    r11 = v4297;

    // 0x1812bc614: shr r11, 0x20
    r11 = t103;

    // 0x1812bc618: shr r11, cl
    r11 = t104;

    // 0x1812bc625: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3349;

    // 0x1812bc62d: xor r11, rdi
    r11 = t105;

    // 0x1812bc630: imul r11, rax
    r11 = t106;

    // 0x1812bc634: xor r11, rsi
    r11 = t107;

    // 0x1812bc644: sete r10b
    r10 = t108;

    // 0x1812bc656: mov rdx, r9
    rdx = v4214;

    // 0x1812bc659: xor rdx, rax
    rdx = t109;

    // 0x1812bc65c: imul rdx, rax
    rdx = t110;

    // 0x1812bc660: mov rcx, rdx
    rcx = v4386;

    // 0x1812bc663: shr rcx, 0x3c
    rcx = t111;

    // 0x1812bc667: mov rdi, rdx
    rdi = v4386;

    // 0x1812bc66a: shr rdi, 0x20
    rdi = t112;

    // 0x1812bc66e: shr rdi, cl
    rdi = t113;

    // 0x1812bc679: mov r9, qword ptr [rbp - 0x20]
    r9 = v3418;

    // 0x1812bc681: xor rdi, rdx
    rdi = t114;

    // 0x1812bc684: imul rdi, rax
    rdi = t115;

    // 0x1812bc688: xor rdi, rsi
    rdi = t116;

    // 0x1812bc692: mov rax, rdi
    rax = v4439;

    // 0x1812bc695: sub rax, r8
    rax = t117;

    // 0x1812bc698: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4172;

    // 0x1812bc69c: sub rax, rdx
    rax = t118;

    // 0x1812bc6a9: add rdi, rax
    rdi = t119;

    // 0x1812bc6b0: and bl, r12b
    rbx = t120;

    // 0x1812bc6b3: and bl, r10b
    rbx = t121;

    // 0x1812bc6b6: movzx eax, bl
    rax = t122;

    // 0x1812bc6b9: and eax, r13d
    rax = t123;

    // 0x1812bc6c0: imul rdi, rax
    rdi = t124;

    // 0x1812bc6cb: mov r13, qword ptr [rbp - 0x78]
    r13 = v2898;

    // 0x1812bc6d5: lea rax, [rdx + rdi]
    rax = t125;

    // 0x1812bc6dd: add rax, r8
    rax = t126;

    // 0x1812bc6ea: sub r14, rax
    r14 = t127;

    // 0x1812bc6f4: imul r14, rcx
    r14 = v4575;

    // 0x1812bc6f8: mov rdx, r9
    rdx = v4487;

    // 0x1812bc6ff: mov rcx, r9
    rcx = v4487;

    // 0x1812bc729: add rax, r14
    rax = t128;

    // 0x1812bc736: mov r12, qword ptr [rbp - 0x40]
    r12 = v3311;

    // 0x1812bc73a: mov rbx, r12
    rbx = v4682;

    // 0x1812bc73d: xor rbx, rdi
    rbx = v4680;

    // 0x1812bc744: mov rcx, rbx
    rcx = v4693;

    // 0x1812bc74b: mov r15, rbx
    r15 = v4693;

    // 0x1812bc75f: sub r9, rax
    r9 = t129;

    // 0x1812bc773: mov rdi, r12
    rdi = v4682;

    // 0x1812bc776: xor rdi, rax
    rdi = v4743;

    // 0x1812bc77d: mov rcx, rdi
    rcx = v4754;

    // 0x1812bc784: mov rbx, rdi
    rbx = v4754;

    // 0x1812bc7d6: mov rax, r12
    rax = v4682;

    // 0x1812bc7d9: xor rax, rsi
    rax = v4868;

    // 0x1812bc7e0: mov rcx, rax
    rcx = v4879;

    // 0x1812bc7e7: mov r15, rax
    r15 = v4879;

    // 0x1812bc81f: mov rsi, r12
    rsi = v4682;

    // 0x1812bc822: xor rsi, rax
    rsi = v4956;

    // 0x1812bc829: mov rcx, rsi
    rcx = v4967;

    // 0x1812bc830: mov r15, rsi
    r15 = v4967;

    // 0x1812bc86c: mov r15, r12
    r15 = v4682;

    // 0x1812bc86f: xor r15, rsi
    r15 = v5056;

    // 0x1812bc876: mov rcx, r15
    rcx = v5067;

    // 0x1812bc87d: mov r12, r15
    r12 = v5067;

    // 0x1812bc895: mov rcx, r12
    rcx = v5107;

    // 0x1812bc898: sub rcx, r8
    rcx = t130;

    // 0x1812bc89b: sub rcx, qword ptr [rbp - 0x10]
    rcx = t131;

    // 0x1812bc89f: sub rcx, qword ptr [rbp - 0xc0]
    rcx = t132;

    // 0x1812bc8a6: sub rcx, r14
    rcx = t133;

    // 0x1812bc8a9: sub rcx, r9
    rcx = v5151;

    // 0x1812bc8b6: add rsi, rcx
    rsi = t134;

    // 0x1812bc8b9: add r8, qword ptr [rbp - 0xa8]
    r8 = t135;

    // 0x1812bc8c0: add r8, qword ptr [rbp - 0x38]
    r8 = t136;

    // 0x1812bc8c4: add r8, r14
    r8 = t137;

    // 0x1812bc8c7: add r8, r9
    r8 = v5193;

    // 0x1812bc8d4: add rcx, r8
    rcx = t138;

    // 0x1812bc8e1: mov rbx, rax
    rbx = v5221;

    // 0x1812bc8e4: add rcx, rsi
    rcx = v5211;

    // 0x1812bc8e7: mov r12, rcx
    r12 = v5234;

    // 0x1812bc8ee: mov rax, rdx
    rax = v4664;

    // 0x1812bc8f5: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4638;

    // 0x1812bc8fc: mov rcx, rsi
    rcx = v5264;

    // 0x1812bc8ff: mov r14, qword ptr [rbp - 0x18]
    r14 = v3257;

    // 0x1812bc903: sub rcx, r14
    rcx = t139;

    // 0x1812bc906: add rcx, rax
    rcx = v5270;

    // 0x1812bc909: mov rax, rsi
    rax = v5264;

    // 0x1812bc913: or rdx, rax
    rdx = v5288;

    // 0x1812bc91c: mov rsi, rax
    rsi = v5309;

    // 0x1812bc92c: mov r8, rdx
    r8 = v5302;

    // 0x1812bc92f: lea r13, [rsi + rdx]
    r13 = v5336;

    // 0x1812bc936: mov r9, r13
    r9 = v5345;

    // 0x1812bc939: sub r13, rdx
    r13 = v5345;

    // 0x1812bc93c: mov r10, qword ptr [rbp - 0x68]
    r10 = v4583;

    // 0x1812bc940: imul rcx, r10
    rcx = v5278;

    // 0x1812bc944: add r14, rcx
    r14 = t140;

    // 0x1812bc97b: mov rax, qword ptr [rbp - 0xd8]
    rax = v3828;

    // 0x1812bc98e: mov rsi, r14
    rsi = v5370;

    // 0x1812bc991: sub r13, r14
    r13 = t141;

    // 0x1812bc994: add r13, rdx
    r13 = v5496;

    // 0x1812bc997: mov r8, qword ptr [rbp - 0x20]
    r8 = v4823;

    // 0x1812bc99f: add rsi, r13
    rsi = v5494;

    // 0x1812bc9a2: add r13, rcx
    r13 = v5366;

    // 0x1812bc9a5: neg r13
    r13 = t142;

    // 0x1812bc9a8: mov r9, rbx
    r9 = v5232;

    // 0x1812bc9af: add r13, rsi
    r13 = v5518;

    // 0x1812bc9b2: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3435;

    // 0x1812bc9bf: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4805;

    // 0x1812bc9c9: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3018;

    // 0x1812bc9d0: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3161;

    // 0x1812bc9d7: sub rcx, r11
    rcx = v5591;

    // 0x1812bc9eb: add rdx, r11
    rdx = v5589;

    // 0x1812bca00: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3225;

    // 0x1812bca07: sub r11, rsi
    r11 = t143;

    // 0x1812bca0a: mov rdx, r11
    rdx = v5659;

    // 0x1812bca0d: imul rdx, qword ptr [rbp - 0x90]
    rdx = t144;

    // 0x1812bca15: add rsi, rdx
    rsi = t145;

    // 0x1812bca18: sub rcx, rsi
    rcx = t146;

    // 0x1812bca1b: imul rcx, qword ptr [rbp - 0x50]
    rcx = v5681;

    // 0x1812bca20: add rdx, rcx
    rdx = t147;

    // 0x1812bca23: sub r11, rdx
    r11 = t148;

    // 0x1812bca26: sub rax, rsi
    rax = t146;

    // 0x1812bca29: lea rdx, [rsi + rcx]
    rdx = t149;

    // 0x1812bca2d: sub rax, rcx
    rax = t150;

    // 0x1812bca30: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4508;

    // 0x1812bca34: or rcx, qword ptr [rbp - 0x88]
    rcx = t151;

    // 0x1812bca3b: imul rcx, r11
    rcx = t152;

    // 0x1812bca3f: mov rsi, r8
    rsi = v5512;

    // 0x1812bca42: or rsi, r10
    rsi = v5364;

    // 0x1812bca45: sub rax, rcx
    rax = t153;

    // 0x1812bca48: imul rax, rsi
    rax = v5749;

    // 0x1812bca4c: add rdx, rcx
    rdx = t154;

    // 0x1812bca4f: sub r11, rcx
    r11 = t155;

    // 0x1812bca52: add rdx, rax
    rdx = t156;

    // 0x1812bca55: sub r11, rax
    r11 = t157;

    // 0x1812bca5c: add r11, rdx
    r11 = v5777;

    // 0x1812bca69: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3283;

    // 0x1812bca70: mov rbx, rcx
    rbx = v5821;

    // 0x1812bca7c: mov r9, qword ptr [rbp - 0x100]
    r9 = v3270;

    // 0x1812bca83: sbb r15, r9
    r15 = v5833;

    // 0x1812bca93: mov rdi, rcx
    rdi = v5821;

    // 0x1812bca9c: or rsi, rax
    rsi = v5856;

    // 0x1812bcaa9: mov rax, rsi
    rax = v5858;

    // 0x1812bcaaf: mov rcx, rax
    rcx = v5869;

    // 0x1812bcab6: add r10, rdx
    r10 = v5870;

    // 0x1812bcaca: sub rcx, rdi
    rcx = v5874;

    // 0x1812bcacd: mov rax, r9
    rax = v5835;

    // 0x1812bcad0: sbb r10, r9
    r10 = v5894;

    // 0x1812bcad3: imul r10, r8
    r10 = v5912;

    // 0x1812bcad7: imul rcx, r8
    rcx = v5902;

    // 0x1812bcadb: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2673;

    // 0x1812bcae2: mov r9, rcx
    r9 = v5924;

    // 0x1812bcae5: add r9, rdi
    r9 = v5941;

    // 0x1812bcae8: mov r8, r10
    r8 = v5920;

    // 0x1812bcaeb: adc r8, rax
    r8 = v5951;

    // 0x1812bcb0a: mov r13, rax
    r13 = v5910;

    // 0x1812bcb11: mov rax, rsi
    rax = v5858;

    // 0x1812bcb17: add r13, rdx
    r13 = v5989;

    // 0x1812bcb1d: mov r12, r13
    r12 = v6001;

    // 0x1812bcb20: mov rdx, rcx
    rdx = v5924;

    // 0x1812bcb35: mov cl, byte ptr [rbp - 2]
    rcx = t158;

    // 0x1812bcb38: and cl, byte ptr [rbp - 3]
    rcx = t159;

    // 0x1812bcb3b: and cl, byte ptr [rbp - 4]
    rcx = t160;

    // 0x1812bcb3e: movzx ecx, cl
    rcx = t161;

    // 0x1812bcb41: and ecx, dword ptr [rbp - 0x48]
    rcx = t162;

    // 0x1812bcb44: imul r12, rcx
    r12 = t163;

    // 0x1812bcb48: imul rax, rcx
    rax = t164;

    // 0x1812bcb4c: add r9, rax
    r9 = t165;

    // 0x1812bcb4f: adc r8, r12
    r8 = t166;

    // 0x1812bcb52: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3435;

    // 0x1812bcb56: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4805;

    // 0x1812bcb69: mov r13, qword ptr [rbp - 0x78]
    r13 = v2898;

    // 0x1812bcb80: sub rsi, rax
    rsi = t167;

    // 0x1812bcb83: sbb r10, r12
    r10 = t168;

    // 0x1812bcb90: add rcx, rsi
    rcx = t169;

    // 0x1812bcb9d: adc rsi, r10
    rsi = t170;

    // 0x1812bcba0: imul rsi, rdi
    rsi = v6188;

    // 0x1812bcba4: imul rcx, rdi
    rcx = v6178;

    // 0x1812bcba8: add r9, rcx
    r9 = t171;

    // 0x1812bcbab: adc r8, rsi
    r8 = t172;

    // 0x1812bcbae: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5632;

    // 0x1812bcbb2: mov r15, qword ptr [rbp - 0x80]
    r15 = v2673;

    // 0x1812bcbcb: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4943;

    // 0x1812bcbd5: sub rdx, rax
    rdx = t173;

    // 0x1812bcbd8: sbb r14, r12
    r14 = t174;

    // 0x1812bcbdb: sub rdx, rcx
    rdx = t175;

    // 0x1812bcbde: sbb r14, rsi
    r14 = t176;

    // 0x1812bcbe9: add rdx, r9
    rdx = v6204;

    // 0x1812bcbec: adc r14, r8
    r14 = t177;

    // 0x1812bcbef: mov r12, r15
    r12 = v6222;

    // 0x1812bcc0d: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2900;

    // 0x1812bcc14: sub rdx, rax
    rdx = v6355;

    // 0x1812bcc17: mov r11, qword ptr [rbp - 0x90]
    r11 = v3958;

    // 0x1812bcc1e: imul rdx, r11
    rdx = t178;

    // 0x1812bcc22: add rdx, rax
    rdx = v6367;

    // 0x1812bcc2f: sub rcx, rdx
    rcx = t179;

    // 0x1812bcc32: mov rsi, rdx
    rsi = v6371;

    // 0x1812bcc35: mov r8, qword ptr [rbp - 0x50]
    r8 = v2938;

    // 0x1812bcc39: imul rcx, r8
    rcx = v6381;

    // 0x1812bcc3d: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3227;

    // 0x1812bcc44: mov rax, qword ptr [rbp - 0xa0]
    rax = v3244;

    // 0x1812bcc4e: mov rdx, rax
    rdx = v6401;

    // 0x1812bcc51: sub rdx, rsi
    rdx = t180;

    // 0x1812bcc54: add rsi, rcx
    rsi = t181;

    // 0x1812bcc57: sub rdx, rcx
    rdx = t182;

    // 0x1812bcc64: sub rcx, rsi
    rcx = t183;

    // 0x1812bcc67: mov rbx, qword ptr [rbp - 0x88]
    rbx = v4159;

    // 0x1812bcc6e: imul rcx, rbx
    rcx = v6437;

    // 0x1812bcc72: add rsi, rcx
    rsi = t184;

    // 0x1812bcc75: sub rdx, rcx
    rdx = t185;

    // 0x1812bcc82: sub rcx, rsi
    rcx = t186;

    // 0x1812bcc85: mov r14, qword ptr [rbp - 0x30]
    r14 = v4508;

    // 0x1812bcc89: imul rcx, r14
    rcx = t187;

    // 0x1812bcc8d: add rsi, rcx
    rsi = t188;

    // 0x1812bcc90: sub rdx, rcx
    rdx = t189;

    // 0x1812bcc9d: lea rdi, [rdx + rcx]
    rdi = t190;

    // 0x1812bcca1: add rdi, 0x66cf0
    rdi = t191;

    // 0x1812bcca8: mov r10, qword ptr [rbp - 0x68]
    r10 = v4583;

    // 0x1812bccac: imul rdi, r10
    rdi = v6503;

    // 0x1812bccb0: add rsi, rdi
    rsi = t192;

    // 0x1812bccb3: sub rdx, rdi
    rdx = t193;

    // 0x1812bccb6: add rdx, rcx
    rdx = t194;

    // 0x1812bccb9: add rdx, 0x126c1
    rdx = t195;

    // 0x1812bccc0: mov r13, qword ptr [rbp - 0x20]
    r13 = v4823;

    // 0x1812bccc8: add rdx, rsi
    rdx = v6517;

    // 0x1812bccd5: sub rsi, rdx
    rsi = t196;

    // 0x1812bccd8: mov r15, qword ptr [rbp - 0x38]
    r15 = v5542;

    // 0x1812bcce0: add rsi, rdx
    rsi = v6555;

    // 0x1812bccf8: add rdx, qword ptr [rbp - 0x108]
    rdx = t197;

    // 0x1812bccff: imul rdx, r11
    rdx = t198;

    // 0x1812bcd03: mov rsi, r9
    rsi = v6397;

    // 0x1812bcd06: sub rsi, rdx
    rsi = t199;

    // 0x1812bcd13: add rdi, rsi
    rdi = t200;

    // 0x1812bcd16: add rsi, qword ptr [rbp - 0xe8]
    rsi = t201;

    // 0x1812bcd1d: imul rdi, r8
    rdi = v6632;

    // 0x1812bcd21: add rdx, rdi
    rdx = t202;

    // 0x1812bcd24: sub rsi, rdi
    rsi = t203;

    // 0x1812bcd31: sub rdi, rdx
    rdi = t204;

    // 0x1812bcd34: imul rdi, rbx
    rdi = v6670;

    // 0x1812bcd38: add rdx, rdi
    rdx = t205;

    // 0x1812bcd3b: sub rsi, rdi
    rsi = t206;

    // 0x1812bcd48: add rdi, rsi
    rdi = t207;

    // 0x1812bcd4b: imul rdi, r14
    rdi = t208;

    // 0x1812bcd4f: add rdi, rdx
    rdi = t209;

    // 0x1812bcd5c: sub rdx, rdi
    rdx = t210;

    // 0x1812bcd63: add rdx, rdi
    rdx = v6712;

    // 0x1812bcd6e: mov rsi, r9
    rsi = v6397;

    // 0x1812bcd71: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3296;

    // 0x1812bcd78: sub rsi, rdi
    rsi = v6753;

    // 0x1812bcd88: imul rdx, rbx
    rdx = v6767;

    // 0x1812bcd8c: add rdi, rdx
    rdi = v6775;

    // 0x1812bcda7: add rdx, rdi
    rdx = v6779;

    // 0x1812bcdc9: mov rdi, r8
    rdi = v6391;

    // 0x1812bcdcc: or rdi, r11
    rdi = t211;

    // 0x1812bcdd9: imul rax, rdi
    rax = t212;

    // 0x1812bcde7: imul rdi, rcx
    rdi = t213;

    // 0x1812bcdf5: add rcx, rdi
    rcx = t214;

    // 0x1812bcdf8: imul rcx, rbx
    rcx = v6889;

    // 0x1812bcdfc: sub rdi, rcx
    rdi = t215;

    // 0x1812bce09: add rdx, rdi
    rdx = t216;

    // 0x1812bce0c: imul rdx, r14
    rdx = t217;

    // 0x1812bce10: sub rdi, rdx
    rdi = t218;

    // 0x1812bce1d: add rsi, rdi
    rsi = t219;

    // 0x1812bce20: imul rsi, r10
    rsi = v6933;

    // 0x1812bce24: sub rdi, rsi
    rdi = t220;

    // 0x1812bce27: mov r9, rdi
    r9 = v6945;

    // 0x1812bce34: add rdi, r9
    rdi = t221;

    // 0x1812bce37: imul rdi, r13
    rdi = 0x0;

    // 0x1812bce3b: sub r9, rdi
    r9 = v6953;

    // 0x1812bce48: add r8, r9
    r8 = t222;

    // 0x1812bce4b: imul r8, r15
    r8 = 0x0;

    // 0x1812bce4f: add rax, qword ptr [rbp - 0xa0]
    rax = t223;

    // 0x1812bce56: add rax, rcx
    rax = t224;

    // 0x1812bce59: add rax, rdx
    rax = t225;

    // 0x1812bce5c: add rax, rsi
    rax = t226;

    // 0x1812bce5f: add rax, rdi
    rax = v7015;

    // 0x1812bce62: add rax, r8
    rax = v7023;

    // 0x1812bce6f: add rcx, rax
    rcx = t227;

    // 0x1812bce72: add rcx, qword ptr [rbp - 0x10]
    rcx = t228;

    // 0x1812bce7d: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1803ca549: mov rbp, qword ptr [r12 + 0x198]
    rbp = v6579;

    // 0x1803ca551: mov rax, qword ptr [r12 + 0x78]
    rax = v5548;

    // 0x1803f7a27: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x7a;
    *(uint64_t*)0x7fff001fee38 = 0x1803f7a2c;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t229;
    *(uint8_t*)0x7fff001fee4e = t230;
    *(uint8_t*)0x7fff001fee4d = t231;
    *(uint8_t*)0x7fff001fee4c = t232;
    *(uint8_t*)0x7fff001fee4b = t233;
    *(uint8_t*)0x7fff001fee4a = t234;
    *(uint8_t*)0x7fff001fee49 = t235;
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
    *(uint8_t*)0x7fff001fee7f = t236;
    *(uint8_t*)0x7fff001fee7e = t237;
    *(uint8_t*)0x7fff001fee7d = t238;
    *(uint8_t*)0x7fff001fee7c = t239;
    *(uint8_t*)0x7fff001fee7b = t240;
    *(uint8_t*)0x7fff001fee7a = t241;
    *(uint8_t*)0x7fff001fee79 = t242;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t243;
    *(uint8_t*)0x7fff001fee26 = t244;
    *(uint8_t*)0x7fff001fee25 = t245;
    *(uint8_t*)0x7fff001fee24 = t246;
    *(uint8_t*)0x7fff001fee23 = t247;
    *(uint8_t*)0x7fff001fee22 = t248;
    *(uint8_t*)0x7fff001fee21 = t249;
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
    *(uint8_t*)0x7fff001feebf = t250;
    *(uint8_t*)0x7fff001feebe = t251;
    *(uint8_t*)0x7fff001feebd = t252;
    *(uint8_t*)0x7fff001feebc = t253;
    *(uint8_t*)0x7fff001feebb = t254;
    *(uint8_t*)0x7fff001feeba = t255;
    *(uint8_t*)0x7fff001feeb9 = t256;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t257;
    *(uint8_t*)0x7fff001feec6 = t258;
    *(uint8_t*)0x7fff001feec5 = t259;
    *(uint8_t*)0x7fff001feec4 = t260;
    *(uint8_t*)0x7fff001feec3 = t261;
    *(uint8_t*)0x7fff001feec2 = t262;
    *(uint8_t*)0x7fff001feec1 = t263;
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
    *(uint8_t*)0x7fff001feee7 = t264;
    *(uint8_t*)0x7fff001feee6 = t265;
    *(uint8_t*)0x7fff001feee5 = t266;
    *(uint8_t*)0x7fff001feee4 = t267;
    *(uint8_t*)0x7fff001feee3 = t268;
    *(uint8_t*)0x7fff001feee2 = t269;
    *(uint8_t*)0x7fff001feee1 = t270;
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
    *(uint8_t*)0x7fff001feeff = t271;
    *(uint8_t*)0x7fff001feefe = t272;
    *(uint8_t*)0x7fff001feefd = t273;
    *(uint8_t*)0x7fff001feefc = t274;
    *(uint8_t*)0x7fff001feefb = t275;
    *(uint8_t*)0x7fff001feefa = t276;
    *(uint8_t*)0x7fff001feef9 = t277;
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
    *(uint8_t*)0x7fff001fef0f = t278;
    *(uint8_t*)0x7fff001fef0e = t279;
    *(uint8_t*)0x7fff001fef0d = t280;
    *(uint8_t*)0x7fff001fef0c = t281;
    *(uint8_t*)0x7fff001fef0b = t282;
    *(uint8_t*)0x7fff001fef0a = t283;
    *(uint8_t*)0x7fff001fef09 = t284;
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
    *(uint8_t*)0x7fff001fef37 = t285;
    *(uint8_t*)0x7fff001fef36 = t286;
    *(uint8_t*)0x7fff001fef35 = t287;
    *(uint8_t*)0x7fff001fef34 = t288;
    *(uint8_t*)0x7fff001fef33 = t289;
    *(uint8_t*)0x7fff001fef32 = t290;
    *(uint8_t*)0x7fff001fef31 = t291;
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
    *(uint8_t*)0x7fff001fef67 = t292;
    *(uint8_t*)0x7fff001fef66 = t293;
    *(uint8_t*)0x7fff001fef65 = t294;
    *(uint8_t*)0x7fff001fef64 = t295;
    *(uint8_t*)0x7fff001fef63 = t296;
    *(uint8_t*)0x7fff001fef62 = t297;
    *(uint8_t*)0x7fff001fef61 = t298;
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
    *(uint8_t*)0x7fff001fef7f = t299;
    *(uint8_t*)0x7fff001fef7e = t300;
    *(uint8_t*)0x7fff001fef7d = t301;
    *(uint8_t*)0x7fff001fef7c = t302;
    *(uint8_t*)0x7fff001fef7b = t303;
    *(uint8_t*)0x7fff001fef7a = t304;
    *(uint8_t*)0x7fff001fef79 = t305;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t306;
    *(uint8_t*)0x7fff001fefbe = t307;
    *(uint8_t*)0x7fff001fefbd = t308;
    *(uint8_t*)0x7fff001fefbc = t309;
    *(uint8_t*)0x7fff001fefbb = t310;
    *(uint8_t*)0x7fff001fefba = t311;
    *(uint8_t*)0x7fff001fefb9 = t312;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803f7a36: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801bc615: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801bc620: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0x1874f65114097d355daf480f90673003;

    // 0x1801bc636: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x1812bc14e: push rbp
    *(uint8_t*)0x7fff001fee37 = t306;
    *(uint8_t*)0x7fff001fee36 = t307;
    *(uint8_t*)0x7fff001fee35 = t308;
    *(uint8_t*)0x7fff001fee34 = t309;
    *(uint8_t*)0x7fff001fee33 = t310;
    *(uint8_t*)0x7fff001fee32 = t311;
    *(uint8_t*)0x7fff001fee31 = t312;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1812bc17b: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x355348a1af0cf465;

    // 0x1812bc17e: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1812bc18e: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x6765a7d81acdccfa;

    // 0x1812bc198: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2850;

    // 0x1812bc1a8: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x355348a1af0cf466;

    // 0x1812bc1c5: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x5d;
    *(uint8_t*)0x7fff001fed86 = 0xaf;
    *(uint8_t*)0x7fff001fed85 = 0x48;
    *(uint8_t*)0x7fff001fed84 = 0xf;
    *(uint8_t*)0x7fff001fed83 = 0x90;
    *(uint8_t*)0x7fff001fed82 = 0x67;
    *(uint8_t*)0x7fff001fed81 = 0x30;
    *(uint64_t*)0x7fff001fed80 = v2900;

    // 0x1812bc1e6: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2938;

    // 0x1812bc237: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3018;

    // 0x1812bc242: cmp r11, rdi
    *(bytes<0>*)<sym> = v3033;

    // 0x1812bc275: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t313;
    *(uint8_t*)0x7fff001fed3e = t314;
    *(uint8_t*)0x7fff001fed3d = t315;
    *(uint8_t*)0x7fff001fed3c = t316;
    *(uint8_t*)0x7fff001fed3b = t317;
    *(uint8_t*)0x7fff001fed3a = t318;
    *(uint8_t*)0x7fff001fed39 = t319;
    *(uint64_t*)0x7fff001fed38 = v3161;

    // 0x1812bc294: cmp rdx, 0x40
    *(bytes<0>*)<sym> = t320;

    // 0x1812bc298: adc eax, 0
    *(bytes<0>*)<sym> = t321;

    // 0x1812bc2a9: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xae;
    *(uint8_t*)0x7fff001fed8e = 0x71;
    *(uint8_t*)0x7fff001fed8d = 0xd9;
    *(uint8_t*)0x7fff001fed8c = 0x57;
    *(uint8_t*)0x7fff001fed8b = 0x2b;
    *(uint8_t*)0x7fff001fed8a = 0x6f;
    *(uint8_t*)0x7fff001fed89 = 0xa2;
    *(uint64_t*)0x7fff001fed88 = v3227;

    // 0x1812bc2bf: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x7f;
    *(uint8_t*)0x7fff001fed92 = 0xff;
    *(uint8_t*)0x7fff001fed91 = 0xb6;
    *(uint64_t*)0x7fff001fed90 = v3244;

    // 0x1812bc2cb: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t322;
    *(uint8_t*)0x7fff001fee1e = t323;
    *(uint8_t*)0x7fff001fee1d = t324;
    *(uint8_t*)0x7fff001fee1c = t325;
    *(uint8_t*)0x7fff001fee1b = t326;
    *(uint8_t*)0x7fff001fee1a = t327;
    *(uint8_t*)0x7fff001fee19 = t328;
    *(uint64_t*)0x7fff001fee18 = v3257;

    // 0x1812bc2d7: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3270;

    // 0x1812bc2e6: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3283;

    // 0x1812bc2f5: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3296;

    // 0x1812bc304: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3311;

    // 0x1812bc308: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t329;
    *(uint8_t*)0x7fff001fed46 = t330;
    *(uint8_t*)0x7fff001fed45 = t331;
    *(uint8_t*)0x7fff001fed44 = t332;
    *(uint8_t*)0x7fff001fed43 = t333;
    *(uint8_t*)0x7fff001fed42 = t334;
    *(uint8_t*)0x7fff001fed41 = t335;
    *(uint64_t*)0x7fff001fed40 = v3225;

    // 0x1812bc31c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t336;
    *(uint8_t*)0x7fff001fee0e = t337;
    *(uint8_t*)0x7fff001fee0d = t338;
    *(uint8_t*)0x7fff001fee0c = t339;
    *(uint8_t*)0x7fff001fee0b = t340;
    *(uint8_t*)0x7fff001fee0a = t341;
    *(uint8_t*)0x7fff001fee09 = t342;
    *(uint64_t*)0x7fff001fee08 = v3349;

    // 0x1812bc331: cmp rcx, rdi
    *(bytes<0>*)<sym> = v3372;

    // 0x1812bc345: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3418;

    // 0x1812bc35b: mov dword ptr [rbp - 0x30], ecx
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1812bc36c: cmp r15, 0x28
    *(bytes<0>*)<sym> = t343;

    // 0x1812bc370: mov esi, ecx
    *(bytes<0>*)<sym> = t344;

    // 0x1812bc372: adc esi, 0
    *(bytes<0>*)<sym> = t345;

    // 0x1812bc383: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2898;

    // 0x1812bc38e: cmp r11, 0x50
    *(bytes<0>*)<sym> = t346;

    // 0x1812bc392: adc ecx, 0
    *(bytes<0>*)<sym> = t347;

    // 0x1812bc476: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = t348;
    *(uint8_t*)0x7fff001fed5e = t349;
    *(uint8_t*)0x7fff001fed5d = t350;
    *(uint8_t*)0x7fff001fed5c = t351;
    *(uint8_t*)0x7fff001fed5b = t352;
    *(uint8_t*)0x7fff001fed5a = t353;
    *(uint8_t*)0x7fff001fed59 = t354;
    *(uint64_t*)0x7fff001fed58 = v3828;

    // 0x1812bc480: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t355;
    *(uint8_t*)0x7fff001fed2e = t356;
    *(uint8_t*)0x7fff001fed2d = t357;
    *(uint8_t*)0x7fff001fed2c = t358;
    *(uint8_t*)0x7fff001fed2b = t359;
    *(uint8_t*)0x7fff001fed2a = t360;
    *(uint8_t*)0x7fff001fed29 = t361;
    *(uint64_t*)0x7fff001fed28 = v3843;

    // 0x1812bc4d4: cmp r14, rax
    *(bytes<0>*)<sym> = t362;

    // 0x1812bc4df: and eax, r8d
    *(bytes<0>*)<sym> = t363;

    // 0x1812bc4e2: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t364;
    *(uint8_t*)0x7fff001feda6 = t365;
    *(uint8_t*)0x7fff001feda5 = t366;
    *(uint8_t*)0x7fff001feda4 = t367;
    *(uint8_t*)0x7fff001feda3 = t368;
    *(uint8_t*)0x7fff001feda2 = t369;
    *(uint8_t*)0x7fff001feda1 = t370;
    *(uint64_t*)0x7fff001feda0 = v3958;

    // 0x1812bc572: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0xff;
    *(uint8_t*)0x7fff001fedc6 = 0xb2;
    *(uint8_t*)0x7fff001fedc5 = 0x64;
    *(uint8_t*)0x7fff001fedc4 = 0xe1;
    *(uint8_t*)0x7fff001fedc3 = 0x52;
    *(uint8_t*)0x7fff001fedc2 = 0x96;
    *(uint8_t*)0x7fff001fedc1 = 0x75;
    *(uint64_t*)0x7fff001fedc0 = v3435;

    // 0x1812bc576: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x1812bc58a: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4159;

    // 0x1812bc595: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t371;
    *(uint8_t*)0x7fff001fee26 = t372;
    *(uint8_t*)0x7fff001fee25 = t373;
    *(uint8_t*)0x7fff001fee24 = t374;
    *(uint8_t*)0x7fff001fee23 = t375;
    *(uint8_t*)0x7fff001fee22 = t376;
    *(uint8_t*)0x7fff001fee21 = t377;
    *(uint64_t*)0x7fff001fee20 = v4172;

    // 0x1812bc5a6: cmp rax, rcx
    *(bytes<0>*)<sym> = t378;

    // 0x1812bc5ad: mov byte ptr [rbp - 3], r12b
    *(uint8_t*)0x7fff001fee2d = t379;
    *(uint8_t*)0x7fff001fee2d = t379;

    // 0x1812bc5ed: cmp r11, rax
    *(bytes<0>*)<sym> = t380;

    // 0x1812bc5f3: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = t381;
    *(uint8_t*)0x7fff001fee2c = t381;

    // 0x1812bc629: mov qword ptr [rcx + r10], rdx
    *(uint8_t*)0x17 = t382;
    *(uint8_t*)0x16 = t383;
    *(uint8_t*)0x15 = t384;
    *(uint8_t*)0x14 = t385;
    *(uint8_t*)0x13 = t386;
    *(uint8_t*)0x12 = t387;
    *(uint8_t*)0x11 = t388;
    *(uint64_t*)0x10 = v4328;

    // 0x1812bc641: cmp r11, rax
    *(bytes<0>*)<sym> = t389;

    // 0x1812bc648: mov byte ptr [rbp - 2], r10b
    *(uint8_t*)0x7fff001fee2e = t390;
    *(uint8_t*)0x7fff001fee2e = t390;

    // 0x1812bc67d: mov dword ptr [r9 + rcx], r11d
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint8_t*)0x18 = 0x0;
    *(uint32_t*)0x18 = 0x0;

    // 0x1812bc68b: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t391;
    *(uint8_t*)0x7fff001fed4e = t392;
    *(uint8_t*)0x7fff001fed4d = t393;
    *(uint8_t*)0x7fff001fed4c = t394;
    *(uint8_t*)0x7fff001fed4b = t395;
    *(uint8_t*)0x7fff001fed4a = t396;
    *(uint8_t*)0x7fff001fed49 = t397;
    *(uint64_t*)0x7fff001fed48 = v4439;

    // 0x1812bc6b6: movzx eax, bl
    *(bytes<0>*)<sym> = t398;
    *(bytes<0>*)<sym> = t399;

    // 0x1812bc6b9: and eax, r13d
    *(bytes<0>*)<sym> = t400;

    // 0x1812bc6bc: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t401;
    *(uint8_t*)0x7fff001fee06 = t402;
    *(uint8_t*)0x7fff001fee05 = t403;
    *(uint8_t*)0x7fff001fee04 = t404;
    *(uint8_t*)0x7fff001fee03 = t405;
    *(uint8_t*)0x7fff001fee02 = t406;
    *(uint8_t*)0x7fff001fee01 = t407;
    *(uint64_t*)0x7fff001fee00 = v4508;

    // 0x1812bc6c4: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t408;
    *(uint8_t*)0x7fff001fed76 = t409;
    *(uint8_t*)0x7fff001fed75 = t410;
    *(uint8_t*)0x7fff001fed74 = t411;
    *(uint8_t*)0x7fff001fed73 = t412;
    *(uint8_t*)0x7fff001fed72 = t413;
    *(uint8_t*)0x7fff001fed71 = t414;
    *(uint64_t*)0x7fff001fed70 = v4526;

    // 0x1812bc6d9: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t415;
    *(uint8_t*)0x7fff001fedfe = t416;
    *(uint8_t*)0x7fff001fedfd = t417;
    *(uint8_t*)0x7fff001fedfc = t418;
    *(uint8_t*)0x7fff001fedfb = t419;
    *(uint8_t*)0x7fff001fedfa = t420;
    *(uint8_t*)0x7fff001fedf9 = t421;
    *(uint64_t*)0x7fff001fedf8 = v4552;

    // 0x1812bc6f0: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4583;

    // 0x1812bc712: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4620;

    // 0x1812bc71c: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4638;

    // 0x1812bc723: cmp r9, rcx
    *(bytes<0>*)<sym> = v4638;

    // 0x1812bc7a5: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4805;

    // 0x1812bc7ac: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4823;

    // 0x1812bc7c1: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf523ed523fcbdc15;

    // 0x1812bc7c8: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1812bc807: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4ae2306631ea5de4;

    // 0x1812bc80e: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4943;

    // 0x1812bc856: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xda92e4d42e209ba5;

    // 0x1812bc85f: mov dword ptr [rbp - 0x5c], esi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x1812bc891: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x58;
    *(uint8_t*)0x7fff001fedf6 = 0xc1;
    *(uint8_t*)0x7fff001fedf5 = 0xe7;
    *(uint8_t*)0x7fff001fedf4 = 0x32;
    *(uint8_t*)0x7fff001fedf3 = 0xdf;
    *(uint8_t*)0x7fff001fedf2 = 0xb9;
    *(uint8_t*)0x7fff001fedf1 = 0x1e;
    *(uint64_t*)0x7fff001fedf0 = v5107;

    // 0x1812bc8ea: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t422;
    *(uint8_t*)0x7fff001fee26 = t423;
    *(uint8_t*)0x7fff001fee25 = t424;
    *(uint8_t*)0x7fff001fee24 = t425;
    *(uint8_t*)0x7fff001fee23 = t426;
    *(uint8_t*)0x7fff001fee22 = t427;
    *(uint8_t*)0x7fff001fee21 = t428;
    *(uint64_t*)0x7fff001fee20 = v5234;

    // 0x1812bc962: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x1;

    // 0x1812bc96d: cmp r9, r8
    *(bytes<0>*)<sym> = v5387;

    // 0x1812bc976: cmp r9, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812bc9e3: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5542;

    // 0x1812bc9ee: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5632;

    // 0x1812bcadf: mov qword ptr [rdx], r12
    *(uint8_t*)0x7fff001fee47 = t429;
    *(uint8_t*)0x7fff001fee46 = t430;
    *(uint8_t*)0x7fff001fee45 = t431;
    *(uint8_t*)0x7fff001fee44 = t432;
    *(uint8_t*)0x7fff001fee43 = t433;
    *(uint8_t*)0x7fff001fee42 = t434;
    *(uint8_t*)0x7fff001fee41 = t435;
    *(uint64_t*)0x7fff001fee40 = v5242;

    // 0x1812bcaee: mov qword ptr [rdx + 0x78], r13
    *(uint8_t*)0x7fff001feebf = t436;
    *(uint8_t*)0x7fff001feebe = t437;
    *(uint8_t*)0x7fff001feebd = t438;
    *(uint8_t*)0x7fff001feebc = t439;
    *(uint8_t*)0x7fff001feebb = t440;
    *(uint8_t*)0x7fff001feeba = t441;
    *(uint8_t*)0x7fff001feeb9 = t442;
    *(uint64_t*)0x7fff001feeb8 = v5548;

    // 0x1812bcb3e: movzx ecx, cl
    *(bytes<0>*)<sym> = t443;
    *(bytes<0>*)<sym> = t444;

    // 0x1812bcb41: and ecx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t445;

    // 0x1812bcbb6: mov qword ptr [r15 + 0xb8], rdi
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v6220;

    // 0x1812bcbf2: mov qword ptr [r15 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t446;
    *(uint8_t*)0x7fff001fefb6 = t447;
    *(uint8_t*)0x7fff001fefb5 = t448;
    *(uint8_t*)0x7fff001fefb4 = t449;
    *(uint8_t*)0x7fff001fefb3 = t450;
    *(uint8_t*)0x7fff001fefb2 = t451;
    *(uint8_t*)0x7fff001fefb1 = t452;
    *(uint64_t*)0x7fff001fefb0 = v5797;

    // 0x1812bcbf9: mov qword ptr [r15 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = t453;
    *(uint8_t*)0x7fff001fefc6 = t454;
    *(uint8_t*)0x7fff001fefc5 = t455;
    *(uint8_t*)0x7fff001fefc4 = t456;
    *(uint8_t*)0x7fff001fefc3 = t457;
    *(uint8_t*)0x7fff001fefc2 = t458;
    *(uint8_t*)0x7fff001fefc1 = t459;
    *(uint64_t*)0x7fff001fefc0 = v6302;

    // 0x1812bcc00: mov qword ptr [r15 + 0x188], r14
    *(uint8_t*)0x7fff001fefcf = t460;
    *(uint8_t*)0x7fff001fefce = t461;
    *(uint8_t*)0x7fff001fefcd = t462;
    *(uint8_t*)0x7fff001fefcc = t463;
    *(uint8_t*)0x7fff001fefcb = t464;
    *(uint8_t*)0x7fff001fefca = t465;
    *(uint8_t*)0x7fff001fefc9 = t466;
    *(uint64_t*)0x7fff001fefc8 = v6310;

    // 0x1812bcce3: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t467;
    *(uint8_t*)0x7fff001fefde = t468;
    *(uint8_t*)0x7fff001fefdd = t469;
    *(uint8_t*)0x7fff001fefdc = t470;
    *(uint8_t*)0x7fff001fefdb = t471;
    *(uint8_t*)0x7fff001fefda = t472;
    *(uint8_t*)0x7fff001fefd9 = t473;
    *(uint64_t*)0x7fff001fefd8 = v6579;

    // 0x1812bcd66: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t474;
    *(uint8_t*)0x7fff001fefe6 = t475;
    *(uint8_t*)0x7fff001fefe5 = t476;
    *(uint8_t*)0x7fff001fefe4 = t477;
    *(uint8_t*)0x7fff001fefe3 = t478;
    *(uint8_t*)0x7fff001fefe2 = t479;
    *(uint8_t*)0x7fff001fefe1 = t480;
    *(uint64_t*)0x7fff001fefe0 = v6734;

    // 0x1812bcdaa: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x4b;
    *(uint8_t*)0x7fff001fefee = 0xfd;
    *(uint8_t*)0x7fff001fefed = 0x40;
    *(uint8_t*)0x7fff001fefec = 0x3d;
    *(uint8_t*)0x7fff001fefeb = 0x30;
    *(uint8_t*)0x7fff001fefea = 0x3f;
    *(uint8_t*)0x7fff001fefe9 = 0x15;
    *(uint64_t*)0x7fff001fefe8 = v6817;

    // 0x1812bcdb5: mov qword ptr [r12 + 0x1b0], 0
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = 0x0;

    // 0x1812bcdc1: mov qword ptr [r12 + 0x1b8], rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x2e;
    *(uint64_t*)0x7fff001feff8 = v6836;
```
