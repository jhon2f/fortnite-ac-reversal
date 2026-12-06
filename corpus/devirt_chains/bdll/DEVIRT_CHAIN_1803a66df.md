# Devirtualized pseudocode — chain bdll_1803a66df

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a66df` |
| seed | `0xad28d73b07ece97f` |
| insns_emulated | `10000` |
| expected_insns | `736` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x91e13f8969163111` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 721 |
| raw mem_writes | 19546 |
| stmts after lifting | 20267 |
| constant-only writes before fold | 19280 |
| constant-only writes after fold  | 19280 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 18814 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.56 |

## Final register state (meta.final_regs)

```
   rax = 0x94d049bb133111eb
   rcx = 0xd053da447b150d5e
   rdx = 0x28
   r12 = 0x7f001ff090
   r13 = 0x0
   rsp = 0x7fff001fef68
   rip = 0x91e13f8969163113
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3281)
    t2 = zext<?>(v3286)
    t3 = zext<?>(v3303)
    t4 = zext<?>(v3324)
    t5 = (v3332 >> 0x19)
    t6 = zext<?>(v3341)
    t7 = zext<?>(v3357)
    t8 = zext<?>(v3438)
    t9 = (v3439 << 0x19)
   t10 = (v3325 | v3449)
   t11 = zext<?>(v3471)
   t12 = (v3479 >> 0x32)
   t13 = concat(0x0, (((~(v3515) & ~(v3519)) == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v3546)
   t15 = zext<?>(v3601)
   t16 = (v3621 << 0x32)
   t17 = (v3456 & v3636)
   t18 = (v3638 | v3629)
   t19 = (v3654 ^ v3652)
   t20 = (v3658 * v3652)
   t21 = (v3669 >> 0x3c)
   t22 = (v3678 >> 0x20)
   t23 = (v3680 >> (zext<64>(extract<7:0>(v3671)) & 0x3f))
   t24 = (v3687 ^ v3665)
   t25 = (v3645 ^ v3701)
   t26 = (v3703 * v3701)
   t27 = (v3714 >> 0x3c)
   t28 = (v3723 >> 0x20)
   t29 = (v3725 >> (zext<64>(extract<7:0>(v3716)) & 0x3f))
   t30 = (v3694 * v3652)
   t31 = (v3732 ^ v3710)
   t32 = (v3743 * v3701)
   t33 = (v3739 ^ v3750)
   t34 = (v3761 ^ v3754)
   t35 = concat(0x0, ((v3775 == 0) ? 0x1 : 0x0))
   t36 = (v3792 ^ v3790)
   t37 = (v3794 * v3790)
   t38 = (v3805 >> 0x3c)
   t39 = (v3814 >> 0x20)
   t40 = (v3816 >> (zext<64>(extract<7:0>(v3807)) & 0x3f))
   t41 = (v3823 ^ v3801)
   t42 = (v3830 * v3790)
   t43 = (v3837 ^ v3750)
   t44 = (v3848 ^ v3841)
   t45 = concat(0x0, ((v3862 == 0) ? 0x1 : 0x0))
   t46 = (v3857 | v3770)
   t47 = concat(0x0, ((v3889 == 1) ? 0x1 : 0x0))
   t48 = (v3895 ^ v3893)
   t49 = (v3908 * v3893)
   t50 = (v3919 >> 0x3c)
   t51 = (v3928 >> 0x20)
   t52 = (v3930 >> (zext<64>(extract<7:0>(v3921)) & 0x3f))
   t53 = (v3937 ^ v3915)
   t54 = (v3944 * v3893)
   t55 = (v3951 ^ v3750)
   t56 = concat(0x0, ((v3977 == 0) ? 0x1 : 0x0))
   t57 = concat(0x0, ((v3977 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v3996)
   t59 = (v4006 * v3997)
   t60 = (v4008 - v4016)
   t61 = (v4032 + v4016)
   t62 = zext<?>(v4062)
   t63 = zext<?>(v4067)
   t64 = zext<?>(v4085)
   t65 = (v4086 << 0x19)
   t66 = (v4068 | v4096)
   t67 = zext<?>(v4110)
   t68 = zext<?>(v4126)
   t69 = concat(extract<63:16>(v4127), (extract<15:0>(v3492) + zext<?>(v4120)))
   t70 = zext<?>(v4138)
   t71 = (v4139 << 0x32)
   t72 = (v4103 & v4148)
   t73 = (v4150 | v4141)
   t74 = (v4211 * v4020)
   t75 = (v4201 + v2805)
   t76 = (v4223 - v4030)
   t77 = (v4231 - v4219)
   t78 = (v4247 + v4219)
   t79 = (v4327 ^ v4325)
   t80 = (v4329 * v4325)
   t81 = (v4340 >> 0x3c)
   t82 = (v4349 >> 0x20)
   t83 = (v4351 >> (zext<64>(extract<7:0>(v4342)) & 0x3f))
   t84 = (v4358 ^ v4336)
   t85 = (v4372 * v4325)
   t86 = (v4416 ^ v3750)
   t87 = (v4583 + v4420)
   t88 = (v4585 * v4020)
   t89 = (v4608 - v4593)
   t90 = (v4810 - v4593)
   t91 = (v4828 + v4820)
   t92 = (v4593 + v2792)
   t93 = (v4854 + v4846)
   t94 = (v4898 | v3864)
   t95 = (v4900 | v4918)
   t96 = (v4987 * v4945)
   t97 = (v5019 + v4989)
   t98 = (v5033 - v5012)
   t99 = (v5035 * v5056)
  t100 = (v5074 + v5012)
  t101 = (v5097 * v3029)
  t102 = (v5103 | v5031)
  t103 = (v5099 + v5031)
  t104 = (v5112 - v5105)
  t105 = zext<?>(v5126)
  t106 = (v5127 + v5116)
  t107 = zext<?>(v5131)
  t108 = (v5129 - v5132)
  t109 = (v5029 * v2805)
  t110 = (v5187 * v5168)
  t111 = (v5195 & v5193)
  t112 = (v5114 & v5193)
  t113 = (v5124 & v5193)
  t114 = (v5139 & v5193)
  t115 = (v5031 >> 0x23)
  t116 = (v5232 >> 0x23)
  t117 = zext<?>(v5241)
  t118 = zext<?>(v5244)
  t119 = concat(0x0, (((~(v5261) & ~(v5265)) == 1) ? 0x1 : 0x0))
  t120 = concat(0x0, (((~(v5278) & ~(v5282)) == 1) ? 0x1 : 0x0))
  t121 = (v5141 & v5193)
  t122 = zext<?>(v5301)
  t123 = zext<?>(v5310)
  t124 = zext<?>(v5327)
  t125 = zext<?>(v5336)
  t126 = (v5337 << 0x23)
  t127 = (v5352 + v5345)
  t128 = (v5360 - v5189)
  t129 = (v5376 - v5189)
  t130 = (v5461 - v5454)
  t131 = (v5463 * v4020)
  t132 = (v5099 - v5454)
  t133 = (v5475 - v5471)
  t134 = (v5497 + v5454)
  t135 = (v5513 * v4938)
  t136 = (v5519 + v5515)
  t137 = (v5521 * v2888)
  t138 = (v5544 ^ v5552)
  t139 = (v5561 - v5554)
  t140 = (v5563 * v5056)
  t141 = (v5571 + v5554)
  t142 = (v5552 - v5605)
  t143 = (v5631 + v5605)
  t144 = (v5669 ^ v5665)
  t145 = (v5671 * v5665)
  t146 = (v5682 >> 0x3c)
  t147 = (v5691 >> 0x20)
  t148 = (v5693 >> (zext<64>(extract<7:0>(v5684)) & 0x3f))
  t149 = (v5700 ^ v5678)
  t150 = (v5667 ^ v5714)
  t151 = (v5716 * v5714)
  t152 = (v5727 >> 0x3c)
  t153 = (v5736 >> 0x20)
  t154 = (v5738 >> (zext<64>(extract<7:0>(v5729)) & 0x3f))
  t155 = (v5707 * v5665)
  t156 = (v5745 ^ v5723)
  t157 = (v5756 * v5714)
  t158 = (v5763 ^ v5752)
  t159 = (v5774 ^ v5767)
  t160 = (v5783 + v5776)
  t161 = zext<?>(v5793)
  t162 = zext<?>(v5798)
  t163 = zext<?>(v5808)
  t164 = zext<?>(v5811)
  t165 = (v5819 >> 0x19)
  t166 = zext<?>(v5828)
  t167 = zext<?>(v5831)
  t168 = concat(0x0, (((~(v5850) & ~(v5854)) == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v5860)
  t170 = zext<?>(v5869)
  t171 = zext<?>(v5878)
  t172 = (v5870 << 0x19)
  t173 = (v5812 | v5886)
  t174 = (v5785 >> 0x32)
  t175 = zext<?>(v5907)
  t176 = concat(0x0, (((~(v5925) & ~(v5929)) == 1) ? 0x1 : 0x0))
  t177 = concat(0x0, ((v6056 == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v6060)
  t179 = zext<?>(v6068)
  t180 = zext<?>(v6076)
  t181 = (v5893 & v6085)
  t182 = (v6077 << 0x32)
  t183 = (v6087 | v6094)
  t184 = (v6108 * v6101)
  t185 = (v6110 - v6114)
  t186 = (v6116 * v6124)
  t187 = (v6130 - v6114)
  t188 = (v6114 + v6126)
  t189 = (v6132 - v6126)
  t190 = (v6225 - v6227)
  t191 = (v6249 + v6229)
  t192 = (v6279 + v6271)
  t193 = (v6289 + v6204)
  t194 = (v6309 + v6307)
  t195 = (v6445 * v6124)
  t196 = (v6451 * v6124)
  t197 = (v6457 + v6453)
  t198 = (v6479 + v6471)
  t199 = (v6447 + v6237)
  t200 = (v6509 + v5931)
  t201 = (v6525 + v6517)
  t202 = (v6589 * v6755)
  t203 = (v6761 >> 0x20)
  t204 = (v6770 >> 0x3c)
  t205 = (v6763 >> (zext<64>(extract<7:0>(v6772)) & 0x3f))
  t206 = (v6757 ^ v6779)
  t207 = (v6795 * v6755)
  t208 = (v6802 ^ v6743)
  t209 = (v6817 * v6806)
  t210 = (v6743 ^ v6815)
  t211 = (v6854 ^ v6850)
  t212 = (v6813 * v6806)
  t213 = (v6872 - v6868)
  t214 = (0x8 + v6882)
  t215 = extract<63:56>(v2059)
  t216 = extract<55:48>(v2059)
  t217 = extract<47:40>(v2059)
  t218 = extract<39:32>(v2059)
  t219 = extract<31:24>(v2059)
  t220 = extract<23:16>(v2059)
  t221 = extract<15:8>(v2059)
  t222 = extract<63:56>(v2050)
  t223 = extract<55:48>(v2050)
  t224 = extract<47:40>(v2050)
  t225 = extract<39:32>(v2050)
  t226 = extract<31:24>(v2050)
  t227 = extract<23:16>(v2050)
  t228 = extract<15:8>(v2050)
  t229 = extract<63:56>(v2056)
  t230 = extract<55:48>(v2056)
  t231 = extract<47:40>(v2056)
  t232 = extract<39:32>(v2056)
  t233 = extract<31:24>(v2056)
  t234 = extract<23:16>(v2056)
  t235 = extract<15:8>(v2056)
  t236 = extract<63:56>(v2048)
  t237 = extract<55:48>(v2048)
  t238 = extract<47:40>(v2048)
  t239 = extract<39:32>(v2048)
  t240 = extract<31:24>(v2048)
  t241 = extract<23:16>(v2048)
  t242 = extract<15:8>(v2048)
  t243 = extract<63:56>(v2049)
  t244 = extract<55:48>(v2049)
  t245 = extract<47:40>(v2049)
  t246 = extract<39:32>(v2049)
  t247 = extract<31:24>(v2049)
  t248 = extract<23:16>(v2049)
  t249 = extract<15:8>(v2049)
  t250 = extract<63:56>(v2055)
  t251 = extract<55:48>(v2055)
  t252 = extract<47:40>(v2055)
  t253 = extract<39:32>(v2055)
  t254 = extract<31:24>(v2055)
  t255 = extract<23:16>(v2055)
  t256 = extract<15:8>(v2055)
  t257 = extract<63:56>(v2054)
  t258 = extract<55:48>(v2054)
  t259 = extract<47:40>(v2054)
  t260 = extract<39:32>(v2054)
  t261 = extract<31:24>(v2054)
  t262 = extract<23:16>(v2054)
  t263 = extract<15:8>(v2054)
  t264 = extract<63:56>(v2051)
  t265 = extract<55:48>(v2051)
  t266 = extract<47:40>(v2051)
  t267 = extract<39:32>(v2051)
  t268 = extract<31:24>(v2051)
  t269 = extract<23:16>(v2051)
  t270 = extract<15:8>(v2051)
  t271 = extract<63:56>(v2247)
  t272 = extract<55:48>(v2247)
  t273 = extract<47:40>(v2247)
  t274 = extract<39:32>(v2247)
  t275 = extract<31:24>(v2247)
  t276 = extract<23:16>(v2247)
  t277 = extract<15:8>(v2247)
  t278 = extract<63:56>(v2058)
  t279 = extract<55:48>(v2058)
  t280 = extract<47:40>(v2058)
  t281 = extract<39:32>(v2058)
  t282 = extract<31:24>(v2058)
  t283 = extract<23:16>(v2058)
  t284 = extract<15:8>(v2058)
  t285 = extract<63:56>(v2053)
  t286 = extract<55:48>(v2053)
  t287 = extract<47:40>(v2053)
  t288 = extract<39:32>(v2053)
  t289 = extract<31:24>(v2053)
  t290 = extract<23:16>(v2053)
  t291 = extract<15:8>(v2053)
  t292 = extract<63:56>(v2057)
  t293 = extract<55:48>(v2057)
  t294 = extract<47:40>(v2057)
  t295 = extract<39:32>(v2057)
  t296 = extract<31:24>(v2057)
  t297 = extract<23:16>(v2057)
  t298 = extract<15:8>(v2057)
  t299 = extract<63:56>(v2805)
  t300 = extract<55:48>(v2805)
  t301 = extract<47:40>(v2805)
  t302 = extract<39:32>(v2805)
  t303 = extract<31:24>(v2805)
  t304 = extract<23:16>(v2805)
  t305 = extract<15:8>(v2805)
  t306 = extract<63:56>(v2818)
  t307 = extract<55:48>(v2818)
  t308 = extract<47:40>(v2818)
  t309 = extract<39:32>(v2818)
  t310 = extract<31:24>(v2818)
  t311 = extract<23:16>(v2818)
  t312 = extract<15:8>(v2818)
  t313 = extract<63:56>(v3016)
  t314 = extract<55:48>(v3016)
  t315 = extract<47:40>(v3016)
  t316 = extract<39:32>(v3016)
  t317 = extract<31:24>(v3016)
  t318 = extract<23:16>(v3016)
  t319 = extract<15:8>(v3016)
  t320 = extract<63:56>(v3029)
  t321 = extract<55:48>(v3029)
  t322 = extract<47:40>(v3029)
  t323 = extract<39:32>(v3029)
  t324 = extract<31:24>(v3029)
  t325 = extract<23:16>(v3029)
  t326 = extract<15:8>(v3029)
  t327 = extract<63:56>(v3042)
  t328 = extract<55:48>(v3042)
  t329 = extract<47:40>(v3042)
  t330 = extract<39:32>(v3042)
  t331 = extract<31:24>(v3042)
  t332 = extract<23:16>(v3042)
  t333 = extract<15:8>(v3042)
  t334 = extract<63:56>(v3055)
  t335 = extract<55:48>(v3055)
  t336 = extract<47:40>(v3055)
  t337 = extract<39:32>(v3055)
  t338 = extract<31:24>(v3055)
  t339 = extract<23:16>(v3055)
  t340 = extract<15:8>(v3055)
  t341 = extract<31:0>(v3081)
  t342 = (v3281 & 0x1ffffff)
  t343 = extract<31:24>(v3286)
  t344 = extract<23:16>(v3286)
  t345 = extract<15:8>(v3286)
  t346 = (v3303 & 0x1ffffff)
  t347 = extract<31:0>(v3334)
  t348 = extract<63:56>(v3334)
  t349 = extract<55:48>(v3334)
  t350 = extract<47:40>(v3334)
  t351 = extract<39:32>(v3334)
  t352 = extract<31:24>(v3334)
  t353 = extract<23:16>(v3334)
  t354 = extract<15:8>(v3334)
  t355 = (v3341 & 0x1ffffff)
  t356 = extract<31:0>(v3344)
  t357 = (v3438 & 0x1ffffff)
  t358 = extract<63:56>(v3081)
  t359 = extract<55:48>(v3081)
  t360 = extract<47:40>(v3081)
  t361 = extract<39:32>(v3081)
  t362 = extract<31:24>(v3081)
  t363 = extract<23:16>(v3081)
  t364 = extract<15:8>(v3081)
  t365 = (v3357 - v3471)
  t366 = extract<31:0>(v3521)
  t367 = (v3546 + extract<31:0>(v3492))
  t368 = extract<63:56>(v3492)
  t369 = extract<55:48>(v3492)
  t370 = extract<47:40>(v3492)
  t371 = extract<39:32>(v3492)
  t372 = extract<31:24>(v3492)
  t373 = extract<23:16>(v3492)
  t374 = extract<15:8>(v3492)
  t375 = extract<63:56>(v3656)
  t376 = extract<55:48>(v3656)
  t377 = extract<47:40>(v3656)
  t378 = extract<39:32>(v3656)
  t379 = extract<31:24>(v3656)
  t380 = extract<23:16>(v3656)
  t381 = extract<15:8>(v3656)
  t382 = (v3955 - v3962)
  t383 = (extract<31:0>(v3994) & extract<31:0>(v3891))
  t384 = extract<31:0>((0x20 + v3081))
  t385 = (v4062 & 0x1ffffff)
  t386 = (v4067 - v3286)
  t387 = (extract<31:0>(v4083) + zext<?>(v4077))
  t388 = (v4085 & 0x1ffffff)
  t389 = (v4110 - v3357)
  t390 = extract<31:0>(v3492)
  t391 = (extract<15:0>(v3492) + zext<?>(v4120))
  t392 = zext<?>(v4137)
  t393 = extract<63:56>(v4157)
  t394 = extract<55:48>(v4157)
  t395 = extract<47:40>(v4157)
  t396 = extract<39:32>(v4157)
  t397 = extract<31:24>(v4157)
  t398 = extract<23:16>(v4157)
  t399 = extract<15:8>(v4157)
  t400 = extract<63:56>(v4420)
  t401 = extract<55:48>(v4420)
  t402 = extract<47:40>(v4420)
  t403 = extract<39:32>(v4420)
  t404 = extract<31:24>(v4420)
  t405 = extract<23:16>(v4420)
  t406 = extract<15:8>(v4420)
  t407 = extract<63:56>(v4879)
  t408 = extract<55:48>(v4879)
  t409 = extract<47:40>(v4879)
  t410 = extract<39:32>(v4879)
  t411 = extract<31:24>(v4879)
  t412 = extract<23:16>(v4879)
  t413 = extract<15:8>(v4879)
  t414 = extract<63:56>(v4938)
  t415 = extract<55:48>(v4938)
  t416 = extract<47:40>(v4938)
  t417 = extract<39:32>(v4938)
  t418 = extract<31:24>(v4938)
  t419 = extract<23:16>(v4938)
  t420 = extract<15:8>(v4938)
  t421 = extract<63:56>(v4020)
  t422 = extract<55:48>(v4020)
  t423 = extract<47:40>(v4020)
  t424 = extract<39:32>(v4020)
  t425 = extract<31:24>(v3996)
  t426 = extract<23:16>(v3996)
  t427 = extract<15:8>(v3996)
  t428 = extract<63:56>(v5056)
  t429 = extract<55:48>(v5056)
  t430 = extract<47:40>(v5056)
  t431 = extract<39:32>(v5056)
  t432 = extract<63:56>(v5078)
  t433 = extract<55:48>(v5078)
  t434 = extract<47:40>(v5078)
  t435 = extract<39:32>(v5078)
  t436 = extract<31:24>(v5078)
  t437 = extract<23:16>(v5078)
  t438 = extract<15:8>(v5078)
  t439 = extract<31:0>((0x1 + v5099))
  t440 = (extract<31:0>(v5116) & v5126)
  t441 = extract<63:56>(v5149)
  t442 = extract<55:48>(v5149)
  t443 = extract<47:40>(v5149)
  t444 = extract<39:32>(v5149)
  t445 = extract<31:24>(v5149)
  t446 = extract<23:16>(v5149)
  t447 = extract<15:8>(v5149)
  t448 = extract<63:56>(v5168)
  t449 = extract<55:48>(v5168)
  t450 = extract<47:40>(v5168)
  t451 = extract<39:32>(v5168)
  t452 = extract<31:24>(v5168)
  t453 = extract<23:16>(v5168)
  t454 = extract<15:8>(v5168)
  t455 = extract<31:0>(v5234)
  t456 = (v5241 | extract<31:0>(v5225))
  t457 = (v5197 - v5204)
  t458 = (v5211 - v5204)
  t459 = (v5218 - v5286)
  t460 = ((extract<31:0>(v5284) + v5244) + zext<?>(v5295))
  t461 = (extract<31:0>(v5234) + extract<31:0>(v5225))
  t462 = (v5218 - v5211)
  t463 = ((v5310 + extract<31:0>(v5267)) + zext<?>(v5321))
  t464 = (v5327 - v5301)
  t465 = extract<63:56>(v5414)
  t466 = extract<55:48>(v5414)
  t467 = extract<47:40>(v5414)
  t468 = extract<39:32>(v5414)
  t469 = extract<31:24>(v5414)
  t470 = extract<23:16>(v5414)
  t471 = extract<15:8>(v5414)
  t472 = extract<63:56>(v5575)
  t473 = extract<55:48>(v5575)
  t474 = extract<47:40>(v5575)
  t475 = extract<39:32>(v5575)
  t476 = extract<31:24>(v5575)
  t477 = extract<23:16>(v5575)
  t478 = extract<15:8>(v5575)
  t479 = extract<31:0>(v5785)
  t480 = (v5793 & 0x1ffffff)
  t481 = extract<31:0>((v5785 + v5806))
  t482 = (v5808 & 0x1ffffff)
  t483 = extract<31:0>(v5821)
  t484 = (v5828 & 0x1ffffff)
  t485 = (v5798 - v5811)
  t486 = (extract<31:0>(v5858) + extract<31:0>(v5856))
  t487 = (extract<31:0>(v5821) + v5860)
  t488 = (0x1ffffff & v5869)
  t489 = (extract<31:0>(v5900) + extract<31:0>(v3492))
  t490 = (v5831 - v5878)
  t491 = extract<63:56>(v5931)
  t492 = extract<55:48>(v5931)
  t493 = extract<47:40>(v5931)
  t494 = extract<39:32>(v5931)
  t495 = extract<31:24>(v5931)
  t496 = extract<23:16>(v5931)
  t497 = extract<15:8>(v5931)
  t498 = extract<63:56>(v5946)
  t499 = extract<55:48>(v5946)
  t500 = extract<47:40>(v5946)
  t501 = extract<39:32>(v5946)
  t502 = extract<31:24>(v5946)
  t503 = extract<23:16>(v5946)
  t504 = extract<15:8>(v5946)
  t505 = extract<63:56>(v5959)
  t506 = extract<55:48>(v5959)
  t507 = extract<47:40>(v5959)
  t508 = extract<39:32>(v5959)
  t509 = extract<31:24>(v5959)
  t510 = extract<23:16>(v5959)
  t511 = extract<15:8>(v5959)
  t512 = extract<63:56>(v5972)
  t513 = extract<55:48>(v5972)
  t514 = extract<47:40>(v5972)
  t515 = extract<39:32>(v5972)
  t516 = extract<31:24>(v5972)
  t517 = extract<23:16>(v5972)
  t518 = extract<15:8>(v5972)
  t519 = extract<63:56>(v5505)
  t520 = extract<55:48>(v5505)
  t521 = extract<47:40>(v5505)
  t522 = extract<39:32>(v5505)
  t523 = extract<31:24>(v5505)
  t524 = extract<23:16>(v5505)
  t525 = extract<15:8>(v5505)
  t526 = extract<63:56>(v5529)
  t527 = extract<55:48>(v5529)
  t528 = extract<47:40>(v5529)
  t529 = extract<39:32>(v5529)
  t530 = extract<31:24>(v5529)
  t531 = extract<23:16>(v5529)
  t532 = extract<15:8>(v5529)
  t533 = extract<63:56>(v6007)
  t534 = extract<55:48>(v6007)
  t535 = extract<47:40>(v6007)
  t536 = extract<39:32>(v6007)
  t537 = extract<31:24>(v6007)
  t538 = extract<23:16>(v6007)
  t539 = extract<15:8>(v6007)
  t540 = extract<63:56>(v5635)
  t541 = extract<55:48>(v5635)
  t542 = extract<47:40>(v5635)
  t543 = extract<39:32>(v5635)
  t544 = extract<31:24>(v5635)
  t545 = extract<23:16>(v5635)
  t546 = extract<15:8>(v5635)
  t547 = (v5860 & 0x1ffffff)
  t548 = (extract<31:0>(v6058) & extract<31:0>(v5856))
  t549 = (v6060 | extract<31:0>(v6042))
  t550 = (v6068 + v5907)
  t551 = extract<63:56>(v6162)
  t552 = extract<55:48>(v6162)
  t553 = extract<47:40>(v6162)
  t554 = extract<39:32>(v6162)
  t555 = extract<31:24>(v6162)
  t556 = extract<23:16>(v6162)
  t557 = extract<15:8>(v6162)
  t558 = extract<63:56>(v6325)
  t559 = extract<55:48>(v6325)
  t560 = extract<47:40>(v6325)
  t561 = extract<39:32>(v6325)
  t562 = extract<31:24>(v6325)
  t563 = extract<23:16>(v6325)
  t564 = extract<15:8>(v6325)
  t565 = extract<63:56>(v6583)
  t566 = extract<55:48>(v6583)
  t567 = extract<47:40>(v6583)
  t568 = extract<39:32>(v6583)
  t569 = extract<31:24>(v6583)
  t570 = extract<23:16>(v6583)
  t571 = extract<15:8>(v6583)
  t572 = extract<63:56>(v6587)
  t573 = extract<55:48>(v6587)
  t574 = extract<47:40>(v6587)
  t575 = extract<39:32>(v6587)
  t576 = extract<31:24>(v6587)
  t577 = extract<23:16>(v6587)
  t578 = extract<15:8>(v6587)
  t579 = extract<63:56>(v6607)
  t580 = extract<55:48>(v6607)
  t581 = extract<47:40>(v6607)
  t582 = extract<39:32>(v6607)
  t583 = extract<31:24>(v6607)
  t584 = extract<23:16>(v6607)
  t585 = extract<15:8>(v6607)
  t586 = extract<63:56>(v6603)
  t587 = extract<55:48>(v6603)
  t588 = extract<47:40>(v6603)
  t589 = extract<39:32>(v6603)
  t590 = extract<31:24>(v6603)
  t591 = extract<23:16>(v6603)
  t592 = extract<15:8>(v6603)
  t593 = extract<63:56>(v6561)
  t594 = extract<55:48>(v6561)
  t595 = extract<47:40>(v6561)
  t596 = extract<39:32>(v6561)
  t597 = extract<31:24>(v6561)
  t598 = extract<23:16>(v6561)
  t599 = extract<15:8>(v6561)
  t600 = extract<63:56>(v6617)
  t601 = extract<55:48>(v6617)
  t602 = extract<47:40>(v6617)
  t603 = extract<39:32>(v6617)
  t604 = extract<31:24>(v6617)
  t605 = extract<23:16>(v6617)
  t606 = extract<15:8>(v6617)
  t607 = extract<63:56>(v6595)
  t608 = extract<55:48>(v6595)
  t609 = extract<47:40>(v6595)
  t610 = extract<39:32>(v6595)
  t611 = extract<31:24>(v6595)
  t612 = extract<23:16>(v6595)
  t613 = extract<15:8>(v6595)
  t614 = extract<63:56>(v6749)
  t615 = extract<55:48>(v6749)
  t616 = extract<47:40>(v6749)
  t617 = extract<39:32>(v6749)
  t618 = extract<31:24>(v6749)
  t619 = extract<23:16>(v6749)
  t620 = extract<15:8>(v6749)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800ab725: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18069f957: mov rbp, rsp
    rbp = v2770;

    // 0x18069f961: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18069f96c: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18069f975: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18069f981: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x18069f9be: mov r8, rsi
    r8 = v2884;

    // 0x18069f9c1: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x18069f9d0: mov rdx, rax
    rdx = v2890;

    // 0x18069f9ea: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x18069f9fa: mov r10, r8
    r10 = v2886;

    // 0x18069fa08: add rcx, rsi
    rcx = v2961;

    // 0x18069fa29: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x18069fa32: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x18069fa41: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x18069fa4d: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x18069fa6b: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2058;

    // 0x18069fa92: mov rsi, rdi
    rsi = v3085;

    // 0x18069fa95: mov r9, rdi
    r9 = v3085;

    // 0x18069fab3: or rcx, rsi
    rcx = v3100;

    // 0x18069fab9: mov rsi, r9
    rsi = v3109;

    // 0x18069fada: or rcx, rdx
    rcx = v3213;

    // 0x18069fb10: mov ecx, ebx
    rcx = t1;

    // 0x18069fb17: and ecx, eax
    rcx = t2;

    // 0x18069fb19: mov r12d, ecx
    r12 = t2;

    // 0x18069fb1f: mov edi, ebx
    rdi = t3;

    // 0x18069fb21: sub edi, esi
    rdi = t3;

    // 0x18069fb27: and edi, eax
    rdi = t4;

    // 0x18069fb29: mov rax, rbx
    rax = v3081;

    // 0x18069fb2c: shr rax, 0x19
    rax = t5;

    // 0x18069fb30: mov r10d, eax
    r10 = t6;

    // 0x18069fb33: mov rdx, rax
    rdx = v3334;

    // 0x18069fb3d: and r10d, r8d
    r10 = t7;

    // 0x18069fb40: mov rax, rsi
    rax = v3239;

    // 0x18069fb43: mov r9, rsi
    r9 = v3239;

    // 0x18069fb6d: add edx, esi
    rdx = t8;

    // 0x18069fb6f: mov r13d, edx
    r13 = t8;

    // 0x18069fb72: shl rdx, 0x19
    rdx = t9;

    // 0x18069fb76: or rdi, rdx
    rdi = t10;

    // 0x18069fb7b: and r13d, r8d
    r13 = t11;

    // 0x18069fb7e: mov r8, rbx
    r8 = v3081;

    // 0x18069fb88: shr r8, 0x32
    r8 = t12;

    // 0x18069fb95: seta cl
    rcx = t13;

    // 0x18069fba8: or r13d, ecx
    r13 = t14;

    // 0x18069fbc3: add r13d, r8d
    r13 = t15;

    // 0x18069fbcd: sub r13d, esi
    r13 = t15;

    // 0x18069fbd0: shl r13, 0x32
    r13 = t16;

    // 0x18069fbde: and rdi, rax
    rdi = t17;

    // 0x18069fbe1: or rdi, r13
    rdi = t18;

    // 0x18069fbee: mov rax, rdi
    rax = v3645;

    // 0x18069fbf1: mov r12, rdi
    r12 = v3645;

    // 0x18069fbf4: xor rax, rdx
    rax = t19;

    // 0x18069fbf7: imul rax, rdx
    rax = t20;

    // 0x18069fbfb: mov rcx, rax
    rcx = v3665;

    // 0x18069fbfe: shr rcx, 0x3c
    rcx = t21;

    // 0x18069fc02: mov r15, rax
    r15 = v3665;

    // 0x18069fc05: shr r15, 0x20
    r15 = t22;

    // 0x18069fc09: shr r15, cl
    r15 = t23;

    // 0x18069fc0c: xor r15, rax
    r15 = t24;

    // 0x18069fc19: xor rdi, rsi
    rdi = t25;

    // 0x18069fc1c: imul rdi, rsi
    rdi = t26;

    // 0x18069fc20: mov rcx, rdi
    rcx = v3710;

    // 0x18069fc23: shr rcx, 0x3c
    rcx = t27;

    // 0x18069fc27: mov rax, rdi
    rax = v3710;

    // 0x18069fc2a: shr rax, 0x20
    rax = t28;

    // 0x18069fc2e: shr rax, cl
    rax = t29;

    // 0x18069fc31: imul r15, rdx
    r15 = t30;

    // 0x18069fc35: xor rax, rdi
    rax = t31;

    // 0x18069fc38: imul rax, rsi
    rax = t32;

    // 0x18069fc3c: xor r15, rax
    r15 = t33;

    // 0x18069fc4b: xor rdx, r15
    rdx = t34;

    // 0x18069fc4e: setne cl
    rcx = t35;

    // 0x18069fc5f: mov rdi, r12
    rdi = v3656;

    // 0x18069fc62: xor rdi, rsi
    rdi = t36;

    // 0x18069fc65: imul rdi, rsi
    rdi = t37;

    // 0x18069fc69: mov rcx, rdi
    rcx = v3801;

    // 0x18069fc6c: shr rcx, 0x3c
    rcx = t38;

    // 0x18069fc70: mov r15, rdi
    r15 = v3801;

    // 0x18069fc73: shr r15, 0x20
    r15 = t39;

    // 0x18069fc77: shr r15, cl
    r15 = t40;

    // 0x18069fc7a: xor r15, rdi
    r15 = t41;

    // 0x18069fc7d: imul r15, rsi
    r15 = t42;

    // 0x18069fc81: xor r15, rax
    r15 = t43;

    // 0x18069fc90: xor rcx, r15
    rcx = t44;

    // 0x18069fc93: setne sil
    rsi = t45;

    // 0x18069fc9e: or rcx, rdx
    rcx = t46;

    // 0x18069fca1: sete r15b
    r15 = t47;

    // 0x18069fcaf: mov rsi, r12
    rsi = v3656;

    // 0x18069fcb9: xor rsi, rdx
    rsi = t48;

    // 0x18069fcbc: imul rsi, rdx
    rsi = t49;

    // 0x18069fcc0: mov rcx, rsi
    rcx = v3915;

    // 0x18069fcc3: shr rcx, 0x3c
    rcx = t50;

    // 0x18069fcc7: mov rdi, rsi
    rdi = v3915;

    // 0x18069fcca: shr rdi, 0x20
    rdi = t51;

    // 0x18069fcce: shr rdi, cl
    rdi = t52;

    // 0x18069fcd1: xor rdi, rsi
    rdi = t53;

    // 0x18069fcd4: imul rdi, rdx
    rdi = t54;

    // 0x18069fcd8: xor rdi, rax
    rdi = t55;

    // 0x18069fcea: setne dl
    rdx = t56;

    // 0x18069fcf6: sete dl
    rdx = t57;

    // 0x18069fcf9: and edx, r15d
    rdx = t58;

    // 0x18069fcfc: mov r9, qword ptr [rbp - 0x40]
    r9 = v3252;

    // 0x18069fd08: imul rcx, rdx
    rcx = t59;

    // 0x18069fd0c: mov r15, rdx
    r15 = v3997;

    // 0x18069fd0f: sub r11, rcx
    r11 = t60;

    // 0x18069fd12: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2888;

    // 0x18069fd19: add r14, rcx
    r14 = t61;

    // 0x18069fd1c: mov r13, qword ptr [rbp - 0x38]
    r13 = v2886;

    // 0x18069fd24: add r14, r11
    r14 = v4040;

    // 0x18069fd27: lea esi, [rbx + 0x20]
    rsi = t62;

    // 0x18069fd2f: and esi, ebx
    rsi = t63;

    // 0x18069fd34: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3334;

    // 0x18069fd3b: adc ecx, 0
    rcx = t64;

    // 0x18069fd3e: mov edx, ecx
    rdx = t64;

    // 0x18069fd40: shl rcx, 0x19
    rcx = t65;

    // 0x18069fd44: or rsi, rcx
    rsi = t66;

    // 0x18069fd47: and edx, ebx
    rdx = t67;

    // 0x18069fd4c: mov ecx, r8d
    rcx = t68;

    // 0x18069fd4f: adc cx, 0
    rcx = t69;

    // 0x18069fd53: movzx ecx, cx
    rcx = t70;

    // 0x18069fd56: shl rcx, 0x32
    rcx = t71;

    // 0x18069fd64: and rsi, rdx
    rsi = t72;

    // 0x18069fd67: or rsi, rcx
    rsi = t73;

    // 0x18069fd86: mov r10, qword ptr [rbp - 0x50]
    r10 = v2831;

    // 0x18069fd9a: mov rsi, r9
    rsi = v4004;

    // 0x18069fda0: imul rsi, r15
    rsi = t74;

    // 0x18069fda4: add rdx, qword ptr [rbp - 0x70]
    rdx = t75;

    // 0x18069fda8: sub rdx, rdi
    rdx = t76;

    // 0x18069fdab: sub rdx, rsi
    rdx = t77;

    // 0x18069fdb1: add rcx, rsi
    rcx = t78;

    // 0x18069fdb8: add rcx, rdx
    rcx = v4255;

    // 0x18069fdbb: mov r9, qword ptr [rbp - 0x20]
    r9 = v3001;

    // 0x18069fdbf: mov rdx, r9
    rdx = v4275;

    // 0x18069fdc2: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3239;

    // 0x18069fdc6: sub rdx, rsi
    rdx = v4277;

    // 0x18069fdd1: add rdx, rsi
    rdx = v4279;

    // 0x18069fdec: mov rsi, r12
    rsi = v3656;

    // 0x18069fdef: xor rsi, rdx
    rsi = t79;

    // 0x18069fdf2: imul rsi, rdx
    rsi = t80;

    // 0x18069fdf6: mov rcx, rsi
    rcx = v4336;

    // 0x18069fdf9: shr rcx, 0x3c
    rcx = t81;

    // 0x18069fdfd: mov rdi, rsi
    rdi = v4336;

    // 0x18069fe00: shr rdi, 0x20
    rdi = t82;

    // 0x18069fe04: shr rdi, cl
    rdi = t83;

    // 0x18069fe07: xor rdi, rsi
    rdi = t84;

    // 0x18069fe0a: mov r8, rdi
    r8 = v4365;

    // 0x18069fe17: mov rdi, r9
    rdi = v4275;

    // 0x18069fe1a: mov r12, r9
    r12 = v4275;

    // 0x18069fe1d: xor rdi, rsi
    rdi = v4374;

    // 0x18069fe24: mov rcx, rdi
    rcx = v4387;

    // 0x18069fe2b: mov r9, rdi
    r9 = v4387;

    // 0x18069fe35: imul r8, rdx
    r8 = t85;

    // 0x18069fe39: xor r8, rax
    r8 = t86;

    // 0x18069fe54: mov rsi, r12
    rsi = v4378;

    // 0x18069fe57: xor rsi, rdx
    rsi = v4449;

    // 0x18069fe5e: mov rcx, rsi
    rcx = v4460;

    // 0x18069fe65: mov rax, rsi
    rax = v4460;

    // 0x18069fe83: mov rsi, r12
    rsi = v4378;

    // 0x18069fe86: xor rsi, rdx
    rsi = v4507;

    // 0x18069fe8d: mov rcx, rsi
    rcx = v4518;

    // 0x18069fe94: mov rdi, rsi
    rdi = v4518;

    // 0x18069fecc: add rbx, r8
    rbx = t87;

    // 0x18069fecf: imul rbx, r15
    rbx = t88;

    // 0x18069fed6: mov r11, r10
    r11 = v4190;

    // 0x18069fee6: sub r14, rbx
    r14 = t89;

    // 0x18069feed: mov r9, rsi
    r9 = v4601;

    // 0x18069ff04: mov rdi, r12
    rdi = v4378;

    // 0x18069ff07: xor rdi, rsi
    rdi = v4644;

    // 0x18069ff0e: mov rcx, rdi
    rcx = v4655;

    // 0x18069ff15: mov r8, rdi
    r8 = v4655;

    // 0x18069ff26: mov rsi, r13
    rsi = v4048;

    // 0x18069ff41: mov r10, rdx
    r10 = v4728;

    // 0x18069ff52: mov rdi, r12
    rdi = v4378;

    // 0x18069ff55: xor rdi, rsi
    rdi = v4734;

    // 0x18069ff5c: mov rcx, rdi
    rcx = v4745;

    // 0x18069ff63: mov r8, rdi
    r8 = v4745;

    // 0x18069ff7e: mov rax, r8
    rax = v4792;

    // 0x18069ff81: sub rax, rbx
    rax = t90;

    // 0x18069ff84: sub rax, r14
    rax = v4812;

    // 0x18069ff91: add rcx, rax
    rcx = t91;

    // 0x18069ff94: add rbx, qword ptr [rbp - 0x98]
    rbx = t92;

    // 0x18069ff9b: add rbx, r14
    rbx = v4838;

    // 0x18069ffa8: add rax, rbx
    rax = t93;

    // 0x18069ffb3: add rax, rcx
    rax = v4856;

    // 0x18069ffbd: mov rax, qword ptr [rbp - 0x58]
    rax = v3979;

    // 0x18069ffc1: or rax, qword ptr [rbp - 0x18]
    rax = t94;

    // 0x18069ffc5: mov rdx, r10
    rdx = v4774;

    // 0x18069ffc8: or rdx, r9
    rdx = v4622;

    // 0x18069ffcb: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3777;

    // 0x18069ffcf: or rcx, rdx
    rcx = v4916;

    // 0x18069ffd2: mov rdi, rdx
    rdi = v4909;

    // 0x18069ffd9: or rax, rcx
    rax = t95;

    // 0x18069ffdc: mov rcx, rax
    rcx = v4938;

    // 0x18069ffed: mov rdx, r11
    rdx = v4599;

    // 0x1806a000e: imul rax, rcx
    rax = t96;

    // 0x1806a001a: mov rdx, r12
    rdx = v4979;

    // 0x1806a002a: add rcx, rax
    rcx = t97;

    // 0x1806a002d: mov rsi, rcx
    rsi = v5021;

    // 0x1806a0030: mov r11, qword ptr [rbp - 0xe8]
    r11 = v2818;

    // 0x1806a0037: mov rax, r11
    rax = v5031;

    // 0x1806a003a: sub rax, rdx
    rax = t98;

    // 0x1806a0041: mov rcx, r15
    rcx = v4020;

    // 0x1806a0044: or rcx, rdi
    rcx = v5054;

    // 0x1806a004e: imul rax, rcx
    rax = t99;

    // 0x1806a0052: add rax, rdx
    rax = t100;

    // 0x1806a0063: imul rbx, qword ptr [rbp - 0x88]
    rbx = t101;

    // 0x1806a006b: mov rax, rbx
    rax = v5099;

    // 0x1806a006e: or rax, r11
    rax = t102;

    // 0x1806a0071: lea rcx, [rbx + r11]
    rcx = t103;

    // 0x1806a0075: mov rdi, rcx
    rdi = v5112;

    // 0x1806a0078: sub rcx, rax
    rcx = t104;

    // 0x1806a007b: mov r10, rcx
    r10 = v5116;

    // 0x1806a007e: lea eax, [rbx + 1]
    rax = t105;

    // 0x1806a0081: lea r14, [rax + rcx]
    r14 = t106;

    // 0x1806a0085: and ecx, eax
    rcx = t107;

    // 0x1806a0087: mov rdx, r14
    rdx = v5129;

    // 0x1806a008a: sub r14, rcx
    r14 = t108;

    // 0x1806a008d: imul rsi, qword ptr [rbp - 0x70]
    rsi = t109;

    // 0x1806a0099: mov rax, qword ptr [rbp - 0x10]
    rax = v3016;

    // 0x1806a009d: mov r13, qword ptr [rbp - 0xe0]
    r13 = v3085;

    // 0x1806a00a4: sub rax, r13
    rax = v5164;

    // 0x1806a00ab: mov rsi, r15
    rsi = v4020;

    // 0x1806a00ae: imul rsi, rax
    rsi = t110;

    // 0x1806a00bc: mov r9, rbx
    r9 = v5099;

    // 0x1806a00bf: and r9, r15
    r9 = t111;

    // 0x1806a00c2: and rdi, r15
    rdi = t112;

    // 0x1806a00c5: and r10, r15
    r10 = t113;

    // 0x1806a00c8: and rdx, r15
    rdx = t114;

    // 0x1806a00cb: shr r11, 0x23
    r11 = t115;

    // 0x1806a00cf: mov r8, rbx
    r8 = v5099;

    // 0x1806a00d2: shr r8, 0x23
    r8 = t116;

    // 0x1806a00d6: mov eax, r8d
    rax = t117;

    // 0x1806a00d9: or eax, r11d
    rax = t118;

    // 0x1806a00e1: seta cl
    rcx = t119;

    // 0x1806a00ea: seta r9b
    r9 = t120;

    // 0x1806a00ee: and r14, r15
    r14 = t121;

    // 0x1806a00f4: adc r9d, eax
    r9 = t122;

    // 0x1806a00f7: add r8d, r11d
    r8 = t123;

    // 0x1806a00fd: adc r8d, ecx
    r8 = t124;

    // 0x1806a0100: sub r8d, r9d
    r8 = t125;

    // 0x1806a0103: shl r8, 0x23
    r8 = t126;

    // 0x1806a0107: sub r14, r13
    r14 = v5286;

    // 0x1806a010a: add r14, r8
    r14 = t127;

    // 0x1806a010d: sub r14, rsi
    r14 = t128;

    // 0x1806a0110: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5168;

    // 0x1806a0114: sub rcx, rsi
    rcx = t129;

    // 0x1806a0117: lea rax, [rsi + r13]
    rax = v5189;

    // 0x1806a0120: add rax, r14
    rax = v5386;

    // 0x1806a0123: sub rcx, r14
    rcx = v5378;

    // 0x1806a0126: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4774;

    // 0x1806a012e: add rcx, rax
    rcx = v5392;

    // 0x1806a013f: mov r10, qword ptr [rbp - 0x50]
    r10 = v2831;

    // 0x1806a0156: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3029;

    // 0x1806a015d: sub rdx, rcx
    rdx = t130;

    // 0x1806a0160: imul rdx, qword ptr [rbp - 0x78]
    rdx = t131;

    // 0x1806a0165: sub rbx, rcx
    rbx = t132;

    // 0x1806a0168: sub rbx, rdx
    rbx = t133;

    // 0x1806a016b: mov r8, qword ptr [rbp - 0x18]
    r8 = v4909;

    // 0x1806a0173: add rbx, rdx
    rbx = v5471;

    // 0x1806a0176: add rbx, rcx
    rbx = t134;

    // 0x1806a0183: imul rax, qword ptr [rbp - 0x58]
    rax = t135;

    // 0x1806a0192: add r11, rax
    r11 = t136;

    // 0x1806a0195: imul r11, qword ptr [rbp - 0x60]
    r11 = t137;

    // 0x1806a01b4: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3055;

    // 0x1806a01bb: xor rcx, rdx
    rcx = t138;

    // 0x1806a01be: mov rax, qword ptr [rbp - 0x68]
    rax = v3042;

    // 0x1806a01c2: sub rax, rcx
    rax = t139;

    // 0x1806a01c5: imul rax, qword ptr [rbp - 0xa0]
    rax = t140;

    // 0x1806a01cd: add rax, rcx
    rax = t141;

    // 0x1806a01dc: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2805;

    // 0x1806a01e0: sub rdx, rcx
    rdx = t142;

    // 0x1806a01eb: or r14, rdi
    r14 = v5617;

    // 0x1806a01ee: imul r14, rdx
    r14 = v5607;

    // 0x1806a01f2: add r14, rcx
    r14 = t143;

    // 0x1806a01f5: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3068;

    // 0x1806a01fc: sub r10, r13
    r10 = v5643;

    // 0x1806a0203: add r10, r13
    r10 = v5166;

    // 0x1806a0210: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3656;

    // 0x1806a0217: mov rsi, r8
    rsi = v5667;

    // 0x1806a021a: xor rsi, rax
    rsi = t144;

    // 0x1806a021d: imul rsi, rax
    rsi = t145;

    // 0x1806a0221: mov rcx, rsi
    rcx = v5678;

    // 0x1806a0224: shr rcx, 0x3c
    rcx = t146;

    // 0x1806a0228: mov rdx, rsi
    rdx = v5678;

    // 0x1806a022b: shr rdx, 0x20
    rdx = t147;

    // 0x1806a022f: shr rdx, cl
    rdx = t148;

    // 0x1806a0232: xor rdx, rsi
    rdx = t149;

    // 0x1806a023f: xor r8, rsi
    r8 = t150;

    // 0x1806a0242: imul r8, rsi
    r8 = t151;

    // 0x1806a0246: mov rcx, r8
    rcx = v5723;

    // 0x1806a0249: shr rcx, 0x3c
    rcx = t152;

    // 0x1806a024d: mov rdi, r8
    rdi = v5723;

    // 0x1806a0250: shr rdi, 0x20
    rdi = t153;

    // 0x1806a0254: shr rdi, cl
    rdi = t154;

    // 0x1806a0257: imul rdx, rax
    rdx = t155;

    // 0x1806a025b: xor rdi, r8
    rdi = t156;

    // 0x1806a025e: imul rdi, rsi
    rdi = t157;

    // 0x1806a0262: xor rdi, rdx
    rdi = t158;

    // 0x1806a026f: xor rax, rdi
    rax = t159;

    // 0x1806a027c: add rdi, rax
    rdi = t160;

    // 0x1806a027f: mov edx, edi
    rdx = t161;

    // 0x1806a0286: and edx, eax
    rdx = t162;

    // 0x1806a0288: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3081;

    // 0x1806a028f: lea ecx, [rdi + r13]
    rcx = t163;

    // 0x1806a0293: and ecx, eax
    rcx = t164;

    // 0x1806a0295: mov rsi, rdi
    rsi = v5785;

    // 0x1806a0298: shr rsi, 0x19
    rsi = t165;

    // 0x1806a029c: mov r8d, esi
    r8 = t166;

    // 0x1806a029f: and r8d, eax
    r8 = t167;

    // 0x1806a02ac: seta al
    rax = t168;

    // 0x1806a02af: mov r9, qword ptr [rbp - 0x90]
    r9 = v3334;

    // 0x1806a02b6: add r9d, eax
    r9 = t169;

    // 0x1806a02b9: add esi, r9d
    rsi = t170;

    // 0x1806a02bc: and r15d, esi
    r15 = t171;

    // 0x1806a02bf: shl rsi, 0x19
    rsi = t172;

    // 0x1806a02c3: or rcx, rsi
    rcx = t173;

    // 0x1806a02c6: shr rdi, 0x32
    rdi = t174;

    // 0x1806a02ca: add edi, dword ptr [rbp - 0xd8]
    rdi = t175;

    // 0x1806a02d5: mov r15, qword ptr [rbp - 0xb0]
    r15 = v4879;

    // 0x1806a02dc: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x1806a02e7: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5149;

    // 0x1806a02f3: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5078;

    // 0x1806a02fc: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5414;

    // 0x1806a0315: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5575;

    // 0x1806a0331: seta dl
    rdx = t176;

    // 0x1806a033d: sete sil
    rsi = t177;

    // 0x1806a0341: and esi, eax
    rsi = t178;

    // 0x1806a0343: or esi, edx
    rsi = t179;

    // 0x1806a0345: add esi, edi
    rsi = t180;

    // 0x1806a0351: and rcx, rax
    rcx = t181;

    // 0x1806a0354: shl rsi, 0x32
    rsi = t182;

    // 0x1806a0358: or rcx, rsi
    rcx = t183;

    // 0x1806a0365: imul rax, rcx
    rax = t184;

    // 0x1806a0369: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4157;

    // 0x1806a036d: sub rax, rcx
    rax = t185;

    // 0x1806a0370: mov r11, qword ptr [rbp - 0x78]
    r11 = v4020;

    // 0x1806a0374: imul rax, r11
    rax = t186;

    // 0x1806a0378: mov rdx, r13
    rdx = v5806;

    // 0x1806a037b: sub rdx, rcx
    rdx = t187;

    // 0x1806a037e: add rcx, rax
    rcx = t188;

    // 0x1806a0381: sub rdx, rax
    rdx = t189;

    // 0x1806a0384: mov rax, qword ptr [rbp - 0x18]
    rax = v4909;

    // 0x1806a038c: add rdx, rcx
    rdx = v6140;

    // 0x1806a039c: add rax, qword ptr [rbp - 0x80]
    rax = v3239;

    // 0x1806a03a8: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2792;

    // 0x1806a03af: mov rax, rdi
    rax = v6204;

    // 0x1806a03c3: mov rdx, rax
    rdx = v6208;

    // 0x1806a03c6: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4420;

    // 0x1806a03cd: sub rdx, r9
    rdx = t190;

    // 0x1806a03d0: mov r8, qword ptr [rbp - 0x100]
    r8 = v2931;

    // 0x1806a03e7: add rsi, rdx
    rsi = t191;

    // 0x1806a03ea: mov r10, qword ptr [rbp - 0x28]
    r10 = v4601;

    // 0x1806a03f2: sub rdx, rsi
    rdx = v6229;

    // 0x1806a03ff: add rcx, rdx
    rcx = t192;

    // 0x1806a0402: mov rdx, r9
    rdx = v6227;

    // 0x1806a0405: add rdx, rdi
    rdx = t193;

    // 0x1806a0408: add rdx, rsi
    rdx = v6291;

    // 0x1806a040b: mov rsi, rdx
    rsi = v6299;

    // 0x1806a0418: add rdx, rsi
    rdx = t194;

    // 0x1806a041b: mov r9, qword ptr [rbp - 0x20]
    r9 = v4774;

    // 0x1806a0423: add rdx, rcx
    rdx = v6311;

    // 0x1806a0452: add rdx, rcx
    rdx = v6372;

    // 0x1806a0492: imul rax, r11
    rax = t195;

    // 0x1806a04a0: imul rcx, r11
    rcx = t196;

    // 0x1806a04ae: add rdx, rcx
    rdx = t197;

    // 0x1806a04b5: sub rcx, rdx
    rcx = v6453;

    // 0x1806a04c2: add rsi, rcx
    rsi = t198;

    // 0x1806a04c9: add rax, r8
    rax = t199;

    // 0x1806a04cc: add rax, rdx
    rax = v6493;

    // 0x1806a04cf: add rax, rsi
    rax = v6501;

    // 0x1806a04d2: add rax, r15
    rax = t200;

    // 0x1806a04df: add rcx, rax
    rcx = t201;

    // 0x1806a04e9: pop rbp
    rbp = v2057;

    // 0x18040c5ee: mov rsp, r12
    rsp = v5933;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5946;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5959;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5972;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5505;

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
    r9 = v6007;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v5635;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v5657;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6162;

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
    rax = v6185;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180110e58: mov rbx, r9
    rbx = v6589;

    // 0x180110e5b: mov r15, r8
    r15 = v6567;

    // 0x180110e5e: mov r12, rdx
    r12 = v6577;

    // 0x180110e61: mov r8, rcx
    r8 = v6575;

    // 0x180110e64: mov rsi, qword ptr [rsp + 0xb8]
    rsi = v4157;

    // 0x180110e6c: mov rbp, qword ptr [rsp + 0xb0]
    rbp = v4304;

    // 0x180110e74: movabs rax, 0x94d049bb133111eb
    rax = 0x94d049bb133111eb;

    // 0x180110e7e: imul r9, rax
    r9 = t202;

    // 0x180110e82: mov rdx, r9
    rdx = v6757;

    // 0x180110e85: shr rdx, 0x20
    rdx = t203;

    // 0x180110e89: mov rcx, r9
    rcx = v6757;

    // 0x180110e8c: shr rcx, 0x3c
    rcx = t204;

    // 0x180110e90: shr rdx, cl
    rdx = t205;

    // 0x180110e9c: xor r9, rdx
    r9 = t206;

    // 0x180110e9f: imul r9, rax
    r9 = t207;

    // 0x180110ea3: xor r9, rbx
    r9 = t208;

    // 0x180110eb0: movabs r10, 0xbe3fc6e1fbf7a205
    r10 = 0xbe3fc6e1fbf7a205;

    // 0x180110fa8: imul rdx, r9
    rdx = t209;

    // 0x180110fac: xor rbx, r10
    rbx = t210;

    // 0x180110faf: xor rbx, rdx
    rbx = t211;

    // 0x180110fb2: imul rcx, r9
    rcx = t212;

    // 0x180110fbd: sub rdi, rcx
    rdi = t213;

    // 0x180110fc0: mov r14, rsi
    r14 = v6751;

    // 0x180110fc3: lea rdx, [r14 + 8]
    rdx = t214;

    // 0x180110fc7: mov rcx, rbx
    rcx = v6861;

    // 0x180110fca: call rdi
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t215;
    *(uint8_t*)0x7fff001fee4e = t216;
    *(uint8_t*)0x7fff001fee4d = t217;
    *(uint8_t*)0x7fff001fee4c = t218;
    *(uint8_t*)0x7fff001fee4b = t219;
    *(uint8_t*)0x7fff001fee4a = t220;
    *(uint8_t*)0x7fff001fee49 = t221;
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
    *(uint8_t*)0x7fff001fee7f = t222;
    *(uint8_t*)0x7fff001fee7e = t223;
    *(uint8_t*)0x7fff001fee7d = t224;
    *(uint8_t*)0x7fff001fee7c = t225;
    *(uint8_t*)0x7fff001fee7b = t226;
    *(uint8_t*)0x7fff001fee7a = t227;
    *(uint8_t*)0x7fff001fee79 = t228;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t229;
    *(uint8_t*)0x7fff001fee26 = t230;
    *(uint8_t*)0x7fff001fee25 = t231;
    *(uint8_t*)0x7fff001fee24 = t232;
    *(uint8_t*)0x7fff001fee23 = t233;
    *(uint8_t*)0x7fff001fee22 = t234;
    *(uint8_t*)0x7fff001fee21 = t235;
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
    *(uint8_t*)0x7fff001feebf = t236;
    *(uint8_t*)0x7fff001feebe = t237;
    *(uint8_t*)0x7fff001feebd = t238;
    *(uint8_t*)0x7fff001feebc = t239;
    *(uint8_t*)0x7fff001feebb = t240;
    *(uint8_t*)0x7fff001feeba = t241;
    *(uint8_t*)0x7fff001feeb9 = t242;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t243;
    *(uint8_t*)0x7fff001feec6 = t244;
    *(uint8_t*)0x7fff001feec5 = t245;
    *(uint8_t*)0x7fff001feec4 = t246;
    *(uint8_t*)0x7fff001feec3 = t247;
    *(uint8_t*)0x7fff001feec2 = t248;
    *(uint8_t*)0x7fff001feec1 = t249;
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
    *(uint8_t*)0x7fff001feee7 = t250;
    *(uint8_t*)0x7fff001feee6 = t251;
    *(uint8_t*)0x7fff001feee5 = t252;
    *(uint8_t*)0x7fff001feee4 = t253;
    *(uint8_t*)0x7fff001feee3 = t254;
    *(uint8_t*)0x7fff001feee2 = t255;
    *(uint8_t*)0x7fff001feee1 = t256;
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
    *(uint8_t*)0x7fff001feeff = t257;
    *(uint8_t*)0x7fff001feefe = t258;
    *(uint8_t*)0x7fff001feefd = t259;
    *(uint8_t*)0x7fff001feefc = t260;
    *(uint8_t*)0x7fff001feefb = t261;
    *(uint8_t*)0x7fff001feefa = t262;
    *(uint8_t*)0x7fff001feef9 = t263;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t264;
    *(uint8_t*)0x7fff001fef0e = t265;
    *(uint8_t*)0x7fff001fef0d = t266;
    *(uint8_t*)0x7fff001fef0c = t267;
    *(uint8_t*)0x7fff001fef0b = t268;
    *(uint8_t*)0x7fff001fef0a = t269;
    *(uint8_t*)0x7fff001fef09 = t270;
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
    *(uint8_t*)0x7fff001fef37 = t271;
    *(uint8_t*)0x7fff001fef36 = t272;
    *(uint8_t*)0x7fff001fef35 = t273;
    *(uint8_t*)0x7fff001fef34 = t274;
    *(uint8_t*)0x7fff001fef33 = t275;
    *(uint8_t*)0x7fff001fef32 = t276;
    *(uint8_t*)0x7fff001fef31 = t277;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t278;
    *(uint8_t*)0x7fff001fef66 = t279;
    *(uint8_t*)0x7fff001fef65 = t280;
    *(uint8_t*)0x7fff001fef64 = t281;
    *(uint8_t*)0x7fff001fef63 = t282;
    *(uint8_t*)0x7fff001fef62 = t283;
    *(uint8_t*)0x7fff001fef61 = t284;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t285;
    *(uint8_t*)0x7fff001fef7e = t286;
    *(uint8_t*)0x7fff001fef7d = t287;
    *(uint8_t*)0x7fff001fef7c = t288;
    *(uint8_t*)0x7fff001fef7b = t289;
    *(uint8_t*)0x7fff001fef7a = t290;
    *(uint8_t*)0x7fff001fef79 = t291;
    *(uint64_t*)0x7fff001fef78 = v2053;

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
    *(uint8_t*)0x7fff001fefbf = t292;
    *(uint8_t*)0x7fff001fefbe = t293;
    *(uint8_t*)0x7fff001fefbd = t294;
    *(uint8_t*)0x7fff001fefbc = t295;
    *(uint8_t*)0x7fff001fefbb = t296;
    *(uint8_t*)0x7fff001fefba = t297;
    *(uint8_t*)0x7fff001fefb9 = t298;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a66f6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800ab736: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800ab747: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18069f956: push rbp
    *(uint8_t*)0x7fff001fee37 = t292;
    *(uint8_t*)0x7fff001fee36 = t293;
    *(uint8_t*)0x7fff001fee35 = t294;
    *(uint8_t*)0x7fff001fee34 = t295;
    *(uint8_t*)0x7fff001fee33 = t296;
    *(uint8_t*)0x7fff001fee32 = t297;
    *(uint8_t*)0x7fff001fee31 = t298;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18069f965: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x39;
    *(uint8_t*)0x7fff001fed9e = 0xec;
    *(uint8_t*)0x7fff001fed9d = 0x1c;
    *(uint8_t*)0x7fff001fed9c = 0x27;
    *(uint8_t*)0x7fff001fed9b = 0x15;
    *(uint8_t*)0x7fff001fed9a = 0x6;
    *(uint8_t*)0x7fff001fed99 = 0x9f;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x18069f971: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t299;
    *(uint8_t*)0x7fff001fedc6 = t300;
    *(uint8_t*)0x7fff001fedc5 = t301;
    *(uint8_t*)0x7fff001fedc4 = t302;
    *(uint8_t*)0x7fff001fedc3 = t303;
    *(uint8_t*)0x7fff001fedc2 = t304;
    *(uint8_t*)0x7fff001fedc1 = t305;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x18069f97a: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t306;
    *(uint8_t*)0x7fff001fed4e = t307;
    *(uint8_t*)0x7fff001fed4d = t308;
    *(uint8_t*)0x7fff001fed4c = t309;
    *(uint8_t*)0x7fff001fed4b = t310;
    *(uint8_t*)0x7fff001fed4a = t311;
    *(uint8_t*)0x7fff001fed49 = t312;
    *(uint64_t*)0x7fff001fed48 = v2818;

    // 0x18069f9a0: cmp r15, rax
    *(bytes<0>*)<sym> = 0x8969ec3bd5140b73;

    // 0x18069f9a3: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x18069f9b3: cmp r15, rax
    *(bytes<0>*)<sym> = 0x8969ec3bd5140b74;

    // 0x18069f9b6: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x2b;
    *(uint8_t*)0x7fff001fede6 = 0x50;
    *(uint8_t*)0x7fff001fede5 = 0x18;
    *(uint8_t*)0x7fff001fede4 = 0x65;
    *(uint8_t*)0x7fff001fede3 = 0x35;
    *(uint8_t*)0x7fff001fede2 = 0x9e;
    *(uint8_t*)0x7fff001fede1 = 0xa0;
    *(uint64_t*)0x7fff001fede0 = v2831;

    // 0x18069f9d6: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2894;

    // 0x18069f9ef: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x7f;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xb6;
    *(uint64_t*)0x7fff001fed30 = v2931;

    // 0x18069f9fd: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2886;

    // 0x18069fa04: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v2888;

    // 0x18069fa15: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x18069fa25: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3001;

    // 0x18069fa2e: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t313;
    *(uint8_t*)0x7fff001fee26 = t314;
    *(uint8_t*)0x7fff001fee25 = t315;
    *(uint8_t*)0x7fff001fee24 = t316;
    *(uint8_t*)0x7fff001fee23 = t317;
    *(uint8_t*)0x7fff001fee22 = t318;
    *(uint8_t*)0x7fff001fee21 = t319;
    *(uint64_t*)0x7fff001fee20 = v3016;

    // 0x18069fa3a: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t320;
    *(uint8_t*)0x7fff001fedae = t321;
    *(uint8_t*)0x7fff001fedad = t322;
    *(uint8_t*)0x7fff001fedac = t323;
    *(uint8_t*)0x7fff001fedab = t324;
    *(uint8_t*)0x7fff001fedaa = t325;
    *(uint8_t*)0x7fff001feda9 = t326;
    *(uint64_t*)0x7fff001feda8 = v3029;

    // 0x18069fa49: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t327;
    *(uint8_t*)0x7fff001fedce = t328;
    *(uint8_t*)0x7fff001fedcd = t329;
    *(uint8_t*)0x7fff001fedcc = t330;
    *(uint8_t*)0x7fff001fedcb = t331;
    *(uint8_t*)0x7fff001fedca = t332;
    *(uint8_t*)0x7fff001fedc9 = t333;
    *(uint64_t*)0x7fff001fedc8 = v3042;

    // 0x18069fa55: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t334;
    *(uint8_t*)0x7fff001fed46 = t335;
    *(uint8_t*)0x7fff001fed45 = t336;
    *(uint8_t*)0x7fff001fed44 = t337;
    *(uint8_t*)0x7fff001fed43 = t338;
    *(uint8_t*)0x7fff001fed42 = t339;
    *(uint8_t*)0x7fff001fed41 = t340;
    *(uint64_t*)0x7fff001fed40 = v3055;

    // 0x18069fa64: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v3068;

    // 0x18069fa98: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3085;

    // 0x18069faa8: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x8;

    // 0x18069fac0: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069faff: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3252;

    // 0x18069fb10: mov ecx, ebx
    *(bytes<0>*)<sym> = t341;

    // 0x18069fb17: and ecx, eax
    *(bytes<0>*)<sym> = t342;

    // 0x18069fb1c: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = t343;
    *(uint8_t*)0x7fff001fedea = t344;
    *(uint8_t*)0x7fff001fede9 = t345;
    *(uint32_t*)0x7fff001fede8 = v3286;

    // 0x18069fb1f: mov edi, ebx
    *(bytes<0>*)<sym> = t341;

    // 0x18069fb27: and edi, eax
    *(bytes<0>*)<sym> = t346;

    // 0x18069fb30: mov r10d, eax
    *(bytes<0>*)<sym> = t347;

    // 0x18069fb36: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t348;
    *(uint8_t*)0x7fff001feda6 = t349;
    *(uint8_t*)0x7fff001feda5 = t350;
    *(uint8_t*)0x7fff001feda4 = t351;
    *(uint8_t*)0x7fff001feda3 = t352;
    *(uint8_t*)0x7fff001feda2 = t353;
    *(uint8_t*)0x7fff001feda1 = t354;
    *(uint64_t*)0x7fff001feda0 = v3334;

    // 0x18069fb3d: and r10d, r8d
    *(bytes<0>*)<sym> = t355;

    // 0x18069fb46: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3239;

    // 0x18069fb51: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069fb5b: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069fb6d: add edx, esi
    *(bytes<0>*)<sym> = t356;

    // 0x18069fb7b: and r13d, r8d
    *(bytes<0>*)<sym> = t357;

    // 0x18069fb81: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t358;
    *(uint8_t*)0x7fff001fed6e = t359;
    *(uint8_t*)0x7fff001fed6d = t360;
    *(uint8_t*)0x7fff001fed6c = t361;
    *(uint8_t*)0x7fff001fed6b = t362;
    *(uint8_t*)0x7fff001fed6a = t363;
    *(uint8_t*)0x7fff001fed69 = t364;
    *(uint64_t*)0x7fff001fed68 = v3081;

    // 0x18069fb92: cmp r10d, r13d
    *(bytes<0>*)<sym> = t365;

    // 0x18069fb9b: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069fba8: or r13d, ecx
    *(bytes<0>*)<sym> = t366;

    // 0x18069fbaf: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18069fbc3: add r13d, r8d
    *(bytes<0>*)<sym> = t367;

    // 0x18069fbc6: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t368;
    *(uint8_t*)0x7fff001fed5e = t369;
    *(uint8_t*)0x7fff001fed5d = t370;
    *(uint8_t*)0x7fff001fed5c = t371;
    *(uint8_t*)0x7fff001fed5b = t372;
    *(uint8_t*)0x7fff001fed5a = t373;
    *(uint8_t*)0x7fff001fed59 = t374;
    *(uint64_t*)0x7fff001fed58 = v3492;

    // 0x18069fc51: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3777;

    // 0x18069fc97: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3864;

    // 0x18069fcb2: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = t375;
    *(uint8_t*)0x7fff001fed7e = t376;
    *(uint8_t*)0x7fff001fed7d = t377;
    *(uint8_t*)0x7fff001fed7c = t378;
    *(uint8_t*)0x7fff001fed7b = t379;
    *(uint8_t*)0x7fff001fed7a = t380;
    *(uint8_t*)0x7fff001fed79 = t381;
    *(uint64_t*)0x7fff001fed78 = v3656;

    // 0x18069fce7: cmp rdi, rcx
    *(bytes<0>*)<sym> = t382;

    // 0x18069fced: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3979;

    // 0x18069fcf9: and edx, r15d
    *(bytes<0>*)<sym> = t383;

    // 0x18069fd27: lea esi, [rbx + 0x20]
    *(bytes<0>*)<sym> = t384;

    // 0x18069fd2f: and esi, ebx
    *(bytes<0>*)<sym> = t385;

    // 0x18069fd31: cmp esi, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t386;

    // 0x18069fd3b: adc ecx, 0
    *(bytes<0>*)<sym> = t387;

    // 0x18069fd47: and edx, ebx
    *(bytes<0>*)<sym> = t388;

    // 0x18069fd49: cmp edx, r10d
    *(bytes<0>*)<sym> = t389;

    // 0x18069fd4c: mov ecx, r8d
    *(bytes<0>*)<sym> = t390;

    // 0x18069fd53: movzx ecx, cx
    *(bytes<0>*)<sym> = t391;
    *(bytes<0>*)<sym> = t392;

    // 0x18069fd6a: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t393;
    *(uint8_t*)0x7fff001fedee = t394;
    *(uint8_t*)0x7fff001feded = t395;
    *(uint8_t*)0x7fff001fedec = t396;
    *(uint8_t*)0x7fff001fedeb = t397;
    *(uint8_t*)0x7fff001fedea = t398;
    *(uint8_t*)0x7fff001fede9 = t399;
    *(uint64_t*)0x7fff001fede8 = v4157;

    // 0x18069fd78: mov qword ptr [rcx + r14], rsi
    *(uint8_t*)0x7fff001ff02f = t393;
    *(uint8_t*)0x7fff001ff02e = t394;
    *(uint8_t*)0x7fff001ff02d = t395;
    *(uint8_t*)0x7fff001ff02c = t396;
    *(uint8_t*)0x7fff001ff02b = t397;
    *(uint8_t*)0x7fff001ff02a = t398;
    *(uint8_t*)0x7fff001ff029 = t399;
    *(uint64_t*)0x7fff001ff028 = v4157;

    // 0x18069fdc9: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4281;

    // 0x18069fdde: mov qword ptr [rsi + rcx], rdx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v4304;

    // 0x18069fe3c: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t400;
    *(uint8_t*)0x7fff001fed76 = t401;
    *(uint8_t*)0x7fff001fed75 = t402;
    *(uint8_t*)0x7fff001fed74 = t403;
    *(uint8_t*)0x7fff001fed73 = t404;
    *(uint8_t*)0x7fff001fed72 = t405;
    *(uint8_t*)0x7fff001fed71 = t406;
    *(uint64_t*)0x7fff001fed70 = v4420;

    // 0x18069fef0: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4601;

    // 0x18069ff3b: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc11ace9f141146c7;

    // 0x18069ff7a: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0xa0;
    *(uint8_t*)0x7fff001fedfe = 0xf;
    *(uint8_t*)0x7fff001fedfd = 0xa1;
    *(uint8_t*)0x7fff001fedfc = 0x44;
    *(uint8_t*)0x7fff001fedfb = 0xb4;
    *(uint8_t*)0x7fff001fedfa = 0x9a;
    *(uint8_t*)0x7fff001fedf9 = 0xcc;
    *(uint64_t*)0x7fff001fedf8 = v4792;

    // 0x18069ffab: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4774;

    // 0x18069ffb6: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t407;
    *(uint8_t*)0x7fff001fed86 = t408;
    *(uint8_t*)0x7fff001fed85 = t409;
    *(uint8_t*)0x7fff001fed84 = t410;
    *(uint8_t*)0x7fff001fed83 = t411;
    *(uint8_t*)0x7fff001fed82 = t412;
    *(uint8_t*)0x7fff001fed81 = t413;
    *(uint64_t*)0x7fff001fed80 = v4879;

    // 0x18069ffd5: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4909;

    // 0x18069ffdf: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t414;
    *(uint8_t*)0x7fff001fedde = t415;
    *(uint8_t*)0x7fff001feddd = t416;
    *(uint8_t*)0x7fff001feddc = t417;
    *(uint8_t*)0x7fff001feddb = t418;
    *(uint8_t*)0x7fff001fedda = t419;
    *(uint8_t*)0x7fff001fedd9 = t420;
    *(uint64_t*)0x7fff001fedd8 = v4938;

    // 0x1806a003d: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = t421;
    *(uint8_t*)0x7fff001fedbe = t422;
    *(uint8_t*)0x7fff001fedbd = t423;
    *(uint8_t*)0x7fff001fedbc = t424;
    *(uint8_t*)0x7fff001fedbb = t425;
    *(uint8_t*)0x7fff001fedba = t426;
    *(uint8_t*)0x7fff001fedb9 = t427;
    *(uint64_t*)0x7fff001fedb8 = v4020;

    // 0x1806a0047: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t428;
    *(uint8_t*)0x7fff001fed96 = t429;
    *(uint8_t*)0x7fff001fed95 = t430;
    *(uint8_t*)0x7fff001fed94 = t431;
    *(uint8_t*)0x7fff001fed93 = t425;
    *(uint8_t*)0x7fff001fed92 = t426;
    *(uint8_t*)0x7fff001fed91 = t427;
    *(uint64_t*)0x7fff001fed90 = v5056;

    // 0x1806a0055: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t432;
    *(uint8_t*)0x7fff001fee06 = t433;
    *(uint8_t*)0x7fff001fee05 = t434;
    *(uint8_t*)0x7fff001fee04 = t435;
    *(uint8_t*)0x7fff001fee03 = t436;
    *(uint8_t*)0x7fff001fee02 = t437;
    *(uint8_t*)0x7fff001fee01 = t438;
    *(uint64_t*)0x7fff001fee00 = v5078;

    // 0x1806a007e: lea eax, [rbx + 1]
    *(bytes<0>*)<sym> = t439;

    // 0x1806a0085: and ecx, eax
    *(bytes<0>*)<sym> = t440;

    // 0x1806a0092: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t441;
    *(uint8_t*)0x7fff001fed8e = t442;
    *(uint8_t*)0x7fff001fed8d = t443;
    *(uint8_t*)0x7fff001fed8c = t444;
    *(uint8_t*)0x7fff001fed8b = t445;
    *(uint8_t*)0x7fff001fed8a = t446;
    *(uint8_t*)0x7fff001fed89 = t447;
    *(uint64_t*)0x7fff001fed88 = v5149;

    // 0x1806a00a7: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t448;
    *(uint8_t*)0x7fff001fee26 = t449;
    *(uint8_t*)0x7fff001fee25 = t450;
    *(uint8_t*)0x7fff001fee24 = t451;
    *(uint8_t*)0x7fff001fee23 = t452;
    *(uint8_t*)0x7fff001fee22 = t453;
    *(uint8_t*)0x7fff001fee21 = t454;
    *(uint64_t*)0x7fff001fee20 = v5168;

    // 0x1806a00d6: mov eax, r8d
    *(bytes<0>*)<sym> = t455;

    // 0x1806a00d9: or eax, r11d
    *(bytes<0>*)<sym> = t456;

    // 0x1806a00de: cmp r9, rdi
    *(bytes<0>*)<sym> = t457;

    // 0x1806a00e7: cmp r10, rdi
    *(bytes<0>*)<sym> = t458;

    // 0x1806a00f1: cmp rdx, r14
    *(bytes<0>*)<sym> = t459;

    // 0x1806a00f4: adc r9d, eax
    *(bytes<0>*)<sym> = t460;

    // 0x1806a00f7: add r8d, r11d
    *(bytes<0>*)<sym> = t461;

    // 0x1806a00fa: cmp rdx, r10
    *(bytes<0>*)<sym> = t462;

    // 0x1806a00fd: adc r8d, ecx
    *(bytes<0>*)<sym> = t463;

    // 0x1806a0100: sub r8d, r9d
    *(bytes<0>*)<sym> = t464;

    // 0x1806a0131: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t465;
    *(uint8_t*)0x7fff001fee26 = t466;
    *(uint8_t*)0x7fff001fee25 = t467;
    *(uint8_t*)0x7fff001fee24 = t468;
    *(uint8_t*)0x7fff001fee23 = t469;
    *(uint8_t*)0x7fff001fee22 = t470;
    *(uint8_t*)0x7fff001fee21 = t471;
    *(uint64_t*)0x7fff001fee20 = v5414;

    // 0x1806a01d0: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t472;
    *(uint8_t*)0x7fff001fedce = t473;
    *(uint8_t*)0x7fff001fedcd = t474;
    *(uint8_t*)0x7fff001fedcc = t475;
    *(uint8_t*)0x7fff001fedcb = t476;
    *(uint8_t*)0x7fff001fedca = t477;
    *(uint8_t*)0x7fff001fedc9 = t478;
    *(uint64_t*)0x7fff001fedc8 = v5575;

    // 0x1806a027f: mov edx, edi
    *(bytes<0>*)<sym> = t479;

    // 0x1806a0286: and edx, eax
    *(bytes<0>*)<sym> = t480;

    // 0x1806a028f: lea ecx, [rdi + r13]
    *(bytes<0>*)<sym> = t481;

    // 0x1806a0293: and ecx, eax
    *(bytes<0>*)<sym> = t482;

    // 0x1806a029c: mov r8d, esi
    *(bytes<0>*)<sym> = t483;

    // 0x1806a029f: and r8d, eax
    *(bytes<0>*)<sym> = t484;

    // 0x1806a02aa: cmp edx, ecx
    *(bytes<0>*)<sym> = t485;

    // 0x1806a02b6: add r9d, eax
    *(bytes<0>*)<sym> = t486;

    // 0x1806a02b9: add esi, r9d
    *(bytes<0>*)<sym> = t487;

    // 0x1806a02bc: and r15d, esi
    *(bytes<0>*)<sym> = t488;

    // 0x1806a02ca: add edi, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t489;

    // 0x1806a02d2: cmp r8d, r15d
    *(bytes<0>*)<sym> = t490;

    // 0x1806a02e3: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t491;
    *(uint8_t*)0x7fff001fee46 = t492;
    *(uint8_t*)0x7fff001fee45 = t493;
    *(uint8_t*)0x7fff001fee44 = t494;
    *(uint8_t*)0x7fff001fee43 = t495;
    *(uint8_t*)0x7fff001fee42 = t496;
    *(uint8_t*)0x7fff001fee41 = t497;
    *(uint64_t*)0x7fff001fee40 = v5931;

    // 0x1806a02ee: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t498;
    *(uint8_t*)0x7fff001fee4e = t499;
    *(uint8_t*)0x7fff001fee4d = t500;
    *(uint8_t*)0x7fff001fee4c = t501;
    *(uint8_t*)0x7fff001fee4b = t502;
    *(uint8_t*)0x7fff001fee4a = t503;
    *(uint8_t*)0x7fff001fee49 = t504;
    *(uint64_t*)0x7fff001fee48 = v5946;

    // 0x1806a02f7: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t505;
    *(uint8_t*)0x7fff001fee7e = t506;
    *(uint8_t*)0x7fff001fee7d = t507;
    *(uint8_t*)0x7fff001fee7c = t508;
    *(uint8_t*)0x7fff001fee7b = t509;
    *(uint8_t*)0x7fff001fee7a = t510;
    *(uint8_t*)0x7fff001fee79 = t511;
    *(uint64_t*)0x7fff001fee78 = v5959;

    // 0x1806a0300: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t512;
    *(uint8_t*)0x7fff001feebe = t513;
    *(uint8_t*)0x7fff001feebd = t514;
    *(uint8_t*)0x7fff001feebc = t515;
    *(uint8_t*)0x7fff001feebb = t516;
    *(uint8_t*)0x7fff001feeba = t517;
    *(uint8_t*)0x7fff001feeb9 = t518;
    *(uint64_t*)0x7fff001feeb8 = v5972;

    // 0x1806a0305: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t519;
    *(uint8_t*)0x7fff001feec6 = t520;
    *(uint8_t*)0x7fff001feec5 = t521;
    *(uint8_t*)0x7fff001feec4 = t522;
    *(uint8_t*)0x7fff001feec3 = t523;
    *(uint8_t*)0x7fff001feec2 = t524;
    *(uint8_t*)0x7fff001feec1 = t525;
    *(uint64_t*)0x7fff001feec0 = v5505;

    // 0x1806a030d: mov qword ptr [r12 + 0xc0], r11
    *(uint8_t*)0x7fff001fef07 = t526;
    *(uint8_t*)0x7fff001fef06 = t527;
    *(uint8_t*)0x7fff001fef05 = t528;
    *(uint8_t*)0x7fff001fef04 = t529;
    *(uint8_t*)0x7fff001fef03 = t530;
    *(uint8_t*)0x7fff001fef02 = t531;
    *(uint8_t*)0x7fff001fef01 = t532;
    *(uint64_t*)0x7fff001fef00 = v5529;

    // 0x1806a0319: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t533;
    *(uint8_t*)0x7fff001fef0e = t534;
    *(uint8_t*)0x7fff001fef0d = t535;
    *(uint8_t*)0x7fff001fef0c = t536;
    *(uint8_t*)0x7fff001fef0b = t537;
    *(uint8_t*)0x7fff001fef0a = t538;
    *(uint8_t*)0x7fff001fef09 = t539;
    *(uint64_t*)0x7fff001fef08 = v6007;

    // 0x1806a0321: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t540;
    *(uint8_t*)0x7fff001fef36 = t541;
    *(uint8_t*)0x7fff001fef35 = t542;
    *(uint8_t*)0x7fff001fef34 = t543;
    *(uint8_t*)0x7fff001fef33 = t544;
    *(uint8_t*)0x7fff001fef32 = t545;
    *(uint8_t*)0x7fff001fef31 = t546;
    *(uint64_t*)0x7fff001fef30 = v5635;

    // 0x1806a0329: mov qword ptr [r12 + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v5657;

    // 0x1806a0336: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t547;

    // 0x1806a0341: and esi, eax
    *(bytes<0>*)<sym> = t548;

    // 0x1806a0343: or esi, edx
    *(bytes<0>*)<sym> = t549;

    // 0x1806a0345: add esi, edi
    *(bytes<0>*)<sym> = t550;

    // 0x1806a038f: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t551;
    *(uint8_t*)0x7fff001fef66 = t552;
    *(uint8_t*)0x7fff001fef65 = t553;
    *(uint8_t*)0x7fff001fef64 = t554;
    *(uint8_t*)0x7fff001fef63 = t555;
    *(uint8_t*)0x7fff001fef62 = t556;
    *(uint8_t*)0x7fff001fef61 = t557;
    *(uint64_t*)0x7fff001fef60 = v6162;

    // 0x1806a03a0: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6185;

    // 0x1806a0426: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t558;
    *(uint8_t*)0x7fff001fefde = t559;
    *(uint8_t*)0x7fff001fefdd = t560;
    *(uint8_t*)0x7fff001fefdc = t561;
    *(uint8_t*)0x7fff001fefdb = t562;
    *(uint8_t*)0x7fff001fefda = t563;
    *(uint8_t*)0x7fff001fefd9 = t564;
    *(uint64_t*)0x7fff001fefd8 = v6325;

    // 0x1806a0455: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v6384;

    // 0x1806a0467: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v6403;

    // 0x1806a0480: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v6426;

    // 0x18040c5f1: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xc5;
    *(uint64_t*)0x7fff001fee38 = 0x18040c5f6;

    // 0x18040c5fe: call 0x180110e48
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xc6;
    *(uint64_t*)0x7fff001feff8 = 0x18040c603;

    // 0x180110e48: push r15
    *(uint8_t*)0x7fff001feff7 = t565;
    *(uint8_t*)0x7fff001feff6 = t566;
    *(uint8_t*)0x7fff001feff5 = t567;
    *(uint8_t*)0x7fff001feff4 = t568;
    *(uint8_t*)0x7fff001feff3 = t569;
    *(uint8_t*)0x7fff001feff2 = t570;
    *(uint8_t*)0x7fff001feff1 = t571;
    *(uint64_t*)0x7fff001feff0 = v6583;

    // 0x180110e4a: push r14
    *(uint8_t*)0x7fff001fefef = t572;
    *(uint8_t*)0x7fff001fefee = t573;
    *(uint8_t*)0x7fff001fefed = t574;
    *(uint8_t*)0x7fff001fefec = t575;
    *(uint8_t*)0x7fff001fefeb = t576;
    *(uint8_t*)0x7fff001fefea = t577;
    *(uint8_t*)0x7fff001fefe9 = t578;
    *(uint64_t*)0x7fff001fefe8 = v6587;

    // 0x180110e4c: push r13
    *(uint8_t*)0x7fff001fefe7 = t579;
    *(uint8_t*)0x7fff001fefe6 = t580;
    *(uint8_t*)0x7fff001fefe5 = t581;
    *(uint8_t*)0x7fff001fefe4 = t582;
    *(uint8_t*)0x7fff001fefe3 = t583;
    *(uint8_t*)0x7fff001fefe2 = t584;
    *(uint8_t*)0x7fff001fefe1 = t585;
    *(uint64_t*)0x7fff001fefe0 = v6607;

    // 0x180110e4e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v6597;

    // 0x180110e50: push rsi
    *(uint8_t*)0x7fff001fefd7 = t586;
    *(uint8_t*)0x7fff001fefd6 = t587;
    *(uint8_t*)0x7fff001fefd5 = t588;
    *(uint8_t*)0x7fff001fefd4 = t589;
    *(uint8_t*)0x7fff001fefd3 = t590;
    *(uint8_t*)0x7fff001fefd2 = t591;
    *(uint8_t*)0x7fff001fefd1 = t592;
    *(uint64_t*)0x7fff001fefd0 = v6603;

    // 0x180110e51: push rdi
    *(uint8_t*)0x7fff001fefcf = t593;
    *(uint8_t*)0x7fff001fefce = t594;
    *(uint8_t*)0x7fff001fefcd = t595;
    *(uint8_t*)0x7fff001fefcc = t596;
    *(uint8_t*)0x7fff001fefcb = t597;
    *(uint8_t*)0x7fff001fefca = t598;
    *(uint8_t*)0x7fff001fefc9 = t599;
    *(uint64_t*)0x7fff001fefc8 = v6561;

    // 0x180110e52: push rbp
    *(uint8_t*)0x7fff001fefc7 = t600;
    *(uint8_t*)0x7fff001fefc6 = t601;
    *(uint8_t*)0x7fff001fefc5 = t602;
    *(uint8_t*)0x7fff001fefc4 = t603;
    *(uint8_t*)0x7fff001fefc3 = t604;
    *(uint8_t*)0x7fff001fefc2 = t605;
    *(uint8_t*)0x7fff001fefc1 = t606;
    *(uint64_t*)0x7fff001fefc0 = v6617;

    // 0x180110e53: push rbx
    *(uint8_t*)0x7fff001fefbf = t607;
    *(uint8_t*)0x7fff001fefbe = t608;
    *(uint8_t*)0x7fff001fefbd = t609;
    *(uint8_t*)0x7fff001fefbc = t610;
    *(uint8_t*)0x7fff001fefbb = t611;
    *(uint8_t*)0x7fff001fefba = t612;
    *(uint8_t*)0x7fff001fefb9 = t613;
    *(uint64_t*)0x7fff001fefb8 = v6595;

    // 0x180110e93: cmp rsi, rbp
    *(bytes<0>*)<sym> = v6751;

    // 0x180110ec4: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef9f = t614;
    *(uint8_t*)0x7fff001fef9e = t615;
    *(uint8_t*)0x7fff001fef9d = t616;
    *(uint8_t*)0x7fff001fef9c = t617;
    *(uint8_t*)0x7fff001fef9b = t618;
    *(uint8_t*)0x7fff001fef9a = t619;
    *(uint8_t*)0x7fff001fef99 = t620;
    *(uint64_t*)0x7fff001fef98 = v6749;

    // 0x180110ecd: cmp rdi, rbp
    *(bytes<0>*)<sym> = v6830;

    // 0x180110fa3: cmp rsi, rbp
    *(bytes<0>*)<sym> = v6751;

    // 0x180110fca: call rdi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x11;
    *(uint8_t*)0x7fff001fef69 = 0xf;
    *(uint64_t*)0x7fff001fef68 = 0x180110fcc;

    // 0x91e13f8969163111: add byte ptr [rax], al
    *(uint8_t*)0x94d049bb133111eb = 0xd7;
```
