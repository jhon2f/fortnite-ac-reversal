# Devirtualized pseudocode — chain driver_1403a5ec5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a5ec5` |
| seed | `0xb1f9baa80b298a63` |
| insns_emulated | `2875` |
| expected_insns | `811` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa36c94c21f1044a1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 781 |
| raw mem_writes | 4992 |
| stmts after lifting | 1853 |
| constant-only writes before fold | 1001 |
| constant-only writes after fold  | 1001 |
| byte-stores coalesced | 92 |
| stmts killed by DCE | 487 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 5.76 |

## Final register state (meta.final_regs)

```
   rax = 0xa36c94c21f1034fd
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xa36c94c21f1044a3
```

## CSE common sub-expressions

```
    t1 = (v3386 ^ v3384)
    t2 = (v3388 * v3384)
    t3 = (v3399 >> 0x3c)
    t4 = (v3408 >> 0x20)
    t5 = (v3410 >> (zext<64>(extract<7:0>(v3401)) & 0x3f))
    t6 = (v3417 ^ v3395)
    t7 = (v3444 * v3384)
    t8 = (v3457 ^ v3455)
    t9 = (v3459 * v3455)
   t10 = (v3470 >> 0x3c)
   t11 = (v3479 >> 0x20)
   t12 = (v3481 >> (zext<64>(extract<7:0>(v3472)) & 0x3f))
   t13 = (v3488 ^ v3466)
   t14 = (v3495 * v3455)
   t15 = (v3502 ^ v3451)
   t16 = (v3513 ^ v3506)
   t17 = (v3524 ^ v3522)
   t18 = (v3526 * v3522)
   t19 = (v3537 >> 0x3c)
   t20 = (v3546 >> 0x20)
   t21 = (v3548 >> (zext<64>(extract<7:0>(v3539)) & 0x3f))
   t22 = (v3555 ^ v3533)
   t23 = (v3562 * v3522)
   t24 = (v3569 ^ v3451)
   t25 = (v3580 ^ v3573)
   t26 = (v3582 | v3515)
   t27 = concat(0x0, ((v3601 == 1) ? 0x1 : 0x0))
   t28 = (v3607 ^ v3605)
   t29 = (v3609 * v3605)
   t30 = (v3620 >> 0x3c)
   t31 = (v3629 >> 0x20)
   t32 = (v3631 >> (zext<64>(extract<7:0>(v3622)) & 0x3f))
   t33 = (v3638 ^ v3616)
   t34 = (v3645 * v3605)
   t35 = (v3652 ^ v3451)
   t36 = concat(0x0, ((v3671 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3677)
   t38 = (v3685 * v3678)
   t39 = (v3687 + v2390)
   t40 = (v3829 - v3879)
   t41 = (v3881 + v3872)
   t42 = (v3897 + v3889)
   t43 = (v3932 - v3879)
   t44 = (v3340 ^ v4016)
   t45 = (v4018 * v4016)
   t46 = (v4029 >> 0x3c)
   t47 = (v4038 >> 0x20)
   t48 = (v4040 >> (zext<64>(extract<7:0>(v4031)) & 0x3f))
   t49 = (v4047 ^ v4025)
   t50 = (v4065 * v4016)
   t51 = (v4072 ^ v3451)
   t52 = (v4083 + v4076)
   t53 = (v4085 * v3691)
   t54 = (v4117 - v4093)
   t55 = (v4152 * v3814)
   t56 = (v4184 >> 0x23)
   t57 = zext<?>(v4193)
   t58 = (v4202 - v4131)
   t59 = (v4223 & v4212)
   t60 = (0xffffffffffffffff + v4180)
   t61 = concat(0x0, (((~(v4241) & ~(v4245)) == 1) ? 0x1 : 0x0))
   t62 = (v4247 & v4212)
   t63 = zext<?>(v4266)
   t64 = zext<?>(v4269)
   t65 = (v4287 + v3814)
   t66 = (v4289 + v4280)
   t67 = (v4267 << 0x23)
   t68 = (v4305 | v4225)
   t69 = zext<?>(v4319)
   t70 = zext<?>(v4327)
   t71 = zext<?>(v4335)
   t72 = (v4297 >> 0x3f)
   t73 = zext<?>(v4357)
   t74 = concat(0x0, extract<7:0>(v4335))
   t75 = concat(0x0, (extract<7:0>(v4335) & extract<7:0>(v4350)))
   t76 = (v4383 ^ v4381)
   t77 = (v4385 * v4381)
   t78 = (v4396 >> 0x3c)
   t79 = (v4405 >> 0x20)
   t80 = (v4407 >> (zext<64>(extract<7:0>(v4398)) & 0x3f))
   t81 = concat(0x0, ((extract<7:0>(v4335) & extract<7:0>(v4350)) ^ extract<7:0>(v4335)))
   t82 = (v4414 ^ v4392)
   t83 = (v4428 * v4381)
   t84 = (v4441 ^ v4439)
   t85 = (v4443 * v4439)
   t86 = (v4454 >> 0x3c)
   t87 = (v4463 >> 0x20)
   t88 = (v4465 >> (zext<64>(extract<7:0>(v4456)) & 0x3f))
   t89 = (v4472 ^ v4450)
   t90 = (v4479 * v4439)
   t91 = (v4435 ^ v4486)
   t92 = (v4497 ^ v4490)
   t93 = (v4508 ^ v4506)
   t94 = (v4510 * v4506)
   t95 = (v4521 >> 0x3c)
   t96 = (v4530 >> 0x20)
   t97 = (v4532 >> (zext<64>(extract<7:0>(v4523)) & 0x3f))
   t98 = (v4539 ^ v4517)
   t99 = (v4546 * v4506)
  t100 = (v4553 ^ v4486)
  t101 = (v4564 ^ v4557)
  t102 = (v4312 ^ v4573)
  t103 = (v4575 * v4573)
  t104 = (v4586 >> 0x3c)
  t105 = (v4595 >> 0x20)
  t106 = (v4597 >> (zext<64>(extract<7:0>(v4588)) & 0x3f))
  t107 = (v4566 | v4499)
  t108 = (v4604 ^ v4582)
  t109 = (v4618 * v4573)
  t110 = (v4625 ^ v4486)
  t111 = (v4636 ^ v4629)
  t112 = (v4638 | v4611)
  t113 = concat(0x0, ~(((extract<7:0>(v4335) & extract<7:0>(v4350)) ^ extract<7:0>(v4335))))
  t114 = concat(extract<63:8>(v4611), ((v4650 == 0) ? 0x1 : 0x0))
  t115 = concat(extract<63:8>(v4611), (((v4650 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4335) & extract<7:0>(v4350)) ^ extract<7:0>(v4335)))))
  t116 = concat(0x0, (((v4650 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4335) & extract<7:0>(v4350)) ^ extract<7:0>(v4335)))))
  t117 = concat(0x0, ((((v4650 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4335) & extract<7:0>(v4350)) ^ extract<7:0>(v4335)))) & extract<7:0>(v4350)))
  t118 = concat(0x0, (((((v4650 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4335) & extract<7:0>(v4350)) ^ extract<7:0>(v4335)))) & extract<7:0>(v4350)) ^ (((v4650 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4335) & extract<7:0>(v4350)) ^ extract<7:0>(v4335))))))
  t119 = zext<?>(v4974)
  t120 = (v5106 - v4131)
  t121 = (v5124 + v5116)
  t122 = (v5420 - v5412)
  t123 = (v5518 - v4131)
  t124 = (v5557 + v5549)
  t125 = (v5412 + v3734)
  t126 = (v5583 + v5575)
  t127 = (v5631 - v5629)
  t128 = (v5663 * v5633)
  t129 = (v5678 - v5629)
  t130 = (v5685 - v5670)
  t131 = (v5703 + v5693)
  t132 = (v5670 + v5629)
  t133 = (v3773 - v5742)
  t134 = (v5851 - v5858)
  t135 = (v5868 + v5860)
  t136 = (v5908 * v5650)
  t137 = (v5898 + v5910)
  t138 = (v5914 - v5910)
  t139 = (v5900 - v5910)
  t140 = (v5987 * v5989)
  t141 = (v5995 + v5991)
  t142 = (v6009 * v5989)
  t143 = (v6023 + v6015)
  t144 = concat(extract<63:8>(v5979), 0x1)
  t145 = concat(extract<63:8>(v6203), ~(v4973))
  t146 = concat(extract<63:8>(v6203), (~(v4973) | 0x1))
  t147 = zext<?>(v6215)
  t148 = zext<?>(v6220)
  t149 = (v6235 * v6228)
  t150 = (v6241 + v6237)
  t151 = (v6243 * v3801)
  t152 = (v6270 * v6266)
  t153 = (v6266 + v6272)
  t154 = (v6276 + 0x1)
  t155 = (v6297 * v6295)
  t156 = (v6295 + v6303)
  t157 = (v6311 + 0x1)
  t158 = (v6473 * v3678)
  t159 = (v6479 + v6475)
  t160 = (v6513 * v6493)
  t161 = (v6576 - v6578)
  t162 = (v6690 + v6682)
  t163 = (v6712 + v6704)
  t164 = (v6734 + v6726)
  t165 = (v6780 + v6772)
  t166 = (v6782 + v5610)
  t167 = extract<63:56>(v2048)
  t168 = extract<55:48>(v2048)
  t169 = extract<47:40>(v2048)
  t170 = extract<39:32>(v2048)
  t171 = extract<31:24>(v2048)
  t172 = extract<23:16>(v2048)
  t173 = extract<15:8>(v2048)
  t174 = extract<63:56>(v2050)
  t175 = extract<55:48>(v2050)
  t176 = extract<47:40>(v2050)
  t177 = extract<39:32>(v2050)
  t178 = extract<31:24>(v2050)
  t179 = extract<23:16>(v2050)
  t180 = extract<15:8>(v2050)
  t181 = extract<63:56>(v2054)
  t182 = extract<55:48>(v2054)
  t183 = extract<47:40>(v2054)
  t184 = extract<39:32>(v2054)
  t185 = extract<31:24>(v2054)
  t186 = extract<23:16>(v2054)
  t187 = extract<15:8>(v2054)
  t188 = extract<63:56>(v2058)
  t189 = extract<55:48>(v2058)
  t190 = extract<47:40>(v2058)
  t191 = extract<39:32>(v2058)
  t192 = extract<31:24>(v2058)
  t193 = extract<23:16>(v2058)
  t194 = extract<15:8>(v2058)
  t195 = extract<63:56>(v2056)
  t196 = extract<55:48>(v2056)
  t197 = extract<47:40>(v2056)
  t198 = extract<39:32>(v2056)
  t199 = extract<31:24>(v2056)
  t200 = extract<23:16>(v2056)
  t201 = extract<15:8>(v2056)
  t202 = extract<63:56>(v2051)
  t203 = extract<55:48>(v2051)
  t204 = extract<47:40>(v2051)
  t205 = extract<39:32>(v2051)
  t206 = extract<31:24>(v2051)
  t207 = extract<23:16>(v2051)
  t208 = extract<15:8>(v2051)
  t209 = extract<63:56>(v2053)
  t210 = extract<55:48>(v2053)
  t211 = extract<47:40>(v2053)
  t212 = extract<39:32>(v2053)
  t213 = extract<31:24>(v2053)
  t214 = extract<23:16>(v2053)
  t215 = extract<15:8>(v2053)
  t216 = extract<63:56>(v2055)
  t217 = extract<55:48>(v2055)
  t218 = extract<47:40>(v2055)
  t219 = extract<39:32>(v2055)
  t220 = extract<31:24>(v2055)
  t221 = extract<23:16>(v2055)
  t222 = extract<15:8>(v2055)
  t223 = extract<63:56>(v2057)
  t224 = extract<55:48>(v2057)
  t225 = extract<47:40>(v2057)
  t226 = extract<39:32>(v2057)
  t227 = extract<31:24>(v2057)
  t228 = extract<23:16>(v2057)
  t229 = extract<15:8>(v2057)
  t230 = extract<63:56>(v2403)
  t231 = extract<55:48>(v2403)
  t232 = extract<47:40>(v2403)
  t233 = extract<39:32>(v2403)
  t234 = extract<31:24>(v2403)
  t235 = extract<23:16>(v2403)
  t236 = extract<15:8>(v2403)
  t237 = extract<63:56>(v2059)
  t238 = extract<55:48>(v2059)
  t239 = extract<47:40>(v2059)
  t240 = extract<39:32>(v2059)
  t241 = extract<31:24>(v2059)
  t242 = extract<23:16>(v2059)
  t243 = extract<15:8>(v2059)
  t244 = extract<63:56>(v2049)
  t245 = extract<55:48>(v2049)
  t246 = extract<47:40>(v2049)
  t247 = extract<39:32>(v2049)
  t248 = extract<31:24>(v2049)
  t249 = extract<23:16>(v2049)
  t250 = extract<15:8>(v2049)
  t251 = (v3656 - v3663)
  t252 = (extract<31:0>(v3675) & extract<31:0>(v3603))
  t253 = extract<63:56>(v3678)
  t254 = extract<55:48>(v3678)
  t255 = extract<47:40>(v3678)
  t256 = extract<39:32>(v3678)
  t257 = extract<31:24>(v3677)
  t258 = extract<23:16>(v3677)
  t259 = extract<15:8>(v3677)
  t260 = extract<63:56>(v3715)
  t261 = extract<55:48>(v3715)
  t262 = extract<47:40>(v3715)
  t263 = extract<39:32>(v3715)
  t264 = extract<31:24>(v3715)
  t265 = extract<23:16>(v3715)
  t266 = extract<15:8>(v3715)
  t267 = extract<63:56>(v3747)
  t268 = extract<55:48>(v3747)
  t269 = extract<47:40>(v3747)
  t270 = extract<39:32>(v3747)
  t271 = extract<31:24>(v3747)
  t272 = extract<23:16>(v3747)
  t273 = extract<15:8>(v3747)
  t274 = extract<63:56>(v3760)
  t275 = extract<55:48>(v3760)
  t276 = extract<47:40>(v3760)
  t277 = extract<39:32>(v3760)
  t278 = extract<31:24>(v3760)
  t279 = extract<23:16>(v3760)
  t280 = extract<15:8>(v3760)
  t281 = extract<63:56>(v3775)
  t282 = extract<55:48>(v3775)
  t283 = extract<47:40>(v3775)
  t284 = extract<39:32>(v3775)
  t285 = extract<31:24>(v3775)
  t286 = extract<23:16>(v3775)
  t287 = extract<15:8>(v3775)
  t288 = extract<63:56>(v3788)
  t289 = extract<55:48>(v3788)
  t290 = extract<47:40>(v3788)
  t291 = extract<39:32>(v3788)
  t292 = extract<31:24>(v3788)
  t293 = extract<23:16>(v3788)
  t294 = extract<15:8>(v3788)
  t295 = extract<63:56>(v3801)
  t296 = extract<55:48>(v3801)
  t297 = extract<47:40>(v3801)
  t298 = extract<39:32>(v3801)
  t299 = extract<31:24>(v3801)
  t300 = extract<23:16>(v3801)
  t301 = extract<15:8>(v3801)
  t302 = extract<63:56>(v3816)
  t303 = extract<55:48>(v3816)
  t304 = extract<47:40>(v3816)
  t305 = extract<39:32>(v3816)
  t306 = extract<31:24>(v3816)
  t307 = extract<23:16>(v3816)
  t308 = extract<15:8>(v3816)
  t309 = extract<63:56>(v3829)
  t310 = extract<55:48>(v3829)
  t311 = extract<47:40>(v3829)
  t312 = extract<39:32>(v3829)
  t313 = extract<31:24>(v3829)
  t314 = extract<23:16>(v3829)
  t315 = extract<15:8>(v3829)
  t316 = extract<63:56>(v3842)
  t317 = extract<55:48>(v3842)
  t318 = extract<47:40>(v3842)
  t319 = extract<39:32>(v3842)
  t320 = extract<31:24>(v3842)
  t321 = extract<23:16>(v3842)
  t322 = extract<15:8>(v3842)
  t323 = extract<63:56>(v3814)
  t324 = extract<55:48>(v3814)
  t325 = extract<47:40>(v3814)
  t326 = extract<39:32>(v3814)
  t327 = extract<31:24>(v3814)
  t328 = extract<23:16>(v3814)
  t329 = extract<15:8>(v3814)
  t330 = extract<31:0>(v4186)
  t331 = -(v4225)
  t332 = (v4251 - v4225)
  t333 = extract<31:0>((v4194 + v4249))
  t334 = ((v4193 + extract<31:0>(v4249)) + zext<?>(v4260))
  t335 = (v4269 - 0x1)
  t336 = (v4319 >> 0x1c)
  t337 = (v4327 & 0x1)
  t338 = extract<31:0>(v4350)
  t339 = (((((v4650 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4335) & extract<7:0>(v4350)) ^ extract<7:0>(v4335)))) & extract<7:0>(v4350)) ^ (((v4650 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4335) & extract<7:0>(v4350)) ^ extract<7:0>(v4335)))))
  t340 = zext<?>(v4973)
  t341 = extract<31:24>(v4974)
  t342 = extract<23:16>(v4974)
  t343 = extract<15:8>(v4974)
  t344 = extract<63:56>(v5610)
  t345 = extract<55:48>(v5610)
  t346 = extract<47:40>(v5610)
  t347 = extract<39:32>(v5610)
  t348 = extract<31:24>(v5610)
  t349 = extract<23:16>(v5610)
  t350 = extract<15:8>(v5610)
  t351 = extract<63:56>(v5756)
  t352 = extract<55:48>(v5756)
  t353 = extract<47:40>(v5756)
  t354 = extract<39:32>(v5756)
  t355 = extract<31:24>(v5756)
  t356 = extract<23:16>(v5756)
  t357 = extract<15:8>(v5756)
  t358 = extract<63:56>(v6111)
  t359 = extract<55:48>(v6111)
  t360 = extract<47:40>(v6111)
  t361 = extract<39:32>(v6111)
  t362 = extract<31:24>(v6111)
  t363 = extract<23:16>(v6111)
  t364 = extract<15:8>(v6111)
  t365 = extract<63:56>(v5734)
  t366 = extract<55:48>(v5734)
  t367 = extract<47:40>(v5734)
  t368 = extract<39:32>(v5734)
  t369 = extract<31:24>(v5734)
  t370 = extract<23:16>(v5734)
  t371 = extract<15:8>(v5734)
  t372 = extract<63:56>(v6135)
  t373 = extract<55:48>(v6135)
  t374 = extract<47:40>(v6135)
  t375 = extract<39:32>(v6135)
  t376 = extract<31:24>(v6135)
  t377 = extract<23:16>(v6135)
  t378 = extract<15:8>(v6135)
  t379 = extract<63:56>(v5882)
  t380 = extract<55:48>(v5882)
  t381 = extract<47:40>(v5882)
  t382 = extract<39:32>(v5882)
  t383 = extract<31:24>(v5882)
  t384 = extract<23:16>(v5882)
  t385 = extract<15:8>(v5882)
  t386 = extract<63:56>(v5979)
  t387 = extract<55:48>(v5979)
  t388 = extract<47:40>(v5979)
  t389 = extract<39:32>(v5979)
  t390 = extract<31:24>(v5979)
  t391 = extract<23:16>(v5979)
  t392 = extract<15:8>(v5979)
  t393 = extract<63:56>(v6087)
  t394 = extract<55:48>(v6087)
  t395 = extract<47:40>(v6087)
  t396 = extract<39:32>(v6087)
  t397 = extract<31:24>(v6087)
  t398 = extract<23:16>(v6087)
  t399 = extract<15:8>(v6087)
  t400 = (~(v4973) | 0x1)
  t401 = zext<?>(v6214)
  t402 = (0x1 & v6215)
  t403 = extract<63:56>(v6251)
  t404 = extract<55:48>(v6251)
  t405 = extract<47:40>(v6251)
  t406 = extract<39:32>(v6251)
  t407 = extract<31:24>(v6251)
  t408 = extract<23:16>(v6251)
  t409 = extract<15:8>(v6251)
  t410 = extract<63:56>(v6378)
  t411 = extract<55:48>(v6378)
  t412 = extract<47:40>(v6378)
  t413 = extract<39:32>(v6378)
  t414 = extract<31:24>(v6378)
  t415 = extract<23:16>(v6378)
  t416 = extract<15:8>(v6378)
  t417 = extract<63:56>(v6458)
  t418 = extract<55:48>(v6458)
  t419 = extract<47:40>(v6458)
  t420 = extract<39:32>(v6458)
  t421 = extract<31:24>(v6458)
  t422 = extract<23:16>(v6458)
  t423 = extract<15:8>(v6458)
  t424 = extract<63:56>(v6557)
  t425 = extract<55:48>(v6557)
  t426 = extract<47:40>(v6557)
  t427 = extract<39:32>(v6557)
  t428 = extract<31:24>(v6557)
  t429 = extract<23:16>(v6557)
  t430 = extract<15:8>(v6557)
  t431 = extract<63:56>(v6592)
  t432 = extract<55:48>(v6592)
  t433 = extract<47:40>(v6592)
  t434 = extract<39:32>(v6592)
  t435 = extract<31:24>(v6592)
  t436 = extract<23:16>(v6592)
  t437 = extract<15:8>(v6592)
  t438 = extract<7:0>(v6858)
  t439 = (0x2 * extract<7:0>(v6858))
  t440 = (0x3 * extract<7:0>(v6858))
  t441 = (0x4 * extract<7:0>(v6858))
  t442 = (0x5 * extract<7:0>(v6858))
  t443 = (0x6 * extract<7:0>(v6858))
  t444 = (0x7 * extract<7:0>(v6858))
  t445 = (0x8 * extract<7:0>(v6858))
  t446 = (0x9 * extract<7:0>(v6858))
  t447 = (0xa * extract<7:0>(v6858))
  t448 = (0xb * extract<7:0>(v6858))
  t449 = (0xc * extract<7:0>(v6858))
  t450 = (0xd * extract<7:0>(v6858))
  t451 = (0xe * extract<7:0>(v6858))
  t452 = (0xf * extract<7:0>(v6858))
  t453 = (0x10 * extract<7:0>(v6858))
  t454 = (0x11 * extract<7:0>(v6858))
  t455 = (0x12 * extract<7:0>(v6858))
  t456 = (0x13 * extract<7:0>(v6858))
  t457 = (0x14 * extract<7:0>(v6858))
  t458 = (0x15 * extract<7:0>(v6858))
  t459 = (0x16 * extract<7:0>(v6858))
  t460 = (0x17 * extract<7:0>(v6858))
  t461 = (0x18 * extract<7:0>(v6858))
  t462 = (0x19 * extract<7:0>(v6858))
  t463 = (0x1a * extract<7:0>(v6858))
  t464 = (0x1b * extract<7:0>(v6858))
  t465 = (0x1c * extract<7:0>(v6858))
  t466 = (0x1d * extract<7:0>(v6858))
  t467 = (0x1e * extract<7:0>(v6858))
  t468 = (0x1f * extract<7:0>(v6858))
  t469 = (0x20 * extract<7:0>(v6858))
  t470 = (0x21 * extract<7:0>(v6858))
  t471 = (0x22 * extract<7:0>(v6858))
  t472 = (0x23 * extract<7:0>(v6858))
  t473 = (0x24 * extract<7:0>(v6858))
  t474 = (0x25 * extract<7:0>(v6858))
  t475 = (0x26 * extract<7:0>(v6858))
  t476 = (0x27 * extract<7:0>(v6858))
  t477 = (0x28 * extract<7:0>(v6858))
  t478 = (0x29 * extract<7:0>(v6858))
  t479 = (0x2a * extract<7:0>(v6858))
  t480 = (0x2b * extract<7:0>(v6858))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414df342: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141fa99a6: mov rbp, rsp
    rbp = v2770;

    // 0x141fa99b0: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141fa99bc: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141fa99c4: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x141fa9a2c: add r10, rax
    r10 = v2889;

    // 0x141fa9a39: mov rcx, rdi
    rcx = v2805;

    // 0x141fa9a54: mov rax, rcx
    rax = v2951;

    // 0x141fa9a5a: mov rdi, rax
    rdi = v2962;

    // 0x141fa9a6d: mov rax, rsi
    rax = v2944;

    // 0x141fa9a76: add rax, rdi
    rax = v2967;

    // 0x141fa9aa7: mov rbx, rax
    rbx = v2996;

    // 0x141fa9aae: mov rsi, rax
    rsi = v2996;

    // 0x141fa9af5: mov r13, rax
    r13 = v2996;

    // 0x141fa9b41: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141fa9b64: mov r8, rax
    r8 = v3375;

    // 0x141fa9b71: mov rsi, rdx
    rsi = v3340;

    // 0x141fa9b74: xor rsi, rax
    rsi = t1;

    // 0x141fa9b77: imul rsi, rax
    rsi = t2;

    // 0x141fa9b7b: mov rcx, rsi
    rcx = v3395;

    // 0x141fa9b7e: shr rcx, 0x3c
    rcx = t3;

    // 0x141fa9b82: mov rdi, rsi
    rdi = v3395;

    // 0x141fa9b85: shr rdi, 0x20
    rdi = t4;

    // 0x141fa9b89: shr rdi, cl
    rdi = t5;

    // 0x141fa9b8f: mov r11, r8
    r11 = v3424;

    // 0x141fa9b99: xor rdi, rsi
    rdi = t6;

    // 0x141fa9b9c: imul rdi, rax
    rdi = t7;

    // 0x141fa9baa: mov rsi, rdx
    rsi = v3340;

    // 0x141fa9bad: xor rsi, rax
    rsi = t8;

    // 0x141fa9bb0: imul rsi, rax
    rsi = t9;

    // 0x141fa9bb4: mov rcx, rsi
    rcx = v3466;

    // 0x141fa9bb7: shr rcx, 0x3c
    rcx = t10;

    // 0x141fa9bbb: mov r8, rsi
    r8 = v3466;

    // 0x141fa9bbe: shr r8, 0x20
    r8 = t11;

    // 0x141fa9bc2: shr r8, cl
    r8 = t12;

    // 0x141fa9bc5: xor r8, rsi
    r8 = t13;

    // 0x141fa9bc8: imul r8, rax
    r8 = t14;

    // 0x141fa9bcc: xor r8, rdi
    r8 = t15;

    // 0x141fa9bd9: xor rsi, r8
    rsi = t16;

    // 0x141fa9be6: mov r8, rdx
    r8 = v3340;

    // 0x141fa9be9: xor r8, rax
    r8 = t17;

    // 0x141fa9bec: imul r8, rax
    r8 = t18;

    // 0x141fa9bf0: mov rcx, r8
    rcx = v3533;

    // 0x141fa9bf3: shr rcx, 0x3c
    rcx = t19;

    // 0x141fa9bf7: mov r9, r8
    r9 = v3533;

    // 0x141fa9bfa: shr r9, 0x20
    r9 = t20;

    // 0x141fa9bfe: shr r9, cl
    r9 = t21;

    // 0x141fa9c01: xor r9, r8
    r9 = t22;

    // 0x141fa9c04: imul r9, rax
    r9 = t23;

    // 0x141fa9c08: xor r9, rdi
    r9 = t24;

    // 0x141fa9c15: xor rcx, r9
    rcx = t25;

    // 0x141fa9c1a: or rcx, rsi
    rcx = t26;

    // 0x141fa9c1d: sete al
    rax = t27;

    // 0x141fa9c2a: mov r8, rdx
    r8 = v3340;

    // 0x141fa9c2d: xor r8, rsi
    r8 = t28;

    // 0x141fa9c30: imul r8, rsi
    r8 = t29;

    // 0x141fa9c34: mov rcx, r8
    rcx = v3616;

    // 0x141fa9c37: shr rcx, 0x3c
    rcx = t30;

    // 0x141fa9c3b: mov r9, r8
    r9 = v3616;

    // 0x141fa9c3e: shr r9, 0x20
    r9 = t31;

    // 0x141fa9c42: shr r9, cl
    r9 = t32;

    // 0x141fa9c45: xor r9, r8
    r9 = t33;

    // 0x141fa9c48: imul r9, rsi
    r9 = t34;

    // 0x141fa9c4c: xor r9, rdi
    r9 = t35;

    // 0x141fa9c61: sete cl
    rcx = t36;

    // 0x141fa9c64: and ecx, eax
    rcx = t37;

    // 0x141fa9c70: imul rax, rcx
    rax = t38;

    // 0x141fa9c74: mov r9, rcx
    r9 = v3678;

    // 0x141fa9c7f: add rax, qword ptr [r12 + 0xc0]
    rax = t39;

    // 0x141fa9c8e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141fa9c96: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141fa9ca2: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141fa9cb0: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141fa9cbf: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141fa9cce: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141fa9cda: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2057;

    // 0x141fa9ce2: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x141fa9cf1: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141fa9d00: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141fa9d27: mov r11, qword ptr [rbp - 0x20]
    r11 = v2807;

    // 0x141fa9d35: sub rcx, r12
    rcx = t40;

    // 0x141fa9d38: add rcx, rax
    rcx = t41;

    // 0x141fa9d45: add rax, rcx
    rax = t42;

    // 0x141fa9d48: mov r15, qword ptr [rbp - 8]
    r15 = v2876;

    // 0x141fa9d64: mov rcx, r8
    rcx = v3816;

    // 0x141fa9d67: sub rcx, r12
    rcx = t43;

    // 0x141fa9d6a: sub rcx, rax
    rcx = v3934;

    // 0x141fa9d6d: add rax, r12
    rax = v3879;

    // 0x141fa9d89: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2792;

    // 0x141fa9dae: xor rdx, r8
    rdx = t44;

    // 0x141fa9db1: imul rdx, r8
    rdx = t45;

    // 0x141fa9db5: mov rcx, rdx
    rcx = v4025;

    // 0x141fa9db8: shr rcx, 0x3c
    rcx = t46;

    // 0x141fa9dbc: mov r10, rdx
    r10 = v4025;

    // 0x141fa9dbf: shr r10, 0x20
    r10 = t47;

    // 0x141fa9dc3: shr r10, cl
    r10 = t48;

    // 0x141fa9dca: xor r10, rdx
    r10 = t49;

    // 0x141fa9dcd: imul r10, r8
    r10 = t50;

    // 0x141fa9dd1: xor r10, rdi
    r10 = t51;

    // 0x141fa9dde: add rax, r10
    rax = t52;

    // 0x141fa9de1: imul rax, r9
    rax = t53;

    // 0x141fa9dfc: sub r12, rax
    r12 = t54;

    // 0x141fa9e03: add r12, rax
    r12 = v4093;

    // 0x141fa9e13: mov r10, r11
    r10 = v3870;

    // 0x141fa9e23: mov rax, rsi
    rax = v3973;

    // 0x141fa9e31: imul rdx, rbx
    rdx = t55;

    // 0x141fa9e35: mov r11, rdx
    r11 = v4180;

    // 0x141fa9e38: shr r11, 0x23
    r11 = t56;

    // 0x141fa9e3c: add r11d, eax
    r11 = t57;

    // 0x141fa9e49: sub r9, r12
    r9 = t58;

    // 0x141fa9e56: mov rdi, rsi
    rdi = v3973;

    // 0x141fa9e5c: lea rcx, [rdx + rsi]
    rcx = v4180;

    // 0x141fa9e60: and rcx, rax
    rcx = t59;

    // 0x141fa9e69: lea rdx, [rdx + rsi - 1]
    rdx = t60;

    // 0x141fa9e6e: seta r8b
    r8 = t61;

    // 0x141fa9e72: and rdx, rax
    rdx = t62;

    // 0x141fa9e78: lea edi, [r11 + r8]
    rdi = t63;

    // 0x141fa9e7c: adc r11d, r8d
    r11 = t64;

    // 0x141fa9e96: add rax, rbx
    rax = t65;

    // 0x141fa9e99: add rax, rdx
    rax = t66;

    // 0x141fa9e9c: shl rdi, 0x23
    rdi = t67;

    // 0x141fa9ea0: or rdi, rcx
    rdi = t68;

    // 0x141fa9ea3: dec r11d
    r11 = t69;

    // 0x141fa9ea6: shr r11d, 0x1c
    r11 = t70;

    // 0x141fa9eaa: and r11d, 1
    r11 = t71;

    // 0x141fa9eb2: shr rax, 0x3f
    rax = t72;

    // 0x141fa9eb6: xor eax, esi
    rax = t73;

    // 0x141fa9eba: xor dl, r11b
    rdx = t74;

    // 0x141fa9ebd: and dl, al
    rdx = t75;

    // 0x141fa9ec9: mov r15, rdi
    r15 = v4312;

    // 0x141fa9ecc: xor r15, r8
    r15 = t76;

    // 0x141fa9ecf: imul r15, r8
    r15 = t77;

    // 0x141fa9ed3: mov rcx, r15
    rcx = v4392;

    // 0x141fa9ed6: shr rcx, 0x3c
    rcx = t78;

    // 0x141fa9eda: mov rbx, r15
    rbx = v4392;

    // 0x141fa9edd: shr rbx, 0x20
    rbx = t79;

    // 0x141fa9ee1: shr rbx, cl
    rbx = t80;

    // 0x141fa9ee4: xor dl, r11b
    rdx = t81;

    // 0x141fa9ee7: xor rbx, r15
    rbx = t82;

    // 0x141fa9eea: imul rbx, r8
    rbx = t83;

    // 0x141fa9ef8: mov r15, rdi
    r15 = v4312;

    // 0x141fa9efb: xor r15, r8
    r15 = t84;

    // 0x141fa9efe: imul r15, r8
    r15 = t85;

    // 0x141fa9f02: mov rcx, r15
    rcx = v4450;

    // 0x141fa9f05: shr rcx, 0x3c
    rcx = t86;

    // 0x141fa9f09: mov r11, r15
    r11 = v4450;

    // 0x141fa9f0c: shr r11, 0x20
    r11 = t87;

    // 0x141fa9f10: shr r11, cl
    r11 = t88;

    // 0x141fa9f13: xor r11, r15
    r11 = t89;

    // 0x141fa9f16: imul r11, r8
    r11 = t90;

    // 0x141fa9f1a: xor rbx, r11
    rbx = t91;

    // 0x141fa9f27: xor r8, rbx
    r8 = t92;

    // 0x141fa9f34: mov r15, rdi
    r15 = v4312;

    // 0x141fa9f37: xor r15, rbx
    r15 = t93;

    // 0x141fa9f3a: imul r15, rbx
    r15 = t94;

    // 0x141fa9f3e: mov rcx, r15
    rcx = v4517;

    // 0x141fa9f41: shr rcx, 0x3c
    rcx = t95;

    // 0x141fa9f45: mov r13, r15
    r13 = v4517;

    // 0x141fa9f48: shr r13, 0x20
    r13 = t96;

    // 0x141fa9f4c: shr r13, cl
    r13 = t97;

    // 0x141fa9f4f: xor r13, r15
    r13 = t98;

    // 0x141fa9f52: imul r13, rbx
    r13 = t99;

    // 0x141fa9f56: xor r13, r11
    r13 = t100;

    // 0x141fa9f63: xor rbx, r13
    rbx = t101;

    // 0x141fa9f70: xor rdi, r15
    rdi = t102;

    // 0x141fa9f73: imul rdi, r15
    rdi = t103;

    // 0x141fa9f77: mov rcx, rdi
    rcx = v4582;

    // 0x141fa9f7a: shr rcx, 0x3c
    rcx = t104;

    // 0x141fa9f7e: mov r13, rdi
    r13 = v4582;

    // 0x141fa9f81: shr r13, 0x20
    r13 = t105;

    // 0x141fa9f85: shr r13, cl
    r13 = t106;

    // 0x141fa9f88: or rbx, r8
    rbx = t107;

    // 0x141fa9f8b: xor r13, rdi
    r13 = t108;

    // 0x141fa9f8e: imul r13, r15
    r13 = t109;

    // 0x141fa9f92: xor r13, r11
    r13 = t110;

    // 0x141fa9f9f: xor rcx, r13
    rcx = t111;

    // 0x141fa9fa2: or rcx, rbx
    rcx = t112;

    // 0x141fa9fa5: not dl
    rdx = t113;

    // 0x141fa9fa7: setne bl
    rbx = t114;

    // 0x141fa9faa: and bl, dl
    rbx = t115;

    // 0x141fa9fac: xor sil, bl
    rsi = t116;

    // 0x141fa9faf: and sil, al
    rsi = t117;

    // 0x141fa9fbc: mov r8, r14
    r8 = v3773;

    // 0x141fa9fc6: mov rcx, r8
    rcx = v4688;

    // 0x141fa9fcd: mov rdx, r8
    rdx = v4688;

    // 0x141fa9fe1: mov r15, r14
    r15 = v3773;

    // 0x141fa9feb: mov rcx, r15
    rcx = v4728;

    // 0x141fa9ff2: mov rax, r15
    rax = v4728;

    // 0x141faa01a: mov r10, rcx
    r10 = v4788;

    // 0x141faa02b: mov rdi, r14
    rdi = v3773;

    // 0x141faa035: mov rcx, rdi
    rcx = v4819;

    // 0x141faa03c: mov r8, rdi
    r8 = v4819;

    // 0x141faa05d: mov r11, rcx
    r11 = v4868;

    // 0x141faa06e: mov rdi, r14
    rdi = v3773;

    // 0x141faa078: mov rcx, rdi
    rcx = v4899;

    // 0x141faa07f: mov r8, rdi
    r8 = v4899;

    // 0x141faa086: shr r8, cl
    r8 = v4914;

    // 0x141faa0a4: xor sil, bl
    rsi = t118;

    // 0x141faa0a7: movzx ecx, sil
    rcx = t119;

    // 0x141faa0ae: mov rdx, qword ptr [rbp - 8]
    rdx = v2876;

    // 0x141faa0b8: mov rbx, r9
    rbx = v4204;

    // 0x141faa0bf: mov rcx, r11
    rcx = v4875;

    // 0x141faa0df: mov rsi, r14
    rsi = v3773;

    // 0x141faa0e9: mov rcx, rsi
    rcx = v5048;

    // 0x141faa0f0: mov rdi, rsi
    rdi = v5048;

    // 0x141faa108: mov rax, rdi
    rax = v5088;

    // 0x141faa10b: sub rax, r12
    rax = t120;

    // 0x141faa10e: sub rax, rbx
    rax = v5108;

    // 0x141faa11b: add r9, rax
    r9 = t121;

    // 0x141faa128: mov r11, r14
    r11 = v3773;

    // 0x141faa132: mov rcx, r11
    rcx = v5145;

    // 0x141faa139: mov rsi, r11
    rsi = v5145;

    // 0x141faa14d: mov rax, r14
    rax = v3773;

    // 0x141faa157: mov rcx, rax
    rcx = v5185;

    // 0x141faa15e: mov rdx, rax
    rdx = v5185;

    // 0x141faa190: mov r8, r14
    r8 = v3773;

    // 0x141faa19a: mov rcx, r8
    rcx = v5263;

    // 0x141faa1a1: mov r11, r8
    r11 = v5263;

    // 0x141faa1cc: mov r11, r14
    r11 = v3773;

    // 0x141faa1d6: mov rcx, r11
    rcx = v5330;

    // 0x141faa1dd: mov r15, r11
    r15 = v5330;

    // 0x141faa205: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3930;

    // 0x141faa20c: mov r10, qword ptr [rbp - 0x20]
    r10 = v2807;

    // 0x141faa217: add r15, r12
    r15 = v4131;

    // 0x141faa224: sub rsi, r15
    rsi = t122;

    // 0x141faa240: mov r11, rax
    r11 = v5458;

    // 0x141faa24d: mov rax, r14
    rax = v3773;

    // 0x141faa257: mov rcx, rax
    rcx = v5478;

    // 0x141faa25e: mov r8, rax
    r8 = v5478;

    // 0x141faa272: sub r8, r12
    r8 = t123;

    // 0x141faa275: sub r8, rbx
    r8 = v5525;

    // 0x141faa278: sub r8, r9
    r8 = v5533;

    // 0x141faa27b: sub r8, rsi
    r8 = v5541;

    // 0x141faa288: add rax, r8
    rax = t124;

    // 0x141faa28b: add r15, qword ptr [rbp - 0x58]
    r15 = t125;

    // 0x141faa28f: add r15, rsi
    r15 = v5567;

    // 0x141faa29c: add rcx, r15
    rcx = t126;

    // 0x141faa29f: mov r15, r11
    r15 = v5465;

    // 0x141faa2aa: add rcx, rax
    rcx = v5585;

    // 0x141faa2b1: mov r8, qword ptr [rbp - 0x28]
    r8 = v3801;

    // 0x141faa2b5: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3747;

    // 0x141faa2bc: sub rcx, r8
    rcx = t127;

    // 0x141faa2bf: mov r11, qword ptr [rbp - 0x40]
    r11 = v4986;

    // 0x141faa2c3: or r11, r13
    r11 = v5030;

    // 0x141faa2c6: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3678;

    // 0x141faa2ca: mov rax, rdx
    rax = v5650;

    // 0x141faa2cd: mov rbx, qword ptr [rbp - 0x88]
    rbx = v4099;

    // 0x141faa2d4: or rax, rbx
    rax = v5652;

    // 0x141faa2d7: or rax, r11
    rax = v5656;

    // 0x141faa2da: imul rax, rcx
    rax = t128;

    // 0x141faa2e8: mov rcx, r10
    rcx = v5401;

    // 0x141faa2ee: sub rdi, r8
    rdi = t129;

    // 0x141faa2f1: sub rdi, rax
    rdi = t130;

    // 0x141faa2f4: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2673;

    // 0x141faa302: add r12, rdi
    r12 = t131;

    // 0x141faa305: mov r10, r15
    r10 = v5593;

    // 0x141faa308: or r10, qword ptr [rbp - 0x38]
    r10 = v5430;

    // 0x141faa30c: add rax, r8
    rax = t132;

    // 0x141faa313: add r12, rax
    r12 = v5722;

    // 0x141faa316: mov rax, qword ptr [rbp - 0x18]
    rax = v3760;

    // 0x141faa31a: sub r14, rax
    r14 = t133;

    // 0x141faa321: add r14, rax
    r14 = v5742;

    // 0x141faa328: mov rax, rbx
    rax = v5654;

    // 0x141faa32b: mov r9, qword ptr [rbp - 0x50]
    r9 = v2792;

    // 0x141faa341: add rdi, r9
    rdi = v5777;

    // 0x141faa360: add r8, r15
    r8 = v5799;

    // 0x141faa367: add rdi, r8
    rdi = v5789;

    // 0x141faa36a: sub r15, r8
    r15 = v5805;

    // 0x141faa371: add r15, rdi
    r15 = v5821;

    // 0x141faa381: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3775;

    // 0x141faa388: sub rax, rcx
    rax = t134;

    // 0x141faa395: add r14, rax
    r14 = t135;

    // 0x141faa39c: add r14, rcx
    r14 = v5858;

    // 0x141faa3a9: mov rax, qword ptr [rbp - 0xd0]
    rax = v2805;

    // 0x141faa3b4: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3424;

    // 0x141faa3be: mov r8, rax
    r8 = v5900;

    // 0x141faa3c1: imul r8, rdx
    r8 = t136;

    // 0x141faa3c8: add r9, r8
    r9 = t137;

    // 0x141faa3cb: sub rdi, r8
    rdi = t138;

    // 0x141faa3ce: sub rax, r8
    rax = t139;

    // 0x141faa3d5: add r9, rdi
    r9 = v5922;

    // 0x141faa3d8: sub rax, rdi
    rax = v5938;

    // 0x141faa3db: mov rdi, r11
    rdi = v5643;

    // 0x141faa3de: or rdi, r10
    rdi = v5715;

    // 0x141faa3e5: add rax, r9
    rax = v5950;

    // 0x141faa3f2: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3788;

    // 0x141faa3f9: imul rdi, rcx
    rdi = t140;

    // 0x141faa407: add r8, rdi
    r8 = t141;

    // 0x141faa418: imul r9, rcx
    r9 = t142;

    // 0x141faa41c: sub r9, r8
    r9 = v6011;

    // 0x141faa429: add rdi, r9
    rdi = t143;

    // 0x141faa42c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4986;

    // 0x141faa434: sub r9, rdi
    r9 = v6015;

    // 0x141faa437: add rdi, r8
    rdi = v6005;

    // 0x141faa43e: add rdi, r9
    rdi = v6055;

    // 0x141faa441: add rcx, rdi
    rcx = v5989;

    // 0x141faa44b: add rdi, rcx
    rdi = v6067;

    // 0x141faa44e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4948;

    // 0x141faa45a: mov rcx, qword ptr [rbp - 8]
    rcx = v5610;

    // 0x141faa465: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5756;

    // 0x141faa489: setne al
    rax = t144;

    // 0x141faa48c: mov r8, qword ptr [rbp - 0xe0]
    r8 = v2846;

    // 0x141faa493: or al, r8b
    rax = t144;

    // 0x141faa496: mov ecx, dword ptr [rbp - 0x2c]
    rcx = t119;

    // 0x141faa499: not cl
    rcx = t145;

    // 0x141faa49b: or cl, r8b
    rcx = t146;

    // 0x141faa49e: movzx ecx, cl
    rcx = t147;

    // 0x141faa4a4: and eax, ecx
    rax = t148;

    // 0x141faa4a6: or rax, r10
    rax = v6221;

    // 0x141faa4b3: imul rcx, rax
    rcx = t149;

    // 0x141faa4c1: add rax, rcx
    rax = t150;

    // 0x141faa4c4: imul rax, qword ptr [rbp - 0x28]
    rax = t151;

    // 0x141faa4da: mov r9, qword ptr [rbp - 0x98]
    r9 = v3814;

    // 0x141faa4e1: mov rcx, r9
    rcx = v6268;

    // 0x141faa4e4: imul rcx, rax
    rcx = t152;

    // 0x141faa4e8: add rax, rcx
    rax = t153;

    // 0x141faa4eb: inc rax
    rax = t154;

    // 0x141faa4fc: mov rdi, r9
    rdi = v6268;

    // 0x141faa4ff: imul rdi, rcx
    rdi = t155;

    // 0x141faa503: sub rdi, rax
    rdi = v6299;

    // 0x141faa506: add rcx, rdi
    rcx = t156;

    // 0x141faa509: inc rcx
    rcx = t157;

    // 0x141faa510: sub rdi, rcx
    rdi = v6303;

    // 0x141faa513: add rcx, rax
    rcx = v6291;

    // 0x141faa51a: add rcx, rdi
    rcx = v6346;

    // 0x141faa51d: add r9, rcx
    r9 = v6268;

    // 0x141faa527: add rcx, r9
    rcx = v6358;

    // 0x141faa531: mov rax, qword ptr [rbp - 0x20]
    rax = v2807;

    // 0x141faa53d: or rax, r8
    rax = v6194;

    // 0x141faa540: mov r12, qword ptr [rbp - 0x38]
    r12 = v5430;

    // 0x141faa544: or rax, r12
    rax = v6410;

    // 0x141faa547: mov r15, qword ptr [rbp - 0x10]
    r15 = v5465;

    // 0x141faa54b: or rax, r15
    rax = v6419;

    // 0x141faa54e: or rax, r11
    rax = v6428;

    // 0x141faa55b: imul rcx, rax
    rcx = v6442;

    // 0x141faa56c: imul rax, qword ptr [rbp - 0xb8]
    rax = v3816;

    // 0x141faa585: imul rcx, qword ptr [rbp - 0x48]
    rcx = t158;

    // 0x141faa594: add rax, rcx
    rax = t159;

    // 0x141faa59b: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3829;

    // 0x141faa5b4: add r8, r14
    r8 = v6493;

    // 0x141faa5c1: imul r9, r14
    r9 = t160;

    // 0x141faa5d3: add r9, r14
    r9 = v6515;

    // 0x141faa5da: add r8, r9
    r8 = v6505;

    // 0x141faa5dd: sub r14, r9
    r14 = v6521;

    // 0x141faa5e4: add r14, r8
    r14 = v6537;

    // 0x141faa5ee: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3801;

    // 0x141faa5f2: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3842;

    // 0x141faa5f9: sub rdi, r8
    rdi = t161;

    // 0x141faa600: add rdi, r8
    rdi = v6578;

    // 0x141faa634: add r9, r8
    r9 = v6625;

    // 0x141faa63b: add rdi, qword ptr [rbp - 0x58]
    rdi = v3734;

    // 0x141faa64c: add r8, r9
    r8 = v6655;

    // 0x141faa656: sub rcx, rax
    rcx = v6475;

    // 0x141faa663: add rdi, rcx
    rdi = t162;

    // 0x141faa66a: sub rcx, rdi
    rcx = v6682;

    // 0x141faa677: add rdx, rcx
    rdx = t163;

    // 0x141faa67e: sub rcx, rdx
    rcx = v6704;

    // 0x141faa68b: add r8, rcx
    r8 = t164;

    // 0x141faa692: add rax, qword ptr [rbp - 0xd8]
    rax = v3715;

    // 0x141faa699: add rax, rdi
    rax = v6748;

    // 0x141faa69c: add rax, rdx
    rax = v6756;

    // 0x141faa69f: add rax, r8
    rax = v6764;

    // 0x141faa6ac: add rcx, rax
    rcx = t165;

    // 0x141faa6af: add rcx, qword ptr [rbp - 8]
    rcx = t166;

    // 0x141faa6b3: mov r12, rsi
    r12 = v5701;

    // 0x141faa6bd: pop rbp
    rbp = v2057;

    // 0x1403f1659: mov rsp, r12
    rsp = v6798;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5734;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6135;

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
    r9 = v5882;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5979;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6087;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6251;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6378;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6458;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6557;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6592;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f1669: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t167;
    *(uint8_t*)0x7fff001fee4e = t168;
    *(uint8_t*)0x7fff001fee4d = t169;
    *(uint8_t*)0x7fff001fee4c = t170;
    *(uint8_t*)0x7fff001fee4b = t171;
    *(uint8_t*)0x7fff001fee4a = t172;
    *(uint8_t*)0x7fff001fee49 = t173;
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
    *(uint8_t*)0x7fff001fee77 = t174;
    *(uint8_t*)0x7fff001fee76 = t175;
    *(uint8_t*)0x7fff001fee75 = t176;
    *(uint8_t*)0x7fff001fee74 = t177;
    *(uint8_t*)0x7fff001fee73 = t178;
    *(uint8_t*)0x7fff001fee72 = t179;
    *(uint8_t*)0x7fff001fee71 = t180;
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
    *(uint8_t*)0x7fff001fee97 = t181;
    *(uint8_t*)0x7fff001fee96 = t182;
    *(uint8_t*)0x7fff001fee95 = t183;
    *(uint8_t*)0x7fff001fee94 = t184;
    *(uint8_t*)0x7fff001fee93 = t185;
    *(uint8_t*)0x7fff001fee92 = t186;
    *(uint8_t*)0x7fff001fee91 = t187;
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
    *(uint8_t*)0x7fff001feecf = t188;
    *(uint8_t*)0x7fff001feece = t189;
    *(uint8_t*)0x7fff001feecd = t190;
    *(uint8_t*)0x7fff001feecc = t191;
    *(uint8_t*)0x7fff001feecb = t192;
    *(uint8_t*)0x7fff001feeca = t193;
    *(uint8_t*)0x7fff001feec9 = t194;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t195;
    *(uint8_t*)0x7fff001fee26 = t196;
    *(uint8_t*)0x7fff001fee25 = t197;
    *(uint8_t*)0x7fff001fee24 = t198;
    *(uint8_t*)0x7fff001fee23 = t199;
    *(uint8_t*)0x7fff001fee22 = t200;
    *(uint8_t*)0x7fff001fee21 = t201;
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
    *(uint8_t*)0x7fff001fef2f = t202;
    *(uint8_t*)0x7fff001fef2e = t203;
    *(uint8_t*)0x7fff001fef2d = t204;
    *(uint8_t*)0x7fff001fef2c = t205;
    *(uint8_t*)0x7fff001fef2b = t206;
    *(uint8_t*)0x7fff001fef2a = t207;
    *(uint8_t*)0x7fff001fef29 = t208;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t209;
    *(uint8_t*)0x7fff001fef3e = t210;
    *(uint8_t*)0x7fff001fef3d = t211;
    *(uint8_t*)0x7fff001fef3c = t212;
    *(uint8_t*)0x7fff001fef3b = t213;
    *(uint8_t*)0x7fff001fef3a = t214;
    *(uint8_t*)0x7fff001fef39 = t215;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t216;
    *(uint8_t*)0x7fff001fef46 = t217;
    *(uint8_t*)0x7fff001fef45 = t218;
    *(uint8_t*)0x7fff001fef44 = t219;
    *(uint8_t*)0x7fff001fef43 = t220;
    *(uint8_t*)0x7fff001fef42 = t221;
    *(uint8_t*)0x7fff001fef41 = t222;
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
    *(uint8_t*)0x7fff001fef67 = t223;
    *(uint8_t*)0x7fff001fef66 = t224;
    *(uint8_t*)0x7fff001fef65 = t225;
    *(uint8_t*)0x7fff001fef64 = t226;
    *(uint8_t*)0x7fff001fef63 = t227;
    *(uint8_t*)0x7fff001fef62 = t228;
    *(uint8_t*)0x7fff001fef61 = t229;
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
    *(uint8_t*)0x7fff001fef97 = t230;
    *(uint8_t*)0x7fff001fef96 = t231;
    *(uint8_t*)0x7fff001fef95 = t232;
    *(uint8_t*)0x7fff001fef94 = t233;
    *(uint8_t*)0x7fff001fef93 = t234;
    *(uint8_t*)0x7fff001fef92 = t235;
    *(uint8_t*)0x7fff001fef91 = t236;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t237;
    *(uint8_t*)0x7fff001fef9e = t238;
    *(uint8_t*)0x7fff001fef9d = t239;
    *(uint8_t*)0x7fff001fef9c = t240;
    *(uint8_t*)0x7fff001fef9b = t241;
    *(uint8_t*)0x7fff001fef9a = t242;
    *(uint8_t*)0x7fff001fef99 = t243;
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
    *(uint8_t*)0x7fff001fefb7 = t244;
    *(uint8_t*)0x7fff001fefb6 = t245;
    *(uint8_t*)0x7fff001fefb5 = t246;
    *(uint8_t*)0x7fff001fefb4 = t247;
    *(uint8_t*)0x7fff001fefb3 = t248;
    *(uint8_t*)0x7fff001fefb2 = t249;
    *(uint8_t*)0x7fff001fefb1 = t250;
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

    // 0x1403a5edc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414df353: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414df364: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141fa99a5: push rbp
    *(uint8_t*)0x7fff001fee37 = t223;
    *(uint8_t*)0x7fff001fee36 = t224;
    *(uint8_t*)0x7fff001fee35 = t225;
    *(uint8_t*)0x7fff001fee34 = t226;
    *(uint8_t*)0x7fff001fee33 = t227;
    *(uint8_t*)0x7fff001fee32 = t228;
    *(uint8_t*)0x7fff001fee31 = t229;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141fa99b8: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x141fa99cc: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x20;
    *(uint8_t*)0x7fff001fee16 = 0x8d;
    *(uint8_t*)0x7fff001fee15 = 0xe2;
    *(uint8_t*)0x7fff001fee14 = 0xa5;
    *(uint8_t*)0x7fff001fee13 = 0xfa;
    *(uint8_t*)0x7fff001fee12 = 0x91;
    *(uint8_t*)0x7fff001fee11 = 0xfd;
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x141fa99e9: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x7ee26d9d260178a7;

    // 0x141fa99f0: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2846;

    // 0x141fa9a03: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x7ee26d9d260178a8;

    // 0x141fa9a0a: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2876;

    // 0x141fa9a3c: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x141fa9abe: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fa9ac7: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fa9b0a: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fa9b13: test ebx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fa9b29: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fa9b36: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fa9b92: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0xa3;
    *(uint8_t*)0x7fff001fed8e = 0x6c;
    *(uint8_t*)0x7fff001fed8d = 0x94;
    *(uint8_t*)0x7fff001fed8c = 0xc2;
    *(uint8_t*)0x7fff001fed8b = 0x1f;
    *(uint8_t*)0x7fff001fed8a = 0x10;
    *(uint8_t*)0x7fff001fed89 = 0x34;
    *(uint64_t*)0x7fff001fed88 = v3424;

    // 0x141fa9c59: cmp r9, rcx
    *(bytes<0>*)<sym> = t251;

    // 0x141fa9c64: and ecx, eax
    *(bytes<0>*)<sym> = t252;

    // 0x141fa9c77: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t253;
    *(uint8_t*)0x7fff001fedee = t254;
    *(uint8_t*)0x7fff001feded = t255;
    *(uint8_t*)0x7fff001fedec = t256;
    *(uint8_t*)0x7fff001fedeb = t257;
    *(uint8_t*)0x7fff001fedea = t258;
    *(uint8_t*)0x7fff001fede9 = t259;
    *(uint64_t*)0x7fff001fede8 = v3678;

    // 0x141fa9c7b: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x141fa9c87: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t260;
    *(uint8_t*)0x7fff001fed5e = t261;
    *(uint8_t*)0x7fff001fed5d = t262;
    *(uint8_t*)0x7fff001fed5c = t263;
    *(uint8_t*)0x7fff001fed5b = t264;
    *(uint8_t*)0x7fff001fed5a = t265;
    *(uint8_t*)0x7fff001fed59 = t266;
    *(uint64_t*)0x7fff001fed58 = v3715;

    // 0x141fa9c92: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xeb;
    *(uint8_t*)0x7fff001fedde = 0xcf;
    *(uint8_t*)0x7fff001feddd = 0x86;
    *(uint8_t*)0x7fff001feddc = 0x64;
    *(uint8_t*)0x7fff001feddb = 0xa0;
    *(uint8_t*)0x7fff001fedda = 0x5f;
    *(uint8_t*)0x7fff001fedd9 = 0x5f;
    *(uint64_t*)0x7fff001fedd8 = v3734;

    // 0x141fa9c9b: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t267;
    *(uint8_t*)0x7fff001feda6 = t268;
    *(uint8_t*)0x7fff001feda5 = t269;
    *(uint8_t*)0x7fff001feda4 = t270;
    *(uint8_t*)0x7fff001feda3 = t271;
    *(uint8_t*)0x7fff001feda2 = t272;
    *(uint8_t*)0x7fff001feda1 = t273;
    *(uint64_t*)0x7fff001feda0 = v3747;

    // 0x141fa9ca7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t274;
    *(uint8_t*)0x7fff001fee1e = t275;
    *(uint8_t*)0x7fff001fee1d = t276;
    *(uint8_t*)0x7fff001fee1c = t277;
    *(uint8_t*)0x7fff001fee1b = t278;
    *(uint8_t*)0x7fff001fee1a = t279;
    *(uint8_t*)0x7fff001fee19 = t280;
    *(uint64_t*)0x7fff001fee18 = v3760;

    // 0x141fa9cb8: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t281;
    *(uint8_t*)0x7fff001fed96 = t282;
    *(uint8_t*)0x7fff001fed95 = t283;
    *(uint8_t*)0x7fff001fed94 = t284;
    *(uint8_t*)0x7fff001fed93 = t285;
    *(uint8_t*)0x7fff001fed92 = t286;
    *(uint8_t*)0x7fff001fed91 = t287;
    *(uint64_t*)0x7fff001fed90 = v3775;

    // 0x141fa9cc7: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t288;
    *(uint8_t*)0x7fff001fed86 = t289;
    *(uint8_t*)0x7fff001fed85 = t290;
    *(uint8_t*)0x7fff001fed84 = t291;
    *(uint8_t*)0x7fff001fed83 = t292;
    *(uint8_t*)0x7fff001fed82 = t293;
    *(uint8_t*)0x7fff001fed81 = t294;
    *(uint64_t*)0x7fff001fed80 = v3788;

    // 0x141fa9cd6: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t295;
    *(uint8_t*)0x7fff001fee0e = t296;
    *(uint8_t*)0x7fff001fee0d = t297;
    *(uint8_t*)0x7fff001fee0c = t298;
    *(uint8_t*)0x7fff001fee0b = t299;
    *(uint8_t*)0x7fff001fee0a = t300;
    *(uint8_t*)0x7fff001fee09 = t301;
    *(uint64_t*)0x7fff001fee08 = v3801;

    // 0x141fa9cea: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t302;
    *(uint8_t*)0x7fff001fed7e = t303;
    *(uint8_t*)0x7fff001fed7d = t304;
    *(uint8_t*)0x7fff001fed7c = t305;
    *(uint8_t*)0x7fff001fed7b = t306;
    *(uint8_t*)0x7fff001fed7a = t307;
    *(uint8_t*)0x7fff001fed79 = t308;
    *(uint64_t*)0x7fff001fed78 = v3816;

    // 0x141fa9cf9: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t309;
    *(uint8_t*)0x7fff001fed76 = t310;
    *(uint8_t*)0x7fff001fed75 = t311;
    *(uint8_t*)0x7fff001fed74 = t312;
    *(uint8_t*)0x7fff001fed73 = t313;
    *(uint8_t*)0x7fff001fed72 = t314;
    *(uint8_t*)0x7fff001fed71 = t315;
    *(uint64_t*)0x7fff001fed70 = v3829;

    // 0x141fa9d08: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t316;
    *(uint8_t*)0x7fff001fed6e = t317;
    *(uint8_t*)0x7fff001fed6d = t318;
    *(uint8_t*)0x7fff001fed6c = t319;
    *(uint8_t*)0x7fff001fed6b = t320;
    *(uint8_t*)0x7fff001fed6a = t321;
    *(uint8_t*)0x7fff001fed69 = t322;
    *(uint64_t*)0x7fff001fed68 = v3842;

    // 0x141fa9d19: mov qword ptr [rax + r10], r11
    *(uint8_t*)0x7fff001ff00f = 0xa3;
    *(uint8_t*)0x7fff001ff00e = 0x6c;
    *(uint8_t*)0x7fff001ff00d = 0x94;
    *(uint8_t*)0x7fff001ff00c = 0xc2;
    *(uint8_t*)0x7fff001ff00b = 0x1f;
    *(uint8_t*)0x7fff001ff00a = 0x10;
    *(uint8_t*)0x7fff001ff009 = 0x34;
    *(uint64_t*)0x7fff001ff008 = v3431;

    // 0x141fa9d5d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5aaf7f2eae3c8760;

    // 0x141fa9d74: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3930;

    // 0x141fa9dc6: mov qword ptr [rax + r12], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3973;

    // 0x141fa9deb: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4099;

    // 0x141fa9e2a: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t323;
    *(uint8_t*)0x7fff001fed9e = t324;
    *(uint8_t*)0x7fff001fed9d = t325;
    *(uint8_t*)0x7fff001fed9c = t326;
    *(uint8_t*)0x7fff001fed9b = t327;
    *(uint8_t*)0x7fff001fed9a = t328;
    *(uint8_t*)0x7fff001fed99 = t329;
    *(uint64_t*)0x7fff001fed98 = v3814;

    // 0x141fa9e3c: add r11d, eax
    *(bytes<0>*)<sym> = t330;

    // 0x141fa9e66: cmp rdi, rcx
    *(bytes<0>*)<sym> = t331;

    // 0x141fa9e75: cmp rdx, rcx
    *(bytes<0>*)<sym> = t332;

    // 0x141fa9e78: lea edi, [r11 + r8]
    *(bytes<0>*)<sym> = t333;

    // 0x141fa9e7c: adc r11d, r8d
    *(bytes<0>*)<sym> = t334;

    // 0x141fa9ea3: dec r11d
    *(bytes<0>*)<sym> = t335;

    // 0x141fa9ea6: shr r11d, 0x1c
    *(bytes<0>*)<sym> = t336;

    // 0x141fa9eaa: and r11d, 1
    *(bytes<0>*)<sym> = t337;

    // 0x141fa9eb6: xor eax, esi
    *(bytes<0>*)<sym> = t338;

    // 0x141faa01d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x5b;
    *(uint8_t*)0x7fff001fedbe = 0xa3;
    *(uint8_t*)0x7fff001fedbd = 0xdc;
    *(uint8_t*)0x7fff001fedbc = 0x48;
    *(uint8_t*)0x7fff001fedbb = 0x64;
    *(uint8_t*)0x7fff001fedba = 0xb9;
    *(uint8_t*)0x7fff001fedb9 = 0x2;
    *(uint64_t*)0x7fff001fedb8 = v4788;

    // 0x141faa060: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xb3;
    *(uint8_t*)0x7fff001fedc6 = 0xb4;
    *(uint8_t*)0x7fff001fedc5 = 0xe6;
    *(uint8_t*)0x7fff001fedc4 = 0x6e;
    *(uint8_t*)0x7fff001fedc3 = 0xce;
    *(uint8_t*)0x7fff001fedc2 = 0x15;
    *(uint8_t*)0x7fff001fedc1 = 0xe9;
    *(uint64_t*)0x7fff001fedc0 = v4868;

    // 0x141faa0a0: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x4c;
    *(uint8_t*)0x7fff001fedce = 0xb8;
    *(uint8_t*)0x7fff001fedcd = 0xed;
    *(uint8_t*)0x7fff001fedcc = 0x5e;
    *(uint8_t*)0x7fff001fedcb = 0x63;
    *(uint8_t*)0x7fff001fedca = 0x25;
    *(uint8_t*)0x7fff001fedc9 = 0xd1;
    *(uint64_t*)0x7fff001fedc8 = v4948;

    // 0x141faa0a7: movzx ecx, sil
    *(bytes<0>*)<sym> = t339;
    *(bytes<0>*)<sym> = t340;

    // 0x141faa0ab: mov dword ptr [rbp - 0x2c], ecx
    *(uint8_t*)0x7fff001fee07 = t341;
    *(uint8_t*)0x7fff001fee06 = t342;
    *(uint8_t*)0x7fff001fee05 = t343;
    *(uint8_t*)0x7fff001fee04 = v4973;
    *(uint32_t*)0x7fff001fee04 = v4974;

    // 0x141faa0b4: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4986;

    // 0x141faa104: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0xea;
    *(uint8_t*)0x7fff001fedd6 = 0xf7;
    *(uint8_t*)0x7fff001fedd5 = 0x38;
    *(uint8_t*)0x7fff001fedd4 = 0xa4;
    *(uint8_t*)0x7fff001fedd3 = 0xec;
    *(uint8_t*)0x7fff001fedd2 = 0xe1;
    *(uint8_t*)0x7fff001fedd1 = 0xda;
    *(uint64_t*)0x7fff001fedd0 = v5088;

    // 0x141faa22b: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5430;

    // 0x141faa2a2: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5465;

    // 0x141faa2ad: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t344;
    *(uint8_t*)0x7fff001fee2e = t345;
    *(uint8_t*)0x7fff001fee2d = t346;
    *(uint8_t*)0x7fff001fee2c = t347;
    *(uint8_t*)0x7fff001fee2b = t348;
    *(uint8_t*)0x7fff001fee2a = t349;
    *(uint8_t*)0x7fff001fee29 = t350;
    *(uint64_t*)0x7fff001fee28 = v5610;

    // 0x141faa324: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t351;
    *(uint8_t*)0x7fff001fee1e = t352;
    *(uint8_t*)0x7fff001fee1d = t353;
    *(uint8_t*)0x7fff001fee1c = t354;
    *(uint8_t*)0x7fff001fee1b = t355;
    *(uint8_t*)0x7fff001fee1a = t356;
    *(uint8_t*)0x7fff001fee19 = t357;
    *(uint64_t*)0x7fff001fee18 = v5756;

    // 0x141faa45e: mov qword ptr [rsi], rcx
    *(uint8_t*)0x7fff001fee47 = t358;
    *(uint8_t*)0x7fff001fee46 = t359;
    *(uint8_t*)0x7fff001fee45 = t360;
    *(uint8_t*)0x7fff001fee44 = t361;
    *(uint8_t*)0x7fff001fee43 = t362;
    *(uint8_t*)0x7fff001fee42 = t363;
    *(uint8_t*)0x7fff001fee41 = t364;
    *(uint64_t*)0x7fff001fee40 = v6111;

    // 0x141faa461: mov qword ptr [rsi + 8], r12
    *(uint8_t*)0x7fff001fee4f = t365;
    *(uint8_t*)0x7fff001fee4e = t366;
    *(uint8_t*)0x7fff001fee4d = t367;
    *(uint8_t*)0x7fff001fee4c = t368;
    *(uint8_t*)0x7fff001fee4b = t369;
    *(uint8_t*)0x7fff001fee4a = t370;
    *(uint8_t*)0x7fff001fee49 = t371;
    *(uint64_t*)0x7fff001fee48 = v5734;

    // 0x141faa469: mov qword ptr [rsi + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t372;
    *(uint8_t*)0x7fff001fee76 = t373;
    *(uint8_t*)0x7fff001fee75 = t374;
    *(uint8_t*)0x7fff001fee74 = t375;
    *(uint8_t*)0x7fff001fee73 = t376;
    *(uint8_t*)0x7fff001fee72 = t377;
    *(uint8_t*)0x7fff001fee71 = t378;
    *(uint64_t*)0x7fff001fee70 = v6135;

    // 0x141faa46d: mov qword ptr [rsi + 0xa8], r15
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v5841;

    // 0x141faa474: mov qword ptr [rsi + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t379;
    *(uint8_t*)0x7fff001fef2e = t380;
    *(uint8_t*)0x7fff001fef2d = t381;
    *(uint8_t*)0x7fff001fef2c = t382;
    *(uint8_t*)0x7fff001fef2b = t383;
    *(uint8_t*)0x7fff001fef2a = t384;
    *(uint8_t*)0x7fff001fef29 = t385;
    *(uint64_t*)0x7fff001fef28 = v5882;

    // 0x141faa47b: mov qword ptr [rsi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t386;
    *(uint8_t*)0x7fff001fef36 = t387;
    *(uint8_t*)0x7fff001fef35 = t388;
    *(uint8_t*)0x7fff001fef34 = t389;
    *(uint8_t*)0x7fff001fef33 = t390;
    *(uint8_t*)0x7fff001fef32 = t391;
    *(uint8_t*)0x7fff001fef31 = t392;
    *(uint64_t*)0x7fff001fef30 = v5979;

    // 0x141faa482: mov qword ptr [rsi + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t393;
    *(uint8_t*)0x7fff001fef3e = t394;
    *(uint8_t*)0x7fff001fef3d = t395;
    *(uint8_t*)0x7fff001fef3c = t396;
    *(uint8_t*)0x7fff001fef3b = t397;
    *(uint8_t*)0x7fff001fef3a = t398;
    *(uint8_t*)0x7fff001fef39 = t399;
    *(uint64_t*)0x7fff001fef38 = v6087;

    // 0x141faa49e: movzx ecx, cl
    *(bytes<0>*)<sym> = t400;
    *(bytes<0>*)<sym> = t401;

    // 0x141faa4a4: and eax, ecx
    *(bytes<0>*)<sym> = t402;

    // 0x141faa4c9: mov qword ptr [rsi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t403;
    *(uint8_t*)0x7fff001fef46 = t404;
    *(uint8_t*)0x7fff001fef45 = t405;
    *(uint8_t*)0x7fff001fef44 = t406;
    *(uint8_t*)0x7fff001fef43 = t407;
    *(uint8_t*)0x7fff001fef42 = t408;
    *(uint8_t*)0x7fff001fef41 = t409;
    *(uint64_t*)0x7fff001fef40 = v6251;

    // 0x141faa52a: mov qword ptr [rsi + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t410;
    *(uint8_t*)0x7fff001fef66 = t411;
    *(uint8_t*)0x7fff001fef65 = t412;
    *(uint8_t*)0x7fff001fef64 = t413;
    *(uint8_t*)0x7fff001fef63 = t414;
    *(uint8_t*)0x7fff001fef62 = t415;
    *(uint8_t*)0x7fff001fef61 = t416;
    *(uint64_t*)0x7fff001fef60 = v6378;

    // 0x141faa574: mov qword ptr [rsi + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t417;
    *(uint8_t*)0x7fff001fef96 = t418;
    *(uint8_t*)0x7fff001fef95 = t419;
    *(uint8_t*)0x7fff001fef94 = t420;
    *(uint8_t*)0x7fff001fef93 = t421;
    *(uint8_t*)0x7fff001fef92 = t422;
    *(uint8_t*)0x7fff001fef91 = t423;
    *(uint64_t*)0x7fff001fef90 = v6458;

    // 0x141faa5e7: mov qword ptr [rsi + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = t424;
    *(uint8_t*)0x7fff001fef9e = t425;
    *(uint8_t*)0x7fff001fef9d = t426;
    *(uint8_t*)0x7fff001fef9c = t427;
    *(uint8_t*)0x7fff001fef9b = t428;
    *(uint8_t*)0x7fff001fef9a = t429;
    *(uint8_t*)0x7fff001fef99 = t430;
    *(uint64_t*)0x7fff001fef98 = v6557;

    // 0x141faa603: mov qword ptr [rsi + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t431;
    *(uint8_t*)0x7fff001fefb6 = t432;
    *(uint8_t*)0x7fff001fefb5 = t433;
    *(uint8_t*)0x7fff001fefb4 = t434;
    *(uint8_t*)0x7fff001fefb3 = t435;
    *(uint8_t*)0x7fff001fefb2 = t436;
    *(uint8_t*)0x7fff001fefb1 = t437;
    *(uint64_t*)0x7fff001fefb0 = v6592;

    // 0x141faa64f: mov qword ptr [rsi + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = 0xc7;
    *(uint8_t*)0x7fff001fefde = 0x2e;
    *(uint8_t*)0x7fff001fefdd = 0x4c;
    *(uint8_t*)0x7fff001fefdc = 0xb4;
    *(uint8_t*)0x7fff001fefdb = 0xc9;
    *(uint8_t*)0x7fff001fefda = 0xa8;
    *(uint8_t*)0x7fff001fefd9 = 0xcb;
    *(uint64_t*)0x7fff001fefd8 = v6663;

    // 0x1403f165c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x16;
    *(uint64_t*)0x7fff001fee38 = 0x1403f1661;

    // 0x1403f1669: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x16;
    *(uint64_t*)0x7fff001feff8 = 0x1403f166d;

    // 0xa36c94c21f1034fd: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t438;
    *(uint8_t*)0xa36c94c21f1034fd = t438;

    // 0xa36c94c21f1034ff: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t439;
    *(uint8_t*)0xa36c94c21f1034fd = t439;

    // 0xa36c94c21f103501: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t440;
    *(uint8_t*)0xa36c94c21f1034fd = t440;

    // 0xa36c94c21f103503: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t441;
    *(uint8_t*)0xa36c94c21f1034fd = t441;

    // 0xa36c94c21f103505: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t442;
    *(uint8_t*)0xa36c94c21f1034fd = t442;

    // 0xa36c94c21f103507: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t443;
    *(uint8_t*)0xa36c94c21f1034fd = t443;

    // 0xa36c94c21f103509: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t444;
    *(uint8_t*)0xa36c94c21f1034fd = t444;

    // 0xa36c94c21f10350b: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t445;
    *(uint8_t*)0xa36c94c21f1034fd = t445;

    // 0xa36c94c21f10350d: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t446;
    *(uint8_t*)0xa36c94c21f1034fd = t446;

    // 0xa36c94c21f10350f: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t447;
    *(uint8_t*)0xa36c94c21f1034fd = t447;

    // 0xa36c94c21f103511: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t448;
    *(uint8_t*)0xa36c94c21f1034fd = t448;

    // 0xa36c94c21f103513: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t449;
    *(uint8_t*)0xa36c94c21f1034fd = t449;

    // 0xa36c94c21f103515: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t450;
    *(uint8_t*)0xa36c94c21f1034fd = t450;

    // 0xa36c94c21f103517: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t451;
    *(uint8_t*)0xa36c94c21f1034fd = t451;

    // 0xa36c94c21f103519: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t452;
    *(uint8_t*)0xa36c94c21f1034fd = t452;

    // 0xa36c94c21f10351b: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t453;
    *(uint8_t*)0xa36c94c21f1034fd = t453;

    // 0xa36c94c21f10351d: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t454;
    *(uint8_t*)0xa36c94c21f1034fd = t454;

    // 0xa36c94c21f10351f: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t455;
    *(uint8_t*)0xa36c94c21f1034fd = t455;

    // 0xa36c94c21f103521: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t456;
    *(uint8_t*)0xa36c94c21f1034fd = t456;

    // 0xa36c94c21f103523: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t457;
    *(uint8_t*)0xa36c94c21f1034fd = t457;

    // 0xa36c94c21f103525: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t458;
    *(uint8_t*)0xa36c94c21f1034fd = t458;

    // 0xa36c94c21f103527: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t459;
    *(uint8_t*)0xa36c94c21f1034fd = t459;

    // 0xa36c94c21f103529: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t460;
    *(uint8_t*)0xa36c94c21f1034fd = t460;

    // 0xa36c94c21f10352b: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t461;
    *(uint8_t*)0xa36c94c21f1034fd = t461;

    // 0xa36c94c21f10352d: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t462;
    *(uint8_t*)0xa36c94c21f1034fd = t462;

    // 0xa36c94c21f10352f: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t463;
    *(uint8_t*)0xa36c94c21f1034fd = t463;

    // 0xa36c94c21f103531: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t464;
    *(uint8_t*)0xa36c94c21f1034fd = t464;

    // 0xa36c94c21f103533: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t465;
    *(uint8_t*)0xa36c94c21f1034fd = t465;

    // 0xa36c94c21f103535: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t466;
    *(uint8_t*)0xa36c94c21f1034fd = t466;

    // 0xa36c94c21f103537: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t467;
    *(uint8_t*)0xa36c94c21f1034fd = t467;

    // 0xa36c94c21f103539: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t468;
    *(uint8_t*)0xa36c94c21f1034fd = t468;

    // 0xa36c94c21f10353b: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t469;
    *(uint8_t*)0xa36c94c21f1034fd = t469;

    // 0xa36c94c21f10353d: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t470;
    *(uint8_t*)0xa36c94c21f1034fd = t470;

    // 0xa36c94c21f10353f: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t471;
    *(uint8_t*)0xa36c94c21f1034fd = t471;

    // 0xa36c94c21f103541: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t472;
    *(uint8_t*)0xa36c94c21f1034fd = t472;

    // 0xa36c94c21f103543: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t473;
    *(uint8_t*)0xa36c94c21f1034fd = t473;

    // 0xa36c94c21f103545: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t474;
    *(uint8_t*)0xa36c94c21f1034fd = t474;

    // 0xa36c94c21f103547: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t475;
    *(uint8_t*)0xa36c94c21f1034fd = t475;

    // 0xa36c94c21f103549: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t476;
    *(uint8_t*)0xa36c94c21f1034fd = t476;

    // 0xa36c94c21f10354b: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t477;
    *(uint8_t*)0xa36c94c21f1034fd = t477;

    // 0xa36c94c21f10354d: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t478;
    *(uint8_t*)0xa36c94c21f1034fd = t478;

    // 0xa36c94c21f10354f: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t479;
    *(uint8_t*)0xa36c94c21f1034fd = t479;

    // 0xa36c94c21f103551: add byte ptr [rax], al
    *(uint8_t*)0xa36c94c21f1034fd = t480;
    *(uint8_t*)0xa36c94c21f1034fd = t480;
```
