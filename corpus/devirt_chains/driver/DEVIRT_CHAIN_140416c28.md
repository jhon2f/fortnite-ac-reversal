# Devirtualized pseudocode — chain driver_140416c28

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140416c28` |
| seed | `0xb423b74fa65844cd` |
| insns_emulated | `4000` |
| expected_insns | `411` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2e49d38b8ea6d752` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 598 |
| raw mem_writes | 8468 |
| stmts after lifting | 9066 |
| constant-only writes before fold | 8130 |
| constant-only writes after fold  | 8130 |
| byte-stores coalesced | 201 |
| stmts killed by DCE | 7256 |
| CSE duplicate RHS avoided | 25 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x14601d3c55899474
   rdx = 0x0
   r12 = 0x0
   r13 = 0xf5479b6433364ed5
   rsp = 0x7fff001fed78
   rip = 0x2e49d38b8ea6d754
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2844)
    t2 = zext<?>(v2851)
    t3 = zext<?>(v2854)
    t4 = zext<?>(v2862)
    t5 = (v2847 >> 0x1f)
    t6 = zext<?>(v2877)
    t7 = zext<?>(v2880)
    t8 = zext<?>(v2896)
    t9 = zext<?>(v2899)
   t10 = zext<?>(v2910)
   t11 = (v2900 << 0x1f)
   t12 = (v2863 | v2918)
   t13 = (v2849 >> 0x3e)
   t14 = zext<?>(v2947)
   t15 = concat(extract<63:8>(v2948), (extract<7:0>(v2932) + zext<?>(v2941)))
   t16 = zext<?>(v2960)
   t17 = zext<?>(v2964)
   t18 = (v2965 << 0x3e)
   t19 = (v2925 & v2974)
   t20 = (v2976 - v2983)
   t21 = (v2985 + v2967)
   t22 = zext<?>(v3018)
   t23 = concat(0x0, ((v3035 == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v3043)
   t25 = (v3052 << 0x1f)
   t26 = (v3019 | v3054)
   t27 = concat(extract<63:8>(v3088), ((v3086 == 1) ? 0x1 : 0x0))
   t28 = concat(0x0, (((v3035 == 1) ? 0x1 : 0x0) & ((v3086 == 1) ? 0x1 : 0x0)))
   t29 = concat(0x0, ((((v3035 == 1) ? 0x1 : 0x0) & ((v3086 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2932)))
   t30 = zext<?>(v3121)
   t31 = (v3122 << 0x3e)
   t32 = (v3061 & v2974)
   t33 = (v3131 - v2983)
   t34 = (v3138 + v3124)
   t35 = (v3415 ^ v3413)
   t36 = (v3417 * v3413)
   t37 = (v3428 >> 0x3c)
   t38 = (v3437 >> 0x20)
   t39 = (v3439 >> (zext<64>(extract<7:0>(v3430)) & 0x3f))
   t40 = (v3455 ^ v3453)
   t41 = (v3457 * v3453)
   t42 = (v3468 >> 0x3c)
   t43 = (v3477 >> 0x20)
   t44 = (v3479 >> (zext<64>(extract<7:0>(v3470)) & 0x3f))
   t45 = (v3446 ^ v3424)
   t46 = (v3493 * v3413)
   t47 = (v3486 ^ v3464)
   t48 = (v3504 * v3453)
   t49 = (v3511 ^ v3500)
   t50 = (v3522 + v3515)
   t51 = (v3534 ^ v3532)
   t52 = (v3536 * v3532)
   t53 = (v3547 >> 0x3c)
   t54 = (v3556 >> 0x20)
   t55 = (v3558 >> (zext<64>(extract<7:0>(v3549)) & 0x3f))
   t56 = (v3565 ^ v3543)
   t57 = (v3572 * v3532)
   t58 = (v3579 ^ v3500)
   t59 = (v3590 ^ v3583)
   t60 = (v3601 ^ v3599)
   t61 = (v3603 * v3599)
   t62 = (v3614 >> 0x3c)
   t63 = (v3623 >> 0x20)
   t64 = (v3625 >> (zext<64>(extract<7:0>(v3616)) & 0x3f))
   t65 = (v3632 ^ v3610)
   t66 = (v3639 * v3599)
   t67 = (v3646 ^ v3500)
   t68 = (v3657 ^ v3650)
   t69 = (v3659 | v3592)
   t70 = concat(0x0, ((v3678 == 1) ? 0x1 : 0x0))
   t71 = (v3684 ^ v3682)
   t72 = (v3686 * v3682)
   t73 = (v3697 >> 0x3c)
   t74 = (v3706 >> 0x20)
   t75 = (v3708 >> (zext<64>(extract<7:0>(v3699)) & 0x3f))
   t76 = (v3715 ^ v3693)
   t77 = (v3722 * v3682)
   t78 = (v3729 ^ v3500)
   t79 = concat(0x0, ((v3755 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v3759)
   t81 = (v3760 * v3524)
   t82 = (v4054 - v3809)
   t83 = (v4142 - v3809)
   t84 = (v4169 - v4064)
   t85 = (v4185 + v4177)
   t86 = (v3809 + v4151)
   t87 = (v4195 + v4064)
   t88 = (v4211 + v4203)
   t89 = (v4235 - v4233)
   t90 = (v4249 * v4233)
   t91 = (v4233 + v4245)
   t92 = (v4251 - v4245)
   t93 = -(v3202)
   t94 = (v4381 * v3202)
   t95 = (v4383 - v4377)
   t96 = (v4399 + v3202)
   t97 = (v4448 - v4450)
   t98 = (v4495 + v4450)
   t99 = (v4608 & 0xffffffffffff0000)
  t100 = (v4617 | v4610)
  t101 = (v4606 - v4619)
  t102 = (v4692 + v4225)
  t103 = zext<?>(v5514)
  t104 = zext<?>(v5667)
  t105 = zext<?>(v5820)
  t106 = zext<?>(v6049)
  t107 = zext<?>(v6088)
  t108 = zext<?>(v6279)
  t109 = zext<?>(v6318)
  t110 = zext<?>(v6357)
  t111 = zext<?>(v6517)
  t112 = zext<?>(v6530)
  t113 = (v6621 << 0x29)
  t114 = (v6684 | v6503)
  t115 = (v6698 ^ v6691)
  t116 = (v7007 * v7005)
  t117 = (v7013 >> 0x20)
  t118 = (v7022 >> 0x3c)
  t119 = (v7015 >> (zext<64>(extract<7:0>(v7024)) & 0x3f))
  t120 = (v7031 ^ v7009)
  t121 = (v7040 * v7005)
  t122 = (v7047 ^ v7001)
  t123 = (v7072 * v7051)
  t124 = -(v7074)
  t125 = (v7090 * v7051)
  t126 = (v7096 ^ v7001)
  t127 = (v7098 ^ v7092)
  t128 = (v7112 * v7051)
  t129 = (v7118 - v7114)
  t130 = extract<63:56>(v2048)
  t131 = extract<55:48>(v2048)
  t132 = extract<47:40>(v2048)
  t133 = extract<39:32>(v2048)
  t134 = extract<31:24>(v2048)
  t135 = extract<23:16>(v2048)
  t136 = extract<15:8>(v2048)
  t137 = extract<63:56>(v2050)
  t138 = extract<55:48>(v2050)
  t139 = extract<47:40>(v2050)
  t140 = extract<39:32>(v2050)
  t141 = extract<31:24>(v2050)
  t142 = extract<23:16>(v2050)
  t143 = extract<15:8>(v2050)
  t144 = extract<63:56>(v2054)
  t145 = extract<55:48>(v2054)
  t146 = extract<47:40>(v2054)
  t147 = extract<39:32>(v2054)
  t148 = extract<31:24>(v2054)
  t149 = extract<23:16>(v2054)
  t150 = extract<15:8>(v2054)
  t151 = extract<63:56>(v2058)
  t152 = extract<55:48>(v2058)
  t153 = extract<47:40>(v2058)
  t154 = extract<39:32>(v2058)
  t155 = extract<31:24>(v2058)
  t156 = extract<23:16>(v2058)
  t157 = extract<15:8>(v2058)
  t158 = extract<63:56>(v2056)
  t159 = extract<55:48>(v2056)
  t160 = extract<47:40>(v2056)
  t161 = extract<39:32>(v2056)
  t162 = extract<31:24>(v2056)
  t163 = extract<23:16>(v2056)
  t164 = extract<15:8>(v2056)
  t165 = extract<63:56>(v2051)
  t166 = extract<55:48>(v2051)
  t167 = extract<47:40>(v2051)
  t168 = extract<39:32>(v2051)
  t169 = extract<31:24>(v2051)
  t170 = extract<23:16>(v2051)
  t171 = extract<15:8>(v2051)
  t172 = extract<63:56>(v2053)
  t173 = extract<55:48>(v2053)
  t174 = extract<47:40>(v2053)
  t175 = extract<39:32>(v2053)
  t176 = extract<31:24>(v2053)
  t177 = extract<23:16>(v2053)
  t178 = extract<15:8>(v2053)
  t179 = extract<63:56>(v2055)
  t180 = extract<55:48>(v2055)
  t181 = extract<47:40>(v2055)
  t182 = extract<39:32>(v2055)
  t183 = extract<31:24>(v2055)
  t184 = extract<23:16>(v2055)
  t185 = extract<15:8>(v2055)
  t186 = extract<63:56>(v2057)
  t187 = extract<55:48>(v2057)
  t188 = extract<47:40>(v2057)
  t189 = extract<39:32>(v2057)
  t190 = extract<31:24>(v2057)
  t191 = extract<23:16>(v2057)
  t192 = extract<15:8>(v2057)
  t193 = extract<63:56>(v2403)
  t194 = extract<55:48>(v2403)
  t195 = extract<47:40>(v2403)
  t196 = extract<39:32>(v2403)
  t197 = extract<31:24>(v2403)
  t198 = extract<23:16>(v2403)
  t199 = extract<15:8>(v2403)
  t200 = extract<63:56>(v2059)
  t201 = extract<55:48>(v2059)
  t202 = extract<47:40>(v2059)
  t203 = extract<39:32>(v2059)
  t204 = extract<31:24>(v2059)
  t205 = extract<23:16>(v2059)
  t206 = extract<15:8>(v2059)
  t207 = extract<63:56>(v2049)
  t208 = extract<55:48>(v2049)
  t209 = extract<47:40>(v2049)
  t210 = extract<39:32>(v2049)
  t211 = extract<31:24>(v2049)
  t212 = extract<23:16>(v2049)
  t213 = extract<15:8>(v2049)
  t214 = extract<31:0>((0x1c4 + v2805))
  t215 = extract<31:0>(v2805)
  t216 = (v2851 & 0x7fffffff)
  t217 = (v2844 & 0x7fffffff)
  t218 = extract<31:0>(v2870)
  t219 = (v2877 & 0x7fffffff)
  t220 = (v2862 - v2854)
  t221 = (v2896 + zext<?>(v2890))
  t222 = (v2899 & 0x7fffffff)
  t223 = (v2910 - v2880)
  t224 = extract<31:0>(v2932)
  t225 = extract<31:0>((v2805 + v2958))
  t226 = (extract<7:0>(v2932) + zext<?>(v2941))
  t227 = zext<?>(v2963)
  t228 = (v2960 & 0x7fffffff)
  t229 = (v3018 - 0x1bc)
  t230 = (extract<31:0>(v2870) + extract<31:0>(v3041))
  t231 = extract<63:56>(v3068)
  t232 = extract<55:48>(v3068)
  t233 = extract<47:40>(v3068)
  t234 = extract<39:32>(v3068)
  t235 = extract<31:24>(v3068)
  t236 = extract<23:16>(v3068)
  t237 = extract<15:8>(v3068)
  t238 = (v3043 & 0x7fffffff)
  t239 = extract<63:56>(v3088)
  t240 = extract<55:48>(v3088)
  t241 = extract<47:40>(v3088)
  t242 = extract<39:32>(v3088)
  t243 = extract<31:24>(v3088)
  t244 = extract<23:16>(v3088)
  t245 = extract<15:8>(v3088)
  t246 = ((((v3035 == 1) ? 0x1 : 0x0) & ((v3086 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2932))
  t247 = zext<?>(v3120)
  t248 = extract<63:56>(v3206)
  t249 = extract<55:48>(v3206)
  t250 = extract<47:40>(v3206)
  t251 = extract<39:32>(v3206)
  t252 = extract<31:24>(v3206)
  t253 = extract<23:16>(v3206)
  t254 = extract<15:8>(v3206)
  t255 = extract<63:56>(v3232)
  t256 = extract<55:48>(v3232)
  t257 = extract<47:40>(v3232)
  t258 = extract<39:32>(v3232)
  t259 = extract<31:24>(v3232)
  t260 = extract<23:16>(v3232)
  t261 = extract<15:8>(v3232)
  t262 = extract<63:56>(v3260)
  t263 = extract<55:48>(v3260)
  t264 = extract<47:40>(v3260)
  t265 = extract<39:32>(v3260)
  t266 = extract<31:24>(v3260)
  t267 = extract<23:16>(v3260)
  t268 = extract<15:8>(v3260)
  t269 = extract<63:56>(v3273)
  t270 = extract<55:48>(v3273)
  t271 = extract<47:40>(v3273)
  t272 = extract<39:32>(v3273)
  t273 = extract<31:24>(v3273)
  t274 = extract<23:16>(v3273)
  t275 = extract<15:8>(v3273)
  t276 = extract<63:56>(v3258)
  t277 = extract<55:48>(v3258)
  t278 = extract<47:40>(v3258)
  t279 = extract<39:32>(v3258)
  t280 = extract<31:24>(v3258)
  t281 = extract<23:16>(v3258)
  t282 = extract<15:8>(v3258)
  t283 = (v3733 - v3740)
  t284 = (extract<31:0>(v3757) & extract<31:0>(v3680))
  t285 = extract<63:56>(v4225)
  t286 = extract<55:48>(v4225)
  t287 = extract<47:40>(v4225)
  t288 = extract<39:32>(v4225)
  t289 = extract<31:24>(v4225)
  t290 = extract<23:16>(v4225)
  t291 = extract<15:8>(v4225)
  t292 = extract<63:56>(v4275)
  t293 = extract<55:48>(v4275)
  t294 = extract<47:40>(v4275)
  t295 = extract<39:32>(v4275)
  t296 = extract<31:24>(v4275)
  t297 = extract<23:16>(v4275)
  t298 = extract<15:8>(v4275)
  t299 = extract<63:56>(v4407)
  t300 = extract<55:48>(v4407)
  t301 = extract<47:40>(v4407)
  t302 = extract<39:32>(v4407)
  t303 = extract<31:24>(v4407)
  t304 = extract<23:16>(v4407)
  t305 = extract<15:8>(v4407)
  t306 = extract<63:56>(v4499)
  t307 = extract<55:48>(v4499)
  t308 = extract<47:40>(v4499)
  t309 = extract<39:32>(v4499)
  t310 = extract<31:24>(v4499)
  t311 = extract<23:16>(v4499)
  t312 = extract<15:8>(v4499)
  t313 = extract<63:56>(v4638)
  t314 = extract<55:48>(v4638)
  t315 = extract<47:40>(v4638)
  t316 = extract<39:32>(v4638)
  t317 = extract<31:24>(v4638)
  t318 = extract<23:16>(v4638)
  t319 = extract<15:8>(v4638)
  t320 = extract<63:56>(v4734)
  t321 = extract<55:48>(v4734)
  t322 = extract<47:40>(v4734)
  t323 = extract<39:32>(v4734)
  t324 = extract<31:24>(v4734)
  t325 = extract<23:16>(v4734)
  t326 = extract<15:8>(v4734)
  t327 = extract<63:56>(v4746)
  t328 = extract<55:48>(v4746)
  t329 = extract<47:40>(v4746)
  t330 = extract<39:32>(v4746)
  t331 = extract<31:24>(v4746)
  t332 = extract<23:16>(v4746)
  t333 = extract<15:8>(v4746)
  t334 = extract<63:56>(v4754)
  t335 = extract<55:48>(v4754)
  t336 = extract<47:40>(v4754)
  t337 = extract<39:32>(v4754)
  t338 = extract<31:24>(v4754)
  t339 = extract<23:16>(v4754)
  t340 = extract<15:8>(v4754)
  t341 = extract<63:56>(v4784)
  t342 = extract<55:48>(v4784)
  t343 = extract<47:40>(v4784)
  t344 = extract<39:32>(v4784)
  t345 = extract<31:24>(v4784)
  t346 = extract<23:16>(v4784)
  t347 = extract<15:8>(v4784)
  t348 = extract<63:56>(v4764)
  t349 = extract<55:48>(v4764)
  t350 = extract<47:40>(v4764)
  t351 = extract<39:32>(v4764)
  t352 = extract<31:24>(v4764)
  t353 = extract<23:16>(v4764)
  t354 = extract<15:8>(v4764)
  t355 = extract<63:56>(v4768)
  t356 = extract<55:48>(v4768)
  t357 = extract<47:40>(v4768)
  t358 = extract<39:32>(v4768)
  t359 = extract<31:24>(v4768)
  t360 = extract<23:16>(v4768)
  t361 = extract<15:8>(v4768)
  t362 = extract<63:56>(v4770)
  t363 = extract<55:48>(v4770)
  t364 = extract<47:40>(v4770)
  t365 = extract<39:32>(v4770)
  t366 = extract<31:24>(v4770)
  t367 = extract<23:16>(v4770)
  t368 = extract<15:8>(v4770)
  t369 = extract<63:56>(v5156)
  t370 = extract<55:48>(v5156)
  t371 = extract<47:40>(v5156)
  t372 = extract<39:32>(v5156)
  t373 = extract<31:24>(v5156)
  t374 = extract<23:16>(v5156)
  t375 = extract<15:8>(v5156)
  t376 = extract<63:56>(v4786)
  t377 = extract<55:48>(v4786)
  t378 = extract<47:40>(v4786)
  t379 = extract<39:32>(v4786)
  t380 = extract<31:24>(v4786)
  t381 = extract<23:16>(v4786)
  t382 = extract<15:8>(v4786)
  t383 = extract<63:56>(v4790)
  t384 = extract<55:48>(v4790)
  t385 = extract<47:40>(v4790)
  t386 = extract<39:32>(v4790)
  t387 = extract<31:24>(v4790)
  t388 = extract<23:16>(v4790)
  t389 = extract<15:8>(v4790)
  t390 = concat(v4847, v4848, v4849, v4850, v4851, v4852, v4853, v4854, v4828, v4829, v4830, v4831, v4832, v4833, v4834, v4835)
  t391 = concat(v4918, v4919, v4920, v4921, v4922, v4923, v4924, v4925, v4907, v4908, v4909, v4910, v4911, v4912, v4913, v4914)
  t392 = concat(v5024, v5025, v5026, v5027, v5028, v5029, v5030, v5031, v4986, v4987, v4988, v4989, v4990, v4991, v4992, v4993)
  t393 = concat(v5214, v5215, v5216, v5217, v5218, v5219, v5220, v5221, v5203, v5204, v5205, v5206, v5207, v5208, v5209, v5210)
  t394 = concat(v5236, v5237, v5238, v5239, v5240, v5241, v5242, v5243, v5225, v5226, v5227, v5228, v5229, v5230, v5231, v5232)
  t395 = concat(v5337, v5338, v5339, v5340, v5341, v5342, v5343, v5344, v5318, v5319, v5320, v5321, v5322, v5323, v5324, v5325)
  t396 = concat(v5367, v5368, v5369, v5370, v5371, v5372, v5373, v5374, v5348, v5349, v5350, v5351, v5352, v5353, v5354, v5355)
  t397 = concat(v5378, v5379, v5380, v5381, v5382, v5383, v5384, v5385, v5359, v5360, v5361, v5362, v5363, v5364, v5365, v5366)
  t398 = extract<31:0>(v4764)
  t399 = extract<31:0>(v4790)
  t400 = extract<63:56>(v6522)
  t401 = extract<55:48>(v6522)
  t402 = extract<47:40>(v6522)
  t403 = extract<39:32>(v6522)
  t404 = extract<31:24>(v6522)
  t405 = extract<23:16>(v6522)
  t406 = extract<15:8>(v6522)
  t407 = extract<63:56>(v6509)
  t408 = extract<55:48>(v6509)
  t409 = extract<47:40>(v6509)
  t410 = extract<39:32>(v6509)
  t411 = extract<31:24>(v6509)
  t412 = extract<23:16>(v6509)
  t413 = extract<15:8>(v6509)
  t414 = extract<63:56>(v6520)
  t415 = extract<55:48>(v6520)
  t416 = extract<47:40>(v6520)
  t417 = extract<39:32>(v6520)
  t418 = extract<31:24>(v6520)
  t419 = extract<23:16>(v6520)
  t420 = extract<15:8>(v6520)
  t421 = extract<63:56>(v6511)
  t422 = extract<55:48>(v6511)
  t423 = extract<47:40>(v6511)
  t424 = extract<39:32>(v6511)
  t425 = extract<31:24>(v6511)
  t426 = extract<23:16>(v6511)
  t427 = extract<15:8>(v6511)
  t428 = extract<63:56>(v6528)
  t429 = extract<55:48>(v6528)
  t430 = extract<47:40>(v6528)
  t431 = extract<39:32>(v6528)
  t432 = extract<31:24>(v6528)
  t433 = extract<23:16>(v6528)
  t434 = extract<15:8>(v6528)
  t435 = extract<63:56>(v6526)
  t436 = extract<55:48>(v6526)
  t437 = extract<47:40>(v6526)
  t438 = extract<39:32>(v6526)
  t439 = extract<31:24>(v6526)
  t440 = extract<23:16>(v6526)
  t441 = extract<15:8>(v6526)
  t442 = extract<63:56>(v6700)
  t443 = extract<55:48>(v6700)
  t444 = extract<47:40>(v6700)
  t445 = extract<39:32>(v6700)
  t446 = extract<31:24>(v6700)
  t447 = extract<23:16>(v6700)
  t448 = extract<15:8>(v6700)
  t449 = extract<63:56>(v6518)
  t450 = extract<55:48>(v6518)
  t451 = extract<47:40>(v6518)
  t452 = extract<39:32>(v6518)
  t453 = extract<63:56>(v6691)
  t454 = extract<55:48>(v6691)
  t455 = extract<47:40>(v6691)
  t456 = extract<39:32>(v6691)
  t457 = extract<31:24>(v6691)
  t458 = extract<23:16>(v6691)
  t459 = extract<15:8>(v6691)
  t460 = extract<63:56>(v6531)
  t461 = extract<55:48>(v6531)
  t462 = extract<47:40>(v6531)
  t463 = extract<39:32>(v6531)
  t464 = extract<63:56>(v6879)
  t465 = extract<55:48>(v6879)
  t466 = extract<47:40>(v6879)
  t467 = extract<39:32>(v6879)
  t468 = extract<63:56>(v6919)
  t469 = extract<55:48>(v6919)
  t470 = extract<47:40>(v6919)
  t471 = extract<39:32>(v6919)
  t472 = extract<31:24>(v6919)
  t473 = extract<23:16>(v6919)
  t474 = extract<15:8>(v6919)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14145f273: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141f2b7fa: mov rbp, rsp
    rbp = v2783;

    // 0x141f2b804: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141f2b809: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x141f2b83b: lea eax, [rcx + 0x1c4]
    rax = t1;

    // 0x141f2b841: mov rdx, rcx
    rdx = v2805;

    // 0x141f2b844: mov rdi, rcx
    rdi = v2805;

    // 0x141f2b847: mov r8d, ecx
    r8 = t2;

    // 0x141f2b84a: and r8d, esi
    r8 = t3;

    // 0x141f2b84d: and eax, esi
    rax = t4;

    // 0x141f2b84f: shr rdx, 0x1f
    rdx = t5;

    // 0x141f2b853: mov r9d, edx
    r9 = t6;

    // 0x141f2b856: and r9d, esi
    r9 = t7;

    // 0x141f2b85c: mov r8d, edx
    r8 = t8;

    // 0x141f2b85f: adc r8d, 0
    r8 = t9;

    // 0x141f2b863: mov r10d, r8d
    r10 = t9;

    // 0x141f2b866: and r10d, esi
    r10 = t10;

    // 0x141f2b869: shl r8, 0x1f
    r8 = t11;

    // 0x141f2b86d: or rax, r8
    rax = t12;

    // 0x141f2b870: shr rdi, 0x3e
    rdi = t13;

    // 0x141f2b877: mov r9d, edi
    r9 = t14;

    // 0x141f2b87a: adc r9b, 0
    r9 = t15;

    // 0x141f2b884: lea r8d, [rcx + r10]
    r8 = t16;

    // 0x141f2b888: movzx r14d, r9b
    r14 = t17;

    // 0x141f2b88c: shl r14, 0x3e
    r14 = t18;

    // 0x141f2b89a: and rax, r9
    rax = t19;

    // 0x141f2b8a1: sub rax, rcx
    rax = t20;

    // 0x141f2b8a4: add rax, r14
    rax = t21;

    // 0x141f2b8a7: mov r11, qword ptr [r12]
    r11 = v2710;

    // 0x141f2b8af: imul rax, r15
    rax = v2993;

    // 0x141f2b8b3: and r8d, esi
    r8 = t22;

    // 0x141f2b8bb: setb sil
    rsi = t23;

    // 0x141f2b8bf: add edx, esi
    rdx = t24;

    // 0x141f2b8c1: mov r10, rdx
    r10 = v3044;

    // 0x141f2b8c4: shl r10, 0x1f
    r10 = t25;

    // 0x141f2b8c8: or r8, r10
    r8 = t26;

    // 0x141f2b8cb: mov r10, qword ptr [r12 + 8]
    r10 = v2048;

    // 0x141f2b8da: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141f2b8e3: sete dl
    rdx = t27;

    // 0x141f2b8e6: and sil, dl
    rsi = t28;

    // 0x141f2b8e9: add sil, dil
    rsi = t29;

    // 0x141f2b8ec: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141f2b8f4: movzx esi, sil
    rsi = t30;

    // 0x141f2b8f8: shl rsi, 0x3e
    rsi = t31;

    // 0x141f2b8fc: and r8, r9
    r8 = t32;

    // 0x141f2b8ff: sub r8, rcx
    r8 = t33;

    // 0x141f2b902: add r8, rsi
    r8 = t34;

    // 0x141f2b925: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x141f2b931: mov r14, qword ptr [r12 + 0xe8]
    r14 = v2051;

    // 0x141f2b939: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x141f2b941: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x141f2b959: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x141f2b971: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x141f2b979: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x141f2b985: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x141f2b991: mov r10, qword ptr [r12 + 0x198]
    r10 = v2729;

    // 0x141f2b9a4: imul r8, r15
    r8 = v3146;

    // 0x141f2b9b0: imul rdi, r15
    rdi = v3181;

    // 0x141f2b9f2: imul rdx, r15
    rdx = v3363;

    // 0x141f2ba04: mov rsi, r14
    rsi = v3202;

    // 0x141f2ba07: xor rsi, rdx
    rsi = t35;

    // 0x141f2ba0a: imul rsi, rdx
    rsi = t36;

    // 0x141f2ba0e: mov rcx, rsi
    rcx = v3424;

    // 0x141f2ba11: shr rcx, 0x3c
    rcx = t37;

    // 0x141f2ba15: mov rax, rsi
    rax = v3424;

    // 0x141f2ba18: shr rax, 0x20
    rax = t38;

    // 0x141f2ba1c: shr rax, cl
    rax = t39;

    // 0x141f2ba29: mov r8, r14
    r8 = v3202;

    // 0x141f2ba2c: xor r8, rdi
    r8 = t40;

    // 0x141f2ba2f: imul r8, rdi
    r8 = t41;

    // 0x141f2ba33: mov rcx, r8
    rcx = v3464;

    // 0x141f2ba36: shr rcx, 0x3c
    rcx = t42;

    // 0x141f2ba3a: mov r9, r8
    r9 = v3464;

    // 0x141f2ba3d: shr r9, 0x20
    r9 = t43;

    // 0x141f2ba41: shr r9, cl
    r9 = t44;

    // 0x141f2ba44: xor rax, rsi
    rax = t45;

    // 0x141f2ba47: imul rax, rdx
    rax = t46;

    // 0x141f2ba4b: xor r9, r8
    r9 = t47;

    // 0x141f2ba4e: imul r9, rdi
    r9 = t48;

    // 0x141f2ba52: xor r9, rax
    r9 = t49;

    // 0x141f2ba5f: add rdx, r9
    rdx = t50;

    // 0x141f2ba6c: mov rdi, r14
    rdi = v3202;

    // 0x141f2ba6f: xor rdi, rsi
    rdi = t51;

    // 0x141f2ba72: imul rdi, rsi
    rdi = t52;

    // 0x141f2ba76: mov rcx, rdi
    rcx = v3543;

    // 0x141f2ba79: shr rcx, 0x3c
    rcx = t53;

    // 0x141f2ba7d: mov r8, rdi
    r8 = v3543;

    // 0x141f2ba80: shr r8, 0x20
    r8 = t54;

    // 0x141f2ba84: shr r8, cl
    r8 = t55;

    // 0x141f2ba87: xor r8, rdi
    r8 = t56;

    // 0x141f2ba8a: imul r8, rsi
    r8 = t57;

    // 0x141f2ba8e: xor r8, rax
    r8 = t58;

    // 0x141f2ba9b: xor rdi, r8
    rdi = t59;

    // 0x141f2baa8: mov r8, r14
    r8 = v3202;

    // 0x141f2baab: xor r8, rsi
    r8 = t60;

    // 0x141f2baae: imul r8, rsi
    r8 = t61;

    // 0x141f2bab2: mov rcx, r8
    rcx = v3610;

    // 0x141f2bab5: shr rcx, 0x3c
    rcx = t62;

    // 0x141f2bab9: mov r9, r8
    r9 = v3610;

    // 0x141f2babc: shr r9, 0x20
    r9 = t63;

    // 0x141f2bac0: shr r9, cl
    r9 = t64;

    // 0x141f2bac3: xor r9, r8
    r9 = t65;

    // 0x141f2bac6: imul r9, rsi
    r9 = t66;

    // 0x141f2baca: xor r9, rax
    r9 = t67;

    // 0x141f2bad7: xor rcx, r9
    rcx = t68;

    // 0x141f2badc: or rcx, rdi
    rcx = t69;

    // 0x141f2badf: sete sil
    rsi = t70;

    // 0x141f2baed: mov r8, r14
    r8 = v3202;

    // 0x141f2baf0: xor r8, rdi
    r8 = t71;

    // 0x141f2baf3: imul r8, rdi
    r8 = t72;

    // 0x141f2baf7: mov rcx, r8
    rcx = v3693;

    // 0x141f2bafa: shr rcx, 0x3c
    rcx = t73;

    // 0x141f2bafe: mov r9, r8
    r9 = v3693;

    // 0x141f2bb01: shr r9, 0x20
    r9 = t74;

    // 0x141f2bb05: shr r9, cl
    r9 = t75;

    // 0x141f2bb08: xor r9, r8
    r9 = t76;

    // 0x141f2bb0b: imul r9, rdi
    r9 = t77;

    // 0x141f2bb0f: xor r9, rax
    r9 = t78;

    // 0x141f2bb22: sete r11b
    r11 = t79;

    // 0x141f2bb26: and r11d, esi
    r11 = t80;

    // 0x141f2bb33: mov rdi, rbx
    rdi = v3204;

    // 0x141f2bb36: mov r8, rbx
    r8 = v3204;

    // 0x141f2bb39: xor r8, rsi
    r8 = v3767;

    // 0x141f2bb40: mov rcx, r8
    rcx = v3780;

    // 0x141f2bb47: mov rax, r8
    rax = v3780;

    // 0x141f2bb4e: shr rax, cl
    rax = v3795;

    // 0x141f2bb51: imul r11, rdx
    r11 = t81;

    // 0x141f2bb5c: mov rdx, rbx
    rdx = v3204;

    // 0x141f2bb69: xor rdx, rsi
    rdx = v3826;

    // 0x141f2bb70: mov rcx, rdx
    rcx = v3835;

    // 0x141f2bb77: mov r8, rdx
    r8 = v3835;

    // 0x141f2bb98: mov r8, rbx
    r8 = v3204;

    // 0x141f2bba5: xor r8, r9
    r8 = v3893;

    // 0x141f2bbac: mov rcx, r8
    rcx = v3902;

    // 0x141f2bbb3: mov rsi, r8
    rsi = v3902;

    // 0x141f2bbc7: mov r8, rbx
    r8 = v3204;

    // 0x141f2bbd8: xor r8, r9
    r8 = v3962;

    // 0x141f2bbdf: mov rcx, r8
    rcx = v3971;

    // 0x141f2bbe6: mov r10, r8
    r10 = v3971;

    // 0x141f2bc27: mov r9, rbx
    r9 = v4052;

    // 0x141f2bc2a: sub r9, r11
    r9 = t82;

    // 0x141f2bc2d: imul r9, r10
    r9 = v4056;

    // 0x141f2bc3b: mov rdx, rdi
    rdx = v3769;

    // 0x141f2bc48: xor rdx, rdi
    rdx = v4086;

    // 0x141f2bc4f: mov rcx, rdx
    rcx = v4095;

    // 0x141f2bc56: mov rsi, rdx
    rsi = v4095;

    // 0x141f2bc77: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3001;

    // 0x141f2bc81: sub rsi, r11
    rsi = t83;

    // 0x141f2bc84: sub rsi, r9
    rsi = t84;

    // 0x141f2bc91: add rdx, rsi
    rdx = t85;

    // 0x141f2bc94: add r11, rcx
    r11 = t86;

    // 0x141f2bc97: add r11, r9
    r11 = t87;

    // 0x141f2bca4: add rcx, r11
    rcx = t88;

    // 0x141f2bcab: add rcx, rdx
    rcx = v4213;

    // 0x141f2bcae: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3068;

    // 0x141f2bcb2: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3260;

    // 0x141f2bcb6: sub rdi, rsi
    rdi = t89;

    // 0x141f2bcb9: imul rdi, r10
    rdi = v4237;

    // 0x141f2bcc7: imul rdx, rsi
    rdx = t90;

    // 0x141f2bccb: add rsi, rdi
    rsi = t91;

    // 0x141f2bcce: sub rdx, rdi
    rdx = t92;

    // 0x141f2bcd5: add rdx, rsi
    rdx = v4255;

    // 0x141f2bce9: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3088;

    // 0x141f2bced: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3316;

    // 0x141f2bcf1: sub rsi, rdi
    rsi = v4316;

    // 0x141f2bcfa: or rdx, r8
    rdx = v4124;

    // 0x141f2bd01: add rsi, rdi
    rsi = v4318;

    // 0x141f2bd09: mov r9, qword ptr [rbp - 0x28]
    r9 = v3299;

    // 0x141f2bd0d: sub r9, r14
    r9 = t93;

    // 0x141f2bd10: imul r9, r10
    r9 = v4369;

    // 0x141f2bd1e: imul rsi, r14
    rsi = t94;

    // 0x141f2bd22: sub rsi, r9
    rsi = t95;

    // 0x141f2bd29: add rsi, r9
    rsi = v4377;

    // 0x141f2bd2c: add rsi, r14
    rsi = t96;

    // 0x141f2bd3e: imul rbx, r10
    rbx = v4426;

    // 0x141f2bd4f: mov r14, qword ptr [rbp - 0x48]
    r14 = v3206;

    // 0x141f2bd53: mov r15, qword ptr [rbp - 0x30]
    r15 = v3286;

    // 0x141f2bd57: sub r14, r15
    r14 = t97;

    // 0x141f2bd64: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3219;

    // 0x141f2bd7a: mov r11, qword ptr [rbp - 0x58]
    r11 = v3245;

    // 0x141f2bd8a: or r8, r10
    r8 = v4045;

    // 0x141f2bd8d: imul r8, r14
    r8 = v4452;

    // 0x141f2bd91: add r8, r15
    r8 = t98;

    // 0x141f2bd9c: add rsi, rbx
    rsi = v4462;

    // 0x141f2bdaa: mov r8, qword ptr [rbp - 0x70]
    r8 = v3232;

    // 0x141f2bdae: sub r8, rsi
    r8 = v4539;

    // 0x141f2bdb5: add r8, rsi
    r8 = v4537;

    // 0x141f2bdc0: add r9, r11
    r9 = v4474;

    // 0x141f2bdd9: mov r9, qword ptr [rbp - 0x78]
    r9 = v3273;

    // 0x141f2bddd: mov rsi, r9
    rsi = v4606;

    // 0x141f2bde0: and rsi, 0xffffffffffff0000
    rsi = t99;

    // 0x141f2bdeb: or r8, rsi
    r8 = t100;

    // 0x141f2bdee: sub r9, r8
    r9 = t101;

    // 0x141f2bdf5: add r9, r8
    r9 = v4619;

    // 0x141f2be12: imul rax, r10
    rax = v4668;

    // 0x141f2be1a: add rax, rdi
    rax = v4674;

    // 0x141f2be2a: add rdx, rcx
    rdx = t102;

    // 0x141f2be34: pop rbp
    rbp = v2057;

    // 0x1403dd5ce: mov rsp, r12
    rsp = v2673;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4275;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v4348;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v4407;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v4499;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v4518;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v4553;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v4572;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v4638;

    // 0x14038d2f8: pop rax
    rax = v4766;

    // 0x14038d313: pop rax
    rax = v5034;

    // 0x14038d3d5: pop rbx
    rbx = v4784;

    // 0x14038d3d6: pop rax
    rax = v5081;

    // 0x1400cfb50: mov rax, qword ptr [r12 + 0xb8]
    rax = v5143;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v5459;

    // 0x14038efcd: mov rsp, r12
    rsp = v5426;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t103;
    zmm0 = t104;
    zmm0 = t105;
    zmm0 = t106;
    zmm0 = t107;
    zmm0 = t108;
    zmm0 = t109;
    zmm0 = t110;

    // 0x14038f004: mov r12, rsp
    r12 = v5499;

    // 0x14213c89a: mov rsi, qword ptr [r12]
    rsi = v4734;

    // 0x14213c8a8: mov r9, qword ptr [r12 + 0x48]
    r9 = v4746;

    // 0x14213c8ad: mov r10, qword ptr [r12 + 0x80]
    r10 = v4754;

    // 0x14213c8c5: mov edi, dword ptr [r12 + 0xe0]
    rdi = t111;

    // 0x14213c8cd: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v4768;

    // 0x14213c8d5: mov r14, qword ptr [r12 + 0xf8]
    r14 = v4770;

    // 0x14213c8e5: mov r13, qword ptr [r12 + 0x148]
    r13 = v5156;

    // 0x14213c8ed: mov rbp, qword ptr [r12 + 0x150]
    rbp = v4786;

    // 0x14213c8f5: mov edx, dword ptr [r12 + 0x168]
    rdx = t112;

    // 0x14213c91d: mov r8, qword ptr [r11 + 0x28]
    r8 = v3258;

    // 0x14213c956: mov r11, r9
    r11 = v6647;

    // 0x14213c961: shl r8, 0x29
    r8 = t113;

    // 0x14213c965: or r8, rsi
    r8 = t114;

    // 0x14213c972: xor rsi, r8
    rsi = t115;

    // 0x14213c9eb: pop rbp
    rbp = v4776;

    // 0x14046c85d: mov rsp, r12
    rsp = v6472;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v6666;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v6700;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v6505;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v6518;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v6740;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v6753;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v6691;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v6782;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v4770;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v6531;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v6806;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v6700;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v6649;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v6873;

    // 0x14014ff7b: mov rax, rcx
    rax = v6867;

    // 0x14014ff88: mov r10, rsi
    r10 = v7001;

    // 0x14014ff8b: imul r10, r8
    r10 = t116;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7009;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t117;

    // 0x14014ff96: mov rcx, r10
    rcx = v7009;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t118;

    // 0x14014ff9d: shr rbx, cl
    rbx = t119;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v6923;

    // 0x14014ffa3: xor rbx, r10
    rbx = t120;

    // 0x14014ffa6: imul rbx, r8
    rbx = t121;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t122;

    // 0x14014ffb1: or rax, r9
    rax = v6897;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t123;

    // 0x14014ffc9: neg rcx
    rcx = t124;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t125;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t126;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t127;

    // 0x14014fff8: imul rdx, rbx
    rdx = t128;

    // 0x140150003: sub r9, rdx
    r9 = t129;

    // 0x140150006: mov rdx, rax
    rdx = v7065;

    // 0x140150009: call r9
    rsp = 0x7fff001fed78;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t130;
    *(uint8_t*)0x7fff001fee4e = t131;
    *(uint8_t*)0x7fff001fee4d = t132;
    *(uint8_t*)0x7fff001fee4c = t133;
    *(uint8_t*)0x7fff001fee4b = t134;
    *(uint8_t*)0x7fff001fee4a = t135;
    *(uint8_t*)0x7fff001fee49 = t136;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t137;
    *(uint8_t*)0x7fff001fee76 = t138;
    *(uint8_t*)0x7fff001fee75 = t139;
    *(uint8_t*)0x7fff001fee74 = t140;
    *(uint8_t*)0x7fff001fee73 = t141;
    *(uint8_t*)0x7fff001fee72 = t142;
    *(uint8_t*)0x7fff001fee71 = t143;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t144;
    *(uint8_t*)0x7fff001fee96 = t145;
    *(uint8_t*)0x7fff001fee95 = t146;
    *(uint8_t*)0x7fff001fee94 = t147;
    *(uint8_t*)0x7fff001fee93 = t148;
    *(uint8_t*)0x7fff001fee92 = t149;
    *(uint8_t*)0x7fff001fee91 = t150;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t151;
    *(uint8_t*)0x7fff001feece = t152;
    *(uint8_t*)0x7fff001feecd = t153;
    *(uint8_t*)0x7fff001feecc = t154;
    *(uint8_t*)0x7fff001feecb = t155;
    *(uint8_t*)0x7fff001feeca = t156;
    *(uint8_t*)0x7fff001feec9 = t157;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t158;
    *(uint8_t*)0x7fff001fee26 = t159;
    *(uint8_t*)0x7fff001fee25 = t160;
    *(uint8_t*)0x7fff001fee24 = t161;
    *(uint8_t*)0x7fff001fee23 = t162;
    *(uint8_t*)0x7fff001fee22 = t163;
    *(uint8_t*)0x7fff001fee21 = t164;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t165;
    *(uint8_t*)0x7fff001fef2e = t166;
    *(uint8_t*)0x7fff001fef2d = t167;
    *(uint8_t*)0x7fff001fef2c = t168;
    *(uint8_t*)0x7fff001fef2b = t169;
    *(uint8_t*)0x7fff001fef2a = t170;
    *(uint8_t*)0x7fff001fef29 = t171;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t172;
    *(uint8_t*)0x7fff001fef3e = t173;
    *(uint8_t*)0x7fff001fef3d = t174;
    *(uint8_t*)0x7fff001fef3c = t175;
    *(uint8_t*)0x7fff001fef3b = t176;
    *(uint8_t*)0x7fff001fef3a = t177;
    *(uint8_t*)0x7fff001fef39 = t178;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t179;
    *(uint8_t*)0x7fff001fef46 = t180;
    *(uint8_t*)0x7fff001fef45 = t181;
    *(uint8_t*)0x7fff001fef44 = t182;
    *(uint8_t*)0x7fff001fef43 = t183;
    *(uint8_t*)0x7fff001fef42 = t184;
    *(uint8_t*)0x7fff001fef41 = t185;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t186;
    *(uint8_t*)0x7fff001fef66 = t187;
    *(uint8_t*)0x7fff001fef65 = t188;
    *(uint8_t*)0x7fff001fef64 = t189;
    *(uint8_t*)0x7fff001fef63 = t190;
    *(uint8_t*)0x7fff001fef62 = t191;
    *(uint8_t*)0x7fff001fef61 = t192;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t193;
    *(uint8_t*)0x7fff001fef96 = t194;
    *(uint8_t*)0x7fff001fef95 = t195;
    *(uint8_t*)0x7fff001fef94 = t196;
    *(uint8_t*)0x7fff001fef93 = t197;
    *(uint8_t*)0x7fff001fef92 = t198;
    *(uint8_t*)0x7fff001fef91 = t199;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t200;
    *(uint8_t*)0x7fff001fef9e = t201;
    *(uint8_t*)0x7fff001fef9d = t202;
    *(uint8_t*)0x7fff001fef9c = t203;
    *(uint8_t*)0x7fff001fef9b = t204;
    *(uint8_t*)0x7fff001fef9a = t205;
    *(uint8_t*)0x7fff001fef99 = t206;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t207;
    *(uint8_t*)0x7fff001fefb6 = t208;
    *(uint8_t*)0x7fff001fefb5 = t209;
    *(uint8_t*)0x7fff001fefb4 = t210;
    *(uint8_t*)0x7fff001fefb3 = t211;
    *(uint8_t*)0x7fff001fefb2 = t212;
    *(uint8_t*)0x7fff001fefb1 = t213;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140416c3f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14145f284: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14145f292: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14145f2a7: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141f2b7f9: push rbp
    *(uint8_t*)0x7fff001fee37 = t186;
    *(uint8_t*)0x7fff001fee36 = t187;
    *(uint8_t*)0x7fff001fee35 = t188;
    *(uint8_t*)0x7fff001fee34 = t189;
    *(uint8_t*)0x7fff001fee33 = t190;
    *(uint8_t*)0x7fff001fee32 = t191;
    *(uint8_t*)0x7fff001fee31 = t192;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141f2b81b: cmp r13, rax
    *(bytes<0>*)<sym> = 0x33a52e55e6de90bb;

    // 0x141f2b82f: cmp r13, rax
    *(bytes<0>*)<sym> = 0x33a52e55e6de90bc;

    // 0x141f2b83b: lea eax, [rcx + 0x1c4]
    *(bytes<0>*)<sym> = t214;

    // 0x141f2b847: mov r8d, ecx
    *(bytes<0>*)<sym> = t215;

    // 0x141f2b84a: and r8d, esi
    *(bytes<0>*)<sym> = t216;

    // 0x141f2b84d: and eax, esi
    *(bytes<0>*)<sym> = t217;

    // 0x141f2b853: mov r9d, edx
    *(bytes<0>*)<sym> = t218;

    // 0x141f2b856: and r9d, esi
    *(bytes<0>*)<sym> = t219;

    // 0x141f2b859: cmp eax, r8d
    *(bytes<0>*)<sym> = t220;

    // 0x141f2b85c: mov r8d, edx
    *(bytes<0>*)<sym> = t218;

    // 0x141f2b85f: adc r8d, 0
    *(bytes<0>*)<sym> = t221;

    // 0x141f2b866: and r10d, esi
    *(bytes<0>*)<sym> = t222;

    // 0x141f2b874: cmp r10d, r9d
    *(bytes<0>*)<sym> = t223;

    // 0x141f2b877: mov r9d, edi
    *(bytes<0>*)<sym> = t224;

    // 0x141f2b884: lea r8d, [rcx + r10]
    *(bytes<0>*)<sym> = t225;

    // 0x141f2b888: movzx r14d, r9b
    *(bytes<0>*)<sym> = t226;
    *(bytes<0>*)<sym> = t227;

    // 0x141f2b8ab: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0xae;
    *(uint8_t*)0x7fff001fedf6 = 0x7;
    *(uint8_t*)0x7fff001fedf5 = 0x87;
    *(uint8_t*)0x7fff001fedf4 = 0xdc;
    *(uint8_t*)0x7fff001fedf3 = 0x59;
    *(uint8_t*)0x7fff001fedf2 = 0x30;
    *(uint8_t*)0x7fff001fedf1 = 0x89;
    *(uint64_t*)0x7fff001fedf0 = v3001;

    // 0x141f2b8b3: and r8d, esi
    *(bytes<0>*)<sym> = t228;

    // 0x141f2b8b8: cmp r8d, r10d
    *(bytes<0>*)<sym> = t229;

    // 0x141f2b8bf: add edx, esi
    *(bytes<0>*)<sym> = t230;

    // 0x141f2b8d0: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t231;
    *(uint8_t*)0x7fff001fedfe = t232;
    *(uint8_t*)0x7fff001fedfd = t233;
    *(uint8_t*)0x7fff001fedfc = t234;
    *(uint8_t*)0x7fff001fedfb = t235;
    *(uint8_t*)0x7fff001fedfa = t236;
    *(uint8_t*)0x7fff001fedf9 = t237;
    *(uint64_t*)0x7fff001fedf8 = v3068;

    // 0x141f2b8d4: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t238;

    // 0x141f2b8df: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t239;
    *(uint8_t*)0x7fff001fedd6 = t240;
    *(uint8_t*)0x7fff001fedd5 = t241;
    *(uint8_t*)0x7fff001fedd4 = t242;
    *(uint8_t*)0x7fff001fedd3 = t243;
    *(uint8_t*)0x7fff001fedd2 = t244;
    *(uint8_t*)0x7fff001fedd1 = t245;
    *(uint64_t*)0x7fff001fedd0 = v3088;

    // 0x141f2b8f4: movzx esi, sil
    *(bytes<0>*)<sym> = t246;
    *(bytes<0>*)<sym> = t247;

    // 0x141f2b92d: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3189;

    // 0x141f2b949: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t248;
    *(uint8_t*)0x7fff001fedee = t249;
    *(uint8_t*)0x7fff001feded = t250;
    *(uint8_t*)0x7fff001fedec = t251;
    *(uint8_t*)0x7fff001fedeb = t252;
    *(uint8_t*)0x7fff001fedea = t253;
    *(uint8_t*)0x7fff001fede9 = t254;
    *(uint64_t*)0x7fff001fede8 = v3206;

    // 0x141f2b955: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3219;

    // 0x141f2b961: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t255;
    *(uint8_t*)0x7fff001fedc6 = t256;
    *(uint8_t*)0x7fff001fedc5 = t257;
    *(uint8_t*)0x7fff001fedc4 = t258;
    *(uint8_t*)0x7fff001fedc3 = t259;
    *(uint8_t*)0x7fff001fedc2 = t260;
    *(uint8_t*)0x7fff001fedc1 = t261;
    *(uint64_t*)0x7fff001fedc0 = v3232;

    // 0x141f2b96d: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3245;

    // 0x141f2b981: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t262;
    *(uint8_t*)0x7fff001fee1e = t263;
    *(uint8_t*)0x7fff001fee1d = t264;
    *(uint8_t*)0x7fff001fee1c = t265;
    *(uint8_t*)0x7fff001fee1b = t266;
    *(uint8_t*)0x7fff001fee1a = t267;
    *(uint8_t*)0x7fff001fee19 = t268;
    *(uint64_t*)0x7fff001fee18 = v3260;

    // 0x141f2b98d: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t269;
    *(uint8_t*)0x7fff001fedbe = t270;
    *(uint8_t*)0x7fff001fedbd = t271;
    *(uint8_t*)0x7fff001fedbc = t272;
    *(uint8_t*)0x7fff001fedbb = t273;
    *(uint8_t*)0x7fff001fedba = t274;
    *(uint8_t*)0x7fff001fedb9 = t275;
    *(uint64_t*)0x7fff001fedb8 = v3273;

    // 0x141f2b999: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x59;
    *(uint8_t*)0x7fff001fee06 = 0xac;
    *(uint8_t*)0x7fff001fee05 = 0x2d;
    *(uint8_t*)0x7fff001fee04 = 0x16;
    *(uint8_t*)0x7fff001fee03 = 0xbd;
    *(uint8_t*)0x7fff001fee02 = 0xff;
    *(uint8_t*)0x7fff001fee01 = 0x55;
    *(uint64_t*)0x7fff001fee00 = v3286;

    // 0x141f2b9a0: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3299;

    // 0x141f2b9ac: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3316;

    // 0x141f2b9b4: mov qword ptr [rdi + rcx], rsi
    *(uint8_t*)0x7fff001ff027 = t276;
    *(uint8_t*)0x7fff001ff026 = t277;
    *(uint8_t*)0x7fff001ff025 = t278;
    *(uint8_t*)0x7fff001ff024 = t279;
    *(uint8_t*)0x7fff001ff023 = t280;
    *(uint8_t*)0x7fff001ff022 = t281;
    *(uint8_t*)0x7fff001ff021 = t282;
    *(uint64_t*)0x7fff001ff020 = v3258;

    // 0x141f2b9f6: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xec;
    *(uint64_t*)0x7fff001ff008 = v3390;

    // 0x141f2bb1f: cmp r9, rax
    *(bytes<0>*)<sym> = t283;

    // 0x141f2bb26: and r11d, esi
    *(bytes<0>*)<sym> = t284;

    // 0x141f2bbca: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3204;

    // 0x141f2bcd8: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t285;
    *(uint8_t*)0x7fff001fee46 = t286;
    *(uint8_t*)0x7fff001fee45 = t287;
    *(uint8_t*)0x7fff001fee44 = t288;
    *(uint8_t*)0x7fff001fee43 = t289;
    *(uint8_t*)0x7fff001fee42 = t290;
    *(uint8_t*)0x7fff001fee41 = t291;
    *(uint64_t*)0x7fff001fee40 = v4225;

    // 0x141f2bcdc: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t292;
    *(uint8_t*)0x7fff001fee4e = t293;
    *(uint8_t*)0x7fff001fee4d = t294;
    *(uint8_t*)0x7fff001fee4c = t295;
    *(uint8_t*)0x7fff001fee4b = t296;
    *(uint8_t*)0x7fff001fee4a = t297;
    *(uint8_t*)0x7fff001fee49 = t298;
    *(uint64_t*)0x7fff001fee48 = v4275;

    // 0x141f2bd04: mov qword ptr [r12 + 0x30], rsi
    *(uint64_t*)0x7fff001fee70 = v4348;

    // 0x141f2bd2f: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t299;
    *(uint8_t*)0x7fff001fef2e = t300;
    *(uint8_t*)0x7fff001fef2d = t301;
    *(uint8_t*)0x7fff001fef2c = t302;
    *(uint8_t*)0x7fff001fef2b = t303;
    *(uint8_t*)0x7fff001fef2a = t304;
    *(uint8_t*)0x7fff001fef29 = t305;
    *(uint64_t*)0x7fff001fef28 = v4407;

    // 0x141f2bd94: mov qword ptr [r12 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t306;
    *(uint8_t*)0x7fff001fef46 = t307;
    *(uint8_t*)0x7fff001fef45 = t308;
    *(uint8_t*)0x7fff001fef44 = t309;
    *(uint8_t*)0x7fff001fef43 = t310;
    *(uint8_t*)0x7fff001fef42 = t311;
    *(uint8_t*)0x7fff001fef41 = t312;
    *(uint64_t*)0x7fff001fef40 = v4499;

    // 0x141f2bd9f: mov qword ptr [r12 + 0x108], rsi
    *(uint64_t*)0x7fff001fef48 = v4518;

    // 0x141f2bdb8: mov qword ptr [r12 + 0x120], r8
    *(uint64_t*)0x7fff001fef60 = v4553;

    // 0x141f2bdc3: mov qword ptr [r12 + 0x128], r9
    *(uint64_t*)0x7fff001fef68 = v4572;

    // 0x141f2bdf8: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t313;
    *(uint8_t*)0x7fff001fefb6 = t314;
    *(uint8_t*)0x7fff001fefb5 = t315;
    *(uint8_t*)0x7fff001fefb4 = t316;
    *(uint8_t*)0x7fff001fefb3 = t317;
    *(uint8_t*)0x7fff001fefb2 = t318;
    *(uint8_t*)0x7fff001fefb1 = t319;
    *(uint64_t*)0x7fff001fefb0 = v4638;

    // 0x141f2be00: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v4161;

    // 0x1403dd5de: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xd5;
    *(uint64_t*)0x7fff001feff8 = 0x1403dd5e2;

    // 0x1403ad761: call 0x14038d2b0
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x40;
    *(uint8_t*)0x7fff001fee32 = 0x3a;
    *(uint8_t*)0x7fff001fee31 = 0xd7;
    *(uint64_t*)0x7fff001fee30 = 0x1403ad766;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t320;
    *(uint8_t*)0x7fff001fee3e = t321;
    *(uint8_t*)0x7fff001fee3d = t322;
    *(uint8_t*)0x7fff001fee3c = t323;
    *(uint8_t*)0x7fff001fee3b = t324;
    *(uint8_t*)0x7fff001fee3a = t325;
    *(uint8_t*)0x7fff001fee39 = t326;
    *(uint64_t*)0x7fff001fee38 = v4734;

    // 0x14038d2b5: movups xmmword ptr [rsp + 0x10], xmm2
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038d2ba: movups xmmword ptr [rsp + 0x20], xmm12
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

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v4740;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v4744;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t327;
    *(uint8_t*)0x7fff001fee86 = t328;
    *(uint8_t*)0x7fff001fee85 = t329;
    *(uint8_t*)0x7fff001fee84 = t330;
    *(uint8_t*)0x7fff001fee83 = t331;
    *(uint8_t*)0x7fff001fee82 = t332;
    *(uint8_t*)0x7fff001fee81 = t333;
    *(uint64_t*)0x7fff001fee80 = v4746;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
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

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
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

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t334;
    *(uint8_t*)0x7fff001feebe = t335;
    *(uint8_t*)0x7fff001feebd = t336;
    *(uint8_t*)0x7fff001feebc = t337;
    *(uint8_t*)0x7fff001feebb = t338;
    *(uint8_t*)0x7fff001feeba = t339;
    *(uint8_t*)0x7fff001feeb9 = t340;
    *(uint64_t*)0x7fff001feeb8 = v4754;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v4766;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v5020;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v5034;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x7f;
    *(uint8_t*)0x7fff001feedc = 0xff;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x1f;
    *(uint8_t*)0x7fff001feed9 = 0xef;
    *(uint64_t*)0x7fff001feed8 = v5068;

    // 0x14038d314: movups xmmword ptr [rsp + 0xb0], xmm7
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038d31c: call 0x14038d3bb
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x38;
    *(uint8_t*)0x7fff001fee29 = 0xd3;
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5081;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t341;
    *(uint8_t*)0x7fff001fee1e = t342;
    *(uint8_t*)0x7fff001fee1d = t343;
    *(uint8_t*)0x7fff001fee1c = t344;
    *(uint8_t*)0x7fff001fee1b = t345;
    *(uint8_t*)0x7fff001fee1a = t346;
    *(uint8_t*)0x7fff001fee19 = t347;
    *(uint64_t*)0x7fff001fee18 = v4784;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x1;
    *(uint8_t*)0x7fff001feef3 = 0x40;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x3d;
    *(uint64_t*)0x7fff001feef0 = v5143;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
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

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t348;
    *(uint8_t*)0x7fff001fef1e = t349;
    *(uint8_t*)0x7fff001fef1d = t350;
    *(uint8_t*)0x7fff001fef1c = t351;
    *(uint8_t*)0x7fff001fef1b = t352;
    *(uint8_t*)0x7fff001fef1a = t353;
    *(uint8_t*)0x7fff001fef19 = t354;
    *(uint64_t*)0x7fff001fef18 = v4764;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v5159;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t355;
    *(uint8_t*)0x7fff001fef2e = t356;
    *(uint8_t*)0x7fff001fef2d = t357;
    *(uint8_t*)0x7fff001fef2c = t358;
    *(uint8_t*)0x7fff001fef2b = t359;
    *(uint8_t*)0x7fff001fef2a = t360;
    *(uint8_t*)0x7fff001fef29 = t361;
    *(uint64_t*)0x7fff001fef28 = v4768;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t362;
    *(uint8_t*)0x7fff001fef36 = t363;
    *(uint8_t*)0x7fff001fef35 = t364;
    *(uint8_t*)0x7fff001fef34 = t365;
    *(uint8_t*)0x7fff001fef33 = t366;
    *(uint8_t*)0x7fff001fef32 = t367;
    *(uint8_t*)0x7fff001fef31 = t368;
    *(uint64_t*)0x7fff001fef30 = v4770;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v4772;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = v4776;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v4778;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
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
    *(uint8_t*)0x7fff001fef87 = t369;
    *(uint8_t*)0x7fff001fef86 = t370;
    *(uint8_t*)0x7fff001fef85 = t371;
    *(uint8_t*)0x7fff001fef84 = t372;
    *(uint8_t*)0x7fff001fef83 = t373;
    *(uint8_t*)0x7fff001fef82 = t374;
    *(uint8_t*)0x7fff001fef81 = t375;
    *(uint64_t*)0x7fff001fef80 = v5156;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t376;
    *(uint8_t*)0x7fff001fef8e = t377;
    *(uint8_t*)0x7fff001fef8d = t378;
    *(uint8_t*)0x7fff001fef8c = t379;
    *(uint8_t*)0x7fff001fef8b = t380;
    *(uint8_t*)0x7fff001fef8a = t381;
    *(uint8_t*)0x7fff001fef89 = t382;
    *(uint64_t*)0x7fff001fef88 = v4786;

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
    *(uint8_t*)0x7fff001fefa7 = t383;
    *(uint8_t*)0x7fff001fefa6 = t384;
    *(uint8_t*)0x7fff001fefa5 = t385;
    *(uint8_t*)0x7fff001fefa4 = t386;
    *(uint8_t*)0x7fff001fefa3 = t387;
    *(uint8_t*)0x7fff001fefa2 = t388;
    *(uint8_t*)0x7fff001fefa1 = t389;
    *(uint64_t*)0x7fff001fefa0 = v4790;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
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

    // 0x1400cfb6b: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v5459;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v5481;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t390;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec1f = v4847;
    *(uint8_t*)0x7fff001fec1e = v4848;
    *(uint8_t*)0x7fff001fec1d = v4849;
    *(uint8_t*)0x7fff001fec1c = v4850;
    *(uint8_t*)0x7fff001fec1b = v4851;
    *(uint8_t*)0x7fff001fec1a = v4852;
    *(uint8_t*)0x7fff001fec19 = v4853;
    *(uint8_t*)0x7fff001fec18 = v4854;
    *(uint8_t*)0x7fff001fec17 = v4828;
    *(uint8_t*)0x7fff001fec16 = v4829;
    *(uint8_t*)0x7fff001fec15 = v4830;
    *(uint8_t*)0x7fff001fec14 = v4831;
    *(uint8_t*)0x7fff001fec13 = v4832;
    *(uint8_t*)0x7fff001fec12 = v4833;
    *(uint8_t*)0x7fff001fec11 = v4834;
    *(uint128_t*)0x7fff001fec10 = v5514;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint8_t*)0x7fff001fec28 = 0x0;
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint128_t*)0x7fff001fec20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint128_t*)0x7fff001fec30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint128_t*)0x7fff001fec40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t391;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec5f = v4918;
    *(uint8_t*)0x7fff001fec5e = v4919;
    *(uint8_t*)0x7fff001fec5d = v4920;
    *(uint8_t*)0x7fff001fec5c = v4921;
    *(uint8_t*)0x7fff001fec5b = v4922;
    *(uint8_t*)0x7fff001fec5a = v4923;
    *(uint8_t*)0x7fff001fec59 = v4924;
    *(uint8_t*)0x7fff001fec57 = v4907;
    *(uint8_t*)0x7fff001fec56 = v4908;
    *(uint8_t*)0x7fff001fec55 = v4909;
    *(uint8_t*)0x7fff001fec54 = v4910;
    *(uint8_t*)0x7fff001fec53 = v4911;
    *(uint8_t*)0x7fff001fec52 = v4912;
    *(uint8_t*)0x7fff001fec51 = v4913;
    *(uint128_t*)0x7fff001fec50 = v5667;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint128_t*)0x7fff001fec60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint128_t*)0x7fff001fec70 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t392;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec9f = v5024;
    *(uint8_t*)0x7fff001fec9e = v5025;
    *(uint8_t*)0x7fff001fec9d = v5026;
    *(uint8_t*)0x7fff001fec9c = v5027;
    *(uint8_t*)0x7fff001fec9b = v5028;
    *(uint8_t*)0x7fff001fec9a = v5029;
    *(uint8_t*)0x7fff001fec99 = v5030;
    *(uint8_t*)0x7fff001fec98 = v5031;
    *(uint8_t*)0x7fff001fec97 = v4986;
    *(uint8_t*)0x7fff001fec96 = v4987;
    *(uint8_t*)0x7fff001fec95 = v4988;
    *(uint8_t*)0x7fff001fec94 = v4989;
    *(uint8_t*)0x7fff001fec93 = v4990;
    *(uint8_t*)0x7fff001fec92 = v4991;
    *(uint8_t*)0x7fff001fec91 = v4992;
    *(uint128_t*)0x7fff001fec90 = v5820;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xef;
    *(uint128_t*)0x7fff001fecb0 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x3d;
    *(uint8_t*)0x7fff001fecc8 = 0xc3;
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t393;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecff = v5214;
    *(uint8_t*)0x7fff001fecfe = v5215;
    *(uint8_t*)0x7fff001fecfd = v5216;
    *(uint8_t*)0x7fff001fecfc = v5217;
    *(uint8_t*)0x7fff001fecfb = v5218;
    *(uint8_t*)0x7fff001fecfa = v5219;
    *(uint8_t*)0x7fff001fecf9 = v5220;
    *(uint8_t*)0x7fff001fecf7 = v5203;
    *(uint8_t*)0x7fff001fecf6 = v5204;
    *(uint8_t*)0x7fff001fecf5 = v5205;
    *(uint8_t*)0x7fff001fecf4 = v5206;
    *(uint8_t*)0x7fff001fecf3 = v5207;
    *(uint8_t*)0x7fff001fecf2 = v5208;
    *(uint8_t*)0x7fff001fecf1 = v5209;
    *(uint128_t*)0x7fff001fecf0 = v6049;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t394;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed0f = v5236;
    *(uint8_t*)0x7fff001fed0e = v5237;
    *(uint8_t*)0x7fff001fed0d = v5238;
    *(uint8_t*)0x7fff001fed0c = v5239;
    *(uint8_t*)0x7fff001fed0b = v5240;
    *(uint8_t*)0x7fff001fed0a = v5241;
    *(uint8_t*)0x7fff001fed09 = v5242;
    *(uint8_t*)0x7fff001fed08 = v5243;
    *(uint8_t*)0x7fff001fed07 = v5225;
    *(uint8_t*)0x7fff001fed06 = v5226;
    *(uint8_t*)0x7fff001fed05 = v5227;
    *(uint8_t*)0x7fff001fed04 = v5228;
    *(uint8_t*)0x7fff001fed03 = v5229;
    *(uint8_t*)0x7fff001fed02 = v5230;
    *(uint8_t*)0x7fff001fed01 = v5231;
    *(uint128_t*)0x7fff001fed00 = v6088;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t395;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = v5337;
    *(uint8_t*)0x7fff001fed5e = v5338;
    *(uint8_t*)0x7fff001fed5d = v5339;
    *(uint8_t*)0x7fff001fed5c = v5340;
    *(uint8_t*)0x7fff001fed5b = v5341;
    *(uint8_t*)0x7fff001fed5a = v5342;
    *(uint8_t*)0x7fff001fed59 = v5343;
    *(uint8_t*)0x7fff001fed57 = v5318;
    *(uint8_t*)0x7fff001fed56 = v5319;
    *(uint8_t*)0x7fff001fed55 = v5320;
    *(uint8_t*)0x7fff001fed54 = v5321;
    *(uint8_t*)0x7fff001fed53 = v5322;
    *(uint8_t*)0x7fff001fed52 = v5323;
    *(uint8_t*)0x7fff001fed51 = v5324;
    *(uint128_t*)0x7fff001fed50 = v6279;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t396;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = v5367;
    *(uint8_t*)0x7fff001fed6e = v5368;
    *(uint8_t*)0x7fff001fed6d = v5369;
    *(uint8_t*)0x7fff001fed6c = v5370;
    *(uint8_t*)0x7fff001fed6b = v5371;
    *(uint8_t*)0x7fff001fed6a = v5372;
    *(uint8_t*)0x7fff001fed69 = v5373;
    *(uint8_t*)0x7fff001fed68 = v5374;
    *(uint8_t*)0x7fff001fed67 = v5348;
    *(uint8_t*)0x7fff001fed66 = v5349;
    *(uint8_t*)0x7fff001fed65 = v5350;
    *(uint8_t*)0x7fff001fed64 = v5351;
    *(uint8_t*)0x7fff001fed63 = v5352;
    *(uint8_t*)0x7fff001fed62 = v5353;
    *(uint8_t*)0x7fff001fed61 = v5354;
    *(uint128_t*)0x7fff001fed60 = v6318;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t397;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v5378;
    *(uint8_t*)0x7fff001fed7e = v5379;
    *(uint8_t*)0x7fff001fed7d = v5380;
    *(uint8_t*)0x7fff001fed7c = v5381;
    *(uint8_t*)0x7fff001fed7b = v5382;
    *(uint8_t*)0x7fff001fed7a = v5383;
    *(uint8_t*)0x7fff001fed79 = v5384;
    *(uint8_t*)0x7fff001fed77 = v5359;
    *(uint8_t*)0x7fff001fed76 = v5360;
    *(uint8_t*)0x7fff001fed75 = v5361;
    *(uint8_t*)0x7fff001fed74 = v5362;
    *(uint8_t*)0x7fff001fed73 = v5363;
    *(uint8_t*)0x7fff001fed72 = v5364;
    *(uint8_t*)0x7fff001fed71 = v5365;
    *(uint128_t*)0x7fff001fed70 = v6357;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x0;
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14213c899: push rbp
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v4776;

    // 0x14213c8c5: mov edi, dword ptr [r12 + 0xe0]
    *(bytes<0>*)<sym> = t398;

    // 0x14213c8f5: mov edx, dword ptr [r12 + 0x168]
    *(bytes<0>*)<sym> = t399;

    // 0x14213c8fd: mov qword ptr [r11 - 8], r14
    *(uint8_t*)0x7fff001feff7 = t400;
    *(uint8_t*)0x7fff001feff6 = t401;
    *(uint8_t*)0x7fff001feff5 = t402;
    *(uint8_t*)0x7fff001feff4 = t403;
    *(uint8_t*)0x7fff001feff3 = t404;
    *(uint8_t*)0x7fff001feff2 = t405;
    *(uint8_t*)0x7fff001feff1 = t406;
    *(uint64_t*)0x7fff001feff0 = v6522;

    // 0x14213c901: mov qword ptr [r11 - 0x10], r9
    *(uint8_t*)0x7fff001fefef = t407;
    *(uint8_t*)0x7fff001fefee = t408;
    *(uint8_t*)0x7fff001fefed = t409;
    *(uint8_t*)0x7fff001fefec = t410;
    *(uint8_t*)0x7fff001fefeb = t411;
    *(uint8_t*)0x7fff001fefea = t412;
    *(uint8_t*)0x7fff001fefe9 = t413;
    *(uint64_t*)0x7fff001fefe8 = v6509;

    // 0x14213c905: mov qword ptr [r11 - 0x18], rbx
    *(uint8_t*)0x7fff001fefe7 = t414;
    *(uint8_t*)0x7fff001fefe6 = t415;
    *(uint8_t*)0x7fff001fefe5 = t416;
    *(uint8_t*)0x7fff001fefe4 = t417;
    *(uint8_t*)0x7fff001fefe3 = t418;
    *(uint8_t*)0x7fff001fefe2 = t419;
    *(uint8_t*)0x7fff001fefe1 = t420;
    *(uint64_t*)0x7fff001fefe0 = v6520;

    // 0x14213c909: mov qword ptr [r11 - 0x20], r8
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6507;

    // 0x14213c90d: mov qword ptr [r11 - 0x28], r10
    *(uint8_t*)0x7fff001fefd7 = t421;
    *(uint8_t*)0x7fff001fefd6 = t422;
    *(uint8_t*)0x7fff001fefd5 = t423;
    *(uint8_t*)0x7fff001fefd4 = t424;
    *(uint8_t*)0x7fff001fefd3 = t425;
    *(uint8_t*)0x7fff001fefd2 = t426;
    *(uint8_t*)0x7fff001fefd1 = t427;
    *(uint64_t*)0x7fff001fefd0 = v6511;

    // 0x14213c911: mov qword ptr [r11 - 0x30], rbp
    *(uint8_t*)0x7fff001fefcf = t428;
    *(uint8_t*)0x7fff001fefce = t429;
    *(uint8_t*)0x7fff001fefcd = t430;
    *(uint8_t*)0x7fff001fefcc = t431;
    *(uint8_t*)0x7fff001fefcb = t432;
    *(uint8_t*)0x7fff001fefca = t433;
    *(uint8_t*)0x7fff001fefc9 = t434;
    *(uint64_t*)0x7fff001fefc8 = v6528;

    // 0x14213c915: mov qword ptr [r11 - 0x38], r15
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v6524;

    // 0x14213c919: mov qword ptr [r11 - 0x40], r13
    *(uint8_t*)0x7fff001fefbf = t435;
    *(uint8_t*)0x7fff001fefbe = t436;
    *(uint8_t*)0x7fff001fefbd = t437;
    *(uint8_t*)0x7fff001fefbc = t438;
    *(uint8_t*)0x7fff001fefbb = t439;
    *(uint8_t*)0x7fff001fefba = t440;
    *(uint8_t*)0x7fff001fefb9 = t441;
    *(uint64_t*)0x7fff001fefb8 = v6526;

    // 0x14213c928: mov qword ptr [r11 - 0x180], 0xeacdd3d
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0xe;
    *(uint8_t*)0x7fff001fee7a = 0xac;
    *(uint8_t*)0x7fff001fee79 = 0xdd;
    *(uint64_t*)0x7fff001fee78 = 0xeacdd3d;

    // 0x14213c933: mov qword ptr [rax + 0x373f55], r9
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xee;
    *(uint64_t*)0x140377d18 = v6623;

    // 0x14213c94f: mov qword ptr [r11 - 0x220], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x14;
    *(uint8_t*)0x7fff001fedd9 = 0xff;
    *(uint64_t*)0x7fff001fedd8 = v6651;

    // 0x14213c95d: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v6666;

    // 0x14213c975: mov qword ptr [r12 + 0x28], rsi
    *(uint8_t*)0x7fff001fec3f = t442;
    *(uint8_t*)0x7fff001fec3e = t443;
    *(uint8_t*)0x7fff001fec3d = t444;
    *(uint8_t*)0x7fff001fec3c = t445;
    *(uint8_t*)0x7fff001fec3b = t446;
    *(uint8_t*)0x7fff001fec3a = t447;
    *(uint8_t*)0x7fff001fec39 = t448;
    *(uint64_t*)0x7fff001fec38 = v6700;

    // 0x14213c97a: mov qword ptr [r12 + 0x40], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v6505;

    // 0x14213c97f: mov qword ptr [r12 + 0x48], rdi
    *(uint8_t*)0x7fff001fec5f = t449;
    *(uint8_t*)0x7fff001fec5e = t450;
    *(uint8_t*)0x7fff001fec5d = t451;
    *(uint8_t*)0x7fff001fec5c = t452;
    *(uint8_t*)0x7fff001fec5b = t352;
    *(uint8_t*)0x7fff001fec5a = t353;
    *(uint8_t*)0x7fff001fec59 = t354;
    *(uint64_t*)0x7fff001fec58 = v6518;

    // 0x14213c98e: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0xff;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0xff;
    *(uint8_t*)0x7fff001fec92 = 0xff;
    *(uint8_t*)0x7fff001fec91 = 0xff;
    *(uint64_t*)0x7fff001fec90 = v6740;

    // 0x14213c999: mov qword ptr [r12 + 0xe0], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6753;

    // 0x14213c9a1: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fecff = t453;
    *(uint8_t*)0x7fff001fecfe = t454;
    *(uint8_t*)0x7fff001fecfd = t455;
    *(uint8_t*)0x7fff001fecfc = t456;
    *(uint8_t*)0x7fff001fecfb = t457;
    *(uint8_t*)0x7fff001fecfa = t458;
    *(uint8_t*)0x7fff001fecf9 = t459;
    *(uint64_t*)0x7fff001fecf8 = v6691;

    // 0x14213c9b3: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fed07 = 0xf5;
    *(uint8_t*)0x7fff001fed06 = 0x47;
    *(uint8_t*)0x7fff001fed05 = 0x9b;
    *(uint8_t*)0x7fff001fed04 = 0x64;
    *(uint8_t*)0x7fff001fed03 = 0x33;
    *(uint8_t*)0x7fff001fed02 = 0x36;
    *(uint8_t*)0x7fff001fed01 = 0x4e;
    *(uint64_t*)0x7fff001fed00 = v6782;

    // 0x14213c9bb: mov qword ptr [r12 + 0x118], rdx
    *(uint8_t*)0x7fff001fed2f = t460;
    *(uint8_t*)0x7fff001fed2e = t461;
    *(uint8_t*)0x7fff001fed2d = t462;
    *(uint8_t*)0x7fff001fed2c = t463;
    *(uint8_t*)0x7fff001fed2b = t387;
    *(uint8_t*)0x7fff001fed2a = t388;
    *(uint8_t*)0x7fff001fed29 = t389;
    *(uint64_t*)0x7fff001fed28 = v6531;

    // 0x14213c9cd: mov qword ptr [r12 + 0x148], rcx
    *(uint8_t*)0x7fff001fed5f = 0x8b;
    *(uint8_t*)0x7fff001fed5e = 0x6e;
    *(uint8_t*)0x7fff001fed5d = 0x5b;
    *(uint8_t*)0x7fff001fed5c = 0xd;
    *(uint8_t*)0x7fff001fed5b = 0x2e;
    *(uint8_t*)0x7fff001fed5a = 0xbe;
    *(uint8_t*)0x7fff001fed59 = 0xe0;
    *(uint64_t*)0x7fff001fed58 = v6806;

    // 0x14213c9d5: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fed67 = t442;
    *(uint8_t*)0x7fff001fed66 = t443;
    *(uint8_t*)0x7fff001fed65 = t444;
    *(uint8_t*)0x7fff001fed64 = t445;
    *(uint8_t*)0x7fff001fed63 = t446;
    *(uint8_t*)0x7fff001fed62 = t447;
    *(uint8_t*)0x7fff001fed61 = t448;
    *(uint64_t*)0x7fff001fed60 = v6700;

    // 0x14213c9dd: mov qword ptr [r12 + 0x168], r10
    *(uint64_t*)0x7fff001fed78 = v6649;

    // 0x14046c860: call 0x14038d3d8
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x1;
    *(uint8_t*)0x7fff001fec0b = 0x40;
    *(uint8_t*)0x7fff001fec0a = 0x46;
    *(uint8_t*)0x7fff001fec09 = 0xc8;
    *(uint64_t*)0x7fff001fec08 = 0x14046c865;

    // 0x14046c86d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x46;
    *(uint8_t*)0x7fff001fedc9 = 0xc8;
    *(uint64_t*)0x7fff001fedc8 = 0x14046c871;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fedc7 = t464;
    *(uint8_t*)0x7fff001fedc6 = t465;
    *(uint8_t*)0x7fff001fedc5 = t466;
    *(uint8_t*)0x7fff001fedc4 = t467;
    *(uint8_t*)0x7fff001fedc3 = t352;
    *(uint8_t*)0x7fff001fedc2 = t353;
    *(uint8_t*)0x7fff001fedc1 = t354;
    *(uint64_t*)0x7fff001fedc0 = v6879;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0xff;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0xff;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xff;
    *(uint64_t*)0x7fff001fedb8 = v6887;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fedb7 = t468;
    *(uint8_t*)0x7fff001fedb6 = t469;
    *(uint8_t*)0x7fff001fedb5 = t470;
    *(uint8_t*)0x7fff001fedb4 = t471;
    *(uint8_t*)0x7fff001fedb3 = t472;
    *(uint8_t*)0x7fff001fedb2 = t473;
    *(uint8_t*)0x7fff001fedb1 = t474;
    *(uint64_t*)0x7fff001fedb0 = v6919;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fedaf = 0x8b;
    *(uint8_t*)0x7fff001fedae = 0x6e;
    *(uint8_t*)0x7fff001fedad = 0x5b;
    *(uint8_t*)0x7fff001fedac = 0xd;
    *(uint8_t*)0x7fff001fedab = 0x2e;
    *(uint8_t*)0x7fff001fedaa = 0xbe;
    *(uint8_t*)0x7fff001feda9 = 0xe0;
    *(uint64_t*)0x7fff001feda8 = v6917;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x15;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = 0x14015000c;

    // 0x2e49d38b8ea6d752: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
