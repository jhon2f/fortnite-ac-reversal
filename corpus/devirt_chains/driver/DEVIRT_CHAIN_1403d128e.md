# Devirtualized pseudocode — chain driver_1403d128e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d128e` |
| seed | `0xea41d124a5a0209b` |
| insns_emulated | `3289` |
| expected_insns | `782` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe019e6ad669d4816` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 754 |
| raw mem_writes | 5860 |
| stmts after lifting | 1808 |
| constant-only writes before fold | 951 |
| constant-only writes after fold  | 951 |
| byte-stores coalesced | 92 |
| stmts killed by DCE | 404 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0xe019e6ad669d34fc
   rcx = 0x7fff001ff030
   rdx = 0x7fff001ff040
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe019e6ad669d4818
```

## CSE common sub-expressions

```
    t1 = (v3163 ^ v3161)
    t2 = (v3165 * v3161)
    t3 = (v3176 >> 0x3c)
    t4 = (v3185 >> 0x20)
    t5 = (v3187 >> (zext<64>(extract<7:0>(v3178)) & 0x3f))
    t6 = (v3203 ^ v3201)
    t7 = (v3205 * v3201)
    t8 = (v3216 >> 0x3c)
    t9 = (v3225 >> 0x20)
   t10 = (v3227 >> (zext<64>(extract<7:0>(v3218)) & 0x3f))
   t11 = (v3194 ^ v3172)
   t12 = (v3241 * v3161)
   t13 = (v3234 ^ v3212)
   t14 = (v3252 * v3201)
   t15 = (v3259 ^ v3248)
   t16 = (v3270 ^ v3263)
   t17 = (v3281 ^ v3279)
   t18 = (v3283 * v3279)
   t19 = (v3294 >> 0x3c)
   t20 = (v3303 >> 0x20)
   t21 = (v3305 >> (zext<64>(extract<7:0>(v3296)) & 0x3f))
   t22 = (v3312 ^ v3290)
   t23 = (v3319 * v3279)
   t24 = (v3326 ^ v3248)
   t25 = (v3337 ^ v3330)
   t26 = (v3339 | v3272)
   t27 = concat(0x0, ((v3358 == 1) ? 0x1 : 0x0))
   t28 = (v3364 ^ v3362)
   t29 = (v3366 * v3362)
   t30 = (v3377 >> 0x3c)
   t31 = (v3386 >> 0x20)
   t32 = (v3388 >> (zext<64>(extract<7:0>(v3379)) & 0x3f))
   t33 = (v3395 ^ v3373)
   t34 = (v3402 * v3362)
   t35 = (v3409 ^ v3248)
   t36 = concat(0x0, ((v3428 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3434)
   t38 = (v3442 * v3435)
   t39 = (v3444 + v2390)
   t40 = (v3544 ^ v3542)
   t41 = (v3546 * v3542)
   t42 = (v3557 >> 0x3c)
   t43 = (v3566 >> 0x20)
   t44 = (v3568 >> (zext<64>(extract<7:0>(v3559)) & 0x3f))
   t45 = (v3575 ^ v3553)
   t46 = (v3582 * v3542)
   t47 = (v3589 ^ v3248)
   t48 = (v3602 ^ v3600)
   t49 = (v3604 * v3600)
   t50 = (v3615 >> 0x3c)
   t51 = (v3624 >> 0x20)
   t52 = (v3626 >> (zext<64>(extract<7:0>(v3617)) & 0x3f))
   t53 = (v3640 + v3593)
   t54 = (v3633 ^ v3611)
   t55 = (v3650 * v3600)
   t56 = (v3663 ^ v3661)
   t57 = (v3665 * v3661)
   t58 = (v3676 >> 0x3c)
   t59 = (v3685 >> 0x20)
   t60 = (v3687 >> (zext<64>(extract<7:0>(v3678)) & 0x3f))
   t61 = (v3694 ^ v3672)
   t62 = (v3701 * v3661)
   t63 = (v3657 ^ v3708)
   t64 = (v3719 ^ v3712)
   t65 = (v3730 ^ v3728)
   t66 = (v3732 * v3728)
   t67 = (v3743 >> 0x3c)
   t68 = (v3752 >> 0x20)
   t69 = (v3754 >> (zext<64>(extract<7:0>(v3745)) & 0x3f))
   t70 = (v3761 ^ v3739)
   t71 = (v3768 * v3728)
   t72 = (v3775 ^ v3708)
   t73 = (v3786 ^ v3779)
   t74 = (v3642 * v3448)
   t75 = (v3825 - v3810)
   t76 = (v3788 | v3721)
   t77 = concat(0x0, ((v3857 == 1) ? 0x1 : 0x0))
   t78 = (v3870 ^ v3868)
   t79 = (v3872 * v3868)
   t80 = (v3883 >> 0x3c)
   t81 = (v3892 >> 0x20)
   t82 = (v3894 >> (zext<64>(extract<7:0>(v3885)) & 0x3f))
   t83 = (v3901 ^ v3879)
   t84 = (v3908 * v3868)
   t85 = (v3915 ^ v3708)
   t86 = concat(0x0, ((v3941 == 1) ? 0x1 : 0x0))
   t87 = (v3949 ^ v3947)
   t88 = (v3951 * v3947)
   t89 = (v3962 >> 0x3c)
   t90 = (v3971 >> 0x20)
   t91 = (v3973 >> (zext<64>(extract<7:0>(v3964)) & 0x3f))
   t92 = (v3980 ^ v3958)
   t93 = (v4007 * v3947)
   t94 = (v4014 ^ v3708)
   t95 = (v4044 - v4036)
   t96 = (v4054 + v4046)
   t97 = (v4103 ^ v4101)
   t98 = (v4105 * v4101)
   t99 = (v4116 >> 0x3c)
  t100 = (v4125 >> 0x20)
  t101 = (v4127 >> (zext<64>(extract<7:0>(v4118)) & 0x3f))
  t102 = (v4143 ^ v4141)
  t103 = (v4145 * v4141)
  t104 = (v4156 >> 0x3c)
  t105 = (v4165 >> 0x20)
  t106 = (v4167 >> (zext<64>(extract<7:0>(v4158)) & 0x3f))
  t107 = (v4134 ^ v4112)
  t108 = (v4181 * v4101)
  t109 = (v4174 ^ v4152)
  t110 = (v4192 * v4141)
  t111 = (v4199 ^ v4188)
  t112 = (v4210 ^ v4203)
  t113 = (v4221 ^ v4219)
  t114 = (v4223 * v4219)
  t115 = (v4234 >> 0x3c)
  t116 = (v4243 >> 0x20)
  t117 = (v4245 >> (zext<64>(extract<7:0>(v4236)) & 0x3f))
  t118 = (v4252 ^ v4230)
  t119 = (v4259 * v4219)
  t120 = (v4266 ^ v4188)
  t121 = (v4277 ^ v4270)
  t122 = (v4319 - v4099)
  t123 = (v4279 | v4212)
  t124 = concat(0x0, ((v4340 == 1) ? 0x1 : 0x0))
  t125 = (v4346 ^ v4344)
  t126 = (v4348 * v4344)
  t127 = (v4359 >> 0x3c)
  t128 = (v4368 >> 0x20)
  t129 = (v4370 >> (zext<64>(extract<7:0>(v4361)) & 0x3f))
  t130 = (v4377 ^ v4355)
  t131 = (v4384 * v4344)
  t132 = (v4391 ^ v4188)
  t133 = concat(0x0, ((v4417 == 1) ? 0x1 : 0x0))
  t134 = (v3110 ^ v4445)
  t135 = (v4447 * v4445)
  t136 = (v4458 >> 0x3c)
  t137 = (v4467 >> 0x20)
  t138 = (v4469 >> (zext<64>(extract<7:0>(v4460)) & 0x3f))
  t139 = (v4476 ^ v4454)
  t140 = (v4483 * v4445)
  t141 = (v4490 ^ v4188)
  t142 = (v4512 - v4099)
  t143 = (v4554 + v4546)
  t144 = (v4579 * v4564)
  t145 = (v4587 ^ v4585)
  t146 = (v4589 * v4585)
  t147 = (v4600 >> 0x3c)
  t148 = (v4609 >> 0x20)
  t149 = (v4611 >> (zext<64>(extract<7:0>(v4602)) & 0x3f))
  t150 = (v4618 ^ v4596)
  t151 = (v4634 ^ v4632)
  t152 = (v4636 * v4632)
  t153 = (v4647 >> 0x3c)
  t154 = (v4656 >> 0x20)
  t155 = (v4658 >> (zext<64>(extract<7:0>(v4649)) & 0x3f))
  t156 = (v4625 * v4585)
  t157 = (v4665 ^ v4643)
  t158 = (v4676 * v4632)
  t159 = (v4721 - v4713)
  t160 = (v4672 ^ v4683)
  t161 = concat(0x0, ((v4763 == 1) ? 0x1 : 0x0))
  t162 = (v4773 ^ v4771)
  t163 = (v4775 * v4771)
  t164 = (v4786 >> 0x3c)
  t165 = (v4795 >> 0x20)
  t166 = (v4797 >> (zext<64>(extract<7:0>(v4788)) & 0x3f))
  t167 = (v4804 ^ v4782)
  t168 = (v4811 * v4771)
  t169 = (v4818 ^ v4683)
  t170 = concat(0x0, ((v4844 == 1) ? 0x1 : 0x0))
  t171 = (v4863 ^ v4861)
  t172 = (v4865 * v4861)
  t173 = (v4876 >> 0x3c)
  t174 = (v4885 >> 0x20)
  t175 = (v4887 >> (zext<64>(extract<7:0>(v4878)) & 0x3f))
  t176 = (v4894 ^ v4872)
  t177 = (v4901 * v4861)
  t178 = zext<?>(v4912)
  t179 = concat(extract<63:8>(v4913), (((v4763 == 1) ? 0x1 : 0x0) & ((v4844 == 1) ? 0x1 : 0x0)))
  t180 = concat(extract<63:8>(v4913), 0x0)
  t181 = (v4908 ^ v4683)
  t182 = concat(0x0, ((v4951 == 1) ? 0x1 : 0x0))
  t183 = (v4581 ^ v4962)
  t184 = (v4964 * v4962)
  t185 = (v4975 >> 0x3c)
  t186 = (v4984 >> 0x20)
  t187 = (v4986 >> (zext<64>(extract<7:0>(v4977)) & 0x3f))
  t188 = (v4993 ^ v4971)
  t189 = (v5138 * v4962)
  t190 = (v5145 ^ v4683)
  t191 = (v5156 - v4099)
  t192 = (v5190 + v5182)
  t193 = (v4713 + v5000)
  t194 = (v5216 + v5208)
  t195 = (v5281 * v5013)
  t196 = (v5013 + v5287)
  t197 = (v5289 + v5273)
  t198 = (v5283 + v5273)
  t199 = (v5350 * v5291)
  t200 = (v5299 - v5352)
  t201 = (v5356 + v5287)
  t202 = (v5291 - v5352)
  t203 = (v5380 + v5352)
  t204 = (v5418 + v5410)
  t205 = (v5480 * v5343)
  t206 = (v5501 * v5503)
  t207 = (v5503 - v5494)
  t208 = (v5509 + v5517)
  t209 = (v5343 * v5519)
  t210 = (v5505 - v5527)
  t211 = (v5531 - v5494)
  t212 = (v5539 + v5517)
  t213 = (v5559 - v5527)
  t214 = (v5527 + v5494)
  t215 = (v5591 + v5583)
  t216 = (v5626 * v5646)
  t217 = (v5488 + v5478)
  t218 = -(v5691)
  t219 = zext<?>(v5861)
  t220 = concat(extract<63:8>(v5862), (((v4951 == 1) ? 0x1 : 0x0) & ((v4763 == 1) ? 0x1 : 0x0)))
  t221 = concat(extract<63:8>(v5862), 0x0)
  t222 = (v6005 * v6007)
  t223 = (v6007 + v5997)
  t224 = (v6021 * v6023)
  t225 = (v6023 * v6013)
  t226 = (v6009 + v5997)
  t227 = (v6033 - v6029)
  t228 = (v6013 - v6029)
  t229 = (v6094 - v6029)
  t230 = (v6096 - v6029)
  t231 = (v6104 + v6029)
  t232 = (v6206 + v6198)
  t233 = (v6239 + v4018)
  t234 = (v6289 + v6281)
  t235 = (v6349 + v6341)
  t236 = (v6416 + v6025)
  t237 = (v6438 + v6430)
  t238 = (v6460 + v6452)
  t239 = (v6482 + v6474)
  t240 = (v6504 + v6496)
  t241 = (v6526 + v6518)
  t242 = (v6588 + v6580)
  t243 = (v6590 + v5239)
  t244 = extract<63:56>(v2048)
  t245 = extract<55:48>(v2048)
  t246 = extract<47:40>(v2048)
  t247 = extract<39:32>(v2048)
  t248 = extract<31:24>(v2048)
  t249 = extract<23:16>(v2048)
  t250 = extract<15:8>(v2048)
  t251 = extract<63:56>(v2050)
  t252 = extract<55:48>(v2050)
  t253 = extract<47:40>(v2050)
  t254 = extract<39:32>(v2050)
  t255 = extract<31:24>(v2050)
  t256 = extract<23:16>(v2050)
  t257 = extract<15:8>(v2050)
  t258 = extract<63:56>(v2054)
  t259 = extract<55:48>(v2054)
  t260 = extract<47:40>(v2054)
  t261 = extract<39:32>(v2054)
  t262 = extract<31:24>(v2054)
  t263 = extract<23:16>(v2054)
  t264 = extract<15:8>(v2054)
  t265 = extract<63:56>(v2058)
  t266 = extract<55:48>(v2058)
  t267 = extract<47:40>(v2058)
  t268 = extract<39:32>(v2058)
  t269 = extract<31:24>(v2058)
  t270 = extract<23:16>(v2058)
  t271 = extract<15:8>(v2058)
  t272 = extract<63:56>(v2056)
  t273 = extract<55:48>(v2056)
  t274 = extract<47:40>(v2056)
  t275 = extract<39:32>(v2056)
  t276 = extract<31:24>(v2056)
  t277 = extract<23:16>(v2056)
  t278 = extract<15:8>(v2056)
  t279 = extract<63:56>(v2051)
  t280 = extract<55:48>(v2051)
  t281 = extract<47:40>(v2051)
  t282 = extract<39:32>(v2051)
  t283 = extract<31:24>(v2051)
  t284 = extract<23:16>(v2051)
  t285 = extract<15:8>(v2051)
  t286 = extract<63:56>(v2053)
  t287 = extract<55:48>(v2053)
  t288 = extract<47:40>(v2053)
  t289 = extract<39:32>(v2053)
  t290 = extract<31:24>(v2053)
  t291 = extract<23:16>(v2053)
  t292 = extract<15:8>(v2053)
  t293 = extract<63:56>(v2055)
  t294 = extract<55:48>(v2055)
  t295 = extract<47:40>(v2055)
  t296 = extract<39:32>(v2055)
  t297 = extract<31:24>(v2055)
  t298 = extract<23:16>(v2055)
  t299 = extract<15:8>(v2055)
  t300 = extract<63:56>(v2057)
  t301 = extract<55:48>(v2057)
  t302 = extract<47:40>(v2057)
  t303 = extract<39:32>(v2057)
  t304 = extract<31:24>(v2057)
  t305 = extract<23:16>(v2057)
  t306 = extract<15:8>(v2057)
  t307 = extract<63:56>(v2403)
  t308 = extract<55:48>(v2403)
  t309 = extract<47:40>(v2403)
  t310 = extract<39:32>(v2403)
  t311 = extract<31:24>(v2403)
  t312 = extract<23:16>(v2403)
  t313 = extract<15:8>(v2403)
  t314 = extract<63:56>(v2059)
  t315 = extract<55:48>(v2059)
  t316 = extract<47:40>(v2059)
  t317 = extract<39:32>(v2059)
  t318 = extract<31:24>(v2059)
  t319 = extract<23:16>(v2059)
  t320 = extract<15:8>(v2059)
  t321 = extract<63:56>(v2049)
  t322 = extract<55:48>(v2049)
  t323 = extract<47:40>(v2049)
  t324 = extract<39:32>(v2049)
  t325 = extract<31:24>(v2049)
  t326 = extract<23:16>(v2049)
  t327 = extract<15:8>(v2049)
  t328 = (v3413 - v3420)
  t329 = (extract<31:0>(v3432) & extract<31:0>(v3360))
  t330 = extract<63:56>(v3435)
  t331 = extract<55:48>(v3435)
  t332 = extract<47:40>(v3435)
  t333 = extract<39:32>(v3435)
  t334 = extract<31:24>(v3434)
  t335 = extract<23:16>(v3434)
  t336 = extract<15:8>(v3434)
  t337 = extract<63:56>(v3461)
  t338 = extract<55:48>(v3461)
  t339 = extract<47:40>(v3461)
  t340 = extract<39:32>(v3461)
  t341 = extract<31:24>(v3461)
  t342 = extract<23:16>(v3461)
  t343 = extract<15:8>(v3461)
  t344 = (v3919 - v3926)
  t345 = extract<63:56>(v4018)
  t346 = extract<55:48>(v4018)
  t347 = extract<47:40>(v4018)
  t348 = extract<39:32>(v4018)
  t349 = extract<31:24>(v4018)
  t350 = extract<23:16>(v4018)
  t351 = extract<15:8>(v4018)
  t352 = (v4402 - v4409)
  t353 = extract<63:56>(v4494)
  t354 = extract<55:48>(v4494)
  t355 = extract<47:40>(v4494)
  t356 = extract<39:32>(v4494)
  t357 = extract<31:24>(v4494)
  t358 = extract<23:16>(v4494)
  t359 = extract<15:8>(v4494)
  t360 = extract<63:56>(v4099)
  t361 = extract<55:48>(v4099)
  t362 = extract<47:40>(v4099)
  t363 = extract<39:32>(v4099)
  t364 = extract<31:24>(v4099)
  t365 = extract<23:16>(v4099)
  t366 = extract<15:8>(v4099)
  t367 = extract<63:56>(v4564)
  t368 = extract<55:48>(v4564)
  t369 = extract<47:40>(v4564)
  t370 = extract<39:32>(v4564)
  t371 = extract<31:24>(v4564)
  t372 = extract<23:16>(v4564)
  t373 = extract<15:8>(v4564)
  t374 = (v4748 - v4755)
  t375 = ((v4763 == 1) ? 0x1 : 0x0)
  t376 = (v4822 - v4829)
  t377 = extract<31:0>(v4765)
  t378 = (v4929 - v4936)
  t379 = ((v4951 == 1) ? 0x1 : 0x0)
  t380 = extract<31:0>(v4953)
  t381 = extract<63:56>(v5015)
  t382 = extract<55:48>(v5015)
  t383 = extract<47:40>(v5015)
  t384 = extract<39:32>(v5015)
  t385 = extract<31:24>(v5015)
  t386 = extract<23:16>(v5015)
  t387 = extract<15:8>(v5015)
  t388 = extract<63:56>(v5080)
  t389 = extract<55:48>(v5080)
  t390 = extract<47:40>(v5080)
  t391 = extract<39:32>(v5080)
  t392 = extract<31:24>(v5080)
  t393 = extract<23:16>(v5080)
  t394 = extract<15:8>(v5080)
  t395 = extract<63:56>(v5239)
  t396 = extract<55:48>(v5239)
  t397 = extract<47:40>(v5239)
  t398 = extract<39:32>(v5239)
  t399 = extract<31:24>(v5239)
  t400 = extract<23:16>(v5239)
  t401 = extract<15:8>(v5239)
  t402 = extract<63:56>(v5247)
  t403 = extract<55:48>(v5247)
  t404 = extract<47:40>(v5247)
  t405 = extract<39:32>(v5247)
  t406 = extract<31:24>(v5247)
  t407 = extract<23:16>(v5247)
  t408 = extract<15:8>(v5247)
  t409 = extract<63:56>(v5432)
  t410 = extract<55:48>(v5432)
  t411 = extract<47:40>(v5432)
  t412 = extract<39:32>(v5432)
  t413 = extract<31:24>(v5432)
  t414 = extract<23:16>(v5432)
  t415 = extract<15:8>(v5432)
  t416 = extract<63:56>(v5605)
  t417 = extract<55:48>(v5605)
  t418 = extract<47:40>(v5605)
  t419 = extract<39:32>(v5605)
  t420 = extract<31:24>(v5605)
  t421 = extract<23:16>(v5605)
  t422 = extract<15:8>(v5605)
  t423 = extract<63:56>(v5672)
  t424 = extract<55:48>(v5672)
  t425 = extract<47:40>(v5672)
  t426 = extract<39:32>(v5672)
  t427 = extract<31:24>(v5672)
  t428 = extract<23:16>(v5672)
  t429 = extract<15:8>(v5672)
  t430 = extract<63:56>(v5739)
  t431 = extract<55:48>(v5739)
  t432 = extract<47:40>(v5739)
  t433 = extract<39:32>(v5739)
  t434 = extract<31:24>(v5739)
  t435 = extract<23:16>(v5739)
  t436 = extract<15:8>(v5739)
  t437 = extract<63:56>(v6220)
  t438 = extract<55:48>(v6220)
  t439 = extract<47:40>(v6220)
  t440 = extract<39:32>(v6220)
  t441 = extract<31:24>(v6220)
  t442 = extract<23:16>(v6220)
  t443 = extract<15:8>(v6220)
  t444 = extract<7:0>(v6666)
  t445 = (0x2 * extract<7:0>(v6666))
  t446 = (0x3 * extract<7:0>(v6666))
  t447 = (0x4 * extract<7:0>(v6666))
  t448 = (0x5 * extract<7:0>(v6666))
  t449 = (0x6 * extract<7:0>(v6666))
  t450 = (0x7 * extract<7:0>(v6666))
  t451 = (0x8 * extract<7:0>(v6666))
  t452 = (0x9 * extract<7:0>(v6666))
  t453 = (0xa * extract<7:0>(v6666))
  t454 = (0xb * extract<7:0>(v6666))
  t455 = (0xc * extract<7:0>(v6666))
  t456 = (0xd * extract<7:0>(v6666))
  t457 = (0xe * extract<7:0>(v6666))
  t458 = (0xf * extract<7:0>(v6666))
  t459 = (0x10 * extract<7:0>(v6666))
  t460 = (0x11 * extract<7:0>(v6666))
  t461 = (0x12 * extract<7:0>(v6666))
  t462 = (0x13 * extract<7:0>(v6666))
  t463 = (0x14 * extract<7:0>(v6666))
  t464 = (0x15 * extract<7:0>(v6666))
  t465 = (0x16 * extract<7:0>(v6666))
  t466 = (0x17 * extract<7:0>(v6666))
  t467 = (0x18 * extract<7:0>(v6666))
  t468 = (0x19 * extract<7:0>(v6666))
  t469 = (0x1a * extract<7:0>(v6666))
  t470 = (0x1b * extract<7:0>(v6666))
  t471 = (0x1c * extract<7:0>(v6666))
  t472 = (0x1d * extract<7:0>(v6666))
  t473 = (0x1e * extract<7:0>(v6666))
  t474 = (0x1f * extract<7:0>(v6666))
  t475 = (0x20 * extract<7:0>(v6666))
  t476 = (0x21 * extract<7:0>(v6666))
  t477 = (0x22 * extract<7:0>(v6666))
  t478 = (0x23 * extract<7:0>(v6666))
  t479 = (0x24 * extract<7:0>(v6666))
  t480 = (0x25 * extract<7:0>(v6666))
  t481 = (0x26 * extract<7:0>(v6666))
  t482 = (0x27 * extract<7:0>(v6666))
  t483 = (0x28 * extract<7:0>(v6666))
  t484 = (0x29 * extract<7:0>(v6666))
  t485 = (0x2a * extract<7:0>(v6666))
  t486 = (0x2b * extract<7:0>(v6666))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140079571: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a35d8b: mov rbp, rsp
    rbp = v2770;

    // 0x142a35d95: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x142a35d9d: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x142a35da5: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x142a35dce: mov rax, rdx
    rax = v2792;

    // 0x142a35df6: mov r14, rdx
    r14 = v2792;

    // 0x142a35dfd: add rdi, rcx
    rdi = v2879;

    // 0x142a35e2a: mov rax, rsi
    rax = v2939;

    // 0x142a35e30: mov rdi, rax
    rdi = v2952;

    // 0x142a35e43: mov rax, rcx
    rax = v2932;

    // 0x142a35e49: add rax, rdi
    rax = v2957;

    // 0x142a35e58: lea rcx, [rax + rsi]
    rcx = v2986;

    // 0x142a35e5c: mov r9, rax
    r9 = v2978;

    // 0x142a35e62: add r9, r9
    r9 = v3000;

    // 0x142a35e65: mov rdi, rcx
    rdi = v2996;

    // 0x142a35e68: sub rcx, r9
    rcx = v2996;

    // 0x142a35e6e: mov r9, rax
    r9 = v2978;

    // 0x142a35e9e: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x142a35ec9: mov rdi, rsi
    rdi = v3110;

    // 0x142a35ecc: xor rdi, rdx
    rdi = t1;

    // 0x142a35ecf: imul rdi, rdx
    rdi = t2;

    // 0x142a35ed3: mov rcx, rdi
    rcx = v3172;

    // 0x142a35ed6: shr rcx, 0x3c
    rcx = t3;

    // 0x142a35eda: mov rax, rdi
    rax = v3172;

    // 0x142a35edd: shr rax, 0x20
    rax = t4;

    // 0x142a35ee1: shr rax, cl
    rax = t5;

    // 0x142a35eee: mov r10, rsi
    r10 = v3110;

    // 0x142a35ef1: xor r10, r9
    r10 = t6;

    // 0x142a35ef4: imul r10, r9
    r10 = t7;

    // 0x142a35ef8: mov rcx, r10
    rcx = v3212;

    // 0x142a35efb: shr rcx, 0x3c
    rcx = t8;

    // 0x142a35eff: mov r11, r10
    r11 = v3212;

    // 0x142a35f02: shr r11, 0x20
    r11 = t9;

    // 0x142a35f06: shr r11, cl
    r11 = t10;

    // 0x142a35f09: xor rax, rdi
    rax = t11;

    // 0x142a35f0c: imul rax, rdx
    rax = t12;

    // 0x142a35f10: xor r11, r10
    r11 = t13;

    // 0x142a35f13: imul r11, r9
    r11 = t14;

    // 0x142a35f17: xor r11, rax
    r11 = t15;

    // 0x142a35f24: xor rdi, r11
    rdi = t16;

    // 0x142a35f31: mov r9, rsi
    r9 = v3110;

    // 0x142a35f34: xor r9, rdx
    r9 = t17;

    // 0x142a35f37: imul r9, rdx
    r9 = t18;

    // 0x142a35f3b: mov rcx, r9
    rcx = v3290;

    // 0x142a35f3e: shr rcx, 0x3c
    rcx = t19;

    // 0x142a35f42: mov r10, r9
    r10 = v3290;

    // 0x142a35f45: shr r10, 0x20
    r10 = t20;

    // 0x142a35f49: shr r10, cl
    r10 = t21;

    // 0x142a35f4c: xor r10, r9
    r10 = t22;

    // 0x142a35f4f: imul r10, rdx
    r10 = t23;

    // 0x142a35f53: xor r10, rax
    r10 = t24;

    // 0x142a35f60: xor rcx, r10
    rcx = t25;

    // 0x142a35f65: or rcx, rdi
    rcx = t26;

    // 0x142a35f68: sete dl
    rdx = t27;

    // 0x142a35f75: mov r9, rsi
    r9 = v3110;

    // 0x142a35f78: xor r9, rdi
    r9 = t28;

    // 0x142a35f7b: imul r9, rdi
    r9 = t29;

    // 0x142a35f7f: mov rcx, r9
    rcx = v3373;

    // 0x142a35f82: shr rcx, 0x3c
    rcx = t30;

    // 0x142a35f86: mov r10, r9
    r10 = v3373;

    // 0x142a35f89: shr r10, 0x20
    r10 = t31;

    // 0x142a35f8d: shr r10, cl
    r10 = t32;

    // 0x142a35f90: xor r10, r9
    r10 = t33;

    // 0x142a35f93: imul r10, rdi
    r10 = t34;

    // 0x142a35f97: xor r10, rax
    r10 = t35;

    // 0x142a35fac: sete dil
    rdi = t36;

    // 0x142a35fb0: and edi, edx
    rdi = t37;

    // 0x142a35fbc: imul rcx, rdi
    rcx = t38;

    // 0x142a35fc0: mov rbx, rdi
    rbx = v3435;

    // 0x142a35fc7: add rcx, qword ptr [r12 + 0xc0]
    rcx = t39;

    // 0x142a35fe8: mov r13, rdx
    r13 = v3497;

    // 0x142a35ff8: mov rdx, r14
    rdx = v2887;

    // 0x142a36012: mov r14, rcx
    r14 = v3532;

    // 0x142a3601f: mov r9, rsi
    r9 = v3110;

    // 0x142a36022: xor r9, rdi
    r9 = t40;

    // 0x142a36025: imul r9, rdi
    r9 = t41;

    // 0x142a36029: mov rcx, r9
    rcx = v3553;

    // 0x142a3602c: shr rcx, 0x3c
    rcx = t42;

    // 0x142a36030: mov rdx, r9
    rdx = v3553;

    // 0x142a36033: shr rdx, 0x20
    rdx = t43;

    // 0x142a36037: shr rdx, cl
    rdx = t44;

    // 0x142a3603a: xor rdx, r9
    rdx = t45;

    // 0x142a3603d: imul rdx, rdi
    rdx = t46;

    // 0x142a36041: xor rdx, rax
    rdx = t47;

    // 0x142a3604e: mov r10, rsi
    r10 = v3110;

    // 0x142a36051: xor r10, r9
    r10 = t48;

    // 0x142a36054: imul r10, r9
    r10 = t49;

    // 0x142a36058: mov rcx, r10
    rcx = v3611;

    // 0x142a3605b: shr rcx, 0x3c
    rcx = t50;

    // 0x142a3605f: mov rdi, r10
    rdi = v3611;

    // 0x142a36062: shr rdi, 0x20
    rdi = t51;

    // 0x142a36066: shr rdi, cl
    rdi = t52;

    // 0x142a36073: add rax, rdx
    rax = t53;

    // 0x142a36076: xor rdi, r10
    rdi = t54;

    // 0x142a36079: imul rdi, r9
    rdi = t55;

    // 0x142a36087: mov r10, rsi
    r10 = v3110;

    // 0x142a3608a: xor r10, r9
    r10 = t56;

    // 0x142a3608d: imul r10, r9
    r10 = t57;

    // 0x142a36091: mov rcx, r10
    rcx = v3672;

    // 0x142a36094: shr rcx, 0x3c
    rcx = t58;

    // 0x142a36098: mov rdx, r10
    rdx = v3672;

    // 0x142a3609b: shr rdx, 0x20
    rdx = t59;

    // 0x142a3609f: shr rdx, cl
    rdx = t60;

    // 0x142a360a2: xor rdx, r10
    rdx = t61;

    // 0x142a360a5: imul rdx, r9
    rdx = t62;

    // 0x142a360a9: xor rdi, rdx
    rdi = t63;

    // 0x142a360b6: xor r9, rdi
    r9 = t64;

    // 0x142a360c3: mov r10, rsi
    r10 = v3110;

    // 0x142a360c6: xor r10, rdi
    r10 = t65;

    // 0x142a360c9: imul r10, rdi
    r10 = t66;

    // 0x142a360cd: mov rcx, r10
    rcx = v3739;

    // 0x142a360d0: shr rcx, 0x3c
    rcx = t67;

    // 0x142a360d4: mov r11, r10
    r11 = v3739;

    // 0x142a360d7: shr r11, 0x20
    r11 = t68;

    // 0x142a360db: shr r11, cl
    r11 = t69;

    // 0x142a360de: xor r11, r10
    r11 = t70;

    // 0x142a360e1: imul r11, rdi
    r11 = t71;

    // 0x142a360e5: xor r11, rdx
    r11 = t72;

    // 0x142a360f2: xor rcx, r11
    rcx = t73;

    // 0x142a360fd: imul rax, rbx
    rax = t74;

    // 0x142a36104: mov r11, r15
    r11 = v2796;

    // 0x142a36114: sub rdi, rax
    rdi = t75;

    // 0x142a36123: or rcx, r9
    rcx = t76;

    // 0x142a36126: sete bl
    rbx = t77;

    // 0x142a36136: mov r9, rsi
    r9 = v3110;

    // 0x142a36139: xor r9, r8
    r9 = t78;

    // 0x142a3613c: imul r9, r8
    r9 = t79;

    // 0x142a36140: mov rcx, r9
    rcx = v3879;

    // 0x142a36143: shr rcx, 0x3c
    rcx = t80;

    // 0x142a36147: mov r10, r9
    r10 = v3879;

    // 0x142a3614a: shr r10, 0x20
    r10 = t81;

    // 0x142a3614e: shr r10, cl
    r10 = t82;

    // 0x142a36151: xor r10, r9
    r10 = t83;

    // 0x142a36154: imul r10, r8
    r10 = t84;

    // 0x142a36158: xor r10, rdx
    r10 = t85;

    // 0x142a3616b: sete r8b
    r8 = t86;

    // 0x142a3616f: mov r10, r8
    r10 = v3943;

    // 0x142a3617c: mov r9, rsi
    r9 = v3110;

    // 0x142a3617f: xor r9, r8
    r9 = t87;

    // 0x142a36182: imul r9, r8
    r9 = t88;

    // 0x142a36186: mov rcx, r9
    rcx = v3958;

    // 0x142a36189: shr rcx, 0x3c
    rcx = t89;

    // 0x142a3618d: mov r14, r9
    r14 = v3958;

    // 0x142a36190: shr r14, 0x20
    r14 = t90;

    // 0x142a36194: shr r14, cl
    r14 = t91;

    // 0x142a361a1: xor r14, r9
    r14 = t92;

    // 0x142a361a4: imul r14, r8
    r14 = t93;

    // 0x142a361a8: xor r14, rdx
    r14 = t94;

    // 0x142a361b2: add rdi, rax
    rdi = v3810;

    // 0x142a361b5: mov rax, r14
    rax = v4018;

    // 0x142a361b8: sub rax, rdi
    rax = t95;

    // 0x142a361c5: add rcx, rax
    rcx = t96;

    // 0x142a361cc: mov rdx, rcx
    rdx = v4064;

    // 0x142a361de: mov r14, r15
    r14 = v2796;

    // 0x142a361e4: add rdx, rdi
    rdx = v4036;

    // 0x142a361e7: mov r15, rdx
    r15 = v4091;

    // 0x142a361f4: mov r8, rsi
    r8 = v3110;

    // 0x142a361f7: xor r8, rdi
    r8 = t97;

    // 0x142a361fa: imul r8, rdi
    r8 = t98;

    // 0x142a361fe: mov rcx, r8
    rcx = v4112;

    // 0x142a36201: shr rcx, 0x3c
    rcx = t99;

    // 0x142a36205: mov rdx, r8
    rdx = v4112;

    // 0x142a36208: shr rdx, 0x20
    rdx = t100;

    // 0x142a3620c: shr rdx, cl
    rdx = t101;

    // 0x142a36219: mov r10, rsi
    r10 = v3110;

    // 0x142a3621c: xor r10, r9
    r10 = t102;

    // 0x142a3621f: imul r10, r9
    r10 = t103;

    // 0x142a36223: mov rcx, r10
    rcx = v4152;

    // 0x142a36226: shr rcx, 0x3c
    rcx = t104;

    // 0x142a3622a: mov r11, r10
    r11 = v4152;

    // 0x142a3622d: shr r11, 0x20
    r11 = t105;

    // 0x142a36231: shr r11, cl
    r11 = t106;

    // 0x142a36234: xor rdx, r8
    rdx = t107;

    // 0x142a36237: imul rdx, rdi
    rdx = t108;

    // 0x142a3623b: xor r11, r10
    r11 = t109;

    // 0x142a3623e: imul r11, r9
    r11 = t110;

    // 0x142a36242: xor r11, rdx
    r11 = t111;

    // 0x142a3624f: xor rdi, r11
    rdi = t112;

    // 0x142a3625c: mov r9, rsi
    r9 = v3110;

    // 0x142a3625f: xor r9, r8
    r9 = t113;

    // 0x142a36262: imul r9, r8
    r9 = t114;

    // 0x142a36266: mov rcx, r9
    rcx = v4230;

    // 0x142a36269: shr rcx, 0x3c
    rcx = t115;

    // 0x142a3626d: mov r10, r9
    r10 = v4230;

    // 0x142a36270: shr r10, 0x20
    r10 = t116;

    // 0x142a36274: shr r10, cl
    r10 = t117;

    // 0x142a36277: xor r10, r9
    r10 = t118;

    // 0x142a3627a: imul r10, r8
    r10 = t119;

    // 0x142a3627e: xor r10, rdx
    r10 = t120;

    // 0x142a3628b: xor rcx, r10
    rcx = t121;

    // 0x142a362ac: sub r9, r15
    r9 = t122;

    // 0x142a362b3: mov r10, r9
    r10 = v4329;

    // 0x142a362b6: or rcx, rdi
    rcx = t123;

    // 0x142a362b9: sete bl
    rbx = t124;

    // 0x142a362c6: mov r8, rsi
    r8 = v3110;

    // 0x142a362c9: xor r8, rdi
    r8 = t125;

    // 0x142a362cc: imul r8, rdi
    r8 = t126;

    // 0x142a362d0: mov rcx, r8
    rcx = v4355;

    // 0x142a362d3: shr rcx, 0x3c
    rcx = t127;

    // 0x142a362d7: mov r9, r8
    r9 = v4355;

    // 0x142a362da: shr r9, 0x20
    r9 = t128;

    // 0x142a362de: shr r9, cl
    r9 = t129;

    // 0x142a362e1: xor r9, r8
    r9 = t130;

    // 0x142a362e4: imul r9, rdi
    r9 = t131;

    // 0x142a362ea: xor r9, rdx
    r9 = t132;

    // 0x142a362ff: sete cl
    rcx = t133;

    // 0x142a36307: mov rbx, rcx
    rbx = v4425;

    // 0x142a36318: xor rsi, rax
    rsi = t134;

    // 0x142a3631b: imul rsi, rax
    rsi = t135;

    // 0x142a3631f: mov rcx, rsi
    rcx = v4454;

    // 0x142a36322: shr rcx, 0x3c
    rcx = t136;

    // 0x142a36326: mov rdi, rsi
    rdi = v4454;

    // 0x142a36329: shr rdi, 0x20
    rdi = t137;

    // 0x142a3632d: shr rdi, cl
    rdi = t138;

    // 0x142a36330: xor rdi, rsi
    rdi = t139;

    // 0x142a36333: imul rdi, rax
    rdi = t140;

    // 0x142a36337: xor rdi, rdx
    rdi = t141;

    // 0x142a36341: mov rax, rdi
    rax = v4494;

    // 0x142a36344: sub rax, r15
    rax = t142;

    // 0x142a3634e: mov r11, r10
    r11 = v4333;

    // 0x142a36355: sub rax, r10
    rax = v4514;

    // 0x142a36362: add r10, rax
    r10 = t143;

    // 0x142a36365: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x142a36382: imul rsi, rax
    rsi = t144;

    // 0x142a36390: mov rax, rsi
    rax = v4581;

    // 0x142a36393: xor rax, rdi
    rax = t145;

    // 0x142a36396: imul rax, rdi
    rax = t146;

    // 0x142a3639a: mov rcx, rax
    rcx = v4596;

    // 0x142a3639d: shr rcx, 0x3c
    rcx = t147;

    // 0x142a363a1: mov rdx, rax
    rdx = v4596;

    // 0x142a363a4: shr rdx, 0x20
    rdx = t148;

    // 0x142a363a8: shr rdx, cl
    rdx = t149;

    // 0x142a363ab: xor rdx, rax
    rdx = t150;

    // 0x142a363b8: mov r9, rsi
    r9 = v4581;

    // 0x142a363bb: xor r9, r8
    r9 = t151;

    // 0x142a363be: imul r9, r8
    r9 = t152;

    // 0x142a363c2: mov rcx, r9
    rcx = v4643;

    // 0x142a363c5: shr rcx, 0x3c
    rcx = t153;

    // 0x142a363c9: mov rax, r9
    rax = v4643;

    // 0x142a363cc: shr rax, 0x20
    rax = t154;

    // 0x142a363d0: shr rax, cl
    rax = t155;

    // 0x142a363d3: imul rdx, rdi
    rdx = t156;

    // 0x142a363d7: xor rax, r9
    rax = t157;

    // 0x142a363da: imul rax, r8
    rax = t158;

    // 0x142a363f3: add rdi, r15
    rdi = v4099;

    // 0x142a36400: sub r8, rdi
    r8 = t159;

    // 0x142a3640e: xor rdx, rax
    rdx = t160;

    // 0x142a3641e: sete r11b
    r11 = t161;

    // 0x142a36430: mov r9, rsi
    r9 = v4581;

    // 0x142a36433: xor r9, rdx
    r9 = t162;

    // 0x142a36436: imul r9, rdx
    r9 = t163;

    // 0x142a3643a: mov rcx, r9
    rcx = v4782;

    // 0x142a3643d: shr rcx, 0x3c
    rcx = t164;

    // 0x142a36441: mov rbx, r9
    rbx = v4782;

    // 0x142a36444: shr rbx, 0x20
    rbx = t165;

    // 0x142a36448: shr rbx, cl
    rbx = t166;

    // 0x142a3644b: xor rbx, r9
    rbx = t167;

    // 0x142a3644e: imul rbx, rdx
    rbx = t168;

    // 0x142a36452: xor rbx, rax
    rbx = t169;

    // 0x142a36464: sete dl
    rdx = t170;

    // 0x142a36467: mov r14, rdx
    r14 = v4846;

    // 0x142a3647b: mov rbx, rsi
    rbx = v4581;

    // 0x142a3647e: xor rbx, rdx
    rbx = t171;

    // 0x142a36481: imul rbx, rdx
    rbx = t172;

    // 0x142a36485: mov rcx, rbx
    rcx = v4872;

    // 0x142a36488: shr rcx, 0x3c
    rcx = t173;

    // 0x142a3648c: mov r9, rbx
    r9 = v4872;

    // 0x142a3648f: shr r9, 0x20
    r9 = t174;

    // 0x142a36493: shr r9, cl
    r9 = t175;

    // 0x142a36496: xor r9, rbx
    r9 = t176;

    // 0x142a36499: imul r9, rdx
    r9 = t177;

    // 0x142a3649d: mov edx, r11d
    rdx = t178;

    // 0x142a364a0: and dl, r14b
    rdx = t179;

    // 0x142a364a3: and dl, r13b
    rdx = t180;

    // 0x142a364a6: xor r9, rax
    r9 = t181;

    // 0x142a364b9: sete r11b
    r11 = t182;

    // 0x142a364cb: xor rsi, r13
    rsi = t183;

    // 0x142a364ce: imul rsi, r13
    rsi = t184;

    // 0x142a364d2: mov rcx, rsi
    rcx = v4971;

    // 0x142a364d5: shr rcx, 0x3c
    rcx = t185;

    // 0x142a364d9: mov r9, rsi
    r9 = v4971;

    // 0x142a364dc: shr r9, 0x20
    r9 = t186;

    // 0x142a364e0: shr r9, cl
    r9 = t187;

    // 0x142a364e3: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142a364ee: mov r15, qword ptr [r12 + 8]
    r15 = v2048;

    // 0x142a364f3: mov rbx, qword ptr [r12 + 0x30]
    rbx = v2050;

    // 0x142a3653b: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2049;

    // 0x142a36558: mov r14, qword ptr [rbp - 0x58]
    r14 = v3143;

    // 0x142a3655c: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2900;

    // 0x142a36568: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3795;

    // 0x142a36574: xor r9, rsi
    r9 = t188;

    // 0x142a36577: imul r9, r13
    r9 = t189;

    // 0x142a3657b: xor r9, rax
    r9 = t190;

    // 0x142a3657e: mov rax, r9
    rax = v5149;

    // 0x142a36581: sub rax, qword ptr [rbp - 0x88]
    rax = t191;

    // 0x142a36588: sub rax, qword ptr [rbp - 0x10]
    rax = v5158;

    // 0x142a3658c: sub rax, r10
    rax = v5166;

    // 0x142a3658f: sub rax, r8
    rax = v5174;

    // 0x142a3659c: add rsi, rax
    rsi = t192;

    // 0x142a3659f: add rdi, rcx
    rdi = t193;

    // 0x142a365a2: add rdi, r8
    rdi = v5200;

    // 0x142a365af: add rax, rdi
    rax = t194;

    // 0x142a365bd: add rax, rsi
    rax = v5218;

    // 0x142a365c0: mov r8, rax
    r8 = v5239;

    // 0x142a365d1: mov r13, qword ptr [rbp - 0x90]
    r13 = v4087;

    // 0x142a365db: mov rax, qword ptr [rbp - 0x48]
    rax = v2828;

    // 0x142a365ec: imul rsi, r15
    rsi = t195;

    // 0x142a365fa: lea rcx, [r15 + rdi]
    rcx = t196;

    // 0x142a365fe: add rcx, rax
    rcx = t197;

    // 0x142a36601: add rsi, rax
    rsi = t198;

    // 0x142a36604: mov r10, qword ptr [rbp - 0x50]
    r10 = v3989;

    // 0x142a36608: or r10, qword ptr [rbp - 0x40]
    r10 = v4306;

    // 0x142a36610: mov rax, qword ptr [rbp - 0x60]
    rax = v3835;

    // 0x142a36614: or rax, qword ptr [rbp - 0x68]
    rax = v3435;

    // 0x142a36618: or rax, qword ptr [rbp - 0x38]
    rax = v5329;

    // 0x142a3661c: or rax, r10
    rax = v5336;

    // 0x142a3661f: mov r10, rax
    r10 = v5343;

    // 0x142a36622: imul r10, rcx
    r10 = t199;

    // 0x142a36626: sub rsi, r10
    rsi = t200;

    // 0x142a36629: add rsi, rdi
    rsi = t201;

    // 0x142a3662c: sub rcx, r10
    rcx = t202;

    // 0x142a36633: add rdx, r10
    rdx = t203;

    // 0x142a36636: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4731;

    // 0x142a3663e: sub rcx, rsi
    rcx = v5372;

    // 0x142a36641: add rdx, rsi
    rdx = v5388;

    // 0x142a3664e: add rsi, rdx
    rsi = t204;

    // 0x142a36655: add rsi, rcx
    rsi = v5420;

    // 0x142a36658: mov r15, qword ptr [rbp - 0x80]
    r15 = v2673;

    // 0x142a3666d: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2794;

    // 0x142a36686: mov r8, qword ptr [rbp - 0x58]
    r8 = v3143;

    // 0x142a3668d: imul rsi, rax
    rsi = t205;

    // 0x142a366a8: mov r11, qword ptr [rbp - 0x98]
    r11 = v5015;

    // 0x142a366af: imul r10, r11
    r10 = t206;

    // 0x142a366b3: sub r11, rdi
    r11 = t207;

    // 0x142a366c0: add r11, r12
    r11 = t208;

    // 0x142a366c3: imul rax, r11
    rax = t209;

    // 0x142a366c7: sub r10, rax
    r10 = t210;

    // 0x142a366ca: sub r10, rdi
    r10 = t211;

    // 0x142a366cd: add r10, r12
    r10 = t212;

    // 0x142a366d4: sub r11, r10
    r11 = v5519;

    // 0x142a366d7: sub r11, rax
    r11 = t213;

    // 0x142a366da: add rax, rdi
    rax = t214;

    // 0x142a366dd: add rax, r10
    rax = v5575;

    // 0x142a366ea: add rdi, rax
    rdi = t215;

    // 0x142a366f1: add rdi, r11
    rdi = v5593;

    // 0x142a366f8: mov rax, rbx
    rax = v5396;

    // 0x142a366fb: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4564;

    // 0x142a36714: add rdi, r10
    rdi = v5626;

    // 0x142a36721: imul r10, r11
    r10 = t216;

    // 0x142a36725: mov r11, r10
    r11 = v5648;

    // 0x142a36736: add r10, r11
    r10 = v5652;

    // 0x142a3673d: add r10, rdi
    r10 = v5638;

    // 0x142a36747: add rsi, r8
    rsi = t217;

    // 0x142a3674a: sub rcx, rsi
    rcx = t218;

    // 0x142a36751: sub rdx, rsi
    rdx = t218;

    // 0x142a36754: add rsi, rcx
    rsi = v5691;

    // 0x142a36757: sub rdx, rcx
    rdx = v5711;

    // 0x142a3675e: add rdx, rsi
    rdx = v5719;

    // 0x142a36768: mov rax, r14
    rax = v5228;

    // 0x142a3676b: or rax, rbx
    rax = v5396;

    // 0x142a36778: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v5028;

    // 0x142a36787: add rcx, rsi
    rcx = v5769;

    // 0x142a36791: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5041;

    // 0x142a367aa: add rcx, rsi
    rcx = v5798;

    // 0x142a367c9: add rsi, rdx
    rsi = v5820;

    // 0x142a367d0: add rsi, rcx
    rsi = v5810;

    // 0x142a367da: mov eax, dword ptr [rbp - 0x24]
    rax = t219;

    // 0x142a367dd: and al, byte ptr [rbp - 1]
    rax = t220;

    // 0x142a367e0: and al, byte ptr [rbp - 0xc0]
    rax = t221;

    // 0x142a367e9: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4846;

    // 0x142a367f2: mov r10, qword ptr [rbp - 0xb0]
    r10 = v5054;

    // 0x142a367f9: mov rax, r10
    rax = v5889;

    // 0x142a36800: mov rdi, rcx
    rdi = v5882;

    // 0x142a3681e: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5067;

    // 0x142a3682d: add rsi, rdx
    rsi = v5908;

    // 0x142a36830: add rsi, rcx
    rsi = v5901;

    // 0x142a36833: add rax, r10
    rax = v5889;

    // 0x142a36854: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2828;

    // 0x142a36872: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5080;

    // 0x142a36879: imul rcx, rdx
    rcx = t222;

    // 0x142a3687d: add rdx, rsi
    rdx = t223;

    // 0x142a3688a: mov r10, qword ptr [rbp - 0x68]
    r10 = v3435;

    // 0x142a3688e: imul rdi, r10
    rdi = t224;

    // 0x142a36892: imul r10, rdx
    r10 = t225;

    // 0x142a36896: add rcx, rsi
    rcx = t226;

    // 0x142a36899: sub rcx, r10
    rcx = t227;

    // 0x142a3689c: mov r12, qword ptr [rbp - 0x60]
    r12 = v3835;

    // 0x142a368a4: mov r13, qword ptr [rbp - 0x38]
    r13 = v4425;

    // 0x142a368a8: mov r8, qword ptr [rbp - 0x10]
    r8 = v5309;

    // 0x142a368ac: or r8, r13
    r8 = v6055;

    // 0x142a368af: sub rdx, r10
    rdx = t228;

    // 0x142a368b2: sub rdx, rcx
    rdx = v6066;

    // 0x142a368c3: mov r8, qword ptr [rbp - 0x18]
    r8 = v5125;

    // 0x142a368cb: lea rbx, [rsi + r8]
    rbx = v5997;

    // 0x142a368cf: add r11, rsi
    r11 = v5997;

    // 0x142a368d6: sub rbx, r10
    rbx = t229;

    // 0x142a368d9: sub r11, r10
    r11 = t230;

    // 0x142a368dc: add rax, r10
    rax = t231;

    // 0x142a368df: sub rbx, rcx
    rbx = v6112;

    // 0x142a368e2: sub r11, rcx
    r11 = v6120;

    // 0x142a368e5: add rax, rcx
    rax = v6128;

    // 0x142a368e8: sub rbx, rdx
    rbx = v6136;

    // 0x142a368eb: sub r11, rdx
    r11 = v6144;

    // 0x142a368ee: add rax, rdx
    rax = v6152;

    // 0x142a368f1: mov r8, qword ptr [rbp - 0x30]
    r8 = v4731;

    // 0x142a368f9: sub r11, rbx
    r11 = v6168;

    // 0x142a368fc: add rax, rbx
    rax = v6176;

    // 0x142a36909: add rcx, rax
    rcx = t232;

    // 0x142a36910: add rcx, r11
    rcx = v6208;

    // 0x142a36924: add rax, qword ptr [rbp - 0xf0]
    rax = t233;

    // 0x142a3692b: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3989;

    // 0x142a3693d: sub rcx, rax
    rcx = v6255;

    // 0x142a36940: mov r10, qword ptr [rbp - 0x40]
    r10 = v4306;

    // 0x142a36948: add rcx, rax
    rcx = v6251;

    // 0x142a3694b: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4494;

    // 0x142a36952: sub rdx, rcx
    rdx = v6279;

    // 0x142a3695f: add rax, rdx
    rax = t234;

    // 0x142a36970: sub rsi, rcx
    rsi = v6303;

    // 0x142a36973: sub rsi, rax
    rsi = v6305;

    // 0x142a3697a: sub r9, rcx
    r9 = v5149;

    // 0x142a3697d: sub r9, rax
    r9 = v6325;

    // 0x142a36980: sub r9, rsi
    r9 = v6333;

    // 0x142a3698d: add rdx, r9
    rdx = t235;

    // 0x142a36990: add rcx, qword ptr [rbp - 0xe0]
    rcx = v5000;

    // 0x142a36997: add rcx, rax
    rcx = v6359;

    // 0x142a3699a: add rcx, rsi
    rcx = v6367;

    // 0x142a369ae: add rax, rdx
    rax = v6385;

    // 0x142a369c2: add rax, rdi
    rax = t236;

    // 0x142a369c9: sub rdi, rax
    rdi = v6025;

    // 0x142a369d6: add rcx, rdi
    rcx = t237;

    // 0x142a369dd: sub rdi, rcx
    rdi = v6430;

    // 0x142a369ea: add rdx, rdi
    rdx = t238;

    // 0x142a369f1: sub rdi, rdx
    rdi = v6452;

    // 0x142a369fe: add rsi, rdi
    rsi = t239;

    // 0x142a36a05: sub rdi, rsi
    rdi = v6474;

    // 0x142a36a12: add r9, rdi
    r9 = t240;

    // 0x142a36a19: sub rdi, r9
    rdi = v6496;

    // 0x142a36a26: add r10, rdi
    r10 = t241;

    // 0x142a36a2d: add rax, qword ptr [rbp - 0x100]
    rax = v3461;

    // 0x142a36a34: add rax, rcx
    rax = v6540;

    // 0x142a36a37: add rax, rdx
    rax = v6548;

    // 0x142a36a3a: add rax, rsi
    rax = v6556;

    // 0x142a36a3d: add rax, r9
    rax = v6564;

    // 0x142a36a40: add rax, r10
    rax = v6572;

    // 0x142a36a4d: add rcx, rax
    rcx = t242;

    // 0x142a36a50: add rcx, qword ptr [rbp - 0x20]
    rcx = t243;

    // 0x142a36a54: mov r12, r15
    r12 = v5440;

    // 0x142a36a5e: pop rbp
    rbp = v2057;

    // 0x1404358bc: mov rsp, r12
    rsp = v6606;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5432;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5605;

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
    r9 = v5672;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5739;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v5779;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v5842;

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
    rdx = v6220;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404358cc: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t244;
    *(uint8_t*)0x7fff001fee4e = t245;
    *(uint8_t*)0x7fff001fee4d = t246;
    *(uint8_t*)0x7fff001fee4c = t247;
    *(uint8_t*)0x7fff001fee4b = t248;
    *(uint8_t*)0x7fff001fee4a = t249;
    *(uint8_t*)0x7fff001fee49 = t250;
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
    *(uint8_t*)0x7fff001fee77 = t251;
    *(uint8_t*)0x7fff001fee76 = t252;
    *(uint8_t*)0x7fff001fee75 = t253;
    *(uint8_t*)0x7fff001fee74 = t254;
    *(uint8_t*)0x7fff001fee73 = t255;
    *(uint8_t*)0x7fff001fee72 = t256;
    *(uint8_t*)0x7fff001fee71 = t257;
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
    *(uint8_t*)0x7fff001fee97 = t258;
    *(uint8_t*)0x7fff001fee96 = t259;
    *(uint8_t*)0x7fff001fee95 = t260;
    *(uint8_t*)0x7fff001fee94 = t261;
    *(uint8_t*)0x7fff001fee93 = t262;
    *(uint8_t*)0x7fff001fee92 = t263;
    *(uint8_t*)0x7fff001fee91 = t264;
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
    *(uint8_t*)0x7fff001feecf = t265;
    *(uint8_t*)0x7fff001feece = t266;
    *(uint8_t*)0x7fff001feecd = t267;
    *(uint8_t*)0x7fff001feecc = t268;
    *(uint8_t*)0x7fff001feecb = t269;
    *(uint8_t*)0x7fff001feeca = t270;
    *(uint8_t*)0x7fff001feec9 = t271;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t272;
    *(uint8_t*)0x7fff001fee26 = t273;
    *(uint8_t*)0x7fff001fee25 = t274;
    *(uint8_t*)0x7fff001fee24 = t275;
    *(uint8_t*)0x7fff001fee23 = t276;
    *(uint8_t*)0x7fff001fee22 = t277;
    *(uint8_t*)0x7fff001fee21 = t278;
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
    *(uint8_t*)0x7fff001fef2f = t279;
    *(uint8_t*)0x7fff001fef2e = t280;
    *(uint8_t*)0x7fff001fef2d = t281;
    *(uint8_t*)0x7fff001fef2c = t282;
    *(uint8_t*)0x7fff001fef2b = t283;
    *(uint8_t*)0x7fff001fef2a = t284;
    *(uint8_t*)0x7fff001fef29 = t285;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t286;
    *(uint8_t*)0x7fff001fef3e = t287;
    *(uint8_t*)0x7fff001fef3d = t288;
    *(uint8_t*)0x7fff001fef3c = t289;
    *(uint8_t*)0x7fff001fef3b = t290;
    *(uint8_t*)0x7fff001fef3a = t291;
    *(uint8_t*)0x7fff001fef39 = t292;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t293;
    *(uint8_t*)0x7fff001fef46 = t294;
    *(uint8_t*)0x7fff001fef45 = t295;
    *(uint8_t*)0x7fff001fef44 = t296;
    *(uint8_t*)0x7fff001fef43 = t297;
    *(uint8_t*)0x7fff001fef42 = t298;
    *(uint8_t*)0x7fff001fef41 = t299;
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
    *(uint8_t*)0x7fff001fef67 = t300;
    *(uint8_t*)0x7fff001fef66 = t301;
    *(uint8_t*)0x7fff001fef65 = t302;
    *(uint8_t*)0x7fff001fef64 = t303;
    *(uint8_t*)0x7fff001fef63 = t304;
    *(uint8_t*)0x7fff001fef62 = t305;
    *(uint8_t*)0x7fff001fef61 = t306;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t307;
    *(uint8_t*)0x7fff001fef96 = t308;
    *(uint8_t*)0x7fff001fef95 = t309;
    *(uint8_t*)0x7fff001fef94 = t310;
    *(uint8_t*)0x7fff001fef93 = t311;
    *(uint8_t*)0x7fff001fef92 = t312;
    *(uint8_t*)0x7fff001fef91 = t313;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t314;
    *(uint8_t*)0x7fff001fef9e = t315;
    *(uint8_t*)0x7fff001fef9d = t316;
    *(uint8_t*)0x7fff001fef9c = t317;
    *(uint8_t*)0x7fff001fef9b = t318;
    *(uint8_t*)0x7fff001fef9a = t319;
    *(uint8_t*)0x7fff001fef99 = t320;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t321;
    *(uint8_t*)0x7fff001fefb6 = t322;
    *(uint8_t*)0x7fff001fefb5 = t323;
    *(uint8_t*)0x7fff001fefb4 = t324;
    *(uint8_t*)0x7fff001fefb3 = t325;
    *(uint8_t*)0x7fff001fefb2 = t326;
    *(uint8_t*)0x7fff001fefb1 = t327;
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

    // 0x1403d12a5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140079582: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140079593: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142a35d8a: push rbp
    *(uint8_t*)0x7fff001fee37 = t300;
    *(uint8_t*)0x7fff001fee36 = t301;
    *(uint8_t*)0x7fff001fee35 = t302;
    *(uint8_t*)0x7fff001fee34 = t303;
    *(uint8_t*)0x7fff001fee33 = t304;
    *(uint8_t*)0x7fff001fee32 = t305;
    *(uint8_t*)0x7fff001fee31 = t306;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a35dc7: cmp r15, rax
    *(bytes<0>*)<sym> = 0xeeb709185d8eb84c;

    // 0x142a35dd4: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xff;
    *(uint8_t*)0x7fff001fedee = 0xff;
    *(uint8_t*)0x7fff001feded = 0x80;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0xff;
    *(uint8_t*)0x7fff001fedea = 0xe0;
    *(uint8_t*)0x7fff001fede9 = 0x10;
    *(uint64_t*)0x7fff001fede8 = v2828;

    // 0x142a35df9: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x142a35e00: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2900;

    // 0x142a35e0e: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v2794;

    // 0x142a35e93: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a35e9b: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a35ebb: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0xe0;
    *(uint8_t*)0x7fff001fedde = 0x19;
    *(uint8_t*)0x7fff001feddd = 0xe6;
    *(uint8_t*)0x7fff001feddc = 0xad;
    *(uint8_t*)0x7fff001feddb = 0x66;
    *(uint8_t*)0x7fff001fedda = 0x9d;
    *(uint8_t*)0x7fff001fedd9 = 0x34;
    *(uint64_t*)0x7fff001fedd8 = v3143;

    // 0x142a35fa4: cmp r10, rcx
    *(bytes<0>*)<sym> = t328;

    // 0x142a35fb0: and edi, edx
    *(bytes<0>*)<sym> = t329;

    // 0x142a35fc3: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t330;
    *(uint8_t*)0x7fff001fedce = t331;
    *(uint8_t*)0x7fff001fedcd = t332;
    *(uint8_t*)0x7fff001fedcc = t333;
    *(uint8_t*)0x7fff001fedcb = t334;
    *(uint8_t*)0x7fff001fedca = t335;
    *(uint8_t*)0x7fff001fedc9 = t336;
    *(uint64_t*)0x7fff001fedc8 = v3435;

    // 0x142a35fcf: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t337;
    *(uint8_t*)0x7fff001fed36 = t338;
    *(uint8_t*)0x7fff001fed35 = t339;
    *(uint8_t*)0x7fff001fed34 = t340;
    *(uint8_t*)0x7fff001fed33 = t341;
    *(uint8_t*)0x7fff001fed32 = t342;
    *(uint8_t*)0x7fff001fed31 = t343;
    *(uint64_t*)0x7fff001fed30 = v3461;

    // 0x142a35fe2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x80992f3d951b3e10;

    // 0x142a360f9: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3795;

    // 0x142a3611b: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3835;

    // 0x142a36168: cmp r10, rcx
    *(bytes<0>*)<sym> = t344;

    // 0x142a3619d: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3989;

    // 0x142a361ab: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t345;
    *(uint8_t*)0x7fff001fed46 = t346;
    *(uint8_t*)0x7fff001fed45 = t347;
    *(uint8_t*)0x7fff001fed44 = t348;
    *(uint8_t*)0x7fff001fed43 = t349;
    *(uint8_t*)0x7fff001fed42 = t350;
    *(uint8_t*)0x7fff001fed41 = t351;
    *(uint64_t*)0x7fff001fed40 = v4018;

    // 0x142a361db: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe355679ae2046774;

    // 0x142a36291: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x5;
    *(uint8_t*)0x7fff001feda6 = 0xfd;
    *(uint8_t*)0x7fff001feda5 = 0x6;
    *(uint8_t*)0x7fff001feda4 = 0xe5;
    *(uint8_t*)0x7fff001feda3 = 0xab;
    *(uint8_t*)0x7fff001feda2 = 0xf6;
    *(uint8_t*)0x7fff001feda1 = 0xf5;
    *(uint64_t*)0x7fff001feda0 = v4087;

    // 0x142a3629e: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4306;

    // 0x142a362f7: cmp r9, rcx
    *(bytes<0>*)<sym> = t352;

    // 0x142a3630a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4425;

    // 0x142a3633a: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t353;
    *(uint8_t*)0x7fff001fed4e = t354;
    *(uint8_t*)0x7fff001fed4d = t355;
    *(uint8_t*)0x7fff001fed4c = t356;
    *(uint8_t*)0x7fff001fed4b = t357;
    *(uint8_t*)0x7fff001fed4a = t358;
    *(uint8_t*)0x7fff001fed49 = t359;
    *(uint64_t*)0x7fff001fed48 = v4494;

    // 0x142a36347: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t360;
    *(uint8_t*)0x7fff001fedae = t361;
    *(uint8_t*)0x7fff001fedad = t362;
    *(uint8_t*)0x7fff001fedac = t363;
    *(uint8_t*)0x7fff001fedab = t364;
    *(uint8_t*)0x7fff001fedaa = t365;
    *(uint8_t*)0x7fff001feda9 = t366;
    *(uint64_t*)0x7fff001feda8 = v4099;

    // 0x142a36351: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v4333;

    // 0x142a3636d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t367;
    *(uint8_t*)0x7fff001fed5e = t368;
    *(uint8_t*)0x7fff001fed5d = t369;
    *(uint8_t*)0x7fff001fed5c = t370;
    *(uint8_t*)0x7fff001fed5b = t371;
    *(uint8_t*)0x7fff001fed5a = t372;
    *(uint8_t*)0x7fff001fed59 = t373;
    *(uint64_t*)0x7fff001fed58 = v4564;

    // 0x142a363e5: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3499;

    // 0x142a36406: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4731;

    // 0x142a3641b: cmp rdx, rcx
    *(bytes<0>*)<sym> = t374;

    // 0x142a36422: mov byte ptr [rbp - 1], r11b
    *(uint8_t*)0x7fff001fee2f = t375;
    *(uint8_t*)0x7fff001fee2f = t375;

    // 0x142a36461: cmp rbx, rcx
    *(bytes<0>*)<sym> = t376;

    // 0x142a3646a: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4846;

    // 0x142a3649d: mov edx, r11d
    *(bytes<0>*)<sym> = t377;

    // 0x142a364b6: cmp r9, rcx
    *(bytes<0>*)<sym> = t378;

    // 0x142a364bd: mov dword ptr [rbp - 0x24], r11d
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = t379;
    *(uint32_t*)0x7fff001fee0c = t380;

    // 0x142a364e7: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x6f;
    *(uint8_t*)0x7fff001fed56 = 0xf3;
    *(uint8_t*)0x7fff001fed55 = 0x3e;
    *(uint8_t*)0x7fff001fed54 = 0x4f;
    *(uint8_t*)0x7fff001fed53 = 0x1e;
    *(uint8_t*)0x7fff001fed52 = 0xe2;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v5000;

    // 0x142a364f8: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t381;
    *(uint8_t*)0x7fff001fed9e = t382;
    *(uint8_t*)0x7fff001fed9d = t383;
    *(uint8_t*)0x7fff001fed9c = t384;
    *(uint8_t*)0x7fff001fed9b = t385;
    *(uint8_t*)0x7fff001fed9a = t386;
    *(uint8_t*)0x7fff001fed99 = t387;
    *(uint64_t*)0x7fff001fed98 = v5015;

    // 0x142a36507: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5028;

    // 0x142a36516: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5041;

    // 0x142a36525: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5054;

    // 0x142a36534: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5067;

    // 0x142a36543: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t388;
    *(uint8_t*)0x7fff001fed66 = t389;
    *(uint8_t*)0x7fff001fed65 = t390;
    *(uint8_t*)0x7fff001fed64 = t391;
    *(uint8_t*)0x7fff001fed63 = t392;
    *(uint8_t*)0x7fff001fed62 = t393;
    *(uint8_t*)0x7fff001fed61 = t394;
    *(uint64_t*)0x7fff001fed60 = v5080;

    // 0x142a3654a: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x142a36560: mov qword ptr [r12 + rbx], r14
    *(uint8_t*)0x7fff001ff00f = 0xe0;
    *(uint8_t*)0x7fff001ff00e = 0x19;
    *(uint8_t*)0x7fff001ff00d = 0xe6;
    *(uint8_t*)0x7fff001ff00c = 0xad;
    *(uint8_t*)0x7fff001ff00b = 0x66;
    *(uint8_t*)0x7fff001ff00a = 0x9d;
    *(uint8_t*)0x7fff001ff009 = 0x34;
    *(uint64_t*)0x7fff001ff008 = v5106;

    // 0x142a36570: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5125;

    // 0x142a365c3: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t395;
    *(uint8_t*)0x7fff001fee16 = t396;
    *(uint8_t*)0x7fff001fee15 = t397;
    *(uint8_t*)0x7fff001fee14 = t398;
    *(uint8_t*)0x7fff001fee13 = t399;
    *(uint8_t*)0x7fff001fee12 = t400;
    *(uint8_t*)0x7fff001fee11 = t401;
    *(uint64_t*)0x7fff001fee10 = v5239;

    // 0x142a3660c: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5309;

    // 0x142a3665c: mov qword ptr [r15], r8
    *(uint8_t*)0x7fff001fee47 = t402;
    *(uint8_t*)0x7fff001fee46 = t403;
    *(uint8_t*)0x7fff001fee45 = t404;
    *(uint8_t*)0x7fff001fee44 = t405;
    *(uint8_t*)0x7fff001fee43 = t406;
    *(uint8_t*)0x7fff001fee42 = t407;
    *(uint8_t*)0x7fff001fee41 = t408;
    *(uint64_t*)0x7fff001fee40 = v5247;

    // 0x142a3665f: mov qword ptr [r15 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t409;
    *(uint8_t*)0x7fff001fee4e = t410;
    *(uint8_t*)0x7fff001fee4d = t411;
    *(uint8_t*)0x7fff001fee4c = t412;
    *(uint8_t*)0x7fff001fee4b = t413;
    *(uint8_t*)0x7fff001fee4a = t414;
    *(uint8_t*)0x7fff001fee49 = t415;
    *(uint64_t*)0x7fff001fee48 = v5432;

    // 0x142a366f4: mov qword ptr [r15 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t416;
    *(uint8_t*)0x7fff001fee76 = t417;
    *(uint8_t*)0x7fff001fee75 = t418;
    *(uint8_t*)0x7fff001fee74 = t419;
    *(uint8_t*)0x7fff001fee73 = t420;
    *(uint8_t*)0x7fff001fee72 = t421;
    *(uint8_t*)0x7fff001fee71 = t422;
    *(uint64_t*)0x7fff001fee70 = v5605;

    // 0x142a36740: mov qword ptr [r15 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t423;
    *(uint8_t*)0x7fff001fef2e = t424;
    *(uint8_t*)0x7fff001fef2d = t425;
    *(uint8_t*)0x7fff001fef2c = t426;
    *(uint8_t*)0x7fff001fef2b = t427;
    *(uint8_t*)0x7fff001fef2a = t428;
    *(uint8_t*)0x7fff001fef29 = t429;
    *(uint64_t*)0x7fff001fef28 = v5672;

    // 0x142a36761: mov qword ptr [r15 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t430;
    *(uint8_t*)0x7fff001fef36 = t431;
    *(uint8_t*)0x7fff001fef35 = t432;
    *(uint8_t*)0x7fff001fef34 = t433;
    *(uint8_t*)0x7fff001fef33 = t434;
    *(uint8_t*)0x7fff001fef32 = t435;
    *(uint8_t*)0x7fff001fef31 = t436;
    *(uint64_t*)0x7fff001fef30 = v5739;

    // 0x142a3678a: mov qword ptr [r15 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v5779;

    // 0x142a367d3: mov qword ptr [r15 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v5842;

    // 0x142a367da: mov eax, dword ptr [rbp - 0x24]
    *(bytes<0>*)<sym> = t380;

    // 0x142a36839: mov qword ptr [r15 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v5938;

    // 0x142a36840: mov qword ptr [r15 + 0x168], rsi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v5946;

    // 0x142a36913: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t437;
    *(uint8_t*)0x7fff001fefb6 = t438;
    *(uint8_t*)0x7fff001fefb5 = t439;
    *(uint8_t*)0x7fff001fefb4 = t440;
    *(uint8_t*)0x7fff001fefb3 = t441;
    *(uint8_t*)0x7fff001fefb2 = t442;
    *(uint8_t*)0x7fff001fefb1 = t443;
    *(uint64_t*)0x7fff001fefb0 = v6220;

    // 0x142a369b1: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xab;
    *(uint8_t*)0x7fff001fefde = 0x41;
    *(uint8_t*)0x7fff001fefdd = 0x9;
    *(uint8_t*)0x7fff001fefdc = 0xee;
    *(uint8_t*)0x7fff001fefdb = 0x59;
    *(uint8_t*)0x7fff001fefda = 0xba;
    *(uint8_t*)0x7fff001fefd9 = 0xf;
    *(uint64_t*)0x7fff001fefd8 = v6397;

    // 0x1404358bf: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x58;
    *(uint64_t*)0x7fff001fee38 = 0x1404358c4;

    // 0x1404358cc: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x58;
    *(uint64_t*)0x7fff001feff8 = 0x1404358d0;

    // 0xe019e6ad669d34fc: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t444;
    *(uint8_t*)0xe019e6ad669d34fc = t444;

    // 0xe019e6ad669d34fe: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t445;
    *(uint8_t*)0xe019e6ad669d34fc = t445;

    // 0xe019e6ad669d3500: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t446;
    *(uint8_t*)0xe019e6ad669d34fc = t446;

    // 0xe019e6ad669d3502: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t447;
    *(uint8_t*)0xe019e6ad669d34fc = t447;

    // 0xe019e6ad669d3504: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t448;
    *(uint8_t*)0xe019e6ad669d34fc = t448;

    // 0xe019e6ad669d3506: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t449;
    *(uint8_t*)0xe019e6ad669d34fc = t449;

    // 0xe019e6ad669d3508: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t450;
    *(uint8_t*)0xe019e6ad669d34fc = t450;

    // 0xe019e6ad669d350a: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t451;
    *(uint8_t*)0xe019e6ad669d34fc = t451;

    // 0xe019e6ad669d350c: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t452;
    *(uint8_t*)0xe019e6ad669d34fc = t452;

    // 0xe019e6ad669d350e: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t453;
    *(uint8_t*)0xe019e6ad669d34fc = t453;

    // 0xe019e6ad669d3510: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t454;
    *(uint8_t*)0xe019e6ad669d34fc = t454;

    // 0xe019e6ad669d3512: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t455;
    *(uint8_t*)0xe019e6ad669d34fc = t455;

    // 0xe019e6ad669d3514: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t456;
    *(uint8_t*)0xe019e6ad669d34fc = t456;

    // 0xe019e6ad669d3516: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t457;
    *(uint8_t*)0xe019e6ad669d34fc = t457;

    // 0xe019e6ad669d3518: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t458;
    *(uint8_t*)0xe019e6ad669d34fc = t458;

    // 0xe019e6ad669d351a: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t459;
    *(uint8_t*)0xe019e6ad669d34fc = t459;

    // 0xe019e6ad669d351c: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t460;
    *(uint8_t*)0xe019e6ad669d34fc = t460;

    // 0xe019e6ad669d351e: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t461;
    *(uint8_t*)0xe019e6ad669d34fc = t461;

    // 0xe019e6ad669d3520: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t462;
    *(uint8_t*)0xe019e6ad669d34fc = t462;

    // 0xe019e6ad669d3522: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t463;
    *(uint8_t*)0xe019e6ad669d34fc = t463;

    // 0xe019e6ad669d3524: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t464;
    *(uint8_t*)0xe019e6ad669d34fc = t464;

    // 0xe019e6ad669d3526: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t465;
    *(uint8_t*)0xe019e6ad669d34fc = t465;

    // 0xe019e6ad669d3528: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t466;
    *(uint8_t*)0xe019e6ad669d34fc = t466;

    // 0xe019e6ad669d352a: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t467;
    *(uint8_t*)0xe019e6ad669d34fc = t467;

    // 0xe019e6ad669d352c: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t468;
    *(uint8_t*)0xe019e6ad669d34fc = t468;

    // 0xe019e6ad669d352e: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t469;
    *(uint8_t*)0xe019e6ad669d34fc = t469;

    // 0xe019e6ad669d3530: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t470;
    *(uint8_t*)0xe019e6ad669d34fc = t470;

    // 0xe019e6ad669d3532: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t471;
    *(uint8_t*)0xe019e6ad669d34fc = t471;

    // 0xe019e6ad669d3534: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t472;
    *(uint8_t*)0xe019e6ad669d34fc = t472;

    // 0xe019e6ad669d3536: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t473;
    *(uint8_t*)0xe019e6ad669d34fc = t473;

    // 0xe019e6ad669d3538: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t474;
    *(uint8_t*)0xe019e6ad669d34fc = t474;

    // 0xe019e6ad669d353a: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t475;
    *(uint8_t*)0xe019e6ad669d34fc = t475;

    // 0xe019e6ad669d353c: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t476;
    *(uint8_t*)0xe019e6ad669d34fc = t476;

    // 0xe019e6ad669d353e: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t477;
    *(uint8_t*)0xe019e6ad669d34fc = t477;

    // 0xe019e6ad669d3540: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t478;
    *(uint8_t*)0xe019e6ad669d34fc = t478;

    // 0xe019e6ad669d3542: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t479;
    *(uint8_t*)0xe019e6ad669d34fc = t479;

    // 0xe019e6ad669d3544: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t480;
    *(uint8_t*)0xe019e6ad669d34fc = t480;

    // 0xe019e6ad669d3546: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t481;
    *(uint8_t*)0xe019e6ad669d34fc = t481;

    // 0xe019e6ad669d3548: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t482;
    *(uint8_t*)0xe019e6ad669d34fc = t482;

    // 0xe019e6ad669d354a: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t483;
    *(uint8_t*)0xe019e6ad669d34fc = t483;

    // 0xe019e6ad669d354c: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t484;
    *(uint8_t*)0xe019e6ad669d34fc = t484;

    // 0xe019e6ad669d354e: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t485;
    *(uint8_t*)0xe019e6ad669d34fc = t485;

    // 0xe019e6ad669d3550: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t486;
    *(uint8_t*)0xe019e6ad669d34fc = t486;
```
