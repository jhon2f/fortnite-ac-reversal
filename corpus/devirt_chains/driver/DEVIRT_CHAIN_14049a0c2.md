# Devirtualized pseudocode — chain driver_14049a0c2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049a0c2` |
| seed | `0x976951fe1f4d3d7f` |
| insns_emulated | `4000` |
| expected_insns | `698` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1950` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 667 |
| raw mem_writes | 7472 |
| stmts after lifting | 8139 |
| constant-only writes before fold | 7334 |
| constant-only writes after fold  | 7334 |
| byte-stores coalesced | 97 |
| stmts killed by DCE | 6830 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x600000000400
   rdx = 0x7
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1952
```

## CSE common sub-expressions

```
    t1 = (v2798 - v2792)
    t2 = (v2920 ^ v2918)
    t3 = (v2922 * v2918)
    t4 = (v2933 >> 0x3c)
    t5 = (v2942 >> 0x20)
    t6 = (v2944 >> (zext<64>(extract<7:0>(v2935)) & 0x3f))
    t7 = (v2960 ^ v2958)
    t8 = (v2962 * v2958)
    t9 = (v2973 >> 0x3c)
   t10 = (v2982 >> 0x20)
   t11 = (v2984 >> (zext<64>(extract<7:0>(v2975)) & 0x3f))
   t12 = (v2951 ^ v2929)
   t13 = (v2998 * v2918)
   t14 = (v2991 ^ v2969)
   t15 = (v3009 * v2958)
   t16 = (v3016 ^ v3005)
   t17 = (v3027 ^ v3020)
   t18 = (v3038 ^ v3036)
   t19 = (v3040 * v3036)
   t20 = (v3051 >> 0x3c)
   t21 = (v3060 >> 0x20)
   t22 = (v3062 >> (zext<64>(extract<7:0>(v3053)) & 0x3f))
   t23 = (v3069 ^ v3047)
   t24 = (v3076 * v3036)
   t25 = (v3083 ^ v3005)
   t26 = (v3094 ^ v3087)
   t27 = (v3103 - v2792)
   t28 = (v3096 | v3029)
   t29 = concat(0x0, ((v3159 == 1) ? 0x1 : 0x0))
   t30 = (v3165 ^ v3163)
   t31 = (v3167 * v3163)
   t32 = (v3178 >> 0x3c)
   t33 = (v3187 >> 0x20)
   t34 = (v3189 >> (zext<64>(extract<7:0>(v3180)) & 0x3f))
   t35 = (v3196 ^ v3174)
   t36 = (v3203 * v3163)
   t37 = (v3210 ^ v3005)
   t38 = concat(0x0, ((v3229 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3235)
   t40 = (v3245 * v3243)
   t41 = (v3247 + v2390)
   t42 = (v2850 ^ v3477)
   t43 = (v3479 * v3477)
   t44 = (v3490 >> 0x3c)
   t45 = (v3499 >> 0x20)
   t46 = (v3501 >> (zext<64>(extract<7:0>(v3492)) & 0x3f))
   t47 = (v3508 ^ v3486)
   t48 = (v3515 * v3477)
   t49 = (v3562 ^ v3005)
   t50 = (v3740 * v3291)
   t51 = (v3770 * v3291)
   t52 = (v3753 * v3781)
   t53 = (v3777 + v3783)
   t54 = (v3834 + v3566)
   t55 = (v3836 * v3243)
   t56 = (v3872 - v3844)
   t57 = concat(extract<63:8>(v3243), 0x0)
   t58 = (v3882 + v3844)
   t59 = (v4100 - v4092)
   t60 = (v4110 + v4102)
   t61 = (v4136 ^ v4132)
   t62 = (v4138 * v4132)
   t63 = (v4149 >> 0x3c)
   t64 = (v4158 >> 0x20)
   t65 = (v4160 >> (zext<64>(extract<7:0>(v4151)) & 0x3f))
   t66 = (v4176 ^ v4174)
   t67 = (v4178 * v4174)
   t68 = (v4189 >> 0x3c)
   t69 = (v4198 >> 0x20)
   t70 = (v4200 >> (zext<64>(extract<7:0>(v4191)) & 0x3f))
   t71 = (v4167 ^ v4145)
   t72 = (v4214 * v4132)
   t73 = (v4207 ^ v4185)
   t74 = (v4225 * v4174)
   t75 = (v4232 ^ v4221)
   t76 = (v4243 ^ v4236)
   t77 = (v4254 ^ v4252)
   t78 = (v4256 * v4252)
   t79 = (v4267 >> 0x3c)
   t80 = (v4276 >> 0x20)
   t81 = (v4278 >> (zext<64>(extract<7:0>(v4269)) & 0x3f))
   t82 = (v4285 ^ v4263)
   t83 = (v4292 * v4252)
   t84 = (v4299 ^ v4221)
   t85 = (v4310 ^ v4303)
   t86 = (v4341 - v4124)
   t87 = (v4312 | v4245)
   t88 = concat(extract<63:8>(v4245), ((v4373 == 1) ? 0x1 : 0x0))
   t89 = (v4379 ^ v4377)
   t90 = (v4381 * v4377)
   t91 = (v4392 >> 0x3c)
   t92 = (v4401 >> 0x20)
   t93 = (v4403 >> (zext<64>(extract<7:0>(v4394)) & 0x3f))
   t94 = (v4410 ^ v4388)
   t95 = (v4417 * v4377)
   t96 = concat(extract<63:8>(v4245), 0x0)
   t97 = (v4424 ^ v4221)
   t98 = concat(0x0, ((v4450 == 1) ? 0x1 : 0x0))
   t99 = (v4480 ^ v4478)
  t100 = (v4482 * v4478)
  t101 = (v4493 >> 0x3c)
  t102 = (v4502 >> 0x20)
  t103 = (v4504 >> (zext<64>(extract<7:0>(v4495)) & 0x3f))
  t104 = (v4511 ^ v4489)
  t105 = (v4518 * v4478)
  t106 = (v4525 ^ v4221)
  t107 = (v4536 - v4124)
  t108 = (v4554 + v4546)
  t109 = (v4566 ^ v4564)
  t110 = (v4568 * v4564)
  t111 = (v4579 >> 0x3c)
  t112 = (v4588 >> 0x20)
  t113 = (v4590 >> (zext<64>(extract<7:0>(v4581)) & 0x3f))
  t114 = (v4597 ^ v4575)
  t115 = (v4613 ^ v4611)
  t116 = (v4615 * v4611)
  t117 = (v4626 >> 0x3c)
  t118 = (v4635 >> 0x20)
  t119 = (v4637 >> (zext<64>(extract<7:0>(v4628)) & 0x3f))
  t120 = (v4604 * v4564)
  t121 = (v4644 ^ v4622)
  t122 = (v4655 * v4611)
  t123 = (v4662 ^ v4651)
  t124 = (v4675 ^ v4673)
  t125 = (v4677 * v4673)
  t126 = (v4688 >> 0x3c)
  t127 = (v4697 >> 0x20)
  t128 = (v4699 >> (zext<64>(extract<7:0>(v4690)) & 0x3f))
  t129 = (v4713 ^ v4666)
  t130 = (v4706 ^ v4684)
  t131 = (v4722 * v4673)
  t132 = (v4729 ^ v4651)
  t133 = (v4740 ^ v4733)
  t134 = (v4774 - v4766)
  t135 = (v4742 | v4715)
  t136 = concat(extract<63:8>(v4801), ((v4806 == 1) ? 0x1 : 0x0))
  t137 = concat(extract<63:8>(v4801), 0x0)
  t138 = (v4819 ^ v4817)
  t139 = (v4821 * v4817)
  t140 = (v4832 >> 0x3c)
  t141 = (v4841 >> 0x20)
  t142 = (v4843 >> (zext<64>(extract<7:0>(v4834)) & 0x3f))
  t143 = (v4850 ^ v4828)
  t144 = (v4857 * v4817)
  t145 = (v4864 ^ v4651)
  t146 = concat(0x0, ((v4890 == 1) ? 0x1 : 0x0))
  t147 = (v4134 ^ v4913)
  t148 = (v4915 * v4913)
  t149 = (v4926 >> 0x3c)
  t150 = (v4935 >> 0x20)
  t151 = (v4937 >> (zext<64>(extract<7:0>(v4928)) & 0x3f))
  t152 = (v4944 ^ v4922)
  t153 = (v4971 * v4913)
  t154 = (v4978 ^ v4651)
  t155 = (v4982 - v4124)
  t156 = (v5021 + v5013)
  t157 = (v4766 + v3278)
  t158 = (v5047 + v5039)
  t159 = (v5082 * v5089)
  t160 = (v5095 * v5097)
  t161 = (v5099 + v5091)
  t162 = (v5122 + v3566)
  t163 = (v5124 * v5132)
  t164 = (v5138 - v5134)
  t165 = (v5148 + v5140)
  t166 = (v5172 - v5164)
  t167 = (v4529 - v5164)
  t168 = (v5215 + v5207)
  t169 = (v5242 * v5132)
  t170 = (v5248 + v5244)
  t171 = (v5244 - v5260)
  t172 = (v5272 + v5264)
  t173 = (v5305 + v5297)
  t174 = (v5340 + v5332)
  t175 = (v5374 * v5097)
  t176 = (v3360 + v3798)
  t177 = (v5386 - v5382)
  t178 = (v5388 + v5376)
  t179 = (v5414 + v5406)
  t180 = (v5438 + v5430)
  t181 = (v5450 | v5132)
  t182 = (v3798 + v4134)
  t183 = (v5499 - v5497)
  t184 = (v5497 + v5103)
  t185 = (v5591 * v5593)
  t186 = (v5599 * v5593)
  t187 = (v5607 * v5605)
  t188 = (v5609 + v5595)
  t189 = (v5601 * v5589)
  t190 = (v5625 * v5593)
  t191 = (v5593 * v5605)
  t192 = (v5627 + v5621)
  t193 = (v5637 + v5645)
  t194 = (v5621 - v5651)
  t195 = (v5655 + v5635)
  t196 = (v5637 + v5671)
  t197 = (v5673 - v5651)
  t198 = (v5651 + v5613)
  t199 = (v5747 * v5740)
  t200 = (v5753 + v5749)
  t201 = (v5755 * v3306)
  t202 = (v5778 * v5740)
  t203 = (v5784 + v5780)
  t204 = (v5786 * v3321)
  t205 = (v5809 * v5740)
  t206 = (v5815 + v5811)
  t207 = (v5817 * v5671)
  t208 = (v5840 * v5740)
  t209 = (v5846 + v5842)
  t210 = (v5848 * v5645)
  t211 = (v5875 * v5877)
  t212 = (v5871 * v5877)
  t213 = (v5889 * v5887)
  t214 = (v5891 + v5879)
  t215 = (v5883 * v5873)
  t216 = (v5928 * v5877)
  t217 = (v5930 + v5903)
  t218 = (v5920 + v5934)
  t219 = (v5877 * v5887)
  t220 = (v5903 - v5950)
  t221 = (v5958 + v5954)
  t222 = (v5980 + v5934)
  t223 = (v5895 + v5950)
  t224 = (v5987 - v5950)
  t225 = (v6027 + v6019)
  t226 = (v5164 + v3278)
  t227 = (v6076 + v6068)
  t228 = (v5260 + v3251)
  t229 = (v6153 + v6145)
  t230 = (v6155 + v5061)
  t231 = extract<63:56>(v2048)
  t232 = extract<55:48>(v2048)
  t233 = extract<47:40>(v2048)
  t234 = extract<39:32>(v2048)
  t235 = extract<31:24>(v2048)
  t236 = extract<23:16>(v2048)
  t237 = extract<15:8>(v2048)
  t238 = extract<63:56>(v2050)
  t239 = extract<55:48>(v2050)
  t240 = extract<47:40>(v2050)
  t241 = extract<39:32>(v2050)
  t242 = extract<31:24>(v2050)
  t243 = extract<23:16>(v2050)
  t244 = extract<15:8>(v2050)
  t245 = extract<63:56>(v2054)
  t246 = extract<55:48>(v2054)
  t247 = extract<47:40>(v2054)
  t248 = extract<39:32>(v2054)
  t249 = extract<31:24>(v2054)
  t250 = extract<23:16>(v2054)
  t251 = extract<15:8>(v2054)
  t252 = extract<63:56>(v2058)
  t253 = extract<55:48>(v2058)
  t254 = extract<47:40>(v2058)
  t255 = extract<39:32>(v2058)
  t256 = extract<31:24>(v2058)
  t257 = extract<23:16>(v2058)
  t258 = extract<15:8>(v2058)
  t259 = extract<63:56>(v2056)
  t260 = extract<55:48>(v2056)
  t261 = extract<47:40>(v2056)
  t262 = extract<39:32>(v2056)
  t263 = extract<31:24>(v2056)
  t264 = extract<23:16>(v2056)
  t265 = extract<15:8>(v2056)
  t266 = extract<63:56>(v2051)
  t267 = extract<55:48>(v2051)
  t268 = extract<47:40>(v2051)
  t269 = extract<39:32>(v2051)
  t270 = extract<31:24>(v2051)
  t271 = extract<23:16>(v2051)
  t272 = extract<15:8>(v2051)
  t273 = extract<63:56>(v2053)
  t274 = extract<55:48>(v2053)
  t275 = extract<47:40>(v2053)
  t276 = extract<39:32>(v2053)
  t277 = extract<31:24>(v2053)
  t278 = extract<23:16>(v2053)
  t279 = extract<15:8>(v2053)
  t280 = extract<63:56>(v2055)
  t281 = extract<55:48>(v2055)
  t282 = extract<47:40>(v2055)
  t283 = extract<39:32>(v2055)
  t284 = extract<31:24>(v2055)
  t285 = extract<23:16>(v2055)
  t286 = extract<15:8>(v2055)
  t287 = extract<63:56>(v2057)
  t288 = extract<55:48>(v2057)
  t289 = extract<47:40>(v2057)
  t290 = extract<39:32>(v2057)
  t291 = extract<31:24>(v2057)
  t292 = extract<23:16>(v2057)
  t293 = extract<15:8>(v2057)
  t294 = extract<63:56>(v2403)
  t295 = extract<55:48>(v2403)
  t296 = extract<47:40>(v2403)
  t297 = extract<39:32>(v2403)
  t298 = extract<31:24>(v2403)
  t299 = extract<23:16>(v2403)
  t300 = extract<15:8>(v2403)
  t301 = extract<63:56>(v2059)
  t302 = extract<55:48>(v2059)
  t303 = extract<47:40>(v2059)
  t304 = extract<39:32>(v2059)
  t305 = extract<31:24>(v2059)
  t306 = extract<23:16>(v2059)
  t307 = extract<15:8>(v2059)
  t308 = extract<63:56>(v2049)
  t309 = extract<55:48>(v2049)
  t310 = extract<47:40>(v2049)
  t311 = extract<39:32>(v2049)
  t312 = extract<31:24>(v2049)
  t313 = extract<23:16>(v2049)
  t314 = extract<15:8>(v2049)
  t315 = extract<63:56>(v3103)
  t316 = extract<55:48>(v3103)
  t317 = extract<47:40>(v3103)
  t318 = extract<39:32>(v3103)
  t319 = extract<31:24>(v3103)
  t320 = extract<23:16>(v3103)
  t321 = extract<15:8>(v3103)
  t322 = extract<63:56>(v2792)
  t323 = extract<55:48>(v2792)
  t324 = extract<47:40>(v2792)
  t325 = extract<39:32>(v2792)
  t326 = extract<31:24>(v2792)
  t327 = extract<23:16>(v2792)
  t328 = extract<15:8>(v2792)
  t329 = (v3214 - v3221)
  t330 = (extract<31:0>(v3233) & extract<31:0>(v3161))
  t331 = extract<63:56>(v3251)
  t332 = extract<55:48>(v3251)
  t333 = extract<47:40>(v3251)
  t334 = extract<39:32>(v3251)
  t335 = extract<31:24>(v3251)
  t336 = extract<23:16>(v3251)
  t337 = extract<15:8>(v3251)
  t338 = extract<63:56>(v3293)
  t339 = extract<55:48>(v3293)
  t340 = extract<47:40>(v3293)
  t341 = extract<39:32>(v3293)
  t342 = extract<31:24>(v3293)
  t343 = extract<23:16>(v3293)
  t344 = extract<15:8>(v3293)
  t345 = extract<63:56>(v3306)
  t346 = extract<55:48>(v3306)
  t347 = extract<47:40>(v3306)
  t348 = extract<39:32>(v3306)
  t349 = extract<31:24>(v3306)
  t350 = extract<23:16>(v3306)
  t351 = extract<15:8>(v3306)
  t352 = extract<63:56>(v3321)
  t353 = extract<55:48>(v3321)
  t354 = extract<47:40>(v3321)
  t355 = extract<39:32>(v3321)
  t356 = extract<31:24>(v3321)
  t357 = extract<23:16>(v3321)
  t358 = extract<15:8>(v3321)
  t359 = extract<63:56>(v3334)
  t360 = extract<55:48>(v3334)
  t361 = extract<47:40>(v3334)
  t362 = extract<39:32>(v3334)
  t363 = extract<31:24>(v3334)
  t364 = extract<23:16>(v3334)
  t365 = extract<15:8>(v3334)
  t366 = extract<63:56>(v3347)
  t367 = extract<55:48>(v3347)
  t368 = extract<47:40>(v3347)
  t369 = extract<39:32>(v3347)
  t370 = extract<31:24>(v3347)
  t371 = extract<23:16>(v3347)
  t372 = extract<15:8>(v3347)
  t373 = extract<63:56>(v3566)
  t374 = extract<55:48>(v3566)
  t375 = extract<47:40>(v3566)
  t376 = extract<39:32>(v3566)
  t377 = extract<31:24>(v3566)
  t378 = extract<23:16>(v3566)
  t379 = extract<15:8>(v3566)
  t380 = extract<63:56>(v3243)
  t381 = extract<55:48>(v3243)
  t382 = extract<47:40>(v3243)
  t383 = extract<39:32>(v3243)
  t384 = extract<31:24>(v3235)
  t385 = extract<23:16>(v3235)
  t386 = extract<15:8>(v3235)
  t387 = extract<63:56>(v3291)
  t388 = extract<55:48>(v3291)
  t389 = extract<47:40>(v3291)
  t390 = extract<39:32>(v3291)
  t391 = extract<31:24>(v3291)
  t392 = extract<23:16>(v3291)
  t393 = extract<15:8>(v3291)
  t394 = extract<63:56>(v3753)
  t395 = extract<55:48>(v3753)
  t396 = extract<47:40>(v3753)
  t397 = extract<39:32>(v3753)
  t398 = extract<31:24>(v3753)
  t399 = extract<23:16>(v3753)
  t400 = extract<15:8>(v3753)
  t401 = extract<63:56>(v3783)
  t402 = extract<55:48>(v3783)
  t403 = extract<47:40>(v3783)
  t404 = extract<39:32>(v3783)
  t405 = extract<31:24>(v3783)
  t406 = extract<23:16>(v3783)
  t407 = extract<15:8>(v3783)
  t408 = extract<63:56>(v3798)
  t409 = extract<55:48>(v3798)
  t410 = extract<47:40>(v3798)
  t411 = extract<39:32>(v3798)
  t412 = extract<31:24>(v3798)
  t413 = extract<23:16>(v3798)
  t414 = extract<15:8>(v3798)
  t415 = extract<63:56>((v3360 + v3798))
  t416 = extract<55:48>((v3360 + v3798))
  t417 = extract<47:40>((v3360 + v3798))
  t418 = extract<39:32>((v3360 + v3798))
  t419 = extract<31:24>((v3360 + v3798))
  t420 = extract<23:16>((v3360 + v3798))
  t421 = extract<15:8>((v3360 + v3798))
  t422 = (v4435 - v4442)
  t423 = (v4868 - v4875)
  t424 = extract<63:56>((v3798 + v4134))
  t425 = extract<55:48>((v3798 + v4134))
  t426 = extract<47:40>((v3798 + v4134))
  t427 = extract<39:32>((v3798 + v4134))
  t428 = extract<31:24>((v3798 + v4134))
  t429 = extract<23:16>((v3798 + v4134))
  t430 = extract<15:8>((v3798 + v4134))
  t431 = extract<63:56>(v5061)
  t432 = extract<55:48>(v5061)
  t433 = extract<47:40>(v5061)
  t434 = extract<39:32>(v5061)
  t435 = extract<31:24>(v5061)
  t436 = extract<23:16>(v5061)
  t437 = extract<15:8>(v5061)
  t438 = extract<63:56>(v5103)
  t439 = extract<55:48>(v5103)
  t440 = extract<47:40>(v5103)
  t441 = extract<39:32>(v5103)
  t442 = extract<31:24>(v5103)
  t443 = extract<23:16>(v5103)
  t444 = extract<15:8>(v5103)
  t445 = extract<63:56>(v5565)
  t446 = extract<55:48>(v5565)
  t447 = extract<47:40>(v5565)
  t448 = extract<39:32>(v5565)
  t449 = extract<31:24>(v5565)
  t450 = extract<23:16>(v5565)
  t451 = extract<15:8>(v5565)
  t452 = extract<63:56>(v5555)
  t453 = extract<55:48>(v5555)
  t454 = extract<47:40>(v5555)
  t455 = extract<39:32>(v5555)
  t456 = extract<31:24>(v5555)
  t457 = extract<23:16>(v5555)
  t458 = extract<15:8>(v5555)
  t459 = extract<63:56>(v5721)
  t460 = extract<55:48>(v5721)
  t461 = extract<47:40>(v5721)
  t462 = extract<39:32>(v5721)
  t463 = extract<31:24>(v5721)
  t464 = extract<23:16>(v5721)
  t465 = extract<15:8>(v5721)
  t466 = extract<63:56>(v5763)
  t467 = extract<55:48>(v5763)
  t468 = extract<47:40>(v5763)
  t469 = extract<39:32>(v5763)
  t470 = extract<31:24>(v5763)
  t471 = extract<23:16>(v5763)
  t472 = extract<15:8>(v5763)
  t473 = extract<63:56>(v5794)
  t474 = extract<55:48>(v5794)
  t475 = extract<47:40>(v5794)
  t476 = extract<39:32>(v5794)
  t477 = extract<31:24>(v5794)
  t478 = extract<23:16>(v5794)
  t479 = extract<15:8>(v5794)
  t480 = extract<63:56>(v5825)
  t481 = extract<55:48>(v5825)
  t482 = extract<47:40>(v5825)
  t483 = extract<39:32>(v5825)
  t484 = extract<31:24>(v5825)
  t485 = extract<23:16>(v5825)
  t486 = extract<15:8>(v5825)
  t487 = extract<63:56>(v5856)
  t488 = extract<55:48>(v5856)
  t489 = extract<47:40>(v5856)
  t490 = extract<39:32>(v5856)
  t491 = extract<31:24>(v5856)
  t492 = extract<23:16>(v5856)
  t493 = extract<15:8>(v5856)
  t494 = extract<63:56>(v6041)
  t495 = extract<55:48>(v6041)
  t496 = extract<47:40>(v6041)
  t497 = extract<39:32>(v6041)
  t498 = extract<31:24>(v6041)
  t499 = extract<23:16>(v6041)
  t500 = extract<15:8>(v6041)
  t501 = extract<63:56>(v6086)
  t502 = extract<55:48>(v6086)
  t503 = extract<47:40>(v6086)
  t504 = extract<39:32>(v6086)
  t505 = extract<31:24>(v6086)
  t506 = extract<23:16>(v6086)
  t507 = extract<15:8>(v6086)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1422e1e56: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1425eb84c: mov rbp, rsp
    rbp = v2770;

    // 0x1425eb856: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x1425eb85e: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1425eb86d: mov rsi, r8
    rsi = v2796;

    // 0x1425eb870: sub rsi, r10
    rsi = t1;

    // 0x1425eb89c: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x1425eb8e1: mov r11, rdi
    r11 = v2850;

    // 0x1425eb8e4: xor r11, r9
    r11 = t2;

    // 0x1425eb8e7: imul r11, r9
    r11 = t3;

    // 0x1425eb8eb: mov rcx, r11
    rcx = v2929;

    // 0x1425eb8ee: shr rcx, 0x3c
    rcx = t4;

    // 0x1425eb8f2: mov rdx, r11
    rdx = v2929;

    // 0x1425eb8f5: shr rdx, 0x20
    rdx = t5;

    // 0x1425eb8f9: shr rdx, cl
    rdx = t6;

    // 0x1425eb906: mov r14, rdi
    r14 = v2850;

    // 0x1425eb909: xor r14, rbx
    r14 = t7;

    // 0x1425eb90c: imul r14, rbx
    r14 = t8;

    // 0x1425eb910: mov rcx, r14
    rcx = v2969;

    // 0x1425eb913: shr rcx, 0x3c
    rcx = t9;

    // 0x1425eb917: mov r15, r14
    r15 = v2969;

    // 0x1425eb91a: shr r15, 0x20
    r15 = t10;

    // 0x1425eb91e: shr r15, cl
    r15 = t11;

    // 0x1425eb921: xor rdx, r11
    rdx = t12;

    // 0x1425eb924: imul rdx, r9
    rdx = t13;

    // 0x1425eb928: xor r15, r14
    r15 = t14;

    // 0x1425eb92b: imul r15, rbx
    r15 = t15;

    // 0x1425eb92f: xor r15, rdx
    r15 = t16;

    // 0x1425eb93c: xor r11, r15
    r11 = t17;

    // 0x1425eb949: mov rbx, rdi
    rbx = v2850;

    // 0x1425eb94c: xor rbx, r9
    rbx = t18;

    // 0x1425eb94f: imul rbx, r9
    rbx = t19;

    // 0x1425eb953: mov rcx, rbx
    rcx = v3047;

    // 0x1425eb956: shr rcx, 0x3c
    rcx = t20;

    // 0x1425eb95a: mov r14, rbx
    r14 = v3047;

    // 0x1425eb95d: shr r14, 0x20
    r14 = t21;

    // 0x1425eb961: shr r14, cl
    r14 = t22;

    // 0x1425eb964: xor r14, rbx
    r14 = t23;

    // 0x1425eb967: imul r14, r9
    r14 = t24;

    // 0x1425eb96b: xor r14, rdx
    r14 = t25;

    // 0x1425eb978: xor rcx, r14
    rcx = t26;

    // 0x1425eb97b: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x1425eb991: sub r9, r10
    r9 = t27;

    // 0x1425eb994: sub r9, rsi
    r9 = v3127;

    // 0x1425eb99d: or rcx, r11
    rcx = t28;

    // 0x1425eb9a0: sete bl
    rbx = t29;

    // 0x1425eb9ad: mov r14, rdi
    r14 = v2850;

    // 0x1425eb9b0: xor r14, r11
    r14 = t30;

    // 0x1425eb9b3: imul r14, r11
    r14 = t31;

    // 0x1425eb9b7: mov rcx, r14
    rcx = v3174;

    // 0x1425eb9ba: shr rcx, 0x3c
    rcx = t32;

    // 0x1425eb9be: mov r15, r14
    r15 = v3174;

    // 0x1425eb9c1: shr r15, 0x20
    r15 = t33;

    // 0x1425eb9c5: shr r15, cl
    r15 = t34;

    // 0x1425eb9c8: xor r15, r14
    r15 = t35;

    // 0x1425eb9cb: imul r15, r11
    r15 = t36;

    // 0x1425eb9cf: xor r15, rdx
    r15 = t37;

    // 0x1425eb9e4: sete cl
    rcx = t38;

    // 0x1425eb9e7: and ecx, ebx
    rcx = t39;

    // 0x1425eb9e9: mov rbx, rcx
    rbx = v3236;

    // 0x1425eb9f6: imul rcx, rbx
    rcx = t40;

    // 0x1425eb9fa: add rcx, qword ptr [r12 + 0xc0]
    rcx = t41;

    // 0x1425eba09: add rsi, r10
    rsi = v2792;

    // 0x1425eba0c: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1425eba14: mov r14, qword ptr [r12 + 8]
    r14 = v2048;

    // 0x1425eba19: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1425eba25: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1425eba31: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1425eba39: mov r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x1425eba48: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1425eba54: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x1425ebaa5: sub r8, r11
    r8 = v3423;

    // 0x1425ebab8: add r9, r11
    r9 = v3449;

    // 0x1425ebac0: add r9, r10
    r9 = v3457;

    // 0x1425ebacd: xor rdi, r8
    rdi = t42;

    // 0x1425ebad0: imul rdi, r8
    rdi = t43;

    // 0x1425ebad4: mov rcx, rdi
    rcx = v3486;

    // 0x1425ebad7: shr rcx, 0x3c
    rcx = t44;

    // 0x1425ebadb: mov r15, rdi
    r15 = v3486;

    // 0x1425ebade: shr r15, 0x20
    r15 = t45;

    // 0x1425ebae2: shr r15, cl
    r15 = t46;

    // 0x1425ebae5: xor r15, rdi
    r15 = t47;

    // 0x1425ebaf2: mov r11, rsi
    r11 = v3373;

    // 0x1425ebaf5: xor r11, r10
    r11 = v3522;

    // 0x1425ebafc: mov rcx, r11
    rcx = v3533;

    // 0x1425ebb03: mov rdi, r11
    rdi = v3533;

    // 0x1425ebb0d: imul r15, r8
    r15 = t48;

    // 0x1425ebb11: xor r15, rdx
    r15 = t49;

    // 0x1425ebb29: mov r10, rsi
    r10 = v3373;

    // 0x1425ebb2c: xor r10, r8
    r10 = v3595;

    // 0x1425ebb33: mov rcx, r10
    rcx = v3606;

    // 0x1425ebb3a: mov rdx, r10
    rdx = v3606;

    // 0x1425ebb58: mov r10, rsi
    r10 = v3373;

    // 0x1425ebb5b: xor r10, r8
    r10 = v3653;

    // 0x1425ebb62: mov rcx, r10
    rcx = v3664;

    // 0x1425ebb69: mov r11, r10
    r11 = v3664;

    // 0x1425ebb9b: mov rdi, rbx
    rdi = v3243;

    // 0x1425ebba5: imul rdi, r14
    rdi = t50;

    // 0x1425ebbba: imul rax, r14
    rax = t51;

    // 0x1425ebbc8: imul rdi, r8
    rdi = t52;

    // 0x1425ebbd3: add rax, rdi
    rax = t53;

    // 0x1425ebbe8: add r8, r15
    r8 = t54;

    // 0x1425ebbeb: imul r8, rbx
    r8 = t55;

    // 0x1425ebc0b: sub rdi, r8
    rdi = t56;

    // 0x1425ebc0e: imul rdi, rax
    rdi = v3874;

    // 0x1425ebc15: sete bl
    rbx = t57;

    // 0x1425ebc22: mov r11, rsi
    r11 = v3373;

    // 0x1425ebc25: xor r11, r10
    r11 = v3895;

    // 0x1425ebc2c: mov rcx, r11
    rcx = v3906;

    // 0x1425ebc33: mov r15, r11
    r15 = v3906;

    // 0x1425ebc6a: mov r10, rax
    r10 = v3990;

    // 0x1425ebc77: xor rsi, r9
    rsi = v3994;

    // 0x1425ebc7e: mov rcx, rsi
    rcx = v4003;

    // 0x1425ebc8c: mov r11, rsi
    r11 = v4003;

    // 0x1425ebcaf: add rdi, r8
    rdi = t58;

    // 0x1425ebcb2: mov rax, r11
    rax = v4074;

    // 0x1425ebcb5: sub rax, rdi
    rax = t59;

    // 0x1425ebcc2: add r11, rax
    r11 = t60;

    // 0x1425ebcc9: add r11, rdi
    r11 = v4092;

    // 0x1425ebcd6: mov r12, qword ptr [rbp - 0x28]
    r12 = v3334;

    // 0x1425ebcda: mov rsi, r12
    rsi = v4134;

    // 0x1425ebcdd: xor rsi, rdx
    rsi = t61;

    // 0x1425ebce0: imul rsi, rdx
    rsi = t62;

    // 0x1425ebce4: mov rcx, rsi
    rcx = v4145;

    // 0x1425ebce7: shr rcx, 0x3c
    rcx = t63;

    // 0x1425ebceb: mov rax, rsi
    rax = v4145;

    // 0x1425ebcee: shr rax, 0x20
    rax = t64;

    // 0x1425ebcf2: shr rax, cl
    rax = t65;

    // 0x1425ebcff: mov r8, r12
    r8 = v4134;

    // 0x1425ebd02: xor r8, rdi
    r8 = t66;

    // 0x1425ebd05: imul r8, rdi
    r8 = t67;

    // 0x1425ebd09: mov rcx, r8
    rcx = v4185;

    // 0x1425ebd0c: shr rcx, 0x3c
    rcx = t68;

    // 0x1425ebd10: mov r10, r8
    r10 = v4185;

    // 0x1425ebd13: shr r10, 0x20
    r10 = t69;

    // 0x1425ebd17: shr r10, cl
    r10 = t70;

    // 0x1425ebd1a: xor rax, rsi
    rax = t71;

    // 0x1425ebd1d: imul rax, rdx
    rax = t72;

    // 0x1425ebd21: xor r10, r8
    r10 = t73;

    // 0x1425ebd24: imul r10, rdi
    r10 = t74;

    // 0x1425ebd28: xor r10, rax
    r10 = t75;

    // 0x1425ebd35: xor rdx, r10
    rdx = t76;

    // 0x1425ebd42: mov rdi, r12
    rdi = v4134;

    // 0x1425ebd45: xor rdi, rsi
    rdi = t77;

    // 0x1425ebd48: imul rdi, rsi
    rdi = t78;

    // 0x1425ebd4c: mov rcx, rdi
    rcx = v4263;

    // 0x1425ebd4f: shr rcx, 0x3c
    rcx = t79;

    // 0x1425ebd53: mov r8, rdi
    r8 = v4263;

    // 0x1425ebd56: shr r8, 0x20
    r8 = t80;

    // 0x1425ebd5a: shr r8, cl
    r8 = t81;

    // 0x1425ebd5d: xor r8, rdi
    r8 = t82;

    // 0x1425ebd60: imul r8, rsi
    r8 = t83;

    // 0x1425ebd64: xor r8, rax
    r8 = t84;

    // 0x1425ebd71: xor rcx, r8
    rcx = t85;

    // 0x1425ebd8f: sub r10, r11
    r10 = t86;

    // 0x1425ebda0: or rcx, rdx
    rcx = t87;

    // 0x1425ebda3: sete dl
    rdx = t88;

    // 0x1425ebdb0: mov rdi, r12
    rdi = v4134;

    // 0x1425ebdb3: xor rdi, rsi
    rdi = t89;

    // 0x1425ebdb6: imul rdi, rsi
    rdi = t90;

    // 0x1425ebdba: mov rcx, rdi
    rcx = v4388;

    // 0x1425ebdbd: shr rcx, 0x3c
    rcx = t91;

    // 0x1425ebdc1: mov r8, rdi
    r8 = v4388;

    // 0x1425ebdc4: shr r8, 0x20
    r8 = t92;

    // 0x1425ebdc8: shr r8, cl
    r8 = t93;

    // 0x1425ebdcb: xor r8, rdi
    r8 = t94;

    // 0x1425ebdce: imul r8, rsi
    r8 = t95;

    // 0x1425ebdd2: and dl, r9b
    rdx = t96;

    // 0x1425ebdd5: xor r8, rax
    r8 = t97;

    // 0x1425ebdea: sete sil
    rsi = t98;

    // 0x1425ebdf3: mov rdi, rsi
    rdi = v4458;

    // 0x1425ebe04: mov rsi, r12
    rsi = v4134;

    // 0x1425ebe07: xor rsi, rdx
    rsi = t99;

    // 0x1425ebe0a: imul rsi, rdx
    rsi = t100;

    // 0x1425ebe0e: mov rcx, rsi
    rcx = v4489;

    // 0x1425ebe11: shr rcx, 0x3c
    rcx = t101;

    // 0x1425ebe15: mov r8, rsi
    r8 = v4489;

    // 0x1425ebe18: shr r8, 0x20
    r8 = t102;

    // 0x1425ebe1c: shr r8, cl
    r8 = t103;

    // 0x1425ebe1f: xor r8, rsi
    r8 = t104;

    // 0x1425ebe22: imul r8, rdx
    r8 = t105;

    // 0x1425ebe26: xor r8, rax
    r8 = t106;

    // 0x1425ebe29: mov rax, r8
    rax = v4529;

    // 0x1425ebe2c: sub rax, r11
    rax = t107;

    // 0x1425ebe2f: sub rax, r10
    rax = v4538;

    // 0x1425ebe3c: add r9, rax
    r9 = t108;

    // 0x1425ebe49: mov rsi, r12
    rsi = v4134;

    // 0x1425ebe4c: xor rsi, rax
    rsi = t109;

    // 0x1425ebe4f: imul rsi, rax
    rsi = t110;

    // 0x1425ebe53: mov rcx, rsi
    rcx = v4575;

    // 0x1425ebe56: shr rcx, 0x3c
    rcx = t111;

    // 0x1425ebe5a: mov rdx, rsi
    rdx = v4575;

    // 0x1425ebe5d: shr rdx, 0x20
    rdx = t112;

    // 0x1425ebe61: shr rdx, cl
    rdx = t113;

    // 0x1425ebe64: xor rdx, rsi
    rdx = t114;

    // 0x1425ebe71: mov r15, r12
    r15 = v4134;

    // 0x1425ebe74: xor r15, rbx
    r15 = t115;

    // 0x1425ebe77: imul r15, rbx
    r15 = t116;

    // 0x1425ebe7b: mov rcx, r15
    rcx = v4622;

    // 0x1425ebe7e: shr rcx, 0x3c
    rcx = t117;

    // 0x1425ebe82: mov rsi, r15
    rsi = v4622;

    // 0x1425ebe85: shr rsi, 0x20
    rsi = t118;

    // 0x1425ebe89: shr rsi, cl
    rsi = t119;

    // 0x1425ebe8c: imul rdx, rax
    rdx = t120;

    // 0x1425ebe90: xor rsi, r15
    rsi = t121;

    // 0x1425ebe93: imul rsi, rbx
    rsi = t122;

    // 0x1425ebe97: xor rsi, rdx
    rsi = t123;

    // 0x1425ebea4: mov rbx, r12
    rbx = v4134;

    // 0x1425ebea7: xor rbx, rax
    rbx = t124;

    // 0x1425ebeaa: imul rbx, rax
    rbx = t125;

    // 0x1425ebeae: mov rcx, rbx
    rcx = v4684;

    // 0x1425ebeb1: shr rcx, 0x3c
    rcx = t126;

    // 0x1425ebeb5: mov r15, rbx
    r15 = v4684;

    // 0x1425ebeb8: shr r15, 0x20
    r15 = t127;

    // 0x1425ebebc: shr r15, cl
    r15 = t128;

    // 0x1425ebec9: xor rcx, rsi
    rcx = t129;

    // 0x1425ebecc: xor r15, rbx
    r15 = t130;

    // 0x1425ebecf: imul r15, rax
    r15 = t131;

    // 0x1425ebed3: xor r15, rdx
    r15 = t132;

    // 0x1425ebee0: xor rbx, r15
    rbx = t133;

    // 0x1425ebeea: mov rax, qword ptr [rbp - 8]
    rax = v2905;

    // 0x1425ebef5: add rsi, r11
    rsi = v4124;

    // 0x1425ebf02: sub rdi, rsi
    rdi = t134;

    // 0x1425ebf11: or rbx, rcx
    rbx = t135;

    // 0x1425ebf14: sete bl
    rbx = t136;

    // 0x1425ebf17: and bl, al
    rbx = t137;

    // 0x1425ebf23: mov r13, r12
    r13 = v4134;

    // 0x1425ebf26: xor r13, r15
    r13 = t138;

    // 0x1425ebf29: imul r13, r15
    r13 = t139;

    // 0x1425ebf2d: mov rcx, r13
    rcx = v4828;

    // 0x1425ebf30: shr rcx, 0x3c
    rcx = t140;

    // 0x1425ebf34: mov r14, r13
    r14 = v4828;

    // 0x1425ebf37: shr r14, 0x20
    r14 = t141;

    // 0x1425ebf3b: shr r14, cl
    r14 = t142;

    // 0x1425ebf3e: xor r14, r13
    r14 = t143;

    // 0x1425ebf41: imul r14, r15
    r14 = t144;

    // 0x1425ebf45: xor r14, rdx
    r14 = t145;

    // 0x1425ebf57: sete al
    rax = t146;

    // 0x1425ebf5a: mov r15, rax
    r15 = v4892;

    // 0x1425ebf6b: xor r12, r13
    r12 = t147;

    // 0x1425ebf6e: imul r12, r13
    r12 = t148;

    // 0x1425ebf72: mov rcx, r12
    rcx = v4922;

    // 0x1425ebf75: shr rcx, 0x3c
    rcx = t149;

    // 0x1425ebf79: mov r14, r12
    r14 = v4922;

    // 0x1425ebf7c: shr r14, 0x20
    r14 = t150;

    // 0x1425ebf80: shr r14, cl
    r14 = t151;

    // 0x1425ebf8d: xor r14, r12
    r14 = t152;

    // 0x1425ebf90: imul r14, r13
    r14 = t153;

    // 0x1425ebf94: xor r14, rdx
    r14 = t154;

    // 0x1425ebf97: sub r14, r11
    r14 = t155;

    // 0x1425ebf9a: sub r14, r10
    r14 = v4989;

    // 0x1425ebf9d: sub r14, r9
    r14 = v4997;

    // 0x1425ebfa0: sub r14, rdi
    r14 = v5005;

    // 0x1425ebfad: add rax, r14
    rax = t156;

    // 0x1425ebfb0: add rsi, qword ptr [rbp - 0x60]
    rsi = t157;

    // 0x1425ebfb4: add rsi, rdi
    rsi = v5031;

    // 0x1425ebfc1: add rcx, rsi
    rcx = t158;

    // 0x1425ebfc8: add rcx, rax
    rcx = v5049;

    // 0x1425ebfdc: mov r9, qword ptr [rbp - 0x88]
    r9 = v3291;

    // 0x1425ebfe3: imul rax, r9
    rax = t159;

    // 0x1425ebfe7: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3753;

    // 0x1425ebff5: imul rcx, rdx
    rcx = t160;

    // 0x1425ebff9: add rcx, rax
    rcx = t161;

    // 0x1425ec00a: add rax, qword ptr [rbp - 0x40]
    rax = t162;

    // 0x1425ec00e: mov r15, qword ptr [rbp - 0x48]
    r15 = v3243;

    // 0x1425ec012: imul rax, r15
    rax = t163;

    // 0x1425ec016: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4074;

    // 0x1425ec01a: sub rsi, rax
    rsi = t164;

    // 0x1425ec027: add r14, rsi
    r14 = t165;

    // 0x1425ec02a: mov r13, qword ptr [rbp - 0x18]
    r13 = v4045;

    // 0x1425ec032: add r14, rax
    r14 = v5134;

    // 0x1425ec03f: sub rax, r14
    rax = t166;

    // 0x1425ec042: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4351;

    // 0x1425ec051: sub r8, r14
    r8 = t167;

    // 0x1425ec054: sub r8, rax
    r8 = v5199;

    // 0x1425ec061: add rax, r8
    rax = t168;

    // 0x1425ec064: mov r12, qword ptr [rbp - 0x80]
    r12 = v4458;

    // 0x1425ec07a: imul rax, r15
    rax = t169;

    // 0x1425ec088: add rsi, rax
    rsi = t170;

    // 0x1425ec08b: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3859;

    // 0x1425ec08f: imul rsi, rdi
    rsi = v5250;

    // 0x1425ec093: sub rax, rsi
    rax = t171;

    // 0x1425ec0a0: add r8, rax
    r8 = t172;

    // 0x1425ec0ab: sub rax, r8
    rax = v5264;

    // 0x1425ec0b8: add r11, rax
    r11 = t173;

    // 0x1425ec0bb: mov r8, rbx
    r8 = v5182;

    // 0x1425ec0c6: sub rax, r11
    rax = v5297;

    // 0x1425ec0d3: add r10, rax
    r10 = t174;

    // 0x1425ec0d6: mov rbx, r12
    rbx = v5225;

    // 0x1425ec0e1: or rbx, r8
    rbx = v5315;

    // 0x1425ec0e4: mov r8, r9
    r8 = v5089;

    // 0x1425ec0e7: imul r8, rdx
    r8 = t175;

    // 0x1425ec0eb: mov rdx, qword ptr [rbp - 0x20]
    rdx = t176;

    // 0x1425ec0ef: imul rdx, rdi
    rdx = v5380;

    // 0x1425ec0f3: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3783;

    // 0x1425ec0fa: sub rcx, rdx
    rcx = t177;

    // 0x1425ec0fd: add rcx, r8
    rcx = t178;

    // 0x1425ec100: mov r8, rcx
    r8 = v5396;

    // 0x1425ec103: sub rax, r10
    rax = v5332;

    // 0x1425ec110: add r11, rax
    r11 = t179;

    // 0x1425ec113: mov r9, qword ptr [rbp - 0x30]
    r9 = v4784;

    // 0x1425ec11b: sub rax, r11
    rax = v5406;

    // 0x1425ec128: add r12, rax
    r12 = t180;

    // 0x1425ec12b: mov rcx, rdi
    rcx = v5258;

    // 0x1425ec12e: or rcx, r9
    rcx = v5448;

    // 0x1425ec131: mov r10, r15
    r10 = v5132;

    // 0x1425ec134: or rcx, r15
    rcx = t181;

    // 0x1425ec137: mov r15, qword ptr [rbp - 0x68]
    r15 = v4953;

    // 0x1425ec13b: or rcx, r15
    rcx = v5459;

    // 0x1425ec146: or r15, r9
    r15 = v5424;

    // 0x1425ec149: mov rax, rdx
    rax = v5382;

    // 0x1425ec14c: mov rdx, qword ptr [rbp - 0x58]
    rdx = t182;

    // 0x1425ec150: sub rdx, rax
    rdx = t183;

    // 0x1425ec153: add rax, qword ptr [rbp - 0x10]
    rax = t184;

    // 0x1425ec157: or rcx, rbx
    rcx = v5468;

    // 0x1425ec15a: or rbx, r13
    rbx = v5158;

    // 0x1425ec161: sub rdx, r8
    rdx = v5501;

    // 0x1425ec164: add rax, r8
    rax = v5509;

    // 0x1425ec16b: add rax, rdx
    rax = v5543;

    // 0x1425ec16e: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2673;

    // 0x1425ec175: mov rdx, qword ptr [rbp - 8]
    rdx = v5061;

    // 0x1425ec18f: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3293;

    // 0x1425ec196: imul r13, r9
    r13 = t185;

    // 0x1425ec19a: mov rax, r10
    rax = v5457;

    // 0x1425ec19d: imul rax, r9
    rax = t186;

    // 0x1425ec1ab: mov rdx, rax
    rdx = v5601;

    // 0x1425ec1ae: imul rdx, r8
    rdx = t187;

    // 0x1425ec1b2: add rdx, r13
    rdx = t188;

    // 0x1425ec1b5: imul rax, r12
    rax = t189;

    // 0x1425ec1bd: imul r12, r9
    r12 = t190;

    // 0x1425ec1c1: imul r9, r8
    r9 = t191;

    // 0x1425ec1c5: mov r13, r9
    r13 = v5631;

    // 0x1425ec1c8: add r12, rax
    r12 = t192;

    // 0x1425ec1cb: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3103;

    // 0x1425ec1d2: lea r8, [r12 + r9]
    r8 = t193;

    // 0x1425ec1d6: mov r10, qword ptr [rbp - 0x50]
    r10 = v3859;

    // 0x1425ec1da: imul r8, r10
    r8 = v5647;

    // 0x1425ec1de: sub rax, r8
    rax = t194;

    // 0x1425ec1e1: add rax, r13
    rax = t195;

    // 0x1425ec1e4: mov r13, qword ptr [rbp - 0xb8]
    r13 = v2792;

    // 0x1425ec1eb: add r12, r13
    r12 = t196;

    // 0x1425ec1ee: sub r12, r8
    r12 = t197;

    // 0x1425ec1f1: add r8, rdx
    r8 = t198;

    // 0x1425ec1f8: sub r12, rax
    r12 = v5681;

    // 0x1425ec1fb: add r8, rax
    r8 = v5689;

    // 0x1425ec202: add r8, r12
    r8 = v5709;

    // 0x1425ec209: or rcx, qword ptr [rbp - 0x18]
    rcx = v5517;

    // 0x1425ec217: imul rax, rcx
    rax = t199;

    // 0x1425ec225: add rdx, rax
    rdx = t200;

    // 0x1425ec228: imul rdx, qword ptr [rbp - 0xc0]
    rdx = t201;

    // 0x1425ec23e: imul rax, rcx
    rax = t202;

    // 0x1425ec24c: add rdx, rax
    rdx = t203;

    // 0x1425ec24f: imul rdx, qword ptr [rbp - 0xc8]
    rdx = t204;

    // 0x1425ec268: imul rax, rcx
    rax = t205;

    // 0x1425ec276: add rdx, rax
    rdx = t206;

    // 0x1425ec279: imul rdx, r13
    rdx = t207;

    // 0x1425ec28e: imul rax, rcx
    rax = t208;

    // 0x1425ec29c: add rcx, rax
    rcx = t209;

    // 0x1425ec29f: imul rcx, r9
    rcx = t210;

    // 0x1425ec2aa: mov rax, qword ptr [rbp - 0x48]
    rax = v3243;

    // 0x1425ec2bc: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3347;

    // 0x1425ec2c3: imul rdx, r9
    rdx = t211;

    // 0x1425ec2c7: imul rax, r9
    rax = t212;

    // 0x1425ec2d5: mov r12, rax
    r12 = v5883;

    // 0x1425ec2d8: imul r12, r8
    r12 = t213;

    // 0x1425ec2dc: add r12, rdx
    r12 = t214;

    // 0x1425ec2df: imul rax, rcx
    rax = t215;

    // 0x1425ec2ed: mov r13, qword ptr [rbp - 0x98]
    r13 = v2794;

    // 0x1425ec308: imul rcx, r9
    rcx = t216;

    // 0x1425ec30c: add rcx, rax
    rcx = t217;

    // 0x1425ec30f: add rdx, rcx
    rdx = t218;

    // 0x1425ec312: imul rdx, r10
    rdx = v5942;

    // 0x1425ec316: imul r9, r8
    r9 = t219;

    // 0x1425ec31a: sub rax, rdx
    rax = t220;

    // 0x1425ec31d: add rax, r9
    rax = t221;

    // 0x1425ec331: add r8, rcx
    r8 = t222;

    // 0x1425ec334: add r12, rdx
    r12 = t223;

    // 0x1425ec337: sub r8, rdx
    r8 = t224;

    // 0x1425ec33a: add r12, rax
    r12 = v5995;

    // 0x1425ec33d: sub r8, rax
    r8 = v6003;

    // 0x1425ec34a: add rax, r8
    rax = t225;

    // 0x1425ec351: add rax, r12
    rax = v6011;

    // 0x1425ec35b: add r14, qword ptr [rbp - 0x60]
    r14 = t226;

    // 0x1425ec35f: add r14, qword ptr [rbp - 0x40]
    r14 = v6060;

    // 0x1425ec36d: add rax, r14
    rax = t227;

    // 0x1425ec370: add rax, qword ptr [rbp - 0x38]
    rax = v6078;

    // 0x1425ec37b: add rsi, qword ptr [rbp - 0xe0]
    rsi = t228;

    // 0x1425ec382: add rsi, qword ptr [rbp - 0x28]
    rsi = v6105;

    // 0x1425ec386: add rsi, qword ptr [rbp - 0x78]
    rsi = v6113;

    // 0x1425ec38a: add rsi, qword ptr [rbp - 0x70]
    rsi = v6121;

    // 0x1425ec38e: add rsi, r11
    rsi = v6129;

    // 0x1425ec391: add rsi, qword ptr [rbp - 0x20]
    rsi = v6137;

    // 0x1425ec39f: add rax, rsi
    rax = t229;

    // 0x1425ec3a2: add rax, qword ptr [rbp - 8]
    rax = t230;

    // 0x1425ec3a6: mov r12, rdi
    r12 = v5563;

    // 0x1425ec3b0: pop rbp
    rbp = v2057;

    // 0x14043fe85: mov rsp, r12
    rsp = v6171;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5555;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5721;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5763;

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
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v5794;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5825;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v5856;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6041;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043fe95: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t231;
    *(uint8_t*)0x7fff001fee4e = t232;
    *(uint8_t*)0x7fff001fee4d = t233;
    *(uint8_t*)0x7fff001fee4c = t234;
    *(uint8_t*)0x7fff001fee4b = t235;
    *(uint8_t*)0x7fff001fee4a = t236;
    *(uint8_t*)0x7fff001fee49 = t237;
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
    *(uint8_t*)0x7fff001fee77 = t238;
    *(uint8_t*)0x7fff001fee76 = t239;
    *(uint8_t*)0x7fff001fee75 = t240;
    *(uint8_t*)0x7fff001fee74 = t241;
    *(uint8_t*)0x7fff001fee73 = t242;
    *(uint8_t*)0x7fff001fee72 = t243;
    *(uint8_t*)0x7fff001fee71 = t244;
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
    *(uint8_t*)0x7fff001fee97 = t245;
    *(uint8_t*)0x7fff001fee96 = t246;
    *(uint8_t*)0x7fff001fee95 = t247;
    *(uint8_t*)0x7fff001fee94 = t248;
    *(uint8_t*)0x7fff001fee93 = t249;
    *(uint8_t*)0x7fff001fee92 = t250;
    *(uint8_t*)0x7fff001fee91 = t251;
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
    *(uint8_t*)0x7fff001feecf = t252;
    *(uint8_t*)0x7fff001feece = t253;
    *(uint8_t*)0x7fff001feecd = t254;
    *(uint8_t*)0x7fff001feecc = t255;
    *(uint8_t*)0x7fff001feecb = t256;
    *(uint8_t*)0x7fff001feeca = t257;
    *(uint8_t*)0x7fff001feec9 = t258;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t259;
    *(uint8_t*)0x7fff001fee26 = t260;
    *(uint8_t*)0x7fff001fee25 = t261;
    *(uint8_t*)0x7fff001fee24 = t262;
    *(uint8_t*)0x7fff001fee23 = t263;
    *(uint8_t*)0x7fff001fee22 = t264;
    *(uint8_t*)0x7fff001fee21 = t265;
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
    *(uint8_t*)0x7fff001fef2f = t266;
    *(uint8_t*)0x7fff001fef2e = t267;
    *(uint8_t*)0x7fff001fef2d = t268;
    *(uint8_t*)0x7fff001fef2c = t269;
    *(uint8_t*)0x7fff001fef2b = t270;
    *(uint8_t*)0x7fff001fef2a = t271;
    *(uint8_t*)0x7fff001fef29 = t272;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t273;
    *(uint8_t*)0x7fff001fef3e = t274;
    *(uint8_t*)0x7fff001fef3d = t275;
    *(uint8_t*)0x7fff001fef3c = t276;
    *(uint8_t*)0x7fff001fef3b = t277;
    *(uint8_t*)0x7fff001fef3a = t278;
    *(uint8_t*)0x7fff001fef39 = t279;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t280;
    *(uint8_t*)0x7fff001fef46 = t281;
    *(uint8_t*)0x7fff001fef45 = t282;
    *(uint8_t*)0x7fff001fef44 = t283;
    *(uint8_t*)0x7fff001fef43 = t284;
    *(uint8_t*)0x7fff001fef42 = t285;
    *(uint8_t*)0x7fff001fef41 = t286;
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
    *(uint8_t*)0x7fff001fef67 = t287;
    *(uint8_t*)0x7fff001fef66 = t288;
    *(uint8_t*)0x7fff001fef65 = t289;
    *(uint8_t*)0x7fff001fef64 = t290;
    *(uint8_t*)0x7fff001fef63 = t291;
    *(uint8_t*)0x7fff001fef62 = t292;
    *(uint8_t*)0x7fff001fef61 = t293;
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
    *(uint8_t*)0x7fff001fef97 = t294;
    *(uint8_t*)0x7fff001fef96 = t295;
    *(uint8_t*)0x7fff001fef95 = t296;
    *(uint8_t*)0x7fff001fef94 = t297;
    *(uint8_t*)0x7fff001fef93 = t298;
    *(uint8_t*)0x7fff001fef92 = t299;
    *(uint8_t*)0x7fff001fef91 = t300;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t301;
    *(uint8_t*)0x7fff001fef9e = t302;
    *(uint8_t*)0x7fff001fef9d = t303;
    *(uint8_t*)0x7fff001fef9c = t304;
    *(uint8_t*)0x7fff001fef9b = t305;
    *(uint8_t*)0x7fff001fef9a = t306;
    *(uint8_t*)0x7fff001fef99 = t307;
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
    *(uint8_t*)0x7fff001fefb7 = t308;
    *(uint8_t*)0x7fff001fefb6 = t309;
    *(uint8_t*)0x7fff001fefb5 = t310;
    *(uint8_t*)0x7fff001fefb4 = t311;
    *(uint8_t*)0x7fff001fefb3 = t312;
    *(uint8_t*)0x7fff001fefb2 = t313;
    *(uint8_t*)0x7fff001fefb1 = t314;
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

    // 0x14049a0d9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1422e1e67: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1422e1e78: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1425eb84b: push rbp
    *(uint8_t*)0x7fff001fee37 = t287;
    *(uint8_t*)0x7fff001fee36 = t288;
    *(uint8_t*)0x7fff001fee35 = t289;
    *(uint8_t*)0x7fff001fee34 = t290;
    *(uint8_t*)0x7fff001fee33 = t291;
    *(uint8_t*)0x7fff001fee32 = t292;
    *(uint8_t*)0x7fff001fee31 = t293;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1425eb87d: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe3584105fa20e9ba;

    // 0x1425eb892: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x69321f2239abddc;

    // 0x1425eb899: mov dword ptr [rbp - 0x18], edi
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x1425eb8ae: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x69321f2239abddb;

    // 0x1425eb8b9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2871;

    // 0x1425eb8cd: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa60c85f836d9fac6;

    // 0x1425eb8d3: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2905;

    // 0x1425eb983: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t315;
    *(uint8_t*)0x7fff001fed5e = t316;
    *(uint8_t*)0x7fff001fed5d = t317;
    *(uint8_t*)0x7fff001fed5c = t318;
    *(uint8_t*)0x7fff001fed5b = t319;
    *(uint8_t*)0x7fff001fed5a = t320;
    *(uint8_t*)0x7fff001fed59 = t321;
    *(uint64_t*)0x7fff001fed58 = v3103;

    // 0x1425eb98a: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t322;
    *(uint8_t*)0x7fff001fed7e = t323;
    *(uint8_t*)0x7fff001fed7d = t324;
    *(uint8_t*)0x7fff001fed7c = t325;
    *(uint8_t*)0x7fff001fed7b = t326;
    *(uint8_t*)0x7fff001fed7a = t327;
    *(uint8_t*)0x7fff001fed79 = t328;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x1425eb9dc: cmp r15, rcx
    *(bytes<0>*)<sym> = t329;

    // 0x1425eb9e7: and ecx, ebx
    *(bytes<0>*)<sym> = t330;

    // 0x1425eba02: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t331;
    *(uint8_t*)0x7fff001fed56 = t332;
    *(uint8_t*)0x7fff001fed55 = t333;
    *(uint8_t*)0x7fff001fed54 = t334;
    *(uint8_t*)0x7fff001fed53 = t335;
    *(uint8_t*)0x7fff001fed52 = t336;
    *(uint8_t*)0x7fff001fed51 = t337;
    *(uint64_t*)0x7fff001fed50 = v3251;

    // 0x1425eba10: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x37;
    *(uint8_t*)0x7fff001fedd6 = 0x75;
    *(uint8_t*)0x7fff001fedd5 = 0xcd;
    *(uint8_t*)0x7fff001fedd4 = 0x58;
    *(uint8_t*)0x7fff001fedd3 = 0xeb;
    *(uint8_t*)0x7fff001fedd2 = 0xf7;
    *(uint8_t*)0x7fff001fedd1 = 0xe;
    *(uint64_t*)0x7fff001fedd0 = v3278;

    // 0x1425eba1e: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t338;
    *(uint8_t*)0x7fff001fed86 = t339;
    *(uint8_t*)0x7fff001fed85 = t340;
    *(uint8_t*)0x7fff001fed84 = t341;
    *(uint8_t*)0x7fff001fed83 = t342;
    *(uint8_t*)0x7fff001fed82 = t343;
    *(uint8_t*)0x7fff001fed81 = t344;
    *(uint64_t*)0x7fff001fed80 = v3293;

    // 0x1425eba2a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t345;
    *(uint8_t*)0x7fff001fed76 = t346;
    *(uint8_t*)0x7fff001fed75 = t347;
    *(uint8_t*)0x7fff001fed74 = t348;
    *(uint8_t*)0x7fff001fed73 = t349;
    *(uint8_t*)0x7fff001fed72 = t350;
    *(uint8_t*)0x7fff001fed71 = t351;
    *(uint64_t*)0x7fff001fed70 = v3306;

    // 0x1425eba41: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t352;
    *(uint8_t*)0x7fff001fed6e = t353;
    *(uint8_t*)0x7fff001fed6d = t354;
    *(uint8_t*)0x7fff001fed6c = t355;
    *(uint8_t*)0x7fff001fed6b = t356;
    *(uint8_t*)0x7fff001fed6a = t357;
    *(uint8_t*)0x7fff001fed69 = t358;
    *(uint64_t*)0x7fff001fed68 = v3321;

    // 0x1425eba50: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t359;
    *(uint8_t*)0x7fff001fee0e = t360;
    *(uint8_t*)0x7fff001fee0d = t361;
    *(uint8_t*)0x7fff001fee0c = t362;
    *(uint8_t*)0x7fff001fee0b = t363;
    *(uint8_t*)0x7fff001fee0a = t364;
    *(uint8_t*)0x7fff001fee09 = t365;
    *(uint64_t*)0x7fff001fee08 = v3334;

    // 0x1425eba5c: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t366;
    *(uint8_t*)0x7fff001fed66 = t367;
    *(uint8_t*)0x7fff001fed65 = t368;
    *(uint8_t*)0x7fff001fed64 = t369;
    *(uint8_t*)0x7fff001fed63 = t370;
    *(uint8_t*)0x7fff001fed62 = t371;
    *(uint8_t*)0x7fff001fed61 = t372;
    *(uint64_t*)0x7fff001fed60 = v3347;

    // 0x1425eba68: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3360;

    // 0x1425ebb14: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t373;
    *(uint8_t*)0x7fff001fedf6 = t374;
    *(uint8_t*)0x7fff001fedf5 = t375;
    *(uint8_t*)0x7fff001fedf4 = t376;
    *(uint8_t*)0x7fff001fedf3 = t377;
    *(uint8_t*)0x7fff001fedf2 = t378;
    *(uint8_t*)0x7fff001fedf1 = t379;
    *(uint64_t*)0x7fff001fedf0 = v3566;

    // 0x1425ebb97: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t380;
    *(uint8_t*)0x7fff001fedee = t381;
    *(uint8_t*)0x7fff001feded = t382;
    *(uint8_t*)0x7fff001fedec = t383;
    *(uint8_t*)0x7fff001fedeb = t384;
    *(uint8_t*)0x7fff001fedea = t385;
    *(uint8_t*)0x7fff001fede9 = t386;
    *(uint64_t*)0x7fff001fede8 = v3243;

    // 0x1425ebb9e: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t387;
    *(uint8_t*)0x7fff001fedae = t388;
    *(uint8_t*)0x7fff001fedad = t389;
    *(uint8_t*)0x7fff001fedac = t390;
    *(uint8_t*)0x7fff001fedab = t391;
    *(uint8_t*)0x7fff001fedaa = t392;
    *(uint8_t*)0x7fff001feda9 = t393;
    *(uint64_t*)0x7fff001feda8 = v3291;

    // 0x1425ebba9: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t394;
    *(uint8_t*)0x7fff001fee26 = t395;
    *(uint8_t*)0x7fff001fee25 = t396;
    *(uint8_t*)0x7fff001fee24 = t397;
    *(uint8_t*)0x7fff001fee23 = t398;
    *(uint8_t*)0x7fff001fee22 = t399;
    *(uint8_t*)0x7fff001fee21 = t400;
    *(uint64_t*)0x7fff001fee20 = v3753;

    // 0x1425ebbcc: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t401;
    *(uint8_t*)0x7fff001fed8e = t402;
    *(uint8_t*)0x7fff001fed8d = t403;
    *(uint8_t*)0x7fff001fed8c = t404;
    *(uint8_t*)0x7fff001fed8b = t405;
    *(uint8_t*)0x7fff001fed8a = t406;
    *(uint8_t*)0x7fff001fed89 = t407;
    *(uint64_t*)0x7fff001fed88 = v3783;

    // 0x1425ebbd6: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t408;
    *(uint8_t*)0x7fff001fedde = t409;
    *(uint8_t*)0x7fff001feddd = t410;
    *(uint8_t*)0x7fff001feddc = t411;
    *(uint8_t*)0x7fff001feddb = t412;
    *(uint8_t*)0x7fff001fedda = t413;
    *(uint8_t*)0x7fff001fedd9 = t414;
    *(uint64_t*)0x7fff001fedd8 = v3798;

    // 0x1425ebbda: add qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t415;
    *(uint8_t*)0x7fff001fee16 = t416;
    *(uint8_t*)0x7fff001fee15 = t417;
    *(uint8_t*)0x7fff001fee14 = t418;
    *(uint8_t*)0x7fff001fee13 = t419;
    *(uint8_t*)0x7fff001fee12 = t420;
    *(uint8_t*)0x7fff001fee11 = t421;
    *(uint64_t*)0x7fff001fee10 = t176;

    // 0x1425ebbfd: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3859;

    // 0x1425ebc47: mov qword ptr [rcx + r9], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v3373;

    // 0x1425ebc64: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9f9e6f92622216df;

    // 0x1425ebc85: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x1425ebc9d: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4045;

    // 0x1425ebcab: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v4074;

    // 0x1425ebd77: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x68;
    *(uint8_t*)0x7fff001fed9e = 0xe6;
    *(uint8_t*)0x7fff001fed9d = 0x24;
    *(uint8_t*)0x7fff001fed9c = 0xb6;
    *(uint8_t*)0x7fff001fed9b = 0xe3;
    *(uint8_t*)0x7fff001fed9a = 0x74;
    *(uint8_t*)0x7fff001fed99 = 0xf5;
    *(uint64_t*)0x7fff001fed98 = v2794;

    // 0x1425ebd95: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4351;

    // 0x1425ebde2: cmp r8, rcx
    *(bytes<0>*)<sym> = t422;

    // 0x1425ebdf6: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4458;

    // 0x1425ebf09: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4784;

    // 0x1425ebf54: cmp r14, rcx
    *(bytes<0>*)<sym> = t423;

    // 0x1425ebf5d: add qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = t424;
    *(uint8_t*)0x7fff001fedde = t425;
    *(uint8_t*)0x7fff001feddd = t426;
    *(uint8_t*)0x7fff001feddc = t427;
    *(uint8_t*)0x7fff001feddb = t428;
    *(uint8_t*)0x7fff001fedda = t429;
    *(uint8_t*)0x7fff001fedd9 = t430;
    *(uint64_t*)0x7fff001fedd8 = t182;

    // 0x1425ebf89: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4953;

    // 0x1425ebfcb: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t431;
    *(uint8_t*)0x7fff001fee2e = t432;
    *(uint8_t*)0x7fff001fee2d = t433;
    *(uint8_t*)0x7fff001fee2c = t434;
    *(uint8_t*)0x7fff001fee2b = t435;
    *(uint8_t*)0x7fff001fee2a = t436;
    *(uint8_t*)0x7fff001fee29 = t437;
    *(uint64_t*)0x7fff001fee28 = v5061;

    // 0x1425ebffc: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t438;
    *(uint8_t*)0x7fff001fee26 = t439;
    *(uint8_t*)0x7fff001fee25 = t440;
    *(uint8_t*)0x7fff001fee24 = t441;
    *(uint8_t*)0x7fff001fee23 = t442;
    *(uint8_t*)0x7fff001fee22 = t443;
    *(uint8_t*)0x7fff001fee21 = t444;
    *(uint64_t*)0x7fff001fee20 = v5103;

    // 0x1425ec04d: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5184;

    // 0x1425ec06c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5227;

    // 0x1425ec0a7: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5282;

    // 0x1425ec0c2: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5317;

    // 0x1425ec0dd: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5352;

    // 0x1425ec142: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5475;

    // 0x1425ec179: mov qword ptr [rdi], rdx
    *(uint8_t*)0x7fff001fee47 = t445;
    *(uint8_t*)0x7fff001fee46 = t446;
    *(uint8_t*)0x7fff001fee45 = t447;
    *(uint8_t*)0x7fff001fee44 = t448;
    *(uint8_t*)0x7fff001fee43 = t449;
    *(uint8_t*)0x7fff001fee42 = t450;
    *(uint8_t*)0x7fff001fee41 = t451;
    *(uint64_t*)0x7fff001fee40 = v5565;

    // 0x1425ec17c: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t452;
    *(uint8_t*)0x7fff001fee4e = t453;
    *(uint8_t*)0x7fff001fee4d = t454;
    *(uint8_t*)0x7fff001fee4c = t455;
    *(uint8_t*)0x7fff001fee4b = t456;
    *(uint8_t*)0x7fff001fee4a = t457;
    *(uint8_t*)0x7fff001fee49 = t458;
    *(uint64_t*)0x7fff001fee48 = v5555;

    // 0x1425ec205: mov qword ptr [rdi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t459;
    *(uint8_t*)0x7fff001fee76 = t460;
    *(uint8_t*)0x7fff001fee75 = t461;
    *(uint8_t*)0x7fff001fee74 = t462;
    *(uint8_t*)0x7fff001fee73 = t463;
    *(uint8_t*)0x7fff001fee72 = t464;
    *(uint8_t*)0x7fff001fee71 = t465;
    *(uint64_t*)0x7fff001fee70 = v5721;

    // 0x1425ec230: mov qword ptr [rdi + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t466;
    *(uint8_t*)0x7fff001fee96 = t467;
    *(uint8_t*)0x7fff001fee95 = t468;
    *(uint8_t*)0x7fff001fee94 = t469;
    *(uint8_t*)0x7fff001fee93 = t470;
    *(uint8_t*)0x7fff001fee92 = t471;
    *(uint8_t*)0x7fff001fee91 = t472;
    *(uint64_t*)0x7fff001fee90 = v5763;

    // 0x1425ec257: mov qword ptr [rdi + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t473;
    *(uint8_t*)0x7fff001fef3e = t474;
    *(uint8_t*)0x7fff001fef3d = t475;
    *(uint8_t*)0x7fff001fef3c = t476;
    *(uint8_t*)0x7fff001fef3b = t477;
    *(uint8_t*)0x7fff001fef3a = t478;
    *(uint8_t*)0x7fff001fef39 = t479;
    *(uint64_t*)0x7fff001fef38 = v5794;

    // 0x1425ec27d: mov qword ptr [rdi + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t480;
    *(uint8_t*)0x7fff001fef46 = t481;
    *(uint8_t*)0x7fff001fef45 = t482;
    *(uint8_t*)0x7fff001fef44 = t483;
    *(uint8_t*)0x7fff001fef43 = t484;
    *(uint8_t*)0x7fff001fef42 = t485;
    *(uint8_t*)0x7fff001fef41 = t486;
    *(uint64_t*)0x7fff001fef40 = v5825;

    // 0x1425ec2a3: mov qword ptr [rdi + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t487;
    *(uint8_t*)0x7fff001fef96 = t488;
    *(uint8_t*)0x7fff001fef95 = t489;
    *(uint8_t*)0x7fff001fef94 = t490;
    *(uint8_t*)0x7fff001fef93 = t491;
    *(uint8_t*)0x7fff001fef92 = t492;
    *(uint8_t*)0x7fff001fef91 = t493;
    *(uint64_t*)0x7fff001fef90 = v5856;

    // 0x1425ec354: mov qword ptr [rdi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t494;
    *(uint8_t*)0x7fff001fefb6 = t495;
    *(uint8_t*)0x7fff001fefb5 = t496;
    *(uint8_t*)0x7fff001fefb4 = t497;
    *(uint8_t*)0x7fff001fefb3 = t498;
    *(uint8_t*)0x7fff001fefb2 = t499;
    *(uint8_t*)0x7fff001fefb1 = t500;
    *(uint64_t*)0x7fff001fefb0 = v6041;

    // 0x1425ec374: mov qword ptr [rdi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t501;
    *(uint8_t*)0x7fff001fefde = t502;
    *(uint8_t*)0x7fff001fefdd = t503;
    *(uint8_t*)0x7fff001fefdc = t504;
    *(uint8_t*)0x7fff001fefdb = t505;
    *(uint8_t*)0x7fff001fefda = t506;
    *(uint8_t*)0x7fff001fefd9 = t507;
    *(uint64_t*)0x7fff001fefd8 = v6086;

    // 0x14043fe88: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xfe;
    *(uint64_t*)0x7fff001fee38 = 0x14043fe8d;

    // 0x14043fe95: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xfe;
    *(uint64_t*)0x7fff001feff8 = 0x14043fe99;

    // 0x1950: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
