# Devirtualized pseudocode — chain bdll_18039f17b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039f17b` |
| seed | `0x25b704a4a5800938` |
| insns_emulated | `2921` |
| expected_insns | `555` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x230affbc6fa3c27` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 595 |
| raw mem_writes | 5395 |
| stmts after lifting | 1566 |
| constant-only writes before fold | 839 |
| constant-only writes after fold  | 839 |
| byte-stores coalesced | 85 |
| stmts killed by DCE | 393 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.60 |

## Final register state (meta.final_regs)

```
   rax = 0x230affbc6fa2a8b
   rcx = 0x0
   rdx = 0x0
   r12 = 0x711b0375a63683c4
   r13 = 0x7b3b3f99836d0274
   rsp = 0x7fff001fef78
   rip = 0x230affbc6fa3c29
```

## CSE common sub-expressions

```
    t1 = (v2809 ^ v2807)
    t2 = (v2811 * v2807)
    t3 = (v2822 >> 0x3c)
    t4 = (v2831 >> 0x20)
    t5 = (v2833 >> (zext<64>(extract<7:0>(v2824)) & 0x3f))
    t6 = (v2840 ^ v2818)
    t7 = (v2856 ^ v2854)
    t8 = (v2858 * v2854)
    t9 = (v2869 >> 0x3c)
   t10 = (v2878 >> 0x20)
   t11 = (v2880 >> (zext<64>(extract<7:0>(v2871)) & 0x3f))
   t12 = (v2847 * v2807)
   t13 = (v2887 ^ v2865)
   t14 = (v2898 * v2854)
   t15 = (v2905 ^ v2894)
   t16 = (v2918 ^ v2916)
   t17 = (v2920 * v2916)
   t18 = (v2931 >> 0x3c)
   t19 = (v2940 >> 0x20)
   t20 = (v2942 >> (zext<64>(extract<7:0>(v2933)) & 0x3f))
   t21 = (v2956 + v2909)
   t22 = (v2949 ^ v2927)
   t23 = (v2966 * v2916)
   t24 = (v2973 ^ v2894)
   t25 = (v2984 ^ v2977)
   t26 = (v2995 ^ v2993)
   t27 = (v2997 * v2993)
   t28 = (v3008 >> 0x3c)
   t29 = (v3017 >> 0x20)
   t30 = (v3019 >> (zext<64>(extract<7:0>(v3010)) & 0x3f))
   t31 = (v3026 ^ v3004)
   t32 = (v3033 * v2993)
   t33 = (v3040 ^ v2894)
   t34 = (v3051 ^ v3044)
   t35 = (v3053 | v2986)
   t36 = concat(0x0, ((v3072 == 1) ? 0x1 : 0x0))
   t37 = (v3078 ^ v3076)
   t38 = (v3080 * v3076)
   t39 = (v3091 >> 0x3c)
   t40 = (v3100 >> 0x20)
   t41 = (v3102 >> (zext<64>(extract<7:0>(v3093)) & 0x3f))
   t42 = (v3109 ^ v3087)
   t43 = (v3116 * v3076)
   t44 = (v3123 ^ v2894)
   t45 = concat(0x0, ((v3151 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3155)
   t47 = (v2958 * v3156)
   t48 = (v3226 ^ v3224)
   t49 = (v3228 * v3224)
   t50 = (v3239 >> 0x3c)
   t51 = (v3248 >> 0x20)
   t52 = (v3250 >> (zext<64>(extract<7:0>(v3241)) & 0x3f))
   t53 = (v3257 ^ v3235)
   t54 = (v3273 ^ v3271)
   t55 = (v3275 * v3271)
   t56 = (v3286 >> 0x3c)
   t57 = (v3295 >> 0x20)
   t58 = (v3297 >> (zext<64>(extract<7:0>(v3288)) & 0x3f))
   t59 = (v3264 * v3224)
   t60 = (v3304 ^ v3282)
   t61 = (v3315 * v3271)
   t62 = (v3322 ^ v3311)
   t63 = (v3335 ^ v3333)
   t64 = (v3337 * v3333)
   t65 = (v3348 >> 0x3c)
   t66 = (v3357 >> 0x20)
   t67 = (v3359 >> (zext<64>(extract<7:0>(v3350)) & 0x3f))
   t68 = (v3373 ^ v3326)
   t69 = (v3366 ^ v3344)
   t70 = (v3395 * v3333)
   t71 = (v3402 ^ v3311)
   t72 = (v3413 ^ v3406)
   t73 = (v3437 ^ v3435)
   t74 = (v3439 * v3435)
   t75 = (v3450 >> 0x3c)
   t76 = (v3459 >> 0x20)
   t77 = (v3461 >> (zext<64>(extract<7:0>(v3452)) & 0x3f))
   t78 = (v3468 ^ v3446)
   t79 = (v3475 * v3435)
   t80 = (v3484 ^ v3311)
   t81 = (v3495 ^ v3488)
   t82 = (v3515 - v3163)
   t83 = (v3529 | v3382)
   t84 = (v3531 | v3497)
   t85 = concat(0x0, ((v3550 == 1) ? 0x1 : 0x0))
   t86 = (v2803 ^ v3556)
   t87 = (v3558 * v3556)
   t88 = (v3569 >> 0x3c)
   t89 = (v3578 >> 0x20)
   t90 = (v3580 >> (zext<64>(extract<7:0>(v3571)) & 0x3f))
   t91 = (v3587 ^ v3565)
   t92 = (v3612 * v3556)
   t93 = (v3619 ^ v3311)
   t94 = (v3623 - v3630)
   t95 = (v3646 + v3638)
   t96 = (v3696 ^ v3694)
   t97 = (v3698 * v3694)
   t98 = (v3709 >> 0x3c)
   t99 = (v3718 >> 0x20)
  t100 = (v3720 >> (zext<64>(extract<7:0>(v3711)) & 0x3f))
  t101 = (v3742 ^ v3744)
  t102 = (v3746 * v3744)
  t103 = (v3757 >> 0x3c)
  t104 = (v3766 >> 0x20)
  t105 = (v3768 >> (zext<64>(extract<7:0>(v3759)) & 0x3f))
  t106 = (v3727 ^ v3705)
  t107 = (v3782 * v3694)
  t108 = (v3775 ^ v3753)
  t109 = (v3793 * v3744)
  t110 = (v3789 ^ v3800)
  t111 = (v3811 ^ v3804)
  t112 = (v3822 ^ v3820)
  t113 = (v3824 * v3820)
  t114 = (v3835 >> 0x3c)
  t115 = (v3844 >> 0x20)
  t116 = (v3846 >> (zext<64>(extract<7:0>(v3837)) & 0x3f))
  t117 = (v3853 ^ v3831)
  t118 = (v3860 * v3820)
  t119 = (v3867 ^ v3800)
  t120 = (v3878 ^ v3871)
  t121 = (v3911 - v3734)
  t122 = (v3880 | v3813)
  t123 = concat(extract<63:8>(v3813), ((v3930 == 1) ? 0x1 : 0x0))
  t124 = (v3936 ^ v3934)
  t125 = (v3938 * v3934)
  t126 = (v3949 >> 0x3c)
  t127 = (v3958 >> 0x20)
  t128 = (v3960 >> (zext<64>(extract<7:0>(v3951)) & 0x3f))
  t129 = (v3967 ^ v3945)
  t130 = (v3974 * v3934)
  t131 = (v3981 ^ v3800)
  t132 = concat(0x0, ((v4014 == 1) ? 0x1 : 0x0))
  t133 = (v3690 ^ v4022)
  t134 = (v4024 * v4022)
  t135 = (v4035 >> 0x3c)
  t136 = (v4044 >> 0x20)
  t137 = (v4046 >> (zext<64>(extract<7:0>(v4037)) & 0x3f))
  t138 = (v4053 ^ v4031)
  t139 = (v4078 * v4022)
  t140 = (v4085 ^ v3800)
  t141 = (v4096 - v3734)
  t142 = (v4114 + v4106)
  t143 = (v4374 - v4366)
  t144 = (v4570 - v3734)
  t145 = (v4604 + v4596)
  t146 = (v4366 + v4616)
  t147 = (v4645 + v4637)
  t148 = (v4689 - v4682)
  t149 = (v4699 + v4691)
  t150 = (v4701 * v4773)
  t151 = (v4731 + v4780)
  t152 = (v4805 ^ v4813)
  t153 = (v4822 - v4815)
  t154 = (v4824 * v4773)
  t155 = (v4832 + v4815)
  t156 = (v4873 | v3375)
  t157 = (v4813 - v4886)
  t158 = (v4875 | v3415)
  t159 = concat(extract<63:8>(v4836), ((v4917 == 0) ? 0x1 : 0x0))
  t160 = concat(extract<63:8>(v4836), (((v4917 == 0) ? 0x1 : 0x0) | 0x1))
  t161 = concat(extract<63:8>(v4836), ((((v4917 == 0) ? 0x1 : 0x0) | 0x1) & 0x23))
  t162 = zext<?>(v4997)
  t163 = (v5007 * v4888)
  t164 = (v5014 + v4886)
  t165 = (v5193 + v4089)
  t166 = (v5341 + v4659)
  t167 = (v5401 * v5578)
  t168 = (v5584 >> 0x20)
  t169 = (v5593 >> 0x3c)
  t170 = (v5586 >> (zext<64>(extract<7:0>(v5595)) & 0x3f))
  t171 = (v5602 ^ v5580)
  t172 = (v5613 * v5578)
  t173 = (v5620 ^ v5567)
  t174 = (v5631 * v5624)
  t175 = -(v5633)
  t176 = (v5649 * v5624)
  t177 = -(v5651)
  t178 = (v5611 * v5624)
  t179 = -(v5673)
  t180 = (v5685 * v5624)
  t181 = (v5691 ^ v5567)
  t182 = (v5693 ^ v5687)
  t183 = (v5576 * v5624)
  t184 = (v5711 - v5707)
  t185 = extract<63:56>(v2059)
  t186 = extract<55:48>(v2059)
  t187 = extract<47:40>(v2059)
  t188 = extract<39:32>(v2059)
  t189 = extract<31:24>(v2059)
  t190 = extract<23:16>(v2059)
  t191 = extract<15:8>(v2059)
  t192 = extract<63:56>(v2050)
  t193 = extract<55:48>(v2050)
  t194 = extract<47:40>(v2050)
  t195 = extract<39:32>(v2050)
  t196 = extract<31:24>(v2050)
  t197 = extract<23:16>(v2050)
  t198 = extract<15:8>(v2050)
  t199 = extract<63:56>(v2056)
  t200 = extract<55:48>(v2056)
  t201 = extract<47:40>(v2056)
  t202 = extract<39:32>(v2056)
  t203 = extract<31:24>(v2056)
  t204 = extract<23:16>(v2056)
  t205 = extract<15:8>(v2056)
  t206 = extract<63:56>(v2048)
  t207 = extract<55:48>(v2048)
  t208 = extract<47:40>(v2048)
  t209 = extract<39:32>(v2048)
  t210 = extract<31:24>(v2048)
  t211 = extract<23:16>(v2048)
  t212 = extract<15:8>(v2048)
  t213 = extract<63:56>(v2049)
  t214 = extract<55:48>(v2049)
  t215 = extract<47:40>(v2049)
  t216 = extract<39:32>(v2049)
  t217 = extract<31:24>(v2049)
  t218 = extract<23:16>(v2049)
  t219 = extract<15:8>(v2049)
  t220 = extract<63:56>(v2055)
  t221 = extract<55:48>(v2055)
  t222 = extract<47:40>(v2055)
  t223 = extract<39:32>(v2055)
  t224 = extract<31:24>(v2055)
  t225 = extract<23:16>(v2055)
  t226 = extract<15:8>(v2055)
  t227 = extract<63:56>(v2054)
  t228 = extract<55:48>(v2054)
  t229 = extract<47:40>(v2054)
  t230 = extract<39:32>(v2054)
  t231 = extract<31:24>(v2054)
  t232 = extract<23:16>(v2054)
  t233 = extract<15:8>(v2054)
  t234 = extract<63:56>(v2051)
  t235 = extract<55:48>(v2051)
  t236 = extract<47:40>(v2051)
  t237 = extract<39:32>(v2051)
  t238 = extract<31:24>(v2051)
  t239 = extract<23:16>(v2051)
  t240 = extract<15:8>(v2051)
  t241 = extract<63:56>(v2247)
  t242 = extract<55:48>(v2247)
  t243 = extract<47:40>(v2247)
  t244 = extract<39:32>(v2247)
  t245 = extract<31:24>(v2247)
  t246 = extract<23:16>(v2247)
  t247 = extract<15:8>(v2247)
  t248 = extract<63:56>(v2058)
  t249 = extract<55:48>(v2058)
  t250 = extract<47:40>(v2058)
  t251 = extract<39:32>(v2058)
  t252 = extract<31:24>(v2058)
  t253 = extract<23:16>(v2058)
  t254 = extract<15:8>(v2058)
  t255 = extract<63:56>(v2053)
  t256 = extract<55:48>(v2053)
  t257 = extract<47:40>(v2053)
  t258 = extract<39:32>(v2053)
  t259 = extract<31:24>(v2053)
  t260 = extract<23:16>(v2053)
  t261 = extract<15:8>(v2053)
  t262 = extract<63:56>(v2057)
  t263 = extract<55:48>(v2057)
  t264 = extract<47:40>(v2057)
  t265 = extract<39:32>(v2057)
  t266 = extract<31:24>(v2057)
  t267 = extract<23:16>(v2057)
  t268 = extract<15:8>(v2057)
  t269 = (v3127 - v3134)
  t270 = (extract<31:0>(v3153) & extract<31:0>(v3074))
  t271 = extract<63:56>(v3375)
  t272 = extract<55:48>(v3375)
  t273 = extract<47:40>(v3375)
  t274 = extract<39:32>(v3375)
  t275 = extract<31:24>(v3375)
  t276 = extract<23:16>(v3375)
  t277 = extract<15:8>(v3375)
  t278 = extract<63:56>(v3415)
  t279 = extract<55:48>(v3415)
  t280 = extract<47:40>(v3415)
  t281 = extract<39:32>(v3415)
  t282 = extract<31:24>(v3415)
  t283 = extract<23:16>(v3415)
  t284 = extract<15:8>(v3415)
  t285 = extract<63:56>(v3497)
  t286 = extract<55:48>(v3497)
  t287 = extract<47:40>(v3497)
  t288 = extract<39:32>(v3497)
  t289 = extract<31:24>(v3497)
  t290 = extract<23:16>(v3497)
  t291 = extract<15:8>(v3497)
  t292 = (v3992 - v3999)
  t293 = extract<63:56>(v4659)
  t294 = extract<55:48>(v4659)
  t295 = extract<47:40>(v4659)
  t296 = extract<39:32>(v4659)
  t297 = extract<31:24>(v4659)
  t298 = extract<23:16>(v4659)
  t299 = extract<15:8>(v4659)
  t300 = extract<63:56>(v4934)
  t301 = extract<55:48>(v4934)
  t302 = extract<47:40>(v4934)
  t303 = extract<39:32>(v4934)
  t304 = extract<31:24>(v4934)
  t305 = extract<23:16>(v4934)
  t306 = extract<15:8>(v4934)
  t307 = extract<63:56>(v4784)
  t308 = extract<55:48>(v4784)
  t309 = extract<47:40>(v4784)
  t310 = extract<39:32>(v4784)
  t311 = extract<31:24>(v4784)
  t312 = extract<23:16>(v4784)
  t313 = extract<15:8>(v4784)
  t314 = extract<63:56>(v4836)
  t315 = extract<55:48>(v4836)
  t316 = extract<47:40>(v4836)
  t317 = extract<39:32>(v4836)
  t318 = extract<31:24>(v4836)
  t319 = extract<23:16>(v4836)
  t320 = extract<15:8>(v4836)
  t321 = ((((v4917 == 0) ? 0x1 : 0x0) | 0x1) & 0x23)
  t322 = zext<?>(v4996)
  t323 = extract<63:56>(v5018)
  t324 = extract<55:48>(v5018)
  t325 = extract<47:40>(v5018)
  t326 = extract<39:32>(v5018)
  t327 = extract<31:24>(v5018)
  t328 = extract<23:16>(v5018)
  t329 = extract<15:8>(v5018)
  t330 = extract<63:56>(v5407)
  t331 = extract<55:48>(v5407)
  t332 = extract<47:40>(v5407)
  t333 = extract<39:32>(v5407)
  t334 = extract<31:24>(v5407)
  t335 = extract<23:16>(v5407)
  t336 = extract<15:8>(v5407)
  t337 = extract<63:56>(v5411)
  t338 = extract<55:48>(v5411)
  t339 = extract<47:40>(v5411)
  t340 = extract<39:32>(v5411)
  t341 = extract<31:24>(v5411)
  t342 = extract<23:16>(v5411)
  t343 = extract<15:8>(v5411)
  t344 = extract<63:56>(v5431)
  t345 = extract<55:48>(v5431)
  t346 = extract<47:40>(v5431)
  t347 = extract<39:32>(v5431)
  t348 = extract<31:24>(v5431)
  t349 = extract<23:16>(v5431)
  t350 = extract<15:8>(v5431)
  t351 = extract<63:56>(v5427)
  t352 = extract<55:48>(v5427)
  t353 = extract<47:40>(v5427)
  t354 = extract<39:32>(v5427)
  t355 = extract<31:24>(v5427)
  t356 = extract<23:16>(v5427)
  t357 = extract<15:8>(v5427)
  t358 = extract<63:56>(v5385)
  t359 = extract<55:48>(v5385)
  t360 = extract<47:40>(v5385)
  t361 = extract<39:32>(v5385)
  t362 = extract<31:24>(v5385)
  t363 = extract<23:16>(v5385)
  t364 = extract<15:8>(v5385)
  t365 = extract<63:56>(v5441)
  t366 = extract<55:48>(v5441)
  t367 = extract<47:40>(v5441)
  t368 = extract<39:32>(v5441)
  t369 = extract<31:24>(v5441)
  t370 = extract<23:16>(v5441)
  t371 = extract<15:8>(v5441)
  t372 = extract<63:56>(v5419)
  t373 = extract<55:48>(v5419)
  t374 = extract<47:40>(v5419)
  t375 = extract<39:32>(v5419)
  t376 = extract<31:24>(v5419)
  t377 = extract<23:16>(v5419)
  t378 = extract<15:8>(v5419)
  t379 = extract<31:24>(v5399)
  t380 = extract<23:16>(v5399)
  t381 = extract<15:8>(v5399)
  t382 = extract<7:0>(v5399)
  t383 = extract<31:0>(v5399)
  t384 = extract<63:56>(v5707)
  t385 = extract<55:48>(v5707)
  t386 = extract<47:40>(v5707)
  t387 = extract<39:32>(v5707)
  t388 = extract<31:24>(v5707)
  t389 = extract<23:16>(v5707)
  t390 = extract<15:8>(v5707)
  t391 = extract<7:0>(v5724)
  t392 = (0x2 * extract<7:0>(v5724))
  t393 = (0x3 * extract<7:0>(v5724))
  t394 = (0x4 * extract<7:0>(v5724))
  t395 = (0x5 * extract<7:0>(v5724))
  t396 = (0x6 * extract<7:0>(v5724))
  t397 = (0x7 * extract<7:0>(v5724))
  t398 = (0x8 * extract<7:0>(v5724))
  t399 = (0x9 * extract<7:0>(v5724))
  t400 = (0xa * extract<7:0>(v5724))
  t401 = (0xb * extract<7:0>(v5724))
  t402 = (0xc * extract<7:0>(v5724))
  t403 = (0xd * extract<7:0>(v5724))
  t404 = (0xe * extract<7:0>(v5724))
  t405 = (0xf * extract<7:0>(v5724))
  t406 = (0x10 * extract<7:0>(v5724))
  t407 = (0x11 * extract<7:0>(v5724))
  t408 = (0x12 * extract<7:0>(v5724))
  t409 = (0x13 * extract<7:0>(v5724))
  t410 = (0x14 * extract<7:0>(v5724))
  t411 = (0x15 * extract<7:0>(v5724))
  t412 = (0x16 * extract<7:0>(v5724))
  t413 = (0x17 * extract<7:0>(v5724))
  t414 = (0x18 * extract<7:0>(v5724))
  t415 = (0x19 * extract<7:0>(v5724))
  t416 = (0x1a * extract<7:0>(v5724))
  t417 = (0x1b * extract<7:0>(v5724))
  t418 = (0x1c * extract<7:0>(v5724))
  t419 = (0x1d * extract<7:0>(v5724))
  t420 = (0x1e * extract<7:0>(v5724))
  t421 = (0x1f * extract<7:0>(v5724))
  t422 = (0x20 * extract<7:0>(v5724))
  t423 = (0x21 * extract<7:0>(v5724))
  t424 = (0x22 * extract<7:0>(v5724))
  t425 = (0x23 * extract<7:0>(v5724))
  t426 = (0x24 * extract<7:0>(v5724))
  t427 = (0x25 * extract<7:0>(v5724))
  t428 = (0x26 * extract<7:0>(v5724))
  t429 = (0x27 * extract<7:0>(v5724))
  t430 = (0x28 * extract<7:0>(v5724))
  t431 = (0x29 * extract<7:0>(v5724))
  t432 = (0x2a * extract<7:0>(v5724))
  t433 = (0x2b * extract<7:0>(v5724))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b69fb7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18111060b: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x181110610: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x181110622: mov rdx, r15
    rdx = v2803;

    // 0x181110625: xor rdx, rax
    rdx = t1;

    // 0x181110628: imul rdx, rax
    rdx = t2;

    // 0x18111062c: mov rcx, rdx
    rcx = v2818;

    // 0x18111062f: shr rcx, 0x3c
    rcx = t3;

    // 0x181110633: mov rsi, rdx
    rsi = v2818;

    // 0x181110636: shr rsi, 0x20
    rsi = t4;

    // 0x18111063a: shr rsi, cl
    rsi = t5;

    // 0x18111063d: xor rsi, rdx
    rsi = t6;

    // 0x18111064a: mov rdi, r15
    rdi = v2803;

    // 0x18111064d: xor rdi, rdx
    rdi = t7;

    // 0x181110650: imul rdi, rdx
    rdi = t8;

    // 0x181110654: mov rcx, rdi
    rcx = v2865;

    // 0x181110657: shr rcx, 0x3c
    rcx = t9;

    // 0x18111065b: mov r8, rdi
    r8 = v2865;

    // 0x18111065e: shr r8, 0x20
    r8 = t10;

    // 0x181110662: shr r8, cl
    r8 = t11;

    // 0x181110665: imul rsi, rax
    rsi = t12;

    // 0x181110669: xor r8, rdi
    r8 = t13;

    // 0x18111066c: imul r8, rdx
    r8 = t14;

    // 0x181110670: xor r8, rsi
    r8 = t15;

    // 0x18111067d: mov r9, r15
    r9 = v2803;

    // 0x181110680: xor r9, rdi
    r9 = t16;

    // 0x181110683: imul r9, rdi
    r9 = t17;

    // 0x181110687: mov rcx, r9
    rcx = v2927;

    // 0x18111068a: shr rcx, 0x3c
    rcx = t18;

    // 0x18111068e: mov r10, r9
    r10 = v2927;

    // 0x181110691: shr r10, 0x20
    r10 = t19;

    // 0x181110695: shr r10, cl
    r10 = t20;

    // 0x1811106a2: add rax, r8
    rax = t21;

    // 0x1811106a5: xor r10, r9
    r10 = t22;

    // 0x1811106a8: imul r10, rdi
    r10 = t23;

    // 0x1811106ac: xor r10, rsi
    r10 = t24;

    // 0x1811106b9: xor r8, r10
    r8 = t25;

    // 0x1811106c6: mov r9, r15
    r9 = v2803;

    // 0x1811106c9: xor r9, rdi
    r9 = t26;

    // 0x1811106cc: imul r9, rdi
    r9 = t27;

    // 0x1811106d0: mov rcx, r9
    rcx = v3004;

    // 0x1811106d3: shr rcx, 0x3c
    rcx = t28;

    // 0x1811106d7: mov r10, r9
    r10 = v3004;

    // 0x1811106da: shr r10, 0x20
    r10 = t29;

    // 0x1811106de: shr r10, cl
    r10 = t30;

    // 0x1811106e1: xor r10, r9
    r10 = t31;

    // 0x1811106e4: imul r10, rdi
    r10 = t32;

    // 0x1811106e8: xor r10, rsi
    r10 = t33;

    // 0x1811106f5: xor rcx, r10
    rcx = t34;

    // 0x1811106fa: or rcx, r8
    rcx = t35;

    // 0x1811106fd: sete dil
    rdi = t36;

    // 0x18111070b: mov r9, r15
    r9 = v2803;

    // 0x18111070e: xor r9, r8
    r9 = t37;

    // 0x181110711: imul r9, r8
    r9 = t38;

    // 0x181110715: mov rcx, r9
    rcx = v3087;

    // 0x181110718: shr rcx, 0x3c
    rcx = t39;

    // 0x18111071c: mov r10, r9
    r10 = v3087;

    // 0x18111071f: shr r10, 0x20
    r10 = t40;

    // 0x181110723: shr r10, cl
    r10 = t41;

    // 0x181110726: xor r10, r9
    r10 = t42;

    // 0x181110729: imul r10, r8
    r10 = t43;

    // 0x18111072d: xor r10, rsi
    r10 = t44;

    // 0x18111073a: mov r14, r12
    r14 = v2673;

    // 0x181110743: sete r12b
    r12 = t45;

    // 0x181110747: and r12d, edi
    r12 = t46;

    // 0x18111074a: imul rax, r12
    rax = t47;

    // 0x181110758: mov rdx, r11
    rdx = v2805;

    // 0x18111077a: mov r11, rcx
    r11 = v3204;

    // 0x18111078c: mov r9, r15
    r9 = v2803;

    // 0x18111078f: xor r9, r8
    r9 = t48;

    // 0x181110792: imul r9, r8
    r9 = t49;

    // 0x181110796: mov rcx, r9
    rcx = v3235;

    // 0x181110799: shr rcx, 0x3c
    rcx = t50;

    // 0x18111079d: mov rdi, r9
    rdi = v3235;

    // 0x1811107a0: shr rdi, 0x20
    rdi = t51;

    // 0x1811107a4: shr rdi, cl
    rdi = t52;

    // 0x1811107a7: xor rdi, r9
    rdi = t53;

    // 0x1811107b4: mov r10, r15
    r10 = v2803;

    // 0x1811107b7: xor r10, r9
    r10 = t54;

    // 0x1811107ba: imul r10, r9
    r10 = t55;

    // 0x1811107be: mov rcx, r10
    rcx = v3282;

    // 0x1811107c1: shr rcx, 0x3c
    rcx = t56;

    // 0x1811107c5: mov rbx, r10
    rbx = v3282;

    // 0x1811107c8: shr rbx, 0x20
    rbx = t57;

    // 0x1811107cc: shr rbx, cl
    rbx = t58;

    // 0x1811107cf: imul rdi, r8
    rdi = t59;

    // 0x1811107d3: xor rbx, r10
    rbx = t60;

    // 0x1811107d6: imul rbx, r9
    rbx = t61;

    // 0x1811107da: xor rbx, rdi
    rbx = t62;

    // 0x1811107e7: mov r9, r15
    r9 = v2803;

    // 0x1811107ea: xor r9, r8
    r9 = t63;

    // 0x1811107ed: imul r9, r8
    r9 = t64;

    // 0x1811107f1: mov rcx, r9
    rcx = v3344;

    // 0x1811107f4: shr rcx, 0x3c
    rcx = t65;

    // 0x1811107f8: mov r10, r9
    r10 = v3344;

    // 0x1811107fb: shr r10, 0x20
    r10 = t66;

    // 0x1811107ff: shr r10, cl
    r10 = t67;

    // 0x18111080c: xor rcx, rbx
    rcx = t68;

    // 0x18111080f: mov rbx, rcx
    rbx = v3375;

    // 0x181110817: xor r10, r9
    r10 = t69;

    // 0x18111081a: imul r10, r8
    r10 = t70;

    // 0x18111081e: xor r10, rdi
    r10 = t71;

    // 0x18111082b: xor rcx, r10
    rcx = t72;

    // 0x18111082e: mov r13, rcx
    r13 = v3415;

    // 0x181110840: mov r9, r15
    r9 = v2803;

    // 0x181110843: xor r9, r8
    r9 = t73;

    // 0x181110846: imul r9, r8
    r9 = t74;

    // 0x18111084a: mov rcx, r9
    rcx = v3446;

    // 0x18111084d: shr rcx, 0x3c
    rcx = t75;

    // 0x181110851: mov r10, r9
    r10 = v3446;

    // 0x181110854: shr r10, 0x20
    r10 = t76;

    // 0x181110858: shr r10, cl
    r10 = t77;

    // 0x18111085b: xor r10, r9
    r10 = t78;

    // 0x181110868: imul r10, r8
    r10 = t79;

    // 0x18111086c: xor r10, rdi
    r10 = t80;

    // 0x181110879: xor rbp, r10
    rbp = t81;

    // 0x181110881: mov r8, rcx
    r8 = v3482;

    // 0x181110884: sub r8, rax
    r8 = t82;

    // 0x18111088b: mov rcx, r13
    rcx = v3422;

    // 0x18111088e: or rcx, rbx
    rcx = t83;

    // 0x181110894: or rcx, rbp
    rcx = t84;

    // 0x181110897: sete r9b
    r9 = t85;

    // 0x18111089b: mov r11, r9
    r11 = v3552;

    // 0x1811108a8: xor r15, r9
    r15 = t86;

    // 0x1811108ab: imul r15, r9
    r15 = t87;

    // 0x1811108af: mov rcx, r15
    rcx = v3565;

    // 0x1811108b2: shr rcx, 0x3c
    rcx = t88;

    // 0x1811108b6: mov r10, r15
    r10 = v3565;

    // 0x1811108b9: shr r10, 0x20
    r10 = t89;

    // 0x1811108bd: shr r10, cl
    r10 = t90;

    // 0x1811108c8: xor r10, r15
    r10 = t91;

    // 0x1811108cb: imul r10, r9
    r10 = t92;

    // 0x1811108cf: xor r10, rdi
    r10 = t93;

    // 0x1811108d2: add r8, rax
    r8 = v3163;

    // 0x1811108d5: sub r10, r8
    r10 = t94;

    // 0x1811108e2: add r13, r10
    r13 = t95;

    // 0x1811108f5: mov r11, rdx
    r11 = v3169;

    // 0x181110900: mov rax, qword ptr [r14 + 0xc8]
    rax = v2051;

    // 0x181110915: mov rbx, rax
    rbx = v3690;

    // 0x181110918: xor rbx, r10
    rbx = t96;

    // 0x18111091b: imul rbx, r10
    rbx = t97;

    // 0x18111091f: mov rcx, rbx
    rcx = v3705;

    // 0x181110922: shr rcx, 0x3c
    rcx = t98;

    // 0x181110926: mov r9, rbx
    r9 = v3705;

    // 0x181110929: shr r9, 0x20
    r9 = t99;

    // 0x18111092d: shr r9, cl
    r9 = t100;

    // 0x181110930: add r13, r8
    r13 = v3630;

    // 0x181110933: mov r8, rax
    r8 = v3690;

    // 0x181110940: xor r8, rdx
    r8 = t101;

    // 0x181110943: imul r8, rdx
    r8 = t102;

    // 0x181110947: mov rcx, r8
    rcx = v3753;

    // 0x18111094a: shr rcx, 0x3c
    rcx = t103;

    // 0x18111094e: mov rdi, r8
    rdi = v3753;

    // 0x181110951: shr rdi, 0x20
    rdi = t104;

    // 0x181110955: shr rdi, cl
    rdi = t105;

    // 0x181110958: xor r9, rbx
    r9 = t106;

    // 0x18111095b: imul r9, r10
    r9 = t107;

    // 0x18111095f: xor rdi, r8
    rdi = t108;

    // 0x181110962: imul rdi, rdx
    rdi = t109;

    // 0x181110966: xor r9, rdi
    r9 = t110;

    // 0x181110973: xor rdx, r9
    rdx = t111;

    // 0x181110980: mov r9, rax
    r9 = v3690;

    // 0x181110983: xor r9, r8
    r9 = t112;

    // 0x181110986: imul r9, r8
    r9 = t113;

    // 0x18111098a: mov rcx, r9
    rcx = v3831;

    // 0x18111098d: shr rcx, 0x3c
    rcx = t114;

    // 0x181110991: mov r10, r9
    r10 = v3831;

    // 0x181110994: shr r10, 0x20
    r10 = t115;

    // 0x181110998: shr r10, cl
    r10 = t116;

    // 0x18111099b: xor r10, r9
    r10 = t117;

    // 0x18111099e: imul r10, r8
    r10 = t118;

    // 0x1811109a2: xor r10, rdi
    r10 = t119;

    // 0x1811109af: xor rcx, r10
    rcx = t120;

    // 0x1811109b5: mov r15, r11
    r15 = v3669;

    // 0x1811109cd: sub r11, r13
    r11 = t121;

    // 0x1811109d4: or rcx, rdx
    rcx = t122;

    // 0x1811109d7: sete dl
    rdx = t123;

    // 0x1811109e4: mov r9, rax
    r9 = v3690;

    // 0x1811109e7: xor r9, r8
    r9 = t124;

    // 0x1811109ea: imul r9, r8
    r9 = t125;

    // 0x1811109ee: mov rcx, r9
    rcx = v3945;

    // 0x1811109f1: shr rcx, 0x3c
    rcx = t126;

    // 0x1811109f5: mov rbx, r9
    rbx = v3945;

    // 0x1811109f8: shr rbx, 0x20
    rbx = t127;

    // 0x1811109fc: shr rbx, cl
    rbx = t128;

    // 0x1811109ff: xor rbx, r9
    rbx = t129;

    // 0x181110a02: imul rbx, r8
    rbx = t130;

    // 0x181110a09: xor rbx, rdi
    rbx = t131;

    // 0x181110a1b: sete dl
    rdx = t132;

    // 0x181110a1e: mov r8, rdx
    r8 = v4016;

    // 0x181110a2f: xor rax, rsi
    rax = t133;

    // 0x181110a32: imul rax, rsi
    rax = t134;

    // 0x181110a36: mov rcx, rax
    rcx = v4031;

    // 0x181110a39: shr rcx, 0x3c
    rcx = t135;

    // 0x181110a3d: mov rbp, rax
    rbp = v4031;

    // 0x181110a40: shr rbp, 0x20
    rbp = t136;

    // 0x181110a44: shr rbp, cl
    rbp = t137;

    // 0x181110a4f: xor rbp, rax
    rbp = t138;

    // 0x181110a52: imul rbp, rsi
    rbp = t139;

    // 0x181110a56: xor rbp, rdi
    rbp = t140;

    // 0x181110a59: mov rax, rbp
    rax = v4089;

    // 0x181110a5c: sub rax, r13
    rax = t141;

    // 0x181110a5f: sub rax, r11
    rax = v4098;

    // 0x181110a6c: add r10, rax
    r10 = t142;

    // 0x181110a8a: mov rax, qword ptr [r14 + 0x198]
    rax = v2729;

    // 0x181110aa4: mov rsi, r9
    rsi = v4166;

    // 0x181110aae: mov rcx, rsi
    rcx = v4179;

    // 0x181110ab5: mov rdx, rsi
    rdx = v4179;

    // 0x181110abc: shr rdx, cl
    rdx = v4194;

    // 0x181110ad0: mov r8, r9
    r8 = v4166;

    // 0x181110ada: mov rcx, r8
    rcx = v4230;

    // 0x181110ae1: mov rsi, r8
    rsi = v4230;

    // 0x181110ae8: shr rsi, cl
    rsi = v4245;

    // 0x181110aff: mov r8, r9
    r8 = v4166;

    // 0x181110b09: mov rcx, r8
    rcx = v4288;

    // 0x181110b10: mov rbx, r8
    rbx = v4288;

    // 0x181110b4d: add rdx, r13
    rdx = v3734;

    // 0x181110b5a: sub rdi, rdx
    rdi = t143;

    // 0x181110b79: mov rax, r9
    rax = v4166;

    // 0x181110b88: mov rcx, rax
    rcx = v4432;

    // 0x181110b8f: mov r14, rax
    r14 = v4432;

    // 0x181110bcb: mov rcx, r9
    rcx = v4514;

    // 0x181110bd2: mov r8, r9
    r8 = v4514;

    // 0x181110bec: mov rcx, r8
    rcx = v4563;

    // 0x181110bef: sub rcx, r13
    rcx = t144;

    // 0x181110bf2: sub rcx, r11
    rcx = v4572;

    // 0x181110bf5: sub rcx, r10
    rcx = v4580;

    // 0x181110bf8: sub rcx, rdi
    rcx = v4588;

    // 0x181110c05: add rsi, rcx
    rsi = t145;

    // 0x181110c08: mov r14, qword ptr [rsp + 0x50]
    r14 = v3136;

    // 0x181110c0d: mov rax, qword ptr [r14]
    rax = v2710;

    // 0x181110c15: add rdx, rax
    rdx = t146;

    // 0x181110c18: add rdx, rdi
    rdx = v4629;

    // 0x181110c25: add rax, rdx
    rax = t147;

    // 0x181110c2c: add rax, rsi
    rax = v4647;

    // 0x181110c3e: mov r10, qword ptr [rsp + 0x20]
    r10 = v3889;

    // 0x181110c46: mov rsi, qword ptr [r14 + 0x78]
    rsi = v2048;

    // 0x181110c4a: sub rsi, rdx
    rsi = t148;

    // 0x181110c57: add rdi, rsi
    rdi = t149;

    // 0x181110c5a: mov rcx, qword ptr [rsp + 0x18]
    rcx = v3594;

    // 0x181110c5f: or rcx, qword ptr [rsp + 0x60]
    rcx = v3204;

    // 0x181110c76: mov rax, qword ptr [rsp + 0x28]
    rax = v4384;

    // 0x181110c7b: mov rsi, rax
    rsi = v4739;

    // 0x181110c7e: or rsi, qword ptr [rsp + 0x38]
    rsi = v3898;

    // 0x181110c83: or r12, rsi
    r12 = v3156;

    // 0x181110c86: mov r11, qword ptr [rsp + 0x30]
    r11 = v4060;

    // 0x181110c8b: or r12, r11
    r12 = v4750;

    // 0x181110c8e: or r12, rcx
    r12 = v4759;

    // 0x181110c91: or r12, r15
    r12 = v4766;

    // 0x181110c94: imul rdi, r12
    rdi = t150;

    // 0x181110c98: add r9, rdi
    r9 = t151;

    // 0x181110ca8: mov rcx, r10
    rcx = v4680;

    // 0x181110cb8: mov r10, qword ptr [r14 + 0x120]
    r10 = v2058;

    // 0x181110cbf: xor rdi, r10
    rdi = t152;

    // 0x181110cc2: mov rbx, qword ptr [r14 + 0x80]
    rbx = v2049;

    // 0x181110cc9: sub rbx, rdi
    rbx = t153;

    // 0x181110ccc: imul rbx, r12
    rbx = t154;

    // 0x181110cd0: add rbx, rdi
    rbx = t155;

    // 0x181110cd3: mov r13, r15
    r13 = v4545;

    // 0x181110cd6: or r13, rax
    r13 = v4739;

    // 0x181110cd9: mov rdx, qword ptr [r14 + 0xc0]
    rdx = v2398;

    // 0x181110cf2: add rax, rdx
    rax = v4853;

    // 0x181110cf5: mov rdx, qword ptr [rsp + 0x68]
    rdx = v3497;

    // 0x181110cfa: or rdx, qword ptr [rsp + 0x70]
    rdx = t156;

    // 0x181110d05: mov rdi, qword ptr [rsp + 0x58]
    rdi = v4153;

    // 0x181110d0a: sub r10, rdi
    r10 = t157;

    // 0x181110d0d: or rsi, r11
    rsi = v4757;

    // 0x181110d17: or rdx, qword ptr [rsp + 0x10]
    rdx = t158;

    // 0x181110d1c: mov rdx, qword ptr [r14 + 0x50]
    rdx = v2234;

    // 0x181110d25: mov r11, qword ptr [r14 + 0x170]
    r11 = v2411;

    // 0x181110d2c: mov rdx, qword ptr [rsp + 8]
    rdx = v4659;

    // 0x181110d46: setne bl
    rbx = t159;

    // 0x181110d49: or bl, cl
    rbx = t160;

    // 0x181110d4b: and bl, r12b
    rbx = t161;

    // 0x181110d4e: movzx r9d, bl
    r9 = t162;

    // 0x181110d52: or r9, rsi
    r9 = v4998;

    // 0x181110d55: or r9, r15
    r9 = v5000;

    // 0x181110d58: imul r9, r10
    r9 = t163;

    // 0x181110d5c: add r9, rdi
    r9 = t164;

    // 0x181110d66: mov rsi, r11
    rsi = v4932;

    // 0x181110d70: add rsi, qword ptr [rsp + 0x48]
    rsi = v4166;

    // 0x181110d83: sub r9, r11
    r9 = v5056;

    // 0x181110d8a: add r9, r11
    r9 = v4932;

    // 0x181110da3: mov rcx, qword ptr [rsp + 0x40]
    rcx = v4616;

    // 0x181110da8: mov r9, rcx
    r9 = v5100;

    // 0x181110dc1: sub r9, r10
    r9 = v5104;

    // 0x181110dd8: add r10, rsi
    r10 = v5093;

    // 0x181110de8: add rax, r11
    rax = v5166;

    // 0x181110dfc: add rax, rbp
    rax = t165;

    // 0x181110dff: mov rdx, qword ptr [rsp + 0x10]
    rdx = v4919;

    // 0x181110e14: mov rcx, qword ptr [rsp + 0x30]
    rcx = v4060;

    // 0x181110e1d: add rsi, rax
    rsi = v5215;

    // 0x181110e27: or rcx, qword ptr [rsp + 0x38]
    rcx = v3898;

    // 0x181110e2c: mov r8, rcx
    r8 = v5248;

    // 0x181110e39: mov rsi, qword ptr [rsp + 0x18]
    rsi = v4711;

    // 0x181110e61: add rsi, rcx
    rsi = v5279;

    // 0x181110e68: sub rcx, rsi
    rcx = v5275;

    // 0x181110e75: add r8, rcx
    r8 = v5301;

    // 0x181110e7c: add rax, rdx
    rax = v5203;

    // 0x181110e7f: add rax, rsi
    rax = v5315;

    // 0x181110e82: add rax, r8
    rax = v5323;

    // 0x181110e92: add rdx, qword ptr [rsp + 8]
    rdx = t166;

    // 0x181110e97: mov r12, r14
    r12 = v4614;

    // 0x181110e9e: pop rbp
    rbp = v2057;

    // 0x1804020d7: mov rsp, r12
    rsp = v5357;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v4784;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v4836;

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
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v5018;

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
    rax = v5072;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1801a34fa: mov r14, rdx
    r14 = v5401;

    // 0x1801a3515: imul rdx, rax
    rdx = t167;

    // 0x1801a3519: mov r12, rdx
    r12 = v5580;

    // 0x1801a351c: shr r12, 0x20
    r12 = t168;

    // 0x1801a3520: mov rcx, rdx
    rcx = v5580;

    // 0x1801a3523: shr rcx, 0x3c
    rcx = t169;

    // 0x1801a3527: shr r12, cl
    r12 = t170;

    // 0x1801a352a: movabs rbx, 0xb35b8f65099cdb8c
    rbx = 0xb35b8f65099cdb8c;

    // 0x1801a353e: xor r12, rdx
    r12 = t171;

    // 0x1801a3541: imul r12, rax
    r12 = t172;

    // 0x1801a3545: xor r12, r14
    r12 = t173;

    // 0x1801a3552: imul rax, r12
    rax = t174;

    // 0x1801a355d: neg rax
    rax = t175;

    // 0x1801a3560: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801a356e: imul rax, r12
    rax = t176;

    // 0x1801a3579: neg rax
    rax = t177;

    // 0x1801a357c: mov r15, qword ptr [rdx + rax]
    r15 = 0x0;

    // 0x1801a3580: imul r13, r12
    r13 = t178;

    // 0x1801a358b: mov rdx, r13
    rdx = v5667;

    // 0x1801a358e: neg rdx
    rdx = t179;

    // 0x1801a3591: mov rdx, qword ptr [rax + rdx]
    rdx = 0x0;

    // 0x1801a359f: imul rax, r12
    rax = t180;

    // 0x1801a35ad: xor rsi, r14
    rsi = t181;

    // 0x1801a35b0: xor rsi, rax
    rsi = t182;

    // 0x1801a35b3: imul r8, r12
    r8 = t183;

    // 0x1801a35c3: sub rax, r8
    rax = t184;

    // 0x1801a35c6: mov r8, rsi
    r8 = v5700;

    // 0x1801a35c9: call rax
    rsp = 0x7fff001fef78;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t185;
    *(uint8_t*)0x7fff001fee4e = t186;
    *(uint8_t*)0x7fff001fee4d = t187;
    *(uint8_t*)0x7fff001fee4c = t188;
    *(uint8_t*)0x7fff001fee4b = t189;
    *(uint8_t*)0x7fff001fee4a = t190;
    *(uint8_t*)0x7fff001fee49 = t191;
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
    *(uint8_t*)0x7fff001fee7f = t192;
    *(uint8_t*)0x7fff001fee7e = t193;
    *(uint8_t*)0x7fff001fee7d = t194;
    *(uint8_t*)0x7fff001fee7c = t195;
    *(uint8_t*)0x7fff001fee7b = t196;
    *(uint8_t*)0x7fff001fee7a = t197;
    *(uint8_t*)0x7fff001fee79 = t198;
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
    *(uint8_t*)0x7fff001fee27 = t199;
    *(uint8_t*)0x7fff001fee26 = t200;
    *(uint8_t*)0x7fff001fee25 = t201;
    *(uint8_t*)0x7fff001fee24 = t202;
    *(uint8_t*)0x7fff001fee23 = t203;
    *(uint8_t*)0x7fff001fee22 = t204;
    *(uint8_t*)0x7fff001fee21 = t205;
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
    *(uint8_t*)0x7fff001feebf = t206;
    *(uint8_t*)0x7fff001feebe = t207;
    *(uint8_t*)0x7fff001feebd = t208;
    *(uint8_t*)0x7fff001feebc = t209;
    *(uint8_t*)0x7fff001feebb = t210;
    *(uint8_t*)0x7fff001feeba = t211;
    *(uint8_t*)0x7fff001feeb9 = t212;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t213;
    *(uint8_t*)0x7fff001feec6 = t214;
    *(uint8_t*)0x7fff001feec5 = t215;
    *(uint8_t*)0x7fff001feec4 = t216;
    *(uint8_t*)0x7fff001feec3 = t217;
    *(uint8_t*)0x7fff001feec2 = t218;
    *(uint8_t*)0x7fff001feec1 = t219;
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
    *(uint8_t*)0x7fff001feee7 = t220;
    *(uint8_t*)0x7fff001feee6 = t221;
    *(uint8_t*)0x7fff001feee5 = t222;
    *(uint8_t*)0x7fff001feee4 = t223;
    *(uint8_t*)0x7fff001feee3 = t224;
    *(uint8_t*)0x7fff001feee2 = t225;
    *(uint8_t*)0x7fff001feee1 = t226;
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
    *(uint8_t*)0x7fff001feeff = t227;
    *(uint8_t*)0x7fff001feefe = t228;
    *(uint8_t*)0x7fff001feefd = t229;
    *(uint8_t*)0x7fff001feefc = t230;
    *(uint8_t*)0x7fff001feefb = t231;
    *(uint8_t*)0x7fff001feefa = t232;
    *(uint8_t*)0x7fff001feef9 = t233;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t234;
    *(uint8_t*)0x7fff001fef0e = t235;
    *(uint8_t*)0x7fff001fef0d = t236;
    *(uint8_t*)0x7fff001fef0c = t237;
    *(uint8_t*)0x7fff001fef0b = t238;
    *(uint8_t*)0x7fff001fef0a = t239;
    *(uint8_t*)0x7fff001fef09 = t240;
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
    *(uint8_t*)0x7fff001fef37 = t241;
    *(uint8_t*)0x7fff001fef36 = t242;
    *(uint8_t*)0x7fff001fef35 = t243;
    *(uint8_t*)0x7fff001fef34 = t244;
    *(uint8_t*)0x7fff001fef33 = t245;
    *(uint8_t*)0x7fff001fef32 = t246;
    *(uint8_t*)0x7fff001fef31 = t247;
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
    *(uint8_t*)0x7fff001fef67 = t248;
    *(uint8_t*)0x7fff001fef66 = t249;
    *(uint8_t*)0x7fff001fef65 = t250;
    *(uint8_t*)0x7fff001fef64 = t251;
    *(uint8_t*)0x7fff001fef63 = t252;
    *(uint8_t*)0x7fff001fef62 = t253;
    *(uint8_t*)0x7fff001fef61 = t254;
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
    *(uint8_t*)0x7fff001fef7f = t255;
    *(uint8_t*)0x7fff001fef7e = t256;
    *(uint8_t*)0x7fff001fef7d = t257;
    *(uint8_t*)0x7fff001fef7c = t258;
    *(uint8_t*)0x7fff001fef7b = t259;
    *(uint8_t*)0x7fff001fef7a = t260;
    *(uint8_t*)0x7fff001fef79 = t261;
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
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t262;
    *(uint8_t*)0x7fff001fefbe = t263;
    *(uint8_t*)0x7fff001fefbd = t264;
    *(uint8_t*)0x7fff001fefbc = t265;
    *(uint8_t*)0x7fff001fefbb = t266;
    *(uint8_t*)0x7fff001fefba = t267;
    *(uint8_t*)0x7fff001fefb9 = t268;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039f192: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b69fc8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b69fd6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180b69feb: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x181110606: push rbp
    *(uint8_t*)0x7fff001fee37 = t262;
    *(uint8_t*)0x7fff001fee36 = t263;
    *(uint8_t*)0x7fff001fee35 = t264;
    *(uint8_t*)0x7fff001fee34 = t265;
    *(uint8_t*)0x7fff001fee33 = t266;
    *(uint8_t*)0x7fff001fee32 = t267;
    *(uint8_t*)0x7fff001fee31 = t268;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181110740: cmp r10, rcx
    *(bytes<0>*)<sym> = t269;

    // 0x181110747: and r12d, edi
    *(bytes<0>*)<sym> = t270;

    // 0x18111075b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb80972651be93a51;

    // 0x18111075e: setb byte ptr [rsp + 7]
    *(uint8_t*)0x7fff001fedbf = 0x1;

    // 0x18111076f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb80972651be93a52;

    // 0x18111077d: mov qword ptr [rsp + 0x60], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v3204;

    // 0x181110812: mov qword ptr [rsp + 0x70], rcx
    *(uint8_t*)0x7fff001fee2f = t271;
    *(uint8_t*)0x7fff001fee2e = t272;
    *(uint8_t*)0x7fff001fee2d = t273;
    *(uint8_t*)0x7fff001fee2c = t274;
    *(uint8_t*)0x7fff001fee2b = t275;
    *(uint8_t*)0x7fff001fee2a = t276;
    *(uint8_t*)0x7fff001fee29 = t277;
    *(uint64_t*)0x7fff001fee28 = v3375;

    // 0x181110831: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fedcf = t278;
    *(uint8_t*)0x7fff001fedce = t279;
    *(uint8_t*)0x7fff001fedcd = t280;
    *(uint8_t*)0x7fff001fedcc = t281;
    *(uint8_t*)0x7fff001fedcb = t282;
    *(uint8_t*)0x7fff001fedca = t283;
    *(uint8_t*)0x7fff001fedc9 = t284;
    *(uint64_t*)0x7fff001fedc8 = v3415;

    // 0x18111087c: mov qword ptr [rsp + 0x68], rbp
    *(uint8_t*)0x7fff001fee27 = t285;
    *(uint8_t*)0x7fff001fee26 = t286;
    *(uint8_t*)0x7fff001fee25 = t287;
    *(uint8_t*)0x7fff001fee24 = t288;
    *(uint8_t*)0x7fff001fee23 = t289;
    *(uint8_t*)0x7fff001fee22 = t290;
    *(uint8_t*)0x7fff001fee21 = t291;
    *(uint64_t*)0x7fff001fee20 = v3497;

    // 0x1811108c3: mov qword ptr [rsp + 0x18], r11
    *(uint64_t*)0x7fff001fedd0 = v3594;

    // 0x1811108f8: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x78b04d5d37b8ea84;

    // 0x1811108fb: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v3136;

    // 0x1811109be: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3898;

    // 0x181110a18: cmp rbx, rcx
    *(bytes<0>*)<sym> = t292;

    // 0x181110a4a: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4060;

    // 0x181110a7d: mov qword ptr [rsp + 0x20], r15
    *(uint8_t*)0x7fff001feddf = 0x3e;
    *(uint8_t*)0x7fff001fedde = 0xca;
    *(uint8_t*)0x7fff001feddd = 0x8a;
    *(uint8_t*)0x7fff001feddc = 0x83;
    *(uint8_t*)0x7fff001feddb = 0x11;
    *(uint8_t*)0x7fff001fedda = 0x58;
    *(uint8_t*)0x7fff001fedd9 = 0xac;
    *(uint64_t*)0x7fff001fedd8 = v3889;

    // 0x181110a82: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4ee04b2f8d31635c;

    // 0x181110a91: mov qword ptr [rsp + 0x58], rax
    *(uint8_t*)0x7fff001fee17 = 0x33;
    *(uint8_t*)0x7fff001fee16 = 0xf7;
    *(uint8_t*)0x7fff001fee15 = 0xd1;
    *(uint8_t*)0x7fff001fee14 = 0x98;
    *(uint8_t*)0x7fff001fee13 = 0x39;
    *(uint8_t*)0x7fff001fee12 = 0xbc;
    *(uint8_t*)0x7fff001fee11 = 0xf5;
    *(uint64_t*)0x7fff001fee10 = v4153;

    // 0x181110b60: mov qword ptr [rsp + 0x28], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4384;

    // 0x181110b7c: mov qword ptr [rsp + 0x48], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4166;

    // 0x181110bb3: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2464fb8fa1d16235;

    // 0x181110c10: mov qword ptr [rsp + 0x40], rax
    *(uint8_t*)0x7fff001fedff = 0xb9;
    *(uint8_t*)0x7fff001fedfe = 0xd4;
    *(uint8_t*)0x7fff001fedfd = 0x94;
    *(uint8_t*)0x7fff001fedfc = 0xbe;
    *(uint8_t*)0x7fff001fedfb = 0x30;
    *(uint8_t*)0x7fff001fedfa = 0x8d;
    *(uint8_t*)0x7fff001fedf9 = 0x15;
    *(uint64_t*)0x7fff001fedf8 = v4616;

    // 0x181110c2f: mov qword ptr [rsp + 8], rax
    *(uint8_t*)0x7fff001fedc7 = t293;
    *(uint8_t*)0x7fff001fedc6 = t294;
    *(uint8_t*)0x7fff001fedc5 = t295;
    *(uint8_t*)0x7fff001fedc4 = t296;
    *(uint8_t*)0x7fff001fedc3 = t297;
    *(uint8_t*)0x7fff001fedc2 = t298;
    *(uint8_t*)0x7fff001fedc1 = t299;
    *(uint64_t*)0x7fff001fedc0 = v4659;

    // 0x181110c64: mov qword ptr [rsp + 0x18], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4711;

    // 0x181110d20: mov qword ptr [rsp + 0x10], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x7f;
    *(uint8_t*)0x7fff001fedca = 0xff;
    *(uint8_t*)0x7fff001fedc9 = 0xb6;
    *(uint64_t*)0x7fff001fedc8 = v4919;

    // 0x181110d31: mov qword ptr [r14], rdx
    *(uint8_t*)0x7fff001fee47 = t300;
    *(uint8_t*)0x7fff001fee46 = t301;
    *(uint8_t*)0x7fff001fee45 = t302;
    *(uint8_t*)0x7fff001fee44 = t303;
    *(uint8_t*)0x7fff001fee43 = t304;
    *(uint8_t*)0x7fff001fee42 = t305;
    *(uint8_t*)0x7fff001fee41 = t306;
    *(uint64_t*)0x7fff001fee40 = v4934;

    // 0x181110d34: mov qword ptr [r14 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t307;
    *(uint8_t*)0x7fff001feebe = t308;
    *(uint8_t*)0x7fff001feebd = t309;
    *(uint8_t*)0x7fff001feebc = t310;
    *(uint8_t*)0x7fff001feebb = t311;
    *(uint8_t*)0x7fff001feeba = t312;
    *(uint8_t*)0x7fff001feeb9 = t313;
    *(uint64_t*)0x7fff001feeb8 = v4784;

    // 0x181110d38: mov qword ptr [r14 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t314;
    *(uint8_t*)0x7fff001feec6 = t315;
    *(uint8_t*)0x7fff001feec5 = t316;
    *(uint8_t*)0x7fff001feec4 = t317;
    *(uint8_t*)0x7fff001feec3 = t318;
    *(uint8_t*)0x7fff001feec2 = t319;
    *(uint8_t*)0x7fff001feec1 = t320;
    *(uint64_t*)0x7fff001feec0 = v4836;

    // 0x181110d3f: mov qword ptr [r14 + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v4865;

    // 0x181110d4e: movzx r9d, bl
    *(bytes<0>*)<sym> = t321;
    *(bytes<0>*)<sym> = t322;

    // 0x181110d5f: mov qword ptr [r14 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t323;
    *(uint8_t*)0x7fff001fef66 = t324;
    *(uint8_t*)0x7fff001fef65 = t325;
    *(uint8_t*)0x7fff001fef64 = t326;
    *(uint8_t*)0x7fff001fef63 = t327;
    *(uint8_t*)0x7fff001fef62 = t328;
    *(uint8_t*)0x7fff001fef61 = t329;
    *(uint64_t*)0x7fff001fef60 = v5018;

    // 0x181110d8d: mov qword ptr [r14 + 0x170], r9
    *(uint64_t*)0x7fff001fefb0 = v5072;

    // 0x181110deb: mov qword ptr [r14 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v5174;

    // 0x181110e20: mov qword ptr [r14 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v5229;

    // 0x1804020da: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x20;
    *(uint64_t*)0x7fff001fee38 = 0x1804020df;

    // 0x1804020e7: call 0x1801a34ea
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x20;
    *(uint64_t*)0x7fff001feff8 = 0x1804020ec;

    // 0x1801a34ea: push r15
    *(uint8_t*)0x7fff001feff7 = t330;
    *(uint8_t*)0x7fff001feff6 = t331;
    *(uint8_t*)0x7fff001feff5 = t332;
    *(uint8_t*)0x7fff001feff4 = t333;
    *(uint8_t*)0x7fff001feff3 = t334;
    *(uint8_t*)0x7fff001feff2 = t335;
    *(uint8_t*)0x7fff001feff1 = t336;
    *(uint64_t*)0x7fff001feff0 = v5407;

    // 0x1801a34ec: push r14
    *(uint8_t*)0x7fff001fefef = t337;
    *(uint8_t*)0x7fff001fefee = t338;
    *(uint8_t*)0x7fff001fefed = t339;
    *(uint8_t*)0x7fff001fefec = t340;
    *(uint8_t*)0x7fff001fefeb = t341;
    *(uint8_t*)0x7fff001fefea = t342;
    *(uint8_t*)0x7fff001fefe9 = t343;
    *(uint64_t*)0x7fff001fefe8 = v5411;

    // 0x1801a34ee: push r13
    *(uint8_t*)0x7fff001fefe7 = t344;
    *(uint8_t*)0x7fff001fefe6 = t345;
    *(uint8_t*)0x7fff001fefe5 = t346;
    *(uint8_t*)0x7fff001fefe4 = t347;
    *(uint8_t*)0x7fff001fefe3 = t348;
    *(uint8_t*)0x7fff001fefe2 = t349;
    *(uint8_t*)0x7fff001fefe1 = t350;
    *(uint64_t*)0x7fff001fefe0 = v5431;

    // 0x1801a34f0: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v5421;

    // 0x1801a34f2: push rsi
    *(uint8_t*)0x7fff001fefd7 = t351;
    *(uint8_t*)0x7fff001fefd6 = t352;
    *(uint8_t*)0x7fff001fefd5 = t353;
    *(uint8_t*)0x7fff001fefd4 = t354;
    *(uint8_t*)0x7fff001fefd3 = t355;
    *(uint8_t*)0x7fff001fefd2 = t356;
    *(uint8_t*)0x7fff001fefd1 = t357;
    *(uint64_t*)0x7fff001fefd0 = v5427;

    // 0x1801a34f3: push rdi
    *(uint8_t*)0x7fff001fefcf = t358;
    *(uint8_t*)0x7fff001fefce = t359;
    *(uint8_t*)0x7fff001fefcd = t360;
    *(uint8_t*)0x7fff001fefcc = t361;
    *(uint8_t*)0x7fff001fefcb = t362;
    *(uint8_t*)0x7fff001fefca = t363;
    *(uint8_t*)0x7fff001fefc9 = t364;
    *(uint64_t*)0x7fff001fefc8 = v5385;

    // 0x1801a34f4: push rbp
    *(uint8_t*)0x7fff001fefc7 = t365;
    *(uint8_t*)0x7fff001fefc6 = t366;
    *(uint8_t*)0x7fff001fefc5 = t367;
    *(uint8_t*)0x7fff001fefc4 = t368;
    *(uint8_t*)0x7fff001fefc3 = t369;
    *(uint8_t*)0x7fff001fefc2 = t370;
    *(uint8_t*)0x7fff001fefc1 = t371;
    *(uint64_t*)0x7fff001fefc0 = v5441;

    // 0x1801a34f5: push rbx
    *(uint8_t*)0x7fff001fefbf = t372;
    *(uint8_t*)0x7fff001fefbe = t373;
    *(uint8_t*)0x7fff001fefbd = t374;
    *(uint8_t*)0x7fff001fefbc = t375;
    *(uint8_t*)0x7fff001fefbb = t376;
    *(uint8_t*)0x7fff001fefba = t377;
    *(uint8_t*)0x7fff001fefb9 = t378;
    *(uint64_t*)0x7fff001fefb8 = v5419;

    // 0x1801a34fd: mov dword ptr [rsp + 0x24], ecx
    *(uint8_t*)0x7fff001fefa7 = t379;
    *(uint8_t*)0x7fff001fefa6 = t380;
    *(uint8_t*)0x7fff001fefa5 = t381;
    *(uint8_t*)0x7fff001fefa4 = t382;
    *(uint32_t*)0x7fff001fefa4 = t383;

    // 0x1801a35be: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fefb7 = t384;
    *(uint8_t*)0x7fff001fefb6 = t385;
    *(uint8_t*)0x7fff001fefb5 = t386;
    *(uint8_t*)0x7fff001fefb4 = t387;
    *(uint8_t*)0x7fff001fefb3 = t388;
    *(uint8_t*)0x7fff001fefb2 = t389;
    *(uint8_t*)0x7fff001fefb1 = t390;
    *(uint64_t*)0x7fff001fefb0 = v5707;

    // 0x1801a35c9: call rax
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x80;
    *(uint8_t*)0x7fff001fef7a = 0x1a;
    *(uint8_t*)0x7fff001fef79 = 0x35;
    *(uint64_t*)0x7fff001fef78 = 0x1801a35cb;

    // 0x230affbc6fa2a8b: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t391;
    *(uint8_t*)0x230affbc6fa2a8b = t391;

    // 0x230affbc6fa2a8d: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t392;
    *(uint8_t*)0x230affbc6fa2a8b = t392;

    // 0x230affbc6fa2a8f: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t393;
    *(uint8_t*)0x230affbc6fa2a8b = t393;

    // 0x230affbc6fa2a91: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t394;
    *(uint8_t*)0x230affbc6fa2a8b = t394;

    // 0x230affbc6fa2a93: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t395;
    *(uint8_t*)0x230affbc6fa2a8b = t395;

    // 0x230affbc6fa2a95: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t396;
    *(uint8_t*)0x230affbc6fa2a8b = t396;

    // 0x230affbc6fa2a97: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t397;
    *(uint8_t*)0x230affbc6fa2a8b = t397;

    // 0x230affbc6fa2a99: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t398;
    *(uint8_t*)0x230affbc6fa2a8b = t398;

    // 0x230affbc6fa2a9b: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t399;
    *(uint8_t*)0x230affbc6fa2a8b = t399;

    // 0x230affbc6fa2a9d: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t400;
    *(uint8_t*)0x230affbc6fa2a8b = t400;

    // 0x230affbc6fa2a9f: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t401;
    *(uint8_t*)0x230affbc6fa2a8b = t401;

    // 0x230affbc6fa2aa1: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t402;
    *(uint8_t*)0x230affbc6fa2a8b = t402;

    // 0x230affbc6fa2aa3: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t403;
    *(uint8_t*)0x230affbc6fa2a8b = t403;

    // 0x230affbc6fa2aa5: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t404;
    *(uint8_t*)0x230affbc6fa2a8b = t404;

    // 0x230affbc6fa2aa7: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t405;
    *(uint8_t*)0x230affbc6fa2a8b = t405;

    // 0x230affbc6fa2aa9: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t406;
    *(uint8_t*)0x230affbc6fa2a8b = t406;

    // 0x230affbc6fa2aab: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t407;
    *(uint8_t*)0x230affbc6fa2a8b = t407;

    // 0x230affbc6fa2aad: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t408;
    *(uint8_t*)0x230affbc6fa2a8b = t408;

    // 0x230affbc6fa2aaf: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t409;
    *(uint8_t*)0x230affbc6fa2a8b = t409;

    // 0x230affbc6fa2ab1: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t410;
    *(uint8_t*)0x230affbc6fa2a8b = t410;

    // 0x230affbc6fa2ab3: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t411;
    *(uint8_t*)0x230affbc6fa2a8b = t411;

    // 0x230affbc6fa2ab5: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t412;
    *(uint8_t*)0x230affbc6fa2a8b = t412;

    // 0x230affbc6fa2ab7: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t413;
    *(uint8_t*)0x230affbc6fa2a8b = t413;

    // 0x230affbc6fa2ab9: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t414;
    *(uint8_t*)0x230affbc6fa2a8b = t414;

    // 0x230affbc6fa2abb: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t415;
    *(uint8_t*)0x230affbc6fa2a8b = t415;

    // 0x230affbc6fa2abd: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t416;
    *(uint8_t*)0x230affbc6fa2a8b = t416;

    // 0x230affbc6fa2abf: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t417;
    *(uint8_t*)0x230affbc6fa2a8b = t417;

    // 0x230affbc6fa2ac1: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t418;
    *(uint8_t*)0x230affbc6fa2a8b = t418;

    // 0x230affbc6fa2ac3: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t419;
    *(uint8_t*)0x230affbc6fa2a8b = t419;

    // 0x230affbc6fa2ac5: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t420;
    *(uint8_t*)0x230affbc6fa2a8b = t420;

    // 0x230affbc6fa2ac7: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t421;
    *(uint8_t*)0x230affbc6fa2a8b = t421;

    // 0x230affbc6fa2ac9: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t422;
    *(uint8_t*)0x230affbc6fa2a8b = t422;

    // 0x230affbc6fa2acb: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t423;
    *(uint8_t*)0x230affbc6fa2a8b = t423;

    // 0x230affbc6fa2acd: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t424;
    *(uint8_t*)0x230affbc6fa2a8b = t424;

    // 0x230affbc6fa2acf: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t425;
    *(uint8_t*)0x230affbc6fa2a8b = t425;

    // 0x230affbc6fa2ad1: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t426;
    *(uint8_t*)0x230affbc6fa2a8b = t426;

    // 0x230affbc6fa2ad3: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t427;
    *(uint8_t*)0x230affbc6fa2a8b = t427;

    // 0x230affbc6fa2ad5: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t428;
    *(uint8_t*)0x230affbc6fa2a8b = t428;

    // 0x230affbc6fa2ad7: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t429;
    *(uint8_t*)0x230affbc6fa2a8b = t429;

    // 0x230affbc6fa2ad9: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t430;
    *(uint8_t*)0x230affbc6fa2a8b = t430;

    // 0x230affbc6fa2adb: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t431;
    *(uint8_t*)0x230affbc6fa2a8b = t431;

    // 0x230affbc6fa2add: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t432;
    *(uint8_t*)0x230affbc6fa2a8b = t432;

    // 0x230affbc6fa2adf: add byte ptr [rax], al
    *(uint8_t*)0x230affbc6fa2a8b = t433;
    *(uint8_t*)0x230affbc6fa2a8b = t433;
```
