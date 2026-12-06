# Devirtualized pseudocode — chain driver_14045d45f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045d45f` |
| seed | `0xc21e0bfc2359d666` |
| insns_emulated | `4000` |
| expected_insns | `556` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x141428ba9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3358 |
| raw mem_writes | 5004 |
| stmts after lifting | 8362 |
| constant-only writes before fold | 5443 |
| constant-only writes after fold  | 5443 |
| byte-stores coalesced | 556 |
| stmts killed by DCE | 4527 |
| CSE duplicate RHS avoided | 44 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x393ba369be224b2e
   rcx = 0x6
   rdx = 0x1
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feca0
   rip = 0x141428bac
```

## CSE common sub-expressions

```
    t1 = (v3280 ^ v3276)
    t2 = (v3282 * v3276)
    t3 = (v3293 >> 0x3c)
    t4 = (v3302 >> 0x20)
    t5 = (v3304 >> (zext<64>(extract<7:0>(v3295)) & 0x3f))
    t6 = (v3311 ^ v3289)
    t7 = (v3341 * v3276)
    t8 = (v3354 ^ v3352)
    t9 = (v3358 * v3352)
   t10 = (v3369 >> 0x3c)
   t11 = (v3378 >> 0x20)
   t12 = (v3380 >> (zext<64>(extract<7:0>(v3371)) & 0x3f))
   t13 = (v3387 ^ v3365)
   t14 = (v3394 * v3352)
   t15 = (v3348 ^ v3401)
   t16 = (v3414 ^ v3412)
   t17 = (v3416 * v3412)
   t18 = (v3427 >> 0x3c)
   t19 = (v3436 >> 0x20)
   t20 = (v3438 >> (zext<64>(extract<7:0>(v3429)) & 0x3f))
   t21 = (v3452 + v3405)
   t22 = (v3445 ^ v3423)
   t23 = (v3462 * v3412)
   t24 = (v3469 ^ v3401)
   t25 = (v3482 ^ v3480)
   t26 = (v3495 * v3480)
   t27 = (v3506 >> 0x3c)
   t28 = (v3515 >> 0x20)
   t29 = (v3517 >> (zext<64>(extract<7:0>(v3508)) & 0x3f))
   t30 = (v3531 ^ v3473)
   t31 = (v3524 ^ v3502)
   t32 = (v3540 * v3480)
   t33 = (v3547 ^ v3401)
   t34 = (v3558 ^ v3551)
   t35 = (v3588 + v3569)
   t36 = (v3560 | v3533)
   t37 = concat(0x0, ((v3642 == 1) ? 0x1 : 0x0))
   t38 = (v3648 ^ v3646)
   t39 = (v3650 * v3646)
   t40 = (v3661 >> 0x3c)
   t41 = (v3670 >> 0x20)
   t42 = (v3672 >> (zext<64>(extract<7:0>(v3663)) & 0x3f))
   t43 = (v3679 ^ v3657)
   t44 = (v3686 * v3646)
   t45 = (v3693 ^ v3401)
   t46 = concat(0x0, ((v3719 == 1) ? 0x1 : 0x0))
   t47 = (v3729 ^ v3727)
   t48 = (v3733 * v3727)
   t49 = (v3744 >> 0x3c)
   t50 = (v3753 >> 0x20)
   t51 = (v3755 >> (zext<64>(extract<7:0>(v3746)) & 0x3f))
   t52 = zext<?>(v3769)
   t53 = (v3762 ^ v3740)
   t54 = (v3790 * v3727)
   t55 = (v3803 ^ v3801)
   t56 = (v3805 * v3801)
   t57 = (v3816 >> 0x3c)
   t58 = (v3825 >> 0x20)
   t59 = (v3827 >> (zext<64>(extract<7:0>(v3818)) & 0x3f))
   t60 = (v3834 ^ v3812)
   t61 = (v3841 * v3801)
   t62 = (v3797 ^ v3848)
   t63 = (v3861 ^ v3859)
   t64 = (v3865 * v3859)
   t65 = (v3876 >> 0x3c)
   t66 = (v3885 >> 0x20)
   t67 = (v3887 >> (zext<64>(extract<7:0>(v3878)) & 0x3f))
   t68 = (v3901 ^ v3852)
   t69 = (v3894 ^ v3872)
   t70 = (v3910 * v3859)
   t71 = (v3917 ^ v3848)
   t72 = (v3928 ^ v3921)
   t73 = (v3454 * v3777)
   t74 = (v3950 - v3937)
   t75 = (v3930 | v3903)
   t76 = concat(0x0, ((v3982 == 1) ? 0x1 : 0x0))
   t77 = (v3995 ^ v3993)
   t78 = (v4008 * v3993)
   t79 = (v4019 >> 0x3c)
   t80 = (v4028 >> 0x20)
   t81 = (v4030 >> (zext<64>(extract<7:0>(v4021)) & 0x3f))
   t82 = (v4037 ^ v4015)
   t83 = (v4044 * v3993)
   t84 = (v4051 ^ v3848)
   t85 = concat(0x0, ((v4077 == 1) ? 0x1 : 0x0))
   t86 = (v4085 ^ v4083)
   t87 = (v4087 * v4083)
   t88 = (v4098 >> 0x3c)
   t89 = (v4107 >> 0x20)
   t90 = (v4109 >> (zext<64>(extract<7:0>(v4100)) & 0x3f))
   t91 = (v4116 ^ v4094)
   t92 = (v4143 * v4083)
   t93 = (v4150 ^ v3848)
   t94 = (v4180 - v4172)
   t95 = (v4190 + v4182)
   t96 = (v4208 ^ v4206)
   t97 = (v4212 * v4206)
   t98 = (v4223 >> 0x3c)
   t99 = (v4232 >> 0x20)
  t100 = (v4234 >> (zext<64>(extract<7:0>(v4225)) & 0x3f))
  t101 = (v4248 - v4172)
  t102 = (v4241 ^ v4219)
  t103 = (v4266 * v4206)
  t104 = (v4279 ^ v4277)
  t105 = (v4281 * v4277)
  t106 = (v4292 >> 0x3c)
  t107 = (v4301 >> 0x20)
  t108 = (v4303 >> (zext<64>(extract<7:0>(v4294)) & 0x3f))
  t109 = (v4310 ^ v4288)
  t110 = (v4317 * v4277)
  t111 = (v4273 ^ v4324)
  t112 = (v4337 ^ v4335)
  t113 = (v4341 * v4335)
  t114 = (v4352 >> 0x3c)
  t115 = (v4361 >> 0x20)
  t116 = (v4363 >> (zext<64>(extract<7:0>(v4354)) & 0x3f))
  t117 = (v4377 ^ v4328)
  t118 = (v4370 ^ v4348)
  t119 = (v4386 * v4335)
  t120 = (v4393 ^ v4324)
  t121 = (v4404 ^ v4397)
  t122 = (v4406 | v4379)
  t123 = concat(extract<63:8>(v4443), ((v4448 == 1) ? 0x1 : 0x0))
  t124 = (v4454 ^ v4452)
  t125 = (v4469 * v4452)
  t126 = (v4480 >> 0x3c)
  t127 = (v4489 >> 0x20)
  t128 = (v4491 >> (zext<64>(extract<7:0>(v4482)) & 0x3f))
  t129 = concat(extract<63:8>(v4443), 0x0)
  t130 = (v4498 ^ v4476)
  t131 = (v4577 * v4452)
  t132 = (v4584 ^ v4324)
  t133 = concat(0x0, ((v4610 == 1) ? 0x1 : 0x0))
  t134 = (v4456 ^ v4623)
  t135 = (v4625 * v4623)
  t136 = (v4636 >> 0x3c)
  t137 = (v4645 >> 0x20)
  t138 = (v4647 >> (zext<64>(extract<7:0>(v4638)) & 0x3f))
  t139 = (v4654 ^ v4632)
  t140 = (v4661 * v4623)
  t141 = (v4668 ^ v4324)
  t142 = (v4713 + v4672)
  t143 = (v4672 - v4172)
  t144 = (v4753 + v4745)
  t145 = (v4172 + v4699)
  t146 = (v4787 + v4779)
  t147 = (v4838 * v4840)
  t148 = (v4846 + v4842)
  t149 = (v4879 + v4871)
  t150 = (v4903 + v4895)
  t151 = (v5006 + v5008)
  t152 = (v5018 - v4822)
  t153 = (v5020 * v5030)
  t154 = (v5010 - v4822)
  t155 = (v5041 - v5037)
  t156 = (v5037 + v5073)
  t157 = (v5123 - v5008)
  t158 = (v5135 - v5133)
  t159 = (v5125 * v5030)
  t160 = (v5137 * v5149)
  t161 = (v5156 + v5133)
  t162 = (v5181 * v5149)
  t163 = (v5189 + v5073)
  t164 = (v5260 - v5008)
  t165 = (v5262 - v5145)
  t166 = (v5282 + v5008)
  t167 = (v5340 + v4154)
  t168 = (v5395 * v3770)
  t169 = (v5397 + v5354)
  t170 = (v5433 + v5425)
  t171 = (v5435 + v4801)
  t172 = zext<?>(v6257)
  t173 = zext<?>(v6334)
  t174 = zext<?>(v6411)
  t175 = zext<?>(v6564)
  t176 = zext<?>(v6793)
  t177 = zext<?>(v6832)
  t178 = zext<?>(v6909)
  t179 = zext<?>(v7024)
  t180 = zext<?>(v7063)
  t181 = zext<?>(v7102)
  t182 = (v7330 + 0x6)
  t183 = (v7364 & 0xffffffffffffff00)
  t184 = (v7510 + 0x6)
  t185 = (v7544 & 0xffffffffffffff00)
  t186 = (v7690 + 0x6)
  t187 = (v7724 & 0xffffffffffffff00)
  t188 = (v7870 + 0x6)
  t189 = (v7904 & 0xffffffffffffff00)
  t190 = (v8050 + 0x6)
  t191 = (v8084 & 0xffffffffffffff00)
  t192 = (v8230 + 0x6)
  t193 = (v8264 & 0xffffffffffffff00)
  t194 = zext<?>(v8709)
  t195 = zext<?>(v9070)
  t196 = (v10270 + v10210)
  t197 = (v10313 + v10126)
  t198 = (v10210 + v10045)
  t199 = (v10329 + v10126)
  t200 = zext<?>(v14054)
  t201 = zext<?>(v14057)
  t202 = zext<?>(v14065)
  t203 = zext<?>(v14070)
  t204 = (v14078 >> 0x16)
  t205 = zext<?>(v14098)
  t206 = zext<?>(v14101)
  t207 = zext<?>(v14119)
  t208 = zext<?>(v14122)
  t209 = (v14123 << 0x16)
  t210 = (v14071 | v14133)
  t211 = zext<?>(v14147)
  t212 = (v14155 >> 0x2c)
  t213 = zext<?>(v14183)
  t214 = (v14184 << 0x2c)
  t215 = (v14140 & v14199)
  t216 = (v14201 - v13878)
  t217 = (v14208 + v14192)
  t218 = (v14224 - v13878)
  t219 = (v14245 + v14226)
  t220 = (v14255 + v14247)
  t221 = (v14271 - v14265)
  t222 = (v14285 + v14265)
  t223 = zext<?>(v14314)
  t224 = zext<?>(v14317)
  t225 = zext<?>(v14332)
  t226 = (v14340 >> 0x15)
  t227 = zext<?>(v14349)
  t228 = zext<?>(v14352)
  t229 = zext<?>(v14375)
  t230 = zext<?>(v14378)
  t231 = (v14379 << 0x15)
  t232 = (v14333 | v14389)
  t233 = zext<?>(v14405)
  t234 = (v14413 >> 0x2a)
  t235 = zext<?>(v14422)
  t236 = zext<?>(v14425)
  t237 = zext<?>(v14452)
  t238 = zext<?>(v14455)
  t239 = (v14456 << 0x2a)
  t240 = (v14396 & v14473)
  t241 = (v14475 | v14466)
  t242 = zext<?>(v14489)
  t243 = (v14497 >> 0x3f)
  t244 = concat(extract<63:8>(v14466), (((~(v14521) & ~(v14525)) == 1) ? 0x1 : 0x0))
  t245 = concat(extract<63:8>(v14466), ((((~(v14521) & ~(v14525)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v14501)))
  t246 = zext<?>(v14537)
  t247 = (v14538 << 0x3f)
  t248 = ((extract<0:0>((v14482 >> 0x3f)) == 0) ? v14482 : (v14482 & (v14482 - 0x8000000000000000)))
  t249 = (v14548 - v14550)
  t250 = (v14552 + v14540)
  t251 = (v14698 - v14700)
  t252 = (v14718 - v14712)
  t253 = (v14730 + v14712)
  t254 = (v14881 - v14291)
  t255 = (v14937 - v14734)
  t256 = zext<?>(v14993)
  t257 = zext<?>(v15000)
  t258 = concat(0x0, ((v15017 == 1) ? 0x1 : 0x0))
  t259 = zext<?>(v15027)
  t260 = (v15036 << 0x16)
  t261 = (v15001 | v15038)
  t262 = concat(0x0, ((v15064 == 1) ? 0x1 : 0x0))
  t263 = zext<?>(v15068)
  t264 = zext<?>(v15076)
  t265 = (v15077 << 0x2c)
  t266 = (v15045 & v15092)
  t267 = (v15094 - v15101)
  t268 = (v15103 + v15085)
  t269 = (v15121 + v14226)
  t270 = (v15136 + v15128)
  t271 = (v15146 - v15152)
  t272 = (v15164 + v15152)
  t273 = zext<?>(v15191)
  t274 = zext<?>(v15207)
  t275 = (v15208 << 0x15)
  t276 = (v15192 | v15218)
  t277 = zext<?>(v15232)
  t278 = zext<?>(v15248)
  t279 = (v15249 << 0x2a)
  t280 = (v15225 & v15266)
  t281 = (v15268 | v15259)
  t282 = zext<?>(v15282)
  t283 = concat(0x1fff, (((~(v15292) & ~(v15296)) == 1) ? 0x1 : 0x0))
  t284 = concat(0x1fff, ((((~(v15292) & ~(v15296)) == 1) ? 0x1 : 0x0) ^ v14516))
  t285 = ((extract<0:0>((v15275 >> 0x3f)) == 0) ? v15275 : (v15275 & (v15275 - 0x8000000000000000)))
  t286 = (v15308 - v15101)
  t287 = zext<?>(v15319)
  t288 = (v15320 << 0x3f)
  t289 = (v15310 + v15322)
  t290 = (v15592 - v15176)
  t291 = (0xffffffffffffffe0 + (v9996 + v16554))
  t292 = (v16963 - v16961)
  t293 = (v17003 - v16961)
  t294 = (v17005 - v16997)
  t295 = (v16965 - v16997)
  t296 = (v16997 + v16961)
  t297 = (v17029 + v17041)
  t298 = (v17021 - v17041)
  t299 = (v17013 - v17041)
  t300 = (v17045 + v17073)
  t301 = (v17061 - v17073)
  t302 = (v17053 - v17073)
  t303 = (v17166 - v17001)
  t304 = (v17001 + v17178)
  t305 = (v17184 - v17182)
  t306 = (v17178 + v17194)
  t307 = (v17168 - v17198)
  t308 = (v17214 - v17182)
  t309 = (v17216 - v17194)
  t310 = (v17194 + v17182)
  t311 = (v17224 - v17242)
  t312 = (v17206 - v17242)
  t313 = (v17232 + v17242)
  t314 = (0xffffffffffffffe0 + (v9996 + v17820))
  t315 = (0xffffffffffffffe0 + (v9996 + v18157))
  t316 = concat(extract<63:8>(v18396), 0x0)
  t317 = (v18564 - v18557)
  t318 = (v18574 + v18566)
  t319 = (v18609 - v18611)
  t320 = (v18627 - v18611)
  t321 = (v18629 - v18623)
  t322 = (v18727 - v18714)
  t323 = (v18743 + v18735)
  t324 = (v18714 + v18557)
  t325 = (v18761 + v18753)
  t326 = (v18647 + v18623)
  t327 = (v18611 + v18794)
  t328 = (v18613 - v18794)
  t329 = (v18802 + v18860)
  t330 = (v18794 + v18860)
  t331 = (v18810 - v18860)
  t332 = -(v18872)
  t333 = (v19232 - v19226)
  t334 = (v19306 + v19226)
  t335 = (v19291 - v19226)
  t336 = (v19342 - v19306)
  t337 = (v19424 - v19306)
  t338 = (v19647 + v19639)
  t339 = (v19696 - v19689)
  t340 = (v19698 + v19717)
  t341 = zext<?>(v19748)
  t342 = zext<?>(v19751)
  t343 = zext<?>(v19759)
  t344 = zext<?>(v19762)
  t345 = (v19770 >> 0x18)
  t346 = zext<?>(v19790)
  t347 = zext<?>(v19793)
  t348 = zext<?>(v19811)
  t349 = zext<?>(v19814)
  t350 = (v19815 << 0x18)
  t351 = (v19763 | v19825)
  t352 = zext<?>(v19839)
  t353 = (v19746 >> 0x30)
  t354 = zext<?>(v20011)
  t355 = concat(extract<63:16>(v20012), (extract<15:0>(v19847) + zext<?>(v19867)))
  t356 = zext<?>(v20023)
  t357 = (v20024 << 0x30)
  t358 = (v19832 & v20033)
  t359 = (v20035 | v20026)
  t360 = (v19689 + v20060)
  t361 = (v20042 - v20062)
  t362 = (v20072 + v20062)
  t363 = (v20064 + v20093)
  t364 = (v20114 - v19740)
  t365 = (v20132 - v20116)
  t366 = (v20116 + v20074)
  t367 = (v20378 - v20060)
  t368 = (v21435 - v21431)
  t369 = (v21456 - v21431)
  t370 = (v21431 + v21466)
  t371 = (v21468 + v21476)
  t372 = (v21458 - v21476)
  t373 = (v21529 - v19291)
  t374 = (v22913 + v21510)
  t375 = (v23205 - v19689)
  t376 = (v23207 + v23215)
  t377 = (v23225 - v20042)
  t378 = (v23241 - v23237)
  t379 = (v23276 - v23237)
  t380 = (v23278 - v23255)
  t381 = (v23286 + v23259)
  t382 = (v23237 + v20074)
  t383 = (v23253 - v23255)
  t384 = (v23302 + v23255)
  t385 = (v23203 + v23643)
  t386 = extract<63:56>(v2048)
  t387 = extract<55:48>(v2048)
  t388 = extract<47:40>(v2048)
  t389 = extract<39:32>(v2048)
  t390 = extract<31:24>(v2048)
  t391 = extract<23:16>(v2048)
  t392 = extract<15:8>(v2048)
  t393 = extract<63:56>(v2050)
  t394 = extract<55:48>(v2050)
  t395 = extract<47:40>(v2050)
  t396 = extract<39:32>(v2050)
  t397 = extract<31:24>(v2050)
  t398 = extract<23:16>(v2050)
  t399 = extract<15:8>(v2050)
  t400 = extract<63:56>(v2054)
  t401 = extract<55:48>(v2054)
  t402 = extract<47:40>(v2054)
  t403 = extract<39:32>(v2054)
  t404 = extract<31:24>(v2054)
  t405 = extract<23:16>(v2054)
  t406 = extract<15:8>(v2054)
  t407 = extract<63:56>(v2058)
  t408 = extract<55:48>(v2058)
  t409 = extract<47:40>(v2058)
  t410 = extract<39:32>(v2058)
  t411 = extract<31:24>(v2058)
  t412 = extract<23:16>(v2058)
  t413 = extract<15:8>(v2058)
  t414 = extract<63:56>(v2056)
  t415 = extract<55:48>(v2056)
  t416 = extract<47:40>(v2056)
  t417 = extract<39:32>(v2056)
  t418 = extract<31:24>(v2056)
  t419 = extract<23:16>(v2056)
  t420 = extract<15:8>(v2056)
  t421 = extract<63:56>(v2051)
  t422 = extract<55:48>(v2051)
  t423 = extract<47:40>(v2051)
  t424 = extract<39:32>(v2051)
  t425 = extract<31:24>(v2051)
  t426 = extract<23:16>(v2051)
  t427 = extract<15:8>(v2051)
  t428 = extract<63:56>(v2053)
  t429 = extract<55:48>(v2053)
  t430 = extract<47:40>(v2053)
  t431 = extract<39:32>(v2053)
  t432 = extract<31:24>(v2053)
  t433 = extract<23:16>(v2053)
  t434 = extract<15:8>(v2053)
  t435 = extract<63:56>(v2055)
  t436 = extract<55:48>(v2055)
  t437 = extract<47:40>(v2055)
  t438 = extract<39:32>(v2055)
  t439 = extract<31:24>(v2055)
  t440 = extract<23:16>(v2055)
  t441 = extract<15:8>(v2055)
  t442 = extract<63:56>(v2057)
  t443 = extract<55:48>(v2057)
  t444 = extract<47:40>(v2057)
  t445 = extract<39:32>(v2057)
  t446 = extract<31:24>(v2057)
  t447 = extract<23:16>(v2057)
  t448 = extract<15:8>(v2057)
  t449 = extract<63:56>(v2403)
  t450 = extract<55:48>(v2403)
  t451 = extract<47:40>(v2403)
  t452 = extract<39:32>(v2403)
  t453 = extract<31:24>(v2403)
  t454 = extract<23:16>(v2403)
  t455 = extract<15:8>(v2403)
  t456 = extract<63:56>(v2059)
  t457 = extract<55:48>(v2059)
  t458 = extract<47:40>(v2059)
  t459 = extract<39:32>(v2059)
  t460 = extract<31:24>(v2059)
  t461 = extract<23:16>(v2059)
  t462 = extract<15:8>(v2059)
  t463 = extract<63:56>(v2049)
  t464 = extract<55:48>(v2049)
  t465 = extract<47:40>(v2049)
  t466 = extract<39:32>(v2049)
  t467 = extract<31:24>(v2049)
  t468 = extract<23:16>(v2049)
  t469 = extract<15:8>(v2049)
  t470 = extract<63:56>(v3356)
  t471 = extract<55:48>(v3356)
  t472 = extract<47:40>(v3356)
  t473 = extract<39:32>(v3356)
  t474 = extract<31:24>(v3356)
  t475 = extract<23:16>(v3356)
  t476 = extract<15:8>(v3356)
  t477 = extract<63:56>(v3590)
  t478 = extract<55:48>(v3590)
  t479 = extract<47:40>(v3590)
  t480 = extract<39:32>(v3590)
  t481 = extract<31:24>(v3590)
  t482 = extract<23:16>(v3590)
  t483 = extract<15:8>(v3590)
  t484 = (v3697 - v3704)
  t485 = (extract<31:0>(v3723) & extract<31:0>(v3644))
  t486 = extract<63:56>(v3770)
  t487 = extract<55:48>(v3770)
  t488 = extract<47:40>(v3770)
  t489 = extract<39:32>(v3770)
  t490 = extract<31:24>(v3769)
  t491 = extract<23:16>(v3769)
  t492 = extract<15:8>(v3769)
  t493 = extract<63:56>(v3863)
  t494 = extract<55:48>(v3863)
  t495 = extract<47:40>(v3863)
  t496 = extract<39:32>(v3863)
  t497 = extract<31:24>(v3863)
  t498 = extract<23:16>(v3863)
  t499 = extract<15:8>(v3863)
  t500 = (v4055 - v4062)
  t501 = extract<63:56>(v4154)
  t502 = extract<55:48>(v4154)
  t503 = extract<47:40>(v4154)
  t504 = extract<39:32>(v4154)
  t505 = extract<31:24>(v4154)
  t506 = extract<23:16>(v4154)
  t507 = extract<15:8>(v4154)
  t508 = extract<63:56>(v4339)
  t509 = extract<55:48>(v4339)
  t510 = extract<47:40>(v4339)
  t511 = extract<39:32>(v4339)
  t512 = extract<31:24>(v4339)
  t513 = extract<23:16>(v4339)
  t514 = extract<15:8>(v4339)
  t515 = extract<63:56>(v4518)
  t516 = extract<55:48>(v4518)
  t517 = extract<47:40>(v4518)
  t518 = extract<39:32>(v4518)
  t519 = extract<31:24>(v4518)
  t520 = extract<23:16>(v4518)
  t521 = extract<15:8>(v4518)
  t522 = extract<63:56>(v4542)
  t523 = extract<55:48>(v4542)
  t524 = extract<47:40>(v4542)
  t525 = extract<39:32>(v4542)
  t526 = extract<31:24>(v4542)
  t527 = extract<23:16>(v4542)
  t528 = extract<15:8>(v4542)
  t529 = (v4588 - v4595)
  t530 = extract<63:56>(v4801)
  t531 = extract<55:48>(v4801)
  t532 = extract<47:40>(v4801)
  t533 = extract<39:32>(v4801)
  t534 = extract<31:24>(v4801)
  t535 = extract<23:16>(v4801)
  t536 = extract<15:8>(v4801)
  t537 = extract<63:56>(v5099)
  t538 = extract<55:48>(v5099)
  t539 = extract<47:40>(v5099)
  t540 = extract<39:32>(v5099)
  t541 = extract<31:24>(v5099)
  t542 = extract<23:16>(v5099)
  t543 = extract<15:8>(v5099)
  t544 = extract<63:56>(v5089)
  t545 = extract<55:48>(v5089)
  t546 = extract<47:40>(v5089)
  t547 = extract<39:32>(v5089)
  t548 = extract<31:24>(v5089)
  t549 = extract<23:16>(v5089)
  t550 = extract<15:8>(v5089)
  t551 = extract<63:56>(v5160)
  t552 = extract<55:48>(v5160)
  t553 = extract<47:40>(v5160)
  t554 = extract<39:32>(v5160)
  t555 = extract<31:24>(v5160)
  t556 = extract<23:16>(v5160)
  t557 = extract<15:8>(v5160)
  t558 = extract<63:56>(v5193)
  t559 = extract<55:48>(v5193)
  t560 = extract<47:40>(v5193)
  t561 = extract<39:32>(v5193)
  t562 = extract<31:24>(v5193)
  t563 = extract<23:16>(v5193)
  t564 = extract<15:8>(v5193)
  t565 = extract<63:56>(v5290)
  t566 = extract<55:48>(v5290)
  t567 = extract<47:40>(v5290)
  t568 = extract<39:32>(v5290)
  t569 = extract<31:24>(v5290)
  t570 = extract<23:16>(v5290)
  t571 = extract<15:8>(v5290)
  t572 = extract<63:56>(v5477)
  t573 = extract<55:48>(v5477)
  t574 = extract<47:40>(v5477)
  t575 = extract<39:32>(v5477)
  t576 = extract<31:24>(v5477)
  t577 = extract<23:16>(v5477)
  t578 = extract<15:8>(v5477)
  t579 = extract<63:56>(v5483)
  t580 = extract<55:48>(v5483)
  t581 = extract<47:40>(v5483)
  t582 = extract<39:32>(v5483)
  t583 = extract<31:24>(v5483)
  t584 = extract<23:16>(v5483)
  t585 = extract<15:8>(v5483)
  t586 = extract<63:56>(v5487)
  t587 = extract<55:48>(v5487)
  t588 = extract<47:40>(v5487)
  t589 = extract<39:32>(v5487)
  t590 = extract<31:24>(v5487)
  t591 = extract<23:16>(v5487)
  t592 = extract<15:8>(v5487)
  t593 = extract<63:56>(v5489)
  t594 = extract<55:48>(v5489)
  t595 = extract<47:40>(v5489)
  t596 = extract<39:32>(v5489)
  t597 = extract<31:24>(v5489)
  t598 = extract<23:16>(v5489)
  t599 = extract<15:8>(v5489)
  t600 = extract<63:56>(v5497)
  t601 = extract<55:48>(v5497)
  t602 = extract<47:40>(v5497)
  t603 = extract<39:32>(v5497)
  t604 = extract<31:24>(v5497)
  t605 = extract<23:16>(v5497)
  t606 = extract<15:8>(v5497)
  t607 = extract<63:56>(v5527)
  t608 = extract<55:48>(v5527)
  t609 = extract<47:40>(v5527)
  t610 = extract<39:32>(v5527)
  t611 = extract<31:24>(v5527)
  t612 = extract<23:16>(v5527)
  t613 = extract<15:8>(v5527)
  t614 = extract<63:56>(v5507)
  t615 = extract<55:48>(v5507)
  t616 = extract<47:40>(v5507)
  t617 = extract<39:32>(v5507)
  t618 = extract<31:24>(v5507)
  t619 = extract<23:16>(v5507)
  t620 = extract<15:8>(v5507)
  t621 = extract<63:56>(v5511)
  t622 = extract<55:48>(v5511)
  t623 = extract<47:40>(v5511)
  t624 = extract<39:32>(v5511)
  t625 = extract<31:24>(v5511)
  t626 = extract<23:16>(v5511)
  t627 = extract<15:8>(v5511)
  t628 = extract<63:56>(v5513)
  t629 = extract<55:48>(v5513)
  t630 = extract<47:40>(v5513)
  t631 = extract<39:32>(v5513)
  t632 = extract<31:24>(v5513)
  t633 = extract<23:16>(v5513)
  t634 = extract<15:8>(v5513)
  t635 = extract<63:56>(v5519)
  t636 = extract<55:48>(v5519)
  t637 = extract<47:40>(v5519)
  t638 = extract<39:32>(v5519)
  t639 = extract<31:24>(v5519)
  t640 = extract<23:16>(v5519)
  t641 = extract<15:8>(v5519)
  t642 = extract<63:56>(v5899)
  t643 = extract<55:48>(v5899)
  t644 = extract<47:40>(v5899)
  t645 = extract<39:32>(v5899)
  t646 = extract<31:24>(v5899)
  t647 = extract<23:16>(v5899)
  t648 = extract<15:8>(v5899)
  t649 = extract<63:56>(v5529)
  t650 = extract<55:48>(v5529)
  t651 = extract<47:40>(v5529)
  t652 = extract<39:32>(v5529)
  t653 = extract<31:24>(v5529)
  t654 = extract<23:16>(v5529)
  t655 = extract<15:8>(v5529)
  t656 = extract<63:56>(v5533)
  t657 = extract<55:48>(v5533)
  t658 = extract<47:40>(v5533)
  t659 = extract<39:32>(v5533)
  t660 = extract<31:24>(v5533)
  t661 = extract<23:16>(v5533)
  t662 = extract<15:8>(v5533)
  t663 = concat(v5590, v5591, v5592, v5593, v5594, v5595, v5596, v5597, v5571, v5572, v5573, v5574, v5575, v5576, v5577, v5578)
  t664 = concat(v5620, v5621, v5622, v5623, v5624, v5625, v5626, v5627, v5601, v5602, v5603, v5604, v5605, v5606, v5607, v5608)
  t665 = concat(v5661, v5662, v5663, v5664, v5665, v5666, v5667, v5668, v5650, v5651, v5652, v5653, v5654, v5655, v5656, v5657)
  t666 = concat(v5767, v5768, v5769, v5770, v5771, v5772, v5773, v5774, v5729, v5730, v5731, v5732, v5733, v5734, v5735, v5736)
  t667 = concat(v5957, v5958, v5959, v5960, v5961, v5962, v5963, v5964, v5946, v5947, v5948, v5949, v5950, v5951, v5952, v5953)
  t668 = concat(v5979, v5980, v5981, v5982, v5983, v5984, v5985, v5986, v5968, v5969, v5970, v5971, v5972, v5973, v5974, v5975)
  t669 = concat(v6020, v6021, v6022, v6023, v6024, v6025, v6026, v6027, v6001, v6002, v6003, v6004, v6005, v6006, v6007, v6008)
  t670 = concat(v6080, v6081, v6082, v6083, v6084, v6085, v6086, v6087, v6061, v6062, v6063, v6064, v6065, v6066, v6067, v6068)
  t671 = concat(v6110, v6111, v6112, v6113, v6114, v6115, v6116, v6117, v6091, v6092, v6093, v6094, v6095, v6096, v6097, v6098)
  t672 = concat(v6121, v6122, v6123, v6124, v6125, v6126, v6127, v6128, v6102, v6103, v6104, v6105, v6106, v6107, v6108, v6109)
  t673 = extract<63:56>(v7412)
  t674 = extract<55:48>(v7412)
  t675 = extract<47:40>(v7412)
  t676 = extract<39:32>(v7412)
  t677 = extract<31:24>(v7412)
  t678 = extract<23:16>(v7412)
  t679 = extract<15:8>(v7412)
  t680 = extract<63:56>(v7479)
  t681 = extract<55:48>(v7479)
  t682 = extract<47:40>(v7479)
  t683 = extract<39:32>(v7479)
  t684 = extract<31:24>(v7479)
  t685 = extract<23:16>(v7479)
  t686 = extract<15:8>(v7479)
  t687 = extract<63:56>(v7592)
  t688 = extract<55:48>(v7592)
  t689 = extract<47:40>(v7592)
  t690 = extract<39:32>(v7592)
  t691 = extract<31:24>(v7592)
  t692 = extract<23:16>(v7592)
  t693 = extract<15:8>(v7592)
  t694 = extract<63:56>(v7659)
  t695 = extract<55:48>(v7659)
  t696 = extract<47:40>(v7659)
  t697 = extract<39:32>(v7659)
  t698 = extract<31:24>(v7659)
  t699 = extract<23:16>(v7659)
  t700 = extract<15:8>(v7659)
  t701 = extract<63:56>(v7772)
  t702 = extract<55:48>(v7772)
  t703 = extract<47:40>(v7772)
  t704 = extract<39:32>(v7772)
  t705 = extract<31:24>(v7772)
  t706 = extract<23:16>(v7772)
  t707 = extract<15:8>(v7772)
  t708 = extract<63:56>(v7839)
  t709 = extract<55:48>(v7839)
  t710 = extract<47:40>(v7839)
  t711 = extract<39:32>(v7839)
  t712 = extract<31:24>(v7839)
  t713 = extract<23:16>(v7839)
  t714 = extract<15:8>(v7839)
  t715 = extract<63:56>(v7952)
  t716 = extract<55:48>(v7952)
  t717 = extract<47:40>(v7952)
  t718 = extract<39:32>(v7952)
  t719 = extract<31:24>(v7952)
  t720 = extract<23:16>(v7952)
  t721 = extract<15:8>(v7952)
  t722 = extract<63:56>(v8019)
  t723 = extract<55:48>(v8019)
  t724 = extract<47:40>(v8019)
  t725 = extract<39:32>(v8019)
  t726 = extract<31:24>(v8019)
  t727 = extract<23:16>(v8019)
  t728 = extract<15:8>(v8019)
  t729 = extract<63:56>(v8132)
  t730 = extract<55:48>(v8132)
  t731 = extract<47:40>(v8132)
  t732 = extract<39:32>(v8132)
  t733 = extract<31:24>(v8132)
  t734 = extract<23:16>(v8132)
  t735 = extract<15:8>(v8132)
  t736 = extract<63:56>(v8199)
  t737 = extract<55:48>(v8199)
  t738 = extract<47:40>(v8199)
  t739 = extract<39:32>(v8199)
  t740 = extract<31:24>(v8199)
  t741 = extract<23:16>(v8199)
  t742 = extract<15:8>(v8199)
  t743 = extract<63:56>(v8312)
  t744 = extract<55:48>(v8312)
  t745 = extract<47:40>(v8312)
  t746 = extract<39:32>(v8312)
  t747 = extract<31:24>(v8312)
  t748 = extract<23:16>(v8312)
  t749 = extract<15:8>(v8312)
  t750 = concat(v8337, v8338, v8339, v8340, v8341, v8342, v8343, v8344, v6805, v6806, v6807, v6808, v6809, v6810, v6811, v6812)
  t751 = concat(v8326, v8327, v8328, v8329, v8330, v8331, v8332, v8333, v6346, v6347, v6348, v6349, v6350, v6351, v6352, v6353)
  t752 = extract<63:56>(v9206)
  t753 = extract<55:48>(v9206)
  t754 = extract<47:40>(v9206)
  t755 = extract<39:32>(v9206)
  t756 = extract<31:24>(v9206)
  t757 = extract<23:16>(v9206)
  t758 = extract<15:8>(v9206)
  t759 = extract<63:56>(v9212)
  t760 = extract<55:48>(v9212)
  t761 = extract<47:40>(v9212)
  t762 = extract<39:32>(v9212)
  t763 = extract<31:24>(v9212)
  t764 = extract<23:16>(v9212)
  t765 = extract<15:8>(v9212)
  t766 = extract<63:56>(v9216)
  t767 = extract<55:48>(v9216)
  t768 = extract<47:40>(v9216)
  t769 = extract<39:32>(v9216)
  t770 = extract<31:24>(v9216)
  t771 = extract<23:16>(v9216)
  t772 = extract<15:8>(v9216)
  t773 = extract<63:56>(v9218)
  t774 = extract<55:48>(v9218)
  t775 = extract<47:40>(v9218)
  t776 = extract<39:32>(v9218)
  t777 = extract<31:24>(v9218)
  t778 = extract<23:16>(v9218)
  t779 = extract<15:8>(v9218)
  t780 = extract<63:56>(v9226)
  t781 = extract<55:48>(v9226)
  t782 = extract<47:40>(v9226)
  t783 = extract<39:32>(v9226)
  t784 = extract<31:24>(v9226)
  t785 = extract<23:16>(v9226)
  t786 = extract<15:8>(v9226)
  t787 = extract<63:56>(v9256)
  t788 = extract<55:48>(v9256)
  t789 = extract<47:40>(v9256)
  t790 = extract<39:32>(v9256)
  t791 = extract<31:24>(v9256)
  t792 = extract<23:16>(v9256)
  t793 = extract<15:8>(v9256)
  t794 = extract<63:56>(v9236)
  t795 = extract<55:48>(v9236)
  t796 = extract<47:40>(v9236)
  t797 = extract<39:32>(v9236)
  t798 = extract<31:24>(v9236)
  t799 = extract<23:16>(v9236)
  t800 = extract<15:8>(v9236)
  t801 = extract<63:56>(v9240)
  t802 = extract<55:48>(v9240)
  t803 = extract<47:40>(v9240)
  t804 = extract<39:32>(v9240)
  t805 = extract<31:24>(v9240)
  t806 = extract<23:16>(v9240)
  t807 = extract<15:8>(v9240)
  t808 = extract<63:56>(v9242)
  t809 = extract<55:48>(v9242)
  t810 = extract<47:40>(v9242)
  t811 = extract<39:32>(v9242)
  t812 = extract<31:24>(v9242)
  t813 = extract<23:16>(v9242)
  t814 = extract<15:8>(v9242)
  t815 = extract<63:56>(v9248)
  t816 = extract<55:48>(v9248)
  t817 = extract<47:40>(v9248)
  t818 = extract<39:32>(v9248)
  t819 = extract<31:24>(v9248)
  t820 = extract<23:16>(v9248)
  t821 = extract<15:8>(v9248)
  t822 = extract<63:56>(v9617)
  t823 = extract<55:48>(v9617)
  t824 = extract<47:40>(v9617)
  t825 = extract<39:32>(v9617)
  t826 = extract<31:24>(v9617)
  t827 = extract<23:16>(v9617)
  t828 = extract<15:8>(v9617)
  t829 = extract<63:56>(v9258)
  t830 = extract<55:48>(v9258)
  t831 = extract<47:40>(v9258)
  t832 = extract<39:32>(v9258)
  t833 = extract<31:24>(v9258)
  t834 = extract<23:16>(v9258)
  t835 = extract<15:8>(v9258)
  t836 = extract<63:56>(v9262)
  t837 = extract<55:48>(v9262)
  t838 = extract<47:40>(v9262)
  t839 = extract<39:32>(v9262)
  t840 = extract<31:24>(v9262)
  t841 = extract<23:16>(v9262)
  t842 = extract<15:8>(v9262)
  t843 = extract<63:56>(v10019)
  t844 = extract<55:48>(v10019)
  t845 = extract<47:40>(v10019)
  t846 = extract<39:32>(v10019)
  t847 = extract<31:24>(v10019)
  t848 = extract<23:16>(v10019)
  t849 = extract<15:8>(v10019)
  t850 = extract<63:56>(v10032)
  t851 = extract<55:48>(v10032)
  t852 = extract<47:40>(v10032)
  t853 = extract<39:32>(v10032)
  t854 = extract<31:24>(v10032)
  t855 = extract<23:16>(v10032)
  t856 = extract<15:8>(v10032)
  t857 = extract<63:56>(v10218)
  t858 = extract<55:48>(v10218)
  t859 = extract<47:40>(v10218)
  t860 = extract<39:32>(v10218)
  t861 = extract<31:24>(v10218)
  t862 = extract<23:16>(v10218)
  t863 = extract<15:8>(v10218)
  t864 = extract<63:56>(v10272)
  t865 = extract<55:48>(v10272)
  t866 = extract<47:40>(v10272)
  t867 = extract<39:32>(v10272)
  t868 = extract<31:24>(v10272)
  t869 = extract<23:16>(v10272)
  t870 = extract<15:8>(v10272)
  t871 = extract<63:56>(v10285)
  t872 = extract<55:48>(v10285)
  t873 = extract<47:40>(v10285)
  t874 = extract<39:32>(v10285)
  t875 = extract<31:24>(v10285)
  t876 = extract<23:16>(v10285)
  t877 = extract<15:8>(v10285)
  t878 = extract<63:56>(v10298)
  t879 = extract<55:48>(v10298)
  t880 = extract<47:40>(v10298)
  t881 = extract<39:32>(v10298)
  t882 = extract<31:24>(v10298)
  t883 = extract<23:16>(v10298)
  t884 = extract<15:8>(v10298)
  t885 = extract<31:0>(v14052)
  t886 = (v14054 & 0x3fffff)
  t887 = extract<31:0>((0x4 + v14052))
  t888 = (v14065 & 0x3fffff)
  t889 = extract<63:56>(v14080)
  t890 = extract<55:48>(v14080)
  t891 = extract<47:40>(v14080)
  t892 = extract<39:32>(v14080)
  t893 = extract<31:24>(v14080)
  t894 = extract<23:16>(v14080)
  t895 = extract<15:8>(v14080)
  t896 = extract<31:0>(v14080)
  t897 = (v14098 & 0x3fffff)
  t898 = (v14070 - v14057)
  t899 = (v14119 + zext<?>(v14113))
  t900 = (v14122 & 0x3fffff)
  t901 = extract<63:56>(v14157)
  t902 = extract<55:48>(v14157)
  t903 = extract<47:40>(v14157)
  t904 = extract<39:32>(v14157)
  t905 = extract<31:24>(v14157)
  t906 = extract<23:16>(v14157)
  t907 = extract<15:8>(v14157)
  t908 = (v14147 - v14101)
  t909 = (extract<31:0>(v14157) + zext<?>(v14177))
  t910 = extract<63:56>(v14226)
  t911 = extract<55:48>(v14226)
  t912 = extract<47:40>(v14226)
  t913 = extract<39:32>(v14226)
  t914 = extract<31:24>(v14226)
  t915 = extract<23:16>(v14226)
  t916 = extract<15:8>(v14226)
  t917 = extract<63:56>(v14291)
  t918 = extract<55:48>(v14291)
  t919 = extract<47:40>(v14291)
  t920 = extract<39:32>(v14291)
  t921 = extract<31:24>(v14291)
  t922 = extract<23:16>(v14291)
  t923 = extract<15:8>(v14291)
  t924 = extract<31:0>(v14312)
  t925 = (v14314 & 0x1fffff)
  t926 = extract<31:24>(v14317)
  t927 = extract<23:16>(v14317)
  t928 = extract<15:8>(v14317)
  t929 = extract<7:0>(v14317)
  t930 = (v14065 & 0x1fffff)
  t931 = extract<31:0>(v14342)
  t932 = (v14349 & 0x1fffff)
  t933 = extract<31:24>(v14352)
  t934 = extract<23:16>(v14352)
  t935 = extract<15:8>(v14352)
  t936 = (v14332 - v14317)
  t937 = (v14375 + zext<?>(v14369))
  t938 = (v14378 & 0x1fffff)
  t939 = extract<31:0>(v14415)
  t940 = (v14422 & 0x1fffff)
  t941 = extract<31:24>(v14425)
  t942 = extract<23:16>(v14425)
  t943 = extract<15:8>(v14425)
  t944 = extract<7:0>(v14425)
  t945 = (v14405 - v14352)
  t946 = (v14452 + zext<?>(v14446))
  t947 = (v14455 & 0x1fffff)
  t948 = extract<63:56>(v14501)
  t949 = extract<55:48>(v14501)
  t950 = extract<47:40>(v14501)
  t951 = extract<39:32>(v14501)
  t952 = extract<31:24>(v14501)
  t953 = extract<23:16>(v14501)
  t954 = extract<15:8>(v14501)
  t955 = (v14425 - v14489)
  t956 = ((((~(v14521) & ~(v14525)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v14501))
  t957 = zext<?>(v14536)
  t958 = extract<63:56>(v14734)
  t959 = extract<55:48>(v14734)
  t960 = extract<47:40>(v14734)
  t961 = extract<39:32>(v14734)
  t962 = extract<31:24>(v14734)
  t963 = extract<23:16>(v14734)
  t964 = extract<15:8>(v14734)
  t965 = extract<31:0>((0x6 + v14991))
  t966 = (v14993 & 0x3fffff)
  t967 = (v15000 - 0x6)
  t968 = (extract<31:0>(v15025) + extract<31:0>(v15023))
  t969 = (v15027 & 0x3fffff)
  t970 = (extract<31:0>(v15066) & extract<31:0>(v15023))
  t971 = (v15068 + extract<31:0>(v14157))
  t972 = extract<63:56>(v15168)
  t973 = extract<55:48>(v15168)
  t974 = extract<47:40>(v15168)
  t975 = extract<39:32>(v15168)
  t976 = extract<31:24>(v15168)
  t977 = extract<23:16>(v15168)
  t978 = extract<15:8>(v15168)
  t979 = (v14993 & 0x1fffff)
  t980 = (v15191 - v14317)
  t981 = (extract<31:0>(v14342) + zext<?>(v15201))
  t982 = (v15207 & 0x1fffff)
  t983 = (v15232 - v14352)
  t984 = (extract<31:0>(v14415) + zext<?>(v15242))
  t985 = (v15248 & 0x1fffff)
  t986 = (v14425 - v15282)
  t987 = ((((~(v15292) & ~(v15296)) == 1) ? 0x1 : 0x0) ^ v14516)
  t988 = zext<?>(v15318)
  t989 = extract<63:56>(v17147)
  t990 = extract<55:48>(v17147)
  t991 = extract<47:40>(v17147)
  t992 = extract<39:32>(v17147)
  t993 = extract<31:24>(v17147)
  t994 = extract<23:16>(v17147)
  t995 = extract<15:8>(v17147)
  t996 = extract<63:56>(v18396)
  t997 = extract<55:48>(v18396)
  t998 = extract<47:40>(v18396)
  t999 = extract<39:32>(v18396)
  t1000 = extract<31:24>(v18396)
  t1001 = extract<23:16>(v18396)
  t1002 = extract<15:8>(v18396)
  t1003 = extract<63:56>(v17294)
  t1004 = extract<55:48>(v17294)
  t1005 = extract<47:40>(v17294)
  t1006 = extract<39:32>(v17294)
  t1007 = extract<31:24>(v17294)
  t1008 = extract<23:16>(v17294)
  t1009 = extract<15:8>(v17294)
  t1010 = extract<63:56>(v18775)
  t1011 = extract<55:48>(v18775)
  t1012 = extract<47:40>(v18775)
  t1013 = extract<39:32>(v18775)
  t1014 = extract<31:24>(v18775)
  t1015 = extract<23:16>(v18775)
  t1016 = extract<15:8>(v18775)
  t1017 = extract<63:56>(v18922)
  t1018 = extract<55:48>(v18922)
  t1019 = extract<47:40>(v18922)
  t1020 = extract<39:32>(v18922)
  t1021 = extract<31:24>(v18922)
  t1022 = extract<23:16>(v18922)
  t1023 = extract<15:8>(v18922)
  t1024 = extract<63:56>(v19199)
  t1025 = extract<55:48>(v19199)
  t1026 = extract<47:40>(v19199)
  t1027 = extract<39:32>(v19199)
  t1028 = extract<31:24>(v19199)
  t1029 = extract<23:16>(v19199)
  t1030 = extract<15:8>(v19199)
  t1031 = extract<63:56>(v19291)
  t1032 = extract<55:48>(v19291)
  t1033 = extract<47:40>(v19291)
  t1034 = extract<39:32>(v19291)
  t1035 = extract<31:24>(v19291)
  t1036 = extract<23:16>(v19291)
  t1037 = extract<15:8>(v19291)
  t1038 = extract<63:56>(v19226)
  t1039 = extract<55:48>(v19226)
  t1040 = extract<47:40>(v19226)
  t1041 = extract<39:32>(v19226)
  t1042 = extract<31:24>(v19226)
  t1043 = extract<23:16>(v19226)
  t1044 = extract<15:8>(v19226)
  t1045 = extract<63:56>(v19342)
  t1046 = extract<55:48>(v19342)
  t1047 = extract<47:40>(v19342)
  t1048 = extract<39:32>(v19342)
  t1049 = extract<31:24>(v19342)
  t1050 = extract<23:16>(v19342)
  t1051 = extract<15:8>(v19342)
  t1052 = extract<63:56>(v19386)
  t1053 = extract<55:48>(v19386)
  t1054 = extract<47:40>(v19386)
  t1055 = extract<39:32>(v19386)
  t1056 = extract<31:24>(v19386)
  t1057 = extract<23:16>(v19386)
  t1058 = extract<15:8>(v19386)
  t1059 = extract<63:56>(v19244)
  t1060 = extract<55:48>(v19244)
  t1061 = extract<47:40>(v19244)
  t1062 = extract<39:32>(v19244)
  t1063 = extract<31:24>(v19244)
  t1064 = extract<23:16>(v19244)
  t1065 = extract<15:8>(v19244)
  t1066 = extract<63:56>(v19649)
  t1067 = extract<55:48>(v19649)
  t1068 = extract<47:40>(v19649)
  t1069 = extract<39:32>(v19649)
  t1070 = extract<31:24>(v19649)
  t1071 = extract<23:16>(v19649)
  t1072 = extract<15:8>(v19649)
  t1073 = extract<63:56>(v19719)
  t1074 = extract<55:48>(v19719)
  t1075 = extract<47:40>(v19719)
  t1076 = extract<39:32>(v19719)
  t1077 = extract<31:24>(v19719)
  t1078 = extract<23:16>(v19719)
  t1079 = extract<15:8>(v19719)
  t1080 = extract<31:0>(v19746)
  t1081 = (v19748 & 0xffffff)
  t1082 = extract<31:0>((0x4 + v19746))
  t1083 = (v19759 & 0xffffff)
  t1084 = extract<63:56>(v19772)
  t1085 = extract<55:48>(v19772)
  t1086 = extract<47:40>(v19772)
  t1087 = extract<39:32>(v19772)
  t1088 = extract<31:24>(v19772)
  t1089 = extract<23:16>(v19772)
  t1090 = extract<15:8>(v19772)
  t1091 = extract<31:0>(v19772)
  t1092 = (v19790 & 0xffffff)
  t1093 = (v19762 - v19751)
  t1094 = (v19811 + zext<?>(v19805))
  t1095 = (v19814 & 0xffffff)
  t1096 = extract<63:56>(v19847)
  t1097 = extract<55:48>(v19847)
  t1098 = extract<47:40>(v19847)
  t1099 = extract<39:32>(v19847)
  t1100 = extract<31:24>(v19847)
  t1101 = extract<23:16>(v19847)
  t1102 = extract<15:8>(v19847)
  t1103 = (v19839 - v19793)
  t1104 = extract<63:56>(v19886)
  t1105 = extract<55:48>(v19886)
  t1106 = extract<47:40>(v19886)
  t1107 = extract<39:32>(v19886)
  t1108 = extract<31:24>(v19886)
  t1109 = extract<23:16>(v19886)
  t1110 = extract<15:8>(v19886)
  t1111 = extract<63:56>(v19899)
  t1112 = extract<55:48>(v19899)
  t1113 = extract<47:40>(v19899)
  t1114 = extract<39:32>(v19899)
  t1115 = extract<31:24>(v19899)
  t1116 = extract<23:16>(v19899)
  t1117 = extract<15:8>(v19899)
  t1118 = extract<63:56>(v19912)
  t1119 = extract<55:48>(v19912)
  t1120 = extract<47:40>(v19912)
  t1121 = extract<39:32>(v19912)
  t1122 = extract<31:24>(v19912)
  t1123 = extract<23:16>(v19912)
  t1124 = extract<15:8>(v19912)
  t1125 = extract<63:56>(v19951)
  t1126 = extract<55:48>(v19951)
  t1127 = extract<47:40>(v19951)
  t1128 = extract<39:32>(v19951)
  t1129 = extract<31:24>(v19951)
  t1130 = extract<23:16>(v19951)
  t1131 = extract<15:8>(v19951)
  t1132 = extract<63:56>(v19964)
  t1133 = extract<55:48>(v19964)
  t1134 = extract<47:40>(v19964)
  t1135 = extract<39:32>(v19964)
  t1136 = extract<31:24>(v19964)
  t1137 = extract<23:16>(v19964)
  t1138 = extract<15:8>(v19964)
  t1139 = extract<63:56>(v19977)
  t1140 = extract<55:48>(v19977)
  t1141 = extract<47:40>(v19977)
  t1142 = extract<39:32>(v19977)
  t1143 = extract<31:24>(v19977)
  t1144 = extract<23:16>(v19977)
  t1145 = extract<15:8>(v19977)
  t1146 = extract<63:56>(v19990)
  t1147 = extract<55:48>(v19990)
  t1148 = extract<47:40>(v19990)
  t1149 = extract<39:32>(v19990)
  t1150 = extract<31:24>(v19990)
  t1151 = extract<23:16>(v19990)
  t1152 = extract<15:8>(v19990)
  t1153 = extract<31:0>(v19847)
  t1154 = (extract<15:0>(v19847) + zext<?>(v19867))
  t1155 = zext<?>(v20022)
  t1156 = extract<63:56>(v20042)
  t1157 = extract<55:48>(v20042)
  t1158 = extract<47:40>(v20042)
  t1159 = extract<39:32>(v20042)
  t1160 = extract<31:24>(v20042)
  t1161 = extract<23:16>(v20042)
  t1162 = extract<15:8>(v20042)
  t1163 = extract<63:56>(v20074)
  t1164 = extract<55:48>(v20074)
  t1165 = extract<47:40>(v20074)
  t1166 = extract<39:32>(v20074)
  t1167 = extract<31:24>(v20074)
  t1168 = extract<23:16>(v20074)
  t1169 = extract<15:8>(v20074)
  t1170 = extract<63:56>(v20095)
  t1171 = extract<55:48>(v20095)
  t1172 = extract<47:40>(v20095)
  t1173 = extract<39:32>(v20095)
  t1174 = extract<31:24>(v20095)
  t1175 = extract<23:16>(v20095)
  t1176 = extract<15:8>(v20095)
  t1177 = extract<63:56>(v20158)
  t1178 = extract<55:48>(v20158)
  t1179 = extract<47:40>(v20158)
  t1180 = extract<39:32>(v20158)
  t1181 = extract<31:24>(v20158)
  t1182 = extract<23:16>(v20158)
  t1183 = extract<15:8>(v20158)
  t1184 = extract<63:56>(v20380)
  t1185 = extract<55:48>(v20380)
  t1186 = extract<47:40>(v20380)
  t1187 = extract<39:32>(v20380)
  t1188 = extract<31:24>(v20380)
  t1189 = extract<23:16>(v20380)
  t1190 = extract<15:8>(v20380)
  t1191 = extract<63:56>(v21437)
  t1192 = extract<55:48>(v21437)
  t1193 = extract<47:40>(v21437)
  t1194 = extract<39:32>(v21437)
  t1195 = extract<31:24>(v21437)
  t1196 = extract<23:16>(v21437)
  t1197 = extract<15:8>(v21437)
  t1198 = extract<63:56>(v21476)
  t1199 = extract<55:48>(v21476)
  t1200 = extract<47:40>(v21476)
  t1201 = extract<39:32>(v21476)
  t1202 = extract<31:24>(v21476)
  t1203 = extract<23:16>(v21476)
  t1204 = extract<15:8>(v21476)
  t1205 = extract<63:56>(v21491)
  t1206 = extract<55:48>(v21491)
  t1207 = extract<47:40>(v21491)
  t1208 = extract<39:32>(v21491)
  t1209 = extract<31:24>(v21491)
  t1210 = extract<23:16>(v21491)
  t1211 = extract<15:8>(v21491)
  t1212 = extract<63:56>(v21510)
  t1213 = extract<55:48>(v21510)
  t1214 = extract<47:40>(v21510)
  t1215 = extract<39:32>(v21510)
  t1216 = extract<31:24>(v21510)
  t1217 = extract<23:16>(v21510)
  t1218 = extract<15:8>(v21510)
  t1219 = extract<63:56>(v21531)
  t1220 = extract<55:48>(v21531)
  t1221 = extract<47:40>(v21531)
  t1222 = extract<39:32>(v21531)
  t1223 = extract<31:24>(v21531)
  t1224 = extract<23:16>(v21531)
  t1225 = extract<15:8>(v21531)
  t1226 = extract<63:56>(v23332)
  t1227 = extract<55:48>(v23332)
  t1228 = extract<47:40>(v23332)
  t1229 = extract<39:32>(v23332)
  t1230 = extract<31:24>(v23332)
  t1231 = extract<23:16>(v23332)
  t1232 = extract<15:8>(v23332)
  t1233 = extract<63:56>(v23662)
  t1234 = extract<55:48>(v23662)
  t1235 = extract<47:40>(v23662)
  t1236 = extract<39:32>(v23662)
  t1237 = extract<31:24>(v23662)
  t1238 = extract<23:16>(v23662)
  t1239 = extract<15:8>(v23662)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140088934: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14143c4f9: mov rbp, rsp
    rbp = v2770;

    // 0x14143c503: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14143c50b: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14143c513: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x14143c56e: mov r9, r8
    r9 = v2875;

    // 0x14143c57e: mov r8, rdx
    r8 = v2796;

    // 0x14143c584: sub rax, rcx
    rax = v2890;

    // 0x14143c598: mov r11, r9
    r11 = v2877;

    // 0x14143c5a2: mov r14, rdi
    r14 = v2792;

    // 0x14143c5a9: add rbx, rcx
    rbx = v2933;

    // 0x14143c5ac: add rbx, rdx
    rbx = v2954;

    // 0x14143c5bc: mov r15, r8
    r15 = v2888;

    // 0x14143c5de: mov rax, rsi
    rax = v3001;

    // 0x14143c5e4: mov rdi, rax
    rdi = v3012;

    // 0x14143c5fb: mov rax, rcx
    rax = v2994;

    // 0x14143c601: add rax, rdi
    rax = v3017;

    // 0x14143c611: lea rcx, [rax + rsi]
    rcx = v3048;

    // 0x14143c615: mov r8, rax
    r8 = v3040;

    // 0x14143c61b: add r8, r8
    r8 = v3062;

    // 0x14143c61e: mov rdi, rcx
    rdi = v3058;

    // 0x14143c621: sub rcx, r8
    rcx = v3058;

    // 0x14143c624: mov r8, rax
    r8 = v3040;

    // 0x14143c65a: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x14143c662: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14143c688: mov rcx, rdx
    rcx = v3218;

    // 0x14143c6a8: mov r13, rcx
    r13 = v3266;

    // 0x14143c6b5: mov r9, rdi
    r9 = v3172;

    // 0x14143c6b8: mov r8, rdi
    r8 = v3172;

    // 0x14143c6bb: xor r8, rsi
    r8 = t1;

    // 0x14143c6be: imul r8, rsi
    r8 = t2;

    // 0x14143c6c2: mov rcx, r8
    rcx = v3289;

    // 0x14143c6c5: shr rcx, 0x3c
    rcx = t3;

    // 0x14143c6c9: mov rdi, r8
    rdi = v3289;

    // 0x14143c6cc: shr rdi, 0x20
    rdi = t4;

    // 0x14143c6d0: shr rdi, cl
    rdi = t5;

    // 0x14143c6d7: add r13, rax
    r13 = v3274;

    // 0x14143c6de: xor rdi, r8
    rdi = t6;

    // 0x14143c6e1: imul rdi, rsi
    rdi = t7;

    // 0x14143c6ef: mov r8, r9
    r8 = v3278;

    // 0x14143c6f2: mov r13, r9
    r13 = v3278;

    // 0x14143c6f5: xor r8, rsi
    r8 = t8;

    // 0x14143c6f8: imul r8, rsi
    r8 = t9;

    // 0x14143c6fc: mov rcx, r8
    rcx = v3365;

    // 0x14143c6ff: shr rcx, 0x3c
    rcx = t10;

    // 0x14143c703: mov rax, r8
    rax = v3365;

    // 0x14143c706: shr rax, 0x20
    rax = t11;

    // 0x14143c70a: shr rax, cl
    rax = t12;

    // 0x14143c70d: xor rax, r8
    rax = t13;

    // 0x14143c710: imul rax, rsi
    rax = t14;

    // 0x14143c714: xor rdi, rax
    rdi = t15;

    // 0x14143c721: mov r11, r13
    r11 = v3356;

    // 0x14143c724: xor r11, r9
    r11 = t16;

    // 0x14143c727: imul r11, r9
    r11 = t17;

    // 0x14143c72b: mov rcx, r11
    rcx = v3423;

    // 0x14143c72e: shr rcx, 0x3c
    rcx = t18;

    // 0x14143c732: mov r8, r11
    r8 = v3423;

    // 0x14143c735: shr r8, 0x20
    r8 = t19;

    // 0x14143c739: shr r8, cl
    r8 = t20;

    // 0x14143c746: add rsi, rdi
    rsi = t21;

    // 0x14143c749: xor r8, r11
    r8 = t22;

    // 0x14143c74c: imul r8, r9
    r8 = t23;

    // 0x14143c750: xor r8, rax
    r8 = t24;

    // 0x14143c75d: mov r9, r13
    r9 = v3356;

    // 0x14143c767: xor r9, rdi
    r9 = t25;

    // 0x14143c76a: imul r9, rdi
    r9 = t26;

    // 0x14143c76e: mov rcx, r9
    rcx = v3502;

    // 0x14143c771: shr rcx, 0x3c
    rcx = t27;

    // 0x14143c775: mov r11, r9
    r11 = v3502;

    // 0x14143c778: shr r11, 0x20
    r11 = t28;

    // 0x14143c77c: shr r11, cl
    r11 = t29;

    // 0x14143c789: xor rcx, r8
    rcx = t30;

    // 0x14143c78c: xor r11, r9
    r11 = t31;

    // 0x14143c78f: imul r11, rdi
    r11 = t32;

    // 0x14143c793: xor r11, rax
    r11 = t33;

    // 0x14143c7a0: xor r8, r11
    r8 = t34;

    // 0x14143c7b7: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x14143c7bc: add rdi, r9
    rdi = t35;

    // 0x14143c7d7: or r8, rcx
    r8 = t36;

    // 0x14143c7da: sete dil
    rdi = t37;

    // 0x14143c7e8: mov r9, r13
    r9 = v3356;

    // 0x14143c7eb: xor r9, r8
    r9 = t38;

    // 0x14143c7ee: imul r9, r8
    r9 = t39;

    // 0x14143c7f2: mov rcx, r9
    rcx = v3657;

    // 0x14143c7f5: shr rcx, 0x3c
    rcx = t40;

    // 0x14143c7f9: mov r11, r9
    r11 = v3657;

    // 0x14143c7fc: shr r11, 0x20
    r11 = t41;

    // 0x14143c800: shr r11, cl
    r11 = t42;

    // 0x14143c803: xor r11, r9
    r11 = t43;

    // 0x14143c806: imul r11, r8
    r11 = t44;

    // 0x14143c80a: xor r11, rax
    r11 = t45;

    // 0x14143c81c: sete cl
    rcx = t46;

    // 0x14143c81f: mov r14, rcx
    r14 = v3721;

    // 0x14143c822: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14143c834: mov r9, rax
    r9 = v3725;

    // 0x14143c837: mov r11, rax
    r11 = v3725;

    // 0x14143c83a: xor r9, r8
    r9 = t47;

    // 0x14143c83d: imul r9, r8
    r9 = t48;

    // 0x14143c841: mov rcx, r9
    rcx = v3740;

    // 0x14143c844: shr rcx, 0x3c
    rcx = t49;

    // 0x14143c848: mov rax, r9
    rax = v3740;

    // 0x14143c84b: shr rax, 0x20
    rax = t50;

    // 0x14143c84f: shr rax, cl
    rax = t51;

    // 0x14143c852: and r14d, edi
    r14 = t52;

    // 0x14143c855: mov r13, r14
    r13 = v3770;

    // 0x14143c85c: xor rax, r9
    rax = t53;

    // 0x14143c85f: imul rax, r8
    rax = t54;

    // 0x14143c86d: mov r9, r11
    r9 = v3731;

    // 0x14143c870: xor r9, r8
    r9 = t55;

    // 0x14143c873: imul r9, r8
    r9 = t56;

    // 0x14143c877: mov rcx, r9
    rcx = v3812;

    // 0x14143c87a: shr rcx, 0x3c
    rcx = t57;

    // 0x14143c87e: mov rdi, r9
    rdi = v3812;

    // 0x14143c881: shr rdi, 0x20
    rdi = t58;

    // 0x14143c885: shr rdi, cl
    rdi = t59;

    // 0x14143c888: xor rdi, r9
    rdi = t60;

    // 0x14143c88b: imul rdi, r8
    rdi = t61;

    // 0x14143c88f: xor rax, rdi
    rax = t62;

    // 0x14143c89c: mov r9, r11
    r9 = v3731;

    // 0x14143c89f: mov r14, r11
    r14 = v3731;

    // 0x14143c8a2: xor r9, r8
    r9 = t63;

    // 0x14143c8a5: imul r9, r8
    r9 = t64;

    // 0x14143c8a9: mov rcx, r9
    rcx = v3872;

    // 0x14143c8ac: shr rcx, 0x3c
    rcx = t65;

    // 0x14143c8b0: mov r11, r9
    r11 = v3872;

    // 0x14143c8b3: shr r11, 0x20
    r11 = t66;

    // 0x14143c8b7: shr r11, cl
    r11 = t67;

    // 0x14143c8c4: xor rcx, rax
    rcx = t68;

    // 0x14143c8c7: xor r11, r9
    r11 = t69;

    // 0x14143c8ca: imul r11, r8
    r11 = t70;

    // 0x14143c8ce: xor r11, rdi
    r11 = t71;

    // 0x14143c8db: xor r8, r11
    r8 = t72;

    // 0x14143c8de: imul rsi, r13
    rsi = t73;

    // 0x14143c8f2: sub rdx, rsi
    rdx = t74;

    // 0x14143c901: or r8, rcx
    r8 = t75;

    // 0x14143c904: sete r9b
    r9 = t76;

    // 0x14143c915: mov r10, r14
    r10 = v3863;

    // 0x14143c91c: xor r10, r8
    r10 = t77;

    // 0x14143c91f: imul r10, r8
    r10 = t78;

    // 0x14143c923: mov rcx, r10
    rcx = v4015;

    // 0x14143c926: shr rcx, 0x3c
    rcx = t79;

    // 0x14143c92a: mov r11, r10
    r11 = v4015;

    // 0x14143c92d: shr r11, 0x20
    r11 = t80;

    // 0x14143c931: shr r11, cl
    r11 = t81;

    // 0x14143c934: xor r11, r10
    r11 = t82;

    // 0x14143c937: imul r11, r8
    r11 = t83;

    // 0x14143c93b: xor r11, rdi
    r11 = t84;

    // 0x14143c94e: sete r8b
    r8 = t85;

    // 0x14143c952: mov r11, r8
    r11 = v4079;

    // 0x14143c95f: mov r10, r14
    r10 = v3863;

    // 0x14143c962: xor r10, r8
    r10 = t86;

    // 0x14143c965: imul r10, r8
    r10 = t87;

    // 0x14143c969: mov rcx, r10
    rcx = v4094;

    // 0x14143c96c: shr rcx, 0x3c
    rcx = t88;

    // 0x14143c970: mov r14, r10
    r14 = v4094;

    // 0x14143c973: shr r14, 0x20
    r14 = t89;

    // 0x14143c977: shr r14, cl
    r14 = t90;

    // 0x14143c985: xor r14, r10
    r14 = t91;

    // 0x14143c988: imul r14, r8
    r14 = t92;

    // 0x14143c98c: xor r14, rdi
    r14 = t93;

    // 0x14143c996: add rdx, rsi
    rdx = v3937;

    // 0x14143c999: mov rcx, r14
    rcx = v4154;

    // 0x14143c99c: sub rcx, rdx
    rcx = t94;

    // 0x14143c9a9: add rsi, rcx
    rsi = t95;

    // 0x14143c9b0: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14143c9c2: mov r10, rcx
    r10 = v4204;

    // 0x14143c9c5: mov r11, rcx
    r11 = v4204;

    // 0x14143c9c8: xor r10, r8
    r10 = t96;

    // 0x14143c9cb: imul r10, r8
    r10 = t97;

    // 0x14143c9cf: mov rcx, r10
    rcx = v4219;

    // 0x14143c9d2: shr rcx, 0x3c
    rcx = t98;

    // 0x14143c9d6: mov r9, r10
    r9 = v4219;

    // 0x14143c9d9: shr r9, 0x20
    r9 = t99;

    // 0x14143c9dd: shr r9, cl
    r9 = t100;

    // 0x14143c9ea: sub rdi, rdx
    rdi = t101;

    // 0x14143c9ed: sub rdi, rsi
    rdi = v4250;

    // 0x14143c9f0: xor r9, r10
    r9 = t102;

    // 0x14143c9f3: imul r9, r8
    r9 = t103;

    // 0x14143ca01: mov r10, r11
    r10 = v4210;

    // 0x14143ca04: xor r10, r8
    r10 = t104;

    // 0x14143ca07: imul r10, r8
    r10 = t105;

    // 0x14143ca0b: mov rcx, r10
    rcx = v4288;

    // 0x14143ca0e: shr rcx, 0x3c
    rcx = t106;

    // 0x14143ca12: mov r14, r10
    r14 = v4288;

    // 0x14143ca15: shr r14, 0x20
    r14 = t107;

    // 0x14143ca19: shr r14, cl
    r14 = t108;

    // 0x14143ca1c: xor r14, r10
    r14 = t109;

    // 0x14143ca1f: imul r14, r8
    r14 = t110;

    // 0x14143ca23: xor r9, r14
    r9 = t111;

    // 0x14143ca30: mov r10, r11
    r10 = v4210;

    // 0x14143ca33: mov r13, r11
    r13 = v4210;

    // 0x14143ca36: xor r10, r8
    r10 = t112;

    // 0x14143ca39: imul r10, r8
    r10 = t113;

    // 0x14143ca3d: mov rcx, r10
    rcx = v4348;

    // 0x14143ca40: shr rcx, 0x3c
    rcx = t114;

    // 0x14143ca44: mov r11, r10
    r11 = v4348;

    // 0x14143ca47: shr r11, 0x20
    r11 = t115;

    // 0x14143ca4b: shr r11, cl
    r11 = t116;

    // 0x14143ca58: xor rcx, r9
    rcx = t117;

    // 0x14143ca5b: xor r11, r10
    r11 = t118;

    // 0x14143ca5e: imul r11, r8
    r11 = t119;

    // 0x14143ca62: xor r11, r14
    r11 = t120;

    // 0x14143ca6f: xor r8, r11
    r8 = t121;

    // 0x14143ca72: mov r10, r15
    r10 = v2979;

    // 0x14143ca78: mov r11, qword ptr [rbp - 0x20]
    r11 = v2877;

    // 0x14143ca8b: or r8, rcx
    r8 = t122;

    // 0x14143ca8e: sete r8b
    r8 = t123;

    // 0x14143ca9c: mov r15, r13
    r15 = v4339;

    // 0x14143ca9f: mov rax, r13
    rax = v4339;

    // 0x14143caa6: xor r15, r9
    r15 = t124;

    // 0x14143caa9: imul r15, r9
    r15 = t125;

    // 0x14143caad: mov rcx, r15
    rcx = v4476;

    // 0x14143cab0: shr rcx, 0x3c
    rcx = t126;

    // 0x14143cab4: mov r13, r15
    r13 = v4476;

    // 0x14143cab7: shr r13, 0x20
    r13 = t127;

    // 0x14143cabb: shr r13, cl
    r13 = t128;

    // 0x14143cabe: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14143cac6: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14143cad3: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14143cae9: mov r12, qword ptr [rbp - 8]
    r12 = v3322;

    // 0x14143caf1: and r8b, r11b
    r8 = t129;

    // 0x14143caf4: xor r13, r15
    r13 = t130;

    // 0x14143caf7: imul r13, r9
    r13 = t131;

    // 0x14143cafb: xor r13, r14
    r13 = t132;

    // 0x14143cb0d: sete bl
    rbx = t133;

    // 0x14143cb20: xor rax, r8
    rax = t134;

    // 0x14143cb23: imul rax, r8
    rax = t135;

    // 0x14143cb27: mov rcx, rax
    rcx = v4632;

    // 0x14143cb2a: shr rcx, 0x3c
    rcx = t136;

    // 0x14143cb2e: mov r9, rax
    r9 = v4632;

    // 0x14143cb31: shr r9, 0x20
    r9 = t137;

    // 0x14143cb35: shr r9, cl
    r9 = t138;

    // 0x14143cb38: xor r9, rax
    r9 = t139;

    // 0x14143cb3b: imul r9, r8
    r9 = t140;

    // 0x14143cb3f: xor r9, r14
    r9 = t141;

    // 0x14143cb53: mov r11, qword ptr [rbp - 0x28]
    r11 = v4505;

    // 0x14143cb57: mov rcx, r11
    rcx = v4699;

    // 0x14143cb6a: add r12, r9
    r12 = t142;

    // 0x14143cb6d: sub r9, rdx
    r9 = t143;

    // 0x14143cb70: sub r9, rsi
    r9 = v4729;

    // 0x14143cb73: sub r9, rdi
    r9 = v4737;

    // 0x14143cb80: add r8, r9
    r8 = t144;

    // 0x14143cb83: add rdx, r11
    rdx = t145;

    // 0x14143cb86: add rdx, rsi
    rdx = v4763;

    // 0x14143cb89: add rdx, rdi
    rdx = v4771;

    // 0x14143cb96: add rax, rdx
    rax = t146;

    // 0x14143cb9d: add rax, r8
    rax = v4789;

    // 0x14143cbb1: mov r9, qword ptr [rbp - 0x18]
    r9 = v3960;

    // 0x14143cbb5: or r9, qword ptr [rbp - 0x38]
    r9 = v4125;

    // 0x14143cbc3: mov r10, qword ptr [rbp - 0x30]
    r10 = v3770;

    // 0x14143cbc7: imul r8, r10
    r8 = t147;

    // 0x14143cbd5: add rax, r8
    rax = t148;

    // 0x14143cbe0: sub r8, rax
    r8 = v4842;

    // 0x14143cbed: add r14, r8
    r14 = t149;

    // 0x14143cbf0: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4426;

    // 0x14143cbf8: sub r8, r14
    r8 = v4871;

    // 0x14143cc05: add rax, r8
    rax = t150;

    // 0x14143cc08: mov rdx, rax
    rdx = v4905;

    // 0x14143cc15: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2792;

    // 0x14143cc2b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3218;

    // 0x14143cc33: mov rax, qword ptr [rbp - 0x48]
    rax = v2794;

    // 0x14143cc37: sub rdi, rax
    rdi = v4929;

    // 0x14143cc3e: sub r8, rax
    r8 = v4931;

    // 0x14143cc41: sub r8, rdi
    r8 = v4949;

    // 0x14143cc58: or rbx, rcx
    rbx = v4889;

    // 0x14143cc5b: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3569;

    // 0x14143cc62: mov r12, qword ptr [rbp - 0x58]
    r12 = v4339;

    // 0x14143cc66: add rcx, r12
    rcx = t151;

    // 0x14143cc69: mov rax, qword ptr [rbp - 0x98]
    rax = v3590;

    // 0x14143cc70: sub rax, r13
    rax = t152;

    // 0x14143cc73: mov rdx, r9
    rdx = v4831;

    // 0x14143cc76: or rdx, r10
    rdx = v4840;

    // 0x14143cc79: imul rax, rdx
    rax = t153;

    // 0x14143cc7d: sub rcx, r13
    rcx = t154;

    // 0x14143cc80: sub rcx, rax
    rcx = t155;

    // 0x14143cc87: mov r9, rcx
    r9 = v5057;

    // 0x14143cc9a: add rax, rcx
    rax = t156;

    // 0x14143cc9d: add rax, r9
    rax = v5081;

    // 0x14143cca0: mov r11, qword ptr [rbp - 0x68]
    r11 = v2673;

    // 0x14143cca4: mov rsi, qword ptr [rbp - 8]
    rsi = v4801;

    // 0x14143ccaf: mov r10, qword ptr [rbp - 0x80]
    r10 = v3863;

    // 0x14143ccb3: sub r10, r12
    r10 = t157;

    // 0x14143ccb6: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3356;

    // 0x14143ccbd: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4518;

    // 0x14143ccc1: sub rsi, r9
    rsi = t158;

    // 0x14143ccc4: imul r10, rdx
    r10 = t159;

    // 0x14143ccc8: or rdx, rbx
    rdx = v5030;

    // 0x14143cccb: imul rsi, rdx
    rsi = t160;

    // 0x14143cccf: add rsi, r9
    rsi = t161;

    // 0x14143ccd6: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3611;

    // 0x14143cce0: imul rsi, rdx
    rsi = t162;

    // 0x14143cce4: add rsi, rcx
    rsi = t163;

    // 0x14143cceb: add r15, qword ptr [rbp - 0x40]
    r15 = v2792;

    // 0x14143ccf6: mov rax, qword ptr [rbp - 0x48]
    rax = v2794;

    // 0x14143ccfa: add rax, rdi
    rax = v4945;

    // 0x14143ccfd: add r8, rax
    r8 = v5233;

    // 0x14143cd07: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4542;

    // 0x14143cd0b: sub rdx, r12
    rdx = t164;

    // 0x14143cd0e: sub rdx, r10
    rdx = t165;

    // 0x14143cd15: add rdx, r10
    rdx = v5145;

    // 0x14143cd18: add rdx, r12
    rdx = t166;

    // 0x14143cd30: add rax, qword ptr [rbp - 0x50]
    rax = v5311;

    // 0x14143cd3b: mov r12, r11
    r12 = v5097;

    // 0x14143cd48: add rax, qword ptr [rbp - 0x88]
    rax = t167;

    // 0x14143cd54: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3182;

    // 0x14143cd5b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4505;

    // 0x14143cd6f: add rcx, rax
    rcx = v5368;

    // 0x14143cd83: imul rax, qword ptr [rbp - 0x30]
    rax = t168;

    // 0x14143cd88: add rax, rdx
    rax = t169;

    // 0x14143cd8b: add rax, qword ptr [rbp - 0x18]
    rax = v5401;

    // 0x14143cd8f: add rax, r14
    rax = v5409;

    // 0x14143cd92: add rax, qword ptr [rbp - 0x10]
    rax = v5417;

    // 0x14143cda0: add rcx, rax
    rcx = t170;

    // 0x14143cda3: add rcx, qword ptr [rbp - 8]
    rcx = t171;

    // 0x14143cdae: pop rbp
    rbp = v2057;

    // 0x1403b7dc8: mov rsp, r12
    rsp = v5338;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5089;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5160;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5193;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5241;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5290;

    // 0x14038d2f8: pop rax
    rax = v5509;

    // 0x14038d313: pop rax
    rax = v5777;

    // 0x14038d3d5: pop rbx
    rbx = v5527;

    // 0x14038d3d6: pop rax
    rax = v5824;

    // 0x14188b1d6: mov rax, qword ptr [r12 + 0xb8]
    rax = v5886;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v6202;

    // 0x14038efcd: mov rsp, r12
    rsp = v6169;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t172;
    zmm0 = t173;
    zmm0 = t174;
    zmm0 = t175;
    zmm0 = t176;
    zmm0 = t177;
    zmm0 = t178;
    zmm0 = t179;
    zmm0 = t180;
    zmm0 = t181;

    // 0x14038f004: mov r12, rsp
    r12 = v6242;

    // 0x1401ade1b: mov rbp, rsp
    rbp = v7304;

    // 0x1401ade1f: mov rsi, qword ptr [r12]
    rsi = v5477;

    // 0x1401ade23: mov rcx, qword ptr [r12 + 0x28]
    rcx = v5483;

    // 0x1401ade28: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v7264;

    // 0x1401ade40: mov r8, qword ptr [r12 + 0x168]
    r8 = v5533;

    // 0x1401ade51: add rsi, 6
    rsi = t182;

    // 0x1401ade59: mov r9, rcx
    r9 = v7332;

    // 0x1401ade5c: and r9, 0xffffffffffffff00
    r9 = t183;

    // 0x1401ade63: or r9, r8
    r9 = v7366;

    // 0x1401ade86: cmovne rsi, rdi
    rsi = v7402;

    // 0x1401ade8d: cmovne rdx, rdi
    rdx = v7402;

    // 0x1401ade91: cmovne r9, rcx
    r9 = v7332;

    // 0x1401adebd: cmovne rax, r11
    rax = v7384;

    // 0x1401adec5: pop rbp
    rbp = v5519;

    // 0x1401ade1b: mov rbp, rsp
    rbp = v7484;

    // 0x1401ade1f: mov rsi, qword ptr [r12]
    rsi = v5477;

    // 0x1401ade23: mov rcx, qword ptr [r12 + 0x28]
    rcx = v7412;

    // 0x1401ade28: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v7264;

    // 0x1401ade38: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v7380;

    // 0x1401ade40: mov r8, qword ptr [r12 + 0x168]
    r8 = v5533;

    // 0x1401ade51: add rsi, 6
    rsi = t184;

    // 0x1401ade59: mov r9, rcx
    r9 = v7512;

    // 0x1401ade5c: and r9, 0xffffffffffffff00
    r9 = t185;

    // 0x1401ade63: or r9, r8
    r9 = v7546;

    // 0x1401ade86: cmovne rsi, rdi
    rsi = v7582;

    // 0x1401ade8d: cmovne rdx, rdi
    rdx = v7582;

    // 0x1401ade91: cmovne r9, rcx
    r9 = v7512;

    // 0x1401adebd: cmovne rax, r11
    rax = v7564;

    // 0x1401adec5: pop rbp
    rbp = v7479;

    // 0x1401ade1b: mov rbp, rsp
    rbp = v7664;

    // 0x1401ade1f: mov rsi, qword ptr [r12]
    rsi = v5477;

    // 0x1401ade23: mov rcx, qword ptr [r12 + 0x28]
    rcx = v7592;

    // 0x1401ade28: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v7264;

    // 0x1401ade38: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v7560;

    // 0x1401ade40: mov r8, qword ptr [r12 + 0x168]
    r8 = v5533;

    // 0x1401ade51: add rsi, 6
    rsi = t186;

    // 0x1401ade59: mov r9, rcx
    r9 = v7692;

    // 0x1401ade5c: and r9, 0xffffffffffffff00
    r9 = t187;

    // 0x1401ade63: or r9, r8
    r9 = v7726;

    // 0x1401ade86: cmovne rsi, rdi
    rsi = v7762;

    // 0x1401ade8d: cmovne rdx, rdi
    rdx = v7762;

    // 0x1401ade91: cmovne r9, rcx
    r9 = v7692;

    // 0x1401adebd: cmovne rax, r11
    rax = v7744;

    // 0x1401adec5: pop rbp
    rbp = v7659;

    // 0x1401ade1b: mov rbp, rsp
    rbp = v7844;

    // 0x1401ade1f: mov rsi, qword ptr [r12]
    rsi = v5477;

    // 0x1401ade23: mov rcx, qword ptr [r12 + 0x28]
    rcx = v7772;

    // 0x1401ade28: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v7264;

    // 0x1401ade38: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v7740;

    // 0x1401ade40: mov r8, qword ptr [r12 + 0x168]
    r8 = v5533;

    // 0x1401ade51: add rsi, 6
    rsi = t188;

    // 0x1401ade59: mov r9, rcx
    r9 = v7872;

    // 0x1401ade5c: and r9, 0xffffffffffffff00
    r9 = t189;

    // 0x1401ade63: or r9, r8
    r9 = v7906;

    // 0x1401ade86: cmovne rsi, rdi
    rsi = v7942;

    // 0x1401ade8d: cmovne rdx, rdi
    rdx = v7942;

    // 0x1401ade91: cmovne r9, rcx
    r9 = v7872;

    // 0x1401adebd: cmovne rax, r11
    rax = v7924;

    // 0x1401adec5: pop rbp
    rbp = v7839;

    // 0x1401ade1b: mov rbp, rsp
    rbp = v8024;

    // 0x1401ade1f: mov rsi, qword ptr [r12]
    rsi = v5477;

    // 0x1401ade23: mov rcx, qword ptr [r12 + 0x28]
    rcx = v7952;

    // 0x1401ade28: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v7264;

    // 0x1401ade38: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v7920;

    // 0x1401ade40: mov r8, qword ptr [r12 + 0x168]
    r8 = v5533;

    // 0x1401ade51: add rsi, 6
    rsi = t190;

    // 0x1401ade59: mov r9, rcx
    r9 = v8052;

    // 0x1401ade5c: and r9, 0xffffffffffffff00
    r9 = t191;

    // 0x1401ade63: or r9, r8
    r9 = v8086;

    // 0x1401ade86: cmovne rsi, rdi
    rsi = v8122;

    // 0x1401ade8d: cmovne rdx, rdi
    rdx = v8122;

    // 0x1401ade91: cmovne r9, rcx
    r9 = v8052;

    // 0x1401adebd: cmovne rax, r11
    rax = v8104;

    // 0x1401adec5: pop rbp
    rbp = v8019;

    // 0x1401ade1b: mov rbp, rsp
    rbp = v8204;

    // 0x1401ade1f: mov rsi, qword ptr [r12]
    rsi = v5477;

    // 0x1401ade23: mov rcx, qword ptr [r12 + 0x28]
    rcx = v8132;

    // 0x1401ade28: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v7264;

    // 0x1401ade38: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v8100;

    // 0x1401ade40: mov r8, qword ptr [r12 + 0x168]
    r8 = v5533;

    // 0x1401ade51: add rsi, 6
    rsi = t192;

    // 0x1401ade59: mov r9, rcx
    r9 = v8232;

    // 0x1401ade5c: and r9, 0xffffffffffffff00
    r9 = t193;

    // 0x1401ade63: or r9, r8
    r9 = v8266;

    // 0x1401ade86: cmovne rsi, rdi
    rsi = v8248;

    // 0x1401ade8d: cmovne rdx, rdi
    rdx = v8256;

    // 0x1401ade91: cmovne r9, rcx
    r9 = v8273;

    // 0x1401adebd: cmovne rax, r11
    rax = v8286;

    // 0x1401adec5: pop rbp
    rbp = v8199;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v8282;

    // 0x14038efcd: mov rsp, r12
    rsp = v7217;

    // 0x14038efdd: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t181;
    zmm0 = t180;
    zmm0 = t179;
    zmm0 = t178;
    zmm0 = t177;
    zmm0 = t194;
    zmm0 = t175;
    zmm0 = t174;
    zmm0 = t195;
    zmm0 = t172;

    // 0x14038f004: mov r12, rsp
    r12 = v9153;

    // 0x140459c38: mov rsp, r12
    rsp = v9162;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v5477;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v8312;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v5487;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v5489;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v5497;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v5507;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v5511;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v5513;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v5519;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v5899;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v5529;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v5533;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14038d0ae: pop rax
    rax = v9238;

    // 0x14038d0c9: pop rax
    rax = v9495;

    // 0x14038d18b: pop rbx
    rbx = v9256;

    // 0x14038d18c: pop rax
    rax = v9542;

    // 0x142146d56: mov rax, qword ptr [r12]
    rax = v9891;

    // 0x14163063a: mov rbp, rsp
    rbp = v9984;

    // 0x141630644: mov rax, qword ptr [r12]
    rax = v9924;

    // 0x14163064f: mov rax, qword ptr [r12 + 8]
    rax = v9206;

    // 0x14163065b: mov rax, qword ptr [r12 + 0x30]
    rax = v9212;

    // 0x141630667: mov rax, qword ptr [r12 + 0x48]
    rax = v9216;

    // 0x14163066c: mov r11, qword ptr [r12 + 0x198]
    r11 = v9945;

    // 0x1416306bc: imul rdi, rsi
    rdi = v10118;

    // 0x1416306d3: mov rbx, rsi
    rbx = v10147;

    // 0x14163070b: mov rdx, qword ptr [r12 + 0x50]
    rdx = v9218;

    // 0x141630717: mov r10, qword ptr [r12 + 0xa8]
    r10 = v9529;

    // 0x141630723: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v9604;

    // 0x141630732: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v9620;

    // 0x14163073e: mov rdx, qword ptr [r12 + 0x100]
    rdx = v9242;

    // 0x141630746: mov r8, qword ptr [r12 + 0x150]
    r8 = v9617;

    // 0x141630755: mov r8, qword ptr [r12 + 0x158]
    r8 = v9258;

    // 0x141630764: mov r8, qword ptr [r12 + 0x170]
    r8 = v9262;

    // 0x141630776: add rdx, rsi
    rdx = t196;

    // 0x141630779: add rdx, rdi
    rdx = t197;

    // 0x14163077c: add rsi, rax
    rsi = t198;

    // 0x14163077f: add rsi, rdi
    rsi = t199;

    // 0x1416307bd: mov r10, r9
    r10 = v10311;

    // 0x1416307ce: mov rdi, rax
    rdi = v10415;

    // 0x1416307d9: mov r14, r8
    r14 = v10432;

    // 0x1416307e9: mov r13, r8
    r13 = v10484;

    // 0x14163084c: mov rdi, rdx
    rdi = v10585;

    // 0x141630864: mov rcx, rdx
    rcx = v10682;

    // 0x141630872: or rax, rcx
    rax = v10710;

    // 0x141630896: or r8, rax
    r8 = v10779;

    // 0x1416308a3: mov rsi, r8
    rsi = v10786;

    // 0x1416308a6: xor rsi, rdx
    rsi = v10793;

    // 0x1416308ad: mov rcx, rsi
    rcx = v10804;

    // 0x1416308b4: mov rax, rsi
    rax = v10804;

    // 0x1416308cb: mov r10, r8
    r10 = v10786;

    // 0x1416308ce: xor r8, rsi
    r8 = v10840;

    // 0x1416308d5: mov rcx, r8
    rcx = v10851;

    // 0x1416308dc: mov r9, r8
    r9 = v10851;

    // 0x14163091e: mov rsi, r10
    rsi = v10842;

    // 0x141630921: xor rsi, rax
    rsi = v10931;

    // 0x141630928: mov rcx, rsi
    rcx = v10953;

    // 0x14163092f: mov r8, rsi
    r8 = v10953;

    // 0x141630965: or rcx, rdx
    rcx = v10911;

    // 0x141630975: mov rsi, r10
    rsi = v10842;

    // 0x141630978: xor rsi, rdx
    rsi = v11056;

    // 0x14163097f: mov rcx, rsi
    rcx = v11067;

    // 0x141630986: mov r8, rsi
    r8 = v11067;

    // 0x1416309d2: mov rax, qword ptr [rbp - 0x90]
    rax = v10367;

    // 0x1416309ed: mov rax, qword ptr [rbp - 8]
    rax = v10396;

    // 0x1416309f1: imul rax, rcx
    rax = v11206;

    // 0x1416309ff: mov rdi, qword ptr [rbp - 0x70]
    rdi = v10311;

    // 0x141630a1c: mov rsi, qword ptr [rbp - 0x68]
    rsi = v10415;

    // 0x141630a35: mov rdx, qword ptr [rbp - 0x120]
    rdx = v10432;

    // 0x141630adc: mov rax, qword ptr [rbp - 0x40]
    rax = v10585;

    // 0x141630af1: add rcx, qword ptr [rbp - 0x88]
    rcx = v10710;

    // 0x141630aff: mov rax, qword ptr [rbp - 0x50]
    rax = v10587;

    // 0x141630b10: mov rax, qword ptr [rbp - 0x18]
    rax = v10632;

    // 0x141630b45: mov r10, rcx
    r10 = v11713;

    // 0x141630b4c: or r15, r10
    r15 = v11723;

    // 0x141630b93: mov rcx, r15
    rcx = v11730;

    // 0x141630b99: or rcx, rax
    rcx = v11819;

    // 0x141630ba6: mov r8, rcx
    r8 = v11837;

    // 0x141630ba9: mov r10, rcx
    r10 = v11837;

    // 0x141630bac: xor r8, rax
    r8 = v11844;

    // 0x141630bb3: mov rcx, r8
    rcx = v11857;

    // 0x141630bba: mov r9, r8
    r9 = v11857;

    // 0x141630bc7: mov r11, r9
    r11 = v11886;

    // 0x141630bd4: mov r9, r10
    r9 = v11848;

    // 0x141630bd7: mov rbx, r10
    rbx = v11848;

    // 0x141630bda: xor r9, r8
    r9 = v11895;

    // 0x141630be1: mov rcx, r9
    rcx = v11908;

    // 0x141630be8: mov r10, r9
    r10 = v11908;

    // 0x141630c1c: mov r9, rbx
    r9 = v11899;

    // 0x141630c1f: mov r15, rbx
    r15 = v11899;

    // 0x141630c29: xor r9, r8
    r9 = v11978;

    // 0x141630c30: mov rcx, r9
    rcx = v12002;

    // 0x141630c37: mov r10, r9
    r10 = v12002;

    // 0x141630c6e: mov r9, r15
    r9 = v11982;

    // 0x141630c71: xor r9, r8
    r9 = v12079;

    // 0x141630c78: mov rcx, r9
    rcx = v12090;

    // 0x141630c7f: mov r10, r9
    r10 = v12090;

    // 0x141630c86: shr r10, cl
    r10 = v12105;

    // 0x141630cb3: mov rax, qword ptr [rbp - 8]
    rax = v11208;

    // 0x141630cdd: mov rcx, qword ptr [rbp - 0x80]
    rcx = v11187;

    // 0x141630ce1: imul rcx, rax
    rcx = v12236;

    // 0x141630cfd: mov rax, qword ptr [rbp - 0x90]
    rax = v10367;

    // 0x141630d2d: mov rax, qword ptr [rbp - 0x68]
    rax = v10415;

    // 0x141630d3c: mov rcx, qword ptr [rbp - 0x128]
    rcx = v10492;

    // 0x141630d48: mov r10, qword ptr [rbp - 0x70]
    r10 = v10311;

    // 0x141630d55: mov r14, rax
    r14 = v12318;

    // 0x141630d65: mov r9, qword ptr [rbp - 0x120]
    r9 = v10432;

    // 0x141630e06: mov r8, qword ptr [rbp - 0x90]
    r8 = v12493;

    // 0x141630e96: mov rax, qword ptr [rbp - 0x50]
    rax = v10587;

    // 0x141630ead: mov rdx, qword ptr [rbp - 0x28]
    rdx = v10682;

    // 0x141630eb3: add r12, qword ptr [rbp - 0x88]
    r12 = v10710;

    // 0x141630eba: mov r10, qword ptr [rbp - 0x40]
    r10 = v10585;

    // 0x141630ed8: mov r14, qword ptr [rbp - 0x18]
    r14 = v10632;

    // 0x141630ef1: mov rdx, r11
    rdx = v13040;

    // 0x141630f05: or r12, rdx
    r12 = v13050;

    // 0x141630f55: mov r14, r13
    r14 = v13183;

    // 0x141630f69: or r12, r14
    r12 = v13193;

    // 0x141630fae: or r12, rax
    r12 = v13326;

    // 0x141630fbb: mov rdx, r12
    rdx = v13333;

    // 0x141630fbe: xor rdx, rax
    rdx = v13340;

    // 0x141630fc5: mov rcx, rdx
    rcx = v13351;

    // 0x141630fcc: mov rsi, rdx
    rsi = v13351;

    // 0x141630fdd: mov rdi, rsi
    rdi = v13387;

    // 0x141630fea: mov rdx, r12
    rdx = v13333;

    // 0x141630fed: xor rdx, rax
    rdx = v13393;

    // 0x141630ff4: mov rcx, rdx
    rcx = v13404;

    // 0x141630ffb: mov rsi, rdx
    rsi = v13404;

    // 0x14163100f: mov r8, rdi
    r8 = v13391;

    // 0x141631029: mov rsi, r12
    rsi = v13333;

    // 0x141631033: xor rsi, rax
    rsi = v13462;

    // 0x14163103a: mov rcx, rsi
    rcx = v13484;

    // 0x141631041: mov rdi, rsi
    rdi = v13484;

    // 0x141631068: or rcx, rdx
    rcx = v13455;

    // 0x141631078: xor r12, rdx
    r12 = v13567;

    // 0x14163107f: mov rcx, r12
    rcx = v13576;

    // 0x141631086: mov rdi, r12
    rdi = v13576;

    // 0x1416310b1: mov rdi, rcx
    rdi = v13637;

    // 0x1416310b4: mov rcx, qword ptr [rbp - 8]
    rcx = v12179;

    // 0x1416310b8: mov rax, qword ptr [rbp - 0xc0]
    rax = v12252;

    // 0x1416310c2: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v12301;

    // 0x1416310c9: sub rax, rdx
    rax = v13650;

    // 0x1416310cc: mov rsi, rax
    rsi = v13660;

    // 0x1416310dc: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v12282;

    // 0x1416310e3: imul rsi, rdi
    rsi = v13680;

    // 0x1416310e7: mov rbx, rdi
    rbx = v13644;

    // 0x1416310f1: mov r10, qword ptr [rbp - 0x48]
    r10 = v10231;

    // 0x1416310f8: add rcx, rdx
    rcx = v13709;

    // 0x1416310fb: mov r14, qword ptr [rbp - 0x30]
    r14 = v10147;

    // 0x141631103: add rcx, rax
    rcx = v13717;

    // 0x141631114: mov rdi, qword ptr [rbp - 0x60]
    rdi = v10047;

    // 0x141631138: mov r15, qword ptr [rbp - 0x38]
    r15 = v10075;

    // 0x14163113c: imul rdx, r15
    rdx = v13780;

    // 0x14163117b: add rcx, rsi
    rcx = v13847;

    // 0x1416311c7: mov r11, qword ptr [rbp - 0x98]
    r11 = v11148;

    // 0x1416311ce: imul rcx, r11
    rcx = v13907;

    // 0x1416311d2: mov r8, qword ptr [rbp - 0xb0]
    r8 = v12218;

    // 0x1416311d9: imul rsi, r8
    rsi = v13945;

    // 0x1416311e0: imul rsi, r15
    rsi = v13965;

    // 0x14163120b: imul rcx, rbx
    rcx = v14015;

    // 0x141631223: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v10218;

    // 0x14163122a: mov esi, ecx
    rsi = t200;

    // 0x14163122c: and esi, r10d
    rsi = t201;

    // 0x14163122f: lea r9d, [rcx + 4]
    r9 = t202;

    // 0x141631233: mov eax, r9d
    rax = t202;

    // 0x141631236: and eax, r10d
    rax = t203;

    // 0x141631239: mov rbx, rcx
    rbx = v14052;

    // 0x14163123c: shr rbx, 0x16
    rbx = t204;

    // 0x141631247: mov edi, ebx
    rdi = t205;

    // 0x141631249: and edi, r10d
    rdi = t206;

    // 0x141631254: mov esi, ebx
    rsi = t207;

    // 0x141631256: adc esi, 0
    rsi = t208;

    // 0x141631259: mov ebx, esi
    rbx = t208;

    // 0x14163125b: shl rsi, 0x16
    rsi = t209;

    // 0x14163125f: or rax, rsi
    rax = t210;

    // 0x141631262: and ebx, r10d
    rbx = t211;

    // 0x141631265: mov rsi, rcx
    rsi = v14052;

    // 0x141631268: shr rsi, 0x2c
    rsi = t212;

    // 0x141631275: adc esi, 0
    rsi = t213;

    // 0x141631278: shl rsi, 0x2c
    rsi = t214;

    // 0x141631286: and rax, rdi
    rax = t215;

    // 0x141631289: sub rax, rdx
    rax = t216;

    // 0x14163128c: add rax, rsi
    rax = t217;

    // 0x14163128f: mov rsi, qword ptr [rbp - 0x130]
    rsi = v10272;

    // 0x141631296: sub rsi, rdx
    rsi = t218;

    // 0x14163129d: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v10090;

    // 0x1416312a4: add rdx, rsi
    rdx = t219;

    // 0x1416312b1: add rdi, rdx
    rdi = t220;

    // 0x1416312b4: imul rax, r11
    rax = v14216;

    // 0x1416312b8: mov rsi, r11
    rsi = v13953;

    // 0x1416312bb: imul rdi, r8
    rdi = v14257;

    // 0x1416312bf: mov rbx, r8
    rbx = v13959;

    // 0x1416312c2: sub rdi, rax
    rdi = t221;

    // 0x1416312c5: imul rdi, r15
    rdi = v14277;

    // 0x1416312c9: mov r11, r15
    r11 = v13788;

    // 0x1416312cc: add rdi, rax
    rdi = t222;

    // 0x1416312d8: mov r8, rcx
    r8 = v14052;

    // 0x1416312db: mov edi, r8d
    rdi = t223;

    // 0x1416312de: and edi, eax
    rdi = t224;

    // 0x1416312e6: and r9d, eax
    r9 = t225;

    // 0x1416312e9: mov r13, rcx
    r13 = v14052;

    // 0x1416312ec: shr r13, 0x15
    r13 = t226;

    // 0x1416312f0: mov edx, r13d
    rdx = t227;

    // 0x1416312f3: and edx, eax
    rdx = t228;

    // 0x1416312fe: mov eax, r13d
    rax = t229;

    // 0x141631301: adc eax, 0
    rax = t230;

    // 0x141631304: mov edi, eax
    rdi = t230;

    // 0x141631306: shl rax, 0x15
    rax = t231;

    // 0x14163130a: or r9, rax
    r9 = t232;

    // 0x141631312: and edi, eax
    rdi = t233;

    // 0x141631314: mov r15, rcx
    r15 = v14052;

    // 0x141631317: shr r15, 0x2a
    r15 = t234;

    // 0x14163131b: mov ecx, r15d
    rcx = t235;

    // 0x14163131e: and ecx, eax
    rcx = t236;

    // 0x141631320: mov eax, ecx
    rax = t236;

    // 0x141631330: mov edi, r15d
    rdi = t237;

    // 0x141631333: adc edi, 0
    rdi = t238;

    // 0x141631336: mov r14d, edi
    r14 = t238;

    // 0x141631339: shl rdi, 0x2a
    rdi = t239;

    // 0x141631347: and r9, rcx
    r9 = t240;

    // 0x14163134a: or r9, rdi
    r9 = t241;

    // 0x14163134d: and r14d, r10d
    r14 = t242;

    // 0x141631350: mov rcx, r8
    rcx = v14312;

    // 0x141631353: mov r12, r8
    r12 = v14312;

    // 0x141631356: shr rcx, 0x3f
    rcx = t243;

    // 0x141631364: seta dil
    rdi = t244;

    // 0x141631368: xor dil, cl
    rdi = t245;

    // 0x14163136b: movzx edi, dil
    rdi = t246;

    // 0x14163136f: shl rdi, 0x3f
    rdi = t247;

    // 0x141631373: btr r9, 0x3f
    r9 = t248;

    // 0x14163137c: sub r9, rax
    r9 = t249;

    // 0x14163137f: add r9, rdi
    r9 = t250;

    // 0x14163138c: mov rax, qword ptr [rbp - 0x60]
    rax = v10047;

    // 0x141631393: mov r10, qword ptr [rbp - 0x48]
    r10 = v13880;

    // 0x1416313c4: mov rcx, rsi
    rcx = v14269;

    // 0x1416313c7: imul r14, rsi
    r14 = v14591;

    // 0x1416313cb: mov r8, rbx
    r8 = v14275;

    // 0x1416313ce: imul rdx, rbx
    rdx = v14618;

    // 0x1416313d5: mov rsi, r11
    rsi = v14289;

    // 0x1416313d8: imul rdx, r11
    rdx = v14638;

    // 0x141631403: mov rbx, r12
    rbx = v14499;

    // 0x14163140a: sub rbx, rdx
    rbx = t251;

    // 0x14163140d: mov rdi, rcx
    rdi = v14626;

    // 0x141631410: imul rdi, rbx
    rdi = v14702;

    // 0x141631414: mov r12, r8
    r12 = v14632;

    // 0x141631417: imul r12, qword ptr [rbp - 0x10]
    r12 = v14226;

    // 0x14163141c: sub r12, rdi
    r12 = t252;

    // 0x14163141f: imul r12, rsi
    r12 = v14722;

    // 0x141631423: add r12, rdi
    r12 = t253;

    // 0x14163143a: mov rcx, rax
    rcx = v14570;

    // 0x14163146a: imul r14, qword ptr [rbp - 0x98]
    r14 = v14774;

    // 0x141631472: imul rax, r8
    rax = v14801;

    // 0x141631479: imul rax, rsi
    rax = v14817;

    // 0x141631480: mov rdx, rax
    rdx = v14829;

    // 0x141631497: mov rax, rcx
    rax = v14762;

    // 0x1416314aa: mov rdi, qword ptr [rbp - 0x18]
    rdi = v13644;

    // 0x1416314ae: imul r9, rdi
    r9 = v14560;

    // 0x1416314b2: sub r9, qword ptr [rbp - 0x28]
    r9 = t254;

    // 0x1416314b6: mov rcx, qword ptr [rbp - 0x30]
    rcx = v10147;

    // 0x1416314c5: imul r11, rdi
    r11 = v14690;

    // 0x1416314db: imul rbx, rdi
    rbx = v14702;

    // 0x1416314df: sub rbx, r12
    rbx = t255;

    // 0x1416314ed: imul r14, rdi
    r14 = v14871;

    // 0x1416314ff: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v10218;

    // 0x141631506: lea r9d, [rcx + 6]
    r9 = t256;

    // 0x14163150a: mov r12d, r9d
    r12 = t256;

    // 0x141631512: and r12d, ecx
    r12 = t257;

    // 0x14163151c: setb r14b
    r14 = t258;

    // 0x141631520: mov rdx, qword ptr [rbp - 0x168]
    rdx = v14080;

    // 0x141631527: add edx, r14d
    rdx = t259;

    // 0x14163152a: mov rcx, rdx
    rcx = v15028;

    // 0x14163152d: shl rcx, 0x16
    rcx = t260;

    // 0x141631531: or r12, rcx
    r12 = t261;

    // 0x14163153c: sete cl
    rcx = t262;

    // 0x14163153f: and ecx, r14d
    rcx = t263;

    // 0x141631542: add ecx, dword ptr [rbp - 0xa8]
    rcx = t264;

    // 0x141631548: shl rcx, 0x2c
    rcx = t265;

    // 0x141631556: and r12, rdi
    r12 = t266;

    // 0x14163155d: sub r12, rsi
    r12 = t267;

    // 0x141631560: add r12, rcx
    r12 = t268;

    // 0x141631570: add rcx, qword ptr [rbp - 0x10]
    rcx = t269;

    // 0x14163157e: add rax, rcx
    rax = t270;

    // 0x141631581: imul rax, r8
    rax = v15138;

    // 0x141631585: mov r14, qword ptr [rbp - 0x98]
    r14 = v11148;

    // 0x14163158c: imul r12, r14
    r12 = v15111;

    // 0x141631590: sub rax, r12
    rax = t271;

    // 0x141631593: imul rax, qword ptr [rbp - 0x38]
    rax = v15156;

    // 0x141631598: add rax, r12
    rax = t272;

    // 0x14163159b: mov rbx, rax
    rbx = v15168;

    // 0x1416315aa: and r9d, eax
    r9 = t273;

    // 0x1416315b4: adc r13d, 0
    r13 = t274;

    // 0x1416315b8: mov ecx, r13d
    rcx = t274;

    // 0x1416315bb: shl r13, 0x15
    r13 = t275;

    // 0x1416315bf: or r9, r13
    r9 = t276;

    // 0x1416315c2: and ecx, eax
    rcx = t277;

    // 0x1416315ca: adc r15d, 0
    r15 = t278;

    // 0x1416315ce: mov ecx, r15d
    rcx = t278;

    // 0x1416315d1: shl r15, 0x2a
    r15 = t279;

    // 0x1416315df: and r9, rdx
    r9 = t280;

    // 0x1416315e2: or r9, r15
    r9 = t281;

    // 0x1416315e5: and ecx, eax
    rcx = t282;

    // 0x1416315ed: seta al
    rax = t283;

    // 0x1416315f0: xor al, byte ptr [rbp - 0x170]
    rax = t284;

    // 0x1416315f6: btr r9, 0x3f
    r9 = t285;

    // 0x1416315fb: sub r9, rsi
    r9 = t286;

    // 0x1416315fe: movzx eax, al
    rax = t287;

    // 0x141631601: shl rax, 0x3f
    rax = t288;

    // 0x14163160f: mov rdi, qword ptr [rbp - 0x68]
    rdi = v10415;

    // 0x141631613: mov rsi, rdi
    rsi = v15331;

    // 0x141631616: xor rsi, rdx
    rsi = v15329;

    // 0x14163161d: mov rcx, rsi
    rcx = v15342;

    // 0x141631624: mov r8, rsi
    r8 = v15342;

    // 0x14163162e: add r9, rax
    r9 = t289;

    // 0x141631642: mov rdx, rdi
    rdx = v15331;

    // 0x141631645: xor rdx, rax
    rdx = v15390;

    // 0x14163164c: mov rcx, rdx
    rcx = v15401;

    // 0x141631653: mov rsi, rdx
    rsi = v15401;

    // 0x14163167e: mov r10, rdi
    r10 = v15331;

    // 0x141631681: xor r10, rdx
    r10 = v15458;

    // 0x141631688: mov rcx, r10
    rcx = v15469;

    // 0x14163168f: mov r8, r10
    r8 = v15469;

    // 0x141631696: shr r8, cl
    r8 = v15484;

    // 0x1416316ad: mov r10, rdi
    r10 = v15331;

    // 0x1416316b0: xor r10, rdx
    r10 = v15516;

    // 0x1416316b7: mov rcx, r10
    rcx = v15527;

    // 0x1416316be: mov r11, r10
    r11 = v15527;

    // 0x1416316ec: imul r9, qword ptr [rbp - 0x18]
    r9 = v15371;

    // 0x1416316f1: sub r9, rbx
    r9 = t290;

    // 0x141631712: mov r8, rdi
    r8 = v15331;

    // 0x141631715: xor r8, rdx
    r8 = v15635;

    // 0x14163171c: mov rcx, r8
    rcx = v15646;

    // 0x141631723: mov r10, r8
    r10 = v15646;

    // 0x141631737: mov rdi, qword ptr [rbp - 8]
    rdi = v13731;

    // 0x14163173b: mov r9, qword ptr [rbp - 0x40]
    r9 = v13859;

    // 0x14163176a: mov rsi, qword ptr [rbp - 0x100]
    rsi = v10842;

    // 0x141631771: xor rsi, rdx
    rsi = v15729;

    // 0x141631778: mov rcx, rsi
    rcx = v15740;

    // 0x14163177f: mov r8, rsi
    r8 = v15740;

    // 0x1416317a8: mov rcx, r8
    rcx = v15798;

    // 0x1416317ab: sub rcx, rax
    rcx = v15820;

    // 0x1416317c5: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v11899;

    // 0x1416317cc: xor rsi, rdx
    rsi = v15840;

    // 0x1416317d3: mov rcx, rsi
    rcx = v15851;

    // 0x1416317da: mov r8, rsi
    r8 = v15851;

    // 0x1416317e4: imul rdi, r14
    rdi = v15832;

    // 0x1416317e8: add rdi, rax
    rdi = v15880;

    // 0x1416317f9: mov rcx, r8
    rcx = v15903;

    // 0x141631803: mov r12, qword ptr [rbp - 0x60]
    r12 = v10047;

    // 0x14163180a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v10075;

    // 0x141631821: imul rsi, rax
    rsi = v15949;

    // 0x141631846: mov rax, qword ptr [rbp - 0x70]
    rax = v10311;

    // 0x14163184a: mov r10, rax
    r10 = v16000;

    // 0x14163184d: xor r10, rbx
    r10 = v15998;

    // 0x141631854: mov rcx, r10
    rcx = v16011;

    // 0x14163185b: mov r11, r10
    r11 = v16011;

    // 0x141631872: mov r15, rax
    r15 = v16000;

    // 0x141631875: xor r15, r14
    r15 = v16047;

    // 0x14163187c: mov rcx, r15
    rcx = v16058;

    // 0x141631883: mov r10, r15
    r10 = v16058;

    // 0x1416318a5: mov r14, rax
    r14 = v16000;

    // 0x1416318a8: xor r14, rbx
    r14 = v16109;

    // 0x1416318af: mov rcx, r14
    rcx = v16120;

    // 0x1416318b6: mov r15, r14
    r15 = v16120;

    // 0x1416318f1: mov r14, rax
    r14 = v16000;

    // 0x1416318f4: xor r14, rbx
    r14 = v16192;

    // 0x1416318fb: mov rcx, r14
    rcx = v16203;

    // 0x141631902: mov r15, r14
    r15 = v16203;

    // 0x14163194a: mov r9, qword ptr [rbp - 0x50]
    r9 = v10587;

    // 0x14163194e: mov rbx, r9
    rbx = v16304;

    // 0x141631951: xor rbx, r11
    rbx = v16302;

    // 0x141631958: mov rcx, rbx
    rcx = v16315;

    // 0x14163195f: mov r10, rbx
    r10 = v16315;

    // 0x141631976: mov r15, r9
    r15 = v16304;

    // 0x141631979: xor r15, r14
    r15 = v16351;

    // 0x141631980: mov rcx, r15
    rcx = v16362;

    // 0x141631987: mov rbx, r15
    rbx = v16362;

    // 0x1416319a9: mov r14, r9
    r14 = v16304;

    // 0x1416319ac: xor r14, r11
    r14 = v16413;

    // 0x1416319b3: mov rcx, r14
    rcx = v16424;

    // 0x1416319ba: mov r15, r14
    r15 = v16424;

    // 0x1416319e8: imul r8, rax
    r8 = v15990;

    // 0x1416319ef: mov r12, qword ptr [rbp - 0x30]
    r12 = v10147;

    // 0x141631a15: mov rax, qword ptr [rbp - 0x188]
    rax = v13977;

    // 0x141631a21: mov rax, qword ptr [rbp - 0x180]
    rax = v14035;

    // 0x141631a2d: mov rax, qword ptr [rbp - 0x28]
    rax = v14291;

    // 0x141631a31: lea r15, [rbp + rax - 0x20]
    r15 = t291;

    // 0x141631a43: mov rax, r9
    rax = v16304;

    // 0x141631a46: xor rax, rdx
    rax = v16560;

    // 0x141631a4d: mov rcx, rax
    rcx = v16571;

    // 0x141631a54: mov r13, rax
    r13 = v16571;

    // 0x141631a5e: mov rcx, qword ptr [rbp - 0x178]
    rcx = v14895;

    // 0x141631a89: mov r15, rcx
    r15 = v16649;

    // 0x141631a96: mov r14, r9
    r14 = v16304;

    // 0x141631a99: xor r14, rax
    r14 = v16653;

    // 0x141631aa0: mov rcx, r14
    rcx = v16664;

    // 0x141631aa7: mov r9, r14
    r9 = v16664;

    // 0x141631acb: sub r9, r11
    r9 = v16736;

    // 0x141631adb: mov r8, qword ptr [rbp - 0x18]
    r8 = v13644;

    // 0x141631aec: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v13333;

    // 0x141631af3: xor rdi, rax
    rdi = v16771;

    // 0x141631afa: mov rcx, rdi
    rcx = v16782;

    // 0x141631b01: mov r9, rdi
    r9 = v16782;

    // 0x141631b28: mov rax, r9
    rax = v16822;

    // 0x141631b2e: sub rax, r11
    rax = v16857;

    // 0x141631b31: sub rax, rdx
    rax = v16865;

    // 0x141631b48: add rsi, r11
    rsi = v16891;

    // 0x141631b4b: add rsi, rdx
    rsi = v16899;

    // 0x141631b5f: mov r11, r8
    r11 = v16764;

    // 0x141631b66: add rax, rcx
    rax = v16917;

    // 0x141631b6d: mov r14, qword ptr [rbp - 0x150]
    r14 = v10285;

    // 0x141631b74: mov rsi, qword ptr [rbp - 0x138]
    rsi = v10019;

    // 0x141631b7b: sub rsi, r14
    rsi = t292;

    // 0x141631b7e: mov rax, qword ptr [rbp - 0x98]
    rax = v11148;

    // 0x141631b85: or rax, qword ptr [rbp - 8]
    rax = v16973;

    // 0x141631b89: mov rcx, rax
    rcx = v16975;

    // 0x141631b8c: mov rbx, rax
    rbx = v16975;

    // 0x141631b93: imul rcx, rsi
    rcx = v16965;

    // 0x141631b97: mov rdi, qword ptr [rbp - 0x130]
    rdi = v10272;

    // 0x141631b9e: mov rax, rdi
    rax = v17001;

    // 0x141631ba1: sub rax, r14
    rax = t293;

    // 0x141631ba4: sub rax, rcx
    rax = t294;

    // 0x141631ba7: sub rsi, rcx
    rsi = t295;

    // 0x141631baa: add rcx, r14
    rcx = t296;

    // 0x141631bad: mov rdx, rax
    rdx = v17013;

    // 0x141631bb0: mov r8, qword ptr [rbp - 0x48]
    r8 = v15929;

    // 0x141631bb4: imul rdx, r8
    rdx = v17037;

    // 0x141631bb8: add rcx, rdx
    rcx = t297;

    // 0x141631bbb: sub rsi, rdx
    rsi = t298;

    // 0x141631bbe: sub rax, rdx
    rax = t299;

    // 0x141631bc1: mov r9, qword ptr [rbp - 0x38]
    r9 = v16284;

    // 0x141631bc5: mov rdx, r9
    rdx = v17069;

    // 0x141631bc8: imul rdx, rsi
    rdx = v17053;

    // 0x141631bcc: add rcx, rdx
    rcx = t300;

    // 0x141631bcf: sub rax, rdx
    rax = t301;

    // 0x141631bd2: sub rsi, rdx
    rsi = t302;

    // 0x141631bd5: mov r10, qword ptr [rbp - 0x40]
    r10 = v16522;

    // 0x141631bdd: add rcx, rax
    rcx = v17077;

    // 0x141631be0: mov rdx, rsi
    rdx = v17093;

    // 0x141631be3: sub rdx, rax
    rdx = v17115;

    // 0x141631be6: or r11, r15
    r11 = v16695;

    // 0x141631bf1: add rdx, rcx
    rdx = v17107;

    // 0x141631bfb: mov rsi, qword ptr [rbp - 0x118]
    rsi = v10032;

    // 0x141631c02: sub rsi, rdi
    rsi = t303;

    // 0x141631c05: mov rax, rbx
    rax = v16984;

    // 0x141631c08: imul rax, rsi
    rax = v17168;

    // 0x141631c0c: lea rcx, [rdi + rax]
    rcx = t304;

    // 0x141631c10: mov r13, qword ptr [rbp - 0xa0]
    r13 = v10218;

    // 0x141631c17: sub r13, rcx
    r13 = t305;

    // 0x141631c1a: imul r13, r8
    r13 = v17186;

    // 0x141631c1e: add rax, r13
    rax = t306;

    // 0x141631c21: sub rsi, rax
    rsi = t307;

    // 0x141631c24: mov rax, r14
    rax = v16961;

    // 0x141631c27: sub rax, rcx
    rax = t308;

    // 0x141631c2a: sub rax, r13
    rax = t309;

    // 0x141631c2d: add r13, rcx
    r13 = t310;

    // 0x141631c30: mov rcx, r9
    rcx = v17069;

    // 0x141631c33: imul rcx, rsi
    rcx = v17206;

    // 0x141631c37: sub rax, rcx
    rax = t311;

    // 0x141631c3a: sub rsi, rcx
    rsi = t312;

    // 0x141631c3d: add r13, rcx
    r13 = t313;

    // 0x141631c44: sub rsi, rax
    rsi = v17254;

    // 0x141631c47: add r13, rax
    r13 = v17262;

    // 0x141631c4e: add r13, rsi
    r13 = v17282;

    // 0x141631c51: mov rcx, qword ptr [rbp - 0x70]
    rcx = v10311;

    // 0x141631c79: mov r12, qword ptr [rbp - 0x128]
    r12 = v10492;

    // 0x141631c88: mov rsi, qword ptr [rbp - 0x68]
    rsi = v10415;

    // 0x141631c94: mov r10, rcx
    r10 = v17302;

    // 0x141631cd2: mov r14, rdi
    r14 = v17476;

    // 0x141631cd9: or r9, r14
    r9 = v17486;

    // 0x141631cf7: mov rax, qword ptr [rbp - 0x88]
    rax = v14652;

    // 0x141631d03: mov rdi, qword ptr [rbp - 0x190]
    rdi = v14922;

    // 0x141631d31: or r9, rdx
    r9 = v17621;

    // 0x141631d38: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10257;

    // 0x141631d3c: sub rcx, r9
    rcx = v17646;

    // 0x141631d43: mov r11, qword ptr [rbp - 0x10]
    r11 = v16975;

    // 0x141631d47: imul r11, rcx
    r11 = v17648;

    // 0x141631d51: mov rdx, rsi
    rdx = v17362;

    // 0x141631d65: mov r12, rdx
    r12 = v17702;

    // 0x141631d76: mov rsi, qword ptr [rbp - 0x120]
    rsi = v10432;

    // 0x141631d92: mov r14, rbx
    r14 = v17781;

    // 0x141631d99: or r8, r14
    r8 = v17791;

    // 0x141631da2: mov r9, qword ptr [rbp - 0xb8]
    r9 = v14734;

    // 0x141631da9: lea r12, [rbp + r9 - 0x20]
    r12 = t314;

    // 0x141631db2: mov r9, qword ptr [rbp - 0xc0]
    r9 = v14949;

    // 0x141631dce: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v14829;

    // 0x141631dda: mov r9, qword ptr [rbp - 0xc8]
    r9 = v14976;

    // 0x141631e07: mov rcx, qword ptr [rbp - 0x50]
    rcx = v17628;

    // 0x141631e0b: add rcx, r11
    rcx = v17669;

    // 0x141631e15: add r8, rax
    r8 = v17965;

    // 0x141631e18: imul r8, qword ptr [rbp - 0x48]
    r8 = v17973;

    // 0x141631e20: mov rdx, qword ptr [rbp - 0x58]
    rdx = v17648;

    // 0x141631e24: sub rdx, r11
    rdx = v17993;

    // 0x141631e35: mov r12, qword ptr [rbp - 0x128]
    r12 = v10492;

    // 0x141631e3f: mov rbx, qword ptr [rbp - 0x110]
    rbx = v12527;

    // 0x141631e4c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v16284;

    // 0x141631e50: imul rcx, rdx
    rcx = v17995;

    // 0x141631e6f: mov r9, qword ptr [rbp - 0xe0]
    r9 = v17397;

    // 0x141631e76: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v17377;

    // 0x141631e8b: mov rcx, rdx
    rcx = v18118;

    // 0x141631e92: or r12, rcx
    r12 = v18128;

    // 0x141631e99: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v15168;

    // 0x141631ea0: lea rsi, [rbp + rsi - 0x20]
    rsi = t315;

    // 0x141631ea8: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v15604;

    // 0x141631efd: mov rdx, rsi
    rdx = v18266;

    // 0x141631f04: or r12, rdx
    r12 = v18285;

    // 0x141631f2d: mov r10, qword ptr [rbp - 0x198]
    r10 = v9887;

    // 0x141631f34: mov rcx, qword ptr [rbp - 0x28]
    rcx = v16942;

    // 0x141631f3b: mov rcx, qword ptr [rbp - 0x138]
    rcx = v17147;

    // 0x141631f4a: seta cl
    rcx = t316;

    // 0x141631f4d: or cl, al
    rcx = t316;

    // 0x141631f4f: xor cl, dl
    rcx = t316;

    // 0x141631f58: btr r12, 0x3f
    r12 = v18292;

    // 0x141631f5d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v17946;

    // 0x141631f64: add r12, rax
    r12 = v18450;

    // 0x141631f6d: mov rdx, qword ptr [rbp - 0x78]
    rdx = v18045;

    // 0x141631f74: mov rax, qword ptr [rbp - 0x58]
    rax = v17995;

    // 0x141631f7b: add r8, rdx
    r8 = v18482;

    // 0x141631f7e: mov r9, qword ptr [rbp - 0x40]
    r9 = v16522;

    // 0x141631f86: sub rax, r12
    rax = v18494;

    // 0x141631f89: add r8, r12
    r8 = v18502;

    // 0x141631f91: add r8, rax
    r8 = v18524;

    // 0x141631fa9: mov rcx, qword ptr [rbp - 0x130]
    rcx = v10272;

    // 0x141631fb0: sub rcx, rax
    rcx = t317;

    // 0x141631fbd: add r13, rcx
    r13 = t318;

    // 0x141631fd9: lea rdx, [r8 + rcx]
    rdx = v18590;

    // 0x141631fdd: imul rdx, qword ptr [rbp - 0x98]
    rdx = v18592;

    // 0x141631fe9: mov r14, qword ptr [rbp - 0x1b8]
    r14 = v10298;

    // 0x141631ff0: mov r12, qword ptr [rbp - 0xa0]
    r12 = v10218;

    // 0x141631ff7: sub r14, r12
    r14 = t319;

    // 0x141631ffa: mov r15, qword ptr [rbp - 0x10]
    r15 = v16975;

    // 0x141631ffe: imul r15, r14
    r15 = v18613;

    // 0x141632002: mov rbx, qword ptr [rbp - 0x150]
    rbx = v10285;

    // 0x141632009: sub rbx, r12
    rbx = t320;

    // 0x14163200c: sub rbx, r15
    rbx = t321;

    // 0x14163200f: mov rcx, qword ptr [rbp - 0x48]
    rcx = v15929;

    // 0x141632013: imul rbx, rcx
    rbx = v18637;

    // 0x141632027: imul r11, rcx
    r11 = v18661;

    // 0x14163202b: or rcx, r9
    rcx = v18645;

    // 0x14163202e: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v11027;

    // 0x141632035: or rdx, rcx
    rdx = v18673;

    // 0x141632038: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v11131;

    // 0x14163203f: or rsi, qword ptr [rbp - 0x1b0]
    rsi = v10918;

    // 0x141632046: or rsi, rdx
    rsi = v18682;

    // 0x141632049: mov rdi, qword ptr [rbp - 0x38]
    rdi = v16284;

    // 0x141632050: imul rsi, r13
    rsi = v18576;

    // 0x141632065: sub rcx, rsi
    rcx = t322;

    // 0x141632072: add rdx, rcx
    rdx = t323;

    // 0x141632075: add rsi, rax
    rsi = t324;

    // 0x141632082: add rax, rsi
    rax = t325;

    // 0x14163208a: add rax, rdx
    rax = v18763;

    // 0x141632094: add rbx, r15
    rbx = t326;

    // 0x141632097: add r12, rbx
    r12 = t327;

    // 0x14163209a: sub r14, rbx
    r14 = t328;

    // 0x14163209d: mov r13, qword ptr [rbp - 0x160]
    r13 = v10006;

    // 0x1416320a4: mov rcx, qword ptr [rbp - 0x108]
    rcx = v15798;

    // 0x1416320bc: imul rdx, rdi
    rdx = v18826;

    // 0x1416320d0: imul rax, rdi
    rax = v18848;

    // 0x1416320d4: imul rdi, r14
    rdi = v18810;

    // 0x1416320d8: add r12, rdi
    r12 = t329;

    // 0x1416320db: add rbx, rdi
    rbx = t330;

    // 0x1416320de: sub r14, rdi
    r14 = t331;

    // 0x1416320e1: neg rbx
    rbx = t332;

    // 0x1416320e8: add r12, rbx
    r12 = v18864;

    // 0x1416320eb: mov rsi, r14
    rsi = v18880;

    // 0x1416320ee: sub rsi, rbx
    rsi = v18908;

    // 0x1416320f6: add rsi, r12
    rsi = v18900;

    // 0x141632100: mov rsi, rcx
    rsi = v18820;

    // 0x141632106: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v16822;

    // 0x14163212d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v16764;

    // 0x141632135: add rcx, rsi
    rcx = v18981;

    // 0x14163217d: sub r8, rdx
    r8 = v19049;

    // 0x141632195: sub r8, rsi
    r8 = v19071;

    // 0x1416321a9: add rcx, qword ptr [rbp - 0x158]
    rcx = v10244;

    // 0x1416321ba: add rcx, rdx
    rcx = v19139;

    // 0x1416321bd: add rcx, rsi
    rcx = v19147;

    // 0x1416321c0: add rcx, r8
    rcx = v19155;

    // 0x1416321d4: mov r12, r10
    r12 = v18381;

    // 0x1416321de: pop rbp
    rbp = v9248;

    // 0x141427c03: mov rbp, rsp
    rbp = v19204;

    // 0x141427c06: sub rsp, 0x190
    rsp = 0x7fff001feca0;

    // 0x141427c0d: mov r8, qword ptr [r12 + 0x150]
    r8 = v18775;

    // 0x141427c15: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v19024;

    // 0x141427c24: mov rdx, rcx
    rdx = v19230;

    // 0x141427c27: mov rdi, rcx
    rdi = v19230;

    // 0x141427c2a: sub rdx, r8
    rdx = t333;

    // 0x141427c2d: mov r9, rdx
    r9 = v19236;

    // 0x141427c5c: mov rsi, qword ptr [r12 + 0x50]
    rsi = v9218;

    // 0x141427c68: mov rcx, r10
    rcx = v19289;

    // 0x141427c6b: imul rcx, rdx
    rcx = v19236;

    // 0x141427c88: lea rax, [rcx + r8]
    rax = t334;

    // 0x141427c8c: sub rsi, r8
    rsi = t335;

    // 0x141427c93: sub rsi, rcx
    rsi = t336;

    // 0x141427c9a: mov r13, rdx
    r13 = v19327;

    // 0x141427ca1: add rax, rsi
    rax = v19340;

    // 0x141427cba: mov rax, r9
    rax = v19244;

    // 0x141427cbd: mov r15, r9
    r15 = v19244;

    // 0x141427cc4: sub rax, rcx
    rax = t337;

    // 0x141427cc7: sub rax, rsi
    rax = v19439;

    // 0x141427cd7: mov r11, qword ptr [r12 + 0xa8]
    r11 = v9529;

    // 0x141427cf9: mov rdi, rcx
    rdi = v19495;

    // 0x141427d00: imul rdi, r10
    rdi = v19503;

    // 0x141427d38: sub rcx, r9
    rcx = v19555;

    // 0x141427d3b: add rsi, r9
    rsi = v19582;

    // 0x141427d46: add rsi, rcx
    rsi = v19602;

    // 0x141427d5a: mov rdi, qword ptr [r12 + 0x100]
    rdi = v9242;

    // 0x141427d62: add rdi, rcx
    rdi = t338;

    // 0x141427d88: mov r13, r15
    r13 = v19426;

    // 0x141427d8b: sub r13, r11
    r13 = t339;

    // 0x141427d9f: add r13, rdx
    r13 = t340;

    // 0x141427da2: mov r15, r13
    r15 = v19719;

    // 0x141427da9: imul r15, r10
    r15 = v19727;

    // 0x141427db2: mov r10, qword ptr [rbp - 0x98]
    r10 = v19291;

    // 0x141427db9: mov ecx, r10d
    rcx = t341;

    // 0x141427dbc: and ecx, ebx
    rcx = t342;

    // 0x141427dbe: lea edx, [r10 + 4]
    rdx = t343;

    // 0x141427dc2: and edx, ebx
    rdx = t344;

    // 0x141427dc4: mov r8, r10
    r8 = v19746;

    // 0x141427dc7: shr r8, 0x18
    r8 = t345;

    // 0x141427dd2: mov edi, r8d
    rdi = t346;

    // 0x141427dd5: and edi, ebx
    rdi = t347;

    // 0x141427ddf: mov ecx, r8d
    rcx = t348;

    // 0x141427de2: adc ecx, 0
    rcx = t349;

    // 0x141427de5: mov ebx, ecx
    rbx = t349;

    // 0x141427de7: shl rcx, 0x18
    rcx = t350;

    // 0x141427deb: or rdx, rcx
    rdx = t351;

    // 0x141427dee: and ebx, r9d
    rbx = t352;

    // 0x141427df1: shr r10, 0x30
    r10 = t353;

    // 0x141427dfe: mov rcx, qword ptr [r12]
    rcx = v18383;

    // 0x141427e09: mov rcx, qword ptr [r12 + 8]
    rcx = v18396;

    // 0x141427e15: mov rcx, qword ptr [r12 + 0x30]
    rcx = v17294;

    // 0x141427e21: mov rcx, qword ptr [r12 + 0x88]
    rcx = v9226;

    // 0x141427e30: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v9604;

    // 0x141427e3f: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v18536;

    // 0x141427e4e: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v9240;

    // 0x141427e5d: mov rcx, qword ptr [r12 + 0x120]
    rcx = v9248;

    // 0x141427e6c: mov rcx, qword ptr [r12 + 0x158]
    rcx = v9258;

    // 0x141427e7b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v18922;

    // 0x141427e8a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v19386;

    // 0x141427e9e: mov eax, r10d
    rax = t354;

    // 0x141427ea1: adc ax, 0
    rax = t355;

    // 0x141427ea5: movzx eax, ax
    rax = t356;

    // 0x141427ea8: shl rax, 0x30
    rax = t357;

    // 0x141427eb6: and rdx, rcx
    rdx = t358;

    // 0x141427eb9: or rdx, rax
    rdx = t359;

    // 0x141427ec0: mov r9, qword ptr [rbp - 0x108]
    r9 = v19226;

    // 0x141427ec7: lea rax, [r11 + r9]
    rax = t360;

    // 0x141427ecb: sub rdx, rax
    rdx = t361;

    // 0x141427ed8: add rcx, rax
    rcx = t362;

    // 0x141427eec: add rdx, rax
    rdx = t363;

    // 0x141427ef6: mov rax, rdx
    rax = v20095;

    // 0x141427ef9: mov rdx, r15
    rdx = v19740;

    // 0x141427efc: sub rax, r15
    rax = t364;

    // 0x141427eff: mov r11, qword ptr [rbp - 0x80]
    r11 = v19327;

    // 0x141427f07: mov r15, r13
    r15 = v19719;

    // 0x141427f0a: sub r15, rdx
    r15 = t365;

    // 0x141427f0d: sub r15, rax
    r15 = v20134;

    // 0x141427f10: add rdx, rcx
    rdx = t366;

    // 0x141427f13: add rdx, rax
    rdx = v20150;

    // 0x141427f2b: mov rcx, qword ptr [rbp - 0x88]
    rcx = v19466;

    // 0x141427f42: mov rcx, rax
    rcx = v20209;

    // 0x141427f45: imul rcx, qword ptr [rbp - 0x28]
    rcx = v20217;

    // 0x141427f7b: sub rax, rsi
    rax = v20258;

    // 0x141427f7e: add r8, rsi
    r8 = v20274;

    // 0x141427f81: mov rcx, qword ptr [rbp - 0x38]
    rcx = v19422;

    // 0x141427f89: add r8, rax
    r8 = v20294;

    // 0x141427f8c: mov r13, rdi
    r13 = v20009;

    // 0x141427fbb: sub rcx, r9
    rcx = t367;

    // 0x141427fc8: mov rax, rdi
    rax = v20009;

    // 0x141428033: mov rdx, qword ptr [rbp - 8]
    rdx = v20009;

    // 0x14142803e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v20005;

    // 0x14142806f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v20158;

    // 0x1414280cd: mov r11, rdx
    r11 = v20785;

    // 0x1414280ea: mov rcx, r9
    rcx = v20679;

    // 0x141428112: or rax, rdi
    rax = v20892;

    // 0x141428147: mov r10, r9
    r10 = v21004;

    // 0x14142815b: or rax, r10
    rax = v21014;

    // 0x1414281a0: or rax, rcx
    rax = v21119;

    // 0x1414281ad: mov rdi, rax
    rdi = v21135;

    // 0x1414281b0: xor rdi, rdx
    rdi = v21142;

    // 0x1414281b7: mov rcx, rdi
    rcx = v21153;

    // 0x1414281be: mov rsi, rdi
    rsi = v21153;

    // 0x1414281d9: mov r8, rax
    r8 = v21135;

    // 0x1414281dc: xor r8, rdi
    r8 = v21193;

    // 0x1414281e3: mov rcx, r8
    rcx = v21204;

    // 0x1414281ea: mov rdx, r8
    rdx = v21204;

    // 0x141428208: mov r8, rax
    r8 = v21135;

    // 0x14142820b: xor r8, rdi
    r8 = v21251;

    // 0x141428212: mov rcx, r8
    rcx = v21262;

    // 0x141428219: mov r9, r8
    r9 = v21262;

    // 0x141428249: or rdi, rcx
    rdi = v21293;

    // 0x14142825a: xor rax, rdi
    rax = v21343;

    // 0x141428261: mov rcx, rax
    rcx = v21352;

    // 0x141428268: mov r8, rax
    r8 = v21352;

    // 0x141428297: imul rax, qword ptr [rbp - 0x18]
    rax = v20380;

    // 0x14142829c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v19244;

    // 0x1414282a0: sub rsi, rax
    rsi = t368;

    // 0x1414282aa: mov rdx, qword ptr [rbp - 0x48]
    rdx = v19342;

    // 0x1414282ae: sub rdx, rax
    rdx = t369;

    // 0x1414282b1: mov rcx, qword ptr [rbp - 0x108]
    rcx = v19226;

    // 0x1414282b8: add rax, rcx
    rax = t370;

    // 0x1414282bb: imul rsi, qword ptr [rbp - 0x28]
    rsi = v21437;

    // 0x1414282c7: add rax, rsi
    rax = t371;

    // 0x1414282d1: sub rdx, rsi
    rdx = t372;

    // 0x1414282df: sub rax, qword ptr [rbp - 0x98]
    rax = t373;

    // 0x1414282ef: mov rcx, qword ptr [rbp - 0x40]
    rcx = v20005;

    // 0x14142830e: mov rbx, qword ptr [rbp - 8]
    rbx = v20009;

    // 0x141428319: mov r15, rcx
    r15 = v21552;

    // 0x141428325: mov r9, qword ptr [rbp - 0x10]
    r9 = v20320;

    // 0x1414283fa: mov rax, qword ptr [rbp - 8]
    rax = v20009;

    // 0x141428405: mov r13, qword ptr [rbp - 0x40]
    r13 = v20005;

    // 0x14142840d: mov rax, qword ptr [rbp - 0x10]
    rax = v20320;

    // 0x14142845e: mov rdx, r13
    rdx = v21986;

    // 0x141428477: add rsi, qword ptr [rbp - 0x160]
    rsi = v20892;

    // 0x14142847e: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v20679;

    // 0x141428498: mov r10, qword ptr [rbp - 0x60]
    r10 = v20831;

    // 0x1414284a5: mov r11, qword ptr [rbp - 0x120]
    r11 = v20683;

    // 0x1414284ba: mov r12, qword ptr [rbp - 0x128]
    r12 = v20785;

    // 0x1414284f4: or rsi, rax
    rsi = v22330;

    // 0x14142854c: mov r13, r12
    r13 = v22476;

    // 0x141428560: or rsi, r13
    rsi = v22486;

    // 0x1414285a5: or rsi, rax
    rsi = v22610;

    // 0x1414285b2: mov rdi, rsi
    rdi = v22626;

    // 0x1414285b5: xor rdi, rax
    rdi = v22633;

    // 0x1414285bc: mov rcx, rdi
    rcx = v22644;

    // 0x1414285c3: mov rdx, rdi
    rdx = v22644;

    // 0x1414285de: mov r8, rsi
    r8 = v22626;

    // 0x1414285e1: xor r8, rdi
    r8 = v22684;

    // 0x1414285e8: mov rcx, r8
    rcx = v22695;

    // 0x1414285ef: mov rax, r8
    rax = v22695;

    // 0x14142860d: mov r8, rsi
    r8 = v22626;

    // 0x141428610: xor r8, rdi
    r8 = v22742;

    // 0x141428617: mov rcx, r8
    rcx = v22753;

    // 0x14142861e: mov r9, r8
    r9 = v22753;

    // 0x14142864e: or rdi, rcx
    rdi = v22784;

    // 0x14142865e: xor rsi, rdi
    rsi = v22834;

    // 0x141428665: mov rcx, rsi
    rcx = v22843;

    // 0x14142866c: mov r8, rsi
    r8 = v22843;

    // 0x141428697: mov rdx, qword ptr [rbp - 0x68]
    rdx = v21531;

    // 0x14142869b: imul rdx, rcx
    rdx = v22911;

    // 0x14142869f: mov r12, rcx
    r12 = v22904;

    // 0x1414286a2: add rdx, qword ptr [rbp - 0x48]
    rdx = t374;

    // 0x1414286a6: mov rax, qword ptr [rbp - 0xb8]
    rax = v21437;

    // 0x1414286b4: mov r15, qword ptr [rbp - 0x80]
    r15 = v19327;

    // 0x1414286bc: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v21491;

    // 0x1414286c3: add rcx, rdx
    rcx = v22943;

    // 0x1414286c6: sub rax, rdx
    rax = v22929;

    // 0x1414286c9: mov r14, qword ptr [rbp - 0x38]
    r14 = v19422;

    // 0x1414286e2: mov r9, qword ptr [rbp - 0x58]
    r9 = v19228;

    // 0x1414286f0: mov r11, qword ptr [rbp - 0x90]
    r11 = v19464;

    // 0x1414286fa: mov rsi, rdx
    rsi = v22995;

    // 0x14142870d: imul rsi, qword ptr [rbp - 0x30]
    rsi = v23015;

    // 0x141428716: mov rcx, qword ptr [rbp - 0x88]
    rcx = v19466;

    // 0x141428730: mov r9, rdx
    r9 = v22995;

    // 0x141428746: mov r8, rcx
    r8 = v23039;

    // 0x141428749: mov rbx, qword ptr [rbp - 0x28]
    rbx = v19289;

    // 0x14142874d: imul r8, rbx
    r8 = v23084;

    // 0x141428761: imul r10, r12
    r10 = v23068;

    // 0x141428765: mov r13, r12
    r13 = v22917;

    // 0x14142877b: sub rcx, r9
    rcx = v23140;

    // 0x14142877e: add rax, r9
    rax = v23148;

    // 0x141428785: add rax, rcx
    rax = v23168;

    // 0x141428799: mov r12, qword ptr [rbp - 0x18]
    r12 = v20380;

    // 0x14142879d: mov r8, r12
    r8 = v23203;

    // 0x1414287a0: sub r8, qword ptr [rbp - 0xd0]
    r8 = t375;

    // 0x1414287b1: add r8, rax
    r8 = t376;

    // 0x1414287bb: sub rax, qword ptr [rbp - 0x78]
    rax = t377;

    // 0x1414287bf: mov r9, qword ptr [rbp - 0x30]
    r9 = v21413;

    // 0x1414287c3: imul r8, r9
    r8 = v23217;

    // 0x1414287c7: mov rdi, qword ptr [rbp - 0x20]
    rdi = v19719;

    // 0x1414287cb: sub rdi, r8
    rdi = t378;

    // 0x1414287ce: mov rcx, rdi
    rcx = v23243;

    // 0x1414287d1: mov r10, rdi
    r10 = v23243;

    // 0x1414287d4: imul rcx, rbx
    rcx = v23251;

    // 0x1414287d8: imul rax, r13
    rax = v23227;

    // 0x1414287dc: mov r14, r13
    r14 = v23114;

    // 0x1414287e6: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v20095;

    // 0x1414287ed: sub rdi, r8
    rdi = t379;

    // 0x1414287f0: sub rdi, rcx
    rdi = t380;

    // 0x1414287f3: add rdi, rax
    rdi = t381;

    // 0x1414287f6: add r8, qword ptr [rbp - 0xd8]
    r8 = t382;

    // 0x1414287fd: sub r10, rcx
    r10 = t383;

    // 0x141428800: add r8, rcx
    r8 = t384;

    // 0x141428807: mov r13, r15
    r13 = v22937;

    // 0x14142880a: sub r10, rdi
    r10 = v23310;

    // 0x141428811: add r8, rdi
    r8 = v23318;

    // 0x14142881e: mov r15, qword ptr [rbp - 0x58]
    r15 = v19228;

    // 0x141428825: mov rdi, rdx
    rdi = v22995;

    // 0x141428838: imul rdi, r9
    rdi = v23382;

    // 0x141428840: mov rsi, qword ptr [rbp - 0x88]
    rsi = v19466;

    // 0x14142886d: mov rdx, rsi
    rdx = v23406;

    // 0x141428870: imul rdx, rbx
    rdx = v23449;

    // 0x141428884: imul r10, r14
    r10 = v23433;

    // 0x14142889b: sub rsi, r9
    rsi = v23501;

    // 0x14142889e: add rcx, r9
    rcx = v23509;

    // 0x1414288a1: mov rdx, qword ptr [rbp - 0x38]
    rdx = v19422;

    // 0x1414288a9: add rcx, rsi
    rcx = v23529;

    // 0x1414288ac: mov r11, qword ptr [rbp - 0x10]
    r11 = v23190;

    // 0x1414288b3: mov rax, qword ptr [rbp - 8]
    rax = v22967;

    // 0x1414288be: mov r14, rax
    r14 = v23555;

    // 0x1414288c1: mov r13, r9
    r13 = v23557;

    // 0x1414288d4: mov rax, qword ptr [rbp - 0x20]
    rax = v23332;

    // 0x141428905: add r12, rdx
    r12 = t385;

    // 0x141428938: mov r10, r13
    r10 = v23568;

    // 0x14142896c: and r13d, r12d
    r13 = 0x0;

    // 0x141428972: mov rdx, qword ptr [rbp - 8]
    rdx = v22967;

    // 0x141428979: shr r12d, 0x18
    r12 = 0x0;

    // 0x14142897d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v23190;

    // 0x1414289ab: mov rax, qword ptr [rbp - 0x20]
    rax = v23606;

    // 0x1414289eb: mov r14d, 0xffffff
    r14 = 0xffffff;

    // 0x141428a01: mov rbx, r8
    rbx = v23931;

    // 0x141428a0b: mov r15, rcx
    r15 = v24033;

    // 0x141428a2b: mov rdi, r11
    rdi = v23927;

    // 0x141428a47: mov rax, rsi
    rax = v24081;

    // 0x141428a55: or r9, rax
    r9 = v24144;

    // 0x141428a95: mov r11, r8
    r11 = v24267;

    // 0x141428a98: shl r11, 0x2c
    r11 = 0x0;

    // 0x141428a9c: or r9, r11
    r9 = v24277;

    // 0x141428abb: sete bl
    rbx = 0x1;

    // 0x141428ad8: or r9, rax
    r9 = v24376;

    // 0x141428ae5: mov rsi, r9
    rsi = v24383;

    // 0x141428ae8: xor rsi, rax
    rsi = v24390;

    // 0x141428aef: mov rcx, rsi
    rcx = v24401;

    // 0x141428af6: mov rdx, rsi
    rdx = v24401;

    // 0x141428b11: mov rdi, r9
    rdi = v24383;

    // 0x141428b14: xor rdi, rsi
    rdi = v24441;

    // 0x141428b1b: mov rcx, rdi
    rcx = v24452;

    // 0x141428b22: mov rax, rdi
    rax = v24452;

    // 0x141428b2f: imul rax, rsi
    rax = 0x393ba369be224b2e;

    // 0x141428b4d: mov rdi, r9
    rdi = v24383;

    // 0x141428b50: xor rdi, rdx
    rdi = v24508;

    // 0x141428b57: mov rcx, rdi
    rcx = v24519;

    // 0x141428b5e: mov r8, rdi
    r8 = v24519;

    // 0x141428b6f: xor r8, rax
    r8 = 0x6027f032a63134a5;

    // 0x141428b81: or rcx, rsi
    rcx = v24501;

    // 0x141428b84: sete dl
    rdx = 0x1;

    // 0x141428b87: movabs rsi, 0x4e35916e966b2cd5
    rsi = 0x4e35916e966b2cd5;

    // 0x141428b91: xor r9, rsi
    r9 = v24591;

    // 0x141428b94: imul r9, rsi
    r9 = 0x617796741de7e939;

    // 0x141428b98: mov rcx, r9
    rcx = v24600;

    // 0x141428b9b: shr rcx, 0x3c
    rcx = 0x6;

    // 0x141428b9f: mov rdi, r9
    rdi = v24600;

    // 0x141428ba9: xor rdi, r9
    rdi = 0x617796741c623760;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t386;
    *(uint8_t*)0x7fff001fee4e = t387;
    *(uint8_t*)0x7fff001fee4d = t388;
    *(uint8_t*)0x7fff001fee4c = t389;
    *(uint8_t*)0x7fff001fee4b = t390;
    *(uint8_t*)0x7fff001fee4a = t391;
    *(uint8_t*)0x7fff001fee49 = t392;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t393;
    *(uint8_t*)0x7fff001fee76 = t394;
    *(uint8_t*)0x7fff001fee75 = t395;
    *(uint8_t*)0x7fff001fee74 = t396;
    *(uint8_t*)0x7fff001fee73 = t397;
    *(uint8_t*)0x7fff001fee72 = t398;
    *(uint8_t*)0x7fff001fee71 = t399;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t400;
    *(uint8_t*)0x7fff001fee96 = t401;
    *(uint8_t*)0x7fff001fee95 = t402;
    *(uint8_t*)0x7fff001fee94 = t403;
    *(uint8_t*)0x7fff001fee93 = t404;
    *(uint8_t*)0x7fff001fee92 = t405;
    *(uint8_t*)0x7fff001fee91 = t406;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t407;
    *(uint8_t*)0x7fff001feece = t408;
    *(uint8_t*)0x7fff001feecd = t409;
    *(uint8_t*)0x7fff001feecc = t410;
    *(uint8_t*)0x7fff001feecb = t411;
    *(uint8_t*)0x7fff001feeca = t412;
    *(uint8_t*)0x7fff001feec9 = t413;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t414;
    *(uint8_t*)0x7fff001fee26 = t415;
    *(uint8_t*)0x7fff001fee25 = t416;
    *(uint8_t*)0x7fff001fee24 = t417;
    *(uint8_t*)0x7fff001fee23 = t418;
    *(uint8_t*)0x7fff001fee22 = t419;
    *(uint8_t*)0x7fff001fee21 = t420;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t421;
    *(uint8_t*)0x7fff001fef2e = t422;
    *(uint8_t*)0x7fff001fef2d = t423;
    *(uint8_t*)0x7fff001fef2c = t424;
    *(uint8_t*)0x7fff001fef2b = t425;
    *(uint8_t*)0x7fff001fef2a = t426;
    *(uint8_t*)0x7fff001fef29 = t427;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t428;
    *(uint8_t*)0x7fff001fef3e = t429;
    *(uint8_t*)0x7fff001fef3d = t430;
    *(uint8_t*)0x7fff001fef3c = t431;
    *(uint8_t*)0x7fff001fef3b = t432;
    *(uint8_t*)0x7fff001fef3a = t433;
    *(uint8_t*)0x7fff001fef39 = t434;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t435;
    *(uint8_t*)0x7fff001fef46 = t436;
    *(uint8_t*)0x7fff001fef45 = t437;
    *(uint8_t*)0x7fff001fef44 = t438;
    *(uint8_t*)0x7fff001fef43 = t439;
    *(uint8_t*)0x7fff001fef42 = t440;
    *(uint8_t*)0x7fff001fef41 = t441;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t442;
    *(uint8_t*)0x7fff001fef66 = t443;
    *(uint8_t*)0x7fff001fef65 = t444;
    *(uint8_t*)0x7fff001fef64 = t445;
    *(uint8_t*)0x7fff001fef63 = t446;
    *(uint8_t*)0x7fff001fef62 = t447;
    *(uint8_t*)0x7fff001fef61 = t448;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t449;
    *(uint8_t*)0x7fff001fef96 = t450;
    *(uint8_t*)0x7fff001fef95 = t451;
    *(uint8_t*)0x7fff001fef94 = t452;
    *(uint8_t*)0x7fff001fef93 = t453;
    *(uint8_t*)0x7fff001fef92 = t454;
    *(uint8_t*)0x7fff001fef91 = t455;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t456;
    *(uint8_t*)0x7fff001fef9e = t457;
    *(uint8_t*)0x7fff001fef9d = t458;
    *(uint8_t*)0x7fff001fef9c = t459;
    *(uint8_t*)0x7fff001fef9b = t460;
    *(uint8_t*)0x7fff001fef9a = t461;
    *(uint8_t*)0x7fff001fef99 = t462;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t463;
    *(uint8_t*)0x7fff001fefb6 = t464;
    *(uint8_t*)0x7fff001fefb5 = t465;
    *(uint8_t*)0x7fff001fefb4 = t466;
    *(uint8_t*)0x7fff001fefb3 = t467;
    *(uint8_t*)0x7fff001fefb2 = t468;
    *(uint8_t*)0x7fff001fefb1 = t469;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14045d476: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140088945: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140088956: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14143c4f8: push rbp
    *(uint8_t*)0x7fff001fee37 = t442;
    *(uint8_t*)0x7fff001fee36 = t443;
    *(uint8_t*)0x7fff001fee35 = t444;
    *(uint8_t*)0x7fff001fee34 = t445;
    *(uint8_t*)0x7fff001fee33 = t446;
    *(uint8_t*)0x7fff001fee32 = t447;
    *(uint8_t*)0x7fff001fee31 = t448;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14143c535: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xd87ce78b39334f66;

    // 0x14143c567: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x73b3d5336cd6b84e;

    // 0x14143c59b: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2877;

    // 0x14143c5a5: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x14143c5c9: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x14143c64d: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14143c657: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14143c66a: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3182;

    // 0x14143c681: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3218;

    // 0x14143c6da: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v3322;

    // 0x14143c760: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t470;
    *(uint8_t*)0x7fff001fed96 = t471;
    *(uint8_t*)0x7fff001fed95 = t472;
    *(uint8_t*)0x7fff001fed94 = t473;
    *(uint8_t*)0x7fff001fed93 = t474;
    *(uint8_t*)0x7fff001fed92 = t475;
    *(uint8_t*)0x7fff001fed91 = t476;
    *(uint64_t*)0x7fff001fed90 = v3356;

    // 0x14143c7b0: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v3569;

    // 0x14143c7bf: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t477;
    *(uint8_t*)0x7fff001fed9e = t478;
    *(uint8_t*)0x7fff001fed9d = t479;
    *(uint8_t*)0x7fff001fed9c = t480;
    *(uint8_t*)0x7fff001fed9b = t481;
    *(uint8_t*)0x7fff001fed9a = t482;
    *(uint8_t*)0x7fff001fed99 = t483;
    *(uint64_t*)0x7fff001fed98 = v3590;

    // 0x14143c7ce: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v3611;

    // 0x14143c819: cmp r11, rax
    *(bytes<0>*)<sym> = t484;

    // 0x14143c852: and r14d, edi
    *(bytes<0>*)<sym> = t485;

    // 0x14143c858: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t486;
    *(uint8_t*)0x7fff001fee06 = t487;
    *(uint8_t*)0x7fff001fee05 = t488;
    *(uint8_t*)0x7fff001fee04 = t489;
    *(uint8_t*)0x7fff001fee03 = t490;
    *(uint8_t*)0x7fff001fee02 = t491;
    *(uint8_t*)0x7fff001fee01 = t492;
    *(uint64_t*)0x7fff001fee00 = v3770;

    // 0x14143c8f9: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3960;

    // 0x14143c918: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t493;
    *(uint8_t*)0x7fff001fedb6 = t494;
    *(uint8_t*)0x7fff001fedb5 = t495;
    *(uint8_t*)0x7fff001fedb4 = t496;
    *(uint8_t*)0x7fff001fedb3 = t497;
    *(uint8_t*)0x7fff001fedb2 = t498;
    *(uint8_t*)0x7fff001fedb1 = t499;
    *(uint64_t*)0x7fff001fedb0 = v3863;

    // 0x14143c94b: cmp r11, rcx
    *(bytes<0>*)<sym> = t500;

    // 0x14143c981: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v4125;

    // 0x14143c98f: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t501;
    *(uint8_t*)0x7fff001fedae = t502;
    *(uint8_t*)0x7fff001fedad = t503;
    *(uint8_t*)0x7fff001fedac = t504;
    *(uint8_t*)0x7fff001fedab = t505;
    *(uint8_t*)0x7fff001fedaa = t506;
    *(uint8_t*)0x7fff001feda9 = t507;
    *(uint64_t*)0x7fff001feda8 = v4154;

    // 0x14143ca83: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4426;

    // 0x14143caa2: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t508;
    *(uint8_t*)0x7fff001fedde = t509;
    *(uint8_t*)0x7fff001feddd = t510;
    *(uint8_t*)0x7fff001feddc = t511;
    *(uint8_t*)0x7fff001feddb = t512;
    *(uint8_t*)0x7fff001fedda = t513;
    *(uint8_t*)0x7fff001fedd9 = t514;
    *(uint64_t*)0x7fff001fedd8 = v4339;

    // 0x14143cac2: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4505;

    // 0x14143cacb: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t515;
    *(uint8_t*)0x7fff001fedc6 = t516;
    *(uint8_t*)0x7fff001fedc5 = t517;
    *(uint8_t*)0x7fff001fedc4 = t518;
    *(uint8_t*)0x7fff001fedc3 = t519;
    *(uint8_t*)0x7fff001fedc2 = t520;
    *(uint8_t*)0x7fff001fedc1 = t521;
    *(uint64_t*)0x7fff001fedc0 = v4518;

    // 0x14143cacf: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x14143cadb: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t522;
    *(uint8_t*)0x7fff001fedbe = t523;
    *(uint8_t*)0x7fff001fedbd = t524;
    *(uint8_t*)0x7fff001fedbc = t525;
    *(uint8_t*)0x7fff001fedbb = t526;
    *(uint8_t*)0x7fff001fedba = t527;
    *(uint8_t*)0x7fff001fedb9 = t528;
    *(uint64_t*)0x7fff001fedb8 = v4542;

    // 0x14143caed: mov qword ptr [rcx + rbx], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v4557;

    // 0x14143cb0a: cmp r13, rcx
    *(bytes<0>*)<sym> = t529;

    // 0x14143cb4f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4681;

    // 0x14143cba0: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t530;
    *(uint8_t*)0x7fff001fee2e = t531;
    *(uint8_t*)0x7fff001fee2d = t532;
    *(uint8_t*)0x7fff001fee2c = t533;
    *(uint8_t*)0x7fff001fee2b = t534;
    *(uint8_t*)0x7fff001fee2a = t535;
    *(uint8_t*)0x7fff001fee29 = t536;
    *(uint64_t*)0x7fff001fee28 = v4801;

    // 0x14143cbdc: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4856;

    // 0x14143cc4c: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v4969;

    // 0x14143cc54: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4984;

    // 0x14143cca8: mov qword ptr [r11], rsi
    *(uint8_t*)0x7fff001fee47 = t537;
    *(uint8_t*)0x7fff001fee46 = t538;
    *(uint8_t*)0x7fff001fee45 = t539;
    *(uint8_t*)0x7fff001fee44 = t540;
    *(uint8_t*)0x7fff001fee43 = t541;
    *(uint8_t*)0x7fff001fee42 = t542;
    *(uint8_t*)0x7fff001fee41 = t543;
    *(uint64_t*)0x7fff001fee40 = v5099;

    // 0x14143ccab: mov qword ptr [r11 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t544;
    *(uint8_t*)0x7fff001fee4e = t545;
    *(uint8_t*)0x7fff001fee4d = t546;
    *(uint8_t*)0x7fff001fee4c = t547;
    *(uint8_t*)0x7fff001fee4b = t548;
    *(uint8_t*)0x7fff001fee4a = t549;
    *(uint8_t*)0x7fff001fee49 = t550;
    *(uint64_t*)0x7fff001fee48 = v5089;

    // 0x14143ccd2: mov qword ptr [r11 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t551;
    *(uint8_t*)0x7fff001fee76 = t552;
    *(uint8_t*)0x7fff001fee75 = t553;
    *(uint8_t*)0x7fff001fee74 = t554;
    *(uint8_t*)0x7fff001fee73 = t555;
    *(uint8_t*)0x7fff001fee72 = t556;
    *(uint8_t*)0x7fff001fee71 = t557;
    *(uint64_t*)0x7fff001fee70 = v5160;

    // 0x14143cce7: mov qword ptr [r11 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t558;
    *(uint8_t*)0x7fff001fee8e = t559;
    *(uint8_t*)0x7fff001fee8d = t560;
    *(uint8_t*)0x7fff001fee8c = t561;
    *(uint8_t*)0x7fff001fee8b = t562;
    *(uint8_t*)0x7fff001fee8a = t563;
    *(uint8_t*)0x7fff001fee89 = t564;
    *(uint64_t*)0x7fff001fee88 = v5193;

    // 0x14143ccef: mov qword ptr [r11 + 0xa8], r15
    *(uint64_t*)0x7fff001feee8 = v5212;

    // 0x14143cd00: mov qword ptr [r11 + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v5241;

    // 0x14143cd1b: mov qword ptr [r11 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t565;
    *(uint8_t*)0x7fff001fefb6 = t566;
    *(uint8_t*)0x7fff001fefb5 = t567;
    *(uint8_t*)0x7fff001fefb4 = t568;
    *(uint8_t*)0x7fff001fefb3 = t569;
    *(uint8_t*)0x7fff001fefb2 = t570;
    *(uint8_t*)0x7fff001fefb1 = t571;
    *(uint64_t*)0x7fff001fefb0 = v5290;

    // 0x14143cd34: mov qword ptr [r11 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v5319;

    // 0x14143cd72: mov qword ptr [r11 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v5376;

    // 0x1403b7dd8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x7d;
    *(uint64_t*)0x7fff001feff8 = 0x1403b7ddc;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t572;
    *(uint8_t*)0x7fff001fee3e = t573;
    *(uint8_t*)0x7fff001fee3d = t574;
    *(uint8_t*)0x7fff001fee3c = t575;
    *(uint8_t*)0x7fff001fee3b = t576;
    *(uint8_t*)0x7fff001fee3a = t577;
    *(uint8_t*)0x7fff001fee39 = t578;
    *(uint64_t*)0x7fff001fee38 = v5477;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t579;
    *(uint8_t*)0x7fff001fee66 = t580;
    *(uint8_t*)0x7fff001fee65 = t581;
    *(uint8_t*)0x7fff001fee64 = t582;
    *(uint8_t*)0x7fff001fee63 = t583;
    *(uint8_t*)0x7fff001fee62 = t584;
    *(uint8_t*)0x7fff001fee61 = t585;
    *(uint64_t*)0x7fff001fee60 = v5483;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fee7f = t586;
    *(uint8_t*)0x7fff001fee7e = t587;
    *(uint8_t*)0x7fff001fee7d = t588;
    *(uint8_t*)0x7fff001fee7c = t589;
    *(uint8_t*)0x7fff001fee7b = t590;
    *(uint8_t*)0x7fff001fee7a = t591;
    *(uint8_t*)0x7fff001fee79 = t592;
    *(uint64_t*)0x7fff001fee78 = v5487;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t593;
    *(uint8_t*)0x7fff001fee86 = t594;
    *(uint8_t*)0x7fff001fee85 = t595;
    *(uint8_t*)0x7fff001fee84 = t596;
    *(uint8_t*)0x7fff001fee83 = t597;
    *(uint8_t*)0x7fff001fee82 = t598;
    *(uint8_t*)0x7fff001fee81 = t599;
    *(uint64_t*)0x7fff001fee80 = v5489;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t600;
    *(uint8_t*)0x7fff001feebe = t601;
    *(uint8_t*)0x7fff001feebd = t602;
    *(uint8_t*)0x7fff001feebc = t603;
    *(uint8_t*)0x7fff001feebb = t604;
    *(uint8_t*)0x7fff001feeba = t605;
    *(uint8_t*)0x7fff001feeb9 = t606;
    *(uint64_t*)0x7fff001feeb8 = v5497;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v5509;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v5763;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v5777;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v5811;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v5824;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t607;
    *(uint8_t*)0x7fff001fee1e = t608;
    *(uint8_t*)0x7fff001fee1d = t609;
    *(uint8_t*)0x7fff001fee1c = t610;
    *(uint8_t*)0x7fff001fee1b = t611;
    *(uint8_t*)0x7fff001fee1a = t612;
    *(uint8_t*)0x7fff001fee19 = t613;
    *(uint64_t*)0x7fff001fee18 = v5527;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v5886;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t614;
    *(uint8_t*)0x7fff001fef1e = t615;
    *(uint8_t*)0x7fff001fef1d = t616;
    *(uint8_t*)0x7fff001fef1c = t617;
    *(uint8_t*)0x7fff001fef1b = t618;
    *(uint8_t*)0x7fff001fef1a = t619;
    *(uint8_t*)0x7fff001fef19 = t620;
    *(uint64_t*)0x7fff001fef18 = v5507;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v5902;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t621;
    *(uint8_t*)0x7fff001fef2e = t622;
    *(uint8_t*)0x7fff001fef2d = t623;
    *(uint8_t*)0x7fff001fef2c = t624;
    *(uint8_t*)0x7fff001fef2b = t625;
    *(uint8_t*)0x7fff001fef2a = t626;
    *(uint8_t*)0x7fff001fef29 = t627;
    *(uint64_t*)0x7fff001fef28 = v5511;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t628;
    *(uint8_t*)0x7fff001fef36 = t629;
    *(uint8_t*)0x7fff001fef35 = t630;
    *(uint8_t*)0x7fff001fef34 = t631;
    *(uint8_t*)0x7fff001fef33 = t632;
    *(uint8_t*)0x7fff001fef32 = t633;
    *(uint8_t*)0x7fff001fef31 = t634;
    *(uint64_t*)0x7fff001fef30 = v5513;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v5515;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t635;
    *(uint8_t*)0x7fff001fef56 = t636;
    *(uint8_t*)0x7fff001fef55 = t637;
    *(uint8_t*)0x7fff001fef54 = t638;
    *(uint8_t*)0x7fff001fef53 = t639;
    *(uint8_t*)0x7fff001fef52 = t640;
    *(uint8_t*)0x7fff001fef51 = t641;
    *(uint64_t*)0x7fff001fef50 = v5519;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v5521;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t642;
    *(uint8_t*)0x7fff001fef86 = t643;
    *(uint8_t*)0x7fff001fef85 = t644;
    *(uint8_t*)0x7fff001fef84 = t645;
    *(uint8_t*)0x7fff001fef83 = t646;
    *(uint8_t*)0x7fff001fef82 = t647;
    *(uint8_t*)0x7fff001fef81 = t648;
    *(uint64_t*)0x7fff001fef80 = v5899;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t649;
    *(uint8_t*)0x7fff001fef8e = t650;
    *(uint8_t*)0x7fff001fef8d = t651;
    *(uint8_t*)0x7fff001fef8c = t652;
    *(uint8_t*)0x7fff001fef8b = t653;
    *(uint8_t*)0x7fff001fef8a = t654;
    *(uint8_t*)0x7fff001fef89 = t655;
    *(uint64_t*)0x7fff001fef88 = v5529;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t656;
    *(uint8_t*)0x7fff001fefa6 = t657;
    *(uint8_t*)0x7fff001fefa5 = t658;
    *(uint8_t*)0x7fff001fefa4 = t659;
    *(uint8_t*)0x7fff001fefa3 = t660;
    *(uint8_t*)0x7fff001fefa2 = t661;
    *(uint8_t*)0x7fff001fefa1 = t662;
    *(uint64_t*)0x7fff001fefa0 = v5533;

    // 0x14188b1de: mov qword ptr [r12 + 0x190], 0xffffffffffffffd8
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffffd8;

    // 0x14188b1f1: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v6202;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v6224;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t663;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v5590;
    *(uint8_t*)0x7fff001fee1e = v5591;
    *(uint8_t*)0x7fff001fee1d = v5592;
    *(uint8_t*)0x7fff001fee1c = v5593;
    *(uint8_t*)0x7fff001fee1b = v5594;
    *(uint8_t*)0x7fff001fee1a = v5595;
    *(uint8_t*)0x7fff001fee19 = v5596;
    *(uint8_t*)0x7fff001fee17 = v5571;
    *(uint8_t*)0x7fff001fee16 = v5572;
    *(uint8_t*)0x7fff001fee15 = v5573;
    *(uint8_t*)0x7fff001fee14 = v5574;
    *(uint8_t*)0x7fff001fee13 = v5575;
    *(uint8_t*)0x7fff001fee12 = v5576;
    *(uint8_t*)0x7fff001fee11 = v5577;
    *(uint128_t*)0x7fff001fee10 = v6257;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t664;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = v5620;
    *(uint8_t*)0x7fff001fee3e = v5621;
    *(uint8_t*)0x7fff001fee3d = v5622;
    *(uint8_t*)0x7fff001fee3c = v5623;
    *(uint8_t*)0x7fff001fee3b = v5624;
    *(uint8_t*)0x7fff001fee3a = v5625;
    *(uint8_t*)0x7fff001fee39 = v5626;
    *(uint8_t*)0x7fff001fee37 = v5601;
    *(uint8_t*)0x7fff001fee36 = v5602;
    *(uint8_t*)0x7fff001fee35 = v5603;
    *(uint8_t*)0x7fff001fee34 = v5604;
    *(uint8_t*)0x7fff001fee33 = v5605;
    *(uint8_t*)0x7fff001fee32 = v5606;
    *(uint8_t*)0x7fff001fee31 = v5607;
    *(uint128_t*)0x7fff001fee30 = v6334;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t665;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = v5661;
    *(uint8_t*)0x7fff001fee5e = v5662;
    *(uint8_t*)0x7fff001fee5d = v5663;
    *(uint8_t*)0x7fff001fee5c = v5664;
    *(uint8_t*)0x7fff001fee5b = v5665;
    *(uint8_t*)0x7fff001fee5a = v5666;
    *(uint8_t*)0x7fff001fee59 = v5667;
    *(uint8_t*)0x7fff001fee57 = v5650;
    *(uint8_t*)0x7fff001fee56 = v5651;
    *(uint8_t*)0x7fff001fee55 = v5652;
    *(uint8_t*)0x7fff001fee54 = v5653;
    *(uint8_t*)0x7fff001fee53 = v5654;
    *(uint8_t*)0x7fff001fee52 = v5655;
    *(uint8_t*)0x7fff001fee51 = v5656;
    *(uint128_t*)0x7fff001fee50 = v6411;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t666;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v5767;
    *(uint8_t*)0x7fff001fee9e = v5768;
    *(uint8_t*)0x7fff001fee9d = v5769;
    *(uint8_t*)0x7fff001fee9c = v5770;
    *(uint8_t*)0x7fff001fee9b = v5771;
    *(uint8_t*)0x7fff001fee9a = v5772;
    *(uint8_t*)0x7fff001fee99 = v5773;
    *(uint8_t*)0x7fff001fee97 = v5729;
    *(uint8_t*)0x7fff001fee96 = v5730;
    *(uint8_t*)0x7fff001fee95 = v5731;
    *(uint8_t*)0x7fff001fee94 = v5732;
    *(uint8_t*)0x7fff001fee93 = v5733;
    *(uint8_t*)0x7fff001fee92 = v5734;
    *(uint8_t*)0x7fff001fee91 = v5735;
    *(uint128_t*)0x7fff001fee90 = v6564;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feeb0 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feec0 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t667;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = v5957;
    *(uint8_t*)0x7fff001feefe = v5958;
    *(uint8_t*)0x7fff001feefd = v5959;
    *(uint8_t*)0x7fff001feefc = v5960;
    *(uint8_t*)0x7fff001feefb = v5961;
    *(uint8_t*)0x7fff001feefa = v5962;
    *(uint8_t*)0x7fff001feef9 = v5963;
    *(uint8_t*)0x7fff001feef7 = v5946;
    *(uint8_t*)0x7fff001feef6 = v5947;
    *(uint8_t*)0x7fff001feef5 = v5948;
    *(uint8_t*)0x7fff001feef4 = v5949;
    *(uint8_t*)0x7fff001feef3 = v5950;
    *(uint8_t*)0x7fff001feef2 = v5951;
    *(uint8_t*)0x7fff001feef1 = v5952;
    *(uint128_t*)0x7fff001feef0 = v6793;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t668;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = v5979;
    *(uint8_t*)0x7fff001fef0e = v5980;
    *(uint8_t*)0x7fff001fef0d = v5981;
    *(uint8_t*)0x7fff001fef0c = v5982;
    *(uint8_t*)0x7fff001fef0b = v5983;
    *(uint8_t*)0x7fff001fef0a = v5984;
    *(uint8_t*)0x7fff001fef09 = v5985;
    *(uint8_t*)0x7fff001fef07 = v5968;
    *(uint8_t*)0x7fff001fef06 = v5969;
    *(uint8_t*)0x7fff001fef05 = v5970;
    *(uint8_t*)0x7fff001fef04 = v5971;
    *(uint8_t*)0x7fff001fef03 = v5972;
    *(uint8_t*)0x7fff001fef02 = v5973;
    *(uint8_t*)0x7fff001fef01 = v5974;
    *(uint128_t*)0x7fff001fef00 = v6832;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t669;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = v6020;
    *(uint8_t*)0x7fff001fef2e = v6021;
    *(uint8_t*)0x7fff001fef2d = v6022;
    *(uint8_t*)0x7fff001fef2c = v6023;
    *(uint8_t*)0x7fff001fef2b = v6024;
    *(uint8_t*)0x7fff001fef2a = v6025;
    *(uint8_t*)0x7fff001fef29 = v6026;
    *(uint8_t*)0x7fff001fef27 = v6001;
    *(uint8_t*)0x7fff001fef26 = v6002;
    *(uint8_t*)0x7fff001fef25 = v6003;
    *(uint8_t*)0x7fff001fef24 = v6004;
    *(uint8_t*)0x7fff001fef23 = v6005;
    *(uint8_t*)0x7fff001fef22 = v6006;
    *(uint8_t*)0x7fff001fef21 = v6007;
    *(uint128_t*)0x7fff001fef20 = v6909;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t670;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef5f = v6080;
    *(uint8_t*)0x7fff001fef5e = v6081;
    *(uint8_t*)0x7fff001fef5d = v6082;
    *(uint8_t*)0x7fff001fef5c = v6083;
    *(uint8_t*)0x7fff001fef5b = v6084;
    *(uint8_t*)0x7fff001fef5a = v6085;
    *(uint8_t*)0x7fff001fef59 = v6086;
    *(uint8_t*)0x7fff001fef57 = v6061;
    *(uint8_t*)0x7fff001fef56 = v6062;
    *(uint8_t*)0x7fff001fef55 = v6063;
    *(uint8_t*)0x7fff001fef54 = v6064;
    *(uint8_t*)0x7fff001fef53 = v6065;
    *(uint8_t*)0x7fff001fef52 = v6066;
    *(uint8_t*)0x7fff001fef51 = v6067;
    *(uint128_t*)0x7fff001fef50 = v7024;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t671;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef6f = v6110;
    *(uint8_t*)0x7fff001fef6e = v6111;
    *(uint8_t*)0x7fff001fef6d = v6112;
    *(uint8_t*)0x7fff001fef6c = v6113;
    *(uint8_t*)0x7fff001fef6b = v6114;
    *(uint8_t*)0x7fff001fef6a = v6115;
    *(uint8_t*)0x7fff001fef69 = v6116;
    *(uint8_t*)0x7fff001fef67 = v6091;
    *(uint8_t*)0x7fff001fef66 = v6092;
    *(uint8_t*)0x7fff001fef65 = v6093;
    *(uint8_t*)0x7fff001fef64 = v6094;
    *(uint8_t*)0x7fff001fef63 = v6095;
    *(uint8_t*)0x7fff001fef62 = v6096;
    *(uint8_t*)0x7fff001fef61 = v6097;
    *(uint128_t*)0x7fff001fef60 = v7063;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t672;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef7f = v6121;
    *(uint8_t*)0x7fff001fef7e = v6122;
    *(uint8_t*)0x7fff001fef7d = v6123;
    *(uint8_t*)0x7fff001fef7c = v6124;
    *(uint8_t*)0x7fff001fef7b = v6125;
    *(uint8_t*)0x7fff001fef7a = v6126;
    *(uint8_t*)0x7fff001fef79 = v6127;
    *(uint8_t*)0x7fff001fef77 = v6102;
    *(uint8_t*)0x7fff001fef76 = v6103;
    *(uint8_t*)0x7fff001fef75 = v6104;
    *(uint8_t*)0x7fff001fef74 = v6105;
    *(uint8_t*)0x7fff001fef73 = v6106;
    *(uint8_t*)0x7fff001fef72 = v6107;
    *(uint8_t*)0x7fff001fef71 = v6108;
    *(uint128_t*)0x7fff001fef70 = v7102;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141abc163: mov qword ptr [rcx + 0x373f55], rdx
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v7240;

    // 0x141abc16e: mov qword ptr [r12 + 0xa0], rax
    *(uint64_t*)0x7fff001feeb0 = v7264;

    // 0x1401ade1a: push rbp
    *(uint8_t*)0x7fff001fee07 = t635;
    *(uint8_t*)0x7fff001fee06 = t636;
    *(uint8_t*)0x7fff001fee05 = t637;
    *(uint8_t*)0x7fff001fee04 = t638;
    *(uint8_t*)0x7fff001fee03 = t639;
    *(uint8_t*)0x7fff001fee02 = t640;
    *(uint8_t*)0x7fff001fee01 = t641;
    *(uint64_t*)0x7fff001fee00 = v5519;

    // 0x1401ade1e: push rax
    *(uint64_t*)0x7fff001fedf8 = v7264;

    // 0x1401ade4d: mov byte ptr [rdi + rsi], r8b
    *(uint8_t*)0x7fff001ff039 = 0x0;

    // 0x1401ade7e: cmp rdi, 5
    *(bytes<0>*)<sym> = 0xfffffffffffffffb;

    // 0x1401ade9c: mov qword ptr [r12 + 0x28], r9
    *(uint8_t*)0x7fff001fee3f = t673;
    *(uint8_t*)0x7fff001fee3e = t674;
    *(uint8_t*)0x7fff001fee3d = t675;
    *(uint8_t*)0x7fff001fee3c = t676;
    *(uint8_t*)0x7fff001fee3b = t677;
    *(uint8_t*)0x7fff001fee3a = t678;
    *(uint8_t*)0x7fff001fee39 = t679;
    *(uint64_t*)0x7fff001fee38 = v7412;

    // 0x1401adea1: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001feef8 = v7380;

    // 0x1401adeb5: mov qword ptr [r12 + 0x198], r10
    *(uint64_t*)0x7fff001fefa8 = v7382;

    // 0x1401ade1a: push rbp
    *(uint8_t*)0x7fff001fee07 = t680;
    *(uint8_t*)0x7fff001fee06 = t681;
    *(uint8_t*)0x7fff001fee05 = t682;
    *(uint8_t*)0x7fff001fee04 = t683;
    *(uint8_t*)0x7fff001fee03 = t684;
    *(uint8_t*)0x7fff001fee02 = t685;
    *(uint8_t*)0x7fff001fee01 = t686;
    *(uint64_t*)0x7fff001fee00 = v7479;

    // 0x1401ade1e: push rax
    *(uint64_t*)0x7fff001fedf8 = v7469;

    // 0x1401ade4d: mov byte ptr [rdi + rsi], r8b
    *(uint8_t*)0x7fff001ff03a = 0x0;

    // 0x1401ade7e: cmp rdi, 5
    *(bytes<0>*)<sym> = 0xfffffffffffffffc;

    // 0x1401ade9c: mov qword ptr [r12 + 0x28], r9
    *(uint8_t*)0x7fff001fee3f = t687;
    *(uint8_t*)0x7fff001fee3e = t688;
    *(uint8_t*)0x7fff001fee3d = t689;
    *(uint8_t*)0x7fff001fee3c = t690;
    *(uint8_t*)0x7fff001fee3b = t691;
    *(uint8_t*)0x7fff001fee3a = t692;
    *(uint8_t*)0x7fff001fee39 = t693;
    *(uint64_t*)0x7fff001fee38 = v7592;

    // 0x1401adea1: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001feef8 = v7560;

    // 0x1401adeb5: mov qword ptr [r12 + 0x198], r10
    *(uint64_t*)0x7fff001fefa8 = v7562;

    // 0x1401ade1a: push rbp
    *(uint8_t*)0x7fff001fee07 = t694;
    *(uint8_t*)0x7fff001fee06 = t695;
    *(uint8_t*)0x7fff001fee05 = t696;
    *(uint8_t*)0x7fff001fee04 = t697;
    *(uint8_t*)0x7fff001fee03 = t698;
    *(uint8_t*)0x7fff001fee02 = t699;
    *(uint8_t*)0x7fff001fee01 = t700;
    *(uint64_t*)0x7fff001fee00 = v7659;

    // 0x1401ade1e: push rax
    *(uint64_t*)0x7fff001fedf8 = v7649;

    // 0x1401ade4d: mov byte ptr [rdi + rsi], r8b
    *(uint8_t*)0x7fff001ff03b = 0x0;

    // 0x1401ade7e: cmp rdi, 5
    *(bytes<0>*)<sym> = 0xfffffffffffffffd;

    // 0x1401ade9c: mov qword ptr [r12 + 0x28], r9
    *(uint8_t*)0x7fff001fee3f = t701;
    *(uint8_t*)0x7fff001fee3e = t702;
    *(uint8_t*)0x7fff001fee3d = t703;
    *(uint8_t*)0x7fff001fee3c = t704;
    *(uint8_t*)0x7fff001fee3b = t705;
    *(uint8_t*)0x7fff001fee3a = t706;
    *(uint8_t*)0x7fff001fee39 = t707;
    *(uint64_t*)0x7fff001fee38 = v7772;

    // 0x1401adea1: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001feef8 = v7740;

    // 0x1401adeb5: mov qword ptr [r12 + 0x198], r10
    *(uint64_t*)0x7fff001fefa8 = v7742;

    // 0x1401ade1a: push rbp
    *(uint8_t*)0x7fff001fee07 = t708;
    *(uint8_t*)0x7fff001fee06 = t709;
    *(uint8_t*)0x7fff001fee05 = t710;
    *(uint8_t*)0x7fff001fee04 = t711;
    *(uint8_t*)0x7fff001fee03 = t712;
    *(uint8_t*)0x7fff001fee02 = t713;
    *(uint8_t*)0x7fff001fee01 = t714;
    *(uint64_t*)0x7fff001fee00 = v7839;

    // 0x1401ade1e: push rax
    *(uint64_t*)0x7fff001fedf8 = v7829;

    // 0x1401ade4d: mov byte ptr [rdi + rsi], r8b
    *(uint8_t*)0x7fff001ff03c = 0x0;

    // 0x1401ade7e: cmp rdi, 5
    *(bytes<0>*)<sym> = 0xfffffffffffffffe;

    // 0x1401ade9c: mov qword ptr [r12 + 0x28], r9
    *(uint8_t*)0x7fff001fee3f = t715;
    *(uint8_t*)0x7fff001fee3e = t716;
    *(uint8_t*)0x7fff001fee3d = t717;
    *(uint8_t*)0x7fff001fee3c = t718;
    *(uint8_t*)0x7fff001fee3b = t719;
    *(uint8_t*)0x7fff001fee3a = t720;
    *(uint8_t*)0x7fff001fee39 = t721;
    *(uint64_t*)0x7fff001fee38 = v7952;

    // 0x1401adea1: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001feef8 = v7920;

    // 0x1401adeb5: mov qword ptr [r12 + 0x198], r10
    *(uint64_t*)0x7fff001fefa8 = v7922;

    // 0x1401ade1a: push rbp
    *(uint8_t*)0x7fff001fee07 = t722;
    *(uint8_t*)0x7fff001fee06 = t723;
    *(uint8_t*)0x7fff001fee05 = t724;
    *(uint8_t*)0x7fff001fee04 = t725;
    *(uint8_t*)0x7fff001fee03 = t726;
    *(uint8_t*)0x7fff001fee02 = t727;
    *(uint8_t*)0x7fff001fee01 = t728;
    *(uint64_t*)0x7fff001fee00 = v8019;

    // 0x1401ade1e: push rax
    *(uint64_t*)0x7fff001fedf8 = v8009;

    // 0x1401ade4d: mov byte ptr [rdi + rsi], r8b
    *(uint8_t*)0x7fff001ff03d = 0x0;

    // 0x1401ade7e: cmp rdi, 5
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1401ade9c: mov qword ptr [r12 + 0x28], r9
    *(uint8_t*)0x7fff001fee3f = t729;
    *(uint8_t*)0x7fff001fee3e = t730;
    *(uint8_t*)0x7fff001fee3d = t731;
    *(uint8_t*)0x7fff001fee3c = t732;
    *(uint8_t*)0x7fff001fee3b = t733;
    *(uint8_t*)0x7fff001fee3a = t734;
    *(uint8_t*)0x7fff001fee39 = t735;
    *(uint64_t*)0x7fff001fee38 = v8132;

    // 0x1401adea1: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001feef8 = v8100;

    // 0x1401adeb5: mov qword ptr [r12 + 0x198], r10
    *(uint64_t*)0x7fff001fefa8 = v8102;

    // 0x1401ade1a: push rbp
    *(uint8_t*)0x7fff001fee07 = t736;
    *(uint8_t*)0x7fff001fee06 = t737;
    *(uint8_t*)0x7fff001fee05 = t738;
    *(uint8_t*)0x7fff001fee04 = t739;
    *(uint8_t*)0x7fff001fee03 = t740;
    *(uint8_t*)0x7fff001fee02 = t741;
    *(uint8_t*)0x7fff001fee01 = t742;
    *(uint64_t*)0x7fff001fee00 = v8199;

    // 0x1401ade1e: push rax
    *(uint64_t*)0x7fff001fedf8 = v8189;

    // 0x1401ade4d: mov byte ptr [rdi + rsi], r8b
    *(uint8_t*)0x7fff001ff03e = 0x0;

    // 0x1401ade7e: cmp rdi, 5
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401ade8a: mov byte ptr [rsi], 1
    *(uint8_t*)0x7fff001ff03f = 0x1;

    // 0x1401ade95: mov qword ptr [rdx], 0
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = 0x0;

    // 0x1401ade9c: mov qword ptr [r12 + 0x28], r9
    *(uint8_t*)0x7fff001fee3f = t743;
    *(uint8_t*)0x7fff001fee3e = t744;
    *(uint8_t*)0x7fff001fee3d = t745;
    *(uint8_t*)0x7fff001fee3c = t746;
    *(uint8_t*)0x7fff001fee3b = t747;
    *(uint8_t*)0x7fff001fee3a = t748;
    *(uint8_t*)0x7fff001fee39 = t749;
    *(uint64_t*)0x7fff001fee38 = v8312;

    // 0x1401adea1: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001feef8 = v8280;

    // 0x1401adea9: mov qword ptr [r12 + 0x190], 0x28
    *(uint64_t*)0x7fff001fefa0 = 0x28;

    // 0x1401adeb5: mov qword ptr [r12 + 0x198], r10
    *(uint64_t*)0x7fff001fefa8 = v8282;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v8383;

    // 0x14038efe2: movups xmmword ptr [rdx + rcx], xmm0
    *(uint128_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = v6121;
    *(uint8_t*)0x7fff001fefa6 = v6122;
    *(uint8_t*)0x7fff001fefa5 = v6123;
    *(uint8_t*)0x7fff001fefa4 = v6124;
    *(uint8_t*)0x7fff001fefa3 = v6125;
    *(uint8_t*)0x7fff001fefa2 = v6126;
    *(uint8_t*)0x7fff001fefa1 = v6127;
    *(uint8_t*)0x7fff001fef9f = v6102;
    *(uint8_t*)0x7fff001fef9e = v6103;
    *(uint8_t*)0x7fff001fef9d = v6104;
    *(uint8_t*)0x7fff001fef9c = v6105;
    *(uint8_t*)0x7fff001fef9b = v6106;
    *(uint8_t*)0x7fff001fef9a = v6107;
    *(uint8_t*)0x7fff001fef99 = v6108;
    *(uint128_t*)0x7fff001fef98 = v7102;
    *(uint8_t*)0x7fff001fef97 = v6110;
    *(uint8_t*)0x7fff001fef96 = v6111;
    *(uint8_t*)0x7fff001fef95 = v6112;
    *(uint8_t*)0x7fff001fef94 = v6113;
    *(uint8_t*)0x7fff001fef93 = v6114;
    *(uint8_t*)0x7fff001fef92 = v6115;
    *(uint8_t*)0x7fff001fef91 = v6116;
    *(uint8_t*)0x7fff001fef8f = v6091;
    *(uint8_t*)0x7fff001fef8e = v6092;
    *(uint8_t*)0x7fff001fef8d = v6093;
    *(uint8_t*)0x7fff001fef8c = v6094;
    *(uint8_t*)0x7fff001fef8b = v6095;
    *(uint8_t*)0x7fff001fef8a = v6096;
    *(uint8_t*)0x7fff001fef89 = v6097;
    *(uint128_t*)0x7fff001fef88 = v7063;
    *(uint8_t*)0x7fff001fef87 = v6080;
    *(uint8_t*)0x7fff001fef86 = v6081;
    *(uint8_t*)0x7fff001fef85 = v6082;
    *(uint8_t*)0x7fff001fef84 = v6083;
    *(uint8_t*)0x7fff001fef83 = v6084;
    *(uint8_t*)0x7fff001fef82 = v6085;
    *(uint8_t*)0x7fff001fef81 = v6086;
    *(uint8_t*)0x7fff001fef7f = v6061;
    *(uint8_t*)0x7fff001fef7e = v6062;
    *(uint8_t*)0x7fff001fef7d = v6063;
    *(uint8_t*)0x7fff001fef7c = v6064;
    *(uint8_t*)0x7fff001fef7b = v6065;
    *(uint8_t*)0x7fff001fef7a = v6066;
    *(uint8_t*)0x7fff001fef79 = v6067;
    *(uint128_t*)0x7fff001fef78 = v7024;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = v6020;
    *(uint8_t*)0x7fff001fef56 = v6021;
    *(uint8_t*)0x7fff001fef55 = v6022;
    *(uint8_t*)0x7fff001fef54 = v6023;
    *(uint8_t*)0x7fff001fef53 = v6024;
    *(uint8_t*)0x7fff001fef52 = v6025;
    *(uint8_t*)0x7fff001fef51 = v6026;
    *(uint8_t*)0x7fff001fef4f = v6001;
    *(uint8_t*)0x7fff001fef4e = v6002;
    *(uint8_t*)0x7fff001fef4d = v6003;
    *(uint8_t*)0x7fff001fef4c = v6004;
    *(uint8_t*)0x7fff001fef4b = v6005;
    *(uint8_t*)0x7fff001fef4a = v6006;
    *(uint8_t*)0x7fff001fef49 = v6007;
    *(uint128_t*)0x7fff001fef48 = v6909;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = v5979;
    *(uint8_t*)0x7fff001fef36 = v5980;
    *(uint8_t*)0x7fff001fef35 = v5981;
    *(uint8_t*)0x7fff001fef34 = v5982;
    *(uint8_t*)0x7fff001fef33 = v5983;
    *(uint8_t*)0x7fff001fef32 = v5984;
    *(uint8_t*)0x7fff001fef31 = v5985;
    *(uint8_t*)0x7fff001fef2f = v5968;
    *(uint8_t*)0x7fff001fef2e = v5969;
    *(uint8_t*)0x7fff001fef2d = v5970;
    *(uint8_t*)0x7fff001fef2c = v5971;
    *(uint8_t*)0x7fff001fef2b = v5972;
    *(uint8_t*)0x7fff001fef2a = v5973;
    *(uint8_t*)0x7fff001fef29 = v5974;
    *(uint128_t*)0x7fff001fef28 = v6832;

    // 0x14038efdd: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t750;

    // 0x14038efe2: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v8337;
    *(uint8_t*)0x7fff001fef26 = v8338;
    *(uint8_t*)0x7fff001fef25 = v8339;
    *(uint8_t*)0x7fff001fef24 = v8340;
    *(uint8_t*)0x7fff001fef23 = v8341;
    *(uint8_t*)0x7fff001fef22 = v8342;
    *(uint8_t*)0x7fff001fef21 = v8343;
    *(uint8_t*)0x7fff001fef1f = v6805;
    *(uint8_t*)0x7fff001fef1e = v6806;
    *(uint8_t*)0x7fff001fef1d = v6807;
    *(uint8_t*)0x7fff001fef1c = v6808;
    *(uint8_t*)0x7fff001fef1b = v6809;
    *(uint8_t*)0x7fff001fef1a = v6810;
    *(uint8_t*)0x7fff001fef19 = v6811;
    *(uint128_t*)0x7fff001fef18 = v8709;
    *(uint128_t*)0x7fff001feef8 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x140003dc30000000000000000;
    *(uint128_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = v5767;
    *(uint8_t*)0x7fff001feec6 = v5768;
    *(uint8_t*)0x7fff001feec5 = v5769;
    *(uint8_t*)0x7fff001feec4 = v5770;
    *(uint8_t*)0x7fff001feec3 = v5771;
    *(uint8_t*)0x7fff001feec2 = v5772;
    *(uint8_t*)0x7fff001feec1 = v5773;
    *(uint8_t*)0x7fff001feebf = v5729;
    *(uint8_t*)0x7fff001feebe = v5730;
    *(uint8_t*)0x7fff001feebd = v5731;
    *(uint8_t*)0x7fff001feebc = v5732;
    *(uint8_t*)0x7fff001feebb = v5733;
    *(uint8_t*)0x7fff001feeba = v5734;
    *(uint8_t*)0x7fff001feeb9 = v5735;
    *(uint128_t*)0x7fff001feeb8 = v6564;
    *(uint128_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = v5661;
    *(uint8_t*)0x7fff001fee86 = v5662;
    *(uint8_t*)0x7fff001fee85 = v5663;
    *(uint8_t*)0x7fff001fee84 = v5664;
    *(uint8_t*)0x7fff001fee83 = v5665;
    *(uint8_t*)0x7fff001fee82 = v5666;
    *(uint8_t*)0x7fff001fee81 = v5667;
    *(uint8_t*)0x7fff001fee7f = v5650;
    *(uint8_t*)0x7fff001fee7e = v5651;
    *(uint8_t*)0x7fff001fee7d = v5652;
    *(uint8_t*)0x7fff001fee7c = v5653;
    *(uint8_t*)0x7fff001fee7b = v5654;
    *(uint8_t*)0x7fff001fee7a = v5655;
    *(uint8_t*)0x7fff001fee79 = v5656;
    *(uint128_t*)0x7fff001fee78 = v6411;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038efdd: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t751;

    // 0x14038efe2: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee67 = v8326;
    *(uint8_t*)0x7fff001fee66 = v8327;
    *(uint8_t*)0x7fff001fee65 = v8328;
    *(uint8_t*)0x7fff001fee64 = v8329;
    *(uint8_t*)0x7fff001fee63 = v8330;
    *(uint8_t*)0x7fff001fee62 = v8331;
    *(uint8_t*)0x7fff001fee61 = v8332;
    *(uint8_t*)0x7fff001fee5f = v6346;
    *(uint8_t*)0x7fff001fee5e = v6347;
    *(uint8_t*)0x7fff001fee5d = v6348;
    *(uint8_t*)0x7fff001fee5c = v6349;
    *(uint8_t*)0x7fff001fee5b = v6350;
    *(uint8_t*)0x7fff001fee5a = v6351;
    *(uint8_t*)0x7fff001fee59 = v6352;
    *(uint128_t*)0x7fff001fee58 = v9070;
    *(uint128_t*)0x7fff001fee48 = 0x0;
    *(uint8_t*)0x7fff001fee47 = v5590;
    *(uint8_t*)0x7fff001fee46 = v5591;
    *(uint8_t*)0x7fff001fee45 = v5592;
    *(uint8_t*)0x7fff001fee44 = v5593;
    *(uint8_t*)0x7fff001fee43 = v5594;
    *(uint8_t*)0x7fff001fee42 = v5595;
    *(uint8_t*)0x7fff001fee41 = v5596;
    *(uint8_t*)0x7fff001fee3f = v5571;
    *(uint8_t*)0x7fff001fee3e = v5572;
    *(uint8_t*)0x7fff001fee3d = v5573;
    *(uint8_t*)0x7fff001fee3c = v5574;
    *(uint8_t*)0x7fff001fee3b = v5575;
    *(uint8_t*)0x7fff001fee3a = v5576;
    *(uint8_t*)0x7fff001fee39 = v5577;
    *(uint128_t*)0x7fff001fee38 = v6257;

    // 0x1403b7de4: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x7d;
    *(uint64_t*)0x7fff001fee38 = 0x1403b7de9;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t752;
    *(uint8_t*)0x7fff001fee4e = t753;
    *(uint8_t*)0x7fff001fee4d = t754;
    *(uint8_t*)0x7fff001fee4c = t755;
    *(uint8_t*)0x7fff001fee4b = t756;
    *(uint8_t*)0x7fff001fee4a = t757;
    *(uint8_t*)0x7fff001fee49 = t758;
    *(uint64_t*)0x7fff001fee48 = v9206;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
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
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t759;
    *(uint8_t*)0x7fff001fee76 = t760;
    *(uint8_t*)0x7fff001fee75 = t761;
    *(uint8_t*)0x7fff001fee74 = t762;
    *(uint8_t*)0x7fff001fee73 = t763;
    *(uint8_t*)0x7fff001fee72 = t764;
    *(uint8_t*)0x7fff001fee71 = t765;
    *(uint64_t*)0x7fff001fee70 = v9212;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = t766;
    *(uint8_t*)0x7fff001fee8e = t767;
    *(uint8_t*)0x7fff001fee8d = t768;
    *(uint8_t*)0x7fff001fee8c = t769;
    *(uint8_t*)0x7fff001fee8b = t770;
    *(uint8_t*)0x7fff001fee8a = t771;
    *(uint8_t*)0x7fff001fee89 = t772;
    *(uint64_t*)0x7fff001fee88 = v9216;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t773;
    *(uint8_t*)0x7fff001fee96 = t774;
    *(uint8_t*)0x7fff001fee95 = t775;
    *(uint8_t*)0x7fff001fee94 = t776;
    *(uint8_t*)0x7fff001fee93 = t777;
    *(uint8_t*)0x7fff001fee92 = t778;
    *(uint8_t*)0x7fff001fee91 = t779;
    *(uint64_t*)0x7fff001fee90 = v9218;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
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
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t780;
    *(uint8_t*)0x7fff001feece = t781;
    *(uint8_t*)0x7fff001feecd = t782;
    *(uint8_t*)0x7fff001feecc = t783;
    *(uint8_t*)0x7fff001feecb = t784;
    *(uint8_t*)0x7fff001feeca = t785;
    *(uint8_t*)0x7fff001feec9 = t786;
    *(uint64_t*)0x7fff001feec8 = v9226;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v9238;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v9481;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v9495;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9529;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v9542;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t787;
    *(uint8_t*)0x7fff001fee26 = t788;
    *(uint8_t*)0x7fff001fee25 = t789;
    *(uint8_t*)0x7fff001fee24 = t790;
    *(uint8_t*)0x7fff001fee23 = t791;
    *(uint8_t*)0x7fff001fee22 = t792;
    *(uint8_t*)0x7fff001fee21 = t793;
    *(uint64_t*)0x7fff001fee20 = v9256;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v9604;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t794;
    *(uint8_t*)0x7fff001fef2e = t795;
    *(uint8_t*)0x7fff001fef2d = t796;
    *(uint8_t*)0x7fff001fef2c = t797;
    *(uint8_t*)0x7fff001fef2b = t798;
    *(uint8_t*)0x7fff001fef2a = t799;
    *(uint8_t*)0x7fff001fef29 = t800;
    *(uint64_t*)0x7fff001fef28 = v9236;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v9620;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t801;
    *(uint8_t*)0x7fff001fef3e = t802;
    *(uint8_t*)0x7fff001fef3d = t803;
    *(uint8_t*)0x7fff001fef3c = t804;
    *(uint8_t*)0x7fff001fef3b = t805;
    *(uint8_t*)0x7fff001fef3a = t806;
    *(uint8_t*)0x7fff001fef39 = t807;
    *(uint64_t*)0x7fff001fef38 = v9240;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t808;
    *(uint8_t*)0x7fff001fef46 = t809;
    *(uint8_t*)0x7fff001fef45 = t810;
    *(uint8_t*)0x7fff001fef44 = t811;
    *(uint8_t*)0x7fff001fef43 = t812;
    *(uint8_t*)0x7fff001fef42 = t813;
    *(uint8_t*)0x7fff001fef41 = t814;
    *(uint64_t*)0x7fff001fef40 = v9242;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v9244;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t815;
    *(uint8_t*)0x7fff001fef66 = t816;
    *(uint8_t*)0x7fff001fef65 = t817;
    *(uint8_t*)0x7fff001fef64 = t818;
    *(uint8_t*)0x7fff001fef63 = t819;
    *(uint8_t*)0x7fff001fef62 = t820;
    *(uint8_t*)0x7fff001fef61 = t821;
    *(uint64_t*)0x7fff001fef60 = v9248;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9250;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t822;
    *(uint8_t*)0x7fff001fef96 = t823;
    *(uint8_t*)0x7fff001fef95 = t824;
    *(uint8_t*)0x7fff001fef94 = t825;
    *(uint8_t*)0x7fff001fef93 = t826;
    *(uint8_t*)0x7fff001fef92 = t827;
    *(uint8_t*)0x7fff001fef91 = t828;
    *(uint64_t*)0x7fff001fef90 = v9617;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t829;
    *(uint8_t*)0x7fff001fef9e = t830;
    *(uint8_t*)0x7fff001fef9d = t831;
    *(uint8_t*)0x7fff001fef9c = t832;
    *(uint8_t*)0x7fff001fef9b = t833;
    *(uint8_t*)0x7fff001fef9a = t834;
    *(uint8_t*)0x7fff001fef99 = t835;
    *(uint64_t*)0x7fff001fef98 = v9258;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t836;
    *(uint8_t*)0x7fff001fefb6 = t837;
    *(uint8_t*)0x7fff001fefb5 = t838;
    *(uint8_t*)0x7fff001fefb4 = t839;
    *(uint8_t*)0x7fff001fefb3 = t840;
    *(uint8_t*)0x7fff001fefb2 = t841;
    *(uint8_t*)0x7fff001fefb1 = t842;
    *(uint64_t*)0x7fff001fefb0 = v9262;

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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403b7df3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9891;

    // 0x142146d67: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9924;

    // 0x142146d78: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9945;

    // 0x141630639: push rbp
    *(uint8_t*)0x7fff001fee37 = t815;
    *(uint8_t*)0x7fff001fee36 = t816;
    *(uint8_t*)0x7fff001fee35 = t817;
    *(uint8_t*)0x7fff001fee34 = t818;
    *(uint8_t*)0x7fff001fee33 = t819;
    *(uint8_t*)0x7fff001fee32 = t820;
    *(uint8_t*)0x7fff001fee31 = t821;
    *(uint64_t*)0x7fff001fee30 = v9248;

    // 0x141630648: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v10006;

    // 0x141630654: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t843;
    *(uint8_t*)0x7fff001fecfe = t844;
    *(uint8_t*)0x7fff001fecfd = t845;
    *(uint8_t*)0x7fff001fecfc = t846;
    *(uint8_t*)0x7fff001fecfb = t847;
    *(uint8_t*)0x7fff001fecfa = t848;
    *(uint8_t*)0x7fff001fecf9 = t849;
    *(uint64_t*)0x7fff001fecf8 = v10019;

    // 0x141630660: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t850;
    *(uint8_t*)0x7fff001fed1e = t851;
    *(uint8_t*)0x7fff001fed1d = t852;
    *(uint8_t*)0x7fff001fed1c = t853;
    *(uint8_t*)0x7fff001fed1b = t854;
    *(uint8_t*)0x7fff001fed1a = t855;
    *(uint8_t*)0x7fff001fed19 = t856;
    *(uint64_t*)0x7fff001fed18 = v10032;

    // 0x14163068d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1d5a1dae9f9fc6a8;

    // 0x141630694: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v10075;

    // 0x1416306a5: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v10090;

    // 0x1416306cc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xeff82477a8441800;

    // 0x1416306d6: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v10147;

    // 0x1416306e7: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v10047;

    // 0x141630710: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t857;
    *(uint8_t*)0x7fff001fed96 = t858;
    *(uint8_t*)0x7fff001fed95 = t859;
    *(uint8_t*)0x7fff001fed94 = t860;
    *(uint8_t*)0x7fff001fed93 = t861;
    *(uint8_t*)0x7fff001fed92 = t862;
    *(uint8_t*)0x7fff001fed91 = t863;
    *(uint64_t*)0x7fff001fed90 = v10218;

    // 0x14163071f: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v10231;

    // 0x14163072b: mov qword ptr [rbp - 0x158], rdx
    *(uint64_t*)0x7fff001fecd8 = v10244;

    // 0x14163073a: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v10257;

    // 0x14163074e: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t864;
    *(uint8_t*)0x7fff001fed06 = t865;
    *(uint8_t*)0x7fff001fed05 = t866;
    *(uint8_t*)0x7fff001fed04 = t867;
    *(uint8_t*)0x7fff001fed03 = t868;
    *(uint8_t*)0x7fff001fed02 = t869;
    *(uint8_t*)0x7fff001fed01 = t870;
    *(uint64_t*)0x7fff001fed00 = v10272;

    // 0x14163075d: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t871;
    *(uint8_t*)0x7fff001fece6 = t872;
    *(uint8_t*)0x7fff001fece5 = t873;
    *(uint8_t*)0x7fff001fece4 = t874;
    *(uint8_t*)0x7fff001fece3 = t875;
    *(uint8_t*)0x7fff001fece2 = t876;
    *(uint8_t*)0x7fff001fece1 = t877;
    *(uint64_t*)0x7fff001fece0 = v10285;

    // 0x14163076c: mov qword ptr [rbp - 0x1b8], r8
    *(uint8_t*)0x7fff001fec7f = t878;
    *(uint8_t*)0x7fff001fec7e = t879;
    *(uint8_t*)0x7fff001fec7d = t880;
    *(uint8_t*)0x7fff001fec7c = t881;
    *(uint8_t*)0x7fff001fec7b = t882;
    *(uint8_t*)0x7fff001fec7a = t883;
    *(uint8_t*)0x7fff001fec79 = t884;
    *(uint64_t*)0x7fff001fec78 = v10298;

    // 0x14163078f: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v10347;

    // 0x14163079d: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v10367;

    // 0x1416307b4: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v10396;

    // 0x1416307c0: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10311;

    // 0x1416307ca: mov dword ptr [rbp - 0x78], r9d
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1416307d1: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v10415;

    // 0x1416307dc: mov qword ptr [rbp - 0x120], r8
    *(uint64_t*)0x7fff001fed10 = v10432;

    // 0x141630811: mov qword ptr [rbp - 0x128], r13
    *(uint64_t*)0x7fff001fed08 = v10492;

    // 0x14163081b: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630823: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14163083b: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v10587;

    // 0x141630845: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v10632;

    // 0x14163084f: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v10585;

    // 0x141630853: mov dword ptr [rbp - 0x10], esi
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x14163085e: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v10682;

    // 0x14163086b: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v10710;

    // 0x141630877: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14163087c: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630906: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v10918;

    // 0x141630917: mov qword ptr [rbp - 0x100], r10
    *(uint64_t*)0x7fff001fed30 = v10842;

    // 0x141630943: mov qword ptr [rbp - 0x108], r9
    *(uint64_t*)0x7fff001fed28 = v10891;

    // 0x14163095c: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v11027;

    // 0x1416309a6: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416309ac: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v11131;

    // 0x1416309bd: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v11148;

    // 0x1416309e9: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v11187;

    // 0x1416309f5: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v11208;

    // 0x141630a08: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x7f;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x1f;
    *(uint8_t*)0x7fff001fec99 = 0xee;
    *(uint64_t*)0x7fff001fec98 = v9887;

    // 0x141630a45: cmp bx, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630a4e: cmp r15w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630a8d: cmp r11w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630a98: test r8d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630aac: cmp r13w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630aba: test r9d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630b1b: cmp r8w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630b25: cmp r10w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630b4f: cmp r11w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630b68: cmp cx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630c0c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630c22: mov qword ptr [rbp - 0xd8], rbx
    *(uint64_t*)0x7fff001fed58 = v11899;

    // 0x141630c4b: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v11937;

    // 0x141630c5e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630c8b: mov dword ptr [rbp - 0xf8], ebx
    *(uint32_t*)0x7fff001fed38 = 0x1;

    // 0x141630ca7: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630cad: mov dword ptr [rbp - 0xf0], ecx
    *(uint32_t*)0x7fff001fed40 = 0x1;

    // 0x141630cbe: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v12179;

    // 0x141630cd6: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v12218;

    // 0x141630cf6: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v12252;

    // 0x141630d14: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v12282;

    // 0x141630d20: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v12301;

    // 0x141630d75: cmp si, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630d7f: cmp di, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630dac: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v12493;

    // 0x141630db5: mov dword ptr [rbp - 0x80], edi
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x141630dc8: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630dd3: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630de6: cmp r8w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630df5: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630e10: mov qword ptr [rbp - 0x110], r14
    *(uint64_t*)0x7fff001fed20 = v12527;

    // 0x141630e40: cmp word ptr [rbp - 0x80], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630e50: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630e64: cmp r9w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630e76: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630ec9: cmp cx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630ee2: cmp dx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630f0a: cmp si, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630f18: test r10w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630f2d: cmp r11w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630f3b: test r14w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630f75: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630f86: test r15d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141630f8f: cmp r13w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x14163102c: mov qword ptr [rbp - 0xd0], r12
    *(uint64_t*)0x7fff001fed60 = v13333;

    // 0x141631052: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v13451;

    // 0x1416310a4: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416310ea: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v13644;

    // 0x141631106: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v13731;

    // 0x14163117e: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v13859;

    // 0x1416311b6: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v13880;

    // 0x1416311e7: mov qword ptr [rbp - 0x188], rsi
    *(uint64_t*)0x7fff001feca8 = v13977;

    // 0x141631216: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v14035;

    // 0x14163122a: mov esi, ecx
    *(bytes<0>*)<sym> = t885;

    // 0x14163122c: and esi, r10d
    *(bytes<0>*)<sym> = t886;

    // 0x14163122f: lea r9d, [rcx + 4]
    *(bytes<0>*)<sym> = t887;

    // 0x141631236: and eax, r10d
    *(bytes<0>*)<sym> = t888;

    // 0x141631240: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = t889;
    *(uint8_t*)0x7fff001fecce = t890;
    *(uint8_t*)0x7fff001feccd = t891;
    *(uint8_t*)0x7fff001feccc = t892;
    *(uint8_t*)0x7fff001feccb = t893;
    *(uint8_t*)0x7fff001fecca = t894;
    *(uint8_t*)0x7fff001fecc9 = t895;
    *(uint64_t*)0x7fff001fecc8 = v14080;

    // 0x141631247: mov edi, ebx
    *(bytes<0>*)<sym> = t896;

    // 0x141631249: and edi, r10d
    *(bytes<0>*)<sym> = t897;

    // 0x141631252: cmp eax, esi
    *(bytes<0>*)<sym> = t898;

    // 0x141631254: mov esi, ebx
    *(bytes<0>*)<sym> = t896;

    // 0x141631256: adc esi, 0
    *(bytes<0>*)<sym> = t899;

    // 0x141631262: and ebx, r10d
    *(bytes<0>*)<sym> = t900;

    // 0x14163126c: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t901;
    *(uint8_t*)0x7fff001fed8e = t902;
    *(uint8_t*)0x7fff001fed8d = t903;
    *(uint8_t*)0x7fff001fed8c = t904;
    *(uint8_t*)0x7fff001fed8b = t905;
    *(uint8_t*)0x7fff001fed8a = t906;
    *(uint8_t*)0x7fff001fed89 = t907;
    *(uint64_t*)0x7fff001fed88 = v14157;

    // 0x141631273: cmp ebx, edi
    *(bytes<0>*)<sym> = t908;

    // 0x141631275: adc esi, 0
    *(bytes<0>*)<sym> = t909;

    // 0x141631299: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t910;
    *(uint8_t*)0x7fff001fee26 = t911;
    *(uint8_t*)0x7fff001fee25 = t912;
    *(uint8_t*)0x7fff001fee24 = t913;
    *(uint8_t*)0x7fff001fee23 = t914;
    *(uint8_t*)0x7fff001fee22 = t915;
    *(uint8_t*)0x7fff001fee21 = t916;
    *(uint64_t*)0x7fff001fee20 = v14226;

    // 0x1416312cf: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t917;
    *(uint8_t*)0x7fff001fee0e = t918;
    *(uint8_t*)0x7fff001fee0d = t919;
    *(uint8_t*)0x7fff001fee0c = t920;
    *(uint8_t*)0x7fff001fee0b = t921;
    *(uint8_t*)0x7fff001fee0a = t922;
    *(uint8_t*)0x7fff001fee09 = t923;
    *(uint64_t*)0x7fff001fee08 = v14291;

    // 0x1416312db: mov edi, r8d
    *(bytes<0>*)<sym> = t924;

    // 0x1416312de: and edi, eax
    *(bytes<0>*)<sym> = t925;

    // 0x1416312e0: mov dword ptr [rbp - 0x144], edi
    *(uint8_t*)0x7fff001fecef = t926;
    *(uint8_t*)0x7fff001fecee = t927;
    *(uint8_t*)0x7fff001feced = t928;
    *(uint8_t*)0x7fff001fecec = t929;
    *(uint32_t*)0x7fff001fecec = v14317;

    // 0x1416312e6: and r9d, eax
    *(bytes<0>*)<sym> = t930;

    // 0x1416312f0: mov edx, r13d
    *(bytes<0>*)<sym> = t931;

    // 0x1416312f3: and edx, eax
    *(bytes<0>*)<sym> = t932;

    // 0x1416312f5: mov dword ptr [rbp - 0x140], edx
    *(uint8_t*)0x7fff001fecf3 = t933;
    *(uint8_t*)0x7fff001fecf2 = t934;
    *(uint8_t*)0x7fff001fecf1 = t935;
    *(uint32_t*)0x7fff001fecf0 = v14352;

    // 0x1416312fb: cmp r9d, edi
    *(bytes<0>*)<sym> = t936;

    // 0x1416312fe: mov eax, r13d
    *(bytes<0>*)<sym> = t931;

    // 0x141631301: adc eax, 0
    *(bytes<0>*)<sym> = t937;

    // 0x141631312: and edi, eax
    *(bytes<0>*)<sym> = t938;

    // 0x14163131b: mov ecx, r15d
    *(bytes<0>*)<sym> = t939;

    // 0x14163131e: and ecx, eax
    *(bytes<0>*)<sym> = t940;

    // 0x141631322: mov dword ptr [rbp - 0x13c], ecx
    *(uint8_t*)0x7fff001fecf7 = t941;
    *(uint8_t*)0x7fff001fecf6 = t942;
    *(uint8_t*)0x7fff001fecf5 = t943;
    *(uint8_t*)0x7fff001fecf4 = t944;
    *(uint32_t*)0x7fff001fecf4 = v14425;

    // 0x14163132e: cmp edi, edx
    *(bytes<0>*)<sym> = t945;

    // 0x141631330: mov edi, r15d
    *(bytes<0>*)<sym> = t939;

    // 0x141631333: adc edi, 0
    *(bytes<0>*)<sym> = t946;

    // 0x14163134d: and r14d, r10d
    *(bytes<0>*)<sym> = t947;

    // 0x14163135a: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t948;
    *(uint8_t*)0x7fff001fecc6 = t949;
    *(uint8_t*)0x7fff001fecc5 = t950;
    *(uint8_t*)0x7fff001fecc4 = t951;
    *(uint8_t*)0x7fff001fecc3 = t952;
    *(uint8_t*)0x7fff001fecc2 = t953;
    *(uint8_t*)0x7fff001fecc1 = t954;
    *(uint64_t*)0x7fff001fecc0 = v14501;

    // 0x141631361: cmp eax, r14d
    *(bytes<0>*)<sym> = t955;

    // 0x14163136b: movzx edi, dil
    *(bytes<0>*)<sym> = t956;
    *(bytes<0>*)<sym> = t957;

    // 0x1416313df: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v14652;

    // 0x141631426: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = t958;
    *(uint8_t*)0x7fff001fed7e = t959;
    *(uint8_t*)0x7fff001fed7d = t960;
    *(uint8_t*)0x7fff001fed7c = t961;
    *(uint8_t*)0x7fff001fed7b = t962;
    *(uint8_t*)0x7fff001fed7a = t963;
    *(uint8_t*)0x7fff001fed79 = t964;
    *(uint64_t*)0x7fff001fed78 = v14734;

    // 0x141631483: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v14829;

    // 0x1416314be: mov qword ptr [rbp - 0x178], r9
    *(uint64_t*)0x7fff001fecb8 = v14895;

    // 0x1416314d4: mov qword ptr [rbp - 0x190], r11
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v14922;

    // 0x1416314e6: mov qword ptr [rbp - 0xc0], rbx
    *(uint64_t*)0x7fff001fed70 = v14949;

    // 0x1416314f8: mov qword ptr [rbp - 0xc8], r14
    *(uint64_t*)0x7fff001fed68 = v14976;

    // 0x141631506: lea r9d, [rcx + 6]
    *(bytes<0>*)<sym> = t965;

    // 0x141631512: and r12d, ecx
    *(bytes<0>*)<sym> = t966;

    // 0x141631518: cmp r12d, 6
    *(bytes<0>*)<sym> = t967;

    // 0x141631527: add edx, r14d
    *(bytes<0>*)<sym> = t968;

    // 0x141631536: test edx, 0x3fffff
    *(bytes<0>*)<sym> = t969;

    // 0x14163153f: and ecx, r14d
    *(bytes<0>*)<sym> = t970;

    // 0x141631542: add ecx, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t971;

    // 0x14163159e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t972;
    *(uint8_t*)0x7fff001fed8e = t973;
    *(uint8_t*)0x7fff001fed8d = t974;
    *(uint8_t*)0x7fff001fed8c = t975;
    *(uint8_t*)0x7fff001fed8b = t976;
    *(uint8_t*)0x7fff001fed8a = t977;
    *(uint8_t*)0x7fff001fed89 = t978;
    *(uint64_t*)0x7fff001fed88 = v15168;

    // 0x1416315aa: and r9d, eax
    *(bytes<0>*)<sym> = t979;

    // 0x1416315ad: cmp r9d, dword ptr [rbp - 0x144]
    *(bytes<0>*)<sym> = t980;

    // 0x1416315b4: adc r13d, 0
    *(bytes<0>*)<sym> = t981;

    // 0x1416315c2: and ecx, eax
    *(bytes<0>*)<sym> = t982;

    // 0x1416315c4: cmp ecx, dword ptr [rbp - 0x140]
    *(bytes<0>*)<sym> = t983;

    // 0x1416315ca: adc r15d, 0
    *(bytes<0>*)<sym> = t984;

    // 0x1416315e5: and ecx, eax
    *(bytes<0>*)<sym> = t985;

    // 0x1416315e7: cmp dword ptr [rbp - 0x13c], ecx
    *(bytes<0>*)<sym> = t986;

    // 0x1416315fe: movzx eax, al
    *(bytes<0>*)<sym> = t987;
    *(bytes<0>*)<sym> = t988;

    // 0x1416316f9: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v15604;

    // 0x14163173f: mov qword ptr [rcx + rdi], r9
    *(uint64_t*)0x7fff001fee10 = v15679;

    // 0x141631759: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xee7ebec464a542e4;

    // 0x14163178b: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v15769;

    // 0x14163179d: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v15798;

    // 0x1416317fc: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0xc2;
    *(uint8_t*)0x7fff001fed36 = 0xa9;
    *(uint8_t*)0x7fff001fed35 = 0x48;
    *(uint8_t*)0x7fff001fed34 = 0x4e;
    *(uint64_t*)0x7fff001fed30 = v15903;

    // 0x141631810: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v15929;

    // 0x141631825: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v15957;

    // 0x14163193c: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v16284;

    // 0x141631a0a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v16522;

    // 0x141631a65: mov word ptr [rcx + r15], r14w
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint16_t*)0x4 = 0x0;

    // 0x141631a83: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2392ef656e82eff8;

    // 0x141631b16: mov qword ptr [rbp - 0xf8], r9
    *(uint64_t*)0x7fff001fed38 = v16822;

    // 0x141631b21: mov qword ptr [rbp - 0xf0], r15
    *(uint64_t*)0x7fff001fed40 = v16695;

    // 0x141631b62: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v16764;

    // 0x141631b69: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v16942;

    // 0x141631b8f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v16975;

    // 0x141631bed: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v17125;

    // 0x141631bf4: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t989;
    *(uint8_t*)0x7fff001fecfe = t990;
    *(uint8_t*)0x7fff001fecfd = t991;
    *(uint8_t*)0x7fff001fecfc = t992;
    *(uint8_t*)0x7fff001fecfb = t993;
    *(uint8_t*)0x7fff001fecfa = t994;
    *(uint8_t*)0x7fff001fecf9 = t995;
    *(uint64_t*)0x7fff001fecf8 = v17147;

    // 0x141631c9b: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v17377;

    // 0x141631ca7: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v17397;

    // 0x141631cb3: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141631cbc: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141631cdf: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141631cf4: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141631d34: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v17628;

    // 0x141631d3f: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v17648;

    // 0x141631d6e: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141631d82: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141631d9f: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141631db9: mov dword ptr [r9 + r12], eax
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint8_t*)0x0 = 0x0;
    *(uint32_t*)0x0 = 0x0;

    // 0x141631dbf: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141631dcc: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141631dea: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141631e0e: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v17946;

    // 0x141631e27: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v17995;

    // 0x141631e54: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v18045;

    // 0x141631e5b: cmp dword ptr [rbp - 0x118], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141631e68: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141631e97: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141631eaf: mov byte ptr [rdi + rsi], r15b
    *(uint8_t*)0x6 = 0x0;

    // 0x141631ecf: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141631f10: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141631f22: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141631f2a: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141631f38: mov qword ptr [r10], rcx
    *(uint8_t*)0x7fff001fee47 = 0x2b;
    *(uint8_t*)0x7fff001fee46 = 0x63;
    *(uint8_t*)0x7fff001fee45 = 0x25;
    *(uint8_t*)0x7fff001fee44 = 0x56;
    *(uint8_t*)0x7fff001fee43 = 0xc8;
    *(uint8_t*)0x7fff001fee42 = 0x3b;
    *(uint8_t*)0x7fff001fee41 = 0xa4;
    *(uint64_t*)0x7fff001fee40 = v18383;

    // 0x141631f42: mov qword ptr [r10 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t996;
    *(uint8_t*)0x7fff001fee4e = t997;
    *(uint8_t*)0x7fff001fee4d = t998;
    *(uint8_t*)0x7fff001fee4c = t999;
    *(uint8_t*)0x7fff001fee4b = t1000;
    *(uint8_t*)0x7fff001fee4a = t1001;
    *(uint8_t*)0x7fff001fee49 = t1002;
    *(uint64_t*)0x7fff001fee48 = v18396;

    // 0x141631f46: mov qword ptr [r10 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t1003;
    *(uint8_t*)0x7fff001fee76 = t1004;
    *(uint8_t*)0x7fff001fee75 = t1005;
    *(uint8_t*)0x7fff001fee74 = t1006;
    *(uint8_t*)0x7fff001fee73 = t1007;
    *(uint8_t*)0x7fff001fee72 = t1008;
    *(uint8_t*)0x7fff001fee71 = t1009;
    *(uint64_t*)0x7fff001fee70 = v17294;

    // 0x141631f94: mov qword ptr [r10 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v18536;

    // 0x141631fe5: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v18594;

    // 0x14163208d: mov qword ptr [r10 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t1010;
    *(uint8_t*)0x7fff001fef96 = t1011;
    *(uint8_t*)0x7fff001fef95 = t1012;
    *(uint8_t*)0x7fff001fef94 = t1013;
    *(uint8_t*)0x7fff001fef93 = t1014;
    *(uint8_t*)0x7fff001fef92 = t1015;
    *(uint8_t*)0x7fff001fef91 = t1016;
    *(uint64_t*)0x7fff001fef90 = v18775;

    // 0x1416320f9: mov qword ptr [r10 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t1017;
    *(uint8_t*)0x7fff001fefb6 = t1018;
    *(uint8_t*)0x7fff001fefb5 = t1019;
    *(uint8_t*)0x7fff001fefb4 = t1020;
    *(uint8_t*)0x7fff001fefb3 = t1021;
    *(uint8_t*)0x7fff001fefb2 = t1022;
    *(uint8_t*)0x7fff001fefb1 = t1023;
    *(uint64_t*)0x7fff001fefb0 = v18922;

    // 0x141632138: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x6d;
    *(uint8_t*)0x7fff001fefde = 0x9c;
    *(uint8_t*)0x7fff001fefdd = 0x7c;
    *(uint8_t*)0x7fff001fefdc = 0xf6;
    *(uint8_t*)0x7fff001fefdb = 0xbf;
    *(uint8_t*)0x7fff001fefda = 0x33;
    *(uint8_t*)0x7fff001fefd9 = 0xce;
    *(uint64_t*)0x7fff001fefd8 = v18995;

    // 0x141632153: mov qword ptr [r10 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x67;
    *(uint8_t*)0x7fff001fefe6 = 0x73;
    *(uint8_t*)0x7fff001fefe5 = 0x3a;
    *(uint8_t*)0x7fff001fefe4 = 0x53;
    *(uint8_t*)0x7fff001fefe3 = 0xb2;
    *(uint8_t*)0x7fff001fefe2 = 0xcc;
    *(uint8_t*)0x7fff001fefe1 = 0xb2;
    *(uint64_t*)0x7fff001fefe0 = v19024;

    // 0x141427c02: push rbp
    *(uint8_t*)0x7fff001fee37 = t1024;
    *(uint8_t*)0x7fff001fee36 = t1025;
    *(uint8_t*)0x7fff001fee35 = t1026;
    *(uint8_t*)0x7fff001fee34 = t1027;
    *(uint8_t*)0x7fff001fee33 = t1028;
    *(uint8_t*)0x7fff001fee32 = t1029;
    *(uint8_t*)0x7fff001fee31 = t1030;
    *(uint64_t*)0x7fff001fee30 = v19199;

    // 0x141427c3c: cmp r14, rax
    *(bytes<0>*)<sym> = 0x173b4f2f67d51073;

    // 0x141427c42: mov dword ptr [rbp - 0x100], ecx
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x141427c55: cmp r14, rax
    *(bytes<0>*)<sym> = 0x173b4f2f67d51074;

    // 0x141427c61: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t1031;
    *(uint8_t*)0x7fff001fed9e = t1032;
    *(uint8_t*)0x7fff001fed9d = t1033;
    *(uint8_t*)0x7fff001fed9c = t1034;
    *(uint8_t*)0x7fff001fed9b = t1035;
    *(uint8_t*)0x7fff001fed9a = t1036;
    *(uint8_t*)0x7fff001fed99 = t1037;
    *(uint64_t*)0x7fff001fed98 = v19291;

    // 0x141427c7b: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfe70f0978f3dda36;

    // 0x141427c81: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t1038;
    *(uint8_t*)0x7fff001fed2e = t1039;
    *(uint8_t*)0x7fff001fed2d = t1040;
    *(uint8_t*)0x7fff001fed2c = t1041;
    *(uint8_t*)0x7fff001fed2b = t1042;
    *(uint8_t*)0x7fff001fed2a = t1043;
    *(uint8_t*)0x7fff001fed29 = t1044;
    *(uint64_t*)0x7fff001fed28 = v19226;

    // 0x141427c8f: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t1045;
    *(uint8_t*)0x7fff001fedee = t1046;
    *(uint8_t*)0x7fff001feded = t1047;
    *(uint8_t*)0x7fff001fedec = t1048;
    *(uint8_t*)0x7fff001fedeb = t1049;
    *(uint8_t*)0x7fff001fedea = t1050;
    *(uint8_t*)0x7fff001fede9 = t1051;
    *(uint64_t*)0x7fff001fede8 = v19342;

    // 0x141427c9d: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v19327;

    // 0x141427ca4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t1052;
    *(uint8_t*)0x7fff001fee1e = t1053;
    *(uint8_t*)0x7fff001fee1d = t1054;
    *(uint8_t*)0x7fff001fee1c = t1055;
    *(uint8_t*)0x7fff001fee1b = t1056;
    *(uint8_t*)0x7fff001fee1a = t1057;
    *(uint8_t*)0x7fff001fee19 = t1058;
    *(uint64_t*)0x7fff001fee18 = v19386;

    // 0x141427cb4: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x90212f18f14a0fae;

    // 0x141427cc0: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t1059;
    *(uint8_t*)0x7fff001fede6 = t1060;
    *(uint8_t*)0x7fff001fede5 = t1061;
    *(uint8_t*)0x7fff001fede4 = t1062;
    *(uint8_t*)0x7fff001fede3 = t1063;
    *(uint8_t*)0x7fff001fede2 = t1064;
    *(uint8_t*)0x7fff001fede1 = t1065;
    *(uint64_t*)0x7fff001fede0 = v19244;

    // 0x141427ce2: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0xff;
    *(uint8_t*)0x7fff001fedae = 0xff;
    *(uint8_t*)0x7fff001fedad = 0xff;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0xff;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xfc;
    *(uint64_t*)0x7fff001feda8 = v19466;

    // 0x141427cfc: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v19289;

    // 0x141427d27: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v19464;

    // 0x141427d3e: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v19422;

    // 0x141427d65: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t1066;
    *(uint8_t*)0x7fff001fecfe = t1067;
    *(uint8_t*)0x7fff001fecfd = t1068;
    *(uint8_t*)0x7fff001fecfc = t1069;
    *(uint8_t*)0x7fff001fecfb = t1070;
    *(uint8_t*)0x7fff001fecfa = t1071;
    *(uint8_t*)0x7fff001fecf9 = t1072;
    *(uint64_t*)0x7fff001fecf8 = v19649;

    // 0x141427d74: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xb8;
    *(uint8_t*)0x7fff001fecf6 = 0xce;
    *(uint8_t*)0x7fff001fecf5 = 0xef;
    *(uint8_t*)0x7fff001fecf4 = 0xb5;
    *(uint8_t*)0x7fff001fecf3 = 0x8;
    *(uint8_t*)0x7fff001fecf2 = 0x7c;
    *(uint8_t*)0x7fff001fecf1 = 0xc4;
    *(uint64_t*)0x7fff001fecf0 = v19668;

    // 0x141427d8e: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x8b;
    *(uint8_t*)0x7fff001fed66 = 0xe7;
    *(uint8_t*)0x7fff001fed65 = 0xcf;
    *(uint8_t*)0x7fff001fed64 = 0x74;
    *(uint64_t*)0x7fff001fed60 = v19689;

    // 0x141427da5: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t1073;
    *(uint8_t*)0x7fff001fee16 = t1074;
    *(uint8_t*)0x7fff001fee15 = t1075;
    *(uint8_t*)0x7fff001fee14 = t1076;
    *(uint8_t*)0x7fff001fee13 = t1077;
    *(uint8_t*)0x7fff001fee12 = t1078;
    *(uint8_t*)0x7fff001fee11 = t1079;
    *(uint64_t*)0x7fff001fee10 = v19719;

    // 0x141427db9: mov ecx, r10d
    *(bytes<0>*)<sym> = t1080;

    // 0x141427dbc: and ecx, ebx
    *(bytes<0>*)<sym> = t1081;

    // 0x141427dbe: lea edx, [r10 + 4]
    *(bytes<0>*)<sym> = t1082;

    // 0x141427dc2: and edx, ebx
    *(bytes<0>*)<sym> = t1083;

    // 0x141427dcb: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t1084;
    *(uint8_t*)0x7fff001fed4e = t1085;
    *(uint8_t*)0x7fff001fed4d = t1086;
    *(uint8_t*)0x7fff001fed4c = t1087;
    *(uint8_t*)0x7fff001fed4b = t1088;
    *(uint8_t*)0x7fff001fed4a = t1089;
    *(uint8_t*)0x7fff001fed49 = t1090;
    *(uint64_t*)0x7fff001fed48 = v19772;

    // 0x141427dd2: mov edi, r8d
    *(bytes<0>*)<sym> = t1091;

    // 0x141427dd5: and edi, ebx
    *(bytes<0>*)<sym> = t1092;

    // 0x141427ddd: cmp edx, ecx
    *(bytes<0>*)<sym> = t1093;

    // 0x141427ddf: mov ecx, r8d
    *(bytes<0>*)<sym> = t1091;

    // 0x141427de2: adc ecx, 0
    *(bytes<0>*)<sym> = t1094;

    // 0x141427dee: and ebx, r9d
    *(bytes<0>*)<sym> = t1095;

    // 0x141427df5: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t1096;
    *(uint8_t*)0x7fff001fed56 = t1097;
    *(uint8_t*)0x7fff001fed55 = t1098;
    *(uint8_t*)0x7fff001fed54 = t1099;
    *(uint8_t*)0x7fff001fed53 = t1100;
    *(uint8_t*)0x7fff001fed52 = t1101;
    *(uint8_t*)0x7fff001fed51 = t1102;
    *(uint64_t*)0x7fff001fed50 = v19847;

    // 0x141427dfc: cmp ebx, edi
    *(bytes<0>*)<sym> = t1103;

    // 0x141427e02: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x2b;
    *(uint8_t*)0x7fff001fece6 = 0x63;
    *(uint8_t*)0x7fff001fece5 = 0x25;
    *(uint8_t*)0x7fff001fece4 = 0x56;
    *(uint8_t*)0x7fff001fece3 = 0xc8;
    *(uint8_t*)0x7fff001fece2 = 0x3b;
    *(uint8_t*)0x7fff001fece1 = 0xa4;
    *(uint64_t*)0x7fff001fece0 = v19873;

    // 0x141427e0e: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t1104;
    *(uint8_t*)0x7fff001fecce = t1105;
    *(uint8_t*)0x7fff001feccd = t1106;
    *(uint8_t*)0x7fff001feccc = t1107;
    *(uint8_t*)0x7fff001feccb = t1108;
    *(uint8_t*)0x7fff001fecca = t1109;
    *(uint8_t*)0x7fff001fecc9 = t1110;
    *(uint64_t*)0x7fff001fecc8 = v19886;

    // 0x141427e1a: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t1111;
    *(uint8_t*)0x7fff001fecc6 = t1112;
    *(uint8_t*)0x7fff001fecc5 = t1113;
    *(uint8_t*)0x7fff001fecc4 = t1114;
    *(uint8_t*)0x7fff001fecc3 = t1115;
    *(uint8_t*)0x7fff001fecc2 = t1116;
    *(uint8_t*)0x7fff001fecc1 = t1117;
    *(uint64_t*)0x7fff001fecc0 = v19899;

    // 0x141427e29: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t1118;
    *(uint8_t*)0x7fff001fed3e = t1119;
    *(uint8_t*)0x7fff001fed3d = t1120;
    *(uint8_t*)0x7fff001fed3c = t1121;
    *(uint8_t*)0x7fff001fed3b = t1122;
    *(uint8_t*)0x7fff001fed3a = t1123;
    *(uint8_t*)0x7fff001fed39 = t1124;
    *(uint64_t*)0x7fff001fed38 = v19912;

    // 0x141427e38: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x3d;
    *(uint64_t*)0x7fff001fecd8 = v19925;

    // 0x141427e47: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v19938;

    // 0x141427e56: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t1125;
    *(uint8_t*)0x7fff001fed06 = t1126;
    *(uint8_t*)0x7fff001fed05 = t1127;
    *(uint8_t*)0x7fff001fed04 = t1128;
    *(uint8_t*)0x7fff001fed03 = t1129;
    *(uint8_t*)0x7fff001fed02 = t1130;
    *(uint8_t*)0x7fff001fed01 = t1131;
    *(uint64_t*)0x7fff001fed00 = v19951;

    // 0x141427e65: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t1132;
    *(uint8_t*)0x7fff001fecee = t1133;
    *(uint8_t*)0x7fff001feced = t1134;
    *(uint8_t*)0x7fff001fecec = t1135;
    *(uint8_t*)0x7fff001feceb = t1136;
    *(uint8_t*)0x7fff001fecea = t1137;
    *(uint8_t*)0x7fff001fece9 = t1138;
    *(uint64_t*)0x7fff001fece8 = v19964;

    // 0x141427e74: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t1139;
    *(uint8_t*)0x7fff001fecae = t1140;
    *(uint8_t*)0x7fff001fecad = t1141;
    *(uint8_t*)0x7fff001fecac = t1142;
    *(uint8_t*)0x7fff001fecab = t1143;
    *(uint8_t*)0x7fff001fecaa = t1144;
    *(uint8_t*)0x7fff001feca9 = t1145;
    *(uint64_t*)0x7fff001feca8 = v19977;

    // 0x141427e83: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t1146;
    *(uint8_t*)0x7fff001fecb6 = t1147;
    *(uint8_t*)0x7fff001fecb5 = t1148;
    *(uint8_t*)0x7fff001fecb4 = t1149;
    *(uint8_t*)0x7fff001fecb3 = t1150;
    *(uint8_t*)0x7fff001fecb2 = t1151;
    *(uint8_t*)0x7fff001fecb1 = t1152;
    *(uint64_t*)0x7fff001fecb0 = v19990;

    // 0x141427e9e: mov eax, r10d
    *(bytes<0>*)<sym> = t1153;

    // 0x141427ea5: movzx eax, ax
    *(bytes<0>*)<sym> = t1154;
    *(bytes<0>*)<sym> = t1155;

    // 0x141427ebc: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t1156;
    *(uint8_t*)0x7fff001fedbe = t1157;
    *(uint8_t*)0x7fff001fedbd = t1158;
    *(uint8_t*)0x7fff001fedbc = t1159;
    *(uint8_t*)0x7fff001fedbb = t1160;
    *(uint8_t*)0x7fff001fedba = t1161;
    *(uint8_t*)0x7fff001fedb9 = t1162;
    *(uint64_t*)0x7fff001fedb8 = v20042;

    // 0x141427edb: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t1163;
    *(uint8_t*)0x7fff001fed5e = t1164;
    *(uint8_t*)0x7fff001fed5d = t1165;
    *(uint8_t*)0x7fff001fed5c = t1166;
    *(uint8_t*)0x7fff001fed5b = t1167;
    *(uint8_t*)0x7fff001fed5a = t1168;
    *(uint8_t*)0x7fff001fed59 = t1169;
    *(uint64_t*)0x7fff001fed58 = v20074;

    // 0x141427eef: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t1170;
    *(uint8_t*)0x7fff001fed6e = t1171;
    *(uint8_t*)0x7fff001fed6d = t1172;
    *(uint8_t*)0x7fff001fed6c = t1173;
    *(uint8_t*)0x7fff001fed6b = t1174;
    *(uint8_t*)0x7fff001fed6a = t1175;
    *(uint8_t*)0x7fff001fed69 = t1176;
    *(uint64_t*)0x7fff001fed68 = v20095;

    // 0x141427f16: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t1177;
    *(uint8_t*)0x7fff001fee06 = t1178;
    *(uint8_t*)0x7fff001fee05 = t1179;
    *(uint8_t*)0x7fff001fee04 = t1180;
    *(uint8_t*)0x7fff001fee03 = t1181;
    *(uint8_t*)0x7fff001fee02 = t1182;
    *(uint8_t*)0x7fff001fee01 = t1183;
    *(uint64_t*)0x7fff001fee00 = v20158;

    // 0x141427f24: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x67;
    *(uint8_t*)0x7fff001fedde = 0x73;
    *(uint8_t*)0x7fff001feddd = 0x3a;
    *(uint8_t*)0x7fff001feddc = 0x53;
    *(uint8_t*)0x7fff001feddb = 0xb2;
    *(uint8_t*)0x7fff001fedda = 0xcc;
    *(uint8_t*)0x7fff001fedd9 = 0xb2;
    *(uint64_t*)0x7fff001fedd8 = v19228;

    // 0x141427f98: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v20005;

    // 0x141427faa: mov dword ptr [rbp - 0x118], edx
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x141427fbe: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t1184;
    *(uint8_t*)0x7fff001fee1e = t1185;
    *(uint8_t*)0x7fff001fee1d = t1186;
    *(uint8_t*)0x7fff001fee1c = t1187;
    *(uint8_t*)0x7fff001fee1b = t1188;
    *(uint8_t*)0x7fff001fee1a = t1189;
    *(uint8_t*)0x7fff001fee19 = t1190;
    *(uint64_t*)0x7fff001fee18 = v20380;

    // 0x141427fcb: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v20009;

    // 0x141427ff7: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v20320;

    // 0x141428000: cmp cx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428009: cmp r14w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142802c: mov qword ptr [rbp - 0x178], r12
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x1f;
    *(uint8_t*)0x7fff001fecb9 = 0xee;
    *(uint64_t*)0x7fff001fecb8 = v19189;

    // 0x14142804f: cmp r11w, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142805a: test r9d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142806b: cmp cx, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142808e: test ebx, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414280c3: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v20683;

    // 0x1414280d0: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v20785;

    // 0x1414280d9: mov dword ptr [rbp - 0xc0], esi
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1414280e3: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v20831;

    // 0x1414280ed: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v20679;

    // 0x14142810b: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v20892;

    // 0x14142812b: cmp si, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428134: cmp r10w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142815e: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428174: cmp r9w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428286: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428293: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v21413;

    // 0x1414282a3: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t1191;
    *(uint8_t*)0x7fff001fed7e = t1192;
    *(uint8_t*)0x7fff001fed7d = t1193;
    *(uint8_t*)0x7fff001fed7c = t1194;
    *(uint8_t*)0x7fff001fed7b = t1195;
    *(uint8_t*)0x7fff001fed7a = t1196;
    *(uint8_t*)0x7fff001fed79 = t1197;
    *(uint64_t*)0x7fff001fed78 = v21437;

    // 0x1414282c0: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t1198;
    *(uint8_t*)0x7fff001fed8e = t1199;
    *(uint8_t*)0x7fff001fed8d = t1200;
    *(uint8_t*)0x7fff001fed8c = t1201;
    *(uint8_t*)0x7fff001fed8b = t1202;
    *(uint8_t*)0x7fff001fed8a = t1203;
    *(uint8_t*)0x7fff001fed89 = t1204;
    *(uint64_t*)0x7fff001fed88 = v21476;

    // 0x1414282ca: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t1205;
    *(uint8_t*)0x7fff001fed86 = t1206;
    *(uint8_t*)0x7fff001fed85 = t1207;
    *(uint8_t*)0x7fff001fed84 = t1208;
    *(uint8_t*)0x7fff001fed83 = t1209;
    *(uint8_t*)0x7fff001fed82 = t1210;
    *(uint8_t*)0x7fff001fed81 = t1211;
    *(uint64_t*)0x7fff001fed80 = v21491;

    // 0x1414282d4: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t1212;
    *(uint8_t*)0x7fff001fedee = t1213;
    *(uint8_t*)0x7fff001feded = t1214;
    *(uint8_t*)0x7fff001fedec = t1215;
    *(uint8_t*)0x7fff001fedeb = t1216;
    *(uint8_t*)0x7fff001fedea = t1217;
    *(uint8_t*)0x7fff001fede9 = t1218;
    *(uint64_t*)0x7fff001fede8 = v21510;

    // 0x1414282e6: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t1219;
    *(uint8_t*)0x7fff001fedce = t1220;
    *(uint8_t*)0x7fff001fedcd = t1221;
    *(uint8_t*)0x7fff001fedcc = t1222;
    *(uint8_t*)0x7fff001fedcb = t1223;
    *(uint8_t*)0x7fff001fedca = t1224;
    *(uint8_t*)0x7fff001fedc9 = t1225;
    *(uint64_t*)0x7fff001fedc8 = v21531;

    // 0x141428332: cmp ax, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142833d: cmp r8w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428376: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v21730;

    // 0x14142838d: mov dword ptr [rbp - 0x6c], ebx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x141428393: cmp di, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414283a0: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414283b4: cmp r11w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414283c3: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428401: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v21966;

    // 0x141428414: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v21995;

    // 0x141428418: cmp r10w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142842c: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142843b: cmp r11w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142844d: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414284c7: cmp ax, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414284d0: cmp r10w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414284fc: cmp di, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428521: cmp r14w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142856c: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142857d: test r15d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428586: cmp r12w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142868a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414286d4: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v22967;

    // 0x141428795: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v23190;

    // 0x1414287df: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v23114;

    // 0x14142880d: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t1226;
    *(uint8_t*)0x7fff001fee16 = t1227;
    *(uint8_t*)0x7fff001fee15 = t1228;
    *(uint8_t*)0x7fff001fee14 = t1229;
    *(uint8_t*)0x7fff001fee13 = t1230;
    *(uint8_t*)0x7fff001fee12 = t1231;
    *(uint8_t*)0x7fff001fee11 = t1232;
    *(uint64_t*)0x7fff001fee10 = v23332;

    // 0x1414288c6: mov dword ptr [rbp - 0x60], ebx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1414288d1: mov dword ptr [rbp - 0x68], esi
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1414288dc: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v23606;

    // 0x1414288ed: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xff;
    *(uint8_t*)0x7fff001fedf6 = 0xf4;
    *(uint8_t*)0x7fff001fedf5 = 0xd1;
    *(uint8_t*)0x7fff001fedf4 = 0x81;
    *(uint8_t*)0x7fff001fedf3 = 0xd2;
    *(uint8_t*)0x7fff001fedf2 = 0xdb;
    *(uint8_t*)0x7fff001fedf1 = 0x4f;
    *(uint64_t*)0x7fff001fedf0 = v23623;

    // 0x1414288fe: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x8a;
    *(uint8_t*)0x7fff001fed5e = 0xf0;
    *(uint8_t*)0x7fff001fed5d = 0xcc;
    *(uint8_t*)0x7fff001fed5c = 0x3e;
    *(uint8_t*)0x7fff001fed5b = 0x49;
    *(uint8_t*)0x7fff001fed5a = 0xc;
    *(uint8_t*)0x7fff001fed59 = 0xf;
    *(uint64_t*)0x7fff001fed58 = v23643;

    // 0x141428908: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t1233;
    *(uint8_t*)0x7fff001fee1e = t1234;
    *(uint8_t*)0x7fff001fee1d = t1235;
    *(uint8_t*)0x7fff001fee1c = t1236;
    *(uint8_t*)0x7fff001fee1b = t1237;
    *(uint8_t*)0x7fff001fee1a = t1238;
    *(uint8_t*)0x7fff001fee19 = t1239;
    *(uint64_t*)0x7fff001fee18 = v23662;

    // 0x14142893b: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v23568;

    // 0x141428944: cmp ax, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142894e: cmp dx, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142898b: cmp r14w, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428996: test r11d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414289a7: cmp ax, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414289ca: test ebx, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428a04: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v23931;

    // 0x141428a0e: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v24033;

    // 0x141428a17: mov dword ptr [rbp - 0xd0], edx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x141428a21: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v24081;

    // 0x141428a2e: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v23927;

    // 0x141428a4e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v24144;

    // 0x141428a64: cmp dx, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428a79: cmp r8w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428a9f: cmp si, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428aa6: test cx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428ab1: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428ab8: test bx, bx
    *(bytes<0>*)<sym> = 0x0;
```
