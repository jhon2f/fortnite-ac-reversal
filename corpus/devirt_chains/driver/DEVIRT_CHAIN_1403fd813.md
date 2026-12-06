# Devirtualized pseudocode — chain driver_1403fd813

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fd813` |
| seed | `0xae2eab11aa2f2500` |
| insns_emulated | `3512` |
| expected_insns | `1063` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd71dbdc7c624dc07` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 997 |
| raw mem_writes | 5967 |
| stmts after lifting | 2274 |
| constant-only writes before fold | 1237 |
| constant-only writes after fold  | 1237 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 683 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0xd71dbdc7c624c961
   rcx = 0x0
   rdx = 0x7fff001ff300
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xd71dbdc7c624dc09
```

## CSE common sub-expressions

```
    t1 = (v3058 ^ v3056)
    t2 = (v3060 * v3056)
    t3 = (v3071 >> 0x3c)
    t4 = (v3099 >> 0x2c)
    t5 = zext<?>(v3110)
    t6 = (v3103 >> (zext<64>(extract<7:0>(v3073)) & 0x3f))
    t7 = (v3113 ^ v3067)
    t8 = (v3129 ^ v3127)
    t9 = (v3131 * v3127)
   t10 = (v3142 >> 0x3c)
   t11 = (v3151 >> 0x2c)
   t12 = zext<?>(v3162)
   t13 = (v3155 >> (zext<64>(extract<7:0>(v3144)) & 0x3f))
   t14 = (v3120 * v3056)
   t15 = (v3165 ^ v3138)
   t16 = (v3176 * v3127)
   t17 = (v3183 ^ v3172)
   t18 = (v3196 ^ v3194)
   t19 = (v3198 * v3194)
   t20 = (v3209 >> 0x3c)
   t21 = (v3218 >> 0x2c)
   t22 = zext<?>(v3229)
   t23 = (v3222 >> (zext<64>(extract<7:0>(v3211)) & 0x3f))
   t24 = (v3239 + v3187)
   t25 = (v3232 ^ v3205)
   t26 = (v3260 * v3194)
   t27 = (v3267 ^ v3172)
   t28 = (v3280 ^ v3278)
   t29 = (v3282 * v3278)
   t30 = (v3293 >> 0x3c)
   t31 = (v3302 >> 0x2c)
   t32 = zext<?>(v3313)
   t33 = (v3306 >> (zext<64>(extract<7:0>(v3295)) & 0x3f))
   t34 = (v3323 ^ v3271)
   t35 = (v3316 ^ v3289)
   t36 = (v3332 * v3278)
   t37 = (v3339 ^ v3172)
   t38 = (v3350 ^ v3343)
   t39 = (v3352 | v3325)
   t40 = concat(0x0, ((v3371 == 1) ? 0x1 : 0x0))
   t41 = (v3377 ^ v3375)
   t42 = (v3379 * v3375)
   t43 = (v3390 >> 0x3c)
   t44 = (v3399 >> 0x2c)
   t45 = zext<?>(v3410)
   t46 = (v3403 >> (zext<64>(extract<7:0>(v3392)) & 0x3f))
   t47 = (v3413 ^ v3386)
   t48 = (v3420 * v3375)
   t49 = (v3427 ^ v3172)
   t50 = concat(0x0, ((v3453 == 1) ? 0x1 : 0x0))
   t51 = (v3461 ^ v3459)
   t52 = (v3463 * v3459)
   t53 = (v3474 >> 0x3c)
   t54 = (v3513 >> 0x20)
   t55 = zext<?>(v3524)
   t56 = (v3517 >> (zext<64>(extract<7:0>(v3476)) & 0x3f))
   t57 = zext<?>(v3534)
   t58 = (v3555 ^ v3553)
   t59 = (v3557 * v3553)
   t60 = (v3568 >> 0x3c)
   t61 = (v3577 >> 0x20)
   t62 = zext<?>(v3588)
   t63 = (v3581 >> (zext<64>(extract<7:0>(v3570)) & 0x3f))
   t64 = (v3527 ^ v3470)
   t65 = (v3598 * v3459)
   t66 = (v3591 ^ v3564)
   t67 = (v3609 * v3553)
   t68 = (v3622 ^ v3620)
   t69 = (v3624 * v3620)
   t70 = (v3635 >> 0x3c)
   t71 = (v3644 >> 0x20)
   t72 = zext<?>(v3655)
   t73 = (v3648 >> (zext<64>(extract<7:0>(v3637)) & 0x3f))
   t74 = (v3658 ^ v3631)
   t75 = (v3665 * v3620)
   t76 = (v3678 ^ v3676)
   t77 = (v3691 * v3676)
   t78 = (v3702 >> 0x3c)
   t79 = (v3711 >> 0x20)
   t80 = zext<?>(v3722)
   t81 = (v3715 >> (zext<64>(extract<7:0>(v3704)) & 0x3f))
   t82 = (v3725 ^ v3698)
   t83 = (v3732 * v3676)
   t84 = (v3743 * v3535)
   t85 = (v3771 - v3745)
   t86 = (v3605 ^ v3616)
   t87 = (v3672 ^ v3616)
   t88 = (v3739 ^ v3616)
   t89 = concat(0x0, ((v3830 == 0) ? 0x1 : 0x0))
   t90 = concat(0x0, ((v3830 == 1) ? 0x1 : 0x0))
   t91 = (v3849 ^ v3794)
   t92 = concat(0x0, ((v3863 == 0) ? 0x1 : 0x0))
   t93 = (v3878 ^ v3787)
   t94 = concat(0x0, ((v3892 == 0) ? 0x1 : 0x0))
   t95 = (v3887 | v3858)
   t96 = concat(extract<63:8>(v3858), ((v3912 == 1) ? 0x1 : 0x0))
   t97 = concat(0x0, (0x1 & ((v3912 == 1) ? 0x1 : 0x0)))
   t98 = (v3457 ^ v3925)
   t99 = (v3927 * v3925)
  t100 = (v3938 >> 0x3c)
  t101 = (v3947 >> 0x20)
  t102 = zext<?>(v3958)
  t103 = (v3951 >> (zext<64>(extract<7:0>(v3940)) & 0x3f))
  t104 = zext<?>(v3969)
  t105 = zext<?>(v3974)
  t106 = (v3961 ^ v3934)
  t107 = (v3993 * v3925)
  t108 = (v4000 ^ v3616)
  t109 = (v3783 + v3781)
  t110 = (v4030 - v4022)
  t111 = (v4040 + v4032)
  t112 = (v4052 ^ v4050)
  t113 = (v4054 * v4050)
  t114 = (v4065 >> 0x3c)
  t115 = (v4093 >> 0x12)
  t116 = zext<?>(v4104)
  t117 = (v4097 >> (zext<64>(extract<7:0>(v4067)) & 0x3f))
  t118 = (v4042 * v3975)
  t119 = (v4114 + v4022)
  t120 = (v4107 ^ v4061)
  t121 = (v4126 * v4050)
  t122 = (v4139 ^ v4137)
  t123 = (v4141 * v4137)
  t124 = (v4152 >> 0x3c)
  t125 = (v4161 >> 0x12)
  t126 = zext<?>(v4172)
  t127 = (v4165 >> (zext<64>(extract<7:0>(v4154)) & 0x3f))
  t128 = (v4175 ^ v4148)
  t129 = (v4182 * v4137)
  t130 = (v4189 ^ v4133)
  t131 = (v4200 ^ v4193)
  t132 = (v4211 ^ v4209)
  t133 = (v4213 * v4209)
  t134 = (v4224 >> 0x3c)
  t135 = (v4233 >> 0x12)
  t136 = zext<?>(v4244)
  t137 = (v4237 >> (zext<64>(extract<7:0>(v4226)) & 0x3f))
  t138 = (v4247 ^ v4220)
  t139 = (v4254 * v4209)
  t140 = (v4261 ^ v4133)
  t141 = (v4272 ^ v4265)
  t142 = (v4292 - v4118)
  t143 = (v4274 | v4202)
  t144 = concat(extract<63:8>(v4265), ((v4328 == 1) ? 0x1 : 0x0))
  t145 = (v4334 ^ v4332)
  t146 = (v4336 * v4332)
  t147 = (v4347 >> 0x3c)
  t148 = (v4356 >> 0x12)
  t149 = zext<?>(v4367)
  t150 = (v4360 >> (zext<64>(extract<7:0>(v4349)) & 0x3f))
  t151 = (v4370 ^ v4343)
  t152 = (v4377 * v4332)
  t153 = concat(extract<63:8>(v4265), 0x0)
  t154 = (v4384 ^ v4133)
  t155 = concat(0x0, ((v4410 == 1) ? 0x1 : 0x0))
  t156 = (v3028 ^ v4438)
  t157 = (v4440 * v4438)
  t158 = (v4451 >> 0x3c)
  t159 = (v4460 >> 0x12)
  t160 = zext<?>(v4471)
  t161 = (v4464 >> (zext<64>(extract<7:0>(v4453)) & 0x3f))
  t162 = (v4474 ^ v4447)
  t163 = (v4481 * v4438)
  t164 = (v4488 ^ v4133)
  t165 = (v4492 - v4302)
  t166 = (v4539 + v4518)
  t167 = (v4553 ^ v4549)
  t168 = (v4555 * v4549)
  t169 = (v4566 >> 0x3c)
  t170 = (v4592 >> 0x10)
  t171 = zext<?>(v4603)
  t172 = (v4596 >> (zext<64>(extract<7:0>(v4568)) & 0x3f))
  t173 = (v4606 ^ v4562)
  t174 = (v4622 ^ v4620)
  t175 = (v4624 * v4620)
  t176 = (v4635 >> 0x3c)
  t177 = (v4644 >> 0x10)
  t178 = zext<?>(v4655)
  t179 = (v4648 >> (zext<64>(extract<7:0>(v4637)) & 0x3f))
  t180 = (v4613 * v4549)
  t181 = (v4658 ^ v4631)
  t182 = (v4669 * v4620)
  t183 = (v4665 ^ v4676)
  t184 = (v4689 ^ v4687)
  t185 = (v4691 * v4687)
  t186 = (v4702 >> 0x3c)
  t187 = (v4711 >> 0x10)
  t188 = zext<?>(v4722)
  t189 = (v4715 >> (zext<64>(extract<7:0>(v4704)) & 0x3f))
  t190 = (v4732 ^ v4680)
  t191 = (v4725 ^ v4698)
  t192 = (v4741 * v4687)
  t193 = (v4748 ^ v4676)
  t194 = (v4759 ^ v4752)
  t195 = (v4804 - v4796)
  t196 = (v4761 | v4734)
  t197 = concat(extract<63:8>(v4752), ((v4847 == 1) ? 0x1 : 0x0))
  t198 = (v4853 ^ v4851)
  t199 = (v4855 * v4851)
  t200 = (v4866 >> 0x3c)
  t201 = (v4875 >> 0x10)
  t202 = zext<?>(v4886)
  t203 = (v4879 >> (zext<64>(extract<7:0>(v4868)) & 0x3f))
  t204 = (v4889 ^ v4862)
  t205 = (v4896 * v4851)
  t206 = concat(extract<63:8>(v4752), 0x0)
  t207 = (v4903 ^ v4676)
  t208 = concat(0x0, ((v4936 == 1) ? 0x1 : 0x0))
  t209 = (v5092 - v5018)
  t210 = (v5220 + v5213)
  t211 = (v5236 + v5228)
  t212 = (v4551 ^ v5313)
  t213 = (v5315 * v5313)
  t214 = (v5326 >> 0x3c)
  t215 = (v5335 >> 0x10)
  t216 = zext<?>(v5346)
  t217 = (v5339 >> (zext<64>(extract<7:0>(v5328)) & 0x3f))
  t218 = (v5349 ^ v5322)
  t219 = (v5356 * v5313)
  t220 = (v5363 ^ v4676)
  t221 = (v5385 - v4302)
  t222 = (v5421 + v5413)
  t223 = (v4796 + v4940)
  t224 = (v5447 + v5439)
  t225 = (v6985 * v3535)
  t226 = (v6991 + v6987)
  t227 = (v6987 - v7003)
  t228 = (v7015 + v7007)
  t229 = (v7017 * v7025)
  t230 = (v7007 - v7027)
  t231 = (v7050 + v7042)
  t232 = (v7085 + v7077)
  t233 = (v7141 - v7134)
  t234 = (v7151 + v7143)
  t235 = (v7207 | v3832)
  t236 = (v7214 | v3894)
  t237 = (v7244 * v7242)
  t238 = (v7250 + v7246)
  t239 = (v7252 * v7267)
  t240 = (v7267 - v7284)
  t241 = (v7310 * v7153)
  t242 = (v7178 - v7312)
  t243 = (v7153 - v7312)
  t244 = -(v4992)
  t245 = (v7356 * v7284)
  t246 = (v7358 - v7352)
  t247 = (v7362 * v7025)
  t248 = (v7370 + v7352)
  t249 = (v7382 + v4004)
  t250 = (v7384 * v7025)
  t251 = (v7396 - v7392)
  t252 = (v7423 - v7392)
  t253 = (v7441 + v7433)
  t254 = (v7459 + v7451)
  t255 = (v7494 + v7486)
  t256 = (v7543 + v7374)
  t257 = (v7286 - v7374)
  t258 = -(v7575)
  t259 = (v7616 + v7316)
  t260 = (v7686 * v7688)
  t261 = (v7690 - v7348)
  t262 = (v7694 * v3975)
  t263 = (v7702 + v7348)
  t264 = (v7706 + v7688)
  t265 = -(v7706)
  t266 = (v7724 - v7688)
  t267 = (v7747 + v7726)
  t268 = (v7818 * v7303)
  t269 = (v7808 + v7820)
  t270 = (v7832 - v7820)
  t271 = (v7810 - v7820)
  t272 = (v7902 - v7904)
  t273 = (v7906 - v7895)
  t274 = (v7924 + v7922)
  t275 = (v7303 * v7926)
  t276 = (v7947 - v7943)
  t277 = (v7963 + v7955)
  t278 = (v7926 - v7943)
  t279 = (v7997 + v7943)
  t280 = (v8021 + v8013)
  t281 = (v7392 + v4940)
  t282 = (v8066 + v8058)
  t283 = (v8095 * v3535)
  t284 = (v7003 + v8097)
  t285 = (v8101 + v7027)
  t286 = (v8149 + v8141)
  t287 = (v8151 + (v5033 + v5469))
  t288 = extract<63:56>(v2048)
  t289 = extract<55:48>(v2048)
  t290 = extract<47:40>(v2048)
  t291 = extract<39:32>(v2048)
  t292 = extract<31:24>(v2048)
  t293 = extract<23:16>(v2048)
  t294 = extract<15:8>(v2048)
  t295 = extract<63:56>(v2050)
  t296 = extract<55:48>(v2050)
  t297 = extract<47:40>(v2050)
  t298 = extract<39:32>(v2050)
  t299 = extract<31:24>(v2050)
  t300 = extract<23:16>(v2050)
  t301 = extract<15:8>(v2050)
  t302 = extract<63:56>(v2054)
  t303 = extract<55:48>(v2054)
  t304 = extract<47:40>(v2054)
  t305 = extract<39:32>(v2054)
  t306 = extract<31:24>(v2054)
  t307 = extract<23:16>(v2054)
  t308 = extract<15:8>(v2054)
  t309 = extract<63:56>(v2058)
  t310 = extract<55:48>(v2058)
  t311 = extract<47:40>(v2058)
  t312 = extract<39:32>(v2058)
  t313 = extract<31:24>(v2058)
  t314 = extract<23:16>(v2058)
  t315 = extract<15:8>(v2058)
  t316 = extract<63:56>(v2056)
  t317 = extract<55:48>(v2056)
  t318 = extract<47:40>(v2056)
  t319 = extract<39:32>(v2056)
  t320 = extract<31:24>(v2056)
  t321 = extract<23:16>(v2056)
  t322 = extract<15:8>(v2056)
  t323 = extract<63:56>(v2051)
  t324 = extract<55:48>(v2051)
  t325 = extract<47:40>(v2051)
  t326 = extract<39:32>(v2051)
  t327 = extract<31:24>(v2051)
  t328 = extract<23:16>(v2051)
  t329 = extract<15:8>(v2051)
  t330 = extract<63:56>(v2053)
  t331 = extract<55:48>(v2053)
  t332 = extract<47:40>(v2053)
  t333 = extract<39:32>(v2053)
  t334 = extract<31:24>(v2053)
  t335 = extract<23:16>(v2053)
  t336 = extract<15:8>(v2053)
  t337 = extract<63:56>(v2055)
  t338 = extract<55:48>(v2055)
  t339 = extract<47:40>(v2055)
  t340 = extract<39:32>(v2055)
  t341 = extract<31:24>(v2055)
  t342 = extract<23:16>(v2055)
  t343 = extract<15:8>(v2055)
  t344 = extract<63:56>(v2057)
  t345 = extract<55:48>(v2057)
  t346 = extract<47:40>(v2057)
  t347 = extract<39:32>(v2057)
  t348 = extract<31:24>(v2057)
  t349 = extract<23:16>(v2057)
  t350 = extract<15:8>(v2057)
  t351 = extract<63:56>(v2403)
  t352 = extract<55:48>(v2403)
  t353 = extract<47:40>(v2403)
  t354 = extract<39:32>(v2403)
  t355 = extract<31:24>(v2403)
  t356 = extract<23:16>(v2403)
  t357 = extract<15:8>(v2403)
  t358 = extract<63:56>(v2059)
  t359 = extract<55:48>(v2059)
  t360 = extract<47:40>(v2059)
  t361 = extract<39:32>(v2059)
  t362 = extract<31:24>(v2059)
  t363 = extract<23:16>(v2059)
  t364 = extract<15:8>(v2059)
  t365 = extract<63:56>(v2049)
  t366 = extract<55:48>(v2049)
  t367 = extract<47:40>(v2049)
  t368 = extract<39:32>(v2049)
  t369 = extract<31:24>(v2049)
  t370 = extract<23:16>(v2049)
  t371 = extract<15:8>(v2049)
  t372 = extract<31:0>(v3073)
  t373 = extract<31:0>(v3144)
  t374 = extract<31:0>(v3211)
  t375 = extract<63:56>(v3241)
  t376 = extract<55:48>(v3241)
  t377 = extract<47:40>(v3241)
  t378 = extract<39:32>(v3241)
  t379 = extract<31:24>(v3241)
  t380 = extract<23:16>(v3241)
  t381 = extract<15:8>(v3241)
  t382 = extract<31:0>(v3295)
  t383 = extract<31:0>(v3392)
  t384 = (v3431 - v3438)
  t385 = extract<31:0>(v3476)
  t386 = (extract<31:0>(v3455) & extract<31:0>(v3373))
  t387 = extract<63:56>(v3535)
  t388 = extract<55:48>(v3535)
  t389 = extract<47:40>(v3535)
  t390 = extract<39:32>(v3535)
  t391 = extract<31:24>(v3534)
  t392 = extract<23:16>(v3534)
  t393 = extract<15:8>(v3534)
  t394 = extract<31:0>(v3570)
  t395 = extract<31:0>(v3637)
  t396 = extract<63:56>(v3457)
  t397 = extract<55:48>(v3457)
  t398 = extract<47:40>(v3457)
  t399 = extract<39:32>(v3457)
  t400 = extract<31:24>(v3457)
  t401 = extract<23:16>(v3457)
  t402 = extract<15:8>(v3457)
  t403 = extract<31:0>(v3704)
  t404 = (v3801 - v3808)
  t405 = extract<31:0>(v3940)
  t406 = (0x1 & ((v3912 == 1) ? 0x1 : 0x0))
  t407 = zext<?>(v3968)
  t408 = (extract<31:0>(v3972) & v3969)
  t409 = extract<63:56>(v3975)
  t410 = extract<55:48>(v3975)
  t411 = extract<47:40>(v3975)
  t412 = extract<39:32>(v3975)
  t413 = extract<31:24>(v3974)
  t414 = extract<23:16>(v3974)
  t415 = extract<15:8>(v3974)
  t416 = extract<63:56>(v4004)
  t417 = extract<55:48>(v4004)
  t418 = extract<47:40>(v4004)
  t419 = extract<39:32>(v4004)
  t420 = extract<31:24>(v4004)
  t421 = extract<23:16>(v4004)
  t422 = extract<15:8>(v4004)
  t423 = extract<31:0>(v4067)
  t424 = extract<31:0>(v4154)
  t425 = extract<31:0>(v4226)
  t426 = extract<31:0>(v4349)
  t427 = (v4395 - v4402)
  t428 = extract<31:0>(v4453)
  t429 = extract<63:56>(v4302)
  t430 = extract<55:48>(v4302)
  t431 = extract<47:40>(v4302)
  t432 = extract<39:32>(v4302)
  t433 = extract<31:24>(v4302)
  t434 = extract<23:16>(v4302)
  t435 = extract<15:8>(v4302)
  t436 = extract<31:0>(v4568)
  t437 = extract<31:0>(v4637)
  t438 = extract<31:0>(v4704)
  t439 = extract<31:0>(v4868)
  t440 = (v4914 - v4921)
  t441 = extract<63:56>(v4953)
  t442 = extract<55:48>(v4953)
  t443 = extract<47:40>(v4953)
  t444 = extract<39:32>(v4953)
  t445 = extract<31:24>(v4953)
  t446 = extract<23:16>(v4953)
  t447 = extract<15:8>(v4953)
  t448 = extract<63:56>(v4966)
  t449 = extract<55:48>(v4966)
  t450 = extract<47:40>(v4966)
  t451 = extract<39:32>(v4966)
  t452 = extract<31:24>(v4966)
  t453 = extract<23:16>(v4966)
  t454 = extract<15:8>(v4966)
  t455 = extract<63:56>(v4979)
  t456 = extract<55:48>(v4979)
  t457 = extract<47:40>(v4979)
  t458 = extract<39:32>(v4979)
  t459 = extract<31:24>(v4979)
  t460 = extract<23:16>(v4979)
  t461 = extract<15:8>(v4979)
  t462 = extract<63:56>(v4992)
  t463 = extract<55:48>(v4992)
  t464 = extract<47:40>(v4992)
  t465 = extract<39:32>(v4992)
  t466 = extract<31:24>(v4992)
  t467 = extract<23:16>(v4992)
  t468 = extract<15:8>(v4992)
  t469 = extract<63:56>(v5020)
  t470 = extract<55:48>(v5020)
  t471 = extract<47:40>(v5020)
  t472 = extract<39:32>(v5020)
  t473 = extract<31:24>(v5020)
  t474 = extract<23:16>(v5020)
  t475 = extract<15:8>(v5020)
  t476 = extract<31:24>(v5018)
  t477 = extract<23:16>(v5018)
  t478 = extract<15:8>(v5018)
  t479 = extract<7:0>(v5018)
  t480 = extract<31:0>(v5018)
  t481 = extract<63:56>(v5250)
  t482 = extract<55:48>(v5250)
  t483 = extract<47:40>(v5250)
  t484 = extract<39:32>(v5250)
  t485 = extract<31:24>(v5250)
  t486 = extract<23:16>(v5250)
  t487 = extract<15:8>(v5250)
  t488 = extract<31:0>(v5328)
  t489 = extract<63:56>(v5367)
  t490 = extract<55:48>(v5367)
  t491 = extract<47:40>(v5367)
  t492 = extract<39:32>(v5367)
  t493 = extract<31:24>(v5367)
  t494 = extract<23:16>(v5367)
  t495 = extract<15:8>(v5367)
  t496 = extract<63:56>(v5461)
  t497 = extract<55:48>(v5461)
  t498 = extract<47:40>(v5461)
  t499 = extract<39:32>(v5461)
  t500 = extract<31:24>(v5461)
  t501 = extract<23:16>(v5461)
  t502 = extract<15:8>(v5461)
  t503 = extract<63:56>((v5033 + v5469))
  t504 = extract<55:48>((v5033 + v5469))
  t505 = extract<47:40>((v5033 + v5469))
  t506 = extract<39:32>((v5033 + v5469))
  t507 = extract<31:24>((v5033 + v5469))
  t508 = extract<23:16>((v5033 + v5469))
  t509 = extract<15:8>((v5033 + v5469))
  t510 = (v5033 + v5469)
  t511 = extract<63:56>(v6972)
  t512 = extract<55:48>(v6972)
  t513 = extract<47:40>(v6972)
  t514 = extract<39:32>(v6972)
  t515 = extract<31:24>(v6972)
  t516 = extract<23:16>(v6972)
  t517 = extract<15:8>(v6972)
  t518 = extract<63:56>(v7027)
  t519 = extract<55:48>(v7027)
  t520 = extract<47:40>(v7027)
  t521 = extract<39:32>(v7027)
  t522 = extract<31:24>(v7027)
  t523 = extract<23:16>(v7027)
  t524 = extract<15:8>(v7027)
  t525 = extract<63:56>(v7269)
  t526 = extract<55:48>(v7269)
  t527 = extract<47:40>(v7269)
  t528 = extract<39:32>(v7269)
  t529 = extract<31:24>(v7269)
  t530 = extract<23:16>(v7269)
  t531 = extract<15:8>(v7269)
  t532 = extract<63:56>(v7595)
  t533 = extract<55:48>(v7595)
  t534 = extract<47:40>(v7595)
  t535 = extract<39:32>(v7595)
  t536 = extract<31:24>(v7595)
  t537 = extract<23:16>(v7595)
  t538 = extract<15:8>(v7595)
  t539 = extract<63:56>(v7650)
  t540 = extract<55:48>(v7650)
  t541 = extract<47:40>(v7650)
  t542 = extract<39:32>(v7650)
  t543 = extract<31:24>(v7650)
  t544 = extract<23:16>(v7650)
  t545 = extract<15:8>(v7650)
  t546 = extract<63:56>(v7671)
  t547 = extract<55:48>(v7671)
  t548 = extract<47:40>(v7671)
  t549 = extract<39:32>(v7671)
  t550 = extract<31:24>(v7671)
  t551 = extract<23:16>(v7671)
  t552 = extract<15:8>(v7671)
  t553 = extract<63:56>(v7787)
  t554 = extract<55:48>(v7787)
  t555 = extract<47:40>(v7787)
  t556 = extract<39:32>(v7787)
  t557 = extract<31:24>(v7787)
  t558 = extract<23:16>(v7787)
  t559 = extract<15:8>(v7787)
  t560 = extract<63:56>(v7874)
  t561 = extract<55:48>(v7874)
  t562 = extract<47:40>(v7874)
  t563 = extract<39:32>(v7874)
  t564 = extract<31:24>(v7874)
  t565 = extract<23:16>(v7874)
  t566 = extract<15:8>(v7874)
  t567 = extract<63:56>(v8031)
  t568 = extract<55:48>(v8031)
  t569 = extract<47:40>(v8031)
  t570 = extract<39:32>(v8031)
  t571 = extract<31:24>(v8031)
  t572 = extract<23:16>(v8031)
  t573 = extract<15:8>(v8031)
  t574 = extract<63:56>(v8076)
  t575 = extract<55:48>(v8076)
  t576 = extract<47:40>(v8076)
  t577 = extract<39:32>(v8076)
  t578 = extract<31:24>(v8076)
  t579 = extract<23:16>(v8076)
  t580 = extract<15:8>(v8076)
  t581 = extract<7:0>(v8227)
  t582 = (0x2 * extract<7:0>(v8227))
  t583 = (0x3 * extract<7:0>(v8227))
  t584 = (0x4 * extract<7:0>(v8227))
  t585 = (0x5 * extract<7:0>(v8227))
  t586 = (0x6 * extract<7:0>(v8227))
  t587 = (0x7 * extract<7:0>(v8227))
  t588 = (0x8 * extract<7:0>(v8227))
  t589 = (0x9 * extract<7:0>(v8227))
  t590 = (0xa * extract<7:0>(v8227))
  t591 = (0xb * extract<7:0>(v8227))
  t592 = (0xc * extract<7:0>(v8227))
  t593 = (0xd * extract<7:0>(v8227))
  t594 = (0xe * extract<7:0>(v8227))
  t595 = (0xf * extract<7:0>(v8227))
  t596 = (0x10 * extract<7:0>(v8227))
  t597 = (0x11 * extract<7:0>(v8227))
  t598 = (0x12 * extract<7:0>(v8227))
  t599 = (0x13 * extract<7:0>(v8227))
  t600 = (0x14 * extract<7:0>(v8227))
  t601 = (0x15 * extract<7:0>(v8227))
  t602 = (0x16 * extract<7:0>(v8227))
  t603 = (0x17 * extract<7:0>(v8227))
  t604 = (0x18 * extract<7:0>(v8227))
  t605 = (0x19 * extract<7:0>(v8227))
  t606 = (0x1a * extract<7:0>(v8227))
  t607 = (0x1b * extract<7:0>(v8227))
  t608 = (0x1c * extract<7:0>(v8227))
  t609 = (0x1d * extract<7:0>(v8227))
  t610 = (0x1e * extract<7:0>(v8227))
  t611 = (0x1f * extract<7:0>(v8227))
  t612 = (0x20 * extract<7:0>(v8227))
  t613 = (0x21 * extract<7:0>(v8227))
  t614 = (0x22 * extract<7:0>(v8227))
  t615 = (0x23 * extract<7:0>(v8227))
  t616 = (0x24 * extract<7:0>(v8227))
  t617 = (0x25 * extract<7:0>(v8227))
  t618 = (0x26 * extract<7:0>(v8227))
  t619 = (0x27 * extract<7:0>(v8227))
  t620 = (0x28 * extract<7:0>(v8227))
  t621 = (0x29 * extract<7:0>(v8227))
  t622 = (0x2a * extract<7:0>(v8227))
  t623 = (0x2b * extract<7:0>(v8227))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14238f453: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a6aae5: mov rbp, rsp
    rbp = v2770;

    // 0x141a6aaef: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141a6aaf7: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x141a6ab2f: mov rsi, rdx
    rsi = v2836;

    // 0x141a6ab59: mov rdx, rcx
    rdx = v2794;

    // 0x141a6ab6b: or rax, rsi
    rax = v2838;

    // 0x141a6ab6e: mov r9, rax
    r9 = v2908;

    // 0x141a6ab9e: add r8, rcx
    r8 = v2982;

    // 0x141a6abb1: mov rcx, rdx
    rcx = v2891;

    // 0x141a6abb7: mov r13, qword ptr [r12 + 0x50]
    r13 = v2054;

    // 0x141a6abbc: mov r14, r12
    r14 = v2673;

    // 0x141a6abd8: mov r9, r13
    r9 = v3028;

    // 0x141a6abdb: xor r9, rsi
    r9 = t1;

    // 0x141a6abde: imul r9, rsi
    r9 = t2;

    // 0x141a6abe2: mov rdx, r9
    rdx = v3067;

    // 0x141a6abe5: shr rdx, 0x3c
    rdx = t3;

    // 0x141a6abeb: mov r15, rcx
    r15 = v3018;

    // 0x141a6abf2: mov r8, r9
    r8 = v3067;

    // 0x141a6abf7: shr r8, cl
    r8 = t4;

    // 0x141a6abfa: mov ecx, edx
    rcx = t5;

    // 0x141a6abfc: shr r8, cl
    r8 = t6;

    // 0x141a6abff: xor r8, r9
    r8 = t7;

    // 0x141a6ac0c: mov r11, r13
    r11 = v3028;

    // 0x141a6ac0f: xor r11, r9
    r11 = t8;

    // 0x141a6ac12: imul r11, r9
    r11 = t9;

    // 0x141a6ac16: mov rdx, r11
    rdx = v3138;

    // 0x141a6ac19: shr rdx, 0x3c
    rdx = t10;

    // 0x141a6ac1d: mov r10, r11
    r10 = v3138;

    // 0x141a6ac22: shr r10, cl
    r10 = t11;

    // 0x141a6ac25: mov ecx, edx
    rcx = t12;

    // 0x141a6ac27: shr r10, cl
    r10 = t13;

    // 0x141a6ac2a: imul r8, rsi
    r8 = t14;

    // 0x141a6ac2e: xor r10, r11
    r10 = t15;

    // 0x141a6ac31: imul r10, r9
    r10 = t16;

    // 0x141a6ac35: xor r10, r8
    r10 = t17;

    // 0x141a6ac42: mov rbx, r13
    rbx = v3028;

    // 0x141a6ac45: xor rbx, r11
    rbx = t18;

    // 0x141a6ac48: imul rbx, r11
    rbx = t19;

    // 0x141a6ac4c: mov rdx, rbx
    rdx = v3205;

    // 0x141a6ac4f: shr rdx, 0x3c
    rdx = t20;

    // 0x141a6ac53: mov r9, rbx
    r9 = v3205;

    // 0x141a6ac58: shr r9, cl
    r9 = t21;

    // 0x141a6ac5b: mov ecx, edx
    rcx = t22;

    // 0x141a6ac5d: shr r9, cl
    r9 = t23;

    // 0x141a6ac6a: add rcx, r10
    rcx = t24;

    // 0x141a6ac71: xor r9, rbx
    r9 = t25;

    // 0x141a6ac74: imul r9, r11
    r9 = t26;

    // 0x141a6ac78: xor r9, r8
    r9 = t27;

    // 0x141a6ac85: mov r11, r13
    r11 = v3028;

    // 0x141a6ac88: xor r11, r10
    r11 = t28;

    // 0x141a6ac8b: imul r11, r10
    r11 = t29;

    // 0x141a6ac8f: mov rdx, r11
    rdx = v3289;

    // 0x141a6ac92: shr rdx, 0x3c
    rdx = t30;

    // 0x141a6ac96: mov rbx, r11
    rbx = v3289;

    // 0x141a6ac9b: shr rbx, cl
    rbx = t31;

    // 0x141a6ac9e: mov ecx, edx
    rcx = t32;

    // 0x141a6aca0: shr rbx, cl
    rbx = t33;

    // 0x141a6acad: xor rcx, r9
    rcx = t34;

    // 0x141a6acb0: xor rbx, r11
    rbx = t35;

    // 0x141a6acb3: imul rbx, r10
    rbx = t36;

    // 0x141a6acb7: xor rbx, r8
    rbx = t37;

    // 0x141a6acc4: xor rdx, rbx
    rdx = t38;

    // 0x141a6acc9: or rdx, rcx
    rdx = t39;

    // 0x141a6accc: sete bl
    rbx = t40;

    // 0x141a6acd9: mov r10, r13
    r10 = v3028;

    // 0x141a6acdc: xor r10, r9
    r10 = t41;

    // 0x141a6acdf: imul r10, r9
    r10 = t42;

    // 0x141a6ace3: mov rdx, r10
    rdx = v3386;

    // 0x141a6ace6: shr rdx, 0x3c
    rdx = t43;

    // 0x141a6acea: mov r11, r10
    r11 = v3386;

    // 0x141a6acef: shr r11, cl
    r11 = t44;

    // 0x141a6acf2: mov ecx, edx
    rcx = t45;

    // 0x141a6acf4: shr r11, cl
    r11 = t46;

    // 0x141a6acf7: xor r11, r10
    r11 = t47;

    // 0x141a6acfa: imul r11, r9
    r11 = t48;

    // 0x141a6acfe: xor r11, r8
    r11 = t49;

    // 0x141a6ad11: sete r12b
    r12 = t50;

    // 0x141a6ad15: mov rdi, qword ptr [r14 + 0x158]
    rdi = v2059;

    // 0x141a6ad26: mov r14, rdi
    r14 = v3457;

    // 0x141a6ad29: xor r14, r9
    r14 = t51;

    // 0x141a6ad2c: imul r14, r9
    r14 = t52;

    // 0x141a6ad30: mov rdx, r14
    rdx = v3470;

    // 0x141a6ad33: shr rdx, 0x3c
    rdx = t53;

    // 0x141a6ad37: mov r11, r15
    r11 = v3082;

    // 0x141a6ad49: mov r10, r14
    r10 = v3470;

    // 0x141a6ad4e: shr r10, cl
    r10 = t54;

    // 0x141a6ad51: mov ecx, edx
    rcx = t55;

    // 0x141a6ad53: shr r10, cl
    r10 = t56;

    // 0x141a6ad56: and r12d, ebx
    r12 = t57;

    // 0x141a6ad6a: mov r15, rdi
    r15 = v3457;

    // 0x141a6ad6d: xor r15, rbx
    r15 = t58;

    // 0x141a6ad70: imul r15, rbx
    r15 = t59;

    // 0x141a6ad74: mov rdx, r15
    rdx = v3564;

    // 0x141a6ad77: shr rdx, 0x3c
    rdx = t60;

    // 0x141a6ad7b: mov r8, r15
    r8 = v3564;

    // 0x141a6ad80: shr r8, cl
    r8 = t61;

    // 0x141a6ad83: mov ecx, edx
    rcx = t62;

    // 0x141a6ad85: shr r8, cl
    r8 = t63;

    // 0x141a6ad88: xor r10, r14
    r10 = t64;

    // 0x141a6ad8b: imul r10, r9
    r10 = t65;

    // 0x141a6ad8f: xor r8, r15
    r8 = t66;

    // 0x141a6ad92: imul r8, rbx
    r8 = t67;

    // 0x141a6ada0: mov r14, rdi
    r14 = v3457;

    // 0x141a6ada3: xor r14, r9
    r14 = t68;

    // 0x141a6ada6: imul r14, r9
    r14 = t69;

    // 0x141a6adaa: mov rdx, r14
    rdx = v3631;

    // 0x141a6adad: shr rdx, 0x3c
    rdx = t70;

    // 0x141a6adb1: mov rbx, r14
    rbx = v3631;

    // 0x141a6adb6: shr rbx, cl
    rbx = t71;

    // 0x141a6adb9: mov ecx, edx
    rcx = t72;

    // 0x141a6adbb: shr rbx, cl
    rbx = t73;

    // 0x141a6adbe: xor rbx, r14
    rbx = t74;

    // 0x141a6adc1: imul rbx, r9
    rbx = t75;

    // 0x141a6adcf: mov r14, rdi
    r14 = v3457;

    // 0x141a6add6: xor r14, r9
    r14 = t76;

    // 0x141a6add9: imul r14, r9
    r14 = t77;

    // 0x141a6addd: mov rdx, r14
    rdx = v3698;

    // 0x141a6ade0: shr rdx, 0x3c
    rdx = t78;

    // 0x141a6ade4: mov r15, r14
    r15 = v3698;

    // 0x141a6ade9: shr r15, cl
    r15 = t79;

    // 0x141a6adec: mov ecx, edx
    rcx = t80;

    // 0x141a6adee: shr r15, cl
    r15 = t81;

    // 0x141a6adf1: xor r15, r14
    r15 = t82;

    // 0x141a6adf4: imul r15, r9
    r15 = t83;

    // 0x141a6adf8: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3241;

    // 0x141a6adfc: imul rdx, r12
    rdx = t84;

    // 0x141a6ae03: mov rax, qword ptr [rbp - 8]
    rax = v2868;

    // 0x141a6ae1a: sub r9, rdx
    r9 = t85;

    // 0x141a6ae1d: mov r11, rdx
    r11 = v3745;

    // 0x141a6ae20: imul r9, rcx
    r9 = v3773;

    // 0x141a6ae24: xor r10, r8
    r10 = t86;

    // 0x141a6ae27: xor rbx, r8
    rbx = t87;

    // 0x141a6ae2a: xor r15, r8
    r15 = t88;

    // 0x141a6ae3f: setne r14b
    r14 = t89;

    // 0x141a6ae4a: sete dl
    rdx = t90;

    // 0x141a6ae4d: mov r12, rdx
    r12 = v3845;

    // 0x141a6ae5c: xor rcx, rbx
    rcx = t91;

    // 0x141a6ae5f: setne dl
    rdx = t92;

    // 0x141a6ae72: xor rdx, r10
    rdx = t93;

    // 0x141a6ae75: setne bl
    rbx = t94;

    // 0x141a6ae7c: or rdx, rcx
    rdx = t95;

    // 0x141a6ae7f: sete cl
    rcx = t96;

    // 0x141a6ae84: and bl, cl
    rbx = t97;

    // 0x141a6ae90: xor rdi, r10
    rdi = t98;

    // 0x141a6ae93: imul rdi, r10
    rdi = t99;

    // 0x141a6ae97: mov rdx, rdi
    rdx = v3934;

    // 0x141a6ae9a: shr rdx, 0x3c
    rdx = t100;

    // 0x141a6ae9e: mov r15, rdi
    r15 = v3934;

    // 0x141a6aea3: shr r15, cl
    r15 = t101;

    // 0x141a6aea6: mov ecx, edx
    rcx = t102;

    // 0x141a6aea8: shr r15, cl
    r15 = t103;

    // 0x141a6aeab: movzx eax, bl
    rax = t104;

    // 0x141a6aeae: mov rbx, r12
    rbx = v3847;

    // 0x141a6aeb1: and ebx, eax
    rbx = t105;

    // 0x141a6aeba: xor r15, rdi
    r15 = t106;

    // 0x141a6aebd: imul r15, r10
    r15 = t107;

    // 0x141a6aec1: xor r15, r8
    r15 = t108;

    // 0x141a6aecb: add r9, r11
    r9 = t109;

    // 0x141a6aece: mov rax, r15
    rax = v4004;

    // 0x141a6aed1: sub rax, r9
    rax = t110;

    // 0x141a6aede: add r14, rax
    r14 = t111;

    // 0x141a6aeeb: mov r10, r13
    r10 = v3028;

    // 0x141a6aeee: xor r10, rsi
    r10 = t112;

    // 0x141a6aef1: imul r10, rsi
    r10 = t113;

    // 0x141a6aef5: mov rdx, r10
    rdx = v4061;

    // 0x141a6aef8: shr rdx, 0x3c
    rdx = t114;

    // 0x141a6aefc: mov r11, qword ptr [rbp - 0x40]
    r11 = v3082;

    // 0x141a6af07: mov r8, r10
    r8 = v4061;

    // 0x141a6af0c: shr r8, cl
    r8 = t115;

    // 0x141a6af0f: mov ecx, edx
    rcx = t116;

    // 0x141a6af11: shr r8, cl
    r8 = t117;

    // 0x141a6af14: imul r14, rbx
    r14 = t118;

    // 0x141a6af18: add r14, r9
    r14 = t119;

    // 0x141a6af1b: xor r8, r10
    r8 = t120;

    // 0x141a6af1e: imul r8, rsi
    r8 = t121;

    // 0x141a6af2c: mov r9, r13
    r9 = v3028;

    // 0x141a6af2f: xor r9, rsi
    r9 = t122;

    // 0x141a6af32: imul r9, rsi
    r9 = t123;

    // 0x141a6af36: mov rdx, r9
    rdx = v4148;

    // 0x141a6af39: shr rdx, 0x3c
    rdx = t124;

    // 0x141a6af3d: mov r10, r9
    r10 = v4148;

    // 0x141a6af42: shr r10, cl
    r10 = t125;

    // 0x141a6af45: mov ecx, edx
    rcx = t126;

    // 0x141a6af47: shr r10, cl
    r10 = t127;

    // 0x141a6af4a: xor r10, r9
    r10 = t128;

    // 0x141a6af4d: imul r10, rsi
    r10 = t129;

    // 0x141a6af51: xor r10, r8
    r10 = t130;

    // 0x141a6af5e: xor rsi, r10
    rsi = t131;

    // 0x141a6af6b: mov r10, r13
    r10 = v3028;

    // 0x141a6af6e: xor r10, r9
    r10 = t132;

    // 0x141a6af71: imul r10, r9
    r10 = t133;

    // 0x141a6af75: mov rdx, r10
    rdx = v4220;

    // 0x141a6af78: shr rdx, 0x3c
    rdx = t134;

    // 0x141a6af7c: mov rbx, r10
    rbx = v4220;

    // 0x141a6af81: shr rbx, cl
    rbx = t135;

    // 0x141a6af84: mov ecx, edx
    rcx = t136;

    // 0x141a6af86: shr rbx, cl
    rbx = t137;

    // 0x141a6af89: xor rbx, r10
    rbx = t138;

    // 0x141a6af8c: imul rbx, r9
    rbx = t139;

    // 0x141a6af90: xor rbx, r8
    rbx = t140;

    // 0x141a6af9d: xor rcx, rbx
    rcx = t141;

    // 0x141a6afa0: mov r10, qword ptr [rbp - 0x30]
    r10 = v2836;

    // 0x141a6afb4: sub r9, r14
    r9 = t142;

    // 0x141a6afb7: mov r12, r14
    r12 = v4118;

    // 0x141a6afc5: mov rdi, r9
    rdi = v4317;

    // 0x141a6afc8: or rcx, rsi
    rcx = t143;

    // 0x141a6afcb: sete bl
    rbx = t144;

    // 0x141a6afd8: mov r9, r13
    r9 = v3028;

    // 0x141a6afdb: xor r9, rsi
    r9 = t145;

    // 0x141a6afde: imul r9, rsi
    r9 = t146;

    // 0x141a6afe2: mov rdx, r9
    rdx = v4343;

    // 0x141a6afe5: shr rdx, 0x3c
    rdx = t147;

    // 0x141a6afe9: mov r14, r9
    r14 = v4343;

    // 0x141a6afee: shr r14, cl
    r14 = t148;

    // 0x141a6aff1: mov ecx, edx
    rcx = t149;

    // 0x141a6aff3: shr r14, cl
    r14 = t150;

    // 0x141a6aff6: xor r14, r9
    r14 = t151;

    // 0x141a6aff9: imul r14, rsi
    r14 = t152;

    // 0x141a6affd: and bl, r10b
    rbx = t153;

    // 0x141a6b000: xor r14, r8
    r14 = t154;

    // 0x141a6b015: sete dl
    rdx = t155;

    // 0x141a6b01d: mov rbx, rdx
    rbx = v4418;

    // 0x141a6b031: xor r13, rsi
    r13 = t156;

    // 0x141a6b034: imul r13, rsi
    r13 = t157;

    // 0x141a6b038: mov rdx, r13
    rdx = v4447;

    // 0x141a6b03b: shr rdx, 0x3c
    rdx = t158;

    // 0x141a6b03f: mov r9, r13
    r9 = v4447;

    // 0x141a6b044: shr r9, cl
    r9 = t159;

    // 0x141a6b047: mov ecx, edx
    rcx = t160;

    // 0x141a6b049: shr r9, cl
    r9 = t161;

    // 0x141a6b04c: xor r9, r13
    r9 = t162;

    // 0x141a6b04f: imul r9, rsi
    r9 = t163;

    // 0x141a6b053: xor r9, r8
    r9 = t164;

    // 0x141a6b056: sub r9, r12
    r9 = t165;

    // 0x141a6b060: sub r9, rdi
    r9 = v4499;

    // 0x141a6b063: mov r10, rdi
    r10 = v4321;

    // 0x141a6b074: add r15, r9
    r15 = t166;

    // 0x141a6b081: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3457;

    // 0x141a6b085: mov r8, rdi
    r8 = v4551;

    // 0x141a6b088: xor r8, rsi
    r8 = t167;

    // 0x141a6b08b: imul r8, rsi
    r8 = t168;

    // 0x141a6b08f: mov rdx, r8
    rdx = v4562;

    // 0x141a6b092: shr rdx, 0x3c
    rdx = t169;

    // 0x141a6b0a1: mov rax, r8
    rax = v4562;

    // 0x141a6b0a7: shr rax, cl
    rax = t170;

    // 0x141a6b0aa: mov ecx, edx
    rcx = t171;

    // 0x141a6b0ac: shr rax, cl
    rax = t172;

    // 0x141a6b0af: xor rax, r8
    rax = t173;

    // 0x141a6b0bc: mov r14, rdi
    r14 = v4551;

    // 0x141a6b0bf: xor r14, r9
    r14 = t174;

    // 0x141a6b0c2: imul r14, r9
    r14 = t175;

    // 0x141a6b0c6: mov rdx, r14
    rdx = v4631;

    // 0x141a6b0c9: shr rdx, 0x3c
    rdx = t176;

    // 0x141a6b0cd: mov r8, r14
    r8 = v4631;

    // 0x141a6b0d3: shr r8, cl
    r8 = t177;

    // 0x141a6b0d6: mov ecx, edx
    rcx = t178;

    // 0x141a6b0d8: shr r8, cl
    r8 = t179;

    // 0x141a6b0db: imul rax, rsi
    rax = t180;

    // 0x141a6b0df: xor r8, r14
    r8 = t181;

    // 0x141a6b0e2: imul r8, r9
    r8 = t182;

    // 0x141a6b0e6: xor rax, r8
    rax = t183;

    // 0x141a6b0f3: mov r9, rdi
    r9 = v4551;

    // 0x141a6b0f6: xor r9, rsi
    r9 = t184;

    // 0x141a6b0f9: imul r9, rsi
    r9 = t185;

    // 0x141a6b0fd: mov rdx, r9
    rdx = v4698;

    // 0x141a6b100: shr rdx, 0x3c
    rdx = t186;

    // 0x141a6b104: mov r14, r9
    r14 = v4698;

    // 0x141a6b10a: shr r14, cl
    r14 = t187;

    // 0x141a6b10d: mov ecx, edx
    rcx = t188;

    // 0x141a6b10f: shr r14, cl
    r14 = t189;

    // 0x141a6b11c: xor rcx, rax
    rcx = t190;

    // 0x141a6b11f: xor r14, r9
    r14 = t191;

    // 0x141a6b122: imul r14, rsi
    r14 = t192;

    // 0x141a6b126: xor r14, r8
    r14 = t193;

    // 0x141a6b133: xor rax, r14
    rax = t194;

    // 0x141a6b141: mov r9, qword ptr [rbp - 0x10]
    r9 = v3043;

    // 0x141a6b14c: add rbx, r12
    rbx = v4302;

    // 0x141a6b159: sub rsi, rbx
    rsi = t195;

    // 0x141a6b171: or rax, rcx
    rax = t196;

    // 0x141a6b174: sete r14b
    r14 = t197;

    // 0x141a6b182: mov r15, rdi
    r15 = v4551;

    // 0x141a6b185: xor r15, rsi
    r15 = t198;

    // 0x141a6b188: imul r15, rsi
    r15 = t199;

    // 0x141a6b18c: mov rdx, r15
    rdx = v4862;

    // 0x141a6b18f: shr rdx, 0x3c
    rdx = t200;

    // 0x141a6b193: mov r12, r15
    r12 = v4862;

    // 0x141a6b199: shr r12, cl
    r12 = t201;

    // 0x141a6b19c: mov ecx, edx
    rcx = t202;

    // 0x141a6b19e: shr r12, cl
    r12 = t203;

    // 0x141a6b1a1: xor r12, r15
    r12 = t204;

    // 0x141a6b1a4: imul r12, rsi
    r12 = t205;

    // 0x141a6b1a8: and r14b, r9b
    r14 = t206;

    // 0x141a6b1ab: xor r12, r8
    r12 = t207;

    // 0x141a6b1be: mov rax, qword ptr [rbp - 0x98]
    rax = v2673;

    // 0x141a6b1c5: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x141a6b1cf: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x141a6b1da: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x141a6b1e5: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x141a6b1f3: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x141a6b201: mov rcx, qword ptr [rax + 0xf0]
    rcx = v2406;

    // 0x141a6b20c: mov rsi, qword ptr [rax + 0x150]
    rsi = v2403;

    // 0x141a6b213: mov rdx, qword ptr [rax + 0x170]
    rdx = v2049;

    // 0x141a6b221: mov rax, qword ptr [rax + 0xc0]
    rax = v2390;

    // 0x141a6b239: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2990;

    // 0x141a6b240: sete r10b
    r10 = t208;

    // 0x141a6b251: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2941;

    // 0x141a6b26a: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2792;

    // 0x141a6b271: add rax, r15
    rax = v5094;

    // 0x141a6b281: mov r9, rcx
    r9 = v5092;

    // 0x141a6b2ab: imul r15, qword ptr [rbp - 8]
    r15 = v5150;

    // 0x141a6b2d0: mov r12, qword ptr [rbp - 0x30]
    r12 = v2836;

    // 0x141a6b2d8: add rdx, r15
    rdx = v5158;

    // 0x141a6b2e8: sub rcx, rsi
    rcx = t209;

    // 0x141a6b2eb: add rcx, r15
    rcx = t210;

    // 0x141a6b2f8: add r15, rcx
    r15 = t211;

    // 0x141a6b2ff: add r15, rsi
    r15 = v5018;

    // 0x141a6b31d: mov rsi, r10
    rsi = v5057;

    // 0x141a6b330: xor rdi, r14
    rdi = t212;

    // 0x141a6b333: imul rdi, r14
    rdi = t213;

    // 0x141a6b337: mov rdx, rdi
    rdx = v5322;

    // 0x141a6b33a: shr rdx, 0x3c
    rdx = t214;

    // 0x141a6b33e: mov r10, rdi
    r10 = v5322;

    // 0x141a6b344: shr r10, cl
    r10 = t215;

    // 0x141a6b347: mov ecx, edx
    rcx = t216;

    // 0x141a6b349: shr r10, cl
    r10 = t217;

    // 0x141a6b34c: xor r10, rdi
    r10 = t218;

    // 0x141a6b34f: imul r10, r14
    r10 = t219;

    // 0x141a6b353: xor r10, r8
    r10 = t220;

    // 0x141a6b35a: mov rcx, r10
    rcx = v5367;

    // 0x141a6b35d: sub rcx, qword ptr [rbp - 0xe8]
    rcx = t221;

    // 0x141a6b364: sub rcx, qword ptr [rbp - 0x50]
    rcx = v5387;

    // 0x141a6b368: sub rcx, qword ptr [rbp - 0x58]
    rcx = v5395;

    // 0x141a6b36c: mov rax, qword ptr [rbp - 0xe0]
    rax = v4827;

    // 0x141a6b373: sub rcx, rax
    rcx = v5403;

    // 0x141a6b380: add rdx, rcx
    rdx = t222;

    // 0x141a6b383: add rbx, qword ptr [rbp - 0xb0]
    rbx = t223;

    // 0x141a6b38a: add rbx, rax
    rbx = v5431;

    // 0x141a6b397: add rax, rbx
    rax = t224;

    // 0x141a6b39e: add rax, rdx
    rax = v5449;

    // 0x141a6b3a1: mov r10, rax
    r10 = v5461;

    // 0x141a6b3b5: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2941;

    // 0x141a6b3e6: imul rsi, qword ptr [rbp - 8]
    rsi = v5530;

    // 0x141a6b40f: add r8, rsi
    r8 = v5538;

    // 0x141a6b423: mov rax, qword ptr [rbp - 0x10]
    rax = v3043;

    // 0x141a6b435: imul rax, rcx
    rax = v5503;

    // 0x141a6b449: mov r15, qword ptr [rbp - 0x20]
    r15 = v5005;

    // 0x141a6b44d: mov r8, r15
    r8 = v5677;

    // 0x141a6b478: mov r12, r10
    r12 = v5743;

    // 0x141a6b48a: add r12, rax
    r12 = v5756;

    // 0x141a6b494: mov rdx, rdi
    rdx = v5779;

    // 0x141a6b49b: add rdx, r12
    rdx = v5771;

    // 0x141a6b4d6: mov r11, rsi
    r11 = v5809;

    // 0x141a6b517: mov r8, qword ptr [rbp - 0x20]
    r8 = v5005;

    // 0x141a6b547: mov rdi, rsi
    rdi = v5809;

    // 0x141a6b5ce: mov rax, qword ptr [rbp - 0x40]
    rax = v3082;

    // 0x141a6b61b: btr r11, 0x3f
    r11 = v6299;

    // 0x141a6b623: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5005;

    // 0x141a6b627: mov rcx, rdi
    rcx = v6458;

    // 0x141a6b638: mov rax, rcx
    rax = v6462;

    // 0x141a6b63e: mov rsi, rax
    rsi = v6473;

    // 0x141a6b663: add rax, rsi
    rax = v6478;

    // 0x141a6b672: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5656;

    // 0x141a6b6a8: mov r8, rax
    r8 = v6508;

    // 0x141a6b6af: mov rsi, rax
    rsi = v6508;

    // 0x141a6b6f1: mov r14, rax
    r14 = v6508;

    // 0x141a6b774: add rax, r11
    rax = v6451;

    // 0x141a6b777: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5591;

    // 0x141a6b77b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5620;

    // 0x141a6b783: mov rax, qword ptr [rbp - 0x98]
    rax = v2673;

    // 0x141a6b78a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5461;

    // 0x141a6b79b: imul rsi, qword ptr [rbp - 0xd8]
    rsi = t225;

    // 0x141a6b7ad: add r13, rsi
    r13 = t226;

    // 0x141a6b7b0: mov r11, qword ptr [rbp - 0x110]
    r11 = v3753;

    // 0x141a6b7b7: imul r13, r11
    r13 = v6993;

    // 0x141a6b7bb: sub rsi, r13
    rsi = t227;

    // 0x141a6b7c8: add rax, rsi
    rax = t228;

    // 0x141a6b7cb: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3975;

    // 0x141a6b7d2: imul rax, rdi
    rax = t229;

    // 0x141a6b7da: sub rsi, rax
    rsi = t230;

    // 0x141a6b7e7: add rcx, rsi
    rcx = t231;

    // 0x141a6b7ea: mov rax, qword ptr [rbp - 0x70]
    rax = v4304;

    // 0x141a6b7f6: sub rsi, rcx
    rsi = v7042;

    // 0x141a6b803: add rcx, rsi
    rcx = t232;

    // 0x141a6b806: mov r15, qword ptr [rbp - 0x100]
    r15 = v4418;

    // 0x141a6b815: or r15, rax
    r15 = v7060;

    // 0x141a6b826: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3082;

    // 0x141a6b82d: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4966;

    // 0x141a6b834: sub rdx, rax
    rdx = t233;

    // 0x141a6b841: add r8, rdx
    r8 = t234;

    // 0x141a6b865: mov rax, qword ptr [rbp - 0x90]
    rax = v2895;

    // 0x141a6b86e: or rax, qword ptr [rbp - 0xb8]
    rax = v4814;

    // 0x141a6b875: or rax, qword ptr [rbp - 0x80]
    rax = v3865;

    // 0x141a6b879: or rax, qword ptr [rbp - 0x88]
    rax = t235;

    // 0x141a6b880: or rax, qword ptr [rbp - 0x78]
    rax = t236;

    // 0x141a6b884: or rax, qword ptr [rbp - 0x38]
    rax = v7221;

    // 0x141a6b888: or rax, r15
    rax = v7228;

    // 0x141a6b88b: mov r9, rax
    r9 = v7235;

    // 0x141a6b898: imul rax, r9
    rax = t237;

    // 0x141a6b8a6: add rdx, rax
    rdx = t238;

    // 0x141a6b8ac: mov rax, qword ptr [rbp - 0xf8]
    rax = v4979;

    // 0x141a6b8b3: imul rdx, rax
    rdx = t239;

    // 0x141a6b8bb: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4953;

    // 0x141a6b8c2: sub rax, r14
    rax = t240;

    // 0x141a6b8cd: or r15, rdi
    r15 = v7025;

    // 0x141a6b8d0: mov r9, r15
    r9 = v7303;

    // 0x141a6b8d3: imul r9, r8
    r9 = t241;

    // 0x141a6b8d7: sub r10, r9
    r10 = t242;

    // 0x141a6b8da: sub r8, r9
    r8 = t243;

    // 0x141a6b8dd: add r9, rbx
    r9 = v7312;

    // 0x141a6b8e0: sub rbx, qword ptr [rbp - 0xc0]
    rbx = t244;

    // 0x141a6b8e7: imul rbx, r11
    rbx = v7340;

    // 0x141a6b8eb: imul r11, rax
    r11 = v7286;

    // 0x141a6b8f9: imul rdx, r14
    rdx = t245;

    // 0x141a6b8fd: sub rdx, r11
    rdx = t246;

    // 0x141a6b900: imul rdx, rdi
    rdx = t247;

    // 0x141a6b904: add rdx, r11
    rdx = t248;

    // 0x141a6b911: add r11, qword ptr [rbp - 0x118]
    r11 = t249;

    // 0x141a6b918: imul r11, rdi
    r11 = t250;

    // 0x141a6b926: sub rcx, r11
    rcx = t251;

    // 0x141a6b929: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4814;

    // 0x141a6b93b: mov r12, qword ptr [rbp - 0x60]
    r12 = v5367;

    // 0x141a6b93f: sub r12, r11
    r12 = t252;

    // 0x141a6b942: sub r12, rcx
    r12 = v7425;

    // 0x141a6b94f: add rdi, r12
    rdi = t253;

    // 0x141a6b952: sub rsi, qword ptr [rbp - 0x10]
    rsi = v7077;

    // 0x141a6b960: add rcx, rsi
    rcx = t254;

    // 0x141a6b96b: mov r12, r14
    r12 = v7406;

    // 0x141a6b96e: sub rsi, rcx
    rsi = v7451;

    // 0x141a6b97b: add rcx, rsi
    rcx = t255;

    // 0x141a6b97e: mov r14, qword ptr [rbp - 0x38]
    r14 = v5295;

    // 0x141a6b995: or r14, r12
    r14 = v7484;

    // 0x141a6b998: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4953;

    // 0x141a6b99f: add rsi, rdx
    rsi = t256;

    // 0x141a6b9a2: sub rax, rdx
    rax = t257;

    // 0x141a6b9a5: mov r12, qword ptr [rbp - 0x70]
    r12 = v7112;

    // 0x141a6b9ad: add rsi, rax
    rsi = v7545;

    // 0x141a6b9b0: add rax, rdx
    rax = v7374;

    // 0x141a6b9b3: neg rax
    rax = t258;

    // 0x141a6b9ba: add rax, rsi
    rax = v7567;

    // 0x141a6b9bd: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2673;

    // 0x141a6b9d2: add rax, r10
    rax = t259;

    // 0x141a6b9d9: sub r8, rax
    r8 = v7324;

    // 0x141a6b9dc: add r9, rax
    r9 = v7332;

    // 0x141a6b9e3: add r9, r8
    r9 = v7638;

    // 0x141a6b9e6: mov rax, rcx
    rax = v7603;

    // 0x141a6b9ed: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7269;

    // 0x141a6b9f8: mov r9, rax
    r9 = v7658;

    // 0x141a6ba05: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4992;

    // 0x141a6ba0c: imul rax, rdi
    rax = t260;

    // 0x141a6ba10: sub rax, rbx
    rax = t261;

    // 0x141a6ba13: imul rax, qword ptr [rbp - 0xd0]
    rax = t262;

    // 0x141a6ba1b: add rax, rbx
    rax = t263;

    // 0x141a6ba1e: lea rcx, [rax + rdi]
    rcx = t264;

    // 0x141a6ba22: neg rax
    rax = t265;

    // 0x141a6ba25: mov rsi, rax
    rsi = v7716;

    // 0x141a6ba28: sub rsi, rdi
    rsi = t266;

    // 0x141a6ba35: mov r10, qword ptr [rbp - 0x40]
    r10 = v3082;

    // 0x141a6ba49: add r8, rsi
    r8 = t267;

    // 0x141a6ba50: add rcx, r8
    rcx = v7714;

    // 0x141a6ba53: sub rax, r8
    rax = v7716;

    // 0x141a6ba5a: add rax, rcx
    rax = v7767;

    // 0x141a6ba64: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5005;

    // 0x141a6ba68: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6451;

    // 0x141a6ba6f: mov rax, rcx
    rax = v7810;

    // 0x141a6ba72: imul rax, r15
    rax = t268;

    // 0x141a6ba76: add rsi, rax
    rsi = t269;

    // 0x141a6ba79: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6924;

    // 0x141a6ba7d: sub rdi, rax
    rdi = t270;

    // 0x141a6ba80: sub rcx, rax
    rcx = t271;

    // 0x141a6ba87: add rsi, rdi
    rsi = v7824;

    // 0x141a6ba8a: sub rcx, rdi
    rcx = v7842;

    // 0x141a6ba91: add rcx, rsi
    rcx = v7854;

    // 0x141a6baa8: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5020;

    // 0x141a6baaf: mov r8, qword ptr [rbp - 0x48]
    r8 = v2792;

    // 0x141a6bab3: sub rcx, r8
    rcx = t272;

    // 0x141a6bab6: sub rcx, rax
    rcx = t273;

    // 0x141a6bab9: mov rsi, rcx
    rsi = v7914;

    // 0x141a6bac6: add rcx, rsi
    rcx = t274;

    // 0x141a6bad6: imul r15, rcx
    r15 = t275;

    // 0x141a6badd: sub rsi, r15
    rsi = t276;

    // 0x141a6baea: add rdi, rsi
    rdi = t277;

    // 0x141a6baf1: sub rcx, r15
    rcx = t278;

    // 0x141a6baf4: sub rcx, rdi
    rcx = v7977;

    // 0x141a6bafe: add rax, r15
    rax = t279;

    // 0x141a6bb01: add rax, rdi
    rax = v8005;

    // 0x141a6bb0e: add rdx, rax
    rdx = t280;

    // 0x141a6bb11: add rdx, rcx
    rdx = v8023;

    // 0x141a6bb1b: add r11, qword ptr [rbp - 0xb0]
    r11 = t281;

    // 0x141a6bb22: add r11, qword ptr [rbp - 0x88]
    r11 = v8050;

    // 0x141a6bb33: add rax, r11
    rax = t282;

    // 0x141a6bb36: add rax, qword ptr [rbp - 0x80]
    rax = v8068;

    // 0x141a6bb4b: imul rax, qword ptr [rbp - 0xd8]
    rax = t283;

    // 0x141a6bb53: add r13, rax
    r13 = t284;

    // 0x141a6bb56: add r13, qword ptr [rbp - 0x30]
    r13 = t285;

    // 0x141a6bb5a: add r13, qword ptr [rbp - 0x28]
    r13 = v8109;

    // 0x141a6bb5e: add r13, qword ptr [rbp - 0x10]
    r13 = v8117;

    // 0x141a6bb62: add r13, qword ptr [rbp - 8]
    r13 = v8125;

    // 0x141a6bb66: add r13, qword ptr [rbp - 0x90]
    r13 = v8133;

    // 0x141a6bb77: add rax, r13
    rax = t286;

    // 0x141a6bb7a: add rax, qword ptr [rbp - 0xc8]
    rax = t287;

    // 0x141a6bb81: mov r12, r9
    r12 = v7684;

    // 0x141a6bb8b: pop rbp
    rbp = v2057;

    // 0x1404528a5: mov rsp, r12
    rsp = v8167;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7595;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7650;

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
    rsi = v7671;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7787;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7874;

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
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8031;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404528b5: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t288;
    *(uint8_t*)0x7fff001fee4e = t289;
    *(uint8_t*)0x7fff001fee4d = t290;
    *(uint8_t*)0x7fff001fee4c = t291;
    *(uint8_t*)0x7fff001fee4b = t292;
    *(uint8_t*)0x7fff001fee4a = t293;
    *(uint8_t*)0x7fff001fee49 = t294;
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
    *(uint8_t*)0x7fff001fee77 = t295;
    *(uint8_t*)0x7fff001fee76 = t296;
    *(uint8_t*)0x7fff001fee75 = t297;
    *(uint8_t*)0x7fff001fee74 = t298;
    *(uint8_t*)0x7fff001fee73 = t299;
    *(uint8_t*)0x7fff001fee72 = t300;
    *(uint8_t*)0x7fff001fee71 = t301;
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
    *(uint8_t*)0x7fff001fee97 = t302;
    *(uint8_t*)0x7fff001fee96 = t303;
    *(uint8_t*)0x7fff001fee95 = t304;
    *(uint8_t*)0x7fff001fee94 = t305;
    *(uint8_t*)0x7fff001fee93 = t306;
    *(uint8_t*)0x7fff001fee92 = t307;
    *(uint8_t*)0x7fff001fee91 = t308;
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
    *(uint8_t*)0x7fff001feecf = t309;
    *(uint8_t*)0x7fff001feece = t310;
    *(uint8_t*)0x7fff001feecd = t311;
    *(uint8_t*)0x7fff001feecc = t312;
    *(uint8_t*)0x7fff001feecb = t313;
    *(uint8_t*)0x7fff001feeca = t314;
    *(uint8_t*)0x7fff001feec9 = t315;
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
    *(uint8_t*)0x7fff001fee27 = t316;
    *(uint8_t*)0x7fff001fee26 = t317;
    *(uint8_t*)0x7fff001fee25 = t318;
    *(uint8_t*)0x7fff001fee24 = t319;
    *(uint8_t*)0x7fff001fee23 = t320;
    *(uint8_t*)0x7fff001fee22 = t321;
    *(uint8_t*)0x7fff001fee21 = t322;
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
    *(uint8_t*)0x7fff001fef2f = t323;
    *(uint8_t*)0x7fff001fef2e = t324;
    *(uint8_t*)0x7fff001fef2d = t325;
    *(uint8_t*)0x7fff001fef2c = t326;
    *(uint8_t*)0x7fff001fef2b = t327;
    *(uint8_t*)0x7fff001fef2a = t328;
    *(uint8_t*)0x7fff001fef29 = t329;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t330;
    *(uint8_t*)0x7fff001fef3e = t331;
    *(uint8_t*)0x7fff001fef3d = t332;
    *(uint8_t*)0x7fff001fef3c = t333;
    *(uint8_t*)0x7fff001fef3b = t334;
    *(uint8_t*)0x7fff001fef3a = t335;
    *(uint8_t*)0x7fff001fef39 = t336;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t337;
    *(uint8_t*)0x7fff001fef46 = t338;
    *(uint8_t*)0x7fff001fef45 = t339;
    *(uint8_t*)0x7fff001fef44 = t340;
    *(uint8_t*)0x7fff001fef43 = t341;
    *(uint8_t*)0x7fff001fef42 = t342;
    *(uint8_t*)0x7fff001fef41 = t343;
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
    *(uint8_t*)0x7fff001fef67 = t344;
    *(uint8_t*)0x7fff001fef66 = t345;
    *(uint8_t*)0x7fff001fef65 = t346;
    *(uint8_t*)0x7fff001fef64 = t347;
    *(uint8_t*)0x7fff001fef63 = t348;
    *(uint8_t*)0x7fff001fef62 = t349;
    *(uint8_t*)0x7fff001fef61 = t350;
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
    *(uint8_t*)0x7fff001fef97 = t351;
    *(uint8_t*)0x7fff001fef96 = t352;
    *(uint8_t*)0x7fff001fef95 = t353;
    *(uint8_t*)0x7fff001fef94 = t354;
    *(uint8_t*)0x7fff001fef93 = t355;
    *(uint8_t*)0x7fff001fef92 = t356;
    *(uint8_t*)0x7fff001fef91 = t357;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t358;
    *(uint8_t*)0x7fff001fef9e = t359;
    *(uint8_t*)0x7fff001fef9d = t360;
    *(uint8_t*)0x7fff001fef9c = t361;
    *(uint8_t*)0x7fff001fef9b = t362;
    *(uint8_t*)0x7fff001fef9a = t363;
    *(uint8_t*)0x7fff001fef99 = t364;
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
    *(uint8_t*)0x7fff001fefb7 = t365;
    *(uint8_t*)0x7fff001fefb6 = t366;
    *(uint8_t*)0x7fff001fefb5 = t367;
    *(uint8_t*)0x7fff001fefb4 = t368;
    *(uint8_t*)0x7fff001fefb3 = t369;
    *(uint8_t*)0x7fff001fefb2 = t370;
    *(uint8_t*)0x7fff001fefb1 = t371;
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

    // 0x1403fd82a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14238f464: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14238f475: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141a6aae4: push rbp
    *(uint8_t*)0x7fff001fee37 = t344;
    *(uint8_t*)0x7fff001fee36 = t345;
    *(uint8_t*)0x7fff001fee35 = t346;
    *(uint8_t*)0x7fff001fee34 = t347;
    *(uint8_t*)0x7fff001fee33 = t348;
    *(uint8_t*)0x7fff001fee32 = t349;
    *(uint8_t*)0x7fff001fee31 = t350;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a6ab16: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xe1acebcc25b8b47d;

    // 0x141a6ab29: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xe1acebcc25b8b47e;

    // 0x141a6ab32: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2836;

    // 0x141a6ab42: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x62ee4c9c14a9ae44;

    // 0x141a6ab48: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2868;

    // 0x141a6ab56: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x62ee4c9c14a9ae43;

    // 0x141a6ab64: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v2895;

    // 0x141a6ab71: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2908;

    // 0x141a6ab7c: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xf0;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x141a6ab83: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2941;

    // 0x141a6aba1: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v2990;

    // 0x141a6abb4: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xb9509fabd0202e64;

    // 0x141a6abbf: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x141a6abca: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3043;

    // 0x141a6abfa: mov ecx, edx
    *(bytes<0>*)<sym> = t372;

    // 0x141a6ac25: mov ecx, edx
    *(bytes<0>*)<sym> = t373;

    // 0x141a6ac5b: mov ecx, edx
    *(bytes<0>*)<sym> = t374;

    // 0x141a6ac6d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t375;
    *(uint8_t*)0x7fff001fee16 = t376;
    *(uint8_t*)0x7fff001fee15 = t377;
    *(uint8_t*)0x7fff001fee14 = t378;
    *(uint8_t*)0x7fff001fee13 = t379;
    *(uint8_t*)0x7fff001fee12 = t380;
    *(uint8_t*)0x7fff001fee11 = t381;
    *(uint64_t*)0x7fff001fee10 = v3241;

    // 0x141a6ac9e: mov ecx, edx
    *(bytes<0>*)<sym> = t382;

    // 0x141a6acf2: mov ecx, edx
    *(bytes<0>*)<sym> = t383;

    // 0x141a6ad0e: cmp r11, rax
    *(bytes<0>*)<sym> = t384;

    // 0x141a6ad3a: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x9f;
    *(uint8_t*)0x7fff001fedf6 = 0xf8;
    *(uint8_t*)0x7fff001fedf5 = 0xcb;
    *(uint8_t*)0x7fff001fedf4 = 0x70;
    *(uint8_t*)0x7fff001fedf3 = 0xed;
    *(uint8_t*)0x7fff001fedf2 = 0xb1;
    *(uint8_t*)0x7fff001fedf1 = 0xaf;
    *(uint64_t*)0x7fff001fedf0 = v3082;

    // 0x141a6ad51: mov ecx, edx
    *(bytes<0>*)<sym> = t385;

    // 0x141a6ad56: and r12d, ebx
    *(bytes<0>*)<sym> = t386;

    // 0x141a6ad59: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = t387;
    *(uint8_t*)0x7fff001fed5e = t388;
    *(uint8_t*)0x7fff001fed5d = t389;
    *(uint8_t*)0x7fff001fed5c = t390;
    *(uint8_t*)0x7fff001fed5b = t391;
    *(uint8_t*)0x7fff001fed5a = t392;
    *(uint8_t*)0x7fff001fed59 = t393;
    *(uint64_t*)0x7fff001fed58 = v3535;

    // 0x141a6ad83: mov ecx, edx
    *(bytes<0>*)<sym> = t394;

    // 0x141a6adb9: mov ecx, edx
    *(bytes<0>*)<sym> = t395;

    // 0x141a6add2: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t396;
    *(uint8_t*)0x7fff001fee0e = t397;
    *(uint8_t*)0x7fff001fee0d = t398;
    *(uint8_t*)0x7fff001fee0c = t399;
    *(uint8_t*)0x7fff001fee0b = t400;
    *(uint8_t*)0x7fff001fee0a = t401;
    *(uint8_t*)0x7fff001fee09 = t402;
    *(uint64_t*)0x7fff001fee08 = v3457;

    // 0x141a6adec: mov ecx, edx
    *(bytes<0>*)<sym> = t403;

    // 0x141a6ae09: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3753;

    // 0x141a6ae3c: cmp r15, rcx
    *(bytes<0>*)<sym> = t404;

    // 0x141a6ae43: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v3832;

    // 0x141a6ae62: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3865;

    // 0x141a6ae78: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v3894;

    // 0x141a6aea6: mov ecx, edx
    *(bytes<0>*)<sym> = t405;

    // 0x141a6aeab: movzx eax, bl
    *(bytes<0>*)<sym> = t406;
    *(bytes<0>*)<sym> = t407;

    // 0x141a6aeb1: and ebx, eax
    *(bytes<0>*)<sym> = t408;

    // 0x141a6aeb3: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t409;
    *(uint8_t*)0x7fff001fed66 = t410;
    *(uint8_t*)0x7fff001fed65 = t411;
    *(uint8_t*)0x7fff001fed64 = t412;
    *(uint8_t*)0x7fff001fed63 = t413;
    *(uint8_t*)0x7fff001fed62 = t414;
    *(uint8_t*)0x7fff001fed61 = t415;
    *(uint64_t*)0x7fff001fed60 = v3975;

    // 0x141a6aec4: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = t416;
    *(uint8_t*)0x7fff001fed1e = t417;
    *(uint8_t*)0x7fff001fed1d = t418;
    *(uint8_t*)0x7fff001fed1c = t419;
    *(uint8_t*)0x7fff001fed1b = t420;
    *(uint8_t*)0x7fff001fed1a = t421;
    *(uint8_t*)0x7fff001fed19 = t422;
    *(uint64_t*)0x7fff001fed18 = v4004;

    // 0x141a6af0f: mov ecx, edx
    *(bytes<0>*)<sym> = t423;

    // 0x141a6af45: mov ecx, edx
    *(bytes<0>*)<sym> = t424;

    // 0x141a6af84: mov ecx, edx
    *(bytes<0>*)<sym> = t425;

    // 0x141a6afbd: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4304;

    // 0x141a6aff1: mov ecx, edx
    *(bytes<0>*)<sym> = t426;

    // 0x141a6b00d: cmp r14, rcx
    *(bytes<0>*)<sym> = t427;

    // 0x141a6b020: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4418;

    // 0x141a6b047: mov ecx, edx
    *(bytes<0>*)<sym> = t428;

    // 0x141a6b059: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = t429;
    *(uint8_t*)0x7fff001fed4e = t430;
    *(uint8_t*)0x7fff001fed4d = t431;
    *(uint8_t*)0x7fff001fed4c = t432;
    *(uint8_t*)0x7fff001fed4b = t433;
    *(uint8_t*)0x7fff001fed4a = t434;
    *(uint8_t*)0x7fff001fed49 = t435;
    *(uint64_t*)0x7fff001fed48 = v4302;

    // 0x141a6b066: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4321;

    // 0x141a6b0aa: mov ecx, edx
    *(bytes<0>*)<sym> = t436;

    // 0x141a6b0d6: mov ecx, edx
    *(bytes<0>*)<sym> = t437;

    // 0x141a6b10d: mov ecx, edx
    *(bytes<0>*)<sym> = t438;

    // 0x141a6b13a: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v4768;

    // 0x141a6b15f: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4814;

    // 0x141a6b16a: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4827;

    // 0x141a6b19c: mov ecx, edx
    *(bytes<0>*)<sym> = t439;

    // 0x141a6b1bb: cmp r12, rcx
    *(bytes<0>*)<sym> = t440;

    // 0x141a6b1c8: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xf0;
    *(uint8_t*)0x7fff001fed86 = 0xa5;
    *(uint8_t*)0x7fff001fed85 = 0xd;
    *(uint8_t*)0x7fff001fed84 = 0x83;
    *(uint8_t*)0x7fff001fed83 = 0xc5;
    *(uint8_t*)0x7fff001fed82 = 0xb2;
    *(uint8_t*)0x7fff001fed81 = 0xbb;
    *(uint64_t*)0x7fff001fed80 = v4940;

    // 0x141a6b1d3: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t441;
    *(uint8_t*)0x7fff001fed8e = t442;
    *(uint8_t*)0x7fff001fed8d = t443;
    *(uint8_t*)0x7fff001fed8c = t444;
    *(uint8_t*)0x7fff001fed8b = t445;
    *(uint8_t*)0x7fff001fed8a = t446;
    *(uint8_t*)0x7fff001fed89 = t447;
    *(uint64_t*)0x7fff001fed88 = v4953;

    // 0x141a6b1de: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t448;
    *(uint8_t*)0x7fff001fed46 = t449;
    *(uint8_t*)0x7fff001fed45 = t450;
    *(uint8_t*)0x7fff001fed44 = t451;
    *(uint8_t*)0x7fff001fed43 = t452;
    *(uint8_t*)0x7fff001fed42 = t453;
    *(uint8_t*)0x7fff001fed41 = t454;
    *(uint64_t*)0x7fff001fed40 = v4966;

    // 0x141a6b1ec: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t455;
    *(uint8_t*)0x7fff001fed3e = t456;
    *(uint8_t*)0x7fff001fed3d = t457;
    *(uint8_t*)0x7fff001fed3c = t458;
    *(uint8_t*)0x7fff001fed3b = t459;
    *(uint8_t*)0x7fff001fed3a = t460;
    *(uint8_t*)0x7fff001fed39 = t461;
    *(uint64_t*)0x7fff001fed38 = v4979;

    // 0x141a6b1fa: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t462;
    *(uint8_t*)0x7fff001fed76 = t463;
    *(uint8_t*)0x7fff001fed75 = t464;
    *(uint8_t*)0x7fff001fed74 = t465;
    *(uint8_t*)0x7fff001fed73 = t466;
    *(uint8_t*)0x7fff001fed72 = t467;
    *(uint8_t*)0x7fff001fed71 = t468;
    *(uint64_t*)0x7fff001fed70 = v4992;

    // 0x141a6b208: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5005;

    // 0x141a6b21a: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t469;
    *(uint8_t*)0x7fff001fed2e = t470;
    *(uint8_t*)0x7fff001fed2d = t471;
    *(uint8_t*)0x7fff001fed2c = t472;
    *(uint8_t*)0x7fff001fed2b = t473;
    *(uint8_t*)0x7fff001fed2a = t474;
    *(uint8_t*)0x7fff001fed29 = t475;
    *(uint64_t*)0x7fff001fed28 = v5020;

    // 0x141a6b228: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v5033;

    // 0x141a6b23d: mov dword ptr [rax + rcx], esi
    *(uint8_t*)0x7fff001ff033 = t476;
    *(uint8_t*)0x7fff001ff032 = t477;
    *(uint8_t*)0x7fff001ff031 = t478;
    *(uint8_t*)0x7fff001ff030 = t479;
    *(uint32_t*)0x7fff001ff030 = t480;

    // 0x141a6b27e: mov dword ptr [rdx + rax], esi
    *(uint8_t*)0x7fff001ff02b = t476;
    *(uint8_t*)0x7fff001ff02a = t477;
    *(uint8_t*)0x7fff001ff029 = t478;
    *(uint8_t*)0x7fff001ff028 = t479;
    *(uint32_t*)0x7fff001ff028 = t480;

    // 0x141a6b315: mov qword ptr [rdx + rcx], r15
    *(uint8_t*)0x7fff001ff027 = t481;
    *(uint8_t*)0x7fff001ff026 = t482;
    *(uint8_t*)0x7fff001ff025 = t483;
    *(uint8_t*)0x7fff001ff024 = t484;
    *(uint8_t*)0x7fff001ff023 = t485;
    *(uint8_t*)0x7fff001ff022 = t486;
    *(uint8_t*)0x7fff001ff021 = t487;
    *(uint64_t*)0x7fff001ff020 = v5250;

    // 0x141a6b322: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5295;

    // 0x141a6b347: mov ecx, edx
    *(bytes<0>*)<sym> = t488;

    // 0x141a6b356: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t489;
    *(uint8_t*)0x7fff001fedd6 = t490;
    *(uint8_t*)0x7fff001fedd5 = t491;
    *(uint8_t*)0x7fff001fedd4 = t492;
    *(uint8_t*)0x7fff001fedd3 = t493;
    *(uint8_t*)0x7fff001fedd2 = t494;
    *(uint8_t*)0x7fff001fedd1 = t495;
    *(uint64_t*)0x7fff001fedd0 = v5367;

    // 0x141a6b3a4: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t496;
    *(uint8_t*)0x7fff001fede6 = t497;
    *(uint8_t*)0x7fff001fede5 = t498;
    *(uint8_t*)0x7fff001fede4 = t499;
    *(uint8_t*)0x7fff001fede3 = t500;
    *(uint8_t*)0x7fff001fede2 = t501;
    *(uint8_t*)0x7fff001fede1 = t502;
    *(uint64_t*)0x7fff001fede0 = v5461;

    // 0x141a6b41c: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5591;

    // 0x141a6b42b: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5620;

    // 0x141a6b440: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v5656;

    // 0x141a6b45a: add qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t503;
    *(uint8_t*)0x7fff001fed6e = t504;
    *(uint8_t*)0x7fff001fed6d = t505;
    *(uint8_t*)0x7fff001fed6c = t506;
    *(uint8_t*)0x7fff001fed6b = t507;
    *(uint8_t*)0x7fff001fed6a = t508;
    *(uint8_t*)0x7fff001fed69 = t509;
    *(uint64_t*)0x7fff001fed68 = t510;

    // 0x141a6b46e: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0xd7049086;

    // 0x141a6b486: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5756;

    // 0x141a6b4f0: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6b4f6: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x4c961;

    // 0x141a6b550: cmp qword ptr [rbp - 8], r12
    *(bytes<0>*)<sym> = v5756;

    // 0x141a6b557: cmp rsi, r12
    *(bytes<0>*)<sym> = v5809;

    // 0x141a6b56d: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0xe3e31;

    // 0x141a6b58a: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6b598: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6b5ea: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0xffea3891;

    // 0x141a6b5f2: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6b602: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6b679: mov dword ptr [rcx + rsi], edi
    *(uint8_t*)0x7fff001fed93 = 0xd7;
    *(uint8_t*)0x7fff001fed92 = 0x4;
    *(uint8_t*)0x7fff001fed91 = 0x90;
    *(uint8_t*)0x7fff001fed90 = 0x86;
    *(uint32_t*)0x7fff001fed90 = 0xd7049086;

    // 0x141a6b6be: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6b6c6: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6b70a: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6b714: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6b72b: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6b738: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6b764: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0xd7;
    *(uint8_t*)0x7fff001fedce = 0x1d;
    *(uint8_t*)0x7fff001fedcd = 0xbd;
    *(uint8_t*)0x7fff001fedcc = 0xc7;
    *(uint8_t*)0x7fff001fedcb = 0xc6;
    *(uint8_t*)0x7fff001fedca = 0x24;
    *(uint8_t*)0x7fff001fedc9 = 0xc9;
    *(uint64_t*)0x7fff001fedc8 = v6451;

    // 0x141a6b76b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x5;
    *(uint8_t*)0x7fff001fee1e = 0x95;
    *(uint8_t*)0x7fff001fee1d = 0x2a;
    *(uint8_t*)0x7fff001fee1c = 0x1e;
    *(uint8_t*)0x7fff001fee1b = 0x4b;
    *(uint8_t*)0x7fff001fee1a = 0x94;
    *(uint8_t*)0x7fff001fee19 = 0xad;
    *(uint64_t*)0x7fff001fee18 = v6924;

    // 0x141a6b77f: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0xd7;
    *(uint8_t*)0x7fff001ff00e = 0x1d;
    *(uint8_t*)0x7fff001ff00d = 0xbd;
    *(uint8_t*)0x7fff001ff00c = 0xc7;
    *(uint8_t*)0x7fff001ff00b = 0xc6;
    *(uint8_t*)0x7fff001ff00a = 0x24;
    *(uint8_t*)0x7fff001ff009 = 0xc9;
    *(uint64_t*)0x7fff001ff008 = v6947;

    // 0x141a6b78e: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t511;
    *(uint8_t*)0x7fff001fee46 = t512;
    *(uint8_t*)0x7fff001fee45 = t513;
    *(uint8_t*)0x7fff001fee44 = t514;
    *(uint8_t*)0x7fff001fee43 = t515;
    *(uint8_t*)0x7fff001fee42 = t516;
    *(uint8_t*)0x7fff001fee41 = t517;
    *(uint64_t*)0x7fff001fee40 = v6972;

    // 0x141a6b7d6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t518;
    *(uint8_t*)0x7fff001fee06 = t519;
    *(uint8_t*)0x7fff001fee05 = t520;
    *(uint8_t*)0x7fff001fee04 = t521;
    *(uint8_t*)0x7fff001fee03 = t522;
    *(uint8_t*)0x7fff001fee02 = t523;
    *(uint8_t*)0x7fff001fee01 = t524;
    *(uint64_t*)0x7fff001fee00 = v7027;

    // 0x141a6b7f2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7062;

    // 0x141a6b811: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7097;

    // 0x141a6b818: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7112;

    // 0x141a6b8b7: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t525;
    *(uint8_t*)0x7fff001fedbe = t526;
    *(uint8_t*)0x7fff001fedbd = t527;
    *(uint8_t*)0x7fff001fedbc = t528;
    *(uint8_t*)0x7fff001fedbb = t529;
    *(uint8_t*)0x7fff001fedba = t530;
    *(uint8_t*)0x7fff001fedb9 = t531;
    *(uint64_t*)0x7fff001fedb8 = v7269;

    // 0x141a6b934: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7408;

    // 0x141a6b967: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7469;

    // 0x141a6b986: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7506;

    // 0x141a6b98e: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7521;

    // 0x141a6b9c4: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t532;
    *(uint8_t*)0x7fff001fee4e = t533;
    *(uint8_t*)0x7fff001fee4d = t534;
    *(uint8_t*)0x7fff001fee4c = t535;
    *(uint8_t*)0x7fff001fee4b = t536;
    *(uint8_t*)0x7fff001fee4a = t537;
    *(uint8_t*)0x7fff001fee49 = t538;
    *(uint64_t*)0x7fff001fee48 = v7595;

    // 0x141a6b9e9: mov qword ptr [rcx + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t539;
    *(uint8_t*)0x7fff001fee76 = t540;
    *(uint8_t*)0x7fff001fee75 = t541;
    *(uint8_t*)0x7fff001fee74 = t542;
    *(uint8_t*)0x7fff001fee73 = t543;
    *(uint8_t*)0x7fff001fee72 = t544;
    *(uint8_t*)0x7fff001fee71 = t545;
    *(uint64_t*)0x7fff001fee70 = v7650;

    // 0x141a6b9f1: mov qword ptr [rax + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t546;
    *(uint8_t*)0x7fff001feece = t547;
    *(uint8_t*)0x7fff001feecd = t548;
    *(uint8_t*)0x7fff001feecc = t549;
    *(uint8_t*)0x7fff001feecb = t550;
    *(uint8_t*)0x7fff001feeca = t551;
    *(uint8_t*)0x7fff001feec9 = t552;
    *(uint64_t*)0x7fff001feec8 = v7671;

    // 0x141a6ba5d: mov qword ptr [r9 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t553;
    *(uint8_t*)0x7fff001fef2e = t554;
    *(uint8_t*)0x7fff001fef2d = t555;
    *(uint8_t*)0x7fff001fef2c = t556;
    *(uint8_t*)0x7fff001fef2b = t557;
    *(uint8_t*)0x7fff001fef2a = t558;
    *(uint8_t*)0x7fff001fef29 = t559;
    *(uint64_t*)0x7fff001fef28 = v7787;

    // 0x141a6ba94: mov qword ptr [r9 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t560;
    *(uint8_t*)0x7fff001fef36 = t561;
    *(uint8_t*)0x7fff001fef35 = t562;
    *(uint8_t*)0x7fff001fef34 = t563;
    *(uint8_t*)0x7fff001fef33 = t564;
    *(uint8_t*)0x7fff001fef32 = t565;
    *(uint8_t*)0x7fff001fef31 = t566;
    *(uint64_t*)0x7fff001fef30 = v7874;

    // 0x141a6bb14: mov qword ptr [r9 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t567;
    *(uint8_t*)0x7fff001fefb6 = t568;
    *(uint8_t*)0x7fff001fefb5 = t569;
    *(uint8_t*)0x7fff001fefb4 = t570;
    *(uint8_t*)0x7fff001fefb3 = t571;
    *(uint8_t*)0x7fff001fefb2 = t572;
    *(uint8_t*)0x7fff001fefb1 = t573;
    *(uint64_t*)0x7fff001fefb0 = v8031;

    // 0x141a6bb3a: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t574;
    *(uint8_t*)0x7fff001fefde = t575;
    *(uint8_t*)0x7fff001fefdd = t576;
    *(uint8_t*)0x7fff001fefdc = t577;
    *(uint8_t*)0x7fff001fefdb = t578;
    *(uint8_t*)0x7fff001fefda = t579;
    *(uint8_t*)0x7fff001fefd9 = t580;
    *(uint64_t*)0x7fff001fefd8 = v8076;

    // 0x1404528a8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x28;
    *(uint64_t*)0x7fff001fee38 = 0x1404528ad;

    // 0x1404528b5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x28;
    *(uint64_t*)0x7fff001feff8 = 0x1404528b9;

    // 0xd71dbdc7c624c961: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t581;
    *(uint8_t*)0xd71dbdc7c624c961 = t581;

    // 0xd71dbdc7c624c963: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t582;
    *(uint8_t*)0xd71dbdc7c624c961 = t582;

    // 0xd71dbdc7c624c965: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t583;
    *(uint8_t*)0xd71dbdc7c624c961 = t583;

    // 0xd71dbdc7c624c967: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t584;
    *(uint8_t*)0xd71dbdc7c624c961 = t584;

    // 0xd71dbdc7c624c969: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t585;
    *(uint8_t*)0xd71dbdc7c624c961 = t585;

    // 0xd71dbdc7c624c96b: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t586;
    *(uint8_t*)0xd71dbdc7c624c961 = t586;

    // 0xd71dbdc7c624c96d: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t587;
    *(uint8_t*)0xd71dbdc7c624c961 = t587;

    // 0xd71dbdc7c624c96f: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t588;
    *(uint8_t*)0xd71dbdc7c624c961 = t588;

    // 0xd71dbdc7c624c971: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t589;
    *(uint8_t*)0xd71dbdc7c624c961 = t589;

    // 0xd71dbdc7c624c973: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t590;
    *(uint8_t*)0xd71dbdc7c624c961 = t590;

    // 0xd71dbdc7c624c975: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t591;
    *(uint8_t*)0xd71dbdc7c624c961 = t591;

    // 0xd71dbdc7c624c977: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t592;
    *(uint8_t*)0xd71dbdc7c624c961 = t592;

    // 0xd71dbdc7c624c979: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t593;
    *(uint8_t*)0xd71dbdc7c624c961 = t593;

    // 0xd71dbdc7c624c97b: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t594;
    *(uint8_t*)0xd71dbdc7c624c961 = t594;

    // 0xd71dbdc7c624c97d: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t595;
    *(uint8_t*)0xd71dbdc7c624c961 = t595;

    // 0xd71dbdc7c624c97f: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t596;
    *(uint8_t*)0xd71dbdc7c624c961 = t596;

    // 0xd71dbdc7c624c981: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t597;
    *(uint8_t*)0xd71dbdc7c624c961 = t597;

    // 0xd71dbdc7c624c983: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t598;
    *(uint8_t*)0xd71dbdc7c624c961 = t598;

    // 0xd71dbdc7c624c985: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t599;
    *(uint8_t*)0xd71dbdc7c624c961 = t599;

    // 0xd71dbdc7c624c987: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t600;
    *(uint8_t*)0xd71dbdc7c624c961 = t600;

    // 0xd71dbdc7c624c989: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t601;
    *(uint8_t*)0xd71dbdc7c624c961 = t601;

    // 0xd71dbdc7c624c98b: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t602;
    *(uint8_t*)0xd71dbdc7c624c961 = t602;

    // 0xd71dbdc7c624c98d: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t603;
    *(uint8_t*)0xd71dbdc7c624c961 = t603;

    // 0xd71dbdc7c624c98f: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t604;
    *(uint8_t*)0xd71dbdc7c624c961 = t604;

    // 0xd71dbdc7c624c991: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t605;
    *(uint8_t*)0xd71dbdc7c624c961 = t605;

    // 0xd71dbdc7c624c993: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t606;
    *(uint8_t*)0xd71dbdc7c624c961 = t606;

    // 0xd71dbdc7c624c995: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t607;
    *(uint8_t*)0xd71dbdc7c624c961 = t607;

    // 0xd71dbdc7c624c997: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t608;
    *(uint8_t*)0xd71dbdc7c624c961 = t608;

    // 0xd71dbdc7c624c999: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t609;
    *(uint8_t*)0xd71dbdc7c624c961 = t609;

    // 0xd71dbdc7c624c99b: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t610;
    *(uint8_t*)0xd71dbdc7c624c961 = t610;

    // 0xd71dbdc7c624c99d: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t611;
    *(uint8_t*)0xd71dbdc7c624c961 = t611;

    // 0xd71dbdc7c624c99f: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t612;
    *(uint8_t*)0xd71dbdc7c624c961 = t612;

    // 0xd71dbdc7c624c9a1: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t613;
    *(uint8_t*)0xd71dbdc7c624c961 = t613;

    // 0xd71dbdc7c624c9a3: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t614;
    *(uint8_t*)0xd71dbdc7c624c961 = t614;

    // 0xd71dbdc7c624c9a5: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t615;
    *(uint8_t*)0xd71dbdc7c624c961 = t615;

    // 0xd71dbdc7c624c9a7: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t616;
    *(uint8_t*)0xd71dbdc7c624c961 = t616;

    // 0xd71dbdc7c624c9a9: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t617;
    *(uint8_t*)0xd71dbdc7c624c961 = t617;

    // 0xd71dbdc7c624c9ab: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t618;
    *(uint8_t*)0xd71dbdc7c624c961 = t618;

    // 0xd71dbdc7c624c9ad: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t619;
    *(uint8_t*)0xd71dbdc7c624c961 = t619;

    // 0xd71dbdc7c624c9af: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t620;
    *(uint8_t*)0xd71dbdc7c624c961 = t620;

    // 0xd71dbdc7c624c9b1: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t621;
    *(uint8_t*)0xd71dbdc7c624c961 = t621;

    // 0xd71dbdc7c624c9b3: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t622;
    *(uint8_t*)0xd71dbdc7c624c961 = t622;

    // 0xd71dbdc7c624c9b5: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t623;
    *(uint8_t*)0xd71dbdc7c624c961 = t623;
```
