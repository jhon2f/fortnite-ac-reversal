# Devirtualized pseudocode — chain driver_14040a294

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040a294` |
| seed | `0x6887e3e3883a9c94` |
| insns_emulated | `4000` |
| expected_insns | `698` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1950` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 667 |
| raw mem_writes | 7478 |
| stmts after lifting | 8145 |
| constant-only writes before fold | 7257 |
| constant-only writes after fold  | 7257 |
| byte-stores coalesced | 97 |
| stmts killed by DCE | 6809 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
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
   t28 = (v3127 - v2884)
   t29 = (v3096 | v3029)
   t30 = concat(0x0, ((v3159 == 1) ? 0x1 : 0x0))
   t31 = (v3165 ^ v3163)
   t32 = (v3167 * v3163)
   t33 = (v3178 >> 0x3c)
   t34 = (v3187 >> 0x20)
   t35 = (v3189 >> (zext<64>(extract<7:0>(v3180)) & 0x3f))
   t36 = (v3196 ^ v3174)
   t37 = (v3203 * v3163)
   t38 = (v3210 ^ v3005)
   t39 = concat(0x0, ((v3229 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v3235)
   t41 = (v3245 * v3243)
   t42 = (v3247 + v2390)
   t43 = (v2884 + v2792)
   t44 = (v2850 ^ v3477)
   t45 = (v3479 * v3477)
   t46 = (v3490 >> 0x3c)
   t47 = (v3499 >> 0x20)
   t48 = (v3501 >> (zext<64>(extract<7:0>(v3492)) & 0x3f))
   t49 = (v3508 ^ v3486)
   t50 = (v3515 * v3477)
   t51 = (v3562 ^ v3005)
   t52 = (v3740 * v3291)
   t53 = (v3770 * v3291)
   t54 = (v3753 * v3781)
   t55 = (v3777 + v3783)
   t56 = (v3834 + v3566)
   t57 = (v3836 * v3243)
   t58 = (v3872 - v3844)
   t59 = concat(extract<63:8>(v3243), 0x0)
   t60 = (v3882 + v3844)
   t61 = (v4100 - v4092)
   t62 = (v4110 + v4102)
   t63 = (v4136 ^ v4132)
   t64 = (v4138 * v4132)
   t65 = (v4149 >> 0x3c)
   t66 = (v4158 >> 0x20)
   t67 = (v4160 >> (zext<64>(extract<7:0>(v4151)) & 0x3f))
   t68 = (v4176 ^ v4174)
   t69 = (v4178 * v4174)
   t70 = (v4189 >> 0x3c)
   t71 = (v4198 >> 0x20)
   t72 = (v4200 >> (zext<64>(extract<7:0>(v4191)) & 0x3f))
   t73 = (v4167 ^ v4145)
   t74 = (v4214 * v4132)
   t75 = (v4207 ^ v4185)
   t76 = (v4225 * v4174)
   t77 = (v4232 ^ v4221)
   t78 = (v4243 ^ v4236)
   t79 = (v4254 ^ v4252)
   t80 = (v4256 * v4252)
   t81 = (v4267 >> 0x3c)
   t82 = (v4276 >> 0x20)
   t83 = (v4278 >> (zext<64>(extract<7:0>(v4269)) & 0x3f))
   t84 = (v4285 ^ v4263)
   t85 = (v4292 * v4252)
   t86 = (v4299 ^ v4221)
   t87 = (v4310 ^ v4303)
   t88 = (v4341 - v4124)
   t89 = (v4312 | v4245)
   t90 = concat(extract<63:8>(v4245), ((v4373 == 1) ? 0x1 : 0x0))
   t91 = (v4379 ^ v4377)
   t92 = (v4381 * v4377)
   t93 = (v4392 >> 0x3c)
   t94 = (v4401 >> 0x20)
   t95 = (v4403 >> (zext<64>(extract<7:0>(v4394)) & 0x3f))
   t96 = (v4410 ^ v4388)
   t97 = (v4417 * v4377)
   t98 = concat(extract<63:8>(v4245), (((v4373 == 1) ? 0x1 : 0x0) & 0x1))
   t99 = (v4424 ^ v4221)
  t100 = concat(0x0, ((v4450 == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v4457)
  t102 = zext<?>(v4460)
  t103 = (v4483 ^ v4481)
  t104 = (v4485 * v4481)
  t105 = (v4496 >> 0x3c)
  t106 = (v4505 >> 0x20)
  t107 = (v4507 >> (zext<64>(extract<7:0>(v4498)) & 0x3f))
  t108 = (v4514 ^ v4492)
  t109 = (v4521 * v4481)
  t110 = (v4528 ^ v4221)
  t111 = (v4539 - v4124)
  t112 = (v4541 - v4364)
  t113 = (v4557 + v4549)
  t114 = (v4569 ^ v4567)
  t115 = (v4571 * v4567)
  t116 = (v4582 >> 0x3c)
  t117 = (v4591 >> 0x20)
  t118 = (v4593 >> (zext<64>(extract<7:0>(v4584)) & 0x3f))
  t119 = (v4600 ^ v4578)
  t120 = (v4616 ^ v4614)
  t121 = (v4618 * v4614)
  t122 = (v4629 >> 0x3c)
  t123 = (v4638 >> 0x20)
  t124 = (v4640 >> (zext<64>(extract<7:0>(v4631)) & 0x3f))
  t125 = (v4607 * v4567)
  t126 = (v4647 ^ v4625)
  t127 = (v4658 * v4614)
  t128 = (v4665 ^ v4654)
  t129 = (v4678 ^ v4676)
  t130 = (v4680 * v4676)
  t131 = (v4691 >> 0x3c)
  t132 = (v4700 >> 0x20)
  t133 = (v4702 >> (zext<64>(extract<7:0>(v4693)) & 0x3f))
  t134 = (v4716 ^ v4669)
  t135 = (v4709 ^ v4687)
  t136 = (v4725 * v4676)
  t137 = (v4732 ^ v4654)
  t138 = (v4743 ^ v4736)
  t139 = (v4559 * v4468)
  t140 = (v4364 + v4752)
  t141 = (v4767 + v4124)
  t142 = (v4777 - v4769)
  t143 = (v4745 | v4718)
  t144 = concat(extract<63:8>(v4804), ((v4809 == 1) ? 0x1 : 0x0))
  t145 = concat(extract<63:8>(v4804), (((v4809 == 1) ? 0x1 : 0x0) & 0x1))
  t146 = (v4822 ^ v4820)
  t147 = (v4824 * v4820)
  t148 = (v4835 >> 0x3c)
  t149 = (v4844 >> 0x20)
  t150 = (v4846 >> (zext<64>(extract<7:0>(v4837)) & 0x3f))
  t151 = (v4853 ^ v4831)
  t152 = (v4860 * v4820)
  t153 = (v4867 ^ v4654)
  t154 = concat(0x0, ((v4893 == 1) ? 0x1 : 0x0))
  t155 = (v4134 ^ v4916)
  t156 = (v4918 * v4916)
  t157 = (v4929 >> 0x3c)
  t158 = (v4938 >> 0x20)
  t159 = (v4940 >> (zext<64>(extract<7:0>(v4931)) & 0x3f))
  t160 = zext<?>(v4955)
  t161 = zext<?>(v4958)
  t162 = (v4947 ^ v4925)
  t163 = (v4977 * v4916)
  t164 = (v4984 ^ v4654)
  t165 = (v4988 - v4124)
  t166 = (v4995 - v4364)
  t167 = (v5003 - v4752)
  t168 = (v5011 - v4800)
  t169 = (v5027 + v5019)
  t170 = (v4769 + v3278)
  t171 = (v5037 + v4800)
  t172 = (v5053 + v5045)
  t173 = (v5029 * v4959)
  t174 = (v5055 + v5063)
  t175 = (v5088 * v5095)
  t176 = (v5101 * v5103)
  t177 = (v5105 + v5097)
  t178 = (v5128 + v3566)
  t179 = (v5130 * v5138)
  t180 = (v5144 - v5140)
  t181 = (v5154 + v5146)
  t182 = (v5178 - v5170)
  t183 = (v4532 - v5170)
  t184 = (v5205 - v5190)
  t185 = (v5221 + v5213)
  t186 = (v5223 * v5231)
  t187 = (v5248 * v5138)
  t188 = (v5254 + v5250)
  t189 = (v5250 - v5266)
  t190 = (v5278 + v5270)
  t191 = (v5311 + v5303)
  t192 = (v5303 - v5323)
  t193 = (v5346 + v5338)
  t194 = (v5348 * v5231)
  t195 = (v5356 | v5321)
  t196 = (v5380 * v5103)
  t197 = (v3360 + v3798)
  t198 = (v5392 - v5388)
  t199 = (v5394 + v5382)
  t200 = (v5338 - v5358)
  t201 = (v5420 + v5412)
  t202 = (v5412 - v5432)
  t203 = (v5444 + v5436)
  t204 = (v5456 | v5138)
  t205 = (v5465 | v5472)
  t206 = (v5446 * v5472)
  t207 = (v5472 | v5430)
  t208 = (v3798 + v4134)
  t209 = (v5505 - v5503)
  t210 = (v5503 + v5109)
  t211 = (v5474 | v5373)
  t212 = (v5410 * v5530)
  t213 = (v5507 - v5537)
  t214 = (v5515 + v5537)
  t215 = (v5541 * v5496)
  t216 = (v5549 + v5557)
  t217 = (v5597 * v5599)
  t218 = (v5605 * v5599)
  t219 = (v5613 * v5611)
  t220 = (v5615 + v5601)
  t221 = (v5607 * v5595)
  t222 = (v5631 * v5599)
  t223 = (v5599 * v5611)
  t224 = (v5633 + v5627)
  t225 = (v5643 + v5651)
  t226 = (v5627 - v5657)
  t227 = (v5661 + v5641)
  t228 = (v5643 + v5677)
  t229 = (v5679 - v5657)
  t230 = (v5657 + v5619)
  t231 = (v5669 * v5530)
  t232 = (v5687 - v5703)
  t233 = (v5695 + v5703)
  t234 = (v5707 * v5496)
  t235 = (v5715 + v5723)
  t236 = (v5753 * v5746)
  t237 = (v5759 + v5755)
  t238 = (v5761 * v3306)
  t239 = (v5784 * v5746)
  t240 = (v5790 + v5786)
  t241 = (v5792 * v3321)
  t242 = (v5815 * v5746)
  t243 = (v5821 + v5817)
  t244 = (v5823 * v5677)
  t245 = (v5846 * v5746)
  t246 = (v5852 + v5848)
  t247 = (v5854 * v5651)
  t248 = (v5881 * v5883)
  t249 = (v5877 * v5883)
  t250 = (v5895 * v5893)
  t251 = (v5897 + v5885)
  t252 = (v5889 * v5879)
  t253 = (v5934 * v5883)
  t254 = (v5936 + v5909)
  t255 = (v5926 + v5940)
  t256 = (v5883 * v5893)
  t257 = (v5909 - v5956)
  t258 = (v5964 + v5960)
  t259 = (v5972 * v5530)
  t260 = (v5986 + v5940)
  t261 = (v5901 + v5956)
  t262 = (v5993 - v5956)
  t263 = (v6001 + v5980)
  t264 = (v6009 - v5980)
  t265 = (v6033 + v6025)
  t266 = (v6035 * v5496)
  t267 = (v6043 + v6017)
  t268 = (v5170 + v3278)
  t269 = (v6066 + v5190)
  t270 = (v6082 + v6074)
  t271 = (v6084 + v5233)
  t272 = (v5266 + v3251)
  t273 = (v6119 + v5323)
  t274 = (v6127 + v5358)
  t275 = (v6135 + v5432)
  t276 = (v6143 + v5481)
  t277 = (v6159 + v6151)
  t278 = (v6161 + v5067)
  t279 = extract<63:56>(v2048)
  t280 = extract<55:48>(v2048)
  t281 = extract<47:40>(v2048)
  t282 = extract<39:32>(v2048)
  t283 = extract<31:24>(v2048)
  t284 = extract<23:16>(v2048)
  t285 = extract<15:8>(v2048)
  t286 = extract<63:56>(v2050)
  t287 = extract<55:48>(v2050)
  t288 = extract<47:40>(v2050)
  t289 = extract<39:32>(v2050)
  t290 = extract<31:24>(v2050)
  t291 = extract<23:16>(v2050)
  t292 = extract<15:8>(v2050)
  t293 = extract<63:56>(v2054)
  t294 = extract<55:48>(v2054)
  t295 = extract<47:40>(v2054)
  t296 = extract<39:32>(v2054)
  t297 = extract<31:24>(v2054)
  t298 = extract<23:16>(v2054)
  t299 = extract<15:8>(v2054)
  t300 = extract<63:56>(v2058)
  t301 = extract<55:48>(v2058)
  t302 = extract<47:40>(v2058)
  t303 = extract<39:32>(v2058)
  t304 = extract<31:24>(v2058)
  t305 = extract<23:16>(v2058)
  t306 = extract<15:8>(v2058)
  t307 = extract<63:56>(v2056)
  t308 = extract<55:48>(v2056)
  t309 = extract<47:40>(v2056)
  t310 = extract<39:32>(v2056)
  t311 = extract<31:24>(v2056)
  t312 = extract<23:16>(v2056)
  t313 = extract<15:8>(v2056)
  t314 = extract<63:56>(v2051)
  t315 = extract<55:48>(v2051)
  t316 = extract<47:40>(v2051)
  t317 = extract<39:32>(v2051)
  t318 = extract<31:24>(v2051)
  t319 = extract<23:16>(v2051)
  t320 = extract<15:8>(v2051)
  t321 = extract<63:56>(v2053)
  t322 = extract<55:48>(v2053)
  t323 = extract<47:40>(v2053)
  t324 = extract<39:32>(v2053)
  t325 = extract<31:24>(v2053)
  t326 = extract<23:16>(v2053)
  t327 = extract<15:8>(v2053)
  t328 = extract<63:56>(v2055)
  t329 = extract<55:48>(v2055)
  t330 = extract<47:40>(v2055)
  t331 = extract<39:32>(v2055)
  t332 = extract<31:24>(v2055)
  t333 = extract<23:16>(v2055)
  t334 = extract<15:8>(v2055)
  t335 = extract<63:56>(v2057)
  t336 = extract<55:48>(v2057)
  t337 = extract<47:40>(v2057)
  t338 = extract<39:32>(v2057)
  t339 = extract<31:24>(v2057)
  t340 = extract<23:16>(v2057)
  t341 = extract<15:8>(v2057)
  t342 = extract<63:56>(v2403)
  t343 = extract<55:48>(v2403)
  t344 = extract<47:40>(v2403)
  t345 = extract<39:32>(v2403)
  t346 = extract<31:24>(v2403)
  t347 = extract<23:16>(v2403)
  t348 = extract<15:8>(v2403)
  t349 = extract<63:56>(v2059)
  t350 = extract<55:48>(v2059)
  t351 = extract<47:40>(v2059)
  t352 = extract<39:32>(v2059)
  t353 = extract<31:24>(v2059)
  t354 = extract<23:16>(v2059)
  t355 = extract<15:8>(v2059)
  t356 = extract<63:56>(v2049)
  t357 = extract<55:48>(v2049)
  t358 = extract<47:40>(v2049)
  t359 = extract<39:32>(v2049)
  t360 = extract<31:24>(v2049)
  t361 = extract<23:16>(v2049)
  t362 = extract<15:8>(v2049)
  t363 = extract<63:56>(v3103)
  t364 = extract<55:48>(v3103)
  t365 = extract<47:40>(v3103)
  t366 = extract<39:32>(v3103)
  t367 = extract<31:24>(v3103)
  t368 = extract<23:16>(v3103)
  t369 = extract<15:8>(v3103)
  t370 = extract<63:56>(v2792)
  t371 = extract<55:48>(v2792)
  t372 = extract<47:40>(v2792)
  t373 = extract<39:32>(v2792)
  t374 = extract<31:24>(v2792)
  t375 = extract<23:16>(v2792)
  t376 = extract<15:8>(v2792)
  t377 = (v3214 - v3221)
  t378 = (extract<31:0>(v3233) & extract<31:0>(v3161))
  t379 = extract<63:56>(v3251)
  t380 = extract<55:48>(v3251)
  t381 = extract<47:40>(v3251)
  t382 = extract<39:32>(v3251)
  t383 = extract<31:24>(v3251)
  t384 = extract<23:16>(v3251)
  t385 = extract<15:8>(v3251)
  t386 = extract<63:56>(v3293)
  t387 = extract<55:48>(v3293)
  t388 = extract<47:40>(v3293)
  t389 = extract<39:32>(v3293)
  t390 = extract<31:24>(v3293)
  t391 = extract<23:16>(v3293)
  t392 = extract<15:8>(v3293)
  t393 = extract<63:56>(v3306)
  t394 = extract<55:48>(v3306)
  t395 = extract<47:40>(v3306)
  t396 = extract<39:32>(v3306)
  t397 = extract<31:24>(v3306)
  t398 = extract<23:16>(v3306)
  t399 = extract<15:8>(v3306)
  t400 = extract<63:56>(v3321)
  t401 = extract<55:48>(v3321)
  t402 = extract<47:40>(v3321)
  t403 = extract<39:32>(v3321)
  t404 = extract<31:24>(v3321)
  t405 = extract<23:16>(v3321)
  t406 = extract<15:8>(v3321)
  t407 = extract<63:56>(v3334)
  t408 = extract<55:48>(v3334)
  t409 = extract<47:40>(v3334)
  t410 = extract<39:32>(v3334)
  t411 = extract<31:24>(v3334)
  t412 = extract<23:16>(v3334)
  t413 = extract<15:8>(v3334)
  t414 = extract<63:56>(v3347)
  t415 = extract<55:48>(v3347)
  t416 = extract<47:40>(v3347)
  t417 = extract<39:32>(v3347)
  t418 = extract<31:24>(v3347)
  t419 = extract<23:16>(v3347)
  t420 = extract<15:8>(v3347)
  t421 = extract<63:56>(v3566)
  t422 = extract<55:48>(v3566)
  t423 = extract<47:40>(v3566)
  t424 = extract<39:32>(v3566)
  t425 = extract<31:24>(v3566)
  t426 = extract<23:16>(v3566)
  t427 = extract<15:8>(v3566)
  t428 = extract<63:56>(v3243)
  t429 = extract<55:48>(v3243)
  t430 = extract<47:40>(v3243)
  t431 = extract<39:32>(v3243)
  t432 = extract<31:24>(v3235)
  t433 = extract<23:16>(v3235)
  t434 = extract<15:8>(v3235)
  t435 = extract<63:56>(v3291)
  t436 = extract<55:48>(v3291)
  t437 = extract<47:40>(v3291)
  t438 = extract<39:32>(v3291)
  t439 = extract<31:24>(v3291)
  t440 = extract<23:16>(v3291)
  t441 = extract<15:8>(v3291)
  t442 = extract<63:56>(v3753)
  t443 = extract<55:48>(v3753)
  t444 = extract<47:40>(v3753)
  t445 = extract<39:32>(v3753)
  t446 = extract<31:24>(v3753)
  t447 = extract<23:16>(v3753)
  t448 = extract<15:8>(v3753)
  t449 = extract<63:56>(v3783)
  t450 = extract<55:48>(v3783)
  t451 = extract<47:40>(v3783)
  t452 = extract<39:32>(v3783)
  t453 = extract<31:24>(v3783)
  t454 = extract<23:16>(v3783)
  t455 = extract<15:8>(v3783)
  t456 = extract<63:56>(v3798)
  t457 = extract<55:48>(v3798)
  t458 = extract<47:40>(v3798)
  t459 = extract<39:32>(v3798)
  t460 = extract<31:24>(v3798)
  t461 = extract<23:16>(v3798)
  t462 = extract<15:8>(v3798)
  t463 = extract<63:56>((v3360 + v3798))
  t464 = extract<55:48>((v3360 + v3798))
  t465 = extract<47:40>((v3360 + v3798))
  t466 = extract<39:32>((v3360 + v3798))
  t467 = extract<31:24>((v3360 + v3798))
  t468 = extract<23:16>((v3360 + v3798))
  t469 = extract<15:8>((v3360 + v3798))
  t470 = (v4435 - v4442)
  t471 = (((v4373 == 1) ? 0x1 : 0x0) & 0x1)
  t472 = zext<?>(v4456)
  t473 = (extract<31:0>(v4454) & v4457)
  t474 = extract<63:56>(v4461)
  t475 = extract<55:48>(v4461)
  t476 = extract<47:40>(v4461)
  t477 = extract<39:32>(v4461)
  t478 = extract<31:24>(v4460)
  t479 = extract<23:16>(v4460)
  t480 = extract<15:8>(v4460)
  t481 = (v4871 - v4878)
  t482 = extract<63:56>((v3798 + v4134))
  t483 = extract<55:48>((v3798 + v4134))
  t484 = extract<47:40>((v3798 + v4134))
  t485 = extract<39:32>((v3798 + v4134))
  t486 = extract<31:24>((v3798 + v4134))
  t487 = extract<23:16>((v3798 + v4134))
  t488 = extract<15:8>((v3798 + v4134))
  t489 = (((v4809 == 1) ? 0x1 : 0x0) & 0x1)
  t490 = zext<?>(v4954)
  t491 = (extract<31:0>(v4897) & v4955)
  t492 = extract<63:56>(v4959)
  t493 = extract<55:48>(v4959)
  t494 = extract<47:40>(v4959)
  t495 = extract<39:32>(v4959)
  t496 = extract<31:24>(v4958)
  t497 = extract<23:16>(v4958)
  t498 = extract<15:8>(v4958)
  t499 = extract<63:56>(v5067)
  t500 = extract<55:48>(v5067)
  t501 = extract<47:40>(v5067)
  t502 = extract<39:32>(v5067)
  t503 = extract<31:24>(v5067)
  t504 = extract<23:16>(v5067)
  t505 = extract<15:8>(v5067)
  t506 = extract<63:56>(v5109)
  t507 = extract<55:48>(v5109)
  t508 = extract<47:40>(v5109)
  t509 = extract<39:32>(v5109)
  t510 = extract<31:24>(v5109)
  t511 = extract<23:16>(v5109)
  t512 = extract<15:8>(v5109)
  t513 = extract<63:56>(v5190)
  t514 = extract<55:48>(v5190)
  t515 = extract<47:40>(v5190)
  t516 = extract<39:32>(v5190)
  t517 = extract<31:24>(v5190)
  t518 = extract<23:16>(v5190)
  t519 = extract<15:8>(v5190)
  t520 = extract<63:56>(v5233)
  t521 = extract<55:48>(v5233)
  t522 = extract<47:40>(v5233)
  t523 = extract<39:32>(v5233)
  t524 = extract<31:24>(v5233)
  t525 = extract<23:16>(v5233)
  t526 = extract<15:8>(v5233)
  t527 = extract<63:56>(v5323)
  t528 = extract<55:48>(v5323)
  t529 = extract<47:40>(v5323)
  t530 = extract<39:32>(v5323)
  t531 = extract<31:24>(v5323)
  t532 = extract<23:16>(v5323)
  t533 = extract<15:8>(v5323)
  t534 = extract<63:56>(v5358)
  t535 = extract<55:48>(v5358)
  t536 = extract<47:40>(v5358)
  t537 = extract<39:32>(v5358)
  t538 = extract<31:24>(v5358)
  t539 = extract<23:16>(v5358)
  t540 = extract<15:8>(v5358)
  t541 = extract<63:56>(v5481)
  t542 = extract<55:48>(v5481)
  t543 = extract<47:40>(v5481)
  t544 = extract<39:32>(v5481)
  t545 = extract<31:24>(v5481)
  t546 = extract<23:16>(v5481)
  t547 = extract<15:8>(v5481)
  t548 = extract<63:56>(v5571)
  t549 = extract<55:48>(v5571)
  t550 = extract<47:40>(v5571)
  t551 = extract<39:32>(v5571)
  t552 = extract<31:24>(v5571)
  t553 = extract<23:16>(v5571)
  t554 = extract<15:8>(v5571)
  t555 = extract<63:56>(v5561)
  t556 = extract<55:48>(v5561)
  t557 = extract<47:40>(v5561)
  t558 = extract<39:32>(v5561)
  t559 = extract<31:24>(v5561)
  t560 = extract<23:16>(v5561)
  t561 = extract<15:8>(v5561)
  t562 = extract<63:56>(v5727)
  t563 = extract<55:48>(v5727)
  t564 = extract<47:40>(v5727)
  t565 = extract<39:32>(v5727)
  t566 = extract<31:24>(v5727)
  t567 = extract<23:16>(v5727)
  t568 = extract<15:8>(v5727)
  t569 = extract<63:56>(v5769)
  t570 = extract<55:48>(v5769)
  t571 = extract<47:40>(v5769)
  t572 = extract<39:32>(v5769)
  t573 = extract<31:24>(v5769)
  t574 = extract<23:16>(v5769)
  t575 = extract<15:8>(v5769)
  t576 = extract<63:56>(v5800)
  t577 = extract<55:48>(v5800)
  t578 = extract<47:40>(v5800)
  t579 = extract<39:32>(v5800)
  t580 = extract<31:24>(v5800)
  t581 = extract<23:16>(v5800)
  t582 = extract<15:8>(v5800)
  t583 = extract<63:56>(v5831)
  t584 = extract<55:48>(v5831)
  t585 = extract<47:40>(v5831)
  t586 = extract<39:32>(v5831)
  t587 = extract<31:24>(v5831)
  t588 = extract<23:16>(v5831)
  t589 = extract<15:8>(v5831)
  t590 = extract<63:56>(v5862)
  t591 = extract<55:48>(v5862)
  t592 = extract<47:40>(v5862)
  t593 = extract<39:32>(v5862)
  t594 = extract<31:24>(v5862)
  t595 = extract<23:16>(v5862)
  t596 = extract<15:8>(v5862)
  t597 = extract<63:56>(v6047)
  t598 = extract<55:48>(v6047)
  t599 = extract<47:40>(v6047)
  t600 = extract<39:32>(v6047)
  t601 = extract<31:24>(v6047)
  t602 = extract<23:16>(v6047)
  t603 = extract<15:8>(v6047)
  t604 = extract<63:56>(v6092)
  t605 = extract<55:48>(v6092)
  t606 = extract<47:40>(v6092)
  t607 = extract<39:32>(v6092)
  t608 = extract<31:24>(v6092)
  t609 = extract<23:16>(v6092)
  t610 = extract<15:8>(v6092)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14198d9aa: mov rax, qword ptr [r12]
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

    // 0x1425eb8bd: imul rsi, rax
    rsi = v2800;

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
    r9 = t28;

    // 0x1425eb997: imul r9, rax
    r9 = v3135;

    // 0x1425eb99d: or rcx, r11
    rcx = t29;

    // 0x1425eb9a0: sete bl
    rbx = t30;

    // 0x1425eb9ad: mov r14, rdi
    r14 = v2850;

    // 0x1425eb9b0: xor r14, r11
    r14 = t31;

    // 0x1425eb9b3: imul r14, r11
    r14 = t32;

    // 0x1425eb9b7: mov rcx, r14
    rcx = v3174;

    // 0x1425eb9ba: shr rcx, 0x3c
    rcx = t33;

    // 0x1425eb9be: mov r15, r14
    r15 = v3174;

    // 0x1425eb9c1: shr r15, 0x20
    r15 = t34;

    // 0x1425eb9c5: shr r15, cl
    r15 = t35;

    // 0x1425eb9c8: xor r15, r14
    r15 = t36;

    // 0x1425eb9cb: imul r15, r11
    r15 = t37;

    // 0x1425eb9cf: xor r15, rdx
    r15 = t38;

    // 0x1425eb9e4: sete cl
    rcx = t39;

    // 0x1425eb9e7: and ecx, ebx
    rcx = t40;

    // 0x1425eb9e9: mov rbx, rcx
    rbx = v3236;

    // 0x1425eb9f6: imul rcx, rbx
    rcx = t41;

    // 0x1425eb9fa: add rcx, qword ptr [r12 + 0xc0]
    rcx = t42;

    // 0x1425eba09: add rsi, r10
    rsi = t43;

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

    // 0x1425eba90: imul r11, qword ptr [rbp - 0x10]
    r11 = v3402;

    // 0x1425ebabb: imul r10, qword ptr [rbp - 8]
    r10 = v3441;

    // 0x1425ebacd: xor rdi, r8
    rdi = t44;

    // 0x1425ebad0: imul rdi, r8
    rdi = t45;

    // 0x1425ebad4: mov rcx, rdi
    rcx = v3486;

    // 0x1425ebad7: shr rcx, 0x3c
    rcx = t46;

    // 0x1425ebadb: mov r15, rdi
    r15 = v3486;

    // 0x1425ebade: shr r15, 0x20
    r15 = t47;

    // 0x1425ebae2: shr r15, cl
    r15 = t48;

    // 0x1425ebae5: xor r15, rdi
    r15 = t49;

    // 0x1425ebaf2: mov r11, rsi
    r11 = v3373;

    // 0x1425ebaf5: xor r11, r10
    r11 = v3522;

    // 0x1425ebafc: mov rcx, r11
    rcx = v3533;

    // 0x1425ebb03: mov rdi, r11
    rdi = v3533;

    // 0x1425ebb0d: imul r15, r8
    r15 = t50;

    // 0x1425ebb11: xor r15, rdx
    r15 = t51;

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
    rdi = t52;

    // 0x1425ebbba: imul rax, r14
    rax = t53;

    // 0x1425ebbc8: imul rdi, r8
    rdi = t54;

    // 0x1425ebbd3: add rax, rdi
    rax = t55;

    // 0x1425ebbe8: add r8, r15
    r8 = t56;

    // 0x1425ebbeb: imul r8, rbx
    r8 = t57;

    // 0x1425ebc0b: sub rdi, r8
    rdi = t58;

    // 0x1425ebc0e: imul rdi, rax
    rdi = v3874;

    // 0x1425ebc15: sete bl
    rbx = t59;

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
    rdi = t60;

    // 0x1425ebcb2: mov rax, r11
    rax = v4074;

    // 0x1425ebcb5: sub rax, rdi
    rax = t61;

    // 0x1425ebcc2: add r11, rax
    r11 = t62;

    // 0x1425ebcc9: add r11, rdi
    r11 = v4092;

    // 0x1425ebcd6: mov r12, qword ptr [rbp - 0x28]
    r12 = v3334;

    // 0x1425ebcda: mov rsi, r12
    rsi = v4134;

    // 0x1425ebcdd: xor rsi, rdx
    rsi = t63;

    // 0x1425ebce0: imul rsi, rdx
    rsi = t64;

    // 0x1425ebce4: mov rcx, rsi
    rcx = v4145;

    // 0x1425ebce7: shr rcx, 0x3c
    rcx = t65;

    // 0x1425ebceb: mov rax, rsi
    rax = v4145;

    // 0x1425ebcee: shr rax, 0x20
    rax = t66;

    // 0x1425ebcf2: shr rax, cl
    rax = t67;

    // 0x1425ebcff: mov r8, r12
    r8 = v4134;

    // 0x1425ebd02: xor r8, rdi
    r8 = t68;

    // 0x1425ebd05: imul r8, rdi
    r8 = t69;

    // 0x1425ebd09: mov rcx, r8
    rcx = v4185;

    // 0x1425ebd0c: shr rcx, 0x3c
    rcx = t70;

    // 0x1425ebd10: mov r10, r8
    r10 = v4185;

    // 0x1425ebd13: shr r10, 0x20
    r10 = t71;

    // 0x1425ebd17: shr r10, cl
    r10 = t72;

    // 0x1425ebd1a: xor rax, rsi
    rax = t73;

    // 0x1425ebd1d: imul rax, rdx
    rax = t74;

    // 0x1425ebd21: xor r10, r8
    r10 = t75;

    // 0x1425ebd24: imul r10, rdi
    r10 = t76;

    // 0x1425ebd28: xor r10, rax
    r10 = t77;

    // 0x1425ebd35: xor rdx, r10
    rdx = t78;

    // 0x1425ebd42: mov rdi, r12
    rdi = v4134;

    // 0x1425ebd45: xor rdi, rsi
    rdi = t79;

    // 0x1425ebd48: imul rdi, rsi
    rdi = t80;

    // 0x1425ebd4c: mov rcx, rdi
    rcx = v4263;

    // 0x1425ebd4f: shr rcx, 0x3c
    rcx = t81;

    // 0x1425ebd53: mov r8, rdi
    r8 = v4263;

    // 0x1425ebd56: shr r8, 0x20
    r8 = t82;

    // 0x1425ebd5a: shr r8, cl
    r8 = t83;

    // 0x1425ebd5d: xor r8, rdi
    r8 = t84;

    // 0x1425ebd60: imul r8, rsi
    r8 = t85;

    // 0x1425ebd64: xor r8, rax
    r8 = t86;

    // 0x1425ebd71: xor rcx, r8
    rcx = t87;

    // 0x1425ebd8f: sub r10, r11
    r10 = t88;

    // 0x1425ebd9c: imul r10, rsi
    r10 = v4343;

    // 0x1425ebda0: or rcx, rdx
    rcx = t89;

    // 0x1425ebda3: sete dl
    rdx = t90;

    // 0x1425ebdb0: mov rdi, r12
    rdi = v4134;

    // 0x1425ebdb3: xor rdi, rsi
    rdi = t91;

    // 0x1425ebdb6: imul rdi, rsi
    rdi = t92;

    // 0x1425ebdba: mov rcx, rdi
    rcx = v4388;

    // 0x1425ebdbd: shr rcx, 0x3c
    rcx = t93;

    // 0x1425ebdc1: mov r8, rdi
    r8 = v4388;

    // 0x1425ebdc4: shr r8, 0x20
    r8 = t94;

    // 0x1425ebdc8: shr r8, cl
    r8 = t95;

    // 0x1425ebdcb: xor r8, rdi
    r8 = t96;

    // 0x1425ebdce: imul r8, rsi
    r8 = t97;

    // 0x1425ebdd2: and dl, r9b
    rdx = t98;

    // 0x1425ebdd5: xor r8, rax
    r8 = t99;

    // 0x1425ebdea: sete sil
    rsi = t100;

    // 0x1425ebdee: movzx ecx, dl
    rcx = t101;

    // 0x1425ebdf1: and esi, ecx
    rsi = t102;

    // 0x1425ebdf3: mov rdi, rsi
    rdi = v4461;

    // 0x1425ebe04: mov rsi, r12
    rsi = v4134;

    // 0x1425ebe07: xor rsi, rdx
    rsi = t103;

    // 0x1425ebe0a: imul rsi, rdx
    rsi = t104;

    // 0x1425ebe0e: mov rcx, rsi
    rcx = v4492;

    // 0x1425ebe11: shr rcx, 0x3c
    rcx = t105;

    // 0x1425ebe15: mov r8, rsi
    r8 = v4492;

    // 0x1425ebe18: shr r8, 0x20
    r8 = t106;

    // 0x1425ebe1c: shr r8, cl
    r8 = t107;

    // 0x1425ebe1f: xor r8, rsi
    r8 = t108;

    // 0x1425ebe22: imul r8, rdx
    r8 = t109;

    // 0x1425ebe26: xor r8, rax
    r8 = t110;

    // 0x1425ebe29: mov rax, r8
    rax = v4532;

    // 0x1425ebe2c: sub rax, r11
    rax = t111;

    // 0x1425ebe2f: sub rax, r10
    rax = t112;

    // 0x1425ebe3c: add r9, rax
    r9 = t113;

    // 0x1425ebe49: mov rsi, r12
    rsi = v4134;

    // 0x1425ebe4c: xor rsi, rax
    rsi = t114;

    // 0x1425ebe4f: imul rsi, rax
    rsi = t115;

    // 0x1425ebe53: mov rcx, rsi
    rcx = v4578;

    // 0x1425ebe56: shr rcx, 0x3c
    rcx = t116;

    // 0x1425ebe5a: mov rdx, rsi
    rdx = v4578;

    // 0x1425ebe5d: shr rdx, 0x20
    rdx = t117;

    // 0x1425ebe61: shr rdx, cl
    rdx = t118;

    // 0x1425ebe64: xor rdx, rsi
    rdx = t119;

    // 0x1425ebe71: mov r15, r12
    r15 = v4134;

    // 0x1425ebe74: xor r15, rbx
    r15 = t120;

    // 0x1425ebe77: imul r15, rbx
    r15 = t121;

    // 0x1425ebe7b: mov rcx, r15
    rcx = v4625;

    // 0x1425ebe7e: shr rcx, 0x3c
    rcx = t122;

    // 0x1425ebe82: mov rsi, r15
    rsi = v4625;

    // 0x1425ebe85: shr rsi, 0x20
    rsi = t123;

    // 0x1425ebe89: shr rsi, cl
    rsi = t124;

    // 0x1425ebe8c: imul rdx, rax
    rdx = t125;

    // 0x1425ebe90: xor rsi, r15
    rsi = t126;

    // 0x1425ebe93: imul rsi, rbx
    rsi = t127;

    // 0x1425ebe97: xor rsi, rdx
    rsi = t128;

    // 0x1425ebea4: mov rbx, r12
    rbx = v4134;

    // 0x1425ebea7: xor rbx, rax
    rbx = t129;

    // 0x1425ebeaa: imul rbx, rax
    rbx = t130;

    // 0x1425ebeae: mov rcx, rbx
    rcx = v4687;

    // 0x1425ebeb1: shr rcx, 0x3c
    rcx = t131;

    // 0x1425ebeb5: mov r15, rbx
    r15 = v4687;

    // 0x1425ebeb8: shr r15, 0x20
    r15 = t132;

    // 0x1425ebebc: shr r15, cl
    r15 = t133;

    // 0x1425ebec9: xor rcx, rsi
    rcx = t134;

    // 0x1425ebecc: xor r15, rbx
    r15 = t135;

    // 0x1425ebecf: imul r15, rax
    r15 = t136;

    // 0x1425ebed3: xor r15, rdx
    r15 = t137;

    // 0x1425ebee0: xor rbx, r15
    rbx = t138;

    // 0x1425ebee3: imul r9, rdi
    r9 = t139;

    // 0x1425ebeea: mov rax, qword ptr [rbp - 8]
    rax = v2905;

    // 0x1425ebef1: lea rsi, [r10 + r9]
    rsi = t140;

    // 0x1425ebef5: add rsi, r11
    rsi = t141;

    // 0x1425ebf02: sub rdi, rsi
    rdi = t142;

    // 0x1425ebf0d: imul rdi, r14
    rdi = v4779;

    // 0x1425ebf11: or rbx, rcx
    rbx = t143;

    // 0x1425ebf14: sete bl
    rbx = t144;

    // 0x1425ebf17: and bl, al
    rbx = t145;

    // 0x1425ebf23: mov r13, r12
    r13 = v4134;

    // 0x1425ebf26: xor r13, r15
    r13 = t146;

    // 0x1425ebf29: imul r13, r15
    r13 = t147;

    // 0x1425ebf2d: mov rcx, r13
    rcx = v4831;

    // 0x1425ebf30: shr rcx, 0x3c
    rcx = t148;

    // 0x1425ebf34: mov r14, r13
    r14 = v4831;

    // 0x1425ebf37: shr r14, 0x20
    r14 = t149;

    // 0x1425ebf3b: shr r14, cl
    r14 = t150;

    // 0x1425ebf3e: xor r14, r13
    r14 = t151;

    // 0x1425ebf41: imul r14, r15
    r14 = t152;

    // 0x1425ebf45: xor r14, rdx
    r14 = t153;

    // 0x1425ebf57: sete al
    rax = t154;

    // 0x1425ebf5a: mov r15, rax
    r15 = v4895;

    // 0x1425ebf6b: xor r12, r13
    r12 = t155;

    // 0x1425ebf6e: imul r12, r13
    r12 = t156;

    // 0x1425ebf72: mov rcx, r12
    rcx = v4925;

    // 0x1425ebf75: shr rcx, 0x3c
    rcx = t157;

    // 0x1425ebf79: mov r14, r12
    r14 = v4925;

    // 0x1425ebf7c: shr r14, 0x20
    r14 = t158;

    // 0x1425ebf80: shr r14, cl
    r14 = t159;

    // 0x1425ebf83: movzx ecx, bl
    rcx = t160;

    // 0x1425ebf86: and r15d, ecx
    r15 = t161;

    // 0x1425ebf8d: xor r14, r12
    r14 = t162;

    // 0x1425ebf90: imul r14, r13
    r14 = t163;

    // 0x1425ebf94: xor r14, rdx
    r14 = t164;

    // 0x1425ebf97: sub r14, r11
    r14 = t165;

    // 0x1425ebf9a: sub r14, r10
    r14 = t166;

    // 0x1425ebf9d: sub r14, r9
    r14 = t167;

    // 0x1425ebfa0: sub r14, rdi
    r14 = t168;

    // 0x1425ebfad: add rax, r14
    rax = t169;

    // 0x1425ebfb0: add rsi, qword ptr [rbp - 0x60]
    rsi = t170;

    // 0x1425ebfb4: add rsi, rdi
    rsi = t171;

    // 0x1425ebfc1: add rcx, rsi
    rcx = t172;

    // 0x1425ebfc4: imul rax, r15
    rax = t173;

    // 0x1425ebfc8: add rcx, rax
    rcx = t174;

    // 0x1425ebfdc: mov r9, qword ptr [rbp - 0x88]
    r9 = v3291;

    // 0x1425ebfe3: imul rax, r9
    rax = t175;

    // 0x1425ebfe7: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3753;

    // 0x1425ebff5: imul rcx, rdx
    rcx = t176;

    // 0x1425ebff9: add rcx, rax
    rcx = t177;

    // 0x1425ec00a: add rax, qword ptr [rbp - 0x40]
    rax = t178;

    // 0x1425ec00e: mov r15, qword ptr [rbp - 0x48]
    r15 = v3243;

    // 0x1425ec012: imul rax, r15
    rax = t179;

    // 0x1425ec016: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4074;

    // 0x1425ec01a: sub rsi, rax
    rsi = t180;

    // 0x1425ec027: add r14, rsi
    r14 = t181;

    // 0x1425ec02a: mov r13, qword ptr [rbp - 0x18]
    r13 = v4045;

    // 0x1425ec032: add r14, rax
    r14 = v5140;

    // 0x1425ec03f: sub rax, r14
    rax = t182;

    // 0x1425ec042: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4351;

    // 0x1425ec049: imul rax, rbx
    rax = v5180;

    // 0x1425ec051: sub r8, r14
    r8 = t183;

    // 0x1425ec054: sub r8, rax
    r8 = t184;

    // 0x1425ec061: add rax, r8
    rax = t185;

    // 0x1425ec064: mov r12, qword ptr [rbp - 0x80]
    r12 = v4461;

    // 0x1425ec068: imul rax, r12
    rax = t186;

    // 0x1425ec07a: imul rax, r15
    rax = t187;

    // 0x1425ec088: add rsi, rax
    rsi = t188;

    // 0x1425ec08b: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3859;

    // 0x1425ec08f: imul rsi, rdi
    rsi = v5256;

    // 0x1425ec093: sub rax, rsi
    rax = t189;

    // 0x1425ec0a0: add r8, rax
    r8 = t190;

    // 0x1425ec0ab: sub rax, r8
    rax = v5270;

    // 0x1425ec0b8: add r11, rax
    r11 = t191;

    // 0x1425ec0bb: mov r8, rbx
    r8 = v5188;

    // 0x1425ec0be: imul r11, rbx
    r11 = v5313;

    // 0x1425ec0c6: sub rax, r11
    rax = t192;

    // 0x1425ec0d3: add r10, rax
    r10 = t193;

    // 0x1425ec0d6: mov rbx, r12
    rbx = v5231;

    // 0x1425ec0d9: imul r10, r12
    r10 = t194;

    // 0x1425ec0e1: or rbx, r8
    rbx = t195;

    // 0x1425ec0e4: mov r8, r9
    r8 = v5095;

    // 0x1425ec0e7: imul r8, rdx
    r8 = t196;

    // 0x1425ec0eb: mov rdx, qword ptr [rbp - 0x20]
    rdx = t197;

    // 0x1425ec0ef: imul rdx, rdi
    rdx = v5386;

    // 0x1425ec0f3: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3783;

    // 0x1425ec0fa: sub rcx, rdx
    rcx = t198;

    // 0x1425ec0fd: add rcx, r8
    rcx = t199;

    // 0x1425ec100: mov r8, rcx
    r8 = v5402;

    // 0x1425ec103: sub rax, r10
    rax = t200;

    // 0x1425ec110: add r11, rax
    r11 = t201;

    // 0x1425ec113: mov r9, qword ptr [rbp - 0x30]
    r9 = v4787;

    // 0x1425ec117: imul r11, r9
    r11 = v5422;

    // 0x1425ec11b: sub rax, r11
    rax = t202;

    // 0x1425ec128: add r12, rax
    r12 = t203;

    // 0x1425ec12b: mov rcx, rdi
    rcx = v5264;

    // 0x1425ec131: mov r10, r15
    r10 = v5138;

    // 0x1425ec134: or rcx, r15
    rcx = t204;

    // 0x1425ec137: mov r15, qword ptr [rbp - 0x68]
    r15 = v4959;

    // 0x1425ec13b: or rcx, r15
    rcx = t205;

    // 0x1425ec13e: imul r12, r15
    r12 = t206;

    // 0x1425ec146: or r15, r9
    r15 = t207;

    // 0x1425ec149: mov rax, rdx
    rax = v5388;

    // 0x1425ec14c: mov rdx, qword ptr [rbp - 0x58]
    rdx = t208;

    // 0x1425ec150: sub rdx, rax
    rdx = t209;

    // 0x1425ec153: add rax, qword ptr [rbp - 0x10]
    rax = t210;

    // 0x1425ec157: or rcx, rbx
    rcx = t211;

    // 0x1425ec15a: or rbx, r13
    rbx = v5373;

    // 0x1425ec15d: imul r8, rbx
    r8 = t212;

    // 0x1425ec161: sub rdx, r8
    rdx = t213;

    // 0x1425ec164: add rax, r8
    rax = t214;

    // 0x1425ec167: imul rdx, r15
    rdx = t215;

    // 0x1425ec16b: add rax, rdx
    rax = t216;

    // 0x1425ec16e: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2673;

    // 0x1425ec175: mov rdx, qword ptr [rbp - 8]
    rdx = v5067;

    // 0x1425ec18f: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3293;

    // 0x1425ec196: imul r13, r9
    r13 = t217;

    // 0x1425ec19a: mov rax, r10
    rax = v5463;

    // 0x1425ec19d: imul rax, r9
    rax = t218;

    // 0x1425ec1ab: mov rdx, rax
    rdx = v5607;

    // 0x1425ec1ae: imul rdx, r8
    rdx = t219;

    // 0x1425ec1b2: add rdx, r13
    rdx = t220;

    // 0x1425ec1b5: imul rax, r12
    rax = t221;

    // 0x1425ec1bd: imul r12, r9
    r12 = t222;

    // 0x1425ec1c1: imul r9, r8
    r9 = t223;

    // 0x1425ec1c5: mov r13, r9
    r13 = v5637;

    // 0x1425ec1c8: add r12, rax
    r12 = t224;

    // 0x1425ec1cb: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3103;

    // 0x1425ec1d2: lea r8, [r12 + r9]
    r8 = t225;

    // 0x1425ec1d6: mov r10, qword ptr [rbp - 0x50]
    r10 = v3859;

    // 0x1425ec1da: imul r8, r10
    r8 = v5653;

    // 0x1425ec1de: sub rax, r8
    rax = t226;

    // 0x1425ec1e1: add rax, r13
    rax = t227;

    // 0x1425ec1e4: mov r13, qword ptr [rbp - 0xb8]
    r13 = v2792;

    // 0x1425ec1eb: add r12, r13
    r12 = t228;

    // 0x1425ec1ee: sub r12, r8
    r12 = t229;

    // 0x1425ec1f1: add r8, rdx
    r8 = t230;

    // 0x1425ec1f4: imul rax, rbx
    rax = t231;

    // 0x1425ec1f8: sub r12, rax
    r12 = t232;

    // 0x1425ec1fb: add r8, rax
    r8 = t233;

    // 0x1425ec1fe: imul r12, r15
    r12 = t234;

    // 0x1425ec202: add r8, r12
    r8 = t235;

    // 0x1425ec209: or rcx, qword ptr [rbp - 0x18]
    rcx = v5523;

    // 0x1425ec217: imul rax, rcx
    rax = t236;

    // 0x1425ec225: add rdx, rax
    rdx = t237;

    // 0x1425ec228: imul rdx, qword ptr [rbp - 0xc0]
    rdx = t238;

    // 0x1425ec23e: imul rax, rcx
    rax = t239;

    // 0x1425ec24c: add rdx, rax
    rdx = t240;

    // 0x1425ec24f: imul rdx, qword ptr [rbp - 0xc8]
    rdx = t241;

    // 0x1425ec268: imul rax, rcx
    rax = t242;

    // 0x1425ec276: add rdx, rax
    rdx = t243;

    // 0x1425ec279: imul rdx, r13
    rdx = t244;

    // 0x1425ec28e: imul rax, rcx
    rax = t245;

    // 0x1425ec29c: add rcx, rax
    rcx = t246;

    // 0x1425ec29f: imul rcx, r9
    rcx = t247;

    // 0x1425ec2aa: mov rax, qword ptr [rbp - 0x48]
    rax = v3243;

    // 0x1425ec2bc: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3347;

    // 0x1425ec2c3: imul rdx, r9
    rdx = t248;

    // 0x1425ec2c7: imul rax, r9
    rax = t249;

    // 0x1425ec2d5: mov r12, rax
    r12 = v5889;

    // 0x1425ec2d8: imul r12, r8
    r12 = t250;

    // 0x1425ec2dc: add r12, rdx
    r12 = t251;

    // 0x1425ec2df: imul rax, rcx
    rax = t252;

    // 0x1425ec2ed: mov r13, qword ptr [rbp - 0x98]
    r13 = v2794;

    // 0x1425ec308: imul rcx, r9
    rcx = t253;

    // 0x1425ec30c: add rcx, rax
    rcx = t254;

    // 0x1425ec30f: add rdx, rcx
    rdx = t255;

    // 0x1425ec312: imul rdx, r10
    rdx = v5948;

    // 0x1425ec316: imul r9, r8
    r9 = t256;

    // 0x1425ec31a: sub rax, rdx
    rax = t257;

    // 0x1425ec31d: add rax, r9
    rax = t258;

    // 0x1425ec320: imul rax, rbx
    rax = t259;

    // 0x1425ec331: add r8, rcx
    r8 = t260;

    // 0x1425ec334: add r12, rdx
    r12 = t261;

    // 0x1425ec337: sub r8, rdx
    r8 = t262;

    // 0x1425ec33a: add r12, rax
    r12 = t263;

    // 0x1425ec33d: sub r8, rax
    r8 = t264;

    // 0x1425ec34a: add rax, r8
    rax = t265;

    // 0x1425ec34d: imul rax, r15
    rax = t266;

    // 0x1425ec351: add rax, r12
    rax = t267;

    // 0x1425ec35b: add r14, qword ptr [rbp - 0x60]
    r14 = t268;

    // 0x1425ec35f: add r14, qword ptr [rbp - 0x40]
    r14 = t269;

    // 0x1425ec36d: add rax, r14
    rax = t270;

    // 0x1425ec370: add rax, qword ptr [rbp - 0x38]
    rax = t271;

    // 0x1425ec37b: add rsi, qword ptr [rbp - 0xe0]
    rsi = t272;

    // 0x1425ec382: add rsi, qword ptr [rbp - 0x28]
    rsi = v6111;

    // 0x1425ec386: add rsi, qword ptr [rbp - 0x78]
    rsi = t273;

    // 0x1425ec38a: add rsi, qword ptr [rbp - 0x70]
    rsi = t274;

    // 0x1425ec38e: add rsi, r11
    rsi = t275;

    // 0x1425ec391: add rsi, qword ptr [rbp - 0x20]
    rsi = t276;

    // 0x1425ec39f: add rax, rsi
    rax = t277;

    // 0x1425ec3a2: add rax, qword ptr [rbp - 8]
    rax = t278;

    // 0x1425ec3a6: mov r12, rdi
    r12 = v5569;

    // 0x1425ec3b0: pop rbp
    rbp = v2057;

    // 0x14046fb8c: mov rsp, r12
    rsp = v6177;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5561;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5727;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5769;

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
    r13 = v5800;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5831;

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
    rbx = v5862;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6047;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046fb9c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t279;
    *(uint8_t*)0x7fff001fee4e = t280;
    *(uint8_t*)0x7fff001fee4d = t281;
    *(uint8_t*)0x7fff001fee4c = t282;
    *(uint8_t*)0x7fff001fee4b = t283;
    *(uint8_t*)0x7fff001fee4a = t284;
    *(uint8_t*)0x7fff001fee49 = t285;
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
    *(uint8_t*)0x7fff001fee77 = t286;
    *(uint8_t*)0x7fff001fee76 = t287;
    *(uint8_t*)0x7fff001fee75 = t288;
    *(uint8_t*)0x7fff001fee74 = t289;
    *(uint8_t*)0x7fff001fee73 = t290;
    *(uint8_t*)0x7fff001fee72 = t291;
    *(uint8_t*)0x7fff001fee71 = t292;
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
    *(uint8_t*)0x7fff001fee97 = t293;
    *(uint8_t*)0x7fff001fee96 = t294;
    *(uint8_t*)0x7fff001fee95 = t295;
    *(uint8_t*)0x7fff001fee94 = t296;
    *(uint8_t*)0x7fff001fee93 = t297;
    *(uint8_t*)0x7fff001fee92 = t298;
    *(uint8_t*)0x7fff001fee91 = t299;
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
    *(uint8_t*)0x7fff001feecf = t300;
    *(uint8_t*)0x7fff001feece = t301;
    *(uint8_t*)0x7fff001feecd = t302;
    *(uint8_t*)0x7fff001feecc = t303;
    *(uint8_t*)0x7fff001feecb = t304;
    *(uint8_t*)0x7fff001feeca = t305;
    *(uint8_t*)0x7fff001feec9 = t306;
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
    *(uint8_t*)0x7fff001fee27 = t307;
    *(uint8_t*)0x7fff001fee26 = t308;
    *(uint8_t*)0x7fff001fee25 = t309;
    *(uint8_t*)0x7fff001fee24 = t310;
    *(uint8_t*)0x7fff001fee23 = t311;
    *(uint8_t*)0x7fff001fee22 = t312;
    *(uint8_t*)0x7fff001fee21 = t313;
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
    *(uint8_t*)0x7fff001fef2f = t314;
    *(uint8_t*)0x7fff001fef2e = t315;
    *(uint8_t*)0x7fff001fef2d = t316;
    *(uint8_t*)0x7fff001fef2c = t317;
    *(uint8_t*)0x7fff001fef2b = t318;
    *(uint8_t*)0x7fff001fef2a = t319;
    *(uint8_t*)0x7fff001fef29 = t320;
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
    *(uint8_t*)0x7fff001fef3f = t321;
    *(uint8_t*)0x7fff001fef3e = t322;
    *(uint8_t*)0x7fff001fef3d = t323;
    *(uint8_t*)0x7fff001fef3c = t324;
    *(uint8_t*)0x7fff001fef3b = t325;
    *(uint8_t*)0x7fff001fef3a = t326;
    *(uint8_t*)0x7fff001fef39 = t327;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t328;
    *(uint8_t*)0x7fff001fef46 = t329;
    *(uint8_t*)0x7fff001fef45 = t330;
    *(uint8_t*)0x7fff001fef44 = t331;
    *(uint8_t*)0x7fff001fef43 = t332;
    *(uint8_t*)0x7fff001fef42 = t333;
    *(uint8_t*)0x7fff001fef41 = t334;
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
    *(uint8_t*)0x7fff001fef67 = t335;
    *(uint8_t*)0x7fff001fef66 = t336;
    *(uint8_t*)0x7fff001fef65 = t337;
    *(uint8_t*)0x7fff001fef64 = t338;
    *(uint8_t*)0x7fff001fef63 = t339;
    *(uint8_t*)0x7fff001fef62 = t340;
    *(uint8_t*)0x7fff001fef61 = t341;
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
    *(uint8_t*)0x7fff001fef97 = t342;
    *(uint8_t*)0x7fff001fef96 = t343;
    *(uint8_t*)0x7fff001fef95 = t344;
    *(uint8_t*)0x7fff001fef94 = t345;
    *(uint8_t*)0x7fff001fef93 = t346;
    *(uint8_t*)0x7fff001fef92 = t347;
    *(uint8_t*)0x7fff001fef91 = t348;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t349;
    *(uint8_t*)0x7fff001fef9e = t350;
    *(uint8_t*)0x7fff001fef9d = t351;
    *(uint8_t*)0x7fff001fef9c = t352;
    *(uint8_t*)0x7fff001fef9b = t353;
    *(uint8_t*)0x7fff001fef9a = t354;
    *(uint8_t*)0x7fff001fef99 = t355;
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
    *(uint8_t*)0x7fff001fefb7 = t356;
    *(uint8_t*)0x7fff001fefb6 = t357;
    *(uint8_t*)0x7fff001fefb5 = t358;
    *(uint8_t*)0x7fff001fefb4 = t359;
    *(uint8_t*)0x7fff001fefb3 = t360;
    *(uint8_t*)0x7fff001fefb2 = t361;
    *(uint8_t*)0x7fff001fefb1 = t362;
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

    // 0x14040a2ab: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14198d9bb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14198d9cc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1425eb84b: push rbp
    *(uint8_t*)0x7fff001fee37 = t335;
    *(uint8_t*)0x7fff001fee36 = t336;
    *(uint8_t*)0x7fff001fee35 = t337;
    *(uint8_t*)0x7fff001fee34 = t338;
    *(uint8_t*)0x7fff001fee33 = t339;
    *(uint8_t*)0x7fff001fee32 = t340;
    *(uint8_t*)0x7fff001fee31 = t341;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1425eb87d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x455378fb9425eecc;

    // 0x1425eb892: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x688e59e7bd9fc2ee;

    // 0x1425eb899: mov dword ptr [rbp - 0x18], edi
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x1425eb8ae: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x688e59e7bd9fc2ed;

    // 0x1425eb8b9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2871;

    // 0x1425eb8cd: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x807bdedd0deffd8;

    // 0x1425eb8d3: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2905;

    // 0x1425eb983: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t363;
    *(uint8_t*)0x7fff001fed5e = t364;
    *(uint8_t*)0x7fff001fed5d = t365;
    *(uint8_t*)0x7fff001fed5c = t366;
    *(uint8_t*)0x7fff001fed5b = t367;
    *(uint8_t*)0x7fff001fed5a = t368;
    *(uint8_t*)0x7fff001fed59 = t369;
    *(uint64_t*)0x7fff001fed58 = v3103;

    // 0x1425eb98a: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t370;
    *(uint8_t*)0x7fff001fed7e = t371;
    *(uint8_t*)0x7fff001fed7d = t372;
    *(uint8_t*)0x7fff001fed7c = t373;
    *(uint8_t*)0x7fff001fed7b = t374;
    *(uint8_t*)0x7fff001fed7a = t375;
    *(uint8_t*)0x7fff001fed79 = t376;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x1425eb9dc: cmp r15, rcx
    *(bytes<0>*)<sym> = t377;

    // 0x1425eb9e7: and ecx, ebx
    *(bytes<0>*)<sym> = t378;

    // 0x1425eba02: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t379;
    *(uint8_t*)0x7fff001fed56 = t380;
    *(uint8_t*)0x7fff001fed55 = t381;
    *(uint8_t*)0x7fff001fed54 = t382;
    *(uint8_t*)0x7fff001fed53 = t383;
    *(uint8_t*)0x7fff001fed52 = t384;
    *(uint8_t*)0x7fff001fed51 = t385;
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
    *(uint8_t*)0x7fff001fed87 = t386;
    *(uint8_t*)0x7fff001fed86 = t387;
    *(uint8_t*)0x7fff001fed85 = t388;
    *(uint8_t*)0x7fff001fed84 = t389;
    *(uint8_t*)0x7fff001fed83 = t390;
    *(uint8_t*)0x7fff001fed82 = t391;
    *(uint8_t*)0x7fff001fed81 = t392;
    *(uint64_t*)0x7fff001fed80 = v3293;

    // 0x1425eba2a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t393;
    *(uint8_t*)0x7fff001fed76 = t394;
    *(uint8_t*)0x7fff001fed75 = t395;
    *(uint8_t*)0x7fff001fed74 = t396;
    *(uint8_t*)0x7fff001fed73 = t397;
    *(uint8_t*)0x7fff001fed72 = t398;
    *(uint8_t*)0x7fff001fed71 = t399;
    *(uint64_t*)0x7fff001fed70 = v3306;

    // 0x1425eba41: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t400;
    *(uint8_t*)0x7fff001fed6e = t401;
    *(uint8_t*)0x7fff001fed6d = t402;
    *(uint8_t*)0x7fff001fed6c = t403;
    *(uint8_t*)0x7fff001fed6b = t404;
    *(uint8_t*)0x7fff001fed6a = t405;
    *(uint8_t*)0x7fff001fed69 = t406;
    *(uint64_t*)0x7fff001fed68 = v3321;

    // 0x1425eba50: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t407;
    *(uint8_t*)0x7fff001fee0e = t408;
    *(uint8_t*)0x7fff001fee0d = t409;
    *(uint8_t*)0x7fff001fee0c = t410;
    *(uint8_t*)0x7fff001fee0b = t411;
    *(uint8_t*)0x7fff001fee0a = t412;
    *(uint8_t*)0x7fff001fee09 = t413;
    *(uint64_t*)0x7fff001fee08 = v3334;

    // 0x1425eba5c: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t414;
    *(uint8_t*)0x7fff001fed66 = t415;
    *(uint8_t*)0x7fff001fed65 = t416;
    *(uint8_t*)0x7fff001fed64 = t417;
    *(uint8_t*)0x7fff001fed63 = t418;
    *(uint8_t*)0x7fff001fed62 = t419;
    *(uint8_t*)0x7fff001fed61 = t420;
    *(uint64_t*)0x7fff001fed60 = v3347;

    // 0x1425eba68: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3360;

    // 0x1425ebb14: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t421;
    *(uint8_t*)0x7fff001fedf6 = t422;
    *(uint8_t*)0x7fff001fedf5 = t423;
    *(uint8_t*)0x7fff001fedf4 = t424;
    *(uint8_t*)0x7fff001fedf3 = t425;
    *(uint8_t*)0x7fff001fedf2 = t426;
    *(uint8_t*)0x7fff001fedf1 = t427;
    *(uint64_t*)0x7fff001fedf0 = v3566;

    // 0x1425ebb97: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t428;
    *(uint8_t*)0x7fff001fedee = t429;
    *(uint8_t*)0x7fff001feded = t430;
    *(uint8_t*)0x7fff001fedec = t431;
    *(uint8_t*)0x7fff001fedeb = t432;
    *(uint8_t*)0x7fff001fedea = t433;
    *(uint8_t*)0x7fff001fede9 = t434;
    *(uint64_t*)0x7fff001fede8 = v3243;

    // 0x1425ebb9e: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t435;
    *(uint8_t*)0x7fff001fedae = t436;
    *(uint8_t*)0x7fff001fedad = t437;
    *(uint8_t*)0x7fff001fedac = t438;
    *(uint8_t*)0x7fff001fedab = t439;
    *(uint8_t*)0x7fff001fedaa = t440;
    *(uint8_t*)0x7fff001feda9 = t441;
    *(uint64_t*)0x7fff001feda8 = v3291;

    // 0x1425ebba9: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t442;
    *(uint8_t*)0x7fff001fee26 = t443;
    *(uint8_t*)0x7fff001fee25 = t444;
    *(uint8_t*)0x7fff001fee24 = t445;
    *(uint8_t*)0x7fff001fee23 = t446;
    *(uint8_t*)0x7fff001fee22 = t447;
    *(uint8_t*)0x7fff001fee21 = t448;
    *(uint64_t*)0x7fff001fee20 = v3753;

    // 0x1425ebbcc: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t449;
    *(uint8_t*)0x7fff001fed8e = t450;
    *(uint8_t*)0x7fff001fed8d = t451;
    *(uint8_t*)0x7fff001fed8c = t452;
    *(uint8_t*)0x7fff001fed8b = t453;
    *(uint8_t*)0x7fff001fed8a = t454;
    *(uint8_t*)0x7fff001fed89 = t455;
    *(uint64_t*)0x7fff001fed88 = v3783;

    // 0x1425ebbd6: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t456;
    *(uint8_t*)0x7fff001fedde = t457;
    *(uint8_t*)0x7fff001feddd = t458;
    *(uint8_t*)0x7fff001feddc = t459;
    *(uint8_t*)0x7fff001feddb = t460;
    *(uint8_t*)0x7fff001fedda = t461;
    *(uint8_t*)0x7fff001fedd9 = t462;
    *(uint64_t*)0x7fff001fedd8 = v3798;

    // 0x1425ebbda: add qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t463;
    *(uint8_t*)0x7fff001fee16 = t464;
    *(uint8_t*)0x7fff001fee15 = t465;
    *(uint8_t*)0x7fff001fee14 = t466;
    *(uint8_t*)0x7fff001fee13 = t467;
    *(uint8_t*)0x7fff001fee12 = t468;
    *(uint8_t*)0x7fff001fee11 = t469;
    *(uint64_t*)0x7fff001fee10 = t197;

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
    *(uint8_t*)0x7fff001fed9f = 0xca;
    *(uint8_t*)0x7fff001fed9e = 0xe1;
    *(uint8_t*)0x7fff001fed9d = 0x5c;
    *(uint8_t*)0x7fff001fed9c = 0xac;
    *(uint8_t*)0x7fff001fed9b = 0x7d;
    *(uint8_t*)0x7fff001fed9a = 0x79;
    *(uint8_t*)0x7fff001fed99 = 0xfa;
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
    *(bytes<0>*)<sym> = t470;

    // 0x1425ebdee: movzx ecx, dl
    *(bytes<0>*)<sym> = t471;
    *(bytes<0>*)<sym> = t472;

    // 0x1425ebdf1: and esi, ecx
    *(bytes<0>*)<sym> = t473;

    // 0x1425ebdf6: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t474;
    *(uint8_t*)0x7fff001fedb6 = t475;
    *(uint8_t*)0x7fff001fedb5 = t476;
    *(uint8_t*)0x7fff001fedb4 = t477;
    *(uint8_t*)0x7fff001fedb3 = t478;
    *(uint8_t*)0x7fff001fedb2 = t479;
    *(uint8_t*)0x7fff001fedb1 = t480;
    *(uint64_t*)0x7fff001fedb0 = v4461;

    // 0x1425ebf09: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4787;

    // 0x1425ebf54: cmp r14, rcx
    *(bytes<0>*)<sym> = t481;

    // 0x1425ebf5d: add qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = t482;
    *(uint8_t*)0x7fff001fedde = t483;
    *(uint8_t*)0x7fff001feddd = t484;
    *(uint8_t*)0x7fff001feddc = t485;
    *(uint8_t*)0x7fff001feddb = t486;
    *(uint8_t*)0x7fff001fedda = t487;
    *(uint8_t*)0x7fff001fedd9 = t488;
    *(uint64_t*)0x7fff001fedd8 = t208;

    // 0x1425ebf83: movzx ecx, bl
    *(bytes<0>*)<sym> = t489;
    *(bytes<0>*)<sym> = t490;

    // 0x1425ebf86: and r15d, ecx
    *(bytes<0>*)<sym> = t491;

    // 0x1425ebf89: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t492;
    *(uint8_t*)0x7fff001fedce = t493;
    *(uint8_t*)0x7fff001fedcd = t494;
    *(uint8_t*)0x7fff001fedcc = t495;
    *(uint8_t*)0x7fff001fedcb = t496;
    *(uint8_t*)0x7fff001fedca = t497;
    *(uint8_t*)0x7fff001fedc9 = t498;
    *(uint64_t*)0x7fff001fedc8 = v4959;

    // 0x1425ebfcb: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t499;
    *(uint8_t*)0x7fff001fee2e = t500;
    *(uint8_t*)0x7fff001fee2d = t501;
    *(uint8_t*)0x7fff001fee2c = t502;
    *(uint8_t*)0x7fff001fee2b = t503;
    *(uint8_t*)0x7fff001fee2a = t504;
    *(uint8_t*)0x7fff001fee29 = t505;
    *(uint64_t*)0x7fff001fee28 = v5067;

    // 0x1425ebffc: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t506;
    *(uint8_t*)0x7fff001fee26 = t507;
    *(uint8_t*)0x7fff001fee25 = t508;
    *(uint8_t*)0x7fff001fee24 = t509;
    *(uint8_t*)0x7fff001fee23 = t510;
    *(uint8_t*)0x7fff001fee22 = t511;
    *(uint8_t*)0x7fff001fee21 = t512;
    *(uint64_t*)0x7fff001fee20 = v5109;

    // 0x1425ec04d: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t513;
    *(uint8_t*)0x7fff001fedf6 = t514;
    *(uint8_t*)0x7fff001fedf5 = t515;
    *(uint8_t*)0x7fff001fedf4 = t516;
    *(uint8_t*)0x7fff001fedf3 = t517;
    *(uint8_t*)0x7fff001fedf2 = t518;
    *(uint8_t*)0x7fff001fedf1 = t519;
    *(uint64_t*)0x7fff001fedf0 = v5190;

    // 0x1425ec06c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t520;
    *(uint8_t*)0x7fff001fedfe = t521;
    *(uint8_t*)0x7fff001fedfd = t522;
    *(uint8_t*)0x7fff001fedfc = t523;
    *(uint8_t*)0x7fff001fedfb = t524;
    *(uint8_t*)0x7fff001fedfa = t525;
    *(uint8_t*)0x7fff001fedf9 = t526;
    *(uint64_t*)0x7fff001fedf8 = v5233;

    // 0x1425ec0a7: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5288;

    // 0x1425ec0c2: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t527;
    *(uint8_t*)0x7fff001fedbe = t528;
    *(uint8_t*)0x7fff001fedbd = t529;
    *(uint8_t*)0x7fff001fedbc = t530;
    *(uint8_t*)0x7fff001fedbb = t531;
    *(uint8_t*)0x7fff001fedba = t532;
    *(uint8_t*)0x7fff001fedb9 = t533;
    *(uint64_t*)0x7fff001fedb8 = v5323;

    // 0x1425ec0dd: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t534;
    *(uint8_t*)0x7fff001fedc6 = t535;
    *(uint8_t*)0x7fff001fedc5 = t536;
    *(uint8_t*)0x7fff001fedc4 = t537;
    *(uint8_t*)0x7fff001fedc3 = t538;
    *(uint8_t*)0x7fff001fedc2 = t539;
    *(uint8_t*)0x7fff001fedc1 = t540;
    *(uint64_t*)0x7fff001fedc0 = v5358;

    // 0x1425ec142: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t541;
    *(uint8_t*)0x7fff001fee16 = t542;
    *(uint8_t*)0x7fff001fee15 = t543;
    *(uint8_t*)0x7fff001fee14 = t544;
    *(uint8_t*)0x7fff001fee13 = t545;
    *(uint8_t*)0x7fff001fee12 = t546;
    *(uint8_t*)0x7fff001fee11 = t547;
    *(uint64_t*)0x7fff001fee10 = v5481;

    // 0x1425ec179: mov qword ptr [rdi], rdx
    *(uint8_t*)0x7fff001fee47 = t548;
    *(uint8_t*)0x7fff001fee46 = t549;
    *(uint8_t*)0x7fff001fee45 = t550;
    *(uint8_t*)0x7fff001fee44 = t551;
    *(uint8_t*)0x7fff001fee43 = t552;
    *(uint8_t*)0x7fff001fee42 = t553;
    *(uint8_t*)0x7fff001fee41 = t554;
    *(uint64_t*)0x7fff001fee40 = v5571;

    // 0x1425ec17c: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t555;
    *(uint8_t*)0x7fff001fee4e = t556;
    *(uint8_t*)0x7fff001fee4d = t557;
    *(uint8_t*)0x7fff001fee4c = t558;
    *(uint8_t*)0x7fff001fee4b = t559;
    *(uint8_t*)0x7fff001fee4a = t560;
    *(uint8_t*)0x7fff001fee49 = t561;
    *(uint64_t*)0x7fff001fee48 = v5561;

    // 0x1425ec205: mov qword ptr [rdi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t562;
    *(uint8_t*)0x7fff001fee76 = t563;
    *(uint8_t*)0x7fff001fee75 = t564;
    *(uint8_t*)0x7fff001fee74 = t565;
    *(uint8_t*)0x7fff001fee73 = t566;
    *(uint8_t*)0x7fff001fee72 = t567;
    *(uint8_t*)0x7fff001fee71 = t568;
    *(uint64_t*)0x7fff001fee70 = v5727;

    // 0x1425ec230: mov qword ptr [rdi + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t569;
    *(uint8_t*)0x7fff001fee96 = t570;
    *(uint8_t*)0x7fff001fee95 = t571;
    *(uint8_t*)0x7fff001fee94 = t572;
    *(uint8_t*)0x7fff001fee93 = t573;
    *(uint8_t*)0x7fff001fee92 = t574;
    *(uint8_t*)0x7fff001fee91 = t575;
    *(uint64_t*)0x7fff001fee90 = v5769;

    // 0x1425ec257: mov qword ptr [rdi + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t576;
    *(uint8_t*)0x7fff001fef3e = t577;
    *(uint8_t*)0x7fff001fef3d = t578;
    *(uint8_t*)0x7fff001fef3c = t579;
    *(uint8_t*)0x7fff001fef3b = t580;
    *(uint8_t*)0x7fff001fef3a = t581;
    *(uint8_t*)0x7fff001fef39 = t582;
    *(uint64_t*)0x7fff001fef38 = v5800;

    // 0x1425ec27d: mov qword ptr [rdi + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t583;
    *(uint8_t*)0x7fff001fef46 = t584;
    *(uint8_t*)0x7fff001fef45 = t585;
    *(uint8_t*)0x7fff001fef44 = t586;
    *(uint8_t*)0x7fff001fef43 = t587;
    *(uint8_t*)0x7fff001fef42 = t588;
    *(uint8_t*)0x7fff001fef41 = t589;
    *(uint64_t*)0x7fff001fef40 = v5831;

    // 0x1425ec2a3: mov qword ptr [rdi + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t590;
    *(uint8_t*)0x7fff001fef96 = t591;
    *(uint8_t*)0x7fff001fef95 = t592;
    *(uint8_t*)0x7fff001fef94 = t593;
    *(uint8_t*)0x7fff001fef93 = t594;
    *(uint8_t*)0x7fff001fef92 = t595;
    *(uint8_t*)0x7fff001fef91 = t596;
    *(uint64_t*)0x7fff001fef90 = v5862;

    // 0x1425ec354: mov qword ptr [rdi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t597;
    *(uint8_t*)0x7fff001fefb6 = t598;
    *(uint8_t*)0x7fff001fefb5 = t599;
    *(uint8_t*)0x7fff001fefb4 = t600;
    *(uint8_t*)0x7fff001fefb3 = t601;
    *(uint8_t*)0x7fff001fefb2 = t602;
    *(uint8_t*)0x7fff001fefb1 = t603;
    *(uint64_t*)0x7fff001fefb0 = v6047;

    // 0x1425ec374: mov qword ptr [rdi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t604;
    *(uint8_t*)0x7fff001fefde = t605;
    *(uint8_t*)0x7fff001fefdd = t606;
    *(uint8_t*)0x7fff001fefdc = t607;
    *(uint8_t*)0x7fff001fefdb = t608;
    *(uint8_t*)0x7fff001fefda = t609;
    *(uint8_t*)0x7fff001fefd9 = t610;
    *(uint64_t*)0x7fff001fefd8 = v6092;

    // 0x14046fb8f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xfb;
    *(uint64_t*)0x7fff001fee38 = 0x14046fb94;

    // 0x14046fb9c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xfb;
    *(uint64_t*)0x7fff001feff8 = 0x14046fba0;

    // 0x1950: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
