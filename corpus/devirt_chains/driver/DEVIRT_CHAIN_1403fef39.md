# Devirtualized pseudocode — chain driver_1403fef39

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fef39` |
| seed | `0x47a2874fa5fa145c` |
| insns_emulated | `4000` |
| expected_insns | `725` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x191a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 690 |
| raw mem_writes | 7447 |
| stmts after lifting | 8137 |
| constant-only writes before fold | 7349 |
| constant-only writes after fold  | 7349 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 6857 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x191c
```

## CSE common sub-expressions

```
    t1 = (v2868 - v2866)
    t2 = (v2878 + v2866)
    t3 = (v2932 - v2878)
    t4 = (v2882 + v2950)
    t5 = (v3011 - v2878)
    t6 = (v3019 - v2950)
    t7 = (v3035 + v3027)
    t8 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
    t9 = (v3601 - v3437)
   t10 = (v3619 + v3609)
   t11 = (v3678 ^ v3676)
   t12 = (v3680 * v3676)
   t13 = (v3691 >> 0x3c)
   t14 = (v3700 >> 0x20)
   t15 = (v3702 >> (zext<64>(extract<7:0>(v3693)) & 0x3f))
   t16 = (v3709 ^ v3687)
   t17 = (v3738 * v3676)
   t18 = (v3751 ^ v3749)
   t19 = (v3753 * v3749)
   t20 = (v3764 >> 0x3c)
   t21 = (v3773 >> 0x20)
   t22 = (v3775 >> (zext<64>(extract<7:0>(v3766)) & 0x3f))
   t23 = (v3782 ^ v3760)
   t24 = (v3789 * v3749)
   t25 = (v3745 ^ v3796)
   t26 = (v3809 ^ v3807)
   t27 = (v3811 * v3807)
   t28 = (v3822 >> 0x3c)
   t29 = (v3831 >> 0x20)
   t30 = (v3833 >> (zext<64>(extract<7:0>(v3824)) & 0x3f))
   t31 = (v3847 ^ v3800)
   t32 = (v3840 ^ v3818)
   t33 = (v3856 * v3807)
   t34 = (v3863 ^ v3796)
   t35 = (v3874 ^ v3867)
   t36 = (v3876 | v3849)
   t37 = (v3892 ^ v3890)
   t38 = (v3894 * v3890)
   t39 = (v3905 >> 0x3c)
   t40 = (v3914 >> 0x20)
   t41 = (v3916 >> (zext<64>(extract<7:0>(v3907)) & 0x3f))
   t42 = (v3923 ^ v3901)
   t43 = (v3930 * v3890)
   t44 = (v3937 ^ v3796)
   t45 = (v3948 ^ v3941)
   t46 = (v3989 * v3368)
   t47 = (v3435 + v4014)
   t48 = (v3950 | v3883)
   t49 = concat(0x0, ((v4134 == 1) ? 0x1 : 0x0))
   t50 = (v3383 ^ v4138)
   t51 = (v4140 * v4138)
   t52 = (v4151 >> 0x3c)
   t53 = (v4160 >> 0x20)
   t54 = (v4162 >> (zext<64>(extract<7:0>(v4153)) & 0x3f))
   t55 = zext<?>(v4178)
   t56 = (v4169 ^ v4147)
   t57 = (v4197 * v4138)
   t58 = (v4204 ^ v3796)
   t59 = (v4234 - v4226)
   t60 = (v4244 + v4236)
   t61 = (v4246 * v4179)
   t62 = (v4254 + v4226)
   t63 = (v4268 ^ v4266)
   t64 = (v4270 * v4266)
   t65 = (v4281 >> 0x3c)
   t66 = (v4290 >> 0x20)
   t67 = (v4292 >> (zext<64>(extract<7:0>(v4283)) & 0x3f))
   t68 = (v4308 ^ v4306)
   t69 = (v4312 * v4306)
   t70 = (v4323 >> 0x3c)
   t71 = (v4332 >> 0x20)
   t72 = (v4334 >> (zext<64>(extract<7:0>(v4325)) & 0x3f))
   t73 = (v4299 ^ v4277)
   t74 = (v4348 * v4266)
   t75 = (v4341 ^ v4319)
   t76 = (v4359 * v4306)
   t77 = (v4381 - v4258)
   t78 = (v4366 ^ v4355)
   t79 = (v4415 ^ v4408)
   t80 = concat(0x0, ((v4429 == 0) ? 0x1 : 0x0))
   t81 = (v4446 ^ v4444)
   t82 = (v4448 * v4444)
   t83 = (v4459 >> 0x3c)
   t84 = (v4468 >> 0x20)
   t85 = (v4470 >> (zext<64>(extract<7:0>(v4461)) & 0x3f))
   t86 = (v4477 ^ v4455)
   t87 = (v4484 * v4444)
   t88 = (v4491 ^ v4355)
   t89 = (v4502 ^ v4495)
   t90 = concat(0x0, ((v4516 == 0) ? 0x1 : 0x0))
   t91 = (v4511 | v4424)
   t92 = concat(extract<63:8>(v4408), ((v4536 == 1) ? 0x1 : 0x0))
   t93 = (v4553 ^ v4540)
   t94 = (v4555 * v4540)
   t95 = (v4566 >> 0x3c)
   t96 = (v4575 >> 0x20)
   t97 = (v4577 >> (zext<64>(extract<7:0>(v4568)) & 0x3f))
   t98 = concat(extract<63:8>(v4408), (((v4536 == 1) ? 0x1 : 0x0) & 0x1))
   t99 = (v4584 ^ v4562)
  t100 = (v4611 * v4540)
  t101 = (v4618 ^ v4355)
  t102 = concat(0x0, ((v4651 == 0) ? 0x1 : 0x0))
  t103 = concat(0x0, ((v4651 == 1) ? 0x1 : 0x0))
  t104 = (v4672 ^ v4670)
  t105 = (v4674 * v4670)
  t106 = (v4685 >> 0x3c)
  t107 = (v4694 >> 0x20)
  t108 = (v4696 >> (zext<64>(extract<7:0>(v4687)) & 0x3f))
  t109 = zext<?>(v4711)
  t110 = zext<?>(v4714)
  t111 = (v4703 ^ v4681)
  t112 = (v4735 * v4670)
  t113 = (v4742 ^ v4355)
  t114 = (v4753 - v4258)
  t115 = (v4755 - v4404)
  t116 = (v4813 + v4763)
  t117 = (v4815 * v4722)
  t118 = (v4404 + v4970)
  t119 = (v5011 + v4258)
  t120 = (v5021 - v5013)
  t121 = (v5207 * v3411)
  t122 = (v5255 - v4258)
  t123 = (v5257 - v4404)
  t124 = (v5265 - v4970)
  t125 = (v5289 + v5281)
  t126 = (v5013 + v3355)
  t127 = (v5315 + v5307)
  t128 = (v5350 * v5357)
  t129 = (v5405 + v5397)
  t130 = (v5407 * v5415)
  t131 = (v4746 - v5421)
  t132 = (v5437 + v5429)
  t133 = concat(extract<63:8>(v5439), 0x69)
  t134 = concat(extract<63:8>(v5439), 0x96)
  t135 = (v5500 * v5482)
  t136 = (v5506 + v5502)
  t137 = (v5447 * v5531)
  t138 = (v5502 - v5516)
  t139 = (v5556 + v5548)
  t140 = (v5558 * v5531)
  t141 = (v5531 | v5480)
  t142 = (v5588 + v4310)
  t143 = (v5598 * v5365)
  t144 = (v5604 | v5464)
  t145 = (v5613 * v5606)
  t146 = (v5371 + v5615)
  t147 = (v5590 - v5615)
  t148 = -(v5615)
  t149 = (v5637 + v5600)
  t150 = (v5722 | v5581)
  t151 = (v5747 * v5740)
  t152 = (v5753 + v5749)
  t153 = (v5755 * v3370)
  t154 = (v5731 * v5782)
  t155 = (v5792 * v5788)
  t156 = (v5794 + v5784)
  t157 = (v5788 * v5778)
  t158 = (v5812 + v5808)
  t159 = (v5860 | v4518)
  t160 = (v5869 * v5876)
  t161 = (v5878 * v5882)
  t162 = (v5890 + v5886)
  t163 = (v5548 - v5566)
  t164 = (v5923 + v5915)
  t165 = (v5955 | v5862)
  t166 = (v5969 * v5962)
  t167 = (v5975 + v5971)
  t168 = (v5977 * v3398)
  t169 = (v6000 * v5740)
  t170 = (v6006 + v6002)
  t171 = (v6008 * v2807)
  t172 = (v6031 * v5876)
  t173 = (v5884 * v6039)
  t174 = (v6041 + v6035)
  t175 = (v6033 * v6039)
  t176 = (v6053 + v5886)
  t177 = (v5248 - v5421)
  t178 = (v6106 - v6114)
  t179 = (v6124 + v6116)
  t180 = (v5421 + v3355)
  t181 = (v6134 + v6114)
  t182 = (v6150 + v6142)
  t183 = (v6185 * v5482)
  t184 = (v6205 + v6197)
  t185 = (v6193 + v3385)
  t186 = (v6219 + v5516)
  t187 = (v6227 + v5566)
  t188 = (v6259 + v6251)
  t189 = (v6261 + v5329)
  t190 = extract<63:56>(v2048)
  t191 = extract<55:48>(v2048)
  t192 = extract<47:40>(v2048)
  t193 = extract<39:32>(v2048)
  t194 = extract<31:24>(v2048)
  t195 = extract<23:16>(v2048)
  t196 = extract<15:8>(v2048)
  t197 = extract<63:56>(v2050)
  t198 = extract<55:48>(v2050)
  t199 = extract<47:40>(v2050)
  t200 = extract<39:32>(v2050)
  t201 = extract<31:24>(v2050)
  t202 = extract<23:16>(v2050)
  t203 = extract<15:8>(v2050)
  t204 = extract<63:56>(v2054)
  t205 = extract<55:48>(v2054)
  t206 = extract<47:40>(v2054)
  t207 = extract<39:32>(v2054)
  t208 = extract<31:24>(v2054)
  t209 = extract<23:16>(v2054)
  t210 = extract<15:8>(v2054)
  t211 = extract<63:56>(v2058)
  t212 = extract<55:48>(v2058)
  t213 = extract<47:40>(v2058)
  t214 = extract<39:32>(v2058)
  t215 = extract<31:24>(v2058)
  t216 = extract<23:16>(v2058)
  t217 = extract<15:8>(v2058)
  t218 = extract<63:56>(v2056)
  t219 = extract<55:48>(v2056)
  t220 = extract<47:40>(v2056)
  t221 = extract<39:32>(v2056)
  t222 = extract<31:24>(v2056)
  t223 = extract<23:16>(v2056)
  t224 = extract<15:8>(v2056)
  t225 = extract<63:56>(v2051)
  t226 = extract<55:48>(v2051)
  t227 = extract<47:40>(v2051)
  t228 = extract<39:32>(v2051)
  t229 = extract<31:24>(v2051)
  t230 = extract<23:16>(v2051)
  t231 = extract<15:8>(v2051)
  t232 = extract<63:56>(v2053)
  t233 = extract<55:48>(v2053)
  t234 = extract<47:40>(v2053)
  t235 = extract<39:32>(v2053)
  t236 = extract<31:24>(v2053)
  t237 = extract<23:16>(v2053)
  t238 = extract<15:8>(v2053)
  t239 = extract<63:56>(v2055)
  t240 = extract<55:48>(v2055)
  t241 = extract<47:40>(v2055)
  t242 = extract<39:32>(v2055)
  t243 = extract<31:24>(v2055)
  t244 = extract<23:16>(v2055)
  t245 = extract<15:8>(v2055)
  t246 = extract<63:56>(v2057)
  t247 = extract<55:48>(v2057)
  t248 = extract<47:40>(v2057)
  t249 = extract<39:32>(v2057)
  t250 = extract<31:24>(v2057)
  t251 = extract<23:16>(v2057)
  t252 = extract<15:8>(v2057)
  t253 = extract<63:56>(v2403)
  t254 = extract<55:48>(v2403)
  t255 = extract<47:40>(v2403)
  t256 = extract<39:32>(v2403)
  t257 = extract<31:24>(v2403)
  t258 = extract<23:16>(v2403)
  t259 = extract<15:8>(v2403)
  t260 = extract<63:56>(v2059)
  t261 = extract<55:48>(v2059)
  t262 = extract<47:40>(v2059)
  t263 = extract<39:32>(v2059)
  t264 = extract<31:24>(v2059)
  t265 = extract<23:16>(v2059)
  t266 = extract<15:8>(v2059)
  t267 = extract<63:56>(v2049)
  t268 = extract<55:48>(v2049)
  t269 = extract<47:40>(v2049)
  t270 = extract<39:32>(v2049)
  t271 = extract<31:24>(v2049)
  t272 = extract<23:16>(v2049)
  t273 = extract<15:8>(v2049)
  t274 = extract<63:56>(v2807)
  t275 = extract<55:48>(v2807)
  t276 = extract<47:40>(v2807)
  t277 = extract<39:32>(v2807)
  t278 = extract<31:24>(v2807)
  t279 = extract<23:16>(v2807)
  t280 = extract<15:8>(v2807)
  t281 = extract<63:56>(v3370)
  t282 = extract<55:48>(v3370)
  t283 = extract<47:40>(v3370)
  t284 = extract<39:32>(v3370)
  t285 = extract<31:24>(v3370)
  t286 = extract<23:16>(v3370)
  t287 = extract<15:8>(v3370)
  t288 = extract<63:56>(v3398)
  t289 = extract<55:48>(v3398)
  t290 = extract<47:40>(v3398)
  t291 = extract<39:32>(v3398)
  t292 = extract<31:24>(v3398)
  t293 = extract<23:16>(v3398)
  t294 = extract<15:8>(v3398)
  t295 = extract<63:56>(v3411)
  t296 = extract<55:48>(v3411)
  t297 = extract<47:40>(v3411)
  t298 = extract<39:32>(v3411)
  t299 = extract<31:24>(v3411)
  t300 = extract<23:16>(v3411)
  t301 = extract<15:8>(v3411)
  t302 = extract<63:56>(v3368)
  t303 = extract<55:48>(v3368)
  t304 = extract<47:40>(v3368)
  t305 = extract<39:32>(v3368)
  t306 = extract<31:24>(v3368)
  t307 = extract<23:16>(v3368)
  t308 = extract<15:8>(v3368)
  t309 = extract<63:56>(v4014)
  t310 = extract<55:48>(v4014)
  t311 = extract<47:40>(v4014)
  t312 = extract<39:32>(v4014)
  t313 = extract<31:24>(v4014)
  t314 = extract<23:16>(v4014)
  t315 = extract<15:8>(v4014)
  t316 = extract<63:56>(v4033)
  t317 = extract<55:48>(v4033)
  t318 = extract<47:40>(v4033)
  t319 = extract<39:32>(v4033)
  t320 = extract<31:24>(v4033)
  t321 = extract<23:16>(v4033)
  t322 = extract<15:8>(v4033)
  t323 = (extract<31:0>(v4176) & 0x1)
  t324 = extract<63:56>(v4179)
  t325 = extract<55:48>(v4179)
  t326 = extract<47:40>(v4179)
  t327 = extract<39:32>(v4179)
  t328 = extract<31:24>(v4178)
  t329 = extract<23:16>(v4178)
  t330 = extract<15:8>(v4178)
  t331 = extract<63:56>(v4208)
  t332 = extract<55:48>(v4208)
  t333 = extract<47:40>(v4208)
  t334 = extract<39:32>(v4208)
  t335 = extract<31:24>(v4208)
  t336 = extract<23:16>(v4208)
  t337 = extract<15:8>(v4208)
  t338 = (v4622 - v4629)
  t339 = (((v4536 == 1) ? 0x1 : 0x0) & 0x1)
  t340 = zext<?>(v4710)
  t341 = (extract<31:0>(v4668) & v4711)
  t342 = extract<63:56>(v4715)
  t343 = extract<55:48>(v4715)
  t344 = extract<47:40>(v4715)
  t345 = extract<39:32>(v4715)
  t346 = extract<31:24>(v4714)
  t347 = extract<23:16>(v4714)
  t348 = extract<15:8>(v4714)
  t349 = extract<63:56>(v4970)
  t350 = extract<55:48>(v4970)
  t351 = extract<47:40>(v4970)
  t352 = extract<39:32>(v4970)
  t353 = extract<31:24>(v4970)
  t354 = extract<23:16>(v4970)
  t355 = extract<15:8>(v4970)
  t356 = extract<63:56>(v5218)
  t357 = extract<55:48>(v5218)
  t358 = extract<47:40>(v5218)
  t359 = extract<39:32>(v5218)
  t360 = extract<31:24>(v5218)
  t361 = extract<23:16>(v5218)
  t362 = extract<15:8>(v5218)
  t363 = extract<63:56>(v5329)
  t364 = extract<55:48>(v5329)
  t365 = extract<47:40>(v5329)
  t366 = extract<39:32>(v5329)
  t367 = extract<31:24>(v5329)
  t368 = extract<23:16>(v5329)
  t369 = extract<15:8>(v5329)
  t370 = extract<63:56>(v5482)
  t371 = extract<55:48>(v5482)
  t372 = extract<47:40>(v5482)
  t373 = extract<39:32>(v5482)
  t374 = extract<63:56>(v5516)
  t375 = extract<55:48>(v5516)
  t376 = extract<47:40>(v5516)
  t377 = extract<39:32>(v5516)
  t378 = extract<31:24>(v5516)
  t379 = extract<23:16>(v5516)
  t380 = extract<15:8>(v5516)
  t381 = extract<63:56>(v5533)
  t382 = extract<55:48>(v5533)
  t383 = extract<47:40>(v5533)
  t384 = extract<39:32>(v5533)
  t385 = extract<31:24>(v5533)
  t386 = extract<23:16>(v5533)
  t387 = extract<15:8>(v5533)
  t388 = extract<63:56>(v5566)
  t389 = extract<55:48>(v5566)
  t390 = extract<47:40>(v5566)
  t391 = extract<39:32>(v5566)
  t392 = extract<31:24>(v5566)
  t393 = extract<23:16>(v5566)
  t394 = extract<15:8>(v5566)
  t395 = extract<63:56>(v5689)
  t396 = extract<55:48>(v5689)
  t397 = extract<47:40>(v5689)
  t398 = extract<39:32>(v5689)
  t399 = extract<31:24>(v5689)
  t400 = extract<23:16>(v5689)
  t401 = extract<15:8>(v5689)
  t402 = extract<63:56>(v5679)
  t403 = extract<55:48>(v5679)
  t404 = extract<47:40>(v5679)
  t405 = extract<39:32>(v5679)
  t406 = extract<31:24>(v5679)
  t407 = extract<23:16>(v5679)
  t408 = extract<15:8>(v5679)
  t409 = extract<63:56>(v5763)
  t410 = extract<55:48>(v5763)
  t411 = extract<47:40>(v5763)
  t412 = extract<39:32>(v5763)
  t413 = extract<31:24>(v5763)
  t414 = extract<23:16>(v5763)
  t415 = extract<15:8>(v5763)
  t416 = extract<63:56>(v5828)
  t417 = extract<55:48>(v5828)
  t418 = extract<47:40>(v5828)
  t419 = extract<39:32>(v5828)
  t420 = extract<31:24>(v5828)
  t421 = extract<23:16>(v5828)
  t422 = extract<15:8>(v5828)
  t423 = extract<63:56>(v5985)
  t424 = extract<55:48>(v5985)
  t425 = extract<47:40>(v5985)
  t426 = extract<39:32>(v5985)
  t427 = extract<31:24>(v5985)
  t428 = extract<23:16>(v5985)
  t429 = extract<15:8>(v5985)
  t430 = extract<63:56>(v6016)
  t431 = extract<55:48>(v6016)
  t432 = extract<47:40>(v6016)
  t433 = extract<39:32>(v6016)
  t434 = extract<31:24>(v6016)
  t435 = extract<23:16>(v6016)
  t436 = extract<15:8>(v6016)
  t437 = extract<63:56>(v6087)
  t438 = extract<55:48>(v6087)
  t439 = extract<47:40>(v6087)
  t440 = extract<39:32>(v6087)
  t441 = extract<31:24>(v6087)
  t442 = extract<23:16>(v6087)
  t443 = extract<15:8>(v6087)
  t444 = extract<63:56>(v6164)
  t445 = extract<55:48>(v6164)
  t446 = extract<47:40>(v6164)
  t447 = extract<39:32>(v6164)
  t448 = extract<31:24>(v6164)
  t449 = extract<23:16>(v6164)
  t450 = extract<15:8>(v6164)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141ec0456: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1417ebd94: mov rbp, rsp
    rbp = v2770;

    // 0x1417ebd9e: mov r13, r12
    r13 = v2673;

    // 0x1417ebdad: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1417ebdbc: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1417ebdf3: mov rcx, rdx
    rcx = v2807;

    // 0x1417ebdf6: sub rcx, rax
    rcx = t1;

    // 0x1417ebdf9: imul rcx, rsi
    rcx = v2870;

    // 0x1417ebdfd: lea r10, [rcx + rax]
    r10 = t2;

    // 0x1417ebe01: mov rdx, rax
    rdx = v2866;

    // 0x1417ebe2b: mov rsi, rdi
    rsi = v2794;

    // 0x1417ebe31: mov r9, rdx
    r9 = v2884;

    // 0x1417ebe34: sub rsi, rcx
    rsi = t3;

    // 0x1417ebe37: imul rsi, rax
    rsi = v2942;

    // 0x1417ebe3b: add r10, rsi
    r10 = t4;

    // 0x1417ebe4d: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1417ebe6f: sub r9, rcx
    r9 = t5;

    // 0x1417ebe72: sub r9, rsi
    r9 = t6;

    // 0x1417ebe7f: add r11, r9
    r11 = t7;

    // 0x1417ebe82: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1417ebe94: mov rbx, rax
    rbx = v3045;

    // 0x1417ebe97: xor rbx, r9
    rbx = v3047;

    // 0x1417ebe9e: mov rcx, rbx
    rcx = v3058;

    // 0x1417ebea5: mov rsi, rbx
    rsi = v3058;

    // 0x1417ebeb9: mov r15, rax
    r15 = v3045;

    // 0x1417ebebc: xor r15, r14
    r15 = v3087;

    // 0x1417ebec3: mov rcx, r15
    rcx = v3098;

    // 0x1417ebeca: mov r12, r15
    r12 = v3098;

    // 0x1417ebefc: mov r14, rax
    r14 = v3045;

    // 0x1417ebeff: xor r14, rbx
    r14 = v3165;

    // 0x1417ebf06: mov rcx, r14
    rcx = v3176;

    // 0x1417ebf0d: mov r15, r14
    r15 = v3176;

    // 0x1417ebf44: mov r14, rax
    r14 = v3045;

    // 0x1417ebf4b: xor r14, r9
    r14 = v3252;

    // 0x1417ebf52: mov rcx, r14
    rcx = v3274;

    // 0x1417ebf59: mov r15, r14
    r15 = v3274;

    // 0x1417ebf60: shr r15, cl
    r15 = v3289;

    // 0x1417ebf88: mov rdx, r13
    rdx = v2792;

    // 0x1417ebf8b: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x1417ebf93: mov r13, qword ptr [r13 + 8]
    r13 = v2048;

    // 0x1417ebf97: mov rcx, qword ptr [rdx + 0x30]
    rcx = v2050;

    // 0x1417ebfa2: mov r9, qword ptr [rdx + 0x88]
    r9 = v2058;

    // 0x1417ebfa9: mov rbx, qword ptr [rdx + 0xc0]
    rbx = v2390;

    // 0x1417ebfb7: mov rcx, qword ptr [rdx + 0x120]
    rcx = v2057;

    // 0x1417ebfc5: mov rcx, qword ptr [rdx + 0x170]
    rcx = v2049;

    // 0x1417ebfd7: mov r12, qword ptr [rdx + 0xf8]
    r12 = v2053;

    // 0x1417ebfde: mov r14, qword ptr [r11 + r10]
    r14 = t8;

    // 0x1417ebfff: imul r10, qword ptr [rbp - 0x18]
    r10 = v3458;

    // 0x1417ec041: imul r11, qword ptr [rbp - 0x10]
    r11 = v3497;

    // 0x1417ec071: sub rcx, r14
    rcx = t9;

    // 0x1417ec074: mov rdi, r14
    rdi = v3437;

    // 0x1417ec081: add r15, rcx
    r15 = t10;

    // 0x1417ec08e: mov r11, rax
    r11 = v3045;

    // 0x1417ec091: xor r11, r10
    r11 = v3629;

    // 0x1417ec098: mov rcx, r11
    rcx = v3640;

    // 0x1417ec09f: mov rax, r11
    rax = v3640;

    // 0x1417ec0b6: mov r14, r9
    r14 = v3383;

    // 0x1417ec0b9: xor r14, rbx
    r14 = t11;

    // 0x1417ec0bc: imul r14, rbx
    r14 = t12;

    // 0x1417ec0c0: mov rcx, r14
    rcx = v3687;

    // 0x1417ec0c3: shr rcx, 0x3c
    rcx = t13;

    // 0x1417ec0c7: mov r11, r14
    r11 = v3687;

    // 0x1417ec0ca: shr r11, 0x20
    r11 = t14;

    // 0x1417ec0ce: shr r11, cl
    r11 = t15;

    // 0x1417ec0dc: xor r11, r14
    r11 = t16;

    // 0x1417ec0df: imul r11, rbx
    r11 = t17;

    // 0x1417ec0ed: mov rbx, r9
    rbx = v3383;

    // 0x1417ec0f0: xor rbx, rsi
    rbx = t18;

    // 0x1417ec0f3: imul rbx, rsi
    rbx = t19;

    // 0x1417ec0f7: mov rcx, rbx
    rcx = v3760;

    // 0x1417ec0fa: shr rcx, 0x3c
    rcx = t20;

    // 0x1417ec0fe: mov r10, rbx
    r10 = v3760;

    // 0x1417ec101: shr r10, 0x20
    r10 = t21;

    // 0x1417ec105: shr r10, cl
    r10 = t22;

    // 0x1417ec108: xor r10, rbx
    r10 = t23;

    // 0x1417ec10b: imul r10, rsi
    r10 = t24;

    // 0x1417ec10f: xor r11, r10
    r11 = t25;

    // 0x1417ec11c: mov rbx, r9
    rbx = v3383;

    // 0x1417ec11f: xor rbx, rsi
    rbx = t26;

    // 0x1417ec122: imul rbx, rsi
    rbx = t27;

    // 0x1417ec126: mov rcx, rbx
    rcx = v3818;

    // 0x1417ec129: shr rcx, 0x3c
    rcx = t28;

    // 0x1417ec12d: mov r14, rbx
    r14 = v3818;

    // 0x1417ec130: shr r14, 0x20
    r14 = t29;

    // 0x1417ec134: shr r14, cl
    r14 = t30;

    // 0x1417ec141: xor rcx, r11
    rcx = t31;

    // 0x1417ec144: xor r14, rbx
    r14 = t32;

    // 0x1417ec147: imul r14, rsi
    r14 = t33;

    // 0x1417ec14b: xor r14, r10
    r14 = t34;

    // 0x1417ec158: xor rsi, r14
    rsi = t35;

    // 0x1417ec15b: or rsi, rcx
    rsi = t36;

    // 0x1417ec168: mov rbx, r9
    rbx = v3383;

    // 0x1417ec16b: xor rbx, r11
    rbx = t37;

    // 0x1417ec16e: imul rbx, r11
    rbx = t38;

    // 0x1417ec172: mov rcx, rbx
    rcx = v3901;

    // 0x1417ec175: shr rcx, 0x3c
    rcx = t39;

    // 0x1417ec179: mov r14, rbx
    r14 = v3901;

    // 0x1417ec17c: shr r14, 0x20
    r14 = t40;

    // 0x1417ec180: shr r14, cl
    r14 = t41;

    // 0x1417ec183: xor r14, rbx
    r14 = t42;

    // 0x1417ec186: imul r14, r11
    r14 = t43;

    // 0x1417ec18a: xor r14, r10
    r14 = t44;

    // 0x1417ec197: xor rcx, r14
    rcx = t45;

    // 0x1417ec19a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3335;

    // 0x1417ec19e: mov r14, rdx
    r14 = v3957;

    // 0x1417ec1be: imul rbx, r13
    rbx = t46;

    // 0x1417ec1cc: mov r11, r14
    r11 = v3972;

    // 0x1417ec1da: add rbx, r11
    rbx = v3991;

    // 0x1417ec1e4: add r12, rbx
    r12 = t47;

    // 0x1417ec1ee: mov r11, qword ptr [rbp - 0x20]
    r11 = v2981;

    // 0x1417ec1f2: mov r13, qword ptr [rbp - 0x40]
    r13 = v3573;

    // 0x1417ec1fe: add r15, rdi
    r15 = v3617;

    // 0x1417ec215: mov r11, qword ptr [rbp - 0x18]
    r11 = v2853;

    // 0x1417ec22d: sub rbx, r12
    rbx = v4108;

    // 0x1417ec230: imul rbx, rax
    rbx = v4110;

    // 0x1417ec236: or rcx, rsi
    rcx = t48;

    // 0x1417ec239: sete al
    rax = t49;

    // 0x1417ec246: xor r9, rsi
    r9 = t50;

    // 0x1417ec249: imul r9, rsi
    r9 = t51;

    // 0x1417ec24d: mov rcx, r9
    rcx = v4147;

    // 0x1417ec250: shr rcx, 0x3c
    rcx = t52;

    // 0x1417ec254: mov rdx, r9
    rdx = v4147;

    // 0x1417ec257: shr rdx, 0x20
    rdx = t53;

    // 0x1417ec25b: shr rdx, cl
    rdx = t54;

    // 0x1417ec25e: mov rcx, rax
    rcx = v4136;

    // 0x1417ec261: and ecx, r11d
    rcx = t55;

    // 0x1417ec26b: xor rdx, r9
    rdx = t56;

    // 0x1417ec26e: imul rdx, rsi
    rdx = t57;

    // 0x1417ec272: xor rdx, r10
    rdx = t58;

    // 0x1417ec27c: add rbx, r12
    rbx = v4118;

    // 0x1417ec27f: mov rax, rdx
    rax = v4208;

    // 0x1417ec282: sub rax, rbx
    rax = t59;

    // 0x1417ec28f: add r12, rax
    r12 = t60;

    // 0x1417ec292: imul r12, rcx
    r12 = t61;

    // 0x1417ec296: add r12, rbx
    r12 = t62;

    // 0x1417ec2a3: mov r9, rdi
    r9 = v3617;

    // 0x1417ec2a6: xor r9, rsi
    r9 = t63;

    // 0x1417ec2a9: imul r9, rsi
    r9 = t64;

    // 0x1417ec2ad: mov rcx, r9
    rcx = v4277;

    // 0x1417ec2b0: shr rcx, 0x3c
    rcx = t65;

    // 0x1417ec2b4: mov rdx, r9
    rdx = v4277;

    // 0x1417ec2b7: shr rdx, 0x20
    rdx = t66;

    // 0x1417ec2bb: shr rdx, cl
    rdx = t67;

    // 0x1417ec2c8: mov rax, rdi
    rax = v3617;

    // 0x1417ec2cb: mov r11, rdi
    r11 = v3617;

    // 0x1417ec2ce: xor rax, r10
    rax = t68;

    // 0x1417ec2d1: imul rax, r10
    rax = t69;

    // 0x1417ec2d5: mov rcx, rax
    rcx = v4319;

    // 0x1417ec2d8: shr rcx, 0x3c
    rcx = t70;

    // 0x1417ec2dc: mov rbx, rax
    rbx = v4319;

    // 0x1417ec2df: shr rbx, 0x20
    rbx = t71;

    // 0x1417ec2e3: shr rbx, cl
    rbx = t72;

    // 0x1417ec2e6: xor rdx, r9
    rdx = t73;

    // 0x1417ec2e9: imul rdx, rsi
    rdx = t74;

    // 0x1417ec2ed: xor rbx, rax
    rbx = t75;

    // 0x1417ec2f0: imul rbx, r10
    rbx = t76;

    // 0x1417ec2f7: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2917;

    // 0x1417ec308: sub r14, r12
    r14 = t77;

    // 0x1417ec315: imul r14, rax
    r14 = v4383;

    // 0x1417ec319: xor rbx, rdx
    rbx = t78;

    // 0x1417ec328: xor rsi, rbx
    rsi = t79;

    // 0x1417ec32b: setne al
    rax = t80;

    // 0x1417ec33c: mov r9, r11
    r9 = v4310;

    // 0x1417ec33f: xor r9, rax
    r9 = t81;

    // 0x1417ec342: imul r9, rax
    r9 = t82;

    // 0x1417ec346: mov rcx, r9
    rcx = v4455;

    // 0x1417ec349: shr rcx, 0x3c
    rcx = t83;

    // 0x1417ec34d: mov r10, r9
    r10 = v4455;

    // 0x1417ec350: shr r10, 0x20
    r10 = t84;

    // 0x1417ec354: shr r10, cl
    r10 = t85;

    // 0x1417ec357: xor r10, r9
    r10 = t86;

    // 0x1417ec35a: imul r10, rax
    r10 = t87;

    // 0x1417ec35e: xor r10, rdx
    r10 = t88;

    // 0x1417ec36d: xor rax, r10
    rax = t89;

    // 0x1417ec370: setne cl
    rcx = t90;

    // 0x1417ec37a: or rax, rsi
    rax = t91;

    // 0x1417ec37d: sete bl
    rbx = t92;

    // 0x1417ec391: mov rsi, r11
    rsi = v4310;

    // 0x1417ec394: xor rsi, rax
    rsi = t93;

    // 0x1417ec397: imul rsi, rax
    rsi = t94;

    // 0x1417ec39b: mov rcx, rsi
    rcx = v4562;

    // 0x1417ec39e: shr rcx, 0x3c
    rcx = t95;

    // 0x1417ec3a2: mov r9, rsi
    r9 = v4562;

    // 0x1417ec3a5: shr r9, 0x20
    r9 = t96;

    // 0x1417ec3a9: shr r9, cl
    r9 = t97;

    // 0x1417ec3ac: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3544;

    // 0x1417ec3b5: and bl, dil
    rbx = t98;

    // 0x1417ec3b8: xor r9, rsi
    r9 = t99;

    // 0x1417ec3bb: imul r9, rax
    r9 = t100;

    // 0x1417ec3bf: xor r9, rdx
    r9 = t101;

    // 0x1417ec3d3: setne cl
    rcx = t102;

    // 0x1417ec3da: sete sil
    rsi = t103;

    // 0x1417ec3de: mov rdi, rsi
    rdi = v4666;

    // 0x1417ec3eb: mov rsi, r11
    rsi = v4310;

    // 0x1417ec3ee: xor rsi, rax
    rsi = t104;

    // 0x1417ec3f1: imul rsi, rax
    rsi = t105;

    // 0x1417ec3f5: mov rcx, rsi
    rcx = v4681;

    // 0x1417ec3f8: shr rcx, 0x3c
    rcx = t106;

    // 0x1417ec3fc: mov r15, rsi
    r15 = v4681;

    // 0x1417ec3ff: shr r15, 0x20
    r15 = t107;

    // 0x1417ec403: shr r15, cl
    r15 = t108;

    // 0x1417ec406: movzx ecx, bl
    rcx = t109;

    // 0x1417ec409: and edi, ecx
    rdi = t110;

    // 0x1417ec40b: mov rbx, rdi
    rbx = v4715;

    // 0x1417ec412: xor r15, rsi
    r15 = t111;

    // 0x1417ec415: imul r15, rax
    r15 = t112;

    // 0x1417ec419: xor r15, rdx
    r15 = t113;

    // 0x1417ec41c: mov rdx, r15
    rdx = v4746;

    // 0x1417ec41f: sub rdx, r12
    rdx = t114;

    // 0x1417ec422: sub rdx, r14
    rdx = t115;

    // 0x1417ec42f: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3045;

    // 0x1417ec433: mov r9, rdi
    r9 = v4773;

    // 0x1417ec436: xor r9, rsi
    r9 = v4771;

    // 0x1417ec43d: mov rcx, r9
    rcx = v4784;

    // 0x1417ec444: mov rax, r9
    rax = v4784;

    // 0x1417ec458: add r13, rdx
    r13 = t116;

    // 0x1417ec46c: mov rsi, rdi
    rsi = v4773;

    // 0x1417ec46f: mov r11, rdi
    r11 = v4773;

    // 0x1417ec472: xor rsi, rdx
    rsi = v4834;

    // 0x1417ec479: mov rcx, rsi
    rcx = v4847;

    // 0x1417ec480: mov r9, rsi
    r9 = v4847;

    // 0x1417ec4ab: mov r9, rdi
    r9 = v4773;

    // 0x1417ec4ae: xor r9, rsi
    r9 = v4903;

    // 0x1417ec4b5: mov rcx, r9
    rcx = v4914;

    // 0x1417ec4bc: mov r10, r9
    r10 = v4914;

    // 0x1417ec4dd: imul r13, rbx
    r13 = t117;

    // 0x1417ec4e9: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2981;

    // 0x1417ec4f8: lea r8, [r14 + r13]
    r8 = t118;

    // 0x1417ec4fc: add r8, r12
    r8 = t119;

    // 0x1417ec509: sub rdi, r8
    rdi = t120;

    // 0x1417ec520: mov r10, r11
    r10 = v4838;

    // 0x1417ec523: xor r10, rsi
    r10 = v5044;

    // 0x1417ec52a: mov rcx, r10
    rcx = v5055;

    // 0x1417ec531: mov r9, r10
    r9 = v5055;

    // 0x1417ec56b: mov rcx, r11
    rcx = v4838;

    // 0x1417ec57c: mov rdx, rcx
    rdx = v5134;

    // 0x1417ec57f: mov rsi, rcx
    rsi = v5134;

    // 0x1417ec582: xor rdx, r11
    rdx = v5140;

    // 0x1417ec589: mov rcx, rdx
    rcx = v5153;

    // 0x1417ec590: mov r13, rdx
    r13 = v5153;

    // 0x1417ec59e: add r10, rsi
    r10 = v5144;

    // 0x1417ec5b2: imul rcx, qword ptr [rbp - 0x58]
    rcx = t121;

    // 0x1417ec5b7: add rcx, rsi
    rcx = v5214;

    // 0x1417ec5c8: mov rax, r13
    rax = v5248;

    // 0x1417ec5cb: sub rax, r12
    rax = t122;

    // 0x1417ec5ce: sub rax, r14
    rax = t123;

    // 0x1417ec5d1: sub rax, qword ptr [rbp - 0x10]
    rax = t124;

    // 0x1417ec5d5: sub rax, rdi
    rax = v5273;

    // 0x1417ec5e2: add r12, rax
    r12 = t125;

    // 0x1417ec5e5: add r8, qword ptr [rbp - 0x60]
    r8 = t126;

    // 0x1417ec5e9: add r8, rdi
    r8 = v5299;

    // 0x1417ec5f6: add rax, r8
    rax = t127;

    // 0x1417ec5fd: add rax, r12
    rax = v5317;

    // 0x1417ec611: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3368;

    // 0x1417ec618: imul rax, rdi
    rax = t128;

    // 0x1417ec61c: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3972;

    // 0x1417ec62e: add rsi, rax
    rsi = v5359;

    // 0x1417ec63f: mov r9, qword ptr [rbp - 0x50]
    r9 = v3335;

    // 0x1417ec647: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4208;

    // 0x1417ec64e: sub rcx, rax
    rcx = v5395;

    // 0x1417ec65b: add r8, rcx
    r8 = t129;

    // 0x1417ec65e: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4179;

    // 0x1417ec665: imul r8, rcx
    r8 = t130;

    // 0x1417ec669: add r8, rax
    r8 = v5417;

    // 0x1417ec66c: sub r15, r8
    r15 = t131;

    // 0x1417ec679: add rax, r15
    rax = t132;

    // 0x1417ec67c: mov r11, rax
    r11 = v5439;

    // 0x1417ec67f: mov al, byte ptr [rbp - 1]
    rax = t133;

    // 0x1417ec682: not al
    rax = t134;

    // 0x1417ec684: or al, byte ptr [rbp - 0x48]
    rax = t134;

    // 0x1417ec687: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4391;

    // 0x1417ec68e: mov r14, qword ptr [rbp - 0x90]
    r14 = v4090;

    // 0x1417ec695: or r14, r10
    r14 = v5462;

    // 0x1417ec6a0: mov rax, rcx
    rax = v5415;

    // 0x1417ec6a3: or r15, rcx
    r15 = v5415;

    // 0x1417ec6b4: imul r12, r15
    r12 = t135;

    // 0x1417ec6c2: add r15, r12
    r15 = t136;

    // 0x1417ec6c5: imul r15, r10
    r15 = v5508;

    // 0x1417ec6cd: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4715;

    // 0x1417ec6d1: imul r11, rcx
    r11 = t137;

    // 0x1417ec6d9: sub r12, r15
    r12 = t138;

    // 0x1417ec6e6: add r10, r12
    r10 = t139;

    // 0x1417ec6e9: imul r10, rcx
    r10 = t140;

    // 0x1417ec6f1: or rcx, rax
    rcx = t141;

    // 0x1417ec6f4: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4014;

    // 0x1417ec6fb: add r10, qword ptr [rbp - 0x98]
    r10 = t142;

    // 0x1417ec702: mov r15, rdi
    r15 = v5357;

    // 0x1417ec705: imul r15, rdx
    r15 = t143;

    // 0x1417ec709: mov rdx, rcx
    rdx = v5581;

    // 0x1417ec70c: or rdx, r14
    rdx = t144;

    // 0x1417ec70f: mov rax, qword ptr [rbp - 0xc8]
    rax = v4033;

    // 0x1417ec716: imul rax, rdx
    rax = t145;

    // 0x1417ec71a: add rsi, rax
    rsi = t146;

    // 0x1417ec71d: sub r10, rax
    r10 = t147;

    // 0x1417ec720: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3999;

    // 0x1417ec727: sub rdi, rax
    rdi = t148;

    // 0x1417ec72a: add rdi, r15
    rdi = t149;

    // 0x1417ec72d: mov r11, qword ptr [rbp - 0x70]
    r11 = v4998;

    // 0x1417ec735: add rsi, r10
    rsi = v5619;

    // 0x1417ec738: sub rdi, r10
    rdi = v5645;

    // 0x1417ec73f: add rdi, rsi
    rdi = v5659;

    // 0x1417ec742: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3353;

    // 0x1417ec749: mov rax, qword ptr [rbp - 0x10]
    rax = v5329;

    // 0x1417ec754: mov rax, r14
    rax = v5464;

    // 0x1417ec757: or rax, r11
    rax = v5713;

    // 0x1417ec75a: or rax, r9
    rax = v5715;

    // 0x1417ec75d: mov r14, r9
    r14 = v5389;

    // 0x1417ec760: or rax, rcx
    rax = t150;

    // 0x1417ec763: mov r15, rax
    r15 = v5731;

    // 0x1417ec766: or r15, rbx
    r15 = v5738;

    // 0x1417ec773: imul rcx, r15
    rcx = t151;

    // 0x1417ec781: add r10, rcx
    r10 = t152;

    // 0x1417ec784: imul r10, qword ptr [rbp - 0xe0]
    r10 = t153;

    // 0x1417ec79e: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v2794;

    // 0x1417ec7a9: imul rax, rdi
    rax = t154;

    // 0x1417ec7b7: imul rcx, rax
    rcx = t155;

    // 0x1417ec7bb: add rcx, r10
    rcx = t156;

    // 0x1417ec7cc: imul rax, r9
    rax = t157;

    // 0x1417ec7d0: add rax, r10
    rax = t158;

    // 0x1417ec7d7: add rax, rcx
    rax = v5798;

    // 0x1417ec7de: mov rax, qword ptr [rbp - 0x68]
    rax = v5186;

    // 0x1417ec7e9: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4653;

    // 0x1417ec7ed: or rcx, qword ptr [rbp - 0xb0]
    rcx = t159;

    // 0x1417ec7f4: or rdx, r14
    rdx = v5606;

    // 0x1417ec7f7: mov r10, qword ptr [rbp - 0x58]
    r10 = v3411;

    // 0x1417ec7fb: imul rdx, r10
    rdx = t160;

    // 0x1417ec809: mov r14, rdx
    r14 = v5878;

    // 0x1417ec80c: imul rdx, rdi
    rdx = t161;

    // 0x1417ec810: mov rax, qword ptr [rbp - 0x18]
    rax = v5218;

    // 0x1417ec814: add rax, rdx
    rax = t162;

    // 0x1417ec81f: sub r12, qword ptr [rbp - 0x20]
    r12 = t163;

    // 0x1417ec82d: add r9, r12
    r9 = t164;

    // 0x1417ec83d: or rax, rbx
    rax = v5125;

    // 0x1417ec840: or rax, qword ptr [rbp - 0x40]
    rax = v4431;

    // 0x1417ec844: or rax, rcx
    rax = t165;

    // 0x1417ec851: imul rcx, rax
    rcx = t166;

    // 0x1417ec85f: add rax, rcx
    rax = t167;

    // 0x1417ec862: imul rax, qword ptr [rbp - 0xf0]
    rax = t168;

    // 0x1417ec87b: imul rax, r15
    rax = t169;

    // 0x1417ec889: add rcx, rax
    rcx = t170;

    // 0x1417ec88c: imul rcx, qword ptr [rbp - 0x100]
    rcx = t171;

    // 0x1417ec89f: mov rcx, r10
    rcx = v5876;

    // 0x1417ec8a2: imul rax, r10
    rax = t172;

    // 0x1417ec8b0: imul r14, rdi
    r14 = t173;

    // 0x1417ec8b4: add r14, rax
    r14 = t174;

    // 0x1417ec8b7: imul rcx, rdi
    rcx = t175;

    // 0x1417ec8bb: add rcx, rdx
    rcx = t176;

    // 0x1417ec8be: mov rax, qword ptr [rbp - 0x18]
    rax = v5900;

    // 0x1417ec8c2: add r14, rax
    r14 = v6045;

    // 0x1417ec8c5: sub rcx, rax
    rcx = v6057;

    // 0x1417ec8cc: add rcx, r14
    rcx = v6067;

    // 0x1417ec8d6: sub r13, r8
    r13 = t177;

    // 0x1417ec8d9: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5533;

    // 0x1417ec8dd: sub r13, rcx
    r13 = t178;

    // 0x1417ec8ea: add rax, r13
    rax = t179;

    // 0x1417ec8ed: add r8, qword ptr [rbp - 0x60]
    r8 = t180;

    // 0x1417ec8f1: add r8, rcx
    r8 = t181;

    // 0x1417ec8fe: add rcx, r8
    rcx = t182;

    // 0x1417ec905: add rcx, rax
    rcx = v6152;

    // 0x1417ec920: imul rcx, qword ptr [rbp - 0x38]
    rcx = t183;

    // 0x1417ec925: sub r12, r9
    r12 = v5915;

    // 0x1417ec932: add rax, r12
    rax = t184;

    // 0x1417ec939: add rcx, qword ptr [rbp - 0xe8]
    rcx = t185;

    // 0x1417ec940: add rcx, qword ptr [rbp - 0x48]
    rcx = t186;

    // 0x1417ec944: add rcx, qword ptr [rbp - 0x20]
    rcx = t187;

    // 0x1417ec948: add rcx, r9
    rcx = v6235;

    // 0x1417ec94b: add rcx, rax
    rcx = v6243;

    // 0x1417ec958: add rax, rcx
    rax = t188;

    // 0x1417ec95b: add rax, qword ptr [rbp - 0x10]
    rax = t189;

    // 0x1417ec95f: mov r12, rsi
    r12 = v5687;

    // 0x1417ec969: pop rbp
    rbp = v2057;

    // 0x1403a7624: mov rsp, r12
    rsp = v6277;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5679;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5763;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5828;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5847;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v5985;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6016;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6087;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a7634: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t190;
    *(uint8_t*)0x7fff001fee4e = t191;
    *(uint8_t*)0x7fff001fee4d = t192;
    *(uint8_t*)0x7fff001fee4c = t193;
    *(uint8_t*)0x7fff001fee4b = t194;
    *(uint8_t*)0x7fff001fee4a = t195;
    *(uint8_t*)0x7fff001fee49 = t196;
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
    *(uint8_t*)0x7fff001fee77 = t197;
    *(uint8_t*)0x7fff001fee76 = t198;
    *(uint8_t*)0x7fff001fee75 = t199;
    *(uint8_t*)0x7fff001fee74 = t200;
    *(uint8_t*)0x7fff001fee73 = t201;
    *(uint8_t*)0x7fff001fee72 = t202;
    *(uint8_t*)0x7fff001fee71 = t203;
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
    *(uint8_t*)0x7fff001fee97 = t204;
    *(uint8_t*)0x7fff001fee96 = t205;
    *(uint8_t*)0x7fff001fee95 = t206;
    *(uint8_t*)0x7fff001fee94 = t207;
    *(uint8_t*)0x7fff001fee93 = t208;
    *(uint8_t*)0x7fff001fee92 = t209;
    *(uint8_t*)0x7fff001fee91 = t210;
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
    *(uint8_t*)0x7fff001feecf = t211;
    *(uint8_t*)0x7fff001feece = t212;
    *(uint8_t*)0x7fff001feecd = t213;
    *(uint8_t*)0x7fff001feecc = t214;
    *(uint8_t*)0x7fff001feecb = t215;
    *(uint8_t*)0x7fff001feeca = t216;
    *(uint8_t*)0x7fff001feec9 = t217;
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
    *(uint8_t*)0x7fff001fee27 = t218;
    *(uint8_t*)0x7fff001fee26 = t219;
    *(uint8_t*)0x7fff001fee25 = t220;
    *(uint8_t*)0x7fff001fee24 = t221;
    *(uint8_t*)0x7fff001fee23 = t222;
    *(uint8_t*)0x7fff001fee22 = t223;
    *(uint8_t*)0x7fff001fee21 = t224;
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
    *(uint8_t*)0x7fff001fef2f = t225;
    *(uint8_t*)0x7fff001fef2e = t226;
    *(uint8_t*)0x7fff001fef2d = t227;
    *(uint8_t*)0x7fff001fef2c = t228;
    *(uint8_t*)0x7fff001fef2b = t229;
    *(uint8_t*)0x7fff001fef2a = t230;
    *(uint8_t*)0x7fff001fef29 = t231;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t232;
    *(uint8_t*)0x7fff001fef3e = t233;
    *(uint8_t*)0x7fff001fef3d = t234;
    *(uint8_t*)0x7fff001fef3c = t235;
    *(uint8_t*)0x7fff001fef3b = t236;
    *(uint8_t*)0x7fff001fef3a = t237;
    *(uint8_t*)0x7fff001fef39 = t238;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t239;
    *(uint8_t*)0x7fff001fef46 = t240;
    *(uint8_t*)0x7fff001fef45 = t241;
    *(uint8_t*)0x7fff001fef44 = t242;
    *(uint8_t*)0x7fff001fef43 = t243;
    *(uint8_t*)0x7fff001fef42 = t244;
    *(uint8_t*)0x7fff001fef41 = t245;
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
    *(uint8_t*)0x7fff001fef67 = t246;
    *(uint8_t*)0x7fff001fef66 = t247;
    *(uint8_t*)0x7fff001fef65 = t248;
    *(uint8_t*)0x7fff001fef64 = t249;
    *(uint8_t*)0x7fff001fef63 = t250;
    *(uint8_t*)0x7fff001fef62 = t251;
    *(uint8_t*)0x7fff001fef61 = t252;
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
    *(uint8_t*)0x7fff001fef97 = t253;
    *(uint8_t*)0x7fff001fef96 = t254;
    *(uint8_t*)0x7fff001fef95 = t255;
    *(uint8_t*)0x7fff001fef94 = t256;
    *(uint8_t*)0x7fff001fef93 = t257;
    *(uint8_t*)0x7fff001fef92 = t258;
    *(uint8_t*)0x7fff001fef91 = t259;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t260;
    *(uint8_t*)0x7fff001fef9e = t261;
    *(uint8_t*)0x7fff001fef9d = t262;
    *(uint8_t*)0x7fff001fef9c = t263;
    *(uint8_t*)0x7fff001fef9b = t264;
    *(uint8_t*)0x7fff001fef9a = t265;
    *(uint8_t*)0x7fff001fef99 = t266;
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
    *(uint8_t*)0x7fff001fefb7 = t267;
    *(uint8_t*)0x7fff001fefb6 = t268;
    *(uint8_t*)0x7fff001fefb5 = t269;
    *(uint8_t*)0x7fff001fefb4 = t270;
    *(uint8_t*)0x7fff001fefb3 = t271;
    *(uint8_t*)0x7fff001fefb2 = t272;
    *(uint8_t*)0x7fff001fefb1 = t273;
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

    // 0x1403fef50: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141ec0467: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141ec0478: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1417ebd93: push rbp
    *(uint8_t*)0x7fff001fee37 = t246;
    *(uint8_t*)0x7fff001fee36 = t247;
    *(uint8_t*)0x7fff001fee35 = t248;
    *(uint8_t*)0x7fff001fee34 = t249;
    *(uint8_t*)0x7fff001fee33 = t250;
    *(uint8_t*)0x7fff001fee32 = t251;
    *(uint8_t*)0x7fff001fee31 = t252;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1417ebda6: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v2794;

    // 0x1417ebdb5: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t274;
    *(uint8_t*)0x7fff001fed36 = t275;
    *(uint8_t*)0x7fff001fed35 = t276;
    *(uint8_t*)0x7fff001fed34 = t277;
    *(uint8_t*)0x7fff001fed33 = t278;
    *(uint8_t*)0x7fff001fed32 = t279;
    *(uint8_t*)0x7fff001fed31 = t280;
    *(uint64_t*)0x7fff001fed30 = v2807;

    // 0x1417ebdce: cmp r8, rax
    *(bytes<0>*)<sym> = 0x497f897bb40d55eb;

    // 0x1417ebde1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x497f897bb40d55ec;

    // 0x1417ebde8: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2853;

    // 0x1417ebe0e: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x32fe01a2d758d3d9;

    // 0x1417ebe11: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1417ebe21: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x32fe01a2d758d3da;

    // 0x1417ebe27: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2917;

    // 0x1417ebe4a: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xf856ec4669aabed2;

    // 0x1417ebe58: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2981;

    // 0x1417ebf47: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3045;

    // 0x1417ebf77: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x33297b1d5bd480f1;

    // 0x1417ebf84: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3335;

    // 0x1417ebf8f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x5f;
    *(uint8_t*)0x7fff001fedd6 = 0xd1;
    *(uint8_t*)0x7fff001fedd5 = 0x6;
    *(uint8_t*)0x7fff001fedd4 = 0x8d;
    *(uint8_t*)0x7fff001fedd3 = 0x7d;
    *(uint8_t*)0x7fff001fedd2 = 0x44;
    *(uint8_t*)0x7fff001fedd1 = 0x31;
    *(uint64_t*)0x7fff001fedd0 = v3355;

    // 0x1417ebf9b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t281;
    *(uint8_t*)0x7fff001fed56 = t282;
    *(uint8_t*)0x7fff001fed55 = t283;
    *(uint8_t*)0x7fff001fed54 = t284;
    *(uint8_t*)0x7fff001fed53 = t285;
    *(uint8_t*)0x7fff001fed52 = t286;
    *(uint8_t*)0x7fff001fed51 = t287;
    *(uint64_t*)0x7fff001fed50 = v3370;

    // 0x1417ebfb0: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3385;

    // 0x1417ebfbe: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t288;
    *(uint8_t*)0x7fff001fed46 = t289;
    *(uint8_t*)0x7fff001fed45 = t290;
    *(uint8_t*)0x7fff001fed44 = t291;
    *(uint8_t*)0x7fff001fed43 = t292;
    *(uint8_t*)0x7fff001fed42 = t293;
    *(uint8_t*)0x7fff001fed41 = t294;
    *(uint64_t*)0x7fff001fed40 = v3398;

    // 0x1417ebfcc: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t295;
    *(uint8_t*)0x7fff001fedde = t296;
    *(uint8_t*)0x7fff001feddd = t297;
    *(uint8_t*)0x7fff001feddc = t298;
    *(uint8_t*)0x7fff001feddb = t299;
    *(uint8_t*)0x7fff001fedda = t300;
    *(uint8_t*)0x7fff001fedd9 = t301;
    *(uint64_t*)0x7fff001fedd8 = v3411;

    // 0x1417ebfd0: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v3353;

    // 0x1417ec049: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3544;

    // 0x1417ec05d: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3573;

    // 0x1417ec0d8: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3720;

    // 0x1417ec1a1: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t302;
    *(uint8_t*)0x7fff001fed7e = t303;
    *(uint8_t*)0x7fff001fed7d = t304;
    *(uint8_t*)0x7fff001fed7c = t305;
    *(uint8_t*)0x7fff001fed7b = t306;
    *(uint8_t*)0x7fff001fed7a = t307;
    *(uint8_t*)0x7fff001fed79 = t308;
    *(uint64_t*)0x7fff001fed78 = v3368;

    // 0x1417ec1ac: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v3972;

    // 0x1417ec1d3: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3999;

    // 0x1417ec1dd: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t309;
    *(uint8_t*)0x7fff001fed76 = t310;
    *(uint8_t*)0x7fff001fed75 = t311;
    *(uint8_t*)0x7fff001fed74 = t312;
    *(uint8_t*)0x7fff001fed73 = t313;
    *(uint8_t*)0x7fff001fed72 = t314;
    *(uint8_t*)0x7fff001fed71 = t315;
    *(uint64_t*)0x7fff001fed70 = v4014;

    // 0x1417ec1e7: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = t316;
    *(uint8_t*)0x7fff001fed6e = t317;
    *(uint8_t*)0x7fff001fed6d = t318;
    *(uint8_t*)0x7fff001fed6c = t319;
    *(uint8_t*)0x7fff001fed6b = t320;
    *(uint8_t*)0x7fff001fed6a = t321;
    *(uint8_t*)0x7fff001fed69 = t322;
    *(uint64_t*)0x7fff001fed68 = v4033;

    // 0x1417ec21c: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4090;

    // 0x1417ec261: and ecx, r11d
    *(bytes<0>*)<sym> = t323;

    // 0x1417ec264: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t324;
    *(uint8_t*)0x7fff001fed8e = t325;
    *(uint8_t*)0x7fff001fed8d = t326;
    *(uint8_t*)0x7fff001fed8c = t327;
    *(uint8_t*)0x7fff001fed8b = t328;
    *(uint8_t*)0x7fff001fed8a = t329;
    *(uint8_t*)0x7fff001fed89 = t330;
    *(uint64_t*)0x7fff001fed88 = v4179;

    // 0x1417ec275: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t331;
    *(uint8_t*)0x7fff001fedae = t332;
    *(uint8_t*)0x7fff001fedad = t333;
    *(uint8_t*)0x7fff001fedac = t334;
    *(uint8_t*)0x7fff001fedab = t335;
    *(uint8_t*)0x7fff001fedaa = t336;
    *(uint8_t*)0x7fff001feda9 = t337;
    *(uint64_t*)0x7fff001feda8 = v4208;

    // 0x1417ec30e: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4391;

    // 0x1417ec32e: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4431;

    // 0x1417ec373: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4518;

    // 0x1417ec38a: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = v1039;
    *(uint8_t*)0x7fff001fed9e = v1037;
    *(uint8_t*)0x7fff001fed9d = v1035;
    *(uint8_t*)0x7fff001fed9c = v1033;
    *(uint8_t*)0x7fff001fed9b = v1031;
    *(uint8_t*)0x7fff001fed9a = v1029;
    *(uint8_t*)0x7fff001fed99 = v1027;
    *(uint64_t*)0x7fff001fed98 = v4310;

    // 0x1417ec3b0: mov qword ptr [r13 + rcx], r15
    *(uint8_t*)0x7fff001ff00f = v1039;
    *(uint8_t*)0x7fff001ff00e = v1037;
    *(uint8_t*)0x7fff001ff00d = v1035;
    *(uint8_t*)0x7fff001ff00c = v1033;
    *(uint8_t*)0x7fff001ff00b = v1031;
    *(uint8_t*)0x7fff001ff00a = v1029;
    *(uint8_t*)0x7fff001ff009 = v1027;
    *(uint64_t*)0x7fff001ff008 = v4064;

    // 0x1417ec3d0: cmp r9, rax
    *(bytes<0>*)<sym> = t338;

    // 0x1417ec3d6: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4653;

    // 0x1417ec406: movzx ecx, bl
    *(bytes<0>*)<sym> = t339;
    *(bytes<0>*)<sym> = t340;

    // 0x1417ec409: and edi, ecx
    *(bytes<0>*)<sym> = t341;

    // 0x1417ec40e: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t342;
    *(uint8_t*)0x7fff001fedbe = t343;
    *(uint8_t*)0x7fff001fedbd = t344;
    *(uint8_t*)0x7fff001fedbc = t345;
    *(uint8_t*)0x7fff001fedbb = t346;
    *(uint8_t*)0x7fff001fedba = t347;
    *(uint8_t*)0x7fff001fedb9 = t348;
    *(uint64_t*)0x7fff001fedb8 = v4715;

    // 0x1417ec4e1: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t349;
    *(uint8_t*)0x7fff001fee26 = t350;
    *(uint8_t*)0x7fff001fee25 = t351;
    *(uint8_t*)0x7fff001fee24 = t352;
    *(uint8_t*)0x7fff001fee23 = t353;
    *(uint8_t*)0x7fff001fee22 = t354;
    *(uint8_t*)0x7fff001fee21 = t355;
    *(uint64_t*)0x7fff001fee20 = v4970;

    // 0x1417ec4e5: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = 0x69;

    // 0x1417ec4f4: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4998;

    // 0x1417ec551: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8644b42bdcaeec02;

    // 0x1417ec5a1: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5186;

    // 0x1417ec5ba: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t356;
    *(uint8_t*)0x7fff001fee1e = t357;
    *(uint8_t*)0x7fff001fee1d = t358;
    *(uint8_t*)0x7fff001fee1c = t359;
    *(uint8_t*)0x7fff001fee1b = t360;
    *(uint8_t*)0x7fff001fee1a = t361;
    *(uint8_t*)0x7fff001fee19 = t362;
    *(uint64_t*)0x7fff001fee18 = v5218;

    // 0x1417ec600: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t363;
    *(uint8_t*)0x7fff001fee26 = t364;
    *(uint8_t*)0x7fff001fee25 = t365;
    *(uint8_t*)0x7fff001fee24 = t366;
    *(uint8_t*)0x7fff001fee23 = t367;
    *(uint8_t*)0x7fff001fee22 = t368;
    *(uint8_t*)0x7fff001fee21 = t369;
    *(uint64_t*)0x7fff001fee20 = v5329;

    // 0x1417ec6a6: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t370;
    *(uint8_t*)0x7fff001fedfe = t371;
    *(uint8_t*)0x7fff001fedfd = t372;
    *(uint8_t*)0x7fff001fedfc = t373;
    *(uint8_t*)0x7fff001fedfb = t328;
    *(uint8_t*)0x7fff001fedfa = t329;
    *(uint8_t*)0x7fff001fedf9 = t330;
    *(uint64_t*)0x7fff001fedf8 = v5482;

    // 0x1417ec6c9: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t374;
    *(uint8_t*)0x7fff001fedee = t375;
    *(uint8_t*)0x7fff001feded = t376;
    *(uint8_t*)0x7fff001fedec = t377;
    *(uint8_t*)0x7fff001fedeb = t378;
    *(uint8_t*)0x7fff001fedea = t379;
    *(uint8_t*)0x7fff001fede9 = t380;
    *(uint64_t*)0x7fff001fede8 = v5516;

    // 0x1417ec6d5: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t381;
    *(uint8_t*)0x7fff001fee06 = t382;
    *(uint8_t*)0x7fff001fee05 = t383;
    *(uint8_t*)0x7fff001fee04 = t384;
    *(uint8_t*)0x7fff001fee03 = t385;
    *(uint8_t*)0x7fff001fee02 = t386;
    *(uint8_t*)0x7fff001fee01 = t387;
    *(uint64_t*)0x7fff001fee00 = v5533;

    // 0x1417ec6ed: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t388;
    *(uint8_t*)0x7fff001fee16 = t389;
    *(uint8_t*)0x7fff001fee15 = t390;
    *(uint8_t*)0x7fff001fee14 = t391;
    *(uint8_t*)0x7fff001fee13 = t392;
    *(uint8_t*)0x7fff001fee12 = t393;
    *(uint8_t*)0x7fff001fee11 = t394;
    *(uint64_t*)0x7fff001fee10 = v5566;

    // 0x1417ec74d: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001fee47 = t395;
    *(uint8_t*)0x7fff001fee46 = t396;
    *(uint8_t*)0x7fff001fee45 = t397;
    *(uint8_t*)0x7fff001fee44 = t398;
    *(uint8_t*)0x7fff001fee43 = t399;
    *(uint8_t*)0x7fff001fee42 = t400;
    *(uint8_t*)0x7fff001fee41 = t401;
    *(uint64_t*)0x7fff001fee40 = v5689;

    // 0x1417ec750: mov qword ptr [rsi + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t402;
    *(uint8_t*)0x7fff001fee4e = t403;
    *(uint8_t*)0x7fff001fee4d = t404;
    *(uint8_t*)0x7fff001fee4c = t405;
    *(uint8_t*)0x7fff001fee4b = t406;
    *(uint8_t*)0x7fff001fee4a = t407;
    *(uint8_t*)0x7fff001fee49 = t408;
    *(uint64_t*)0x7fff001fee48 = v5679;

    // 0x1417ec78c: mov qword ptr [rsi + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t409;
    *(uint8_t*)0x7fff001fee76 = t410;
    *(uint8_t*)0x7fff001fee75 = t411;
    *(uint8_t*)0x7fff001fee74 = t412;
    *(uint8_t*)0x7fff001fee73 = t413;
    *(uint8_t*)0x7fff001fee72 = t414;
    *(uint8_t*)0x7fff001fee71 = t415;
    *(uint64_t*)0x7fff001fee70 = v5763;

    // 0x1417ec7da: mov qword ptr [rsi + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t416;
    *(uint8_t*)0x7fff001fee8e = t417;
    *(uint8_t*)0x7fff001fee8d = t418;
    *(uint8_t*)0x7fff001fee8c = t419;
    *(uint8_t*)0x7fff001fee8b = t420;
    *(uint8_t*)0x7fff001fee8a = t421;
    *(uint8_t*)0x7fff001fee89 = t422;
    *(uint64_t*)0x7fff001fee88 = v5828;

    // 0x1417ec7e2: mov qword ptr [rsi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5847;

    // 0x1417ec81b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5900;

    // 0x1417ec86a: mov qword ptr [rsi + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t423;
    *(uint8_t*)0x7fff001fef66 = t424;
    *(uint8_t*)0x7fff001fef65 = t425;
    *(uint8_t*)0x7fff001fef64 = t426;
    *(uint8_t*)0x7fff001fef63 = t427;
    *(uint8_t*)0x7fff001fef62 = t428;
    *(uint8_t*)0x7fff001fef61 = t429;
    *(uint64_t*)0x7fff001fef60 = v5985;

    // 0x1417ec894: mov qword ptr [rsi + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t430;
    *(uint8_t*)0x7fff001fef96 = t431;
    *(uint8_t*)0x7fff001fef95 = t432;
    *(uint8_t*)0x7fff001fef94 = t433;
    *(uint8_t*)0x7fff001fef93 = t434;
    *(uint8_t*)0x7fff001fef92 = t435;
    *(uint8_t*)0x7fff001fef91 = t436;
    *(uint64_t*)0x7fff001fef90 = v6016;

    // 0x1417ec8cf: mov qword ptr [rsi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t437;
    *(uint8_t*)0x7fff001fefb6 = t438;
    *(uint8_t*)0x7fff001fefb5 = t439;
    *(uint8_t*)0x7fff001fefb4 = t440;
    *(uint8_t*)0x7fff001fefb3 = t441;
    *(uint8_t*)0x7fff001fefb2 = t442;
    *(uint8_t*)0x7fff001fefb1 = t443;
    *(uint64_t*)0x7fff001fefb0 = v6087;

    // 0x1417ec908: mov qword ptr [rsi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t444;
    *(uint8_t*)0x7fff001fefde = t445;
    *(uint8_t*)0x7fff001fefdd = t446;
    *(uint8_t*)0x7fff001fefdc = t447;
    *(uint8_t*)0x7fff001fefdb = t448;
    *(uint8_t*)0x7fff001fefda = t449;
    *(uint8_t*)0x7fff001fefd9 = t450;
    *(uint64_t*)0x7fff001fefd8 = v6164;

    // 0x1403a7627: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x76;
    *(uint64_t*)0x7fff001fee38 = 0x1403a762c;

    // 0x1403a7634: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x76;
    *(uint64_t*)0x7fff001feff8 = 0x1403a7638;

    // 0x191a: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
