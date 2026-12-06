# Devirtualized pseudocode — chain bdll_180397561

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180397561` |
| seed | `0xc6d722111ead21cd` |
| insns_emulated | `2935` |
| expected_insns | `560` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa2b43492de494492` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 581 |
| raw mem_writes | 5635 |
| stmts after lifting | 1786 |
| constant-only writes before fold | 1003 |
| constant-only writes after fold  | 1003 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 506 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0xa2b43492de4932f0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef18
   rip = 0xa2b43492de494494
```

## CSE common sub-expressions

```
    t1 = (v2888 - v2884)
    t2 = (v2898 - v2858)
    t3 = (v2908 + v2900)
    t4 = (v2858 + v2884)
    t5 = (v2968 + v2053)
    t6 = (v2960 ^ v2058)
    t7 = (v3095 + v2970)
    t8 = (v3110 - v3102)
    t9 = (v3120 + v3112)
   t10 = (v2890 - v3159)
   t11 = (v3174 + v3166)
   t12 = (v3159 + v2884)
   t13 = (v3076 + v3296)
   t14 = (v3078 + v3237)
   t15 = (v3372 ^ v3370)
   t16 = (v3374 * v3370)
   t17 = (v3385 >> 0x3c)
   t18 = (v3394 >> 0x20)
   t19 = (v3396 >> (zext<64>(extract<7:0>(v3387)) & 0x3f))
   t20 = (v3403 ^ v3381)
   t21 = (v3431 * v3370)
   t22 = (v3444 ^ v3442)
   t23 = (v3446 * v3442)
   t24 = (v3457 >> 0x3c)
   t25 = (v3466 >> 0x20)
   t26 = (v3468 >> (zext<64>(extract<7:0>(v3459)) & 0x3f))
   t27 = (v3475 ^ v3453)
   t28 = (v3482 * v3442)
   t29 = (v3438 ^ v3489)
   t30 = (v3500 + v3493)
   t31 = (v3512 ^ v3510)
   t32 = (v3514 * v3510)
   t33 = (v3525 >> 0x3c)
   t34 = (v3534 >> 0x20)
   t35 = (v3536 >> (zext<64>(extract<7:0>(v3527)) & 0x3f))
   t36 = (v3543 ^ v3521)
   t37 = (v3550 * v3510)
   t38 = (v3557 ^ v3489)
   t39 = (v3570 ^ v3568)
   t40 = (v3572 * v3568)
   t41 = (v3583 >> 0x3c)
   t42 = (v3592 >> 0x20)
   t43 = (v3594 >> (zext<64>(extract<7:0>(v3585)) & 0x3f))
   t44 = (v3608 ^ v3561)
   t45 = (v3601 ^ v3579)
   t46 = (v3617 * v3568)
   t47 = (v3624 ^ v3489)
   t48 = (v3635 ^ v3628)
   t49 = (v3637 | v3610)
   t50 = concat(0x0, ((v3722 == 1) ? 0x1 : 0x0))
   t51 = (v3728 ^ v3726)
   t52 = (v3730 * v3726)
   t53 = (v3741 >> 0x3c)
   t54 = (v3750 >> 0x20)
   t55 = (v3752 >> (zext<64>(extract<7:0>(v3743)) & 0x3f))
   t56 = (v3759 ^ v3737)
   t57 = (v3766 * v3726)
   t58 = (v3773 ^ v3489)
   t59 = concat(0x0, ((v3792 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v3798)
   t61 = (v3821 ^ v3819)
   t62 = (v3823 * v3819)
   t63 = (v3834 >> 0x3c)
   t64 = (v3843 >> 0x20)
   t65 = (v3845 >> (zext<64>(extract<7:0>(v3836)) & 0x3f))
   t66 = (v3861 ^ v3859)
   t67 = (v3863 * v3859)
   t68 = (v3874 >> 0x3c)
   t69 = (v3883 >> 0x20)
   t70 = (v3885 >> (zext<64>(extract<7:0>(v3876)) & 0x3f))
   t71 = (v3852 ^ v3830)
   t72 = (v3899 * v3819)
   t73 = (v3892 ^ v3870)
   t74 = (v3910 * v3859)
   t75 = (v3906 ^ v3917)
   t76 = (v3928 ^ v3921)
   t77 = (v3939 ^ v3937)
   t78 = (v3941 * v3937)
   t79 = (v3952 >> 0x3c)
   t80 = (v3961 >> 0x20)
   t81 = (v3963 >> (zext<64>(extract<7:0>(v3954)) & 0x3f))
   t82 = (v3970 ^ v3948)
   t83 = (v3977 * v3937)
   t84 = (v3984 ^ v3917)
   t85 = (v3995 ^ v3988)
   t86 = (v4006 ^ v4004)
   t87 = (v4008 * v4004)
   t88 = (v4019 >> 0x3c)
   t89 = (v4028 >> 0x20)
   t90 = (v4030 >> (zext<64>(extract<7:0>(v4021)) & 0x3f))
   t91 = (v3997 | v3930)
   t92 = (v4037 ^ v4015)
   t93 = (v4051 * v4004)
   t94 = (v4058 ^ v3917)
   t95 = (v4069 ^ v4062)
   t96 = (v3502 * v3806)
   t97 = (v4104 - v4078)
   t98 = (v4071 | v4044)
   t99 = concat(0x0, ((v4123 == 1) ? 0x1 : 0x0))
  t100 = (v2826 ^ v4149)
  t101 = (v4151 * v4149)
  t102 = (v4162 >> 0x3c)
  t103 = (v4171 >> 0x20)
  t104 = (v4173 >> (zext<64>(extract<7:0>(v4164)) & 0x3f))
  t105 = (v4180 ^ v4158)
  t106 = (v4187 * v4149)
  t107 = (v4194 ^ v3917)
  t108 = (v4198 - v4205)
  t109 = (v4232 + v4213)
  t110 = (v4309 - v4205)
  t111 = (v4741 - v4205)
  t112 = (v4767 + v4759)
  t113 = (v4205 + v2813)
  t114 = (v4801 + v4793)
  t115 = (v4843 - v4845)
  t116 = (v4941 - v2996)
  t117 = (v4985 - v4978)
  t118 = (v4995 + v4987)
  t119 = (v5040 - v5038)
  t120 = (v5396 * v5398)
  t121 = (v5404 + v5400)
  t122 = (v5398 * v5418)
  t123 = (v5418 + v5424)
  t124 = (v5452 + v5444)
  t125 = (v5420 + v5315)
  t126 = (v5498 + v5490)
  t127 = (v5500 + v4824)
  t128 = (v5754 * v5752)
  t129 = (v5760 >> 0x20)
  t130 = (v5769 >> 0x3c)
  t131 = (v5762 >> (zext<64>(extract<7:0>(v5771)) & 0x3f))
  t132 = (v5778 ^ v5756)
  t133 = (v5785 * v5752)
  t134 = (v5792 ^ v5742)
  t135 = (v5744 * v5796)
  t136 = -(v5829)
  t137 = (v5748 * v5796)
  t138 = -(v5845)
  t139 = (v5750 * v5796)
  t140 = (v5867 * v5796)
  t141 = (v5873 ^ v5742)
  t142 = (v5875 ^ v5869)
  t143 = -(v5861)
  t144 = (v5746 * v5796)
  t145 = (v5914 - v5910)
  t146 = extract<63:56>(v2059)
  t147 = extract<55:48>(v2059)
  t148 = extract<47:40>(v2059)
  t149 = extract<39:32>(v2059)
  t150 = extract<31:24>(v2059)
  t151 = extract<23:16>(v2059)
  t152 = extract<15:8>(v2059)
  t153 = extract<63:56>(v2050)
  t154 = extract<55:48>(v2050)
  t155 = extract<47:40>(v2050)
  t156 = extract<39:32>(v2050)
  t157 = extract<31:24>(v2050)
  t158 = extract<23:16>(v2050)
  t159 = extract<15:8>(v2050)
  t160 = extract<63:56>(v2056)
  t161 = extract<55:48>(v2056)
  t162 = extract<47:40>(v2056)
  t163 = extract<39:32>(v2056)
  t164 = extract<31:24>(v2056)
  t165 = extract<23:16>(v2056)
  t166 = extract<15:8>(v2056)
  t167 = extract<63:56>(v2048)
  t168 = extract<55:48>(v2048)
  t169 = extract<47:40>(v2048)
  t170 = extract<39:32>(v2048)
  t171 = extract<31:24>(v2048)
  t172 = extract<23:16>(v2048)
  t173 = extract<15:8>(v2048)
  t174 = extract<63:56>(v2049)
  t175 = extract<55:48>(v2049)
  t176 = extract<47:40>(v2049)
  t177 = extract<39:32>(v2049)
  t178 = extract<31:24>(v2049)
  t179 = extract<23:16>(v2049)
  t180 = extract<15:8>(v2049)
  t181 = extract<63:56>(v2055)
  t182 = extract<55:48>(v2055)
  t183 = extract<47:40>(v2055)
  t184 = extract<39:32>(v2055)
  t185 = extract<31:24>(v2055)
  t186 = extract<23:16>(v2055)
  t187 = extract<15:8>(v2055)
  t188 = extract<63:56>(v2054)
  t189 = extract<55:48>(v2054)
  t190 = extract<47:40>(v2054)
  t191 = extract<39:32>(v2054)
  t192 = extract<31:24>(v2054)
  t193 = extract<23:16>(v2054)
  t194 = extract<15:8>(v2054)
  t195 = extract<63:56>(v2051)
  t196 = extract<55:48>(v2051)
  t197 = extract<47:40>(v2051)
  t198 = extract<39:32>(v2051)
  t199 = extract<31:24>(v2051)
  t200 = extract<23:16>(v2051)
  t201 = extract<15:8>(v2051)
  t202 = extract<63:56>(v2247)
  t203 = extract<55:48>(v2247)
  t204 = extract<47:40>(v2247)
  t205 = extract<39:32>(v2247)
  t206 = extract<31:24>(v2247)
  t207 = extract<23:16>(v2247)
  t208 = extract<15:8>(v2247)
  t209 = extract<63:56>(v2058)
  t210 = extract<55:48>(v2058)
  t211 = extract<47:40>(v2058)
  t212 = extract<39:32>(v2058)
  t213 = extract<31:24>(v2058)
  t214 = extract<23:16>(v2058)
  t215 = extract<15:8>(v2058)
  t216 = extract<63:56>(v2053)
  t217 = extract<55:48>(v2053)
  t218 = extract<47:40>(v2053)
  t219 = extract<39:32>(v2053)
  t220 = extract<31:24>(v2053)
  t221 = extract<23:16>(v2053)
  t222 = extract<15:8>(v2053)
  t223 = extract<63:56>(v2057)
  t224 = extract<55:48>(v2057)
  t225 = extract<47:40>(v2057)
  t226 = extract<39:32>(v2057)
  t227 = extract<31:24>(v2057)
  t228 = extract<23:16>(v2057)
  t229 = extract<15:8>(v2057)
  t230 = extract<63:56>(v2828)
  t231 = extract<55:48>(v2828)
  t232 = extract<47:40>(v2828)
  t233 = extract<39:32>(v2828)
  t234 = extract<31:24>(v2828)
  t235 = extract<23:16>(v2828)
  t236 = extract<15:8>(v2828)
  t237 = extract<63:56>(v2884)
  t238 = extract<55:48>(v2884)
  t239 = extract<47:40>(v2884)
  t240 = extract<39:32>(v2884)
  t241 = extract<31:24>(v2884)
  t242 = extract<23:16>(v2884)
  t243 = extract<15:8>(v2884)
  t244 = extract<63:56>(v2978)
  t245 = extract<55:48>(v2978)
  t246 = extract<47:40>(v2978)
  t247 = extract<39:32>(v2978)
  t248 = extract<31:24>(v2978)
  t249 = extract<23:16>(v2978)
  t250 = extract<15:8>(v2978)
  t251 = extract<63:56>(v2998)
  t252 = extract<55:48>(v2998)
  t253 = extract<47:40>(v2998)
  t254 = extract<39:32>(v2998)
  t255 = extract<31:24>(v2998)
  t256 = extract<23:16>(v2998)
  t257 = extract<15:8>(v2998)
  t258 = extract<63:56>(v2826)
  t259 = extract<55:48>(v2826)
  t260 = extract<47:40>(v2826)
  t261 = extract<39:32>(v2826)
  t262 = extract<31:24>(v2826)
  t263 = extract<23:16>(v2826)
  t264 = extract<15:8>(v2826)
  t265 = extract<63:56>(v3196)
  t266 = extract<55:48>(v3196)
  t267 = extract<47:40>(v3196)
  t268 = extract<39:32>(v3196)
  t269 = extract<31:24>(v3196)
  t270 = extract<23:16>(v3196)
  t271 = extract<15:8>(v3196)
  t272 = extract<63:56>(v3304)
  t273 = extract<55:48>(v3304)
  t274 = extract<47:40>(v3304)
  t275 = extract<39:32>(v3304)
  t276 = extract<31:24>(v3304)
  t277 = extract<23:16>(v3304)
  t278 = extract<15:8>(v3304)
  t279 = extract<63:56>(v3323)
  t280 = extract<55:48>(v3323)
  t281 = extract<47:40>(v3323)
  t282 = extract<39:32>(v3323)
  t283 = extract<31:24>(v3323)
  t284 = extract<23:16>(v3323)
  t285 = extract<15:8>(v3323)
  t286 = (v3777 - v3784)
  t287 = (extract<31:0>(v3796) & extract<31:0>(v3724))
  t288 = extract<63:56>(v3799)
  t289 = extract<55:48>(v3799)
  t290 = extract<47:40>(v3799)
  t291 = extract<39:32>(v3799)
  t292 = extract<31:24>(v3798)
  t293 = extract<23:16>(v3798)
  t294 = extract<15:8>(v3798)
  t295 = extract<63:56>(v4619)
  t296 = extract<55:48>(v4619)
  t297 = extract<47:40>(v4619)
  t298 = extract<39:32>(v4619)
  t299 = extract<31:24>(v4619)
  t300 = extract<23:16>(v4619)
  t301 = extract<15:8>(v4619)
  t302 = extract<63:56>(v4824)
  t303 = extract<55:48>(v4824)
  t304 = extract<47:40>(v4824)
  t305 = extract<39:32>(v4824)
  t306 = extract<31:24>(v4824)
  t307 = extract<23:16>(v4824)
  t308 = extract<15:8>(v4824)
  t309 = extract<63:56>(v4884)
  t310 = extract<55:48>(v4884)
  t311 = extract<47:40>(v4884)
  t312 = extract<39:32>(v4884)
  t313 = extract<31:24>(v4884)
  t314 = extract<23:16>(v4884)
  t315 = extract<15:8>(v4884)
  t316 = extract<63:56>(v5054)
  t317 = extract<55:48>(v5054)
  t318 = extract<47:40>(v5054)
  t319 = extract<39:32>(v5054)
  t320 = extract<31:24>(v5054)
  t321 = extract<23:16>(v5054)
  t322 = extract<15:8>(v5054)
  t323 = extract<63:56>(v5564)
  t324 = extract<55:48>(v5564)
  t325 = extract<47:40>(v5564)
  t326 = extract<39:32>(v5564)
  t327 = extract<31:24>(v5564)
  t328 = extract<23:16>(v5564)
  t329 = extract<15:8>(v5564)
  t330 = extract<63:56>(v5568)
  t331 = extract<55:48>(v5568)
  t332 = extract<47:40>(v5568)
  t333 = extract<39:32>(v5568)
  t334 = extract<31:24>(v5568)
  t335 = extract<23:16>(v5568)
  t336 = extract<15:8>(v5568)
  t337 = extract<63:56>(v5588)
  t338 = extract<55:48>(v5588)
  t339 = extract<47:40>(v5588)
  t340 = extract<39:32>(v5588)
  t341 = extract<31:24>(v5588)
  t342 = extract<23:16>(v5588)
  t343 = extract<15:8>(v5588)
  t344 = extract<63:56>(v5578)
  t345 = extract<55:48>(v5578)
  t346 = extract<47:40>(v5578)
  t347 = extract<39:32>(v5578)
  t348 = extract<31:24>(v5578)
  t349 = extract<23:16>(v5578)
  t350 = extract<15:8>(v5578)
  t351 = extract<63:56>(v5584)
  t352 = extract<55:48>(v5584)
  t353 = extract<47:40>(v5584)
  t354 = extract<39:32>(v5584)
  t355 = extract<31:24>(v5584)
  t356 = extract<23:16>(v5584)
  t357 = extract<15:8>(v5584)
  t358 = extract<63:56>(v5542)
  t359 = extract<55:48>(v5542)
  t360 = extract<47:40>(v5542)
  t361 = extract<39:32>(v5542)
  t362 = extract<31:24>(v5542)
  t363 = extract<23:16>(v5542)
  t364 = extract<15:8>(v5542)
  t365 = extract<63:56>(v5598)
  t366 = extract<55:48>(v5598)
  t367 = extract<47:40>(v5598)
  t368 = extract<39:32>(v5598)
  t369 = extract<31:24>(v5598)
  t370 = extract<23:16>(v5598)
  t371 = extract<15:8>(v5598)
  t372 = extract<63:56>(v5576)
  t373 = extract<55:48>(v5576)
  t374 = extract<47:40>(v5576)
  t375 = extract<39:32>(v5576)
  t376 = extract<31:24>(v5576)
  t377 = extract<23:16>(v5576)
  t378 = extract<15:8>(v5576)
  t379 = extract<63:56>(v5548)
  t380 = extract<55:48>(v5548)
  t381 = extract<47:40>(v5548)
  t382 = extract<39:32>(v5548)
  t383 = extract<31:24>(v5548)
  t384 = extract<23:16>(v5548)
  t385 = extract<15:8>(v5548)
  t386 = extract<63:56>(v5861)
  t387 = extract<55:48>(v5861)
  t388 = extract<47:40>(v5861)
  t389 = extract<39:32>(v5861)
  t390 = extract<31:24>(v5861)
  t391 = extract<23:16>(v5861)
  t392 = extract<15:8>(v5861)
  t393 = extract<63:56>(v5910)
  t394 = extract<55:48>(v5910)
  t395 = extract<47:40>(v5910)
  t396 = extract<39:32>(v5910)
  t397 = extract<31:24>(v5910)
  t398 = extract<23:16>(v5910)
  t399 = extract<15:8>(v5910)
  t400 = extract<63:56>(v5882)
  t401 = extract<55:48>(v5882)
  t402 = extract<47:40>(v5882)
  t403 = extract<39:32>(v5882)
  t404 = extract<31:24>(v5882)
  t405 = extract<23:16>(v5882)
  t406 = extract<15:8>(v5882)
  t407 = extract<7:0>(v5927)
  t408 = (0x2 * extract<7:0>(v5927))
  t409 = (0x3 * extract<7:0>(v5927))
  t410 = (0x4 * extract<7:0>(v5927))
  t411 = (0x5 * extract<7:0>(v5927))
  t412 = (0x6 * extract<7:0>(v5927))
  t413 = (0x7 * extract<7:0>(v5927))
  t414 = (0x8 * extract<7:0>(v5927))
  t415 = (0x9 * extract<7:0>(v5927))
  t416 = (0xa * extract<7:0>(v5927))
  t417 = (0xb * extract<7:0>(v5927))
  t418 = (0xc * extract<7:0>(v5927))
  t419 = (0xd * extract<7:0>(v5927))
  t420 = (0xe * extract<7:0>(v5927))
  t421 = (0xf * extract<7:0>(v5927))
  t422 = (0x10 * extract<7:0>(v5927))
  t423 = (0x11 * extract<7:0>(v5927))
  t424 = (0x12 * extract<7:0>(v5927))
  t425 = (0x13 * extract<7:0>(v5927))
  t426 = (0x14 * extract<7:0>(v5927))
  t427 = (0x15 * extract<7:0>(v5927))
  t428 = (0x16 * extract<7:0>(v5927))
  t429 = (0x17 * extract<7:0>(v5927))
  t430 = (0x18 * extract<7:0>(v5927))
  t431 = (0x19 * extract<7:0>(v5927))
  t432 = (0x1a * extract<7:0>(v5927))
  t433 = (0x1b * extract<7:0>(v5927))
  t434 = (0x1c * extract<7:0>(v5927))
  t435 = (0x1d * extract<7:0>(v5927))
  t436 = (0x1e * extract<7:0>(v5927))
  t437 = (0x1f * extract<7:0>(v5927))
  t438 = (0x20 * extract<7:0>(v5927))
  t439 = (0x21 * extract<7:0>(v5927))
  t440 = (0x22 * extract<7:0>(v5927))
  t441 = (0x23 * extract<7:0>(v5927))
  t442 = (0x24 * extract<7:0>(v5927))
  t443 = (0x25 * extract<7:0>(v5927))
  t444 = (0x26 * extract<7:0>(v5927))
  t445 = (0x27 * extract<7:0>(v5927))
  t446 = (0x28 * extract<7:0>(v5927))
  t447 = (0x29 * extract<7:0>(v5927))
  t448 = (0x2a * extract<7:0>(v5927))
  t449 = (0x2b * extract<7:0>(v5927))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180222b1b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1816c82ae: mov rbp, rsp
    rbp = v2791;

    // 0x1816c82b8: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1816c82c0: mov r9, qword ptr [r12 + 8]
    r9 = v2059;

    // 0x1816c82c5: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1816c82d1: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1816c82dd: mov rsi, qword ptr [r12 + 0x1a8]
    rsi = v2752;

    // 0x1816c8306: mov r8, qword ptr [r12 + 0xb8]
    r8 = v2054;

    // 0x1816c8315: mov rcx, r13
    rcx = v2886;

    // 0x1816c8318: sub rcx, r8
    rcx = t1;

    // 0x1816c831b: mov rax, rcx
    rax = v2890;

    // 0x1816c831e: sub rax, rdx
    rax = t2;

    // 0x1816c832b: add rdi, rax
    rdi = t3;

    // 0x1816c8332: add rdx, r8
    rdx = t4;

    // 0x1816c833c: add rdx, rdi
    rdx = v2922;

    // 0x1816c8359: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x1816c8361: add rax, qword ptr [r12 + 0x138]
    rax = t5;

    // 0x1816c8369: xor rdi, qword ptr [r12 + 0x120]
    rdi = t6;

    // 0x1816c8375: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x1816c837d: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v2051;

    // 0x1816c839b: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x1816c83d4: mov r14, qword ptr [r12 + 0x78]
    r14 = v2048;

    // 0x1816c83d9: mov rbx, qword ptr [r12 + 0x80]
    rbx = v2049;

    // 0x1816c83fc: add rdx, rax
    rdx = t7;

    // 0x1816c83ff: mov rax, r13
    rax = v2886;

    // 0x1816c8402: sub rax, rdx
    rax = t8;

    // 0x1816c840f: add rdi, rax
    rdi = t9;

    // 0x1816c8416: add rdi, rdx
    rdi = v3102;

    // 0x1816c8438: sub rcx, rdx
    rcx = t10;

    // 0x1816c8445: add rax, rcx
    rax = t11;

    // 0x1816c844c: add rdx, r8
    rdx = t12;

    // 0x1816c844f: add rdx, rax
    rdx = v3188;

    // 0x1816c84a6: add r14, rax
    r14 = t13;

    // 0x1816c84b0: add rbx, rdi
    rbx = t14;

    // 0x1816c84ba: mov r14, r13
    r14 = v2886;

    // 0x1816c84c3: mov rsi, rdi
    rsi = v3352;

    // 0x1816c84d3: mov rdi, r9
    rdi = v2826;

    // 0x1816c84d6: xor rdi, rax
    rdi = t15;

    // 0x1816c84d9: imul rdi, rax
    rdi = t16;

    // 0x1816c84dd: mov rcx, rdi
    rcx = v3381;

    // 0x1816c84e0: shr rcx, 0x3c
    rcx = t17;

    // 0x1816c84e4: mov r8, rdi
    r8 = v3381;

    // 0x1816c84e7: shr r8, 0x20
    r8 = t18;

    // 0x1816c84eb: shr r8, cl
    r8 = t19;

    // 0x1816c84ff: xor r8, rdi
    r8 = t20;

    // 0x1816c8502: imul r8, rax
    r8 = t21;

    // 0x1816c8510: mov rdi, r9
    rdi = v2826;

    // 0x1816c8513: xor rdi, rax
    rdi = t22;

    // 0x1816c8516: imul rdi, rax
    rdi = t23;

    // 0x1816c851a: mov rcx, rdi
    rcx = v3453;

    // 0x1816c851d: shr rcx, 0x3c
    rcx = t24;

    // 0x1816c8521: mov rdx, rdi
    rdx = v3453;

    // 0x1816c8524: shr rdx, 0x20
    rdx = t25;

    // 0x1816c8528: shr rdx, cl
    rdx = t26;

    // 0x1816c852b: xor rdx, rdi
    rdx = t27;

    // 0x1816c852e: imul rdx, rax
    rdx = t28;

    // 0x1816c8532: xor r8, rdx
    r8 = t29;

    // 0x1816c853f: add r10, r8
    r10 = t30;

    // 0x1816c854c: mov rbx, r9
    rbx = v2826;

    // 0x1816c854f: xor rbx, rax
    rbx = t31;

    // 0x1816c8552: imul rbx, rax
    rbx = t32;

    // 0x1816c8556: mov rcx, rbx
    rcx = v3521;

    // 0x1816c8559: shr rcx, 0x3c
    rcx = t33;

    // 0x1816c855d: mov r8, rbx
    r8 = v3521;

    // 0x1816c8560: shr r8, 0x20
    r8 = t34;

    // 0x1816c8564: shr r8, cl
    r8 = t35;

    // 0x1816c8567: xor r8, rbx
    r8 = t36;

    // 0x1816c856a: imul r8, rax
    r8 = t37;

    // 0x1816c856e: xor r8, rdx
    r8 = t38;

    // 0x1816c857b: mov rbx, r9
    rbx = v2826;

    // 0x1816c857e: xor rbx, rax
    rbx = t39;

    // 0x1816c8581: imul rbx, rax
    rbx = t40;

    // 0x1816c8585: mov rcx, rbx
    rcx = v3579;

    // 0x1816c8588: shr rcx, 0x3c
    rcx = t41;

    // 0x1816c858c: mov r15, rbx
    r15 = v3579;

    // 0x1816c858f: shr r15, 0x20
    r15 = t42;

    // 0x1816c8593: shr r15, cl
    r15 = t43;

    // 0x1816c85a0: xor rcx, r8
    rcx = t44;

    // 0x1816c85a3: xor r15, rbx
    r15 = t45;

    // 0x1816c85a6: imul r15, rax
    r15 = t46;

    // 0x1816c85aa: xor r15, rdx
    r15 = t47;

    // 0x1816c85b7: xor rax, r15
    rax = t48;

    // 0x1816c85ba: sub r14, qword ptr [rbp - 8]
    r14 = v3342;

    // 0x1816c85ce: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2854;

    // 0x1816c85e7: or rax, rcx
    rax = t49;

    // 0x1816c85ea: sete bl
    rbx = t50;

    // 0x1816c85f7: mov rsi, r9
    rsi = v2826;

    // 0x1816c85fa: xor rsi, rax
    rsi = t51;

    // 0x1816c85fd: imul rsi, rax
    rsi = t52;

    // 0x1816c8601: mov rcx, rsi
    rcx = v3737;

    // 0x1816c8604: shr rcx, 0x3c
    rcx = t53;

    // 0x1816c8608: mov r8, rsi
    r8 = v3737;

    // 0x1816c860b: shr r8, 0x20
    r8 = t54;

    // 0x1816c860f: shr r8, cl
    r8 = t55;

    // 0x1816c8612: xor r8, rsi
    r8 = t56;

    // 0x1816c8615: imul r8, rax
    r8 = t57;

    // 0x1816c8619: xor r8, rdx
    r8 = t58;

    // 0x1816c862e: sete al
    rax = t59;

    // 0x1816c8631: and eax, ebx
    rax = t60;

    // 0x1816c8633: mov r15, rax
    r15 = v3799;

    // 0x1816c8647: mov rax, r9
    rax = v2826;

    // 0x1816c864a: xor rax, rdi
    rax = t61;

    // 0x1816c864d: imul rax, rdi
    rax = t62;

    // 0x1816c8651: mov rcx, rax
    rcx = v3830;

    // 0x1816c8654: shr rcx, 0x3c
    rcx = t63;

    // 0x1816c8658: mov rbx, rax
    rbx = v3830;

    // 0x1816c865b: shr rbx, 0x20
    rbx = t64;

    // 0x1816c865f: shr rbx, cl
    rbx = t65;

    // 0x1816c866c: mov r8, r9
    r8 = v2826;

    // 0x1816c866f: xor r8, rsi
    r8 = t66;

    // 0x1816c8672: imul r8, rsi
    r8 = t67;

    // 0x1816c8676: mov rcx, r8
    rcx = v3870;

    // 0x1816c8679: shr rcx, 0x3c
    rcx = t68;

    // 0x1816c867d: mov rdx, r8
    rdx = v3870;

    // 0x1816c8680: shr rdx, 0x20
    rdx = t69;

    // 0x1816c8684: shr rdx, cl
    rdx = t70;

    // 0x1816c8687: xor rbx, rax
    rbx = t71;

    // 0x1816c868a: imul rbx, rdi
    rbx = t72;

    // 0x1816c868e: xor rdx, r8
    rdx = t73;

    // 0x1816c8691: imul rdx, rsi
    rdx = t74;

    // 0x1816c8695: xor rbx, rdx
    rbx = t75;

    // 0x1816c86a2: xor rax, rbx
    rax = t76;

    // 0x1816c86af: mov rdi, r9
    rdi = v2826;

    // 0x1816c86b2: xor rdi, rsi
    rdi = t77;

    // 0x1816c86b5: imul rdi, rsi
    rdi = t78;

    // 0x1816c86b9: mov rcx, rdi
    rcx = v3948;

    // 0x1816c86bc: shr rcx, 0x3c
    rcx = t79;

    // 0x1816c86c0: mov r8, rdi
    r8 = v3948;

    // 0x1816c86c3: shr r8, 0x20
    r8 = t80;

    // 0x1816c86c7: shr r8, cl
    r8 = t81;

    // 0x1816c86ca: xor r8, rdi
    r8 = t82;

    // 0x1816c86cd: imul r8, rsi
    r8 = t83;

    // 0x1816c86d1: xor r8, rdx
    r8 = t84;

    // 0x1816c86de: xor rbx, r8
    rbx = t85;

    // 0x1816c86eb: mov rdi, r9
    rdi = v2826;

    // 0x1816c86ee: xor rdi, rsi
    rdi = t86;

    // 0x1816c86f1: imul rdi, rsi
    rdi = t87;

    // 0x1816c86f5: mov rcx, rdi
    rcx = v4015;

    // 0x1816c86f8: shr rcx, 0x3c
    rcx = t88;

    // 0x1816c86fc: mov r8, rdi
    r8 = v4015;

    // 0x1816c86ff: shr r8, 0x20
    r8 = t89;

    // 0x1816c8703: shr r8, cl
    r8 = t90;

    // 0x1816c8706: or rbx, rax
    rbx = t91;

    // 0x1816c8709: xor r8, rdi
    r8 = t92;

    // 0x1816c870c: imul r8, rsi
    r8 = t93;

    // 0x1816c8710: xor r8, rdx
    r8 = t94;

    // 0x1816c871d: xor rax, r8
    rax = t95;

    // 0x1816c8720: imul r10, r15
    r10 = t96;

    // 0x1816c8724: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2854;

    // 0x1816c873b: sub r8, r10
    r8 = t97;

    // 0x1816c8742: or rax, rbx
    rax = t98;

    // 0x1816c874a: sete al
    rax = t99;

    // 0x1816c8750: mov r11, rax
    r11 = v4129;

    // 0x1816c8761: xor r9, rax
    r9 = t100;

    // 0x1816c8764: imul r9, rax
    r9 = t101;

    // 0x1816c8768: mov rcx, r9
    rcx = v4158;

    // 0x1816c876b: shr rcx, 0x3c
    rcx = t102;

    // 0x1816c876f: mov rsi, r9
    rsi = v4158;

    // 0x1816c8772: shr rsi, 0x20
    rsi = t103;

    // 0x1816c8776: shr rsi, cl
    rsi = t104;

    // 0x1816c8779: xor rsi, r9
    rsi = t105;

    // 0x1816c877c: imul rsi, rax
    rsi = t106;

    // 0x1816c8780: xor rsi, rdx
    rsi = t107;

    // 0x1816c8783: add r8, r10
    r8 = v4078;

    // 0x1816c8786: sub rsi, r8
    rsi = t108;

    // 0x1816c8797: add r12, rsi
    r12 = t109;

    // 0x1816c87ad: mov r11, rdi
    r11 = v4082;

    // 0x1816c87bd: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3024;

    // 0x1816c87c1: mov r9, rdi
    r9 = v4269;

    // 0x1816c87c4: xor r9, rdx
    r9 = v4267;

    // 0x1816c87cb: mov rcx, r9
    rcx = v4280;

    // 0x1816c87d2: mov rsi, r9
    rsi = v4280;

    // 0x1816c87e6: sub r14, r8
    r14 = t110;

    // 0x1816c87e9: sub r14, r12
    r14 = v4311;

    // 0x1816c87fd: mov r9, rdi
    r9 = v4269;

    // 0x1816c8800: xor r9, rdx
    r9 = v4338;

    // 0x1816c8807: mov rcx, r9
    rcx = v4349;

    // 0x1816c880e: mov r10, r9
    r10 = v4349;

    // 0x1816c8845: mov rax, qword ptr [rbp - 8]
    rax = v3144;

    // 0x1816c8849: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3652;

    // 0x1816c8863: mov r10, rdi
    r10 = v4269;

    // 0x1816c8866: xor r10, r9
    r10 = v4465;

    // 0x1816c886d: mov rcx, r10
    rcx = v4476;

    // 0x1816c8874: mov r11, r10
    r11 = v4476;

    // 0x1816c8888: mov rax, qword ptr [rbp - 0x18]
    rax = v3196;

    // 0x1816c8890: mov rax, qword ptr [rbp - 0x60]
    rax = v3266;

    // 0x1816c8894: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3667;

    // 0x1816c88c5: mov r10, rdi
    r10 = v4269;

    // 0x1816c88c8: xor r10, r9
    r10 = v4567;

    // 0x1816c88cf: mov rcx, r10
    rcx = v4578;

    // 0x1816c88d6: mov r11, r10
    r11 = v4578;

    // 0x1816c88e0: mov rax, qword ptr [rbp - 0x58]
    rax = v2996;

    // 0x1816c88e4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3412;

    // 0x1816c88eb: mov rax, qword ptr [rbp - 0x68]
    rax = v2978;

    // 0x1816c8925: xor rdi, r11
    rdi = v4685;

    // 0x1816c892c: mov rcx, rdi
    rcx = v4694;

    // 0x1816c8933: mov rdx, rdi
    rdx = v4694;

    // 0x1816c8947: mov rcx, rdx
    rcx = v4734;

    // 0x1816c894a: sub rcx, r8
    rcx = t111;

    // 0x1816c894d: sub rcx, r12
    rcx = v4743;

    // 0x1816c8950: sub rcx, r14
    rcx = v4751;

    // 0x1816c895d: add r9, rcx
    r9 = t112;

    // 0x1816c8960: add r8, qword ptr [rbp - 0x70]
    r8 = t113;

    // 0x1816c8964: add r8, r12
    r8 = v4777;

    // 0x1816c8967: add r8, r14
    r8 = v4785;

    // 0x1816c8974: add rax, r8
    rax = t114;

    // 0x1816c8982: add rax, r9
    rax = v4803;

    // 0x1816c8989: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2828;

    // 0x1816c8990: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2884;

    // 0x1816c8997: sub rcx, r8
    rcx = t115;

    // 0x1816c899a: mov r9, r14
    r9 = v4813;

    // 0x1816c899d: or r9, qword ptr [rbp - 0x30]
    r9 = v4405;

    // 0x1816c89a1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4086;

    // 0x1816c89a5: or rdi, qword ptr [rbp - 0x38]
    rdi = v4129;

    // 0x1816c89a9: or rdi, r9
    rdi = v4857;

    // 0x1816c89b0: add rcx, r8
    rcx = v4845;

    // 0x1816c89b3: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x1816c89c0: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3304;

    // 0x1816c89cb: add rcx, qword ptr [rbp - 0x50]
    rcx = v3412;

    // 0x1816c89d4: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3323;

    // 0x1816c89db: sub rcx, qword ptr [rbp - 0x58]
    rcx = t116;

    // 0x1816c89e3: add rcx, qword ptr [rbp - 0x60]
    rcx = v3266;

    // 0x1816c89f9: mov rax, qword ptr [rbp - 0x20]
    rax = v2854;

    // 0x1816c8a00: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2998;

    // 0x1816c8a07: sub rcx, r8
    rcx = t117;

    // 0x1816c8a14: add r11, rcx
    r11 = t118;

    // 0x1816c8a28: add rbx, r11
    rbx = v5007;

    // 0x1816c8a33: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2978;

    // 0x1816c8a37: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3011;

    // 0x1816c8a3e: sub r8, rcx
    r8 = t119;

    // 0x1816c8a45: add r8, rcx
    r8 = v5038;

    // 0x1816c8a50: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3024;

    // 0x1816c8a54: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4450;

    // 0x1816c8a58: sub rcx, rsi
    rcx = v5073;

    // 0x1816c8a5f: add rcx, rsi
    rcx = v5075;

    // 0x1816c8a74: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3050;

    // 0x1816c8a80: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3063;

    // 0x1816c8a87: mov r8, r13
    r8 = v5126;

    // 0x1816c8a8a: sub r8, rcx
    r8 = v5128;

    // 0x1816c8a8d: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v3037;

    // 0x1816c8a94: sbb rdi, rbx
    rdi = v5119;

    // 0x1816c8a97: add r8, r11
    r8 = v5130;

    // 0x1816c8a9d: mov r11, rbx
    r11 = v5138;

    // 0x1816c8abe: add r8, rcx
    r8 = v5110;

    // 0x1816c8afd: add rsi, rdi
    rsi = v5271;

    // 0x1816c8b0a: adc rdi, r8
    rdi = v5281;

    // 0x1816c8b27: mov r10, qword ptr [rbp - 0xd8]
    r10 = v2841;

    // 0x1816c8b39: sub rdx, rsi
    rdx = v5329;

    // 0x1816c8b4d: add rsi, qword ptr [rbp - 0x70]
    rsi = v2813;

    // 0x1816c8b5e: add rax, rdi
    rax = v5369;

    // 0x1816c8b73: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3799;

    // 0x1816c8b7a: imul rax, rdi
    rax = t120;

    // 0x1816c8b88: add rdx, rax
    rdx = t121;

    // 0x1816c8b9a: imul rdi, rsi
    rdi = t122;

    // 0x1816c8b9e: sub rax, rdx
    rax = v5400;

    // 0x1816c8ba1: add rsi, rax
    rsi = t123;

    // 0x1816c8ba9: sub rax, rsi
    rax = v5424;

    // 0x1816c8bb6: add r8, rax
    r8 = t124;

    // 0x1816c8bbd: add rdi, r10
    rdi = t125;

    // 0x1816c8bc0: add rdi, rdx
    rdi = v5466;

    // 0x1816c8bc3: add rdi, rsi
    rdi = v5474;

    // 0x1816c8bc6: add rdi, r8
    rdi = v5482;

    // 0x1816c8bd3: add rax, rdi
    rax = t126;

    // 0x1816c8bd6: add rax, qword ptr [rbp - 8]
    rax = t127;

    // 0x1816c8be1: pop rbp
    rbp = v2057;

    // 0x1803d1740: mov rsp, r12
    rsp = v4892;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v4884;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v4922;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v4955;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5019;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v5054;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v5089;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1801a2ac8: mov rdi, qword ptr [rsp + 0x100]
    rdi = v4619;

    // 0x1801a2b02: mov rdx, rdi
    rdx = v5742;

    // 0x1801a2b05: imul rdx, rax
    rdx = t128;

    // 0x1801a2b09: mov rbp, rdx
    rbp = v5756;

    // 0x1801a2b0c: shr rbp, 0x20
    rbp = t129;

    // 0x1801a2b10: mov rcx, rdx
    rcx = v5756;

    // 0x1801a2b13: shr rcx, 0x3c
    rcx = t130;

    // 0x1801a2b17: shr rbp, cl
    rbp = t131;

    // 0x1801a2b1a: xor rbp, rdx
    rbp = t132;

    // 0x1801a2b1d: imul rbp, rax
    rbp = t133;

    // 0x1801a2b21: xor rbp, rdi
    rbp = t134;

    // 0x1801a2b34: imul r14, rbp
    r14 = t135;

    // 0x1801a2b3f: neg r14
    r14 = t136;

    // 0x1801a2b42: mov rcx, qword ptr [rax + r14]
    rcx = 0x0;

    // 0x1801a2b46: imul rbx, rbp
    rbx = t137;

    // 0x1801a2b51: neg rbx
    rbx = t138;

    // 0x1801a2b54: mov r12, qword ptr [rax + rbx]
    r12 = 0x0;

    // 0x1801a2b58: imul rsi, rbp
    rsi = t139;

    // 0x1801a2b6d: imul rdx, rbp
    rdx = t140;

    // 0x1801a2b7b: xor r8, rdi
    r8 = t141;

    // 0x1801a2b7e: xor r8, rdx
    r8 = t142;

    // 0x1801a2b89: neg rsi
    rsi = t143;

    // 0x1801a2b8c: mov rdx, qword ptr [rax + rsi]
    rdx = 0x0;

    // 0x1801a2b90: imul r10, rbp
    r10 = t144;

    // 0x1801a2ba0: sub rax, r10
    rax = t145;

    // 0x1801a2ba3: movabs r15, 0xe483610821bd85be
    r15 = 0xe483610821bd85be;

    // 0x1801a2bb2: call rax
    rsp = 0x7fff001fef18;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t146;
    *(uint8_t*)0x7fff001fee4e = t147;
    *(uint8_t*)0x7fff001fee4d = t148;
    *(uint8_t*)0x7fff001fee4c = t149;
    *(uint8_t*)0x7fff001fee4b = t150;
    *(uint8_t*)0x7fff001fee4a = t151;
    *(uint8_t*)0x7fff001fee49 = t152;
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
    *(uint8_t*)0x7fff001fee7f = t153;
    *(uint8_t*)0x7fff001fee7e = t154;
    *(uint8_t*)0x7fff001fee7d = t155;
    *(uint8_t*)0x7fff001fee7c = t156;
    *(uint8_t*)0x7fff001fee7b = t157;
    *(uint8_t*)0x7fff001fee7a = t158;
    *(uint8_t*)0x7fff001fee79 = t159;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t160;
    *(uint8_t*)0x7fff001fee26 = t161;
    *(uint8_t*)0x7fff001fee25 = t162;
    *(uint8_t*)0x7fff001fee24 = t163;
    *(uint8_t*)0x7fff001fee23 = t164;
    *(uint8_t*)0x7fff001fee22 = t165;
    *(uint8_t*)0x7fff001fee21 = t166;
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
    *(uint8_t*)0x7fff001feebf = t167;
    *(uint8_t*)0x7fff001feebe = t168;
    *(uint8_t*)0x7fff001feebd = t169;
    *(uint8_t*)0x7fff001feebc = t170;
    *(uint8_t*)0x7fff001feebb = t171;
    *(uint8_t*)0x7fff001feeba = t172;
    *(uint8_t*)0x7fff001feeb9 = t173;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t174;
    *(uint8_t*)0x7fff001feec6 = t175;
    *(uint8_t*)0x7fff001feec5 = t176;
    *(uint8_t*)0x7fff001feec4 = t177;
    *(uint8_t*)0x7fff001feec3 = t178;
    *(uint8_t*)0x7fff001feec2 = t179;
    *(uint8_t*)0x7fff001feec1 = t180;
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
    *(uint8_t*)0x7fff001feee7 = t181;
    *(uint8_t*)0x7fff001feee6 = t182;
    *(uint8_t*)0x7fff001feee5 = t183;
    *(uint8_t*)0x7fff001feee4 = t184;
    *(uint8_t*)0x7fff001feee3 = t185;
    *(uint8_t*)0x7fff001feee2 = t186;
    *(uint8_t*)0x7fff001feee1 = t187;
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
    *(uint8_t*)0x7fff001feeff = t188;
    *(uint8_t*)0x7fff001feefe = t189;
    *(uint8_t*)0x7fff001feefd = t190;
    *(uint8_t*)0x7fff001feefc = t191;
    *(uint8_t*)0x7fff001feefb = t192;
    *(uint8_t*)0x7fff001feefa = t193;
    *(uint8_t*)0x7fff001feef9 = t194;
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
    *(uint8_t*)0x7fff001fef0f = t195;
    *(uint8_t*)0x7fff001fef0e = t196;
    *(uint8_t*)0x7fff001fef0d = t197;
    *(uint8_t*)0x7fff001fef0c = t198;
    *(uint8_t*)0x7fff001fef0b = t199;
    *(uint8_t*)0x7fff001fef0a = t200;
    *(uint8_t*)0x7fff001fef09 = t201;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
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
    *(uint8_t*)0x7fff001fef37 = t202;
    *(uint8_t*)0x7fff001fef36 = t203;
    *(uint8_t*)0x7fff001fef35 = t204;
    *(uint8_t*)0x7fff001fef34 = t205;
    *(uint8_t*)0x7fff001fef33 = t206;
    *(uint8_t*)0x7fff001fef32 = t207;
    *(uint8_t*)0x7fff001fef31 = t208;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t209;
    *(uint8_t*)0x7fff001fef66 = t210;
    *(uint8_t*)0x7fff001fef65 = t211;
    *(uint8_t*)0x7fff001fef64 = t212;
    *(uint8_t*)0x7fff001fef63 = t213;
    *(uint8_t*)0x7fff001fef62 = t214;
    *(uint8_t*)0x7fff001fef61 = t215;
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
    *(uint8_t*)0x7fff001fef7f = t216;
    *(uint8_t*)0x7fff001fef7e = t217;
    *(uint8_t*)0x7fff001fef7d = t218;
    *(uint8_t*)0x7fff001fef7c = t219;
    *(uint8_t*)0x7fff001fef7b = t220;
    *(uint8_t*)0x7fff001fef7a = t221;
    *(uint8_t*)0x7fff001fef79 = t222;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t223;
    *(uint8_t*)0x7fff001fefbe = t224;
    *(uint8_t*)0x7fff001fefbd = t225;
    *(uint8_t*)0x7fff001fefbc = t226;
    *(uint8_t*)0x7fff001fefbb = t227;
    *(uint8_t*)0x7fff001fefba = t228;
    *(uint8_t*)0x7fff001fefb9 = t229;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180397578: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180222b2c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180222b37: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0x2a3a101599df89b1f81d86590eebebbf;

    // 0x180222b4d: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x1816c82ad: push rbp
    *(uint8_t*)0x7fff001fee37 = t223;
    *(uint8_t*)0x7fff001fee36 = t224;
    *(uint8_t*)0x7fff001fee35 = t225;
    *(uint8_t*)0x7fff001fee34 = t226;
    *(uint8_t*)0x7fff001fee33 = t227;
    *(uint8_t*)0x7fff001fee32 = t228;
    *(uint8_t*)0x7fff001fee31 = t229;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1816c82bc: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xf2;
    *(uint8_t*)0x7fff001fedc6 = 0xdc;
    *(uint8_t*)0x7fff001fedc5 = 0x61;
    *(uint8_t*)0x7fff001fedc4 = 0x9c;
    *(uint8_t*)0x7fff001fedc3 = 0xce;
    *(uint8_t*)0x7fff001fedc2 = 0x5c;
    *(uint8_t*)0x7fff001fedc1 = 0x6e;
    *(uint64_t*)0x7fff001fedc0 = v2813;

    // 0x1816c82ca: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t230;
    *(uint8_t*)0x7fff001fed66 = t231;
    *(uint8_t*)0x7fff001fed65 = t232;
    *(uint8_t*)0x7fff001fed64 = t233;
    *(uint8_t*)0x7fff001fed63 = t234;
    *(uint8_t*)0x7fff001fed62 = t235;
    *(uint8_t*)0x7fff001fed61 = t236;
    *(uint64_t*)0x7fff001fed60 = v2828;

    // 0x1816c82d6: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v2841;

    // 0x1816c82ff: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xba71039d1535b744;

    // 0x1816c8335: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t237;
    *(uint8_t*)0x7fff001fed96 = t238;
    *(uint8_t*)0x7fff001fed95 = t239;
    *(uint8_t*)0x7fff001fed94 = t240;
    *(uint8_t*)0x7fff001fed93 = t241;
    *(uint8_t*)0x7fff001fed92 = t242;
    *(uint8_t*)0x7fff001fed91 = t243;
    *(uint64_t*)0x7fff001fed90 = v2884;

    // 0x1816c8371: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t244;
    *(uint8_t*)0x7fff001fedce = t245;
    *(uint8_t*)0x7fff001fedcd = t246;
    *(uint8_t*)0x7fff001fedcc = t247;
    *(uint8_t*)0x7fff001fedcb = t248;
    *(uint8_t*)0x7fff001fedca = t249;
    *(uint8_t*)0x7fff001fedc9 = t250;
    *(uint64_t*)0x7fff001fedc8 = v2978;

    // 0x1816c8385: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t251;
    *(uint8_t*)0x7fff001fed8e = t252;
    *(uint8_t*)0x7fff001fed8d = t253;
    *(uint8_t*)0x7fff001fed8c = t254;
    *(uint8_t*)0x7fff001fed8b = t255;
    *(uint8_t*)0x7fff001fed8a = t256;
    *(uint8_t*)0x7fff001fed89 = t257;
    *(uint64_t*)0x7fff001fed88 = v2998;

    // 0x1816c8394: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v3011;

    // 0x1816c83a3: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3024;

    // 0x1816c83af: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3037;

    // 0x1816c83be: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3050;

    // 0x1816c83cd: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0xe;
    *(uint8_t*)0x7fff001fed72 = 0xeb;
    *(uint8_t*)0x7fff001fed71 = 0xeb;
    *(uint64_t*)0x7fff001fed70 = v3063;

    // 0x1816c83eb: mov qword ptr [rdi + rdx], r9
    *(uint8_t*)0x833 = t258;
    *(uint8_t*)0x832 = t259;
    *(uint8_t*)0x831 = t260;
    *(uint8_t*)0x830 = t261;
    *(uint8_t*)0x82f = t262;
    *(uint8_t*)0x82e = t263;
    *(uint8_t*)0x82d = t264;
    *(uint64_t*)0x82c = v2826;

    // 0x1816c8427: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3144;

    // 0x1816c8452: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t265;
    *(uint8_t*)0x7fff001fee1e = t266;
    *(uint8_t*)0x7fff001fee1d = t267;
    *(uint8_t*)0x7fff001fee1c = t268;
    *(uint8_t*)0x7fff001fee1b = t269;
    *(uint8_t*)0x7fff001fee1a = t270;
    *(uint8_t*)0x7fff001fee19 = t271;
    *(uint64_t*)0x7fff001fee18 = v3196;

    // 0x1816c8463: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x96;
    *(uint8_t*)0x7fff001fee16 = 0xf3;
    *(uint8_t*)0x7fff001fee15 = 0x4e;
    *(uint8_t*)0x7fff001fee14 = 0xbe;
    *(uint8_t*)0x7fff001fee13 = 0x25;
    *(uint8_t*)0x7fff001fee12 = 0xca;
    *(uint8_t*)0x7fff001fee11 = 0xd0;
    *(uint64_t*)0x7fff001fee10 = v2854;

    // 0x1816c847e: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v2996;

    // 0x1816c8488: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v3266;

    // 0x1816c84a9: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t272;
    *(uint8_t*)0x7fff001feda6 = t273;
    *(uint8_t*)0x7fff001feda5 = t274;
    *(uint8_t*)0x7fff001feda4 = t275;
    *(uint8_t*)0x7fff001feda3 = t276;
    *(uint8_t*)0x7fff001feda2 = t277;
    *(uint8_t*)0x7fff001feda1 = t278;
    *(uint64_t*)0x7fff001feda0 = v3304;

    // 0x1816c84b3: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t279;
    *(uint8_t*)0x7fff001fed9e = t280;
    *(uint8_t*)0x7fff001fed9d = t281;
    *(uint8_t*)0x7fff001fed9c = t282;
    *(uint8_t*)0x7fff001fed9b = t283;
    *(uint8_t*)0x7fff001fed9a = t284;
    *(uint8_t*)0x7fff001fed99 = t285;
    *(uint64_t*)0x7fff001fed98 = v3323;

    // 0x1816c84fb: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3412;

    // 0x1816c85c2: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3652;

    // 0x1816c85ca: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3667;

    // 0x1816c85de: mov dword ptr [rbp - 0x28], esi
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee08 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1816c8626: cmp r8, rax
    *(bytes<0>*)<sym> = t286;

    // 0x1816c8631: and eax, ebx
    *(bytes<0>*)<sym> = t287;

    // 0x1816c8636: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t288;
    *(uint8_t*)0x7fff001fedae = t289;
    *(uint8_t*)0x7fff001fedad = t290;
    *(uint8_t*)0x7fff001fedac = t291;
    *(uint8_t*)0x7fff001fedab = t292;
    *(uint8_t*)0x7fff001fedaa = t293;
    *(uint8_t*)0x7fff001feda9 = t294;
    *(uint64_t*)0x7fff001feda8 = v3799;

    // 0x1816c872d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4086;

    // 0x1816c8753: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4129;

    // 0x1816c8789: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1816c87aa: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x9f6c74034f84e84e;

    // 0x1816c8822: mov dword ptr [rbp - 0x24], ebx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x1816c882a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4405;

    // 0x1816c8842: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7831f21674c746e8;

    // 0x1816c8851: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4450;

    // 0x1816c888c: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x841 = 0x0;
    *(uint8_t*)0x840 = 0x0;
    *(uint8_t*)0x83f = 0x0;
    *(uint8_t*)0x83e = 0x0;
    *(uint8_t*)0x83d = 0x0;
    *(uint8_t*)0x83c = 0x0;
    *(uint8_t*)0x83b = 0x0;
    *(uint64_t*)0x83a = v4450;

    // 0x1816c889b: mov dword ptr [rcx + rax], edx
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint32_t*)0x7fff001ff02c = 0x0;

    // 0x1816c88b2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x710f00eb4cdbcac4;

    // 0x1816c88ef: mov qword ptr [r13 + rcx], rax
    *(uint8_t*)0x7fff001ff027 = t295;
    *(uint8_t*)0x7fff001ff026 = t296;
    *(uint8_t*)0x7fff001ff025 = t297;
    *(uint8_t*)0x7fff001ff024 = t298;
    *(uint8_t*)0x7fff001ff023 = t299;
    *(uint8_t*)0x7fff001ff022 = t300;
    *(uint8_t*)0x7fff001ff021 = t301;
    *(uint64_t*)0x7fff001ff020 = v4619;

    // 0x1816c8914: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x94b2e22a6bc2ac1e;

    // 0x1816c8985: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t302;
    *(uint8_t*)0x7fff001fee2e = t303;
    *(uint8_t*)0x7fff001fee2d = t304;
    *(uint8_t*)0x7fff001fee2c = t305;
    *(uint8_t*)0x7fff001fee2b = t306;
    *(uint8_t*)0x7fff001fee2a = t307;
    *(uint8_t*)0x7fff001fee29 = t308;
    *(uint64_t*)0x7fff001fee28 = v4824;

    // 0x1816c89b7: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t302;
    *(uint8_t*)0x7fff001fee46 = t303;
    *(uint8_t*)0x7fff001fee45 = t304;
    *(uint8_t*)0x7fff001fee44 = t305;
    *(uint8_t*)0x7fff001fee43 = t306;
    *(uint8_t*)0x7fff001fee42 = t307;
    *(uint8_t*)0x7fff001fee41 = t308;
    *(uint64_t*)0x7fff001fee40 = v4824;

    // 0x1816c89bb: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t309;
    *(uint8_t*)0x7fff001fee7e = t310;
    *(uint8_t*)0x7fff001fee7d = t311;
    *(uint8_t*)0x7fff001fee7c = t312;
    *(uint8_t*)0x7fff001fee7b = t313;
    *(uint8_t*)0x7fff001fee7a = t314;
    *(uint8_t*)0x7fff001fee79 = t315;
    *(uint64_t*)0x7fff001fee78 = v4884;

    // 0x1816c89cf: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v4922;

    // 0x1816c89e7: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x7f;
    *(uint8_t*)0x7fff001feec4 = 0xff;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x1f;
    *(uint8_t*)0x7fff001feec1 = 0xf0;
    *(uint64_t*)0x7fff001feec0 = v4955;

    // 0x1816c8a2b: mov qword ptr [r12 + 0xc8], rbx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x10;
    *(uint64_t*)0x7fff001fef08 = v5019;

    // 0x1816c8a48: mov qword ptr [r12 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t316;
    *(uint8_t*)0x7fff001fef3e = t317;
    *(uint8_t*)0x7fff001fef3d = t318;
    *(uint8_t*)0x7fff001fef3c = t319;
    *(uint8_t*)0x7fff001fef3b = t320;
    *(uint8_t*)0x7fff001fef3a = t321;
    *(uint8_t*)0x7fff001fef39 = t322;
    *(uint64_t*)0x7fff001fef38 = v5054;

    // 0x1816c8a62: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v5089;

    // 0x1816c8ac4: mov qword ptr [r12 + 0x180], r8
    *(uint64_t*)0x7fff001fefc0 = v5213;

    // 0x1816c8acc: mov qword ptr [r12 + 0x188], rdi
    *(uint64_t*)0x7fff001fefc8 = v5221;

    // 0x1816c8b0d: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v5273;

    // 0x1816c8b15: mov qword ptr [r12 + 0x1a0], rdi
    *(uint64_t*)0x7fff001fefe0 = v5283;

    // 0x1816c8b61: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v5377;

    // 0x1803d1743: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x17;
    *(uint64_t*)0x7fff001fee38 = 0x1803d1748;

    // 0x1803d1750: call 0x1801a2aac
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x17;
    *(uint64_t*)0x7fff001feff8 = 0x1803d1755;

    // 0x1801a2aac: push r15
    *(uint8_t*)0x7fff001feff7 = t323;
    *(uint8_t*)0x7fff001feff6 = t324;
    *(uint8_t*)0x7fff001feff5 = t325;
    *(uint8_t*)0x7fff001feff4 = t326;
    *(uint8_t*)0x7fff001feff3 = t327;
    *(uint8_t*)0x7fff001feff2 = t328;
    *(uint8_t*)0x7fff001feff1 = t329;
    *(uint64_t*)0x7fff001feff0 = v5564;

    // 0x1801a2aae: push r14
    *(uint8_t*)0x7fff001fefef = t330;
    *(uint8_t*)0x7fff001fefee = t331;
    *(uint8_t*)0x7fff001fefed = t332;
    *(uint8_t*)0x7fff001fefec = t333;
    *(uint8_t*)0x7fff001fefeb = t334;
    *(uint8_t*)0x7fff001fefea = t335;
    *(uint8_t*)0x7fff001fefe9 = t336;
    *(uint64_t*)0x7fff001fefe8 = v5568;

    // 0x1801a2ab0: push r13
    *(uint8_t*)0x7fff001fefe7 = t337;
    *(uint8_t*)0x7fff001fefe6 = t338;
    *(uint8_t*)0x7fff001fefe5 = t339;
    *(uint8_t*)0x7fff001fefe4 = t340;
    *(uint8_t*)0x7fff001fefe3 = t341;
    *(uint8_t*)0x7fff001fefe2 = t342;
    *(uint8_t*)0x7fff001fefe1 = t343;
    *(uint64_t*)0x7fff001fefe0 = v5588;

    // 0x1801a2ab2: push r12
    *(uint8_t*)0x7fff001fefdf = t344;
    *(uint8_t*)0x7fff001fefde = t345;
    *(uint8_t*)0x7fff001fefdd = t346;
    *(uint8_t*)0x7fff001fefdc = t347;
    *(uint8_t*)0x7fff001fefdb = t348;
    *(uint8_t*)0x7fff001fefda = t349;
    *(uint8_t*)0x7fff001fefd9 = t350;
    *(uint64_t*)0x7fff001fefd8 = v5578;

    // 0x1801a2ab4: push rsi
    *(uint8_t*)0x7fff001fefd7 = t351;
    *(uint8_t*)0x7fff001fefd6 = t352;
    *(uint8_t*)0x7fff001fefd5 = t353;
    *(uint8_t*)0x7fff001fefd4 = t354;
    *(uint8_t*)0x7fff001fefd3 = t355;
    *(uint8_t*)0x7fff001fefd2 = t356;
    *(uint8_t*)0x7fff001fefd1 = t357;
    *(uint64_t*)0x7fff001fefd0 = v5584;

    // 0x1801a2ab5: push rdi
    *(uint8_t*)0x7fff001fefcf = t358;
    *(uint8_t*)0x7fff001fefce = t359;
    *(uint8_t*)0x7fff001fefcd = t360;
    *(uint8_t*)0x7fff001fefcc = t361;
    *(uint8_t*)0x7fff001fefcb = t362;
    *(uint8_t*)0x7fff001fefca = t363;
    *(uint8_t*)0x7fff001fefc9 = t364;
    *(uint64_t*)0x7fff001fefc8 = v5542;

    // 0x1801a2ab6: push rbp
    *(uint8_t*)0x7fff001fefc7 = t365;
    *(uint8_t*)0x7fff001fefc6 = t366;
    *(uint8_t*)0x7fff001fefc5 = t367;
    *(uint8_t*)0x7fff001fefc4 = t368;
    *(uint8_t*)0x7fff001fefc3 = t369;
    *(uint8_t*)0x7fff001fefc2 = t370;
    *(uint8_t*)0x7fff001fefc1 = t371;
    *(uint64_t*)0x7fff001fefc0 = v5598;

    // 0x1801a2ab7: push rbx
    *(uint8_t*)0x7fff001fefbf = t372;
    *(uint8_t*)0x7fff001fefbe = t373;
    *(uint8_t*)0x7fff001fefbd = t374;
    *(uint8_t*)0x7fff001fefbc = t375;
    *(uint8_t*)0x7fff001fefbb = t376;
    *(uint8_t*)0x7fff001fefba = t377;
    *(uint8_t*)0x7fff001fefb9 = t378;
    *(uint64_t*)0x7fff001fefb8 = v5576;

    // 0x1801a2abf: mov qword ptr [rsp + 0x78], rdx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x7f;
    *(uint8_t*)0x7fff001fef9c = 0xff;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x1f;
    *(uint8_t*)0x7fff001fef99 = 0xf0;
    *(uint64_t*)0x7fff001fef98 = v5558;

    // 0x1801a2ac4: mov dword ptr [rsp + 0x3c], ecx
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x20;
    *(uint32_t*)0x7fff001fef5c = 0x20;

    // 0x1801a2b29: mov qword ptr [rax], r9
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x10;
    *(uint64_t*)0x7fff001fef88 = v5570;

    // 0x1801a2b31: mov qword ptr [rax], r8
    *(uint8_t*)0x7fff001fef87 = t379;
    *(uint8_t*)0x7fff001fef86 = t380;
    *(uint8_t*)0x7fff001fef85 = t381;
    *(uint8_t*)0x7fff001fef84 = t382;
    *(uint8_t*)0x7fff001fef83 = t383;
    *(uint8_t*)0x7fff001fef82 = t384;
    *(uint8_t*)0x7fff001fef81 = t385;
    *(uint64_t*)0x7fff001fef80 = v5548;

    // 0x1801a2b81: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001fefb7 = t386;
    *(uint8_t*)0x7fff001fefb6 = t387;
    *(uint8_t*)0x7fff001fefb5 = t388;
    *(uint8_t*)0x7fff001fefb4 = t389;
    *(uint8_t*)0x7fff001fefb3 = t390;
    *(uint8_t*)0x7fff001fefb2 = t391;
    *(uint8_t*)0x7fff001fefb1 = t392;
    *(uint64_t*)0x7fff001fefb0 = v5861;

    // 0x1801a2b9b: mov qword ptr [rsp + 0x30], r10
    *(uint8_t*)0x7fff001fef57 = t393;
    *(uint8_t*)0x7fff001fef56 = t394;
    *(uint8_t*)0x7fff001fef55 = t395;
    *(uint8_t*)0x7fff001fef54 = t396;
    *(uint8_t*)0x7fff001fef53 = t397;
    *(uint8_t*)0x7fff001fef52 = t398;
    *(uint8_t*)0x7fff001fef51 = t399;
    *(uint64_t*)0x7fff001fef50 = v5910;

    // 0x1801a2bad: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef4f = t400;
    *(uint8_t*)0x7fff001fef4e = t401;
    *(uint8_t*)0x7fff001fef4d = t402;
    *(uint8_t*)0x7fff001fef4c = t403;
    *(uint8_t*)0x7fff001fef4b = t404;
    *(uint8_t*)0x7fff001fef4a = t405;
    *(uint8_t*)0x7fff001fef49 = t406;
    *(uint64_t*)0x7fff001fef48 = v5882;

    // 0x1801a2bb2: call rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x80;
    *(uint8_t*)0x7fff001fef1a = 0x1a;
    *(uint8_t*)0x7fff001fef19 = 0x2b;
    *(uint64_t*)0x7fff001fef18 = 0x1801a2bb4;

    // 0xa2b43492de4932f0: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t407;
    *(uint8_t*)0xa2b43492de4932f0 = t407;

    // 0xa2b43492de4932f2: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t408;
    *(uint8_t*)0xa2b43492de4932f0 = t408;

    // 0xa2b43492de4932f4: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t409;
    *(uint8_t*)0xa2b43492de4932f0 = t409;

    // 0xa2b43492de4932f6: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t410;
    *(uint8_t*)0xa2b43492de4932f0 = t410;

    // 0xa2b43492de4932f8: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t411;
    *(uint8_t*)0xa2b43492de4932f0 = t411;

    // 0xa2b43492de4932fa: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t412;
    *(uint8_t*)0xa2b43492de4932f0 = t412;

    // 0xa2b43492de4932fc: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t413;
    *(uint8_t*)0xa2b43492de4932f0 = t413;

    // 0xa2b43492de4932fe: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t414;
    *(uint8_t*)0xa2b43492de4932f0 = t414;

    // 0xa2b43492de493300: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t415;
    *(uint8_t*)0xa2b43492de4932f0 = t415;

    // 0xa2b43492de493302: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t416;
    *(uint8_t*)0xa2b43492de4932f0 = t416;

    // 0xa2b43492de493304: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t417;
    *(uint8_t*)0xa2b43492de4932f0 = t417;

    // 0xa2b43492de493306: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t418;
    *(uint8_t*)0xa2b43492de4932f0 = t418;

    // 0xa2b43492de493308: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t419;
    *(uint8_t*)0xa2b43492de4932f0 = t419;

    // 0xa2b43492de49330a: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t420;
    *(uint8_t*)0xa2b43492de4932f0 = t420;

    // 0xa2b43492de49330c: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t421;
    *(uint8_t*)0xa2b43492de4932f0 = t421;

    // 0xa2b43492de49330e: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t422;
    *(uint8_t*)0xa2b43492de4932f0 = t422;

    // 0xa2b43492de493310: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t423;
    *(uint8_t*)0xa2b43492de4932f0 = t423;

    // 0xa2b43492de493312: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t424;
    *(uint8_t*)0xa2b43492de4932f0 = t424;

    // 0xa2b43492de493314: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t425;
    *(uint8_t*)0xa2b43492de4932f0 = t425;

    // 0xa2b43492de493316: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t426;
    *(uint8_t*)0xa2b43492de4932f0 = t426;

    // 0xa2b43492de493318: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t427;
    *(uint8_t*)0xa2b43492de4932f0 = t427;

    // 0xa2b43492de49331a: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t428;
    *(uint8_t*)0xa2b43492de4932f0 = t428;

    // 0xa2b43492de49331c: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t429;
    *(uint8_t*)0xa2b43492de4932f0 = t429;

    // 0xa2b43492de49331e: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t430;
    *(uint8_t*)0xa2b43492de4932f0 = t430;

    // 0xa2b43492de493320: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t431;
    *(uint8_t*)0xa2b43492de4932f0 = t431;

    // 0xa2b43492de493322: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t432;
    *(uint8_t*)0xa2b43492de4932f0 = t432;

    // 0xa2b43492de493324: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t433;
    *(uint8_t*)0xa2b43492de4932f0 = t433;

    // 0xa2b43492de493326: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t434;
    *(uint8_t*)0xa2b43492de4932f0 = t434;

    // 0xa2b43492de493328: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t435;
    *(uint8_t*)0xa2b43492de4932f0 = t435;

    // 0xa2b43492de49332a: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t436;
    *(uint8_t*)0xa2b43492de4932f0 = t436;

    // 0xa2b43492de49332c: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t437;
    *(uint8_t*)0xa2b43492de4932f0 = t437;

    // 0xa2b43492de49332e: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t438;
    *(uint8_t*)0xa2b43492de4932f0 = t438;

    // 0xa2b43492de493330: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t439;
    *(uint8_t*)0xa2b43492de4932f0 = t439;

    // 0xa2b43492de493332: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t440;
    *(uint8_t*)0xa2b43492de4932f0 = t440;

    // 0xa2b43492de493334: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t441;
    *(uint8_t*)0xa2b43492de4932f0 = t441;

    // 0xa2b43492de493336: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t442;
    *(uint8_t*)0xa2b43492de4932f0 = t442;

    // 0xa2b43492de493338: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t443;
    *(uint8_t*)0xa2b43492de4932f0 = t443;

    // 0xa2b43492de49333a: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t444;
    *(uint8_t*)0xa2b43492de4932f0 = t444;

    // 0xa2b43492de49333c: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t445;
    *(uint8_t*)0xa2b43492de4932f0 = t445;

    // 0xa2b43492de49333e: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t446;
    *(uint8_t*)0xa2b43492de4932f0 = t446;

    // 0xa2b43492de493340: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t447;
    *(uint8_t*)0xa2b43492de4932f0 = t447;

    // 0xa2b43492de493342: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t448;
    *(uint8_t*)0xa2b43492de4932f0 = t448;

    // 0xa2b43492de493344: add byte ptr [rax], al
    *(uint8_t*)0xa2b43492de4932f0 = t449;
    *(uint8_t*)0xa2b43492de4932f0 = t449;
```
