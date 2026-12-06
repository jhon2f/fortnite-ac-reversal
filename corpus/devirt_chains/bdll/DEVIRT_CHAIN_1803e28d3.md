# Devirtualized pseudocode — chain bdll_1803e28d3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e28d3` |
| seed | `0xf675e21612ad080d` |
| insns_emulated | `4000` |
| expected_insns | `653` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5a0f0ed4c1146476` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3191 |
| raw mem_writes | 4521 |
| stmts after lifting | 6890 |
| constant-only writes before fold | 4224 |
| constant-only writes after fold  | 4224 |
| byte-stores coalesced | 355 |
| stmts killed by DCE | 3503 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.76 |

## Final register state (meta.final_regs)

```
   rax = 0x5a0f0ed4c11460f0
   rcx = 0x0
   rdx = 0x7fff001ff050
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x5a0f0ed4c1146478
```

## CSE common sub-expressions

```
    t1 = (v2807 - v2792)
    t2 = (v2809 - v2800)
    t3 = (v2847 + v2839)
    t4 = (v2800 + v2792)
    t5 = (v2942 + v2938)
    t6 = (v3386 ^ v3384)
    t7 = (v3388 * v3384)
    t8 = (v3399 >> 0x3c)
    t9 = (v3408 >> 0x20)
   t10 = (v3410 >> (zext<64>(extract<7:0>(v3401)) & 0x3f))
   t11 = (v3417 ^ v3395)
   t12 = (v3444 * v3384)
   t13 = (v3457 ^ v3455)
   t14 = (v3459 * v3455)
   t15 = (v3470 >> 0x3c)
   t16 = (v3479 >> 0x20)
   t17 = (v3481 >> (zext<64>(extract<7:0>(v3472)) & 0x3f))
   t18 = (v3488 ^ v3466)
   t19 = (v3495 * v3455)
   t20 = (v3502 ^ v3451)
   t21 = (v3513 ^ v3506)
   t22 = (v3524 ^ v3522)
   t23 = (v3526 * v3522)
   t24 = (v3537 >> 0x3c)
   t25 = (v3546 >> 0x20)
   t26 = (v3548 >> (zext<64>(extract<7:0>(v3539)) & 0x3f))
   t27 = (v3555 ^ v3533)
   t28 = (v3562 * v3522)
   t29 = (v3569 ^ v3451)
   t30 = (v3582 ^ v3580)
   t31 = (v3584 * v3580)
   t32 = (v3595 >> 0x3c)
   t33 = (v3604 >> 0x20)
   t34 = (v3606 >> (zext<64>(extract<7:0>(v3597)) & 0x3f))
   t35 = (v3620 ^ v3573)
   t36 = (v3622 | v3515)
   t37 = (v3613 ^ v3591)
   t38 = (v3636 * v3580)
   t39 = (v3643 ^ v3451)
   t40 = (v3654 ^ v3647)
   t41 = (v3656 | v3629)
   t42 = concat(0x0, ((v3713 == 1) ? 0x1 : 0x0))
   t43 = (v3721 ^ v3719)
   t44 = (v3723 * v3719)
   t45 = (v3734 >> 0x3c)
   t46 = (v3743 >> 0x20)
   t47 = (v3745 >> (zext<64>(extract<7:0>(v3736)) & 0x3f))
   t48 = (v3752 ^ v3730)
   t49 = (v3777 * v3719)
   t50 = (v3784 ^ v3451)
   t51 = (v3824 + v3816)
   t52 = (v3850 ^ v3848)
   t53 = (v3852 * v3848)
   t54 = (v3863 >> 0x3c)
   t55 = (v3872 >> 0x20)
   t56 = (v3874 >> (zext<64>(extract<7:0>(v3865)) & 0x3f))
   t57 = (v3890 ^ v3888)
   t58 = (v3892 * v3888)
   t59 = (v3903 >> 0x3c)
   t60 = (v3912 >> 0x20)
   t61 = (v3914 >> (zext<64>(extract<7:0>(v3905)) & 0x3f))
   t62 = (v3881 ^ v3859)
   t63 = (v3928 * v3848)
   t64 = (v3921 ^ v3899)
   t65 = (v3939 * v3888)
   t66 = (v3935 ^ v3946)
   t67 = (v3957 ^ v3950)
   t68 = (v3968 ^ v3966)
   t69 = (v3970 * v3966)
   t70 = (v3981 >> 0x3c)
   t71 = (v3990 >> 0x20)
   t72 = (v3992 >> (zext<64>(extract<7:0>(v3983)) & 0x3f))
   t73 = (v3999 ^ v3977)
   t74 = (v4006 * v3966)
   t75 = (v4013 ^ v3946)
   t76 = (v4024 ^ v4017)
   t77 = (v4035 ^ v4033)
   t78 = (v4037 * v4033)
   t79 = (v4048 >> 0x3c)
   t80 = (v4057 >> 0x20)
   t81 = (v4059 >> (zext<64>(extract<7:0>(v4050)) & 0x3f))
   t82 = (v4026 | v3959)
   t83 = (v4066 ^ v4044)
   t84 = (v4080 * v4033)
   t85 = (v4087 ^ v3946)
   t86 = (v4098 ^ v4091)
   t87 = (v4100 | v4073)
   t88 = concat(0x0, ((v4157 == 1) ? 0x1 : 0x0))
   t89 = (v3846 ^ v4179)
   t90 = (v4181 * v4179)
   t91 = (v4192 >> 0x3c)
   t92 = (v4201 >> 0x20)
   t93 = (v4203 >> (zext<64>(extract<7:0>(v4194)) & 0x3f))
   t94 = (v4210 ^ v4188)
   t95 = (v4217 * v4179)
   t96 = (v4224 ^ v3946)
   t97 = (v4264 + v4256)
   t98 = (v4276 ^ v4274)
   t99 = (v4278 * v4274)
  t100 = (v4289 >> 0x3c)
  t101 = (v4298 >> 0x20)
  t102 = (v4300 >> (zext<64>(extract<7:0>(v4291)) & 0x3f))
  t103 = (v4307 ^ v4285)
  t104 = (v4323 ^ v4321)
  t105 = (v4325 * v4321)
  t106 = (v4336 >> 0x3c)
  t107 = (v4345 >> 0x20)
  t108 = (v4347 >> (zext<64>(extract<7:0>(v4338)) & 0x3f))
  t109 = (v4314 * v4274)
  t110 = (v4354 ^ v4332)
  t111 = (v4365 * v4321)
  t112 = (v4361 ^ v4372)
  t113 = (v4385 ^ v4383)
  t114 = (v4387 * v4383)
  t115 = (v4398 >> 0x3c)
  t116 = (v4407 >> 0x20)
  t117 = (v4409 >> (zext<64>(extract<7:0>(v4400)) & 0x3f))
  t118 = (v4423 ^ v4376)
  t119 = (v4416 ^ v4394)
  t120 = (v4432 * v4383)
  t121 = (v4439 ^ v4372)
  t122 = (v4450 ^ v4443)
  t123 = (v4452 | v4425)
  t124 = (v4468 ^ v4466)
  t125 = (v4472 * v4466)
  t126 = (v4483 >> 0x3c)
  t127 = (v4492 >> 0x20)
  t128 = (v4494 >> (zext<64>(extract<7:0>(v4485)) & 0x3f))
  t129 = (v4501 ^ v4479)
  t130 = (v4508 * v4466)
  t131 = (v4515 ^ v4372)
  t132 = (v4526 ^ v4519)
  t133 = (v4528 | v4459)
  t134 = concat(0x0, ((v4601 == 1) ? 0x1 : 0x0))
  t135 = (v4758 - v4751)
  t136 = (v4768 + v4760)
  t137 = (v4751 + v2792)
  t138 = (v4782 + v4778)
  t139 = (v4832 ^ v4830)
  t140 = (v4834 * v4830)
  t141 = (v4845 >> 0x3c)
  t142 = (v4854 >> 0x20)
  t143 = (v4856 >> (zext<64>(extract<7:0>(v4847)) & 0x3f))
  t144 = (v4863 ^ v4841)
  t145 = (v4870 * v4830)
  t146 = (v4877 ^ v4372)
  t147 = (v4920 + v4912)
  t148 = (v5006 - v5008)
  t149 = (v5010 - v4990)
  t150 = (v5167 - v5159)
  t151 = (v5177 + v5169)
  t152 = (v5270 - v4470)
  t153 = (v5351 - v5268)
  t154 = (v5594 + v5018)
  t155 = (v5701 - v5699)
  t156 = (v5734 - v5159)
  t157 = (v5756 + v5754)
  t158 = (v10754 ^ v10750)
  t159 = (v10756 * v10750)
  t160 = (v10767 >> 0x3c)
  t161 = (v10776 >> 0x20)
  t162 = (v10778 >> (zext<64>(extract<7:0>(v10769)) & 0x3f))
  t163 = (v10785 ^ v10763)
  t164 = (v10799 * v10750)
  t165 = (v10812 ^ v10810)
  t166 = (v10814 * v10810)
  t167 = (v10825 >> 0x3c)
  t168 = (v10834 >> 0x20)
  t169 = (v10836 >> (zext<64>(extract<7:0>(v10827)) & 0x3f))
  t170 = (v10843 ^ v10821)
  t171 = (v10850 * v10810)
  t172 = (v10857 ^ v10806)
  t173 = (v10868 ^ v10861)
  t174 = (v10879 ^ v10877)
  t175 = (v10881 * v10877)
  t176 = (v10892 >> 0x3c)
  t177 = (v10901 >> 0x20)
  t178 = (v10903 >> (zext<64>(extract<7:0>(v10894)) & 0x3f))
  t179 = (v10910 ^ v10888)
  t180 = (v10917 * v10877)
  t181 = (v10924 ^ v10806)
  t182 = (v10935 ^ v10928)
  t183 = (v10937 | v10870)
  t184 = concat(0x0, ((v10964 == 1) ? 0x1 : 0x0))
  t185 = (v10970 ^ v10968)
  t186 = (v10972 * v10968)
  t187 = (v10983 >> 0x3c)
  t188 = (v10992 >> 0x20)
  t189 = (v10994 >> (zext<64>(extract<7:0>(v10985)) & 0x3f))
  t190 = (v11001 ^ v10979)
  t191 = (v11025 * v10968)
  t192 = (v11032 ^ v10806)
  t193 = concat(0x0, ((v11058 == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v11062)
  t195 = (v11063 | v9155)
  t196 = (v11581 * v11070)
  t197 = (v11589 + v11560)
  t198 = (v11601 - v11593)
  t199 = -(v11593)
  t200 = (v11619 - v11613)
  t201 = (v11641 - v11593)
  t202 = (v11643 + v7856)
  t203 = (v11651 - v11613)
  t204 = (v11659 - v11635)
  t205 = (v11675 + v11667)
  t206 = (v11710 - v11593)
  t207 = (v11717 - v11613)
  t208 = (v11613 + v11635)
  t209 = (v11725 - v11635)
  t210 = (v11603 - v11733)
  t211 = (v11593 + v11733)
  t212 = (v11749 - v11685)
  t213 = (v11741 - v11685)
  t214 = (v11757 + v11685)
  t215 = (v11920 - v11639)
  t216 = (v12147 - v11144)
  t217 = (v12157 + v12149)
  t218 = (v12194 + v11172)
  t219 = (v14156 ^ v14177)
  t220 = (v14452 ^ v14177)
  t221 = (v14560 ^ v14177)
  t222 = (v14679 ^ v14177)
  t223 = (v14849 ^ v14177)
  t224 = (v14830 & v14857)
  t225 = (v14871 - v14864)
  t226 = (v14857 >> 0x1e)
  t227 = (v15038 - v15031)
  t228 = (v15194 ^ v14177)
  t229 = (v15209 - v15202)
  t230 = (v15363 ^ v14177)
  t231 = (v14303 - v15371)
  t232 = (v15530 ^ v14177)
  t233 = (v15545 - v15538)
  t234 = (v15699 ^ v14177)
  t235 = (v15714 - v15707)
  t236 = zext<?>(v15876)
  t237 = (v15877 ^ v15868)
  t238 = (v15897 - v15890)
  t239 = (v16012 ^ v14177)
  t240 = (v16066 >> 0x2c)
  t241 = (v16090 - v16073)
  t242 = (v16261 - v16268)
  t243 = (v16278 + v16270)
  t244 = (v16511 - v16502)
  t245 = (v16521 + v16513)
  t246 = zext<?>(v16658)
  t247 = zext<?>(v16663)
  t248 = (v16671 >> 0x17)
  t249 = concat(0x0, ((v16691 == 1) ? 0x1 : 0x0))
  t250 = zext<?>(v16699)
  t251 = (v16708 << 0x17)
  t252 = (v16664 | v16710)
  t253 = (v16724 >> 0x2e)
  t254 = concat(0x0, ((v16745 == 1) ? 0x1 : 0x0))
  t255 = zext<?>(v16749)
  t256 = zext<?>(v16757)
  t257 = (v16758 << 0x2e)
  t258 = (v16717 & v16773)
  t259 = (v16775 | v16766)
  t260 = (v16791 - v16782)
  t261 = -(v16782)
  t262 = (v17137 ^ v17135)
  t263 = (v17139 * v17135)
  t264 = (v17150 >> 0x3c)
  t265 = (v17159 >> 0x20)
  t266 = (v17161 >> (zext<64>(extract<7:0>(v17152)) & 0x3f))
  t267 = (v17177 ^ v17175)
  t268 = (v17179 * v17175)
  t269 = (v17190 >> 0x3c)
  t270 = (v17199 >> 0x20)
  t271 = (v17201 >> (zext<64>(extract<7:0>(v17192)) & 0x3f))
  t272 = (v17168 ^ v17146)
  t273 = (v17215 * v17135)
  t274 = (v17208 ^ v17186)
  t275 = (v17226 * v17175)
  t276 = (v17239 ^ v17237)
  t277 = (v17241 * v17237)
  t278 = (v17252 >> 0x3c)
  t279 = (v17261 >> 0x20)
  t280 = (v17263 >> (zext<64>(extract<7:0>(v17254)) & 0x3f))
  t281 = (v17270 ^ v17248)
  t282 = (v17277 * v17237)
  t283 = (v17284 ^ v17233)
  t284 = (v17297 ^ v17295)
  t285 = (v17299 * v17295)
  t286 = (v17310 >> 0x3c)
  t287 = (v17319 >> 0x20)
  t288 = (v17321 >> (zext<64>(extract<7:0>(v17312)) & 0x3f))
  t289 = (v17335 ^ v17288)
  t290 = (v17328 ^ v17306)
  t291 = (v17344 * v17295)
  t292 = (v17351 ^ v17233)
  t293 = (v17362 ^ v17355)
  t294 = (v17222 ^ v17233)
  t295 = (v17420 + v17402)
  t296 = (v17364 | v17337)
  t297 = concat(0x0, ((v17442 == 1) ? 0x1 : 0x0))
  t298 = (v17448 ^ v17446)
  t299 = (v17450 * v17446)
  t300 = (v17461 >> 0x3c)
  t301 = (v17470 >> 0x20)
  t302 = (v17472 >> (zext<64>(extract<7:0>(v17463)) & 0x3f))
  t303 = (v17479 ^ v17457)
  t304 = (v17486 * v17446)
  t305 = (v17493 ^ v17233)
  t306 = concat(0x0, ((v17512 == 1) ? 0x1 : 0x0))
  t307 = zext<?>(v17518)
  t308 = (v17422 * v17526)
  t309 = (v17693 - v17643)
  t310 = (v17964 - v17956)
  t311 = (v17974 + v17966)
  t312 = (v18099 - v18091)
  t313 = (v18109 + v18101)
  t314 = (v18459 - v18143)
  t315 = (v18578 - v18585)
  t316 = (v18601 + v18593)
  t317 = (v19118 - v19110)
  t318 = (v19128 + v19120)
  t319 = (v19110 + v14186)
  t320 = (v19146 + v19138)
  t321 = (v19181 - v19183)
  t322 = zext<?>(v19249)
  t323 = zext<?>(v19252)
  t324 = (v19253 + v19253)
  t325 = (v19268 + v19247)
  t326 = (v19270 - v19260)
  t327 = (v19179 - v19288)
  t328 = (v19321 * v19290)
  t329 = (v19338 & v19340)
  t330 = (v19278 & v19340)
  t331 = (v19356 >> 0x23)
  t332 = (v19365 >> 0x22)
  t333 = zext<?>(v19374)
  t334 = zext<?>(v19390)
  t335 = (v19280 & v19340)
  t336 = zext<?>(v19414)
  t337 = zext<?>(v19423)
  t338 = (v19424 << 0x23)
  t339 = (v19432 | v19399)
  t340 = (v19446 - v19288)
  t341 = (v19448 - v19334)
  t342 = (v19464 - v19334)
  t343 = (v19334 + v19288)
  t344 = (v19538 - v19540)
  t345 = (v19542 + v19550)
  t346 = (v19560 * v19552)
  t347 = (v19540 + v19562)
  t348 = -(v19574)
  t349 = (v19578 + v19550)
  t350 = (v19552 - v19562)
  t351 = (v19562 + v16620)
  t352 = -(v19644)
  t353 = (v19688 - v19439)
  t354 = concat(extract<63:8>(v19290), 0x1)
  t355 = zext<?>(v19722)
  t356 = concat(extract<63:8>(v19723), 0x45)
  t357 = (v19806 + v19439)
  t358 = (v20065 + v20057)
  t359 = (v20057 + v14251)
  t360 = (v20121 - v20117)
  t361 = (v20117 + v20048)
  t362 = (v20145 + v20137)
  t363 = (v20189 - v20180)
  t364 = (v20199 + v20191)
  t365 = (v20267 + v20261)
  t366 = (v21114 * v21106)
  t367 = (v21122 - v21116)
  t368 = (v21130 + v21138)
  t369 = (v21116 + v21096)
  t370 = (v21154 - v21116)
  t371 = (v21205 * v21207)
  t372 = (v21207 + v21213)
  t373 = (v21209 - v21225)
  t374 = (v21229 + v21213)
  t375 = (v21215 - v21225)
  t376 = (v21279 + v21271)
  t377 = (v21308 - v21310)
  t378 = (v21334 - v21326)
  t379 = (v21344 + v21336)
  t380 = (v21368 - v21360)
  t381 = (v21378 + v21370)
  t382 = (v21400 - v21392)
  t383 = (v21410 + v21402)
  t384 = (v21392 + v14186)
  t385 = (v21432 + v21424)
  t386 = (v21461 * v21463)
  t387 = (v21469 * v21463)
  t388 = (v21475 + v21471)
  t389 = (v21497 + v21489)
  t390 = (v21511 + v21519)
  t391 = (v21535 + v21527)
  t392 = (v21557 + v21549)
  t393 = (v21571 + v21519)
  t394 = (v21465 + v14225)
  t395 = (v21639 + v19160)
  t396 = (v21655 + v21647)
  t397 = extract<63:56>(v2059)
  t398 = extract<55:48>(v2059)
  t399 = extract<47:40>(v2059)
  t400 = extract<39:32>(v2059)
  t401 = extract<31:24>(v2059)
  t402 = extract<23:16>(v2059)
  t403 = extract<15:8>(v2059)
  t404 = extract<63:56>(v2050)
  t405 = extract<55:48>(v2050)
  t406 = extract<47:40>(v2050)
  t407 = extract<39:32>(v2050)
  t408 = extract<31:24>(v2050)
  t409 = extract<23:16>(v2050)
  t410 = extract<15:8>(v2050)
  t411 = extract<63:56>(v2056)
  t412 = extract<55:48>(v2056)
  t413 = extract<47:40>(v2056)
  t414 = extract<39:32>(v2056)
  t415 = extract<31:24>(v2056)
  t416 = extract<23:16>(v2056)
  t417 = extract<15:8>(v2056)
  t418 = extract<63:56>(v2048)
  t419 = extract<55:48>(v2048)
  t420 = extract<47:40>(v2048)
  t421 = extract<39:32>(v2048)
  t422 = extract<31:24>(v2048)
  t423 = extract<23:16>(v2048)
  t424 = extract<15:8>(v2048)
  t425 = extract<63:56>(v2049)
  t426 = extract<55:48>(v2049)
  t427 = extract<47:40>(v2049)
  t428 = extract<39:32>(v2049)
  t429 = extract<31:24>(v2049)
  t430 = extract<23:16>(v2049)
  t431 = extract<15:8>(v2049)
  t432 = extract<63:56>(v2055)
  t433 = extract<55:48>(v2055)
  t434 = extract<47:40>(v2055)
  t435 = extract<39:32>(v2055)
  t436 = extract<31:24>(v2055)
  t437 = extract<23:16>(v2055)
  t438 = extract<15:8>(v2055)
  t439 = extract<63:56>(v2054)
  t440 = extract<55:48>(v2054)
  t441 = extract<47:40>(v2054)
  t442 = extract<39:32>(v2054)
  t443 = extract<31:24>(v2054)
  t444 = extract<23:16>(v2054)
  t445 = extract<15:8>(v2054)
  t446 = extract<63:56>(v2051)
  t447 = extract<55:48>(v2051)
  t448 = extract<47:40>(v2051)
  t449 = extract<39:32>(v2051)
  t450 = extract<31:24>(v2051)
  t451 = extract<23:16>(v2051)
  t452 = extract<15:8>(v2051)
  t453 = extract<63:56>(v2247)
  t454 = extract<55:48>(v2247)
  t455 = extract<47:40>(v2247)
  t456 = extract<39:32>(v2247)
  t457 = extract<31:24>(v2247)
  t458 = extract<23:16>(v2247)
  t459 = extract<15:8>(v2247)
  t460 = extract<63:56>(v2058)
  t461 = extract<55:48>(v2058)
  t462 = extract<47:40>(v2058)
  t463 = extract<39:32>(v2058)
  t464 = extract<31:24>(v2058)
  t465 = extract<23:16>(v2058)
  t466 = extract<15:8>(v2058)
  t467 = extract<63:56>(v2053)
  t468 = extract<55:48>(v2053)
  t469 = extract<47:40>(v2053)
  t470 = extract<39:32>(v2053)
  t471 = extract<31:24>(v2053)
  t472 = extract<23:16>(v2053)
  t473 = extract<15:8>(v2053)
  t474 = extract<63:56>(v2057)
  t475 = extract<55:48>(v2057)
  t476 = extract<47:40>(v2057)
  t477 = extract<39:32>(v2057)
  t478 = extract<31:24>(v2057)
  t479 = extract<23:16>(v2057)
  t480 = extract<15:8>(v2057)
  t481 = extract<63:56>(v2809)
  t482 = extract<55:48>(v2809)
  t483 = extract<47:40>(v2809)
  t484 = extract<39:32>(v2809)
  t485 = extract<31:24>(v2809)
  t486 = extract<23:16>(v2809)
  t487 = extract<15:8>(v2809)
  t488 = extract<63:56>(v2792)
  t489 = extract<55:48>(v2792)
  t490 = extract<47:40>(v2792)
  t491 = extract<39:32>(v2792)
  t492 = extract<31:24>(v2792)
  t493 = extract<23:16>(v2792)
  t494 = extract<15:8>(v2792)
  t495 = extract<63:56>(v2950)
  t496 = extract<55:48>(v2950)
  t497 = extract<47:40>(v2950)
  t498 = extract<39:32>(v2950)
  t499 = extract<31:24>(v2950)
  t500 = extract<23:16>(v2950)
  t501 = extract<15:8>(v2950)
  t502 = extract<63:56>(v3788)
  t503 = extract<55:48>(v3788)
  t504 = extract<47:40>(v3788)
  t505 = extract<39:32>(v3788)
  t506 = extract<31:24>(v3788)
  t507 = extract<23:16>(v3788)
  t508 = extract<15:8>(v3788)
  t509 = extract<63:56>(v4228)
  t510 = extract<55:48>(v4228)
  t511 = extract<47:40>(v4228)
  t512 = extract<39:32>(v4228)
  t513 = extract<31:24>(v4228)
  t514 = extract<23:16>(v4228)
  t515 = extract<15:8>(v4228)
  t516 = extract<63:56>(v4620)
  t517 = extract<55:48>(v4620)
  t518 = extract<47:40>(v4620)
  t519 = extract<39:32>(v4620)
  t520 = extract<31:24>(v4620)
  t521 = extract<23:16>(v4620)
  t522 = extract<15:8>(v4620)
  t523 = extract<63:56>(v4633)
  t524 = extract<55:48>(v4633)
  t525 = extract<47:40>(v4633)
  t526 = extract<39:32>(v4633)
  t527 = extract<31:24>(v4633)
  t528 = extract<23:16>(v4633)
  t529 = extract<15:8>(v4633)
  t530 = extract<63:56>(v4646)
  t531 = extract<55:48>(v4646)
  t532 = extract<47:40>(v4646)
  t533 = extract<39:32>(v4646)
  t534 = extract<31:24>(v4646)
  t535 = extract<23:16>(v4646)
  t536 = extract<15:8>(v4646)
  t537 = extract<63:56>(v4672)
  t538 = extract<55:48>(v4672)
  t539 = extract<47:40>(v4672)
  t540 = extract<39:32>(v4672)
  t541 = extract<31:24>(v4672)
  t542 = extract<23:16>(v4672)
  t543 = extract<15:8>(v4672)
  t544 = extract<63:56>(v4698)
  t545 = extract<55:48>(v4698)
  t546 = extract<47:40>(v4698)
  t547 = extract<39:32>(v4698)
  t548 = extract<31:24>(v4698)
  t549 = extract<23:16>(v4698)
  t550 = extract<15:8>(v4698)
  t551 = extract<63:56>(v5018)
  t552 = extract<55:48>(v5018)
  t553 = extract<47:40>(v5018)
  t554 = extract<39:32>(v5018)
  t555 = extract<31:24>(v5018)
  t556 = extract<23:16>(v5018)
  t557 = extract<15:8>(v5018)
  t558 = extract<63:56>(v5409)
  t559 = extract<55:48>(v5409)
  t560 = extract<47:40>(v5409)
  t561 = extract<39:32>(v5409)
  t562 = extract<31:24>(v5409)
  t563 = extract<23:16>(v5409)
  t564 = extract<15:8>(v5409)
  t565 = extract<63:56>(v6027)
  t566 = extract<55:48>(v6027)
  t567 = extract<47:40>(v6027)
  t568 = extract<39:32>(v6027)
  t569 = extract<31:24>(v6027)
  t570 = extract<23:16>(v6027)
  t571 = extract<15:8>(v6027)
  t572 = extract<63:56>(v6031)
  t573 = extract<55:48>(v6031)
  t574 = extract<47:40>(v6031)
  t575 = extract<39:32>(v6031)
  t576 = extract<31:24>(v6031)
  t577 = extract<23:16>(v6031)
  t578 = extract<15:8>(v6031)
  t579 = extract<63:56>(v6051)
  t580 = extract<55:48>(v6051)
  t581 = extract<47:40>(v6051)
  t582 = extract<39:32>(v6051)
  t583 = extract<31:24>(v6051)
  t584 = extract<23:16>(v6051)
  t585 = extract<15:8>(v6051)
  t586 = extract<63:56>(v6047)
  t587 = extract<55:48>(v6047)
  t588 = extract<47:40>(v6047)
  t589 = extract<39:32>(v6047)
  t590 = extract<31:24>(v6047)
  t591 = extract<23:16>(v6047)
  t592 = extract<15:8>(v6047)
  t593 = extract<63:56>(v6005)
  t594 = extract<55:48>(v6005)
  t595 = extract<47:40>(v6005)
  t596 = extract<39:32>(v6005)
  t597 = extract<31:24>(v6005)
  t598 = extract<23:16>(v6005)
  t599 = extract<15:8>(v6005)
  t600 = extract<63:56>(v6061)
  t601 = extract<55:48>(v6061)
  t602 = extract<47:40>(v6061)
  t603 = extract<39:32>(v6061)
  t604 = extract<31:24>(v6061)
  t605 = extract<23:16>(v6061)
  t606 = extract<15:8>(v6061)
  t607 = extract<63:56>(v6039)
  t608 = extract<55:48>(v6039)
  t609 = extract<47:40>(v6039)
  t610 = extract<39:32>(v6039)
  t611 = extract<31:24>(v6039)
  t612 = extract<23:16>(v6039)
  t613 = extract<15:8>(v6039)
  t614 = extract<63:56>(v6380)
  t615 = extract<55:48>(v6380)
  t616 = extract<47:40>(v6380)
  t617 = extract<39:32>(v6380)
  t618 = extract<31:24>(v6380)
  t619 = extract<23:16>(v6380)
  t620 = extract<15:8>(v6380)
  t621 = extract<63:56>(v6374)
  t622 = extract<55:48>(v6374)
  t623 = extract<47:40>(v6374)
  t624 = extract<39:32>(v6374)
  t625 = extract<31:24>(v6374)
  t626 = extract<23:16>(v6374)
  t627 = extract<15:8>(v6374)
  t628 = extract<63:56>(v6320)
  t629 = extract<55:48>(v6320)
  t630 = extract<47:40>(v6320)
  t631 = extract<39:32>(v6320)
  t632 = extract<31:24>(v6320)
  t633 = extract<23:16>(v6320)
  t634 = extract<15:8>(v6320)
  t635 = extract<63:56>(v6395)
  t636 = extract<55:48>(v6395)
  t637 = extract<47:40>(v6395)
  t638 = extract<39:32>(v6395)
  t639 = extract<31:24>(v6395)
  t640 = extract<23:16>(v6395)
  t641 = extract<15:8>(v6395)
  t642 = extract<63:56>(v6392)
  t643 = extract<55:48>(v6392)
  t644 = extract<47:40>(v6392)
  t645 = extract<39:32>(v6392)
  t646 = extract<31:24>(v6392)
  t647 = extract<23:16>(v6392)
  t648 = extract<15:8>(v6392)
  t649 = extract<63:56>(v6587)
  t650 = extract<55:48>(v6587)
  t651 = extract<47:40>(v6587)
  t652 = extract<39:32>(v6587)
  t653 = extract<31:24>(v6587)
  t654 = extract<23:16>(v6587)
  t655 = extract<15:8>(v6587)
  t656 = extract<63:56>(v6383)
  t657 = extract<55:48>(v6383)
  t658 = extract<47:40>(v6383)
  t659 = extract<39:32>(v6383)
  t660 = extract<31:24>(v6383)
  t661 = extract<23:16>(v6383)
  t662 = extract<15:8>(v6383)
  t663 = extract<63:56>(v6389)
  t664 = extract<55:48>(v6389)
  t665 = extract<47:40>(v6389)
  t666 = extract<39:32>(v6389)
  t667 = extract<31:24>(v6389)
  t668 = extract<23:16>(v6389)
  t669 = extract<15:8>(v6389)
  t670 = extract<63:56>(v6377)
  t671 = extract<55:48>(v6377)
  t672 = extract<47:40>(v6377)
  t673 = extract<39:32>(v6377)
  t674 = extract<31:24>(v6377)
  t675 = extract<23:16>(v6377)
  t676 = extract<15:8>(v6377)
  t677 = extract<63:56>(v7330)
  t678 = extract<55:48>(v7330)
  t679 = extract<47:40>(v7330)
  t680 = extract<39:32>(v7330)
  t681 = extract<31:24>(v7330)
  t682 = extract<23:16>(v7330)
  t683 = extract<15:8>(v7330)
  t684 = extract<63:56>(v7423)
  t685 = extract<55:48>(v7423)
  t686 = extract<47:40>(v7423)
  t687 = extract<39:32>(v7423)
  t688 = extract<31:24>(v7423)
  t689 = extract<23:16>(v7423)
  t690 = extract<15:8>(v7423)
  t691 = extract<63:56>(v7436)
  t692 = extract<55:48>(v7436)
  t693 = extract<47:40>(v7436)
  t694 = extract<39:32>(v7436)
  t695 = extract<31:24>(v7436)
  t696 = extract<23:16>(v7436)
  t697 = extract<15:8>(v7436)
  t698 = extract<63:56>(v7462)
  t699 = extract<55:48>(v7462)
  t700 = extract<47:40>(v7462)
  t701 = extract<39:32>(v7462)
  t702 = extract<31:24>(v7462)
  t703 = extract<23:16>(v7462)
  t704 = extract<15:8>(v7462)
  t705 = (v11036 - v11043)
  t706 = (extract<31:0>(v11060) & extract<31:0>(v10966))
  t707 = extract<63:56>(v11889)
  t708 = extract<55:48>(v11889)
  t709 = extract<47:40>(v11889)
  t710 = extract<39:32>(v11889)
  t711 = extract<31:24>(v11889)
  t712 = extract<23:16>(v11889)
  t713 = extract<15:8>(v11889)
  t714 = extract<63:56>(v12198)
  t715 = extract<55:48>(v12198)
  t716 = extract<47:40>(v12198)
  t717 = extract<39:32>(v12198)
  t718 = extract<31:24>(v12198)
  t719 = extract<23:16>(v12198)
  t720 = extract<15:8>(v12198)
  t721 = extract<63:56>(v12504)
  t722 = extract<55:48>(v12504)
  t723 = extract<47:40>(v12504)
  t724 = extract<39:32>(v12504)
  t725 = extract<31:24>(v12504)
  t726 = extract<23:16>(v12504)
  t727 = extract<15:8>(v12504)
  t728 = extract<63:56>(v12508)
  t729 = extract<55:48>(v12508)
  t730 = extract<47:40>(v12508)
  t731 = extract<39:32>(v12508)
  t732 = extract<31:24>(v12508)
  t733 = extract<23:16>(v12508)
  t734 = extract<15:8>(v12508)
  t735 = extract<63:56>(v12528)
  t736 = extract<55:48>(v12528)
  t737 = extract<47:40>(v12528)
  t738 = extract<39:32>(v12528)
  t739 = extract<31:24>(v12528)
  t740 = extract<23:16>(v12528)
  t741 = extract<15:8>(v12528)
  t742 = extract<63:56>(v12524)
  t743 = extract<55:48>(v12524)
  t744 = extract<47:40>(v12524)
  t745 = extract<39:32>(v12524)
  t746 = extract<31:24>(v12524)
  t747 = extract<23:16>(v12524)
  t748 = extract<15:8>(v12524)
  t749 = extract<63:56>(v12482)
  t750 = extract<55:48>(v12482)
  t751 = extract<47:40>(v12482)
  t752 = extract<39:32>(v12482)
  t753 = extract<31:24>(v12482)
  t754 = extract<23:16>(v12482)
  t755 = extract<15:8>(v12482)
  t756 = extract<63:56>(v12538)
  t757 = extract<55:48>(v12538)
  t758 = extract<47:40>(v12538)
  t759 = extract<39:32>(v12538)
  t760 = extract<31:24>(v12538)
  t761 = extract<23:16>(v12538)
  t762 = extract<15:8>(v12538)
  t763 = extract<63:56>(v12516)
  t764 = extract<55:48>(v12516)
  t765 = extract<47:40>(v12516)
  t766 = extract<39:32>(v12516)
  t767 = extract<31:24>(v12516)
  t768 = extract<23:16>(v12516)
  t769 = extract<15:8>(v12516)
  t770 = extract<63:56>(v12828)
  t771 = extract<55:48>(v12828)
  t772 = extract<47:40>(v12828)
  t773 = extract<39:32>(v12828)
  t774 = extract<31:24>(v12828)
  t775 = extract<23:16>(v12828)
  t776 = extract<15:8>(v12828)
  t777 = extract<63:56>(v12822)
  t778 = extract<55:48>(v12822)
  t779 = extract<47:40>(v12822)
  t780 = extract<39:32>(v12822)
  t781 = extract<31:24>(v12822)
  t782 = extract<23:16>(v12822)
  t783 = extract<15:8>(v12822)
  t784 = extract<63:56>(v12498)
  t785 = extract<55:48>(v12498)
  t786 = extract<47:40>(v12498)
  t787 = extract<39:32>(v12498)
  t788 = extract<31:24>(v12498)
  t789 = extract<23:16>(v12498)
  t790 = extract<15:8>(v12498)
  t791 = extract<63:56>(v12843)
  t792 = extract<55:48>(v12843)
  t793 = extract<47:40>(v12843)
  t794 = extract<39:32>(v12843)
  t795 = extract<31:24>(v12843)
  t796 = extract<23:16>(v12843)
  t797 = extract<15:8>(v12843)
  t798 = extract<63:56>(v12840)
  t799 = extract<55:48>(v12840)
  t800 = extract<47:40>(v12840)
  t801 = extract<39:32>(v12840)
  t802 = extract<31:24>(v12840)
  t803 = extract<23:16>(v12840)
  t804 = extract<15:8>(v12840)
  t805 = extract<63:56>(v13035)
  t806 = extract<55:48>(v13035)
  t807 = extract<47:40>(v13035)
  t808 = extract<39:32>(v13035)
  t809 = extract<31:24>(v13035)
  t810 = extract<23:16>(v13035)
  t811 = extract<15:8>(v13035)
  t812 = extract<63:56>(v12831)
  t813 = extract<55:48>(v12831)
  t814 = extract<47:40>(v12831)
  t815 = extract<39:32>(v12831)
  t816 = extract<31:24>(v12831)
  t817 = extract<23:16>(v12831)
  t818 = extract<15:8>(v12831)
  t819 = extract<63:56>(v12837)
  t820 = extract<55:48>(v12837)
  t821 = extract<47:40>(v12837)
  t822 = extract<39:32>(v12837)
  t823 = extract<31:24>(v12837)
  t824 = extract<23:16>(v12837)
  t825 = extract<15:8>(v12837)
  t826 = extract<63:56>(v12825)
  t827 = extract<55:48>(v12825)
  t828 = extract<47:40>(v12825)
  t829 = extract<39:32>(v12825)
  t830 = extract<31:24>(v12825)
  t831 = extract<23:16>(v12825)
  t832 = extract<15:8>(v12825)
  t833 = extract<63:56>(v14199)
  t834 = extract<55:48>(v14199)
  t835 = extract<47:40>(v14199)
  t836 = extract<39:32>(v14199)
  t837 = extract<31:24>(v14199)
  t838 = extract<23:16>(v14199)
  t839 = extract<15:8>(v14199)
  t840 = extract<63:56>(v14251)
  t841 = extract<55:48>(v14251)
  t842 = extract<47:40>(v14251)
  t843 = extract<39:32>(v14251)
  t844 = extract<31:24>(v14251)
  t845 = extract<23:16>(v14251)
  t846 = extract<15:8>(v14251)
  t847 = extract<63:56>(v14264)
  t848 = extract<55:48>(v14264)
  t849 = extract<47:40>(v14264)
  t850 = extract<39:32>(v14264)
  t851 = extract<31:24>(v14264)
  t852 = extract<23:16>(v14264)
  t853 = extract<15:8>(v14264)
  t854 = extract<63:56>(v14277)
  t855 = extract<55:48>(v14277)
  t856 = extract<47:40>(v14277)
  t857 = extract<39:32>(v14277)
  t858 = extract<31:24>(v14277)
  t859 = extract<23:16>(v14277)
  t860 = extract<15:8>(v14277)
  t861 = extract<63:56>(v14290)
  t862 = extract<55:48>(v14290)
  t863 = extract<47:40>(v14290)
  t864 = extract<39:32>(v14290)
  t865 = extract<31:24>(v14290)
  t866 = extract<23:16>(v14290)
  t867 = extract<15:8>(v14290)
  t868 = extract<63:56>(v14305)
  t869 = extract<55:48>(v14305)
  t870 = extract<47:40>(v14305)
  t871 = extract<39:32>(v14305)
  t872 = extract<31:24>(v14305)
  t873 = extract<23:16>(v14305)
  t874 = extract<15:8>(v14305)
  t875 = extract<63:56>(v14344)
  t876 = extract<55:48>(v14344)
  t877 = extract<47:40>(v14344)
  t878 = extract<39:32>(v14344)
  t879 = extract<31:24>(v14344)
  t880 = extract<23:16>(v14344)
  t881 = extract<15:8>(v14344)
  t882 = extract<63:56>(v14179)
  t883 = extract<55:48>(v14179)
  t884 = extract<47:40>(v14179)
  t885 = extract<39:32>(v14179)
  t886 = extract<31:24>(v14179)
  t887 = extract<23:16>(v14179)
  t888 = extract<15:8>(v14179)
  t889 = extract<63:56>(v14460)
  t890 = extract<55:48>(v14460)
  t891 = extract<47:40>(v14460)
  t892 = extract<39:32>(v14460)
  t893 = extract<31:24>(v14460)
  t894 = extract<23:16>(v14460)
  t895 = extract<15:8>(v14460)
  t896 = extract<63:56>(v14568)
  t897 = extract<55:48>(v14568)
  t898 = extract<47:40>(v14568)
  t899 = extract<39:32>(v14568)
  t900 = extract<31:24>(v14568)
  t901 = extract<23:16>(v14568)
  t902 = extract<15:8>(v14568)
  t903 = extract<63:56>(v14687)
  t904 = extract<55:48>(v14687)
  t905 = extract<47:40>(v14687)
  t906 = extract<39:32>(v14687)
  t907 = extract<31:24>(v14687)
  t908 = extract<23:16>(v14687)
  t909 = extract<15:8>(v14687)
  t910 = extract<63:56>(v14885)
  t911 = extract<55:48>(v14885)
  t912 = extract<47:40>(v14885)
  t913 = extract<39:32>(v14885)
  t914 = extract<31:24>(v14885)
  t915 = extract<23:16>(v14885)
  t916 = extract<15:8>(v14885)
  t917 = extract<63:56>(v15052)
  t918 = extract<55:48>(v15052)
  t919 = extract<47:40>(v15052)
  t920 = extract<39:32>(v15052)
  t921 = extract<31:24>(v15052)
  t922 = extract<23:16>(v15052)
  t923 = extract<15:8>(v15052)
  t924 = extract<63:56>(v15223)
  t925 = extract<55:48>(v15223)
  t926 = extract<47:40>(v15223)
  t927 = extract<39:32>(v15223)
  t928 = extract<31:24>(v15223)
  t929 = extract<23:16>(v15223)
  t930 = extract<15:8>(v15223)
  t931 = extract<63:56>(v15390)
  t932 = extract<55:48>(v15390)
  t933 = extract<47:40>(v15390)
  t934 = extract<39:32>(v15390)
  t935 = extract<31:24>(v15390)
  t936 = extract<23:16>(v15390)
  t937 = extract<15:8>(v15390)
  t938 = extract<63:56>(v15559)
  t939 = extract<55:48>(v15559)
  t940 = extract<47:40>(v15559)
  t941 = extract<39:32>(v15559)
  t942 = extract<31:24>(v15559)
  t943 = extract<23:16>(v15559)
  t944 = extract<15:8>(v15559)
  t945 = extract<63:56>(v15728)
  t946 = extract<55:48>(v15728)
  t947 = extract<47:40>(v15728)
  t948 = extract<39:32>(v15728)
  t949 = extract<31:24>(v15728)
  t950 = extract<23:16>(v15728)
  t951 = extract<15:8>(v15728)
  t952 = extract<31:0>(v14177)
  t953 = extract<63:56>(v14177)
  t954 = extract<55:48>(v14177)
  t955 = extract<47:40>(v14177)
  t956 = extract<39:32>(v14177)
  t957 = extract<31:24>(v14177)
  t958 = extract<23:16>(v14177)
  t959 = extract<15:8>(v14177)
  t960 = extract<63:56>(v15911)
  t961 = extract<55:48>(v15911)
  t962 = extract<47:40>(v15911)
  t963 = extract<39:32>(v15911)
  t964 = extract<31:24>(v15911)
  t965 = extract<23:16>(v15911)
  t966 = extract<15:8>(v15911)
  t967 = extract<63:56>(v16104)
  t968 = extract<55:48>(v16104)
  t969 = extract<47:40>(v16104)
  t970 = extract<39:32>(v16104)
  t971 = extract<31:24>(v16104)
  t972 = extract<23:16>(v16104)
  t973 = extract<15:8>(v16104)
  t974 = extract<63:56>(v16341)
  t975 = extract<55:48>(v16341)
  t976 = extract<47:40>(v16341)
  t977 = extract<39:32>(v16341)
  t978 = extract<31:24>(v16341)
  t979 = extract<23:16>(v16341)
  t980 = extract<15:8>(v16341)
  t981 = extract<31:0>((0x8 + v16509))
  t982 = (v16658 & 0x7fffff)
  t983 = (v16663 - 0x8)
  t984 = (extract<31:0>(v16675) + extract<31:0>(v16697))
  t985 = (v16699 & 0x7fffff)
  t986 = (extract<31:0>(v16747) & extract<31:0>(v16697))
  t987 = (v16749 + extract<31:0>(v16726))
  t988 = extract<63:56>(v17402)
  t989 = extract<55:48>(v17402)
  t990 = extract<47:40>(v17402)
  t991 = extract<39:32>(v17402)
  t992 = extract<31:24>(v17402)
  t993 = extract<23:16>(v17402)
  t994 = extract<15:8>(v17402)
  t995 = (v17497 - v17504)
  t996 = (extract<31:0>(v17516) & extract<31:0>(v17444))
  t997 = extract<63:56>(v17519)
  t998 = extract<55:48>(v17519)
  t999 = extract<47:40>(v17519)
  t1000 = extract<39:32>(v17519)
  t1001 = extract<31:24>(v17518)
  t1002 = extract<23:16>(v17518)
  t1003 = extract<15:8>(v17518)
  t1004 = extract<63:56>(v19160)
  t1005 = extract<55:48>(v19160)
  t1006 = extract<47:40>(v19160)
  t1007 = extract<39:32>(v19160)
  t1008 = extract<31:24>(v19160)
  t1009 = extract<23:16>(v19160)
  t1010 = extract<15:8>(v19160)
  t1011 = extract<63:56>(v19228)
  t1012 = extract<55:48>(v19228)
  t1013 = extract<47:40>(v19228)
  t1014 = extract<39:32>(v19228)
  t1015 = extract<31:24>(v19228)
  t1016 = extract<23:16>(v19228)
  t1017 = extract<15:8>(v19228)
  t1018 = extract<31:0>(v19247)
  t1019 = (v19249 & 0xd633a3d6)
  t1020 = extract<63:56>(v19314)
  t1021 = extract<55:48>(v19314)
  t1022 = extract<47:40>(v19314)
  t1023 = extract<39:32>(v19314)
  t1024 = (extract<31:0>(v19367) & 0x256bd8d)
  t1025 = (v19349 - v19342)
  t1026 = (extract<31:0>(v19358) + zext<?>(v19384))
  t1027 = (v19349 - v19399)
  t1028 = (v19390 - (v19374 + zext<?>(v19408)))
  t1029 = (v19414 + 0x112b5ec6)
  t1030 = extract<63:56>(v19519)
  t1031 = extract<55:48>(v19519)
  t1032 = extract<47:40>(v19519)
  t1033 = extract<39:32>(v19519)
  t1034 = extract<31:24>(v19519)
  t1035 = extract<23:16>(v19519)
  t1036 = extract<15:8>(v19519)
  t1037 = extract<63:56>(v19660)
  t1038 = extract<55:48>(v19660)
  t1039 = extract<47:40>(v19660)
  t1040 = extract<39:32>(v19660)
  t1041 = extract<31:24>(v19660)
  t1042 = extract<23:16>(v19660)
  t1043 = extract<15:8>(v19660)
  t1044 = extract<31:0>(v19720)
  t1045 = extract<63:56>(v19810)
  t1046 = extract<55:48>(v19810)
  t1047 = extract<47:40>(v19810)
  t1048 = extract<39:32>(v19810)
  t1049 = extract<31:24>(v19810)
  t1050 = extract<23:16>(v19810)
  t1051 = extract<15:8>(v19810)
  t1052 = extract<63:56>(v20025)
  t1053 = extract<55:48>(v20025)
  t1054 = extract<47:40>(v20025)
  t1055 = extract<39:32>(v20025)
  t1056 = extract<31:24>(v20025)
  t1057 = extract<23:16>(v20025)
  t1058 = extract<15:8>(v20025)
  t1059 = extract<63:56>(v20159)
  t1060 = extract<55:48>(v20159)
  t1061 = extract<47:40>(v20159)
  t1062 = extract<39:32>(v20159)
  t1063 = extract<31:24>(v20159)
  t1064 = extract<23:16>(v20159)
  t1065 = extract<15:8>(v20159)
  t1066 = extract<63:56>(v20275)
  t1067 = extract<55:48>(v20275)
  t1068 = extract<47:40>(v20275)
  t1069 = extract<39:32>(v20275)
  t1070 = extract<31:24>(v20275)
  t1071 = extract<23:16>(v20275)
  t1072 = extract<15:8>(v20275)
  t1073 = extract<63:56>(v20829)
  t1074 = extract<55:48>(v20829)
  t1075 = extract<47:40>(v20829)
  t1076 = extract<39:32>(v20829)
  t1077 = extract<31:24>(v20829)
  t1078 = extract<23:16>(v20829)
  t1079 = extract<15:8>(v20829)
  t1080 = extract<63:56>(v20842)
  t1081 = extract<55:48>(v20842)
  t1082 = extract<47:40>(v20842)
  t1083 = extract<39:32>(v20842)
  t1084 = extract<31:24>(v20842)
  t1085 = extract<23:16>(v20842)
  t1086 = extract<15:8>(v20842)
  t1087 = extract<63:56>(v20855)
  t1088 = extract<55:48>(v20855)
  t1089 = extract<47:40>(v20855)
  t1090 = extract<39:32>(v20855)
  t1091 = extract<31:24>(v20855)
  t1092 = extract<23:16>(v20855)
  t1093 = extract<15:8>(v20855)
  t1094 = extract<63:56>(v19634)
  t1095 = extract<55:48>(v19634)
  t1096 = extract<47:40>(v19634)
  t1097 = extract<39:32>(v19634)
  t1098 = extract<31:24>(v19634)
  t1099 = extract<23:16>(v19634)
  t1100 = extract<15:8>(v19634)
  t1101 = extract<63:56>(v20879)
  t1102 = extract<55:48>(v20879)
  t1103 = extract<47:40>(v20879)
  t1104 = extract<39:32>(v20879)
  t1105 = extract<31:24>(v20879)
  t1106 = extract<23:16>(v20879)
  t1107 = extract<15:8>(v20879)
  t1108 = extract<63:56>(v20892)
  t1109 = extract<55:48>(v20892)
  t1110 = extract<47:40>(v20892)
  t1111 = extract<39:32>(v20892)
  t1112 = extract<31:24>(v20892)
  t1113 = extract<23:16>(v20892)
  t1114 = extract<15:8>(v20892)
  t1115 = extract<63:56>(v20916)
  t1116 = extract<55:48>(v20916)
  t1117 = extract<47:40>(v20916)
  t1118 = extract<39:32>(v20916)
  t1119 = extract<31:24>(v20916)
  t1120 = extract<23:16>(v20916)
  t1121 = extract<15:8>(v20916)
  t1122 = extract<63:56>(v20929)
  t1123 = extract<55:48>(v20929)
  t1124 = extract<47:40>(v20929)
  t1125 = extract<39:32>(v20929)
  t1126 = extract<31:24>(v20929)
  t1127 = extract<23:16>(v20929)
  t1128 = extract<15:8>(v20929)
  t1129 = extract<63:56>(v20942)
  t1130 = extract<55:48>(v20942)
  t1131 = extract<47:40>(v20942)
  t1132 = extract<39:32>(v20942)
  t1133 = extract<31:24>(v20942)
  t1134 = extract<23:16>(v20942)
  t1135 = extract<15:8>(v20942)
  t1136 = extract<63:56>(v21186)
  t1137 = extract<55:48>(v21186)
  t1138 = extract<47:40>(v21186)
  t1139 = extract<39:32>(v21186)
  t1140 = extract<31:24>(v21186)
  t1141 = extract<23:16>(v21186)
  t1142 = extract<15:8>(v21186)
  t1143 = extract<63:56>(v21289)
  t1144 = extract<55:48>(v21289)
  t1145 = extract<47:40>(v21289)
  t1146 = extract<39:32>(v21289)
  t1147 = extract<31:24>(v21289)
  t1148 = extract<23:16>(v21289)
  t1149 = extract<15:8>(v21289)
  t1150 = extract<63:56>(v21442)
  t1151 = extract<55:48>(v21442)
  t1152 = extract<47:40>(v21442)
  t1153 = extract<39:32>(v21442)
  t1154 = extract<31:24>(v21442)
  t1155 = extract<23:16>(v21442)
  t1156 = extract<15:8>(v21442)
  t1157 = extract<7:0>(v21745)
  t1158 = (0x2 * extract<7:0>(v21745))
  t1159 = (0x3 * extract<7:0>(v21745))
  t1160 = (0x4 * extract<7:0>(v21745))
  t1161 = (0x5 * extract<7:0>(v21745))
  t1162 = (0x6 * extract<7:0>(v21745))
  t1163 = (0x7 * extract<7:0>(v21745))
  t1164 = (0x8 * extract<7:0>(v21745))
  t1165 = (0x9 * extract<7:0>(v21745))
  t1166 = (0xa * extract<7:0>(v21745))
  t1167 = (0xb * extract<7:0>(v21745))
  t1168 = (0xc * extract<7:0>(v21745))
  t1169 = (0xd * extract<7:0>(v21745))
  t1170 = (0xe * extract<7:0>(v21745))
  t1171 = (0xf * extract<7:0>(v21745))
  t1172 = (0x10 * extract<7:0>(v21745))
  t1173 = (0x11 * extract<7:0>(v21745))
  t1174 = (0x12 * extract<7:0>(v21745))
  t1175 = (0x13 * extract<7:0>(v21745))
  t1176 = (0x14 * extract<7:0>(v21745))
  t1177 = (0x15 * extract<7:0>(v21745))
  t1178 = (0x16 * extract<7:0>(v21745))
  t1179 = (0x17 * extract<7:0>(v21745))
  t1180 = (0x18 * extract<7:0>(v21745))
  t1181 = (0x19 * extract<7:0>(v21745))
  t1182 = (0x1a * extract<7:0>(v21745))
  t1183 = (0x1b * extract<7:0>(v21745))
  t1184 = (0x1c * extract<7:0>(v21745))
  t1185 = (0x1d * extract<7:0>(v21745))
  t1186 = (0x1e * extract<7:0>(v21745))
  t1187 = (0x1f * extract<7:0>(v21745))
  t1188 = (0x20 * extract<7:0>(v21745))
  t1189 = (0x21 * extract<7:0>(v21745))
  t1190 = (0x22 * extract<7:0>(v21745))
  t1191 = (0x23 * extract<7:0>(v21745))
  t1192 = (0x24 * extract<7:0>(v21745))
  t1193 = (0x25 * extract<7:0>(v21745))
  t1194 = (0x26 * extract<7:0>(v21745))
  t1195 = (0x27 * extract<7:0>(v21745))
  t1196 = (0x28 * extract<7:0>(v21745))
  t1197 = (0x29 * extract<7:0>(v21745))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1814be433: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a64b88: mov rbp, rsp
    rbp = v2770;

    // 0x180a64b92: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x180a64b9a: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x180a64ba2: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180a64bbe: sub rax, r8
    rax = t1;

    // 0x180a64bc9: sub rax, r9
    rax = t2;

    // 0x180a64bd6: add rcx, rax
    rcx = t3;

    // 0x180a64c1c: imul rcx, rdx
    rcx = v2849;

    // 0x180a64c20: add r9, r8
    r9 = t4;

    // 0x180a64c23: add r9, rcx
    r9 = t5;

    // 0x180a64c4d: mov rsi, rdi
    rsi = v2794;

    // 0x180a64c50: xor rdi, rdx
    rdi = v2999;

    // 0x180a64c57: mov rcx, rdi
    rcx = v3010;

    // 0x180a64c5e: mov r11, rdi
    r11 = v3010;

    // 0x180a64c72: mov r9, rsi
    r9 = v3001;

    // 0x180a64c75: mov r10, rsi
    r10 = v3001;

    // 0x180a64c78: xor r9, r8
    r9 = v3039;

    // 0x180a64c7f: mov rcx, r9
    rcx = v3052;

    // 0x180a64c86: mov rsi, r9
    rsi = v3052;

    // 0x180a64ca8: mov r8, r10
    r8 = v3043;

    // 0x180a64cab: xor r8, rdi
    r8 = v3103;

    // 0x180a64cb2: mov rcx, r8
    rcx = v3114;

    // 0x180a64cb9: mov rdx, r8
    rdx = v3114;

    // 0x180a64cd7: mov r8, r10
    r8 = v3043;

    // 0x180a64ce1: xor r8, rdi
    r8 = v3161;

    // 0x180a64ce8: mov rcx, r8
    rcx = v3183;

    // 0x180a64cef: mov r9, r8
    r9 = v3183;

    // 0x180a64d44: mov r9, r10
    r9 = v3043;

    // 0x180a64d47: xor r9, r8
    r9 = v3292;

    // 0x180a64d4e: mov rcx, r9
    rcx = v3303;

    // 0x180a64d55: mov r10, r9
    r10 = v3303;

    // 0x180a64d7c: mov r10, rsi
    r10 = v3367;

    // 0x180a64d7f: mov r15, qword ptr [r12 + 0xb8]
    r15 = v2054;

    // 0x180a64d95: mov r9, r15
    r9 = v3371;

    // 0x180a64d98: xor r9, r8
    r9 = t6;

    // 0x180a64d9b: imul r9, r8
    r9 = t7;

    // 0x180a64d9f: mov rcx, r9
    rcx = v3395;

    // 0x180a64da2: shr rcx, 0x3c
    rcx = t8;

    // 0x180a64da6: mov rsi, r9
    rsi = v3395;

    // 0x180a64da9: shr rsi, 0x20
    rsi = t9;

    // 0x180a64dad: shr rsi, cl
    rsi = t10;

    // 0x180a64db3: mov rbx, r10
    rbx = v3424;

    // 0x180a64dba: xor rsi, r9
    rsi = t11;

    // 0x180a64dbd: imul rsi, r8
    rsi = t12;

    // 0x180a64dcb: mov r8, r15
    r8 = v3371;

    // 0x180a64dce: xor r8, rdi
    r8 = t13;

    // 0x180a64dd1: imul r8, rdi
    r8 = t14;

    // 0x180a64dd5: mov rcx, r8
    rcx = v3466;

    // 0x180a64dd8: shr rcx, 0x3c
    rcx = t15;

    // 0x180a64ddc: mov r9, r8
    r9 = v3466;

    // 0x180a64ddf: shr r9, 0x20
    r9 = t16;

    // 0x180a64de3: shr r9, cl
    r9 = t17;

    // 0x180a64de6: xor r9, r8
    r9 = t18;

    // 0x180a64de9: imul r9, rdi
    r9 = t19;

    // 0x180a64ded: xor r9, rsi
    r9 = t20;

    // 0x180a64dfa: xor rdi, r9
    rdi = t21;

    // 0x180a64e07: mov r10, r15
    r10 = v3371;

    // 0x180a64e0a: xor r10, r9
    r10 = t22;

    // 0x180a64e0d: imul r10, r9
    r10 = t23;

    // 0x180a64e11: mov rcx, r10
    rcx = v3533;

    // 0x180a64e14: shr rcx, 0x3c
    rcx = t24;

    // 0x180a64e18: mov r8, r10
    r8 = v3533;

    // 0x180a64e1b: shr r8, 0x20
    r8 = t25;

    // 0x180a64e1f: shr r8, cl
    r8 = t26;

    // 0x180a64e22: xor r8, r10
    r8 = t27;

    // 0x180a64e25: imul r8, r9
    r8 = t28;

    // 0x180a64e29: xor r8, rsi
    r8 = t29;

    // 0x180a64e36: mov r10, r15
    r10 = v3371;

    // 0x180a64e39: xor r10, r9
    r10 = t30;

    // 0x180a64e3c: imul r10, r9
    r10 = t31;

    // 0x180a64e40: mov rcx, r10
    rcx = v3591;

    // 0x180a64e43: shr rcx, 0x3c
    rcx = t32;

    // 0x180a64e47: mov r11, r10
    r11 = v3591;

    // 0x180a64e4a: shr r11, 0x20
    r11 = t33;

    // 0x180a64e4e: shr r11, cl
    r11 = t34;

    // 0x180a64e5b: xor rcx, r8
    rcx = t35;

    // 0x180a64e5e: or rcx, rdi
    rcx = t36;

    // 0x180a64e61: xor r11, r10
    r11 = t37;

    // 0x180a64e64: imul r11, r9
    r11 = t38;

    // 0x180a64e68: xor r11, rsi
    r11 = t39;

    // 0x180a64e75: xor r8, r11
    r8 = t40;

    // 0x180a64e93: sub rdi, rdx
    rdi = v3687;

    // 0x180a64e9d: or r8, rcx
    r8 = t41;

    // 0x180a64ea0: sete r9b
    r9 = t42;

    // 0x180a64ea4: mov r10, r9
    r10 = v3715;

    // 0x180a64eb1: mov r9, r15
    r9 = v3371;

    // 0x180a64eb4: xor r9, r8
    r9 = t43;

    // 0x180a64eb7: imul r9, r8
    r9 = t44;

    // 0x180a64ebb: mov rcx, r9
    rcx = v3730;

    // 0x180a64ebe: shr rcx, 0x3c
    rcx = t45;

    // 0x180a64ec2: mov r11, r9
    r11 = v3730;

    // 0x180a64ec5: shr r11, 0x20
    r11 = t46;

    // 0x180a64ec9: shr r11, cl
    r11 = t47;

    // 0x180a64ed6: xor r11, r9
    r11 = t48;

    // 0x180a64ed9: imul r11, r8
    r11 = t49;

    // 0x180a64edd: xor r11, rsi
    r11 = t50;

    // 0x180a64ee7: add rdi, rdx
    rdi = v3663;

    // 0x180a64eea: mov rax, r11
    rax = v3788;

    // 0x180a64eed: sub rax, rdi
    rax = v3814;

    // 0x180a64efa: add rbx, rax
    rbx = t51;

    // 0x180a64f01: add rbx, rdi
    rbx = v3806;

    // 0x180a64f04: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180a64f13: mov r8, rax
    r8 = v3846;

    // 0x180a64f16: xor r8, rsi
    r8 = t52;

    // 0x180a64f19: imul r8, rsi
    r8 = t53;

    // 0x180a64f1d: mov rcx, r8
    rcx = v3859;

    // 0x180a64f20: shr rcx, 0x3c
    rcx = t54;

    // 0x180a64f24: mov rdi, r8
    rdi = v3859;

    // 0x180a64f27: shr rdi, 0x20
    rdi = t55;

    // 0x180a64f2b: shr rdi, cl
    rdi = t56;

    // 0x180a64f38: mov r10, rax
    r10 = v3846;

    // 0x180a64f3b: xor r10, r9
    r10 = t57;

    // 0x180a64f3e: imul r10, r9
    r10 = t58;

    // 0x180a64f42: mov rcx, r10
    rcx = v3899;

    // 0x180a64f45: shr rcx, 0x3c
    rcx = t59;

    // 0x180a64f49: mov rdx, r10
    rdx = v3899;

    // 0x180a64f4c: shr rdx, 0x20
    rdx = t60;

    // 0x180a64f50: shr rdx, cl
    rdx = t61;

    // 0x180a64f53: xor rdi, r8
    rdi = t62;

    // 0x180a64f56: imul rdi, rsi
    rdi = t63;

    // 0x180a64f5a: xor rdx, r10
    rdx = t64;

    // 0x180a64f5d: imul rdx, r9
    rdx = t65;

    // 0x180a64f61: xor rdi, rdx
    rdi = t66;

    // 0x180a64f6e: xor rsi, rdi
    rsi = t67;

    // 0x180a64f7b: mov r8, rax
    r8 = v3846;

    // 0x180a64f7e: xor r8, rdi
    r8 = t68;

    // 0x180a64f81: imul r8, rdi
    r8 = t69;

    // 0x180a64f85: mov rcx, r8
    rcx = v3977;

    // 0x180a64f88: shr rcx, 0x3c
    rcx = t70;

    // 0x180a64f8c: mov r9, r8
    r9 = v3977;

    // 0x180a64f8f: shr r9, 0x20
    r9 = t71;

    // 0x180a64f93: shr r9, cl
    r9 = t72;

    // 0x180a64f96: xor r9, r8
    r9 = t73;

    // 0x180a64f99: imul r9, rdi
    r9 = t74;

    // 0x180a64f9d: xor r9, rdx
    r9 = t75;

    // 0x180a64faa: xor rdi, r9
    rdi = t76;

    // 0x180a64fb7: mov r9, rax
    r9 = v3846;

    // 0x180a64fba: xor r9, r8
    r9 = t77;

    // 0x180a64fbd: imul r9, r8
    r9 = t78;

    // 0x180a64fc1: mov rcx, r9
    rcx = v4044;

    // 0x180a64fc4: shr rcx, 0x3c
    rcx = t79;

    // 0x180a64fc8: mov r10, r9
    r10 = v4044;

    // 0x180a64fcb: shr r10, 0x20
    r10 = t80;

    // 0x180a64fcf: shr r10, cl
    r10 = t81;

    // 0x180a64fd2: or rdi, rsi
    rdi = t82;

    // 0x180a64fd5: xor r10, r9
    r10 = t83;

    // 0x180a64fd8: imul r10, r8
    r10 = t84;

    // 0x180a64fdc: xor r10, rdx
    r10 = t85;

    // 0x180a64fe9: xor rcx, r10
    rcx = t86;

    // 0x180a64fef: mov r14, qword ptr [rbp - 8]
    r14 = v2874;

    // 0x180a65000: sub r11, rbx
    r11 = v4118;

    // 0x180a65011: or rcx, rdi
    rcx = t87;

    // 0x180a65014: sete sil
    rsi = t88;

    // 0x180a65029: xor rax, rsi
    rax = t89;

    // 0x180a6502c: imul rax, rsi
    rax = t90;

    // 0x180a65030: mov rcx, rax
    rcx = v4188;

    // 0x180a65033: shr rcx, 0x3c
    rcx = t91;

    // 0x180a65037: mov rdi, rax
    rdi = v4188;

    // 0x180a6503a: shr rdi, 0x20
    rdi = t92;

    // 0x180a6503e: shr rdi, cl
    rdi = t93;

    // 0x180a65041: xor rdi, rax
    rdi = t94;

    // 0x180a65044: imul rdi, rsi
    rdi = t95;

    // 0x180a65048: xor rdi, rdx
    rdi = t96;

    // 0x180a65052: mov rax, rdi
    rax = v4228;

    // 0x180a65055: sub rax, rbx
    rax = v4246;

    // 0x180a65058: sub rax, r11
    rax = v4248;

    // 0x180a65065: add r8, rax
    r8 = t97;

    // 0x180a65072: mov rax, r15
    rax = v3371;

    // 0x180a65075: xor rax, rsi
    rax = t98;

    // 0x180a65078: imul rax, rsi
    rax = t99;

    // 0x180a6507c: mov rcx, rax
    rcx = v4285;

    // 0x180a6507f: shr rcx, 0x3c
    rcx = t100;

    // 0x180a65083: mov rdx, rax
    rdx = v4285;

    // 0x180a65086: shr rdx, 0x20
    rdx = t101;

    // 0x180a6508a: shr rdx, cl
    rdx = t102;

    // 0x180a6508d: xor rdx, rax
    rdx = t103;

    // 0x180a6509a: mov r10, r15
    r10 = v3371;

    // 0x180a6509d: xor r10, rdi
    r10 = t104;

    // 0x180a650a0: imul r10, rdi
    r10 = t105;

    // 0x180a650a4: mov rcx, r10
    rcx = v4332;

    // 0x180a650a7: shr rcx, 0x3c
    rcx = t106;

    // 0x180a650ab: mov rax, r10
    rax = v4332;

    // 0x180a650ae: shr rax, 0x20
    rax = t107;

    // 0x180a650b2: shr rax, cl
    rax = t108;

    // 0x180a650b5: imul rdx, rsi
    rdx = t109;

    // 0x180a650b9: xor rax, r10
    rax = t110;

    // 0x180a650bc: imul rax, rdi
    rax = t111;

    // 0x180a650c0: xor rdx, rax
    rdx = t112;

    // 0x180a650cd: mov rdi, r15
    rdi = v3371;

    // 0x180a650d0: xor rdi, rsi
    rdi = t113;

    // 0x180a650d3: imul rdi, rsi
    rdi = t114;

    // 0x180a650d7: mov rcx, rdi
    rcx = v4394;

    // 0x180a650da: shr rcx, 0x3c
    rcx = t115;

    // 0x180a650de: mov r10, rdi
    r10 = v4394;

    // 0x180a650e1: shr r10, 0x20
    r10 = t116;

    // 0x180a650e5: shr r10, cl
    r10 = t117;

    // 0x180a650f2: xor rcx, rdx
    rcx = t118;

    // 0x180a650f5: xor r10, rdi
    r10 = t119;

    // 0x180a650f8: imul r10, rsi
    r10 = t120;

    // 0x180a650fc: xor r10, rax
    r10 = t121;

    // 0x180a65109: xor rsi, r10
    rsi = t122;

    // 0x180a6510c: or rsi, rcx
    rsi = t123;

    // 0x180a65119: mov rdi, r15
    rdi = v3371;

    // 0x180a6511c: mov r12, r15
    r12 = v3371;

    // 0x180a6511f: xor rdi, rdx
    rdi = t124;

    // 0x180a65122: imul rdi, rdx
    rdi = t125;

    // 0x180a65126: mov rcx, rdi
    rcx = v4479;

    // 0x180a65129: shr rcx, 0x3c
    rcx = t126;

    // 0x180a6512d: mov r10, rdi
    r10 = v4479;

    // 0x180a65130: shr r10, 0x20
    r10 = t127;

    // 0x180a65134: shr r10, cl
    r10 = t128;

    // 0x180a65137: xor r10, rdi
    r10 = t129;

    // 0x180a6513a: imul r10, rdx
    r10 = t130;

    // 0x180a6513e: xor r10, rax
    r10 = t131;

    // 0x180a6514b: xor rcx, r10
    rcx = t132;

    // 0x180a65152: mov r14, qword ptr [rbp - 0xb0]
    r14 = v2986;

    // 0x180a6515c: mov r15, r13
    r15 = v2796;

    // 0x180a65166: add rdx, rbx
    rdx = v3838;

    // 0x180a65173: sub r13, rdx
    r13 = v4562;

    // 0x180a65185: or rcx, rsi
    rcx = t133;

    // 0x180a65188: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2673;

    // 0x180a65193: mov rsi, qword ptr [rcx]
    rsi = v2710;

    // 0x180a6519a: mov rsi, qword ptr [rcx + 0x38]
    rsi = v2050;

    // 0x180a651a2: mov rsi, qword ptr [rcx + 0x78]
    rsi = v2048;

    // 0x180a651ad: mov rsi, qword ptr [rcx + 0x80]
    rsi = v2049;

    // 0x180a651b8: mov rsi, qword ptr [rcx + 0xc0]
    rsi = v2398;

    // 0x180a651c3: mov rsi, qword ptr [rcx + 0xc8]
    rsi = v2051;

    // 0x180a651df: mov rsi, qword ptr [rcx + 0x120]
    rsi = v2058;

    // 0x180a651ea: mov rcx, qword ptr [rcx + 0x50]
    rcx = v2234;

    // 0x180a651fc: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2950;

    // 0x180a65204: sete r9b
    r9 = t134;

    // 0x180a65215: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2809;

    // 0x180a65219: sub rdi, rcx
    rdi = t135;

    // 0x180a65226: add rsi, rdi
    rsi = t136;

    // 0x180a65229: imul rsi, qword ptr [rbp - 0x18]
    rsi = v4770;

    // 0x180a6522e: add rcx, qword ptr [rbp - 0x20]
    rcx = t137;

    // 0x180a65232: add rcx, rsi
    rcx = t138;

    // 0x180a65267: mov rdi, r12
    rdi = v4470;

    // 0x180a6526a: xor rdi, rsi
    rdi = t139;

    // 0x180a6526d: imul rdi, rsi
    rdi = t140;

    // 0x180a65271: mov rcx, rdi
    rcx = v4841;

    // 0x180a65274: shr rcx, 0x3c
    rcx = t141;

    // 0x180a65278: mov r10, rdi
    r10 = v4841;

    // 0x180a6527b: shr r10, 0x20
    r10 = t142;

    // 0x180a6527f: shr r10, cl
    r10 = t143;

    // 0x180a65282: xor r10, rdi
    r10 = t144;

    // 0x180a65285: imul r10, rsi
    r10 = t145;

    // 0x180a65289: xor r10, rax
    r10 = t146;

    // 0x180a6528c: sub r10, rbx
    r10 = v4881;

    // 0x180a6528f: sub r10, r11
    r10 = v4888;

    // 0x180a65292: sub r10, r8
    r10 = v4896;

    // 0x180a65295: sub r10, r13
    r10 = v4904;

    // 0x180a652a2: add rax, r10
    rax = t147;

    // 0x180a652a5: add rdx, qword ptr [rbp - 0x58]
    rdx = v4607;

    // 0x180a652a9: add rdx, r13
    rdx = v4930;

    // 0x180a652bc: mov rsi, r14
    rsi = v4539;

    // 0x180a652c3: mov r14, r9
    r14 = v4956;

    // 0x180a652c6: add r8, rax
    r8 = v4948;

    // 0x180a652f0: mov rax, qword ptr [rbp - 0x38]
    rax = v4646;

    // 0x180a652f4: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4659;

    // 0x180a652f8: sub rax, rcx
    rax = t148;

    // 0x180a652fb: sub rax, rdx
    rax = t149;

    // 0x180a65309: mov rax, rcx
    rax = v5008;

    // 0x180a65331: mov r13, qword ptr [rcx + rdx]
    r13 = v4809;

    // 0x180a65339: mov rax, qword ptr [rbp - 0x40]
    rax = v2673;

    // 0x180a6534a: mov rax, qword ptr [rbp - 0x30]
    rax = v3248;

    // 0x180a65351: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3669;

    // 0x180a6535c: add r15, rax
    r15 = v5143;

    // 0x180a6535f: mov rax, qword ptr [rbp - 0x90]
    rax = v3788;

    // 0x180a65366: sub rax, r15
    rax = t150;

    // 0x180a65373: add rsi, rax
    rsi = t151;

    // 0x180a65376: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3759;

    // 0x180a6538f: mov r9, qword ptr [rbp - 0x68]
    r9 = v3424;

    // 0x180a653a1: add r10, rbx
    r10 = v5212;

    // 0x180a653a4: mov rax, rcx
    rax = v5153;

    // 0x180a653ab: sub rbx, r10
    rbx = v5208;

    // 0x180a653b8: add rcx, rbx
    rcx = v5236;

    // 0x180a653c3: or rdi, rax
    rdi = v5222;

    // 0x180a653c6: mov rcx, r12
    rcx = v4470;

    // 0x180a653c9: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4620;

    // 0x180a653cd: sub rsi, r12
    rsi = t152;

    // 0x180a653d0: mov r12, qword ptr [rbp - 0x60]
    r12 = v4128;

    // 0x180a653d4: mov rdx, r12
    rdx = v5280;

    // 0x180a653d7: or rdx, qword ptr [rbp - 8]
    rdx = v4161;

    // 0x180a653db: or rdx, rdi
    rdx = v5261;

    // 0x180a653de: mov r11, qword ptr [rbp - 0x48]
    r11 = v4572;

    // 0x180a653e2: mov r8, r11
    r8 = v5298;

    // 0x180a653e9: or r8, r14
    r8 = v4969;

    // 0x180a653ec: or r8, r9
    r8 = v5206;

    // 0x180a653ef: mov rax, r9
    rax = v5206;

    // 0x180a653f2: or r8, rdx
    r8 = v5291;

    // 0x180a653f5: mov r9, rdx
    r9 = v5291;

    // 0x180a653f8: or r9, rax
    r9 = v5327;

    // 0x180a653fb: mov rdx, r9
    rdx = v5338;

    // 0x180a65402: mov rax, qword ptr [rbp - 0x80]
    rax = v4698;

    // 0x180a65406: sub rax, rcx
    rax = t153;

    // 0x180a65409: sub rax, rdx
    rax = v5353;

    // 0x180a6540c: sub rsi, rdx
    rsi = v5272;

    // 0x180a6540f: add rdx, rcx
    rdx = v5268;

    // 0x180a65416: add rdx, rax
    rdx = v5377;

    // 0x180a65419: sub rsi, rax
    rsi = v5369;

    // 0x180a65420: add rsi, rdx
    rsi = v5389;

    // 0x180a65423: mov r11, qword ptr [rbp - 0x40]
    r11 = v2673;

    // 0x180a6542b: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3043;

    // 0x180a65432: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4633;

    // 0x180a65439: sub rdx, rsi
    rdx = v5432;

    // 0x180a6543c: mov r14, qword ptr [rbp - 0x68]
    r14 = v3424;

    // 0x180a65440: or rdi, r14
    rdi = v5442;

    // 0x180a65447: add rsi, rdi
    rsi = v5451;

    // 0x180a6544a: sub rcx, rsi
    rcx = v5268;

    // 0x180a65451: add rdi, rcx
    rdi = v5471;

    // 0x180a65454: sub rdx, rdi
    rdx = v5434;

    // 0x180a65457: sub r13, rsi
    r13 = v5109;

    // 0x180a6545a: sub r13, rcx
    r13 = v5491;

    // 0x180a6545d: add rcx, rsi
    rcx = v5455;

    // 0x180a65460: mov rax, rdx
    rax = v5483;

    // 0x180a65463: mov rsi, qword ptr [rbp - 8]
    rsi = v4161;

    // 0x180a6546b: sub r13, rax
    r13 = v5499;

    // 0x180a6546e: sub rdx, rax
    rdx = v5483;

    // 0x180a65471: add rcx, rax
    rcx = v5519;

    // 0x180a65474: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4572;

    // 0x180a6547c: sub rdx, r13
    rdx = v5531;

    // 0x180a6547f: add rcx, r13
    rcx = v5549;

    // 0x180a65482: mov r12, qword ptr [rbp - 0x10]
    r12 = v4969;

    // 0x180a6548a: add rcx, rdx
    rcx = v5571;

    // 0x180a6549b: add rax, qword ptr [rbp - 0x38]
    rax = t154;

    // 0x180a654a3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5037;

    // 0x180a654a7: sub rcx, r9
    rcx = v5608;

    // 0x180a654b7: sub rax, r9
    rax = v5596;

    // 0x180a654ba: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5058;

    // 0x180a654be: add rcx, r9
    rcx = v5636;

    // 0x180a654c5: sub rax, rdx
    rax = v5628;

    // 0x180a654c8: add rcx, rdx
    rcx = v5638;

    // 0x180a654dc: add rdx, rax
    rdx = v5668;

    // 0x180a654e6: mov rax, qword ptr [rbp - 0x98]
    rax = v4685;

    // 0x180a654ed: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4672;

    // 0x180a654f4: sub rcx, rax
    rcx = t155;

    // 0x180a654fb: add r8, rax
    r8 = v5699;

    // 0x180a65505: mov rax, qword ptr [rbp - 0xa8]
    rax = v4228;

    // 0x180a6550c: sub rax, r15
    rax = t156;

    // 0x180a6550f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5189;

    // 0x180a65513: sub rax, rdx
    rax = v5736;

    // 0x180a65516: mov rcx, rax
    rcx = v5746;

    // 0x180a65523: add rax, rcx
    rax = t157;

    // 0x180a6552a: add r15, rdx
    r15 = v5766;

    // 0x180a6553e: add rcx, rax
    rcx = v5784;

    // 0x180a65556: mov r8, qword ptr [rbp - 0x18]
    r8 = v5246;

    // 0x180a6555a: sub rbx, r8
    rbx = v5228;

    // 0x180a65567: add rcx, rbx
    rcx = v5831;

    // 0x180a6556f: sub rbx, rcx
    rbx = v5823;

    // 0x180a6557c: add rdx, rbx
    rdx = v5853;

    // 0x180a65583: sub rbx, rdx
    rbx = v5845;

    // 0x180a65590: add rsi, rbx
    rsi = v5875;

    // 0x180a65597: sub rbx, rsi
    rbx = v5867;

    // 0x180a655a4: add rdi, rbx
    rdi = v5897;

    // 0x180a655ab: add r10, rax
    r10 = v5817;

    // 0x180a655ae: add r10, r8
    r10 = v5821;

    // 0x180a655b1: add r10, rcx
    r10 = v5841;

    // 0x180a655b4: add r10, rdx
    r10 = v5863;

    // 0x180a655b7: add r10, rsi
    r10 = v5885;

    // 0x180a655ba: add r10, rdi
    r10 = v5907;

    // 0x180a655c7: add rax, r10
    rax = v5959;

    // 0x180a655ce: mov r12, r11
    r12 = v5417;

    // 0x180a655d8: pop rbp
    rbp = v2057;

    // 0x18039bf85: mov rsp, r12
    rsp = v5977;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5409;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5575;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5680;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5715;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18000d5f2: mov rdi, r9
    rdi = v6033;

    // 0x18000d5f5: mov r9, r8
    r9 = v6011;

    // 0x18000d5f8: mov rbx, rcx
    rbx = v6019;

    // 0x18000d619: mov r8, rdi
    r8 = v6187;

    // 0x18000d620: mov r13, r8
    r13 = v6201;

    // 0x18000d627: mov rcx, r8
    rcx = v6201;

    // 0x18000d7f3: mov rdi, rdx
    rdi = v6021;

    // 0x18000d809: mov r8, rbx
    r8 = v6191;

    // 0x18000d811: mov rcx, rdi
    rcx = v6274;

    // 0x18000d814: mov rdx, r9
    rdx = v6189;

    // 0x180291f30: mov rax, rcx
    rax = v6318;

    // 0x18000d826: pop rbx
    rbx = v6039;

    // 0x18000d827: pop rbp
    rbp = v6061;

    // 0x18000d828: pop rdi
    rdi = v6005;

    // 0x18000d829: pop rsi
    rsi = v6047;

    // 0x18000d82a: pop r12
    r12 = v6041;

    // 0x18000d82c: pop r13
    r13 = v6051;

    // 0x18000d82e: pop r14
    r14 = v6031;

    // 0x18000d830: pop r15
    r15 = v6027;

    // 0x180390143: pop rax
    rax = v6334;

    // 0x18039025e: pop rbx
    rbx = v6374;

    // 0x18039025f: pop rax
    rax = v6463;

    // 0x1803901b4: pop rax
    rax = v6590;

    // 0x181421471: mov rax, qword ptr [r12]
    rax = v7017;

    // 0x1807c0e31: mov rbp, rsp
    rbp = v7110;

    // 0x1807c0e3b: mov rax, qword ptr [r12]
    rax = v7050;

    // 0x1807c0e46: mov r11, qword ptr [r12 + 0x198]
    r11 = v7071;

    // 0x1807c0e7e: mov rdi, rdx
    rdi = v7187;

    // 0x1807c0ea2: imul rcx, rdi
    rcx = v7221;

    // 0x1807c0eca: mov r9, rdi
    r9 = v7264;

    // 0x1807c0ed1: mov r8, qword ptr [r12 + 0xc0]
    r8 = v6738;

    // 0x1807c0ee7: mov rsi, rdx
    rsi = v7283;

    // 0x1807c0efd: mov rdx, qword ptr [r12 + 8]
    rdx = v6380;

    // 0x1807c0f09: mov rbx, r8
    rbx = v7279;

    // 0x1807c0f13: mov rcx, qword ptr [r12 + 0x38]
    rcx = v6311;

    // 0x1807c0f20: add rax, rdi
    rax = v7364;

    // 0x1807c0f23: mov rcx, qword ptr [r12 + 0x50]
    rcx = v6574;

    // 0x1807c0f2f: mov rcx, qword ptr [r12 + 0x78]
    rcx = v6318;

    // 0x1807c0f3b: mov rcx, qword ptr [r12 + 0x80]
    rcx = v6320;

    // 0x1807c0f4a: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v6395;

    // 0x1807c0f59: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v6350;

    // 0x1807c0f68: mov rcx, qword ptr [r12 + 0x120]
    rcx = v6383;

    // 0x1807c0f77: mov rcx, qword ptr [r12 + 0x170]
    rcx = v6751;

    // 0x1807c0f9e: mov rdi, rax
    rdi = v7490;

    // 0x1807c0fa1: xor rdi, rsi
    rdi = v7492;

    // 0x1807c0fa8: mov rcx, rdi
    rcx = v7503;

    // 0x1807c0faf: mov rdx, rdi
    rdx = v7503;

    // 0x1807c0fc3: mov r9, rax
    r9 = v7490;

    // 0x1807c0fc6: xor r9, r8
    r9 = v7532;

    // 0x1807c0fcd: mov rcx, r9
    rcx = v7543;

    // 0x1807c0fd4: mov r10, r9
    r10 = v7543;

    // 0x1807c0ff9: mov r13, r11
    r13 = v7145;

    // 0x1807c100a: mov r15, rcx
    r15 = v7618;

    // 0x1807c1039: mov r10, rax
    r10 = v7490;

    // 0x1807c103c: xor r10, r8
    r10 = v7664;

    // 0x1807c1043: mov rcx, r10
    rcx = v7675;

    // 0x1807c104a: mov r14, r10
    r14 = v7675;

    // 0x1807c105e: mov rdi, rdx
    rdi = v7579;

    // 0x1807c1081: mov r10, rax
    r10 = v7490;

    // 0x1807c1084: xor r10, r8
    r10 = v7754;

    // 0x1807c108b: mov rcx, r10
    rcx = v7765;

    // 0x1807c1092: mov r14, r10
    r14 = v7765;

    // 0x1807c10d1: mov rcx, r15
    rcx = v7626;

    // 0x1807c10d4: mov rdx, r15
    rdx = v7626;

    // 0x1807c10de: mov r13, rdi
    r13 = v7856;

    // 0x1807c10ff: mov r14, rax
    r14 = v7490;

    // 0x1807c1102: xor r14, rbx
    r14 = v7909;

    // 0x1807c1109: mov rcx, r14
    rcx = v7920;

    // 0x1807c1110: mov r10, r14
    r10 = v7920;

    // 0x1807c1117: shr r10, cl
    r10 = v7935;

    // 0x1807c112e: mov r12, rax
    r12 = v7490;

    // 0x1807c1131: xor r12, r15
    r12 = v7956;

    // 0x1807c1138: mov rcx, r12
    rcx = v7978;

    // 0x1807c113f: mov r14, r12
    r14 = v7978;

    // 0x1807c1161: mov r15, rax
    r15 = v7490;

    // 0x1807c1164: xor r15, rbx
    r15 = v8029;

    // 0x1807c116b: mov rcx, r15
    rcx = v8040;

    // 0x1807c1172: mov r12, r15
    r12 = v8040;

    // 0x1807c11ad: mov r15, rax
    r15 = v7490;

    // 0x1807c11b0: xor r15, rbx
    r15 = v8112;

    // 0x1807c11b7: mov rcx, r15
    rcx = v8123;

    // 0x1807c11be: mov r12, r15
    r12 = v8123;

    // 0x1807c11ed: imul rbx, rdi
    rbx = v8199;

    // 0x1807c11f8: mov rdx, rax
    rdx = v7490;

    // 0x1807c11fb: mov r14, rax
    r14 = v7490;

    // 0x1807c120c: mov r10, rax
    r10 = v7490;

    // 0x1807c1212: mov r12, rax
    r12 = v7490;

    // 0x1807c122b: sub r9, rax
    r9 = v8271;

    // 0x1807c1246: mov r12, rax
    r12 = v7490;

    // 0x1807c127f: imul r8, rax
    r8 = v7901;

    // 0x1807c1292: sub r11, rcx
    r11 = v8440;

    // 0x1807c1295: mov r13, qword ptr [rbp - 0x60]
    r13 = v7279;

    // 0x1807c129c: add rsi, rcx
    rsi = v8462;

    // 0x1807c12a4: add rsi, r11
    rsi = v8470;

    // 0x1807c12bf: mov r8, rdx
    r8 = v8214;

    // 0x1807c12c2: add rax, rdx
    rax = v8494;

    // 0x1807c12ec: mov r15, rcx
    r15 = v8492;

    // 0x1807c12f3: mov rsi, rcx
    rsi = v8492;

    // 0x1807c12f6: mov r10, rcx
    r10 = v8492;

    // 0x1807c12fc: mov rax, rcx
    rax = v8492;

    // 0x1807c1305: mov rcx, r8
    rcx = v8496;

    // 0x1807c1308: mov r9, r8
    r9 = v8496;

    // 0x1807c130f: sub rcx, r10
    rcx = v8594;

    // 0x1807c1312: mov rbx, r10
    rbx = v8568;

    // 0x1807c131c: mov r8, rcx
    r8 = v8609;

    // 0x1807c1350: sub rbx, r9
    rbx = v8617;

    // 0x1807c135a: mov rax, rbx
    rax = v8726;

    // 0x1807c1398: or r14, r8
    r14 = v8632;

    // 0x1807c13a5: mov rax, r14
    rax = v8859;

    // 0x1807c13a8: xor rax, r10
    rax = v8866;

    // 0x1807c13af: mov rcx, rax
    rcx = v8877;

    // 0x1807c13b6: mov r11, rax
    r11 = v8877;

    // 0x1807c13cd: mov rdi, r14
    rdi = v8859;

    // 0x1807c13d0: xor rdi, rax
    rdi = v8913;

    // 0x1807c13d7: mov rcx, rdi
    rcx = v8924;

    // 0x1807c13de: mov r8, rdi
    r8 = v8924;

    // 0x1807c1400: mov rdi, r14
    rdi = v8859;

    // 0x1807c1403: xor rdi, rax
    rdi = v8975;

    // 0x1807c140a: mov rcx, rdi
    rcx = v8986;

    // 0x1807c1411: mov r9, rdi
    r9 = v8986;

    // 0x1807c144c: xor r14, rdi
    r14 = v9058;

    // 0x1807c1453: mov rcx, r14
    rcx = v9067;

    // 0x1807c145a: mov r9, r14
    r9 = v9067;

    // 0x1807c1496: mov r9, qword ptr [rbp - 0x58]
    r9 = v8181;

    // 0x1807c149d: imul rcx, r12
    rcx = v8549;

    // 0x1807c14ae: mov rbx, qword ptr [rbp - 0x48]
    rbx = v7145;

    // 0x1807c14c2: mov r14, r13
    r14 = v8460;

    // 0x1807c14c5: mov rax, r13
    rax = v8460;

    // 0x1807c14ce: mov r11, qword ptr [rbp - 0x18]
    r11 = v7187;

    // 0x1807c14d2: imul rdx, r11
    rdx = v9222;

    // 0x1807c14dd: mov rax, r8
    rax = v9236;

    // 0x1807c14e9: mov r13, qword ptr [rbp - 0x10]
    r13 = v7264;

    // 0x1807c1506: mov rax, qword ptr [rbp - 0x30]
    rax = v7626;

    // 0x1807c151a: imul rdx, r9
    rdx = v9304;

    // 0x1807c154f: imul rdi, r11
    rdi = v9337;

    // 0x1807c1570: add rcx, rsi
    rcx = v9400;

    // 0x1807c158e: mov rdx, r14
    rdx = v9210;

    // 0x1807c15a1: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8496;

    // 0x1807c15a5: xor rsi, rax
    rsi = v9451;

    // 0x1807c15ac: mov rcx, rsi
    rcx = v9462;

    // 0x1807c15b3: mov r8, rsi
    r8 = v9462;

    // 0x1807c15ca: mov r10, rcx
    r10 = v9493;

    // 0x1807c15d4: mov r14, r8
    r14 = v9510;

    // 0x1807c15e1: mov rdx, rdi
    rdx = v9422;

    // 0x1807c15e4: xor rdx, rax
    rdx = v9516;

    // 0x1807c15eb: mov rcx, rdx
    rcx = v9527;

    // 0x1807c15f2: mov rsi, rdx
    rsi = v9527;

    // 0x1807c1600: mov r12, r14
    r12 = v9556;

    // 0x1807c161b: mov r14, rdi
    r14 = v9422;

    // 0x1807c161e: xor rdi, rax
    rdi = v9587;

    // 0x1807c1625: mov rcx, rdi
    rcx = v9598;

    // 0x1807c162c: mov rdx, rdi
    rdx = v9598;

    // 0x1807c1657: mov rdi, r14
    rdi = v9589;

    // 0x1807c165a: xor rdi, rsi
    rdi = v9654;

    // 0x1807c1661: mov rcx, rdi
    rcx = v9665;

    // 0x1807c1668: mov r8, rdi
    r8 = v9665;

    // 0x1807c16a1: imul rsi, r9
    rsi = v9738;

    // 0x1807c16b2: mov rdi, rbx
    rdi = v9191;

    // 0x1807c16be: mov r8, r11
    r8 = v9230;

    // 0x1807c16cb: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8407;

    // 0x1807c16e1: or rdi, r10
    rdi = v9806;

    // 0x1807c16e8: imul r9, rdi
    r9 = v9752;

    // 0x1807c16ff: mov r8, r14
    r8 = v9589;

    // 0x1807c1702: xor r8, rdi
    r8 = v9857;

    // 0x1807c1709: mov rcx, r8
    rcx = v9868;

    // 0x1807c1710: mov r10, r8
    r10 = v9868;

    // 0x1807c1737: mov r11, rdi
    r11 = v9932;

    // 0x1807c1744: mov r8, r14
    r8 = v9589;

    // 0x1807c1747: xor r8, rdi
    r8 = v9936;

    // 0x1807c174e: mov rcx, r8
    rcx = v9947;

    // 0x1807c1755: mov r10, r8
    r10 = v9947;

    // 0x1807c177e: mov rax, r10
    rax = v10007;

    // 0x1807c178e: mov r12, r14
    r12 = v9589;

    // 0x1807c1791: xor r12, r10
    r12 = v10037;

    // 0x1807c1798: mov rcx, r12
    rcx = v10048;

    // 0x1807c179f: mov rdx, r12
    rdx = v10048;

    // 0x1807c17a6: shr rdx, cl
    rdx = v10063;

    // 0x1807c17c7: sub r8, rdi
    r8 = v10093;

    // 0x1807c17db: mov r12, r14
    r12 = v9589;

    // 0x1807c17de: xor r12, r10
    r12 = v10120;

    // 0x1807c17e5: mov rcx, r12
    rcx = v10131;

    // 0x1807c17ec: mov rax, r12
    rax = v10131;

    // 0x1807c1817: mov r11, r14
    r11 = v9589;

    // 0x1807c181a: xor r11, rdx
    r11 = v10187;

    // 0x1807c1821: mov rcx, r11
    rcx = v10198;

    // 0x1807c1828: mov r12, r11
    r12 = v10198;

    // 0x1807c1849: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7145;

    // 0x1807c184d: mov r11, r13
    r11 = v9264;

    // 0x1807c1874: mov r11, r14
    r11 = v9589;

    // 0x1807c1877: mov r13, r14
    r13 = v9589;

    // 0x1807c187e: xor r11, r10
    r11 = v10298;

    // 0x1807c1885: mov rcx, r11
    rcx = v10322;

    // 0x1807c188c: mov r12, r11
    r12 = v10322;

    // 0x1807c18b4: mov r14, r10
    r14 = v10386;

    // 0x1807c18c1: mov r12, r13
    r12 = v10302;

    // 0x1807c18c4: xor r12, r11
    r12 = v10390;

    // 0x1807c18cb: mov rcx, r12
    rcx = v10401;

    // 0x1807c18d2: mov r13, r12
    r13 = v10401;

    // 0x1807c18f0: mov rax, r13
    rax = v10461;

    // 0x1807c18f6: sub rax, rdi
    rax = v10470;

    // 0x1807c18f9: sub rax, r8
    rax = v10478;

    // 0x1807c1913: add rsi, rdi
    rsi = v10512;

    // 0x1807c1916: add rsi, r8
    rsi = v10520;

    // 0x1807c192a: add rax, rcx
    rax = v10538;

    // 0x1807c1931: mov r12, qword ptr [rbp - 0x80]
    r12 = v9270;

    // 0x1807c193d: mov rdx, rcx
    rdx = v10571;

    // 0x1807c1940: or rdx, rax
    rdx = v10573;

    // 0x1807c1946: lea r10, [rcx + rdx]
    r10 = v10584;

    // 0x1807c1951: add rcx, rax
    rcx = v10573;

    // 0x1807c1973: or r10, rdx
    r10 = v10643;

    // 0x1807c1979: mov rdx, rcx
    rdx = v10666;

    // 0x1807c197c: or rdx, rax
    rdx = v10573;

    // 0x1807c1982: lea rdi, [rcx + rdx]
    rdi = v10677;

    // 0x1807c198d: add rcx, rax
    rcx = v10573;

    // 0x1807c19b2: mov rbx, qword ptr [rbp - 0x50]
    rbx = v7330;

    // 0x1807c19b6: mov r9, rbx
    r9 = v10752;

    // 0x1807c19b9: xor r9, rax
    r9 = t158;

    // 0x1807c19bc: imul r9, rax
    r9 = t159;

    // 0x1807c19c0: mov rcx, r9
    rcx = v10763;

    // 0x1807c19c3: shr rcx, 0x3c
    rcx = t160;

    // 0x1807c19c7: mov rsi, r9
    rsi = v10763;

    // 0x1807c19ca: shr rsi, 0x20
    rsi = t161;

    // 0x1807c19ce: shr rsi, cl
    rsi = t162;

    // 0x1807c19d1: or rdi, r8
    rdi = v10736;

    // 0x1807c19d4: xor rsi, r9
    rsi = t163;

    // 0x1807c19d7: imul rsi, rax
    rsi = t164;

    // 0x1807c19e5: mov r8, rbx
    r8 = v10752;

    // 0x1807c19e8: xor r8, rax
    r8 = t165;

    // 0x1807c19eb: imul r8, rax
    r8 = t166;

    // 0x1807c19ef: mov rcx, r8
    rcx = v10821;

    // 0x1807c19f2: shr rcx, 0x3c
    rcx = t167;

    // 0x1807c19f6: mov r9, r8
    r9 = v10821;

    // 0x1807c19f9: shr r9, 0x20
    r9 = t168;

    // 0x1807c19fd: shr r9, cl
    r9 = t169;

    // 0x1807c1a00: xor r9, r8
    r9 = t170;

    // 0x1807c1a03: imul r9, rax
    r9 = t171;

    // 0x1807c1a07: xor r9, rsi
    r9 = t172;

    // 0x1807c1a14: xor r8, r9
    r8 = t173;

    // 0x1807c1a21: mov r9, rbx
    r9 = v10752;

    // 0x1807c1a24: xor r9, rax
    r9 = t174;

    // 0x1807c1a27: imul r9, rax
    r9 = t175;

    // 0x1807c1a2b: mov rcx, r9
    rcx = v10888;

    // 0x1807c1a2e: shr rcx, 0x3c
    rcx = t176;

    // 0x1807c1a32: mov r11, r9
    r11 = v10888;

    // 0x1807c1a35: shr r11, 0x20
    r11 = t177;

    // 0x1807c1a39: shr r11, cl
    r11 = t178;

    // 0x1807c1a3c: xor r11, r9
    r11 = t179;

    // 0x1807c1a3f: imul r11, rax
    r11 = t180;

    // 0x1807c1a43: xor r11, rsi
    r11 = t181;

    // 0x1807c1a50: xor rcx, r11
    rcx = t182;

    // 0x1807c1a53: sub rdi, r10
    rdi = v10792;

    // 0x1807c1a58: or rcx, r8
    rcx = t183;

    // 0x1807c1a5b: sete al
    rax = t184;

    // 0x1807c1a68: mov r11, rbx
    r11 = v10752;

    // 0x1807c1a6b: xor r11, r8
    r11 = t185;

    // 0x1807c1a6e: imul r11, r8
    r11 = t186;

    // 0x1807c1a72: mov rcx, r11
    rcx = v10979;

    // 0x1807c1a75: shr rcx, 0x3c
    rcx = t187;

    // 0x1807c1a79: mov r9, r11
    r9 = v10979;

    // 0x1807c1a7c: shr r9, 0x20
    r9 = t188;

    // 0x1807c1a80: shr r9, cl
    r9 = t189;

    // 0x1807c1a8a: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v9721;

    // 0x1807c1a91: mov rdx, qword ptr [rbp - 0x78]
    rdx = v9589;

    // 0x1807c1a99: xor r9, r11
    r9 = t190;

    // 0x1807c1a9c: imul r9, r8
    r9 = t191;

    // 0x1807c1aa0: xor r9, rsi
    r9 = t192;

    // 0x1807c1ab2: sete sil
    rsi = t193;

    // 0x1807c1ab6: and esi, eax
    rsi = t194;

    // 0x1807c1ab8: or rsi, qword ptr [rbp - 0xc8]
    rsi = t195;

    // 0x1807c1ac7: mov r11, qword ptr [rbp - 0x28]
    r11 = v7372;

    // 0x1807c1acb: sub r11, rdx
    r11 = v11083;

    // 0x1807c1ace: mov r8, r11
    r8 = v11085;

    // 0x1807c1ad1: mov r14, qword ptr [rbp - 0x58]
    r14 = v8181;

    // 0x1807c1ad9: mov rbx, r12
    rbx = v10569;

    // 0x1807c1adc: sub rbx, rdx
    rbx = v11101;

    // 0x1807c1adf: sub rbx, r8
    rbx = v11103;

    // 0x1807c1ae7: mov rax, qword ptr [rbp - 0x48]
    rax = v7145;

    // 0x1807c1b1c: sub r11, r8
    r11 = v11085;

    // 0x1807c1b1f: sub r11, rbx
    r11 = v11198;

    // 0x1807c1b22: sub r9, rdx
    r9 = v11191;

    // 0x1807c1b25: sub r9, r8
    r9 = v11214;

    // 0x1807c1b28: add r8, r10
    r8 = v10659;

    // 0x1807c1b2b: add r8, rdi
    r8 = v11077;

    // 0x1807c1b2e: mov rax, r11
    rax = v11206;

    // 0x1807c1b31: mov r10, qword ptr [rbp - 0x30]
    r10 = v9978;

    // 0x1807c1b39: sub r9, rax
    r9 = v11222;

    // 0x1807c1b3c: sub r9, rbx
    r9 = v11254;

    // 0x1807c1b3f: add r8, rbx
    r8 = v11119;

    // 0x1807c1b42: mov rcx, r11
    rcx = v11206;

    // 0x1807c1b45: sub rcx, rax
    rcx = v11278;

    // 0x1807c1b48: add r8, rax
    r8 = v11250;

    // 0x1807c1b4b: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v10265;

    // 0x1807c1b56: sub rcx, r9
    rcx = v11280;

    // 0x1807c1b59: add r8, r9
    r8 = v11298;

    // 0x1807c1b5c: mov r9, qword ptr [rbp - 0x10]
    r9 = v10432;

    // 0x1807c1b64: add r8, rcx
    r8 = v11320;

    // 0x1807c1b67: mov r12, qword ptr [rbp - 0x108]
    r12 = v7013;

    // 0x1807c1b6e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10550;

    // 0x1807c1b8c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8407;

    // 0x1807c1b9d: mov rdx, qword ptr [rbp - 0x110]
    rdx = v7410;

    // 0x1807c1ba4: mov rax, qword ptr [rbp - 0x78]
    rax = v9589;

    // 0x1807c1ba8: sub rdx, rax
    rdx = v11410;

    // 0x1807c1bb2: mov rdi, qword ptr [rbp - 0x118]
    rdi = v7436;

    // 0x1807c1bb9: sub rdi, rax
    rdi = v11433;

    // 0x1807c1bbc: add rax, rcx
    rax = v11429;

    // 0x1807c1bbf: sub rdi, rcx
    rdi = v11435;

    // 0x1807c1bc2: sub rdx, rcx
    rdx = v11414;

    // 0x1807c1bc9: add rax, rdi
    rax = v11467;

    // 0x1807c1bcc: mov rcx, rdx
    rcx = v11459;

    // 0x1807c1bcf: sub rcx, rdi
    rcx = v11479;

    // 0x1807c1bd6: add rcx, rax
    rcx = v11471;

    // 0x1807c1bde: mov rax, qword ptr [rbp - 0xe8]
    rax = v8726;

    // 0x1807c1bf6: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v8747;

    // 0x1807c1c00: mov rcx, rax
    rcx = v11524;

    // 0x1807c1c03: mov rax, qword ptr [rbp - 0xd8]
    rax = v8793;

    // 0x1807c1c14: or rax, rcx
    rax = v11541;

    // 0x1807c1c1b: or r15, rdx
    r15 = v11531;

    // 0x1807c1c21: imul r15, rsi
    r15 = t196;

    // 0x1807c1c25: add r15, rax
    r15 = t197;

    // 0x1807c1c28: mov r8, qword ptr [rbp - 0x120]
    r8 = v7423;

    // 0x1807c1c2f: sub r8, r15
    r8 = t198;

    // 0x1807c1c32: mov rcx, r8
    rcx = v11603;

    // 0x1807c1c35: imul rcx, r14
    rcx = v11611;

    // 0x1807c1c39: mov r9, qword ptr [rbp - 0xf8]
    r9 = v8568;

    // 0x1807c1c40: sub r9, r15
    r9 = t199;

    // 0x1807c1c43: sub r9, rcx
    r9 = t200;

    // 0x1807c1c46: imul r9, qword ptr [rbp - 0xb8]
    r9 = v11627;

    // 0x1807c1c4e: mov r11, qword ptr [rbp - 0x60]
    r11 = v7279;

    // 0x1807c1c52: mov rdx, r11
    rdx = v11639;

    // 0x1807c1c55: sub rdx, r15
    rdx = t201;

    // 0x1807c1c58: add rdx, qword ptr [rbp - 0x100]
    rdx = t202;

    // 0x1807c1c5f: sub rdx, rcx
    rdx = t203;

    // 0x1807c1c62: sub rdx, r9
    rdx = t204;

    // 0x1807c1c6f: add rax, rdx
    rax = t205;

    // 0x1807c1c72: imul rax, qword ptr [rbp - 0xc0]
    rax = v11677;

    // 0x1807c1c84: mov r14, qword ptr [rbp - 0x48]
    r14 = v7145;

    // 0x1807c1c9c: sub rdx, r15
    rdx = t206;

    // 0x1807c1c9f: sub rdx, rcx
    rdx = t207;

    // 0x1807c1ca2: add rcx, r9
    rcx = t208;

    // 0x1807c1ca5: sub rdx, r9
    rdx = t209;

    // 0x1807c1ca8: sub r8, rcx
    r8 = t210;

    // 0x1807c1cab: add r15, rcx
    r15 = t211;

    // 0x1807c1cae: sub r8, rax
    r8 = t212;

    // 0x1807c1cb1: sub rdx, rax
    rdx = t213;

    // 0x1807c1cb4: add r15, rax
    r15 = t214;

    // 0x1807c1cb7: mov rax, r8
    rax = v11765;

    // 0x1807c1cbe: sub rdx, rax
    rdx = v11773;

    // 0x1807c1cc1: sub r8, rax
    r8 = v11765;

    // 0x1807c1cc4: add r15, rax
    r15 = v11781;

    // 0x1807c1ccb: mov r10, rbx
    r10 = v11296;

    // 0x1807c1cce: sub r8, rdx
    r8 = v11803;

    // 0x1807c1cd1: add r15, rdx
    r15 = v11811;

    // 0x1807c1cde: mov rcx, r14
    rcx = v11691;

    // 0x1807c1cef: mov r14, qword ptr [rbp - 0x80]
    r14 = v9270;

    // 0x1807c1cf6: mov rbx, qword ptr [rbp - 0x68]
    rbx = v8496;

    // 0x1807c1cfd: add r15, r8
    r15 = v11833;

    // 0x1807c1d08: sub rbx, r14
    rbx = v11882;

    // 0x1807c1d0f: mov r9, qword ptr [rbp - 0x128]
    r9 = v7462;

    // 0x1807c1d16: mov rsi, r11
    rsi = v11639;

    // 0x1807c1d19: sub r9, r11
    r9 = t215;

    // 0x1807c1d20: sub rsi, rdx
    rsi = v11922;

    // 0x1807c1d26: mov r11, qword ptr [rbp - 0x130]
    r11 = v7449;

    // 0x1807c1d2d: sub r11, rdx
    r11 = v11950;

    // 0x1807c1d3a: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8181;

    // 0x1807c1d3e: imul rax, rdi
    rax = v11960;

    // 0x1807c1d4c: imul rcx, rdi
    rcx = v11968;

    // 0x1807c1d50: imul rdi, r11
    rdi = v11952;

    // 0x1807c1d64: mov r15, qword ptr [rbp - 0x38]
    r15 = v9819;

    // 0x1807c1d68: imul r8, r15
    r8 = v11988;

    // 0x1807c1d72: mov rsi, r11
    rsi = v12010;

    // 0x1807c1d75: mov r11, qword ptr [rbp - 0x138]
    r11 = v7475;

    // 0x1807c1d7c: sub r11, rdx
    r11 = v12020;

    // 0x1807c1d82: add rdi, r14
    rdi = v11974;

    // 0x1807c1d85: add rdi, rbx
    rdi = v12038;

    // 0x1807c1d88: mov rdx, rsi
    rdx = v12018;

    // 0x1807c1d8b: mov r14, qword ptr [rbp - 0x30]
    r14 = v9978;

    // 0x1807c1d93: sub r11, rdx
    r11 = v12030;

    // 0x1807c1d9c: sub rsi, rdx
    rsi = v12018;

    // 0x1807c1d9f: add rdi, rdx
    rdi = v12078;

    // 0x1807c1da6: sub rsi, r11
    rsi = v12086;

    // 0x1807c1da9: add rdi, r11
    rdi = v12094;

    // 0x1807c1dac: mov r8, qword ptr [rbp - 0x10]
    r8 = v10432;

    // 0x1807c1db4: add rdi, rsi
    rdi = v12114;

    // 0x1807c1dbf: mov rsi, r9
    rsi = v11924;

    // 0x1807c1dc2: sub rsi, qword ptr [rbp - 0x50]
    rsi = t216;

    // 0x1807c1dd0: add rdx, rsi
    rdx = t217;

    // 0x1807c1ddf: or rsi, r8
    rsi = v12178;

    // 0x1807c1de2: mov r9, r8
    r9 = v12122;

    // 0x1807c1de5: imul rsi, rdx
    rsi = v12159;

    // 0x1807c1de9: add rsi, qword ptr [rbp - 0x28]
    rsi = t218;

    // 0x1807c1df5: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v10007;

    // 0x1807c1dfc: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v9556;

    // 0x1807c1e1a: sub r13, rdx
    r13 = v12243;

    // 0x1807c1e31: add rdi, rdx
    rdi = v12269;

    // 0x1807c1e45: add rdx, rsi
    rdx = v12287;

    // 0x1807c1e64: imul rdx, r15
    rdx = v12328;

    // 0x1807c1e7c: sub rcx, rsi
    rcx = v12340;

    // 0x1807c1e90: sub rcx, rdi
    rcx = v12362;

    // 0x1807c1ea7: add rdx, rsi
    rdx = v12406;

    // 0x1807c1eaa: add rdx, rdi
    rdx = v12414;

    // 0x1807c1ead: add rdx, r8
    rdx = v12422;

    // 0x1807c1ec8: pop rbp
    rbp = v6377;

    // 0x1803b41a1: mov rsp, r12
    rsp = v11332;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6380;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11324;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11493;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11889;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6023;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6395;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6392;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v12128;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6587;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6386;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v12198;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6389;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6751;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6377;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6336;

    // 0x180002790: mov rbx, r8
    rbx = v12488;

    // 0x180002793: mov rdi, rcx
    rdi = v12496;

    // 0x1800027a0: mov r8, rcx
    r8 = v12496;

    // 0x1800027a7: mov r13, r8
    r13 = v12672;

    // 0x1800027ae: mov rcx, r8
    rcx = v12672;

    // 0x1800027b8: xor r13, r8
    r13 = v12694;

    // 0x1800027bf: xor r13, rdi
    r13 = v12708;

    // 0x1800027de: xor r15, rax
    r15 = v12727;

    // 0x180002965: mov rdi, r9
    rdi = v12510;

    // 0x180002974: mov rcx, rdi
    rcx = v12745;

    // 0x180002977: mov r8, rbx
    r8 = v12664;

    // 0x180291f30: mov rax, rcx
    rax = v12767;

    // 0x180002987: pop rbx
    rbx = v12516;

    // 0x180002988: pop rbp
    rbp = v12538;

    // 0x180002989: pop rdi
    rdi = v12482;

    // 0x18000298a: pop rsi
    rsi = v12524;

    // 0x18000298b: pop r12
    r12 = v12518;

    // 0x18000298d: pop r13
    r13 = v12528;

    // 0x18000298f: pop r14
    r14 = v12508;

    // 0x180002991: pop r15
    r15 = v12504;

    // 0x180390143: pop rax
    rax = v12783;

    // 0x18039025e: pop rbx
    rbx = v12822;

    // 0x18039025f: pop rax
    rax = v12911;

    // 0x1803901b4: pop rax
    rax = v13038;

    // 0x1801b17a1: mov rax, qword ptr [r12]
    rax = v13465;

    // 0x180ea149c: mov rbp, rsp
    rbp = v13558;

    // 0x180ea14a6: mov r15, r12
    r15 = v13461;

    // 0x180ea14a9: mov rsi, qword ptr [r12 + 0x170]
    rsi = v13199;

    // 0x180ea14b8: mov r12, qword ptr [r12 + 0x198]
    r12 = v13519;

    // 0x180ea1520: mov rdx, rsi
    rdx = v13690;

    // 0x180ea152a: mov rcx, rdx
    rcx = v13703;

    // 0x180ea1531: mov rdi, rdx
    rdi = v13703;

    // 0x180ea154c: mov rdx, rsi
    rdx = v13690;

    // 0x180ea1556: mov rcx, rdx
    rcx = v13754;

    // 0x180ea155d: mov r9, rdx
    r9 = v13754;

    // 0x180ea1564: mov r13, qword ptr [r15 + 0xc0]
    r13 = v13186;

    // 0x180ea15c2: mov r8, rsi
    r8 = v13690;

    // 0x180ea15d0: mov rcx, r8
    rcx = v13891;

    // 0x180ea15d7: mov r10, r8
    r10 = v13891;

    // 0x180ea1602: mov r11, rdi
    r11 = v13966;

    // 0x180ea161d: mov rcx, rsi
    rcx = v13990;

    // 0x180ea1624: mov r10, rsi
    r10 = v13990;

    // 0x180ea1659: mov r9, qword ptr [rbp - 0x20]
    r9 = v13807;

    // 0x180ea166c: mov rsi, r13
    rsi = v13776;

    // 0x180ea1675: sub rax, rdi
    rax = v14092;

    // 0x180ea167b: add rdx, rdi
    rdx = v14108;

    // 0x180ea167e: mov r8, qword ptr [rbp - 0x70]
    r8 = v13658;

    // 0x180ea1682: or r8, r14
    r8 = v14124;

    // 0x180ea1685: imul rax, r8
    rax = v14100;

    // 0x180ea16b5: mov rdi, qword ptr [r15 + 0x120]
    rdi = v12831;

    // 0x180ea16bc: xor r10, rdi
    r10 = t219;

    // 0x180ea16bf: mov rax, qword ptr [r15]
    rax = v13498;

    // 0x180ea16c9: mov rax, qword ptr [r15 + 8]
    rax = v12828;

    // 0x180ea16d1: mov rax, qword ptr [r15 + 0x38]
    rax = v12769;

    // 0x180ea16d9: mov rax, qword ptr [r15 + 0x50]
    rax = v13022;

    // 0x180ea16e4: mov rax, qword ptr [r15 + 0x78]
    rax = v12767;

    // 0x180ea16ec: mov rax, qword ptr [r15 + 0x80]
    rax = v12498;

    // 0x180ea16f7: mov rax, qword ptr [r15 + 0xa0]
    rax = v12843;

    // 0x180ea1702: mov rax, qword ptr [r15 + 0xb8]
    rax = v12840;

    // 0x180ea170d: mov rax, qword ptr [r15 + 0xf0]
    rax = v13035;

    // 0x180ea171b: mov rax, qword ptr [r15 + 0xf8]
    rax = v12834;

    // 0x180ea1722: mov rbx, qword ptr [r15 + 0x138]
    rbx = v12837;

    // 0x180ea1749: mov rbx, qword ptr [r15 + 0x178]
    rbx = v12825;

    // 0x180ea177f: mov r13, r9
    r13 = v14072;

    // 0x180ea178d: sub r10, rbx
    r10 = v14397;

    // 0x180ea1793: add rdx, rbx
    rdx = v14413;

    // 0x180ea1796: imul r10, r8
    r10 = v14405;

    // 0x180ea17b7: xor rbx, rdi
    rbx = t220;

    // 0x180ea17ed: sub r10, rbx
    r10 = v14505;

    // 0x180ea17f3: add rdx, rbx
    rdx = v14521;

    // 0x180ea17f6: imul r10, r8
    r10 = v14513;

    // 0x180ea1817: xor rbx, rdi
    rbx = t221;

    // 0x180ea184d: sub r10, rbx
    r10 = v14609;

    // 0x180ea1850: imul r10, r8
    r10 = v14621;

    // 0x180ea185e: add rdx, rbx
    rdx = v14633;

    // 0x180ea187e: xor r8, rdi
    r8 = t222;

    // 0x180ea189c: mov rcx, r9
    rcx = v14072;

    // 0x180ea18af: mov r8, rsi
    r8 = v14082;

    // 0x180ea18d0: add rcx, r10
    rcx = v14758;

    // 0x180ea18d3: mov r9, qword ptr [rbp - 0xa8]
    r9 = v13628;

    // 0x180ea18ee: sub rdx, rcx
    rdx = v14793;

    // 0x180ea1932: xor rdx, rdi
    rdx = t223;

    // 0x180ea1935: and rbx, rdx
    rbx = t224;

    // 0x180ea1938: mov r15, qword ptr [rbp - 0x30]
    r15 = v14264;

    // 0x180ea193c: sub r15, rbx
    r15 = t225;

    // 0x180ea1943: add r15, rbx
    r15 = v14864;

    // 0x180ea1946: add rcx, rsi
    rcx = v14738;

    // 0x180ea195e: mov r10, r13
    r10 = v14389;

    // 0x180ea1985: add r10, rbx
    r10 = v14955;

    // 0x180ea199c: sub rcx, r10
    rcx = v14988;

    // 0x180ea19b5: shr rdx, cl
    rdx = t226;

    // 0x180ea19b8: mov rcx, qword ptr [rbp - 0x80]
    rcx = v14277;

    // 0x180ea19bc: sub rcx, rdx
    rcx = t227;

    // 0x180ea19c3: add rcx, rdx
    rcx = v15031;

    // 0x180ea19c6: add r10, rsi
    r10 = v14738;

    // 0x180ea19de: mov rcx, r13
    rcx = v14389;

    // 0x180ea1a05: add rcx, r10
    rcx = v15122;

    // 0x180ea1a0c: mov r15, r9
    r15 = v14778;

    // 0x180ea1a1f: sub rdx, rcx
    rdx = v15157;

    // 0x180ea1a49: xor rbx, rdi
    rbx = t228;

    // 0x180ea1a4c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v14305;

    // 0x180ea1a50: sub rdx, rbx
    rdx = t229;

    // 0x180ea1a57: add rdx, rbx
    rdx = v15202;

    // 0x180ea1a5a: add rcx, rsi
    rcx = v14738;

    // 0x180ea1a72: mov rcx, r13
    rcx = v14389;

    // 0x180ea1a99: add rcx, r10
    rcx = v15293;

    // 0x180ea1ab0: sub rdx, rcx
    rdx = v15326;

    // 0x180ea1ada: xor rbx, rdi
    rbx = t230;

    // 0x180ea1add: sub rax, rbx
    rax = t231;

    // 0x180ea1ae4: add rax, rbx
    rax = v15371;

    // 0x180ea1ae7: add rcx, rsi
    rcx = v14738;

    // 0x180ea1aff: mov rax, r13
    rax = v14389;

    // 0x180ea1b26: add rax, rdx
    rax = v15460;

    // 0x180ea1b3d: sub rcx, rax
    rcx = v15493;

    // 0x180ea1b67: xor r10, rdi
    r10 = t232;

    // 0x180ea1b6a: mov rcx, rdi
    rcx = v14177;

    // 0x180ea1b6d: sub rcx, r10
    rcx = t233;

    // 0x180ea1b74: add rcx, r10
    rcx = v15538;

    // 0x180ea1b77: add rax, rsi
    rax = v14738;

    // 0x180ea1b8f: mov rax, r13
    rax = v14389;

    // 0x180ea1bb6: add rax, rdx
    rax = v15629;

    // 0x180ea1bcd: sub rcx, rax
    rcx = v15662;

    // 0x180ea1bf7: xor r10, rdi
    r10 = t234;

    // 0x180ea1bfa: mov rcx, qword ptr [rbp - 0x28]
    rcx = v14199;

    // 0x180ea1bfe: sub rcx, r10
    rcx = t235;

    // 0x180ea1c05: add rcx, r10
    rcx = v15707;

    // 0x180ea1c08: add rax, rsi
    rax = v14738;

    // 0x180ea1c20: mov rax, r13
    rax = v14389;

    // 0x180ea1c47: add rax, rdx
    rax = v15798;

    // 0x180ea1c5e: sub rcx, rax
    rcx = v15831;

    // 0x180ea1c88: mov ecx, edi
    rcx = t236;

    // 0x180ea1c91: xor rcx, r10
    rcx = t237;

    // 0x180ea1c94: mov r10, qword ptr [rbp - 0xd0]
    r10 = v14344;

    // 0x180ea1c9b: sub r10, rcx
    r10 = t238;

    // 0x180ea1ca2: add r10, rcx
    r10 = v15890;

    // 0x180ea1ca5: add rax, rsi
    rax = v14738;

    // 0x180ea1cbd: mov rax, r13
    rax = v14389;

    // 0x180ea1ce4: add rax, rdx
    rax = v15981;

    // 0x180ea1d15: sub r10, rax
    r10 = v16033;

    // 0x180ea1d21: xor rdx, rdi
    rdx = t239;

    // 0x180ea1d24: shr rdx, cl
    rdx = t240;

    // 0x180ea1d34: mov r10, qword ptr [rbp - 0x88]
    r10 = v14290;

    // 0x180ea1d3b: sub r10, rdx
    r10 = t241;

    // 0x180ea1d42: add r10, rdx
    r10 = v16073;

    // 0x180ea1d45: add rax, rsi
    rax = v14738;

    // 0x180ea1d75: mov r9, rsi
    r9 = v14738;

    // 0x180ea1d85: mov rax, r13
    rax = v14389;

    // 0x180ea1dac: mov rdi, r11
    rdi = v14065;

    // 0x180ea1db3: add rax, rdx
    rax = v16226;

    // 0x180ea1dc3: mov rsi, qword ptr [rbp - 0x30]
    rsi = v14264;

    // 0x180ea1dc7: sub rcx, rsi
    rcx = t242;

    // 0x180ea1dd4: add rdx, rcx
    rdx = t243;

    // 0x180ea1dec: mov rbx, r10
    rbx = v16294;

    // 0x180ea1def: sub rcx, rax
    rcx = v16301;

    // 0x180ea1df2: add rax, r9
    rax = v16185;

    // 0x180ea1e02: mov r11, r14
    r11 = v13688;

    // 0x180ea1e0d: add rdx, rsi
    rdx = v16268;

    // 0x180ea1e52: add rax, rdx
    rax = v16406;

    // 0x180ea1e55: mov r9, qword ptr [rbp - 0xb8]
    r9 = v14082;

    // 0x180ea1e6c: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v14225;

    // 0x180ea1e76: mov r14, rsi
    r14 = v16428;

    // 0x180ea1e83: mov rdi, r15
    rdi = v15146;

    // 0x180ea1e8a: sub rdx, rax
    rdx = v16468;

    // 0x180ea1ea7: mov r15, qword ptr [rbp - 0x28]
    r15 = v14199;

    // 0x180ea1eab: mov rsi, r15
    rsi = v16509;

    // 0x180ea1eae: sub rsi, rdx
    rsi = t244;

    // 0x180ea1ebb: add r10, rsi
    r10 = t245;

    // 0x180ea1ec2: mov rsi, rbx
    rsi = v16303;

    // 0x180ea1ed2: sub rsi, r10
    rsi = v16556;

    // 0x180ea1ee2: add r10, rdx
    r10 = v16502;

    // 0x180ea1ef6: add rdx, rbx
    rdx = v16600;

    // 0x180ea1efd: mov rbx, r11
    rbx = v16331;

    // 0x180ea1f14: add rax, rsi
    rax = v16620;

    // 0x180ea1f1b: lea eax, [r15 + 8]
    rax = t246;

    // 0x180ea1f24: and eax, ecx
    rax = t247;

    // 0x180ea1f26: mov rcx, r15
    rcx = v16509;

    // 0x180ea1f29: mov r11, r15
    r11 = v16509;

    // 0x180ea1f2c: shr rcx, 0x17
    rcx = t248;

    // 0x180ea1f35: setb dl
    rdx = t249;

    // 0x180ea1f38: add ecx, edx
    rcx = t250;

    // 0x180ea1f3a: mov rsi, rcx
    rsi = v16700;

    // 0x180ea1f3d: shl rsi, 0x17
    rsi = t251;

    // 0x180ea1f41: or rax, rsi
    rax = t252;

    // 0x180ea1f44: mov rsi, r15
    rsi = v16509;

    // 0x180ea1f47: shr rsi, 0x2e
    rsi = t253;

    // 0x180ea1f54: sete r10b
    r10 = t254;

    // 0x180ea1f58: and r10d, edx
    r10 = t255;

    // 0x180ea1f5b: add r10d, esi
    r10 = t256;

    // 0x180ea1f5e: shl r10, 0x2e
    r10 = t257;

    // 0x180ea1f6c: and rax, r9
    rax = t258;

    // 0x180ea1f6f: or rax, r10
    rax = t259;

    // 0x180ea1f79: mov rcx, r13
    rcx = v16789;

    // 0x180ea1f7c: sub rcx, rax
    rcx = t260;

    // 0x180ea1f83: mov rsi, qword ptr [rbp - 0x10]
    rsi = v14212;

    // 0x180ea1f87: mov rdx, rsi
    rdx = v16805;

    // 0x180ea1f8a: sub rdx, rax
    rdx = t261;

    // 0x180ea1f8d: add rax, rcx
    rax = v16782;

    // 0x180ea1f90: sub rdx, rcx
    rdx = v16809;

    // 0x180ea1fbc: mov r15, rbx
    r15 = v16616;

    // 0x180ea1fd9: mov rdx, r10
    rdx = v16837;

    // 0x180ea1ff5: or r14, rdx
    r14 = v16896;

    // 0x180ea1ffb: mov rdx, r10
    rdx = v16837;

    // 0x180ea2004: mov rcx, rsi
    rcx = v16805;

    // 0x180ea2015: or r14, rdx
    r14 = v17016;

    // 0x180ea2018: mov rax, r13
    rax = v16789;

    // 0x180ea2026: mov r13, rax
    r13 = v17051;

    // 0x180ea2037: mov rdx, rcx
    rdx = v16988;

    // 0x180ea203a: mov rax, rcx
    rax = v16988;

    // 0x180ea2055: or rdx, rcx
    rdx = v17089;

    // 0x180ea2058: mov rsi, rdx
    rsi = v17126;

    // 0x180ea2065: mov r8, r11
    r8 = v16673;

    // 0x180ea2068: xor r8, rax
    r8 = t262;

    // 0x180ea206b: imul r8, rax
    r8 = t263;

    // 0x180ea206f: mov rcx, r8
    rcx = v17146;

    // 0x180ea2072: shr rcx, 0x3c
    rcx = t264;

    // 0x180ea2076: mov r9, r8
    r9 = v17146;

    // 0x180ea2079: shr r9, 0x20
    r9 = t265;

    // 0x180ea207d: shr r9, cl
    r9 = t266;

    // 0x180ea208a: mov rbx, r11
    rbx = v16673;

    // 0x180ea208d: xor rbx, r10
    rbx = t267;

    // 0x180ea2090: imul rbx, r10
    rbx = t268;

    // 0x180ea2094: mov rcx, rbx
    rcx = v17186;

    // 0x180ea2097: shr rcx, 0x3c
    rcx = t269;

    // 0x180ea209b: mov rdx, rbx
    rdx = v17186;

    // 0x180ea209e: shr rdx, 0x20
    rdx = t270;

    // 0x180ea20a2: shr rdx, cl
    rdx = t271;

    // 0x180ea20a5: xor r9, r8
    r9 = t272;

    // 0x180ea20a8: imul r9, rax
    r9 = t273;

    // 0x180ea20ac: xor rdx, rbx
    rdx = t274;

    // 0x180ea20af: imul rdx, r10
    rdx = t275;

    // 0x180ea20bd: mov r10, r11
    r10 = v16673;

    // 0x180ea20c0: xor r10, r8
    r10 = t276;

    // 0x180ea20c3: imul r10, r8
    r10 = t277;

    // 0x180ea20c7: mov rcx, r10
    rcx = v17248;

    // 0x180ea20ca: shr rcx, 0x3c
    rcx = t278;

    // 0x180ea20ce: mov rax, r10
    rax = v17248;

    // 0x180ea20d1: shr rax, 0x20
    rax = t279;

    // 0x180ea20d5: shr rax, cl
    rax = t280;

    // 0x180ea20d8: xor rax, r10
    rax = t281;

    // 0x180ea20db: imul rax, r8
    rax = t282;

    // 0x180ea20df: xor rax, rdx
    rax = t283;

    // 0x180ea20ec: mov r10, r11
    r10 = v16673;

    // 0x180ea20ef: xor r10, r8
    r10 = t284;

    // 0x180ea20f2: imul r10, r8
    r10 = t285;

    // 0x180ea20f6: mov rcx, r10
    rcx = v17306;

    // 0x180ea20f9: shr rcx, 0x3c
    rcx = t286;

    // 0x180ea20fd: mov rbx, r10
    rbx = v17306;

    // 0x180ea2100: shr rbx, 0x20
    rbx = t287;

    // 0x180ea2104: shr rbx, cl
    rbx = t288;

    // 0x180ea2111: xor rcx, rax
    rcx = t289;

    // 0x180ea2114: xor rbx, r10
    rbx = t290;

    // 0x180ea2117: imul rbx, r8
    rbx = t291;

    // 0x180ea211b: xor rbx, rdx
    rbx = t292;

    // 0x180ea2128: xor r8, rbx
    r8 = t293;

    // 0x180ea212e: sub rsi, r13
    rsi = v17371;

    // 0x180ea2139: xor r9, rdx
    r9 = t294;

    // 0x180ea214d: add rsi, r9
    rsi = t295;

    // 0x180ea2152: or r8, rcx
    r8 = t296;

    // 0x180ea2155: sete bl
    rbx = t297;

    // 0x180ea2162: mov r10, r11
    r10 = v16673;

    // 0x180ea2165: xor r10, r8
    r10 = t298;

    // 0x180ea2168: imul r10, r8
    r10 = t299;

    // 0x180ea216c: mov rcx, r10
    rcx = v17457;

    // 0x180ea216f: shr rcx, 0x3c
    rcx = t300;

    // 0x180ea2173: mov r15, r10
    r15 = v17457;

    // 0x180ea2176: shr r15, 0x20
    r15 = t301;

    // 0x180ea217a: shr r15, cl
    r15 = t302;

    // 0x180ea217d: xor r15, r10
    r15 = t303;

    // 0x180ea2180: imul r15, r8
    r15 = t304;

    // 0x180ea2184: xor r15, rdx
    r15 = t305;

    // 0x180ea2199: sete cl
    rcx = t306;

    // 0x180ea219c: and ecx, ebx
    rcx = t307;

    // 0x180ea219e: mov rax, rcx
    rax = v17519;

    // 0x180ea21b2: mov r13, qword ptr [rbp - 0xc8]
    r13 = v13582;

    // 0x180ea21b9: mov r8, r13
    r8 = v17541;

    // 0x180ea21c3: mov rcx, r8
    rcx = v17552;

    // 0x180ea21ca: mov r10, r8
    r10 = v17552;

    // 0x180ea21e1: mov r15, r13
    r15 = v17541;

    // 0x180ea21eb: mov rcx, r15
    rcx = v17599;

    // 0x180ea21f2: mov r8, r15
    r8 = v17599;

    // 0x180ea2207: imul rsi, rax
    rsi = t308;

    // 0x180ea220b: mov r9, r12
    r9 = v13595;

    // 0x180ea2233: sub rdx, rsi
    rdx = t309;

    // 0x180ea2259: mov r15, r13
    r15 = v17541;

    // 0x180ea225c: mov rax, r13
    rax = v17541;

    // 0x180ea2266: mov rcx, r15
    rcx = v17746;

    // 0x180ea226d: mov r12, r15
    r12 = v17746;

    // 0x180ea229f: mov r12, r13
    r12 = v17541;

    // 0x180ea22a9: mov rcx, r12
    rcx = v17823;

    // 0x180ea22b0: mov r13, r12
    r13 = v17823;

    // 0x180ea22e9: mov rcx, rax
    rcx = v17898;

    // 0x180ea22f0: mov r13, rax
    r13 = v17898;

    // 0x180ea230b: add rdx, rsi
    rdx = v17643;

    // 0x180ea230e: mov rax, r13
    rax = v17938;

    // 0x180ea2311: sub rax, rdx
    rax = t310;

    // 0x180ea231e: add r8, rax
    r8 = t311;

    // 0x180ea2324: mov r10, rdi
    r10 = v16476;

    // 0x180ea233b: mov rdi, qword ptr [rbp - 0x60]
    rdi = v13690;

    // 0x180ea2346: mov rcx, rdi
    rcx = v18029;

    // 0x180ea234d: mov rsi, rdi
    rsi = v18029;

    // 0x180ea236d: add r8, rdx
    r8 = v17956;

    // 0x180ea2370: mov rcx, rsi
    rcx = v18069;

    // 0x180ea2373: sub rcx, r8
    rcx = t312;

    // 0x180ea2380: add rax, rcx
    rax = t313;

    // 0x180ea2383: mov rcx, qword ptr [rbp - 0x40]
    rcx = v14065;

    // 0x180ea2392: add rax, r8
    rax = v18091;

    // 0x180ea239f: mov rdi, qword ptr [rbp - 0x78]
    rdi = v14238;

    // 0x180ea23a3: mov rbx, rdi
    rbx = v18153;

    // 0x180ea23ad: mov rcx, rbx
    rcx = v18164;

    // 0x180ea23b4: mov rdx, rbx
    rdx = v18164;

    // 0x180ea23c8: mov r12, rdi
    r12 = v18153;

    // 0x180ea23d2: mov rcx, r12
    rcx = v18204;

    // 0x180ea23d9: mov r8, r12
    r8 = v18204;

    // 0x180ea23e0: shr r8, cl
    r8 = v18219;

    // 0x180ea2401: mov rsi, rcx
    rsi = v18264;

    // 0x180ea2415: mov r11, rdi
    r11 = v18153;

    // 0x180ea2418: mov r10, rdi
    r10 = v18153;

    // 0x180ea2422: mov rcx, r10
    rcx = v18297;

    // 0x180ea2429: mov rbx, r10
    rbx = v18297;

    // 0x180ea244a: mov rdi, rcx
    rdi = v18346;

    // 0x180ea245e: mov r10, r11
    r10 = v18286;

    // 0x180ea2461: mov r15, r11
    r15 = v18286;

    // 0x180ea246b: mov rcx, r10
    rcx = v18379;

    // 0x180ea2472: mov rbx, r10
    rbx = v18379;

    // 0x180ea2493: mov rdx, rcx
    rdx = v18428;

    // 0x180ea249d: mov r14, qword ptr [rbp - 0x90]
    r14 = v16616;

    // 0x180ea24b4: sub rbx, rax
    rbx = t314;

    // 0x180ea24be: mov r13, rcx
    r13 = v18469;

    // 0x180ea24c5: mov rcx, rdi
    rcx = v18353;

    // 0x180ea24e5: mov rcx, r15
    rcx = v18522;

    // 0x180ea24ec: mov r12, r15
    r12 = v18522;

    // 0x180ea24f6: mov rcx, qword ptr [rbp - 0x50]
    rcx = v17023;

    // 0x180ea24fa: mov rdx, qword ptr [rbp - 0x48]
    rdx = v17051;

    // 0x180ea24fe: add rcx, rdx
    rcx = v18551;

    // 0x180ea2501: mov rdx, qword ptr [rbp - 0x10]
    rdx = v17387;

    // 0x180ea2513: add rbx, rax
    rbx = v18143;

    // 0x180ea2516: sub r12, rbx
    r12 = t315;

    // 0x180ea2523: add rsi, r12
    rsi = t316;

    // 0x180ea252d: mov r12, rdi
    r12 = v18611;

    // 0x180ea2534: mov r10, rcx
    r10 = v18565;

    // 0x180ea254b: mov rax, qword ptr [rbp - 0x18]
    rax = v16837;

    // 0x180ea254f: mov rdi, rax
    rdi = v18665;

    // 0x180ea2552: sub rdi, r10
    rdi = v18667;

    // 0x180ea2559: mov r8, r10
    r8 = v18635;

    // 0x180ea2577: or rax, rdi
    rax = v18693;

    // 0x180ea2584: mov r10, rax
    r10 = v18747;

    // 0x180ea2587: xor r10, r8
    r10 = v18754;

    // 0x180ea258e: mov rcx, r10
    rcx = v18765;

    // 0x180ea2595: mov rdi, r10
    rdi = v18765;

    // 0x180ea25b0: mov r11, rax
    r11 = v18747;

    // 0x180ea25b3: xor r11, r10
    r11 = v18805;

    // 0x180ea25ba: mov rcx, r11
    rcx = v18816;

    // 0x180ea25c1: mov r8, r11
    r8 = v18816;

    // 0x180ea25df: mov r11, rax
    r11 = v18747;

    // 0x180ea25e2: xor r11, r10
    r11 = v18863;

    // 0x180ea25e9: mov rcx, r11
    rcx = v18874;

    // 0x180ea25f0: mov r15, r11
    r15 = v18874;

    // 0x180ea261e: or r8, rcx
    r8 = v18905;

    // 0x180ea262f: mov r11, rax
    r11 = v18747;

    // 0x180ea2632: xor r11, r10
    r11 = v18948;

    // 0x180ea2639: mov rcx, r11
    rcx = v18959;

    // 0x180ea2640: mov r15, r11
    r15 = v18959;

    // 0x180ea2675: mov r11, rax
    r11 = v18747;

    // 0x180ea2678: xor r11, r10
    r11 = v19032;

    // 0x180ea267f: mov rcx, r11
    rcx = v19043;

    // 0x180ea2686: mov r15, r11
    r15 = v19043;

    // 0x180ea26a8: add rsi, rbx
    rsi = v18585;

    // 0x180ea26ab: mov rcx, r15
    rcx = v19092;

    // 0x180ea26ae: sub rcx, rsi
    rcx = t317;

    // 0x180ea26bb: add rdi, rcx
    rdi = t318;

    // 0x180ea26be: add rsi, qword ptr [rbp - 0xe0]
    rsi = t319;

    // 0x180ea26cf: add rcx, rsi
    rcx = t320;

    // 0x180ea26d6: add rcx, rdi
    rcx = v19148;

    // 0x180ea26dd: mov rbx, qword ptr [rbp - 0x78]
    rbx = v14238;

    // 0x180ea26e1: mov rdx, rbx
    rdx = v19179;

    // 0x180ea26e4: mov rcx, qword ptr [rbp - 0x28]
    rcx = v14199;

    // 0x180ea26e8: sub rdx, rcx
    rdx = t321;

    // 0x180ea26eb: mov r9, r12
    r9 = v18622;

    // 0x180ea26ee: or r9, r13
    r9 = v18475;

    // 0x180ea26f1: mov rsi, r14
    rsi = v19074;

    // 0x180ea26f4: mov r12, r14
    r12 = v19074;

    // 0x180ea26f7: or rsi, r9
    rsi = v19195;

    // 0x180ea2702: add rdx, rcx
    rdx = v19183;

    // 0x180ea2709: mov r13, qword ptr [rbp - 0x68]
    r13 = v14251;

    // 0x180ea270d: mov esi, r13d
    rsi = t322;

    // 0x180ea2710: and esi, 0xd633a3d6
    rsi = t323;

    // 0x180ea2716: add rsi, rsi
    rsi = t324;

    // 0x180ea2723: add rcx, r13
    rcx = t325;

    // 0x180ea2726: mov r8, rcx
    r8 = v19270;

    // 0x180ea2729: sub rcx, rsi
    rcx = t326;

    // 0x180ea272c: mov r15, qword ptr [rbp - 0x38]
    r15 = v14305;

    // 0x180ea2730: sub rbx, r15
    rbx = t327;

    // 0x180ea2733: mov rdx, qword ptr [rbp - 0x20]
    rdx = v18000;

    // 0x180ea2737: or rdx, qword ptr [rbp - 0xb0]
    rdx = v17519;

    // 0x180ea273e: or rdx, qword ptr [rbp - 0xc0]
    rdx = v19300;

    // 0x180ea2745: or rdx, qword ptr [rbp - 0x40]
    rdx = v19307;

    // 0x180ea2749: mov rdi, rdx
    rdi = v19314;

    // 0x180ea2753: imul rdi, rbx
    rdi = t328;

    // 0x180ea2757: mov r10, r13
    r10 = v19247;

    // 0x180ea2764: and r10, r14
    r10 = t329;

    // 0x180ea2767: and r8, r14
    r8 = t330;

    // 0x180ea276a: mov rsi, r13
    rsi = v19247;

    // 0x180ea276d: shr rsi, 0x23
    rsi = t331;

    // 0x180ea2771: mov r11, r13
    r11 = v19247;

    // 0x180ea2774: shr r11, 0x22
    r11 = t332;

    // 0x180ea2778: and r11d, 0x256bd8d
    r11 = t333;

    // 0x180ea2782: adc esi, 0
    rsi = t334;

    // 0x180ea2785: and rcx, r14
    rcx = t335;

    // 0x180ea278b: sbb esi, r11d
    rsi = t336;

    // 0x180ea278e: add esi, 0x112b5ec6
    rsi = t337;

    // 0x180ea2794: shl rsi, 0x23
    rsi = t338;

    // 0x180ea2798: or rsi, rcx
    rsi = t339;

    // 0x180ea279b: mov rcx, rsi
    rcx = v19439;

    // 0x180ea279e: sub rcx, r15
    rcx = t340;

    // 0x180ea27a1: sub rcx, rdi
    rcx = t341;

    // 0x180ea27a4: mov r8, rbx
    r8 = v19290;

    // 0x180ea27a7: sub r8, rdi
    r8 = t342;

    // 0x180ea27aa: add rdi, r15
    rdi = t343;

    // 0x180ea27b8: add rdi, rcx
    rdi = v19474;

    // 0x180ea27bb: sub r8, rcx
    r8 = v19466;

    // 0x180ea27be: mov r14, r12
    r14 = v19204;

    // 0x180ea27c5: add r8, rdi
    r8 = v19497;

    // 0x180ea27cc: mov rcx, r13
    rcx = v19247;

    // 0x180ea27cf: mov r8, qword ptr [rbp - 0x120]
    r8 = v16428;

    // 0x180ea27d6: sub rcx, r8
    rcx = t344;

    // 0x180ea27e3: add rcx, rdi
    rcx = t345;

    // 0x180ea27e6: mov r13, rdx
    r13 = v19314;

    // 0x180ea27e9: imul r13, rcx
    r13 = t346;

    // 0x180ea27ed: add r8, r13
    r8 = t347;

    // 0x180ea27f0: mov r10, r8
    r10 = v19566;

    // 0x180ea27f3: mov r8, qword ptr [rbp - 0x18]
    r8 = v16837;

    // 0x180ea27f7: sub r8, r10
    r8 = t348;

    // 0x180ea27fa: add r8, rdi
    r8 = t349;

    // 0x180ea27fd: sub rcx, r13
    rcx = t350;

    // 0x180ea2800: add r13, qword ptr [rbp - 0x98]
    r13 = t351;

    // 0x180ea280b: sub rcx, r8
    rcx = v19594;

    // 0x180ea280e: add r13, r8
    r13 = v19602;

    // 0x180ea2815: add r13, rcx
    r13 = v19622;

    // 0x180ea2818: mov rdx, qword ptr [rbp - 0x60]
    rdx = v18565;

    // 0x180ea281c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v14264;

    // 0x180ea2820: sub rdx, rcx
    rdx = t352;

    // 0x180ea2823: mov r9, qword ptr [rbp - 0x48]
    r9 = v19206;

    // 0x180ea282b: add rdx, rcx
    rdx = v19644;

    // 0x180ea2832: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v18428;

    // 0x180ea2840: mov r11, qword ptr [rbp - 0x80]
    r11 = v14277;

    // 0x180ea2844: sub r11, rsi
    r11 = t353;

    // 0x180ea2859: mov bl, byte ptr [rbp - 2]
    rbx = t354;

    // 0x180ea285c: mov ecx, ebx
    rcx = t355;

    // 0x180ea285e: or cl, dil
    rcx = t356;

    // 0x180ea287f: mov r10, rax
    r10 = v18747;

    // 0x180ea2882: xor r10, r8
    r10 = v19764;

    // 0x180ea2889: mov rcx, r10
    rcx = v19775;

    // 0x180ea2890: mov rdi, r10
    rdi = v19775;

    // 0x180ea289a: mov rcx, r11
    rcx = v19690;

    // 0x180ea289d: imul rcx, rdx
    rcx = v19804;

    // 0x180ea28a1: add rcx, rsi
    rcx = t357;

    // 0x180ea28b9: xor rax, rsi
    rax = v19840;

    // 0x180ea28c0: mov rcx, rax
    rcx = v19849;

    // 0x180ea28c7: mov r8, rax
    r8 = v19849;

    // 0x180ea28f5: mov r8, qword ptr [rbp - 0xb8]
    r8 = v14082;

    // 0x180ea28fc: mov rax, r8
    rax = v19915;

    // 0x180ea2913: mov rdi, r8
    rdi = v19915;

    // 0x180ea293f: add r15, r8
    r15 = v19915;

    // 0x180ea2942: mov rax, qword ptr [rbp - 0x88]
    rax = v14290;

    // 0x180ea2949: mov rcx, qword ptr [rbp - 0x18]
    rcx = v16837;

    // 0x180ea294d: sub rax, rcx
    rax = v20009;

    // 0x180ea2950: imul rax, rdx
    rax = v20013;

    // 0x180ea2954: add rax, rcx
    rax = v20021;

    // 0x180ea2968: mov r11, qword ptr [rbp - 0x118]
    r11 = v13595;

    // 0x180ea297f: mov rsi, qword ptr [rbp - 0x148]
    rsi = v14177;

    // 0x180ea2986: add rsi, rcx
    rsi = t358;

    // 0x180ea2989: mov rdi, qword ptr [rbp - 0x70]
    rdi = v13658;

    // 0x180ea298d: or r12, rdi
    r12 = v20075;

    // 0x180ea2990: mov rbx, r12
    rbx = v20077;

    // 0x180ea2993: mov r8, qword ptr [rbp - 0x20]
    r8 = v18000;

    // 0x180ea2997: or rbx, r8
    rbx = v20084;

    // 0x180ea299e: mov r10, qword ptr [rbp - 0x40]
    r10 = v18121;

    // 0x180ea29a2: mov rdx, r10
    rdx = v20106;

    // 0x180ea29a5: or rdx, rbx
    rdx = v20088;

    // 0x180ea29a8: imul rdx, rsi
    rdx = v20067;

    // 0x180ea29ac: add rcx, qword ptr [rbp - 0x68]
    rcx = t359;

    // 0x180ea29b0: sub rcx, rdx
    rcx = t360;

    // 0x180ea29b3: add rdx, rax
    rdx = t361;

    // 0x180ea29c0: add rax, rdx
    rax = t362;

    // 0x180ea29c7: add rax, rcx
    rax = v20147;

    // 0x180ea29db: mov rdx, r11
    rdx = v20046;

    // 0x180ea29de: mov rsi, qword ptr [rbp - 0x38]
    rsi = v14305;

    // 0x180ea29e2: sub rsi, rax
    rsi = t363;

    // 0x180ea29ef: add rcx, rsi
    rcx = t364;

    // 0x180ea29f2: mov r11, qword ptr [rbp - 0x58]
    r11 = v18469;

    // 0x180ea29f6: or r12, r11
    r12 = v20077;

    // 0x180ea29f9: or r12, r8
    r12 = v20211;

    // 0x180ea29fc: mov rsi, r8
    rsi = v20086;

    // 0x180ea29ff: mov rbx, qword ptr [rbp - 0x50]
    rbx = v18611;

    // 0x180ea2a03: or r12, rbx
    r12 = v20218;

    // 0x180ea2a06: or r12, r10
    r12 = v20229;

    // 0x180ea2a10: or r12, r14
    r12 = v20236;

    // 0x180ea2a13: imul r12, rcx
    r12 = v20201;

    // 0x180ea2a24: add rcx, r12
    rcx = t365;

    // 0x180ea2a38: mov rax, qword ptr [rbp - 0x158]
    rax = v14318;

    // 0x180ea2a4c: mov r9, qword ptr [rbp - 0x160]
    r9 = v14331;

    // 0x180ea2a72: mov r8, qword ptr [rbp - 0x168]
    r8 = v13966;

    // 0x180ea2a96: or rax, rsi
    rax = v20386;

    // 0x180ea2a99: or rax, rbx
    rax = v20393;

    // 0x180ea2a9c: or rax, r8
    rax = v20400;

    // 0x180ea2a9f: or rax, r14
    rax = v20407;

    // 0x180ea2aa2: imul r9, rax
    r9 = v20335;

    // 0x180ea2aa6: mul rdx
    rax = v20327;

    // 0x180ea2aa9: add rdx, r9
    rdx = v20421;

    // 0x180ea2ad0: mov r11, qword ptr [rbp - 0x60]
    r11 = v18565;

    // 0x180ea2b07: mov rdx, r11
    rdx = v20485;

    // 0x180ea2baa: mov rdx, qword ptr [rbp - 0x138]
    rdx = v13580;

    // 0x180ea2bb1: mov r8, qword ptr [rbp - 0x10]
    r8 = v19160;

    // 0x180ea2bb8: mov r8, qword ptr [rbp - 0x28]
    r8 = v19228;

    // 0x180ea2bc0: mov r8, qword ptr [rbp - 0x78]
    r8 = v19519;

    // 0x180ea2bcf: mov r8, qword ptr [rbp - 0x30]
    r8 = v19660;

    // 0x180ea2bda: mov r8, qword ptr [rbp - 0x80]
    r8 = v19810;

    // 0x180ea2bec: mov r8, qword ptr [rbp - 0x88]
    r8 = v20025;

    // 0x180ea2bfa: mov r8, qword ptr [rbp - 0x68]
    r8 = v20159;

    // 0x180ea2c05: mov r8, qword ptr [rbp - 0x38]
    r8 = v20275;

    // 0x180ea2c10: mov r8, qword ptr [rbp - 0x70]
    r8 = v20456;

    // 0x180ea2c22: mov r12, rdx
    r12 = v20827;

    // 0x180ea2c85: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v13582;

    // 0x180ea2c8f: mov rdi, qword ptr [rbp - 0x110]
    rdi = v19314;

    // 0x180ea2c96: imul rdi, rdx
    rdi = t366;

    // 0x180ea2c9a: mov rsi, qword ptr [rbp - 0x150]
    rsi = v16537;

    // 0x180ea2ca4: sub rsi, rdi
    rsi = t367;

    // 0x180ea2cb1: add rsi, rax
    rsi = t368;

    // 0x180ea2cbc: lea rax, [rdi + rcx]
    rax = t369;

    // 0x180ea2cc0: mov rcx, rdx
    rcx = v21106;

    // 0x180ea2cc3: sub rcx, rdi
    rcx = t370;

    // 0x180ea2cc6: add rax, rsi
    rax = v21152;

    // 0x180ea2cc9: sub rcx, rsi
    rcx = v21156;

    // 0x180ea2ccc: mov r11, qword ptr [rbp - 0xe8]
    r11 = v19513;

    // 0x180ea2cd7: add rcx, rax
    rcx = v21164;

    // 0x180ea2cec: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v14344;

    // 0x180ea2cf3: imul rax, rdx
    rax = t371;

    // 0x180ea2d01: add rdx, rcx
    rdx = t372;

    // 0x180ea2d04: mov rsi, qword ptr [rbp - 0x18]
    rsi = v20088;

    // 0x180ea2d08: imul rsi, rdx
    rsi = v21215;

    // 0x180ea2d0c: sub rax, rsi
    rax = t373;

    // 0x180ea2d0f: add rax, rcx
    rax = t374;

    // 0x180ea2d12: mov r9, qword ptr [rbp - 0x40]
    r9 = v18121;

    // 0x180ea2d1a: sub rdx, rsi
    rdx = t375;

    // 0x180ea2d1d: sub rdx, rax
    rdx = v21251;

    // 0x180ea2d25: add rax, rsi
    rax = v21225;

    // 0x180ea2d32: add rcx, rax
    rcx = t376;

    // 0x180ea2d35: add rcx, rdx
    rcx = v21281;

    // 0x180ea2d4a: mov rcx, qword ptr [rbp - 0x140]
    rcx = v17402;

    // 0x180ea2d51: sub rax, rcx
    rax = t377;

    // 0x180ea2d54: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v17675;

    // 0x180ea2d5f: add rax, rcx
    rax = v21310;

    // 0x180ea2d62: mov rdx, qword ptr [rbp - 0x130]
    rdx = v17938;

    // 0x180ea2d69: sub rdx, rax
    rdx = t378;

    // 0x180ea2d76: add rcx, rdx
    rcx = t379;

    // 0x180ea2d79: mov rdi, qword ptr [rbp - 0x20]
    rdi = v18000;

    // 0x180ea2d81: add rcx, rax
    rcx = v21326;

    // 0x180ea2d84: mov rdx, qword ptr [rbp - 0x128]
    rdx = v18069;

    // 0x180ea2d8b: sub rdx, rcx
    rdx = t380;

    // 0x180ea2d98: add rax, rdx
    rax = t381;

    // 0x180ea2d9f: add rax, rcx
    rax = v21360;

    // 0x180ea2da2: mov rdx, qword ptr [rbp - 0x90]
    rdx = v19092;

    // 0x180ea2da9: sub rdx, rax
    rdx = t382;

    // 0x180ea2db6: add rcx, rdx
    rcx = t383;

    // 0x180ea2dbd: add rax, qword ptr [rbp - 0xe0]
    rax = t384;

    // 0x180ea2dce: add rdx, rax
    rdx = t385;

    // 0x180ea2dd1: add rdx, rcx
    rdx = v21434;

    // 0x180ea2de6: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v17519;

    // 0x180ea2ded: imul rax, rdx
    rax = t386;

    // 0x180ea2dfb: imul rcx, rdx
    rcx = t387;

    // 0x180ea2e09: add rdx, rcx
    rdx = t388;

    // 0x180ea2e10: sub rcx, rdx
    rcx = v21471;

    // 0x180ea2e1d: add rsi, rcx
    rsi = t389;

    // 0x180ea2e24: sub rcx, rsi
    rcx = v21489;

    // 0x180ea2e31: lea rdi, [rcx + r8]
    rdi = t390;

    // 0x180ea2e39: sub rcx, rdi
    rcx = v21511;

    // 0x180ea2e46: add r9, rcx
    r9 = t391;

    // 0x180ea2e4e: sub rcx, r9
    rcx = v21527;

    // 0x180ea2e5b: add r10, rcx
    r10 = t392;

    // 0x180ea2e63: sub rcx, r10
    rcx = v21549;

    // 0x180ea2e66: add rcx, r8
    rcx = t393;

    // 0x180ea2e6d: add rax, qword ptr [rbp - 0xd8]
    rax = t394;

    // 0x180ea2e74: add rax, rdx
    rax = v21591;

    // 0x180ea2e77: add rax, rsi
    rax = v21599;

    // 0x180ea2e7a: add rax, rdi
    rax = v21607;

    // 0x180ea2e7d: add rax, r9
    rax = v21615;

    // 0x180ea2e80: add rax, r10
    rax = v21623;

    // 0x180ea2e83: add rax, rcx
    rax = v21631;

    // 0x180ea2e86: add rax, qword ptr [rbp - 0x10]
    rax = t395;

    // 0x180ea2e94: add rcx, rax
    rcx = t396;

    // 0x180ea2e9e: pop rbp
    rbp = v12825;

    // 0x1803c860a: mov rsp, r12
    rsp = v20979;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v20842;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12769;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v20855;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v19634;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v12500;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v20879;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v20892;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v12799;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v20916;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v12834;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v20929;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v20942;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v21186;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v21289;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v12785;

    // 0x1803c861a: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t397;
    *(uint8_t*)0x7fff001fee4e = t398;
    *(uint8_t*)0x7fff001fee4d = t399;
    *(uint8_t*)0x7fff001fee4c = t400;
    *(uint8_t*)0x7fff001fee4b = t401;
    *(uint8_t*)0x7fff001fee4a = t402;
    *(uint8_t*)0x7fff001fee49 = t403;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t404;
    *(uint8_t*)0x7fff001fee7e = t405;
    *(uint8_t*)0x7fff001fee7d = t406;
    *(uint8_t*)0x7fff001fee7c = t407;
    *(uint8_t*)0x7fff001fee7b = t408;
    *(uint8_t*)0x7fff001fee7a = t409;
    *(uint8_t*)0x7fff001fee79 = t410;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t411;
    *(uint8_t*)0x7fff001fee26 = t412;
    *(uint8_t*)0x7fff001fee25 = t413;
    *(uint8_t*)0x7fff001fee24 = t414;
    *(uint8_t*)0x7fff001fee23 = t415;
    *(uint8_t*)0x7fff001fee22 = t416;
    *(uint8_t*)0x7fff001fee21 = t417;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t418;
    *(uint8_t*)0x7fff001feebe = t419;
    *(uint8_t*)0x7fff001feebd = t420;
    *(uint8_t*)0x7fff001feebc = t421;
    *(uint8_t*)0x7fff001feebb = t422;
    *(uint8_t*)0x7fff001feeba = t423;
    *(uint8_t*)0x7fff001feeb9 = t424;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t425;
    *(uint8_t*)0x7fff001feec6 = t426;
    *(uint8_t*)0x7fff001feec5 = t427;
    *(uint8_t*)0x7fff001feec4 = t428;
    *(uint8_t*)0x7fff001feec3 = t429;
    *(uint8_t*)0x7fff001feec2 = t430;
    *(uint8_t*)0x7fff001feec1 = t431;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t432;
    *(uint8_t*)0x7fff001feee6 = t433;
    *(uint8_t*)0x7fff001feee5 = t434;
    *(uint8_t*)0x7fff001feee4 = t435;
    *(uint8_t*)0x7fff001feee3 = t436;
    *(uint8_t*)0x7fff001feee2 = t437;
    *(uint8_t*)0x7fff001feee1 = t438;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t439;
    *(uint8_t*)0x7fff001feefe = t440;
    *(uint8_t*)0x7fff001feefd = t441;
    *(uint8_t*)0x7fff001feefc = t442;
    *(uint8_t*)0x7fff001feefb = t443;
    *(uint8_t*)0x7fff001feefa = t444;
    *(uint8_t*)0x7fff001feef9 = t445;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t446;
    *(uint8_t*)0x7fff001fef0e = t447;
    *(uint8_t*)0x7fff001fef0d = t448;
    *(uint8_t*)0x7fff001fef0c = t449;
    *(uint8_t*)0x7fff001fef0b = t450;
    *(uint8_t*)0x7fff001fef0a = t451;
    *(uint8_t*)0x7fff001fef09 = t452;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t453;
    *(uint8_t*)0x7fff001fef36 = t454;
    *(uint8_t*)0x7fff001fef35 = t455;
    *(uint8_t*)0x7fff001fef34 = t456;
    *(uint8_t*)0x7fff001fef33 = t457;
    *(uint8_t*)0x7fff001fef32 = t458;
    *(uint8_t*)0x7fff001fef31 = t459;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t460;
    *(uint8_t*)0x7fff001fef66 = t461;
    *(uint8_t*)0x7fff001fef65 = t462;
    *(uint8_t*)0x7fff001fef64 = t463;
    *(uint8_t*)0x7fff001fef63 = t464;
    *(uint8_t*)0x7fff001fef62 = t465;
    *(uint8_t*)0x7fff001fef61 = t466;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t467;
    *(uint8_t*)0x7fff001fef7e = t468;
    *(uint8_t*)0x7fff001fef7d = t469;
    *(uint8_t*)0x7fff001fef7c = t470;
    *(uint8_t*)0x7fff001fef7b = t471;
    *(uint8_t*)0x7fff001fef7a = t472;
    *(uint8_t*)0x7fff001fef79 = t473;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t474;
    *(uint8_t*)0x7fff001fefbe = t475;
    *(uint8_t*)0x7fff001fefbd = t476;
    *(uint8_t*)0x7fff001fefbc = t477;
    *(uint8_t*)0x7fff001fefbb = t478;
    *(uint8_t*)0x7fff001fefba = t479;
    *(uint8_t*)0x7fff001fefb9 = t480;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803e28ea: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1814be444: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1814be455: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180a64b87: push rbp
    *(uint8_t*)0x7fff001fee37 = t474;
    *(uint8_t*)0x7fff001fee36 = t475;
    *(uint8_t*)0x7fff001fee35 = t476;
    *(uint8_t*)0x7fff001fee34 = t477;
    *(uint8_t*)0x7fff001fee33 = t478;
    *(uint8_t*)0x7fff001fee32 = t479;
    *(uint8_t*)0x7fff001fee31 = t480;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a64bc1: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t481;
    *(uint8_t*)0x7fff001fee0e = t482;
    *(uint8_t*)0x7fff001fee0d = t483;
    *(uint8_t*)0x7fff001fee0c = t484;
    *(uint8_t*)0x7fff001fee0b = t485;
    *(uint8_t*)0x7fff001fee0a = t486;
    *(uint8_t*)0x7fff001fee09 = t487;
    *(uint64_t*)0x7fff001fee08 = v2809;

    // 0x180a64bc5: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t488;
    *(uint8_t*)0x7fff001fee16 = t489;
    *(uint8_t*)0x7fff001fee15 = t490;
    *(uint8_t*)0x7fff001fee14 = t491;
    *(uint8_t*)0x7fff001fee13 = t492;
    *(uint8_t*)0x7fff001fee12 = t493;
    *(uint8_t*)0x7fff001fee11 = t494;
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x180a64be5: cmp r13, rax
    *(bytes<0>*)<sym> = 0xca17cf62ecf5d954;

    // 0x180a64bec: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2874;

    // 0x180a64bfc: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xe756b62129787e82;

    // 0x180a64c0c: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xe756b62129787e81;

    // 0x180a64c18: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2925;

    // 0x180a64c26: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t495;
    *(uint8_t*)0x7fff001fee26 = t496;
    *(uint8_t*)0x7fff001fee25 = t497;
    *(uint8_t*)0x7fff001fee24 = t498;
    *(uint8_t*)0x7fff001fee23 = t499;
    *(uint8_t*)0x7fff001fee22 = t500;
    *(uint8_t*)0x7fff001fee21 = t501;
    *(uint64_t*)0x7fff001fee20 = v2950;

    // 0x180a64c36: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xaa49c8f26b2398f0;

    // 0x180a64c3c: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v2986;

    // 0x180a64cda: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v3043;

    // 0x180a64d20: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3248;

    // 0x180a64d75: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb4c89c794b89f846;

    // 0x180a64d87: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x180a64db6: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v3424;

    // 0x180a64e82: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v3669;

    // 0x180a64ecf: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v3759;

    // 0x180a64ee0: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t502;
    *(uint8_t*)0x7fff001feda6 = t503;
    *(uint8_t*)0x7fff001feda5 = t504;
    *(uint8_t*)0x7fff001feda4 = t505;
    *(uint8_t*)0x7fff001feda3 = t506;
    *(uint8_t*)0x7fff001feda2 = t507;
    *(uint8_t*)0x7fff001feda1 = t508;
    *(uint64_t*)0x7fff001feda0 = v3788;

    // 0x180a65007: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4128;

    // 0x180a6501b: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v4161;

    // 0x180a6504b: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t509;
    *(uint8_t*)0x7fff001fed8e = t510;
    *(uint8_t*)0x7fff001fed8d = t511;
    *(uint8_t*)0x7fff001fed8c = t512;
    *(uint8_t*)0x7fff001fed8b = t513;
    *(uint8_t*)0x7fff001fed8a = t514;
    *(uint8_t*)0x7fff001fed89 = t515;
    *(uint64_t*)0x7fff001fed88 = v4228;

    // 0x180a6517a: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v4572;

    // 0x180a65196: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4607;

    // 0x180a6519e: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t516;
    *(uint8_t*)0x7fff001fedbe = t517;
    *(uint8_t*)0x7fff001fedbd = t518;
    *(uint8_t*)0x7fff001fedbc = t519;
    *(uint8_t*)0x7fff001fedbb = t520;
    *(uint8_t*)0x7fff001fedba = t521;
    *(uint8_t*)0x7fff001fedb9 = t522;
    *(uint64_t*)0x7fff001fedb8 = v4620;

    // 0x180a651a6: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t523;
    *(uint8_t*)0x7fff001fedae = t524;
    *(uint8_t*)0x7fff001fedad = t525;
    *(uint8_t*)0x7fff001fedac = t526;
    *(uint8_t*)0x7fff001fedab = t527;
    *(uint8_t*)0x7fff001fedaa = t528;
    *(uint8_t*)0x7fff001feda9 = t529;
    *(uint64_t*)0x7fff001feda8 = v4633;

    // 0x180a651b4: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t530;
    *(uint8_t*)0x7fff001fedfe = t531;
    *(uint8_t*)0x7fff001fedfd = t532;
    *(uint8_t*)0x7fff001fedfc = t533;
    *(uint8_t*)0x7fff001fedfb = t534;
    *(uint8_t*)0x7fff001fedfa = t535;
    *(uint8_t*)0x7fff001fedf9 = t536;
    *(uint64_t*)0x7fff001fedf8 = v4646;

    // 0x180a651bf: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4659;

    // 0x180a651ca: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t537;
    *(uint8_t*)0x7fff001fed96 = t538;
    *(uint8_t*)0x7fff001fed95 = t539;
    *(uint8_t*)0x7fff001fed94 = t540;
    *(uint8_t*)0x7fff001fed93 = t541;
    *(uint8_t*)0x7fff001fed92 = t542;
    *(uint8_t*)0x7fff001fed91 = t543;
    *(uint64_t*)0x7fff001fed90 = v4672;

    // 0x180a651d8: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v4685;

    // 0x180a651e6: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t544;
    *(uint8_t*)0x7fff001fedb6 = t545;
    *(uint8_t*)0x7fff001fedb5 = t546;
    *(uint8_t*)0x7fff001fedb4 = t547;
    *(uint8_t*)0x7fff001fedb3 = t548;
    *(uint8_t*)0x7fff001fedb2 = t549;
    *(uint8_t*)0x7fff001fedb1 = t550;
    *(uint64_t*)0x7fff001fedb0 = v4698;

    // 0x180a651ee: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4711;

    // 0x180a65200: movups xmmword ptr [rcx + rsi], xmm0
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x180a65259: mov qword ptr [rsi + rcx], rdi
    *(uint64_t*)0x7fff001fed50 = v4809;

    // 0x180a652fe: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t551;
    *(uint8_t*)0x7fff001fedfe = t552;
    *(uint8_t*)0x7fff001fedfd = t553;
    *(uint8_t*)0x7fff001fedfc = t554;
    *(uint8_t*)0x7fff001fedfb = t555;
    *(uint8_t*)0x7fff001fedfa = t556;
    *(uint8_t*)0x7fff001fedf9 = t557;
    *(uint64_t*)0x7fff001fedf8 = v5018;

    // 0x180a65305: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v5037;

    // 0x180a6530f: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5058;

    // 0x180a6533d: mov qword ptr [rax], r8
    *(uint64_t*)0x7fff001fee40 = v4971;

    // 0x180a65381: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v5189;

    // 0x180a653bf: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5246;

    // 0x180a653e5: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v4969;

    // 0x180a65427: mov qword ptr [r11 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t558;
    *(uint8_t*)0x7fff001fee7e = t559;
    *(uint8_t*)0x7fff001fee7d = t560;
    *(uint8_t*)0x7fff001fee7c = t561;
    *(uint8_t*)0x7fff001fee7b = t562;
    *(uint8_t*)0x7fff001fee7a = t563;
    *(uint8_t*)0x7fff001fee79 = t564;
    *(uint64_t*)0x7fff001fee78 = v5409;

    // 0x180a6548d: mov qword ptr [r11 + 0x78], rcx
    *(uint64_t*)0x7fff001feeb8 = v5575;

    // 0x180a654df: mov qword ptr [r11 + 0x80], rdx
    *(uint64_t*)0x7fff001feec0 = v5680;

    // 0x180a654fe: mov qword ptr [r11 + 0xc8], r8
    *(uint64_t*)0x7fff001fef08 = v5715;

    // 0x180a65541: mov qword ptr [r11 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v5796;

    // 0x18000d5e2: push r15
    *(uint8_t*)0x7fff001feff7 = t565;
    *(uint8_t*)0x7fff001feff6 = t566;
    *(uint8_t*)0x7fff001feff5 = t567;
    *(uint8_t*)0x7fff001feff4 = t568;
    *(uint8_t*)0x7fff001feff3 = t569;
    *(uint8_t*)0x7fff001feff2 = t570;
    *(uint8_t*)0x7fff001feff1 = t571;
    *(uint64_t*)0x7fff001feff0 = v6027;

    // 0x18000d5e4: push r14
    *(uint8_t*)0x7fff001fefef = t572;
    *(uint8_t*)0x7fff001fefee = t573;
    *(uint8_t*)0x7fff001fefed = t574;
    *(uint8_t*)0x7fff001fefec = t575;
    *(uint8_t*)0x7fff001fefeb = t576;
    *(uint8_t*)0x7fff001fefea = t577;
    *(uint8_t*)0x7fff001fefe9 = t578;
    *(uint64_t*)0x7fff001fefe8 = v6031;

    // 0x18000d5e6: push r13
    *(uint8_t*)0x7fff001fefe7 = t579;
    *(uint8_t*)0x7fff001fefe6 = t580;
    *(uint8_t*)0x7fff001fefe5 = t581;
    *(uint8_t*)0x7fff001fefe4 = t582;
    *(uint8_t*)0x7fff001fefe3 = t583;
    *(uint8_t*)0x7fff001fefe2 = t584;
    *(uint8_t*)0x7fff001fefe1 = t585;
    *(uint64_t*)0x7fff001fefe0 = v6051;

    // 0x18000d5e8: push r12
    *(uint64_t*)0x7fff001fefd8 = v6041;

    // 0x18000d5ea: push rsi
    *(uint8_t*)0x7fff001fefd7 = t586;
    *(uint8_t*)0x7fff001fefd6 = t587;
    *(uint8_t*)0x7fff001fefd5 = t588;
    *(uint8_t*)0x7fff001fefd4 = t589;
    *(uint8_t*)0x7fff001fefd3 = t590;
    *(uint8_t*)0x7fff001fefd2 = t591;
    *(uint8_t*)0x7fff001fefd1 = t592;
    *(uint64_t*)0x7fff001fefd0 = v6047;

    // 0x18000d5eb: push rdi
    *(uint8_t*)0x7fff001fefcf = t593;
    *(uint8_t*)0x7fff001fefce = t594;
    *(uint8_t*)0x7fff001fefcd = t595;
    *(uint8_t*)0x7fff001fefcc = t596;
    *(uint8_t*)0x7fff001fefcb = t597;
    *(uint8_t*)0x7fff001fefca = t598;
    *(uint8_t*)0x7fff001fefc9 = t599;
    *(uint64_t*)0x7fff001fefc8 = v6005;

    // 0x18000d5ec: push rbp
    *(uint8_t*)0x7fff001fefc7 = t600;
    *(uint8_t*)0x7fff001fefc6 = t601;
    *(uint8_t*)0x7fff001fefc5 = t602;
    *(uint8_t*)0x7fff001fefc4 = t603;
    *(uint8_t*)0x7fff001fefc3 = t604;
    *(uint8_t*)0x7fff001fefc2 = t605;
    *(uint8_t*)0x7fff001fefc1 = t606;
    *(uint64_t*)0x7fff001fefc0 = v6061;

    // 0x18000d5ed: push rbx
    *(uint8_t*)0x7fff001fefbf = t607;
    *(uint8_t*)0x7fff001fefbe = t608;
    *(uint8_t*)0x7fff001fefbd = t609;
    *(uint8_t*)0x7fff001fefbc = t610;
    *(uint8_t*)0x7fff001fefbb = t611;
    *(uint8_t*)0x7fff001fefba = t612;
    *(uint8_t*)0x7fff001fefb9 = t613;
    *(uint64_t*)0x7fff001fefb8 = v6039;

    // 0x18000d65a: cmp rbx, rbp
    *(bytes<0>*)<sym> = v6191;

    // 0x18000d7f6: cmp rbp, r14
    *(bytes<0>*)<sym> = 0xe2a99dce759d54e8;

    // 0x18000d7fe: mov qword ptr [rdx + 0x10], rbx
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint64_t*)0x7fff001ff1a0 = v6191;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = 0xfffffffffffffff1;

    // 0x18000d81c: mov word ptr [rdi + rbx*2], 0
    *(uint8_t*)0x7fff001ff191 = 0x0;
    *(uint8_t*)0x7fff001ff190 = 0x0;
    *(uint16_t*)0x7fff001ff190 = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t614;
    *(uint8_t*)0x7fff001fee4e = t615;
    *(uint8_t*)0x7fff001fee4d = t616;
    *(uint8_t*)0x7fff001fee4c = t617;
    *(uint8_t*)0x7fff001fee4b = t618;
    *(uint8_t*)0x7fff001fee4a = t619;
    *(uint8_t*)0x7fff001fee49 = t620;
    *(uint64_t*)0x7fff001fee48 = v6380;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v6334;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v6449;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint64_t*)0x7fff001fee78 = v6311;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v6463;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t621;
    *(uint8_t*)0x7fff001fee26 = t622;
    *(uint8_t*)0x7fff001fee25 = t623;
    *(uint8_t*)0x7fff001fee24 = t624;
    *(uint8_t*)0x7fff001fee23 = t625;
    *(uint8_t*)0x7fff001fee22 = t626;
    *(uint8_t*)0x7fff001fee21 = t627;
    *(uint64_t*)0x7fff001fee20 = v6374;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v6574;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint64_t*)0x7fff001feeb8 = v6318;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t628;
    *(uint8_t*)0x7fff001feec6 = t629;
    *(uint8_t*)0x7fff001feec5 = t630;
    *(uint8_t*)0x7fff001feec4 = t631;
    *(uint8_t*)0x7fff001feec3 = t632;
    *(uint8_t*)0x7fff001feec2 = t633;
    *(uint8_t*)0x7fff001feec1 = t634;
    *(uint64_t*)0x7fff001feec0 = v6320;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = v6023;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t635;
    *(uint8_t*)0x7fff001feee6 = t636;
    *(uint8_t*)0x7fff001feee5 = t637;
    *(uint8_t*)0x7fff001feee4 = t638;
    *(uint8_t*)0x7fff001feee3 = t639;
    *(uint8_t*)0x7fff001feee2 = t640;
    *(uint8_t*)0x7fff001feee1 = t641;
    *(uint64_t*)0x7fff001feee0 = v6395;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t642;
    *(uint8_t*)0x7fff001feefe = t643;
    *(uint8_t*)0x7fff001feefd = t644;
    *(uint8_t*)0x7fff001feefc = t645;
    *(uint8_t*)0x7fff001feefb = t646;
    *(uint8_t*)0x7fff001feefa = t647;
    *(uint8_t*)0x7fff001feef9 = t648;
    *(uint64_t*)0x7fff001feef8 = v6392;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v6590;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v6738;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fef08 = v6350;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t649;
    *(uint8_t*)0x7fff001fef36 = t650;
    *(uint8_t*)0x7fff001fef35 = t651;
    *(uint8_t*)0x7fff001fef34 = t652;
    *(uint8_t*)0x7fff001fef33 = t653;
    *(uint8_t*)0x7fff001fef32 = t654;
    *(uint8_t*)0x7fff001fef31 = t655;
    *(uint64_t*)0x7fff001fef30 = v6587;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v6386;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t656;
    *(uint8_t*)0x7fff001fef66 = t657;
    *(uint8_t*)0x7fff001fef65 = t658;
    *(uint8_t*)0x7fff001fef64 = t659;
    *(uint8_t*)0x7fff001fef63 = t660;
    *(uint8_t*)0x7fff001fef62 = t661;
    *(uint8_t*)0x7fff001fef61 = t662;
    *(uint64_t*)0x7fff001fef60 = v6383;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t663;
    *(uint8_t*)0x7fff001fef7e = t664;
    *(uint8_t*)0x7fff001fef7d = t665;
    *(uint8_t*)0x7fff001fef7c = t666;
    *(uint8_t*)0x7fff001fef7b = t667;
    *(uint8_t*)0x7fff001fef7a = t668;
    *(uint8_t*)0x7fff001fef79 = t669;
    *(uint64_t*)0x7fff001fef78 = v6389;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v6751;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t670;
    *(uint8_t*)0x7fff001fefbe = t671;
    *(uint8_t*)0x7fff001fefbd = t672;
    *(uint8_t*)0x7fff001fefbc = t673;
    *(uint8_t*)0x7fff001fefbb = t674;
    *(uint8_t*)0x7fff001fefba = t675;
    *(uint8_t*)0x7fff001fefb9 = t676;
    *(uint64_t*)0x7fff001fefb8 = v6377;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v6336;

    // 0x18039bfb1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7017;

    // 0x181421482: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7050;

    // 0x181421493: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7071;

    // 0x1807c0e30: push rbp
    *(uint8_t*)0x7fff001fee37 = t670;
    *(uint8_t*)0x7fff001fee36 = t671;
    *(uint8_t*)0x7fff001fee35 = t672;
    *(uint8_t*)0x7fff001fee34 = t673;
    *(uint8_t*)0x7fff001fee33 = t674;
    *(uint8_t*)0x7fff001fee32 = t675;
    *(uint8_t*)0x7fff001fee31 = t676;
    *(uint64_t*)0x7fff001fee30 = v6377;

    // 0x1807c0e3f: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v7132;

    // 0x1807c0e65: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2772552334ae2185;

    // 0x1807c0e78: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2772552334ae2186;

    // 0x1807c0e81: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v7187;

    // 0x1807c0eb0: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xdb52e54ff86e6f2d;

    // 0x1807c0ec3: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xdb52e54ff86e6f2e;

    // 0x1807c0ecd: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v7264;

    // 0x1807c0ee3: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v7283;

    // 0x1807c0f02: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t677;
    *(uint8_t*)0x7fff001fede6 = t678;
    *(uint8_t*)0x7fff001fede5 = t679;
    *(uint8_t*)0x7fff001fede4 = t680;
    *(uint8_t*)0x7fff001fede3 = t681;
    *(uint8_t*)0x7fff001fede2 = t682;
    *(uint8_t*)0x7fff001fede1 = t683;
    *(uint64_t*)0x7fff001fede0 = v7330;

    // 0x1807c0f0c: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v7279;

    // 0x1807c0f18: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v7372;

    // 0x1807c0f28: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v7397;

    // 0x1807c0f34: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v7410;

    // 0x1807c0f43: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t684;
    *(uint8_t*)0x7fff001fed16 = t685;
    *(uint8_t*)0x7fff001fed15 = t686;
    *(uint8_t*)0x7fff001fed14 = t687;
    *(uint8_t*)0x7fff001fed13 = t688;
    *(uint8_t*)0x7fff001fed12 = t689;
    *(uint8_t*)0x7fff001fed11 = t690;
    *(uint64_t*)0x7fff001fed10 = v7423;

    // 0x1807c0f52: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t691;
    *(uint8_t*)0x7fff001fed1e = t692;
    *(uint8_t*)0x7fff001fed1d = t693;
    *(uint8_t*)0x7fff001fed1c = t694;
    *(uint8_t*)0x7fff001fed1b = t695;
    *(uint8_t*)0x7fff001fed1a = t696;
    *(uint8_t*)0x7fff001fed19 = t697;
    *(uint64_t*)0x7fff001fed18 = v7436;

    // 0x1807c0f61: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v7449;

    // 0x1807c0f70: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t698;
    *(uint8_t*)0x7fff001fed0e = t699;
    *(uint8_t*)0x7fff001fed0d = t700;
    *(uint8_t*)0x7fff001fed0c = t701;
    *(uint8_t*)0x7fff001fed0b = t702;
    *(uint8_t*)0x7fff001fed0a = t703;
    *(uint8_t*)0x7fff001fed09 = t704;
    *(uint64_t*)0x7fff001fed08 = v7462;

    // 0x1807c0f7f: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v7475;

    // 0x1807c0ffc: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v7145;

    // 0x1807c1029: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807c1061: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v7579;

    // 0x1807c1071: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807c109e: mov dword ptr [rbp - 0x1c], edx
    *(uint32_t*)0x7fff001fee14 = 0x1;

    // 0x1807c10b7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807c10c1: mov dword ptr [rbp - 0x6c], edi
    *(uint32_t*)0x7fff001fedc4 = 0x1;

    // 0x1807c10d7: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v7626;

    // 0x1807c10e1: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v7856;

    // 0x1807c1127: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v7013;

    // 0x1807c11e5: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v8181;

    // 0x1807c121b: cmp r12, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1807c1231: cmp r9, r12
    *(bytes<0>*)<sym> = v8281;

    // 0x1807c1278: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v8407;

    // 0x1807c12d2: cmp rax, r10
    *(bytes<0>*)<sym> = v8508;

    // 0x1807c130b: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v8496;

    // 0x1807c1315: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v8568;

    // 0x1807c1322: cmp r8, rax
    *(bytes<0>*)<sym> = v8632;

    // 0x1807c1329: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1807c133e: cmp rcx, r8
    *(bytes<0>*)<sym> = v8687;

    // 0x1807c1353: mov qword ptr [rbp - 0xe8], rbx
    *(uint64_t*)0x7fff001fed48 = v8726;

    // 0x1807c1360: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v8747;

    // 0x1807c1369: cmp rsi, rax
    *(bytes<0>*)<sym> = v8570;

    // 0x1807c136f: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v8780;

    // 0x1807c1379: mov qword ptr [rbp - 0xd8], r15
    *(uint64_t*)0x7fff001fed58 = v8793;

    // 0x1807c148f: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v9155;

    // 0x1807c14f5: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v9270;

    // 0x1807c1603: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v9556;

    // 0x1807c168d: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v9721;

    // 0x1807c16c4: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v9777;

    // 0x1807c16da: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v9806;

    // 0x1807c16e4: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v9819;

    // 0x1807c1730: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1ba71de000b9e7cb;

    // 0x1807c1765: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v9978;

    // 0x1807c1773: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v10007;

    // 0x1807c1856: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v10265;

    // 0x1807c187a: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v9589;

    // 0x1807c18ad: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe8935d7764c40432;

    // 0x1807c18e2: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v10432;

    // 0x1807c192d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v10550;

    // 0x1807c1956: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807c195c: cmp rcx, r10
    *(bytes<0>*)<sym> = v10602;

    // 0x1807c1993: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807c199a: cmp rcx, rdi
    *(bytes<0>*)<sym> = v10695;

    // 0x1807c1a95: mov qword ptr [rbx + rcx], rdx
    *(uint64_t*)0x7fff001fed98 = v11012;

    // 0x1807c1aaf: cmp r9, rcx
    *(bytes<0>*)<sym> = t705;

    // 0x1807c1ab6: and esi, eax
    *(bytes<0>*)<sym> = t706;

    // 0x1807c1b00: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v11144;

    // 0x1807c1b15: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v11172;

    // 0x1807c1b72: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v11334;

    // 0x1807c1b76: mov qword ptr [r12 + 0x38], r8
    *(uint64_t*)0x7fff001fee78 = v11324;

    // 0x1807c1bd9: mov qword ptr [r12 + 0x78], rcx
    *(uint64_t*)0x7fff001feeb8 = v11493;

    // 0x1807c1bfd: cmp rax, rdx
    *(bytes<0>*)<sym> = v11524;

    // 0x1807c1d00: mov qword ptr [r12 + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = t707;
    *(uint8_t*)0x7fff001feec6 = t708;
    *(uint8_t*)0x7fff001feec5 = t709;
    *(uint8_t*)0x7fff001feec4 = t710;
    *(uint8_t*)0x7fff001feec3 = t711;
    *(uint8_t*)0x7fff001feec2 = t712;
    *(uint8_t*)0x7fff001feec1 = t713;
    *(uint64_t*)0x7fff001feec0 = v11889;

    // 0x1807c1db7: mov qword ptr [r12 + 0xc8], rdi
    *(uint64_t*)0x7fff001fef08 = v12128;

    // 0x1807c1ded: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t714;
    *(uint8_t*)0x7fff001fef66 = t715;
    *(uint8_t*)0x7fff001fef65 = t716;
    *(uint8_t*)0x7fff001fef64 = t717;
    *(uint8_t*)0x7fff001fef63 = t718;
    *(uint8_t*)0x7fff001fef62 = t719;
    *(uint8_t*)0x7fff001fef61 = t720;
    *(uint64_t*)0x7fff001fef60 = v12198;

    // 0x1807c1e48: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v12299;

    // 0x180002780: push r15
    *(uint8_t*)0x7fff001feff7 = t721;
    *(uint8_t*)0x7fff001feff6 = t722;
    *(uint8_t*)0x7fff001feff5 = t723;
    *(uint8_t*)0x7fff001feff4 = t724;
    *(uint8_t*)0x7fff001feff3 = t725;
    *(uint8_t*)0x7fff001feff2 = t726;
    *(uint8_t*)0x7fff001feff1 = t727;
    *(uint64_t*)0x7fff001feff0 = v12504;

    // 0x180002782: push r14
    *(uint8_t*)0x7fff001fefef = t728;
    *(uint8_t*)0x7fff001fefee = t729;
    *(uint8_t*)0x7fff001fefed = t730;
    *(uint8_t*)0x7fff001fefec = t731;
    *(uint8_t*)0x7fff001fefeb = t732;
    *(uint8_t*)0x7fff001fefea = t733;
    *(uint8_t*)0x7fff001fefe9 = t734;
    *(uint64_t*)0x7fff001fefe8 = v12508;

    // 0x180002784: push r13
    *(uint8_t*)0x7fff001fefe7 = t735;
    *(uint8_t*)0x7fff001fefe6 = t736;
    *(uint8_t*)0x7fff001fefe5 = t737;
    *(uint8_t*)0x7fff001fefe4 = t738;
    *(uint8_t*)0x7fff001fefe3 = t739;
    *(uint8_t*)0x7fff001fefe2 = t740;
    *(uint8_t*)0x7fff001fefe1 = t741;
    *(uint64_t*)0x7fff001fefe0 = v12528;

    // 0x180002786: push r12
    *(uint64_t*)0x7fff001fefd8 = v12518;

    // 0x180002788: push rsi
    *(uint8_t*)0x7fff001fefd7 = t742;
    *(uint8_t*)0x7fff001fefd6 = t743;
    *(uint8_t*)0x7fff001fefd5 = t744;
    *(uint8_t*)0x7fff001fefd4 = t745;
    *(uint8_t*)0x7fff001fefd3 = t746;
    *(uint8_t*)0x7fff001fefd2 = t747;
    *(uint8_t*)0x7fff001fefd1 = t748;
    *(uint64_t*)0x7fff001fefd0 = v12524;

    // 0x180002789: push rdi
    *(uint8_t*)0x7fff001fefcf = t749;
    *(uint8_t*)0x7fff001fefce = t750;
    *(uint8_t*)0x7fff001fefcd = t751;
    *(uint8_t*)0x7fff001fefcc = t752;
    *(uint8_t*)0x7fff001fefcb = t753;
    *(uint8_t*)0x7fff001fefca = t754;
    *(uint8_t*)0x7fff001fefc9 = t755;
    *(uint64_t*)0x7fff001fefc8 = v12482;

    // 0x18000278a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t756;
    *(uint8_t*)0x7fff001fefc6 = t757;
    *(uint8_t*)0x7fff001fefc5 = t758;
    *(uint8_t*)0x7fff001fefc4 = t759;
    *(uint8_t*)0x7fff001fefc3 = t760;
    *(uint8_t*)0x7fff001fefc2 = t761;
    *(uint8_t*)0x7fff001fefc1 = t762;
    *(uint64_t*)0x7fff001fefc0 = v12538;

    // 0x18000278b: push rbx
    *(uint8_t*)0x7fff001fefbf = t763;
    *(uint8_t*)0x7fff001fefbe = t764;
    *(uint8_t*)0x7fff001fefbd = t765;
    *(uint8_t*)0x7fff001fefbc = t766;
    *(uint8_t*)0x7fff001fefbb = t767;
    *(uint8_t*)0x7fff001fefba = t768;
    *(uint8_t*)0x7fff001fefb9 = t769;
    *(uint64_t*)0x7fff001fefb8 = v12516;

    // 0x1800027e1: cmp rbx, rbp
    *(bytes<0>*)<sym> = v12664;

    // 0x180002968: cmp rbp, r15
    *(bytes<0>*)<sym> = 0xb8316039a473545;

    // 0x180002970: mov qword ptr [r9 + 0x10], rbx
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint64_t*)0x7fff001ff150 = v12664;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = 0xfffffffffffffff1;

    // 0x18000297f: mov byte ptr [rdi + rbx], 0
    *(uint8_t*)0x7fff001ff140 = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t770;
    *(uint8_t*)0x7fff001fee4e = t771;
    *(uint8_t*)0x7fff001fee4d = t772;
    *(uint8_t*)0x7fff001fee4c = t773;
    *(uint8_t*)0x7fff001fee4b = t774;
    *(uint8_t*)0x7fff001fee4a = t775;
    *(uint8_t*)0x7fff001fee49 = t776;
    *(uint64_t*)0x7fff001fee48 = v12828;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v12783;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v12897;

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
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v12769;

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
    *(uint8_t*)0x7fff001fee2d = 0x7f;
    *(uint8_t*)0x7fff001fee2c = 0xff;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x1f;
    *(uint8_t*)0x7fff001fee29 = 0xf1;
    *(uint64_t*)0x7fff001fee28 = v12911;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t777;
    *(uint8_t*)0x7fff001fee26 = t778;
    *(uint8_t*)0x7fff001fee25 = t779;
    *(uint8_t*)0x7fff001fee24 = t780;
    *(uint8_t*)0x7fff001fee23 = t781;
    *(uint8_t*)0x7fff001fee22 = t782;
    *(uint8_t*)0x7fff001fee21 = t783;
    *(uint64_t*)0x7fff001fee20 = v12822;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v13022;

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
    *(uint64_t*)0x7fff001feeb8 = v12767;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t784;
    *(uint8_t*)0x7fff001feec6 = t785;
    *(uint8_t*)0x7fff001feec5 = t786;
    *(uint8_t*)0x7fff001feec4 = t787;
    *(uint8_t*)0x7fff001feec3 = t788;
    *(uint8_t*)0x7fff001feec2 = t789;
    *(uint8_t*)0x7fff001feec1 = t790;
    *(uint64_t*)0x7fff001feec0 = v12498;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v12500;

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
    *(uint8_t*)0x7fff001feee7 = t791;
    *(uint8_t*)0x7fff001feee6 = t792;
    *(uint8_t*)0x7fff001feee5 = t793;
    *(uint8_t*)0x7fff001feee4 = t794;
    *(uint8_t*)0x7fff001feee3 = t795;
    *(uint8_t*)0x7fff001feee2 = t796;
    *(uint8_t*)0x7fff001feee1 = t797;
    *(uint64_t*)0x7fff001feee0 = v12843;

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
    *(uint8_t*)0x7fff001feeff = t798;
    *(uint8_t*)0x7fff001feefe = t799;
    *(uint8_t*)0x7fff001feefd = t800;
    *(uint8_t*)0x7fff001feefc = t801;
    *(uint8_t*)0x7fff001feefb = t802;
    *(uint8_t*)0x7fff001feefa = t803;
    *(uint8_t*)0x7fff001feef9 = t804;
    *(uint64_t*)0x7fff001feef8 = v12840;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v13038;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v13186;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x80;
    *(uint8_t*)0x7fff001fef0a = 0x29;
    *(uint8_t*)0x7fff001fef09 = 0x1f;
    *(uint64_t*)0x7fff001fef08 = v12799;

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
    *(uint8_t*)0x7fff001fef37 = t805;
    *(uint8_t*)0x7fff001fef36 = t806;
    *(uint8_t*)0x7fff001fef35 = t807;
    *(uint8_t*)0x7fff001fef34 = t808;
    *(uint8_t*)0x7fff001fef33 = t809;
    *(uint8_t*)0x7fff001fef32 = t810;
    *(uint8_t*)0x7fff001fef31 = t811;
    *(uint64_t*)0x7fff001fef30 = v13035;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v12834;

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
    *(uint8_t*)0x7fff001fef67 = t812;
    *(uint8_t*)0x7fff001fef66 = t813;
    *(uint8_t*)0x7fff001fef65 = t814;
    *(uint8_t*)0x7fff001fef64 = t815;
    *(uint8_t*)0x7fff001fef63 = t816;
    *(uint8_t*)0x7fff001fef62 = t817;
    *(uint8_t*)0x7fff001fef61 = t818;
    *(uint64_t*)0x7fff001fef60 = v12831;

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
    *(uint8_t*)0x7fff001fef7f = t819;
    *(uint8_t*)0x7fff001fef7e = t820;
    *(uint8_t*)0x7fff001fef7d = t821;
    *(uint8_t*)0x7fff001fef7c = t822;
    *(uint8_t*)0x7fff001fef7b = t823;
    *(uint8_t*)0x7fff001fef7a = t824;
    *(uint8_t*)0x7fff001fef79 = t825;
    *(uint64_t*)0x7fff001fef78 = v12837;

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
    *(uint64_t*)0x7fff001fefb0 = v13199;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t826;
    *(uint8_t*)0x7fff001fefbe = t827;
    *(uint8_t*)0x7fff001fefbd = t828;
    *(uint8_t*)0x7fff001fefbc = t829;
    *(uint8_t*)0x7fff001fefbb = t830;
    *(uint8_t*)0x7fff001fefba = t831;
    *(uint8_t*)0x7fff001fefb9 = t832;
    *(uint64_t*)0x7fff001fefb8 = v12825;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x80;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v12785;

    // 0x1803b41cd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v13465;

    // 0x1801b17b2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v13498;

    // 0x1801b17c3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v13519;

    // 0x180ea149b: push rbp
    *(uint8_t*)0x7fff001fee37 = t826;
    *(uint8_t*)0x7fff001fee36 = t827;
    *(uint8_t*)0x7fff001fee35 = t828;
    *(uint8_t*)0x7fff001fee34 = t829;
    *(uint8_t*)0x7fff001fee33 = t830;
    *(uint8_t*)0x7fff001fee32 = t831;
    *(uint8_t*)0x7fff001fee31 = t832;
    *(uint64_t*)0x7fff001fee30 = v12825;

    // 0x180ea14b1: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf1;
    *(uint64_t*)0x7fff001fed68 = v13582;

    // 0x180ea14ca: cmp r12, rax
    *(bytes<0>*)<sym> = 0x5a36df5fee3bd1f3;

    // 0x180ea14cd: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180ea14dd: cmp r12, rax
    *(bytes<0>*)<sym> = 0xcec8934502cce200;

    // 0x180ea14e3: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v13628;

    // 0x180ea14f6: cmp r12, rax
    *(bytes<0>*)<sym> = 0xcec8934502cce1ff;

    // 0x180ea14fc: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v13658;

    // 0x180ea150d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x5a36df5fee3bd1f4;

    // 0x180ea158c: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v13807;

    // 0x180ea15ac: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xda29b5a96327e57c;

    // 0x180ea15b2: mov dword ptr [rbp - 0xa0], ebx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x180ea15c5: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v13690;

    // 0x180ea15eb: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v13801;

    // 0x180ea15fb: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8eba664d8ff7636c;

    // 0x180ea1605: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v13966;

    // 0x180ea1645: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x29c7687e7cc3d9fb;

    // 0x180ea1650: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x180ea16a6: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v13580;

    // 0x180ea16c2: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xb4;
    *(uint8_t*)0x7fff001fed56 = 0xbc;
    *(uint8_t*)0x7fff001fed55 = 0x7b;
    *(uint8_t*)0x7fff001fed54 = 0x42;
    *(uint8_t*)0x7fff001fed53 = 0x2d;
    *(uint8_t*)0x7fff001fed52 = 0x6c;
    *(uint8_t*)0x7fff001fed51 = 0xe9;
    *(uint64_t*)0x7fff001fed50 = v14186;

    // 0x180ea16cd: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t833;
    *(uint8_t*)0x7fff001fee0e = t834;
    *(uint8_t*)0x7fff001fee0d = t835;
    *(uint8_t*)0x7fff001fee0c = t836;
    *(uint8_t*)0x7fff001fee0b = t837;
    *(uint8_t*)0x7fff001fee0a = t838;
    *(uint8_t*)0x7fff001fee09 = t839;
    *(uint64_t*)0x7fff001fee08 = v14199;

    // 0x180ea16d5: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v14212;

    // 0x180ea16dd: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v14225;

    // 0x180ea16e8: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v14238;

    // 0x180ea16f3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t840;
    *(uint8_t*)0x7fff001fedce = t841;
    *(uint8_t*)0x7fff001fedcd = t842;
    *(uint8_t*)0x7fff001fedcc = t843;
    *(uint8_t*)0x7fff001fedcb = t844;
    *(uint8_t*)0x7fff001fedca = t845;
    *(uint8_t*)0x7fff001fedc9 = t846;
    *(uint64_t*)0x7fff001fedc8 = v14251;

    // 0x180ea16fe: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t847;
    *(uint8_t*)0x7fff001fee06 = t848;
    *(uint8_t*)0x7fff001fee05 = t849;
    *(uint8_t*)0x7fff001fee04 = t850;
    *(uint8_t*)0x7fff001fee03 = t851;
    *(uint8_t*)0x7fff001fee02 = t852;
    *(uint8_t*)0x7fff001fee01 = t853;
    *(uint64_t*)0x7fff001fee00 = v14264;

    // 0x180ea1709: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t854;
    *(uint8_t*)0x7fff001fedb6 = t855;
    *(uint8_t*)0x7fff001fedb5 = t856;
    *(uint8_t*)0x7fff001fedb4 = t857;
    *(uint8_t*)0x7fff001fedb3 = t858;
    *(uint8_t*)0x7fff001fedb2 = t859;
    *(uint8_t*)0x7fff001fedb1 = t860;
    *(uint64_t*)0x7fff001fedb0 = v14277;

    // 0x180ea1714: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t861;
    *(uint8_t*)0x7fff001fedae = t862;
    *(uint8_t*)0x7fff001fedad = t863;
    *(uint8_t*)0x7fff001fedac = t864;
    *(uint8_t*)0x7fff001fedab = t865;
    *(uint8_t*)0x7fff001fedaa = t866;
    *(uint8_t*)0x7fff001feda9 = t867;
    *(uint64_t*)0x7fff001feda8 = v14290;

    // 0x180ea1729: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t868;
    *(uint8_t*)0x7fff001fedfe = t869;
    *(uint8_t*)0x7fff001fedfd = t870;
    *(uint8_t*)0x7fff001fedfc = t871;
    *(uint8_t*)0x7fff001fedfb = t872;
    *(uint8_t*)0x7fff001fedfa = t873;
    *(uint8_t*)0x7fff001fedf9 = t874;
    *(uint64_t*)0x7fff001fedf8 = v14305;

    // 0x180ea1734: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v14318;

    // 0x180ea1742: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v14331;

    // 0x180ea1750: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t875;
    *(uint8_t*)0x7fff001fed66 = t876;
    *(uint8_t*)0x7fff001fed65 = t877;
    *(uint8_t*)0x7fff001fed64 = t878;
    *(uint8_t*)0x7fff001fed63 = t879;
    *(uint8_t*)0x7fff001fed62 = t880;
    *(uint8_t*)0x7fff001fed61 = t881;
    *(uint64_t*)0x7fff001fed60 = v14344;

    // 0x180ea1761: mov qword ptr [rbx + rdx], r10
    *(uint8_t*)0x7fff001fecb7 = t882;
    *(uint8_t*)0x7fff001fecb6 = t883;
    *(uint8_t*)0x7fff001fecb5 = t884;
    *(uint8_t*)0x7fff001fecb4 = t885;
    *(uint8_t*)0x7fff001fecb3 = t886;
    *(uint8_t*)0x7fff001fecb2 = t887;
    *(uint8_t*)0x7fff001fecb1 = t888;
    *(uint64_t*)0x7fff001fecb0 = v14179;

    // 0x180ea17c4: mov qword ptr [r10 + rdx], rbx
    *(uint8_t*)0x7fff001fecb7 = t889;
    *(uint8_t*)0x7fff001fecb6 = t890;
    *(uint8_t*)0x7fff001fecb5 = t891;
    *(uint8_t*)0x7fff001fecb4 = t892;
    *(uint8_t*)0x7fff001fecb3 = t893;
    *(uint8_t*)0x7fff001fecb2 = t894;
    *(uint8_t*)0x7fff001fecb1 = t895;
    *(uint64_t*)0x7fff001fecb0 = v14460;

    // 0x180ea1824: mov qword ptr [r10 + rdx], rbx
    *(uint8_t*)0x7fff001fecb7 = t896;
    *(uint8_t*)0x7fff001fecb6 = t897;
    *(uint8_t*)0x7fff001fecb5 = t898;
    *(uint8_t*)0x7fff001fecb4 = t899;
    *(uint8_t*)0x7fff001fecb3 = t900;
    *(uint8_t*)0x7fff001fecb2 = t901;
    *(uint8_t*)0x7fff001fecb1 = t902;
    *(uint64_t*)0x7fff001fecb0 = v14568;

    // 0x180ea1857: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v14082;

    // 0x180ea188b: mov qword ptr [rcx + rdx], r8
    *(uint8_t*)0x7fff001fecb7 = t903;
    *(uint8_t*)0x7fff001fecb6 = t904;
    *(uint8_t*)0x7fff001fecb5 = t905;
    *(uint8_t*)0x7fff001fecb4 = t906;
    *(uint8_t*)0x7fff001fecb3 = t907;
    *(uint8_t*)0x7fff001fecb2 = t908;
    *(uint8_t*)0x7fff001fecb1 = t909;
    *(uint64_t*)0x7fff001fecb0 = v14687;

    // 0x180ea194d: mov qword ptr [r10 + rcx], r15
    *(uint8_t*)0x7fff001fecb7 = t910;
    *(uint8_t*)0x7fff001fecb6 = t911;
    *(uint8_t*)0x7fff001fecb5 = t912;
    *(uint8_t*)0x7fff001fecb4 = t913;
    *(uint8_t*)0x7fff001fecb3 = t914;
    *(uint8_t*)0x7fff001fecb2 = t915;
    *(uint8_t*)0x7fff001fecb1 = t916;
    *(uint64_t*)0x7fff001fecb0 = v14885;

    // 0x180ea19cd: mov qword ptr [rbx + r10], rcx
    *(uint8_t*)0x7fff001fecb7 = t917;
    *(uint8_t*)0x7fff001fecb6 = t918;
    *(uint8_t*)0x7fff001fecb5 = t919;
    *(uint8_t*)0x7fff001fecb4 = t920;
    *(uint8_t*)0x7fff001fecb3 = t921;
    *(uint8_t*)0x7fff001fecb2 = t922;
    *(uint8_t*)0x7fff001fecb1 = t923;
    *(uint64_t*)0x7fff001fecb0 = v15052;

    // 0x180ea1a61: mov qword ptr [r10 + rcx], rdx
    *(uint8_t*)0x7fff001fecb7 = t924;
    *(uint8_t*)0x7fff001fecb6 = t925;
    *(uint8_t*)0x7fff001fecb5 = t926;
    *(uint8_t*)0x7fff001fecb4 = t927;
    *(uint8_t*)0x7fff001fecb3 = t928;
    *(uint8_t*)0x7fff001fecb2 = t929;
    *(uint8_t*)0x7fff001fecb1 = t930;
    *(uint64_t*)0x7fff001fecb0 = v15223;

    // 0x180ea1aee: mov qword ptr [r10 + rcx], rax
    *(uint8_t*)0x7fff001fecb7 = t931;
    *(uint8_t*)0x7fff001fecb6 = t932;
    *(uint8_t*)0x7fff001fecb5 = t933;
    *(uint8_t*)0x7fff001fecb4 = t934;
    *(uint8_t*)0x7fff001fecb3 = t935;
    *(uint8_t*)0x7fff001fecb2 = t936;
    *(uint8_t*)0x7fff001fecb1 = t937;
    *(uint64_t*)0x7fff001fecb0 = v15390;

    // 0x180ea1b7e: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fecb7 = t938;
    *(uint8_t*)0x7fff001fecb6 = t939;
    *(uint8_t*)0x7fff001fecb5 = t940;
    *(uint8_t*)0x7fff001fecb4 = t941;
    *(uint8_t*)0x7fff001fecb3 = t942;
    *(uint8_t*)0x7fff001fecb2 = t943;
    *(uint8_t*)0x7fff001fecb1 = t944;
    *(uint64_t*)0x7fff001fecb0 = v15559;

    // 0x180ea1c0f: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fecb7 = t945;
    *(uint8_t*)0x7fff001fecb6 = t946;
    *(uint8_t*)0x7fff001fecb5 = t947;
    *(uint8_t*)0x7fff001fecb4 = t948;
    *(uint8_t*)0x7fff001fecb3 = t949;
    *(uint8_t*)0x7fff001fecb2 = t950;
    *(uint8_t*)0x7fff001fecb1 = t951;
    *(uint64_t*)0x7fff001fecb0 = v15728;

    // 0x180ea1c88: mov ecx, edi
    *(bytes<0>*)<sym> = t952;

    // 0x180ea1c8a: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t953;
    *(uint8_t*)0x7fff001fecee = t954;
    *(uint8_t*)0x7fff001feced = t955;
    *(uint8_t*)0x7fff001fecec = t956;
    *(uint8_t*)0x7fff001feceb = t957;
    *(uint8_t*)0x7fff001fecea = t958;
    *(uint8_t*)0x7fff001fece9 = t959;
    *(uint64_t*)0x7fff001fece8 = v14177;

    // 0x180ea1cac: mov qword ptr [rdx + rax], r10
    *(uint8_t*)0x7fff001fecb7 = t960;
    *(uint8_t*)0x7fff001fecb6 = t961;
    *(uint8_t*)0x7fff001fecb5 = t962;
    *(uint8_t*)0x7fff001fecb4 = t963;
    *(uint8_t*)0x7fff001fecb3 = t964;
    *(uint8_t*)0x7fff001fecb2 = t965;
    *(uint8_t*)0x7fff001fecb1 = t966;
    *(uint64_t*)0x7fff001fecb0 = v15911;

    // 0x180ea1d4c: mov qword ptr [rcx + rax], r10
    *(uint8_t*)0x7fff001fecb7 = t967;
    *(uint8_t*)0x7fff001fecb6 = t968;
    *(uint8_t*)0x7fff001fecb5 = t969;
    *(uint8_t*)0x7fff001fecb4 = t970;
    *(uint8_t*)0x7fff001fecb3 = t971;
    *(uint8_t*)0x7fff001fecb2 = t972;
    *(uint8_t*)0x7fff001fecb1 = t973;
    *(uint64_t*)0x7fff001fecb0 = v16104;

    // 0x180ea1d71: movups xmmword ptr [rcx + rsi], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x180ea1daf: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v14065;

    // 0x180ea1e10: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fecb7 = t974;
    *(uint8_t*)0x7fff001fecb6 = t975;
    *(uint8_t*)0x7fff001fecb5 = t976;
    *(uint8_t*)0x7fff001fecb4 = t977;
    *(uint8_t*)0x7fff001fecb3 = t978;
    *(uint8_t*)0x7fff001fecb2 = t979;
    *(uint8_t*)0x7fff001fecb1 = t980;
    *(uint64_t*)0x7fff001fecb0 = v16341;

    // 0x180ea1e79: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0xe8;
    *(uint8_t*)0x7fff001fed16 = 0xad;
    *(uint8_t*)0x7fff001fed15 = 0x6c;
    *(uint8_t*)0x7fff001fed14 = 0x42;
    *(uint8_t*)0x7fff001fed13 = 0x1c;
    *(uint8_t*)0x7fff001fed12 = 0xfa;
    *(uint8_t*)0x7fff001fed11 = 0xea;
    *(uint64_t*)0x7fff001fed10 = v16428;

    // 0x180ea1ec8: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0xea;
    *(uint8_t*)0x7fff001fece6 = 0xfb;
    *(uint8_t*)0x7fff001fece5 = 0x99;
    *(uint8_t*)0x7fff001fece4 = 0x20;
    *(uint8_t*)0x7fff001fece3 = 0xc2;
    *(uint8_t*)0x7fff001fece2 = 0x70;
    *(uint8_t*)0x7fff001fece1 = 0x1a;
    *(uint64_t*)0x7fff001fece0 = v16537;

    // 0x180ea1f0d: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v16620;

    // 0x180ea1f17: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint64_t*)0x7fff001ff050 = v16604;

    // 0x180ea1f1b: lea eax, [r15 + 8]
    *(bytes<0>*)<sym> = t981;

    // 0x180ea1f24: and eax, ecx
    *(bytes<0>*)<sym> = t982;

    // 0x180ea1f32: cmp eax, 8
    *(bytes<0>*)<sym> = t983;

    // 0x180ea1f38: add ecx, edx
    *(bytes<0>*)<sym> = t984;

    // 0x180ea1f4e: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t985;

    // 0x180ea1f58: and r10d, edx
    *(bytes<0>*)<sym> = t986;

    // 0x180ea1f5b: add r10d, esi
    *(bytes<0>*)<sym> = t987;

    // 0x180ea1fbf: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v16616;

    // 0x180ea1fdc: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v16837;

    // 0x180ea1fe9: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x20;

    // 0x180ea2002: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ea2007: mov qword ptr [rax + r13], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v16805;

    // 0x180ea201e: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v17023;

    // 0x180ea2029: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v17051;

    // 0x180ea204b: cmp rcx, rax
    *(bytes<0>*)<sym> = v17089;

    // 0x180ea2135: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v17387;

    // 0x180ea213c: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t988;
    *(uint8_t*)0x7fff001fecf6 = t989;
    *(uint8_t*)0x7fff001fecf5 = t990;
    *(uint8_t*)0x7fff001fecf4 = t991;
    *(uint8_t*)0x7fff001fecf3 = t992;
    *(uint8_t*)0x7fff001fecf2 = t993;
    *(uint8_t*)0x7fff001fecf1 = t994;
    *(uint64_t*)0x7fff001fecf0 = v17402;

    // 0x180ea2191: cmp r15, rcx
    *(bytes<0>*)<sym> = t995;

    // 0x180ea219c: and ecx, ebx
    *(bytes<0>*)<sym> = t996;

    // 0x180ea21a1: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t997;
    *(uint8_t*)0x7fff001fed86 = t998;
    *(uint8_t*)0x7fff001fed85 = t999;
    *(uint8_t*)0x7fff001fed84 = t1000;
    *(uint8_t*)0x7fff001fed83 = t1001;
    *(uint8_t*)0x7fff001fed82 = t1002;
    *(uint8_t*)0x7fff001fed81 = t1003;
    *(uint64_t*)0x7fff001fed80 = v17519;

    // 0x180ea2213: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x44;

    // 0x180ea2219: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x17;
    *(uint8_t*)0x7fff001fed1e = 0x66;
    *(uint8_t*)0x7fff001fed1d = 0x25;
    *(uint8_t*)0x7fff001fed1c = 0xe1;
    *(uint8_t*)0x7fff001fed1b = 0x73;
    *(uint8_t*)0x7fff001fed1a = 0x12;
    *(uint8_t*)0x7fff001fed19 = 0x46;
    *(uint64_t*)0x7fff001fed18 = v13595;

    // 0x180ea2222: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v17675;

    // 0x180ea2249: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1fd6888664da68d8;

    // 0x180ea228e: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xaa06e2aabdb20717;

    // 0x180ea22d1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x76c08a01bae70447;

    // 0x180ea2304: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = 0x34;
    *(uint8_t*)0x7fff001fed06 = 0x99;
    *(uint8_t*)0x7fff001fed05 = 0x32;
    *(uint8_t*)0x7fff001fed04 = 0xe4;
    *(uint8_t*)0x7fff001fed03 = 0xc;
    *(uint8_t*)0x7fff001fed02 = 0x55;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v17938;

    // 0x180ea232d: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v18000;

    // 0x180ea2362: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x3c;
    *(uint8_t*)0x7fff001fed0e = 0x5d;
    *(uint8_t*)0x7fff001fed0d = 0xe5;
    *(uint8_t*)0x7fff001fed0c = 0xa4;
    *(uint8_t*)0x7fff001fed0b = 0xa6;
    *(uint8_t*)0x7fff001fed0a = 0xaf;
    *(uint8_t*)0x7fff001fed09 = 0x82;
    *(uint64_t*)0x7fff001fed08 = v18069;

    // 0x180ea238a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v18121;

    // 0x180ea2404: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x34;
    *(uint8_t*)0x7fff001fed36 = 0x5d;
    *(uint8_t*)0x7fff001fed35 = 0xff;
    *(uint8_t*)0x7fff001fed34 = 0x7e;
    *(uint8_t*)0x7fff001fed33 = 0xea;
    *(uint8_t*)0x7fff001fed32 = 0x5e;
    *(uint8_t*)0x7fff001fed31 = 0x70;
    *(uint64_t*)0x7fff001fed30 = v18264;

    // 0x180ea244d: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xcd;
    *(uint8_t*)0x7fff001fed3e = 0x1e;
    *(uint8_t*)0x7fff001fed3d = 0x5a;
    *(uint8_t*)0x7fff001fed3c = 0x69;
    *(uint8_t*)0x7fff001fed3b = 0x6;
    *(uint8_t*)0x7fff001fed3a = 0x68;
    *(uint8_t*)0x7fff001fed39 = 0x2e;
    *(uint64_t*)0x7fff001fed38 = v18346;

    // 0x180ea2496: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xcc;
    *(uint8_t*)0x7fff001fed46 = 0xe9;
    *(uint8_t*)0x7fff001fed45 = 0xc6;
    *(uint8_t*)0x7fff001fed44 = 0x55;
    *(uint8_t*)0x7fff001fed43 = 0x8d;
    *(uint8_t*)0x7fff001fed42 = 0x6a;
    *(uint8_t*)0x7fff001fed41 = 0x80;
    *(uint64_t*)0x7fff001fed40 = v18428;

    // 0x180ea24c1: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v18469;

    // 0x180ea2530: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v18611;

    // 0x180ea2537: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v18565;

    // 0x180ea2563: cmp rdi, rcx
    *(bytes<0>*)<sym> = v18693;

    // 0x180ea2569: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180ea2664: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ea26a1: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0xae;
    *(uint8_t*)0x7fff001feda6 = 0x73;
    *(uint8_t*)0x7fff001feda5 = 0xc5;
    *(uint8_t*)0x7fff001feda4 = 0xa5;
    *(uint8_t*)0x7fff001feda3 = 0xee;
    *(uint8_t*)0x7fff001feda2 = 0xd4;
    *(uint8_t*)0x7fff001feda1 = 0x80;
    *(uint64_t*)0x7fff001feda0 = v19092;

    // 0x180ea26d9: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t1004;
    *(uint8_t*)0x7fff001fee26 = t1005;
    *(uint8_t*)0x7fff001fee25 = t1006;
    *(uint8_t*)0x7fff001fee24 = t1007;
    *(uint8_t*)0x7fff001fee23 = t1008;
    *(uint8_t*)0x7fff001fee22 = t1009;
    *(uint8_t*)0x7fff001fee21 = t1010;
    *(uint64_t*)0x7fff001fee20 = v19160;

    // 0x180ea26fa: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v19206;

    // 0x180ea2705: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t1011;
    *(uint8_t*)0x7fff001fee0e = t1012;
    *(uint8_t*)0x7fff001fee0d = t1013;
    *(uint8_t*)0x7fff001fee0c = t1014;
    *(uint8_t*)0x7fff001fee0b = t1015;
    *(uint8_t*)0x7fff001fee0a = t1016;
    *(uint8_t*)0x7fff001fee09 = t1017;
    *(uint64_t*)0x7fff001fee08 = v19228;

    // 0x180ea270d: mov esi, r13d
    *(bytes<0>*)<sym> = t1018;

    // 0x180ea2710: and esi, 0xd633a3d6
    *(bytes<0>*)<sym> = t1019;

    // 0x180ea274c: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t1020;
    *(uint8_t*)0x7fff001fed26 = t1021;
    *(uint8_t*)0x7fff001fed25 = t1022;
    *(uint8_t*)0x7fff001fed24 = t1023;
    *(uint8_t*)0x7fff001fed23 = t1001;
    *(uint8_t*)0x7fff001fed22 = t1002;
    *(uint8_t*)0x7fff001fed21 = t1003;
    *(uint64_t*)0x7fff001fed20 = v19314;

    // 0x180ea2778: and r11d, 0x256bd8d
    *(bytes<0>*)<sym> = t1024;

    // 0x180ea277f: cmp r8, r10
    *(bytes<0>*)<sym> = t1025;

    // 0x180ea2782: adc esi, 0
    *(bytes<0>*)<sym> = t1026;

    // 0x180ea2788: cmp r8, rcx
    *(bytes<0>*)<sym> = t1027;

    // 0x180ea278b: sbb esi, r11d
    *(bytes<0>*)<sym> = t1028;

    // 0x180ea278e: add esi, 0x112b5ec6
    *(bytes<0>*)<sym> = t1029;

    // 0x180ea27ad: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v19195;

    // 0x180ea27c8: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t1030;
    *(uint8_t*)0x7fff001fedbe = t1031;
    *(uint8_t*)0x7fff001fedbd = t1032;
    *(uint8_t*)0x7fff001fedbc = t1033;
    *(uint8_t*)0x7fff001fedbb = t1034;
    *(uint8_t*)0x7fff001fedba = t1035;
    *(uint8_t*)0x7fff001fedb9 = t1036;
    *(uint64_t*)0x7fff001fedb8 = v19519;

    // 0x180ea282e: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t1037;
    *(uint8_t*)0x7fff001fee06 = t1038;
    *(uint8_t*)0x7fff001fee05 = t1039;
    *(uint8_t*)0x7fff001fee04 = t1040;
    *(uint8_t*)0x7fff001fee03 = t1041;
    *(uint8_t*)0x7fff001fee02 = t1042;
    *(uint8_t*)0x7fff001fee01 = t1043;
    *(uint64_t*)0x7fff001fee00 = v19660;

    // 0x180ea284b: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v19698;

    // 0x180ea285c: mov ecx, ebx
    *(bytes<0>*)<sym> = t1044;

    // 0x180ea28a4: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t1045;
    *(uint8_t*)0x7fff001fedb6 = t1046;
    *(uint8_t*)0x7fff001fedb5 = t1047;
    *(uint8_t*)0x7fff001fedb4 = t1048;
    *(uint8_t*)0x7fff001fedb3 = t1049;
    *(uint8_t*)0x7fff001fedb2 = t1050;
    *(uint8_t*)0x7fff001fedb1 = t1051;
    *(uint64_t*)0x7fff001fedb0 = v19810;

    // 0x180ea291e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xfffffffffffffa78;

    // 0x180ea2957: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t1052;
    *(uint8_t*)0x7fff001fedae = t1053;
    *(uint8_t*)0x7fff001fedad = t1054;
    *(uint8_t*)0x7fff001fedac = t1055;
    *(uint8_t*)0x7fff001fedab = t1056;
    *(uint8_t*)0x7fff001fedaa = t1057;
    *(uint8_t*)0x7fff001feda9 = t1058;
    *(uint64_t*)0x7fff001feda8 = v20025;

    // 0x180ea299a: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v20088;

    // 0x180ea29ca: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t1059;
    *(uint8_t*)0x7fff001fedce = t1060;
    *(uint8_t*)0x7fff001fedcd = t1061;
    *(uint8_t*)0x7fff001fedcc = t1062;
    *(uint8_t*)0x7fff001fedcb = t1063;
    *(uint8_t*)0x7fff001fedca = t1064;
    *(uint8_t*)0x7fff001fedc9 = t1065;
    *(uint64_t*)0x7fff001fedc8 = v20159;

    // 0x180ea2a09: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v19513;

    // 0x180ea2a27: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t1066;
    *(uint8_t*)0x7fff001fedfe = t1067;
    *(uint8_t*)0x7fff001fedfd = t1068;
    *(uint8_t*)0x7fff001fedfc = t1069;
    *(uint8_t*)0x7fff001fedfb = t1070;
    *(uint8_t*)0x7fff001fedfa = t1071;
    *(uint8_t*)0x7fff001fedf9 = t1072;
    *(uint64_t*)0x7fff001fedf8 = v20275;

    // 0x180ea2abf: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v20456;

    // 0x180ea2b1a: cmp esi, edi
    *(bytes<0>*)<sym> = 0x640f9b;

    // 0x180ea2b21: cmp eax, 0x42ad2b
    *(bytes<0>*)<sym> = 0xffe40f9b;

    // 0x180ea2b4f: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xffffe5ea;

    // 0x180ea2b75: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x436f1e;

    // 0x180ea2b7e: cmp edx, 0xedf43
    *(bytes<0>*)<sym> = 0x436f1f;

    // 0x180ea2b89: cmp r10d, 0x3c90e2
    *(bytes<0>*)<sym> = 0xffc36f1f;

    // 0x180ea2ba7: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xfffb61fb;

    // 0x180ea2bb5: mov qword ptr [rdx], r8
    *(uint8_t*)0x7fff001fee47 = t1073;
    *(uint8_t*)0x7fff001fee46 = t1074;
    *(uint8_t*)0x7fff001fee45 = t1075;
    *(uint8_t*)0x7fff001fee44 = t1076;
    *(uint8_t*)0x7fff001fee43 = t1077;
    *(uint8_t*)0x7fff001fee42 = t1078;
    *(uint8_t*)0x7fff001fee41 = t1079;
    *(uint64_t*)0x7fff001fee40 = v20829;

    // 0x180ea2bbc: mov qword ptr [rdx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t1080;
    *(uint8_t*)0x7fff001fee4e = t1081;
    *(uint8_t*)0x7fff001fee4d = t1082;
    *(uint8_t*)0x7fff001fee4c = t1083;
    *(uint8_t*)0x7fff001fee4b = t1084;
    *(uint8_t*)0x7fff001fee4a = t1085;
    *(uint8_t*)0x7fff001fee49 = t1086;
    *(uint64_t*)0x7fff001fee48 = v20842;

    // 0x180ea2bc4: mov qword ptr [rdx + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t1087;
    *(uint8_t*)0x7fff001feebe = t1088;
    *(uint8_t*)0x7fff001feebd = t1089;
    *(uint8_t*)0x7fff001feebc = t1090;
    *(uint8_t*)0x7fff001feebb = t1091;
    *(uint8_t*)0x7fff001feeba = t1092;
    *(uint8_t*)0x7fff001feeb9 = t1093;
    *(uint64_t*)0x7fff001feeb8 = v20855;

    // 0x180ea2bc8: mov qword ptr [rdx + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t1094;
    *(uint8_t*)0x7fff001feec6 = t1095;
    *(uint8_t*)0x7fff001feec5 = t1096;
    *(uint8_t*)0x7fff001feec4 = t1097;
    *(uint8_t*)0x7fff001feec3 = t1098;
    *(uint8_t*)0x7fff001feec2 = t1099;
    *(uint8_t*)0x7fff001feec1 = t1100;
    *(uint64_t*)0x7fff001feec0 = v19634;

    // 0x180ea2bd3: mov qword ptr [rdx + 0xa0], r8
    *(uint8_t*)0x7fff001feee7 = t1101;
    *(uint8_t*)0x7fff001feee6 = t1102;
    *(uint8_t*)0x7fff001feee5 = t1103;
    *(uint8_t*)0x7fff001feee4 = t1104;
    *(uint8_t*)0x7fff001feee3 = t1105;
    *(uint8_t*)0x7fff001feee2 = t1106;
    *(uint8_t*)0x7fff001feee1 = t1107;
    *(uint64_t*)0x7fff001feee0 = v20879;

    // 0x180ea2bde: mov qword ptr [rdx + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t1108;
    *(uint8_t*)0x7fff001feefe = t1109;
    *(uint8_t*)0x7fff001feefd = t1110;
    *(uint8_t*)0x7fff001feefc = t1111;
    *(uint8_t*)0x7fff001feefb = t1112;
    *(uint8_t*)0x7fff001feefa = t1113;
    *(uint8_t*)0x7fff001feef9 = t1114;
    *(uint64_t*)0x7fff001feef8 = v20892;

    // 0x180ea2be5: mov qword ptr [rdx + 0xc0], r15
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v20001;

    // 0x180ea2bf3: mov qword ptr [rdx + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t1115;
    *(uint8_t*)0x7fff001fef36 = t1116;
    *(uint8_t*)0x7fff001fef35 = t1117;
    *(uint8_t*)0x7fff001fef34 = t1118;
    *(uint8_t*)0x7fff001fef33 = t1119;
    *(uint8_t*)0x7fff001fef32 = t1120;
    *(uint8_t*)0x7fff001fef31 = t1121;
    *(uint64_t*)0x7fff001fef30 = v20916;

    // 0x180ea2bfe: mov qword ptr [rdx + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t1122;
    *(uint8_t*)0x7fff001fef66 = t1123;
    *(uint8_t*)0x7fff001fef65 = t1124;
    *(uint8_t*)0x7fff001fef64 = t1125;
    *(uint8_t*)0x7fff001fef63 = t1126;
    *(uint8_t*)0x7fff001fef62 = t1127;
    *(uint8_t*)0x7fff001fef61 = t1128;
    *(uint64_t*)0x7fff001fef60 = v20929;

    // 0x180ea2c09: mov qword ptr [rdx + 0x138], r8
    *(uint8_t*)0x7fff001fef7f = t1129;
    *(uint8_t*)0x7fff001fef7e = t1130;
    *(uint8_t*)0x7fff001fef7d = t1131;
    *(uint8_t*)0x7fff001fef7c = t1132;
    *(uint8_t*)0x7fff001fef7b = t1133;
    *(uint8_t*)0x7fff001fef7a = t1134;
    *(uint8_t*)0x7fff001fef79 = t1135;
    *(uint64_t*)0x7fff001fef78 = v20942;

    // 0x180ea2c14: mov qword ptr [rdx + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v20955;

    // 0x180ea2c1b: mov qword ptr [rdx + 0x158], r12
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v20477;

    // 0x180ea2cda: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t1136;
    *(uint8_t*)0x7fff001fefb6 = t1137;
    *(uint8_t*)0x7fff001fefb5 = t1138;
    *(uint8_t*)0x7fff001fefb4 = t1139;
    *(uint8_t*)0x7fff001fefb3 = t1140;
    *(uint8_t*)0x7fff001fefb2 = t1141;
    *(uint8_t*)0x7fff001fefb1 = t1142;
    *(uint64_t*)0x7fff001fefb0 = v21186;

    // 0x180ea2d38: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t1143;
    *(uint8_t*)0x7fff001fefbe = t1144;
    *(uint8_t*)0x7fff001fefbd = t1145;
    *(uint8_t*)0x7fff001fefbc = t1146;
    *(uint8_t*)0x7fff001fefbb = t1147;
    *(uint8_t*)0x7fff001fefba = t1148;
    *(uint8_t*)0x7fff001fefb9 = t1149;
    *(uint64_t*)0x7fff001fefb8 = v21289;

    // 0x180ea2dd4: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t1150;
    *(uint8_t*)0x7fff001fefde = t1151;
    *(uint8_t*)0x7fff001fefdd = t1152;
    *(uint8_t*)0x7fff001fefdc = t1153;
    *(uint8_t*)0x7fff001fefdb = t1154;
    *(uint8_t*)0x7fff001fefda = t1155;
    *(uint8_t*)0x7fff001fefd9 = t1156;
    *(uint64_t*)0x7fff001fefd8 = v21442;

    // 0x1803c860d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x86;
    *(uint64_t*)0x7fff001fee38 = 0x1803c8612;

    // 0x1803c861a: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x86;
    *(uint64_t*)0x7fff001feff8 = 0x1803c861c;

    // 0x5a0f0ed4c11460f0: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1157;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1157;

    // 0x5a0f0ed4c11460f2: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1158;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1158;

    // 0x5a0f0ed4c11460f4: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1159;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1159;

    // 0x5a0f0ed4c11460f6: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1160;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1160;

    // 0x5a0f0ed4c11460f8: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1161;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1161;

    // 0x5a0f0ed4c11460fa: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1162;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1162;

    // 0x5a0f0ed4c11460fc: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1163;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1163;

    // 0x5a0f0ed4c11460fe: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1164;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1164;

    // 0x5a0f0ed4c1146100: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1165;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1165;

    // 0x5a0f0ed4c1146102: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1166;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1166;

    // 0x5a0f0ed4c1146104: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1167;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1167;

    // 0x5a0f0ed4c1146106: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1168;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1168;

    // 0x5a0f0ed4c1146108: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1169;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1169;

    // 0x5a0f0ed4c114610a: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1170;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1170;

    // 0x5a0f0ed4c114610c: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1171;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1171;

    // 0x5a0f0ed4c114610e: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1172;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1172;

    // 0x5a0f0ed4c1146110: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1173;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1173;

    // 0x5a0f0ed4c1146112: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1174;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1174;

    // 0x5a0f0ed4c1146114: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1175;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1175;

    // 0x5a0f0ed4c1146116: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1176;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1176;

    // 0x5a0f0ed4c1146118: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1177;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1177;

    // 0x5a0f0ed4c114611a: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1178;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1178;

    // 0x5a0f0ed4c114611c: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1179;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1179;

    // 0x5a0f0ed4c114611e: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1180;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1180;

    // 0x5a0f0ed4c1146120: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1181;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1181;

    // 0x5a0f0ed4c1146122: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1182;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1182;

    // 0x5a0f0ed4c1146124: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1183;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1183;

    // 0x5a0f0ed4c1146126: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1184;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1184;

    // 0x5a0f0ed4c1146128: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1185;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1185;

    // 0x5a0f0ed4c114612a: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1186;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1186;

    // 0x5a0f0ed4c114612c: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1187;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1187;

    // 0x5a0f0ed4c114612e: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1188;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1188;

    // 0x5a0f0ed4c1146130: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1189;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1189;

    // 0x5a0f0ed4c1146132: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1190;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1190;

    // 0x5a0f0ed4c1146134: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1191;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1191;

    // 0x5a0f0ed4c1146136: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1192;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1192;

    // 0x5a0f0ed4c1146138: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1193;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1193;

    // 0x5a0f0ed4c114613a: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1194;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1194;

    // 0x5a0f0ed4c114613c: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1195;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1195;

    // 0x5a0f0ed4c114613e: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1196;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1196;

    // 0x5a0f0ed4c1146140: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1197;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1197;
```
