# Devirtualized pseudocode — chain bdll_1803faf0b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803faf0b` |
| seed | `0x2108981385a28e4f` |
| insns_emulated | `807` |
| expected_insns | `6982` |
| halt_reason | `cpu_fault=3 (disasm='cvtsi2ss xmm0, rax' va=0x1803b4b0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803b4b0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 691 |
| raw mem_writes | 1094 |
| stmts after lifting | 1785 |
| constant-only writes before fold | 975 |
| constant-only writes after fold  | 975 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 416 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x1803b4afa
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fee38
   rip = 0x1803b4b0a
```

## CSE common sub-expressions

```
    t1 = (v3038 & v3036)
    t2 = (0x40 + v2820)
    t3 = (v3047 & v3036)
    t4 = (v3056 >> 0x22)
    t5 = zext<?>(v3086)
    t6 = (v3087 << 0x22)
    t7 = (v3095 | v3049)
    t8 = (v3304 >> 0x27)
    t9 = (0x28 + v2820)
   t10 = (v3313 & v3315)
   t11 = zext<?>(v3332)
   t12 = zext<?>(v3335)
   t13 = (v3336 << 0x27)
   t14 = (v3317 - v2969)
   t15 = (v3351 + v3344)
   t16 = (v3384 & v3382)
   t17 = (0x38 + v2820)
   t18 = (v3393 & v3382)
   t19 = (v3402 >> 0x28)
   t20 = zext<?>(v3419)
   t21 = (v3420 << 0x28)
   t22 = (v3395 - v2969)
   t23 = (v3435 + v3428)
   t24 = (0x60 + v2820)
   t25 = (v3455 & v3315)
   t26 = zext<?>(v3472)
   t27 = (v3473 << 0x27)
   t28 = (v3490 ^ v3488)
   t29 = (v3492 * v3488)
   t30 = (v3503 >> 0x3c)
   t31 = (v3512 >> 0x20)
   t32 = (v3514 >> (zext<64>(extract<7:0>(v3505)) & 0x3f))
   t33 = (v3457 - v2969)
   t34 = (v3528 + v3481)
   t35 = (v3521 ^ v3499)
   t36 = (v3544 * v3488)
   t37 = (v3557 ^ v3555)
   t38 = (v3559 * v3555)
   t39 = (v3570 >> 0x3c)
   t40 = (v3579 >> 0x20)
   t41 = (v3581 >> (zext<64>(extract<7:0>(v3572)) & 0x3f))
   t42 = (v3588 ^ v3566)
   t43 = (v3595 * v3555)
   t44 = (v3551 ^ v3602)
   t45 = (v3615 ^ v3613)
   t46 = (v3617 * v3613)
   t47 = (v3628 >> 0x3c)
   t48 = (v3637 >> 0x20)
   t49 = (v3639 >> (zext<64>(extract<7:0>(v3630)) & 0x3f))
   t50 = (v3653 + v3606)
   t51 = (v3646 ^ v3624)
   t52 = (v3663 * v3613)
   t53 = (v3670 ^ v3602)
   t54 = (v3683 ^ v3681)
   t55 = (v3685 * v3681)
   t56 = (v3696 >> 0x3c)
   t57 = (v3705 >> 0x20)
   t58 = (v3707 >> (zext<64>(extract<7:0>(v3698)) & 0x3f))
   t59 = (v3721 ^ v3674)
   t60 = (v3714 ^ v3692)
   t61 = (v3730 * v3681)
   t62 = (v3737 ^ v3602)
   t63 = (v3748 ^ v3741)
   t64 = (v3536 - v3451)
   t65 = (v3750 | v3723)
   t66 = concat(0x0, ((v3781 == 1) ? 0x1 : 0x0))
   t67 = (v3787 ^ v3785)
   t68 = (v3789 * v3785)
   t69 = (v3800 >> 0x3c)
   t70 = (v3809 >> 0x20)
   t71 = (v3811 >> (zext<64>(extract<7:0>(v3802)) & 0x3f))
   t72 = (v3818 ^ v3796)
   t73 = (v3825 * v3785)
   t74 = (v3832 ^ v3602)
   t75 = zext<?>(v3853)
   t76 = (v3451 + v2969)
   t77 = concat(0x0, ((v3851 == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v3875)
   t79 = (v3876 * v3655)
   t80 = (v3887 - v3883)
   t81 = (v3889 + 0x93d3)
   t82 = (v3918 + v3897)
   t83 = (v3952 - v3944)
   t84 = (v4048 ^ v4046)
   t85 = (v4050 * v4046)
   t86 = (v4061 >> 0x3c)
   t87 = (v4070 >> 0x20)
   t88 = (v4072 >> (zext<64>(extract<7:0>(v4063)) & 0x3f))
   t89 = (v4079 ^ v4057)
   t90 = (v4086 * v4046)
   t91 = (v4099 ^ v4097)
   t92 = (v4101 * v4097)
   t93 = (v4112 >> 0x3c)
   t94 = (v4121 >> 0x20)
   t95 = (v4123 >> (zext<64>(extract<7:0>(v4114)) & 0x3f))
   t96 = (v4130 ^ v4108)
   t97 = (v4137 * v4097)
   t98 = (v3944 + v3962)
   t99 = (v4204 - v4191)
  t100 = (v4093 ^ v4144)
  t101 = (v4225 ^ v4218)
  t102 = concat(0x0, ((v4239 == 0) ? 0x1 : 0x0))
  t103 = (v4245 ^ v4243)
  t104 = (v4247 * v4243)
  t105 = (v4258 >> 0x3c)
  t106 = (v4267 >> 0x20)
  t107 = (v4269 >> (zext<64>(extract<7:0>(v4260)) & 0x3f))
  t108 = (v4276 ^ v4254)
  t109 = (v4283 * v4243)
  t110 = (v4290 ^ v4144)
  t111 = (v4301 ^ v4294)
  t112 = concat(0x0, ((v4315 == 0) ? 0x1 : 0x0))
  t113 = (v4332 ^ v4330)
  t114 = (v4334 * v4330)
  t115 = (v4345 >> 0x3c)
  t116 = (v4354 >> 0x20)
  t117 = (v4356 >> (zext<64>(extract<7:0>(v4347)) & 0x3f))
  t118 = (v4363 ^ v4341)
  t119 = (v4370 * v4330)
  t120 = (v4377 ^ v4144)
  t121 = (v4388 ^ v4381)
  t122 = concat(0x0, ((v4402 == 0) ? 0x1 : 0x0))
  t123 = (v4310 | v4234)
  t124 = (v4417 | v4397)
  t125 = concat(0x0, ((v4436 == 1) ? 0x1 : 0x0))
  t126 = (v2820 ^ v4440)
  t127 = (v4442 * v4440)
  t128 = (v4453 >> 0x3c)
  t129 = (v4462 >> 0x20)
  t130 = (v4464 >> (zext<64>(extract<7:0>(v4455)) & 0x3f))
  t131 = zext<?>(v4478)
  t132 = (v4471 ^ v4449)
  t133 = (v4488 * v4440)
  t134 = (v4495 ^ v4144)
  t135 = (v4517 - v3944)
  t136 = (v4519 - v3962)
  t137 = (v4543 + v4535)
  t138 = (v4545 * v4486)
  t139 = concat(extract<63:8>(v4381), 0x1)
  t140 = (v4852 + v4657)
  t141 = (v4886 - v4860)
  t142 = (v4910 - v4902)
  t143 = (v4902 + v2805)
  t144 = (v4928 + v4920)
  t145 = (v4241 | v4317)
  t146 = (v4995 | v4988)
  t147 = (v5075 * v5057)
  t148 = (v5127 + v5077)
  t149 = (v5129 * v2956)
  t150 = -(v5141)
  t151 = (v5157 * v5141)
  t152 = (v5163 * v4486)
  t153 = (v5175 + v5141)
  t154 = -(v5175)
  t155 = (v5185 - v5141)
  t156 = (v5432 - v5462)
  t157 = (v5484 * v5462)
  t158 = (v5490 * v4486)
  t159 = (v5502 + v5462)
  t160 = -(v5502)
  t161 = (v5584 - v5462)
  t162 = -(v5808)
  t163 = (v5845 * v5847)
  t164 = (v5853 + v5849)
  t165 = (v5855 * v3170)
  t166 = -(zext<?>(v5873))
  t167 = concat(extract<63:8>(v5826), 0x1)
  t168 = -(v5990)
  t169 = (v6002 + v5990)
  t170 = (v5111 - v6006)
  t171 = (v6027 - v6006)
  t172 = -(v6006)
  t173 = (v6006 + v6039)
  t174 = (v6043 - v6039)
  t175 = (v6053 - v6039)
  t176 = (v6069 * v6085)
  t177 = (v6061 + v6087)
  t178 = (v6077 - v6087)
  t179 = (v6130 * v5847)
  t180 = (v6136 + v6132)
  t181 = (v6138 * v3222)
  t182 = (v6256 + v4499)
  t183 = (v6288 + v6254)
  t184 = (v6274 - v6284)
  t185 = (v6322 - v6342)
  t186 = (v6386 + v6378)
  t187 = (v6388 * v6085)
  t188 = (v6396 + v6412)
  t189 = (v6404 - v6412)
  t190 = (v6424 + v6330)
  t191 = (v6432 + 0x15caa)
  t192 = (v6456 + v6330)
  t193 = (v6464 + 0x243de)
  t194 = (0x1e6ce + (v6330 + v6290))
  t195 = (v6620 * v6085)
  t196 = (v6610 - v6628)
  t197 = (v6640 + v6632)
  t198 = (v6664 + v6662)
  t199 = (v6694 + v6628)
  t200 = (v6726 + v6718)
  t201 = (v6728 + v4969)
  t202 = extract<63:56>(v2059)
  t203 = extract<55:48>(v2059)
  t204 = extract<47:40>(v2059)
  t205 = extract<39:32>(v2059)
  t206 = extract<31:24>(v2059)
  t207 = extract<23:16>(v2059)
  t208 = extract<15:8>(v2059)
  t209 = extract<63:56>(v2050)
  t210 = extract<55:48>(v2050)
  t211 = extract<47:40>(v2050)
  t212 = extract<39:32>(v2050)
  t213 = extract<31:24>(v2050)
  t214 = extract<23:16>(v2050)
  t215 = extract<15:8>(v2050)
  t216 = extract<63:56>(v2056)
  t217 = extract<55:48>(v2056)
  t218 = extract<47:40>(v2056)
  t219 = extract<39:32>(v2056)
  t220 = extract<31:24>(v2056)
  t221 = extract<23:16>(v2056)
  t222 = extract<15:8>(v2056)
  t223 = extract<63:56>(v2048)
  t224 = extract<55:48>(v2048)
  t225 = extract<47:40>(v2048)
  t226 = extract<39:32>(v2048)
  t227 = extract<31:24>(v2048)
  t228 = extract<23:16>(v2048)
  t229 = extract<15:8>(v2048)
  t230 = extract<63:56>(v2049)
  t231 = extract<55:48>(v2049)
  t232 = extract<47:40>(v2049)
  t233 = extract<39:32>(v2049)
  t234 = extract<31:24>(v2049)
  t235 = extract<23:16>(v2049)
  t236 = extract<15:8>(v2049)
  t237 = extract<63:56>(v2055)
  t238 = extract<55:48>(v2055)
  t239 = extract<47:40>(v2055)
  t240 = extract<39:32>(v2055)
  t241 = extract<31:24>(v2055)
  t242 = extract<23:16>(v2055)
  t243 = extract<15:8>(v2055)
  t244 = extract<63:56>(v2054)
  t245 = extract<55:48>(v2054)
  t246 = extract<47:40>(v2054)
  t247 = extract<39:32>(v2054)
  t248 = extract<31:24>(v2054)
  t249 = extract<23:16>(v2054)
  t250 = extract<15:8>(v2054)
  t251 = extract<63:56>(v2051)
  t252 = extract<55:48>(v2051)
  t253 = extract<47:40>(v2051)
  t254 = extract<39:32>(v2051)
  t255 = extract<31:24>(v2051)
  t256 = extract<23:16>(v2051)
  t257 = extract<15:8>(v2051)
  t258 = extract<63:56>(v2247)
  t259 = extract<55:48>(v2247)
  t260 = extract<47:40>(v2247)
  t261 = extract<39:32>(v2247)
  t262 = extract<31:24>(v2247)
  t263 = extract<23:16>(v2247)
  t264 = extract<15:8>(v2247)
  t265 = extract<63:56>(v2058)
  t266 = extract<55:48>(v2058)
  t267 = extract<47:40>(v2058)
  t268 = extract<39:32>(v2058)
  t269 = extract<31:24>(v2058)
  t270 = extract<23:16>(v2058)
  t271 = extract<15:8>(v2058)
  t272 = extract<63:56>(v2053)
  t273 = extract<55:48>(v2053)
  t274 = extract<47:40>(v2053)
  t275 = extract<39:32>(v2053)
  t276 = extract<31:24>(v2053)
  t277 = extract<23:16>(v2053)
  t278 = extract<15:8>(v2053)
  t279 = extract<63:56>(v2057)
  t280 = extract<55:48>(v2057)
  t281 = extract<47:40>(v2057)
  t282 = extract<39:32>(v2057)
  t283 = extract<31:24>(v2057)
  t284 = extract<23:16>(v2057)
  t285 = extract<15:8>(v2057)
  t286 = extract<63:56>(v2956)
  t287 = extract<55:48>(v2956)
  t288 = extract<47:40>(v2956)
  t289 = extract<39:32>(v2956)
  t290 = extract<31:24>(v2956)
  t291 = extract<23:16>(v2956)
  t292 = extract<15:8>(v2956)
  t293 = (v3049 - v3040)
  t294 = (extract<31:0>(v3058) + zext<?>(v3067))
  t295 = extract<63:56>(v3102)
  t296 = extract<55:48>(v3102)
  t297 = extract<47:40>(v3102)
  t298 = extract<39:32>(v3102)
  t299 = extract<31:24>(v3102)
  t300 = extract<23:16>(v3102)
  t301 = extract<15:8>(v3102)
  t302 = extract<63:56>(v3131)
  t303 = extract<55:48>(v3131)
  t304 = extract<47:40>(v3131)
  t305 = extract<39:32>(v3131)
  t306 = extract<31:24>(v3131)
  t307 = extract<23:16>(v3131)
  t308 = extract<15:8>(v3131)
  t309 = extract<63:56>(v3144)
  t310 = extract<55:48>(v3144)
  t311 = extract<47:40>(v3144)
  t312 = extract<39:32>(v3144)
  t313 = extract<31:24>(v3144)
  t314 = extract<23:16>(v3144)
  t315 = extract<15:8>(v3144)
  t316 = extract<63:56>(v3157)
  t317 = extract<55:48>(v3157)
  t318 = extract<47:40>(v3157)
  t319 = extract<39:32>(v3157)
  t320 = extract<31:24>(v3157)
  t321 = extract<23:16>(v3157)
  t322 = extract<15:8>(v3157)
  t323 = extract<63:56>(v3170)
  t324 = extract<55:48>(v3170)
  t325 = extract<47:40>(v3170)
  t326 = extract<39:32>(v3170)
  t327 = extract<31:24>(v3170)
  t328 = extract<23:16>(v3170)
  t329 = extract<15:8>(v3170)
  t330 = extract<63:56>(v3222)
  t331 = extract<55:48>(v3222)
  t332 = extract<47:40>(v3222)
  t333 = extract<39:32>(v3222)
  t334 = extract<31:24>(v3222)
  t335 = extract<23:16>(v3222)
  t336 = extract<15:8>(v3222)
  t337 = (v3317 - 0x28)
  t338 = extract<31:0>(v3306)
  t339 = (v3332 + zext<?>(v3326))
  t340 = (v3395 - v3386)
  t341 = (extract<31:0>(v3404) + zext<?>(v3413))
  t342 = (v3457 - 0x60)
  t343 = (extract<31:0>(v3306) + zext<?>(v3466))
  t344 = (v3836 - v3843)
  t345 = extract<31:0>(v3102)
  t346 = extract<63:56>(v3854)
  t347 = extract<55:48>(v3854)
  t348 = extract<47:40>(v3854)
  t349 = extract<39:32>(v3854)
  t350 = (extract<31:0>(v3873) & extract<31:0>(v3783))
  t351 = extract<63:56>(v3883)
  t352 = extract<55:48>(v3883)
  t353 = extract<47:40>(v3883)
  t354 = extract<39:32>(v3883)
  t355 = extract<31:24>(v3883)
  t356 = extract<23:16>(v3883)
  t357 = extract<15:8>(v3883)
  t358 = extract<63:56>(v4191)
  t359 = extract<55:48>(v4191)
  t360 = extract<47:40>(v4191)
  t361 = extract<39:32>(v4191)
  t362 = extract<31:24>(v4191)
  t363 = extract<23:16>(v4191)
  t364 = extract<15:8>(v4191)
  t365 = (extract<31:0>(v4438) & 0x1)
  t366 = extract<63:56>(v4499)
  t367 = extract<55:48>(v4499)
  t368 = extract<47:40>(v4499)
  t369 = extract<39:32>(v4499)
  t370 = extract<31:24>(v4499)
  t371 = extract<23:16>(v4499)
  t372 = extract<15:8>(v4499)
  t373 = extract<63:56>(v4486)
  t374 = extract<55:48>(v4486)
  t375 = extract<47:40>(v4486)
  t376 = extract<39:32>(v4486)
  t377 = extract<31:24>(v4478)
  t378 = extract<23:16>(v4478)
  t379 = extract<15:8>(v4478)
  t380 = extract<63:56>(v4969)
  t381 = extract<55:48>(v4969)
  t382 = extract<47:40>(v4969)
  t383 = extract<39:32>(v4969)
  t384 = extract<31:24>(v4969)
  t385 = extract<23:16>(v4969)
  t386 = extract<15:8>(v4969)
  t387 = extract<63:56>(v5057)
  t388 = extract<55:48>(v5057)
  t389 = extract<47:40>(v5057)
  t390 = extract<39:32>(v5057)
  t391 = extract<31:24>(v5057)
  t392 = extract<23:16>(v5057)
  t393 = extract<15:8>(v5057)
  t394 = extract<63:56>(v5651)
  t395 = extract<55:48>(v5651)
  t396 = extract<47:40>(v5651)
  t397 = extract<39:32>(v5651)
  t398 = extract<31:24>(v5651)
  t399 = extract<23:16>(v5651)
  t400 = extract<15:8>(v5651)
  t401 = extract<63:56>(v5137)
  t402 = extract<55:48>(v5137)
  t403 = extract<47:40>(v5137)
  t404 = extract<39:32>(v5137)
  t405 = extract<31:24>(v5137)
  t406 = extract<23:16>(v5137)
  t407 = extract<15:8>(v5137)
  t408 = extract<63:56>(v5261)
  t409 = extract<55:48>(v5261)
  t410 = extract<47:40>(v5261)
  t411 = extract<39:32>(v5261)
  t412 = extract<31:24>(v5261)
  t413 = extract<23:16>(v5261)
  t414 = extract<15:8>(v5261)
  t415 = extract<63:56>(v5789)
  t416 = extract<55:48>(v5789)
  t417 = extract<47:40>(v5789)
  t418 = extract<39:32>(v5789)
  t419 = extract<31:24>(v5789)
  t420 = extract<23:16>(v5789)
  t421 = extract<15:8>(v5789)
  t422 = extract<63:56>(v5826)
  t423 = extract<55:48>(v5826)
  t424 = extract<47:40>(v5826)
  t425 = extract<39:32>(v5826)
  t426 = extract<31:24>(v5826)
  t427 = extract<23:16>(v5826)
  t428 = extract<15:8>(v5826)
  t429 = extract<63:56>(v5863)
  t430 = extract<55:48>(v5863)
  t431 = extract<47:40>(v5863)
  t432 = extract<39:32>(v5863)
  t433 = extract<31:24>(v5863)
  t434 = extract<23:16>(v5863)
  t435 = extract<15:8>(v5863)
  t436 = extract<63:56>(v6111)
  t437 = extract<55:48>(v6111)
  t438 = extract<47:40>(v6111)
  t439 = extract<39:32>(v6111)
  t440 = extract<31:24>(v6111)
  t441 = extract<23:16>(v6111)
  t442 = extract<15:8>(v6111)
  t443 = extract<63:56>(v6146)
  t444 = extract<55:48>(v6146)
  t445 = extract<47:40>(v6146)
  t446 = extract<39:32>(v6146)
  t447 = extract<31:24>(v6146)
  t448 = extract<23:16>(v6146)
  t449 = extract<15:8>(v6146)
  t450 = extract<63:56>(v6486)
  t451 = extract<55:48>(v6486)
  t452 = extract<47:40>(v6486)
  t453 = extract<39:32>(v6486)
  t454 = extract<31:24>(v6486)
  t455 = extract<23:16>(v6486)
  t456 = extract<15:8>(v6486)
  t457 = extract<63:56>(v6547)
  t458 = extract<55:48>(v6547)
  t459 = extract<47:40>(v6547)
  t460 = extract<39:32>(v6547)
  t461 = extract<31:24>(v6547)
  t462 = extract<23:16>(v6547)
  t463 = extract<15:8>(v6547)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18098e1d8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181024b17: mov rbp, rsp
    rbp = v2783;

    // 0x181024b21: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181024b29: mov r8, r12
    r8 = v2673;

    // 0x181024b2c: mov r12, qword ptr [r12 + 8]
    r12 = v2059;

    // 0x181024b31: mov rdx, qword ptr [r8 + 0xc0]
    rdx = v2398;

    // 0x181024b3f: mov r13, qword ptr [r8 + 0x1a0]
    r13 = v2744;

    // 0x181024b5d: mov rax, rsi
    rax = v2853;

    // 0x181024b7e: imul rdi, rax
    rdi = v2893;

    // 0x181024bae: mov r9, r10
    r9 = v2952;

    // 0x181024bb1: mov rax, qword ptr [r8 + 0x38]
    rax = v2050;

    // 0x181024bcc: imul rsi, r9
    rsi = v2987;

    // 0x181024bd0: mov rbx, r9
    rbx = v2954;

    // 0x181024bea: mov rsi, r12
    rsi = v2820;

    // 0x181024bed: and rsi, rdx
    rsi = t1;

    // 0x181024bf0: lea rdi, [r12 + 0x40]
    rdi = t2;

    // 0x181024bf5: and rdi, rdx
    rdi = t3;

    // 0x181024bf8: mov r9, r12
    r9 = v2820;

    // 0x181024bfb: shr r9, 0x22
    r9 = t4;

    // 0x181024c02: mov rdx, qword ptr [r8 + 0x50]
    rdx = v2234;

    // 0x181024c0a: adc r9d, 0
    r9 = t5;

    // 0x181024c0e: shl r9, 0x22
    r9 = t6;

    // 0x181024c12: or r9, rdi
    r9 = t7;

    // 0x181024c23: mov rdx, qword ptr [r8 + 0x78]
    rdx = v2048;

    // 0x181024c2e: mov rdx, qword ptr [r8 + 0x80]
    rdx = v2049;

    // 0x181024c3c: mov rdx, qword ptr [r8 + 0xb8]
    rdx = v2054;

    // 0x181024c4a: mov rdx, qword ptr [r8 + 0xc8]
    rdx = v2051;

    // 0x181024c71: mov rdx, qword ptr [r8 + 0x170]
    rdx = v2411;

    // 0x181024c7f: mov rdx, qword ptr [r8 + 0x178]
    rdx = v2057;

    // 0x181024cd0: mov rdi, r12
    rdi = v2820;

    // 0x181024cd3: shr rdi, 0x27
    rdi = t8;

    // 0x181024cd7: lea rdx, [r12 + 0x28]
    rdx = t9;

    // 0x181024ce6: and rdx, r8
    rdx = t10;

    // 0x181024ced: mov ecx, edi
    rcx = t11;

    // 0x181024cef: adc ecx, 0
    rcx = t12;

    // 0x181024cf2: shl rcx, 0x27
    rcx = t13;

    // 0x181024cf6: sub rdx, r10
    rdx = t14;

    // 0x181024cf9: add rdx, rcx
    rdx = t15;

    // 0x181024d0e: mov rcx, r12
    rcx = v2820;

    // 0x181024d11: and rcx, r9
    rcx = t16;

    // 0x181024d14: lea rsi, [r12 + 0x38]
    rsi = t17;

    // 0x181024d19: and rsi, r9
    rsi = t18;

    // 0x181024d1c: mov r9, r12
    r9 = v2820;

    // 0x181024d1f: shr r9, 0x28
    r9 = t19;

    // 0x181024d26: adc r9d, 0
    r9 = t20;

    // 0x181024d2a: shl r9, 0x28
    r9 = t21;

    // 0x181024d2e: sub rsi, r10
    rsi = t22;

    // 0x181024d31: add rsi, r9
    rsi = t23;

    // 0x181024d34: imul rsi, rbx
    rsi = v3443;

    // 0x181024d38: lea r9, [r12 + 0x60]
    r9 = t24;

    // 0x181024d3d: and r9, r8
    r9 = t25;

    // 0x181024d44: adc edi, 0
    rdi = t26;

    // 0x181024d47: shl rdi, 0x27
    rdi = t27;

    // 0x181024d55: mov r11, r12
    r11 = v2820;

    // 0x181024d58: xor r11, r8
    r11 = t28;

    // 0x181024d5b: imul r11, r8
    r11 = t29;

    // 0x181024d5f: mov rcx, r11
    rcx = v3499;

    // 0x181024d62: shr rcx, 0x3c
    rcx = t30;

    // 0x181024d66: mov rbx, r11
    rbx = v3499;

    // 0x181024d69: shr rbx, 0x20
    rbx = t31;

    // 0x181024d6d: shr rbx, cl
    rbx = t32;

    // 0x181024d70: sub r9, r10
    r9 = t33;

    // 0x181024d73: add r9, rdi
    r9 = t34;

    // 0x181024d76: xor rbx, r11
    rbx = t35;

    // 0x181024d79: imul rbx, r8
    rbx = t36;

    // 0x181024d87: mov r11, r12
    r11 = v2820;

    // 0x181024d8a: xor r11, r8
    r11 = t37;

    // 0x181024d8d: imul r11, r8
    r11 = t38;

    // 0x181024d91: mov rcx, r11
    rcx = v3566;

    // 0x181024d94: shr rcx, 0x3c
    rcx = t39;

    // 0x181024d98: mov rdi, r11
    rdi = v3566;

    // 0x181024d9b: shr rdi, 0x20
    rdi = t40;

    // 0x181024d9f: shr rdi, cl
    rdi = t41;

    // 0x181024da2: xor rdi, r11
    rdi = t42;

    // 0x181024da5: imul rdi, r8
    rdi = t43;

    // 0x181024da9: xor rbx, rdi
    rbx = t44;

    // 0x181024db6: mov r15, r12
    r15 = v2820;

    // 0x181024db9: xor r15, r14
    r15 = t45;

    // 0x181024dbc: imul r15, r14
    r15 = t46;

    // 0x181024dc0: mov rcx, r15
    rcx = v3624;

    // 0x181024dc3: shr rcx, 0x3c
    rcx = t47;

    // 0x181024dc7: mov r11, r15
    r11 = v3624;

    // 0x181024dca: shr r11, 0x20
    r11 = t48;

    // 0x181024dce: shr r11, cl
    r11 = t49;

    // 0x181024ddb: add r8, rbx
    r8 = t50;

    // 0x181024dde: xor r11, r15
    r11 = t51;

    // 0x181024de1: imul r11, r14
    r11 = t52;

    // 0x181024de5: xor r11, rdi
    r11 = t53;

    // 0x181024df2: mov r14, r12
    r14 = v2820;

    // 0x181024df5: xor r14, rbx
    r14 = t54;

    // 0x181024df8: imul r14, rbx
    r14 = t55;

    // 0x181024dfc: mov rcx, r14
    rcx = v3692;

    // 0x181024dff: shr rcx, 0x3c
    rcx = t56;

    // 0x181024e03: mov r15, r14
    r15 = v3692;

    // 0x181024e06: shr r15, 0x20
    r15 = t57;

    // 0x181024e0a: shr r15, cl
    r15 = t58;

    // 0x181024e17: xor rcx, r11
    rcx = t59;

    // 0x181024e1a: xor r15, r14
    r15 = t60;

    // 0x181024e1d: imul r15, rbx
    r15 = t61;

    // 0x181024e21: xor r15, rdi
    r15 = t62;

    // 0x181024e2e: xor r11, r15
    r11 = t63;

    // 0x181024e31: sub r9, rsi
    r9 = t64;

    // 0x181024e3a: or r11, rcx
    r11 = t65;

    // 0x181024e3d: sete bl
    rbx = t66;

    // 0x181024e4a: mov r14, r12
    r14 = v2820;

    // 0x181024e4d: xor r14, r11
    r14 = t67;

    // 0x181024e50: imul r14, r11
    r14 = t68;

    // 0x181024e54: mov rcx, r14
    rcx = v3796;

    // 0x181024e57: shr rcx, 0x3c
    rcx = t69;

    // 0x181024e5b: mov r15, r14
    r15 = v3796;

    // 0x181024e5e: shr r15, 0x20
    r15 = t70;

    // 0x181024e62: shr r15, cl
    r15 = t71;

    // 0x181024e65: xor r15, r14
    r15 = t72;

    // 0x181024e68: imul r15, r11
    r15 = t73;

    // 0x181024e6c: xor r15, rdi
    r15 = t74;

    // 0x181024e7c: mov ecx, dword ptr [rdx + r10]
    rcx = t75;

    // 0x181024e87: lea rax, [rsi + r10]
    rax = t76;

    // 0x181024e94: sete al
    rax = t77;

    // 0x181024e97: and eax, ebx
    rax = t78;

    // 0x181024e99: imul rax, r8
    rax = t79;

    // 0x181024ea7: sub rsi, rax
    rsi = t80;

    // 0x181024eaa: mov rcx, rax
    rcx = v3883;

    // 0x181024eb4: add rsi, 0x93d3
    rsi = t81;

    // 0x181024ebb: imul rsi, qword ptr [rbp - 0x60]
    rsi = v3910;

    // 0x181024ec3: mov r11, qword ptr [rbp - 0x10]
    r11 = v2954;

    // 0x181024ed1: add rsi, rcx
    rsi = t82;

    // 0x181024ede: sub rdi, rsi
    rdi = t83;

    // 0x181024ee1: imul rdi, rax
    rdi = v3954;

    // 0x181024ee9: mov r14, rdx
    r14 = v3869;

    // 0x181024f28: mov rdx, r12
    rdx = v2820;

    // 0x181024f2b: xor rdx, rax
    rdx = t84;

    // 0x181024f2e: imul rdx, rax
    rdx = t85;

    // 0x181024f32: mov rcx, rdx
    rcx = v4057;

    // 0x181024f35: shr rcx, 0x3c
    rcx = t86;

    // 0x181024f39: mov rbx, rdx
    rbx = v4057;

    // 0x181024f3c: shr rbx, 0x20
    rbx = t87;

    // 0x181024f40: shr rbx, cl
    rbx = t88;

    // 0x181024f43: xor rbx, rdx
    rbx = t89;

    // 0x181024f46: imul rbx, rax
    rbx = t90;

    // 0x181024f54: mov r9, r12
    r9 = v2820;

    // 0x181024f57: xor r9, rax
    r9 = t91;

    // 0x181024f5a: imul r9, rax
    r9 = t92;

    // 0x181024f5e: mov rcx, r9
    rcx = v4108;

    // 0x181024f61: shr rcx, 0x3c
    rcx = t93;

    // 0x181024f65: mov rdx, r9
    rdx = v4108;

    // 0x181024f68: shr rdx, 0x20
    rdx = t94;

    // 0x181024f6c: shr rdx, cl
    rdx = t95;

    // 0x181024f6f: xor rdx, r9
    rdx = t96;

    // 0x181024f72: imul rdx, rax
    rdx = t97;

    // 0x181024f8e: lea rcx, [rsi + rdi]
    rcx = t98;

    // 0x181024fa0: sub r13, rcx
    r13 = t99;

    // 0x181024fa7: xor rbx, rdx
    rbx = t100;

    // 0x181024fb7: xor r9, rbx
    r9 = t101;

    // 0x181024fba: setne r15b
    r15 = t102;

    // 0x181024fc8: mov r8, r12
    r8 = v2820;

    // 0x181024fcb: xor r8, rax
    r8 = t103;

    // 0x181024fce: imul r8, rax
    r8 = t104;

    // 0x181024fd2: mov rcx, r8
    rcx = v4254;

    // 0x181024fd5: shr rcx, 0x3c
    rcx = t105;

    // 0x181024fd9: mov rbx, r8
    rbx = v4254;

    // 0x181024fdc: shr rbx, 0x20
    rbx = t106;

    // 0x181024fe0: shr rbx, cl
    rbx = t107;

    // 0x181024fe3: xor rbx, r8
    rbx = t108;

    // 0x181024fe6: imul rbx, rax
    rbx = t109;

    // 0x181024fea: xor rbx, rdx
    rbx = t110;

    // 0x181024ff9: xor rax, rbx
    rax = t111;

    // 0x181024ffc: setne cl
    rcx = t112;

    // 0x18102500d: mov r10, r12
    r10 = v2820;

    // 0x181025010: xor r10, r8
    r10 = t113;

    // 0x181025013: imul r10, r8
    r10 = t114;

    // 0x181025017: mov rcx, r10
    rcx = v4341;

    // 0x18102501a: shr rcx, 0x3c
    rcx = t115;

    // 0x18102501e: mov rbx, r10
    rbx = v4341;

    // 0x181025021: shr rbx, 0x20
    rbx = t116;

    // 0x181025025: shr rbx, cl
    rbx = t117;

    // 0x181025028: xor rbx, r10
    rbx = t118;

    // 0x18102502b: imul rbx, r8
    rbx = t119;

    // 0x18102502f: xor rbx, rdx
    rbx = t120;

    // 0x18102503f: xor rcx, rbx
    rcx = t121;

    // 0x181025042: setne r8b
    r8 = t122;

    // 0x18102504a: or rax, r9
    rax = t123;

    // 0x181025050: or rax, rcx
    rax = t124;

    // 0x181025053: sete r8b
    r8 = t125;

    // 0x181025061: xor r12, rax
    r12 = t126;

    // 0x181025064: imul r12, rax
    r12 = t127;

    // 0x181025068: mov rcx, r12
    rcx = v4449;

    // 0x18102506b: shr rcx, 0x3c
    rcx = t128;

    // 0x18102506f: mov r10, r12
    r10 = v4449;

    // 0x181025072: shr r10, 0x20
    r10 = t129;

    // 0x181025076: shr r10, cl
    r10 = t130;

    // 0x181025079: and r8d, r11d
    r8 = t131;

    // 0x18102507c: mov r9, r8
    r9 = v4479;

    // 0x18102507f: xor r10, r12
    r10 = t132;

    // 0x181025082: imul r10, rax
    r10 = t133;

    // 0x181025086: xor r10, rdx
    r10 = t134;

    // 0x181025090: mov rcx, r10
    rcx = v4499;

    // 0x181025093: sub rcx, rsi
    rcx = t135;

    // 0x181025096: sub rcx, rdi
    rcx = t136;

    // 0x181025099: sub rcx, r13
    rcx = v4527;

    // 0x1810250a6: add rax, rcx
    rax = t137;

    // 0x1810250b3: mov r12, qword ptr [rbp - 0x48]
    r12 = v3869;

    // 0x1810250b7: mov rdx, r12
    rdx = v4555;

    // 0x1810250ba: xor rdx, rdi
    rdx = v4553;

    // 0x1810250c1: mov rcx, rdx
    rcx = v4566;

    // 0x1810250c8: mov rsi, rdx
    rsi = v4566;

    // 0x1810250df: mov r10, r12
    r10 = v4555;

    // 0x1810250e2: xor r10, r8
    r10 = v4602;

    // 0x1810250e9: mov rcx, r10
    rcx = v4613;

    // 0x1810250f0: mov rdx, r10
    rdx = v4613;

    // 0x181025105: imul rax, r9
    rax = t138;

    // 0x18102511d: setne bl
    rbx = t139;

    // 0x18102512d: mov rdi, r12
    rdi = v4555;

    // 0x181025130: xor rdi, rsi
    rdi = v4695;

    // 0x181025137: mov rcx, rdi
    rcx = v4706;

    // 0x18102513e: mov r8, rdi
    r8 = v4706;

    // 0x181025145: shr r8, cl
    r8 = v4721;

    // 0x181025171: mov rdi, r12
    rdi = v4555;

    // 0x181025174: xor rdi, rsi
    rdi = v4769;

    // 0x18102517b: mov rcx, rdi
    rcx = v4780;

    // 0x181025182: mov r8, rdi
    r8 = v4780;

    // 0x1810251ae: add r13, qword ptr [rbp - 0x18]
    r13 = v4191;

    // 0x1810251b2: add r13, rax
    r13 = t140;

    // 0x1810251ba: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3302;

    // 0x1810251ca: sub rax, r13
    rax = t141;

    // 0x1810251d1: mov rdi, rcx
    rdi = v4879;

    // 0x1810251d4: add rax, r13
    rax = v4860;

    // 0x1810251e1: sub rcx, rax
    rcx = t142;

    // 0x1810251e4: add rax, qword ptr [rbp - 0x78]
    rax = t143;

    // 0x1810251f2: add rsi, rax
    rsi = t144;

    // 0x1810251f5: mov rax, r12
    rax = v4555;

    // 0x181025209: add rsi, rcx
    rsi = v4930;

    // 0x181025210: or r15, qword ptr [rbp - 0x80]
    r15 = t145;

    // 0x181025214: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4404;

    // 0x181025218: or rdx, r15
    rdx = t146;

    // 0x18102521b: or rdx, qword ptr [rbp - 0x20]
    rdx = v4997;

    // 0x18102521f: mov rcx, rdi
    rcx = v4900;

    // 0x181025222: mov rbx, rdi
    rbx = v4900;

    // 0x181025229: or rcx, rax
    rcx = v4958;

    // 0x181025230: mov r15, rax
    r15 = v4958;

    // 0x181025237: or rdx, rcx
    rdx = v5004;

    // 0x181025248: imul rax, rdx
    rax = t147;

    // 0x18102524c: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2826;

    // 0x18102525b: mov r13, r14
    r13 = v4038;

    // 0x181025262: mov r11, qword ptr [rbp - 0x90]
    r11 = v4012;

    // 0x181025269: or r13, r11
    r13 = v5109;

    // 0x18102526c: mov rsi, r13
    rsi = v5111;

    // 0x18102527c: add r10, rax
    r10 = t148;

    // 0x18102527f: imul r10, qword ptr [rbp - 0xd0]
    r10 = t149;

    // 0x181025287: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3131;

    // 0x18102528e: sub rsi, rcx
    rsi = t150;

    // 0x181025291: mov r8, qword ptr [rbp - 0x30]
    r8 = v4173;

    // 0x1810252a3: imul rdx, rcx
    rdx = t151;

    // 0x1810252a7: sub rdx, rsi
    rdx = v5159;

    // 0x1810252aa: imul rdx, r9
    rdx = t152;

    // 0x1810252ae: add rdx, rsi
    rdx = v5171;

    // 0x1810252b1: lea rax, [rdx + rcx]
    rax = t153;

    // 0x1810252b5: neg rdx
    rdx = t154;

    // 0x1810252b8: mov rsi, rdx
    rsi = v5185;

    // 0x1810252bb: sub rdx, rcx
    rdx = t155;

    // 0x1810252be: mov rcx, rdi
    rcx = v5081;

    // 0x1810252c7: mov rdi, r12
    rdi = v4555;

    // 0x1810252cd: add rdx, rdi
    rdx = v5195;

    // 0x1810252d4: add rax, rsi
    rax = v5183;

    // 0x1810252d7: sub rdx, rsi
    rdx = v5229;

    // 0x1810252de: add rdx, rax
    rdx = v5241;

    // 0x1810252e1: mov rax, r11
    rax = v5109;

    // 0x1810252eb: or r14, rax
    r14 = v5271;

    // 0x1810252f4: mov rcx, rax
    rcx = v5292;

    // 0x181025304: mov rsi, r14
    rsi = v5285;

    // 0x181025307: lea r15, [rcx + r14]
    r15 = v5319;

    // 0x18102530e: mov rdi, r15
    rdi = v5328;

    // 0x181025311: sub r15, r14
    r15 = v5328;

    // 0x181025359: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3144;

    // 0x181025360: sub r15, r11
    r15 = t156;

    // 0x181025363: add r15, r14
    r15 = v5464;

    // 0x181025374: imul rcx, r11
    rcx = t157;

    // 0x181025378: sub rcx, r15
    rcx = v5486;

    // 0x18102537b: imul rcx, qword ptr [rbp - 0x40]
    rcx = t158;

    // 0x181025380: add rcx, r15
    rcx = v5498;

    // 0x181025383: mov rdi, r12
    rdi = v4555;

    // 0x181025388: mov rax, rbx
    rax = v5512;

    // 0x18102538f: mov rsi, rbx
    rsi = v5512;

    // 0x181025399: mov r12, r8
    r12 = v5533;

    // 0x18102539f: mov rax, rdi
    rax = v5510;

    // 0x1810253a5: mov r14, r12
    r14 = v5537;

    // 0x1810253ab: lea r15, [rsi + rax]
    r15 = v5525;

    // 0x1810253b2: mov rdi, r15
    rdi = v5565;

    // 0x1810253b5: sub r15, r14
    r15 = v5565;

    // 0x1810253b8: lea r14, [rcx + r11]
    r14 = t159;

    // 0x1810253bc: neg rcx
    rcx = t160;

    // 0x1810253bf: mov r9, rcx
    r9 = v5584;

    // 0x1810253c7: add r14, r9
    r14 = v5582;

    // 0x1810253ca: mov rsi, rax
    rsi = v5547;

    // 0x1810253e8: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2818;

    // 0x1810253ef: mov r8, qword ptr [rbp - 0x18]
    r8 = v4969;

    // 0x181025406: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3979;

    // 0x181025428: sub rcx, r11
    rcx = t161;

    // 0x18102542f: add rax, r15
    rax = v5723;

    // 0x181025432: add rax, rcx
    rax = v5746;

    // 0x181025435: sub rax, r9
    rax = v5769;

    // 0x18102543d: add rax, r14
    rax = v5598;

    // 0x181025448: mov rax, qword ptr [rbp - 0xf0]
    rax = v3157;

    // 0x18102544f: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3869;

    // 0x181025453: sub rcx, rax
    rcx = t162;

    // 0x181025456: mov r10, qword ptr [rbp - 0x20]
    r10 = v5026;

    // 0x18102545e: add rcx, rax
    rcx = v5808;

    // 0x181025473: mov r9, qword ptr [rbp - 0x28]
    r9 = v5057;

    // 0x181025477: imul rax, r9
    rax = t163;

    // 0x181025485: add rdx, rax
    rdx = t164;

    // 0x181025488: imul rdx, qword ptr [rbp - 0xf8]
    rdx = t165;

    // 0x181025490: mov r11, qword ptr [rbp - 0x68]
    r11 = v3196;

    // 0x181025494: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3854;

    // 0x18102549b: sub r8, r11
    r8 = v5869;

    // 0x1810254a3: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3183;

    // 0x1810254aa: sbb rax, rdi
    rax = t166;

    // 0x1810254b5: mov cl, byte ptr [rbp - 1]
    rcx = t167;

    // 0x1810254b8: or cl, byte ptr [rbp - 2]
    rcx = t167;

    // 0x1810254bb: or cl, byte ptr [rbp - 3]
    rcx = t167;

    // 0x1810254ce: mov rdx, r8
    rdx = v5871;

    // 0x1810254d5: add rdx, r11
    rdx = v5867;

    // 0x1810254f5: mov r8, qword ptr [rbp - 0x110]
    r8 = v3209;

    // 0x181025500: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3102;

    // 0x181025507: sub rax, rdx
    rax = t168;

    // 0x18102550a: mov r11, qword ptr [rbp - 0x60]
    r11 = v2853;

    // 0x18102550e: imul rax, r11
    rax = v5992;

    // 0x181025512: add rax, rdx
    rax = t169;

    // 0x181025515: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4173;

    // 0x181025519: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3926;

    // 0x181025520: or rdx, r14
    rdx = v6016;

    // 0x18102552d: imul rdi, r13
    rdi = v6025;

    // 0x181025531: sub r13, rax
    r13 = t170;

    // 0x181025534: imul r13, rdx
    r13 = v6031;

    // 0x181025538: sub rdi, rax
    rdi = t171;

    // 0x18102553b: mov rdx, r8
    rdx = v5984;

    // 0x18102553e: sub rdx, rax
    rdx = t172;

    // 0x181025541: add rax, r13
    rax = t173;

    // 0x181025544: sub rdi, r13
    rdi = t174;

    // 0x181025547: sub rdx, r13
    rdx = t175;

    // 0x18102554a: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4486;

    // 0x18102554e: imul rdi, rbx
    rdi = t176;

    // 0x181025552: add rax, rdi
    rax = t177;

    // 0x181025555: sub rdx, rdi
    rdx = t178;

    // 0x18102555c: add rdx, rax
    rdx = v6091;

    // 0x181025571: imul rax, r9
    rax = t179;

    // 0x18102557f: add rdx, rax
    rdx = t180;

    // 0x181025582: imul rdx, qword ptr [rbp - 0x120]
    rdx = t181;

    // 0x181025592: mov r10, qword ptr [rbp - 0x118]
    r10 = v3248;

    // 0x181025599: mov rax, r10
    rax = v6161;

    // 0x1810255bb: mov r9, qword ptr [rbp - 0x128]
    r9 = v3235;

    // 0x1810255ca: add r8, rdx
    r8 = v6178;

    // 0x1810255cd: add r8, rdi
    r8 = v6171;

    // 0x1810255d0: mov rdx, r10
    rdx = v6161;

    // 0x1810255d3: add rax, r10
    rax = v6161;

    // 0x1810255eb: mov r9, qword ptr [rbp - 0x78]
    r9 = v2805;

    // 0x1810255ef: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3073;

    // 0x1810255f7: sub r9, rax
    r9 = v6250;

    // 0x181025607: add r9, qword ptr [rbp - 0xb0]
    r9 = t182;

    // 0x18102560e: mov rcx, r11
    rcx = v6000;

    // 0x181025611: imul rdx, r11
    rdx = v6266;

    // 0x181025615: mov r15, qword ptr [rbp - 0xe8]
    r15 = v3883;

    // 0x18102561c: add r15, rsi
    r15 = t183;

    // 0x18102561f: sub rsi, rax
    rsi = v6254;

    // 0x181025622: add rax, rdx
    rax = v6284;

    // 0x181025628: sub r9, rdx
    r9 = t184;

    // 0x181025640: imul rdi, r14
    rdi = v6334;

    // 0x18102564a: sub r9, rdi
    r9 = t185;

    // 0x181025651: mov r13, qword ptr [rbp - 0x30]
    r13 = v4173;

    // 0x181025659: sub r9, rdi
    r9 = v6362;

    // 0x181025666: add r8, r9
    r8 = t186;

    // 0x181025669: add rax, rdi
    rax = v6346;

    // 0x18102566c: sub rsi, rdi
    rsi = v6354;

    // 0x18102566f: imul r8, rbx
    r8 = t187;

    // 0x181025673: add rax, r8
    rax = t188;

    // 0x181025676: sub rsi, r8
    rsi = t189;

    // 0x181025679: lea rdi, [rsi + rdx]
    rdi = t190;

    // 0x18102567d: add rdi, 0x15caa
    rdi = t191;

    // 0x181025684: mov r10, qword ptr [rbp - 0x10]
    r10 = v4900;

    // 0x18102568c: add rax, rdi
    rax = v6416;

    // 0x18102568f: sub rsi, rdi
    rsi = v6424;

    // 0x181025692: add rsi, rdx
    rsi = t192;

    // 0x181025695: add rsi, 0x243de
    rsi = t193;

    // 0x18102569c: mov r11, qword ptr [rbp - 0x58]
    r11 = v4958;

    // 0x1810256a4: add rsi, rax
    rsi = v6448;

    // 0x1810256cc: lea rax, [rdx + r15 + 0x1e6ce]
    rax = t194;

    // 0x1810256e6: mov r8, rcx
    r8 = v6282;

    // 0x1810256e9: imul rax, rcx
    rax = v6560;

    // 0x1810256f7: imul r8, rcx
    r8 = v6568;

    // 0x181025708: imul rcx, r14
    rcx = v6576;

    // 0x18102571c: imul rdx, r13
    rdx = 0x0;

    // 0x181025720: sub r8, rdx
    r8 = v6588;

    // 0x181025730: imul rsi, rbx
    rsi = t195;

    // 0x181025734: sub r8, rsi
    r8 = t196;

    // 0x181025741: add rdi, r8
    rdi = t197;

    // 0x181025744: imul rdi, r10
    rdi = 0x0;

    // 0x181025748: sub r8, rdi
    r8 = v6632;

    // 0x18102574b: mov r9, r8
    r9 = v6654;

    // 0x181025758: add r8, r9
    r8 = t198;

    // 0x18102575b: imul r8, r11
    r8 = 0x0;

    // 0x181025766: add rax, rdx
    rax = v6686;

    // 0x181025769: add rax, rsi
    rax = t199;

    // 0x18102576c: add rax, rdi
    rax = v6702;

    // 0x18102576f: add rax, r8
    rax = v6710;

    // 0x18102577c: add rcx, rax
    rcx = t200;

    // 0x18102577f: add rcx, qword ptr [rbp - 0x18]
    rcx = t201;

    // 0x18102578a: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1803b4afa: mov rbp, qword ptr [r12 + 0x198]
    rbp = v6486;

    // 0x1803b4b02: mov rax, qword ptr [r12 + 0x170]
    rax = v6111;

    // 0x1803faf13: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xaf;
    *(uint64_t*)0x7fff001fee38 = 0x1803faf18;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t202;
    *(uint8_t*)0x7fff001fee4e = t203;
    *(uint8_t*)0x7fff001fee4d = t204;
    *(uint8_t*)0x7fff001fee4c = t205;
    *(uint8_t*)0x7fff001fee4b = t206;
    *(uint8_t*)0x7fff001fee4a = t207;
    *(uint8_t*)0x7fff001fee49 = t208;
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
    *(uint8_t*)0x7fff001fee7f = t209;
    *(uint8_t*)0x7fff001fee7e = t210;
    *(uint8_t*)0x7fff001fee7d = t211;
    *(uint8_t*)0x7fff001fee7c = t212;
    *(uint8_t*)0x7fff001fee7b = t213;
    *(uint8_t*)0x7fff001fee7a = t214;
    *(uint8_t*)0x7fff001fee79 = t215;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t216;
    *(uint8_t*)0x7fff001fee26 = t217;
    *(uint8_t*)0x7fff001fee25 = t218;
    *(uint8_t*)0x7fff001fee24 = t219;
    *(uint8_t*)0x7fff001fee23 = t220;
    *(uint8_t*)0x7fff001fee22 = t221;
    *(uint8_t*)0x7fff001fee21 = t222;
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
    *(uint8_t*)0x7fff001feebf = t223;
    *(uint8_t*)0x7fff001feebe = t224;
    *(uint8_t*)0x7fff001feebd = t225;
    *(uint8_t*)0x7fff001feebc = t226;
    *(uint8_t*)0x7fff001feebb = t227;
    *(uint8_t*)0x7fff001feeba = t228;
    *(uint8_t*)0x7fff001feeb9 = t229;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t230;
    *(uint8_t*)0x7fff001feec6 = t231;
    *(uint8_t*)0x7fff001feec5 = t232;
    *(uint8_t*)0x7fff001feec4 = t233;
    *(uint8_t*)0x7fff001feec3 = t234;
    *(uint8_t*)0x7fff001feec2 = t235;
    *(uint8_t*)0x7fff001feec1 = t236;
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
    *(uint8_t*)0x7fff001feee7 = t237;
    *(uint8_t*)0x7fff001feee6 = t238;
    *(uint8_t*)0x7fff001feee5 = t239;
    *(uint8_t*)0x7fff001feee4 = t240;
    *(uint8_t*)0x7fff001feee3 = t241;
    *(uint8_t*)0x7fff001feee2 = t242;
    *(uint8_t*)0x7fff001feee1 = t243;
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
    *(uint8_t*)0x7fff001feeff = t244;
    *(uint8_t*)0x7fff001feefe = t245;
    *(uint8_t*)0x7fff001feefd = t246;
    *(uint8_t*)0x7fff001feefc = t247;
    *(uint8_t*)0x7fff001feefb = t248;
    *(uint8_t*)0x7fff001feefa = t249;
    *(uint8_t*)0x7fff001feef9 = t250;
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
    *(uint8_t*)0x7fff001fef0f = t251;
    *(uint8_t*)0x7fff001fef0e = t252;
    *(uint8_t*)0x7fff001fef0d = t253;
    *(uint8_t*)0x7fff001fef0c = t254;
    *(uint8_t*)0x7fff001fef0b = t255;
    *(uint8_t*)0x7fff001fef0a = t256;
    *(uint8_t*)0x7fff001fef09 = t257;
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
    *(uint8_t*)0x7fff001fef37 = t258;
    *(uint8_t*)0x7fff001fef36 = t259;
    *(uint8_t*)0x7fff001fef35 = t260;
    *(uint8_t*)0x7fff001fef34 = t261;
    *(uint8_t*)0x7fff001fef33 = t262;
    *(uint8_t*)0x7fff001fef32 = t263;
    *(uint8_t*)0x7fff001fef31 = t264;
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
    *(uint8_t*)0x7fff001fef67 = t265;
    *(uint8_t*)0x7fff001fef66 = t266;
    *(uint8_t*)0x7fff001fef65 = t267;
    *(uint8_t*)0x7fff001fef64 = t268;
    *(uint8_t*)0x7fff001fef63 = t269;
    *(uint8_t*)0x7fff001fef62 = t270;
    *(uint8_t*)0x7fff001fef61 = t271;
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
    *(uint8_t*)0x7fff001fef7f = t272;
    *(uint8_t*)0x7fff001fef7e = t273;
    *(uint8_t*)0x7fff001fef7d = t274;
    *(uint8_t*)0x7fff001fef7c = t275;
    *(uint8_t*)0x7fff001fef7b = t276;
    *(uint8_t*)0x7fff001fef7a = t277;
    *(uint8_t*)0x7fff001fef79 = t278;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t279;
    *(uint8_t*)0x7fff001fefbe = t280;
    *(uint8_t*)0x7fff001fefbd = t281;
    *(uint8_t*)0x7fff001fefbc = t282;
    *(uint8_t*)0x7fff001fefbb = t283;
    *(uint8_t*)0x7fff001fefba = t284;
    *(uint8_t*)0x7fff001fefb9 = t285;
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

    // 0x1803faf22: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18098e1e9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18098e1f7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18098e20c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x181024b16: push rbp
    *(uint8_t*)0x7fff001fee37 = t279;
    *(uint8_t*)0x7fff001fee36 = t280;
    *(uint8_t*)0x7fff001fee35 = t281;
    *(uint8_t*)0x7fff001fee34 = t282;
    *(uint8_t*)0x7fff001fee33 = t283;
    *(uint8_t*)0x7fff001fee32 = t284;
    *(uint8_t*)0x7fff001fee31 = t285;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181024b25: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xb9;
    *(uint8_t*)0x7fff001fedbe = 0xbf;
    *(uint8_t*)0x7fff001fedbd = 0x90;
    *(uint8_t*)0x7fff001fedbc = 0x95;
    *(uint8_t*)0x7fff001fedbb = 0xb2;
    *(uint8_t*)0x7fff001fedba = 0x98;
    *(uint8_t*)0x7fff001fedb9 = 0x23;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x181024b60: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2853;

    // 0x181024b8f: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1aa658236cec21d;

    // 0x181024b96: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2922;

    // 0x181024ba7: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1aa658236cec21e;

    // 0x181024bb5: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t286;
    *(uint8_t*)0x7fff001fed66 = t287;
    *(uint8_t*)0x7fff001fed65 = t288;
    *(uint8_t*)0x7fff001fed64 = t289;
    *(uint8_t*)0x7fff001fed63 = t290;
    *(uint8_t*)0x7fff001fed62 = t291;
    *(uint8_t*)0x7fff001fed61 = t292;
    *(uint64_t*)0x7fff001fed60 = v2956;

    // 0x181024bd3: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2954;

    // 0x181024bff: cmp rdi, rsi
    *(bytes<0>*)<sym> = t293;

    // 0x181024c06: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x7f;
    *(uint8_t*)0x7fff001fedc2 = 0xff;
    *(uint8_t*)0x7fff001fedc1 = 0xb6;
    *(uint64_t*)0x7fff001fedc0 = v3073;

    // 0x181024c0a: adc r9d, 0
    *(bytes<0>*)<sym> = t294;

    // 0x181024c15: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t295;
    *(uint8_t*)0x7fff001fed2e = t296;
    *(uint8_t*)0x7fff001fed2d = t297;
    *(uint8_t*)0x7fff001fed2c = t298;
    *(uint8_t*)0x7fff001fed2b = t299;
    *(uint8_t*)0x7fff001fed2a = t300;
    *(uint8_t*)0x7fff001fed29 = t301;
    *(uint64_t*)0x7fff001fed28 = v3102;

    // 0x181024c1c: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2818;

    // 0x181024c27: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t302;
    *(uint8_t*)0x7fff001fed7e = t303;
    *(uint8_t*)0x7fff001fed7d = t304;
    *(uint8_t*)0x7fff001fed7c = t305;
    *(uint8_t*)0x7fff001fed7b = t306;
    *(uint8_t*)0x7fff001fed7a = t307;
    *(uint8_t*)0x7fff001fed79 = t308;
    *(uint64_t*)0x7fff001fed78 = v3131;

    // 0x181024c35: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t309;
    *(uint8_t*)0x7fff001fed5e = t310;
    *(uint8_t*)0x7fff001fed5d = t311;
    *(uint8_t*)0x7fff001fed5c = t312;
    *(uint8_t*)0x7fff001fed5b = t313;
    *(uint8_t*)0x7fff001fed5a = t314;
    *(uint8_t*)0x7fff001fed59 = t315;
    *(uint64_t*)0x7fff001fed58 = v3144;

    // 0x181024c43: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t316;
    *(uint8_t*)0x7fff001fed46 = t317;
    *(uint8_t*)0x7fff001fed45 = t318;
    *(uint8_t*)0x7fff001fed44 = t319;
    *(uint8_t*)0x7fff001fed43 = t320;
    *(uint8_t*)0x7fff001fed42 = t321;
    *(uint8_t*)0x7fff001fed41 = t322;
    *(uint64_t*)0x7fff001fed40 = v3157;

    // 0x181024c51: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t323;
    *(uint8_t*)0x7fff001fed3e = t324;
    *(uint8_t*)0x7fff001fed3d = t325;
    *(uint8_t*)0x7fff001fed3c = t326;
    *(uint8_t*)0x7fff001fed3b = t327;
    *(uint8_t*)0x7fff001fed3a = t328;
    *(uint8_t*)0x7fff001fed39 = t329;
    *(uint64_t*)0x7fff001fed38 = v3170;

    // 0x181024c5f: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3183;

    // 0x181024c6d: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3196;

    // 0x181024c78: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3209;

    // 0x181024c86: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t330;
    *(uint8_t*)0x7fff001fed16 = t331;
    *(uint8_t*)0x7fff001fed15 = t332;
    *(uint8_t*)0x7fff001fed14 = t333;
    *(uint8_t*)0x7fff001fed13 = t334;
    *(uint8_t*)0x7fff001fed12 = t335;
    *(uint8_t*)0x7fff001fed11 = t336;
    *(uint64_t*)0x7fff001fed10 = v3222;

    // 0x181024c94: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3235;

    // 0x181024ca2: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3248;

    // 0x181024cb3: mov qword ptr [rdx + rcx], r9
    *(uint8_t*)0x7fff001fecff = t295;
    *(uint8_t*)0x7fff001fecfe = t296;
    *(uint8_t*)0x7fff001fecfd = t297;
    *(uint8_t*)0x7fff001fecfc = t298;
    *(uint8_t*)0x7fff001fecfb = t299;
    *(uint8_t*)0x7fff001fecfa = t300;
    *(uint8_t*)0x7fff001fecf9 = t301;
    *(uint64_t*)0x7fff001fecf8 = v3102;

    // 0x181024cc3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xeaaff74201349592;

    // 0x181024cc6: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x86;
    *(uint8_t*)0x7fff001fed9e = 0x88;
    *(uint8_t*)0x7fff001fed9d = 0x97;
    *(uint8_t*)0x7fff001fed9c = 0x35;
    *(uint8_t*)0x7fff001fed9b = 0xfc;
    *(uint8_t*)0x7fff001fed9a = 0x3c;
    *(uint8_t*)0x7fff001fed99 = 0xaf;
    *(uint64_t*)0x7fff001fed98 = v2826;

    // 0x181024ce9: cmp rdx, 0x28
    *(bytes<0>*)<sym> = t337;

    // 0x181024ced: mov ecx, edi
    *(bytes<0>*)<sym> = t338;

    // 0x181024cef: adc ecx, 0
    *(bytes<0>*)<sym> = t339;

    // 0x181024d00: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3302;

    // 0x181024d23: cmp rsi, rcx
    *(bytes<0>*)<sym> = t340;

    // 0x181024d26: adc r9d, 0
    *(bytes<0>*)<sym> = t341;

    // 0x181024d40: cmp r9, 0x60
    *(bytes<0>*)<sym> = t342;

    // 0x181024d44: adc edi, 0
    *(bytes<0>*)<sym> = t343;

    // 0x181024e79: cmp r15, rcx
    *(bytes<0>*)<sym> = t344;

    // 0x181024e7c: mov ecx, dword ptr [rdx + r10]
    *(bytes<0>*)<sym> = t345;

    // 0x181024e80: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t346;
    *(uint8_t*)0x7fff001fed76 = t347;
    *(uint8_t*)0x7fff001fed75 = t348;
    *(uint8_t*)0x7fff001fed74 = t349;
    *(uint8_t*)0x7fff001fed73 = t299;
    *(uint8_t*)0x7fff001fed72 = t300;
    *(uint8_t*)0x7fff001fed71 = t301;
    *(uint64_t*)0x7fff001fed70 = v3854;

    // 0x181024e97: and eax, ebx
    *(bytes<0>*)<sym> = t350;

    // 0x181024ead: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t351;
    *(uint8_t*)0x7fff001fed4e = t352;
    *(uint8_t*)0x7fff001fed4d = t353;
    *(uint8_t*)0x7fff001fed4c = t354;
    *(uint8_t*)0x7fff001fed4b = t355;
    *(uint8_t*)0x7fff001fed4a = t356;
    *(uint8_t*)0x7fff001fed49 = t357;
    *(uint64_t*)0x7fff001fed48 = v3883;

    // 0x181024eca: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3926;

    // 0x181024ee5: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3869;

    // 0x181024ef0: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3979;

    // 0x181024efb: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3997;

    // 0x181024f0f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4012;

    // 0x181024f16: cmp rcx, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x181024f7e: mov dword ptr [rbp - 0x34], eax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x181024f8a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4173;

    // 0x181024f92: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t358;
    *(uint8_t*)0x7fff001fee1e = t359;
    *(uint8_t*)0x7fff001fee1d = t360;
    *(uint8_t*)0x7fff001fee1c = t361;
    *(uint8_t*)0x7fff001fee1b = t362;
    *(uint8_t*)0x7fff001fee1a = t363;
    *(uint8_t*)0x7fff001fee19 = t364;
    *(uint64_t*)0x7fff001fee18 = v4191;

    // 0x181024fff: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4317;

    // 0x181025046: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4404;

    // 0x181025079: and r8d, r11d
    *(bytes<0>*)<sym> = t365;

    // 0x181025089: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t366;
    *(uint8_t*)0x7fff001fed86 = t367;
    *(uint8_t*)0x7fff001fed85 = t368;
    *(uint8_t*)0x7fff001fed84 = t369;
    *(uint8_t*)0x7fff001fed83 = t370;
    *(uint8_t*)0x7fff001fed82 = t371;
    *(uint8_t*)0x7fff001fed81 = t372;
    *(uint64_t*)0x7fff001fed80 = v4499;

    // 0x181025109: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t373;
    *(uint8_t*)0x7fff001fedf6 = t374;
    *(uint8_t*)0x7fff001fedf5 = t375;
    *(uint8_t*)0x7fff001fedf4 = t376;
    *(uint8_t*)0x7fff001fedf3 = t377;
    *(uint8_t*)0x7fff001fedf2 = t378;
    *(uint8_t*)0x7fff001fedf1 = t379;
    *(uint64_t*)0x7fff001fedf0 = v4486;

    // 0x18102511a: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xa55f9bb394c29de2;

    // 0x181025120: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x18102515c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x8bcd8830d9008153;

    // 0x181025163: mov byte ptr [rbp - 2], r10b
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1810251a5: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xc6029f21c6aac9dc;

    // 0x1810251ab: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1810251fc: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4940;

    // 0x18102520c: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t380;
    *(uint8_t*)0x7fff001fee1e = t381;
    *(uint8_t*)0x7fff001fee1d = t382;
    *(uint8_t*)0x7fff001fee1c = t383;
    *(uint8_t*)0x7fff001fee1b = t384;
    *(uint8_t*)0x7fff001fee1a = t385;
    *(uint8_t*)0x7fff001fee19 = t386;
    *(uint64_t*)0x7fff001fee18 = v4969;

    // 0x181025225: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4900;

    // 0x18102522c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5026;

    // 0x181025233: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4958;

    // 0x18102523a: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t387;
    *(uint8_t*)0x7fff001fee0e = t388;
    *(uint8_t*)0x7fff001fee0d = t389;
    *(uint8_t*)0x7fff001fee0c = t390;
    *(uint8_t*)0x7fff001fee0b = t391;
    *(uint8_t*)0x7fff001fee0a = t392;
    *(uint8_t*)0x7fff001fee09 = t393;
    *(uint64_t*)0x7fff001fee08 = v5057;

    // 0x181025332: cmp rax, rbx
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x181025339: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1;

    // 0x181025346: cmp rdi, rsi
    *(bytes<0>*)<sym> = v5356;

    // 0x18102534f: cmp rdi, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810253df: cmp rbx, r8
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1810253e5: cmp r8, r12
    *(bytes<0>*)<sym> = v5533;

    // 0x1810253f3: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = t394;
    *(uint8_t*)0x7fff001fee46 = t395;
    *(uint8_t*)0x7fff001fee45 = t396;
    *(uint8_t*)0x7fff001fee44 = t397;
    *(uint8_t*)0x7fff001fee43 = t398;
    *(uint8_t*)0x7fff001fee42 = t399;
    *(uint8_t*)0x7fff001fee41 = t400;
    *(uint64_t*)0x7fff001fee40 = v5651;

    // 0x1810253f7: mov qword ptr [r12 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t401;
    *(uint8_t*)0x7fff001fee7e = t402;
    *(uint8_t*)0x7fff001fee7d = t403;
    *(uint8_t*)0x7fff001fee7c = t404;
    *(uint8_t*)0x7fff001fee7b = t405;
    *(uint8_t*)0x7fff001fee7a = t406;
    *(uint8_t*)0x7fff001fee79 = t407;
    *(uint64_t*)0x7fff001fee78 = v5137;

    // 0x1810253ff: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t408;
    *(uint8_t*)0x7fff001feebe = t409;
    *(uint8_t*)0x7fff001feebd = t410;
    *(uint8_t*)0x7fff001feebc = t411;
    *(uint8_t*)0x7fff001feebb = t412;
    *(uint8_t*)0x7fff001feeba = t413;
    *(uint8_t*)0x7fff001feeb9 = t414;
    *(uint64_t*)0x7fff001feeb8 = v5261;

    // 0x181025410: cmp rdi, rsi
    *(bytes<0>*)<sym> = v5617;

    // 0x181025423: cmp rdi, r15
    *(bytes<0>*)<sym> = v5617;

    // 0x181025440: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t415;
    *(uint8_t*)0x7fff001feec6 = t416;
    *(uint8_t*)0x7fff001feec5 = t417;
    *(uint8_t*)0x7fff001feec4 = t418;
    *(uint8_t*)0x7fff001feec3 = t419;
    *(uint8_t*)0x7fff001feec2 = t420;
    *(uint8_t*)0x7fff001feec1 = t421;
    *(uint64_t*)0x7fff001feec0 = v5789;

    // 0x181025461: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t422;
    *(uint8_t*)0x7fff001feefe = t423;
    *(uint8_t*)0x7fff001feefd = t424;
    *(uint8_t*)0x7fff001feefc = t425;
    *(uint8_t*)0x7fff001feefb = t426;
    *(uint8_t*)0x7fff001feefa = t427;
    *(uint8_t*)0x7fff001feef9 = t428;
    *(uint64_t*)0x7fff001feef8 = v5826;

    // 0x1810254ad: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t429;
    *(uint8_t*)0x7fff001fef0e = t430;
    *(uint8_t*)0x7fff001fef0d = t431;
    *(uint8_t*)0x7fff001fef0c = t432;
    *(uint8_t*)0x7fff001fef0b = t433;
    *(uint8_t*)0x7fff001fef0a = t434;
    *(uint8_t*)0x7fff001fef09 = t435;
    *(uint64_t*)0x7fff001fef08 = v5863;

    // 0x1810254db: mov qword ptr [r12 + 0x140], rdx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v5944;

    // 0x1810254e3: mov qword ptr [r12 + 0x148], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v5952;

    // 0x18102555f: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t436;
    *(uint8_t*)0x7fff001fefb6 = t437;
    *(uint8_t*)0x7fff001fefb5 = t438;
    *(uint8_t*)0x7fff001fefb4 = t439;
    *(uint8_t*)0x7fff001fefb3 = t440;
    *(uint8_t*)0x7fff001fefb2 = t441;
    *(uint8_t*)0x7fff001fefb1 = t442;
    *(uint64_t*)0x7fff001fefb0 = v6111;

    // 0x18102558a: mov qword ptr [r12 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t443;
    *(uint8_t*)0x7fff001fefbe = t444;
    *(uint8_t*)0x7fff001fefbd = t445;
    *(uint8_t*)0x7fff001fefbc = t446;
    *(uint8_t*)0x7fff001fefbb = t447;
    *(uint8_t*)0x7fff001fefba = t448;
    *(uint8_t*)0x7fff001fefb9 = t449;
    *(uint64_t*)0x7fff001fefb8 = v6146;

    // 0x1810255d9: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v6210;

    // 0x1810255e1: mov qword ptr [r12 + 0x188], r8
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v6218;

    // 0x1810256a7: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t450;
    *(uint8_t*)0x7fff001fefde = t451;
    *(uint8_t*)0x7fff001fefdd = t452;
    *(uint8_t*)0x7fff001fefdc = t453;
    *(uint8_t*)0x7fff001fefdb = t454;
    *(uint8_t*)0x7fff001fefda = t455;
    *(uint8_t*)0x7fff001fefd9 = t456;
    *(uint64_t*)0x7fff001fefd8 = v6486;

    // 0x1810256b1: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v6505;

    // 0x1810256b9: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v6505;

    // 0x1810256c4: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v6534;

    // 0x1810256d4: mov qword ptr [r12 + 0x1b8], rax
    *(uint8_t*)0x7fff001fefff = t457;
    *(uint8_t*)0x7fff001feffe = t458;
    *(uint8_t*)0x7fff001feffd = t459;
    *(uint8_t*)0x7fff001feffc = t460;
    *(uint8_t*)0x7fff001feffb = t461;
    *(uint8_t*)0x7fff001feffa = t462;
    *(uint8_t*)0x7fff001feff9 = t463;
    *(uint64_t*)0x7fff001feff8 = v6547;
```
