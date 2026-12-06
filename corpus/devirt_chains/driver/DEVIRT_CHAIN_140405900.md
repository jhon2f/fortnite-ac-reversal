# Devirtualized pseudocode — chain driver_140405900

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140405900` |
| seed | `0x958818d1c7423a19` |
| insns_emulated | `3364` |
| expected_insns | `695` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb20ade8593b4166a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 705 |
| raw mem_writes | 6094 |
| stmts after lifting | 1731 |
| constant-only writes before fold | 797 |
| constant-only writes after fold  | 797 |
| byte-stores coalesced | 88 |
| stmts killed by DCE | 317 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0xb20ade8593b4024a
   rcx = 0xc292b1f97353f441
   rdx = 0x880d4583bb1a7cf7
   r12 = 0x7fff001ff060
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xb20ade8593b4166c
```

## CSE common sub-expressions

```
    t1 = (v3250 ^ v3248)
    t2 = (v3252 * v3248)
    t3 = (v3263 >> 0x3c)
    t4 = (v3283 >> 0x20)
    t5 = (v3285 >> (zext<64>(extract<7:0>(v3265)) & 0x3f))
    t6 = (v3292 ^ v3259)
    t7 = (v3132 ^ v3306)
    t8 = (v3310 * v3306)
    t9 = (v3321 >> 0x3c)
   t10 = (v3330 >> 0x20)
   t11 = (v3332 >> (zext<64>(extract<7:0>(v3323)) & 0x3f))
   t12 = (v3299 * v3248)
   t13 = (v3339 ^ v3317)
   t14 = (v3350 * v3306)
   t15 = (v3363 ^ v3361)
   t16 = (v3367 * v3361)
   t17 = (v3378 >> 0x3c)
   t18 = (v3387 >> 0x20)
   t19 = (v3389 >> (zext<64>(extract<7:0>(v3380)) & 0x3f))
   t20 = (v3396 ^ v3374)
   t21 = (v3403 * v3361)
   t22 = (v3410 ^ v3357)
   t23 = (v3421 ^ v3414)
   t24 = (v3432 ^ v3430)
   t25 = (v3434 * v3430)
   t26 = (v3445 >> 0x3c)
   t27 = (v3454 >> 0x20)
   t28 = (v3456 >> (zext<64>(extract<7:0>(v3447)) & 0x3f))
   t29 = (v3463 ^ v3441)
   t30 = (v3470 * v3430)
   t31 = (v3477 ^ v3357)
   t32 = (v3488 ^ v3481)
   t33 = (v3346 ^ v3357)
   t34 = (v3515 + v3497)
   t35 = (v3490 | v3423)
   t36 = concat(0x0, ((v3537 == 1) ? 0x1 : 0x0))
   t37 = (v3543 ^ v3541)
   t38 = (v3547 * v3541)
   t39 = (v3558 >> 0x3c)
   t40 = (v3567 >> 0x20)
   t41 = (v3569 >> (zext<64>(extract<7:0>(v3560)) & 0x3f))
   t42 = (v3576 ^ v3554)
   t43 = (v3583 * v3541)
   t44 = (v3590 ^ v3357)
   t45 = concat(0x0, ((v3609 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3615)
   t47 = (v3638 ^ v3636)
   t48 = (v3640 * v3636)
   t49 = (v3651 >> 0x3c)
   t50 = (v3660 >> 0x20)
   t51 = (v3662 >> (zext<64>(extract<7:0>(v3653)) & 0x3f))
   t52 = (v3669 ^ v3647)
   t53 = (v3685 ^ v3683)
   t54 = (v3687 * v3683)
   t55 = (v3698 >> 0x3c)
   t56 = (v3707 >> 0x20)
   t57 = (v3709 >> (zext<64>(extract<7:0>(v3700)) & 0x3f))
   t58 = (v3676 * v3636)
   t59 = (v3716 ^ v3694)
   t60 = (v3727 * v3683)
   t61 = (v3723 ^ v3734)
   t62 = (v3747 ^ v3745)
   t63 = (v3749 * v3745)
   t64 = (v3760 >> 0x3c)
   t65 = (v3769 >> 0x20)
   t66 = (v3771 >> (zext<64>(extract<7:0>(v3762)) & 0x3f))
   t67 = (v3785 ^ v3738)
   t68 = (v3778 ^ v3756)
   t69 = (v3794 * v3745)
   t70 = (v3801 ^ v3734)
   t71 = (v3812 ^ v3805)
   t72 = (v3517 * v3623)
   t73 = (v3845 - v3821)
   t74 = (v3814 | v3787)
   t75 = concat(extract<63:8>(v3859), ((v3864 == 1) ? 0x1 : 0x0))
   t76 = (v3870 ^ v3868)
   t77 = (v3883 * v3868)
   t78 = (v3894 >> 0x3c)
   t79 = (v3903 >> 0x20)
   t80 = (v3905 >> (zext<64>(extract<7:0>(v3896)) & 0x3f))
   t81 = (v3912 ^ v3890)
   t82 = (v3919 * v3868)
   t83 = concat(0x0, (0x1 & ((v3864 == 1) ? 0x1 : 0x0)))
   t84 = (v3926 ^ v3734)
   t85 = concat(0x0, ((v3959 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v3966)
   t87 = (v3971 ^ v3969)
   t88 = (v3973 * v3969)
   t89 = (v3984 >> 0x3c)
   t90 = (v3993 >> 0x20)
   t91 = (v3995 >> (zext<64>(extract<7:0>(v3986)) & 0x3f))
   t92 = zext<?>(v4009)
   t93 = (v4002 ^ v3980)
   t94 = (v4028 * v3969)
   t95 = (v4035 ^ v3734)
   t96 = (v3855 + v3821)
   t97 = (v4039 - v4046)
   t98 = (v4062 + v4054)
   t99 = (v4076 ^ v4072)
  t100 = (v4078 * v4072)
  t101 = (v4089 >> 0x3c)
  t102 = (v4098 >> 0x20)
  t103 = (v4100 >> (zext<64>(extract<7:0>(v4091)) & 0x3f))
  t104 = (v4064 * v4010)
  t105 = (v4114 + v4046)
  t106 = (v4107 ^ v4085)
  t107 = (v4126 * v4072)
  t108 = (v4139 ^ v4137)
  t109 = (v4141 * v4137)
  t110 = (v4152 >> 0x3c)
  t111 = (v4161 >> 0x20)
  t112 = (v4163 >> (zext<64>(extract<7:0>(v4154)) & 0x3f))
  t113 = (v4170 ^ v4148)
  t114 = (v4177 * v4137)
  t115 = (v4184 ^ v4133)
  t116 = (v4197 ^ v4195)
  t117 = (v4199 * v4195)
  t118 = (v4210 >> 0x3c)
  t119 = (v4219 >> 0x20)
  t120 = (v4221 >> (zext<64>(extract<7:0>(v4212)) & 0x3f))
  t121 = (v4235 ^ v4188)
  t122 = (v4228 ^ v4206)
  t123 = (v4244 * v4195)
  t124 = (v4251 ^ v4133)
  t125 = (v4262 ^ v4255)
  t126 = (v4306 - v4118)
  t127 = (v4264 | v4237)
  t128 = concat(0x0, ((v4338 == 1) ? 0x1 : 0x0))
  t129 = (v4357 ^ v4353)
  t130 = (v4359 * v4353)
  t131 = (v4370 >> 0x3c)
  t132 = (v4379 >> 0x20)
  t133 = (v4381 >> (zext<64>(extract<7:0>(v4372)) & 0x3f))
  t134 = concat(0x0, (((v4338 == 1) ? 0x1 : 0x0) & 0x1))
  t135 = (v4388 ^ v4366)
  t136 = (v4402 * v4353)
  t137 = (v4409 ^ v4133)
  t138 = (v4420 ^ v4413)
  t139 = concat(0x0, ((v4434 == 1) ? 0x1 : 0x0))
  t140 = (v4453 ^ v4451)
  t141 = (v4455 * v4451)
  t142 = (v4466 >> 0x3c)
  t143 = (v4475 >> 0x20)
  t144 = (v4477 >> (zext<64>(extract<7:0>(v4468)) & 0x3f))
  t145 = zext<?>(v4492)
  t146 = zext<?>(v4495)
  t147 = (v4484 ^ v4462)
  t148 = (v4514 * v4451)
  t149 = (v4521 ^ v4133)
  t150 = (v4525 - v4118)
  t151 = (v4532 - v4329)
  t152 = (v4552 ^ v4548)
  t153 = (v4554 * v4548)
  t154 = (v4565 >> 0x3c)
  t155 = (v4574 >> 0x20)
  t156 = (v4576 >> (zext<64>(extract<7:0>(v4567)) & 0x3f))
  t157 = (v4590 + v4540)
  t158 = (v4583 ^ v4561)
  t159 = (v4600 * v4548)
  t160 = (v4613 ^ v4611)
  t161 = (v4615 * v4611)
  t162 = (v4626 >> 0x3c)
  t163 = (v4635 >> 0x20)
  t164 = (v4637 >> (zext<64>(extract<7:0>(v4628)) & 0x3f))
  t165 = (v4644 ^ v4622)
  t166 = (v4651 * v4611)
  t167 = (v4658 ^ v4607)
  t168 = (v4669 ^ v4662)
  t169 = (v4680 ^ v4678)
  t170 = (v4682 * v4678)
  t171 = (v4693 >> 0x3c)
  t172 = (v4702 >> 0x20)
  t173 = (v4704 >> (zext<64>(extract<7:0>(v4695)) & 0x3f))
  t174 = (v4711 ^ v4689)
  t175 = (v4718 * v4678)
  t176 = (v4725 ^ v4607)
  t177 = (v4736 ^ v4729)
  t178 = (v4592 * v4496)
  t179 = (v4329 + v4745)
  t180 = (v4760 + v4118)
  t181 = (v4770 - v4762)
  t182 = (v4738 | v4671)
  t183 = concat(0x25ca67, ((v4802 == 1) ? 0x1 : 0x0))
  t184 = (v4808 ^ v4806)
  t185 = (v4810 * v4806)
  t186 = (v4821 >> 0x3c)
  t187 = (v4830 >> 0x20)
  t188 = (v4832 >> (zext<64>(extract<7:0>(v4823)) & 0x3f))
  t189 = (v4839 ^ v4817)
  t190 = (v4853 * v4806)
  t191 = (v4860 ^ v4607)
  t192 = concat(0x0, ((v4886 == 1) ? 0x1 : 0x0))
  t193 = (v4550 ^ v4890)
  t194 = (v4892 * v4890)
  t195 = (v4903 >> 0x3c)
  t196 = (v4912 >> 0x20)
  t197 = (v4914 >> (zext<64>(extract<7:0>(v4905)) & 0x3f))
  t198 = (v4921 ^ v4899)
  t199 = (v4937 * v4890)
  t200 = (v4944 ^ v4607)
  t201 = (v4955 - v4118)
  t202 = (v4957 - v4329)
  t203 = (v4965 - v4745)
  t204 = (v4989 + v4981)
  t205 = (v4762 + v3068)
  t206 = (v5015 + v5007)
  t207 = (v5037 & v5039)
  t208 = (v5041 + v5041)
  t209 = (v5056 + v5039)
  t210 = (v5058 - v5048)
  t211 = (v5076 - v5078)
  t212 = (v5088 | v3827)
  t213 = (v5090 | v4010)
  t214 = (v5097 * v5080)
  t215 = (v5108 | v4316)
  t216 = (v5119 & v5117)
  t217 = (v5066 & v5117)
  t218 = (v5135 >> 0x27)
  t219 = (v5039 >> 0x26)
  t220 = zext<?>(v5151)
  t221 = zext<?>(v5167)
  t222 = (v5068 & v5117)
  t223 = zext<?>(v5191)
  t224 = zext<?>(v5200)
  t225 = (v5201 << 0x27)
  t226 = (v5176 - v5078)
  t227 = (v5216 + v5209)
  t228 = (v5104 + v5078)
  t229 = (v5224 - v5104)
  t230 = (v5242 - v5104)
  t231 = (v5234 * v5110)
  t232 = (v5232 + v5252)
  t233 = (v5244 - v5252)
  t234 = (v5562 | v4333)
  t235 = concat(0x0, ((v5569 == 0) ? 0x1 : 0x0))
  t236 = concat(0x0, (((v5569 == 0) ? 0x1 : 0x0) & 0x60))
  t237 = zext<?>(v5614)
  t238 = (v5624 - v5535)
  t239 = (v5626 * v5617)
  t240 = (v5634 + v5535)
  t241 = (v5700 * v5617)
  t242 = (v5708 + v5712)
  t243 = (v5764 | v5110)
  t244 = (v5778 * v5771)
  t245 = (v5784 + v5780)
  t246 = (v5786 * v3119)
  t247 = (v5661 + v3173)
  t248 = (v5809 - v5683)
  t249 = (v5817 * v5617)
  t250 = (v5825 + v5712)
  t251 = (v5857 - v5859)
  t252 = (v5850 - v5859)
  t253 = (v5875 - v5871)
  t254 = (v5885 - v5883)
  t255 = (v5901 + v5893)
  t256 = (v5859 + v5883)
  t257 = (v5911 + v5871)
  t258 = (v5927 + v5919)
  t259 = (v5960 + v4948)
  t260 = (v6013 * v6015)
  t261 = (v6021 * v6015)
  t262 = (v6027 + v6023)
  t263 = (v6023 - v6037)
  t264 = (v6049 + v6041)
  t265 = (v6051 * v5755)
  t266 = (v6041 - v6059)
  t267 = (v6071 + v6063)
  t268 = (v6063 - v6081)
  t269 = (v6093 + v6085)
  t270 = (v6095 * v4496)
  t271 = (v6085 - v6103)
  t272 = (v6115 + v6107)
  t273 = (v6017 + v5974)
  t274 = (v6129 + v6037)
  t275 = (v6137 + v6059)
  t276 = (v6145 + v6081)
  t277 = (v6153 + v6103)
  t278 = (v6177 + v6169)
  t279 = (v6179 + v5029)
  t280 = (v6365 * v6363)
  t281 = (v6371 >> 0x20)
  t282 = (v6380 >> 0x3c)
  t283 = (v6373 >> (zext<64>(extract<7:0>(v6382)) & 0x3f))
  t284 = (v6389 ^ v6367)
  t285 = (v6396 * v6363)
  t286 = (v6403 ^ v6359)
  t287 = (v6427 * v6407)
  t288 = (v6433 ^ v6359)
  t289 = (v6435 ^ v6429)
  t290 = (v6407 * v6361)
  t291 = (v6453 - v6449)
  t292 = extract<63:56>(v2048)
  t293 = extract<55:48>(v2048)
  t294 = extract<47:40>(v2048)
  t295 = extract<39:32>(v2048)
  t296 = extract<31:24>(v2048)
  t297 = extract<23:16>(v2048)
  t298 = extract<15:8>(v2048)
  t299 = extract<63:56>(v2050)
  t300 = extract<55:48>(v2050)
  t301 = extract<47:40>(v2050)
  t302 = extract<39:32>(v2050)
  t303 = extract<31:24>(v2050)
  t304 = extract<23:16>(v2050)
  t305 = extract<15:8>(v2050)
  t306 = extract<63:56>(v2054)
  t307 = extract<55:48>(v2054)
  t308 = extract<47:40>(v2054)
  t309 = extract<39:32>(v2054)
  t310 = extract<31:24>(v2054)
  t311 = extract<23:16>(v2054)
  t312 = extract<15:8>(v2054)
  t313 = extract<63:56>(v2058)
  t314 = extract<55:48>(v2058)
  t315 = extract<47:40>(v2058)
  t316 = extract<39:32>(v2058)
  t317 = extract<31:24>(v2058)
  t318 = extract<23:16>(v2058)
  t319 = extract<15:8>(v2058)
  t320 = extract<63:56>(v2056)
  t321 = extract<55:48>(v2056)
  t322 = extract<47:40>(v2056)
  t323 = extract<39:32>(v2056)
  t324 = extract<31:24>(v2056)
  t325 = extract<23:16>(v2056)
  t326 = extract<15:8>(v2056)
  t327 = extract<63:56>(v2051)
  t328 = extract<55:48>(v2051)
  t329 = extract<47:40>(v2051)
  t330 = extract<39:32>(v2051)
  t331 = extract<31:24>(v2051)
  t332 = extract<23:16>(v2051)
  t333 = extract<15:8>(v2051)
  t334 = extract<63:56>(v2053)
  t335 = extract<55:48>(v2053)
  t336 = extract<47:40>(v2053)
  t337 = extract<39:32>(v2053)
  t338 = extract<31:24>(v2053)
  t339 = extract<23:16>(v2053)
  t340 = extract<15:8>(v2053)
  t341 = extract<63:56>(v2055)
  t342 = extract<55:48>(v2055)
  t343 = extract<47:40>(v2055)
  t344 = extract<39:32>(v2055)
  t345 = extract<31:24>(v2055)
  t346 = extract<23:16>(v2055)
  t347 = extract<15:8>(v2055)
  t348 = extract<63:56>(v2057)
  t349 = extract<55:48>(v2057)
  t350 = extract<47:40>(v2057)
  t351 = extract<39:32>(v2057)
  t352 = extract<31:24>(v2057)
  t353 = extract<23:16>(v2057)
  t354 = extract<15:8>(v2057)
  t355 = extract<63:56>(v2403)
  t356 = extract<55:48>(v2403)
  t357 = extract<47:40>(v2403)
  t358 = extract<39:32>(v2403)
  t359 = extract<31:24>(v2403)
  t360 = extract<23:16>(v2403)
  t361 = extract<15:8>(v2403)
  t362 = extract<63:56>(v2059)
  t363 = extract<55:48>(v2059)
  t364 = extract<47:40>(v2059)
  t365 = extract<39:32>(v2059)
  t366 = extract<31:24>(v2059)
  t367 = extract<23:16>(v2059)
  t368 = extract<15:8>(v2059)
  t369 = extract<63:56>(v2049)
  t370 = extract<55:48>(v2049)
  t371 = extract<47:40>(v2049)
  t372 = extract<39:32>(v2049)
  t373 = extract<31:24>(v2049)
  t374 = extract<23:16>(v2049)
  t375 = extract<15:8>(v2049)
  t376 = extract<63:56>(v3093)
  t377 = extract<55:48>(v3093)
  t378 = extract<47:40>(v3093)
  t379 = extract<39:32>(v3093)
  t380 = extract<31:24>(v3093)
  t381 = extract<23:16>(v3093)
  t382 = extract<15:8>(v3093)
  t383 = extract<63:56>(v3106)
  t384 = extract<55:48>(v3106)
  t385 = extract<47:40>(v3106)
  t386 = extract<39:32>(v3106)
  t387 = extract<31:24>(v3106)
  t388 = extract<23:16>(v3106)
  t389 = extract<15:8>(v3106)
  t390 = extract<63:56>(v3119)
  t391 = extract<55:48>(v3119)
  t392 = extract<47:40>(v3119)
  t393 = extract<39:32>(v3119)
  t394 = extract<31:24>(v3119)
  t395 = extract<23:16>(v3119)
  t396 = extract<15:8>(v3119)
  t397 = extract<63:56>(v3160)
  t398 = extract<55:48>(v3160)
  t399 = extract<47:40>(v3160)
  t400 = extract<39:32>(v3160)
  t401 = extract<31:24>(v3160)
  t402 = extract<23:16>(v3160)
  t403 = extract<15:8>(v3160)
  t404 = extract<63:56>(v3173)
  t405 = extract<55:48>(v3173)
  t406 = extract<47:40>(v3173)
  t407 = extract<39:32>(v3173)
  t408 = extract<31:24>(v3173)
  t409 = extract<23:16>(v3173)
  t410 = extract<15:8>(v3173)
  t411 = extract<63:56>(v3497)
  t412 = extract<55:48>(v3497)
  t413 = extract<47:40>(v3497)
  t414 = extract<39:32>(v3497)
  t415 = extract<31:24>(v3497)
  t416 = extract<23:16>(v3497)
  t417 = extract<15:8>(v3497)
  t418 = (v3594 - v3601)
  t419 = (extract<31:0>(v3613) & extract<31:0>(v3539))
  t420 = extract<63:56>(v3616)
  t421 = extract<55:48>(v3616)
  t422 = extract<47:40>(v3616)
  t423 = extract<39:32>(v3616)
  t424 = extract<31:24>(v3615)
  t425 = extract<23:16>(v3615)
  t426 = extract<15:8>(v3615)
  t427 = extract<63:56>(v3545)
  t428 = extract<55:48>(v3545)
  t429 = extract<47:40>(v3545)
  t430 = extract<39:32>(v3545)
  t431 = extract<31:24>(v3545)
  t432 = extract<23:16>(v3545)
  t433 = extract<15:8>(v3545)
  t434 = (v3937 - v3944)
  t435 = (0x1 & ((v3864 == 1) ? 0x1 : 0x0))
  t436 = zext<?>(v3965)
  t437 = (extract<31:0>(v3963) & v3966)
  t438 = extract<63:56>(v4010)
  t439 = extract<55:48>(v4010)
  t440 = extract<47:40>(v4010)
  t441 = extract<39:32>(v4010)
  t442 = extract<31:24>(v4009)
  t443 = extract<23:16>(v4009)
  t444 = extract<15:8>(v4009)
  t445 = extract<63:56>(v4333)
  t446 = extract<55:48>(v4333)
  t447 = extract<47:40>(v4333)
  t448 = extract<39:32>(v4333)
  t449 = extract<31:24>(v4333)
  t450 = extract<23:16>(v4333)
  t451 = extract<15:8>(v4333)
  t452 = extract<63:56>(v4429)
  t453 = extract<55:48>(v4429)
  t454 = extract<47:40>(v4429)
  t455 = extract<39:32>(v4429)
  t456 = extract<31:24>(v4429)
  t457 = extract<23:16>(v4429)
  t458 = extract<15:8>(v4429)
  t459 = (((v4338 == 1) ? 0x1 : 0x0) & 0x1)
  t460 = zext<?>(v4491)
  t461 = (extract<31:0>(v4449) & v4492)
  t462 = extract<63:56>(v4496)
  t463 = extract<55:48>(v4496)
  t464 = extract<47:40>(v4496)
  t465 = extract<39:32>(v4496)
  t466 = extract<31:24>(v4495)
  t467 = extract<23:16>(v4495)
  t468 = extract<15:8>(v4495)
  t469 = (v4864 - v4871)
  t470 = (extract<31:0>(v5144) & 0x771b3b)
  t471 = (v5128 - v5121)
  t472 = (extract<31:0>(v5137) + zext<?>(v5161))
  t473 = (v5128 - v5176)
  t474 = (v5167 - (v5151 + zext<?>(v5185)))
  t475 = (v5191 + 0x3b8d9d)
  t476 = extract<63:56>(v5287)
  t477 = extract<55:48>(v5287)
  t478 = extract<47:40>(v5287)
  t479 = extract<39:32>(v5287)
  t480 = extract<31:24>(v5287)
  t481 = extract<23:16>(v5287)
  t482 = extract<15:8>(v5287)
  t483 = extract<63:56>(v5029)
  t484 = extract<55:48>(v5029)
  t485 = extract<47:40>(v5029)
  t486 = extract<39:32>(v5029)
  t487 = extract<31:24>(v5029)
  t488 = extract<23:16>(v5029)
  t489 = extract<15:8>(v5029)
  t490 = extract<63:56>(v5584)
  t491 = extract<55:48>(v5584)
  t492 = extract<47:40>(v5584)
  t493 = extract<39:32>(v5584)
  t494 = extract<31:24>(v5584)
  t495 = extract<23:16>(v5584)
  t496 = extract<15:8>(v5584)
  t497 = (((v5569 == 0) ? 0x1 : 0x0) & 0x60)
  t498 = zext<?>(v5613)
  t499 = extract<63:56>(v5638)
  t500 = extract<55:48>(v5638)
  t501 = extract<47:40>(v5638)
  t502 = extract<39:32>(v5638)
  t503 = extract<31:24>(v5638)
  t504 = extract<23:16>(v5638)
  t505 = extract<15:8>(v5638)
  t506 = extract<63:56>(v5720)
  t507 = extract<55:48>(v5720)
  t508 = extract<47:40>(v5720)
  t509 = extract<39:32>(v5720)
  t510 = extract<31:24>(v5720)
  t511 = extract<23:16>(v5720)
  t512 = extract<15:8>(v5720)
  t513 = extract<63:56>(v5794)
  t514 = extract<55:48>(v5794)
  t515 = extract<47:40>(v5794)
  t516 = extract<39:32>(v5794)
  t517 = extract<31:24>(v5794)
  t518 = extract<23:16>(v5794)
  t519 = extract<15:8>(v5794)
  t520 = extract<63:56>(v5829)
  t521 = extract<55:48>(v5829)
  t522 = extract<47:40>(v5829)
  t523 = extract<39:32>(v5829)
  t524 = extract<31:24>(v5829)
  t525 = extract<23:16>(v5829)
  t526 = extract<15:8>(v5829)
  t527 = extract<63:56>(v5941)
  t528 = extract<55:48>(v5941)
  t529 = extract<47:40>(v5941)
  t530 = extract<39:32>(v5941)
  t531 = extract<31:24>(v5941)
  t532 = extract<23:16>(v5941)
  t533 = extract<15:8>(v5941)
  t534 = extract<63:56>(v6235)
  t535 = extract<55:48>(v6235)
  t536 = extract<47:40>(v6235)
  t537 = extract<39:32>(v6235)
  t538 = extract<31:24>(v6235)
  t539 = extract<23:16>(v6235)
  t540 = extract<15:8>(v6235)
  t541 = extract<63:56>(v6243)
  t542 = extract<55:48>(v6243)
  t543 = extract<47:40>(v6243)
  t544 = extract<39:32>(v6243)
  t545 = extract<31:24>(v6243)
  t546 = extract<23:16>(v6243)
  t547 = extract<15:8>(v6243)
  t548 = extract<63:56>(v6275)
  t549 = extract<55:48>(v6275)
  t550 = extract<47:40>(v6275)
  t551 = extract<39:32>(v6275)
  t552 = extract<31:24>(v6275)
  t553 = extract<23:16>(v6275)
  t554 = extract<15:8>(v6275)
  t555 = extract<63:56>(v6273)
  t556 = extract<55:48>(v6273)
  t557 = extract<47:40>(v6273)
  t558 = extract<39:32>(v6273)
  t559 = extract<31:24>(v6273)
  t560 = extract<23:16>(v6273)
  t561 = extract<15:8>(v6273)
  t562 = extract<63:56>(v6229)
  t563 = extract<55:48>(v6229)
  t564 = extract<47:40>(v6229)
  t565 = extract<39:32>(v6229)
  t566 = extract<31:24>(v6229)
  t567 = extract<23:16>(v6229)
  t568 = extract<15:8>(v6229)
  t569 = extract<7:0>(v6455)
  t570 = (0x2 * extract<7:0>(v6455))
  t571 = (0x3 * extract<7:0>(v6455))
  t572 = (0x4 * extract<7:0>(v6455))
  t573 = (0x5 * extract<7:0>(v6455))
  t574 = (0x6 * extract<7:0>(v6455))
  t575 = (0x7 * extract<7:0>(v6455))
  t576 = (0x8 * extract<7:0>(v6455))
  t577 = (0x9 * extract<7:0>(v6455))
  t578 = (0xa * extract<7:0>(v6455))
  t579 = (0xb * extract<7:0>(v6455))
  t580 = (0xc * extract<7:0>(v6455))
  t581 = (0xd * extract<7:0>(v6455))
  t582 = (0xe * extract<7:0>(v6455))
  t583 = (0xf * extract<7:0>(v6455))
  t584 = (0x10 * extract<7:0>(v6455))
  t585 = (0x11 * extract<7:0>(v6455))
  t586 = (0x12 * extract<7:0>(v6455))
  t587 = (0x13 * extract<7:0>(v6455))
  t588 = (0x14 * extract<7:0>(v6455))
  t589 = (0x15 * extract<7:0>(v6455))
  t590 = (0x16 * extract<7:0>(v6455))
  t591 = (0x17 * extract<7:0>(v6455))
  t592 = (0x18 * extract<7:0>(v6455))
  t593 = (0x19 * extract<7:0>(v6455))
  t594 = (0x1a * extract<7:0>(v6455))
  t595 = (0x1b * extract<7:0>(v6455))
  t596 = (0x1c * extract<7:0>(v6455))
  t597 = (0x1d * extract<7:0>(v6455))
  t598 = (0x1e * extract<7:0>(v6455))
  t599 = (0x1f * extract<7:0>(v6455))
  t600 = (0x20 * extract<7:0>(v6455))
  t601 = (0x21 * extract<7:0>(v6455))
  t602 = (0x22 * extract<7:0>(v6455))
  t603 = (0x23 * extract<7:0>(v6455))
  t604 = (0x24 * extract<7:0>(v6455))
  t605 = (0x25 * extract<7:0>(v6455))
  t606 = (0x26 * extract<7:0>(v6455))
  t607 = (0x27 * extract<7:0>(v6455))
  t608 = (0x28 * extract<7:0>(v6455))
  t609 = (0x29 * extract<7:0>(v6455))
  t610 = (0x2a * extract<7:0>(v6455))
  t611 = (0x2b * extract<7:0>(v6455))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14295965c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141cccbde: mov rbp, rsp
    rbp = v2770;

    // 0x141cccbed: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x141cccbf5: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141cccc31: mov rcx, rsi
    rcx = v2847;

    // 0x141cccc3e: imul rcx, r8
    rcx = v2851;

    // 0x141cccc69: mov rdi, rdx
    rdi = v2912;

    // 0x141cccc6c: imul rdi, r8
    rdi = v2920;

    // 0x141ccccb4: imul r10, rsi
    r10 = v2986;

    // 0x141ccccdf: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x141cccceb: add rax, rdx
    rax = v3060;

    // 0x141ccccee: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x141ccccf7: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141cccd03: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141cccd0c: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x141cccd14: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141cccd23: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141cccd32: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141cccd41: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141cccd61: sub rdx, rcx
    rdx = v3197;

    // 0x141cccd71: imul r9, rsi
    r9 = v3215;

    // 0x141cccd75: add r9, rcx
    r9 = v3223;

    // 0x141cccd90: mov rax, r10
    rax = v3132;

    // 0x141cccd93: xor rax, rdx
    rax = t1;

    // 0x141cccd96: imul rax, rdx
    rax = t2;

    // 0x141cccd9a: mov rcx, rax
    rcx = v3259;

    // 0x141cccd9d: shr rcx, 0x3c
    rcx = t3;

    // 0x141cccda8: mov rdi, rax
    rdi = v3259;

    // 0x141cccdab: shr rdi, 0x20
    rdi = t4;

    // 0x141cccdaf: shr rdi, cl
    rdi = t5;

    // 0x141cccdb2: xor rdi, rax
    rdi = t6;

    // 0x141cccdbf: mov r11, r10
    r11 = v3132;

    // 0x141cccdc2: xor r10, r9
    r10 = t7;

    // 0x141cccdc5: imul r10, r9
    r10 = t8;

    // 0x141cccdc9: mov rcx, r10
    rcx = v3317;

    // 0x141cccdcc: shr rcx, 0x3c
    rcx = t9;

    // 0x141cccdd0: mov rax, r10
    rax = v3317;

    // 0x141cccdd3: shr rax, 0x20
    rax = t10;

    // 0x141cccdd7: shr rax, cl
    rax = t11;

    // 0x141cccdda: imul rdi, rdx
    rdi = t12;

    // 0x141cccdde: xor rax, r10
    rax = t13;

    // 0x141cccde1: imul rax, r9
    rax = t14;

    // 0x141cccdef: mov r9, r11
    r9 = v3308;

    // 0x141cccdf2: mov rbx, r11
    rbx = v3308;

    // 0x141cccdf5: xor r9, rdx
    r9 = t15;

    // 0x141cccdf8: imul r9, rdx
    r9 = t16;

    // 0x141cccdfc: mov rcx, r9
    rcx = v3374;

    // 0x141cccdff: shr rcx, 0x3c
    rcx = t17;

    // 0x141ccce03: mov r11, r9
    r11 = v3374;

    // 0x141ccce06: shr r11, 0x20
    r11 = t18;

    // 0x141ccce0a: shr r11, cl
    r11 = t19;

    // 0x141ccce0d: xor r11, r9
    r11 = t20;

    // 0x141ccce10: imul r11, rdx
    r11 = t21;

    // 0x141ccce14: xor r11, rax
    r11 = t22;

    // 0x141ccce21: xor r10, r11
    r10 = t23;

    // 0x141ccce2e: mov r9, rbx
    r9 = v3365;

    // 0x141ccce31: xor r9, rdx
    r9 = t24;

    // 0x141ccce34: imul r9, rdx
    r9 = t25;

    // 0x141ccce38: mov rcx, r9
    rcx = v3441;

    // 0x141ccce3b: shr rcx, 0x3c
    rcx = t26;

    // 0x141ccce3f: mov r11, r9
    r11 = v3441;

    // 0x141ccce42: shr r11, 0x20
    r11 = t27;

    // 0x141ccce46: shr r11, cl
    r11 = t28;

    // 0x141ccce49: xor r11, r9
    r11 = t29;

    // 0x141ccce4c: imul r11, rdx
    r11 = t30;

    // 0x141ccce50: xor r11, rax
    r11 = t31;

    // 0x141ccce5d: xor rcx, r11
    rcx = t32;

    // 0x141ccce60: xor rdi, rax
    rdi = t33;

    // 0x141ccce74: add r9, rdi
    r9 = t34;

    // 0x141ccce79: or rcx, r10
    rcx = t35;

    // 0x141ccce7c: sete dl
    rdx = t36;

    // 0x141ccce89: mov r11, rbx
    r11 = v3365;

    // 0x141ccce8c: mov r15, rbx
    r15 = v3365;

    // 0x141ccce8f: xor r11, r10
    r11 = t37;

    // 0x141ccce92: imul r11, r10
    r11 = t38;

    // 0x141ccce96: mov rcx, r11
    rcx = v3554;

    // 0x141ccce99: shr rcx, 0x3c
    rcx = t39;

    // 0x141ccce9d: mov rbx, r11
    rbx = v3554;

    // 0x141cccea0: shr rbx, 0x20
    rbx = t40;

    // 0x141cccea4: shr rbx, cl
    rbx = t41;

    // 0x141cccea7: xor rbx, r11
    rbx = t42;

    // 0x141ccceaa: imul rbx, r10
    rbx = t43;

    // 0x141ccceae: xor rbx, rax
    rbx = t44;

    // 0x141cccec3: sete al
    rax = t45;

    // 0x141cccec6: and eax, edx
    rax = t46;

    // 0x141cccec8: mov rdi, rax
    rdi = v3616;

    // 0x141ccced9: mov rax, r15
    rax = v3545;

    // 0x141cccedc: xor rax, r10
    rax = t47;

    // 0x141cccedf: imul rax, r10
    rax = t48;

    // 0x141cccee3: mov rcx, rax
    rcx = v3647;

    // 0x141cccee6: shr rcx, 0x3c
    rcx = t49;

    // 0x141ccceea: mov rdx, rax
    rdx = v3647;

    // 0x141ccceed: shr rdx, 0x20
    rdx = t50;

    // 0x141cccef1: shr rdx, cl
    rdx = t51;

    // 0x141cccef4: xor rdx, rax
    rdx = t52;

    // 0x141cccf01: mov rbx, r15
    rbx = v3545;

    // 0x141cccf04: xor rbx, r11
    rbx = t53;

    // 0x141cccf07: imul rbx, r11
    rbx = t54;

    // 0x141cccf0b: mov rcx, rbx
    rcx = v3694;

    // 0x141cccf0e: shr rcx, 0x3c
    rcx = t55;

    // 0x141cccf12: mov rax, rbx
    rax = v3694;

    // 0x141cccf15: shr rax, 0x20
    rax = t56;

    // 0x141cccf19: shr rax, cl
    rax = t57;

    // 0x141cccf1c: imul rdx, r10
    rdx = t58;

    // 0x141cccf20: xor rax, rbx
    rax = t59;

    // 0x141cccf23: imul rax, r11
    rax = t60;

    // 0x141cccf27: xor rdx, rax
    rdx = t61;

    // 0x141cccf34: mov r11, r15
    r11 = v3545;

    // 0x141cccf37: xor r11, r10
    r11 = t62;

    // 0x141cccf3a: imul r11, r10
    r11 = t63;

    // 0x141cccf3e: mov rcx, r11
    rcx = v3756;

    // 0x141cccf41: shr rcx, 0x3c
    rcx = t64;

    // 0x141cccf45: mov rbx, r11
    rbx = v3756;

    // 0x141cccf48: shr rbx, 0x20
    rbx = t65;

    // 0x141cccf4c: shr rbx, cl
    rbx = t66;

    // 0x141cccf59: xor rcx, rdx
    rcx = t67;

    // 0x141cccf5c: xor rbx, r11
    rbx = t68;

    // 0x141cccf5f: imul rbx, r10
    rbx = t69;

    // 0x141cccf63: xor rbx, rax
    rbx = t70;

    // 0x141cccf70: xor rdx, rbx
    rdx = t71;

    // 0x141cccf73: imul r9, rdi
    r9 = t72;

    // 0x141cccf8b: sub r11, r9
    r11 = t73;

    // 0x141cccf8e: imul r11, rdi
    r11 = v3847;

    // 0x141cccf92: or rdx, rcx
    rdx = t74;

    // 0x141cccf95: sete dl
    rdx = t75;

    // 0x141cccfa2: mov rbx, r15
    rbx = v3545;

    // 0x141cccfa9: xor rbx, r10
    rbx = t76;

    // 0x141cccfac: imul rbx, r10
    rbx = t77;

    // 0x141cccfb0: mov rcx, rbx
    rcx = v3890;

    // 0x141cccfb3: shr rcx, 0x3c
    rcx = t78;

    // 0x141cccfb7: mov r13, rbx
    r13 = v3890;

    // 0x141cccfba: shr r13, 0x20
    r13 = t79;

    // 0x141cccfbe: shr r13, cl
    r13 = t80;

    // 0x141cccfc1: xor r13, rbx
    r13 = t81;

    // 0x141cccfc4: imul r13, r10
    r13 = t82;

    // 0x141cccfc8: and r8b, dl
    r8 = t83;

    // 0x141cccfcb: xor r13, rax
    r13 = t84;

    // 0x141cccfdd: sete dl
    rdx = t85;

    // 0x141cccfe0: mov rdi, rdx
    rdi = v3961;

    // 0x141cccfe3: movzx edx, r8b
    rdx = t86;

    // 0x141cccff1: mov r10, r15
    r10 = v3545;

    // 0x141cccff4: xor r10, r8
    r10 = t87;

    // 0x141cccff7: imul r10, r8
    r10 = t88;

    // 0x141cccffb: mov rcx, r10
    rcx = v3980;

    // 0x141cccffe: shr rcx, 0x3c
    rcx = t89;

    // 0x141ccd002: mov rbx, r10
    rbx = v3980;

    // 0x141ccd005: shr rbx, 0x20
    rbx = t90;

    // 0x141ccd009: shr rbx, cl
    rbx = t91;

    // 0x141ccd00c: and edi, edx
    rdi = t92;

    // 0x141ccd012: xor rbx, r10
    rbx = t93;

    // 0x141ccd015: imul rbx, r8
    rbx = t94;

    // 0x141ccd019: xor rbx, rax
    rbx = t95;

    // 0x141ccd01c: add r11, r9
    r11 = t96;

    // 0x141ccd01f: sub rbx, r11
    rbx = t97;

    // 0x141ccd02c: add r15, rbx
    r15 = t98;

    // 0x141ccd039: mov r9, qword ptr [rbp - 0x20]
    r9 = v3119;

    // 0x141ccd03d: mov rdx, r9
    rdx = v4074;

    // 0x141ccd040: xor rdx, rax
    rdx = t99;

    // 0x141ccd043: imul rdx, rax
    rdx = t100;

    // 0x141ccd047: mov rcx, rdx
    rcx = v4085;

    // 0x141ccd04a: shr rcx, 0x3c
    rcx = t101;

    // 0x141ccd04e: mov r10, rdx
    r10 = v4085;

    // 0x141ccd051: shr r10, 0x20
    r10 = t102;

    // 0x141ccd055: shr r10, cl
    r10 = t103;

    // 0x141ccd058: imul r15, rdi
    r15 = t104;

    // 0x141ccd05c: add r15, r11
    r15 = t105;

    // 0x141ccd05f: xor r10, rdx
    r10 = t106;

    // 0x141ccd062: imul r10, rax
    r10 = t107;

    // 0x141ccd070: mov r8, r9
    r8 = v4074;

    // 0x141ccd073: xor r8, rdx
    r8 = t108;

    // 0x141ccd076: imul r8, rdx
    r8 = t109;

    // 0x141ccd07a: mov rcx, r8
    rcx = v4148;

    // 0x141ccd07d: shr rcx, 0x3c
    rcx = t110;

    // 0x141ccd081: mov rax, r8
    rax = v4148;

    // 0x141ccd084: shr rax, 0x20
    rax = t111;

    // 0x141ccd088: shr rax, cl
    rax = t112;

    // 0x141ccd08b: xor rax, r8
    rax = t113;

    // 0x141ccd08e: imul rax, rdx
    rax = t114;

    // 0x141ccd092: xor rax, r10
    rax = t115;

    // 0x141ccd09f: mov r8, r9
    r8 = v4074;

    // 0x141ccd0a2: xor r8, rdx
    r8 = t116;

    // 0x141ccd0a5: imul r8, rdx
    r8 = t117;

    // 0x141ccd0a9: mov rcx, r8
    rcx = v4206;

    // 0x141ccd0ac: shr rcx, 0x3c
    rcx = t118;

    // 0x141ccd0b0: mov r11, r8
    r11 = v4206;

    // 0x141ccd0b3: shr r11, 0x20
    r11 = t119;

    // 0x141ccd0b7: shr r11, cl
    r11 = t120;

    // 0x141ccd0c4: xor rcx, rax
    rcx = t121;

    // 0x141ccd0c7: xor r11, r8
    r11 = t122;

    // 0x141ccd0ca: imul r11, rdx
    r11 = t123;

    // 0x141ccd0ce: xor r11, r10
    r11 = t124;

    // 0x141ccd0db: xor rdx, r11
    rdx = t125;

    // 0x141ccd0e9: mov r12, r14
    r12 = v2796;

    // 0x141ccd0fd: sub r8, r15
    r8 = t126;

    // 0x141ccd107: imul r8, rax
    r8 = v4308;

    // 0x141ccd10b: or rdx, rcx
    rdx = t127;

    // 0x141ccd112: sete al
    rax = t128;

    // 0x141ccd11f: mov r14, r9
    r14 = v4074;

    // 0x141ccd122: mov r11, r9
    r11 = v4074;

    // 0x141ccd125: xor r11, rdx
    r11 = t129;

    // 0x141ccd128: imul r11, rdx
    r11 = t130;

    // 0x141ccd12c: mov rcx, r11
    rcx = v4366;

    // 0x141ccd12f: shr rcx, 0x3c
    rcx = t131;

    // 0x141ccd133: mov rbx, r11
    rbx = v4366;

    // 0x141ccd136: shr rbx, 0x20
    rbx = t132;

    // 0x141ccd13a: shr rbx, cl
    rbx = t133;

    // 0x141ccd13d: and al, sil
    rax = t134;

    // 0x141ccd140: xor rbx, r11
    rbx = t135;

    // 0x141ccd143: imul rbx, rdx
    rbx = t136;

    // 0x141ccd147: xor rbx, r10
    rbx = t137;

    // 0x141ccd156: xor rdx, rbx
    rdx = t138;

    // 0x141ccd15d: sete cl
    rcx = t139;

    // 0x141ccd160: mov r9, rcx
    r9 = v4447;

    // 0x141ccd16d: mov r11, r14
    r11 = v4355;

    // 0x141ccd170: xor r11, rsi
    r11 = t140;

    // 0x141ccd173: imul r11, rsi
    r11 = t141;

    // 0x141ccd177: mov rcx, r11
    rcx = v4462;

    // 0x141ccd17a: shr rcx, 0x3c
    rcx = t142;

    // 0x141ccd17e: mov rdx, r11
    rdx = v4462;

    // 0x141ccd181: shr rdx, 0x20
    rdx = t143;

    // 0x141ccd185: shr rdx, cl
    rdx = t144;

    // 0x141ccd188: movzx eax, al
    rax = t145;

    // 0x141ccd18b: and r9d, eax
    r9 = t146;

    // 0x141ccd192: xor rdx, r11
    rdx = t147;

    // 0x141ccd195: imul rdx, rsi
    rdx = t148;

    // 0x141ccd199: xor rdx, r10
    rdx = t149;

    // 0x141ccd19c: sub rdx, r15
    rdx = t150;

    // 0x141ccd19f: sub rdx, r8
    rdx = t151;

    // 0x141ccd1ac: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3173;

    // 0x141ccd1b0: mov r10, rdi
    r10 = v4550;

    // 0x141ccd1b3: xor r10, rsi
    r10 = t152;

    // 0x141ccd1b6: imul r10, rsi
    r10 = t153;

    // 0x141ccd1ba: mov rcx, r10
    rcx = v4561;

    // 0x141ccd1bd: shr rcx, 0x3c
    rcx = t154;

    // 0x141ccd1c1: mov rax, r10
    rax = v4561;

    // 0x141ccd1c4: shr rax, 0x20
    rax = t155;

    // 0x141ccd1c8: shr rax, cl
    rax = t156;

    // 0x141ccd1d5: add r13, rdx
    r13 = t157;

    // 0x141ccd1d8: xor rax, r10
    rax = t158;

    // 0x141ccd1db: imul rax, rsi
    rax = t159;

    // 0x141ccd1e9: mov rsi, rdi
    rsi = v4550;

    // 0x141ccd1ec: xor rsi, rdx
    rsi = t160;

    // 0x141ccd1ef: imul rsi, rdx
    rsi = t161;

    // 0x141ccd1f3: mov rcx, rsi
    rcx = v4622;

    // 0x141ccd1f6: shr rcx, 0x3c
    rcx = t162;

    // 0x141ccd1fa: mov r10, rsi
    r10 = v4622;

    // 0x141ccd1fd: shr r10, 0x20
    r10 = t163;

    // 0x141ccd201: shr r10, cl
    r10 = t164;

    // 0x141ccd204: xor r10, rsi
    r10 = t165;

    // 0x141ccd207: imul r10, rdx
    r10 = t166;

    // 0x141ccd20b: xor r10, rax
    r10 = t167;

    // 0x141ccd218: xor rsi, r10
    rsi = t168;

    // 0x141ccd225: mov r10, rdi
    r10 = v4550;

    // 0x141ccd228: xor r10, rdx
    r10 = t169;

    // 0x141ccd22b: imul r10, rdx
    r10 = t170;

    // 0x141ccd22f: mov rcx, r10
    rcx = v4689;

    // 0x141ccd232: shr rcx, 0x3c
    rcx = t171;

    // 0x141ccd236: mov r11, r10
    r11 = v4689;

    // 0x141ccd239: shr r11, 0x20
    r11 = t172;

    // 0x141ccd23d: shr r11, cl
    r11 = t173;

    // 0x141ccd240: xor r11, r10
    r11 = t174;

    // 0x141ccd243: imul r11, rdx
    r11 = t175;

    // 0x141ccd247: xor r11, rax
    r11 = t176;

    // 0x141ccd254: xor rcx, r11
    rcx = t177;

    // 0x141ccd257: imul r13, r9
    r13 = t178;

    // 0x141ccd25e: mov r9, qword ptr [rbp - 0x80]
    r9 = v3015;

    // 0x141ccd265: lea r10, [r8 + r13]
    r10 = t179;

    // 0x141ccd269: add r10, r15
    r10 = t180;

    // 0x141ccd276: sub rdx, r10
    rdx = t181;

    // 0x141ccd285: or rcx, rsi
    rcx = t182;

    // 0x141ccd288: sete bl
    rbx = t183;

    // 0x141ccd295: mov r14, rdi
    r14 = v4550;

    // 0x141ccd298: xor r14, rsi
    r14 = t184;

    // 0x141ccd29b: imul r14, rsi
    r14 = t185;

    // 0x141ccd29f: mov rcx, r14
    rcx = v4817;

    // 0x141ccd2a2: shr rcx, 0x3c
    rcx = t186;

    // 0x141ccd2a6: mov r11, r14
    r11 = v4817;

    // 0x141ccd2a9: shr r11, 0x20
    r11 = t187;

    // 0x141ccd2ad: shr r11, cl
    r11 = t188;

    // 0x141ccd2b3: xor r11, r14
    r11 = t189;

    // 0x141ccd2b6: imul r11, rsi
    r11 = t190;

    // 0x141ccd2ba: xor r11, rax
    r11 = t191;

    // 0x141ccd2cd: sete r12b
    r12 = t192;

    // 0x141ccd2db: xor rdi, r11
    rdi = t193;

    // 0x141ccd2de: imul rdi, r11
    rdi = t194;

    // 0x141ccd2e2: mov rcx, rdi
    rcx = v4899;

    // 0x141ccd2e5: shr rcx, 0x3c
    rcx = t195;

    // 0x141ccd2e9: mov r9, rdi
    r9 = v4899;

    // 0x141ccd2ec: shr r9, 0x20
    r9 = t196;

    // 0x141ccd2f0: shr r9, cl
    r9 = t197;

    // 0x141ccd2f9: xor r9, rdi
    r9 = t198;

    // 0x141ccd2fc: imul r9, r11
    r9 = t199;

    // 0x141ccd300: xor r9, rax
    r9 = t200;

    // 0x141ccd303: mov rax, r9
    rax = v4948;

    // 0x141ccd306: sub rax, r15
    rax = t201;

    // 0x141ccd309: sub rax, r8
    rax = t202;

    // 0x141ccd30c: sub rax, r13
    rax = t203;

    // 0x141ccd30f: sub rax, rdx
    rax = v4973;

    // 0x141ccd31c: add rcx, rax
    rcx = t204;

    // 0x141ccd31f: add r10, qword ptr [rbp - 0x50]
    r10 = t205;

    // 0x141ccd323: add r10, rdx
    r10 = v4999;

    // 0x141ccd330: add r11, r10
    r11 = t206;

    // 0x141ccd337: add r11, rcx
    r11 = v5017;

    // 0x141ccd344: mov r14, qword ptr [rbp - 0x68]
    r14 = v3545;

    // 0x141ccd348: and rcx, r14
    rcx = t207;

    // 0x141ccd34b: add rcx, rcx
    rcx = t208;

    // 0x141ccd358: add rax, r14
    rax = t209;

    // 0x141ccd35b: mov rdx, rax
    rdx = v5058;

    // 0x141ccd35e: sub rax, rcx
    rax = t210;

    // 0x141ccd361: mov r10, qword ptr [rbp - 0x10]
    r10 = v3093;

    // 0x141ccd365: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3160;

    // 0x141ccd36c: sub r10, rbx
    r10 = t211;

    // 0x141ccd36f: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3616;

    // 0x141ccd373: or rcx, qword ptr [rbp - 0x40]
    rcx = t212;

    // 0x141ccd377: or rcx, qword ptr [rbp - 0x30]
    rcx = t213;

    // 0x141ccd37b: imul rcx, r10
    rcx = t214;

    // 0x141ccd37f: mov r13, qword ptr [rbp - 0x18]
    r13 = v4496;

    // 0x141ccd383: or r13, qword ptr [rbp - 0x38]
    r13 = t215;

    // 0x141ccd391: mov rsi, r14
    rsi = v5039;

    // 0x141ccd394: and rsi, r8
    rsi = t216;

    // 0x141ccd397: and rdx, r8
    rdx = t217;

    // 0x141ccd39a: mov rdi, r14
    rdi = v5039;

    // 0x141ccd39d: shr rdi, 0x27
    rdi = t218;

    // 0x141ccd3a1: shr r14, 0x26
    r14 = t219;

    // 0x141ccd3a5: and r14d, 0x771b3b
    r14 = t220;

    // 0x141ccd3af: adc edi, 0
    rdi = t221;

    // 0x141ccd3b2: and rax, r8
    rax = t222;

    // 0x141ccd3b8: sbb edi, r14d
    rdi = t223;

    // 0x141ccd3bb: add edi, 0x3b8d9d
    rdi = t224;

    // 0x141ccd3c1: shl rdi, 0x27
    rdi = t225;

    // 0x141ccd3c5: sub rax, rbx
    rax = t226;

    // 0x141ccd3c8: add rax, rdi
    rax = t227;

    // 0x141ccd3cb: lea rdx, [rcx + rbx]
    rdx = t228;

    // 0x141ccd3cf: sub rax, rcx
    rax = t229;

    // 0x141ccd3d2: mov rsi, r10
    rsi = v5080;

    // 0x141ccd3d5: sub rsi, rcx
    rsi = t230;

    // 0x141ccd3d8: imul rax, r13
    rax = t231;

    // 0x141ccd3dc: add rdx, rax
    rdx = t232;

    // 0x141ccd3df: sub rsi, rax
    rsi = t233;

    // 0x141ccd3e2: mov r14, r12
    r14 = v4930;

    // 0x141ccd3e5: mov r10, qword ptr [rbp - 0x58]
    r10 = v4780;

    // 0x141ccd3e9: or r14, r10
    r14 = v5274;

    // 0x141ccd3f0: add rsi, rdx
    rsi = v5256;

    // 0x141ccd401: mov rax, qword ptr [rbp - 0x98]
    rax = v3147;

    // 0x141ccd419: mov rsi, rax
    rsi = v5317;

    // 0x141ccd41f: mov rdi, rax
    rdi = v5328;

    // 0x141ccd42e: mov rax, rcx
    rax = v5310;

    // 0x141ccd434: add rax, rdi
    rax = v5333;

    // 0x141ccd443: mov rsi, rax
    rsi = v5352;

    // 0x141ccd449: add rsi, rsi
    rsi = v5372;

    // 0x141ccd44c: add rcx, rax
    rcx = v5368;

    // 0x141ccd44f: mov rdi, rcx
    rdi = v5387;

    // 0x141ccd452: sub rcx, rsi
    rcx = v5387;

    // 0x141ccd458: mov rsi, rax
    rsi = v5352;

    // 0x141ccd464: mov rsi, rax
    rsi = v5352;

    // 0x141ccd4a8: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4429;

    // 0x141ccd4ac: or rdi, qword ptr [rbp - 0x78]
    rdi = t234;

    // 0x141ccd4b0: mov r15, qword ptr [rbp - 0xa0]
    r15 = v2673;

    // 0x141ccd4ba: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5287;

    // 0x141ccd4c2: setne bl
    rbx = t235;

    // 0x141ccd4c5: or bl, sil
    rbx = t235;

    // 0x141ccd4c8: and bl, al
    rbx = t236;

    // 0x141ccd4ca: movzx eax, bl
    rax = t237;

    // 0x141ccd4cd: or rax, r14
    rax = v5615;

    // 0x141ccd4d0: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3106;

    // 0x141ccd4d7: sub rsi, rdx
    rsi = t238;

    // 0x141ccd4da: imul rsi, rax
    rsi = t239;

    // 0x141ccd4de: add rsi, rdx
    rsi = t240;

    // 0x141ccd4ef: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2794;

    // 0x141ccd510: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2796;

    // 0x141ccd517: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2792;

    // 0x141ccd524: imul rsi, rax
    rsi = t241;

    // 0x141ccd52b: add rsi, rdi
    rsi = t242;

    // 0x141ccd532: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2815;

    // 0x141ccd539: or rsi, rcx
    rsi = v5546;

    // 0x141ccd53c: or rsi, r10
    rsi = v5274;

    // 0x141ccd53f: mov r10, qword ptr [rbp - 0x30]
    r10 = v4010;

    // 0x141ccd543: or rsi, r10
    rsi = v5755;

    // 0x141ccd546: or rsi, r12
    rsi = v5757;

    // 0x141ccd549: or rsi, r13
    rsi = t243;

    // 0x141ccd556: imul rcx, rsi
    rcx = t244;

    // 0x141ccd564: add rsi, rcx
    rsi = t245;

    // 0x141ccd567: imul rsi, qword ptr [rbp - 0x20]
    rsi = t246;

    // 0x141ccd570: add rdx, qword ptr [rbp - 0x28]
    rdx = t247;

    // 0x141ccd574: sub rdx, r8
    rdx = t248;

    // 0x141ccd577: imul rdx, rax
    rdx = t249;

    // 0x141ccd57b: add rdx, rdi
    rdx = t250;

    // 0x141ccd59c: mov r8, qword ptr [rbp - 0x88]
    r8 = v3497;

    // 0x141ccd5a3: sub rcx, r8
    rcx = t251;

    // 0x141ccd5a6: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3827;

    // 0x141ccd5aa: imul rcx, rdi
    rcx = v5861;

    // 0x141ccd5ae: sub rax, r8
    rax = t252;

    // 0x141ccd5b1: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3068;

    // 0x141ccd5b5: sub rax, rcx
    rax = t253;

    // 0x141ccd5b8: sub rax, rsi
    rax = t254;

    // 0x141ccd5c5: add rdx, rax
    rdx = t255;

    // 0x141ccd5c8: add r8, rsi
    r8 = t256;

    // 0x141ccd5cb: add r8, rcx
    r8 = t257;

    // 0x141ccd5d8: add rax, r8
    rax = t258;

    // 0x141ccd5df: add rax, rdx
    rax = v5929;

    // 0x141ccd5f3: add rax, r9
    rax = t259;

    // 0x141ccd5fa: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3134;

    // 0x141ccd611: add rcx, rax
    rcx = v5986;

    // 0x141ccd625: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3616;

    // 0x141ccd629: imul rax, rcx
    rax = t260;

    // 0x141ccd637: imul rdx, rcx
    rdx = t261;

    // 0x141ccd645: add rcx, rdx
    rcx = t262;

    // 0x141ccd648: imul rcx, rdi
    rcx = v6029;

    // 0x141ccd64c: sub rdx, rcx
    rdx = t263;

    // 0x141ccd659: add rsi, rdx
    rsi = t264;

    // 0x141ccd65c: imul rsi, r10
    rsi = t265;

    // 0x141ccd660: sub rdx, rsi
    rdx = t266;

    // 0x141ccd66d: add rdi, rdx
    rdi = t267;

    // 0x141ccd670: imul rdi, qword ptr [rbp - 0x38]
    rdi = v6073;

    // 0x141ccd675: sub rdx, rdi
    rdx = t268;

    // 0x141ccd682: add r8, rdx
    r8 = t269;

    // 0x141ccd685: imul r8, qword ptr [rbp - 0x18]
    r8 = t270;

    // 0x141ccd68a: sub rdx, r8
    rdx = t271;

    // 0x141ccd697: add r9, rdx
    r9 = t272;

    // 0x141ccd69e: add rax, rbx
    rax = t273;

    // 0x141ccd6a1: add rax, rcx
    rax = t274;

    // 0x141ccd6a4: add rax, rsi
    rax = t275;

    // 0x141ccd6a7: add rax, rdi
    rax = t276;

    // 0x141ccd6aa: add rax, r8
    rax = t277;

    // 0x141ccd6ad: add rax, r9
    rax = v6161;

    // 0x141ccd6ba: add rcx, rax
    rcx = t278;

    // 0x141ccd6bd: add rcx, r11
    rcx = t279;

    // 0x141ccd6c0: mov r12, r15
    r12 = v5571;

    // 0x141ccd6ca: pop rbp
    rbp = v2057;

    // 0x14044f8a9: mov rsp, r12
    rsp = v6195;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5584;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5638;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5720;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5794;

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
    rax = v2406;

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
    rdx = v5829;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401dd067: mov rsi, rdx
    rsi = v6279;

    // 0x1401dd06a: mov rax, rcx
    rax = v6223;

    // 0x1401dd06d: movabs rdx, 0x880d4583bb1a7cf7
    rdx = 0x880d4583bb1a7cf7;

    // 0x1401dd077: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x1401dd081: mov r10, rcx
    r10 = v6223;

    // 0x1401dd084: imul r10, r9
    r10 = t280;

    // 0x1401dd088: mov rbx, r10
    rbx = v6367;

    // 0x1401dd08b: shr rbx, 0x20
    rbx = t281;

    // 0x1401dd08f: mov rcx, r10
    rcx = v6367;

    // 0x1401dd092: shr rcx, 0x3c
    rcx = t282;

    // 0x1401dd096: shr rbx, cl
    rbx = t283;

    // 0x1401dd099: xor rbx, r10
    rbx = t284;

    // 0x1401dd09c: imul rbx, r9
    rbx = t285;

    // 0x1401dd0a0: xor rbx, rax
    rbx = t286;

    // 0x1401dd0a6: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x1401dd0b9: imul rcx, rbx
    rcx = t287;

    // 0x1401dd0c7: xor rdi, rax
    rdi = t288;

    // 0x1401dd0ca: xor rdi, rcx
    rdi = t289;

    // 0x1401dd0cd: imul rbx, rdx
    rbx = t290;

    // 0x1401dd0d8: sub rax, rbx
    rax = t291;

    // 0x1401dd0db: mov rcx, rdi
    rcx = v6442;

    // 0x1401dd0de: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t292;
    *(uint8_t*)0x7fff001fee4e = t293;
    *(uint8_t*)0x7fff001fee4d = t294;
    *(uint8_t*)0x7fff001fee4c = t295;
    *(uint8_t*)0x7fff001fee4b = t296;
    *(uint8_t*)0x7fff001fee4a = t297;
    *(uint8_t*)0x7fff001fee49 = t298;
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
    *(uint8_t*)0x7fff001fee77 = t299;
    *(uint8_t*)0x7fff001fee76 = t300;
    *(uint8_t*)0x7fff001fee75 = t301;
    *(uint8_t*)0x7fff001fee74 = t302;
    *(uint8_t*)0x7fff001fee73 = t303;
    *(uint8_t*)0x7fff001fee72 = t304;
    *(uint8_t*)0x7fff001fee71 = t305;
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
    *(uint8_t*)0x7fff001fee97 = t306;
    *(uint8_t*)0x7fff001fee96 = t307;
    *(uint8_t*)0x7fff001fee95 = t308;
    *(uint8_t*)0x7fff001fee94 = t309;
    *(uint8_t*)0x7fff001fee93 = t310;
    *(uint8_t*)0x7fff001fee92 = t311;
    *(uint8_t*)0x7fff001fee91 = t312;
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
    *(uint8_t*)0x7fff001feecf = t313;
    *(uint8_t*)0x7fff001feece = t314;
    *(uint8_t*)0x7fff001feecd = t315;
    *(uint8_t*)0x7fff001feecc = t316;
    *(uint8_t*)0x7fff001feecb = t317;
    *(uint8_t*)0x7fff001feeca = t318;
    *(uint8_t*)0x7fff001feec9 = t319;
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
    *(uint8_t*)0x7fff001fee27 = t320;
    *(uint8_t*)0x7fff001fee26 = t321;
    *(uint8_t*)0x7fff001fee25 = t322;
    *(uint8_t*)0x7fff001fee24 = t323;
    *(uint8_t*)0x7fff001fee23 = t324;
    *(uint8_t*)0x7fff001fee22 = t325;
    *(uint8_t*)0x7fff001fee21 = t326;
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
    *(uint8_t*)0x7fff001fef2f = t327;
    *(uint8_t*)0x7fff001fef2e = t328;
    *(uint8_t*)0x7fff001fef2d = t329;
    *(uint8_t*)0x7fff001fef2c = t330;
    *(uint8_t*)0x7fff001fef2b = t331;
    *(uint8_t*)0x7fff001fef2a = t332;
    *(uint8_t*)0x7fff001fef29 = t333;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t334;
    *(uint8_t*)0x7fff001fef3e = t335;
    *(uint8_t*)0x7fff001fef3d = t336;
    *(uint8_t*)0x7fff001fef3c = t337;
    *(uint8_t*)0x7fff001fef3b = t338;
    *(uint8_t*)0x7fff001fef3a = t339;
    *(uint8_t*)0x7fff001fef39 = t340;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t341;
    *(uint8_t*)0x7fff001fef46 = t342;
    *(uint8_t*)0x7fff001fef45 = t343;
    *(uint8_t*)0x7fff001fef44 = t344;
    *(uint8_t*)0x7fff001fef43 = t345;
    *(uint8_t*)0x7fff001fef42 = t346;
    *(uint8_t*)0x7fff001fef41 = t347;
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
    *(uint8_t*)0x7fff001fef67 = t348;
    *(uint8_t*)0x7fff001fef66 = t349;
    *(uint8_t*)0x7fff001fef65 = t350;
    *(uint8_t*)0x7fff001fef64 = t351;
    *(uint8_t*)0x7fff001fef63 = t352;
    *(uint8_t*)0x7fff001fef62 = t353;
    *(uint8_t*)0x7fff001fef61 = t354;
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
    *(uint8_t*)0x7fff001fef97 = t355;
    *(uint8_t*)0x7fff001fef96 = t356;
    *(uint8_t*)0x7fff001fef95 = t357;
    *(uint8_t*)0x7fff001fef94 = t358;
    *(uint8_t*)0x7fff001fef93 = t359;
    *(uint8_t*)0x7fff001fef92 = t360;
    *(uint8_t*)0x7fff001fef91 = t361;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t362;
    *(uint8_t*)0x7fff001fef9e = t363;
    *(uint8_t*)0x7fff001fef9d = t364;
    *(uint8_t*)0x7fff001fef9c = t365;
    *(uint8_t*)0x7fff001fef9b = t366;
    *(uint8_t*)0x7fff001fef9a = t367;
    *(uint8_t*)0x7fff001fef99 = t368;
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
    *(uint8_t*)0x7fff001fefb7 = t369;
    *(uint8_t*)0x7fff001fefb6 = t370;
    *(uint8_t*)0x7fff001fefb5 = t371;
    *(uint8_t*)0x7fff001fefb4 = t372;
    *(uint8_t*)0x7fff001fefb3 = t373;
    *(uint8_t*)0x7fff001fefb2 = t374;
    *(uint8_t*)0x7fff001fefb1 = t375;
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

    // 0x140405917: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14295966d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14295967e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141cccbdd: push rbp
    *(uint8_t*)0x7fff001fee37 = t348;
    *(uint8_t*)0x7fff001fee36 = t349;
    *(uint8_t*)0x7fff001fee35 = t350;
    *(uint8_t*)0x7fff001fee34 = t351;
    *(uint8_t*)0x7fff001fee33 = t352;
    *(uint8_t*)0x7fff001fee32 = t353;
    *(uint8_t*)0x7fff001fee31 = t354;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141cccc09: cmp r14, rax
    *(bytes<0>*)<sym> = 0x20d7a89b6c254ee3;

    // 0x141cccc0f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2815;

    // 0x141cccc23: cmp r14, rax
    *(bytes<0>*)<sym> = 0x20d7a89b6c254ee4;

    // 0x141cccc37: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x141cccc52: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v2794;

    // 0x141cccc7a: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x188703e4774866c7;

    // 0x141cccc7d: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141cccc8d: cmp r14, r9
    *(bytes<0>*)<sym> = 0x188703e4774866c8;

    // 0x141ccccc5: cmp r14, r9
    *(bytes<0>*)<sym> = 0xc2ec77b11fd640a8;

    // 0x141cccccc: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3015;

    // 0x141cccce3: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0xe7;
    *(uint8_t*)0x7fff001fede6 = 0x47;
    *(uint8_t*)0x7fff001fede5 = 0xf3;
    *(uint8_t*)0x7fff001fede4 = 0x3b;
    *(uint8_t*)0x7fff001fede3 = 0x65;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0x7e;
    *(uint64_t*)0x7fff001fede0 = v3068;

    // 0x141ccccf3: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t376;
    *(uint8_t*)0x7fff001fee26 = t377;
    *(uint8_t*)0x7fff001fee25 = t378;
    *(uint8_t*)0x7fff001fee24 = t379;
    *(uint8_t*)0x7fff001fee23 = t380;
    *(uint8_t*)0x7fff001fee22 = t381;
    *(uint8_t*)0x7fff001fee21 = t382;
    *(uint64_t*)0x7fff001fee20 = v3093;

    // 0x141ccccfc: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t383;
    *(uint8_t*)0x7fff001fed8e = t384;
    *(uint8_t*)0x7fff001fed8d = t385;
    *(uint8_t*)0x7fff001fed8c = t386;
    *(uint8_t*)0x7fff001fed8b = t387;
    *(uint8_t*)0x7fff001fed8a = t388;
    *(uint8_t*)0x7fff001fed89 = t389;
    *(uint64_t*)0x7fff001fed88 = v3106;

    // 0x141cccd08: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t390;
    *(uint8_t*)0x7fff001fee16 = t391;
    *(uint8_t*)0x7fff001fee15 = t392;
    *(uint8_t*)0x7fff001fee14 = t393;
    *(uint8_t*)0x7fff001fee13 = t394;
    *(uint8_t*)0x7fff001fee12 = t395;
    *(uint8_t*)0x7fff001fee11 = t396;
    *(uint64_t*)0x7fff001fee10 = v3119;

    // 0x141cccd1c: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3134;

    // 0x141cccd2b: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3147;

    // 0x141cccd3a: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t397;
    *(uint8_t*)0x7fff001feda6 = t398;
    *(uint8_t*)0x7fff001feda5 = t399;
    *(uint8_t*)0x7fff001feda4 = t400;
    *(uint8_t*)0x7fff001feda3 = t401;
    *(uint8_t*)0x7fff001feda2 = t402;
    *(uint8_t*)0x7fff001feda1 = t403;
    *(uint64_t*)0x7fff001feda0 = v3160;

    // 0x141cccd49: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t404;
    *(uint8_t*)0x7fff001fee0e = t405;
    *(uint8_t*)0x7fff001fee0d = t406;
    *(uint8_t*)0x7fff001fee0c = t407;
    *(uint8_t*)0x7fff001fee0b = t408;
    *(uint8_t*)0x7fff001fee0a = t409;
    *(uint8_t*)0x7fff001fee09 = t410;
    *(uint64_t*)0x7fff001fee08 = v3173;

    // 0x141cccd82: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1d;
    *(uint8_t*)0x7fff001ff009 = 0xd0;
    *(uint64_t*)0x7fff001ff008 = v3227;

    // 0x141cccda1: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x141ccce63: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t411;
    *(uint8_t*)0x7fff001fedae = t412;
    *(uint8_t*)0x7fff001fedad = t413;
    *(uint8_t*)0x7fff001fedac = t414;
    *(uint8_t*)0x7fff001fedab = t415;
    *(uint8_t*)0x7fff001fedaa = t416;
    *(uint8_t*)0x7fff001feda9 = t417;
    *(uint64_t*)0x7fff001feda8 = v3497;

    // 0x141cccebb: cmp rbx, rax
    *(bytes<0>*)<sym> = t418;

    // 0x141cccec6: and eax, edx
    *(bytes<0>*)<sym> = t419;

    // 0x141cccecb: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t420;
    *(uint8_t*)0x7fff001fedee = t421;
    *(uint8_t*)0x7fff001feded = t422;
    *(uint8_t*)0x7fff001fedec = t423;
    *(uint8_t*)0x7fff001fedeb = t424;
    *(uint8_t*)0x7fff001fedea = t425;
    *(uint8_t*)0x7fff001fede9 = t426;
    *(uint64_t*)0x7fff001fede8 = v3616;

    // 0x141cccf7d: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3827;

    // 0x141cccfa5: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t427;
    *(uint8_t*)0x7fff001fedce = t428;
    *(uint8_t*)0x7fff001fedcd = t429;
    *(uint8_t*)0x7fff001fedcc = t430;
    *(uint8_t*)0x7fff001fedcb = t431;
    *(uint8_t*)0x7fff001fedca = t432;
    *(uint8_t*)0x7fff001fedc9 = t433;
    *(uint64_t*)0x7fff001fedc8 = v3545;

    // 0x141cccfda: cmp r13, rcx
    *(bytes<0>*)<sym> = t434;

    // 0x141cccfe3: movzx edx, r8b
    *(bytes<0>*)<sym> = t435;
    *(bytes<0>*)<sym> = t436;

    // 0x141ccd00c: and edi, edx
    *(bytes<0>*)<sym> = t437;

    // 0x141ccd00e: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t438;
    *(uint8_t*)0x7fff001fee06 = t439;
    *(uint8_t*)0x7fff001fee05 = t440;
    *(uint8_t*)0x7fff001fee04 = t441;
    *(uint8_t*)0x7fff001fee03 = t442;
    *(uint8_t*)0x7fff001fee02 = t443;
    *(uint8_t*)0x7fff001fee01 = t444;
    *(uint64_t*)0x7fff001fee00 = v4010;

    // 0x141ccd0e3: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x60;

    // 0x141ccd0ec: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x7e;
    *(uint8_t*)0x7fff001fedd6 = 0xad;
    *(uint8_t*)0x7fff001fedd5 = 0x8c;
    *(uint8_t*)0x7fff001fedd4 = 0x73;
    *(uint8_t*)0x7fff001fedd3 = 0x25;
    *(uint8_t*)0x7fff001fedd2 = 0xca;
    *(uint8_t*)0x7fff001fedd1 = 0x67;
    *(uint64_t*)0x7fff001fedd0 = v2796;

    // 0x141ccd103: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4316;

    // 0x141ccd10e: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t445;
    *(uint8_t*)0x7fff001fedbe = t446;
    *(uint8_t*)0x7fff001fedbd = t447;
    *(uint8_t*)0x7fff001fedbc = t448;
    *(uint8_t*)0x7fff001fedbb = t449;
    *(uint8_t*)0x7fff001fedba = t450;
    *(uint8_t*)0x7fff001fedb9 = t451;
    *(uint64_t*)0x7fff001fedb8 = v4333;

    // 0x141ccd159: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t452;
    *(uint8_t*)0x7fff001fedc6 = t453;
    *(uint8_t*)0x7fff001fedc5 = t454;
    *(uint8_t*)0x7fff001fedc4 = t455;
    *(uint8_t*)0x7fff001fedc3 = t456;
    *(uint8_t*)0x7fff001fedc2 = t457;
    *(uint8_t*)0x7fff001fedc1 = t458;
    *(uint64_t*)0x7fff001fedc0 = v4429;

    // 0x141ccd188: movzx eax, al
    *(bytes<0>*)<sym> = t459;
    *(bytes<0>*)<sym> = t460;

    // 0x141ccd18b: and r9d, eax
    *(bytes<0>*)<sym> = t461;

    // 0x141ccd18e: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t462;
    *(uint8_t*)0x7fff001fee1e = t463;
    *(uint8_t*)0x7fff001fee1d = t464;
    *(uint8_t*)0x7fff001fee1c = t465;
    *(uint8_t*)0x7fff001fee1b = t466;
    *(uint8_t*)0x7fff001fee1a = t467;
    *(uint8_t*)0x7fff001fee19 = t468;
    *(uint64_t*)0x7fff001fee18 = v4496;

    // 0x141ccd27d: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4780;

    // 0x141ccd2ca: cmp r11, rcx
    *(bytes<0>*)<sym> = t469;

    // 0x141ccd3a5: and r14d, 0x771b3b
    *(bytes<0>*)<sym> = t470;

    // 0x141ccd3ac: cmp rdx, rsi
    *(bytes<0>*)<sym> = t471;

    // 0x141ccd3af: adc edi, 0
    *(bytes<0>*)<sym> = t472;

    // 0x141ccd3b5: cmp rdx, rax
    *(bytes<0>*)<sym> = t473;

    // 0x141ccd3b8: sbb edi, r14d
    *(bytes<0>*)<sym> = t474;

    // 0x141ccd3bb: add edi, 0x3b8d9d
    *(bytes<0>*)<sym> = t475;

    // 0x141ccd3f3: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t476;
    *(uint8_t*)0x7fff001fee26 = t477;
    *(uint8_t*)0x7fff001fee25 = t478;
    *(uint8_t*)0x7fff001fee24 = t479;
    *(uint8_t*)0x7fff001fee23 = t480;
    *(uint8_t*)0x7fff001fee22 = t481;
    *(uint8_t*)0x7fff001fee21 = t482;
    *(uint64_t*)0x7fff001fee20 = v5287;

    // 0x141ccd47b: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ccd483: cmp rdi, rsi
    *(bytes<0>*)<sym> = v5444;

    // 0x141ccd4b7: mov qword ptr [r15], r11
    *(uint8_t*)0x7fff001fee47 = t483;
    *(uint8_t*)0x7fff001fee46 = t484;
    *(uint8_t*)0x7fff001fee45 = t485;
    *(uint8_t*)0x7fff001fee44 = t486;
    *(uint8_t*)0x7fff001fee43 = t487;
    *(uint8_t*)0x7fff001fee42 = t488;
    *(uint8_t*)0x7fff001fee41 = t489;
    *(uint64_t*)0x7fff001fee40 = v5029;

    // 0x141ccd4be: mov qword ptr [r15 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t490;
    *(uint8_t*)0x7fff001fee4e = t491;
    *(uint8_t*)0x7fff001fee4d = t492;
    *(uint8_t*)0x7fff001fee4c = t493;
    *(uint8_t*)0x7fff001fee4b = t494;
    *(uint8_t*)0x7fff001fee4a = t495;
    *(uint8_t*)0x7fff001fee49 = t496;
    *(uint64_t*)0x7fff001fee48 = v5584;

    // 0x141ccd4ca: movzx eax, bl
    *(bytes<0>*)<sym> = t497;
    *(bytes<0>*)<sym> = t498;

    // 0x141ccd4e1: mov qword ptr [r15 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t499;
    *(uint8_t*)0x7fff001fee76 = t500;
    *(uint8_t*)0x7fff001fee75 = t501;
    *(uint8_t*)0x7fff001fee74 = t502;
    *(uint8_t*)0x7fff001fee73 = t503;
    *(uint8_t*)0x7fff001fee72 = t504;
    *(uint8_t*)0x7fff001fee71 = t505;
    *(uint64_t*)0x7fff001fee70 = v5638;

    // 0x141ccd52e: mov qword ptr [r15 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t506;
    *(uint8_t*)0x7fff001fee8e = t507;
    *(uint8_t*)0x7fff001fee8d = t508;
    *(uint8_t*)0x7fff001fee8c = t509;
    *(uint8_t*)0x7fff001fee8b = t510;
    *(uint8_t*)0x7fff001fee8a = t511;
    *(uint8_t*)0x7fff001fee89 = t512;
    *(uint64_t*)0x7fff001fee88 = v5720;

    // 0x141ccd56c: mov qword ptr [r15 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t513;
    *(uint8_t*)0x7fff001fee96 = t514;
    *(uint8_t*)0x7fff001fee95 = t515;
    *(uint8_t*)0x7fff001fee94 = t516;
    *(uint8_t*)0x7fff001fee93 = t517;
    *(uint8_t*)0x7fff001fee92 = t518;
    *(uint8_t*)0x7fff001fee91 = t519;
    *(uint64_t*)0x7fff001fee90 = v5794;

    // 0x141ccd57e: mov qword ptr [r15 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t520;
    *(uint8_t*)0x7fff001fefb6 = t521;
    *(uint8_t*)0x7fff001fefb5 = t522;
    *(uint8_t*)0x7fff001fefb4 = t523;
    *(uint8_t*)0x7fff001fefb3 = t524;
    *(uint8_t*)0x7fff001fefb2 = t525;
    *(uint8_t*)0x7fff001fefb1 = t526;
    *(uint64_t*)0x7fff001fefb0 = v5829;

    // 0x141ccd5e2: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t527;
    *(uint8_t*)0x7fff001fefde = t528;
    *(uint8_t*)0x7fff001fefdd = t529;
    *(uint8_t*)0x7fff001fefdc = t530;
    *(uint8_t*)0x7fff001fefdb = t531;
    *(uint8_t*)0x7fff001fefda = t532;
    *(uint8_t*)0x7fff001fefd9 = t533;
    *(uint64_t*)0x7fff001fefd8 = v5941;

    // 0x141ccd614: mov qword ptr [r15 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v5994;

    // 0x14044f8ac: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xf8;
    *(uint64_t*)0x7fff001fee38 = 0x14044f8b1;

    // 0x14044f8b9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xf8;
    *(uint64_t*)0x7fff001feff8 = 0x14044f8bd;

    // 0x1401dd05e: push r14
    *(uint8_t*)0x7fff001feff7 = t534;
    *(uint8_t*)0x7fff001feff6 = t535;
    *(uint8_t*)0x7fff001feff5 = t536;
    *(uint8_t*)0x7fff001feff4 = t537;
    *(uint8_t*)0x7fff001feff3 = t538;
    *(uint8_t*)0x7fff001feff2 = t539;
    *(uint8_t*)0x7fff001feff1 = t540;
    *(uint64_t*)0x7fff001feff0 = v6235;

    // 0x1401dd060: push rsi
    *(uint8_t*)0x7fff001fefef = t541;
    *(uint8_t*)0x7fff001fefee = t542;
    *(uint8_t*)0x7fff001fefed = t543;
    *(uint8_t*)0x7fff001fefec = t544;
    *(uint8_t*)0x7fff001fefeb = t545;
    *(uint8_t*)0x7fff001fefea = t546;
    *(uint8_t*)0x7fff001fefe9 = t547;
    *(uint64_t*)0x7fff001fefe8 = v6243;

    // 0x1401dd061: push rdi
    *(uint8_t*)0x7fff001fefe7 = t548;
    *(uint8_t*)0x7fff001fefe6 = t549;
    *(uint8_t*)0x7fff001fefe5 = t550;
    *(uint8_t*)0x7fff001fefe4 = t551;
    *(uint8_t*)0x7fff001fefe3 = t552;
    *(uint8_t*)0x7fff001fefe2 = t553;
    *(uint8_t*)0x7fff001fefe1 = t554;
    *(uint64_t*)0x7fff001fefe0 = v6275;

    // 0x1401dd062: push rbx
    *(uint8_t*)0x7fff001fefdf = t555;
    *(uint8_t*)0x7fff001fefde = t556;
    *(uint8_t*)0x7fff001fefdd = t557;
    *(uint8_t*)0x7fff001fefdc = t558;
    *(uint8_t*)0x7fff001fefdb = t559;
    *(uint8_t*)0x7fff001fefda = t560;
    *(uint8_t*)0x7fff001fefd9 = t561;
    *(uint64_t*)0x7fff001fefd8 = v6273;

    // 0x1401dd0a3: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff067 = t562;
    *(uint8_t*)0x7fff001ff066 = t563;
    *(uint8_t*)0x7fff001ff065 = t564;
    *(uint8_t*)0x7fff001ff064 = t565;
    *(uint8_t*)0x7fff001ff063 = t566;
    *(uint8_t*)0x7fff001ff062 = t567;
    *(uint8_t*)0x7fff001ff061 = t568;
    *(uint64_t*)0x7fff001ff060 = v6229;

    // 0x1401dd0de: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1d;
    *(uint8_t*)0x7fff001fefa9 = 0xd0;
    *(uint64_t*)0x7fff001fefa8 = 0x1401dd0e0;

    // 0xb20ade8593b4024a: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t569;
    *(uint8_t*)0xb20ade8593b4024a = t569;

    // 0xb20ade8593b4024c: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t570;
    *(uint8_t*)0xb20ade8593b4024a = t570;

    // 0xb20ade8593b4024e: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t571;
    *(uint8_t*)0xb20ade8593b4024a = t571;

    // 0xb20ade8593b40250: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t572;
    *(uint8_t*)0xb20ade8593b4024a = t572;

    // 0xb20ade8593b40252: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t573;
    *(uint8_t*)0xb20ade8593b4024a = t573;

    // 0xb20ade8593b40254: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t574;
    *(uint8_t*)0xb20ade8593b4024a = t574;

    // 0xb20ade8593b40256: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t575;
    *(uint8_t*)0xb20ade8593b4024a = t575;

    // 0xb20ade8593b40258: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t576;
    *(uint8_t*)0xb20ade8593b4024a = t576;

    // 0xb20ade8593b4025a: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t577;
    *(uint8_t*)0xb20ade8593b4024a = t577;

    // 0xb20ade8593b4025c: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t578;
    *(uint8_t*)0xb20ade8593b4024a = t578;

    // 0xb20ade8593b4025e: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t579;
    *(uint8_t*)0xb20ade8593b4024a = t579;

    // 0xb20ade8593b40260: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t580;
    *(uint8_t*)0xb20ade8593b4024a = t580;

    // 0xb20ade8593b40262: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t581;
    *(uint8_t*)0xb20ade8593b4024a = t581;

    // 0xb20ade8593b40264: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t582;
    *(uint8_t*)0xb20ade8593b4024a = t582;

    // 0xb20ade8593b40266: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t583;
    *(uint8_t*)0xb20ade8593b4024a = t583;

    // 0xb20ade8593b40268: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t584;
    *(uint8_t*)0xb20ade8593b4024a = t584;

    // 0xb20ade8593b4026a: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t585;
    *(uint8_t*)0xb20ade8593b4024a = t585;

    // 0xb20ade8593b4026c: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t586;
    *(uint8_t*)0xb20ade8593b4024a = t586;

    // 0xb20ade8593b4026e: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t587;
    *(uint8_t*)0xb20ade8593b4024a = t587;

    // 0xb20ade8593b40270: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t588;
    *(uint8_t*)0xb20ade8593b4024a = t588;

    // 0xb20ade8593b40272: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t589;
    *(uint8_t*)0xb20ade8593b4024a = t589;

    // 0xb20ade8593b40274: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t590;
    *(uint8_t*)0xb20ade8593b4024a = t590;

    // 0xb20ade8593b40276: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t591;
    *(uint8_t*)0xb20ade8593b4024a = t591;

    // 0xb20ade8593b40278: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t592;
    *(uint8_t*)0xb20ade8593b4024a = t592;

    // 0xb20ade8593b4027a: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t593;
    *(uint8_t*)0xb20ade8593b4024a = t593;

    // 0xb20ade8593b4027c: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t594;
    *(uint8_t*)0xb20ade8593b4024a = t594;

    // 0xb20ade8593b4027e: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t595;
    *(uint8_t*)0xb20ade8593b4024a = t595;

    // 0xb20ade8593b40280: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t596;
    *(uint8_t*)0xb20ade8593b4024a = t596;

    // 0xb20ade8593b40282: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t597;
    *(uint8_t*)0xb20ade8593b4024a = t597;

    // 0xb20ade8593b40284: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t598;
    *(uint8_t*)0xb20ade8593b4024a = t598;

    // 0xb20ade8593b40286: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t599;
    *(uint8_t*)0xb20ade8593b4024a = t599;

    // 0xb20ade8593b40288: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t600;
    *(uint8_t*)0xb20ade8593b4024a = t600;

    // 0xb20ade8593b4028a: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t601;
    *(uint8_t*)0xb20ade8593b4024a = t601;

    // 0xb20ade8593b4028c: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t602;
    *(uint8_t*)0xb20ade8593b4024a = t602;

    // 0xb20ade8593b4028e: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t603;
    *(uint8_t*)0xb20ade8593b4024a = t603;

    // 0xb20ade8593b40290: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t604;
    *(uint8_t*)0xb20ade8593b4024a = t604;

    // 0xb20ade8593b40292: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t605;
    *(uint8_t*)0xb20ade8593b4024a = t605;

    // 0xb20ade8593b40294: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t606;
    *(uint8_t*)0xb20ade8593b4024a = t606;

    // 0xb20ade8593b40296: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t607;
    *(uint8_t*)0xb20ade8593b4024a = t607;

    // 0xb20ade8593b40298: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t608;
    *(uint8_t*)0xb20ade8593b4024a = t608;

    // 0xb20ade8593b4029a: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t609;
    *(uint8_t*)0xb20ade8593b4024a = t609;

    // 0xb20ade8593b4029c: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t610;
    *(uint8_t*)0xb20ade8593b4024a = t610;

    // 0xb20ade8593b4029e: add byte ptr [rax], al
    *(uint8_t*)0xb20ade8593b4024a = t611;
    *(uint8_t*)0xb20ade8593b4024a = t611;
```
