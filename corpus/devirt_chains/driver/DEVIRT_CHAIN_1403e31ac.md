# Devirtualized pseudocode — chain driver_1403e31ac

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e31ac` |
| seed | `0xb40f34cd85414d0` |
| insns_emulated | `3361` |
| expected_insns | `811` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1370` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 781 |
| raw mem_writes | 5965 |
| stmts after lifting | 1854 |
| constant-only writes before fold | 942 |
| constant-only writes after fold  | 942 |
| byte-stores coalesced | 92 |
| stmts killed by DCE | 452 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xffffffffffffffff
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1372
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
   t44 = (v3934 - v3909)
   t45 = (v3909 + v3879)
   t46 = (v3340 ^ v4016)
   t47 = (v4018 * v4016)
   t48 = (v4029 >> 0x3c)
   t49 = (v4038 >> 0x20)
   t50 = (v4040 >> (zext<64>(extract<7:0>(v4031)) & 0x3f))
   t51 = (v4047 ^ v4025)
   t52 = (v4065 * v4016)
   t53 = (v4072 ^ v3451)
   t54 = (v4083 + v4076)
   t55 = (v4085 * v3691)
   t56 = (v4117 - v4093)
   t57 = (v4127 + v4093)
   t58 = (v4152 * v3814)
   t59 = (v4184 >> 0x23)
   t60 = zext<?>(v4193)
   t61 = (v4202 - v4131)
   t62 = (v4223 & v4212)
   t63 = (0xffffffffffffffff + v4180)
   t64 = concat(0x0, (((~(v4241) & ~(v4245)) == 1) ? 0x1 : 0x0))
   t65 = (v4247 & v4212)
   t66 = zext<?>(v4266)
   t67 = zext<?>(v4269)
   t68 = (v4287 + v3814)
   t69 = (v4289 + v4280)
   t70 = (v4267 << 0x23)
   t71 = (v4305 | v4225)
   t72 = zext<?>(v4319)
   t73 = zext<?>(v4327)
   t74 = zext<?>(v4335)
   t75 = (v4297 >> 0x3f)
   t76 = zext<?>(v4357)
   t77 = concat(0x0, extract<7:0>(v4335))
   t78 = concat(0x0, (extract<7:0>(v4335) & extract<7:0>(v4350)))
   t79 = (v4383 ^ v4381)
   t80 = (v4385 * v4381)
   t81 = (v4396 >> 0x3c)
   t82 = (v4405 >> 0x20)
   t83 = (v4407 >> (zext<64>(extract<7:0>(v4398)) & 0x3f))
   t84 = concat(0x0, ((extract<7:0>(v4335) & extract<7:0>(v4350)) ^ extract<7:0>(v4335)))
   t85 = (v4414 ^ v4392)
   t86 = (v4428 * v4381)
   t87 = (v4441 ^ v4439)
   t88 = (v4443 * v4439)
   t89 = (v4454 >> 0x3c)
   t90 = (v4463 >> 0x20)
   t91 = (v4465 >> (zext<64>(extract<7:0>(v4456)) & 0x3f))
   t92 = (v4472 ^ v4450)
   t93 = (v4479 * v4439)
   t94 = (v4435 ^ v4486)
   t95 = (v4497 ^ v4490)
   t96 = (v4508 ^ v4506)
   t97 = (v4510 * v4506)
   t98 = (v4521 >> 0x3c)
   t99 = (v4530 >> 0x20)
  t100 = (v4532 >> (zext<64>(extract<7:0>(v4523)) & 0x3f))
  t101 = (v4539 ^ v4517)
  t102 = (v4546 * v4506)
  t103 = (v4553 ^ v4486)
  t104 = (v4564 ^ v4557)
  t105 = (v4312 ^ v4573)
  t106 = (v4575 * v4573)
  t107 = (v4586 >> 0x3c)
  t108 = (v4595 >> 0x20)
  t109 = (v4597 >> (zext<64>(extract<7:0>(v4588)) & 0x3f))
  t110 = (v4566 | v4499)
  t111 = (v4604 ^ v4582)
  t112 = (v4618 * v4573)
  t113 = (v4625 ^ v4486)
  t114 = (v4636 ^ v4629)
  t115 = (v4638 | v4611)
  t116 = concat(0x0, ~(((extract<7:0>(v4335) & extract<7:0>(v4350)) ^ extract<7:0>(v4335))))
  t117 = concat(extract<63:8>(v4611), ((v4650 == 0) ? 0x1 : 0x0))
  t118 = concat(extract<63:8>(v4611), (((v4650 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4335) & extract<7:0>(v4350)) ^ extract<7:0>(v4335)))))
  t119 = concat(0x0, (((v4650 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4335) & extract<7:0>(v4350)) ^ extract<7:0>(v4335)))))
  t120 = concat(0x0, ((((v4650 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4335) & extract<7:0>(v4350)) ^ extract<7:0>(v4335)))) & extract<7:0>(v4350)))
  t121 = concat(0x0, (((((v4650 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4335) & extract<7:0>(v4350)) ^ extract<7:0>(v4335)))) & extract<7:0>(v4350)) ^ (((v4650 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4335) & extract<7:0>(v4350)) ^ extract<7:0>(v4335))))))
  t122 = zext<?>(v4974)
  t123 = zext<?>(v4986)
  t124 = (v5005 * v4987)
  t125 = (v5107 - v4131)
  t126 = (v5109 - v5007)
  t127 = (v5125 + v5117)
  t128 = (v5411 + v4131)
  t129 = (v5421 - v5413)
  t130 = (v5519 - v4131)
  t131 = (v5526 - v5007)
  t132 = (v5542 - v5444)
  t133 = (v5558 + v5550)
  t134 = (v5413 + v3734)
  t135 = (v5568 + v5444)
  t136 = (v5584 + v5576)
  t137 = (v5632 - v5630)
  t138 = (v5653 | v5655)
  t139 = (v5657 | v5644)
  t140 = (v5664 * v5634)
  t141 = (v5679 - v5630)
  t142 = (v5686 - v5671)
  t143 = (v5704 + v5694)
  t144 = (v5671 + v5630)
  t145 = (v5731 + v5723)
  t146 = (v3773 - v5743)
  t147 = (v5753 + v5743)
  t148 = (v5810 * v5644)
  t149 = (v5790 + v5818)
  t150 = (v5806 - v5818)
  t151 = (v5838 + v5822)
  t152 = (v5852 - v5859)
  t153 = (v5869 + v5861)
  t154 = (v5879 + v5859)
  t155 = (v5909 * v5651)
  t156 = (v5899 + v5911)
  t157 = (v5915 - v5911)
  t158 = (v5901 - v5911)
  t159 = (v5923 + v5947)
  t160 = (v5939 - v5947)
  t161 = (v5967 | v5716)
  t162 = (v5959 * v5969)
  t163 = (v5976 + v5951)
  t164 = (v5988 * v5990)
  t165 = (v5996 + v5992)
  t166 = (v6010 * v5990)
  t167 = (v6012 - v6006)
  t168 = (v6024 + v6016)
  t169 = (v6026 * v6034)
  t170 = (v6016 - v6036)
  t171 = (v6036 + v6006)
  t172 = (v5990 + v6060)
  t173 = -(v6060)
  t174 = (v6084 + v6068)
  t175 = concat(extract<63:8>(v5980), 0x1)
  t176 = concat(extract<63:8>(v6204), ~(v4973))
  t177 = zext<?>(v6216)
  t178 = zext<?>(v6221)
  t179 = (v6222 | v5716)
  t180 = (v6236 * v6229)
  t181 = (v6242 + v6238)
  t182 = (v6244 * v3801)
  t183 = (v6271 * v6267)
  t184 = (v6267 + v6273)
  t185 = (v6277 + 0x1)
  t186 = (v6298 * v6296)
  t187 = (v6300 - v6292)
  t188 = (v6296 + v6304)
  t189 = (v6312 + 0x1)
  t190 = (v6320 * v6034)
  t191 = (v6304 - v6327)
  t192 = (v6327 + v6292)
  t193 = (v6269 + v6351)
  t194 = -(v6351)
  t195 = (v6375 + v6359)
  t196 = (v6429 | v5644)
  t197 = (v6443 * v6436)
  t198 = (v6449 + v6445)
  t199 = (v6451 * v3816)
  t200 = (v6474 * v3678)
  t201 = (v6480 + v6476)
  t202 = (v6500 * v6496)
  t203 = (v6502 + v6494)
  t204 = (v6514 * v6494)
  t205 = (v6520 * v6496)
  t206 = (v6516 + v6522)
  t207 = (v6526 * v5644)
  t208 = (v6506 + v6534)
  t209 = (v6522 - v6534)
  t210 = (v6554 + v6538)
  t211 = (v6577 - v6579)
  t212 = (v6589 + v6579)
  t213 = (v6612 * v6034)
  t214 = (v6618 * v6034)
  t215 = (v6626 + v6620)
  t216 = (v6614 + v3734)
  t217 = (v6654 + v6646)
  t218 = (v6476 - v6490)
  t219 = (v6691 + v6683)
  t220 = (v6693 * v5644)
  t221 = (v6683 - v6701)
  t222 = (v6713 + v6705)
  t223 = (v6705 - v6723)
  t224 = (v6735 + v6727)
  t225 = (v6490 + v3715)
  t226 = (v6749 + v6701)
  t227 = (v6757 + v6723)
  t228 = (v6781 + v6773)
  t229 = (v6783 + v5611)
  t230 = extract<63:56>(v2048)
  t231 = extract<55:48>(v2048)
  t232 = extract<47:40>(v2048)
  t233 = extract<39:32>(v2048)
  t234 = extract<31:24>(v2048)
  t235 = extract<23:16>(v2048)
  t236 = extract<15:8>(v2048)
  t237 = extract<63:56>(v2050)
  t238 = extract<55:48>(v2050)
  t239 = extract<47:40>(v2050)
  t240 = extract<39:32>(v2050)
  t241 = extract<31:24>(v2050)
  t242 = extract<23:16>(v2050)
  t243 = extract<15:8>(v2050)
  t244 = extract<63:56>(v2054)
  t245 = extract<55:48>(v2054)
  t246 = extract<47:40>(v2054)
  t247 = extract<39:32>(v2054)
  t248 = extract<31:24>(v2054)
  t249 = extract<23:16>(v2054)
  t250 = extract<15:8>(v2054)
  t251 = extract<63:56>(v2058)
  t252 = extract<55:48>(v2058)
  t253 = extract<47:40>(v2058)
  t254 = extract<39:32>(v2058)
  t255 = extract<31:24>(v2058)
  t256 = extract<23:16>(v2058)
  t257 = extract<15:8>(v2058)
  t258 = extract<63:56>(v2056)
  t259 = extract<55:48>(v2056)
  t260 = extract<47:40>(v2056)
  t261 = extract<39:32>(v2056)
  t262 = extract<31:24>(v2056)
  t263 = extract<23:16>(v2056)
  t264 = extract<15:8>(v2056)
  t265 = extract<63:56>(v2051)
  t266 = extract<55:48>(v2051)
  t267 = extract<47:40>(v2051)
  t268 = extract<39:32>(v2051)
  t269 = extract<31:24>(v2051)
  t270 = extract<23:16>(v2051)
  t271 = extract<15:8>(v2051)
  t272 = extract<63:56>(v2053)
  t273 = extract<55:48>(v2053)
  t274 = extract<47:40>(v2053)
  t275 = extract<39:32>(v2053)
  t276 = extract<31:24>(v2053)
  t277 = extract<23:16>(v2053)
  t278 = extract<15:8>(v2053)
  t279 = extract<63:56>(v2055)
  t280 = extract<55:48>(v2055)
  t281 = extract<47:40>(v2055)
  t282 = extract<39:32>(v2055)
  t283 = extract<31:24>(v2055)
  t284 = extract<23:16>(v2055)
  t285 = extract<15:8>(v2055)
  t286 = extract<63:56>(v2057)
  t287 = extract<55:48>(v2057)
  t288 = extract<47:40>(v2057)
  t289 = extract<39:32>(v2057)
  t290 = extract<31:24>(v2057)
  t291 = extract<23:16>(v2057)
  t292 = extract<15:8>(v2057)
  t293 = extract<63:56>(v2403)
  t294 = extract<55:48>(v2403)
  t295 = extract<47:40>(v2403)
  t296 = extract<39:32>(v2403)
  t297 = extract<31:24>(v2403)
  t298 = extract<23:16>(v2403)
  t299 = extract<15:8>(v2403)
  t300 = extract<63:56>(v2059)
  t301 = extract<55:48>(v2059)
  t302 = extract<47:40>(v2059)
  t303 = extract<39:32>(v2059)
  t304 = extract<31:24>(v2059)
  t305 = extract<23:16>(v2059)
  t306 = extract<15:8>(v2059)
  t307 = extract<63:56>(v2049)
  t308 = extract<55:48>(v2049)
  t309 = extract<47:40>(v2049)
  t310 = extract<39:32>(v2049)
  t311 = extract<31:24>(v2049)
  t312 = extract<23:16>(v2049)
  t313 = extract<15:8>(v2049)
  t314 = (v3656 - v3663)
  t315 = (extract<31:0>(v3675) & extract<31:0>(v3603))
  t316 = extract<63:56>(v3678)
  t317 = extract<55:48>(v3678)
  t318 = extract<47:40>(v3678)
  t319 = extract<39:32>(v3678)
  t320 = extract<31:24>(v3677)
  t321 = extract<23:16>(v3677)
  t322 = extract<15:8>(v3677)
  t323 = extract<63:56>(v3715)
  t324 = extract<55:48>(v3715)
  t325 = extract<47:40>(v3715)
  t326 = extract<39:32>(v3715)
  t327 = extract<31:24>(v3715)
  t328 = extract<23:16>(v3715)
  t329 = extract<15:8>(v3715)
  t330 = extract<63:56>(v3747)
  t331 = extract<55:48>(v3747)
  t332 = extract<47:40>(v3747)
  t333 = extract<39:32>(v3747)
  t334 = extract<31:24>(v3747)
  t335 = extract<23:16>(v3747)
  t336 = extract<15:8>(v3747)
  t337 = extract<63:56>(v3760)
  t338 = extract<55:48>(v3760)
  t339 = extract<47:40>(v3760)
  t340 = extract<39:32>(v3760)
  t341 = extract<31:24>(v3760)
  t342 = extract<23:16>(v3760)
  t343 = extract<15:8>(v3760)
  t344 = extract<63:56>(v3775)
  t345 = extract<55:48>(v3775)
  t346 = extract<47:40>(v3775)
  t347 = extract<39:32>(v3775)
  t348 = extract<31:24>(v3775)
  t349 = extract<23:16>(v3775)
  t350 = extract<15:8>(v3775)
  t351 = extract<63:56>(v3788)
  t352 = extract<55:48>(v3788)
  t353 = extract<47:40>(v3788)
  t354 = extract<39:32>(v3788)
  t355 = extract<31:24>(v3788)
  t356 = extract<23:16>(v3788)
  t357 = extract<15:8>(v3788)
  t358 = extract<63:56>(v3801)
  t359 = extract<55:48>(v3801)
  t360 = extract<47:40>(v3801)
  t361 = extract<39:32>(v3801)
  t362 = extract<31:24>(v3801)
  t363 = extract<23:16>(v3801)
  t364 = extract<15:8>(v3801)
  t365 = extract<63:56>(v3816)
  t366 = extract<55:48>(v3816)
  t367 = extract<47:40>(v3816)
  t368 = extract<39:32>(v3816)
  t369 = extract<31:24>(v3816)
  t370 = extract<23:16>(v3816)
  t371 = extract<15:8>(v3816)
  t372 = extract<63:56>(v3829)
  t373 = extract<55:48>(v3829)
  t374 = extract<47:40>(v3829)
  t375 = extract<39:32>(v3829)
  t376 = extract<31:24>(v3829)
  t377 = extract<23:16>(v3829)
  t378 = extract<15:8>(v3829)
  t379 = extract<63:56>(v3842)
  t380 = extract<55:48>(v3842)
  t381 = extract<47:40>(v3842)
  t382 = extract<39:32>(v3842)
  t383 = extract<31:24>(v3842)
  t384 = extract<23:16>(v3842)
  t385 = extract<15:8>(v3842)
  t386 = extract<63:56>(v3814)
  t387 = extract<55:48>(v3814)
  t388 = extract<47:40>(v3814)
  t389 = extract<39:32>(v3814)
  t390 = extract<31:24>(v3814)
  t391 = extract<23:16>(v3814)
  t392 = extract<15:8>(v3814)
  t393 = extract<31:0>(v4186)
  t394 = -(v4225)
  t395 = (v4251 - v4225)
  t396 = extract<31:0>((v4194 + v4249))
  t397 = ((v4193 + extract<31:0>(v4249)) + zext<?>(v4260))
  t398 = (v4269 - 0x1)
  t399 = (v4319 >> 0x1c)
  t400 = (v4327 & 0x1)
  t401 = extract<31:0>(v4350)
  t402 = (((((v4650 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4335) & extract<7:0>(v4350)) ^ extract<7:0>(v4335)))) & extract<7:0>(v4350)) ^ (((v4650 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4335) & extract<7:0>(v4350)) ^ extract<7:0>(v4335)))))
  t403 = zext<?>(v4973)
  t404 = extract<31:24>(v4974)
  t405 = extract<23:16>(v4974)
  t406 = extract<15:8>(v4974)
  t407 = (v4974 & 0x1)
  t408 = extract<63:56>(v4987)
  t409 = extract<55:48>(v4987)
  t410 = extract<47:40>(v4987)
  t411 = extract<39:32>(v4987)
  t412 = extract<31:24>(v4986)
  t413 = extract<23:16>(v4986)
  t414 = extract<15:8>(v4986)
  t415 = extract<63:56>(v5611)
  t416 = extract<55:48>(v5611)
  t417 = extract<47:40>(v5611)
  t418 = extract<39:32>(v5611)
  t419 = extract<31:24>(v5611)
  t420 = extract<23:16>(v5611)
  t421 = extract<15:8>(v5611)
  t422 = extract<63:56>(v5757)
  t423 = extract<55:48>(v5757)
  t424 = extract<47:40>(v5757)
  t425 = extract<39:32>(v5757)
  t426 = extract<31:24>(v5757)
  t427 = extract<23:16>(v5757)
  t428 = extract<15:8>(v5757)
  t429 = extract<63:56>(v6112)
  t430 = extract<55:48>(v6112)
  t431 = extract<47:40>(v6112)
  t432 = extract<39:32>(v6112)
  t433 = extract<31:24>(v6112)
  t434 = extract<23:16>(v6112)
  t435 = extract<15:8>(v6112)
  t436 = extract<63:56>(v5735)
  t437 = extract<55:48>(v5735)
  t438 = extract<47:40>(v5735)
  t439 = extract<39:32>(v5735)
  t440 = extract<31:24>(v5735)
  t441 = extract<23:16>(v5735)
  t442 = extract<15:8>(v5735)
  t443 = extract<63:56>(v6136)
  t444 = extract<55:48>(v6136)
  t445 = extract<47:40>(v6136)
  t446 = extract<39:32>(v6136)
  t447 = extract<31:24>(v6136)
  t448 = extract<23:16>(v6136)
  t449 = extract<15:8>(v6136)
  t450 = extract<63:56>(v5842)
  t451 = extract<55:48>(v5842)
  t452 = extract<47:40>(v5842)
  t453 = extract<39:32>(v5842)
  t454 = extract<31:24>(v5842)
  t455 = extract<23:16>(v5842)
  t456 = extract<15:8>(v5842)
  t457 = extract<63:56>(v5883)
  t458 = extract<55:48>(v5883)
  t459 = extract<47:40>(v5883)
  t460 = extract<39:32>(v5883)
  t461 = extract<31:24>(v5883)
  t462 = extract<23:16>(v5883)
  t463 = extract<15:8>(v5883)
  t464 = extract<63:56>(v5980)
  t465 = extract<55:48>(v5980)
  t466 = extract<47:40>(v5980)
  t467 = extract<39:32>(v5980)
  t468 = extract<31:24>(v5980)
  t469 = extract<23:16>(v5980)
  t470 = extract<15:8>(v5980)
  t471 = extract<63:56>(v6088)
  t472 = extract<55:48>(v6088)
  t473 = extract<47:40>(v6088)
  t474 = extract<39:32>(v6088)
  t475 = extract<31:24>(v6088)
  t476 = extract<23:16>(v6088)
  t477 = extract<15:8>(v6088)
  t478 = ~(v4973)
  t479 = zext<?>(v6215)
  t480 = (0x1 & v6216)
  t481 = extract<63:56>(v6252)
  t482 = extract<55:48>(v6252)
  t483 = extract<47:40>(v6252)
  t484 = extract<39:32>(v6252)
  t485 = extract<31:24>(v6252)
  t486 = extract<23:16>(v6252)
  t487 = extract<15:8>(v6252)
  t488 = extract<63:56>(v6379)
  t489 = extract<55:48>(v6379)
  t490 = extract<47:40>(v6379)
  t491 = extract<39:32>(v6379)
  t492 = extract<31:24>(v6379)
  t493 = extract<23:16>(v6379)
  t494 = extract<15:8>(v6379)
  t495 = extract<63:56>(v6459)
  t496 = extract<55:48>(v6459)
  t497 = extract<47:40>(v6459)
  t498 = extract<39:32>(v6459)
  t499 = extract<31:24>(v6459)
  t500 = extract<23:16>(v6459)
  t501 = extract<15:8>(v6459)
  t502 = extract<63:56>(v6558)
  t503 = extract<55:48>(v6558)
  t504 = extract<47:40>(v6558)
  t505 = extract<39:32>(v6558)
  t506 = extract<31:24>(v6558)
  t507 = extract<23:16>(v6558)
  t508 = extract<15:8>(v6558)
  t509 = extract<63:56>(v6593)
  t510 = extract<55:48>(v6593)
  t511 = extract<47:40>(v6593)
  t512 = extract<39:32>(v6593)
  t513 = extract<31:24>(v6593)
  t514 = extract<23:16>(v6593)
  t515 = extract<15:8>(v6593)
  t516 = extract<63:56>(v6664)
  t517 = extract<55:48>(v6664)
  t518 = extract<47:40>(v6664)
  t519 = extract<39:32>(v6664)
  t520 = extract<31:24>(v6664)
  t521 = extract<23:16>(v6664)
  t522 = extract<15:8>(v6664)
  t523 = extract<7:0>(v6859)
  t524 = (0x2 * extract<7:0>(v6859))
  t525 = (0x3 * extract<7:0>(v6859))
  t526 = (0x4 * extract<7:0>(v6859))
  t527 = (0x5 * extract<7:0>(v6859))
  t528 = (0x6 * extract<7:0>(v6859))
  t529 = (0x7 * extract<7:0>(v6859))
  t530 = (0x8 * extract<7:0>(v6859))
  t531 = (0x9 * extract<7:0>(v6859))
  t532 = (0xa * extract<7:0>(v6859))
  t533 = (0xb * extract<7:0>(v6859))
  t534 = (0xc * extract<7:0>(v6859))
  t535 = (0xd * extract<7:0>(v6859))
  t536 = (0xe * extract<7:0>(v6859))
  t537 = (0xf * extract<7:0>(v6859))
  t538 = (0x10 * extract<7:0>(v6859))
  t539 = (0x11 * extract<7:0>(v6859))
  t540 = (0x12 * extract<7:0>(v6859))
  t541 = (0x13 * extract<7:0>(v6859))
  t542 = (0x14 * extract<7:0>(v6859))
  t543 = (0x15 * extract<7:0>(v6859))
  t544 = (0x16 * extract<7:0>(v6859))
  t545 = (0x17 * extract<7:0>(v6859))
  t546 = (0x18 * extract<7:0>(v6859))
  t547 = (0x19 * extract<7:0>(v6859))
  t548 = (0x1a * extract<7:0>(v6859))
  t549 = (0x1b * extract<7:0>(v6859))
  t550 = (0x1c * extract<7:0>(v6859))
  t551 = (0x1d * extract<7:0>(v6859))
  t552 = (0x1e * extract<7:0>(v6859))
  t553 = (0x1f * extract<7:0>(v6859))
  t554 = (0x20 * extract<7:0>(v6859))
  t555 = (0x21 * extract<7:0>(v6859))
  t556 = (0x22 * extract<7:0>(v6859))
  t557 = (0x23 * extract<7:0>(v6859))
  t558 = (0x24 * extract<7:0>(v6859))
  t559 = (0x25 * extract<7:0>(v6859))
  t560 = (0x26 * extract<7:0>(v6859))
  t561 = (0x27 * extract<7:0>(v6859))
  t562 = (0x28 * extract<7:0>(v6859))
  t563 = (0x29 * extract<7:0>(v6859))
  t564 = (0x2a * extract<7:0>(v6859))
  t565 = (0x2b * extract<7:0>(v6859))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421a442b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141fa99a6: mov rbp, rsp
    rbp = v2770;

    // 0x141fa99b0: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141fa99bc: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141fa99c4: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x141fa9a28: imul r10, rsi
    r10 = v2909;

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

    // 0x141fa9d4c: imul rax, r15
    rax = v3899;

    // 0x141fa9d64: mov rcx, r8
    rcx = v3816;

    // 0x141fa9d67: sub rcx, r12
    rcx = t43;

    // 0x141fa9d6a: sub rcx, rax
    rcx = t44;

    // 0x141fa9d6d: add rax, r12
    rax = t45;

    // 0x141fa9d70: imul rcx, r10
    rcx = v3942;

    // 0x141fa9d89: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2792;

    // 0x141fa9da0: imul rax, r10
    rax = v4004;

    // 0x141fa9dae: xor rdx, r8
    rdx = t46;

    // 0x141fa9db1: imul rdx, r8
    rdx = t47;

    // 0x141fa9db5: mov rcx, rdx
    rcx = v4025;

    // 0x141fa9db8: shr rcx, 0x3c
    rcx = t48;

    // 0x141fa9dbc: mov r10, rdx
    r10 = v4025;

    // 0x141fa9dbf: shr r10, 0x20
    r10 = t49;

    // 0x141fa9dc3: shr r10, cl
    r10 = t50;

    // 0x141fa9dca: xor r10, rdx
    r10 = t51;

    // 0x141fa9dcd: imul r10, r8
    r10 = t52;

    // 0x141fa9dd1: xor r10, rdi
    r10 = t53;

    // 0x141fa9dde: add rax, r10
    rax = t54;

    // 0x141fa9de1: imul rax, r9
    rax = t55;

    // 0x141fa9dfc: sub r12, rax
    r12 = t56;

    // 0x141fa9dff: imul r12, rcx
    r12 = v4119;

    // 0x141fa9e03: add r12, rax
    r12 = t57;

    // 0x141fa9e13: mov r10, r11
    r10 = v3870;

    // 0x141fa9e23: mov rax, rsi
    rax = v3973;

    // 0x141fa9e31: imul rdx, rbx
    rdx = t58;

    // 0x141fa9e35: mov r11, rdx
    r11 = v4180;

    // 0x141fa9e38: shr r11, 0x23
    r11 = t59;

    // 0x141fa9e3c: add r11d, eax
    r11 = t60;

    // 0x141fa9e49: sub r9, r12
    r9 = t61;

    // 0x141fa9e56: mov rdi, rsi
    rdi = v3973;

    // 0x141fa9e5c: lea rcx, [rdx + rsi]
    rcx = v4180;

    // 0x141fa9e60: and rcx, rax
    rcx = t62;

    // 0x141fa9e69: lea rdx, [rdx + rsi - 1]
    rdx = t63;

    // 0x141fa9e6e: seta r8b
    r8 = t64;

    // 0x141fa9e72: and rdx, rax
    rdx = t65;

    // 0x141fa9e78: lea edi, [r11 + r8]
    rdi = t66;

    // 0x141fa9e7c: adc r11d, r8d
    r11 = t67;

    // 0x141fa9e96: add rax, rbx
    rax = t68;

    // 0x141fa9e99: add rax, rdx
    rax = t69;

    // 0x141fa9e9c: shl rdi, 0x23
    rdi = t70;

    // 0x141fa9ea0: or rdi, rcx
    rdi = t71;

    // 0x141fa9ea3: dec r11d
    r11 = t72;

    // 0x141fa9ea6: shr r11d, 0x1c
    r11 = t73;

    // 0x141fa9eaa: and r11d, 1
    r11 = t74;

    // 0x141fa9eb2: shr rax, 0x3f
    rax = t75;

    // 0x141fa9eb6: xor eax, esi
    rax = t76;

    // 0x141fa9eba: xor dl, r11b
    rdx = t77;

    // 0x141fa9ebd: and dl, al
    rdx = t78;

    // 0x141fa9ec9: mov r15, rdi
    r15 = v4312;

    // 0x141fa9ecc: xor r15, r8
    r15 = t79;

    // 0x141fa9ecf: imul r15, r8
    r15 = t80;

    // 0x141fa9ed3: mov rcx, r15
    rcx = v4392;

    // 0x141fa9ed6: shr rcx, 0x3c
    rcx = t81;

    // 0x141fa9eda: mov rbx, r15
    rbx = v4392;

    // 0x141fa9edd: shr rbx, 0x20
    rbx = t82;

    // 0x141fa9ee1: shr rbx, cl
    rbx = t83;

    // 0x141fa9ee4: xor dl, r11b
    rdx = t84;

    // 0x141fa9ee7: xor rbx, r15
    rbx = t85;

    // 0x141fa9eea: imul rbx, r8
    rbx = t86;

    // 0x141fa9ef8: mov r15, rdi
    r15 = v4312;

    // 0x141fa9efb: xor r15, r8
    r15 = t87;

    // 0x141fa9efe: imul r15, r8
    r15 = t88;

    // 0x141fa9f02: mov rcx, r15
    rcx = v4450;

    // 0x141fa9f05: shr rcx, 0x3c
    rcx = t89;

    // 0x141fa9f09: mov r11, r15
    r11 = v4450;

    // 0x141fa9f0c: shr r11, 0x20
    r11 = t90;

    // 0x141fa9f10: shr r11, cl
    r11 = t91;

    // 0x141fa9f13: xor r11, r15
    r11 = t92;

    // 0x141fa9f16: imul r11, r8
    r11 = t93;

    // 0x141fa9f1a: xor rbx, r11
    rbx = t94;

    // 0x141fa9f27: xor r8, rbx
    r8 = t95;

    // 0x141fa9f34: mov r15, rdi
    r15 = v4312;

    // 0x141fa9f37: xor r15, rbx
    r15 = t96;

    // 0x141fa9f3a: imul r15, rbx
    r15 = t97;

    // 0x141fa9f3e: mov rcx, r15
    rcx = v4517;

    // 0x141fa9f41: shr rcx, 0x3c
    rcx = t98;

    // 0x141fa9f45: mov r13, r15
    r13 = v4517;

    // 0x141fa9f48: shr r13, 0x20
    r13 = t99;

    // 0x141fa9f4c: shr r13, cl
    r13 = t100;

    // 0x141fa9f4f: xor r13, r15
    r13 = t101;

    // 0x141fa9f52: imul r13, rbx
    r13 = t102;

    // 0x141fa9f56: xor r13, r11
    r13 = t103;

    // 0x141fa9f63: xor rbx, r13
    rbx = t104;

    // 0x141fa9f70: xor rdi, r15
    rdi = t105;

    // 0x141fa9f73: imul rdi, r15
    rdi = t106;

    // 0x141fa9f77: mov rcx, rdi
    rcx = v4582;

    // 0x141fa9f7a: shr rcx, 0x3c
    rcx = t107;

    // 0x141fa9f7e: mov r13, rdi
    r13 = v4582;

    // 0x141fa9f81: shr r13, 0x20
    r13 = t108;

    // 0x141fa9f85: shr r13, cl
    r13 = t109;

    // 0x141fa9f88: or rbx, r8
    rbx = t110;

    // 0x141fa9f8b: xor r13, rdi
    r13 = t111;

    // 0x141fa9f8e: imul r13, r15
    r13 = t112;

    // 0x141fa9f92: xor r13, r11
    r13 = t113;

    // 0x141fa9f9f: xor rcx, r13
    rcx = t114;

    // 0x141fa9fa2: or rcx, rbx
    rcx = t115;

    // 0x141fa9fa5: not dl
    rdx = t116;

    // 0x141fa9fa7: setne bl
    rbx = t117;

    // 0x141fa9faa: and bl, dl
    rbx = t118;

    // 0x141fa9fac: xor sil, bl
    rsi = t119;

    // 0x141fa9faf: and sil, al
    rsi = t120;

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
    rsi = t121;

    // 0x141faa0a7: movzx ecx, sil
    rcx = t122;

    // 0x141faa0ae: mov rdx, qword ptr [rbp - 8]
    rdx = v2876;

    // 0x141faa0b2: and ecx, edx
    rcx = t123;

    // 0x141faa0b8: mov rbx, r9
    rbx = v4204;

    // 0x141faa0bb: imul rbx, rcx
    rbx = t124;

    // 0x141faa0bf: mov rcx, r11
    rcx = v4875;

    // 0x141faa0df: mov rsi, r14
    rsi = v3773;

    // 0x141faa0e9: mov rcx, rsi
    rcx = v5049;

    // 0x141faa0f0: mov rdi, rsi
    rdi = v5049;

    // 0x141faa108: mov rax, rdi
    rax = v5089;

    // 0x141faa10b: sub rax, r12
    rax = t125;

    // 0x141faa10e: sub rax, rbx
    rax = t126;

    // 0x141faa11b: add r9, rax
    r9 = t127;

    // 0x141faa128: mov r11, r14
    r11 = v3773;

    // 0x141faa132: mov rcx, r11
    rcx = v5146;

    // 0x141faa139: mov rsi, r11
    rsi = v5146;

    // 0x141faa14d: mov rax, r14
    rax = v3773;

    // 0x141faa157: mov rcx, rax
    rcx = v5186;

    // 0x141faa15e: mov rdx, rax
    rdx = v5186;

    // 0x141faa190: mov r8, r14
    r8 = v3773;

    // 0x141faa19a: mov rcx, r8
    rcx = v5264;

    // 0x141faa1a1: mov r11, r8
    r11 = v5264;

    // 0x141faa1cc: mov r11, r14
    r11 = v3773;

    // 0x141faa1d6: mov rcx, r11
    rcx = v5331;

    // 0x141faa1dd: mov r15, r11
    r15 = v5331;

    // 0x141faa205: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3930;

    // 0x141faa20c: mov r10, qword ptr [rbp - 0x20]
    r10 = v2807;

    // 0x141faa213: lea r15, [rbx + r9]
    r15 = v5007;

    // 0x141faa217: add r15, r12
    r15 = t128;

    // 0x141faa224: sub rsi, r15
    rsi = t129;

    // 0x141faa22f: imul rsi, r8
    rsi = v5423;

    // 0x141faa240: mov r11, rax
    r11 = v5459;

    // 0x141faa24d: mov rax, r14
    rax = v3773;

    // 0x141faa257: mov rcx, rax
    rcx = v5479;

    // 0x141faa25e: mov r8, rax
    r8 = v5479;

    // 0x141faa272: sub r8, r12
    r8 = t130;

    // 0x141faa275: sub r8, rbx
    r8 = t131;

    // 0x141faa278: sub r8, r9
    r8 = v5534;

    // 0x141faa27b: sub r8, rsi
    r8 = t132;

    // 0x141faa288: add rax, r8
    rax = t133;

    // 0x141faa28b: add r15, qword ptr [rbp - 0x58]
    r15 = t134;

    // 0x141faa28f: add r15, rsi
    r15 = t135;

    // 0x141faa29c: add rcx, r15
    rcx = t136;

    // 0x141faa29f: mov r15, r11
    r15 = v5466;

    // 0x141faa2aa: add rcx, rax
    rcx = v5586;

    // 0x141faa2b1: mov r8, qword ptr [rbp - 0x28]
    r8 = v3801;

    // 0x141faa2b5: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3747;

    // 0x141faa2bc: sub rcx, r8
    rcx = t137;

    // 0x141faa2bf: mov r11, qword ptr [rbp - 0x40]
    r11 = v4987;

    // 0x141faa2c3: or r11, r13
    r11 = v5642;

    // 0x141faa2c6: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3678;

    // 0x141faa2ca: mov rax, rdx
    rax = v5651;

    // 0x141faa2cd: mov rbx, qword ptr [rbp - 0x88]
    rbx = v4099;

    // 0x141faa2d4: or rax, rbx
    rax = t138;

    // 0x141faa2d7: or rax, r11
    rax = t139;

    // 0x141faa2da: imul rax, rcx
    rax = t140;

    // 0x141faa2e8: mov rcx, r10
    rcx = v5402;

    // 0x141faa2ee: sub rdi, r8
    rdi = t141;

    // 0x141faa2f1: sub rdi, rax
    rdi = t142;

    // 0x141faa2f4: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2673;

    // 0x141faa302: add r12, rdi
    r12 = t143;

    // 0x141faa305: mov r10, r15
    r10 = v5594;

    // 0x141faa308: or r10, qword ptr [rbp - 0x38]
    r10 = v5431;

    // 0x141faa30c: add rax, r8
    rax = t144;

    // 0x141faa30f: imul r12, r10
    r12 = v5706;

    // 0x141faa313: add r12, rax
    r12 = t145;

    // 0x141faa316: mov rax, qword ptr [rbp - 0x18]
    rax = v3760;

    // 0x141faa31a: sub r14, rax
    r14 = t146;

    // 0x141faa31d: imul r14, r10
    r14 = v5745;

    // 0x141faa321: add r14, rax
    r14 = t147;

    // 0x141faa328: mov rax, rbx
    rax = v5655;

    // 0x141faa32b: mov r9, qword ptr [rbp - 0x50]
    r9 = v2792;

    // 0x141faa32f: imul rax, r9
    rax = v5778;

    // 0x141faa363: imul r8, r11
    r8 = t148;

    // 0x141faa367: add rdi, r8
    rdi = t149;

    // 0x141faa36a: sub r15, r8
    r15 = t150;

    // 0x141faa36d: imul r15, r10
    r15 = v5830;

    // 0x141faa371: add r15, rdi
    r15 = t151;

    // 0x141faa381: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3775;

    // 0x141faa388: sub rax, rcx
    rax = t152;

    // 0x141faa395: add r14, rax
    r14 = t153;

    // 0x141faa398: imul r14, r10
    r14 = v5871;

    // 0x141faa39c: add r14, rcx
    r14 = t154;

    // 0x141faa3a9: mov rax, qword ptr [rbp - 0xd0]
    rax = v2805;

    // 0x141faa3b4: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3424;

    // 0x141faa3be: mov r8, rax
    r8 = v5901;

    // 0x141faa3c1: imul r8, rdx
    r8 = t155;

    // 0x141faa3c8: add r9, r8
    r9 = t156;

    // 0x141faa3cb: sub rdi, r8
    rdi = t157;

    // 0x141faa3ce: sub rax, r8
    rax = t158;

    // 0x141faa3d1: imul rdi, rbx
    rdi = v5931;

    // 0x141faa3d5: add r9, rdi
    r9 = t159;

    // 0x141faa3d8: sub rax, rdi
    rax = t160;

    // 0x141faa3db: mov rdi, r11
    rdi = v5644;

    // 0x141faa3de: or rdi, r10
    rdi = t161;

    // 0x141faa3e1: imul rax, rdi
    rax = t162;

    // 0x141faa3e5: add rax, r9
    rax = t163;

    // 0x141faa3f2: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3788;

    // 0x141faa3f9: imul rdi, rcx
    rdi = t164;

    // 0x141faa407: add r8, rdi
    r8 = t165;

    // 0x141faa40a: imul r8, rbx
    r8 = v5998;

    // 0x141faa418: imul r9, rcx
    r9 = t166;

    // 0x141faa41c: sub r9, r8
    r9 = t167;

    // 0x141faa429: add rdi, r9
    rdi = t168;

    // 0x141faa42c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4987;

    // 0x141faa430: imul rdi, rdx
    rdi = t169;

    // 0x141faa434: sub r9, rdi
    r9 = t170;

    // 0x141faa437: add rdi, r8
    rdi = t171;

    // 0x141faa43e: add rdi, r9
    rdi = v6048;

    // 0x141faa441: add rcx, rdi
    rcx = t172;

    // 0x141faa444: neg rdi
    rdi = t173;

    // 0x141faa447: imul rdi, r10
    rdi = v6076;

    // 0x141faa44b: add rdi, rcx
    rdi = t174;

    // 0x141faa44e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4948;

    // 0x141faa45a: mov rcx, qword ptr [rbp - 8]
    rcx = v5611;

    // 0x141faa465: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5757;

    // 0x141faa489: setne al
    rax = t175;

    // 0x141faa48c: mov r8, qword ptr [rbp - 0xe0]
    r8 = v2846;

    // 0x141faa493: or al, r8b
    rax = t175;

    // 0x141faa496: mov ecx, dword ptr [rbp - 0x2c]
    rcx = t122;

    // 0x141faa499: not cl
    rcx = t176;

    // 0x141faa49b: or cl, r8b
    rcx = t176;

    // 0x141faa49e: movzx ecx, cl
    rcx = t177;

    // 0x141faa4a4: and eax, ecx
    rax = t178;

    // 0x141faa4a6: or rax, r10
    rax = t179;

    // 0x141faa4b3: imul rcx, rax
    rcx = t180;

    // 0x141faa4c1: add rax, rcx
    rax = t181;

    // 0x141faa4c4: imul rax, qword ptr [rbp - 0x28]
    rax = t182;

    // 0x141faa4da: mov r9, qword ptr [rbp - 0x98]
    r9 = v3814;

    // 0x141faa4e1: mov rcx, r9
    rcx = v6269;

    // 0x141faa4e4: imul rcx, rax
    rcx = t183;

    // 0x141faa4e8: add rax, rcx
    rax = t184;

    // 0x141faa4eb: inc rax
    rax = t185;

    // 0x141faa4ee: imul rax, rbx
    rax = v6285;

    // 0x141faa4fc: mov rdi, r9
    rdi = v6269;

    // 0x141faa4ff: imul rdi, rcx
    rdi = t186;

    // 0x141faa503: sub rdi, rax
    rdi = t187;

    // 0x141faa506: add rcx, rdi
    rcx = t188;

    // 0x141faa509: inc rcx
    rcx = t189;

    // 0x141faa50c: imul rcx, rdx
    rcx = t190;

    // 0x141faa510: sub rdi, rcx
    rdi = t191;

    // 0x141faa513: add rcx, rax
    rcx = t192;

    // 0x141faa51a: add rcx, rdi
    rcx = v6339;

    // 0x141faa51d: add r9, rcx
    r9 = t193;

    // 0x141faa520: neg rcx
    rcx = t194;

    // 0x141faa523: imul rcx, r10
    rcx = v6367;

    // 0x141faa527: add rcx, r9
    rcx = t195;

    // 0x141faa531: mov rax, qword ptr [rbp - 0x20]
    rax = v2807;

    // 0x141faa53d: or rax, r8
    rax = v6195;

    // 0x141faa540: mov r12, qword ptr [rbp - 0x38]
    r12 = v5431;

    // 0x141faa544: or rax, r12
    rax = v6418;

    // 0x141faa547: mov r15, qword ptr [rbp - 0x10]
    r15 = v5466;

    // 0x141faa54b: or rax, r15
    rax = v6420;

    // 0x141faa54e: or rax, r11
    rax = t196;

    // 0x141faa55b: imul rcx, rax
    rcx = t197;

    // 0x141faa569: add rax, rcx
    rax = t198;

    // 0x141faa56c: imul rax, qword ptr [rbp - 0xb8]
    rax = t199;

    // 0x141faa585: imul rcx, qword ptr [rbp - 0x48]
    rcx = t200;

    // 0x141faa594: add rax, rcx
    rax = t201;

    // 0x141faa597: imul rax, rbx
    rax = v6482;

    // 0x141faa59b: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3829;

    // 0x141faa5a2: imul rbx, r14
    rbx = v6494;

    // 0x141faa5b0: imul r8, rbx
    r8 = t202;

    // 0x141faa5b4: add r8, r14
    r8 = t203;

    // 0x141faa5c1: imul r9, r14
    r9 = t204;

    // 0x141faa5cf: imul r14, rbx
    r14 = t205;

    // 0x141faa5d3: add r9, r14
    r9 = t206;

    // 0x141faa5d6: imul r9, r11
    r9 = t207;

    // 0x141faa5da: add r8, r9
    r8 = t208;

    // 0x141faa5dd: sub r14, r9
    r14 = t209;

    // 0x141faa5e0: imul r14, r10
    r14 = v6546;

    // 0x141faa5e4: add r14, r8
    r14 = t210;

    // 0x141faa5ee: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3801;

    // 0x141faa5f2: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3842;

    // 0x141faa5f9: sub rdi, r8
    rdi = t211;

    // 0x141faa5fc: imul rdi, r10
    rdi = v6581;

    // 0x141faa600: add rdi, r8
    rdi = t212;

    // 0x141faa614: imul rdi, rdx
    rdi = t213;

    // 0x141faa622: imul r8, rdx
    r8 = t214;

    // 0x141faa634: add r9, r8
    r9 = t215;

    // 0x141faa63b: add rdi, qword ptr [rbp - 0x58]
    rdi = t216;

    // 0x141faa649: add r8, rdi
    r8 = t217;

    // 0x141faa64c: add r8, r9
    r8 = v6656;

    // 0x141faa656: sub rcx, rax
    rcx = t218;

    // 0x141faa663: add rdi, rcx
    rdi = t219;

    // 0x141faa666: imul rdi, r11
    rdi = t220;

    // 0x141faa66a: sub rcx, rdi
    rcx = t221;

    // 0x141faa677: add rdx, rcx
    rdx = t222;

    // 0x141faa67a: imul rdx, r12
    rdx = v6715;

    // 0x141faa67e: sub rcx, rdx
    rcx = t223;

    // 0x141faa68b: add r8, rcx
    r8 = t224;

    // 0x141faa692: add rax, qword ptr [rbp - 0xd8]
    rax = t225;

    // 0x141faa699: add rax, rdi
    rax = t226;

    // 0x141faa69c: add rax, rdx
    rax = t227;

    // 0x141faa69f: add rax, r8
    rax = v6765;

    // 0x141faa6ac: add rcx, rax
    rcx = t228;

    // 0x141faa6af: add rcx, qword ptr [rbp - 8]
    rcx = t229;

    // 0x141faa6b3: mov r12, rsi
    r12 = v5702;

    // 0x141faa6bd: pop rbp
    rbp = v2057;

    // 0x14046cb44: mov rsp, r12
    rsp = v6799;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5735;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6136;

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
    r9 = v5883;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5980;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6088;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6252;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6379;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6459;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6558;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6593;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046cb54: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t230;
    *(uint8_t*)0x7fff001fee4e = t231;
    *(uint8_t*)0x7fff001fee4d = t232;
    *(uint8_t*)0x7fff001fee4c = t233;
    *(uint8_t*)0x7fff001fee4b = t234;
    *(uint8_t*)0x7fff001fee4a = t235;
    *(uint8_t*)0x7fff001fee49 = t236;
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
    *(uint8_t*)0x7fff001fee77 = t237;
    *(uint8_t*)0x7fff001fee76 = t238;
    *(uint8_t*)0x7fff001fee75 = t239;
    *(uint8_t*)0x7fff001fee74 = t240;
    *(uint8_t*)0x7fff001fee73 = t241;
    *(uint8_t*)0x7fff001fee72 = t242;
    *(uint8_t*)0x7fff001fee71 = t243;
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
    *(uint8_t*)0x7fff001fee97 = t244;
    *(uint8_t*)0x7fff001fee96 = t245;
    *(uint8_t*)0x7fff001fee95 = t246;
    *(uint8_t*)0x7fff001fee94 = t247;
    *(uint8_t*)0x7fff001fee93 = t248;
    *(uint8_t*)0x7fff001fee92 = t249;
    *(uint8_t*)0x7fff001fee91 = t250;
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
    *(uint8_t*)0x7fff001feecf = t251;
    *(uint8_t*)0x7fff001feece = t252;
    *(uint8_t*)0x7fff001feecd = t253;
    *(uint8_t*)0x7fff001feecc = t254;
    *(uint8_t*)0x7fff001feecb = t255;
    *(uint8_t*)0x7fff001feeca = t256;
    *(uint8_t*)0x7fff001feec9 = t257;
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
    *(uint8_t*)0x7fff001fee27 = t258;
    *(uint8_t*)0x7fff001fee26 = t259;
    *(uint8_t*)0x7fff001fee25 = t260;
    *(uint8_t*)0x7fff001fee24 = t261;
    *(uint8_t*)0x7fff001fee23 = t262;
    *(uint8_t*)0x7fff001fee22 = t263;
    *(uint8_t*)0x7fff001fee21 = t264;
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
    *(uint8_t*)0x7fff001fef2f = t265;
    *(uint8_t*)0x7fff001fef2e = t266;
    *(uint8_t*)0x7fff001fef2d = t267;
    *(uint8_t*)0x7fff001fef2c = t268;
    *(uint8_t*)0x7fff001fef2b = t269;
    *(uint8_t*)0x7fff001fef2a = t270;
    *(uint8_t*)0x7fff001fef29 = t271;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t272;
    *(uint8_t*)0x7fff001fef3e = t273;
    *(uint8_t*)0x7fff001fef3d = t274;
    *(uint8_t*)0x7fff001fef3c = t275;
    *(uint8_t*)0x7fff001fef3b = t276;
    *(uint8_t*)0x7fff001fef3a = t277;
    *(uint8_t*)0x7fff001fef39 = t278;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t279;
    *(uint8_t*)0x7fff001fef46 = t280;
    *(uint8_t*)0x7fff001fef45 = t281;
    *(uint8_t*)0x7fff001fef44 = t282;
    *(uint8_t*)0x7fff001fef43 = t283;
    *(uint8_t*)0x7fff001fef42 = t284;
    *(uint8_t*)0x7fff001fef41 = t285;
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
    *(uint8_t*)0x7fff001fef67 = t286;
    *(uint8_t*)0x7fff001fef66 = t287;
    *(uint8_t*)0x7fff001fef65 = t288;
    *(uint8_t*)0x7fff001fef64 = t289;
    *(uint8_t*)0x7fff001fef63 = t290;
    *(uint8_t*)0x7fff001fef62 = t291;
    *(uint8_t*)0x7fff001fef61 = t292;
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
    *(uint8_t*)0x7fff001fef97 = t293;
    *(uint8_t*)0x7fff001fef96 = t294;
    *(uint8_t*)0x7fff001fef95 = t295;
    *(uint8_t*)0x7fff001fef94 = t296;
    *(uint8_t*)0x7fff001fef93 = t297;
    *(uint8_t*)0x7fff001fef92 = t298;
    *(uint8_t*)0x7fff001fef91 = t299;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t300;
    *(uint8_t*)0x7fff001fef9e = t301;
    *(uint8_t*)0x7fff001fef9d = t302;
    *(uint8_t*)0x7fff001fef9c = t303;
    *(uint8_t*)0x7fff001fef9b = t304;
    *(uint8_t*)0x7fff001fef9a = t305;
    *(uint8_t*)0x7fff001fef99 = t306;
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
    *(uint8_t*)0x7fff001fefb7 = t307;
    *(uint8_t*)0x7fff001fefb6 = t308;
    *(uint8_t*)0x7fff001fefb5 = t309;
    *(uint8_t*)0x7fff001fefb4 = t310;
    *(uint8_t*)0x7fff001fefb3 = t311;
    *(uint8_t*)0x7fff001fefb2 = t312;
    *(uint8_t*)0x7fff001fefb1 = t313;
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

    // 0x1403e31c3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421a443c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421a444d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141fa99a5: push rbp
    *(uint8_t*)0x7fff001fee37 = t286;
    *(uint8_t*)0x7fff001fee36 = t287;
    *(uint8_t*)0x7fff001fee35 = t288;
    *(uint8_t*)0x7fff001fee34 = t289;
    *(uint8_t*)0x7fff001fee33 = t290;
    *(uint8_t*)0x7fff001fee32 = t291;
    *(uint8_t*)0x7fff001fee31 = t292;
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
    *(uint8_t*)0x7fff001fee17 = 0xfe;
    *(uint8_t*)0x7fff001fee16 = 0x76;
    *(uint8_t*)0x7fff001fee15 = 0xf6;
    *(uint8_t*)0x7fff001fee14 = 0xe8;
    *(uint8_t*)0x7fff001fee13 = 0x24;
    *(uint8_t*)0x7fff001fee12 = 0xc2;
    *(uint8_t*)0x7fff001fee11 = 0x4d;
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x141fa99e9: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x5ccb81df5031c8f3;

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
    *(bytes<0>*)<sym> = 0x5ccb81df5031c8f4;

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
    *(bytes<0>*)<sym> = t314;

    // 0x141fa9c64: and ecx, eax
    *(bytes<0>*)<sym> = t315;

    // 0x141fa9c77: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t316;
    *(uint8_t*)0x7fff001fedee = t317;
    *(uint8_t*)0x7fff001feded = t318;
    *(uint8_t*)0x7fff001fedec = t319;
    *(uint8_t*)0x7fff001fedeb = t320;
    *(uint8_t*)0x7fff001fedea = t321;
    *(uint8_t*)0x7fff001fede9 = t322;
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
    *(uint8_t*)0x7fff001fed5f = t323;
    *(uint8_t*)0x7fff001fed5e = t324;
    *(uint8_t*)0x7fff001fed5d = t325;
    *(uint8_t*)0x7fff001fed5c = t326;
    *(uint8_t*)0x7fff001fed5b = t327;
    *(uint8_t*)0x7fff001fed5a = t328;
    *(uint8_t*)0x7fff001fed59 = t329;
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
    *(uint8_t*)0x7fff001feda7 = t330;
    *(uint8_t*)0x7fff001feda6 = t331;
    *(uint8_t*)0x7fff001feda5 = t332;
    *(uint8_t*)0x7fff001feda4 = t333;
    *(uint8_t*)0x7fff001feda3 = t334;
    *(uint8_t*)0x7fff001feda2 = t335;
    *(uint8_t*)0x7fff001feda1 = t336;
    *(uint64_t*)0x7fff001feda0 = v3747;

    // 0x141fa9ca7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t337;
    *(uint8_t*)0x7fff001fee1e = t338;
    *(uint8_t*)0x7fff001fee1d = t339;
    *(uint8_t*)0x7fff001fee1c = t340;
    *(uint8_t*)0x7fff001fee1b = t341;
    *(uint8_t*)0x7fff001fee1a = t342;
    *(uint8_t*)0x7fff001fee19 = t343;
    *(uint64_t*)0x7fff001fee18 = v3760;

    // 0x141fa9cb8: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t344;
    *(uint8_t*)0x7fff001fed96 = t345;
    *(uint8_t*)0x7fff001fed95 = t346;
    *(uint8_t*)0x7fff001fed94 = t347;
    *(uint8_t*)0x7fff001fed93 = t348;
    *(uint8_t*)0x7fff001fed92 = t349;
    *(uint8_t*)0x7fff001fed91 = t350;
    *(uint64_t*)0x7fff001fed90 = v3775;

    // 0x141fa9cc7: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t351;
    *(uint8_t*)0x7fff001fed86 = t352;
    *(uint8_t*)0x7fff001fed85 = t353;
    *(uint8_t*)0x7fff001fed84 = t354;
    *(uint8_t*)0x7fff001fed83 = t355;
    *(uint8_t*)0x7fff001fed82 = t356;
    *(uint8_t*)0x7fff001fed81 = t357;
    *(uint64_t*)0x7fff001fed80 = v3788;

    // 0x141fa9cd6: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t358;
    *(uint8_t*)0x7fff001fee0e = t359;
    *(uint8_t*)0x7fff001fee0d = t360;
    *(uint8_t*)0x7fff001fee0c = t361;
    *(uint8_t*)0x7fff001fee0b = t362;
    *(uint8_t*)0x7fff001fee0a = t363;
    *(uint8_t*)0x7fff001fee09 = t364;
    *(uint64_t*)0x7fff001fee08 = v3801;

    // 0x141fa9cea: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t365;
    *(uint8_t*)0x7fff001fed7e = t366;
    *(uint8_t*)0x7fff001fed7d = t367;
    *(uint8_t*)0x7fff001fed7c = t368;
    *(uint8_t*)0x7fff001fed7b = t369;
    *(uint8_t*)0x7fff001fed7a = t370;
    *(uint8_t*)0x7fff001fed79 = t371;
    *(uint64_t*)0x7fff001fed78 = v3816;

    // 0x141fa9cf9: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t372;
    *(uint8_t*)0x7fff001fed76 = t373;
    *(uint8_t*)0x7fff001fed75 = t374;
    *(uint8_t*)0x7fff001fed74 = t375;
    *(uint8_t*)0x7fff001fed73 = t376;
    *(uint8_t*)0x7fff001fed72 = t377;
    *(uint8_t*)0x7fff001fed71 = t378;
    *(uint64_t*)0x7fff001fed70 = v3829;

    // 0x141fa9d08: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t379;
    *(uint8_t*)0x7fff001fed6e = t380;
    *(uint8_t*)0x7fff001fed6d = t381;
    *(uint8_t*)0x7fff001fed6c = t382;
    *(uint8_t*)0x7fff001fed6b = t383;
    *(uint8_t*)0x7fff001fed6a = t384;
    *(uint8_t*)0x7fff001fed69 = t385;
    *(uint64_t*)0x7fff001fed68 = v3842;

    // 0x141fa9d19: mov qword ptr [rax + r10], r11
    *(uint8_t*)0x7fff001fed4f = 0xa3;
    *(uint8_t*)0x7fff001fed4e = 0x6c;
    *(uint8_t*)0x7fff001fed4d = 0x94;
    *(uint8_t*)0x7fff001fed4c = 0xc2;
    *(uint8_t*)0x7fff001fed4b = 0x1f;
    *(uint8_t*)0x7fff001fed4a = 0x10;
    *(uint8_t*)0x7fff001fed49 = 0x34;
    *(uint64_t*)0x7fff001fed48 = v3431;

    // 0x141fa9d5d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x38989370d86cd7ac;

    // 0x141fa9d74: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3930;

    // 0x141fa9dc6: mov qword ptr [rax + r12], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v3973;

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
    *(uint8_t*)0x7fff001fed9f = t386;
    *(uint8_t*)0x7fff001fed9e = t387;
    *(uint8_t*)0x7fff001fed9d = t388;
    *(uint8_t*)0x7fff001fed9c = t389;
    *(uint8_t*)0x7fff001fed9b = t390;
    *(uint8_t*)0x7fff001fed9a = t391;
    *(uint8_t*)0x7fff001fed99 = t392;
    *(uint64_t*)0x7fff001fed98 = v3814;

    // 0x141fa9e3c: add r11d, eax
    *(bytes<0>*)<sym> = t393;

    // 0x141fa9e66: cmp rdi, rcx
    *(bytes<0>*)<sym> = t394;

    // 0x141fa9e75: cmp rdx, rcx
    *(bytes<0>*)<sym> = t395;

    // 0x141fa9e78: lea edi, [r11 + r8]
    *(bytes<0>*)<sym> = t396;

    // 0x141fa9e7c: adc r11d, r8d
    *(bytes<0>*)<sym> = t397;

    // 0x141fa9ea3: dec r11d
    *(bytes<0>*)<sym> = t398;

    // 0x141fa9ea6: shr r11d, 0x1c
    *(bytes<0>*)<sym> = t399;

    // 0x141fa9eaa: and r11d, 1
    *(bytes<0>*)<sym> = t400;

    // 0x141fa9eb6: xor eax, esi
    *(bytes<0>*)<sym> = t401;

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
    *(bytes<0>*)<sym> = t402;
    *(bytes<0>*)<sym> = t403;

    // 0x141faa0ab: mov dword ptr [rbp - 0x2c], ecx
    *(uint8_t*)0x7fff001fee07 = t404;
    *(uint8_t*)0x7fff001fee06 = t405;
    *(uint8_t*)0x7fff001fee05 = t406;
    *(uint8_t*)0x7fff001fee04 = v4973;
    *(uint32_t*)0x7fff001fee04 = v4974;

    // 0x141faa0b2: and ecx, edx
    *(bytes<0>*)<sym> = t407;

    // 0x141faa0b4: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t408;
    *(uint8_t*)0x7fff001fedf6 = t409;
    *(uint8_t*)0x7fff001fedf5 = t410;
    *(uint8_t*)0x7fff001fedf4 = t411;
    *(uint8_t*)0x7fff001fedf3 = t412;
    *(uint8_t*)0x7fff001fedf2 = t413;
    *(uint8_t*)0x7fff001fedf1 = t414;
    *(uint64_t*)0x7fff001fedf0 = v4987;

    // 0x141faa104: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0xea;
    *(uint8_t*)0x7fff001fedd6 = 0xf7;
    *(uint8_t*)0x7fff001fedd5 = 0x38;
    *(uint8_t*)0x7fff001fedd4 = 0xa4;
    *(uint8_t*)0x7fff001fedd3 = 0xec;
    *(uint8_t*)0x7fff001fedd2 = 0xe1;
    *(uint8_t*)0x7fff001fedd1 = 0xda;
    *(uint64_t*)0x7fff001fedd0 = v5089;

    // 0x141faa22b: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5431;

    // 0x141faa2a2: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5466;

    // 0x141faa2ad: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t415;
    *(uint8_t*)0x7fff001fee2e = t416;
    *(uint8_t*)0x7fff001fee2d = t417;
    *(uint8_t*)0x7fff001fee2c = t418;
    *(uint8_t*)0x7fff001fee2b = t419;
    *(uint8_t*)0x7fff001fee2a = t420;
    *(uint8_t*)0x7fff001fee29 = t421;
    *(uint64_t*)0x7fff001fee28 = v5611;

    // 0x141faa324: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t422;
    *(uint8_t*)0x7fff001fee1e = t423;
    *(uint8_t*)0x7fff001fee1d = t424;
    *(uint8_t*)0x7fff001fee1c = t425;
    *(uint8_t*)0x7fff001fee1b = t426;
    *(uint8_t*)0x7fff001fee1a = t427;
    *(uint8_t*)0x7fff001fee19 = t428;
    *(uint64_t*)0x7fff001fee18 = v5757;

    // 0x141faa45e: mov qword ptr [rsi], rcx
    *(uint8_t*)0x7fff001fee47 = t429;
    *(uint8_t*)0x7fff001fee46 = t430;
    *(uint8_t*)0x7fff001fee45 = t431;
    *(uint8_t*)0x7fff001fee44 = t432;
    *(uint8_t*)0x7fff001fee43 = t433;
    *(uint8_t*)0x7fff001fee42 = t434;
    *(uint8_t*)0x7fff001fee41 = t435;
    *(uint64_t*)0x7fff001fee40 = v6112;

    // 0x141faa461: mov qword ptr [rsi + 8], r12
    *(uint8_t*)0x7fff001fee4f = t436;
    *(uint8_t*)0x7fff001fee4e = t437;
    *(uint8_t*)0x7fff001fee4d = t438;
    *(uint8_t*)0x7fff001fee4c = t439;
    *(uint8_t*)0x7fff001fee4b = t440;
    *(uint8_t*)0x7fff001fee4a = t441;
    *(uint8_t*)0x7fff001fee49 = t442;
    *(uint64_t*)0x7fff001fee48 = v5735;

    // 0x141faa469: mov qword ptr [rsi + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t443;
    *(uint8_t*)0x7fff001fee76 = t444;
    *(uint8_t*)0x7fff001fee75 = t445;
    *(uint8_t*)0x7fff001fee74 = t446;
    *(uint8_t*)0x7fff001fee73 = t447;
    *(uint8_t*)0x7fff001fee72 = t448;
    *(uint8_t*)0x7fff001fee71 = t449;
    *(uint64_t*)0x7fff001fee70 = v6136;

    // 0x141faa46d: mov qword ptr [rsi + 0xa8], r15
    *(uint8_t*)0x7fff001feeef = t450;
    *(uint8_t*)0x7fff001feeee = t451;
    *(uint8_t*)0x7fff001feeed = t452;
    *(uint8_t*)0x7fff001feeec = t453;
    *(uint8_t*)0x7fff001feeeb = t454;
    *(uint8_t*)0x7fff001feeea = t455;
    *(uint8_t*)0x7fff001feee9 = t456;
    *(uint64_t*)0x7fff001feee8 = v5842;

    // 0x141faa474: mov qword ptr [rsi + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t457;
    *(uint8_t*)0x7fff001fef2e = t458;
    *(uint8_t*)0x7fff001fef2d = t459;
    *(uint8_t*)0x7fff001fef2c = t460;
    *(uint8_t*)0x7fff001fef2b = t461;
    *(uint8_t*)0x7fff001fef2a = t462;
    *(uint8_t*)0x7fff001fef29 = t463;
    *(uint64_t*)0x7fff001fef28 = v5883;

    // 0x141faa47b: mov qword ptr [rsi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t464;
    *(uint8_t*)0x7fff001fef36 = t465;
    *(uint8_t*)0x7fff001fef35 = t466;
    *(uint8_t*)0x7fff001fef34 = t467;
    *(uint8_t*)0x7fff001fef33 = t468;
    *(uint8_t*)0x7fff001fef32 = t469;
    *(uint8_t*)0x7fff001fef31 = t470;
    *(uint64_t*)0x7fff001fef30 = v5980;

    // 0x141faa482: mov qword ptr [rsi + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t471;
    *(uint8_t*)0x7fff001fef3e = t472;
    *(uint8_t*)0x7fff001fef3d = t473;
    *(uint8_t*)0x7fff001fef3c = t474;
    *(uint8_t*)0x7fff001fef3b = t475;
    *(uint8_t*)0x7fff001fef3a = t476;
    *(uint8_t*)0x7fff001fef39 = t477;
    *(uint64_t*)0x7fff001fef38 = v6088;

    // 0x141faa49e: movzx ecx, cl
    *(bytes<0>*)<sym> = t478;
    *(bytes<0>*)<sym> = t479;

    // 0x141faa4a4: and eax, ecx
    *(bytes<0>*)<sym> = t480;

    // 0x141faa4c9: mov qword ptr [rsi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t481;
    *(uint8_t*)0x7fff001fef46 = t482;
    *(uint8_t*)0x7fff001fef45 = t483;
    *(uint8_t*)0x7fff001fef44 = t484;
    *(uint8_t*)0x7fff001fef43 = t485;
    *(uint8_t*)0x7fff001fef42 = t486;
    *(uint8_t*)0x7fff001fef41 = t487;
    *(uint64_t*)0x7fff001fef40 = v6252;

    // 0x141faa52a: mov qword ptr [rsi + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t488;
    *(uint8_t*)0x7fff001fef66 = t489;
    *(uint8_t*)0x7fff001fef65 = t490;
    *(uint8_t*)0x7fff001fef64 = t491;
    *(uint8_t*)0x7fff001fef63 = t492;
    *(uint8_t*)0x7fff001fef62 = t493;
    *(uint8_t*)0x7fff001fef61 = t494;
    *(uint64_t*)0x7fff001fef60 = v6379;

    // 0x141faa574: mov qword ptr [rsi + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t495;
    *(uint8_t*)0x7fff001fef96 = t496;
    *(uint8_t*)0x7fff001fef95 = t497;
    *(uint8_t*)0x7fff001fef94 = t498;
    *(uint8_t*)0x7fff001fef93 = t499;
    *(uint8_t*)0x7fff001fef92 = t500;
    *(uint8_t*)0x7fff001fef91 = t501;
    *(uint64_t*)0x7fff001fef90 = v6459;

    // 0x141faa5e7: mov qword ptr [rsi + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = t502;
    *(uint8_t*)0x7fff001fef9e = t503;
    *(uint8_t*)0x7fff001fef9d = t504;
    *(uint8_t*)0x7fff001fef9c = t505;
    *(uint8_t*)0x7fff001fef9b = t506;
    *(uint8_t*)0x7fff001fef9a = t507;
    *(uint8_t*)0x7fff001fef99 = t508;
    *(uint64_t*)0x7fff001fef98 = v6558;

    // 0x141faa603: mov qword ptr [rsi + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t509;
    *(uint8_t*)0x7fff001fefb6 = t510;
    *(uint8_t*)0x7fff001fefb5 = t511;
    *(uint8_t*)0x7fff001fefb4 = t512;
    *(uint8_t*)0x7fff001fefb3 = t513;
    *(uint8_t*)0x7fff001fefb2 = t514;
    *(uint8_t*)0x7fff001fefb1 = t515;
    *(uint64_t*)0x7fff001fefb0 = v6593;

    // 0x141faa64f: mov qword ptr [rsi + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t516;
    *(uint8_t*)0x7fff001fefde = t517;
    *(uint8_t*)0x7fff001fefdd = t518;
    *(uint8_t*)0x7fff001fefdc = t519;
    *(uint8_t*)0x7fff001fefdb = t520;
    *(uint8_t*)0x7fff001fefda = t521;
    *(uint8_t*)0x7fff001fefd9 = t522;
    *(uint64_t*)0x7fff001fefd8 = v6664;

    // 0x14046cb47: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xcb;
    *(uint64_t*)0x7fff001fee38 = 0x14046cb4c;

    // 0x14046cb54: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xcb;
    *(uint64_t*)0x7fff001feff8 = 0x14046cb58;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;
```
