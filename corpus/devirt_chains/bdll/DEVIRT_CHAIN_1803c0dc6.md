# Devirtualized pseudocode — chain bdll_1803c0dc6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c0dc6` |
| seed | `0x48e492e574f5ea5f` |
| insns_emulated | `3234` |
| expected_insns | `536` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5b7355d305210d8a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 574 |
| raw mem_writes | 6011 |
| stmts after lifting | 1485 |
| constant-only writes before fold | 786 |
| constant-only writes after fold  | 786 |
| byte-stores coalesced | 77 |
| stmts killed by DCE | 351 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0xf8319a1fc83a14dc
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x5b7355d305210d8c
```

## CSE common sub-expressions

```
    t1 = (v2794 ^ v2792)
    t2 = (v2796 * v2792)
    t3 = (v2807 >> 0x3c)
    t4 = (v2816 >> 0x20)
    t5 = (v2818 >> (zext<64>(extract<7:0>(v2809)) & 0x3f))
    t6 = (v2825 ^ v2803)
    t7 = (v2832 * v2792)
    t8 = (v2845 ^ v2843)
    t9 = (v2847 * v2843)
   t10 = (v2858 >> 0x3c)
   t11 = (v2867 >> 0x20)
   t12 = (v2869 >> (zext<64>(extract<7:0>(v2860)) & 0x3f))
   t13 = (v2876 ^ v2854)
   t14 = (v2883 * v2843)
   t15 = (v2890 ^ v2839)
   t16 = (v2901 + v2894)
   t17 = (v2913 ^ v2911)
   t18 = (v2915 * v2911)
   t19 = (v2926 >> 0x3c)
   t20 = (v2935 >> 0x20)
   t21 = (v2937 >> (zext<64>(extract<7:0>(v2928)) & 0x3f))
   t22 = (v2944 ^ v2922)
   t23 = (v2951 * v2911)
   t24 = (v2958 ^ v2839)
   t25 = (v2973 ^ v2971)
   t26 = (v2975 * v2971)
   t27 = (v2986 >> 0x3c)
   t28 = (v2995 >> 0x20)
   t29 = (v2997 >> (zext<64>(extract<7:0>(v2988)) & 0x3f))
   t30 = (v2969 ^ v2962)
   t31 = (v3004 ^ v2982)
   t32 = (v3018 * v2971)
   t33 = (v3025 ^ v2839)
   t34 = (v3036 ^ v3029)
   t35 = (v3038 | v3011)
   t36 = concat(0x0, ((v3057 == 1) ? 0x1 : 0x0))
   t37 = (v2790 ^ v3061)
   t38 = (v3063 * v3061)
   t39 = (v3074 >> 0x3c)
   t40 = (v3083 >> 0x20)
   t41 = (v3085 >> (zext<64>(extract<7:0>(v3076)) & 0x3f))
   t42 = (v3092 ^ v3070)
   t43 = (v3103 * v3061)
   t44 = (v3110 ^ v2839)
   t45 = concat(0x0, ((v3129 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3135)
   t47 = (v3136 * v2903)
   t48 = (v3205 ^ v3203)
   t49 = (v3207 * v3203)
   t50 = (v3218 >> 0x3c)
   t51 = (v3227 >> 0x20)
   t52 = (v3229 >> (zext<64>(extract<7:0>(v3220)) & 0x3f))
   t53 = (v3201 - v3147)
   t54 = (v3236 ^ v3214)
   t55 = (v3268 * v3203)
   t56 = (v3281 ^ v3279)
   t57 = (v3283 * v3279)
   t58 = (v3294 >> 0x3c)
   t59 = (v3303 >> 0x20)
   t60 = (v3305 >> (zext<64>(extract<7:0>(v3296)) & 0x3f))
   t61 = (v3312 ^ v3290)
   t62 = (v3319 * v3279)
   t63 = (v3275 ^ v3326)
   t64 = (v3341 ^ v3339)
   t65 = (v3343 * v3339)
   t66 = (v3354 >> 0x3c)
   t67 = (v3363 >> 0x20)
   t68 = (v3365 >> (zext<64>(extract<7:0>(v3356)) & 0x3f))
   t69 = (v3337 ^ v3330)
   t70 = (v3372 ^ v3350)
   t71 = (v3386 * v3339)
   t72 = (v3393 ^ v3326)
   t73 = (v3404 ^ v3397)
   t74 = (v3406 | v3379)
   t75 = concat(0x0, ((v3418 == 1) ? 0x1 : 0x0))
   t76 = (v3424 ^ v3422)
   t77 = (v3426 * v3422)
   t78 = (v3437 >> 0x3c)
   t79 = (v3446 >> 0x20)
   t80 = (v3448 >> (zext<64>(extract<7:0>(v3439)) & 0x3f))
   t81 = concat(0x0, (0x1 & ((v3418 == 1) ? 0x1 : 0x0)))
   t82 = (v3455 ^ v3433)
   t83 = (v3471 * v3422)
   t84 = (v3478 ^ v3326)
   t85 = concat(0x0, ((v3504 == 1) ? 0x1 : 0x0))
   t86 = (v3099 ^ v3510)
   t87 = (v3512 * v3510)
   t88 = (v3523 >> 0x3c)
   t89 = (v3543 >> 0x20)
   t90 = (v3545 >> (zext<64>(extract<7:0>(v3525)) & 0x3f))
   t91 = zext<?>(v3560)
   t92 = zext<?>(v3563)
   t93 = (v3552 ^ v3519)
   t94 = (v3582 * v3510)
   t95 = (v3589 ^ v3326)
   t96 = (v3264 + v3251)
   t97 = (v3613 - v3611)
   t98 = (v3623 + v3615)
   t99 = (v3625 * v3564)
  t100 = (v3611 + v3637)
  t101 = (v3885 - v3877)
  t102 = (v4082 - v3877)
  t103 = (v4095 - v3912)
  t104 = (v4122 + v4114)
  t105 = (v4233 + v3877)
  t106 = (v4254 - v4246)
  t107 = (v4667 - v3877)
  t108 = (v4674 - v3912)
  t109 = (v4690 - v4431)
  t110 = (v4706 + v4698)
  t111 = (v4720 + v4718)
  t112 = (v3264 + v4722)
  t113 = (v4735 + v3633)
  t114 = (v4743 + v4233)
  t115 = (v4751 + v4431)
  t116 = (v4767 + v4759)
  t117 = (v4791 ^ v2058)
  t118 = (v4812 - v4829)
  t119 = (v4814 - v4816)
  t120 = (v4799 - v4720)
  t121 = (v4936 + v4928)
  t122 = (v4928 + v3593)
  t123 = (v4946 - v4956)
  t124 = (v4968 + v4960)
  t125 = (v4970 * v4978)
  t126 = (v4978 | v4954)
  t127 = (v4920 * v4984)
  t128 = (v4718 - v4991)
  t129 = (v5003 + v4995)
  t130 = (v4995 + v4075)
  t131 = (v5013 - v5023)
  t132 = (v5035 + v5027)
  t133 = (v5023 + v4991)
  t134 = (v5053 + v5045)
  t135 = (v4956 + v4722)
  t136 = (v5096 + v5088)
  t137 = (v5098 + v4980)
  t138 = (v5132 * v4984)
  t139 = (v5140 * v4984)
  t140 = (v5152 + v5148)
  t141 = (v5148 - v5162)
  t142 = (v5174 + v5166)
  t143 = (v5166 - v5184)
  t144 = (v5198 + v5196)
  t145 = (v5134 + v4799)
  t146 = (v5212 + v5162)
  t147 = (v5220 + v5184)
  t148 = (v5244 + v5236)
  t149 = (v5246 + v4781)
  t150 = (v5440 * v5438)
  t151 = (v5446 >> 0x20)
  t152 = (v5455 >> 0x3c)
  t153 = (v5448 >> (zext<64>(extract<7:0>(v5457)) & 0x3f))
  t154 = (v5464 ^ v5442)
  t155 = (v5473 * v5438)
  t156 = (v5480 ^ v5436)
  t157 = (v5491 * v5484)
  t158 = -(v5493)
  t159 = (v5509 * v5484)
  t160 = -(v5511)
  t161 = (v5527 * v5484)
  t162 = -(v5529)
  t163 = (v5545 * v5484)
  t164 = (v5551 ^ v5436)
  t165 = (v5553 ^ v5547)
  t166 = (v5567 * v5484)
  t167 = (v5573 - v5569)
  t168 = extract<63:56>(v2059)
  t169 = extract<55:48>(v2059)
  t170 = extract<47:40>(v2059)
  t171 = extract<39:32>(v2059)
  t172 = extract<31:24>(v2059)
  t173 = extract<23:16>(v2059)
  t174 = extract<15:8>(v2059)
  t175 = extract<63:56>(v2050)
  t176 = extract<55:48>(v2050)
  t177 = extract<47:40>(v2050)
  t178 = extract<39:32>(v2050)
  t179 = extract<31:24>(v2050)
  t180 = extract<23:16>(v2050)
  t181 = extract<15:8>(v2050)
  t182 = extract<63:56>(v2056)
  t183 = extract<55:48>(v2056)
  t184 = extract<47:40>(v2056)
  t185 = extract<39:32>(v2056)
  t186 = extract<31:24>(v2056)
  t187 = extract<23:16>(v2056)
  t188 = extract<15:8>(v2056)
  t189 = extract<63:56>(v2048)
  t190 = extract<55:48>(v2048)
  t191 = extract<47:40>(v2048)
  t192 = extract<39:32>(v2048)
  t193 = extract<31:24>(v2048)
  t194 = extract<23:16>(v2048)
  t195 = extract<15:8>(v2048)
  t196 = extract<63:56>(v2049)
  t197 = extract<55:48>(v2049)
  t198 = extract<47:40>(v2049)
  t199 = extract<39:32>(v2049)
  t200 = extract<31:24>(v2049)
  t201 = extract<23:16>(v2049)
  t202 = extract<15:8>(v2049)
  t203 = extract<63:56>(v2055)
  t204 = extract<55:48>(v2055)
  t205 = extract<47:40>(v2055)
  t206 = extract<39:32>(v2055)
  t207 = extract<31:24>(v2055)
  t208 = extract<23:16>(v2055)
  t209 = extract<15:8>(v2055)
  t210 = extract<63:56>(v2054)
  t211 = extract<55:48>(v2054)
  t212 = extract<47:40>(v2054)
  t213 = extract<39:32>(v2054)
  t214 = extract<31:24>(v2054)
  t215 = extract<23:16>(v2054)
  t216 = extract<15:8>(v2054)
  t217 = extract<63:56>(v2051)
  t218 = extract<55:48>(v2051)
  t219 = extract<47:40>(v2051)
  t220 = extract<39:32>(v2051)
  t221 = extract<31:24>(v2051)
  t222 = extract<23:16>(v2051)
  t223 = extract<15:8>(v2051)
  t224 = extract<63:56>(v2247)
  t225 = extract<55:48>(v2247)
  t226 = extract<47:40>(v2247)
  t227 = extract<39:32>(v2247)
  t228 = extract<31:24>(v2247)
  t229 = extract<23:16>(v2247)
  t230 = extract<15:8>(v2247)
  t231 = extract<63:56>(v2058)
  t232 = extract<55:48>(v2058)
  t233 = extract<47:40>(v2058)
  t234 = extract<39:32>(v2058)
  t235 = extract<31:24>(v2058)
  t236 = extract<23:16>(v2058)
  t237 = extract<15:8>(v2058)
  t238 = extract<63:56>(v2053)
  t239 = extract<55:48>(v2053)
  t240 = extract<47:40>(v2053)
  t241 = extract<39:32>(v2053)
  t242 = extract<31:24>(v2053)
  t243 = extract<23:16>(v2053)
  t244 = extract<15:8>(v2053)
  t245 = extract<63:56>(v2057)
  t246 = extract<55:48>(v2057)
  t247 = extract<47:40>(v2057)
  t248 = extract<39:32>(v2057)
  t249 = extract<31:24>(v2057)
  t250 = extract<23:16>(v2057)
  t251 = extract<15:8>(v2057)
  t252 = (v3114 - v3121)
  t253 = (extract<31:0>(v3133) & extract<31:0>(v3059))
  t254 = extract<63:56>(v3147)
  t255 = extract<55:48>(v3147)
  t256 = extract<47:40>(v3147)
  t257 = extract<39:32>(v3147)
  t258 = extract<31:24>(v3147)
  t259 = extract<23:16>(v3147)
  t260 = extract<15:8>(v3147)
  t261 = (v3482 - v3489)
  t262 = (0x1 & ((v3418 == 1) ? 0x1 : 0x0))
  t263 = zext<?>(v3559)
  t264 = (extract<31:0>(v3508) & v3560)
  t265 = extract<63:56>(v3564)
  t266 = extract<55:48>(v3564)
  t267 = extract<47:40>(v3564)
  t268 = extract<39:32>(v3564)
  t269 = extract<31:24>(v3563)
  t270 = extract<23:16>(v3563)
  t271 = extract<15:8>(v3563)
  t272 = extract<63:56>(v3593)
  t273 = extract<55:48>(v3593)
  t274 = extract<47:40>(v3593)
  t275 = extract<39:32>(v3593)
  t276 = extract<31:24>(v3593)
  t277 = extract<23:16>(v3593)
  t278 = extract<15:8>(v3593)
  t279 = extract<63:56>(v3633)
  t280 = extract<55:48>(v3633)
  t281 = extract<47:40>(v3633)
  t282 = extract<39:32>(v3633)
  t283 = extract<31:24>(v3633)
  t284 = extract<23:16>(v3633)
  t285 = extract<15:8>(v3633)
  t286 = extract<63:56>(v3877)
  t287 = extract<55:48>(v3877)
  t288 = extract<47:40>(v3877)
  t289 = extract<39:32>(v3877)
  t290 = extract<31:24>(v3877)
  t291 = extract<23:16>(v3877)
  t292 = extract<15:8>(v3877)
  t293 = extract<63:56>(v3912)
  t294 = extract<55:48>(v3912)
  t295 = extract<47:40>(v3912)
  t296 = extract<39:32>(v3912)
  t297 = extract<31:24>(v3912)
  t298 = extract<23:16>(v3912)
  t299 = extract<15:8>(v3912)
  t300 = extract<63:56>(v4233)
  t301 = extract<55:48>(v4233)
  t302 = extract<47:40>(v4233)
  t303 = extract<39:32>(v4233)
  t304 = extract<31:24>(v4233)
  t305 = extract<23:16>(v4233)
  t306 = extract<15:8>(v4233)
  t307 = extract<63:56>(v4722)
  t308 = extract<55:48>(v4722)
  t309 = extract<47:40>(v4722)
  t310 = extract<39:32>(v4722)
  t311 = extract<31:24>(v4722)
  t312 = extract<23:16>(v4722)
  t313 = extract<15:8>(v4722)
  t314 = extract<63:56>(v4781)
  t315 = extract<55:48>(v4781)
  t316 = extract<47:40>(v4781)
  t317 = extract<39:32>(v4781)
  t318 = extract<31:24>(v4781)
  t319 = extract<23:16>(v4781)
  t320 = extract<15:8>(v4781)
  t321 = extract<63:56>(v4857)
  t322 = extract<55:48>(v4857)
  t323 = extract<47:40>(v4857)
  t324 = extract<39:32>(v4857)
  t325 = extract<31:24>(v4857)
  t326 = extract<23:16>(v4857)
  t327 = extract<15:8>(v4857)
  t328 = extract<63:56>(v4888)
  t329 = extract<55:48>(v4888)
  t330 = extract<47:40>(v4888)
  t331 = extract<39:32>(v4888)
  t332 = extract<31:24>(v4888)
  t333 = extract<23:16>(v4888)
  t334 = extract<15:8>(v4888)
  t335 = extract<63:56>(v5069)
  t336 = extract<55:48>(v5069)
  t337 = extract<47:40>(v5069)
  t338 = extract<39:32>(v5069)
  t339 = extract<31:24>(v5069)
  t340 = extract<23:16>(v5069)
  t341 = extract<15:8>(v5069)
  t342 = extract<63:56>(v5106)
  t343 = extract<55:48>(v5106)
  t344 = extract<47:40>(v5106)
  t345 = extract<39:32>(v5106)
  t346 = extract<31:24>(v5106)
  t347 = extract<23:16>(v5106)
  t348 = extract<15:8>(v5106)
  t349 = extract<63:56>(v5312)
  t350 = extract<55:48>(v5312)
  t351 = extract<47:40>(v5312)
  t352 = extract<39:32>(v5312)
  t353 = extract<31:24>(v5312)
  t354 = extract<23:16>(v5312)
  t355 = extract<15:8>(v5312)
  t356 = extract<63:56>(v5316)
  t357 = extract<55:48>(v5316)
  t358 = extract<47:40>(v5316)
  t359 = extract<39:32>(v5316)
  t360 = extract<31:24>(v5316)
  t361 = extract<23:16>(v5316)
  t362 = extract<15:8>(v5316)
  t363 = extract<63:56>(v5332)
  t364 = extract<55:48>(v5332)
  t365 = extract<47:40>(v5332)
  t366 = extract<39:32>(v5332)
  t367 = extract<31:24>(v5332)
  t368 = extract<23:16>(v5332)
  t369 = extract<15:8>(v5332)
  t370 = extract<63:56>(v5290)
  t371 = extract<55:48>(v5290)
  t372 = extract<47:40>(v5290)
  t373 = extract<39:32>(v5290)
  t374 = extract<31:24>(v5290)
  t375 = extract<23:16>(v5290)
  t376 = extract<15:8>(v5290)
  t377 = extract<63:56>(v5324)
  t378 = extract<55:48>(v5324)
  t379 = extract<47:40>(v5324)
  t380 = extract<39:32>(v5324)
  t381 = extract<31:24>(v5324)
  t382 = extract<23:16>(v5324)
  t383 = extract<15:8>(v5324)
  t384 = extract<7:0>(v5569)
  t385 = (0x2 * extract<7:0>(v5569))
  t386 = (0x3 * extract<7:0>(v5569))
  t387 = (0x4 * extract<7:0>(v5569))
  t388 = (0x5 * extract<7:0>(v5569))
  t389 = (0x6 * extract<7:0>(v5569))
  t390 = (0x7 * extract<7:0>(v5569))
  t391 = (0x8 * extract<7:0>(v5569))
  t392 = (0x9 * extract<7:0>(v5569))
  t393 = (0xa * extract<7:0>(v5569))
  t394 = (0xb * extract<7:0>(v5569))
  t395 = (0xc * extract<7:0>(v5569))
  t396 = (0xd * extract<7:0>(v5569))
  t397 = (0xe * extract<7:0>(v5569))
  t398 = (0xf * extract<7:0>(v5569))
  t399 = (0x10 * extract<7:0>(v5569))
  t400 = (0x11 * extract<7:0>(v5569))
  t401 = (0x12 * extract<7:0>(v5569))
  t402 = (0x13 * extract<7:0>(v5569))
  t403 = (0x14 * extract<7:0>(v5569))
  t404 = (0x15 * extract<7:0>(v5569))
  t405 = (0x16 * extract<7:0>(v5569))
  t406 = (0x17 * extract<7:0>(v5569))
  t407 = (0x18 * extract<7:0>(v5569))
  t408 = (0x19 * extract<7:0>(v5569))
  t409 = (0x1a * extract<7:0>(v5569))
  t410 = (0x1b * extract<7:0>(v5569))
  t411 = (0x1c * extract<7:0>(v5569))
  t412 = (0x1d * extract<7:0>(v5569))
  t413 = (0x1e * extract<7:0>(v5569))
  t414 = (0x1f * extract<7:0>(v5569))
  t415 = (0x20 * extract<7:0>(v5569))
  t416 = (0x21 * extract<7:0>(v5569))
  t417 = (0x22 * extract<7:0>(v5569))
  t418 = (0x23 * extract<7:0>(v5569))
  t419 = (0x24 * extract<7:0>(v5569))
  t420 = (0x25 * extract<7:0>(v5569))
  t421 = (0x26 * extract<7:0>(v5569))
  t422 = (0x27 * extract<7:0>(v5569))
  t423 = (0x28 * extract<7:0>(v5569))
  t424 = (0x29 * extract<7:0>(v5569))
  t425 = (0x2a * extract<7:0>(v5569))
  t426 = (0x2b * extract<7:0>(v5569))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ab88db: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18006fd82: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x18006fd91: mov rdi, rdx
    rdi = v2790;

    // 0x18006fd94: xor rdi, rax
    rdi = t1;

    // 0x18006fd97: imul rdi, rax
    rdi = t2;

    // 0x18006fd9b: mov rcx, rdi
    rcx = v2803;

    // 0x18006fd9e: shr rcx, 0x3c
    rcx = t3;

    // 0x18006fda2: mov rsi, rdi
    rsi = v2803;

    // 0x18006fda5: shr rsi, 0x20
    rsi = t4;

    // 0x18006fda9: shr rsi, cl
    rsi = t5;

    // 0x18006fdac: xor rsi, rdi
    rsi = t6;

    // 0x18006fdaf: imul rsi, rax
    rsi = t7;

    // 0x18006fdbd: mov rdi, rdx
    rdi = v2790;

    // 0x18006fdc0: xor rdi, rax
    rdi = t8;

    // 0x18006fdc3: imul rdi, rax
    rdi = t9;

    // 0x18006fdc7: mov rcx, rdi
    rcx = v2854;

    // 0x18006fdca: shr rcx, 0x3c
    rcx = t10;

    // 0x18006fdce: mov r8, rdi
    r8 = v2854;

    // 0x18006fdd1: shr r8, 0x20
    r8 = t11;

    // 0x18006fdd5: shr r8, cl
    r8 = t12;

    // 0x18006fdd8: xor r8, rdi
    r8 = t13;

    // 0x18006fddb: imul r8, rax
    r8 = t14;

    // 0x18006fddf: xor r8, rsi
    r8 = t15;

    // 0x18006fdec: add rdi, r8
    rdi = t16;

    // 0x18006fdf9: mov r8, rdx
    r8 = v2790;

    // 0x18006fdfc: xor r8, rax
    r8 = t17;

    // 0x18006fdff: imul r8, rax
    r8 = t18;

    // 0x18006fe03: mov rcx, r8
    rcx = v2922;

    // 0x18006fe06: shr rcx, 0x3c
    rcx = t19;

    // 0x18006fe0a: mov r9, r8
    r9 = v2922;

    // 0x18006fe0d: shr r9, 0x20
    r9 = t20;

    // 0x18006fe11: shr r9, cl
    r9 = t21;

    // 0x18006fe14: xor r9, r8
    r9 = t22;

    // 0x18006fe17: imul r9, rax
    r9 = t23;

    // 0x18006fe1b: xor r9, rsi
    r9 = t24;

    // 0x18006fe32: mov r10, rdx
    r10 = v2790;

    // 0x18006fe35: xor r10, r8
    r10 = t25;

    // 0x18006fe38: imul r10, r8
    r10 = t26;

    // 0x18006fe3c: mov rcx, r10
    rcx = v2982;

    // 0x18006fe3f: shr rcx, 0x3c
    rcx = t27;

    // 0x18006fe43: mov r11, r10
    r11 = v2982;

    // 0x18006fe46: shr r11, 0x20
    r11 = t28;

    // 0x18006fe4a: shr r11, cl
    r11 = t29;

    // 0x18006fe4d: xor rax, r9
    rax = t30;

    // 0x18006fe50: xor r11, r10
    r11 = t31;

    // 0x18006fe53: imul r11, r8
    r11 = t32;

    // 0x18006fe57: xor r11, rsi
    r11 = t33;

    // 0x18006fe64: xor rcx, r11
    rcx = t34;

    // 0x18006fe69: or rcx, rax
    rcx = t35;

    // 0x18006fe6c: sete bl
    rbx = t36;

    // 0x18006fe79: xor rdx, r8
    rdx = t37;

    // 0x18006fe7c: imul rdx, r8
    rdx = t38;

    // 0x18006fe80: mov rcx, rdx
    rcx = v3070;

    // 0x18006fe83: shr rcx, 0x3c
    rcx = t39;

    // 0x18006fe87: mov r9, rdx
    r9 = v3070;

    // 0x18006fe8a: shr r9, 0x20
    r9 = t40;

    // 0x18006fe8e: shr r9, cl
    r9 = t41;

    // 0x18006fe91: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18006fe99: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x18006fea1: xor r9, rdx
    r9 = t42;

    // 0x18006fea4: imul r9, r8
    r9 = t43;

    // 0x18006fea8: xor r9, rsi
    r9 = t44;

    // 0x18006febd: sete cl
    rcx = t45;

    // 0x18006fec0: and ecx, ebx
    rcx = t46;

    // 0x18006fec2: imul rcx, rdi
    rcx = t47;

    // 0x18006fec6: mov r9, rcx
    r9 = v3143;

    // 0x18006fee5: mov r10, rcx
    r10 = v3181;

    // 0x18006ff01: mov r8, rax
    r8 = v3099;

    // 0x18006ff04: xor r8, rsi
    r8 = t48;

    // 0x18006ff07: imul r8, rsi
    r8 = t49;

    // 0x18006ff0b: mov rcx, r8
    rcx = v3214;

    // 0x18006ff0e: shr rcx, 0x3c
    rcx = t50;

    // 0x18006ff12: mov rdi, r8
    rdi = v3214;

    // 0x18006ff15: shr rdi, 0x20
    rdi = t51;

    // 0x18006ff19: shr rdi, cl
    rdi = t52;

    // 0x18006ff1c: sub r15, r9
    r15 = t53;

    // 0x18006ff1f: mov r13, r9
    r13 = v3147;

    // 0x18006ff27: imul r15, r10
    r15 = v3243;

    // 0x18006ff2b: xor rdi, r8
    rdi = t54;

    // 0x18006ff2e: imul rdi, rsi
    rdi = t55;

    // 0x18006ff3c: mov r9, rax
    r9 = v3099;

    // 0x18006ff3f: xor r9, r8
    r9 = t56;

    // 0x18006ff42: imul r9, r8
    r9 = t57;

    // 0x18006ff46: mov rcx, r9
    rcx = v3290;

    // 0x18006ff49: shr rcx, 0x3c
    rcx = t58;

    // 0x18006ff4d: mov rsi, r9
    rsi = v3290;

    // 0x18006ff50: shr rsi, 0x20
    rsi = t59;

    // 0x18006ff54: shr rsi, cl
    rsi = t60;

    // 0x18006ff57: xor rsi, r9
    rsi = t61;

    // 0x18006ff5a: imul rsi, r8
    rsi = t62;

    // 0x18006ff5e: xor rdi, rsi
    rdi = t63;

    // 0x18006ff75: mov r10, rax
    r10 = v3099;

    // 0x18006ff78: xor r10, r9
    r10 = t64;

    // 0x18006ff7b: imul r10, r9
    r10 = t65;

    // 0x18006ff7f: mov rcx, r10
    rcx = v3350;

    // 0x18006ff82: shr rcx, 0x3c
    rcx = t66;

    // 0x18006ff86: mov r11, r10
    r11 = v3350;

    // 0x18006ff89: shr r11, 0x20
    r11 = t67;

    // 0x18006ff8d: shr r11, cl
    r11 = t68;

    // 0x18006ff90: xor r8, rdi
    r8 = t69;

    // 0x18006ff93: xor r11, r10
    r11 = t70;

    // 0x18006ff96: imul r11, r9
    r11 = t71;

    // 0x18006ff9a: xor r11, rsi
    r11 = t72;

    // 0x18006ffa7: xor rcx, r11
    rcx = t73;

    // 0x18006ffaa: or rcx, r8
    rcx = t74;

    // 0x18006ffad: sete bl
    rbx = t75;

    // 0x18006ffba: mov r8, rax
    r8 = v3099;

    // 0x18006ffbd: xor r8, rdi
    r8 = t76;

    // 0x18006ffc0: imul r8, rdi
    r8 = t77;

    // 0x18006ffc4: mov rcx, r8
    rcx = v3433;

    // 0x18006ffc7: shr rcx, 0x3c
    rcx = t78;

    // 0x18006ffcb: mov r9, r8
    r9 = v3433;

    // 0x18006ffce: shr r9, 0x20
    r9 = t79;

    // 0x18006ffd2: shr r9, cl
    r9 = t80;

    // 0x18006ffd5: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x18006ffdd: and dl, bl
    rdx = t81;

    // 0x18006ffdf: xor r9, r8
    r9 = t82;

    // 0x18006ffe2: imul r9, rdi
    r9 = t83;

    // 0x18006ffe6: xor r9, rsi
    r9 = t84;

    // 0x18006fff8: sete dil
    rdi = t85;

    // 0x18006fffc: mov r8, rdi
    r8 = v3506;

    // 0x180070009: xor rax, rdi
    rax = t86;

    // 0x18007000c: imul rax, rdi
    rax = t87;

    // 0x180070010: mov rcx, rax
    rcx = v3519;

    // 0x180070013: shr rcx, 0x3c
    rcx = t88;

    // 0x18007001c: mov r9, rax
    r9 = v3519;

    // 0x18007001f: shr r9, 0x20
    r9 = t89;

    // 0x180070023: shr r9, cl
    r9 = t90;

    // 0x180070026: movzx ecx, dl
    rcx = t91;

    // 0x180070029: and r8d, ecx
    r8 = t92;

    // 0x180070031: xor r9, rax
    r9 = t93;

    // 0x180070034: imul r9, rdi
    r9 = t94;

    // 0x180070038: xor r9, rsi
    r9 = t95;

    // 0x180070040: lea r11, [r15 + r13]
    r11 = t96;

    // 0x180070044: mov rax, r9
    rax = v3593;

    // 0x180070047: sub rax, r11
    rax = t97;

    // 0x180070054: add rcx, rax
    rcx = t98;

    // 0x180070057: imul rcx, r8
    rcx = t99;

    // 0x18007005b: mov r10, rcx
    r10 = v3633;

    // 0x18007006f: mov r13, qword ptr [rsp + 0x20]
    r13 = v3101;

    // 0x180070095: mov rdi, r14
    rdi = v3462;

    // 0x180070098: xor rdi, rsi
    rdi = v3683;

    // 0x18007009f: mov rcx, rdi
    rcx = v3694;

    // 0x1800700a6: mov rax, rdi
    rax = v3694;

    // 0x1800700bd: mov r8, r14
    r8 = v3462;

    // 0x1800700c0: xor r8, rdi
    r8 = v3730;

    // 0x1800700c7: mov rcx, r8
    rcx = v3741;

    // 0x1800700ce: mov r9, r8
    r9 = v3741;

    // 0x1800700f0: mov rdi, r14
    rdi = v3462;

    // 0x1800700f3: xor rdi, rsi
    rdi = v3792;

    // 0x1800700fa: mov rcx, rdi
    rcx = v3803;

    // 0x180070101: mov r8, rdi
    r8 = v3803;

    // 0x180070134: add r11, r10
    r11 = t100;

    // 0x180070141: sub r8, r11
    r8 = t101;

    // 0x18007014c: imul r8, rdi
    r8 = v3887;

    // 0x180070150: mov r9, r8
    r9 = v3908;

    // 0x180070163: mov rdi, r14
    rdi = v3462;

    // 0x180070166: xor rdi, rsi
    rdi = v3923;

    // 0x18007016d: mov rcx, rdi
    rcx = v3934;

    // 0x180070174: mov r8, rdi
    r8 = v3934;

    // 0x1800701a4: mov rdi, rdx
    rdi = v4004;

    // 0x1800701b6: mov rsi, r14
    rsi = v3462;

    // 0x1800701b9: xor rsi, rdx
    rsi = v4024;

    // 0x1800701c0: mov rcx, rsi
    rcx = v4035;

    // 0x1800701c7: mov r12, rsi
    r12 = v4035;

    // 0x1800701db: mov rax, r12
    rax = v4075;

    // 0x1800701e3: sub rax, r11
    rax = t102;

    // 0x1800701eb: sub rax, r9
    rax = t103;

    // 0x1800701f8: add rcx, rax
    rcx = t104;

    // 0x1800701ff: mov r10, rcx
    r10 = v4132;

    // 0x180070212: mov rdx, r13
    rdx = v3659;

    // 0x18007023a: mov rdi, r14
    rdi = v3462;

    // 0x18007023d: xor rdi, rsi
    rdi = v4193;

    // 0x180070244: mov rcx, rdi
    rcx = v4204;

    // 0x18007024b: mov r8, rdi
    r8 = v4204;

    // 0x180070255: lea rcx, [r9 + r10]
    rcx = v3912;

    // 0x18007025e: add rcx, r11
    rcx = t105;

    // 0x18007026b: sub rbx, rcx
    rbx = t106;

    // 0x18007027f: mov rdi, r14
    rdi = v3462;

    // 0x180070282: xor rdi, rsi
    rdi = v4275;

    // 0x180070289: mov rcx, rdi
    rcx = v4286;

    // 0x180070290: mov r10, rdi
    r10 = v4286;

    // 0x1800702ae: mov r11, r14
    r11 = v3462;

    // 0x1800702b1: xor r11, rsi
    r11 = v4333;

    // 0x1800702b8: mov rcx, r11
    rcx = v4344;

    // 0x1800702bf: mov rdi, r11
    rdi = v4344;

    // 0x1800702fb: imul rbx, rdi
    rbx = v4256;

    // 0x180070310: mov r10, r14
    r10 = v3462;

    // 0x180070313: xor r10, rdi
    r10 = v4444;

    // 0x18007031a: mov rcx, r10
    rcx = v4455;

    // 0x180070321: mov r11, r10
    r11 = v4455;

    // 0x180070377: or rdx, r13
    rdx = v4530;

    // 0x18007037a: or rbp, qword ptr [rsp + 0x18]
    rbp = v4418;

    // 0x18007037f: or rbp, qword ptr [rsp + 0x10]
    rbp = v4575;

    // 0x180070384: or rbp, rdx
    rbp = v4582;

    // 0x180070391: imul rcx, rbp
    rcx = v4596;

    // 0x1800703a6: mov rax, r14
    rax = v3462;

    // 0x1800703b3: xor rax, r11
    rax = v4618;

    // 0x1800703ba: mov rcx, rax
    rcx = v4627;

    // 0x1800703c1: mov r14, rax
    r14 = v4627;

    // 0x1800703d5: sub r14, qword ptr [rsp + 0x28]
    r14 = t107;

    // 0x1800703da: sub r14, qword ptr [rsp + 0x30]
    r14 = t108;

    // 0x1800703df: sub r14, qword ptr [rsp]
    r14 = v4682;

    // 0x1800703e3: sub r14, rbx
    r14 = t109;

    // 0x1800703f0: add rax, r14
    rax = t110;

    // 0x1800703f3: mov rbp, qword ptr [rsp + 0x58]
    rbp = v2673;

    // 0x1800703f8: mov r11, qword ptr [rbp]
    r11 = v2710;

    // 0x1800703fc: mov r14, qword ptr [rsp + 0x50]
    r14 = v3147;

    // 0x180070401: lea rcx, [r14 + r11]
    rcx = t111;

    // 0x180070409: add r15, rcx
    r15 = t112;

    // 0x18007040c: add r15, qword ptr [rsp + 8]
    r15 = t113;

    // 0x180070411: add r15, qword ptr [rsp + 0x38]
    r15 = t114;

    // 0x180070416: add r15, rbx
    r15 = t115;

    // 0x180070423: add r8, r15
    r8 = t116;

    // 0x18007042a: add r8, rax
    r8 = v4769;

    // 0x18007043a: mov r10, qword ptr [rbp + 0x50]
    r10 = v2234;

    // 0x180070443: mov rdi, qword ptr [rbp + 0x78]
    rdi = v2048;

    // 0x180070447: mov rbx, qword ptr [rbp + 0x80]
    rbx = v2049;

    // 0x18007044e: mov r15, qword ptr [rbp + 0xf0]
    r15 = v2247;

    // 0x180070459: xor rax, qword ptr [rbp + 0x120]
    rax = t117;

    // 0x180070460: mov rcx, qword ptr [rsp + 0x40]
    rcx = v4168;

    // 0x180070465: or rcx, rdx
    rcx = v4568;

    // 0x180070468: sub rdi, rax
    rdi = t118;

    // 0x18007046f: add rdi, rax
    rdi = v4829;

    // 0x180070476: sub rbx, r15
    rbx = t119;

    // 0x18007047d: add rbx, r15
    rbx = v4816;

    // 0x18007049b: sub r10, r14
    r10 = t120;

    // 0x1800704a8: add rax, r10
    rax = t121;

    // 0x1800704ab: add r10, qword ptr [rsp + 0x60]
    r10 = t122;

    // 0x1800704b0: mov r15, qword ptr [rsp + 0x70]
    r15 = v3181;

    // 0x1800704b5: imul rax, r15
    rax = v4938;

    // 0x1800704b9: sub r10, rax
    r10 = t123;

    // 0x1800704c6: add rbx, r10
    rbx = t124;

    // 0x1800704c9: mov rsi, qword ptr [rsp + 0x68]
    rsi = v3564;

    // 0x1800704ce: imul rbx, rsi
    rbx = t125;

    // 0x1800704d2: or rsi, r15
    rsi = t126;

    // 0x1800704d5: imul rdi, rsi
    rdi = t127;

    // 0x1800704d9: sub r11, rdi
    r11 = t128;

    // 0x1800704e6: add rdx, r11
    rdx = t129;

    // 0x1800704e9: add r11, r12
    r11 = t130;

    // 0x1800704ec: mov rcx, qword ptr [rsp + 0x48]
    rcx = v3895;

    // 0x1800704f1: imul rdx, rcx
    rdx = v5005;

    // 0x1800704f5: sub r11, rdx
    r11 = t131;

    // 0x180070502: add r9, r11
    r9 = t132;

    // 0x180070505: add rdx, rdi
    rdx = t133;

    // 0x180070512: add rdi, rdx
    rdi = t134;

    // 0x180070515: mov r10, qword ptr [rsp + 0x10]
    r10 = v4004;

    // 0x18007051e: add rdi, r9
    rdi = v5055;

    // 0x180070528: add rax, qword ptr [rsp]
    rax = t135;

    // 0x180070536: add rdx, rax
    rdx = t136;

    // 0x180070539: add rdx, rbx
    rdx = t137;

    // 0x180070543: or r10, rcx
    r10 = v5021;

    // 0x180070550: imul rax, rsi
    rax = t138;

    // 0x180070565: imul rdi, rsi
    rdi = t139;

    // 0x180070573: add rdx, rdi
    rdx = t140;

    // 0x180070576: imul rdx, r10
    rdx = v5154;

    // 0x18007057a: sub rdi, rdx
    rdi = t141;

    // 0x180070587: add rsi, rdi
    rsi = t142;

    // 0x18007058a: imul rsi, qword ptr [rsp + 0x18]
    rsi = v5176;

    // 0x180070590: sub rdi, rsi
    rdi = t143;

    // 0x180070593: mov r9, rdi
    r9 = v5188;

    // 0x1800705a0: add rdi, r9
    rdi = t144;

    // 0x1800705a7: add rax, qword ptr [rsp + 8]
    rax = t145;

    // 0x1800705ac: add rax, rdx
    rax = t146;

    // 0x1800705af: add rax, rsi
    rax = t147;

    // 0x1800705b2: add rax, rdi
    rax = v5228;

    // 0x1800705bf: add rcx, rax
    rcx = t148;

    // 0x1800705c2: add rcx, r8
    rcx = t149;

    // 0x1800705c5: mov r12, rbp
    r12 = v4716;

    // 0x1800705cc: pop rbp
    rbp = v2057;

    // 0x1803df4c7: mov rsp, r12
    rsp = v5262;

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
    rcx = v4857;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v4888;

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
    rax = v4612;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v5304;

    // 0x180198970: mov r8, rcx
    r8 = v5304;

    // 0x180198973: imul r8, rax
    r8 = t150;

    // 0x180198977: mov r14, r8
    r14 = v5442;

    // 0x18019897a: shr r14, 0x20
    r14 = t151;

    // 0x18019897e: mov rcx, r8
    rcx = v5442;

    // 0x180198981: shr rcx, 0x3c
    rcx = t152;

    // 0x180198985: shr r14, cl
    r14 = t153;

    // 0x180198988: mov rsi, rdx
    rsi = v5306;

    // 0x18019898b: xor r14, r8
    r14 = t154;

    // 0x18019898e: imul r14, rax
    r14 = t155;

    // 0x180198992: xor r14, rdi
    r14 = t156;

    // 0x18019899f: imul rax, r14
    rax = t157;

    // 0x1801989aa: neg rax
    rax = t158;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t159;

    // 0x1801989c6: neg rax
    rax = t160;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t161;

    // 0x1801989e2: neg rax
    rax = t162;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t163;

    // 0x180198a01: xor r8, rdi
    r8 = t164;

    // 0x180198a04: xor r8, rax
    r8 = t165;

    // 0x180198a11: imul rax, r14
    rax = t166;

    // 0x180198a1c: sub r9, rax
    r9 = t167;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t168;
    *(uint8_t*)0x7fff001fee4e = t169;
    *(uint8_t*)0x7fff001fee4d = t170;
    *(uint8_t*)0x7fff001fee4c = t171;
    *(uint8_t*)0x7fff001fee4b = t172;
    *(uint8_t*)0x7fff001fee4a = t173;
    *(uint8_t*)0x7fff001fee49 = t174;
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
    *(uint8_t*)0x7fff001fee7f = t175;
    *(uint8_t*)0x7fff001fee7e = t176;
    *(uint8_t*)0x7fff001fee7d = t177;
    *(uint8_t*)0x7fff001fee7c = t178;
    *(uint8_t*)0x7fff001fee7b = t179;
    *(uint8_t*)0x7fff001fee7a = t180;
    *(uint8_t*)0x7fff001fee79 = t181;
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
    *(uint8_t*)0x7fff001fee27 = t182;
    *(uint8_t*)0x7fff001fee26 = t183;
    *(uint8_t*)0x7fff001fee25 = t184;
    *(uint8_t*)0x7fff001fee24 = t185;
    *(uint8_t*)0x7fff001fee23 = t186;
    *(uint8_t*)0x7fff001fee22 = t187;
    *(uint8_t*)0x7fff001fee21 = t188;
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
    *(uint8_t*)0x7fff001feebf = t189;
    *(uint8_t*)0x7fff001feebe = t190;
    *(uint8_t*)0x7fff001feebd = t191;
    *(uint8_t*)0x7fff001feebc = t192;
    *(uint8_t*)0x7fff001feebb = t193;
    *(uint8_t*)0x7fff001feeba = t194;
    *(uint8_t*)0x7fff001feeb9 = t195;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t196;
    *(uint8_t*)0x7fff001feec6 = t197;
    *(uint8_t*)0x7fff001feec5 = t198;
    *(uint8_t*)0x7fff001feec4 = t199;
    *(uint8_t*)0x7fff001feec3 = t200;
    *(uint8_t*)0x7fff001feec2 = t201;
    *(uint8_t*)0x7fff001feec1 = t202;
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
    *(uint8_t*)0x7fff001feee7 = t203;
    *(uint8_t*)0x7fff001feee6 = t204;
    *(uint8_t*)0x7fff001feee5 = t205;
    *(uint8_t*)0x7fff001feee4 = t206;
    *(uint8_t*)0x7fff001feee3 = t207;
    *(uint8_t*)0x7fff001feee2 = t208;
    *(uint8_t*)0x7fff001feee1 = t209;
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
    *(uint8_t*)0x7fff001feeff = t210;
    *(uint8_t*)0x7fff001feefe = t211;
    *(uint8_t*)0x7fff001feefd = t212;
    *(uint8_t*)0x7fff001feefc = t213;
    *(uint8_t*)0x7fff001feefb = t214;
    *(uint8_t*)0x7fff001feefa = t215;
    *(uint8_t*)0x7fff001feef9 = t216;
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
    *(uint8_t*)0x7fff001fef0f = t217;
    *(uint8_t*)0x7fff001fef0e = t218;
    *(uint8_t*)0x7fff001fef0d = t219;
    *(uint8_t*)0x7fff001fef0c = t220;
    *(uint8_t*)0x7fff001fef0b = t221;
    *(uint8_t*)0x7fff001fef0a = t222;
    *(uint8_t*)0x7fff001fef09 = t223;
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
    *(uint8_t*)0x7fff001fef37 = t224;
    *(uint8_t*)0x7fff001fef36 = t225;
    *(uint8_t*)0x7fff001fef35 = t226;
    *(uint8_t*)0x7fff001fef34 = t227;
    *(uint8_t*)0x7fff001fef33 = t228;
    *(uint8_t*)0x7fff001fef32 = t229;
    *(uint8_t*)0x7fff001fef31 = t230;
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
    *(uint8_t*)0x7fff001fef67 = t231;
    *(uint8_t*)0x7fff001fef66 = t232;
    *(uint8_t*)0x7fff001fef65 = t233;
    *(uint8_t*)0x7fff001fef64 = t234;
    *(uint8_t*)0x7fff001fef63 = t235;
    *(uint8_t*)0x7fff001fef62 = t236;
    *(uint8_t*)0x7fff001fef61 = t237;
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
    *(uint8_t*)0x7fff001fef7f = t238;
    *(uint8_t*)0x7fff001fef7e = t239;
    *(uint8_t*)0x7fff001fef7d = t240;
    *(uint8_t*)0x7fff001fef7c = t241;
    *(uint8_t*)0x7fff001fef7b = t242;
    *(uint8_t*)0x7fff001fef7a = t243;
    *(uint8_t*)0x7fff001fef79 = t244;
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
    *(uint8_t*)0x7fff001fefbf = t245;
    *(uint8_t*)0x7fff001fefbe = t246;
    *(uint8_t*)0x7fff001fefbd = t247;
    *(uint8_t*)0x7fff001fefbc = t248;
    *(uint8_t*)0x7fff001fefbb = t249;
    *(uint8_t*)0x7fff001fefba = t250;
    *(uint8_t*)0x7fff001fefb9 = t251;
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

    // 0x1803c0ddd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ab88ec: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ab88fd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18006fd7d: push rbp
    *(uint8_t*)0x7fff001fee37 = t245;
    *(uint8_t*)0x7fff001fee36 = t246;
    *(uint8_t*)0x7fff001fee35 = t247;
    *(uint8_t*)0x7fff001fee34 = t248;
    *(uint8_t*)0x7fff001fee33 = t249;
    *(uint8_t*)0x7fff001fee32 = t250;
    *(uint8_t*)0x7fff001fee31 = t251;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18006feb5: cmp r9, rcx
    *(bytes<0>*)<sym> = t252;

    // 0x18006fec0: and ecx, ebx
    *(bytes<0>*)<sym> = t253;

    // 0x18006fed5: mov qword ptr [rsp + 0x20], r10
    *(uint8_t*)0x7fff001feddf = 0xbe;
    *(uint8_t*)0x7fff001fedde = 0xb2;
    *(uint8_t*)0x7fff001feddd = 0x86;
    *(uint8_t*)0x7fff001feddc = 0x84;
    *(uint8_t*)0x7fff001feddb = 0x32;
    *(uint8_t*)0x7fff001fedda = 0x8d;
    *(uint8_t*)0x7fff001fedd9 = 0x1;
    *(uint64_t*)0x7fff001fedd8 = v3101;

    // 0x18006feda: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x58d6ef1143f6df5c;

    // 0x18006fee8: mov qword ptr [rsp + 0x70], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v3181;

    // 0x18006ff22: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fee0f = t254;
    *(uint8_t*)0x7fff001fee0e = t255;
    *(uint8_t*)0x7fff001fee0d = t256;
    *(uint8_t*)0x7fff001fee0c = t257;
    *(uint8_t*)0x7fff001fee0b = t258;
    *(uint8_t*)0x7fff001fee0a = t259;
    *(uint8_t*)0x7fff001fee09 = t260;
    *(uint64_t*)0x7fff001fee08 = v3147;

    // 0x18006fff5: cmp r9, rcx
    *(bytes<0>*)<sym> = t261;

    // 0x180070017: mov qword ptr [rsp + 0x58], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xee;
    *(uint64_t*)0x7fff001fee10 = v2673;

    // 0x180070026: movzx ecx, dl
    *(bytes<0>*)<sym> = t262;
    *(bytes<0>*)<sym> = t263;

    // 0x180070029: and r8d, ecx
    *(bytes<0>*)<sym> = t264;

    // 0x18007002c: mov qword ptr [rsp + 0x68], r8
    *(uint8_t*)0x7fff001fee27 = t265;
    *(uint8_t*)0x7fff001fee26 = t266;
    *(uint8_t*)0x7fff001fee25 = t267;
    *(uint8_t*)0x7fff001fee24 = t268;
    *(uint8_t*)0x7fff001fee23 = t269;
    *(uint8_t*)0x7fff001fee22 = t270;
    *(uint8_t*)0x7fff001fee21 = t271;
    *(uint64_t*)0x7fff001fee20 = v3564;

    // 0x18007003b: mov qword ptr [rsp + 0x60], r9
    *(uint8_t*)0x7fff001fee1f = t272;
    *(uint8_t*)0x7fff001fee1e = t273;
    *(uint8_t*)0x7fff001fee1d = t274;
    *(uint8_t*)0x7fff001fee1c = t275;
    *(uint8_t*)0x7fff001fee1b = t276;
    *(uint8_t*)0x7fff001fee1a = t277;
    *(uint8_t*)0x7fff001fee19 = t278;
    *(uint64_t*)0x7fff001fee18 = v3593;

    // 0x18007005e: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fedc7 = t279;
    *(uint8_t*)0x7fff001fedc6 = t280;
    *(uint8_t*)0x7fff001fedc5 = t281;
    *(uint8_t*)0x7fff001fedc4 = t282;
    *(uint8_t*)0x7fff001fedc3 = t283;
    *(uint8_t*)0x7fff001fedc2 = t284;
    *(uint8_t*)0x7fff001fedc1 = t285;
    *(uint64_t*)0x7fff001fedc0 = v3633;

    // 0x180070074: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2a228a3545362fcd;

    // 0x180070085: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2a228a3545362fce;

    // 0x180070147: mov qword ptr [rsp + 0x48], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3895;

    // 0x180070194: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x3bcc5ff0de8be237;

    // 0x1800701a7: mov qword ptr [rsp + 0x10], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4004;

    // 0x1800701de: mov qword ptr [rsp + 0x28], r11
    *(uint8_t*)0x7fff001fede7 = t286;
    *(uint8_t*)0x7fff001fede6 = t287;
    *(uint8_t*)0x7fff001fede5 = t288;
    *(uint8_t*)0x7fff001fede4 = t289;
    *(uint8_t*)0x7fff001fede3 = t290;
    *(uint8_t*)0x7fff001fede2 = t291;
    *(uint8_t*)0x7fff001fede1 = t292;
    *(uint64_t*)0x7fff001fede0 = v3877;

    // 0x1800701e6: mov qword ptr [rsp + 0x30], r9
    *(uint8_t*)0x7fff001fedef = t293;
    *(uint8_t*)0x7fff001fedee = t294;
    *(uint8_t*)0x7fff001feded = t295;
    *(uint8_t*)0x7fff001fedec = t296;
    *(uint8_t*)0x7fff001fedeb = t297;
    *(uint8_t*)0x7fff001fedea = t298;
    *(uint8_t*)0x7fff001fede9 = t299;
    *(uint64_t*)0x7fff001fede8 = v3912;

    // 0x180070202: mov qword ptr [rsp], rcx
    *(uint64_t*)0x7fff001fedb8 = v4132;

    // 0x180070215: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf842077a20358cb;

    // 0x18007021b: mov qword ptr [rsp + 0x40], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4168;

    // 0x18007022a: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf842077a20358cc;

    // 0x180070259: mov qword ptr [rsp + 0x38], rcx
    *(uint8_t*)0x7fff001fedf7 = t300;
    *(uint8_t*)0x7fff001fedf6 = t301;
    *(uint8_t*)0x7fff001fedf5 = t302;
    *(uint8_t*)0x7fff001fedf4 = t303;
    *(uint8_t*)0x7fff001fedf3 = t304;
    *(uint8_t*)0x7fff001fedf2 = t305;
    *(uint8_t*)0x7fff001fedf1 = t306;
    *(uint64_t*)0x7fff001fedf0 = v4233;

    // 0x1800702f6: mov qword ptr [rsp + 0x18], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4418;

    // 0x180070345: cmp r11, rax
    *(bytes<0>*)<sym> = 0x5191de485d4aec55;

    // 0x180070405: mov qword ptr [rsp], rcx
    *(uint8_t*)0x7fff001fedbf = t307;
    *(uint8_t*)0x7fff001fedbe = t308;
    *(uint8_t*)0x7fff001fedbd = t309;
    *(uint8_t*)0x7fff001fedbc = t310;
    *(uint8_t*)0x7fff001fedbb = t311;
    *(uint8_t*)0x7fff001fedba = t312;
    *(uint8_t*)0x7fff001fedb9 = t313;
    *(uint64_t*)0x7fff001fedb8 = v4722;

    // 0x18007043e: mov qword ptr [rsp + 8], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x7f;
    *(uint8_t*)0x7fff001fedc2 = 0xff;
    *(uint8_t*)0x7fff001fedc1 = 0xb6;
    *(uint64_t*)0x7fff001fedc0 = v4799;

    // 0x180070455: mov qword ptr [rbp], r8
    *(uint8_t*)0x7fff001fee47 = t314;
    *(uint8_t*)0x7fff001fee46 = t315;
    *(uint8_t*)0x7fff001fee45 = t316;
    *(uint8_t*)0x7fff001fee44 = t317;
    *(uint8_t*)0x7fff001fee43 = t318;
    *(uint8_t*)0x7fff001fee42 = t319;
    *(uint8_t*)0x7fff001fee41 = t320;
    *(uint64_t*)0x7fff001fee40 = v4781;

    // 0x180070472: mov qword ptr [rbp + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t321;
    *(uint8_t*)0x7fff001feebe = t322;
    *(uint8_t*)0x7fff001feebd = t323;
    *(uint8_t*)0x7fff001feebc = t324;
    *(uint8_t*)0x7fff001feebb = t325;
    *(uint8_t*)0x7fff001feeba = t326;
    *(uint8_t*)0x7fff001feeb9 = t327;
    *(uint64_t*)0x7fff001feeb8 = v4857;

    // 0x180070480: mov qword ptr [rbp + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t328;
    *(uint8_t*)0x7fff001feec6 = t329;
    *(uint8_t*)0x7fff001feec5 = t330;
    *(uint8_t*)0x7fff001feec4 = t331;
    *(uint8_t*)0x7fff001feec3 = t332;
    *(uint8_t*)0x7fff001feec2 = t333;
    *(uint8_t*)0x7fff001feec1 = t334;
    *(uint64_t*)0x7fff001feec0 = v4888;

    // 0x180070487: mov qword ptr [rbp + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v4612;

    // 0x180070521: mov qword ptr [rbp + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t335;
    *(uint8_t*)0x7fff001fefde = t336;
    *(uint8_t*)0x7fff001fefdd = t337;
    *(uint8_t*)0x7fff001fefdc = t338;
    *(uint8_t*)0x7fff001fefdb = t339;
    *(uint8_t*)0x7fff001fefda = t340;
    *(uint8_t*)0x7fff001fefd9 = t341;
    *(uint64_t*)0x7fff001fefd8 = v5069;

    // 0x18007053c: mov qword ptr [rbp + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t342;
    *(uint8_t*)0x7fff001fefe6 = t343;
    *(uint8_t*)0x7fff001fefe5 = t344;
    *(uint8_t*)0x7fff001fefe4 = t345;
    *(uint8_t*)0x7fff001fefe3 = t346;
    *(uint8_t*)0x7fff001fefe2 = t347;
    *(uint8_t*)0x7fff001fefe1 = t348;
    *(uint64_t*)0x7fff001fefe0 = v5106;

    // 0x1803df4ca: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xf4;
    *(uint64_t*)0x7fff001fee38 = 0x1803df4cf;

    // 0x1803df4d7: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xf4;
    *(uint64_t*)0x7fff001feff8 = 0x1803df4dc;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t349;
    *(uint8_t*)0x7fff001feff6 = t350;
    *(uint8_t*)0x7fff001feff5 = t351;
    *(uint8_t*)0x7fff001feff4 = t352;
    *(uint8_t*)0x7fff001feff3 = t353;
    *(uint8_t*)0x7fff001feff2 = t354;
    *(uint8_t*)0x7fff001feff1 = t355;
    *(uint64_t*)0x7fff001feff0 = v5312;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t356;
    *(uint8_t*)0x7fff001fefee = t357;
    *(uint8_t*)0x7fff001fefed = t358;
    *(uint8_t*)0x7fff001fefec = t359;
    *(uint8_t*)0x7fff001fefeb = t360;
    *(uint8_t*)0x7fff001fefea = t361;
    *(uint8_t*)0x7fff001fefe9 = t362;
    *(uint64_t*)0x7fff001fefe8 = v5316;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t363;
    *(uint8_t*)0x7fff001fefe6 = t364;
    *(uint8_t*)0x7fff001fefe5 = t365;
    *(uint8_t*)0x7fff001fefe4 = t366;
    *(uint8_t*)0x7fff001fefe3 = t367;
    *(uint8_t*)0x7fff001fefe2 = t368;
    *(uint8_t*)0x7fff001fefe1 = t369;
    *(uint64_t*)0x7fff001fefe0 = v5332;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t370;
    *(uint8_t*)0x7fff001fefde = t371;
    *(uint8_t*)0x7fff001fefdd = t372;
    *(uint8_t*)0x7fff001fefdc = t373;
    *(uint8_t*)0x7fff001fefdb = t374;
    *(uint8_t*)0x7fff001fefda = t375;
    *(uint8_t*)0x7fff001fefd9 = t376;
    *(uint64_t*)0x7fff001fefd8 = v5290;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t377;
    *(uint8_t*)0x7fff001fefd6 = t378;
    *(uint8_t*)0x7fff001fefd5 = t379;
    *(uint8_t*)0x7fff001fefd4 = t380;
    *(uint8_t*)0x7fff001fefd3 = t381;
    *(uint8_t*)0x7fff001fefd2 = t382;
    *(uint8_t*)0x7fff001fefd1 = t383;
    *(uint64_t*)0x7fff001fefd0 = v5324;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x5b7355d30520f94a: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t384;
    *(uint8_t*)0xf8319a1fc83a14dc = t384;

    // 0x5b7355d30520f94c: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t385;
    *(uint8_t*)0xf8319a1fc83a14dc = t385;

    // 0x5b7355d30520f94e: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t386;
    *(uint8_t*)0xf8319a1fc83a14dc = t386;

    // 0x5b7355d30520f950: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t387;
    *(uint8_t*)0xf8319a1fc83a14dc = t387;

    // 0x5b7355d30520f952: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t388;
    *(uint8_t*)0xf8319a1fc83a14dc = t388;

    // 0x5b7355d30520f954: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t389;
    *(uint8_t*)0xf8319a1fc83a14dc = t389;

    // 0x5b7355d30520f956: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t390;
    *(uint8_t*)0xf8319a1fc83a14dc = t390;

    // 0x5b7355d30520f958: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t391;
    *(uint8_t*)0xf8319a1fc83a14dc = t391;

    // 0x5b7355d30520f95a: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t392;
    *(uint8_t*)0xf8319a1fc83a14dc = t392;

    // 0x5b7355d30520f95c: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t393;
    *(uint8_t*)0xf8319a1fc83a14dc = t393;

    // 0x5b7355d30520f95e: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t394;
    *(uint8_t*)0xf8319a1fc83a14dc = t394;

    // 0x5b7355d30520f960: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t395;
    *(uint8_t*)0xf8319a1fc83a14dc = t395;

    // 0x5b7355d30520f962: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t396;
    *(uint8_t*)0xf8319a1fc83a14dc = t396;

    // 0x5b7355d30520f964: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t397;
    *(uint8_t*)0xf8319a1fc83a14dc = t397;

    // 0x5b7355d30520f966: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t398;
    *(uint8_t*)0xf8319a1fc83a14dc = t398;

    // 0x5b7355d30520f968: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t399;
    *(uint8_t*)0xf8319a1fc83a14dc = t399;

    // 0x5b7355d30520f96a: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t400;
    *(uint8_t*)0xf8319a1fc83a14dc = t400;

    // 0x5b7355d30520f96c: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t401;
    *(uint8_t*)0xf8319a1fc83a14dc = t401;

    // 0x5b7355d30520f96e: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t402;
    *(uint8_t*)0xf8319a1fc83a14dc = t402;

    // 0x5b7355d30520f970: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t403;
    *(uint8_t*)0xf8319a1fc83a14dc = t403;

    // 0x5b7355d30520f972: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t404;
    *(uint8_t*)0xf8319a1fc83a14dc = t404;

    // 0x5b7355d30520f974: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t405;
    *(uint8_t*)0xf8319a1fc83a14dc = t405;

    // 0x5b7355d30520f976: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t406;
    *(uint8_t*)0xf8319a1fc83a14dc = t406;

    // 0x5b7355d30520f978: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t407;
    *(uint8_t*)0xf8319a1fc83a14dc = t407;

    // 0x5b7355d30520f97a: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t408;
    *(uint8_t*)0xf8319a1fc83a14dc = t408;

    // 0x5b7355d30520f97c: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t409;
    *(uint8_t*)0xf8319a1fc83a14dc = t409;

    // 0x5b7355d30520f97e: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t410;
    *(uint8_t*)0xf8319a1fc83a14dc = t410;

    // 0x5b7355d30520f980: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t411;
    *(uint8_t*)0xf8319a1fc83a14dc = t411;

    // 0x5b7355d30520f982: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t412;
    *(uint8_t*)0xf8319a1fc83a14dc = t412;

    // 0x5b7355d30520f984: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t413;
    *(uint8_t*)0xf8319a1fc83a14dc = t413;

    // 0x5b7355d30520f986: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t414;
    *(uint8_t*)0xf8319a1fc83a14dc = t414;

    // 0x5b7355d30520f988: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t415;
    *(uint8_t*)0xf8319a1fc83a14dc = t415;

    // 0x5b7355d30520f98a: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t416;
    *(uint8_t*)0xf8319a1fc83a14dc = t416;

    // 0x5b7355d30520f98c: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t417;
    *(uint8_t*)0xf8319a1fc83a14dc = t417;

    // 0x5b7355d30520f98e: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t418;
    *(uint8_t*)0xf8319a1fc83a14dc = t418;

    // 0x5b7355d30520f990: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t419;
    *(uint8_t*)0xf8319a1fc83a14dc = t419;

    // 0x5b7355d30520f992: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t420;
    *(uint8_t*)0xf8319a1fc83a14dc = t420;

    // 0x5b7355d30520f994: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t421;
    *(uint8_t*)0xf8319a1fc83a14dc = t421;

    // 0x5b7355d30520f996: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t422;
    *(uint8_t*)0xf8319a1fc83a14dc = t422;

    // 0x5b7355d30520f998: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t423;
    *(uint8_t*)0xf8319a1fc83a14dc = t423;

    // 0x5b7355d30520f99a: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t424;
    *(uint8_t*)0xf8319a1fc83a14dc = t424;

    // 0x5b7355d30520f99c: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t425;
    *(uint8_t*)0xf8319a1fc83a14dc = t425;

    // 0x5b7355d30520f99e: add byte ptr [rax], al
    *(uint8_t*)0xf8319a1fc83a14dc = t426;
    *(uint8_t*)0xf8319a1fc83a14dc = t426;
```
