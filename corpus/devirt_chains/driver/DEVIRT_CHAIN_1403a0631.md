# Devirtualized pseudocode — chain driver_1403a0631

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a0631` |
| seed | `0x34a39d07fa737a9e` |
| insns_emulated | `10000` |
| expected_insns | `647` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4896` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 621 |
| raw mem_writes | 19536 |
| stmts after lifting | 20157 |
| constant-only writes before fold | 19474 |
| constant-only writes after fold  | 19474 |
| byte-stores coalesced | 90 |
| stmts killed by DCE | 18898 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.47 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4898
```

## CSE common sub-expressions

```
    t1 = (v2921 - v2794)
    t2 = (v2943 + v2936)
    t3 = (v2959 + v2951)
    t4 = (v2973 ^ v2969)
    t5 = (v2975 * v2969)
    t6 = (v2986 >> 0x3c)
    t7 = (v2995 >> 0x20)
    t8 = (v2997 >> (zext<64>(extract<7:0>(v2988)) & 0x3f))
    t9 = (v3013 ^ v3011)
   t10 = (v3015 * v3011)
   t11 = (v3026 >> 0x3c)
   t12 = (v3035 >> 0x20)
   t13 = (v3037 >> (zext<64>(extract<7:0>(v3028)) & 0x3f))
   t14 = (v3004 ^ v2982)
   t15 = (v3051 * v2969)
   t16 = (v3044 ^ v3022)
   t17 = (v3062 * v3011)
   t18 = (v3058 ^ v3069)
   t19 = (v3080 ^ v3073)
   t20 = (v3113 ^ v3100)
   t21 = (v3115 * v3100)
   t22 = (v3126 >> 0x3c)
   t23 = (v3135 >> 0x20)
   t24 = (v3137 >> (zext<64>(extract<7:0>(v3128)) & 0x3f))
   t25 = (v3144 ^ v3122)
   t26 = (v3151 * v3100)
   t27 = (v3158 ^ v3069)
   t28 = (v3180 ^ v3162)
   t29 = (v3202 ^ v3200)
   t30 = (v3204 * v3200)
   t31 = (v3215 >> 0x3c)
   t32 = (v3224 >> 0x20)
   t33 = (v3226 >> (zext<64>(extract<7:0>(v3217)) & 0x3f))
   t34 = (v3233 ^ v3211)
   t35 = (v3240 * v3200)
   t36 = (v3247 ^ v3069)
   t37 = (v3262 ^ v3260)
   t38 = (v3264 * v3260)
   t39 = (v3275 >> 0x3c)
   t40 = (v3284 >> 0x20)
   t41 = (v3286 >> (zext<64>(extract<7:0>(v3277)) & 0x3f))
   t42 = (v3300 ^ v3251)
   t43 = (v3293 ^ v3271)
   t44 = (v3320 * v3260)
   t45 = (v3333 ^ v3331)
   t46 = (v3335 * v3331)
   t47 = (v3346 >> 0x3c)
   t48 = (v3355 >> 0x20)
   t49 = (v3357 >> (zext<64>(extract<7:0>(v3348)) & 0x3f))
   t50 = (v3364 ^ v3342)
   t51 = (v3371 * v3331)
   t52 = (v3378 ^ v3327)
   t53 = (v3391 ^ v3389)
   t54 = (v3404 * v3389)
   t55 = (v3415 >> 0x3c)
   t56 = (v3424 >> 0x20)
   t57 = (v3426 >> (zext<64>(extract<7:0>(v3417)) & 0x3f))
   t58 = (v3440 ^ v3382)
   t59 = (v3433 ^ v3411)
   t60 = (v3449 * v3389)
   t61 = (v3456 ^ v3327)
   t62 = (v3478 ^ v3460)
   t63 = (v3502 - v2794)
   t64 = (v3480 | v3442)
   t65 = concat(extract<63:8>(v3022), ((v3595 == 1) ? 0x1 : 0x0))
   t66 = (v3258 ^ v3599)
   t67 = (v3601 * v3599)
   t68 = (v3612 >> 0x3c)
   t69 = (v3621 >> 0x20)
   t70 = (v3623 >> (zext<64>(extract<7:0>(v3614)) & 0x3f))
   t71 = concat(extract<63:8>(v3022), 0x0)
   t72 = (v3630 ^ v3608)
   t73 = (v3644 * v3599)
   t74 = (v3651 ^ v3327)
   t75 = concat(0x0, ((v3670 == 1) ? 0x1 : 0x0))
   t76 = (v3702 ^ v3700)
   t77 = (v3704 * v3700)
   t78 = (v3715 >> 0x3c)
   t79 = (v3724 >> 0x20)
   t80 = (v3726 >> (zext<64>(extract<7:0>(v3717)) & 0x3f))
   t81 = (v3742 ^ v3740)
   t82 = (v3744 * v3740)
   t83 = (v3755 >> 0x3c)
   t84 = (v3764 >> 0x20)
   t85 = (v3766 >> (zext<64>(extract<7:0>(v3757)) & 0x3f))
   t86 = (v3733 ^ v3711)
   t87 = (v3780 * v3700)
   t88 = (v3773 ^ v3751)
   t89 = (v3791 * v3740)
   t90 = (v3787 ^ v3798)
   t91 = (v3809 ^ v3802)
   t92 = (v3820 ^ v3818)
   t93 = (v3822 * v3818)
   t94 = (v3833 >> 0x3c)
   t95 = (v3842 >> 0x20)
   t96 = (v3844 >> (zext<64>(extract<7:0>(v3835)) & 0x3f))
   t97 = (v3851 ^ v3829)
   t98 = (v3858 * v3818)
   t99 = (v3865 ^ v3798)
  t100 = (v3887 ^ v3869)
  t101 = (v3889 | v3811)
  t102 = concat(0x53bac8e6d23655, ((v3914 == 1) ? 0x1 : 0x0))
  t103 = (v3920 ^ v3918)
  t104 = (v3922 * v3918)
  t105 = (v3933 >> 0x3c)
  t106 = (v3942 >> 0x20)
  t107 = (v3944 >> (zext<64>(extract<7:0>(v3935)) & 0x3f))
  t108 = (v3951 ^ v3929)
  t109 = (v3958 * v3918)
  t110 = (v3965 ^ v3798)
  t111 = concat(0x0, ((v3998 == 1) ? 0x1 : 0x0))
  t112 = (v4054 | v4056)
  t113 = (v4058 | v4065)
  t114 = concat(0x53bac8e6d23655, ((v4072 == 0) ? 0x1 : 0x0))
  t115 = concat(0x53bac8e6d23655, (((v4072 == 0) ? 0x1 : 0x0) | 0x1))
  t116 = concat(0x53bac8e6d23655, ((((v4072 == 0) ? 0x1 : 0x0) | 0x1) & 0x2d))
  t117 = zext<?>(v4142)
  t118 = (v4159 * v4152)
  t119 = (v4165 + v4161)
  t120 = (v4489 ^ v4487)
  t121 = (v4491 * v4487)
  t122 = (v4502 >> 0x3c)
  t123 = (v4511 >> 0x20)
  t124 = (v4513 >> (zext<64>(extract<7:0>(v4504)) & 0x3f))
  t125 = (v4529 ^ v4527)
  t126 = (v4531 * v4527)
  t127 = (v4542 >> 0x3c)
  t128 = (v4551 >> 0x20)
  t129 = (v4553 >> (zext<64>(extract<7:0>(v4544)) & 0x3f))
  t130 = (v4520 ^ v4498)
  t131 = (v4567 * v4487)
  t132 = (v4560 ^ v4538)
  t133 = (v4578 * v4527)
  t134 = (v4574 ^ v4585)
  t135 = (v4596 + v4589)
  t136 = (v4608 ^ v4606)
  t137 = (v4610 * v4606)
  t138 = (v4621 >> 0x3c)
  t139 = (v4630 >> 0x20)
  t140 = (v4632 >> (zext<64>(extract<7:0>(v4623)) & 0x3f))
  t141 = (v4639 ^ v4617)
  t142 = (v4646 * v4606)
  t143 = (v4653 ^ v4585)
  t144 = (v4664 ^ v4657)
  t145 = (v4675 ^ v4673)
  t146 = (v4677 * v4673)
  t147 = (v4688 >> 0x3c)
  t148 = (v4697 >> 0x20)
  t149 = (v4699 >> (zext<64>(extract<7:0>(v4690)) & 0x3f))
  t150 = (v4706 ^ v4684)
  t151 = (v4713 * v4673)
  t152 = (v4720 ^ v4585)
  t153 = (v4731 ^ v4724)
  t154 = (v4733 | v4666)
  t155 = concat(0x0, ((v4752 == 1) ? 0x1 : 0x0))
  t156 = (v4758 ^ v4756)
  t157 = (v4760 * v4756)
  t158 = (v4771 >> 0x3c)
  t159 = (v4780 >> 0x20)
  t160 = (v4782 >> (zext<64>(extract<7:0>(v4773)) & 0x3f))
  t161 = (v4789 ^ v4767)
  t162 = (v4796 * v4756)
  t163 = (v4803 ^ v4585)
  t164 = concat(0x0, ((v4829 == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v4833)
  t166 = (v4065 | v4056)
  t167 = (v4598 * v4834)
  t168 = (v4852 - v4848)
  t169 = (v4854 + 0x9a466)
  t170 = (v4841 | v3302)
  t171 = concat(0x0, ((v4879 == 1) ? 0x1 : 0x0))
  t172 = (v4896 ^ v4894)
  t173 = (v4898 * v4894)
  t174 = (v4909 >> 0x3c)
  t175 = (v4918 >> 0x20)
  t176 = (v4920 >> (zext<64>(extract<7:0>(v4911)) & 0x3f))
  t177 = (v4927 ^ v4905)
  t178 = (v4934 * v4894)
  t179 = (v4941 ^ v3069)
  t180 = (v4960 - v4952)
  t181 = (v4970 + v4962)
  t182 = (v5001 & 0xffffffffffffff00)
  t183 = (v5010 | v5003)
  t184 = (v5019 * v5012)
  t185 = (v5021 + v4999)
  t186 = (v4999 ^ v5033)
  t187 = (v5035 * v5033)
  t188 = (v5046 >> 0x3c)
  t189 = (v5055 >> 0x20)
  t190 = (v5057 >> (zext<64>(extract<7:0>(v5048)) & 0x3f))
  t191 = (v5064 ^ v5042)
  t192 = (v5083 * v5033)
  t193 = (v5090 ^ v3327)
  t194 = (v5101 - v5075)
  t195 = (v5115 - v5075)
  t196 = (v5133 + v5125)
  t197 = (v3698 ^ v5143)
  t198 = (v5145 * v5143)
  t199 = (v5156 >> 0x3c)
  t200 = (v5165 >> 0x20)
  t201 = (v5167 >> (zext<64>(extract<7:0>(v5158)) & 0x3f))
  t202 = (v5174 ^ v5152)
  t203 = (v5181 * v5143)
  t204 = (v5188 ^ v3798)
  t205 = (v5213 - v5075)
  t206 = (v5239 - v5205)
  t207 = (v5263 + v5255)
  t208 = (v5205 + v4219)
  t209 = (v5289 + v5281)
  t210 = (v5343 - v5345)
  t211 = (v5336 * v5347)
  t212 = (v5355 + v5345)
  t213 = (v5485 * v5012)
  t214 = (v5491 + v5487)
  t215 = (v5623 + v4945)
  t216 = (v5667 + v5659)
  t217 = (v5729 + v5721)
  t218 = (v5899 + v5305)
  t219 = extract<63:56>(v2048)
  t220 = extract<55:48>(v2048)
  t221 = extract<47:40>(v2048)
  t222 = extract<39:32>(v2048)
  t223 = extract<31:24>(v2048)
  t224 = extract<23:16>(v2048)
  t225 = extract<15:8>(v2048)
  t226 = extract<63:56>(v2050)
  t227 = extract<55:48>(v2050)
  t228 = extract<47:40>(v2050)
  t229 = extract<39:32>(v2050)
  t230 = extract<31:24>(v2050)
  t231 = extract<23:16>(v2050)
  t232 = extract<15:8>(v2050)
  t233 = extract<63:56>(v2054)
  t234 = extract<55:48>(v2054)
  t235 = extract<47:40>(v2054)
  t236 = extract<39:32>(v2054)
  t237 = extract<31:24>(v2054)
  t238 = extract<23:16>(v2054)
  t239 = extract<15:8>(v2054)
  t240 = extract<63:56>(v2058)
  t241 = extract<55:48>(v2058)
  t242 = extract<47:40>(v2058)
  t243 = extract<39:32>(v2058)
  t244 = extract<31:24>(v2058)
  t245 = extract<23:16>(v2058)
  t246 = extract<15:8>(v2058)
  t247 = extract<63:56>(v2056)
  t248 = extract<55:48>(v2056)
  t249 = extract<47:40>(v2056)
  t250 = extract<39:32>(v2056)
  t251 = extract<31:24>(v2056)
  t252 = extract<23:16>(v2056)
  t253 = extract<15:8>(v2056)
  t254 = extract<63:56>(v2051)
  t255 = extract<55:48>(v2051)
  t256 = extract<47:40>(v2051)
  t257 = extract<39:32>(v2051)
  t258 = extract<31:24>(v2051)
  t259 = extract<23:16>(v2051)
  t260 = extract<15:8>(v2051)
  t261 = extract<63:56>(v2053)
  t262 = extract<55:48>(v2053)
  t263 = extract<47:40>(v2053)
  t264 = extract<39:32>(v2053)
  t265 = extract<31:24>(v2053)
  t266 = extract<23:16>(v2053)
  t267 = extract<15:8>(v2053)
  t268 = extract<63:56>(v2055)
  t269 = extract<55:48>(v2055)
  t270 = extract<47:40>(v2055)
  t271 = extract<39:32>(v2055)
  t272 = extract<31:24>(v2055)
  t273 = extract<23:16>(v2055)
  t274 = extract<15:8>(v2055)
  t275 = extract<63:56>(v2057)
  t276 = extract<55:48>(v2057)
  t277 = extract<47:40>(v2057)
  t278 = extract<39:32>(v2057)
  t279 = extract<31:24>(v2057)
  t280 = extract<23:16>(v2057)
  t281 = extract<15:8>(v2057)
  t282 = extract<63:56>(v2403)
  t283 = extract<55:48>(v2403)
  t284 = extract<47:40>(v2403)
  t285 = extract<39:32>(v2403)
  t286 = extract<31:24>(v2403)
  t287 = extract<23:16>(v2403)
  t288 = extract<15:8>(v2403)
  t289 = extract<63:56>(v2059)
  t290 = extract<55:48>(v2059)
  t291 = extract<47:40>(v2059)
  t292 = extract<39:32>(v2059)
  t293 = extract<31:24>(v2059)
  t294 = extract<23:16>(v2059)
  t295 = extract<15:8>(v2059)
  t296 = extract<63:56>(v2049)
  t297 = extract<55:48>(v2049)
  t298 = extract<47:40>(v2049)
  t299 = extract<39:32>(v2049)
  t300 = extract<31:24>(v2049)
  t301 = extract<23:16>(v2049)
  t302 = extract<15:8>(v2049)
  t303 = extract<63:56>(v2794)
  t304 = extract<55:48>(v2794)
  t305 = extract<47:40>(v2794)
  t306 = extract<39:32>(v2794)
  t307 = extract<31:24>(v2794)
  t308 = extract<23:16>(v2794)
  t309 = extract<15:8>(v2794)
  t310 = extract<63:56>(v3082)
  t311 = extract<55:48>(v3082)
  t312 = extract<47:40>(v3082)
  t313 = extract<39:32>(v3082)
  t314 = extract<31:24>(v3082)
  t315 = extract<23:16>(v3082)
  t316 = extract<15:8>(v3082)
  t317 = extract<63:56>(v2971)
  t318 = extract<55:48>(v2971)
  t319 = extract<47:40>(v2971)
  t320 = extract<39:32>(v2971)
  t321 = extract<31:24>(v2971)
  t322 = extract<23:16>(v2971)
  t323 = extract<15:8>(v2971)
  t324 = extract<63:56>(v3069)
  t325 = extract<55:48>(v3069)
  t326 = extract<47:40>(v3069)
  t327 = extract<39:32>(v3069)
  t328 = extract<31:24>(v3069)
  t329 = extract<23:16>(v3069)
  t330 = extract<15:8>(v3069)
  t331 = extract<63:56>(v3182)
  t332 = extract<55:48>(v3182)
  t333 = extract<47:40>(v3182)
  t334 = extract<39:32>(v3182)
  t335 = extract<31:24>(v3182)
  t336 = extract<23:16>(v3182)
  t337 = extract<15:8>(v3182)
  t338 = extract<63:56>(v3302)
  t339 = extract<55:48>(v3302)
  t340 = extract<47:40>(v3302)
  t341 = extract<39:32>(v3302)
  t342 = extract<31:24>(v3302)
  t343 = extract<23:16>(v3302)
  t344 = extract<15:8>(v3302)
  t345 = extract<63:56>(v3258)
  t346 = extract<55:48>(v3258)
  t347 = extract<47:40>(v3258)
  t348 = extract<39:32>(v3258)
  t349 = extract<31:24>(v3258)
  t350 = extract<23:16>(v3258)
  t351 = extract<15:8>(v3258)
  t352 = extract<63:56>(v3327)
  t353 = extract<55:48>(v3327)
  t354 = extract<47:40>(v3327)
  t355 = extract<39:32>(v3327)
  t356 = extract<31:24>(v3327)
  t357 = extract<23:16>(v3327)
  t358 = extract<15:8>(v3327)
  t359 = (v3655 - v3662)
  t360 = extract<63:56>(v3798)
  t361 = extract<55:48>(v3798)
  t362 = extract<47:40>(v3798)
  t363 = extract<39:32>(v3798)
  t364 = extract<31:24>(v3798)
  t365 = extract<23:16>(v3798)
  t366 = extract<15:8>(v3798)
  t367 = (v3976 - v3983)
  t368 = ((((v4072 == 0) ? 0x1 : 0x0) | 0x1) & 0x2d)
  t369 = zext<?>(v4141)
  t370 = extract<63:56>(v4232)
  t371 = extract<55:48>(v4232)
  t372 = extract<47:40>(v4232)
  t373 = extract<39:32>(v4232)
  t374 = extract<31:24>(v4232)
  t375 = extract<23:16>(v4232)
  t376 = extract<15:8>(v4232)
  t377 = (v4807 - v4814)
  t378 = (extract<31:0>(v4831) & extract<31:0>(v4754))
  t379 = extract<63:56>(v5305)
  t380 = extract<55:48>(v5305)
  t381 = extract<47:40>(v5305)
  t382 = extract<39:32>(v5305)
  t383 = extract<31:24>(v5305)
  t384 = extract<23:16>(v5305)
  t385 = extract<15:8>(v5305)
  t386 = extract<63:56>(v5372)
  t387 = extract<55:48>(v5372)
  t388 = extract<47:40>(v5372)
  t389 = extract<39:32>(v5372)
  t390 = extract<31:24>(v5372)
  t391 = extract<23:16>(v5372)
  t392 = extract<15:8>(v5372)
  t393 = extract<63:56>(v5466)
  t394 = extract<55:48>(v5466)
  t395 = extract<47:40>(v5466)
  t396 = extract<39:32>(v5466)
  t397 = extract<31:24>(v5466)
  t398 = extract<23:16>(v5466)
  t399 = extract<15:8>(v5466)
  t400 = extract<63:56>(v5495)
  t401 = extract<55:48>(v5495)
  t402 = extract<47:40>(v5495)
  t403 = extract<39:32>(v5495)
  t404 = extract<31:24>(v5495)
  t405 = extract<23:16>(v5495)
  t406 = extract<15:8>(v5495)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14000ba69: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141512f7f: mov rbp, rsp
    rbp = v2770;

    // 0x141512f89: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x141512f8e: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141512f97: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141513004: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14151301d: sub rcx, rdx
    rcx = t1;

    // 0x141513020: add rcx, rax
    rcx = t2;

    // 0x14151302d: add r13, rcx
    r13 = t3;

    // 0x14151303a: mov rax, rsi
    rax = v2792;

    // 0x14151303d: mov r11, rsi
    r11 = v2792;

    // 0x141513040: xor r11, r8
    r11 = t4;

    // 0x141513043: imul r11, r8
    r11 = t5;

    // 0x141513047: mov rcx, r11
    rcx = v2982;

    // 0x14151304a: shr rcx, 0x3c
    rcx = t6;

    // 0x14151304e: mov rsi, r11
    rsi = v2982;

    // 0x141513051: shr rsi, 0x20
    rsi = t7;

    // 0x141513055: shr rsi, cl
    rsi = t8;

    // 0x141513062: mov rbx, rax
    rbx = v2971;

    // 0x141513065: xor rbx, r10
    rbx = t9;

    // 0x141513068: imul rbx, r10
    rbx = t10;

    // 0x14151306c: mov rcx, rbx
    rcx = v3022;

    // 0x14151306f: shr rcx, 0x3c
    rcx = t11;

    // 0x141513073: mov rdx, rbx
    rdx = v3022;

    // 0x141513076: shr rdx, 0x20
    rdx = t12;

    // 0x14151307a: shr rdx, cl
    rdx = t13;

    // 0x14151307d: xor rsi, r11
    rsi = t14;

    // 0x141513080: imul rsi, r8
    rsi = t15;

    // 0x141513084: xor rdx, rbx
    rdx = t16;

    // 0x141513087: imul rdx, r10
    rdx = t17;

    // 0x14151308b: xor rsi, rdx
    rsi = t18;

    // 0x141513098: xor rcx, rsi
    rcx = t19;

    // 0x1415130ad: mov r8, rax
    r8 = v2971;

    // 0x1415130b0: xor r8, rsi
    r8 = t20;

    // 0x1415130b3: imul r8, rsi
    r8 = t21;

    // 0x1415130b7: mov rcx, r8
    rcx = v3122;

    // 0x1415130ba: shr rcx, 0x3c
    rcx = t22;

    // 0x1415130be: mov r10, r8
    r10 = v3122;

    // 0x1415130c1: shr r10, 0x20
    r10 = t23;

    // 0x1415130c5: shr r10, cl
    r10 = t24;

    // 0x1415130c8: xor r10, r8
    r10 = t25;

    // 0x1415130cb: imul r10, rsi
    r10 = t26;

    // 0x1415130cf: xor r10, rdx
    r10 = t27;

    // 0x1415130e3: xor rcx, r10
    rcx = t28;

    // 0x1415130f4: mov r10, rax
    r10 = v2971;

    // 0x1415130f7: xor r10, r8
    r10 = t29;

    // 0x1415130fa: imul r10, r8
    r10 = t30;

    // 0x1415130fe: mov rcx, r10
    rcx = v3211;

    // 0x141513101: shr rcx, 0x3c
    rcx = t31;

    // 0x141513105: mov rsi, r10
    rsi = v3211;

    // 0x141513108: shr rsi, 0x20
    rsi = t32;

    // 0x14151310c: shr rsi, cl
    rsi = t33;

    // 0x14151310f: xor rsi, r10
    rsi = t34;

    // 0x141513112: imul rsi, r8
    rsi = t35;

    // 0x141513116: xor rsi, rdx
    rsi = t36;

    // 0x141513119: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x14151312b: mov r10, rdi
    r10 = v3258;

    // 0x14151312e: xor r10, r8
    r10 = t37;

    // 0x141513131: imul r10, r8
    r10 = t38;

    // 0x141513135: mov rcx, r10
    rcx = v3271;

    // 0x141513138: shr rcx, 0x3c
    rcx = t39;

    // 0x14151313c: mov rdx, r10
    rdx = v3271;

    // 0x14151313f: shr rdx, 0x20
    rdx = t40;

    // 0x141513143: shr rdx, cl
    rdx = t41;

    // 0x141513150: xor rcx, rsi
    rcx = t42;

    // 0x141513157: xor rdx, r10
    rdx = t43;

    // 0x14151315a: imul rdx, r8
    rdx = t44;

    // 0x141513168: mov r10, rdi
    r10 = v3258;

    // 0x14151316b: xor r10, r8
    r10 = t45;

    // 0x14151316e: imul r10, r8
    r10 = t46;

    // 0x141513172: mov rcx, r10
    rcx = v3342;

    // 0x141513175: shr rcx, 0x3c
    rcx = t47;

    // 0x141513179: mov rsi, r10
    rsi = v3342;

    // 0x14151317c: shr rsi, 0x20
    rsi = t48;

    // 0x141513180: shr rsi, cl
    rsi = t49;

    // 0x141513183: xor rsi, r10
    rsi = t50;

    // 0x141513186: imul rsi, r8
    rsi = t51;

    // 0x14151318a: xor rsi, rdx
    rsi = t52;

    // 0x141513197: mov r10, rdi
    r10 = v3258;

    // 0x1415131a1: xor r10, r8
    r10 = t53;

    // 0x1415131a4: imul r10, r8
    r10 = t54;

    // 0x1415131a8: mov rcx, r10
    rcx = v3411;

    // 0x1415131ab: shr rcx, 0x3c
    rcx = t55;

    // 0x1415131af: mov r11, r10
    r11 = v3411;

    // 0x1415131b2: shr r11, 0x20
    r11 = t56;

    // 0x1415131b6: shr r11, cl
    r11 = t57;

    // 0x1415131c3: xor rcx, rsi
    rcx = t58;

    // 0x1415131c6: xor r11, r10
    r11 = t59;

    // 0x1415131c9: imul r11, r8
    r11 = t60;

    // 0x1415131cd: xor r11, rdx
    r11 = t61;

    // 0x1415131e1: xor r8, r11
    r8 = t62;

    // 0x1415131f3: sub rsi, qword ptr [rbp - 0x10]
    rsi = t63;

    // 0x1415131f7: sub rsi, r13
    rsi = v3504;

    // 0x1415131fe: mov r10, r15
    r10 = v2807;

    // 0x141513221: or r8, rcx
    r8 = t64;

    // 0x141513224: sete bl
    rbx = t65;

    // 0x141513231: xor rdi, r8
    rdi = t66;

    // 0x141513234: imul rdi, r8
    rdi = t67;

    // 0x141513238: mov rcx, rdi
    rcx = v3608;

    // 0x14151323b: shr rcx, 0x3c
    rcx = t68;

    // 0x14151323f: mov r11, rdi
    r11 = v3608;

    // 0x141513242: shr r11, 0x20
    r11 = t69;

    // 0x141513246: shr r11, cl
    r11 = t70;

    // 0x141513249: and bl, r9b
    rbx = t71;

    // 0x14151324c: xor r11, rdi
    r11 = t72;

    // 0x14151324f: imul r11, r8
    r11 = t73;

    // 0x141513253: xor r11, rdx
    r11 = t74;

    // 0x141513268: sete al
    rax = t75;

    // 0x141513270: mov rdi, rax
    rdi = v3678;

    // 0x141513277: mov r14, qword ptr [r12 + 0x88]
    r14 = v2058;

    // 0x141513289: mov r8, r14
    r8 = v3698;

    // 0x14151328c: xor r8, rbx
    r8 = t76;

    // 0x14151328f: imul r8, rbx
    r8 = t77;

    // 0x141513293: mov rcx, r8
    rcx = v3711;

    // 0x141513296: shr rcx, 0x3c
    rcx = t78;

    // 0x14151329a: mov rdx, r8
    rdx = v3711;

    // 0x14151329d: shr rdx, 0x20
    rdx = t79;

    // 0x1415132a1: shr rdx, cl
    rdx = t80;

    // 0x1415132ae: mov r11, r14
    r11 = v3698;

    // 0x1415132b1: xor r11, rax
    r11 = t81;

    // 0x1415132b4: imul r11, rax
    r11 = t82;

    // 0x1415132b8: mov rcx, r11
    rcx = v3751;

    // 0x1415132bb: shr rcx, 0x3c
    rcx = t83;

    // 0x1415132bf: mov r9, r11
    r9 = v3751;

    // 0x1415132c2: shr r9, 0x20
    r9 = t84;

    // 0x1415132c6: shr r9, cl
    r9 = t85;

    // 0x1415132c9: xor rdx, r8
    rdx = t86;

    // 0x1415132cc: imul rdx, rbx
    rdx = t87;

    // 0x1415132d0: xor r9, r11
    r9 = t88;

    // 0x1415132d3: imul r9, rax
    r9 = t89;

    // 0x1415132d7: xor rdx, r9
    rdx = t90;

    // 0x1415132e4: xor rax, rdx
    rax = t91;

    // 0x1415132f1: mov r8, r14
    r8 = v3698;

    // 0x1415132f4: xor r8, rdx
    r8 = t92;

    // 0x1415132f7: imul r8, rdx
    r8 = t93;

    // 0x1415132fb: mov rcx, r8
    rcx = v3829;

    // 0x1415132fe: shr rcx, 0x3c
    rcx = t94;

    // 0x141513302: mov r11, r8
    r11 = v3829;

    // 0x141513305: shr r11, 0x20
    r11 = t95;

    // 0x141513309: shr r11, cl
    r11 = t96;

    // 0x14151330c: xor r11, r8
    r11 = t97;

    // 0x14151330f: imul r11, rdx
    r11 = t98;

    // 0x141513313: xor r11, r9
    r11 = t99;

    // 0x141513327: xor rcx, r11
    rcx = t100;

    // 0x14151332a: mov r12, qword ptr [rbp - 0x68]
    r12 = v2807;

    // 0x141513331: mov r10, qword ptr [rbp - 0x18]
    r10 = v2870;

    // 0x141513338: or rcx, rax
    rcx = t101;

    // 0x14151333b: sete bl
    rbx = t102;

    // 0x141513348: mov r8, r14
    r8 = v3698;

    // 0x14151334b: xor r8, rax
    r8 = t103;

    // 0x14151334e: imul r8, rax
    r8 = t104;

    // 0x141513352: mov rcx, r8
    rcx = v3929;

    // 0x141513355: shr rcx, 0x3c
    rcx = t105;

    // 0x141513359: mov r11, r8
    r11 = v3929;

    // 0x14151335c: shr r11, 0x20
    r11 = t106;

    // 0x141513360: shr r11, cl
    r11 = t107;

    // 0x141513363: xor r11, r8
    r11 = t108;

    // 0x141513366: imul r11, rax
    r11 = t109;

    // 0x14151336d: xor r11, r9
    r11 = t110;

    // 0x141513380: mov rax, qword ptr [rbp - 0x10]
    rax = v2794;

    // 0x141513384: lea rcx, [r13 + rax]
    rcx = v4000;

    // 0x141513389: sete r8b
    r8 = t111;

    // 0x14151338d: mov r10, r8
    r10 = v4004;

    // 0x141513398: mov rax, rdi
    rax = v3685;

    // 0x14151339b: or rax, r8
    rax = v4008;

    // 0x14151339e: mov r9, rax
    r9 = v4023;

    // 0x1415133ab: mov r8, qword ptr [rbp - 0x50]
    r8 = v2840;

    // 0x1415133b2: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3302;

    // 0x1415133b6: mov r13, qword ptr [rbp - 0x80]
    r13 = v3082;

    // 0x1415133ba: or rdi, r13
    rdi = t112;

    // 0x1415133bd: mov r15, qword ptr [rbp - 0x78]
    r15 = v3182;

    // 0x1415133c1: or rdi, r15
    rdi = t113;

    // 0x1415133c7: setne bl
    rbx = t114;

    // 0x1415133d4: or bl, r8b
    rbx = t115;

    // 0x1415133d7: and bl, al
    rbx = t116;

    // 0x1415133e0: or r9, rax
    r9 = v4110;

    // 0x1415133ea: movzx eax, bl
    rax = t117;

    // 0x1415133ed: or rax, r10
    rax = v4143;

    // 0x1415133f0: or rax, r9
    rax = v4145;

    // 0x1415133fd: imul rdx, rax
    rdx = t118;

    // 0x14151340b: add rdi, rdx
    rdi = t119;

    // 0x14151340e: mov rax, qword ptr [rbp - 0x30]
    rax = v2673;

    // 0x14151342b: mov r10, qword ptr [rbp - 0x28]
    r10 = v3552;

    // 0x141513433: add rdx, qword ptr [rax + 0xc0]
    rdx = v2390;

    // 0x141513441: mov rdx, qword ptr [rax]
    rdx = v2710;

    // 0x141513448: mov rdx, qword ptr [rax + 0x150]
    rdx = v2403;

    // 0x14151348a: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2921;

    // 0x141513498: mov rcx, r8
    rcx = v4303;

    // 0x1415134ab: mov r9, qword ptr [rbp - 0x70]
    r9 = v2919;

    // 0x1415134b3: add rdx, rax
    rdx = v4295;

    // 0x1415134d1: mov rcx, rdi
    rcx = v4293;

    // 0x1415134f9: mov rbx, r12
    rbx = v3896;

    // 0x14151353c: mov rdi, r14
    rdi = v3698;

    // 0x14151353f: xor rdi, rsi
    rdi = t120;

    // 0x141513542: imul rdi, rsi
    rdi = t121;

    // 0x141513546: mov rcx, rdi
    rcx = v4498;

    // 0x141513549: shr rcx, 0x3c
    rcx = t122;

    // 0x14151354d: mov rdx, rdi
    rdx = v4498;

    // 0x141513550: shr rdx, 0x20
    rdx = t123;

    // 0x141513554: shr rdx, cl
    rdx = t124;

    // 0x141513561: mov r11, r14
    r11 = v3698;

    // 0x141513564: xor r11, r8
    r11 = t125;

    // 0x141513567: imul r11, r8
    r11 = t126;

    // 0x14151356b: mov rcx, r11
    rcx = v4538;

    // 0x14151356e: shr rcx, 0x3c
    rcx = t127;

    // 0x141513572: mov rax, r11
    rax = v4538;

    // 0x141513575: shr rax, 0x20
    rax = t128;

    // 0x141513579: shr rax, cl
    rax = t129;

    // 0x14151357c: xor rdx, rdi
    rdx = t130;

    // 0x14151357f: imul rdx, rsi
    rdx = t131;

    // 0x141513583: xor rax, r11
    rax = t132;

    // 0x141513586: imul rax, r8
    rax = t133;

    // 0x14151358a: xor rdx, rax
    rdx = t134;

    // 0x141513597: add rsi, rdx
    rsi = t135;

    // 0x1415135a4: mov rdi, r14
    rdi = v3698;

    // 0x1415135a7: xor rdi, rdx
    rdi = t136;

    // 0x1415135aa: imul rdi, rdx
    rdi = t137;

    // 0x1415135ae: mov rcx, rdi
    rcx = v4617;

    // 0x1415135b1: shr rcx, 0x3c
    rcx = t138;

    // 0x1415135b5: mov r8, rdi
    r8 = v4617;

    // 0x1415135b8: shr r8, 0x20
    r8 = t139;

    // 0x1415135bc: shr r8, cl
    r8 = t140;

    // 0x1415135bf: xor r8, rdi
    r8 = t141;

    // 0x1415135c2: imul r8, rdx
    r8 = t142;

    // 0x1415135c6: xor r8, rax
    r8 = t143;

    // 0x1415135d3: xor rdi, r8
    rdi = t144;

    // 0x1415135e0: mov r8, r14
    r8 = v3698;

    // 0x1415135e3: xor r8, rdx
    r8 = t145;

    // 0x1415135e6: imul r8, rdx
    r8 = t146;

    // 0x1415135ea: mov rcx, r8
    rcx = v4684;

    // 0x1415135ed: shr rcx, 0x3c
    rcx = t147;

    // 0x1415135f1: mov r11, r8
    r11 = v4684;

    // 0x1415135f4: shr r11, 0x20
    r11 = t148;

    // 0x1415135f8: shr r11, cl
    r11 = t149;

    // 0x1415135fb: xor r11, r8
    r11 = t150;

    // 0x1415135fe: imul r11, rdx
    r11 = t151;

    // 0x141513602: xor r11, rax
    r11 = t152;

    // 0x14151360f: xor rcx, r11
    rcx = t153;

    // 0x141513614: or rcx, rdi
    rcx = t154;

    // 0x141513617: sete dl
    rdx = t155;

    // 0x141513624: mov r8, r14
    r8 = v3698;

    // 0x141513627: xor r8, rdi
    r8 = t156;

    // 0x14151362a: imul r8, rdi
    r8 = t157;

    // 0x14151362e: mov rcx, r8
    rcx = v4767;

    // 0x141513631: shr rcx, 0x3c
    rcx = t158;

    // 0x141513635: mov r11, r8
    r11 = v4767;

    // 0x141513638: shr r11, 0x20
    r11 = t159;

    // 0x14151363c: shr r11, cl
    r11 = t160;

    // 0x14151363f: xor r11, r8
    r11 = t161;

    // 0x141513642: imul r11, rdi
    r11 = t162;

    // 0x141513646: xor r11, rax
    r11 = t163;

    // 0x141513658: sete al
    rax = t164;

    // 0x14151365b: and eax, edx
    rax = t165;

    // 0x14151365d: or r15, r13
    r15 = t166;

    // 0x141513660: imul rsi, rax
    rsi = t167;

    // 0x14151366e: sub rdi, rsi
    rdi = t168;

    // 0x141513671: add rdi, 0x9a466
    rdi = t169;

    // 0x14151367c: or r15, qword ptr [rbp - 0x40]
    r15 = t170;

    // 0x141513685: sete cl
    rcx = t171;

    // 0x14151368b: mov r12, rcx
    r12 = v4885;

    // 0x141513698: mov r11, qword ptr [rbp - 0x60]
    r11 = v2971;

    // 0x14151369c: xor r11, rdx
    r11 = t172;

    // 0x14151369f: imul r11, rdx
    r11 = t173;

    // 0x1415136a3: mov rcx, r11
    rcx = v4905;

    // 0x1415136a6: shr rcx, 0x3c
    rcx = t174;

    // 0x1415136aa: mov r13, r11
    r13 = v4905;

    // 0x1415136ad: shr r13, 0x20
    r13 = t175;

    // 0x1415136b1: shr r13, cl
    r13 = t176;

    // 0x1415136b4: xor r13, r11
    r13 = t177;

    // 0x1415136b7: imul r13, rdx
    r13 = t178;

    // 0x1415136bb: xor r13, qword ptr [rbp - 0xd8]
    r13 = t179;

    // 0x1415136c2: add rdi, rsi
    rdi = v4848;

    // 0x1415136c5: mov rcx, r13
    rcx = v4945;

    // 0x1415136c8: sub rcx, rdi
    rcx = t180;

    // 0x1415136d5: add r9, rcx
    r9 = t181;

    // 0x1415136d8: mov rcx, rbx
    rcx = v4402;

    // 0x1415136e1: mov rdx, rcx
    rdx = v4989;

    // 0x1415136e4: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3258;

    // 0x1415136eb: mov rcx, r11
    rcx = v4999;

    // 0x1415136ee: and rcx, 0xffffffffffffff00
    rcx = t182;

    // 0x1415136f8: or rbx, rcx
    rbx = t183;

    // 0x141513705: imul r15, rbx
    r15 = t184;

    // 0x141513709: add r15, r11
    r15 = t185;

    // 0x141513716: xor r11, rdx
    r11 = t186;

    // 0x141513719: imul r11, rdx
    r11 = t187;

    // 0x14151371d: mov rcx, r11
    rcx = v5042;

    // 0x141513720: shr rcx, 0x3c
    rcx = t188;

    // 0x141513724: mov rsi, r11
    rsi = v5042;

    // 0x141513727: shr rsi, 0x20
    rsi = t189;

    // 0x14151372b: shr rsi, cl
    rsi = t190;

    // 0x141513732: add r9, rdi
    r9 = v4952;

    // 0x141513735: xor rsi, r11
    rsi = t191;

    // 0x141513738: imul rsi, rdx
    rsi = t192;

    // 0x14151373c: xor rsi, qword ptr [rbp - 0xe8]
    rsi = t193;

    // 0x14151374d: sub rdi, r9
    rdi = t194;

    // 0x141513755: mov rcx, rsi
    rcx = v5094;

    // 0x141513758: sub rcx, r9
    rcx = t195;

    // 0x14151375b: sub rcx, rdi
    rcx = v5117;

    // 0x141513768: add r11, rcx
    r11 = t196;

    // 0x141513775: xor r14, r8
    r14 = t197;

    // 0x141513778: imul r14, r8
    r14 = t198;

    // 0x14151377c: mov rcx, r14
    rcx = v5152;

    // 0x14151377f: shr rcx, 0x3c
    rcx = t199;

    // 0x141513783: mov rdx, r14
    rdx = v5152;

    // 0x141513786: shr rdx, 0x20
    rdx = t200;

    // 0x14151378a: shr rdx, cl
    rdx = t201;

    // 0x14151378d: xor rdx, r14
    rdx = t202;

    // 0x141513790: imul rdx, r8
    rdx = t203;

    // 0x141513794: xor rdx, qword ptr [rbp - 0xc8]
    rdx = t204;

    // 0x1415137a4: add r8, r9
    r8 = v5075;

    // 0x1415137a7: mov rcx, rdx
    rcx = v5192;

    // 0x1415137aa: sub rcx, r9
    rcx = t205;

    // 0x1415137ad: sub rcx, rdi
    rcx = v5215;

    // 0x1415137b0: sub rcx, r11
    rcx = v5223;

    // 0x1415137bd: sub rdi, r8
    rdi = t206;

    // 0x1415137c0: mov r10, qword ptr [rbp - 0x38]
    r10 = v4110;

    // 0x1415137c8: sub rcx, rdi
    rcx = v5231;

    // 0x1415137d5: add r9, rcx
    r9 = t207;

    // 0x1415137d8: add r8, qword ptr [rbp - 0x10]
    r8 = t208;

    // 0x1415137dc: add r8, rdi
    r8 = v5273;

    // 0x1415137e9: add r14, r8
    r14 = t209;

    // 0x1415137ec: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4078;

    // 0x1415137f7: add r14, r9
    r14 = v5291;

    // 0x1415137fa: or rax, qword ptr [rbp - 0x28]
    rax = v4834;

    // 0x1415137fe: mov r9, r12
    r9 = v4892;

    // 0x141513801: or rax, r12
    rax = v5313;

    // 0x141513804: or rax, r11
    rax = v5322;

    // 0x141513807: or rax, qword ptr [rbp - 0xa8]
    rax = v5329;

    // 0x14151380e: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2971;

    // 0x141513812: mov r8, qword ptr [rbp - 0x98]
    r8 = v4232;

    // 0x141513819: sub rdi, r8
    rdi = t210;

    // 0x14151381c: imul rax, rdi
    rax = t211;

    // 0x141513820: mov r12, qword ptr [rbp - 0x30]
    r12 = v2673;

    // 0x141513828: add rax, r8
    rax = t212;

    // 0x141513839: or rdi, qword ptr [rbp - 0x50]
    rdi = v2840;

    // 0x14151383d: mov rax, qword ptr [rbp - 0xb0]
    rax = v4177;

    // 0x14151384c: mov rax, qword ptr [rbp - 0x90]
    rax = v4271;

    // 0x141513853: sub r8, rax
    r8 = v5345;

    // 0x141513856: or rdi, r10
    rdi = v5402;

    // 0x141513859: or rdi, r9
    rdi = v5432;

    // 0x14151385c: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4023;

    // 0x141513863: or rdi, r10
    rdi = v5439;

    // 0x141513866: or rdi, r11
    rdi = v5448;

    // 0x141513869: imul r8, rdi
    r8 = v5424;

    // 0x14151386d: add r8, rax
    r8 = v5462;

    // 0x141513882: imul r8, rbx
    r8 = t213;

    // 0x141513886: imul r15, rdi
    r15 = v5025;

    // 0x14151388a: add r15, r8
    r15 = t214;

    // 0x14151388d: mov rax, qword ptr [rbp - 0xb8]
    rax = v4258;

    // 0x1415138a5: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v4245;

    // 0x1415138d0: or rax, r11
    rax = v5563;

    // 0x1415138d7: imul rax, r8
    rax = v5527;

    // 0x1415138fd: add rdi, r13
    rdi = t215;

    // 0x14151390e: sub rax, rdi
    rax = v5637;

    // 0x141513916: add rax, rdi
    rax = v5633;

    // 0x141513919: sub rsi, rax
    rsi = v5094;

    // 0x141513926: add rdi, rsi
    rdi = t216;

    // 0x141513938: sub r8, rax
    r8 = v5681;

    // 0x14151393b: sub r8, rdi
    r8 = v5683;

    // 0x14151393e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4110;

    // 0x141513946: sub rdx, rax
    rdx = v5192;

    // 0x141513949: sub rdx, rdi
    rdx = v5705;

    // 0x14151394c: sub rdx, r8
    rdx = v5713;

    // 0x141513959: add rsi, rdx
    rsi = t217;

    // 0x14151395c: add rax, qword ptr [rbp - 0x10]
    rax = v4219;

    // 0x141513960: add rax, rdi
    rax = v5739;

    // 0x141513963: add rax, r8
    rax = v5747;

    // 0x141513977: add rdx, rsi
    rdx = v5765;

    // 0x141513982: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3552;

    // 0x141513994: mov rdi, r10
    rdi = v5446;

    // 0x141513997: or rdi, r9
    rdi = v5320;

    // 0x1415139a4: add rax, rdx
    rax = v5813;

    // 0x1415139ab: sub rdx, rdi
    rdx = v5800;

    // 0x1415139b8: add rax, rdx
    rax = v5835;

    // 0x1415139bf: sub rdx, rax
    rdx = v5827;

    // 0x1415139c2: mov rsi, rdx
    rsi = v5849;

    // 0x1415139cf: add rdx, rsi
    rdx = v5859;

    // 0x1415139d6: add rdi, qword ptr [rbp - 0xf0]
    rdi = v4200;

    // 0x1415139dd: add rdi, rax
    rdi = v5873;

    // 0x1415139e0: add rdi, rdx
    rdi = v5881;

    // 0x1415139f0: add rax, r14
    rax = t218;

    // 0x1415139fa: pop rbp
    rbp = v2057;

    // 0x1403d13d8: mov rsp, r12
    rsp = v5359;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5372;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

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
    rax = v5409;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v5466;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v5495;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d13e8: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t219;
    *(uint8_t*)0x7fff001fee4e = t220;
    *(uint8_t*)0x7fff001fee4d = t221;
    *(uint8_t*)0x7fff001fee4c = t222;
    *(uint8_t*)0x7fff001fee4b = t223;
    *(uint8_t*)0x7fff001fee4a = t224;
    *(uint8_t*)0x7fff001fee49 = t225;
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
    *(uint8_t*)0x7fff001fee77 = t226;
    *(uint8_t*)0x7fff001fee76 = t227;
    *(uint8_t*)0x7fff001fee75 = t228;
    *(uint8_t*)0x7fff001fee74 = t229;
    *(uint8_t*)0x7fff001fee73 = t230;
    *(uint8_t*)0x7fff001fee72 = t231;
    *(uint8_t*)0x7fff001fee71 = t232;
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
    *(uint8_t*)0x7fff001fee97 = t233;
    *(uint8_t*)0x7fff001fee96 = t234;
    *(uint8_t*)0x7fff001fee95 = t235;
    *(uint8_t*)0x7fff001fee94 = t236;
    *(uint8_t*)0x7fff001fee93 = t237;
    *(uint8_t*)0x7fff001fee92 = t238;
    *(uint8_t*)0x7fff001fee91 = t239;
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
    *(uint8_t*)0x7fff001feecf = t240;
    *(uint8_t*)0x7fff001feece = t241;
    *(uint8_t*)0x7fff001feecd = t242;
    *(uint8_t*)0x7fff001feecc = t243;
    *(uint8_t*)0x7fff001feecb = t244;
    *(uint8_t*)0x7fff001feeca = t245;
    *(uint8_t*)0x7fff001feec9 = t246;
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
    *(uint8_t*)0x7fff001fee27 = t247;
    *(uint8_t*)0x7fff001fee26 = t248;
    *(uint8_t*)0x7fff001fee25 = t249;
    *(uint8_t*)0x7fff001fee24 = t250;
    *(uint8_t*)0x7fff001fee23 = t251;
    *(uint8_t*)0x7fff001fee22 = t252;
    *(uint8_t*)0x7fff001fee21 = t253;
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
    *(uint8_t*)0x7fff001fef2f = t254;
    *(uint8_t*)0x7fff001fef2e = t255;
    *(uint8_t*)0x7fff001fef2d = t256;
    *(uint8_t*)0x7fff001fef2c = t257;
    *(uint8_t*)0x7fff001fef2b = t258;
    *(uint8_t*)0x7fff001fef2a = t259;
    *(uint8_t*)0x7fff001fef29 = t260;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t261;
    *(uint8_t*)0x7fff001fef3e = t262;
    *(uint8_t*)0x7fff001fef3d = t263;
    *(uint8_t*)0x7fff001fef3c = t264;
    *(uint8_t*)0x7fff001fef3b = t265;
    *(uint8_t*)0x7fff001fef3a = t266;
    *(uint8_t*)0x7fff001fef39 = t267;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t268;
    *(uint8_t*)0x7fff001fef46 = t269;
    *(uint8_t*)0x7fff001fef45 = t270;
    *(uint8_t*)0x7fff001fef44 = t271;
    *(uint8_t*)0x7fff001fef43 = t272;
    *(uint8_t*)0x7fff001fef42 = t273;
    *(uint8_t*)0x7fff001fef41 = t274;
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
    *(uint8_t*)0x7fff001fef67 = t275;
    *(uint8_t*)0x7fff001fef66 = t276;
    *(uint8_t*)0x7fff001fef65 = t277;
    *(uint8_t*)0x7fff001fef64 = t278;
    *(uint8_t*)0x7fff001fef63 = t279;
    *(uint8_t*)0x7fff001fef62 = t280;
    *(uint8_t*)0x7fff001fef61 = t281;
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
    *(uint8_t*)0x7fff001fef97 = t282;
    *(uint8_t*)0x7fff001fef96 = t283;
    *(uint8_t*)0x7fff001fef95 = t284;
    *(uint8_t*)0x7fff001fef94 = t285;
    *(uint8_t*)0x7fff001fef93 = t286;
    *(uint8_t*)0x7fff001fef92 = t287;
    *(uint8_t*)0x7fff001fef91 = t288;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t289;
    *(uint8_t*)0x7fff001fef9e = t290;
    *(uint8_t*)0x7fff001fef9d = t291;
    *(uint8_t*)0x7fff001fef9c = t292;
    *(uint8_t*)0x7fff001fef9b = t293;
    *(uint8_t*)0x7fff001fef9a = t294;
    *(uint8_t*)0x7fff001fef99 = t295;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t296;
    *(uint8_t*)0x7fff001fefb6 = t297;
    *(uint8_t*)0x7fff001fefb5 = t298;
    *(uint8_t*)0x7fff001fefb4 = t299;
    *(uint8_t*)0x7fff001fefb3 = t300;
    *(uint8_t*)0x7fff001fefb2 = t301;
    *(uint8_t*)0x7fff001fefb1 = t302;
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

    // 0x1403a0648: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14000ba7a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14000ba8b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141512f7e: push rbp
    *(uint8_t*)0x7fff001fee37 = t275;
    *(uint8_t*)0x7fff001fee36 = t276;
    *(uint8_t*)0x7fff001fee35 = t277;
    *(uint8_t*)0x7fff001fee34 = t278;
    *(uint8_t*)0x7fff001fee33 = t279;
    *(uint8_t*)0x7fff001fee32 = t280;
    *(uint8_t*)0x7fff001fee31 = t281;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141512f93: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t303;
    *(uint8_t*)0x7fff001fee26 = t304;
    *(uint8_t*)0x7fff001fee25 = t305;
    *(uint8_t*)0x7fff001fee24 = t306;
    *(uint8_t*)0x7fff001fee23 = t307;
    *(uint8_t*)0x7fff001fee22 = t308;
    *(uint8_t*)0x7fff001fee21 = t309;
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x141512fa9: cmp r15, rax
    *(bytes<0>*)<sym> = 0x699858724b7466ef;

    // 0x141512fac: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141512fbc: cmp r15, rax
    *(bytes<0>*)<sym> = 0xdb4ccb6e9c5fa155;

    // 0x141512fc2: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2840;

    // 0x141512fd2: cmp r15, rax
    *(bytes<0>*)<sym> = 0x699858724b7466f0;

    // 0x141512fd8: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2870;

    // 0x141512fe9: cmp r15, rax
    *(bytes<0>*)<sym> = 0x767d6bf58dbc5b4e;

    // 0x141512ffd: cmp r15, rax
    *(bytes<0>*)<sym> = 0xdb4ccb6e9c5fa156;

    // 0x14151300c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2921;

    // 0x14151309b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t310;
    *(uint8_t*)0x7fff001fedb6 = t311;
    *(uint8_t*)0x7fff001fedb5 = t312;
    *(uint8_t*)0x7fff001fedb4 = t313;
    *(uint8_t*)0x7fff001fedb3 = t314;
    *(uint8_t*)0x7fff001fedb2 = t315;
    *(uint8_t*)0x7fff001fedb1 = t316;
    *(uint64_t*)0x7fff001fedb0 = v3082;

    // 0x1415130a9: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t317;
    *(uint8_t*)0x7fff001fedd6 = t318;
    *(uint8_t*)0x7fff001fedd5 = t319;
    *(uint8_t*)0x7fff001fedd4 = t320;
    *(uint8_t*)0x7fff001fedd3 = t321;
    *(uint8_t*)0x7fff001fedd2 = t322;
    *(uint8_t*)0x7fff001fedd1 = t323;
    *(uint64_t*)0x7fff001fedd0 = v2971;

    // 0x1415130d2: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t324;
    *(uint8_t*)0x7fff001fed5e = t325;
    *(uint8_t*)0x7fff001fed5d = t326;
    *(uint8_t*)0x7fff001fed5c = t327;
    *(uint8_t*)0x7fff001fed5b = t328;
    *(uint8_t*)0x7fff001fed5a = t329;
    *(uint8_t*)0x7fff001fed59 = t330;
    *(uint64_t*)0x7fff001fed58 = v3069;

    // 0x1415130e6: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t331;
    *(uint8_t*)0x7fff001fedbe = t332;
    *(uint8_t*)0x7fff001fedbd = t333;
    *(uint8_t*)0x7fff001fedbc = t334;
    *(uint8_t*)0x7fff001fedbb = t335;
    *(uint8_t*)0x7fff001fedba = t336;
    *(uint8_t*)0x7fff001fedb9 = t337;
    *(uint64_t*)0x7fff001fedb8 = v3182;

    // 0x141513153: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t338;
    *(uint8_t*)0x7fff001fedf6 = t339;
    *(uint8_t*)0x7fff001fedf5 = t340;
    *(uint8_t*)0x7fff001fedf4 = t341;
    *(uint8_t*)0x7fff001fedf3 = t342;
    *(uint8_t*)0x7fff001fedf2 = t343;
    *(uint8_t*)0x7fff001fedf1 = t344;
    *(uint64_t*)0x7fff001fedf0 = v3302;

    // 0x14151319a: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t345;
    *(uint8_t*)0x7fff001fed56 = t346;
    *(uint8_t*)0x7fff001fed55 = t347;
    *(uint8_t*)0x7fff001fed54 = t348;
    *(uint8_t*)0x7fff001fed53 = t349;
    *(uint8_t*)0x7fff001fed52 = t350;
    *(uint8_t*)0x7fff001fed51 = t351;
    *(uint64_t*)0x7fff001fed50 = v3258;

    // 0x1415131d0: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t352;
    *(uint8_t*)0x7fff001fed4e = t353;
    *(uint8_t*)0x7fff001fed4d = t354;
    *(uint8_t*)0x7fff001fed4c = t355;
    *(uint8_t*)0x7fff001fed4b = t356;
    *(uint8_t*)0x7fff001fed4a = t357;
    *(uint8_t*)0x7fff001fed49 = t358;
    *(uint64_t*)0x7fff001fed48 = v3327;

    // 0x1415131e4: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2919;

    // 0x141513201: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x30;
    *(uint8_t*)0x7fff001fedce = 0xa3;
    *(uint8_t*)0x7fff001fedcd = 0x55;
    *(uint8_t*)0x7fff001fedcc = 0xd0;
    *(uint8_t*)0x7fff001fedcb = 0xc7;
    *(uint8_t*)0x7fff001fedca = 0x6a;
    *(uint8_t*)0x7fff001fedc9 = 0x66;
    *(uint64_t*)0x7fff001fedc8 = v2807;

    // 0x14151320a: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x2c;

    // 0x141513213: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3552;

    // 0x141513217: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x141513260: cmp r11, rcx
    *(bytes<0>*)<sym> = t359;

    // 0x141513273: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3678;

    // 0x141513316: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t360;
    *(uint8_t*)0x7fff001fed6e = t361;
    *(uint8_t*)0x7fff001fed6d = t362;
    *(uint8_t*)0x7fff001fed6c = t363;
    *(uint8_t*)0x7fff001fed6b = t364;
    *(uint8_t*)0x7fff001fed6a = t365;
    *(uint8_t*)0x7fff001fed69 = t366;
    *(uint64_t*)0x7fff001fed68 = v3798;

    // 0x14151337d: cmp r11, rax
    *(bytes<0>*)<sym> = t367;

    // 0x141513394: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4008;

    // 0x1415133a1: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4023;

    // 0x1415133cd: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4078;

    // 0x1415133dc: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4110;

    // 0x1415133e3: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4123;

    // 0x1415133ea: movzx eax, bl
    *(bytes<0>*)<sym> = t368;
    *(bytes<0>*)<sym> = t369;

    // 0x14151341a: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4177;

    // 0x14151343a: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v4200;

    // 0x141513444: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x30;
    *(uint8_t*)0x7fff001fee26 = 0xb9;
    *(uint8_t*)0x7fff001fee25 = 0xf4;
    *(uint8_t*)0x7fff001fee24 = 0xaf;
    *(uint8_t*)0x7fff001fee23 = 0x20;
    *(uint8_t*)0x7fff001fee22 = 0xb9;
    *(uint8_t*)0x7fff001fee21 = 0x85;
    *(uint64_t*)0x7fff001fee20 = v4219;

    // 0x14151344f: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t370;
    *(uint8_t*)0x7fff001fed9e = t371;
    *(uint8_t*)0x7fff001fed9d = t372;
    *(uint8_t*)0x7fff001fed9c = t373;
    *(uint8_t*)0x7fff001fed9b = t374;
    *(uint8_t*)0x7fff001fed9a = t375;
    *(uint8_t*)0x7fff001fed99 = t376;
    *(uint64_t*)0x7fff001fed98 = v4232;

    // 0x14151345d: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4245;

    // 0x14151346b: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4258;

    // 0x141513476: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4271;

    // 0x1415134c0: mov qword ptr [rax + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v4271;

    // 0x1415134fc: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x67;
    *(uint8_t*)0x7fff001fedae = 0x20;
    *(uint8_t*)0x7fff001fedad = 0xa;
    *(uint8_t*)0x7fff001fedac = 0x25;
    *(uint8_t*)0x7fff001fedab = 0x1e;
    *(uint8_t*)0x7fff001fedaa = 0xb4;
    *(uint8_t*)0x7fff001feda9 = 0x6a;
    *(uint64_t*)0x7fff001feda8 = v4395;

    // 0x141513512: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0xc7;
    *(uint8_t*)0x7fff001fee16 = 0xad;
    *(uint8_t*)0x7fff001fee15 = 0xe9;
    *(uint8_t*)0x7fff001fee14 = 0x41;
    *(uint8_t*)0x7fff001fee13 = 0x1b;
    *(uint8_t*)0x7fff001fee12 = 0xab;
    *(uint8_t*)0x7fff001fee11 = 0xa2;
    *(uint64_t*)0x7fff001fee10 = v4424;

    // 0x14151351a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xff;
    *(uint8_t*)0x7fff001fee1e = 0xff;
    *(uint8_t*)0x7fff001fee1d = 0xff;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0xff;
    *(uint8_t*)0x7fff001fee1a = 0xff;
    *(uint8_t*)0x7fff001fee19 = 0xff;
    *(uint64_t*)0x7fff001fee18 = v4443;

    // 0x14151352c: movdqu xmmword ptr [rax + r8], xmm0
    *(uint8_t*)0x7fff001fed3f = 0xff;
    *(uint8_t*)0x7fff001fed3e = 0xff;
    *(uint8_t*)0x7fff001fed3d = 0xff;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0xff;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint8_t*)0x7fff001fed38 = 0xff;
    *(uint8_t*)0x7fff001fed37 = 0xc7;
    *(uint8_t*)0x7fff001fed36 = 0xad;
    *(uint8_t*)0x7fff001fed35 = 0xe9;
    *(uint8_t*)0x7fff001fed34 = 0x41;
    *(uint8_t*)0x7fff001fed33 = 0x1b;
    *(uint8_t*)0x7fff001fed32 = 0xab;
    *(uint8_t*)0x7fff001fed31 = 0xa2;
    *(uint128_t*)0x7fff001fed30 = 0xffffffffffffffffc7ade9411baba2e8;

    // 0x141513655: cmp r11, rcx
    *(bytes<0>*)<sym> = t377;

    // 0x14151365b: and eax, edx
    *(bytes<0>*)<sym> = t378;

    // 0x141513824: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t379;
    *(uint8_t*)0x7fff001fee46 = t380;
    *(uint8_t*)0x7fff001fee45 = t381;
    *(uint8_t*)0x7fff001fee44 = t382;
    *(uint8_t*)0x7fff001fee43 = t383;
    *(uint8_t*)0x7fff001fee42 = t384;
    *(uint8_t*)0x7fff001fee41 = t385;
    *(uint64_t*)0x7fff001fee40 = v5305;

    // 0x14151382b: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t386;
    *(uint8_t*)0x7fff001fee4e = t387;
    *(uint8_t*)0x7fff001fee4d = t388;
    *(uint8_t*)0x7fff001fee4c = t389;
    *(uint8_t*)0x7fff001fee4b = t390;
    *(uint8_t*)0x7fff001fee4a = t391;
    *(uint8_t*)0x7fff001fee49 = t392;
    *(uint64_t*)0x7fff001fee48 = v5372;

    // 0x141513844: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5409;

    // 0x141513870: mov qword ptr [r12 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t393;
    *(uint8_t*)0x7fff001fef96 = t394;
    *(uint8_t*)0x7fff001fef95 = t395;
    *(uint8_t*)0x7fff001fef94 = t396;
    *(uint8_t*)0x7fff001fef93 = t397;
    *(uint8_t*)0x7fff001fef92 = t398;
    *(uint8_t*)0x7fff001fef91 = t399;
    *(uint64_t*)0x7fff001fef90 = v5466;

    // 0x1415138bf: mov qword ptr [r12 + 0x158], r15
    *(uint8_t*)0x7fff001fef9f = t400;
    *(uint8_t*)0x7fff001fef9e = t401;
    *(uint8_t*)0x7fff001fef9d = t402;
    *(uint8_t*)0x7fff001fef9c = t403;
    *(uint8_t*)0x7fff001fef9b = t404;
    *(uint8_t*)0x7fff001fef9a = t405;
    *(uint8_t*)0x7fff001fef99 = t406;
    *(uint64_t*)0x7fff001fef98 = v5495;

    // 0x1415138e3: mov qword ptr [r12 + 0x168], rbx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v5593;

    // 0x1415138eb: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v5585;

    // 0x14151397a: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x6d;
    *(uint8_t*)0x7fff001fefde = 0xa7;
    *(uint8_t*)0x7fff001fefdd = 0xe2;
    *(uint8_t*)0x7fff001fefdc = 0x3a;
    *(uint8_t*)0x7fff001fefdb = 0xb0;
    *(uint8_t*)0x7fff001fefda = 0x61;
    *(uint8_t*)0x7fff001fefd9 = 0xaf;
    *(uint64_t*)0x7fff001fefd8 = v5777;

    // 0x1403d13db: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x13;
    *(uint64_t*)0x7fff001fee38 = 0x1403d13e0;

    // 0x1403d13e8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x13;
    *(uint64_t*)0x7fff001feff8 = 0x1403d13ec;

    // 0x4896: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
