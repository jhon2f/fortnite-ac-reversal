# Devirtualized pseudocode — chain bdll_1803f9728

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f9728` |
| seed | `0x8ee7e266a876cebf` |
| insns_emulated | `3172` |
| expected_insns | `499` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x37ec8784c72817a7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 497 |
| raw mem_writes | 5961 |
| stmts after lifting | 1320 |
| constant-only writes before fold | 687 |
| constant-only writes after fold  | 687 |
| byte-stores coalesced | 64 |
| stmts killed by DCE | 269 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x37ec8784c7280341
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x37ec8784c72817a9
```

## CSE common sub-expressions

```
    t1 = (v2796 ^ v2794)
    t2 = (v2798 * v2794)
    t3 = (v2809 >> 0x3c)
    t4 = (v2818 >> 0x20)
    t5 = (v2820 >> (zext<64>(extract<7:0>(v2811)) & 0x3f))
    t6 = (v2827 ^ v2805)
    t7 = (v2843 ^ v2841)
    t8 = (v2845 * v2841)
    t9 = (v2856 >> 0x3c)
   t10 = (v2865 >> 0x20)
   t11 = (v2867 >> (zext<64>(extract<7:0>(v2858)) & 0x3f))
   t12 = (v2834 * v2794)
   t13 = (v2874 ^ v2852)
   t14 = (v2885 * v2841)
   t15 = (v2892 ^ v2881)
   t16 = (v2905 ^ v2903)
   t17 = (v2907 * v2903)
   t18 = (v2918 >> 0x3c)
   t19 = (v2927 >> 0x20)
   t20 = (v2929 >> (zext<64>(extract<7:0>(v2920)) & 0x3f))
   t21 = (v2943 + v2896)
   t22 = (v2936 ^ v2914)
   t23 = (v2953 * v2903)
   t24 = (v2960 ^ v2881)
   t25 = (v2971 ^ v2964)
   t26 = (v2982 ^ v2980)
   t27 = (v2984 * v2980)
   t28 = (v2995 >> 0x3c)
   t29 = (v3004 >> 0x20)
   t30 = (v3006 >> (zext<64>(extract<7:0>(v2997)) & 0x3f))
   t31 = (v3013 ^ v2991)
   t32 = (v3020 * v2980)
   t33 = (v3027 ^ v2881)
   t34 = (v3038 ^ v3031)
   t35 = (v3040 | v2973)
   t36 = concat(0x0, ((v3059 == 1) ? 0x1 : 0x0))
   t37 = (v3065 ^ v3063)
   t38 = (v3067 * v3063)
   t39 = (v3078 >> 0x3c)
   t40 = (v3087 >> 0x20)
   t41 = (v3089 >> (zext<64>(extract<7:0>(v3080)) & 0x3f))
   t42 = (v3096 ^ v3074)
   t43 = (v3103 * v3063)
   t44 = (v3110 ^ v2881)
   t45 = concat(0x0, ((v3136 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3140)
   t47 = (v3141 * v2945)
   t48 = -(v3222)
   t49 = (v3262 ^ v3260)
   t50 = (v3264 * v3260)
   t51 = (v3275 >> 0x3c)
   t52 = (v3284 >> 0x20)
   t53 = (v3286 >> (zext<64>(extract<7:0>(v3277)) & 0x3f))
   t54 = (v3258 - v3148)
   t55 = (v3293 ^ v3271)
   t56 = (v3308 * v3260)
   t57 = (v3321 ^ v3319)
   t58 = (v3323 * v3319)
   t59 = (v3334 >> 0x3c)
   t60 = (v3343 >> 0x20)
   t61 = (v3345 >> (zext<64>(extract<7:0>(v3336)) & 0x3f))
   t62 = (v3352 ^ v3330)
   t63 = (v3359 * v3319)
   t64 = (v3366 ^ v3315)
   t65 = (v3377 ^ v3370)
   t66 = (v3388 ^ v3386)
   t67 = (v3390 * v3386)
   t68 = (v3401 >> 0x3c)
   t69 = (v3410 >> 0x20)
   t70 = (v3412 >> (zext<64>(extract<7:0>(v3403)) & 0x3f))
   t71 = (v3419 ^ v3397)
   t72 = (v3430 * v3386)
   t73 = (v3437 ^ v3315)
   t74 = (v3448 ^ v3441)
   t75 = (v3450 | v3379)
   t76 = concat(extract<63:8>(v3441), ((v3462 == 1) ? 0x1 : 0x0))
   t77 = (v3479 ^ v3477)
   t78 = (v3481 * v3477)
   t79 = (v3492 >> 0x3c)
   t80 = (v3501 >> 0x20)
   t81 = (v3503 >> (zext<64>(extract<7:0>(v3494)) & 0x3f))
   t82 = concat(0x0, (0x1 & ((v3462 == 1) ? 0x1 : 0x0)))
   t83 = (v3510 ^ v3488)
   t84 = (v3524 * v3477)
   t85 = (v3531 ^ v3315)
   t86 = (v3542 ^ v3535)
   t87 = concat(0x0, ((v3556 == 1) ? 0x1 : 0x0))
   t88 = (v3575 ^ v3573)
   t89 = (v3577 * v3573)
   t90 = (v3588 >> 0x3c)
   t91 = (v3597 >> 0x20)
   t92 = (v3599 >> (zext<64>(extract<7:0>(v3590)) & 0x3f))
   t93 = zext<?>(v3614)
   t94 = zext<?>(v3617)
   t95 = (v3606 ^ v3584)
   t96 = (v3636 * v3573)
   t97 = (v3643 ^ v3315)
   t98 = (v3654 - v3426)
   t99 = (v3664 + v3647)
  t100 = (v3666 + v3656)
  t101 = (v3674 * v3618)
  t102 = (v3656 - v3682)
  t103 = (v3777 + v3725)
  t104 = (v3682 + v3426)
  t105 = (v4111 - v3148)
  t106 = (v4134 - v4118)
  t107 = (v4152 + v4144)
  t108 = (v3148 + v4164)
  t109 = (v4118 + v4177)
  t110 = (v4224 - v4226)
  t111 = (v4256 | v3457)
  t112 = concat(extract<63:8>(v4258), ((v4263 == 0) ? 0x1 : 0x0))
  t113 = concat(extract<63:8>(v4258), (((v4263 == 0) ? 0x1 : 0x0) & 0x16))
  t114 = zext<?>(v4282)
  t115 = (v4285 * v4228)
  t116 = (v4292 + v4226)
  t117 = (v4434 & v4444)
  t118 = (v2790 >> 0x27)
  t119 = zext<?>(v4484)
  t120 = (v4436 & v4444)
  t121 = (v4508 << 0x27)
  t122 = (v4493 | v4516)
  t123 = (v4530 & v4523)
  t124 = (v4516 >> 0x2a)
  t125 = zext<?>(v4546)
  t126 = (v4539 * v4551)
  t127 = extract<127:64>((zext<?>(v4539) * 0x4a422c0000000000))
  t128 = (v4564 * v4562)
  t129 = extract<127:64>((zext<?>(v4564) * 0x1a0bdc692392908b))
  t130 = zext<?>(v4571)
  t131 = (v4566 + v4558)
  t132 = zext<?>(v4588)
  t133 = (v4580 + v4597)
  t134 = (v4597 & v4580)
  t135 = (v4601 + v4601)
  t136 = (v4599 - v4608)
  t137 = zext<?>(v4626)
  t138 = (v4634 >> 0x27)
  t139 = zext<?>(v4643)
  t140 = (v4651 & v4444)
  t141 = (v4616 & v4444)
  t142 = (v4618 & v4444)
  t143 = (v4580 >> 0x26)
  t144 = zext<?>(v4681)
  t145 = concat(0x0, (((~(v4698) & ~(v4702)) == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v4706)
  t147 = (0x26aa7 + (v4722 + v4216))
  t148 = zext<?>(v4750)
  t149 = zext<?>(v4759)
  t150 = zext<?>(v4768)
  t151 = (v4769 << 0x27)
  t152 = (v4667 + v4786)
  t153 = (v4794 + v4777)
  t154 = (v3618 | v4313)
  t155 = (v4802 * v4818)
  t156 = (v4810 - v4820)
  t157 = (v4820 + v4306)
  t158 = (v4844 + v4836)
  t159 = (v4929 - v4931)
  t160 = (v4941 + v4933)
  t161 = (v4965 + v4957)
  t162 = (v4983 + v4975)
  t163 = (v5037 * v4818)
  t164 = (v5043 * v4818)
  t165 = (v5055 + v5051)
  t166 = (v5069 + v4722)
  t167 = (v5105 + v5097)
  t168 = (v4724 + v2234)
  t169 = (v5107 + v5115)
  t170 = extract<63:56>(v2059)
  t171 = extract<55:48>(v2059)
  t172 = extract<47:40>(v2059)
  t173 = extract<39:32>(v2059)
  t174 = extract<31:24>(v2059)
  t175 = extract<23:16>(v2059)
  t176 = extract<15:8>(v2059)
  t177 = extract<63:56>(v2050)
  t178 = extract<55:48>(v2050)
  t179 = extract<47:40>(v2050)
  t180 = extract<39:32>(v2050)
  t181 = extract<31:24>(v2050)
  t182 = extract<23:16>(v2050)
  t183 = extract<15:8>(v2050)
  t184 = extract<63:56>(v2056)
  t185 = extract<55:48>(v2056)
  t186 = extract<47:40>(v2056)
  t187 = extract<39:32>(v2056)
  t188 = extract<31:24>(v2056)
  t189 = extract<23:16>(v2056)
  t190 = extract<15:8>(v2056)
  t191 = extract<63:56>(v2048)
  t192 = extract<55:48>(v2048)
  t193 = extract<47:40>(v2048)
  t194 = extract<39:32>(v2048)
  t195 = extract<31:24>(v2048)
  t196 = extract<23:16>(v2048)
  t197 = extract<15:8>(v2048)
  t198 = extract<63:56>(v2049)
  t199 = extract<55:48>(v2049)
  t200 = extract<47:40>(v2049)
  t201 = extract<39:32>(v2049)
  t202 = extract<31:24>(v2049)
  t203 = extract<23:16>(v2049)
  t204 = extract<15:8>(v2049)
  t205 = extract<63:56>(v2055)
  t206 = extract<55:48>(v2055)
  t207 = extract<47:40>(v2055)
  t208 = extract<39:32>(v2055)
  t209 = extract<31:24>(v2055)
  t210 = extract<23:16>(v2055)
  t211 = extract<15:8>(v2055)
  t212 = extract<63:56>(v2054)
  t213 = extract<55:48>(v2054)
  t214 = extract<47:40>(v2054)
  t215 = extract<39:32>(v2054)
  t216 = extract<31:24>(v2054)
  t217 = extract<23:16>(v2054)
  t218 = extract<15:8>(v2054)
  t219 = extract<63:56>(v2051)
  t220 = extract<55:48>(v2051)
  t221 = extract<47:40>(v2051)
  t222 = extract<39:32>(v2051)
  t223 = extract<31:24>(v2051)
  t224 = extract<23:16>(v2051)
  t225 = extract<15:8>(v2051)
  t226 = extract<63:56>(v2247)
  t227 = extract<55:48>(v2247)
  t228 = extract<47:40>(v2247)
  t229 = extract<39:32>(v2247)
  t230 = extract<31:24>(v2247)
  t231 = extract<23:16>(v2247)
  t232 = extract<15:8>(v2247)
  t233 = extract<63:56>(v2058)
  t234 = extract<55:48>(v2058)
  t235 = extract<47:40>(v2058)
  t236 = extract<39:32>(v2058)
  t237 = extract<31:24>(v2058)
  t238 = extract<23:16>(v2058)
  t239 = extract<15:8>(v2058)
  t240 = extract<63:56>(v2053)
  t241 = extract<55:48>(v2053)
  t242 = extract<47:40>(v2053)
  t243 = extract<39:32>(v2053)
  t244 = extract<31:24>(v2053)
  t245 = extract<23:16>(v2053)
  t246 = extract<15:8>(v2053)
  t247 = extract<63:56>(v2057)
  t248 = extract<55:48>(v2057)
  t249 = extract<47:40>(v2057)
  t250 = extract<39:32>(v2057)
  t251 = extract<31:24>(v2057)
  t252 = extract<23:16>(v2057)
  t253 = extract<15:8>(v2057)
  t254 = (v3114 - v3121)
  t255 = (extract<31:0>(v3138) & extract<31:0>(v3061))
  t256 = extract<63:56>(v3224)
  t257 = extract<55:48>(v3224)
  t258 = extract<47:40>(v3224)
  t259 = extract<39:32>(v3224)
  t260 = extract<31:24>(v3224)
  t261 = extract<23:16>(v3224)
  t262 = extract<15:8>(v3224)
  t263 = extract<63:56>(v3457)
  t264 = extract<55:48>(v3457)
  t265 = extract<47:40>(v3457)
  t266 = extract<39:32>(v3457)
  t267 = extract<31:24>(v3457)
  t268 = extract<23:16>(v3457)
  t269 = extract<15:8>(v3457)
  t270 = extract<63:56>(v3551)
  t271 = extract<55:48>(v3551)
  t272 = extract<47:40>(v3551)
  t273 = extract<39:32>(v3551)
  t274 = extract<31:24>(v3551)
  t275 = extract<23:16>(v3551)
  t276 = extract<15:8>(v3551)
  t277 = (0x1 & ((v3462 == 1) ? 0x1 : 0x0))
  t278 = zext<?>(v3613)
  t279 = (extract<31:0>(v3571) & v3614)
  t280 = extract<63:56>(v3618)
  t281 = extract<55:48>(v3618)
  t282 = extract<47:40>(v3618)
  t283 = extract<39:32>(v3618)
  t284 = extract<31:24>(v3617)
  t285 = extract<23:16>(v3617)
  t286 = extract<15:8>(v3617)
  t287 = extract<63:56>(v4177)
  t288 = extract<55:48>(v4177)
  t289 = extract<47:40>(v4177)
  t290 = extract<39:32>(v4177)
  t291 = extract<31:24>(v4177)
  t292 = extract<23:16>(v4177)
  t293 = extract<15:8>(v4177)
  t294 = (((v4263 == 0) ? 0x1 : 0x0) & 0x16)
  t295 = zext<?>(v4281)
  t296 = extract<63:56>((v3618 | v4313))
  t297 = extract<55:48>((v3618 | v4313))
  t298 = extract<47:40>((v3618 | v4313))
  t299 = extract<39:32>((v3618 | v4313))
  t300 = extract<31:24>((v3618 | v4313))
  t301 = extract<23:16>((v3618 | v4313))
  t302 = extract<15:8>((v3618 | v4313))
  t303 = (extract<31:0>(v4453) + zext<?>(v4478))
  t304 = (extract<31:0>(v4539) * 0x1a48e)
  t305 = (extract<95:64>((zext<?>(v4539) * 0x4a422c0000000000)) + v4546)
  t306 = ((extract<95:64>((zext<?>(v4564) * 0x1a0bdc692392908b)) + v4571) + zext<?>(v4582))
  t307 = (v4588 << 0x19)
  t308 = (extract<31:0>(v4636) | v4626)
  t309 = (extract<31:0>(v4674) & 0xdfb21e)
  t310 = (v4667 - v4660)
  t311 = (extract<31:0>(v4704) | v4681)
  t312 = (v4660 - v4653)
  t313 = extract<63:56>(v4724)
  t314 = extract<55:48>(v4724)
  t315 = extract<47:40>(v4724)
  t316 = extract<39:32>(v4724)
  t317 = extract<31:24>(v4724)
  t318 = extract<23:16>(v4724)
  t319 = extract<15:8>(v4724)
  t320 = extract<63:56>(v4296)
  t321 = extract<55:48>(v4296)
  t322 = extract<47:40>(v4296)
  t323 = extract<39:32>(v4296)
  t324 = extract<31:24>(v4296)
  t325 = extract<23:16>(v4296)
  t326 = extract<15:8>(v4296)
  t327 = (v4643 + zext<?>(v4716))
  t328 = (v4750 - v4706)
  t329 = (v4759 + 0x6fd90f)
  t330 = extract<63:56>(v4854)
  t331 = extract<55:48>(v4854)
  t332 = extract<47:40>(v4854)
  t333 = extract<39:32>(v4854)
  t334 = extract<31:24>(v4854)
  t335 = extract<23:16>(v4854)
  t336 = extract<15:8>(v4854)
  t337 = extract<63:56>(v4914)
  t338 = extract<55:48>(v4914)
  t339 = extract<47:40>(v4914)
  t340 = extract<39:32>(v4914)
  t341 = extract<31:24>(v4914)
  t342 = extract<23:16>(v4914)
  t343 = extract<15:8>(v4914)
  t344 = extract<63:56>(v4997)
  t345 = extract<55:48>(v4997)
  t346 = extract<47:40>(v4997)
  t347 = extract<39:32>(v4997)
  t348 = extract<31:24>(v4997)
  t349 = extract<23:16>(v4997)
  t350 = extract<15:8>(v4997)
  t351 = extract<7:0>(v5213)
  t352 = (0x2 * extract<7:0>(v5213))
  t353 = (0x3 * extract<7:0>(v5213))
  t354 = (0x4 * extract<7:0>(v5213))
  t355 = (0x5 * extract<7:0>(v5213))
  t356 = (0x6 * extract<7:0>(v5213))
  t357 = (0x7 * extract<7:0>(v5213))
  t358 = (0x8 * extract<7:0>(v5213))
  t359 = (0x9 * extract<7:0>(v5213))
  t360 = (0xa * extract<7:0>(v5213))
  t361 = (0xb * extract<7:0>(v5213))
  t362 = (0xc * extract<7:0>(v5213))
  t363 = (0xd * extract<7:0>(v5213))
  t364 = (0xe * extract<7:0>(v5213))
  t365 = (0xf * extract<7:0>(v5213))
  t366 = (0x10 * extract<7:0>(v5213))
  t367 = (0x11 * extract<7:0>(v5213))
  t368 = (0x12 * extract<7:0>(v5213))
  t369 = (0x13 * extract<7:0>(v5213))
  t370 = (0x14 * extract<7:0>(v5213))
  t371 = (0x15 * extract<7:0>(v5213))
  t372 = (0x16 * extract<7:0>(v5213))
  t373 = (0x17 * extract<7:0>(v5213))
  t374 = (0x18 * extract<7:0>(v5213))
  t375 = (0x19 * extract<7:0>(v5213))
  t376 = (0x1a * extract<7:0>(v5213))
  t377 = (0x1b * extract<7:0>(v5213))
  t378 = (0x1c * extract<7:0>(v5213))
  t379 = (0x1d * extract<7:0>(v5213))
  t380 = (0x1e * extract<7:0>(v5213))
  t381 = (0x1f * extract<7:0>(v5213))
  t382 = (0x20 * extract<7:0>(v5213))
  t383 = (0x21 * extract<7:0>(v5213))
  t384 = (0x22 * extract<7:0>(v5213))
  t385 = (0x23 * extract<7:0>(v5213))
  t386 = (0x24 * extract<7:0>(v5213))
  t387 = (0x25 * extract<7:0>(v5213))
  t388 = (0x26 * extract<7:0>(v5213))
  t389 = (0x27 * extract<7:0>(v5213))
  t390 = (0x28 * extract<7:0>(v5213))
  t391 = (0x29 * extract<7:0>(v5213))
  t392 = (0x2a * extract<7:0>(v5213))
  t393 = (0x2b * extract<7:0>(v5213))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1812cae7e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810b4841: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x1810b4846: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1810b4858: mov rdi, rdx
    rdi = v2790;

    // 0x1810b485b: xor rdi, rsi
    rdi = t1;

    // 0x1810b485e: imul rdi, rsi
    rdi = t2;

    // 0x1810b4862: mov rcx, rdi
    rcx = v2805;

    // 0x1810b4865: shr rcx, 0x3c
    rcx = t3;

    // 0x1810b4869: mov rax, rdi
    rax = v2805;

    // 0x1810b486c: shr rax, 0x20
    rax = t4;

    // 0x1810b4870: shr rax, cl
    rax = t5;

    // 0x1810b4873: xor rax, rdi
    rax = t6;

    // 0x1810b4880: mov r8, rdx
    r8 = v2790;

    // 0x1810b4883: xor r8, rdi
    r8 = t7;

    // 0x1810b4886: imul r8, rdi
    r8 = t8;

    // 0x1810b488a: mov rcx, r8
    rcx = v2852;

    // 0x1810b488d: shr rcx, 0x3c
    rcx = t9;

    // 0x1810b4891: mov r9, r8
    r9 = v2852;

    // 0x1810b4894: shr r9, 0x20
    r9 = t10;

    // 0x1810b4898: shr r9, cl
    r9 = t11;

    // 0x1810b489b: imul rax, rsi
    rax = t12;

    // 0x1810b489f: xor r9, r8
    r9 = t13;

    // 0x1810b48a2: imul r9, rdi
    r9 = t14;

    // 0x1810b48a6: xor r9, rax
    r9 = t15;

    // 0x1810b48b3: mov r8, rdx
    r8 = v2790;

    // 0x1810b48b6: xor r8, rdi
    r8 = t16;

    // 0x1810b48b9: imul r8, rdi
    r8 = t17;

    // 0x1810b48bd: mov rcx, r8
    rcx = v2914;

    // 0x1810b48c0: shr rcx, 0x3c
    rcx = t18;

    // 0x1810b48c4: mov r10, r8
    r10 = v2914;

    // 0x1810b48c7: shr r10, 0x20
    r10 = t19;

    // 0x1810b48cb: shr r10, cl
    r10 = t20;

    // 0x1810b48d8: add rsi, r9
    rsi = t21;

    // 0x1810b48db: xor r10, r8
    r10 = t22;

    // 0x1810b48de: imul r10, rdi
    r10 = t23;

    // 0x1810b48e2: xor r10, rax
    r10 = t24;

    // 0x1810b48ef: xor r8, r10
    r8 = t25;

    // 0x1810b48fc: mov r9, rdx
    r9 = v2790;

    // 0x1810b48ff: xor r9, rdi
    r9 = t26;

    // 0x1810b4902: imul r9, rdi
    r9 = t27;

    // 0x1810b4906: mov rcx, r9
    rcx = v2991;

    // 0x1810b4909: shr rcx, 0x3c
    rcx = t28;

    // 0x1810b490d: mov r10, r9
    r10 = v2991;

    // 0x1810b4910: shr r10, 0x20
    r10 = t29;

    // 0x1810b4914: shr r10, cl
    r10 = t30;

    // 0x1810b4917: xor r10, r9
    r10 = t31;

    // 0x1810b491a: imul r10, rdi
    r10 = t32;

    // 0x1810b491e: xor r10, rax
    r10 = t33;

    // 0x1810b492b: xor rcx, r10
    rcx = t34;

    // 0x1810b4930: or rcx, r8
    rcx = t35;

    // 0x1810b4933: sete dil
    rdi = t36;

    // 0x1810b4941: mov r9, rdx
    r9 = v2790;

    // 0x1810b4944: xor r9, r8
    r9 = t37;

    // 0x1810b4947: imul r9, r8
    r9 = t38;

    // 0x1810b494b: mov rcx, r9
    rcx = v3074;

    // 0x1810b494e: shr rcx, 0x3c
    rcx = t39;

    // 0x1810b4952: mov r10, r9
    r10 = v3074;

    // 0x1810b4955: shr r10, 0x20
    r10 = t40;

    // 0x1810b4959: shr r10, cl
    r10 = t41;

    // 0x1810b495c: xor r10, r9
    r10 = t42;

    // 0x1810b495f: imul r10, r8
    r10 = t43;

    // 0x1810b4963: xor r10, rax
    r10 = t44;

    // 0x1810b4976: sete r9b
    r9 = t45;

    // 0x1810b497a: and r9d, edi
    r9 = t46;

    // 0x1810b497d: imul r9, rsi
    r9 = t47;

    // 0x1810b49b2: mov rbp, r11
    rbp = v2792;

    // 0x1810b49b7: mov r14, rax
    r14 = v3202;

    // 0x1810b49bf: mov rax, r9
    rax = v3148;

    // 0x1810b49c2: neg rax
    rax = t48;

    // 0x1810b49c5: mov r15, rax
    r15 = v3224;

    // 0x1810b49dc: mov rax, r12
    rax = v3256;

    // 0x1810b49e9: mov r10, rdx
    r10 = v2790;

    // 0x1810b49ec: xor r10, rdi
    r10 = t49;

    // 0x1810b49ef: imul r10, rdi
    r10 = t50;

    // 0x1810b49f3: mov rcx, r10
    rcx = v3271;

    // 0x1810b49f6: shr rcx, 0x3c
    rcx = t51;

    // 0x1810b49fa: mov r8, r10
    r8 = v3271;

    // 0x1810b49fd: shr r8, 0x20
    r8 = t52;

    // 0x1810b4a01: shr r8, cl
    r8 = t53;

    // 0x1810b4a04: sub rax, r9
    rax = t54;

    // 0x1810b4a07: xor r8, r10
    r8 = t55;

    // 0x1810b4a0a: imul r8, rdi
    r8 = t56;

    // 0x1810b4a18: mov r10, rdx
    r10 = v2790;

    // 0x1810b4a1b: xor r10, rdi
    r10 = t57;

    // 0x1810b4a1e: imul r10, rdi
    r10 = t58;

    // 0x1810b4a22: mov rcx, r10
    rcx = v3330;

    // 0x1810b4a25: shr rcx, 0x3c
    rcx = t59;

    // 0x1810b4a29: mov r11, r10
    r11 = v3330;

    // 0x1810b4a2c: shr r11, 0x20
    r11 = t60;

    // 0x1810b4a30: shr r11, cl
    r11 = t61;

    // 0x1810b4a33: xor r11, r10
    r11 = t62;

    // 0x1810b4a36: imul r11, rdi
    r11 = t63;

    // 0x1810b4a3a: xor r11, r8
    r11 = t64;

    // 0x1810b4a47: xor r10, r11
    r10 = t65;

    // 0x1810b4a54: mov r11, rdx
    r11 = v2790;

    // 0x1810b4a57: xor r11, rdi
    r11 = t66;

    // 0x1810b4a5a: imul r11, rdi
    r11 = t67;

    // 0x1810b4a5e: mov rcx, r11
    rcx = v3397;

    // 0x1810b4a61: shr rcx, 0x3c
    rcx = t68;

    // 0x1810b4a65: mov rbx, r11
    rbx = v3397;

    // 0x1810b4a68: shr rbx, 0x20
    rbx = t69;

    // 0x1810b4a6c: shr rbx, cl
    rbx = t70;

    // 0x1810b4a6f: imul rax, r14
    rax = v3300;

    // 0x1810b4a73: xor rbx, r11
    rbx = t71;

    // 0x1810b4a76: imul rbx, rdi
    rbx = t72;

    // 0x1810b4a7a: xor rbx, r8
    rbx = t73;

    // 0x1810b4a87: xor rcx, rbx
    rcx = t74;

    // 0x1810b4a8a: or rcx, r10
    rcx = t75;

    // 0x1810b4a92: sete bl
    rbx = t76;

    // 0x1810b4a9f: mov r11, rdx
    r11 = v2790;

    // 0x1810b4aa2: xor r11, r10
    r11 = t77;

    // 0x1810b4aa5: imul r11, r10
    r11 = t78;

    // 0x1810b4aa9: mov rcx, r11
    rcx = v3488;

    // 0x1810b4aac: shr rcx, 0x3c
    rcx = t79;

    // 0x1810b4ab0: mov r14, r11
    r14 = v3488;

    // 0x1810b4ab3: shr r14, 0x20
    r14 = t80;

    // 0x1810b4ab7: shr r14, cl
    r14 = t81;

    // 0x1810b4aba: and sil, bl
    rsi = t82;

    // 0x1810b4abd: xor r14, r11
    r14 = t83;

    // 0x1810b4ac0: imul r14, r10
    r14 = t84;

    // 0x1810b4ac4: xor r14, r8
    r14 = t85;

    // 0x1810b4ad3: xor rdi, r14
    rdi = t86;

    // 0x1810b4adb: sete cl
    rcx = t87;

    // 0x1810b4ade: mov rbx, rcx
    rbx = v3569;

    // 0x1810b4aeb: mov r11, rdx
    r11 = v2790;

    // 0x1810b4aee: xor r11, r10
    r11 = t88;

    // 0x1810b4af1: imul r11, r10
    r11 = t89;

    // 0x1810b4af5: mov rcx, r11
    rcx = v3584;

    // 0x1810b4af8: shr rcx, 0x3c
    rcx = t90;

    // 0x1810b4afc: mov r14, r11
    r14 = v3584;

    // 0x1810b4aff: shr r14, 0x20
    r14 = t91;

    // 0x1810b4b03: shr r14, cl
    r14 = t92;

    // 0x1810b4b06: movzx ecx, sil
    rcx = t93;

    // 0x1810b4b0a: and ebx, ecx
    rbx = t94;

    // 0x1810b4b11: xor r14, r11
    r14 = t95;

    // 0x1810b4b14: imul r14, r10
    r14 = t96;

    // 0x1810b4b18: xor r14, r8
    r14 = t97;

    // 0x1810b4b1b: mov r10, r15
    r10 = v3232;

    // 0x1810b4b1e: sub r10, rax
    r10 = t98;

    // 0x1810b4b2b: add r13, r14
    r13 = t99;

    // 0x1810b4b2e: add r13, r10
    r13 = t100;

    // 0x1810b4b31: imul r13, rbx
    r13 = t101;

    // 0x1810b4b54: mov rdi, rbp
    rdi = v3200;

    // 0x1810b4b60: sub r10, r13
    r10 = t102;

    // 0x1810b4b63: mov rcx, qword ptr [rsp + 8]
    rcx = v2673;

    // 0x1810b4b68: mov r15, qword ptr [rcx + 0x170]
    r15 = v2411;

    // 0x1810b4b79: mov r14, r15
    r14 = v3735;

    // 0x1810b4b7c: xor r14, rbp
    r14 = v3737;

    // 0x1810b4b83: mov rcx, r14
    rcx = v3748;

    // 0x1810b4b8a: mov r11, r14
    r11 = v3748;

    // 0x1810b4b9e: add r8, r10
    r8 = t103;

    // 0x1810b4bb2: mov r14, r15
    r14 = v3735;

    // 0x1810b4bb5: xor r14, r10
    r14 = v3798;

    // 0x1810b4bbc: mov rcx, r14
    rcx = v3809;

    // 0x1810b4bc3: mov rbp, r14
    rbp = v3809;

    // 0x1810b4bca: shr rbp, cl
    rbp = v3824;

    // 0x1810b4be1: mov rbx, r15
    rbx = v3735;

    // 0x1810b4be4: xor rbx, r10
    rbx = v3856;

    // 0x1810b4beb: mov rcx, rbx
    rcx = v3867;

    // 0x1810b4bf2: mov r14, rbx
    r14 = v3867;

    // 0x1810b4c41: mov rbp, r15
    rbp = v3735;

    // 0x1810b4c44: xor rbp, r10
    rbp = v3967;

    // 0x1810b4c4b: mov rcx, rbp
    rcx = v3978;

    // 0x1810b4c52: mov r14, rbp
    r14 = v3978;

    // 0x1810b4c8b: mov rbx, r15
    rbx = v3735;

    // 0x1810b4c8e: xor rbx, r10
    rbx = v4060;

    // 0x1810b4c95: mov rcx, rbx
    rcx = v4071;

    // 0x1810b4c9c: mov rsi, rbx
    rsi = v4071;

    // 0x1810b4cb0: add r13, rax
    r13 = t104;

    // 0x1810b4cb3: sub rsi, r9
    rsi = t105;

    // 0x1810b4cb6: mov rax, rsi
    rax = v4126;

    // 0x1810b4cb9: sub rax, r13
    rax = t106;

    // 0x1810b4cbc: sub rax, r8
    rax = v4136;

    // 0x1810b4cc9: add rcx, rax
    rcx = t107;

    // 0x1810b4ccc: mov r10, qword ptr [rsp + 8]
    r10 = v2673;

    // 0x1810b4cd1: mov rax, qword ptr [r10]
    rax = v2710;

    // 0x1810b4cd9: add r9, rax
    r9 = t108;

    // 0x1810b4ce1: add r13, r9
    r13 = t109;

    // 0x1810b4ce4: add r13, r8
    r13 = v4196;

    // 0x1810b4ceb: add r13, rcx
    r13 = v4204;

    // 0x1810b4cee: mov rax, qword ptr [r10 + 0x78]
    rax = v2048;

    // 0x1810b4cf2: mov rcx, qword ptr [r10 + 0x120]
    rcx = v2058;

    // 0x1810b4cf9: sub rax, rcx
    rax = t110;

    // 0x1810b4cfc: mov r11, rbp
    r11 = v4053;

    // 0x1810b4cff: or r11, rdi
    r11 = v3941;

    // 0x1810b4d0e: mov rdi, qword ptr [rsp + 0x20]
    rdi = v3551;

    // 0x1810b4d13: or rdi, qword ptr [rsp + 0x38]
    rdi = t111;

    // 0x1810b4d18: setne dil
    rdi = t112;

    // 0x1810b4d1c: or dil, r8b
    rdi = t112;

    // 0x1810b4d1f: and dil, bl
    rdi = t113;

    // 0x1810b4d22: movzx r8d, dil
    r8 = t114;

    // 0x1810b4d26: or r8, r11
    r8 = v4283;

    // 0x1810b4d29: imul r8, rax
    r8 = t115;

    // 0x1810b4d2d: add r8, rcx
    r8 = t116;

    // 0x1810b4d3f: mov rax, qword ptr [rsp + 0x48]
    rax = v3202;

    // 0x1810b4d49: mov rcx, r15
    rcx = v3735;

    // 0x1810b4d6f: or rdi, rcx
    rdi = v4349;

    // 0x1810b4d72: or rax, rdi
    rax = v4372;

    // 0x1810b4d83: or rcx, rdi
    rcx = v4386;

    // 0x1810b4d93: lea rdi, [rcx + rdx]
    rdi = v2790;

    // 0x1810b4d9a: mov rbx, rdi
    rbx = v4425;

    // 0x1810b4d9d: sub rdi, rcx
    rdi = v4425;

    // 0x1810b4daa: and rbx, r10
    rbx = t117;

    // 0x1810b4dad: shr rdx, 0x27
    rdx = t118;

    // 0x1810b4dbb: adc eax, edx
    rax = t119;

    // 0x1810b4dbd: and rdi, r10
    rdi = t120;

    // 0x1810b4dc3: sbb eax, ecx
    rax = t119;

    // 0x1810b4dc5: shl rax, 0x27
    rax = t121;

    // 0x1810b4dc9: or rdi, rax
    rdi = t122;

    // 0x1810b4dd6: and rcx, rdi
    rcx = t123;

    // 0x1810b4dd9: shr rax, 0x2a
    rax = t124;

    // 0x1810b4ddd: imul ebx, eax, 0x1a48e
    rbx = t125;

    // 0x1810b4ded: mul rdx
    rax = t126;
    rdx = t127;

    // 0x1810b4df0: mov r9, rax
    r9 = v4553;

    // 0x1810b4df3: mov rdi, rdx
    rdi = v4554;

    // 0x1810b4e00: mov rax, rcx
    rax = v4532;

    // 0x1810b4e03: mul rdx
    rax = t128;
    rdx = t129;

    // 0x1810b4e06: add edi, ebx
    rdi = t130;

    // 0x1810b4e08: add rax, r9
    rax = t131;

    // 0x1810b4e0b: adc edx, edi
    rdx = t132;

    // 0x1810b4e17: lea rdi, [rax + rcx]
    rdi = t133;

    // 0x1810b4e1b: and rcx, rax
    rcx = t134;

    // 0x1810b4e1e: add rcx, rcx
    rcx = t135;

    // 0x1810b4e21: mov rbx, rdi
    rbx = v4599;

    // 0x1810b4e24: sub rdi, rcx
    rdi = t136;

    // 0x1810b4e27: shl edx, 0x19
    rdx = t137;

    // 0x1810b4e2a: mov r9, rax
    r9 = v4580;

    // 0x1810b4e2d: shr r9, 0x27
    r9 = t138;

    // 0x1810b4e31: or r9d, edx
    r9 = t139;

    // 0x1810b4e34: mov rcx, rax
    rcx = v4580;

    // 0x1810b4e37: and rcx, r10
    rcx = t140;

    // 0x1810b4e3a: and rbx, r10
    rbx = t141;

    // 0x1810b4e3d: and rdi, r10
    rdi = t142;

    // 0x1810b4e40: shr rax, 0x26
    rax = t143;

    // 0x1810b4e44: and eax, 0xdfb21e
    rax = t144;

    // 0x1810b4e4e: seta dl
    rdx = t145;

    // 0x1810b4e51: or edx, eax
    rdx = t146;

    // 0x1810b4e60: lea rax, [rcx + r13 + 0x26aa7]
    rax = t147;

    // 0x1810b4e68: mov r10, qword ptr [rsp + 8]
    r10 = v2673;

    // 0x1810b4e74: adc r9d, 0
    r9 = t148;

    // 0x1810b4e78: sub r9d, edx
    r9 = t149;

    // 0x1810b4e7b: add r9d, 0x6fd90f
    r9 = t150;

    // 0x1810b4e82: shl r9, 0x27
    r9 = t151;

    // 0x1810b4e93: add rdi, rdx
    rdi = t152;

    // 0x1810b4e96: add rdi, r9
    rdi = t153;

    // 0x1810b4e99: add rdx, r15
    rdx = v4786;

    // 0x1810b4e9c: mov r9, qword ptr [rsp + 0x10]
    r9 = t154;

    // 0x1810b4ea1: imul rdi, r9
    rdi = t155;

    // 0x1810b4ea5: sub rdx, rdi
    rdx = t156;

    // 0x1810b4eac: add rdi, r14
    rdi = t157;

    // 0x1810b4eb9: add r8, rdi
    r8 = t158;

    // 0x1810b4ebc: add r8, rdx
    r8 = v4846;

    // 0x1810b4ed4: or rdx, rbp
    rdx = v4884;

    // 0x1810b4ee1: imul rdi, rdx
    rdi = v4898;

    // 0x1810b4ef2: imul rdx, qword ptr [r10 + 0x178]
    rdx = v2057;

    // 0x1810b4f01: mov rdi, qword ptr [rsp + 0x50]
    rdi = v3224;

    // 0x1810b4f06: mov r11, qword ptr [rsp + 0x30]
    r11 = v4164;

    // 0x1810b4f0b: sub rdi, r11
    rdi = t159;

    // 0x1810b4f18: add rdx, rdi
    rdx = t160;

    // 0x1810b4f1b: mov r8, qword ptr [rsp + 0x28]
    r8 = v3941;

    // 0x1810b4f24: sub rsi, rdx
    rsi = v4126;

    // 0x1810b4f31: add rdi, rsi
    rdi = t161;

    // 0x1810b4f34: add rdx, qword ptr [rsp + 0x40]
    rdx = v4177;

    // 0x1810b4f43: add rsi, rdx
    rsi = t162;

    // 0x1810b4f4a: add rsi, rdi
    rsi = v4985;

    // 0x1810b4f72: imul rdx, r9
    rdx = t163;

    // 0x1810b4f7d: imul r12, r9
    r12 = t164;

    // 0x1810b4f8b: add rsi, r12
    rsi = t165;

    // 0x1810b4f92: sub r12, rsi
    r12 = v5051;

    // 0x1810b4f95: add r12, rcx
    r12 = t166;

    // 0x1810b4f9c: add rsi, rdx
    rsi = v5039;

    // 0x1810b4f9f: add rsi, r12
    rsi = v5089;

    // 0x1810b4fac: add rcx, rsi
    rcx = t167;

    // 0x1810b4faf: add rax, qword ptr [r10 + 0x50]
    rax = t168;

    // 0x1810b4fb3: add rcx, rax
    rcx = t169;

    // 0x1810b4fb6: mov r12, r10
    r12 = v4726;

    // 0x1810b4fbd: pop rbp
    rbp = v2057;

    // 0x1803ae33f: mov rsp, r12
    rsp = v5131;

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
    rcx = v4296;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v2049;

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

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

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
    rax = v4854;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v4914;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803ae34f: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t170;
    *(uint8_t*)0x7fff001fee4e = t171;
    *(uint8_t*)0x7fff001fee4d = t172;
    *(uint8_t*)0x7fff001fee4c = t173;
    *(uint8_t*)0x7fff001fee4b = t174;
    *(uint8_t*)0x7fff001fee4a = t175;
    *(uint8_t*)0x7fff001fee49 = t176;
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
    *(uint8_t*)0x7fff001fee7f = t177;
    *(uint8_t*)0x7fff001fee7e = t178;
    *(uint8_t*)0x7fff001fee7d = t179;
    *(uint8_t*)0x7fff001fee7c = t180;
    *(uint8_t*)0x7fff001fee7b = t181;
    *(uint8_t*)0x7fff001fee7a = t182;
    *(uint8_t*)0x7fff001fee79 = t183;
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
    *(uint8_t*)0x7fff001fee27 = t184;
    *(uint8_t*)0x7fff001fee26 = t185;
    *(uint8_t*)0x7fff001fee25 = t186;
    *(uint8_t*)0x7fff001fee24 = t187;
    *(uint8_t*)0x7fff001fee23 = t188;
    *(uint8_t*)0x7fff001fee22 = t189;
    *(uint8_t*)0x7fff001fee21 = t190;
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
    *(uint8_t*)0x7fff001feebf = t191;
    *(uint8_t*)0x7fff001feebe = t192;
    *(uint8_t*)0x7fff001feebd = t193;
    *(uint8_t*)0x7fff001feebc = t194;
    *(uint8_t*)0x7fff001feebb = t195;
    *(uint8_t*)0x7fff001feeba = t196;
    *(uint8_t*)0x7fff001feeb9 = t197;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t198;
    *(uint8_t*)0x7fff001feec6 = t199;
    *(uint8_t*)0x7fff001feec5 = t200;
    *(uint8_t*)0x7fff001feec4 = t201;
    *(uint8_t*)0x7fff001feec3 = t202;
    *(uint8_t*)0x7fff001feec2 = t203;
    *(uint8_t*)0x7fff001feec1 = t204;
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
    *(uint8_t*)0x7fff001feee7 = t205;
    *(uint8_t*)0x7fff001feee6 = t206;
    *(uint8_t*)0x7fff001feee5 = t207;
    *(uint8_t*)0x7fff001feee4 = t208;
    *(uint8_t*)0x7fff001feee3 = t209;
    *(uint8_t*)0x7fff001feee2 = t210;
    *(uint8_t*)0x7fff001feee1 = t211;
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
    *(uint8_t*)0x7fff001feeff = t212;
    *(uint8_t*)0x7fff001feefe = t213;
    *(uint8_t*)0x7fff001feefd = t214;
    *(uint8_t*)0x7fff001feefc = t215;
    *(uint8_t*)0x7fff001feefb = t216;
    *(uint8_t*)0x7fff001feefa = t217;
    *(uint8_t*)0x7fff001feef9 = t218;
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
    *(uint8_t*)0x7fff001fef0f = t219;
    *(uint8_t*)0x7fff001fef0e = t220;
    *(uint8_t*)0x7fff001fef0d = t221;
    *(uint8_t*)0x7fff001fef0c = t222;
    *(uint8_t*)0x7fff001fef0b = t223;
    *(uint8_t*)0x7fff001fef0a = t224;
    *(uint8_t*)0x7fff001fef09 = t225;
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
    *(uint8_t*)0x7fff001fef37 = t226;
    *(uint8_t*)0x7fff001fef36 = t227;
    *(uint8_t*)0x7fff001fef35 = t228;
    *(uint8_t*)0x7fff001fef34 = t229;
    *(uint8_t*)0x7fff001fef33 = t230;
    *(uint8_t*)0x7fff001fef32 = t231;
    *(uint8_t*)0x7fff001fef31 = t232;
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
    *(uint8_t*)0x7fff001fef67 = t233;
    *(uint8_t*)0x7fff001fef66 = t234;
    *(uint8_t*)0x7fff001fef65 = t235;
    *(uint8_t*)0x7fff001fef64 = t236;
    *(uint8_t*)0x7fff001fef63 = t237;
    *(uint8_t*)0x7fff001fef62 = t238;
    *(uint8_t*)0x7fff001fef61 = t239;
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
    *(uint8_t*)0x7fff001fef7f = t240;
    *(uint8_t*)0x7fff001fef7e = t241;
    *(uint8_t*)0x7fff001fef7d = t242;
    *(uint8_t*)0x7fff001fef7c = t243;
    *(uint8_t*)0x7fff001fef7b = t244;
    *(uint8_t*)0x7fff001fef7a = t245;
    *(uint8_t*)0x7fff001fef79 = t246;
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
    *(uint8_t*)0x7fff001fefbf = t247;
    *(uint8_t*)0x7fff001fefbe = t248;
    *(uint8_t*)0x7fff001fefbd = t249;
    *(uint8_t*)0x7fff001fefbc = t250;
    *(uint8_t*)0x7fff001fefbb = t251;
    *(uint8_t*)0x7fff001fefba = t252;
    *(uint8_t*)0x7fff001fefb9 = t253;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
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

    // 0x1803f973f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1812cae8f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1812caea0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1810b483c: push rbp
    *(uint8_t*)0x7fff001fee37 = t247;
    *(uint8_t*)0x7fff001fee36 = t248;
    *(uint8_t*)0x7fff001fee35 = t249;
    *(uint8_t*)0x7fff001fee34 = t250;
    *(uint8_t*)0x7fff001fee33 = t251;
    *(uint8_t*)0x7fff001fee32 = t252;
    *(uint8_t*)0x7fff001fee31 = t253;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810b4973: cmp r10, rax
    *(bytes<0>*)<sym> = t254;

    // 0x1810b497a: and r9d, edi
    *(bytes<0>*)<sym> = t255;

    // 0x1810b498b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6e1bc8a63ace471;

    // 0x1810b498e: setb byte ptr [rsp + 6]
    *(uint8_t*)0x7fff001fedde = 0x0;

    // 0x1810b499f: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6e1bc8a63ace472;

    // 0x1810b49ab: mov byte ptr [rsp + 5], al
    *(uint8_t*)0x7fff001feddd = 0x16;

    // 0x1810b49ba: mov qword ptr [rsp + 0x48], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v3202;

    // 0x1810b49c8: mov qword ptr [rsp + 0x50], rax
    *(uint8_t*)0x7fff001fee2f = t256;
    *(uint8_t*)0x7fff001fee2e = t257;
    *(uint8_t*)0x7fff001fee2d = t258;
    *(uint8_t*)0x7fff001fee2c = t259;
    *(uint8_t*)0x7fff001fee2b = t260;
    *(uint8_t*)0x7fff001fee2a = t261;
    *(uint8_t*)0x7fff001fee29 = t262;
    *(uint64_t*)0x7fff001fee28 = v3224;

    // 0x1810b49cd: mov qword ptr [rsp + 8], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x1810b4a8d: mov qword ptr [rsp + 0x38], rcx
    *(uint8_t*)0x7fff001fee17 = t263;
    *(uint8_t*)0x7fff001fee16 = t264;
    *(uint8_t*)0x7fff001fee15 = t265;
    *(uint8_t*)0x7fff001fee14 = t266;
    *(uint8_t*)0x7fff001fee13 = t267;
    *(uint8_t*)0x7fff001fee12 = t268;
    *(uint8_t*)0x7fff001fee11 = t269;
    *(uint64_t*)0x7fff001fee10 = v3457;

    // 0x1810b4ad6: mov qword ptr [rsp + 0x20], rdi
    *(uint8_t*)0x7fff001fedff = t270;
    *(uint8_t*)0x7fff001fedfe = t271;
    *(uint8_t*)0x7fff001fedfd = t272;
    *(uint8_t*)0x7fff001fedfc = t273;
    *(uint8_t*)0x7fff001fedfb = t274;
    *(uint8_t*)0x7fff001fedfa = t275;
    *(uint8_t*)0x7fff001fedf9 = t276;
    *(uint64_t*)0x7fff001fedf8 = v3551;

    // 0x1810b4b06: movzx ecx, sil
    *(bytes<0>*)<sym> = t277;
    *(bytes<0>*)<sym> = t278;

    // 0x1810b4b0a: and ebx, ecx
    *(bytes<0>*)<sym> = t279;

    // 0x1810b4b0c: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fedef = t280;
    *(uint8_t*)0x7fff001fedee = t281;
    *(uint8_t*)0x7fff001feded = t282;
    *(uint8_t*)0x7fff001fedec = t283;
    *(uint8_t*)0x7fff001fedeb = t284;
    *(uint8_t*)0x7fff001fedea = t285;
    *(uint8_t*)0x7fff001fede9 = t286;
    *(uint64_t*)0x7fff001fede8 = v3618;

    // 0x1810b4b3f: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0xc5b00c2739b34195;

    // 0x1810b4b42: setb byte ptr [rsp + 7]
    *(uint8_t*)0x7fff001feddf = 0x1;

    // 0x1810b4b51: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0xc5b00c2739b34196;

    // 0x1810b4b57: mov qword ptr [rsp + 0x18], rbp
    *(uint8_t*)0x7fff001fedf7 = 0x4f;
    *(uint8_t*)0x7fff001fedf6 = 0xc9;
    *(uint8_t*)0x7fff001fedf5 = 0x31;
    *(uint8_t*)0x7fff001fedf4 = 0x31;
    *(uint8_t*)0x7fff001fedf3 = 0x1d;
    *(uint8_t*)0x7fff001fedf2 = 0x42;
    *(uint8_t*)0x7fff001fedf1 = 0x19;
    *(uint64_t*)0x7fff001fedf0 = v3200;

    // 0x1810b4c2c: mov qword ptr [rsp + 0x28], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3941;

    // 0x1810b4c75: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf93248b185662c23;

    // 0x1810b4cd4: mov qword ptr [rsp + 0x30], rax
    *(uint8_t*)0x7fff001fee0f = 0xf4;
    *(uint8_t*)0x7fff001fee0e = 0xe5;
    *(uint8_t*)0x7fff001fee0d = 0x62;
    *(uint8_t*)0x7fff001fee0c = 0x88;
    *(uint8_t*)0x7fff001fee0b = 0x3f;
    *(uint8_t*)0x7fff001fee0a = 0x82;
    *(uint8_t*)0x7fff001fee09 = 0x8d;
    *(uint64_t*)0x7fff001fee08 = v4164;

    // 0x1810b4cdc: mov qword ptr [rsp + 0x40], r9
    *(uint8_t*)0x7fff001fee1f = t287;
    *(uint8_t*)0x7fff001fee1e = t288;
    *(uint8_t*)0x7fff001fee1d = t289;
    *(uint8_t*)0x7fff001fee1c = t290;
    *(uint8_t*)0x7fff001fee1b = t291;
    *(uint8_t*)0x7fff001fee1a = t292;
    *(uint8_t*)0x7fff001fee19 = t293;
    *(uint64_t*)0x7fff001fee18 = v4177;

    // 0x1810b4d22: movzx r8d, dil
    *(bytes<0>*)<sym> = t294;
    *(bytes<0>*)<sym> = t295;

    // 0x1810b4d44: or qword ptr [rsp + 0x10], rax
    *(uint8_t*)0x7fff001fedef = t296;
    *(uint8_t*)0x7fff001fedee = t297;
    *(uint8_t*)0x7fff001feded = t298;
    *(uint8_t*)0x7fff001fedec = t299;
    *(uint8_t*)0x7fff001fedeb = t300;
    *(uint8_t*)0x7fff001fedea = t301;
    *(uint8_t*)0x7fff001fede9 = t302;
    *(uint64_t*)0x7fff001fede8 = t154;

    // 0x1810b4db8: cmp rbx, r9
    *(bytes<0>*)<sym> = v4446;

    // 0x1810b4dbb: adc eax, edx
    *(bytes<0>*)<sym> = t303;

    // 0x1810b4dc0: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810b4ddd: imul ebx, eax, 0x1a48e
    *(bytes<0>*)<sym> = t304;

    // 0x1810b4e06: add edi, ebx
    *(bytes<0>*)<sym> = t305;

    // 0x1810b4e0b: adc edx, edi
    *(bytes<0>*)<sym> = t306;

    // 0x1810b4e27: shl edx, 0x19
    *(bytes<0>*)<sym> = t307;

    // 0x1810b4e31: or r9d, edx
    *(bytes<0>*)<sym> = t308;

    // 0x1810b4e44: and eax, 0xdfb21e
    *(bytes<0>*)<sym> = t309;

    // 0x1810b4e4b: cmp rdi, rbx
    *(bytes<0>*)<sym> = t310;

    // 0x1810b4e51: or edx, eax
    *(bytes<0>*)<sym> = t311;

    // 0x1810b4e53: cmp rbx, rcx
    *(bytes<0>*)<sym> = t312;

    // 0x1810b4e6d: mov qword ptr [r10], rax
    *(uint8_t*)0x7fff001fee47 = t313;
    *(uint8_t*)0x7fff001fee46 = t314;
    *(uint8_t*)0x7fff001fee45 = t315;
    *(uint8_t*)0x7fff001fee44 = t316;
    *(uint8_t*)0x7fff001fee43 = t317;
    *(uint8_t*)0x7fff001fee42 = t318;
    *(uint8_t*)0x7fff001fee41 = t319;
    *(uint64_t*)0x7fff001fee40 = v4724;

    // 0x1810b4e70: mov qword ptr [r10 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t320;
    *(uint8_t*)0x7fff001feebe = t321;
    *(uint8_t*)0x7fff001feebd = t322;
    *(uint8_t*)0x7fff001feebc = t323;
    *(uint8_t*)0x7fff001feebb = t324;
    *(uint8_t*)0x7fff001feeba = t325;
    *(uint8_t*)0x7fff001feeb9 = t326;
    *(uint64_t*)0x7fff001feeb8 = v4296;

    // 0x1810b4e74: adc r9d, 0
    *(bytes<0>*)<sym> = t327;

    // 0x1810b4e78: sub r9d, edx
    *(bytes<0>*)<sym> = t328;

    // 0x1810b4e7b: add r9d, 0x6fd90f
    *(bytes<0>*)<sym> = t329;

    // 0x1810b4ebf: mov qword ptr [r10 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t330;
    *(uint8_t*)0x7fff001fefb6 = t331;
    *(uint8_t*)0x7fff001fefb5 = t332;
    *(uint8_t*)0x7fff001fefb4 = t333;
    *(uint8_t*)0x7fff001fefb3 = t334;
    *(uint8_t*)0x7fff001fefb2 = t335;
    *(uint8_t*)0x7fff001fefb1 = t336;
    *(uint64_t*)0x7fff001fefb0 = v4854;

    // 0x1810b4efa: mov qword ptr [r10 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t337;
    *(uint8_t*)0x7fff001fefbe = t338;
    *(uint8_t*)0x7fff001fefbd = t339;
    *(uint8_t*)0x7fff001fefbc = t340;
    *(uint8_t*)0x7fff001fefbb = t341;
    *(uint8_t*)0x7fff001fefba = t342;
    *(uint8_t*)0x7fff001fefb9 = t343;
    *(uint64_t*)0x7fff001fefb8 = v4914;

    // 0x1810b4f4d: mov qword ptr [r10 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t344;
    *(uint8_t*)0x7fff001fefde = t345;
    *(uint8_t*)0x7fff001fefdd = t346;
    *(uint8_t*)0x7fff001fefdc = t347;
    *(uint8_t*)0x7fff001fefdb = t348;
    *(uint8_t*)0x7fff001fefda = t349;
    *(uint8_t*)0x7fff001fefd9 = t350;
    *(uint64_t*)0x7fff001fefd8 = v4997;

    // 0x1810b4f61: mov qword ptr [r10 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xe5;
    *(uint8_t*)0x7fff001fefe6 = 0x48;
    *(uint8_t*)0x7fff001fefe5 = 0xa2;
    *(uint8_t*)0x7fff001fefe4 = 0xf1;
    *(uint8_t*)0x7fff001fefe3 = 0x2d;
    *(uint8_t*)0x7fff001fefe2 = 0x37;
    *(uint8_t*)0x7fff001fefe1 = 0x98;
    *(uint64_t*)0x7fff001fefe0 = v5018;

    // 0x1803ae342: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xe3;
    *(uint64_t*)0x7fff001fee38 = 0x1803ae347;

    // 0x1803ae34f: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xe3;
    *(uint64_t*)0x7fff001feff8 = 0x1803ae351;

    // 0x37ec8784c7280341: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t351;
    *(uint8_t*)0x37ec8784c7280341 = t351;

    // 0x37ec8784c7280343: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t352;
    *(uint8_t*)0x37ec8784c7280341 = t352;

    // 0x37ec8784c7280345: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t353;
    *(uint8_t*)0x37ec8784c7280341 = t353;

    // 0x37ec8784c7280347: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t354;
    *(uint8_t*)0x37ec8784c7280341 = t354;

    // 0x37ec8784c7280349: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t355;
    *(uint8_t*)0x37ec8784c7280341 = t355;

    // 0x37ec8784c728034b: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t356;
    *(uint8_t*)0x37ec8784c7280341 = t356;

    // 0x37ec8784c728034d: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t357;
    *(uint8_t*)0x37ec8784c7280341 = t357;

    // 0x37ec8784c728034f: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t358;
    *(uint8_t*)0x37ec8784c7280341 = t358;

    // 0x37ec8784c7280351: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t359;
    *(uint8_t*)0x37ec8784c7280341 = t359;

    // 0x37ec8784c7280353: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t360;
    *(uint8_t*)0x37ec8784c7280341 = t360;

    // 0x37ec8784c7280355: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t361;
    *(uint8_t*)0x37ec8784c7280341 = t361;

    // 0x37ec8784c7280357: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t362;
    *(uint8_t*)0x37ec8784c7280341 = t362;

    // 0x37ec8784c7280359: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t363;
    *(uint8_t*)0x37ec8784c7280341 = t363;

    // 0x37ec8784c728035b: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t364;
    *(uint8_t*)0x37ec8784c7280341 = t364;

    // 0x37ec8784c728035d: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t365;
    *(uint8_t*)0x37ec8784c7280341 = t365;

    // 0x37ec8784c728035f: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t366;
    *(uint8_t*)0x37ec8784c7280341 = t366;

    // 0x37ec8784c7280361: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t367;
    *(uint8_t*)0x37ec8784c7280341 = t367;

    // 0x37ec8784c7280363: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t368;
    *(uint8_t*)0x37ec8784c7280341 = t368;

    // 0x37ec8784c7280365: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t369;
    *(uint8_t*)0x37ec8784c7280341 = t369;

    // 0x37ec8784c7280367: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t370;
    *(uint8_t*)0x37ec8784c7280341 = t370;

    // 0x37ec8784c7280369: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t371;
    *(uint8_t*)0x37ec8784c7280341 = t371;

    // 0x37ec8784c728036b: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t372;
    *(uint8_t*)0x37ec8784c7280341 = t372;

    // 0x37ec8784c728036d: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t373;
    *(uint8_t*)0x37ec8784c7280341 = t373;

    // 0x37ec8784c728036f: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t374;
    *(uint8_t*)0x37ec8784c7280341 = t374;

    // 0x37ec8784c7280371: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t375;
    *(uint8_t*)0x37ec8784c7280341 = t375;

    // 0x37ec8784c7280373: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t376;
    *(uint8_t*)0x37ec8784c7280341 = t376;

    // 0x37ec8784c7280375: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t377;
    *(uint8_t*)0x37ec8784c7280341 = t377;

    // 0x37ec8784c7280377: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t378;
    *(uint8_t*)0x37ec8784c7280341 = t378;

    // 0x37ec8784c7280379: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t379;
    *(uint8_t*)0x37ec8784c7280341 = t379;

    // 0x37ec8784c728037b: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t380;
    *(uint8_t*)0x37ec8784c7280341 = t380;

    // 0x37ec8784c728037d: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t381;
    *(uint8_t*)0x37ec8784c7280341 = t381;

    // 0x37ec8784c728037f: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t382;
    *(uint8_t*)0x37ec8784c7280341 = t382;

    // 0x37ec8784c7280381: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t383;
    *(uint8_t*)0x37ec8784c7280341 = t383;

    // 0x37ec8784c7280383: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t384;
    *(uint8_t*)0x37ec8784c7280341 = t384;

    // 0x37ec8784c7280385: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t385;
    *(uint8_t*)0x37ec8784c7280341 = t385;

    // 0x37ec8784c7280387: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t386;
    *(uint8_t*)0x37ec8784c7280341 = t386;

    // 0x37ec8784c7280389: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t387;
    *(uint8_t*)0x37ec8784c7280341 = t387;

    // 0x37ec8784c728038b: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t388;
    *(uint8_t*)0x37ec8784c7280341 = t388;

    // 0x37ec8784c728038d: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t389;
    *(uint8_t*)0x37ec8784c7280341 = t389;

    // 0x37ec8784c728038f: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t390;
    *(uint8_t*)0x37ec8784c7280341 = t390;

    // 0x37ec8784c7280391: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t391;
    *(uint8_t*)0x37ec8784c7280341 = t391;

    // 0x37ec8784c7280393: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t392;
    *(uint8_t*)0x37ec8784c7280341 = t392;

    // 0x37ec8784c7280395: add byte ptr [rax], al
    *(uint8_t*)0x37ec8784c7280341 = t393;
    *(uint8_t*)0x37ec8784c7280341 = t393;
```
