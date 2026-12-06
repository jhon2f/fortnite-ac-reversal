# Devirtualized pseudocode — chain driver_14043d073

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043d073` |
| seed | `0xcaa0a9910cf1b948` |
| insns_emulated | `4000` |
| expected_insns | `676` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x60bd89e5b3279244` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 892 |
| raw mem_writes | 8057 |
| stmts after lifting | 8949 |
| constant-only writes before fold | 7670 |
| constant-only writes after fold  | 7670 |
| byte-stores coalesced | 266 |
| stmts killed by DCE | 7083 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xffd18bfa7cbbdd4c
   rdx = 0x0
   r12 = 0xffffffffffff
   r13 = 0x9442b9b8b71b4dcb
   rsp = 0x7fff001fef08
   rip = 0x60bd89e5b3279246
```

## CSE common sub-expressions

```
    t1 = (v3074 ^ v3072)
    t2 = (v3076 * v3072)
    t3 = (v3087 >> 0x3c)
    t4 = (v3096 >> 0x20)
    t5 = (v3098 >> (zext<64>(extract<7:0>(v3089)) & 0x3f))
    t6 = (v3105 ^ v3083)
    t7 = (v3120 * v3072)
    t8 = (v3133 ^ v3131)
    t9 = (v3137 * v3131)
   t10 = (v3148 >> 0x3c)
   t11 = (v3157 >> 0x20)
   t12 = (v3159 >> (zext<64>(extract<7:0>(v3150)) & 0x3f))
   t13 = (v3166 ^ v3144)
   t14 = (v3173 * v3131)
   t15 = (v3180 ^ v3127)
   t16 = (v3191 + v3184)
   t17 = (v2792 ^ v3201)
   t18 = (v3203 * v3201)
   t19 = (v3214 >> 0x3c)
   t20 = (v3223 >> 0x20)
   t21 = (v3225 >> (zext<64>(extract<7:0>(v3216)) & 0x3f))
   t22 = (v3232 ^ v3210)
   t23 = (v3239 * v3201)
   t24 = (v3246 ^ v3127)
   t25 = (v3259 ^ v3257)
   t26 = (v3274 * v3257)
   t27 = (v3285 >> 0x3c)
   t28 = (v3294 >> 0x20)
   t29 = (v3296 >> (zext<64>(extract<7:0>(v3287)) & 0x3f))
   t30 = (v3310 ^ v3250)
   t31 = (v3303 ^ v3281)
   t32 = (v3319 * v3257)
   t33 = (v3326 ^ v3127)
   t34 = (v3337 ^ v3330)
   t35 = (v3339 | v3312)
   t36 = concat(0x0, ((v3380 == 1) ? 0x1 : 0x0))
   t37 = (v3261 ^ v3384)
   t38 = (v3386 * v3384)
   t39 = (v3397 >> 0x3c)
   t40 = (v3408 >> 0x20)
   t41 = (v3410 >> (zext<64>(extract<7:0>(v3399)) & 0x3f))
   t42 = (v3417 ^ v3393)
   t43 = (v3517 * v3384)
   t44 = (v3524 ^ v3127)
   t45 = concat(0x0, ((v3550 == 1) ? 0x1 : 0x0))
   t46 = (v3558 ^ v3554)
   t47 = (v3560 * v3554)
   t48 = (v3571 >> 0x3c)
   t49 = (v3580 >> 0x20)
   t50 = (v3582 >> (zext<64>(extract<7:0>(v3573)) & 0x3f))
   t51 = zext<?>(v3596)
   t52 = (v3597 * v3193)
   t53 = (v3589 ^ v3567)
   t54 = (v3608 * v3554)
   t55 = (v3621 ^ v3619)
   t56 = (v3623 * v3619)
   t57 = (v3634 >> 0x3c)
   t58 = (v3643 >> 0x20)
   t59 = (v3645 >> (zext<64>(extract<7:0>(v3636)) & 0x3f))
   t60 = (v3652 ^ v3630)
   t61 = (v3659 * v3619)
   t62 = (v3615 ^ v3666)
   t63 = (v3679 ^ v3677)
   t64 = (v3681 * v3677)
   t65 = (v3692 >> 0x3c)
   t66 = (v3701 >> 0x20)
   t67 = (v3703 >> (zext<64>(extract<7:0>(v3694)) & 0x3f))
   t68 = (v3717 ^ v3670)
   t69 = (v3710 ^ v3688)
   t70 = (v3726 * v3677)
   t71 = (v3733 ^ v3666)
   t72 = (v3744 ^ v3737)
   t73 = (v3775 - v3604)
   t74 = (v3777 + 0xa7b42)
   t75 = (v3746 | v3719)
   t76 = concat(extract<63:8>(v3737), ((v3802 == 1) ? 0x1 : 0x0))
   t77 = (v3808 ^ v3806)
   t78 = (v3823 * v3806)
   t79 = (v3834 >> 0x3c)
   t80 = (v3843 >> 0x20)
   t81 = (v3845 >> (zext<64>(extract<7:0>(v3836)) & 0x3f))
   t82 = (v3852 ^ v3830)
   t83 = (v3859 * v3806)
   t84 = concat(0x0, (0x1 & ((v3802 == 1) ? 0x1 : 0x0)))
   t85 = (v3866 ^ v3666)
   t86 = concat(0x0, ((v3899 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v3906)
   t88 = (v3911 ^ v3909)
   t89 = (v3913 * v3909)
   t90 = (v3924 >> 0x3c)
   t91 = (v3933 >> 0x20)
   t92 = (v3935 >> (zext<64>(extract<7:0>(v3926)) & 0x3f))
   t93 = zext<?>(v3949)
   t94 = (v3942 ^ v3920)
   t95 = (v3970 * v3909)
   t96 = (v3977 ^ v3666)
   t97 = (v3999 + v3604)
   t98 = (v3604 + v3793)
   t99 = (v4028 - v4020)
  t100 = (v4078 + v4030)
  t101 = (v4080 * v3957)
  t102 = (v4020 + v4233)
  t103 = (v4256 - v4248)
  t104 = (v4449 - v4248)
  t105 = (v4472 + v4464)
  t106 = (v4486 ^ v4482)
  t107 = (v4488 * v4482)
  t108 = (v4499 >> 0x3c)
  t109 = (v4508 >> 0x20)
  t110 = (v4510 >> (zext<64>(extract<7:0>(v4501)) & 0x3f))
  t111 = (v4543 - v4541)
  t112 = (v4517 ^ v4495)
  t113 = (v4553 * v4482)
  t114 = (v4566 ^ v4564)
  t115 = (v4570 * v4564)
  t116 = (v4581 >> 0x3c)
  t117 = (v4590 >> 0x20)
  t118 = (v4592 >> (zext<64>(extract<7:0>(v4583)) & 0x3f))
  t119 = (v4599 ^ v4577)
  t120 = (v4606 * v4564)
  t121 = (v4613 ^ v4560)
  t122 = (v4624 ^ v4617)
  t123 = (v4635 ^ v4633)
  t124 = (v4637 * v4633)
  t125 = (v4648 >> 0x3c)
  t126 = (v4657 >> 0x20)
  t127 = (v4659 >> (zext<64>(extract<7:0>(v4650)) & 0x3f))
  t128 = (v4666 ^ v4644)
  t129 = (v4673 * v4633)
  t130 = (v4680 ^ v4560)
  t131 = (v4691 ^ v4684)
  t132 = (v4693 | v4626)
  t133 = concat(extract<63:8>(v4626), ((v4735 == 1) ? 0x1 : 0x0))
  t134 = concat(extract<63:8>(v4626), 0x0)
  t135 = (v4746 ^ v4748)
  t136 = (v4750 * v4748)
  t137 = (v4761 >> 0x3c)
  t138 = (v4770 >> 0x20)
  t139 = (v4772 >> (zext<64>(extract<7:0>(v4763)) & 0x3f))
  t140 = (v4779 ^ v4757)
  t141 = (v4786 * v4748)
  t142 = (v4793 ^ v4560)
  t143 = concat(0x0, ((v4812 == 1) ? 0x1 : 0x0))
  t144 = (v4842 ^ v4840)
  t145 = (v4844 * v4840)
  t146 = (v4855 >> 0x3c)
  t147 = (v4864 >> 0x20)
  t148 = (v4866 >> (zext<64>(extract<7:0>(v4857)) & 0x3f))
  t149 = (v4873 ^ v4851)
  t150 = (v4880 * v4840)
  t151 = (v4887 ^ v4560)
  t152 = (v4891 - v4248)
  t153 = (v4930 + v4922)
  t154 = (v3793 + v4001)
  t155 = (v4940 + v4233)
  t156 = (v4972 + v4964)
  t157 = (v5056 - v5054)
  t158 = (v5095 * v5058)
  t159 = (v5112 - v5054)
  t160 = (v5132 - v5124)
  t161 = (v5097 + v5054)
  t162 = (v5054 - v5124)
  t163 = (v5134 + v5173)
  t164 = (v5183 * v5175)
  t165 = (v5155 - v5185)
  t166 = (v5175 - v5185)
  t167 = (v5185 + v5165)
  t168 = (v5269 * v5086)
  t169 = (v5257 + v5298)
  t170 = (v5298 + v5247)
  t171 = -(v5312)
  t172 = (v5328 - v5235)
  t173 = (v5330 + v5340)
  t174 = (v5378 * v5302)
  t175 = (v5372 - v5386)
  t176 = (v5409 + v5401)
  t177 = (v5444 + v5436)
  t178 = (v5479 + v5471)
  t179 = (v5514 + v5506)
  t180 = (v5358 + v5528)
  t181 = (v5114 - v5613)
  t182 = (v5623 - v5613)
  t183 = (v5693 + v5695)
  t184 = (v5795 - v5797)
  t185 = (v5807 - v5797)
  t186 = (v5088 * v5799)
  t187 = (v5809 - v5817)
  t188 = (v5821 + v5829)
  t189 = (v5797 + v5817)
  t190 = (v5799 - v5817)
  t191 = (v5912 + v3981)
  t192 = (v5920 * v3950)
  t193 = (v5902 - v5928)
  t194 = (v5942 + v5940)
  t195 = (v5928 + v5900)
  t196 = (v5964 + v5956)
  t197 = (v5997 + v4001)
  t198 = (v6024 + v5386)
  t199 = (v6072 + v6064)
  t200 = (v6074 + v4986)
  t201 = zext<?>(v6898)
  t202 = zext<?>(v6975)
  t203 = zext<?>(v7052)
  t204 = zext<?>(v7205)
  t205 = zext<?>(v7434)
  t206 = zext<?>(v7473)
  t207 = zext<?>(v7550)
  t208 = zext<?>(v7665)
  t209 = zext<?>(v7704)
  t210 = zext<?>(v7743)
  t211 = (v7901 ^ v6174)
  t212 = (v8730 * v8728)
  t213 = (v8736 >> 0x20)
  t214 = (v8745 >> 0x3c)
  t215 = (v8738 >> (zext<64>(extract<7:0>(v8747)) & 0x3f))
  t216 = (v8754 ^ v8732)
  t217 = (v8763 * v8728)
  t218 = (v8770 ^ v8724)
  t219 = (v8795 * v8774)
  t220 = -(v8797)
  t221 = (v8813 * v8774)
  t222 = (v8819 ^ v8724)
  t223 = (v8821 ^ v8815)
  t224 = (v8835 * v8774)
  t225 = (v8841 - v8837)
  t226 = extract<63:56>(v2048)
  t227 = extract<55:48>(v2048)
  t228 = extract<47:40>(v2048)
  t229 = extract<39:32>(v2048)
  t230 = extract<31:24>(v2048)
  t231 = extract<23:16>(v2048)
  t232 = extract<15:8>(v2048)
  t233 = extract<63:56>(v2050)
  t234 = extract<55:48>(v2050)
  t235 = extract<47:40>(v2050)
  t236 = extract<39:32>(v2050)
  t237 = extract<31:24>(v2050)
  t238 = extract<23:16>(v2050)
  t239 = extract<15:8>(v2050)
  t240 = extract<63:56>(v2054)
  t241 = extract<55:48>(v2054)
  t242 = extract<47:40>(v2054)
  t243 = extract<39:32>(v2054)
  t244 = extract<31:24>(v2054)
  t245 = extract<23:16>(v2054)
  t246 = extract<15:8>(v2054)
  t247 = extract<63:56>(v2058)
  t248 = extract<55:48>(v2058)
  t249 = extract<47:40>(v2058)
  t250 = extract<39:32>(v2058)
  t251 = extract<31:24>(v2058)
  t252 = extract<23:16>(v2058)
  t253 = extract<15:8>(v2058)
  t254 = extract<63:56>(v2056)
  t255 = extract<55:48>(v2056)
  t256 = extract<47:40>(v2056)
  t257 = extract<39:32>(v2056)
  t258 = extract<31:24>(v2056)
  t259 = extract<23:16>(v2056)
  t260 = extract<15:8>(v2056)
  t261 = extract<63:56>(v2051)
  t262 = extract<55:48>(v2051)
  t263 = extract<47:40>(v2051)
  t264 = extract<39:32>(v2051)
  t265 = extract<31:24>(v2051)
  t266 = extract<23:16>(v2051)
  t267 = extract<15:8>(v2051)
  t268 = extract<63:56>(v2053)
  t269 = extract<55:48>(v2053)
  t270 = extract<47:40>(v2053)
  t271 = extract<39:32>(v2053)
  t272 = extract<31:24>(v2053)
  t273 = extract<23:16>(v2053)
  t274 = extract<15:8>(v2053)
  t275 = extract<63:56>(v2055)
  t276 = extract<55:48>(v2055)
  t277 = extract<47:40>(v2055)
  t278 = extract<39:32>(v2055)
  t279 = extract<31:24>(v2055)
  t280 = extract<23:16>(v2055)
  t281 = extract<15:8>(v2055)
  t282 = extract<63:56>(v2057)
  t283 = extract<55:48>(v2057)
  t284 = extract<47:40>(v2057)
  t285 = extract<39:32>(v2057)
  t286 = extract<31:24>(v2057)
  t287 = extract<23:16>(v2057)
  t288 = extract<15:8>(v2057)
  t289 = extract<63:56>(v2403)
  t290 = extract<55:48>(v2403)
  t291 = extract<47:40>(v2403)
  t292 = extract<39:32>(v2403)
  t293 = extract<31:24>(v2403)
  t294 = extract<23:16>(v2403)
  t295 = extract<15:8>(v2403)
  t296 = extract<63:56>(v2059)
  t297 = extract<55:48>(v2059)
  t298 = extract<47:40>(v2059)
  t299 = extract<39:32>(v2059)
  t300 = extract<31:24>(v2059)
  t301 = extract<23:16>(v2059)
  t302 = extract<15:8>(v2059)
  t303 = extract<63:56>(v2049)
  t304 = extract<55:48>(v2049)
  t305 = extract<47:40>(v2049)
  t306 = extract<39:32>(v2049)
  t307 = extract<31:24>(v2049)
  t308 = extract<23:16>(v2049)
  t309 = extract<15:8>(v2049)
  t310 = extract<63:56>(v3135)
  t311 = extract<55:48>(v3135)
  t312 = extract<47:40>(v3135)
  t313 = extract<39:32>(v3135)
  t314 = extract<31:24>(v3135)
  t315 = extract<23:16>(v3135)
  t316 = extract<15:8>(v3135)
  t317 = extract<63:56>(v3450)
  t318 = extract<55:48>(v3450)
  t319 = extract<47:40>(v3450)
  t320 = extract<39:32>(v3450)
  t321 = extract<31:24>(v3450)
  t322 = extract<23:16>(v3450)
  t323 = extract<15:8>(v3450)
  t324 = extract<63:56>(v3480)
  t325 = extract<55:48>(v3480)
  t326 = extract<47:40>(v3480)
  t327 = extract<39:32>(v3480)
  t328 = extract<31:24>(v3480)
  t329 = extract<23:16>(v3480)
  t330 = extract<15:8>(v3480)
  t331 = extract<63:56>(v3493)
  t332 = extract<55:48>(v3493)
  t333 = extract<47:40>(v3493)
  t334 = extract<39:32>(v3493)
  t335 = extract<31:24>(v3493)
  t336 = extract<23:16>(v3493)
  t337 = extract<15:8>(v3493)
  t338 = (v3528 - v3535)
  t339 = (extract<31:0>(v3552) & extract<31:0>(v3382))
  t340 = extract<63:56>(v3556)
  t341 = extract<55:48>(v3556)
  t342 = extract<47:40>(v3556)
  t343 = extract<39:32>(v3556)
  t344 = extract<31:24>(v3556)
  t345 = extract<23:16>(v3556)
  t346 = extract<15:8>(v3556)
  t347 = (v3877 - v3884)
  t348 = (0x1 & ((v3802 == 1) ? 0x1 : 0x0))
  t349 = zext<?>(v3905)
  t350 = (extract<31:0>(v3903) & v3906)
  t351 = extract<63:56>(v3950)
  t352 = extract<55:48>(v3950)
  t353 = extract<47:40>(v3950)
  t354 = extract<39:32>(v3950)
  t355 = extract<31:24>(v3949)
  t356 = extract<23:16>(v3949)
  t357 = extract<15:8>(v3949)
  t358 = extract<63:56>(v3981)
  t359 = extract<55:48>(v3981)
  t360 = extract<47:40>(v3981)
  t361 = extract<39:32>(v3981)
  t362 = extract<31:24>(v3981)
  t363 = extract<23:16>(v3981)
  t364 = extract<15:8>(v3981)
  t365 = extract<63:56>(v4001)
  t366 = extract<55:48>(v4001)
  t367 = extract<47:40>(v4001)
  t368 = extract<39:32>(v4001)
  t369 = extract<31:24>(v4001)
  t370 = extract<23:16>(v4001)
  t371 = extract<15:8>(v4001)
  t372 = (v4797 - v4804)
  t373 = extract<63:56>(v4986)
  t374 = extract<55:48>(v4986)
  t375 = extract<47:40>(v4986)
  t376 = extract<39:32>(v4986)
  t377 = extract<31:24>(v4986)
  t378 = extract<23:16>(v4986)
  t379 = extract<15:8>(v4986)
  t380 = extract<63:56>(v5058)
  t381 = extract<55:48>(v5058)
  t382 = extract<47:40>(v5058)
  t383 = extract<39:32>(v5058)
  t384 = extract<31:24>(v5058)
  t385 = extract<23:16>(v5058)
  t386 = extract<15:8>(v5058)
  t387 = extract<63:56>(v5097)
  t388 = extract<55:48>(v5097)
  t389 = extract<47:40>(v5097)
  t390 = extract<39:32>(v5097)
  t391 = extract<31:24>(v5097)
  t392 = extract<23:16>(v5097)
  t393 = extract<15:8>(v5097)
  t394 = extract<63:56>(v5142)
  t395 = extract<55:48>(v5142)
  t396 = extract<47:40>(v5142)
  t397 = extract<39:32>(v5142)
  t398 = extract<31:24>(v5142)
  t399 = extract<23:16>(v5142)
  t400 = extract<15:8>(v5142)
  t401 = extract<63:56>(v5189)
  t402 = extract<55:48>(v5189)
  t403 = extract<47:40>(v5189)
  t404 = extract<39:32>(v5189)
  t405 = extract<31:24>(v5189)
  t406 = extract<23:16>(v5189)
  t407 = extract<15:8>(v5189)
  t408 = extract<63:56>(v5208)
  t409 = extract<55:48>(v5208)
  t410 = extract<47:40>(v5208)
  t411 = extract<39:32>(v5208)
  t412 = extract<31:24>(v5208)
  t413 = extract<23:16>(v5208)
  t414 = extract<15:8>(v5208)
  t415 = extract<63:56>(v5386)
  t416 = extract<55:48>(v5386)
  t417 = extract<47:40>(v5386)
  t418 = extract<39:32>(v5386)
  t419 = extract<31:24>(v5386)
  t420 = extract<23:16>(v5386)
  t421 = extract<15:8>(v5386)
  t422 = extract<63:56>(v5669)
  t423 = extract<55:48>(v5669)
  t424 = extract<47:40>(v5669)
  t425 = extract<39:32>(v5669)
  t426 = extract<31:24>(v5669)
  t427 = extract<23:16>(v5669)
  t428 = extract<15:8>(v5669)
  t429 = extract<63:56>(v5659)
  t430 = extract<55:48>(v5659)
  t431 = extract<47:40>(v5659)
  t432 = extract<39:32>(v5659)
  t433 = extract<31:24>(v5659)
  t434 = extract<23:16>(v5659)
  t435 = extract<15:8>(v5659)
  t436 = extract<63:56>(v5733)
  t437 = extract<55:48>(v5733)
  t438 = extract<47:40>(v5733)
  t439 = extract<39:32>(v5733)
  t440 = extract<31:24>(v5733)
  t441 = extract<23:16>(v5733)
  t442 = extract<15:8>(v5733)
  t443 = extract<63:56>(v5776)
  t444 = extract<55:48>(v5776)
  t445 = extract<47:40>(v5776)
  t446 = extract<39:32>(v5776)
  t447 = extract<31:24>(v5776)
  t448 = extract<23:16>(v5776)
  t449 = extract<15:8>(v5776)
  t450 = extract<63:56>(v5879)
  t451 = extract<55:48>(v5879)
  t452 = extract<47:40>(v5879)
  t453 = extract<39:32>(v5879)
  t454 = extract<31:24>(v5879)
  t455 = extract<23:16>(v5879)
  t456 = extract<15:8>(v5879)
  t457 = extract<63:56>(v5974)
  t458 = extract<55:48>(v5974)
  t459 = extract<47:40>(v5974)
  t460 = extract<39:32>(v5974)
  t461 = extract<31:24>(v5974)
  t462 = extract<23:16>(v5974)
  t463 = extract<15:8>(v5974)
  t464 = extract<63:56>(v6005)
  t465 = extract<55:48>(v6005)
  t466 = extract<47:40>(v6005)
  t467 = extract<39:32>(v6005)
  t468 = extract<31:24>(v6005)
  t469 = extract<23:16>(v6005)
  t470 = extract<15:8>(v6005)
  t471 = extract<63:56>(v6118)
  t472 = extract<55:48>(v6118)
  t473 = extract<47:40>(v6118)
  t474 = extract<39:32>(v6118)
  t475 = extract<31:24>(v6118)
  t476 = extract<23:16>(v6118)
  t477 = extract<15:8>(v6118)
  t478 = extract<63:56>(v6124)
  t479 = extract<55:48>(v6124)
  t480 = extract<47:40>(v6124)
  t481 = extract<39:32>(v6124)
  t482 = extract<31:24>(v6124)
  t483 = extract<23:16>(v6124)
  t484 = extract<15:8>(v6124)
  t485 = extract<63:56>(v6128)
  t486 = extract<55:48>(v6128)
  t487 = extract<47:40>(v6128)
  t488 = extract<39:32>(v6128)
  t489 = extract<31:24>(v6128)
  t490 = extract<23:16>(v6128)
  t491 = extract<15:8>(v6128)
  t492 = extract<63:56>(v6130)
  t493 = extract<55:48>(v6130)
  t494 = extract<47:40>(v6130)
  t495 = extract<39:32>(v6130)
  t496 = extract<31:24>(v6130)
  t497 = extract<23:16>(v6130)
  t498 = extract<15:8>(v6130)
  t499 = extract<63:56>(v6138)
  t500 = extract<55:48>(v6138)
  t501 = extract<47:40>(v6138)
  t502 = extract<39:32>(v6138)
  t503 = extract<31:24>(v6138)
  t504 = extract<23:16>(v6138)
  t505 = extract<15:8>(v6138)
  t506 = extract<63:56>(v6168)
  t507 = extract<55:48>(v6168)
  t508 = extract<47:40>(v6168)
  t509 = extract<39:32>(v6168)
  t510 = extract<31:24>(v6168)
  t511 = extract<23:16>(v6168)
  t512 = extract<15:8>(v6168)
  t513 = extract<63:56>(v6148)
  t514 = extract<55:48>(v6148)
  t515 = extract<47:40>(v6148)
  t516 = extract<39:32>(v6148)
  t517 = extract<31:24>(v6148)
  t518 = extract<23:16>(v6148)
  t519 = extract<15:8>(v6148)
  t520 = extract<63:56>(v6152)
  t521 = extract<55:48>(v6152)
  t522 = extract<47:40>(v6152)
  t523 = extract<39:32>(v6152)
  t524 = extract<31:24>(v6152)
  t525 = extract<23:16>(v6152)
  t526 = extract<15:8>(v6152)
  t527 = extract<63:56>(v6154)
  t528 = extract<55:48>(v6154)
  t529 = extract<47:40>(v6154)
  t530 = extract<31:24>(v6154)
  t531 = extract<23:16>(v6154)
  t532 = extract<15:8>(v6154)
  t533 = extract<63:56>(v6160)
  t534 = extract<55:48>(v6160)
  t535 = extract<47:40>(v6160)
  t536 = extract<39:32>(v6160)
  t537 = extract<31:24>(v6160)
  t538 = extract<23:16>(v6160)
  t539 = extract<15:8>(v6160)
  t540 = extract<63:56>(v6540)
  t541 = extract<55:48>(v6540)
  t542 = extract<47:40>(v6540)
  t543 = extract<39:32>(v6540)
  t544 = extract<31:24>(v6540)
  t545 = extract<23:16>(v6540)
  t546 = extract<15:8>(v6540)
  t547 = extract<63:56>(v6170)
  t548 = extract<55:48>(v6170)
  t549 = extract<47:40>(v6170)
  t550 = extract<39:32>(v6170)
  t551 = extract<31:24>(v6170)
  t552 = extract<23:16>(v6170)
  t553 = extract<15:8>(v6170)
  t554 = extract<63:56>(v6174)
  t555 = extract<55:48>(v6174)
  t556 = extract<47:40>(v6174)
  t557 = extract<39:32>(v6174)
  t558 = extract<31:24>(v6174)
  t559 = extract<23:16>(v6174)
  t560 = extract<15:8>(v6174)
  t561 = concat(v6231, v6232, v6233, v6234, v6235, v6236, v6237, v6238, v6212, v6213, v6214, v6215, v6216, v6217, v6218, v6219)
  t562 = concat(v6261, v6262, v6263, v6264, v6265, v6266, v6267, v6268, v6242, v6243, v6244, v6245, v6246, v6247, v6248, v6249)
  t563 = concat(v6302, v6303, v6304, v6305, v6306, v6307, v6308, v6309, v6291, v6292, v6293, v6294, v6295, v6296, v6297, v6298)
  t564 = concat(v6408, v6409, v6410, v6411, v6412, v6413, v6414, v6415, v6370, v6371, v6372, v6373, v6374, v6375, v6376, v6377)
  t565 = concat(v6598, v6599, v6600, v6601, v6602, v6603, v6604, v6605, v6587, v6588, v6589, v6590, v6591, v6592, v6593, v6594)
  t566 = concat(v6620, v6621, v6622, v6623, v6624, v6625, v6626, v6627, v6609, v6610, v6611, v6612, v6613, v6614, v6615, v6616)
  t567 = concat(v6661, v6662, v6663, v6664, v6665, v6666, v6667, v6668, v6642, v6643, v6644, v6645, v6646, v6647, v6648, v6649)
  t568 = concat(v6721, v6722, v6723, v6724, v6725, v6726, v6727, v6728, v6702, v6703, v6704, v6705, v6706, v6707, v6708, v6709)
  t569 = concat(v6751, v6752, v6753, v6754, v6755, v6756, v6757, v6758, v6732, v6733, v6734, v6735, v6736, v6737, v6738, v6739)
  t570 = concat(v6762, v6763, v6764, v6765, v6766, v6767, v6768, v6769, v6743, v6744, v6745, v6746, v6747, v6748, v6749, v6750)
  t571 = extract<63:56>(v7893)
  t572 = extract<55:48>(v7893)
  t573 = extract<47:40>(v7893)
  t574 = extract<39:32>(v7893)
  t575 = extract<31:24>(v7893)
  t576 = extract<23:16>(v7893)
  t577 = extract<15:8>(v7893)
  t578 = extract<63:56>(v7883)
  t579 = extract<55:48>(v7883)
  t580 = extract<47:40>(v7883)
  t581 = extract<39:32>(v7883)
  t582 = extract<31:24>(v7883)
  t583 = extract<23:16>(v7883)
  t584 = extract<15:8>(v7883)
  t585 = extract<63:56>(v7891)
  t586 = extract<55:48>(v7891)
  t587 = extract<47:40>(v7891)
  t588 = extract<39:32>(v7891)
  t589 = extract<31:24>(v7891)
  t590 = extract<23:16>(v7891)
  t591 = extract<15:8>(v7891)
  t592 = extract<63:56>(v7881)
  t593 = extract<55:48>(v7881)
  t594 = extract<47:40>(v7881)
  t595 = extract<39:32>(v7881)
  t596 = extract<31:24>(v7881)
  t597 = extract<23:16>(v7881)
  t598 = extract<15:8>(v7881)
  t599 = extract<63:56>(v7885)
  t600 = extract<55:48>(v7885)
  t601 = extract<47:40>(v7885)
  t602 = extract<39:32>(v7885)
  t603 = extract<31:24>(v7885)
  t604 = extract<23:16>(v7885)
  t605 = extract<15:8>(v7885)
  t606 = extract<63:56>(v7899)
  t607 = extract<55:48>(v7899)
  t608 = extract<47:40>(v7899)
  t609 = extract<39:32>(v7899)
  t610 = extract<31:24>(v7899)
  t611 = extract<23:16>(v7899)
  t612 = extract<15:8>(v7899)
  t613 = extract<63:56>(v7895)
  t614 = extract<55:48>(v7895)
  t615 = extract<47:40>(v7895)
  t616 = extract<39:32>(v7895)
  t617 = extract<31:24>(v7895)
  t618 = extract<23:16>(v7895)
  t619 = extract<15:8>(v7895)
  t620 = extract<63:56>(v7897)
  t621 = extract<55:48>(v7897)
  t622 = extract<47:40>(v7897)
  t623 = extract<39:32>(v7897)
  t624 = extract<31:24>(v7897)
  t625 = extract<23:16>(v7897)
  t626 = extract<15:8>(v7897)
  t627 = extract<63:56>(v7879)
  t628 = extract<55:48>(v7879)
  t629 = extract<47:40>(v7879)
  t630 = extract<39:32>(v7879)
  t631 = extract<31:24>(v7879)
  t632 = extract<23:16>(v7879)
  t633 = extract<15:8>(v7879)
  t634 = extract<63:56>(v7903)
  t635 = extract<55:48>(v7903)
  t636 = extract<47:40>(v7903)
  t637 = extract<39:32>(v7903)
  t638 = extract<31:24>(v7903)
  t639 = extract<23:16>(v7903)
  t640 = extract<15:8>(v7903)
  t641 = extract<63:56>(v7877)
  t642 = extract<55:48>(v7877)
  t643 = extract<47:40>(v7877)
  t644 = extract<39:32>(v7877)
  t645 = extract<31:24>(v7877)
  t646 = extract<23:16>(v7877)
  t647 = extract<15:8>(v7877)
  t648 = extract<63:56>(v8431)
  t649 = extract<55:48>(v8431)
  t650 = extract<47:40>(v8431)
  t651 = extract<39:32>(v8431)
  t652 = extract<31:24>(v8431)
  t653 = extract<23:16>(v8431)
  t654 = extract<15:8>(v8431)
  t655 = extract<63:56>(v8642)
  t656 = extract<55:48>(v8642)
  t657 = extract<47:40>(v8642)
  t658 = extract<39:32>(v8642)
  t659 = extract<31:24>(v8642)
  t660 = extract<23:16>(v8642)
  t661 = extract<15:8>(v8642)
  t662 = extract<63:56>(v8640)
  t663 = extract<55:48>(v8640)
  t664 = extract<47:40>(v8640)
  t665 = extract<39:32>(v8640)
  t666 = extract<31:24>(v8640)
  t667 = extract<23:16>(v8640)
  t668 = extract<15:8>(v8640)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140231baa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a038c2: mov rbp, rsp
    rbp = v2770;

    // 0x141a038cc: mov rbx, qword ptr [r12 + 0x30]
    rbx = v2050;

    // 0x141a038d1: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141a038fd: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141a03930: imul rcx, rdi
    rcx = v2871;

    // 0x141a0396f: add rax, rcx
    rax = v2879;

    // 0x141a0398c: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x141a039e3: mov r11, rbx
    r11 = v2792;

    // 0x141a039e6: xor r11, rdx
    r11 = t1;

    // 0x141a039e9: imul r11, rdx
    r11 = t2;

    // 0x141a039ed: mov rcx, r11
    rcx = v3083;

    // 0x141a039f0: shr rcx, 0x3c
    rcx = t3;

    // 0x141a039f4: mov r10, r11
    r10 = v3083;

    // 0x141a039f7: shr r10, 0x20
    r10 = t4;

    // 0x141a039fb: shr r10, cl
    r10 = t5;

    // 0x141a039fe: add r9, r8
    r9 = v3064;

    // 0x141a03a01: xor r10, r11
    r10 = t6;

    // 0x141a03a04: imul r10, rdx
    r10 = t7;

    // 0x141a03a12: mov r8, rbx
    r8 = v2792;

    // 0x141a03a15: mov r14, rbx
    r14 = v2792;

    // 0x141a03a18: xor r8, rdx
    r8 = t8;

    // 0x141a03a1b: imul r8, rdx
    r8 = t9;

    // 0x141a03a1f: mov rcx, r8
    rcx = v3144;

    // 0x141a03a22: shr rcx, 0x3c
    rcx = t10;

    // 0x141a03a26: mov r11, r8
    r11 = v3144;

    // 0x141a03a29: shr r11, 0x20
    r11 = t11;

    // 0x141a03a2d: shr r11, cl
    r11 = t12;

    // 0x141a03a30: xor r11, r8
    r11 = t13;

    // 0x141a03a33: imul r11, rdx
    r11 = t14;

    // 0x141a03a37: xor r11, r10
    r11 = t15;

    // 0x141a03a44: add rsi, r11
    rsi = t16;

    // 0x141a03a51: xor rbx, r11
    rbx = t17;

    // 0x141a03a54: imul rbx, r11
    rbx = t18;

    // 0x141a03a58: mov rcx, rbx
    rcx = v3210;

    // 0x141a03a5b: shr rcx, 0x3c
    rcx = t19;

    // 0x141a03a5f: mov r8, rbx
    r8 = v3210;

    // 0x141a03a62: shr r8, 0x20
    r8 = t20;

    // 0x141a03a66: shr r8, cl
    r8 = t21;

    // 0x141a03a69: xor r8, rbx
    r8 = t22;

    // 0x141a03a6c: imul r8, r11
    r8 = t23;

    // 0x141a03a70: xor r8, r10
    r8 = t24;

    // 0x141a03a7d: mov rbx, r14
    rbx = v3135;

    // 0x141a03a80: mov r15, r14
    r15 = v3135;

    // 0x141a03a87: xor rbx, r11
    rbx = t25;

    // 0x141a03a8a: imul rbx, r11
    rbx = t26;

    // 0x141a03a8e: mov rcx, rbx
    rcx = v3281;

    // 0x141a03a91: shr rcx, 0x3c
    rcx = t27;

    // 0x141a03a95: mov r14, rbx
    r14 = v3281;

    // 0x141a03a98: shr r14, 0x20
    r14 = t28;

    // 0x141a03a9c: shr r14, cl
    r14 = t29;

    // 0x141a03aa9: xor rcx, r8
    rcx = t30;

    // 0x141a03aac: xor r14, rbx
    r14 = t31;

    // 0x141a03aaf: imul r14, r11
    r14 = t32;

    // 0x141a03ab3: xor r14, r10
    r14 = t33;

    // 0x141a03ac0: xor r8, r14
    r8 = t34;

    // 0x141a03ad8: or r8, rcx
    r8 = t35;

    // 0x141a03adb: sete bl
    rbx = t36;

    // 0x141a03ae8: xor r15, r14
    r15 = t37;

    // 0x141a03aeb: imul r15, r14
    r15 = t38;

    // 0x141a03aef: mov rcx, r15
    rcx = v3393;

    // 0x141a03af2: shr rcx, 0x3c
    rcx = t39;

    // 0x141a03af6: mov r8, r12
    r8 = v2673;

    // 0x141a03af9: mov r12, r15
    r12 = v3393;

    // 0x141a03afc: shr r12, 0x20
    r12 = t40;

    // 0x141a03b00: shr r12, cl
    r12 = t41;

    // 0x141a03b03: mov rcx, r8
    rcx = v3406;

    // 0x141a03b0d: mov rdx, qword ptr [r8]
    rdx = v2710;

    // 0x141a03b14: mov rdx, qword ptr [r8 + 8]
    rdx = v2048;

    // 0x141a03b24: mov rdx, qword ptr [r8 + 0x50]
    rdx = v2054;

    // 0x141a03b28: mov r8, qword ptr [r8 + 0xf0]
    r8 = v2406;

    // 0x141a03b2f: mov r13, qword ptr [rcx + 0x158]
    r13 = v2059;

    // 0x141a03b3a: mov r13, qword ptr [rcx + 0x170]
    r13 = v2049;

    // 0x141a03b4c: xor r12, r15
    r12 = t42;

    // 0x141a03b4f: imul r12, r14
    r12 = t43;

    // 0x141a03b53: xor r12, r10
    r12 = t44;

    // 0x141a03b66: sete r9b
    r9 = t45;

    // 0x141a03b74: mov r14, rdx
    r14 = v3476;

    // 0x141a03b77: mov r11, rdx
    r11 = v3476;

    // 0x141a03b7a: xor r11, rax
    r11 = t46;

    // 0x141a03b7d: imul r11, rax
    r11 = t47;

    // 0x141a03b81: mov rcx, r11
    rcx = v3567;

    // 0x141a03b84: shr rcx, 0x3c
    rcx = t48;

    // 0x141a03b88: mov r10, r11
    r10 = v3567;

    // 0x141a03b8b: shr r10, 0x20
    r10 = t49;

    // 0x141a03b8f: shr r10, cl
    r10 = t50;

    // 0x141a03b92: and r9d, ebx
    r9 = t51;

    // 0x141a03b95: imul r9, rsi
    r9 = t52;

    // 0x141a03b99: xor r10, r11
    r10 = t53;

    // 0x141a03b9c: imul r10, rax
    r10 = t54;

    // 0x141a03baa: mov r11, r14
    r11 = v3556;

    // 0x141a03bad: xor r11, rdx
    r11 = t55;

    // 0x141a03bb0: imul r11, rdx
    r11 = t56;

    // 0x141a03bb4: mov rcx, r11
    rcx = v3630;

    // 0x141a03bb7: shr rcx, 0x3c
    rcx = t57;

    // 0x141a03bbb: mov rax, r11
    rax = v3630;

    // 0x141a03bbe: shr rax, 0x20
    rax = t58;

    // 0x141a03bc2: shr rax, cl
    rax = t59;

    // 0x141a03bc5: xor rax, r11
    rax = t60;

    // 0x141a03bc8: imul rax, rdx
    rax = t61;

    // 0x141a03bcc: xor r10, rax
    r10 = t62;

    // 0x141a03bd9: mov r11, r14
    r11 = v3556;

    // 0x141a03bdc: xor r11, rdx
    r11 = t63;

    // 0x141a03bdf: imul r11, rdx
    r11 = t64;

    // 0x141a03be3: mov rcx, r11
    rcx = v3688;

    // 0x141a03be6: shr rcx, 0x3c
    rcx = t65;

    // 0x141a03bea: mov rbx, r11
    rbx = v3688;

    // 0x141a03bed: shr rbx, 0x20
    rbx = t66;

    // 0x141a03bf1: shr rbx, cl
    rbx = t67;

    // 0x141a03bfe: xor rcx, r10
    rcx = t68;

    // 0x141a03c01: xor rbx, r11
    rbx = t69;

    // 0x141a03c04: imul rbx, rdx
    rbx = t70;

    // 0x141a03c08: xor rbx, rax
    rbx = t71;

    // 0x141a03c15: xor r10, rbx
    r10 = t72;

    // 0x141a03c18: mov r12, qword ptr [rbp - 0x10]
    r12 = v2794;

    // 0x141a03c2f: sub rdx, r9
    rdx = t73;

    // 0x141a03c32: add rdx, 0xa7b42
    rdx = t74;

    // 0x141a03c39: imul rdx, rsi
    rdx = v3785;

    // 0x141a03c3d: or r10, rcx
    r10 = t75;

    // 0x141a03c40: sete bl
    rbx = t76;

    // 0x141a03c4d: mov r11, r14
    r11 = v3556;

    // 0x141a03c50: mov r15, r14
    r15 = v3556;

    // 0x141a03c57: xor r11, r10
    r11 = t77;

    // 0x141a03c5a: imul r11, r10
    r11 = t78;

    // 0x141a03c5e: mov rcx, r11
    rcx = v3830;

    // 0x141a03c61: shr rcx, 0x3c
    rcx = t79;

    // 0x141a03c65: mov r14, r11
    r14 = v3830;

    // 0x141a03c68: shr r14, 0x20
    r14 = t80;

    // 0x141a03c6c: shr r14, cl
    r14 = t81;

    // 0x141a03c6f: xor r14, r11
    r14 = t82;

    // 0x141a03c72: imul r14, r10
    r14 = t83;

    // 0x141a03c76: and dil, bl
    rdi = t84;

    // 0x141a03c79: xor r14, rax
    r14 = t85;

    // 0x141a03c8b: sete sil
    rsi = t86;

    // 0x141a03c8f: mov rbx, rsi
    rbx = v3901;

    // 0x141a03c92: movzx edi, dil
    rdi = t87;

    // 0x141a03ca0: mov r11, r15
    r11 = v3810;

    // 0x141a03ca3: xor r11, r10
    r11 = t88;

    // 0x141a03ca6: imul r11, r10
    r11 = t89;

    // 0x141a03caa: mov rcx, r11
    rcx = v3920;

    // 0x141a03cad: shr rcx, 0x3c
    rcx = t90;

    // 0x141a03cb1: mov rsi, r11
    rsi = v3920;

    // 0x141a03cb4: shr rsi, 0x20
    rsi = t91;

    // 0x141a03cb8: shr rsi, cl
    rsi = t92;

    // 0x141a03cbb: and ebx, edi
    rbx = t93;

    // 0x141a03cbd: mov r15, rbx
    r15 = v3950;

    // 0x141a03cc4: xor rsi, r11
    rsi = t94;

    // 0x141a03cc7: imul rsi, r10
    rsi = t95;

    // 0x141a03ccb: xor rsi, rax
    rsi = t96;

    // 0x141a03cd5: mov rax, qword ptr [rbp - 0x80]
    rax = v3437;

    // 0x141a03cd9: add rax, r9
    rax = t97;

    // 0x141a03ce0: add r9, rdx
    r9 = t98;

    // 0x141a03ce3: mov rdi, rsi
    rdi = v3981;

    // 0x141a03ce6: sub rdi, r9
    rdi = t99;

    // 0x141a03cf3: mov r10, r8
    r10 = v3478;

    // 0x141a03cf6: xor r10, rsi
    r10 = v4038;

    // 0x141a03cfd: mov rcx, r10
    rcx = v4049;

    // 0x141a03d04: mov rax, r10
    rax = v4049;

    // 0x141a03d18: add r13, rdi
    r13 = t100;

    // 0x141a03d28: mov rbx, r8
    rbx = v3478;

    // 0x141a03d2b: xor rbx, r10
    rbx = v4095;

    // 0x141a03d32: mov rcx, rbx
    rcx = v4106;

    // 0x141a03d39: mov rdi, rbx
    rdi = v4106;

    // 0x141a03d5b: mov rbx, r8
    rbx = v3478;

    // 0x141a03d5e: xor rbx, r10
    rbx = v4157;

    // 0x141a03d65: mov rcx, rbx
    rcx = v4168;

    // 0x141a03d6c: mov r14, rbx
    r14 = v4168;

    // 0x141a03d9a: imul r13, r15
    r13 = t101;

    // 0x141a03d9e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2900;

    // 0x141a03da7: add r9, r13
    r9 = t102;

    // 0x141a03db4: sub r11, r9
    r11 = t103;

    // 0x141a03dd5: mov r14, r8
    r14 = v3478;

    // 0x141a03dd8: xor r14, r10
    r14 = v4292;

    // 0x141a03ddf: mov rcx, r14
    rcx = v4303;

    // 0x141a03de6: mov r15, r14
    r15 = v4303;

    // 0x141a03e10: mov r14, rsi
    r14 = v4374;

    // 0x141a03e1d: xor r8, rsi
    r8 = v4378;

    // 0x141a03e24: mov rcx, r8
    rcx = v4387;

    // 0x141a03e2b: mov r10, r8
    r10 = v4387;

    // 0x141a03e3b: mov rdi, r14
    rdi = v4418;

    // 0x141a03e4c: sub r10, r9
    r10 = t104;

    // 0x141a03e4f: sub r10, r11
    r10 = v4456;

    // 0x141a03e5c: add rsi, r10
    rsi = t105;

    // 0x141a03e69: mov r12, qword ptr [rbp - 0x60]
    r12 = v3556;

    // 0x141a03e6d: mov r14, r12
    r14 = v4484;

    // 0x141a03e70: xor r14, rbx
    r14 = t106;

    // 0x141a03e73: imul r14, rbx
    r14 = t107;

    // 0x141a03e77: mov rcx, r14
    rcx = v4495;

    // 0x141a03e7a: shr rcx, 0x3c
    rcx = t108;

    // 0x141a03e7e: mov r8, r14
    r8 = v4495;

    // 0x141a03e81: shr r8, 0x20
    r8 = t109;

    // 0x141a03e85: shr r8, cl
    r8 = t110;

    // 0x141a03e94: lea rcx, [r9 + rax]
    rcx = v4248;

    // 0x141a03ea2: sub rax, rcx
    rax = t111;

    // 0x141a03ea5: xor r8, r14
    r8 = t112;

    // 0x141a03ea8: imul r8, rbx
    r8 = t113;

    // 0x141a03eb6: mov r14, r12
    r14 = v4484;

    // 0x141a03eb9: mov rdi, r12
    rdi = v4484;

    // 0x141a03ebc: xor r14, rbx
    r14 = t114;

    // 0x141a03ebf: imul r14, rbx
    r14 = t115;

    // 0x141a03ec3: mov rcx, r14
    rcx = v4577;

    // 0x141a03ec6: shr rcx, 0x3c
    rcx = t116;

    // 0x141a03eca: mov r15, r14
    r15 = v4577;

    // 0x141a03ecd: shr r15, 0x20
    r15 = t117;

    // 0x141a03ed1: shr r15, cl
    r15 = t118;

    // 0x141a03ed4: xor r15, r14
    r15 = t119;

    // 0x141a03ed7: imul r15, rbx
    r15 = t120;

    // 0x141a03edb: xor r15, r8
    r15 = t121;

    // 0x141a03ee8: xor rbx, r15
    rbx = t122;

    // 0x141a03ef5: mov r15, r12
    r15 = v4484;

    // 0x141a03ef8: xor r15, r14
    r15 = t123;

    // 0x141a03efb: imul r15, r14
    r15 = t124;

    // 0x141a03eff: mov rcx, r15
    rcx = v4644;

    // 0x141a03f02: shr rcx, 0x3c
    rcx = t125;

    // 0x141a03f06: mov r12, r15
    r12 = v4644;

    // 0x141a03f09: shr r12, 0x20
    r12 = t126;

    // 0x141a03f0d: shr r12, cl
    r12 = t127;

    // 0x141a03f10: xor r12, r15
    r12 = t128;

    // 0x141a03f13: imul r12, r14
    r12 = t129;

    // 0x141a03f17: xor r12, r8
    r12 = t130;

    // 0x141a03f24: xor rcx, r12
    rcx = t131;

    // 0x141a03f27: mov r15, qword ptr [rbp - 8]
    r15 = v2988;

    // 0x141a03f2e: mov r10, qword ptr [rbp - 0x10]
    r10 = v2794;

    // 0x141a03f41: or rcx, rbx
    rcx = t132;

    // 0x141a03f44: sete bl
    rbx = t133;

    // 0x141a03f47: and bl, r15b
    rbx = t134;

    // 0x141a03f4a: mov r14, rdi
    r14 = v4568;

    // 0x141a03f57: xor r14, r12
    r14 = t135;

    // 0x141a03f5a: imul r14, r12
    r14 = t136;

    // 0x141a03f5e: mov rcx, r14
    rcx = v4757;

    // 0x141a03f61: shr rcx, 0x3c
    rcx = t137;

    // 0x141a03f65: mov r15, r14
    r15 = v4757;

    // 0x141a03f68: shr r15, 0x20
    r15 = t138;

    // 0x141a03f6c: shr r15, cl
    r15 = t139;

    // 0x141a03f6f: xor r15, r14
    r15 = t140;

    // 0x141a03f72: imul r15, r12
    r15 = t141;

    // 0x141a03f76: xor r15, r8
    r15 = t142;

    // 0x141a03f8c: sete r14b
    r14 = t143;

    // 0x141a03f96: mov r12, r14
    r12 = v4820;

    // 0x141a03faa: mov r14, rdi
    r14 = v4568;

    // 0x141a03fad: xor r14, rbx
    r14 = t144;

    // 0x141a03fb0: imul r14, rbx
    r14 = t145;

    // 0x141a03fb4: mov rcx, r14
    rcx = v4851;

    // 0x141a03fb7: shr rcx, 0x3c
    rcx = t146;

    // 0x141a03fbb: mov r15, r14
    r15 = v4851;

    // 0x141a03fbe: shr r15, 0x20
    r15 = t147;

    // 0x141a03fc2: shr r15, cl
    r15 = t148;

    // 0x141a03fc5: xor r15, r14
    r15 = t149;

    // 0x141a03fc8: imul r15, rbx
    r15 = t150;

    // 0x141a03fcc: xor r15, r8
    r15 = t151;

    // 0x141a03fcf: sub r15, r9
    r15 = t152;

    // 0x141a03fd2: sub r15, r11
    r15 = v4898;

    // 0x141a03fd5: sub r15, rsi
    r15 = v4906;

    // 0x141a03fd8: sub r15, rax
    r15 = v4914;

    // 0x141a03fe5: add rcx, r15
    rcx = t153;

    // 0x141a03fe8: add rdx, qword ptr [rbp - 0x78]
    rdx = t154;

    // 0x141a03fec: add rdx, r13
    rdx = t155;

    // 0x141a03fef: add rdx, qword ptr [rbp - 0x20]
    rdx = v4948;

    // 0x141a03ff3: add rdx, rax
    rdx = v4956;

    // 0x141a04000: add rax, rdx
    rax = t156;

    // 0x141a04007: add rax, rcx
    rax = v4974;

    // 0x141a04041: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3480;

    // 0x141a04045: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3450;

    // 0x141a04049: sub rcx, rdx
    rcx = t157;

    // 0x141a04058: mov r9, qword ptr [rbp - 0x70]
    r9 = v3950;

    // 0x141a0405c: or r15, r9
    r15 = v5086;

    // 0x141a0405f: mov r8, r15
    r8 = v5088;

    // 0x141a04062: imul r8, rcx
    r8 = t158;

    // 0x141a0406a: mov r14, rdi
    r14 = v4568;

    // 0x141a0406d: sub r14, rdx
    r14 = t159;

    // 0x141a04070: mov rax, qword ptr [rbp - 0x38]
    rax = v2829;

    // 0x141a04077: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3135;

    // 0x141a0407b: sub rdi, rsi
    rdi = t160;

    // 0x141a0407e: lea rcx, [r8 + rdx]
    rcx = t161;

    // 0x141a04086: sub rdx, rsi
    rdx = t162;

    // 0x141a040a0: add rdi, rsi
    rdi = t163;

    // 0x141a040a3: mov r11, r15
    r11 = v5088;

    // 0x141a040a6: imul r11, rdi
    r11 = t164;

    // 0x141a040aa: sub rdx, r11
    rdx = t165;

    // 0x141a040b1: sub rdi, r11
    rdi = t166;

    // 0x141a040b8: add r11, rcx
    r11 = t167;

    // 0x141a040bb: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3463;

    // 0x141a040c2: mov r8, qword ptr [rbp - 0x28]
    r8 = v3757;

    // 0x141a040c6: imul rcx, r8
    rcx = v5237;

    // 0x141a040ec: mov rdx, rbx
    rdx = v5016;

    // 0x141a040f9: imul r13, r9
    r13 = t168;

    // 0x141a040fd: mov rsi, r9
    rsi = v5086;

    // 0x141a04100: add r10, r13
    r10 = t169;

    // 0x141a04103: add r13, rcx
    r13 = t170;

    // 0x141a04106: neg r13
    r13 = t171;

    // 0x141a04109: mov rbx, r13
    rbx = v5320;

    // 0x141a0410c: sub rbx, rdi
    rbx = t172;

    // 0x141a0411c: add rbx, rcx
    rbx = t173;

    // 0x141a04137: mov rax, r8
    rax = v5245;

    // 0x141a0413a: imul rdx, r8
    rdx = v5362;

    // 0x141a04148: imul rax, rcx
    rax = v5370;

    // 0x141a04159: imul rcx, rsi
    rcx = t174;

    // 0x141a04161: sub rax, rcx
    rax = t175;

    // 0x141a0416e: add rcx, rax
    rcx = t176;

    // 0x141a04171: mov r12, qword ptr [rbp - 0xa8]
    r12 = v4266;

    // 0x141a04180: sub rax, rcx
    rax = v5401;

    // 0x141a0418d: add rsi, rax
    rsi = t177;

    // 0x141a04190: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4418;

    // 0x141a0419c: sub rax, rsi
    rax = v5436;

    // 0x141a041a9: add rsi, rax
    rsi = t178;

    // 0x141a041ac: mov r8, qword ptr [rbp - 0x68]
    r8 = v4713;

    // 0x141a041bb: sub rax, rsi
    rax = v5471;

    // 0x141a041c8: add rdi, rax
    rdi = t179;

    // 0x141a041cf: sub r13, rbx
    r13 = v5320;

    // 0x141a041d2: mov rsi, r13
    rsi = v5528;

    // 0x141a041d9: add r9, r13
    r9 = t180;

    // 0x141a041dc: sub r9, rsi
    r9 = v5542;

    // 0x141a041e3: sub r13, rsi
    r13 = v5528;

    // 0x141a041e6: sub r13, r9
    r13 = v5562;

    // 0x141a041e9: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4820;

    // 0x141a041ff: or rcx, r8
    rcx = v5489;

    // 0x141a04202: or rcx, qword ptr [rbp - 0x18]
    rcx = v4418;

    // 0x141a04206: mov r8, qword ptr [rbp - 0x40]
    r8 = v5097;

    // 0x141a0420a: sub r14, r8
    r14 = t181;

    // 0x141a0420d: mov rax, qword ptr [rbp - 0x50]
    rax = v5058;

    // 0x141a04211: sub rax, r8
    rax = t182;

    // 0x141a04218: mov r8, qword ptr [rbp - 0x10]
    r8 = v5142;

    // 0x141a0421c: add r8, r14
    r8 = v5637;

    // 0x141a0421f: sub rax, r14
    rax = v5625;

    // 0x141a04226: add rax, r8
    rax = v5639;

    // 0x141a04229: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3406;

    // 0x141a04230: mov r8, qword ptr [rbp - 8]
    r8 = v4986;

    // 0x141a0423b: mov rax, qword ptr [rbp - 0x48]
    rax = v5189;

    // 0x141a04249: add rax, r8
    rax = t183;

    // 0x141a04250: mov r8, qword ptr [rbp - 0x58]
    r8 = v5208;

    // 0x141a04254: sub r8, rax
    r8 = v5709;

    // 0x141a04257: add r11, rax
    r11 = v5227;

    // 0x141a0425a: mov rax, r8
    rax = v5711;

    // 0x141a04261: add r11, rax
    r11 = v5719;

    // 0x141a04268: add r10, rbx
    r10 = v5304;

    // 0x141a0426b: add r10, rsi
    r10 = v5752;

    // 0x141a0426e: add r10, r9
    r10 = v5760;

    // 0x141a04271: add r13, r10
    r13 = v5768;

    // 0x141a04278: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3493;

    // 0x141a0427f: mov rax, qword ptr [rbp - 0x60]
    rax = v3556;

    // 0x141a04283: sub rsi, rax
    rsi = t184;

    // 0x141a04286: mov r9, qword ptr [rbp - 0x90]
    r9 = v5279;

    // 0x141a0428d: sub r9, rax
    r9 = t185;

    // 0x141a04290: imul r15, rsi
    r15 = t186;

    // 0x141a04294: sub r9, r15
    r9 = t187;

    // 0x141a042a1: add r9, r8
    r9 = t188;

    // 0x141a042a8: add rax, r15
    rax = t189;

    // 0x141a042ab: sub rsi, r15
    rsi = t190;

    // 0x141a042ae: add rax, r9
    rax = v5843;

    // 0x141a042b1: sub rsi, r9
    rsi = v5851;

    // 0x141a042b8: add rsi, rax
    rsi = v5859;

    // 0x141a042c2: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3437;

    // 0x141a042c6: mov r9, qword ptr [rbp - 0x20]
    r9 = v5025;

    // 0x141a042da: add rax, qword ptr [rbp - 0xb0]
    rax = t191;

    // 0x141a042e1: imul rax, qword ptr [rbp - 0x70]
    rax = t192;

    // 0x141a042e6: sub rcx, rax
    rcx = t193;

    // 0x141a042e9: mov rsi, rcx
    rsi = v5932;

    // 0x141a042f6: add rcx, rsi
    rcx = t194;

    // 0x141a042fe: add rax, r9
    rax = t195;

    // 0x141a0430b: add rsi, rax
    rsi = t196;

    // 0x141a0430e: add rsi, rcx
    rsi = v5966;

    // 0x141a04322: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3001;

    // 0x141a0432c: add rax, qword ptr [rbp - 0x78]
    rax = t197;

    // 0x141a0433a: add rdx, qword ptr [rbp - 0x38]
    rdx = t198;

    // 0x141a0433e: add rdx, qword ptr [rbp - 0x30]
    rdx = v6032;

    // 0x141a04342: add rdx, qword ptr [rbp - 0x28]
    rdx = v6040;

    // 0x141a04346: add rdx, qword ptr [rbp - 0x98]
    rdx = v6048;

    // 0x141a0434d: add rdx, qword ptr [rbp - 0x88]
    rdx = v6056;

    // 0x141a0435e: add rax, rdx
    rax = t199;

    // 0x141a04361: add rax, qword ptr [rbp - 8]
    rax = t200;

    // 0x141a04365: mov r12, rdi
    r12 = v5667;

    // 0x141a0436f: pop rbp
    rbp = v2057;

    // 0x14043505f: mov rsp, r12
    rsp = v6090;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5659;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5733;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5776;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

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
    rdx = v5879;

    // 0x14038d2f8: pop rax
    rax = v6150;

    // 0x14038d313: pop rax
    rax = v6418;

    // 0x14038d3d5: pop rbx
    rbx = v6168;

    // 0x14038d3d6: pop rax
    rax = v6465;

    // 0x141aa56ff: mov rax, qword ptr [r12 + 0xb8]
    rax = v6527;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v6843;

    // 0x14038efcd: mov rsp, r12
    rsp = v6810;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t201;
    zmm0 = t202;
    zmm0 = t203;
    zmm0 = t204;
    zmm0 = t205;
    zmm0 = t206;
    zmm0 = t207;
    zmm0 = t208;
    zmm0 = t209;
    zmm0 = t210;

    // 0x14038f004: mov r12, rsp
    r12 = v6883;

    // 0x1401ad490: mov rax, qword ptr [r12]
    rax = v6118;

    // 0x1401ad494: mov rdx, qword ptr [r12 + 0x28]
    rdx = v6124;

    // 0x1401ad499: mov rsi, qword ptr [r12 + 0x40]
    rsi = v6128;

    // 0x1401ad49e: mov rdi, qword ptr [r12 + 0x48]
    rdi = v6130;

    // 0x1401ad4a3: mov r8, qword ptr [r12 + 0x80]
    r8 = v6138;

    // 0x1401ad4bb: mov r10, qword ptr [r12 + 0xf0]
    r10 = v6152;

    // 0x1401ad4c3: mov r11, qword ptr [r12 + 0xf8]
    r11 = v6154;

    // 0x1401ad4cb: mov rbx, qword ptr [r12 + 0x118]
    rbx = v6160;

    // 0x1401ad4d3: mov r14, qword ptr [r12 + 0x148]
    r14 = v6540;

    // 0x1401ad4db: mov r15, qword ptr [r12 + 0x150]
    r15 = v6170;

    // 0x1401ad4ed: xor r13, qword ptr [r12 + 0x168]
    r13 = t211;

    // 0x1404843ed: mov rbp, qword ptr [r12 + 0x190]
    rbp = v8146;

    // 0x14205cae3: mov rcx, qword ptr [r12 + 0x190]
    rcx = v8170;

    // 0x14047694e: mov rbp, qword ptr [r12 + 0x190]
    rbp = v8200;

    // 0x14047695a: mov cr8, rax
    cr8 = v8224;

    // 0x140138ed0: mov rdx, qword ptr [r12 + 0x150]
    rdx = v7877;

    // 0x1403e23f4: mov rbp, qword ptr [r12 + 0x194]
    rbp = v8250;

    // 0x1403e23fc: mov rax, qword ptr [r12 + 0xa0]
    rax = v8068;

    // 0x1401abba4: mov rbp, rsp
    rbp = v8341;

    // 0x1401abba8: mov rdx, qword ptr [r12 + 0x28]
    rdx = v6124;

    // 0x1401abbad: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v8068;

    // 0x1401abbc6: mov rdi, qword ptr [r12 + 0x150]
    rdi = v7877;

    // 0x1401abbfb: cmovne r10, r9
    r10 = v8379;

    // 0x1401abbff: cmovne r11, r9
    r11 = v8390;

    // 0x1401abc0a: cmove r8, r14
    r8 = v8392;

    // 0x1401abc0e: mov r11, qword ptr [r12 + 0x40]
    r11 = v8044;

    // 0x1401abc19: cmove rdx, qword ptr [r12 + 0x148]
    rdx = v7903;

    // 0x1401abc22: cmovne r11, qword ptr [r12 + 0xe0]
    r11 = v8417;

    // 0x1401abc39: cmove r14, r10
    r14 = v8435;

    // 0x1401abc44: cmovne rsi, r9
    rsi = v8460;

    // 0x1401abc85: pop rbp
    rbp = v8272;

    // 0x1403cb3a1: mov rsp, r12
    rsp = v7858;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v8458;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v8431;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v8044;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = 0x0;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v8433;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v8377;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v8098;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v8187;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v8111;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v7903;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v7877;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v8411;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8596;

    // 0x14014ff7b: mov rax, rcx
    rax = v8590;

    // 0x14014ff88: mov r10, rsi
    r10 = v8724;

    // 0x14014ff8b: imul r10, r8
    r10 = t212;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8732;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t213;

    // 0x14014ff96: mov rcx, r10
    rcx = v8732;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t214;

    // 0x14014ff9d: shr rbx, cl
    rbx = t215;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8646;

    // 0x14014ffa3: xor rbx, r10
    rbx = t216;

    // 0x14014ffa6: imul rbx, r8
    rbx = t217;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t218;

    // 0x14014ffb1: or rax, r9
    rax = v8620;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t219;

    // 0x14014ffc9: neg rcx
    rcx = t220;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t221;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t222;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t223;

    // 0x14014fff8: imul rdx, rbx
    rdx = t224;

    // 0x140150003: sub r9, rdx
    r9 = t225;

    // 0x140150006: mov rdx, rax
    rdx = v8788;

    // 0x140150009: call r9
    rsp = 0x7fff001fef08;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t226;
    *(uint8_t*)0x7fff001fee4e = t227;
    *(uint8_t*)0x7fff001fee4d = t228;
    *(uint8_t*)0x7fff001fee4c = t229;
    *(uint8_t*)0x7fff001fee4b = t230;
    *(uint8_t*)0x7fff001fee4a = t231;
    *(uint8_t*)0x7fff001fee49 = t232;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t233;
    *(uint8_t*)0x7fff001fee76 = t234;
    *(uint8_t*)0x7fff001fee75 = t235;
    *(uint8_t*)0x7fff001fee74 = t236;
    *(uint8_t*)0x7fff001fee73 = t237;
    *(uint8_t*)0x7fff001fee72 = t238;
    *(uint8_t*)0x7fff001fee71 = t239;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t240;
    *(uint8_t*)0x7fff001fee96 = t241;
    *(uint8_t*)0x7fff001fee95 = t242;
    *(uint8_t*)0x7fff001fee94 = t243;
    *(uint8_t*)0x7fff001fee93 = t244;
    *(uint8_t*)0x7fff001fee92 = t245;
    *(uint8_t*)0x7fff001fee91 = t246;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t247;
    *(uint8_t*)0x7fff001feece = t248;
    *(uint8_t*)0x7fff001feecd = t249;
    *(uint8_t*)0x7fff001feecc = t250;
    *(uint8_t*)0x7fff001feecb = t251;
    *(uint8_t*)0x7fff001feeca = t252;
    *(uint8_t*)0x7fff001feec9 = t253;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t254;
    *(uint8_t*)0x7fff001fee26 = t255;
    *(uint8_t*)0x7fff001fee25 = t256;
    *(uint8_t*)0x7fff001fee24 = t257;
    *(uint8_t*)0x7fff001fee23 = t258;
    *(uint8_t*)0x7fff001fee22 = t259;
    *(uint8_t*)0x7fff001fee21 = t260;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t261;
    *(uint8_t*)0x7fff001fef2e = t262;
    *(uint8_t*)0x7fff001fef2d = t263;
    *(uint8_t*)0x7fff001fef2c = t264;
    *(uint8_t*)0x7fff001fef2b = t265;
    *(uint8_t*)0x7fff001fef2a = t266;
    *(uint8_t*)0x7fff001fef29 = t267;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t268;
    *(uint8_t*)0x7fff001fef3e = t269;
    *(uint8_t*)0x7fff001fef3d = t270;
    *(uint8_t*)0x7fff001fef3c = t271;
    *(uint8_t*)0x7fff001fef3b = t272;
    *(uint8_t*)0x7fff001fef3a = t273;
    *(uint8_t*)0x7fff001fef39 = t274;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t275;
    *(uint8_t*)0x7fff001fef46 = t276;
    *(uint8_t*)0x7fff001fef45 = t277;
    *(uint8_t*)0x7fff001fef44 = t278;
    *(uint8_t*)0x7fff001fef43 = t279;
    *(uint8_t*)0x7fff001fef42 = t280;
    *(uint8_t*)0x7fff001fef41 = t281;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t282;
    *(uint8_t*)0x7fff001fef66 = t283;
    *(uint8_t*)0x7fff001fef65 = t284;
    *(uint8_t*)0x7fff001fef64 = t285;
    *(uint8_t*)0x7fff001fef63 = t286;
    *(uint8_t*)0x7fff001fef62 = t287;
    *(uint8_t*)0x7fff001fef61 = t288;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t289;
    *(uint8_t*)0x7fff001fef96 = t290;
    *(uint8_t*)0x7fff001fef95 = t291;
    *(uint8_t*)0x7fff001fef94 = t292;
    *(uint8_t*)0x7fff001fef93 = t293;
    *(uint8_t*)0x7fff001fef92 = t294;
    *(uint8_t*)0x7fff001fef91 = t295;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t296;
    *(uint8_t*)0x7fff001fef9e = t297;
    *(uint8_t*)0x7fff001fef9d = t298;
    *(uint8_t*)0x7fff001fef9c = t299;
    *(uint8_t*)0x7fff001fef9b = t300;
    *(uint8_t*)0x7fff001fef9a = t301;
    *(uint8_t*)0x7fff001fef99 = t302;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t303;
    *(uint8_t*)0x7fff001fefb6 = t304;
    *(uint8_t*)0x7fff001fefb5 = t305;
    *(uint8_t*)0x7fff001fefb4 = t306;
    *(uint8_t*)0x7fff001fefb3 = t307;
    *(uint8_t*)0x7fff001fefb2 = t308;
    *(uint8_t*)0x7fff001fefb1 = t309;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14043d08a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140231bbb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140231bcc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141a038c1: push rbp
    *(uint8_t*)0x7fff001fee37 = t282;
    *(uint8_t*)0x7fff001fee36 = t283;
    *(uint8_t*)0x7fff001fee35 = t284;
    *(uint8_t*)0x7fff001fee34 = t285;
    *(uint8_t*)0x7fff001fee33 = t286;
    *(uint8_t*)0x7fff001fee32 = t287;
    *(uint8_t*)0x7fff001fee31 = t288;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a038e3: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6d5c4e60dae5cf7;

    // 0x141a038f6: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6d5c4e60dae5cf8;

    // 0x141a03905: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2829;

    // 0x141a03940: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdd09945f16a3a3a0;

    // 0x141a0396b: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2900;

    // 0x141a0397e: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x141a03982: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb368f9415dd934b6;

    // 0x141a03988: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2988;

    // 0x141a03994: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v3001;

    // 0x141a03a83: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t310;
    *(uint8_t*)0x7fff001fedde = t311;
    *(uint8_t*)0x7fff001feddd = t312;
    *(uint8_t*)0x7fff001feddc = t313;
    *(uint8_t*)0x7fff001feddb = t314;
    *(uint8_t*)0x7fff001fedda = t315;
    *(uint8_t*)0x7fff001fedd9 = t316;
    *(uint64_t*)0x7fff001fedd8 = v3135;

    // 0x141a03b06: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v3406;

    // 0x141a03b10: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3437;

    // 0x141a03b18: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t317;
    *(uint8_t*)0x7fff001fede6 = t318;
    *(uint8_t*)0x7fff001fede5 = t319;
    *(uint8_t*)0x7fff001fede4 = t320;
    *(uint8_t*)0x7fff001fede3 = t321;
    *(uint8_t*)0x7fff001fede2 = t322;
    *(uint8_t*)0x7fff001fede1 = t323;
    *(uint64_t*)0x7fff001fede0 = v3450;

    // 0x141a03b20: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3463;

    // 0x141a03b36: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t324;
    *(uint8_t*)0x7fff001fedee = t325;
    *(uint8_t*)0x7fff001feded = t326;
    *(uint8_t*)0x7fff001fedec = t327;
    *(uint8_t*)0x7fff001fedeb = t328;
    *(uint8_t*)0x7fff001fedea = t329;
    *(uint8_t*)0x7fff001fede9 = t330;
    *(uint64_t*)0x7fff001fede8 = v3480;

    // 0x141a03b41: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t331;
    *(uint8_t*)0x7fff001fed76 = t332;
    *(uint8_t*)0x7fff001fed75 = t333;
    *(uint8_t*)0x7fff001fed74 = t334;
    *(uint8_t*)0x7fff001fed73 = t335;
    *(uint8_t*)0x7fff001fed72 = t336;
    *(uint8_t*)0x7fff001fed71 = t337;
    *(uint64_t*)0x7fff001fed70 = v3493;

    // 0x141a03b48: mov qword ptr [rax + r11], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1a;
    *(uint8_t*)0x7fff001ff009 = 0x6;
    *(uint64_t*)0x7fff001ff008 = v3112;

    // 0x141a03b63: cmp r12, rax
    *(bytes<0>*)<sym> = t338;

    // 0x141a03b92: and r9d, ebx
    *(bytes<0>*)<sym> = t339;

    // 0x141a03c21: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3757;

    // 0x141a03c53: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t340;
    *(uint8_t*)0x7fff001fedd6 = t341;
    *(uint8_t*)0x7fff001fedd5 = t342;
    *(uint8_t*)0x7fff001fedd4 = t343;
    *(uint8_t*)0x7fff001fedd3 = t344;
    *(uint8_t*)0x7fff001fedd2 = t345;
    *(uint8_t*)0x7fff001fedd1 = t346;
    *(uint64_t*)0x7fff001fedd0 = v3556;

    // 0x141a03c88: cmp r14, rcx
    *(bytes<0>*)<sym> = t347;

    // 0x141a03c92: movzx edi, dil
    *(bytes<0>*)<sym> = t348;
    *(bytes<0>*)<sym> = t349;

    // 0x141a03cbb: and ebx, edi
    *(bytes<0>*)<sym> = t350;

    // 0x141a03cc0: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t351;
    *(uint8_t*)0x7fff001fedc6 = t352;
    *(uint8_t*)0x7fff001fedc5 = t353;
    *(uint8_t*)0x7fff001fedc4 = t354;
    *(uint8_t*)0x7fff001fedc3 = t355;
    *(uint8_t*)0x7fff001fedc2 = t356;
    *(uint8_t*)0x7fff001fedc1 = t357;
    *(uint64_t*)0x7fff001fedc0 = v3950;

    // 0x141a03cce: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t358;
    *(uint8_t*)0x7fff001fed86 = t359;
    *(uint8_t*)0x7fff001fed85 = t360;
    *(uint8_t*)0x7fff001fed84 = t361;
    *(uint8_t*)0x7fff001fed83 = t362;
    *(uint8_t*)0x7fff001fed82 = t363;
    *(uint8_t*)0x7fff001fed81 = t364;
    *(uint64_t*)0x7fff001fed80 = v3981;

    // 0x141a03cdc: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t365;
    *(uint8_t*)0x7fff001fedbe = t366;
    *(uint8_t*)0x7fff001fedbd = t367;
    *(uint8_t*)0x7fff001fedbc = t368;
    *(uint8_t*)0x7fff001fedbb = t369;
    *(uint8_t*)0x7fff001fedba = t370;
    *(uint8_t*)0x7fff001fedb9 = t371;
    *(uint64_t*)0x7fff001fedb8 = v4001;

    // 0x141a03dba: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v4266;

    // 0x141a03e09: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x862c4520569ed64f;

    // 0x141a03e3e: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v4418;

    // 0x141a03e90: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4528;

    // 0x141a03f39: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v4713;

    // 0x141a03f83: cmp r15, rcx
    *(bytes<0>*)<sym> = t372;

    // 0x141a03f99: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v4820;

    // 0x141a0400a: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t373;
    *(uint8_t*)0x7fff001fee2e = t374;
    *(uint8_t*)0x7fff001fee2d = t375;
    *(uint8_t*)0x7fff001fee2c = t376;
    *(uint8_t*)0x7fff001fee2b = t377;
    *(uint8_t*)0x7fff001fee2a = t378;
    *(uint8_t*)0x7fff001fee29 = t379;
    *(uint64_t*)0x7fff001fee28 = v4986;

    // 0x141a04035: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5025;

    // 0x141a0404c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t380;
    *(uint8_t*)0x7fff001fede6 = t381;
    *(uint8_t*)0x7fff001fede5 = t382;
    *(uint8_t*)0x7fff001fede4 = t383;
    *(uint8_t*)0x7fff001fede3 = t384;
    *(uint8_t*)0x7fff001fede2 = t385;
    *(uint8_t*)0x7fff001fede1 = t386;
    *(uint64_t*)0x7fff001fede0 = v5058;

    // 0x141a04066: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t387;
    *(uint8_t*)0x7fff001fedf6 = t388;
    *(uint8_t*)0x7fff001fedf5 = t389;
    *(uint8_t*)0x7fff001fedf4 = t390;
    *(uint8_t*)0x7fff001fedf3 = t391;
    *(uint8_t*)0x7fff001fedf2 = t392;
    *(uint8_t*)0x7fff001fedf1 = t393;
    *(uint64_t*)0x7fff001fedf0 = v5097;

    // 0x141a04082: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t394;
    *(uint8_t*)0x7fff001fee26 = t395;
    *(uint8_t*)0x7fff001fee25 = t396;
    *(uint8_t*)0x7fff001fee24 = t397;
    *(uint8_t*)0x7fff001fee23 = t398;
    *(uint8_t*)0x7fff001fee22 = t399;
    *(uint8_t*)0x7fff001fee21 = t400;
    *(uint64_t*)0x7fff001fee20 = v5142;

    // 0x141a040ad: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t401;
    *(uint8_t*)0x7fff001fedee = t402;
    *(uint8_t*)0x7fff001feded = t403;
    *(uint8_t*)0x7fff001fedec = t404;
    *(uint8_t*)0x7fff001fedeb = t405;
    *(uint8_t*)0x7fff001fedea = t406;
    *(uint8_t*)0x7fff001fede9 = t407;
    *(uint64_t*)0x7fff001fede8 = v5189;

    // 0x141a040b4: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t408;
    *(uint8_t*)0x7fff001fedde = t409;
    *(uint8_t*)0x7fff001feddd = t410;
    *(uint8_t*)0x7fff001feddc = t411;
    *(uint8_t*)0x7fff001feddb = t412;
    *(uint8_t*)0x7fff001fedda = t413;
    *(uint8_t*)0x7fff001fedd9 = t414;
    *(uint64_t*)0x7fff001fedd8 = v5208;

    // 0x141a040f2: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v5279;

    // 0x141a0415d: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t415;
    *(uint8_t*)0x7fff001fedfe = t416;
    *(uint8_t*)0x7fff001fedfd = t417;
    *(uint8_t*)0x7fff001fedfc = t418;
    *(uint8_t*)0x7fff001fedfb = t419;
    *(uint8_t*)0x7fff001fedfa = t420;
    *(uint8_t*)0x7fff001fedf9 = t421;
    *(uint64_t*)0x7fff001fedf8 = v5386;

    // 0x141a0417c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5421;

    // 0x141a04198: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v5456;

    // 0x141a041b4: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v5491;

    // 0x141a041f8: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v5584;

    // 0x141a04234: mov qword ptr [rdi], r8
    *(uint8_t*)0x7fff001fee47 = t422;
    *(uint8_t*)0x7fff001fee46 = t423;
    *(uint8_t*)0x7fff001fee45 = t424;
    *(uint8_t*)0x7fff001fee44 = t425;
    *(uint8_t*)0x7fff001fee43 = t426;
    *(uint8_t*)0x7fff001fee42 = t427;
    *(uint8_t*)0x7fff001fee41 = t428;
    *(uint64_t*)0x7fff001fee40 = v5669;

    // 0x141a04237: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t429;
    *(uint8_t*)0x7fff001fee4e = t430;
    *(uint8_t*)0x7fff001fee4d = t431;
    *(uint8_t*)0x7fff001fee4c = t432;
    *(uint8_t*)0x7fff001fee4b = t433;
    *(uint8_t*)0x7fff001fee4a = t434;
    *(uint8_t*)0x7fff001fee49 = t435;
    *(uint64_t*)0x7fff001fee48 = v5659;

    // 0x141a04264: mov qword ptr [rdi + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t436;
    *(uint8_t*)0x7fff001fee76 = t437;
    *(uint8_t*)0x7fff001fee75 = t438;
    *(uint8_t*)0x7fff001fee74 = t439;
    *(uint8_t*)0x7fff001fee73 = t440;
    *(uint8_t*)0x7fff001fee72 = t441;
    *(uint8_t*)0x7fff001fee71 = t442;
    *(uint64_t*)0x7fff001fee70 = v5733;

    // 0x141a04274: mov qword ptr [rdi + 0x48], r13
    *(uint8_t*)0x7fff001fee8f = t443;
    *(uint8_t*)0x7fff001fee8e = t444;
    *(uint8_t*)0x7fff001fee8d = t445;
    *(uint8_t*)0x7fff001fee8c = t446;
    *(uint8_t*)0x7fff001fee8b = t447;
    *(uint8_t*)0x7fff001fee8a = t448;
    *(uint8_t*)0x7fff001fee89 = t449;
    *(uint64_t*)0x7fff001fee88 = v5776;

    // 0x141a042bb: mov qword ptr [rdi + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t450;
    *(uint8_t*)0x7fff001fefb6 = t451;
    *(uint8_t*)0x7fff001fefb5 = t452;
    *(uint8_t*)0x7fff001fefb4 = t453;
    *(uint8_t*)0x7fff001fefb3 = t454;
    *(uint8_t*)0x7fff001fefb2 = t455;
    *(uint8_t*)0x7fff001fefb1 = t456;
    *(uint64_t*)0x7fff001fefb0 = v5879;

    // 0x141a04311: mov qword ptr [rdi + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t457;
    *(uint8_t*)0x7fff001fefde = t458;
    *(uint8_t*)0x7fff001fefdd = t459;
    *(uint8_t*)0x7fff001fefdc = t460;
    *(uint8_t*)0x7fff001fefdb = t461;
    *(uint8_t*)0x7fff001fefda = t462;
    *(uint8_t*)0x7fff001fefd9 = t463;
    *(uint64_t*)0x7fff001fefd8 = v5974;

    // 0x141a04330: mov qword ptr [rdi + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t464;
    *(uint8_t*)0x7fff001fefe6 = t465;
    *(uint8_t*)0x7fff001fefe5 = t466;
    *(uint8_t*)0x7fff001fefe4 = t467;
    *(uint8_t*)0x7fff001fefe3 = t468;
    *(uint8_t*)0x7fff001fefe2 = t469;
    *(uint8_t*)0x7fff001fefe1 = t470;
    *(uint64_t*)0x7fff001fefe0 = v6005;

    // 0x14043506f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x50;
    *(uint64_t*)0x7fff001feff8 = 0x140435073;

    // 0x14042dfb6: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x14042dfbb;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t471;
    *(uint8_t*)0x7fff001fee3e = t472;
    *(uint8_t*)0x7fff001fee3d = t473;
    *(uint8_t*)0x7fff001fee3c = t474;
    *(uint8_t*)0x7fff001fee3b = t475;
    *(uint8_t*)0x7fff001fee3a = t476;
    *(uint8_t*)0x7fff001fee39 = t477;
    *(uint64_t*)0x7fff001fee38 = v6118;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t478;
    *(uint8_t*)0x7fff001fee66 = t479;
    *(uint8_t*)0x7fff001fee65 = t480;
    *(uint8_t*)0x7fff001fee64 = t481;
    *(uint8_t*)0x7fff001fee63 = t482;
    *(uint8_t*)0x7fff001fee62 = t483;
    *(uint8_t*)0x7fff001fee61 = t484;
    *(uint64_t*)0x7fff001fee60 = v6124;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fee7f = t485;
    *(uint8_t*)0x7fff001fee7e = t486;
    *(uint8_t*)0x7fff001fee7d = t487;
    *(uint8_t*)0x7fff001fee7c = t488;
    *(uint8_t*)0x7fff001fee7b = t489;
    *(uint8_t*)0x7fff001fee7a = t490;
    *(uint8_t*)0x7fff001fee79 = t491;
    *(uint64_t*)0x7fff001fee78 = v6128;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t492;
    *(uint8_t*)0x7fff001fee86 = t493;
    *(uint8_t*)0x7fff001fee85 = t494;
    *(uint8_t*)0x7fff001fee84 = t495;
    *(uint8_t*)0x7fff001fee83 = t496;
    *(uint8_t*)0x7fff001fee82 = t497;
    *(uint8_t*)0x7fff001fee81 = t498;
    *(uint64_t*)0x7fff001fee80 = v6130;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t499;
    *(uint8_t*)0x7fff001feebe = t500;
    *(uint8_t*)0x7fff001feebd = t501;
    *(uint8_t*)0x7fff001feebc = t502;
    *(uint8_t*)0x7fff001feebb = t503;
    *(uint8_t*)0x7fff001feeba = t504;
    *(uint8_t*)0x7fff001feeb9 = t505;
    *(uint64_t*)0x7fff001feeb8 = v6138;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v6150;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v6404;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v6418;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v6452;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v6465;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t506;
    *(uint8_t*)0x7fff001fee1e = t507;
    *(uint8_t*)0x7fff001fee1d = t508;
    *(uint8_t*)0x7fff001fee1c = t509;
    *(uint8_t*)0x7fff001fee1b = t510;
    *(uint8_t*)0x7fff001fee1a = t511;
    *(uint8_t*)0x7fff001fee19 = t512;
    *(uint64_t*)0x7fff001fee18 = v6168;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v6527;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t513;
    *(uint8_t*)0x7fff001fef1e = t514;
    *(uint8_t*)0x7fff001fef1d = t515;
    *(uint8_t*)0x7fff001fef1c = t516;
    *(uint8_t*)0x7fff001fef1b = t517;
    *(uint8_t*)0x7fff001fef1a = t518;
    *(uint8_t*)0x7fff001fef19 = t519;
    *(uint64_t*)0x7fff001fef18 = v6148;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v6543;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t520;
    *(uint8_t*)0x7fff001fef2e = t521;
    *(uint8_t*)0x7fff001fef2d = t522;
    *(uint8_t*)0x7fff001fef2c = t523;
    *(uint8_t*)0x7fff001fef2b = t524;
    *(uint8_t*)0x7fff001fef2a = t525;
    *(uint8_t*)0x7fff001fef29 = t526;
    *(uint64_t*)0x7fff001fef28 = v6152;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t527;
    *(uint8_t*)0x7fff001fef36 = t528;
    *(uint8_t*)0x7fff001fef35 = t529;
    *(uint8_t*)0x7fff001fef33 = t530;
    *(uint8_t*)0x7fff001fef32 = t531;
    *(uint8_t*)0x7fff001fef31 = t532;
    *(uint64_t*)0x7fff001fef30 = v6154;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v6156;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t533;
    *(uint8_t*)0x7fff001fef56 = t534;
    *(uint8_t*)0x7fff001fef55 = t535;
    *(uint8_t*)0x7fff001fef54 = t536;
    *(uint8_t*)0x7fff001fef53 = t537;
    *(uint8_t*)0x7fff001fef52 = t538;
    *(uint8_t*)0x7fff001fef51 = t539;
    *(uint64_t*)0x7fff001fef50 = v6160;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v6162;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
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

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t540;
    *(uint8_t*)0x7fff001fef86 = t541;
    *(uint8_t*)0x7fff001fef85 = t542;
    *(uint8_t*)0x7fff001fef84 = t543;
    *(uint8_t*)0x7fff001fef83 = t544;
    *(uint8_t*)0x7fff001fef82 = t545;
    *(uint8_t*)0x7fff001fef81 = t546;
    *(uint64_t*)0x7fff001fef80 = v6540;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t547;
    *(uint8_t*)0x7fff001fef8e = t548;
    *(uint8_t*)0x7fff001fef8d = t549;
    *(uint8_t*)0x7fff001fef8c = t550;
    *(uint8_t*)0x7fff001fef8b = t551;
    *(uint8_t*)0x7fff001fef8a = t552;
    *(uint8_t*)0x7fff001fef89 = t553;
    *(uint64_t*)0x7fff001fef88 = v6170;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t554;
    *(uint8_t*)0x7fff001fefa6 = t555;
    *(uint8_t*)0x7fff001fefa5 = t556;
    *(uint8_t*)0x7fff001fefa4 = t557;
    *(uint8_t*)0x7fff001fefa3 = t558;
    *(uint8_t*)0x7fff001fefa2 = t559;
    *(uint8_t*)0x7fff001fefa1 = t560;
    *(uint64_t*)0x7fff001fefa0 = v6174;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x141aa571a: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v6843;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v6865;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t561;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = v6231;
    *(uint8_t*)0x7fff001fedae = v6232;
    *(uint8_t*)0x7fff001fedad = v6233;
    *(uint8_t*)0x7fff001fedac = v6234;
    *(uint8_t*)0x7fff001fedab = v6235;
    *(uint8_t*)0x7fff001fedaa = v6236;
    *(uint8_t*)0x7fff001feda9 = v6237;
    *(uint8_t*)0x7fff001feda7 = v6212;
    *(uint8_t*)0x7fff001feda6 = v6213;
    *(uint8_t*)0x7fff001feda5 = v6214;
    *(uint8_t*)0x7fff001feda4 = v6215;
    *(uint8_t*)0x7fff001feda3 = v6216;
    *(uint8_t*)0x7fff001feda2 = v6217;
    *(uint8_t*)0x7fff001feda1 = v6218;
    *(uint128_t*)0x7fff001feda0 = v6898;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t562;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = v6261;
    *(uint8_t*)0x7fff001fedce = v6262;
    *(uint8_t*)0x7fff001fedcd = v6263;
    *(uint8_t*)0x7fff001fedcc = v6264;
    *(uint8_t*)0x7fff001fedcb = v6265;
    *(uint8_t*)0x7fff001fedca = v6266;
    *(uint8_t*)0x7fff001fedc9 = v6267;
    *(uint8_t*)0x7fff001fedc7 = v6242;
    *(uint8_t*)0x7fff001fedc6 = v6243;
    *(uint8_t*)0x7fff001fedc5 = v6244;
    *(uint8_t*)0x7fff001fedc4 = v6245;
    *(uint8_t*)0x7fff001fedc3 = v6246;
    *(uint8_t*)0x7fff001fedc2 = v6247;
    *(uint8_t*)0x7fff001fedc1 = v6248;
    *(uint128_t*)0x7fff001fedc0 = v6975;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t563;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = v6302;
    *(uint8_t*)0x7fff001fedee = v6303;
    *(uint8_t*)0x7fff001feded = v6304;
    *(uint8_t*)0x7fff001fedec = v6305;
    *(uint8_t*)0x7fff001fedeb = v6306;
    *(uint8_t*)0x7fff001fedea = v6307;
    *(uint8_t*)0x7fff001fede9 = v6308;
    *(uint8_t*)0x7fff001fede7 = v6291;
    *(uint8_t*)0x7fff001fede6 = v6292;
    *(uint8_t*)0x7fff001fede5 = v6293;
    *(uint8_t*)0x7fff001fede4 = v6294;
    *(uint8_t*)0x7fff001fede3 = v6295;
    *(uint8_t*)0x7fff001fede2 = v6296;
    *(uint8_t*)0x7fff001fede1 = v6297;
    *(uint128_t*)0x7fff001fede0 = v7052;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t564;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = v6408;
    *(uint8_t*)0x7fff001fee2e = v6409;
    *(uint8_t*)0x7fff001fee2d = v6410;
    *(uint8_t*)0x7fff001fee2c = v6411;
    *(uint8_t*)0x7fff001fee2b = v6412;
    *(uint8_t*)0x7fff001fee2a = v6413;
    *(uint8_t*)0x7fff001fee29 = v6414;
    *(uint8_t*)0x7fff001fee27 = v6370;
    *(uint8_t*)0x7fff001fee26 = v6371;
    *(uint8_t*)0x7fff001fee25 = v6372;
    *(uint8_t*)0x7fff001fee24 = v6373;
    *(uint8_t*)0x7fff001fee23 = v6374;
    *(uint8_t*)0x7fff001fee22 = v6375;
    *(uint8_t*)0x7fff001fee21 = v6376;
    *(uint128_t*)0x7fff001fee20 = v7205;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x1;
    *(uint8_t*)0x7fff001fee5b = 0x40;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x3d;
    *(uint8_t*)0x7fff001fee58 = 0xc3;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t565;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = v6598;
    *(uint8_t*)0x7fff001fee8e = v6599;
    *(uint8_t*)0x7fff001fee8d = v6600;
    *(uint8_t*)0x7fff001fee8c = v6601;
    *(uint8_t*)0x7fff001fee8b = v6602;
    *(uint8_t*)0x7fff001fee8a = v6603;
    *(uint8_t*)0x7fff001fee89 = v6604;
    *(uint8_t*)0x7fff001fee87 = v6587;
    *(uint8_t*)0x7fff001fee86 = v6588;
    *(uint8_t*)0x7fff001fee85 = v6589;
    *(uint8_t*)0x7fff001fee84 = v6590;
    *(uint8_t*)0x7fff001fee83 = v6591;
    *(uint8_t*)0x7fff001fee82 = v6592;
    *(uint8_t*)0x7fff001fee81 = v6593;
    *(uint128_t*)0x7fff001fee80 = v7434;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t566;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v6620;
    *(uint8_t*)0x7fff001fee9e = v6621;
    *(uint8_t*)0x7fff001fee9d = v6622;
    *(uint8_t*)0x7fff001fee9c = v6623;
    *(uint8_t*)0x7fff001fee9b = v6624;
    *(uint8_t*)0x7fff001fee9a = v6625;
    *(uint8_t*)0x7fff001fee99 = v6626;
    *(uint8_t*)0x7fff001fee97 = v6609;
    *(uint8_t*)0x7fff001fee96 = v6610;
    *(uint8_t*)0x7fff001fee95 = v6611;
    *(uint8_t*)0x7fff001fee94 = v6612;
    *(uint8_t*)0x7fff001fee93 = v6613;
    *(uint8_t*)0x7fff001fee92 = v6614;
    *(uint8_t*)0x7fff001fee91 = v6615;
    *(uint128_t*)0x7fff001fee90 = v7473;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t567;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v6661;
    *(uint8_t*)0x7fff001feebe = v6662;
    *(uint8_t*)0x7fff001feebd = v6663;
    *(uint8_t*)0x7fff001feebc = v6664;
    *(uint8_t*)0x7fff001feebb = v6665;
    *(uint8_t*)0x7fff001feeba = v6666;
    *(uint8_t*)0x7fff001feeb9 = v6667;
    *(uint8_t*)0x7fff001feeb7 = v6642;
    *(uint8_t*)0x7fff001feeb6 = v6643;
    *(uint8_t*)0x7fff001feeb5 = v6644;
    *(uint8_t*)0x7fff001feeb4 = v6645;
    *(uint8_t*)0x7fff001feeb3 = v6646;
    *(uint8_t*)0x7fff001feeb2 = v6647;
    *(uint8_t*)0x7fff001feeb1 = v6648;
    *(uint128_t*)0x7fff001feeb0 = v7550;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t568;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v6721;
    *(uint8_t*)0x7fff001feeee = v6722;
    *(uint8_t*)0x7fff001feeed = v6723;
    *(uint8_t*)0x7fff001feeec = v6724;
    *(uint8_t*)0x7fff001feeeb = v6725;
    *(uint8_t*)0x7fff001feeea = v6726;
    *(uint8_t*)0x7fff001feee9 = v6727;
    *(uint8_t*)0x7fff001feee7 = v6702;
    *(uint8_t*)0x7fff001feee6 = v6703;
    *(uint8_t*)0x7fff001feee5 = v6704;
    *(uint8_t*)0x7fff001feee4 = v6705;
    *(uint8_t*)0x7fff001feee3 = v6706;
    *(uint8_t*)0x7fff001feee2 = v6707;
    *(uint8_t*)0x7fff001feee1 = v6708;
    *(uint128_t*)0x7fff001feee0 = v7665;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t569;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = v6751;
    *(uint8_t*)0x7fff001feefe = v6752;
    *(uint8_t*)0x7fff001feefd = v6753;
    *(uint8_t*)0x7fff001feefc = v6754;
    *(uint8_t*)0x7fff001feefb = v6755;
    *(uint8_t*)0x7fff001feefa = v6756;
    *(uint8_t*)0x7fff001feef9 = v6757;
    *(uint8_t*)0x7fff001feef7 = v6732;
    *(uint8_t*)0x7fff001feef6 = v6733;
    *(uint8_t*)0x7fff001feef5 = v6734;
    *(uint8_t*)0x7fff001feef4 = v6735;
    *(uint8_t*)0x7fff001feef3 = v6736;
    *(uint8_t*)0x7fff001feef2 = v6737;
    *(uint8_t*)0x7fff001feef1 = v6738;
    *(uint128_t*)0x7fff001feef0 = v7704;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t570;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = v6762;
    *(uint8_t*)0x7fff001fef0e = v6763;
    *(uint8_t*)0x7fff001fef0d = v6764;
    *(uint8_t*)0x7fff001fef0c = v6765;
    *(uint8_t*)0x7fff001fef0b = v6766;
    *(uint8_t*)0x7fff001fef0a = v6767;
    *(uint8_t*)0x7fff001fef09 = v6768;
    *(uint8_t*)0x7fff001fef07 = v6743;
    *(uint8_t*)0x7fff001fef06 = v6744;
    *(uint8_t*)0x7fff001fef05 = v6745;
    *(uint8_t*)0x7fff001fef04 = v6746;
    *(uint8_t*)0x7fff001fef03 = v6747;
    *(uint8_t*)0x7fff001fef02 = v6748;
    *(uint8_t*)0x7fff001fef01 = v6749;
    *(uint128_t*)0x7fff001fef00 = v7743;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401ad4f5: mov qword ptr [r9 - 8], r11
    *(uint8_t*)0x7fff001feff7 = t571;
    *(uint8_t*)0x7fff001feff6 = t572;
    *(uint8_t*)0x7fff001feff5 = t573;
    *(uint8_t*)0x7fff001feff4 = t574;
    *(uint8_t*)0x7fff001feff3 = t575;
    *(uint8_t*)0x7fff001feff2 = t576;
    *(uint8_t*)0x7fff001feff1 = t577;
    *(uint64_t*)0x7fff001feff0 = v7893;

    // 0x1401ad4f9: mov qword ptr [r9 - 0x10], rdi
    *(uint8_t*)0x7fff001fefef = t578;
    *(uint8_t*)0x7fff001fefee = t579;
    *(uint8_t*)0x7fff001fefed = t580;
    *(uint8_t*)0x7fff001fefec = t581;
    *(uint8_t*)0x7fff001fefeb = t582;
    *(uint8_t*)0x7fff001fefea = t583;
    *(uint8_t*)0x7fff001fefe9 = t584;
    *(uint64_t*)0x7fff001fefe8 = v7883;

    // 0x1401ad4fd: mov qword ptr [r9 - 0x18], r10
    *(uint8_t*)0x7fff001fefe7 = t585;
    *(uint8_t*)0x7fff001fefe6 = t586;
    *(uint8_t*)0x7fff001fefe5 = t587;
    *(uint8_t*)0x7fff001fefe4 = t588;
    *(uint8_t*)0x7fff001fefe3 = t589;
    *(uint8_t*)0x7fff001fefe2 = t590;
    *(uint8_t*)0x7fff001fefe1 = t591;
    *(uint64_t*)0x7fff001fefe0 = v7891;

    // 0x1401ad501: mov qword ptr [r9 - 0x20], rsi
    *(uint8_t*)0x7fff001fefdf = t592;
    *(uint8_t*)0x7fff001fefde = t593;
    *(uint8_t*)0x7fff001fefdd = t594;
    *(uint8_t*)0x7fff001fefdc = t595;
    *(uint8_t*)0x7fff001fefdb = t596;
    *(uint8_t*)0x7fff001fefda = t597;
    *(uint8_t*)0x7fff001fefd9 = t598;
    *(uint64_t*)0x7fff001fefd8 = v7881;

    // 0x1401ad505: mov qword ptr [r9 - 0x28], r8
    *(uint8_t*)0x7fff001fefd7 = t599;
    *(uint8_t*)0x7fff001fefd6 = t600;
    *(uint8_t*)0x7fff001fefd5 = t601;
    *(uint8_t*)0x7fff001fefd4 = t602;
    *(uint8_t*)0x7fff001fefd3 = t603;
    *(uint8_t*)0x7fff001fefd2 = t604;
    *(uint8_t*)0x7fff001fefd1 = t605;
    *(uint64_t*)0x7fff001fefd0 = v7885;

    // 0x1401ad509: mov qword ptr [r9 - 0x30], r15
    *(uint8_t*)0x7fff001fefcf = t606;
    *(uint8_t*)0x7fff001fefce = t607;
    *(uint8_t*)0x7fff001fefcd = t608;
    *(uint8_t*)0x7fff001fefcc = t609;
    *(uint8_t*)0x7fff001fefcb = t610;
    *(uint8_t*)0x7fff001fefca = t611;
    *(uint8_t*)0x7fff001fefc9 = t612;
    *(uint64_t*)0x7fff001fefc8 = v7899;

    // 0x1401ad50d: mov qword ptr [r9 - 0x38], rbx
    *(uint8_t*)0x7fff001fefc7 = t613;
    *(uint8_t*)0x7fff001fefc6 = t614;
    *(uint8_t*)0x7fff001fefc5 = t615;
    *(uint8_t*)0x7fff001fefc4 = t616;
    *(uint8_t*)0x7fff001fefc3 = t617;
    *(uint8_t*)0x7fff001fefc2 = t618;
    *(uint8_t*)0x7fff001fefc1 = t619;
    *(uint64_t*)0x7fff001fefc0 = v7895;

    // 0x1401ad511: mov qword ptr [r9 - 0x40], r14
    *(uint8_t*)0x7fff001fefbf = t620;
    *(uint8_t*)0x7fff001fefbe = t621;
    *(uint8_t*)0x7fff001fefbd = t622;
    *(uint8_t*)0x7fff001fefbc = t623;
    *(uint8_t*)0x7fff001fefbb = t624;
    *(uint8_t*)0x7fff001fefba = t625;
    *(uint8_t*)0x7fff001fefb9 = t626;
    *(uint64_t*)0x7fff001fefb8 = v7897;

    // 0x1401ad519: mov qword ptr [r9 - 0x48], 0xeac3b88
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0xe;
    *(uint8_t*)0x7fff001fefb2 = 0xac;
    *(uint8_t*)0x7fff001fefb1 = 0x3b;
    *(uint64_t*)0x7fff001fefb0 = 0xeac3b88;

    // 0x1401ad521: mov qword ptr [rcx + 0x373f55], rsi
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v7998;

    // 0x1401ad528: mov qword ptr [r9 - 0x70], rdx
    *(uint8_t*)0x7fff001fef8f = t627;
    *(uint8_t*)0x7fff001fef8e = t628;
    *(uint8_t*)0x7fff001fef8d = t629;
    *(uint8_t*)0x7fff001fef8c = t630;
    *(uint8_t*)0x7fff001fef8b = t631;
    *(uint8_t*)0x7fff001fef8a = t632;
    *(uint8_t*)0x7fff001fef89 = t633;
    *(uint64_t*)0x7fff001fef88 = v7879;

    // 0x1401ad53e: mov qword ptr [r12 + 0x40], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0xff;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0xff;
    *(uint8_t*)0x7fff001fede2 = 0xff;
    *(uint8_t*)0x7fff001fede1 = 0xff;
    *(uint64_t*)0x7fff001fede0 = v8044;

    // 0x1401ad543: mov qword ptr [r12 + 0x48], 0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = 0x0;

    // 0x1401ad553: mov qword ptr [r12 + 0xa0], r9
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x7f;
    *(uint8_t*)0x7fff001fee44 = 0xff;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x1f;
    *(uint8_t*)0x7fff001fee41 = 0xef;
    *(uint64_t*)0x7fff001fee40 = v8068;

    // 0x1401ad571: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fee97 = 0x94;
    *(uint8_t*)0x7fff001fee96 = 0x42;
    *(uint8_t*)0x7fff001fee95 = 0xb9;
    *(uint8_t*)0x7fff001fee94 = 0xb8;
    *(uint8_t*)0x7fff001fee93 = 0xb7;
    *(uint8_t*)0x7fff001fee92 = 0x1b;
    *(uint8_t*)0x7fff001fee91 = 0x4d;
    *(uint64_t*)0x7fff001fee90 = v8098;

    // 0x1401ad583: mov qword ptr [r12 + 0x118], rdx
    *(uint8_t*)0x7fff001feebf = 0xf3;
    *(uint8_t*)0x7fff001feebe = 0x35;
    *(uint8_t*)0x7fff001feebd = 0xa6;
    *(uint8_t*)0x7fff001feebc = 0x3a;
    *(uint8_t*)0x7fff001feebb = 0x8c;
    *(uint8_t*)0x7fff001feeba = 0x91;
    *(uint8_t*)0x7fff001feeb9 = 0xeb;
    *(uint64_t*)0x7fff001feeb8 = v8111;

    // 0x1401ad58b: mov qword ptr [r12 + 0x148], r13
    *(uint8_t*)0x7fff001feeef = t634;
    *(uint8_t*)0x7fff001feeee = t635;
    *(uint8_t*)0x7fff001feeed = t636;
    *(uint8_t*)0x7fff001feeec = t637;
    *(uint8_t*)0x7fff001feeeb = t638;
    *(uint8_t*)0x7fff001feeea = t639;
    *(uint8_t*)0x7fff001feee9 = t640;
    *(uint64_t*)0x7fff001feee8 = v7903;

    // 0x1401ad593: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001feef7 = t641;
    *(uint8_t*)0x7fff001feef6 = t642;
    *(uint8_t*)0x7fff001feef5 = t643;
    *(uint8_t*)0x7fff001feef4 = t644;
    *(uint8_t*)0x7fff001feef3 = t645;
    *(uint8_t*)0x7fff001feef2 = t646;
    *(uint8_t*)0x7fff001feef1 = t647;
    *(uint64_t*)0x7fff001feef0 = v7877;

    // 0x1401ad5a2: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fef30 = v8146;

    // 0x1404843f9: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fef30 = v8170;

    // 0x14205caeb: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v8187;

    // 0x14205cafa: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001fef30 = v8200;

    // 0x140138ed8: mov dword ptr [rdx + 0x12014], ecx
    *(uint8_t*)0x12017 = 0x0;
    *(uint8_t*)0x12016 = 0x0;
    *(uint8_t*)0x12015 = 0x0;
    *(uint8_t*)0x12014 = 0x1;
    *(uint32_t*)0x12014 = 0x1;

    // 0x140138ede: mov dword ptr [r12 + 0x190], 0
    *(uint32_t*)0x7fff001fef30 = 0x0;

    // 0x140138ef1: mov qword ptr [r12 + 0x194], rcx
    *(uint64_t*)0x7fff001fef34 = v8250;

    // 0x1403e240c: lock or dword ptr [rax], ebx
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint32_t*)0x7fff001fef60 = 0x0;

    // 0x1403e2411: mov qword ptr [r12 + 0x190], rdi
    *(uint64_t*)0x7fff001fef30 = v8302;

    // 0x14247fdc2: mov qword ptr [r12 + 0x80], 0x64
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = 0x64;

    // 0x1401abba3: push rbp
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x46;
    *(uint8_t*)0x7fff001fed91 = 0xb6;
    *(uint64_t*)0x7fff001fed90 = v8272;

    // 0x1401abba7: push rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x3c;
    *(uint8_t*)0x7fff001fed89 = 0x56;
    *(uint64_t*)0x7fff001fed88 = v8331;

    // 0x1401abbf4: test bl, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401abc16: test bl, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401abc36: test bl, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401abc41: test bl, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401abc4f: mov qword ptr [rsi], r9
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x40;
    *(uint8_t*)0x7fff001fef6a = 0x14;
    *(uint8_t*)0x7fff001fef69 = 0xff;
    *(uint64_t*)0x7fff001fef68 = v8477;

    // 0x1401abc52: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8458;

    // 0x1401abc56: mov qword ptr [r12 + 0x28], rdx
    *(uint8_t*)0x7fff001fedcf = t648;
    *(uint8_t*)0x7fff001fedce = t649;
    *(uint8_t*)0x7fff001fedcd = t650;
    *(uint8_t*)0x7fff001fedcc = t651;
    *(uint8_t*)0x7fff001fedcb = t652;
    *(uint8_t*)0x7fff001fedca = t653;
    *(uint8_t*)0x7fff001fedc9 = t654;
    *(uint64_t*)0x7fff001fedc8 = v8431;

    // 0x1401abc5b: mov qword ptr [r12 + 0xe0], r11
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v8433;

    // 0x1401abc63: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v8377;

    // 0x1401abc6b: mov qword ptr [r12 + 0x168], rcx
    *(uint64_t*)0x7fff001fef08 = v8411;

    // 0x1401abc79: mov qword ptr [r12 + 0x190], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x40;
    *(uint8_t*)0x7fff001fef32 = 0x42;
    *(uint8_t*)0x7fff001fef31 = 0x96;
    *(uint64_t*)0x7fff001fef30 = v8545;

    // 0x1403cb3a4: call 0x14038d3d8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x3c;
    *(uint8_t*)0x7fff001fed99 = 0xb3;
    *(uint64_t*)0x7fff001fed98 = 0x1403cb3a9;

    // 0x1403cb3b1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x3c;
    *(uint8_t*)0x7fff001fef59 = 0xb3;
    *(uint64_t*)0x7fff001fef58 = 0x1403cb3b5;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = v8602;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8610;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef47 = t655;
    *(uint8_t*)0x7fff001fef46 = t656;
    *(uint8_t*)0x7fff001fef45 = t657;
    *(uint8_t*)0x7fff001fef44 = t658;
    *(uint8_t*)0x7fff001fef43 = t659;
    *(uint8_t*)0x7fff001fef42 = t660;
    *(uint8_t*)0x7fff001fef41 = t661;
    *(uint64_t*)0x7fff001fef40 = v8642;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef3f = t662;
    *(uint8_t*)0x7fff001fef3e = t663;
    *(uint8_t*)0x7fff001fef3d = t664;
    *(uint8_t*)0x7fff001fef3c = t665;
    *(uint8_t*)0x7fff001fef3b = t666;
    *(uint8_t*)0x7fff001fef3a = t667;
    *(uint8_t*)0x7fff001fef39 = t668;
    *(uint64_t*)0x7fff001fef38 = v8640;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x40;
    *(uint8_t*)0x7fff001fef0a = 0x15;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = 0x14015000c;

    // 0x60bd89e5b3279244: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
