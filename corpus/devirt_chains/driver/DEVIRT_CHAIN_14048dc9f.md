# Devirtualized pseudocode — chain driver_14048dc9f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048dc9f` |
| seed | `0x226b5c686e8290fa` |
| insns_emulated | `1044` |
| expected_insns | `845` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 942 |
| raw mem_writes | 1153 |
| stmts after lifting | 2095 |
| constant-only writes before fold | 1312 |
| constant-only writes after fold  | 1312 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 703 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xaae69a091b80e9fc
   r13 = 0x0
   rsp = 0x7fff001fef30
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2809 + v2792)
    t2 = (v2907 - v2899)
    t3 = (v2917 + v2909)
    t4 = (v2927 + v2899)
    t5 = (v3034 ^ v3032)
    t6 = (v3036 * v3032)
    t7 = (v3047 >> 0x3c)
    t8 = (v3056 >> 0x20)
    t9 = (v3058 >> (zext<64>(extract<7:0>(v3049)) & 0x3f))
   t10 = (v3065 ^ v3043)
   t11 = (v3095 * v3032)
   t12 = (v3108 ^ v3106)
   t13 = (v3112 * v3106)
   t14 = (v3123 >> 0x3c)
   t15 = (v3132 >> 0x20)
   t16 = (v3134 >> (zext<64>(extract<7:0>(v3125)) & 0x3f))
   t17 = (v3141 ^ v3119)
   t18 = (v3148 * v3106)
   t19 = (v3155 ^ v3102)
   t20 = (v3170 ^ v3168)
   t21 = (v3183 * v3168)
   t22 = (v3194 >> 0x3c)
   t23 = (v3203 >> 0x20)
   t24 = (v3205 >> (zext<64>(extract<7:0>(v3196)) & 0x3f))
   t25 = (v3219 ^ v3159)
   t26 = (v3212 ^ v3190)
   t27 = (v3239 * v3168)
   t28 = (v3246 ^ v3166)
   t29 = (v3270 ^ v3268)
   t30 = (v3272 * v3268)
   t31 = (v3283 >> 0x3c)
   t32 = (v3292 >> 0x20)
   t33 = (v3294 >> (zext<64>(extract<7:0>(v3285)) & 0x3f))
   t34 = (v3308 ^ v3250)
   t35 = (v3301 ^ v3279)
   t36 = (v3317 * v3268)
   t37 = (v3324 ^ v3166)
   t38 = (v3367 ^ v3360)
   t39 = concat(0x0, ((v3381 == 1) ? 0x1 : 0x0))
   t40 = (v3400 ^ v3398)
   t41 = (v3402 * v3398)
   t42 = (v3413 >> 0x3c)
   t43 = (v3422 >> 0x20)
   t44 = (v3424 >> (zext<64>(extract<7:0>(v3415)) & 0x3f))
   t45 = (v3440 ^ v3438)
   t46 = (v3442 * v3438)
   t47 = (v3453 >> 0x3c)
   t48 = (v3462 >> 0x20)
   t49 = (v3464 >> (zext<64>(extract<7:0>(v3455)) & 0x3f))
   t50 = (v3431 ^ v3409)
   t51 = (v3478 * v3398)
   t52 = (v3471 ^ v3449)
   t53 = (v3489 * v3438)
   t54 = (v3485 ^ v3496)
   t55 = (v3507 ^ v3500)
   t56 = (v3518 ^ v3516)
   t57 = (v3520 * v3516)
   t58 = (v3531 >> 0x3c)
   t59 = (v3540 >> 0x20)
   t60 = (v3542 >> (zext<64>(extract<7:0>(v3533)) & 0x3f))
   t61 = (v3549 ^ v3527)
   t62 = (v3556 * v3516)
   t63 = (v3563 ^ v3496)
   t64 = (v3585 ^ v3567)
   t65 = (v3587 | v3509)
   t66 = concat(0x968e59256dce33, ((v3612 == 1) ? 0x1 : 0x0))
   t67 = (v3618 ^ v3616)
   t68 = (v3620 * v3616)
   t69 = (v3631 >> 0x3c)
   t70 = (v3640 >> 0x20)
   t71 = (v3642 >> (zext<64>(extract<7:0>(v3633)) & 0x3f))
   t72 = (v3649 ^ v3627)
   t73 = (v3656 * v3616)
   t74 = (v3663 ^ v3496)
   t75 = concat(0x0, ((v3689 == 1) ? 0x1 : 0x0))
   t76 = (v3717 ^ v3715)
   t77 = (v3719 * v3715)
   t78 = (v3730 >> 0x3c)
   t79 = (v3739 >> 0x20)
   t80 = (v3741 >> (zext<64>(extract<7:0>(v3732)) & 0x3f))
   t81 = (v3757 ^ v3755)
   t82 = (v3759 * v3755)
   t83 = (v3770 >> 0x3c)
   t84 = (v3779 >> 0x20)
   t85 = (v3781 >> (zext<64>(extract<7:0>(v3772)) & 0x3f))
   t86 = (v3748 ^ v3726)
   t87 = (v3795 * v3715)
   t88 = (v3788 ^ v3766)
   t89 = (v3806 * v3755)
   t90 = (v3813 ^ v3802)
   t91 = (v3824 ^ v3817)
   t92 = (v3846 ^ v3833)
   t93 = (v3848 * v3833)
   t94 = (v3859 >> 0x3c)
   t95 = (v3868 >> 0x20)
   t96 = (v3870 >> (zext<64>(extract<7:0>(v3861)) & 0x3f))
   t97 = (v3877 ^ v3855)
   t98 = (v3884 * v3833)
   t99 = (v3891 ^ v3802)
  t100 = (v3913 ^ v3895)
  t101 = (v3915 | v3826)
  t102 = concat(extract<63:8>(v3826), ((v3940 == 1) ? 0x1 : 0x0))
  t103 = (v3946 ^ v3944)
  t104 = (v3948 * v3944)
  t105 = (v3959 >> 0x3c)
  t106 = (v3968 >> 0x20)
  t107 = (v3970 >> (zext<64>(extract<7:0>(v3961)) & 0x3f))
  t108 = (v3977 ^ v3955)
  t109 = (v3984 * v3944)
  t110 = concat(extract<63:8>(v3826), 0x0)
  t111 = (v3991 ^ v3802)
  t112 = concat(0x0, ((v4017 == 1) ? 0x1 : 0x0))
  t113 = (v3310 | v3221)
  t114 = concat(extract<63:8>(v3802), 0x1)
  t115 = (v3376 | v4043)
  t116 = concat(extract<63:8>(v4074), ((v4079 == 0) ? 0x1 : 0x0))
  t117 = concat(extract<63:8>(v4074), (((v4079 == 0) ? 0x1 : 0x0) | 0x1))
  t118 = concat(extract<63:8>(v4074), ((((v4079 == 0) ? 0x1 : 0x0) | 0x1) & 0x31))
  t119 = zext<?>(v4173)
  t120 = (v4183 * v4176)
  t121 = (v4189 + v4185)
  t122 = (v4210 * v4176)
  t123 = (v4216 + v4212)
  t124 = (v4582 * v2050)
  t125 = (v4226 * v2049)
  t126 = concat(0x7857f6da5df56e, ((v5847 == 1) ? 0x1 : 0x0))
  t127 = (v5862 ^ v5860)
  t128 = (v5864 * v5860)
  t129 = (v5875 >> 0x3c)
  t130 = (v5884 >> 0x20)
  t131 = (v5888 >> (zext<64>(extract<7:0>(v5877)) & 0x3f))
  t132 = (v5895 ^ v5886)
  t133 = (v5911 * v5860)
  t134 = (v5918 ^ v3166)
  t135 = (v5947 + v5939)
  t136 = (v5975 ^ v5971)
  t137 = (v5977 * v5971)
  t138 = (v5988 >> 0x3c)
  t139 = (v5997 >> 0x20)
  t140 = (v5999 >> (zext<64>(extract<7:0>(v5990)) & 0x3f))
  t141 = (v6006 ^ v5984)
  t142 = (v6013 * v5971)
  t143 = (v6020 ^ v3496)
  t144 = (v5973 ^ v6074)
  t145 = (v6076 * v6074)
  t146 = (v6087 >> 0x3c)
  t147 = (v6096 >> 0x20)
  t148 = (v6098 >> (zext<64>(extract<7:0>(v6089)) & 0x3f))
  t149 = (v6112 + v6066)
  t150 = (v6105 ^ v6083)
  t151 = (v6122 * v6074)
  t152 = (v6129 ^ v3802)
  t153 = (v6202 + v6194)
  t154 = (v5922 - v5699)
  t155 = (v6269 + v6261)
  t156 = (v6354 - v6347)
  t157 = (v6356 + v6364)
  t158 = (v6458 - v6393)
  t159 = (v6460 + v6451)
  t160 = (v6498 + v6490)
  t161 = (v6745 - v6743)
  t162 = (v6755 + v6747)
  t163 = (v6133 - v6743)
  t164 = (v6787 + v6779)
  t165 = extract<63:56>(v2048)
  t166 = extract<55:48>(v2048)
  t167 = extract<47:40>(v2048)
  t168 = extract<39:32>(v2048)
  t169 = extract<31:24>(v2048)
  t170 = extract<23:16>(v2048)
  t171 = extract<15:8>(v2048)
  t172 = extract<63:56>(v2050)
  t173 = extract<55:48>(v2050)
  t174 = extract<47:40>(v2050)
  t175 = extract<39:32>(v2050)
  t176 = extract<31:24>(v2050)
  t177 = extract<23:16>(v2050)
  t178 = extract<15:8>(v2050)
  t179 = extract<63:56>(v2054)
  t180 = extract<55:48>(v2054)
  t181 = extract<47:40>(v2054)
  t182 = extract<39:32>(v2054)
  t183 = extract<31:24>(v2054)
  t184 = extract<23:16>(v2054)
  t185 = extract<15:8>(v2054)
  t186 = extract<63:56>(v2058)
  t187 = extract<55:48>(v2058)
  t188 = extract<47:40>(v2058)
  t189 = extract<39:32>(v2058)
  t190 = extract<31:24>(v2058)
  t191 = extract<23:16>(v2058)
  t192 = extract<15:8>(v2058)
  t193 = extract<63:56>(v2056)
  t194 = extract<55:48>(v2056)
  t195 = extract<47:40>(v2056)
  t196 = extract<39:32>(v2056)
  t197 = extract<31:24>(v2056)
  t198 = extract<23:16>(v2056)
  t199 = extract<15:8>(v2056)
  t200 = extract<63:56>(v2051)
  t201 = extract<55:48>(v2051)
  t202 = extract<47:40>(v2051)
  t203 = extract<39:32>(v2051)
  t204 = extract<31:24>(v2051)
  t205 = extract<23:16>(v2051)
  t206 = extract<15:8>(v2051)
  t207 = extract<63:56>(v2053)
  t208 = extract<55:48>(v2053)
  t209 = extract<47:40>(v2053)
  t210 = extract<39:32>(v2053)
  t211 = extract<31:24>(v2053)
  t212 = extract<23:16>(v2053)
  t213 = extract<15:8>(v2053)
  t214 = extract<63:56>(v2055)
  t215 = extract<55:48>(v2055)
  t216 = extract<47:40>(v2055)
  t217 = extract<39:32>(v2055)
  t218 = extract<31:24>(v2055)
  t219 = extract<23:16>(v2055)
  t220 = extract<15:8>(v2055)
  t221 = extract<63:56>(v2057)
  t222 = extract<55:48>(v2057)
  t223 = extract<47:40>(v2057)
  t224 = extract<39:32>(v2057)
  t225 = extract<31:24>(v2057)
  t226 = extract<23:16>(v2057)
  t227 = extract<15:8>(v2057)
  t228 = extract<63:56>(v2403)
  t229 = extract<55:48>(v2403)
  t230 = extract<47:40>(v2403)
  t231 = extract<39:32>(v2403)
  t232 = extract<31:24>(v2403)
  t233 = extract<23:16>(v2403)
  t234 = extract<15:8>(v2403)
  t235 = extract<63:56>(v2059)
  t236 = extract<55:48>(v2059)
  t237 = extract<47:40>(v2059)
  t238 = extract<39:32>(v2059)
  t239 = extract<31:24>(v2059)
  t240 = extract<23:16>(v2059)
  t241 = extract<15:8>(v2059)
  t242 = extract<63:56>(v2049)
  t243 = extract<55:48>(v2049)
  t244 = extract<47:40>(v2049)
  t245 = extract<39:32>(v2049)
  t246 = extract<31:24>(v2049)
  t247 = extract<23:16>(v2049)
  t248 = extract<15:8>(v2049)
  t249 = extract<63:56>(v2792)
  t250 = extract<55:48>(v2792)
  t251 = extract<47:40>(v2792)
  t252 = extract<39:32>(v2792)
  t253 = extract<31:24>(v2792)
  t254 = extract<23:16>(v2792)
  t255 = extract<15:8>(v2792)
  t256 = extract<63:56>(v2931)
  t257 = extract<55:48>(v2931)
  t258 = extract<47:40>(v2931)
  t259 = extract<39:32>(v2931)
  t260 = extract<31:24>(v2931)
  t261 = extract<23:16>(v2931)
  t262 = extract<15:8>(v2931)
  t263 = extract<63:56>(v3110)
  t264 = extract<55:48>(v3110)
  t265 = extract<47:40>(v3110)
  t266 = extract<39:32>(v3110)
  t267 = extract<31:24>(v3110)
  t268 = extract<23:16>(v3110)
  t269 = extract<15:8>(v3110)
  t270 = extract<63:56>(v3221)
  t271 = extract<55:48>(v3221)
  t272 = extract<47:40>(v3221)
  t273 = extract<39:32>(v3221)
  t274 = extract<31:24>(v3221)
  t275 = extract<23:16>(v3221)
  t276 = extract<15:8>(v3221)
  t277 = extract<63:56>(v3166)
  t278 = extract<55:48>(v3166)
  t279 = extract<47:40>(v3166)
  t280 = extract<39:32>(v3166)
  t281 = extract<31:24>(v3166)
  t282 = extract<23:16>(v3166)
  t283 = extract<15:8>(v3166)
  t284 = extract<63:56>(v3496)
  t285 = extract<55:48>(v3496)
  t286 = extract<47:40>(v3496)
  t287 = extract<39:32>(v3496)
  t288 = extract<31:24>(v3496)
  t289 = extract<23:16>(v3496)
  t290 = extract<15:8>(v3496)
  t291 = (v3674 - v3681)
  t292 = extract<63:56>(v3396)
  t293 = extract<55:48>(v3396)
  t294 = extract<47:40>(v3396)
  t295 = extract<39:32>(v3396)
  t296 = extract<31:24>(v3396)
  t297 = extract<23:16>(v3396)
  t298 = extract<15:8>(v3396)
  t299 = extract<63:56>(v3802)
  t300 = extract<55:48>(v3802)
  t301 = extract<47:40>(v3802)
  t302 = extract<39:32>(v3802)
  t303 = extract<31:24>(v3802)
  t304 = extract<23:16>(v3802)
  t305 = extract<15:8>(v3802)
  t306 = (v4002 - v4009)
  t307 = extract<63:56>(v4043)
  t308 = extract<55:48>(v4043)
  t309 = extract<47:40>(v4043)
  t310 = extract<39:32>(v4043)
  t311 = extract<31:24>(v4043)
  t312 = extract<23:16>(v4043)
  t313 = extract<15:8>(v4043)
  t314 = ((((v4079 == 0) ? 0x1 : 0x0) | 0x1) & 0x31)
  t315 = zext<?>(v4172)
  t316 = extract<63:56>(v4191)
  t317 = extract<55:48>(v4191)
  t318 = extract<47:40>(v4191)
  t319 = extract<39:32>(v4191)
  t320 = extract<31:24>(v4191)
  t321 = extract<23:16>(v4191)
  t322 = extract<15:8>(v4191)
  t323 = extract<63:56>(v4584)
  t324 = extract<55:48>(v4584)
  t325 = extract<47:40>(v4584)
  t326 = extract<39:32>(v4584)
  t327 = extract<31:24>(v4584)
  t328 = extract<23:16>(v4584)
  t329 = extract<15:8>(v4584)
  t330 = extract<63:56>(v4599)
  t331 = extract<55:48>(v4599)
  t332 = extract<47:40>(v4599)
  t333 = extract<39:32>(v4599)
  t334 = extract<31:24>(v4599)
  t335 = extract<23:16>(v4599)
  t336 = extract<15:8>(v4599)
  t337 = extract<63:56>(v5275)
  t338 = extract<55:48>(v5275)
  t339 = extract<47:40>(v5275)
  t340 = extract<39:32>(v5275)
  t341 = extract<31:24>(v5275)
  t342 = extract<23:16>(v5275)
  t343 = extract<15:8>(v5275)
  t344 = extract<63:56>(v6024)
  t345 = extract<55:48>(v6024)
  t346 = extract<47:40>(v6024)
  t347 = extract<39:32>(v6024)
  t348 = extract<31:24>(v6024)
  t349 = extract<23:16>(v6024)
  t350 = extract<15:8>(v6024)
  t351 = extract<63:56>(v6620)
  t352 = extract<55:48>(v6620)
  t353 = extract<47:40>(v6620)
  t354 = extract<39:32>(v6620)
  t355 = extract<31:24>(v6620)
  t356 = extract<23:16>(v6620)
  t357 = extract<15:8>(v6620)
  t358 = extract<63:56>(v6728)
  t359 = extract<55:48>(v6728)
  t360 = extract<47:40>(v6728)
  t361 = extract<39:32>(v6728)
  t362 = extract<31:24>(v6728)
  t363 = extract<23:16>(v6728)
  t364 = extract<15:8>(v6728)
  t365 = extract<63:56>(v7086)
  t366 = extract<55:48>(v7086)
  t367 = extract<47:40>(v7086)
  t368 = extract<39:32>(v7086)
  t369 = extract<31:24>(v7086)
  t370 = extract<23:16>(v7086)
  t371 = extract<15:8>(v7086)
  t372 = extract<63:56>(v7062)
  t373 = extract<55:48>(v7062)
  t374 = extract<47:40>(v7062)
  t375 = extract<39:32>(v7062)
  t376 = extract<31:24>(v7062)
  t377 = extract<23:16>(v7062)
  t378 = extract<15:8>(v7062)
  t379 = extract<63:56>(v7070)
  t380 = extract<55:48>(v7070)
  t381 = extract<47:40>(v7070)
  t382 = extract<39:32>(v7070)
  t383 = extract<31:24>(v7070)
  t384 = extract<23:16>(v7070)
  t385 = extract<15:8>(v7070)
  t386 = extract<63:56>(v7102)
  t387 = extract<55:48>(v7102)
  t388 = extract<47:40>(v7102)
  t389 = extract<39:32>(v7102)
  t390 = extract<31:24>(v7102)
  t391 = extract<23:16>(v7102)
  t392 = extract<15:8>(v7102)
  t393 = extract<63:56>(v7100)
  t394 = extract<55:48>(v7100)
  t395 = extract<47:40>(v7100)
  t396 = extract<39:32>(v7100)
  t397 = extract<31:24>(v7100)
  t398 = extract<23:16>(v7100)
  t399 = extract<15:8>(v7100)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141523786: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141521896: mov rbp, rsp
    rbp = v2770;

    // 0x1415218a0: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1415218af: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1415218f3: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x141521911: add rax, rdx
    rax = t1;

    // 0x14152191b: sub rdx, rax
    rdx = t2;

    // 0x141521928: add rsi, rdx
    rsi = t3;

    // 0x14152192b: imul rsi, rcx
    rsi = v2919;

    // 0x14152192f: add rsi, rax
    rsi = t4;

    // 0x141521966: mov r11, rcx
    r11 = v2990;

    // 0x141521994: mov r8, r9
    r8 = v2876;

    // 0x141521997: xor r8, rdi
    r8 = t5;

    // 0x14152199a: imul r8, rdi
    r8 = t6;

    // 0x14152199e: mov rcx, r8
    rcx = v3043;

    // 0x1415219a1: shr rcx, 0x3c
    rcx = t7;

    // 0x1415219a5: mov r10, r8
    r10 = v3043;

    // 0x1415219a8: shr r10, 0x20
    r10 = t8;

    // 0x1415219ac: shr r10, cl
    r10 = t9;

    // 0x1415219b3: add rax, rsi
    rax = v2952;

    // 0x1415219ba: xor r10, r8
    r10 = t10;

    // 0x1415219bd: imul r10, rdi
    r10 = t11;

    // 0x1415219cb: mov rdi, r9
    rdi = v2876;

    // 0x1415219ce: mov rbx, r9
    rbx = v2876;

    // 0x1415219d1: xor rdi, rsi
    rdi = t12;

    // 0x1415219d4: imul rdi, rsi
    rdi = t13;

    // 0x1415219d8: mov rcx, rdi
    rcx = v3119;

    // 0x1415219db: shr rcx, 0x3c
    rcx = t14;

    // 0x1415219df: mov r8, rdi
    r8 = v3119;

    // 0x1415219e2: shr r8, 0x20
    r8 = t15;

    // 0x1415219e6: shr r8, cl
    r8 = t16;

    // 0x1415219e9: xor r8, rdi
    r8 = t17;

    // 0x1415219ec: imul r8, rsi
    r8 = t18;

    // 0x1415219f0: xor r8, r10
    r8 = t19;

    // 0x1415219f3: mov r11, r10
    r11 = v3102;

    // 0x141521a00: mov r10, rbx
    r10 = v3110;

    // 0x141521a07: xor r10, r9
    r10 = t20;

    // 0x141521a0a: imul r10, r9
    r10 = t21;

    // 0x141521a0e: mov rcx, r10
    rcx = v3190;

    // 0x141521a11: shr rcx, 0x3c
    rcx = t22;

    // 0x141521a15: mov rsi, r10
    rsi = v3190;

    // 0x141521a18: shr rsi, 0x20
    rsi = t23;

    // 0x141521a1c: shr rsi, cl
    rsi = t24;

    // 0x141521a29: xor rcx, r8
    rcx = t25;

    // 0x141521a30: xor rsi, r10
    rsi = t26;

    // 0x141521a33: imul rsi, r9
    rsi = t27;

    // 0x141521a37: xor rsi, r11
    rsi = t28;

    // 0x141521a4b: mov r9, rbx
    r9 = v3110;

    // 0x141521a4e: xor r9, r8
    r9 = t29;

    // 0x141521a51: imul r9, r8
    r9 = t30;

    // 0x141521a55: mov rcx, r9
    rcx = v3279;

    // 0x141521a58: shr rcx, 0x3c
    rcx = t31;

    // 0x141521a5c: mov r10, r9
    r10 = v3279;

    // 0x141521a5f: shr r10, 0x20
    r10 = t32;

    // 0x141521a63: shr r10, cl
    r10 = t33;

    // 0x141521a70: xor rdx, rsi
    rdx = t34;

    // 0x141521a73: xor r10, r9
    r10 = t35;

    // 0x141521a76: imul r10, r8
    r10 = t36;

    // 0x141521a7e: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141521a8d: xor r10, r11
    r10 = t37;

    // 0x141521a9c: xor rdi, r10
    rdi = t38;

    // 0x141521a9f: sete al
    rax = t39;

    // 0x141521aa9: mov r12, qword ptr [r12 + 0x50]
    r12 = v2054;

    // 0x141521ab8: mov r11, r12
    r11 = v3396;

    // 0x141521abb: xor r11, r10
    r11 = t40;

    // 0x141521abe: imul r11, r10
    r11 = t41;

    // 0x141521ac2: mov rcx, r11
    rcx = v3409;

    // 0x141521ac5: shr rcx, 0x3c
    rcx = t42;

    // 0x141521ac9: mov r9, r11
    r9 = v3409;

    // 0x141521acc: shr r9, 0x20
    r9 = t43;

    // 0x141521ad0: shr r9, cl
    r9 = t44;

    // 0x141521add: mov r14, r12
    r14 = v3396;

    // 0x141521ae0: xor r14, rbx
    r14 = t45;

    // 0x141521ae3: imul r14, rbx
    r14 = t46;

    // 0x141521ae7: mov rcx, r14
    rcx = v3449;

    // 0x141521aea: shr rcx, 0x3c
    rcx = t47;

    // 0x141521aee: mov rsi, r14
    rsi = v3449;

    // 0x141521af1: shr rsi, 0x20
    rsi = t48;

    // 0x141521af5: shr rsi, cl
    rsi = t49;

    // 0x141521af8: xor r9, r11
    r9 = t50;

    // 0x141521afb: imul r9, r10
    r9 = t51;

    // 0x141521aff: xor rsi, r14
    rsi = t52;

    // 0x141521b02: imul rsi, rbx
    rsi = t53;

    // 0x141521b06: xor r9, rsi
    r9 = t54;

    // 0x141521b13: xor r10, r9
    r10 = t55;

    // 0x141521b20: mov r11, r12
    r11 = v3396;

    // 0x141521b23: xor r11, r9
    r11 = t56;

    // 0x141521b26: imul r11, r9
    r11 = t57;

    // 0x141521b2a: mov rcx, r11
    rcx = v3527;

    // 0x141521b2d: shr rcx, 0x3c
    rcx = t58;

    // 0x141521b31: mov rbx, r11
    rbx = v3527;

    // 0x141521b34: shr rbx, 0x20
    rbx = t59;

    // 0x141521b38: shr rbx, cl
    rbx = t60;

    // 0x141521b3b: xor rbx, r11
    rbx = t61;

    // 0x141521b3e: imul rbx, r9
    rbx = t62;

    // 0x141521b42: xor rbx, rsi
    rbx = t63;

    // 0x141521b56: xor rcx, rbx
    rcx = t64;

    // 0x141521b59: mov rax, qword ptr [rbp - 8]
    rax = v2863;

    // 0x141521b60: mov rbx, r13
    rbx = v2805;

    // 0x141521b66: or rcx, r10
    rcx = t65;

    // 0x141521b69: sete r9b
    r9 = t66;

    // 0x141521b77: mov r11, r12
    r11 = v3396;

    // 0x141521b7a: xor r11, r10
    r11 = t67;

    // 0x141521b7d: imul r11, r10
    r11 = t68;

    // 0x141521b81: mov rcx, r11
    rcx = v3627;

    // 0x141521b84: shr rcx, 0x3c
    rcx = t69;

    // 0x141521b88: mov r14, r11
    r14 = v3627;

    // 0x141521b8b: shr r14, 0x20
    r14 = t70;

    // 0x141521b8f: shr r14, cl
    r14 = t71;

    // 0x141521b92: xor r14, r11
    r14 = t72;

    // 0x141521b95: imul r14, r10
    r14 = t73;

    // 0x141521b9c: xor r14, rsi
    r14 = t74;

    // 0x141521bb2: sete r13b
    r13 = t75;

    // 0x141521bcb: mov r10, r12
    r10 = v3396;

    // 0x141521bce: xor r10, r9
    r10 = t76;

    // 0x141521bd1: imul r10, r9
    r10 = t77;

    // 0x141521bd5: mov rcx, r10
    rcx = v3726;

    // 0x141521bd8: shr rcx, 0x3c
    rcx = t78;

    // 0x141521bdc: mov rax, r10
    rax = v3726;

    // 0x141521bdf: shr rax, 0x20
    rax = t79;

    // 0x141521be3: shr rax, cl
    rax = t80;

    // 0x141521bf0: mov r14, r12
    r14 = v3396;

    // 0x141521bf3: xor r14, r11
    r14 = t81;

    // 0x141521bf6: imul r14, r11
    r14 = t82;

    // 0x141521bfa: mov rcx, r14
    rcx = v3766;

    // 0x141521bfd: shr rcx, 0x3c
    rcx = t83;

    // 0x141521c01: mov r15, r14
    r15 = v3766;

    // 0x141521c04: shr r15, 0x20
    r15 = t84;

    // 0x141521c08: shr r15, cl
    r15 = t85;

    // 0x141521c0b: xor rax, r10
    rax = t86;

    // 0x141521c0e: imul rax, r9
    rax = t87;

    // 0x141521c12: xor r15, r14
    r15 = t88;

    // 0x141521c15: imul r15, r11
    r15 = t89;

    // 0x141521c19: xor r15, rax
    r15 = t90;

    // 0x141521c26: xor r10, r15
    r10 = t91;

    // 0x141521c3a: mov r11, r12
    r11 = v3396;

    // 0x141521c3d: xor r11, r9
    r11 = t92;

    // 0x141521c40: imul r11, r9
    r11 = t93;

    // 0x141521c44: mov rcx, r11
    rcx = v3855;

    // 0x141521c47: shr rcx, 0x3c
    rcx = t94;

    // 0x141521c4b: mov r14, r11
    r14 = v3855;

    // 0x141521c4e: shr r14, 0x20
    r14 = t95;

    // 0x141521c52: shr r14, cl
    r14 = t96;

    // 0x141521c55: xor r14, r11
    r14 = t97;

    // 0x141521c58: imul r14, r9
    r14 = t98;

    // 0x141521c5c: xor r14, rax
    r14 = t99;

    // 0x141521c70: xor rcx, r14
    rcx = t100;

    // 0x141521c73: mov rsi, rbx
    rsi = v3598;

    // 0x141521c79: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2833;

    // 0x141521c80: or rcx, r10
    rcx = t101;

    // 0x141521c83: sete r10b
    r10 = t102;

    // 0x141521c91: mov r14, r12
    r14 = v3396;

    // 0x141521c94: xor r14, r11
    r14 = t103;

    // 0x141521c97: imul r14, r11
    r14 = t104;

    // 0x141521c9b: mov rcx, r14
    rcx = v3955;

    // 0x141521c9e: shr rcx, 0x3c
    rcx = t105;

    // 0x141521ca2: mov r15, r14
    r15 = v3955;

    // 0x141521ca5: shr r15, 0x20
    r15 = t106;

    // 0x141521ca9: shr r15, cl
    r15 = t107;

    // 0x141521cac: xor r15, r14
    r15 = t108;

    // 0x141521caf: imul r15, r11
    r15 = t109;

    // 0x141521cb3: and r10b, bl
    r10 = t110;

    // 0x141521cb6: xor r15, rax
    r15 = t111;

    // 0x141521ccc: sete r11b
    r11 = t112;

    // 0x141521cdb: or rdx, qword ptr [rbp - 0x38]
    rdx = t113;

    // 0x141521cea: mov al, byte ptr [rbp - 0x20]
    rax = t114;

    // 0x141521cef: or rdi, rdx
    rdi = t115;

    // 0x141521cf2: setne dil
    rdi = t116;

    // 0x141521cf6: or dil, al
    rdi = t117;

    // 0x141521cf9: and dil, cl
    rdi = t118;

    // 0x141521d04: mov rdx, r11
    rdx = v4025;

    // 0x141521d07: or rdx, rcx
    rdx = v4097;

    // 0x141521d19: mov r8, rcx
    r8 = v4130;

    // 0x141521d1c: or r8, r13
    r8 = v3697;

    // 0x141521d26: mov rcx, rdx
    rcx = v4112;

    // 0x141521d29: or rcx, r8
    rcx = v4145;

    // 0x141521d2c: movzx edx, dil
    rdx = t119;

    // 0x141521d30: or rcx, rdx
    rcx = v4174;

    // 0x141521d3d: imul rdx, rcx
    rdx = t120;

    // 0x141521d4b: add rax, rdx
    rax = t121;

    // 0x141521d5c: imul rdx, rcx
    rdx = t122;

    // 0x141521d6a: add rcx, rdx
    rcx = t123;

    // 0x141521d6d: mov r14, rcx
    r14 = v4218;

    // 0x141521d7d: mov rax, qword ptr [rbp - 0x10]
    rax = v3076;

    // 0x141521d84: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x141521da2: mov rdx, rsi
    rdx = v3922;

    // 0x141521dad: sub rcx, r13
    rcx = v4270;

    // 0x141521dbd: add r13, qword ptr [rbp - 0x30]
    r13 = v3341;

    // 0x141521dc5: add r13, rax
    r13 = v4300;

    // 0x141521dfb: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141521e0d: add rsi, rcx
    rsi = v4384;

    // 0x141521e14: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x141521e21: mov r10, r15
    r10 = v4411;

    // 0x141521e27: mov r11, r15
    r11 = v4411;

    // 0x141521e38: mov rcx, rdi
    rcx = v4440;

    // 0x141521e46: add rcx, rdx
    rcx = v4453;

    // 0x141521e50: mov r8, r9
    r8 = v4465;

    // 0x141521e57: add r8, rcx
    r8 = v4457;

    // 0x141521e6f: add rax, r8
    rax = v4503;

    // 0x141521e72: mov rsi, rax
    rsi = v4505;

    // 0x141521e75: sub rax, rbx
    rax = v4505;

    // 0x141521e94: mov r10, r15
    r10 = v4411;

    // 0x141521ea5: mov r9, qword ptr [rbp - 0x20]
    r9 = v4191;

    // 0x141521ea9: imul r9, qword ptr [r12 + 0x30]
    r9 = t124;

    // 0x141521eb3: imul r14, qword ptr [r12 + 0x170]
    r14 = t125;

    // 0x141521ec6: mov r9, rcx
    r9 = v4457;

    // 0x141521ed6: mov rdi, r8
    rdi = v4478;

    // 0x141521eec: mov r11, r8
    r11 = v4635;

    // 0x141521f48: mov rdi, r15
    rdi = v4411;

    // 0x141521f59: mov rax, rdi
    rax = v4821;

    // 0x141521f5f: mov r8, rax
    r8 = v4832;

    // 0x141521f8f: mov rax, rcx
    rax = v4868;

    // 0x141521f95: mov r15, rax
    r15 = v4896;

    // 0x141521f98: mov rsi, rdx
    rsi = v4897;

    // 0x141521f9d: add r15, r8
    r15 = v4837;

    // 0x141521fce: mov rdx, r15
    rdx = v4913;

    // 0x141521fd5: mov rcx, r15
    rcx = v4913;

    // 0x14152201c: mov rax, r15
    rax = v4913;

    // 0x141522066: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2673;

    // 0x14152206a: mov r11, qword ptr [rdx]
    r11 = v2710;

    // 0x141522071: mov rdx, qword ptr [rdx + 8]
    rdx = v2048;

    // 0x141522083: mov r8, qword ptr [rbp - 0x40]
    r8 = v2931;

    // 0x14152209b: mov rax, qword ptr [rbp - 8]
    rax = v5102;

    // 0x1415220ba: sub r14, r12
    r14 = v4811;

    // 0x1415220c5: add r12, qword ptr [rbp - 0x10]
    r12 = v4392;

    // 0x1415220d6: add rax, r14
    rax = v5411;

    // 0x1415220f1: mov r9, qword ptr [rbp - 0x30]
    r9 = v4411;

    // 0x1415220f5: mov rsi, r9
    rsi = v5442;

    // 0x1415220f8: xor rsi, rdx
    rsi = v5440;

    // 0x1415220ff: mov rcx, rsi
    rcx = v5453;

    // 0x141522106: mov rax, rsi
    rax = v5453;

    // 0x14152211d: mov r8, r9
    r8 = v5442;

    // 0x141522120: xor r8, rdi
    r8 = v5489;

    // 0x141522127: mov rcx, r8
    rcx = v5500;

    // 0x14152212e: mov rsi, r8
    rsi = v5500;

    // 0x141522143: mov r10, rsi
    r10 = v5540;

    // 0x141522150: mov rsi, r9
    rsi = v5442;

    // 0x141522153: mov rdi, r9
    rdi = v5442;

    // 0x141522156: xor rdi, rdx
    rdi = v5546;

    // 0x14152215d: mov rcx, rdi
    rcx = v5559;

    // 0x141522164: mov r9, rdi
    r9 = v5559;

    // 0x14152218f: mov rdi, rsi
    rdi = v5548;

    // 0x141522192: xor rdi, rdx
    rdi = v5615;

    // 0x141522199: mov rcx, rdi
    rcx = v5626;

    // 0x1415221a0: mov r9, rdi
    r9 = v5626;

    // 0x1415221d1: mov r12, r10
    r12 = v5682;

    // 0x1415221eb: mov r9, rsi
    r9 = v5548;

    // 0x1415221ee: xor r9, r8
    r9 = v5728;

    // 0x1415221f5: mov rcx, r9
    rcx = v5739;

    // 0x1415221fc: mov r10, r9
    r10 = v5739;

    // 0x14152222b: mov r13, qword ptr [rbp - 0x60]
    r13 = v4268;

    // 0x14152222f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2990;

    // 0x141522240: sub rdi, rdx
    rdi = v5827;

    // 0x14152224f: sete al
    rax = t126;

    // 0x141522261: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3110;

    // 0x141522265: xor rsi, r9
    rsi = t127;

    // 0x141522268: imul rsi, r9
    rsi = t128;

    // 0x14152226c: mov rcx, rsi
    rcx = v5871;

    // 0x14152226f: shr rcx, 0x3c
    rcx = t129;

    // 0x141522273: mov rax, rsi
    rax = v5871;

    // 0x141522276: mov r8, rsi
    r8 = v5871;

    // 0x141522279: shr rax, 0x20
    rax = t130;

    // 0x14152227d: shr rax, cl
    rax = t131;

    // 0x141522280: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3383;

    // 0x141522289: xor rax, r8
    rax = t132;

    // 0x14152228c: imul rax, r9
    rax = t133;

    // 0x141522290: xor rax, qword ptr [rbp - 0xc0]
    rax = t134;

    // 0x141522297: add rdi, rdx
    rdi = v5812;

    // 0x14152229a: mov rcx, rax
    rcx = v5922;

    // 0x14152229d: sub rcx, rdi
    rcx = v5937;

    // 0x1415222aa: add rdx, rcx
    rdx = t135;

    // 0x1415222b1: mov rbx, rsi
    rbx = v5904;

    // 0x1415222b4: add rdx, rdi
    rdx = v5929;

    // 0x1415222c1: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3396;

    // 0x1415222c8: mov r9, rsi
    r9 = v5973;

    // 0x1415222cb: xor r9, rdi
    r9 = t136;

    // 0x1415222ce: imul r9, rdi
    r9 = t137;

    // 0x1415222d2: mov rcx, r9
    rcx = v5984;

    // 0x1415222d5: shr rcx, 0x3c
    rcx = t138;

    // 0x1415222d9: mov r8, r9
    r8 = v5984;

    // 0x1415222dc: shr r8, 0x20
    r8 = t139;

    // 0x1415222e0: shr r8, cl
    r8 = t140;

    // 0x1415222e3: xor r8, r9
    r8 = t141;

    // 0x1415222e6: imul r8, rdi
    r8 = t142;

    // 0x1415222ea: xor r8, qword ptr [rbp - 0xa8]
    r8 = t143;

    // 0x1415222ff: sub r9, rdx
    r9 = v6042;

    // 0x141522307: mov rdi, r8
    rdi = v6024;

    // 0x14152230a: sub rdi, rdx
    rdi = v6056;

    // 0x14152230d: sub rdi, r9
    rdi = v6058;

    // 0x14152231a: xor rsi, r10
    rsi = t144;

    // 0x14152231d: imul rsi, r10
    rsi = t145;

    // 0x141522321: mov rcx, rsi
    rcx = v6083;

    // 0x141522324: shr rcx, 0x3c
    rcx = t146;

    // 0x141522328: mov r14, rsi
    r14 = v6083;

    // 0x14152232b: shr r14, 0x20
    r14 = t147;

    // 0x14152232f: shr r14, cl
    r14 = t148;

    // 0x14152233c: add rcx, rdi
    rcx = t149;

    // 0x14152233f: xor r14, rsi
    r14 = t150;

    // 0x141522342: imul r14, r10
    r14 = t151;

    // 0x141522346: xor r14, qword ptr [rbp - 0xa0]
    r14 = t152;

    // 0x141522356: add rsi, rdx
    rsi = v5963;

    // 0x141522359: mov r10, r14
    r10 = v6133;

    // 0x14152235c: sub r10, rdx
    r10 = v6154;

    // 0x14152235f: sub r10, r9
    r10 = v6156;

    // 0x141522362: sub r10, rcx
    r10 = v6164;

    // 0x14152236f: sub rcx, rsi
    rcx = v6180;

    // 0x141522377: sub r10, rcx
    r10 = v6172;

    // 0x141522384: add rdx, r10
    rdx = t153;

    // 0x141522387: add rsi, r11
    rsi = v5262;

    // 0x14152238a: add rsi, rcx
    rsi = v6212;

    // 0x14152239f: add rsi, rdx
    rsi = v6234;

    // 0x1415223a6: sub rax, r12
    rax = t154;

    // 0x1415223b3: add r9, rax
    r9 = t155;

    // 0x1415223d2: add rax, rdi
    rax = v6289;

    // 0x1415223dd: sub rdi, rax
    rdi = v6285;

    // 0x1415223ea: add r11, rdi
    r11 = v6322;

    // 0x1415223f1: or rbx, r13
    rbx = v5820;

    // 0x1415223fe: mov r8, qword ptr [rbp - 0x60]
    r8 = v4268;

    // 0x141522405: mov r12, qword ptr [rbp - 0x80]
    r12 = v5275;

    // 0x141522409: sub r12, r10
    r12 = t156;

    // 0x141522416: add r12, rdx
    r12 = t157;

    // 0x141522438: add r10, r15
    r10 = v6347;

    // 0x14152244f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5292;

    // 0x141522456: sub rsi, rcx
    rsi = v6425;

    // 0x141522469: mov rax, qword ptr [rbp - 0xe0]
    rax = v2792;

    // 0x141522470: sub rax, r10
    rax = t158;

    // 0x141522473: add rax, rdx
    rax = t159;

    // 0x141522476: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4145;

    // 0x141522481: sub rax, rcx
    rax = v6468;

    // 0x141522484: sub rax, rsi
    rax = v6482;

    // 0x141522491: add rdx, rax
    rdx = t160;

    // 0x141522494: add r15, rcx
    r15 = v6419;

    // 0x141522497: sub r12, r15
    r12 = v6366;

    // 0x14152249a: add rcx, r10
    rcx = v6393;

    // 0x14152249d: sub r12, rsi
    r12 = v6516;

    // 0x1415224a0: add rcx, rsi
    rcx = v6524;

    // 0x1415224a3: mov r15, qword ptr [rbp - 0x68]
    r15 = v4097;

    // 0x1415224ab: sub r12, rdx
    r12 = v6532;

    // 0x1415224ae: add rcx, rdx
    rcx = v6540;

    // 0x1415224be: mov r10, qword ptr [rbp - 0x58]
    r10 = v4025;

    // 0x1415224c6: add rax, r12
    rax = v6572;

    // 0x1415224c9: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x1415224cd: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6242;

    // 0x1415224da: mov rax, qword ptr [rbp - 0x20]
    rax = v4584;

    // 0x1415224e3: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4411;

    // 0x141522507: add rax, rdx
    rax = v6633;

    // 0x14152250a: sub rcx, rdx
    rcx = v6647;

    // 0x14152250d: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4791;

    // 0x141522514: add rdx, rcx
    rdx = v6667;

    // 0x14152251b: add rax, rdx
    rax = v6677;

    // 0x14152251e: sub rcx, rdx
    rcx = v6659;

    // 0x141522521: add rcx, qword ptr [rbp - 8]
    rcx = v5363;

    // 0x14152252d: add rcx, rax
    rcx = v6681;

    // 0x141522538: mov rax, qword ptr [rbp - 0xb0]
    rax = v4599;

    // 0x141522547: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5682;

    // 0x14152254b: lea rax, [rsi + r9]
    rax = v6741;

    // 0x14152254f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6024;

    // 0x141522553: sub rdx, rax
    rdx = t161;

    // 0x141522560: add rcx, rdx
    rcx = t162;

    // 0x141522563: sub r14, rax
    r14 = t163;

    // 0x141522566: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3697;

    // 0x14152256e: sub r14, rcx
    r14 = v6765;

    // 0x14152257b: add rax, r14
    rax = t164;

    // 0x141522582: add rsi, r9
    rsi = v6797;

    // 0x141522585: add rsi, rcx
    rsi = v6805;

    // 0x141522599: add rcx, rax
    rcx = v6823;

    // 0x1415225a4: sub rdi, r11
    rdi = v6314;

    // 0x1415225b1: add r9, rdi
    r9 = v6862;

    // 0x1415225b9: sub rdi, r9
    rdi = v6854;

    // 0x1415225c6: add rax, rdi
    rax = v6884;

    // 0x1415225cd: sub rdi, rax
    rdi = v6876;

    // 0x1415225da: add rcx, rdi
    rcx = v6906;

    // 0x1415225e1: sub rdi, rcx
    rdi = v6898;

    // 0x1415225ee: add rdx, rdi
    rdx = v6928;

    // 0x1415225fc: add r13, qword ptr [rbp - 0xd0]
    r13 = v4371;

    // 0x141522603: add r13, qword ptr [rbp - 0x48]
    r13 = v6950;

    // 0x141522607: add r13, r11
    r13 = v6958;

    // 0x14152260a: add r13, r9
    r13 = v6966;

    // 0x14152260d: add r13, rax
    r13 = v6974;

    // 0x141522610: add r13, rcx
    r13 = v6982;

    // 0x141522613: add r13, rdx
    r13 = v6990;

    // 0x14152262e: pop rbp
    rbp = v2057;

    // 0x1403f52bb: mov rsp, r12
    rsp = v6594;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6586;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6620;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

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
    rax = v6709;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6728;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140194594: mov rbx, rcx
    rbx = v7050;

    // 0x1401945a1: mov rdx, rcx
    rdx = v7050;

    // 0x1401945a8: mov r14, rdx
    r14 = v7214;

    // 0x1401945af: mov rcx, rdx
    rcx = v7214;

    // 0x1401945b9: movabs r15, 0x7e84f4fb0fba471a
    r15 = 0x7e84f4fb0fba471a;

    // 0x1401945d4: xor r14, rbx
    r14 = 0x917f98bb667932a4;

    // 0x1401945e2: neg r12
    r12 = 0xaae69a091b80e9fc;

    // 0x1401945e9: lock cmpxchg dword ptr [rcx + r12], esi
    rax = v7286;

    // 0x14014ff78: mov rsi, r8
    rsi = v7448;

    // 0x14014ff7b: mov rax, rcx
    rax = v7464;

    // 0x14014ff88: mov r10, rsi
    r10 = v7555;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7563;

    // 0x14014ff96: mov rcx, r10
    rcx = v7563;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7431;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x16e1723a0c476b42;

    // 0x14014ffb1: or rax, r9
    rax = v7457;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x140150006: mov rdx, rax
    rdx = v7619;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef30;

    // 0x140097d91: mov r9, rdx
    r9 = v7682;

    // 0x140097d94: mov rax, rcx
    rax = v7659;

    // 0x140097da1: mov r10, rcx
    r10 = v7659;

    // 0x140097da8: mov rsi, r10
    rsi = v7740;

    // 0x140097daf: mov rcx, r10
    rcx = v7740;

    // 0x140097db6: shr rsi, cl
    rsi = v7746;

    // 0x140097ddb: xor rcx, rax
    rcx = 0x1;

    // 0x140097df6: xor r11, rax
    r11 = 0x3;

    // 0x140097e11: xor rsi, rax
    rsi = 0x2;

    // 0x140097e14: mov r10, rcx
    r10 = v7795;

    // 0x140097e1c: mov rax, r10
    rax = v7832;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t165;
    *(uint8_t*)0x7fff001fee4e = t166;
    *(uint8_t*)0x7fff001fee4d = t167;
    *(uint8_t*)0x7fff001fee4c = t168;
    *(uint8_t*)0x7fff001fee4b = t169;
    *(uint8_t*)0x7fff001fee4a = t170;
    *(uint8_t*)0x7fff001fee49 = t171;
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
    *(uint8_t*)0x7fff001fee77 = t172;
    *(uint8_t*)0x7fff001fee76 = t173;
    *(uint8_t*)0x7fff001fee75 = t174;
    *(uint8_t*)0x7fff001fee74 = t175;
    *(uint8_t*)0x7fff001fee73 = t176;
    *(uint8_t*)0x7fff001fee72 = t177;
    *(uint8_t*)0x7fff001fee71 = t178;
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
    *(uint8_t*)0x7fff001fee97 = t179;
    *(uint8_t*)0x7fff001fee96 = t180;
    *(uint8_t*)0x7fff001fee95 = t181;
    *(uint8_t*)0x7fff001fee94 = t182;
    *(uint8_t*)0x7fff001fee93 = t183;
    *(uint8_t*)0x7fff001fee92 = t184;
    *(uint8_t*)0x7fff001fee91 = t185;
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
    *(uint8_t*)0x7fff001feecf = t186;
    *(uint8_t*)0x7fff001feece = t187;
    *(uint8_t*)0x7fff001feecd = t188;
    *(uint8_t*)0x7fff001feecc = t189;
    *(uint8_t*)0x7fff001feecb = t190;
    *(uint8_t*)0x7fff001feeca = t191;
    *(uint8_t*)0x7fff001feec9 = t192;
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
    *(uint8_t*)0x7fff001fee27 = t193;
    *(uint8_t*)0x7fff001fee26 = t194;
    *(uint8_t*)0x7fff001fee25 = t195;
    *(uint8_t*)0x7fff001fee24 = t196;
    *(uint8_t*)0x7fff001fee23 = t197;
    *(uint8_t*)0x7fff001fee22 = t198;
    *(uint8_t*)0x7fff001fee21 = t199;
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
    *(uint8_t*)0x7fff001fef2f = t200;
    *(uint8_t*)0x7fff001fef2e = t201;
    *(uint8_t*)0x7fff001fef2d = t202;
    *(uint8_t*)0x7fff001fef2c = t203;
    *(uint8_t*)0x7fff001fef2b = t204;
    *(uint8_t*)0x7fff001fef2a = t205;
    *(uint8_t*)0x7fff001fef29 = t206;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t207;
    *(uint8_t*)0x7fff001fef3e = t208;
    *(uint8_t*)0x7fff001fef3d = t209;
    *(uint8_t*)0x7fff001fef3c = t210;
    *(uint8_t*)0x7fff001fef3b = t211;
    *(uint8_t*)0x7fff001fef3a = t212;
    *(uint8_t*)0x7fff001fef39 = t213;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t214;
    *(uint8_t*)0x7fff001fef46 = t215;
    *(uint8_t*)0x7fff001fef45 = t216;
    *(uint8_t*)0x7fff001fef44 = t217;
    *(uint8_t*)0x7fff001fef43 = t218;
    *(uint8_t*)0x7fff001fef42 = t219;
    *(uint8_t*)0x7fff001fef41 = t220;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t221;
    *(uint8_t*)0x7fff001fef66 = t222;
    *(uint8_t*)0x7fff001fef65 = t223;
    *(uint8_t*)0x7fff001fef64 = t224;
    *(uint8_t*)0x7fff001fef63 = t225;
    *(uint8_t*)0x7fff001fef62 = t226;
    *(uint8_t*)0x7fff001fef61 = t227;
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
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t228;
    *(uint8_t*)0x7fff001fef96 = t229;
    *(uint8_t*)0x7fff001fef95 = t230;
    *(uint8_t*)0x7fff001fef94 = t231;
    *(uint8_t*)0x7fff001fef93 = t232;
    *(uint8_t*)0x7fff001fef92 = t233;
    *(uint8_t*)0x7fff001fef91 = t234;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t235;
    *(uint8_t*)0x7fff001fef9e = t236;
    *(uint8_t*)0x7fff001fef9d = t237;
    *(uint8_t*)0x7fff001fef9c = t238;
    *(uint8_t*)0x7fff001fef9b = t239;
    *(uint8_t*)0x7fff001fef9a = t240;
    *(uint8_t*)0x7fff001fef99 = t241;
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
    *(uint8_t*)0x7fff001fefb7 = t242;
    *(uint8_t*)0x7fff001fefb6 = t243;
    *(uint8_t*)0x7fff001fefb5 = t244;
    *(uint8_t*)0x7fff001fefb4 = t245;
    *(uint8_t*)0x7fff001fefb3 = t246;
    *(uint8_t*)0x7fff001fefb2 = t247;
    *(uint8_t*)0x7fff001fefb1 = t248;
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
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14048dcb6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141523797: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1415237a8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141521895: push rbp
    *(uint8_t*)0x7fff001fee37 = t221;
    *(uint8_t*)0x7fff001fee36 = t222;
    *(uint8_t*)0x7fff001fee35 = t223;
    *(uint8_t*)0x7fff001fee34 = t224;
    *(uint8_t*)0x7fff001fee33 = t225;
    *(uint8_t*)0x7fff001fee32 = t226;
    *(uint8_t*)0x7fff001fee31 = t227;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1415218a8: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t249;
    *(uint8_t*)0x7fff001fed56 = t250;
    *(uint8_t*)0x7fff001fed55 = t251;
    *(uint8_t*)0x7fff001fed54 = t252;
    *(uint8_t*)0x7fff001fed53 = t253;
    *(uint8_t*)0x7fff001fed52 = t254;
    *(uint8_t*)0x7fff001fed51 = t255;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x1415218d0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5dd559cda3201c08;

    // 0x1415218d7: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2833;

    // 0x1415218e8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x8f4537492a584cc8;

    // 0x1415218ef: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2863;

    // 0x141521905: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x8f4537492a584cc7;

    // 0x141521932: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t256;
    *(uint8_t*)0x7fff001fedf6 = t257;
    *(uint8_t*)0x7fff001fedf5 = t258;
    *(uint8_t*)0x7fff001fedf4 = t259;
    *(uint8_t*)0x7fff001fedf3 = t260;
    *(uint8_t*)0x7fff001fedf2 = t261;
    *(uint8_t*)0x7fff001fedf1 = t262;
    *(uint64_t*)0x7fff001fedf0 = v2931;

    // 0x14152194d: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc10dbc02dc8cee53;

    // 0x141521960: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc10dbc02dc8cee54;

    // 0x141521969: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2990;

    // 0x1415219b6: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3076;

    // 0x141521a03: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t263;
    *(uint8_t*)0x7fff001fedee = t264;
    *(uint8_t*)0x7fff001feded = t265;
    *(uint8_t*)0x7fff001fedec = t266;
    *(uint8_t*)0x7fff001fedeb = t267;
    *(uint8_t*)0x7fff001fedea = t268;
    *(uint8_t*)0x7fff001fede9 = t269;
    *(uint64_t*)0x7fff001fede8 = v3110;

    // 0x141521a2c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t270;
    *(uint8_t*)0x7fff001fedfe = t271;
    *(uint8_t*)0x7fff001fedfd = t272;
    *(uint8_t*)0x7fff001fedfc = t273;
    *(uint8_t*)0x7fff001fedfb = t274;
    *(uint8_t*)0x7fff001fedfa = t275;
    *(uint8_t*)0x7fff001fedf9 = t276;
    *(uint64_t*)0x7fff001fedf8 = v3221;

    // 0x141521a3a: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t277;
    *(uint8_t*)0x7fff001fed76 = t278;
    *(uint8_t*)0x7fff001fed75 = t279;
    *(uint8_t*)0x7fff001fed74 = t280;
    *(uint8_t*)0x7fff001fed73 = t281;
    *(uint8_t*)0x7fff001fed72 = t282;
    *(uint8_t*)0x7fff001fed71 = t283;
    *(uint64_t*)0x7fff001fed70 = v3166;

    // 0x141521a7a: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x141521a89: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3341;

    // 0x141521aa2: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3383;

    // 0x141521b45: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t284;
    *(uint8_t*)0x7fff001fed8e = t285;
    *(uint8_t*)0x7fff001fed8d = t286;
    *(uint8_t*)0x7fff001fed8c = t287;
    *(uint8_t*)0x7fff001fed8b = t288;
    *(uint8_t*)0x7fff001fed8a = t289;
    *(uint8_t*)0x7fff001fed89 = t290;
    *(uint64_t*)0x7fff001fed88 = v3496;

    // 0x141521ba9: cmp r14, rcx
    *(bytes<0>*)<sym> = t291;

    // 0x141521bbd: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3697;

    // 0x141521c33: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = t292;
    *(uint8_t*)0x7fff001feda6 = t293;
    *(uint8_t*)0x7fff001feda5 = t294;
    *(uint8_t*)0x7fff001feda4 = t295;
    *(uint8_t*)0x7fff001feda3 = t296;
    *(uint8_t*)0x7fff001feda2 = t297;
    *(uint8_t*)0x7fff001feda1 = t298;
    *(uint64_t*)0x7fff001feda0 = v3396;

    // 0x141521c5f: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t299;
    *(uint8_t*)0x7fff001fed96 = t300;
    *(uint8_t*)0x7fff001fed95 = t301;
    *(uint8_t*)0x7fff001fed94 = t302;
    *(uint8_t*)0x7fff001fed93 = t303;
    *(uint8_t*)0x7fff001fed92 = t304;
    *(uint8_t*)0x7fff001fed91 = t305;
    *(uint64_t*)0x7fff001fed90 = v3802;

    // 0x141521cc3: cmp r15, rcx
    *(bytes<0>*)<sym> = t306;

    // 0x141521cd7: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4025;

    // 0x141521cdf: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t307;
    *(uint8_t*)0x7fff001fedae = t308;
    *(uint8_t*)0x7fff001fedad = t309;
    *(uint8_t*)0x7fff001fedac = t310;
    *(uint8_t*)0x7fff001fedab = t311;
    *(uint8_t*)0x7fff001fedaa = t312;
    *(uint8_t*)0x7fff001feda9 = t313;
    *(uint64_t*)0x7fff001feda8 = v4043;

    // 0x141521d00: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4097;

    // 0x141521d0a: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4112;

    // 0x141521d15: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4130;

    // 0x141521d1f: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4145;

    // 0x141521d2c: movzx edx, dil
    *(bytes<0>*)<sym> = t314;
    *(bytes<0>*)<sym> = t315;

    // 0x141521d4e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t316;
    *(uint8_t*)0x7fff001fee16 = t317;
    *(uint8_t*)0x7fff001fee15 = t318;
    *(uint8_t*)0x7fff001fee14 = t319;
    *(uint8_t*)0x7fff001fee13 = t320;
    *(uint8_t*)0x7fff001fee12 = t321;
    *(uint8_t*)0x7fff001fee11 = t322;
    *(uint64_t*)0x7fff001fee10 = v4191;

    // 0x141521dd2: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x37;
    *(uint8_t*)0x7fff001fedd6 = 0x83;
    *(uint8_t*)0x7fff001fedd5 = 0x80;
    *(uint8_t*)0x7fff001fedd4 = 0x8;
    *(uint8_t*)0x7fff001fedd3 = 0xb1;
    *(uint8_t*)0x7fff001fedd2 = 0x79;
    *(uint8_t*)0x7fff001fedd1 = 0x3e;
    *(uint64_t*)0x7fff001fedd0 = v4268;

    // 0x141521e03: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v4371;

    // 0x141521e10: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4392;

    // 0x141521eaf: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t323;
    *(uint8_t*)0x7fff001fee16 = t324;
    *(uint8_t*)0x7fff001fee15 = t325;
    *(uint8_t*)0x7fff001fee14 = t326;
    *(uint8_t*)0x7fff001fee13 = t327;
    *(uint8_t*)0x7fff001fee12 = t328;
    *(uint8_t*)0x7fff001fee11 = t329;
    *(uint64_t*)0x7fff001fee10 = v4584;

    // 0x141521ebc: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t330;
    *(uint8_t*)0x7fff001fed86 = t331;
    *(uint8_t*)0x7fff001fed85 = t332;
    *(uint8_t*)0x7fff001fed84 = t333;
    *(uint8_t*)0x7fff001fed83 = t334;
    *(uint8_t*)0x7fff001fed82 = t335;
    *(uint8_t*)0x7fff001fed81 = t336;
    *(uint64_t*)0x7fff001fed80 = v4599;

    // 0x141521ef5: cmp rdx, r9
    *(bytes<0>*)<sym> = v4453;

    // 0x141521efb: cmp r8, r9
    *(bytes<0>*)<sym> = v4635;

    // 0x141521f16: cmp rsi, rdi
    *(bytes<0>*)<sym> = v4651;

    // 0x141521f1f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141521f33: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0xe1;
    *(uint8_t*)0x7fff001fed9e = 0x9d;
    *(uint8_t*)0x7fff001fed9d = 0x4d;
    *(uint8_t*)0x7fff001fed9c = 0x24;
    *(uint8_t*)0x7fff001fed9b = 0x66;
    *(uint8_t*)0x7fff001fed9a = 0x3f;
    *(uint8_t*)0x7fff001fed99 = 0xcc;
    *(uint64_t*)0x7fff001fed98 = v4791;

    // 0x141521f75: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4411;

    // 0x141521fe4: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141521fed: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141522015: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5102;

    // 0x141522030: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141522044: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141522055: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141522063: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14152206d: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x93;
    *(uint8_t*)0x7fff001fedbe = 0x53;
    *(uint8_t*)0x7fff001fedbd = 0xcf;
    *(uint8_t*)0x7fff001fedbc = 0xf4;
    *(uint8_t*)0x7fff001fedbb = 0x7d;
    *(uint8_t*)0x7fff001fedba = 0xec;
    *(uint8_t*)0x7fff001fedb9 = 0x7b;
    *(uint64_t*)0x7fff001fedb8 = v5262;

    // 0x141522075: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t337;
    *(uint8_t*)0x7fff001fedb6 = t338;
    *(uint8_t*)0x7fff001fedb5 = t339;
    *(uint8_t*)0x7fff001fedb4 = t340;
    *(uint8_t*)0x7fff001fedb3 = t341;
    *(uint8_t*)0x7fff001fedb2 = t342;
    *(uint8_t*)0x7fff001fedb1 = t343;
    *(uint64_t*)0x7fff001fedb0 = v5275;

    // 0x14152208b: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5292;

    // 0x1415220b6: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x2;
    *(uint8_t*)0x7fff001fee2e = 0x10;
    *(uint8_t*)0x7fff001fee2d = 0x1b;
    *(uint8_t*)0x7fff001fee2c = 0x73;
    *(uint8_t*)0x7fff001fee2b = 0xc4;
    *(uint8_t*)0x7fff001fee2a = 0x9d;
    *(uint8_t*)0x7fff001fee29 = 0x53;
    *(uint64_t*)0x7fff001fee28 = v5363;

    // 0x1415220e3: mov qword ptr [rcx + r13], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x19;
    *(uint8_t*)0x7fff001ff009 = 0x45;
    *(uint64_t*)0x7fff001ff008 = v5419;

    // 0x1415221d4: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x47;
    *(uint8_t*)0x7fff001fee26 = 0x31;
    *(uint8_t*)0x7fff001fee25 = 0xde;
    *(uint8_t*)0x7fff001fee24 = 0x60;
    *(uint8_t*)0x7fff001fee23 = 0x3e;
    *(uint8_t*)0x7fff001fee22 = 0x95;
    *(uint8_t*)0x7fff001fee21 = 0xa4;
    *(uint64_t*)0x7fff001fee20 = v5682;

    // 0x14152221d: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe5fc3e8fef56873d;

    // 0x141522247: cmp qword ptr [rbp - 0x88], 0
    *(bytes<0>*)<sym> = v4043;

    // 0x1415222f1: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t344;
    *(uint8_t*)0x7fff001fee0e = t345;
    *(uint8_t*)0x7fff001fee0d = t346;
    *(uint8_t*)0x7fff001fee0c = t347;
    *(uint8_t*)0x7fff001fee0b = t348;
    *(uint8_t*)0x7fff001fee0a = t349;
    *(uint8_t*)0x7fff001fee09 = t350;
    *(uint64_t*)0x7fff001fee08 = v6024;

    // 0x1415223a2: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x1d;
    *(uint8_t*)0x7fff001fee1e = 0x9b;
    *(uint8_t*)0x7fff001fee1d = 0x93;
    *(uint8_t*)0x7fff001fee1c = 0x13;
    *(uint8_t*)0x7fff001fee1b = 0x3b;
    *(uint8_t*)0x7fff001fee1a = 0x54;
    *(uint8_t*)0x7fff001fee19 = 0x1e;
    *(uint64_t*)0x7fff001fee18 = v6242;

    // 0x1415223d9: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6299;

    // 0x1415224d1: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x1d;
    *(uint8_t*)0x7fff001fee46 = 0x9b;
    *(uint8_t*)0x7fff001fee45 = 0x93;
    *(uint8_t*)0x7fff001fee44 = 0x13;
    *(uint8_t*)0x7fff001fee43 = 0x3b;
    *(uint8_t*)0x7fff001fee42 = 0x54;
    *(uint8_t*)0x7fff001fee41 = 0x1e;
    *(uint64_t*)0x7fff001fee40 = v6596;

    // 0x1415224d5: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0xfc;
    *(uint8_t*)0x7fff001fee4e = 0x64;
    *(uint8_t*)0x7fff001fee4d = 0x50;
    *(uint8_t*)0x7fff001fee4c = 0x4d;
    *(uint8_t*)0x7fff001fee4b = 0x4c;
    *(uint8_t*)0x7fff001fee4a = 0xb8;
    *(uint8_t*)0x7fff001fee49 = 0x57;
    *(uint64_t*)0x7fff001fee48 = v6586;

    // 0x1415224de: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t351;
    *(uint8_t*)0x7fff001fee76 = t352;
    *(uint8_t*)0x7fff001fee75 = t353;
    *(uint8_t*)0x7fff001fee74 = t354;
    *(uint8_t*)0x7fff001fee73 = t355;
    *(uint8_t*)0x7fff001fee72 = t356;
    *(uint8_t*)0x7fff001fee71 = t357;
    *(uint64_t*)0x7fff001fee70 = v6620;

    // 0x141522530: mov qword ptr [r12 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v6709;

    // 0x14152253f: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t358;
    *(uint8_t*)0x7fff001fefb6 = t359;
    *(uint8_t*)0x7fff001fefb5 = t360;
    *(uint8_t*)0x7fff001fefb4 = t361;
    *(uint8_t*)0x7fff001fefb3 = t362;
    *(uint8_t*)0x7fff001fefb2 = t363;
    *(uint8_t*)0x7fff001fefb1 = t364;
    *(uint64_t*)0x7fff001fefb0 = v6728;

    // 0x14152259c: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6835;

    // 0x1403f52be: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x52;
    *(uint64_t*)0x7fff001fee38 = 0x1403f52c3;

    // 0x1403f52cb: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x52;
    *(uint64_t*)0x7fff001feff8 = 0x1403f52cf;

    // 0x140194587: push r15
    *(uint8_t*)0x7fff001feff7 = t365;
    *(uint8_t*)0x7fff001feff6 = t366;
    *(uint8_t*)0x7fff001feff5 = t367;
    *(uint8_t*)0x7fff001feff4 = t368;
    *(uint8_t*)0x7fff001feff3 = t369;
    *(uint8_t*)0x7fff001feff2 = t370;
    *(uint8_t*)0x7fff001feff1 = t371;
    *(uint64_t*)0x7fff001feff0 = v7086;

    // 0x140194589: push r14
    *(uint8_t*)0x7fff001fefef = t372;
    *(uint8_t*)0x7fff001fefee = t373;
    *(uint8_t*)0x7fff001fefed = t374;
    *(uint8_t*)0x7fff001fefec = t375;
    *(uint8_t*)0x7fff001fefeb = t376;
    *(uint8_t*)0x7fff001fefea = t377;
    *(uint8_t*)0x7fff001fefe9 = t378;
    *(uint64_t*)0x7fff001fefe8 = v7062;

    // 0x14019458b: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v7060;

    // 0x14019458d: push rsi
    *(uint8_t*)0x7fff001fefdf = t379;
    *(uint8_t*)0x7fff001fefde = t380;
    *(uint8_t*)0x7fff001fefdd = t381;
    *(uint8_t*)0x7fff001fefdc = t382;
    *(uint8_t*)0x7fff001fefdb = t383;
    *(uint8_t*)0x7fff001fefda = t384;
    *(uint8_t*)0x7fff001fefd9 = t385;
    *(uint64_t*)0x7fff001fefd8 = v7070;

    // 0x14019458e: push rdi
    *(uint8_t*)0x7fff001fefd7 = t386;
    *(uint8_t*)0x7fff001fefd6 = t387;
    *(uint8_t*)0x7fff001fefd5 = t388;
    *(uint8_t*)0x7fff001fefd4 = t389;
    *(uint8_t*)0x7fff001fefd3 = t390;
    *(uint8_t*)0x7fff001fefd2 = t391;
    *(uint8_t*)0x7fff001fefd1 = t392;
    *(uint64_t*)0x7fff001fefd0 = v7102;

    // 0x14019458f: push rbx
    *(uint8_t*)0x7fff001fefcf = t393;
    *(uint8_t*)0x7fff001fefce = t394;
    *(uint8_t*)0x7fff001fefcd = t395;
    *(uint8_t*)0x7fff001fefcc = t396;
    *(uint8_t*)0x7fff001fefcb = t397;
    *(uint8_t*)0x7fff001fefca = t398;
    *(uint8_t*)0x7fff001fefc9 = t399;
    *(uint64_t*)0x7fff001fefc8 = v7100;

    // 0x1401945e9: lock cmpxchg dword ptr [rcx + r12], esi
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = v7286;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = v7286;
    *(uint8_t*)0x140334557 = 0x0;
    *(uint8_t*)0x140334556 = 0x0;
    *(uint8_t*)0x140334555 = 0x0;
    *(uint8_t*)0x140334554 = 0x0;
    *(uint32_t*)0x140334554 = 0x0;

    // 0x14019461a: mov dword ptr [rcx + rax], edi
    *(uint8_t*)0x14033455b = 0x0;
    *(uint8_t*)0x14033455a = 0x0;
    *(uint8_t*)0x140334559 = 0x0;
    *(uint8_t*)0x140334558 = 0x1;
    *(uint32_t*)0x140334558 = 0x1;

    // 0x140194635: mov qword ptr [rcx + rax], 0
    *(uint8_t*)0x140334567 = 0x0;
    *(uint8_t*)0x140334566 = 0x0;
    *(uint8_t*)0x140334565 = 0x0;
    *(uint8_t*)0x140334564 = 0x0;
    *(uint8_t*)0x140334563 = 0x0;
    *(uint8_t*)0x140334562 = 0x0;
    *(uint8_t*)0x140334561 = 0x0;
    *(uint64_t*)0x140334560 = 0x0;

    // 0x140194655: mov dword ptr [rcx + rax], 0
    *(uint8_t*)0x14033456b = 0x0;
    *(uint8_t*)0x14033456a = 0x0;
    *(uint8_t*)0x140334569 = 0x0;
    *(uint8_t*)0x140334568 = 0x0;
    *(uint32_t*)0x140334568 = 0x0;

    // 0x1401946db: call r10
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x19;
    *(uint8_t*)0x7fff001fef99 = 0x46;
    *(uint64_t*)0x7fff001fef98 = 0x1401946de;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef97 = 0x91;
    *(uint8_t*)0x7fff001fef96 = 0x7f;
    *(uint8_t*)0x7fff001fef95 = 0x98;
    *(uint8_t*)0x7fff001fef94 = 0xbb;
    *(uint8_t*)0x7fff001fef93 = 0x66;
    *(uint8_t*)0x7fff001fef92 = 0x79;
    *(uint8_t*)0x7fff001fef91 = 0x32;
    *(uint64_t*)0x7fff001fef90 = v7258;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v7279;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v7317;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef7f = 0xfc;
    *(uint8_t*)0x7fff001fef7e = 0x64;
    *(uint8_t*)0x7fff001fef7d = 0x50;
    *(uint8_t*)0x7fff001fef7c = 0x4d;
    *(uint8_t*)0x7fff001fef7b = 0x4c;
    *(uint8_t*)0x7fff001fef7a = 0xb8;
    *(uint8_t*)0x7fff001fef79 = 0x57;
    *(uint64_t*)0x7fff001fef78 = v7208;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x40;
    *(uint8_t*)0x7fff001fef4a = 0x15;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fef47 = 0x6e;
    *(uint8_t*)0x7fff001fef46 = 0xe;
    *(uint8_t*)0x7fff001fef45 = 0xf6;
    *(uint8_t*)0x7fff001fef44 = 0x51;
    *(uint8_t*)0x7fff001fef43 = 0x5c;
    *(uint8_t*)0x7fff001fef42 = 0x70;
    *(uint8_t*)0x7fff001fef41 = 0x10;
    *(uint64_t*)0x7fff001fef40 = v7555;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v7592;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef37 = 0x16;
    *(uint8_t*)0x7fff001fef36 = 0xe1;
    *(uint8_t*)0x7fff001fef35 = 0x72;
    *(uint8_t*)0x7fff001fef34 = 0x3a;
    *(uint8_t*)0x7fff001fef33 = 0xc;
    *(uint8_t*)0x7fff001fef32 = 0x47;
    *(uint8_t*)0x7fff001fef31 = 0x6b;
    *(uint64_t*)0x7fff001fef30 = v7605;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = 0x1;
```
