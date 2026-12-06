# Devirtualized pseudocode — chain driver_14043fe99

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043fe99` |
| seed | `0x72df9b7c1a0b0b49` |
| insns_emulated | `3406` |
| expected_insns | `720` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3ac5c0532799f20c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 720 |
| raw mem_writes | 6174 |
| stmts after lifting | 1784 |
| constant-only writes before fold | 996 |
| constant-only writes after fold  | 996 |
| byte-stores coalesced | 95 |
| stmts killed by DCE | 444 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.67 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xd723cb8a2df5e9f8
   rdx = 0x3ac5c0532799ddc2
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x3ac5c0532799f20e
```

## CSE common sub-expressions

```
    t1 = (v2807 ^ v2980)
    t2 = (v2984 * v2980)
    t3 = (v2995 >> 0x3c)
    t4 = (v3004 >> 0x20)
    t5 = (v3006 >> (zext<64>(extract<7:0>(v2997)) & 0x3f))
    t6 = (v3013 ^ v2991)
    t7 = (v3031 ^ v3029)
    t8 = (v3033 * v3029)
    t9 = (v3044 >> 0x3c)
   t10 = (v3053 >> 0x20)
   t11 = (v3055 >> (zext<64>(extract<7:0>(v3046)) & 0x3f))
   t12 = (v3027 * v2980)
   t13 = (v3062 ^ v3040)
   t14 = (v3073 * v3029)
   t15 = (v3080 ^ v3069)
   t16 = (v3093 ^ v3091)
   t17 = (v3106 * v3091)
   t18 = (v3117 >> 0x3c)
   t19 = (v3126 >> 0x20)
   t20 = (v3128 >> (zext<64>(extract<7:0>(v3119)) & 0x3f))
   t21 = (v3142 ^ v3084)
   t22 = (v3135 ^ v3113)
   t23 = (v3151 * v3091)
   t24 = (v3158 ^ v3069)
   t25 = (v3182 ^ v3175)
   t26 = (v3184 | v3144)
   t27 = concat(extract<63:8>(v3069), ((v3235 == 1) ? 0x1 : 0x0))
   t28 = (v2982 ^ v3239)
   t29 = (v3241 * v3239)
   t30 = (v3252 >> 0x3c)
   t31 = (v3261 >> 0x20)
   t32 = (v3263 >> (zext<64>(extract<7:0>(v3254)) & 0x3f))
   t33 = (v3270 ^ v3248)
   t34 = (v3277 * v3239)
   t35 = concat(extract<63:8>(v3069), 0x0)
   t36 = (v3284 ^ v3162)
   t37 = concat(0x0, ((v3310 == 1) ? 0x1 : 0x0))
   t38 = (v3359 ^ v3357)
   t39 = (v3361 * v3357)
   t40 = (v3372 >> 0x3c)
   t41 = (v3381 >> 0x20)
   t42 = (v3383 >> (zext<64>(extract<7:0>(v3374)) & 0x3f))
   t43 = (v3399 ^ v3397)
   t44 = (v3401 * v3397)
   t45 = (v3412 >> 0x3c)
   t46 = (v3421 >> 0x20)
   t47 = (v3423 >> (zext<64>(extract<7:0>(v3414)) & 0x3f))
   t48 = (v3390 ^ v3368)
   t49 = (v3437 * v3357)
   t50 = (v3430 ^ v3408)
   t51 = (v3448 * v3397)
   t52 = (v3455 ^ v3444)
   t53 = (v3466 ^ v3459)
   t54 = (v3488 ^ v3475)
   t55 = (v3490 * v3475)
   t56 = (v3501 >> 0x3c)
   t57 = (v3510 >> 0x20)
   t58 = (v3512 >> (zext<64>(extract<7:0>(v3503)) & 0x3f))
   t59 = (v3519 ^ v3497)
   t60 = (v3526 * v3475)
   t61 = (v3533 ^ v3444)
   t62 = (v3555 ^ v3537)
   t63 = (v3355 ^ v3564)
   t64 = (v3566 * v3564)
   t65 = (v3577 >> 0x3c)
   t66 = (v3586 >> 0x20)
   t67 = (v3588 >> (zext<64>(extract<7:0>(v3579)) & 0x3f))
   t68 = (v3557 | v3468)
   t69 = (v3595 ^ v3573)
   t70 = (v3609 * v3564)
   t71 = (v3616 ^ v3444)
   t72 = (v3627 ^ v3620)
   t73 = (v3629 | v3602)
   t74 = concat(0x0, ((v3657 == 1) ? 0x1 : 0x0))
   t75 = (v3928 + v4360)
   t76 = (v4978 ^ v4976)
   t77 = (v4980 * v4976)
   t78 = (v4991 >> 0x3c)
   t79 = (v5000 >> 0x20)
   t80 = (v5002 >> (zext<64>(extract<7:0>(v4993)) & 0x3f))
   t81 = (v5009 ^ v4987)
   t82 = (v5016 * v4976)
   t83 = (v5023 ^ v3069)
   t84 = (v5052 - v4968)
   t85 = (v5070 + v5062)
   t86 = (v5084 ^ v5080)
   t87 = (v5086 * v5080)
   t88 = (v5097 >> 0x3c)
   t89 = (v5106 >> 0x20)
   t90 = (v5108 >> (zext<64>(extract<7:0>(v5099)) & 0x3f))
   t91 = (v5115 ^ v5093)
   t92 = (v5122 * v5080)
   t93 = (v5129 ^ v3444)
   t94 = (v5133 - v4968)
   t95 = (v5200 + v5192)
   t96 = (v5261 * v5263)
   t97 = (v5263 - v5082)
   t98 = -(v5287)
   t99 = (v5271 - v5309)
  t100 = (v5265 - v5287)
  t101 = (v5325 - v5305)
  t102 = (v5305 + v5287)
  t103 = (v5486 - v5484)
  t104 = (v5496 + v5484)
  t105 = (v5617 * v5619)
  t106 = (v5638 * v5632)
  t107 = (v5640 + v5621)
  t108 = (v5632 * v5615)
  t109 = (v5636 * v5619)
  t110 = (v5652 + v5656)
  t111 = zext<?>(v5668)
  t112 = (v5671 * v5669)
  t113 = (v5673 + v5660)
  t114 = (v5660 + v5669)
  t115 = (v5767 * v5769)
  t116 = (v5775 + v5769)
  t117 = (v5771 + v5775)
  t118 = (v5821 - v5817)
  t119 = (v5777 - v5829)
  t120 = (v5891 + v5829)
  t121 = (v5917 + v5909)
  t122 = (v5027 - v5994)
  t123 = (v6010 + v6002)
  t124 = (v6423 * v6421)
  t125 = (v6429 >> 0x20)
  t126 = (v6438 >> 0x3c)
  t127 = (v6431 >> (zext<64>(extract<7:0>(v6440)) & 0x3f))
  t128 = (v6447 ^ v6425)
  t129 = (v6454 * v6421)
  t130 = (v6461 ^ v6419)
  t131 = concat(extract<63:8>(v6359), 0x0)
  t132 = (v6476 * v6465)
  t133 = (v6482 ^ v6419)
  t134 = (v6484 ^ v6478)
  t135 = (v6498 * v6465)
  t136 = (v6504 - v6500)
  t137 = extract<63:56>(v2048)
  t138 = extract<55:48>(v2048)
  t139 = extract<47:40>(v2048)
  t140 = extract<39:32>(v2048)
  t141 = extract<31:24>(v2048)
  t142 = extract<23:16>(v2048)
  t143 = extract<15:8>(v2048)
  t144 = extract<63:56>(v2050)
  t145 = extract<55:48>(v2050)
  t146 = extract<47:40>(v2050)
  t147 = extract<39:32>(v2050)
  t148 = extract<31:24>(v2050)
  t149 = extract<23:16>(v2050)
  t150 = extract<15:8>(v2050)
  t151 = extract<63:56>(v2054)
  t152 = extract<55:48>(v2054)
  t153 = extract<47:40>(v2054)
  t154 = extract<39:32>(v2054)
  t155 = extract<31:24>(v2054)
  t156 = extract<23:16>(v2054)
  t157 = extract<15:8>(v2054)
  t158 = extract<63:56>(v2058)
  t159 = extract<55:48>(v2058)
  t160 = extract<47:40>(v2058)
  t161 = extract<39:32>(v2058)
  t162 = extract<31:24>(v2058)
  t163 = extract<23:16>(v2058)
  t164 = extract<15:8>(v2058)
  t165 = extract<63:56>(v2056)
  t166 = extract<55:48>(v2056)
  t167 = extract<47:40>(v2056)
  t168 = extract<39:32>(v2056)
  t169 = extract<31:24>(v2056)
  t170 = extract<23:16>(v2056)
  t171 = extract<15:8>(v2056)
  t172 = extract<63:56>(v2051)
  t173 = extract<55:48>(v2051)
  t174 = extract<47:40>(v2051)
  t175 = extract<39:32>(v2051)
  t176 = extract<31:24>(v2051)
  t177 = extract<23:16>(v2051)
  t178 = extract<15:8>(v2051)
  t179 = extract<63:56>(v2053)
  t180 = extract<55:48>(v2053)
  t181 = extract<47:40>(v2053)
  t182 = extract<39:32>(v2053)
  t183 = extract<31:24>(v2053)
  t184 = extract<23:16>(v2053)
  t185 = extract<15:8>(v2053)
  t186 = extract<63:56>(v2055)
  t187 = extract<55:48>(v2055)
  t188 = extract<47:40>(v2055)
  t189 = extract<39:32>(v2055)
  t190 = extract<31:24>(v2055)
  t191 = extract<23:16>(v2055)
  t192 = extract<15:8>(v2055)
  t193 = extract<63:56>(v2057)
  t194 = extract<55:48>(v2057)
  t195 = extract<47:40>(v2057)
  t196 = extract<39:32>(v2057)
  t197 = extract<31:24>(v2057)
  t198 = extract<23:16>(v2057)
  t199 = extract<15:8>(v2057)
  t200 = extract<63:56>(v2403)
  t201 = extract<55:48>(v2403)
  t202 = extract<47:40>(v2403)
  t203 = extract<39:32>(v2403)
  t204 = extract<31:24>(v2403)
  t205 = extract<23:16>(v2403)
  t206 = extract<15:8>(v2403)
  t207 = extract<63:56>(v2059)
  t208 = extract<55:48>(v2059)
  t209 = extract<47:40>(v2059)
  t210 = extract<39:32>(v2059)
  t211 = extract<31:24>(v2059)
  t212 = extract<23:16>(v2059)
  t213 = extract<15:8>(v2059)
  t214 = extract<63:56>(v2049)
  t215 = extract<55:48>(v2049)
  t216 = extract<47:40>(v2049)
  t217 = extract<39:32>(v2049)
  t218 = extract<31:24>(v2049)
  t219 = extract<23:16>(v2049)
  t220 = extract<15:8>(v2049)
  t221 = extract<63:56>(v2982)
  t222 = extract<55:48>(v2982)
  t223 = extract<47:40>(v2982)
  t224 = extract<39:32>(v2982)
  t225 = extract<31:24>(v2982)
  t226 = extract<23:16>(v2982)
  t227 = extract<15:8>(v2982)
  t228 = extract<63:56>(v3069)
  t229 = extract<55:48>(v3069)
  t230 = extract<47:40>(v3069)
  t231 = extract<39:32>(v3069)
  t232 = extract<31:24>(v3069)
  t233 = extract<23:16>(v3069)
  t234 = extract<15:8>(v3069)
  t235 = (v3295 - v3302)
  t236 = extract<63:56>(v3355)
  t237 = extract<55:48>(v3355)
  t238 = extract<47:40>(v3355)
  t239 = extract<39:32>(v3355)
  t240 = extract<31:24>(v3355)
  t241 = extract<23:16>(v3355)
  t242 = extract<15:8>(v3355)
  t243 = extract<63:56>(v3444)
  t244 = extract<55:48>(v3444)
  t245 = extract<47:40>(v3444)
  t246 = extract<39:32>(v3444)
  t247 = extract<31:24>(v3444)
  t248 = extract<23:16>(v3444)
  t249 = extract<15:8>(v3444)
  t250 = extract<63:56>(v3786)
  t251 = extract<55:48>(v3786)
  t252 = extract<47:40>(v3786)
  t253 = extract<39:32>(v3786)
  t254 = extract<31:24>(v3786)
  t255 = extract<23:16>(v3786)
  t256 = extract<15:8>(v3786)
  t257 = extract<63:56>(v3826)
  t258 = extract<55:48>(v3826)
  t259 = extract<47:40>(v3826)
  t260 = extract<39:32>(v3826)
  t261 = extract<31:24>(v3826)
  t262 = extract<23:16>(v3826)
  t263 = extract<15:8>(v3826)
  t264 = extract<63:56>(v3839)
  t265 = extract<55:48>(v3839)
  t266 = extract<47:40>(v3839)
  t267 = extract<39:32>(v3839)
  t268 = extract<31:24>(v3839)
  t269 = extract<23:16>(v3839)
  t270 = extract<15:8>(v3839)
  t271 = extract<63:56>(v3878)
  t272 = extract<55:48>(v3878)
  t273 = extract<47:40>(v3878)
  t274 = extract<39:32>(v3878)
  t275 = extract<31:24>(v3878)
  t276 = extract<23:16>(v3878)
  t277 = extract<15:8>(v3878)
  t278 = extract<63:56>(v3891)
  t279 = extract<55:48>(v3891)
  t280 = extract<47:40>(v3891)
  t281 = extract<39:32>(v3891)
  t282 = extract<31:24>(v3891)
  t283 = extract<23:16>(v3891)
  t284 = extract<15:8>(v3891)
  t285 = extract<63:56>(v3904)
  t286 = extract<55:48>(v3904)
  t287 = extract<47:40>(v3904)
  t288 = extract<39:32>(v3904)
  t289 = extract<31:24>(v3904)
  t290 = extract<23:16>(v3904)
  t291 = extract<15:8>(v3904)
  t292 = extract<63:56>(v4379)
  t293 = extract<55:48>(v4379)
  t294 = extract<47:40>(v4379)
  t295 = extract<39:32>(v4379)
  t296 = extract<31:24>(v4379)
  t297 = extract<23:16>(v4379)
  t298 = extract<15:8>(v4379)
  t299 = extract<63:56>(v5407)
  t300 = extract<55:48>(v5407)
  t301 = extract<47:40>(v5407)
  t302 = extract<39:32>(v5407)
  t303 = extract<31:24>(v5407)
  t304 = extract<23:16>(v5407)
  t305 = extract<15:8>(v5407)
  t306 = extract<63:56>(v5500)
  t307 = extract<55:48>(v5500)
  t308 = extract<47:40>(v5500)
  t309 = extract<39:32>(v5500)
  t310 = extract<31:24>(v5500)
  t311 = extract<23:16>(v5500)
  t312 = extract<15:8>(v5500)
  t313 = extract<63:56>(v5602)
  t314 = extract<55:48>(v5602)
  t315 = extract<47:40>(v5602)
  t316 = extract<39:32>(v5602)
  t317 = extract<31:24>(v5602)
  t318 = extract<23:16>(v5602)
  t319 = extract<15:8>(v5602)
  t320 = extract<31:0>(v5619)
  t321 = extract<63:56>(v5717)
  t322 = extract<55:48>(v5717)
  t323 = extract<47:40>(v5717)
  t324 = extract<39:32>(v5717)
  t325 = extract<31:24>(v5717)
  t326 = extract<23:16>(v5717)
  t327 = extract<15:8>(v5717)
  t328 = extract<63:56>(v5752)
  t329 = extract<55:48>(v5752)
  t330 = extract<47:40>(v5752)
  t331 = extract<39:32>(v5752)
  t332 = extract<31:24>(v5752)
  t333 = extract<23:16>(v5752)
  t334 = extract<15:8>(v5752)
  t335 = extract<63:56>(v5927)
  t336 = extract<55:48>(v5927)
  t337 = extract<47:40>(v5927)
  t338 = extract<39:32>(v5927)
  t339 = extract<31:24>(v5927)
  t340 = extract<23:16>(v5927)
  t341 = extract<15:8>(v5927)
  t342 = extract<63:56>(v6329)
  t343 = extract<55:48>(v6329)
  t344 = extract<47:40>(v6329)
  t345 = extract<39:32>(v6329)
  t346 = extract<31:24>(v6329)
  t347 = extract<23:16>(v6329)
  t348 = extract<15:8>(v6329)
  t349 = extract<63:56>(v6359)
  t350 = extract<55:48>(v6359)
  t351 = extract<47:40>(v6359)
  t352 = extract<39:32>(v6359)
  t353 = extract<31:24>(v6359)
  t354 = extract<23:16>(v6359)
  t355 = extract<15:8>(v6359)
  t356 = extract<7:0>(v6500)
  t357 = (0x2 * extract<7:0>(v6500))
  t358 = (0x3 * extract<7:0>(v6500))
  t359 = (0x4 * extract<7:0>(v6500))
  t360 = (0x5 * extract<7:0>(v6500))
  t361 = (0x6 * extract<7:0>(v6500))
  t362 = (0x7 * extract<7:0>(v6500))
  t363 = (0x8 * extract<7:0>(v6500))
  t364 = (0x9 * extract<7:0>(v6500))
  t365 = (0xa * extract<7:0>(v6500))
  t366 = (0xb * extract<7:0>(v6500))
  t367 = (0xc * extract<7:0>(v6500))
  t368 = (0xd * extract<7:0>(v6500))
  t369 = (0xe * extract<7:0>(v6500))
  t370 = (0xf * extract<7:0>(v6500))
  t371 = (0x10 * extract<7:0>(v6500))
  t372 = (0x11 * extract<7:0>(v6500))
  t373 = (0x12 * extract<7:0>(v6500))
  t374 = (0x13 * extract<7:0>(v6500))
  t375 = (0x14 * extract<7:0>(v6500))
  t376 = (0x15 * extract<7:0>(v6500))
  t377 = (0x16 * extract<7:0>(v6500))
  t378 = (0x17 * extract<7:0>(v6500))
  t379 = (0x18 * extract<7:0>(v6500))
  t380 = (0x19 * extract<7:0>(v6500))
  t381 = (0x1a * extract<7:0>(v6500))
  t382 = (0x1b * extract<7:0>(v6500))
  t383 = (0x1c * extract<7:0>(v6500))
  t384 = (0x1d * extract<7:0>(v6500))
  t385 = (0x1e * extract<7:0>(v6500))
  t386 = (0x1f * extract<7:0>(v6500))
  t387 = (0x20 * extract<7:0>(v6500))
  t388 = (0x21 * extract<7:0>(v6500))
  t389 = (0x22 * extract<7:0>(v6500))
  t390 = (0x23 * extract<7:0>(v6500))
  t391 = (0x24 * extract<7:0>(v6500))
  t392 = (0x25 * extract<7:0>(v6500))
  t393 = (0x26 * extract<7:0>(v6500))
  t394 = (0x27 * extract<7:0>(v6500))
  t395 = (0x28 * extract<7:0>(v6500))
  t396 = (0x29 * extract<7:0>(v6500))
  t397 = (0x2a * extract<7:0>(v6500))
  t398 = (0x2b * extract<7:0>(v6500))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401d8330: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14118b1f3: mov rbp, rsp
    rbp = v2770;

    // 0x14118b202: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14118b20e: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x14118b216: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x14118b249: mov r10, rcx
    r10 = v2858;

    // 0x14118b25d: mov rcx, rdi
    rcx = v2794;

    // 0x14118b277: imul r9, r10
    r9 = v2913;

    // 0x14118b2b0: mov rdi, rsi
    rdi = v2807;

    // 0x14118b2b3: xor rsi, rdx
    rsi = t1;

    // 0x14118b2b6: imul rsi, rdx
    rsi = t2;

    // 0x14118b2ba: mov rcx, rsi
    rcx = v2991;

    // 0x14118b2bd: shr rcx, 0x3c
    rcx = t3;

    // 0x14118b2c1: mov r10, rsi
    r10 = v2991;

    // 0x14118b2c4: shr r10, 0x20
    r10 = t4;

    // 0x14118b2c8: shr r10, cl
    r10 = t5;

    // 0x14118b2cb: xor r10, rsi
    r10 = t6;

    // 0x14118b2ce: mov rbx, r10
    rbx = v3020;

    // 0x14118b2db: mov r11, rdi
    r11 = v2982;

    // 0x14118b2de: xor r11, r10
    r11 = t7;

    // 0x14118b2e1: imul r11, r10
    r11 = t8;

    // 0x14118b2e5: mov rcx, r11
    rcx = v3040;

    // 0x14118b2e8: shr rcx, 0x3c
    rcx = t9;

    // 0x14118b2ec: mov rsi, r11
    rsi = v3040;

    // 0x14118b2ef: shr rsi, 0x20
    rsi = t10;

    // 0x14118b2f3: shr rsi, cl
    rsi = t11;

    // 0x14118b2f6: imul rbx, rdx
    rbx = t12;

    // 0x14118b2fa: xor rsi, r11
    rsi = t13;

    // 0x14118b2fd: imul rsi, r10
    rsi = t14;

    // 0x14118b301: xor rsi, rbx
    rsi = t15;

    // 0x14118b30e: mov r10, rdi
    r10 = v2982;

    // 0x14118b318: xor r10, rdx
    r10 = t16;

    // 0x14118b31b: imul r10, rdx
    r10 = t17;

    // 0x14118b31f: mov rcx, r10
    rcx = v3113;

    // 0x14118b322: shr rcx, 0x3c
    rcx = t18;

    // 0x14118b326: mov r11, r10
    r11 = v3113;

    // 0x14118b329: shr r11, 0x20
    r11 = t19;

    // 0x14118b32d: shr r11, cl
    r11 = t20;

    // 0x14118b33a: xor rcx, rsi
    rcx = t21;

    // 0x14118b33d: xor r11, r10
    r11 = t22;

    // 0x14118b340: imul r11, rdx
    r11 = t23;

    // 0x14118b344: mov rdx, rbx
    rdx = v3069;

    // 0x14118b34e: xor r11, rbx
    r11 = t24;

    // 0x14118b35b: xor rsi, r11
    rsi = t25;

    // 0x14118b365: mov r15, r14
    r15 = v3191;

    // 0x14118b36e: mov r13, qword ptr [rbp - 0x10]
    r13 = v2967;

    // 0x14118b37e: or rsi, rcx
    rsi = t26;

    // 0x14118b381: sete bl
    rbx = t27;

    // 0x14118b38e: xor rdi, rsi
    rdi = t28;

    // 0x14118b391: imul rdi, rsi
    rdi = t29;

    // 0x14118b395: mov rcx, rdi
    rcx = v3248;

    // 0x14118b398: shr rcx, 0x3c
    rcx = t30;

    // 0x14118b39c: mov r11, rdi
    r11 = v3248;

    // 0x14118b39f: shr r11, 0x20
    r11 = t31;

    // 0x14118b3a3: shr r11, cl
    r11 = t32;

    // 0x14118b3a6: xor r11, rdi
    r11 = t33;

    // 0x14118b3a9: imul r11, rsi
    r11 = t34;

    // 0x14118b3ad: and bl, r13b
    rbx = t35;

    // 0x14118b3b0: xor r11, rdx
    r11 = t36;

    // 0x14118b3c5: sete dil
    rdi = t37;

    // 0x14118b3e6: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14118b3f5: mov r10, rdx
    r10 = v3355;

    // 0x14118b3f8: xor r10, rsi
    r10 = t38;

    // 0x14118b3fb: imul r10, rsi
    r10 = t39;

    // 0x14118b3ff: mov rcx, r10
    rcx = v3368;

    // 0x14118b402: shr rcx, 0x3c
    rcx = t40;

    // 0x14118b406: mov r9, r10
    r9 = v3368;

    // 0x14118b409: shr r9, 0x20
    r9 = t41;

    // 0x14118b40d: shr r9, cl
    r9 = t42;

    // 0x14118b41a: mov rax, rdx
    rax = v3355;

    // 0x14118b41d: xor rax, rbx
    rax = t43;

    // 0x14118b420: imul rax, rbx
    rax = t44;

    // 0x14118b424: mov rcx, rax
    rcx = v3408;

    // 0x14118b427: shr rcx, 0x3c
    rcx = t45;

    // 0x14118b42b: mov r13, rax
    r13 = v3408;

    // 0x14118b42e: shr r13, 0x20
    r13 = t46;

    // 0x14118b432: shr r13, cl
    r13 = t47;

    // 0x14118b435: xor r9, r10
    r9 = t48;

    // 0x14118b438: imul r9, rsi
    r9 = t49;

    // 0x14118b43c: xor r13, rax
    r13 = t50;

    // 0x14118b43f: imul r13, rbx
    r13 = t51;

    // 0x14118b443: xor r13, r9
    r13 = t52;

    // 0x14118b450: xor rsi, r13
    rsi = t53;

    // 0x14118b461: mov r10, rdx
    r10 = v3355;

    // 0x14118b464: xor r10, rax
    r10 = t54;

    // 0x14118b467: imul r10, rax
    r10 = t55;

    // 0x14118b46b: mov rcx, r10
    rcx = v3497;

    // 0x14118b46e: shr rcx, 0x3c
    rcx = t56;

    // 0x14118b472: mov rbx, r10
    rbx = v3497;

    // 0x14118b475: shr rbx, 0x20
    rbx = t57;

    // 0x14118b479: shr rbx, cl
    rbx = t58;

    // 0x14118b47c: xor rbx, r10
    rbx = t59;

    // 0x14118b47f: imul rbx, rax
    rbx = t60;

    // 0x14118b483: xor rbx, r9
    rbx = t61;

    // 0x14118b494: xor r10, rbx
    r10 = t62;

    // 0x14118b4a1: xor rdx, rax
    rdx = t63;

    // 0x14118b4a4: imul rdx, rax
    rdx = t64;

    // 0x14118b4a8: mov rcx, rdx
    rcx = v3573;

    // 0x14118b4ab: shr rcx, 0x3c
    rcx = t65;

    // 0x14118b4af: mov r13, rdx
    r13 = v3573;

    // 0x14118b4b2: shr r13, 0x20
    r13 = t66;

    // 0x14118b4b6: shr r13, cl
    r13 = t67;

    // 0x14118b4b9: or r10, rsi
    r10 = t68;

    // 0x14118b4bc: xor r13, rdx
    r13 = t69;

    // 0x14118b4bf: imul r13, rax
    r13 = t70;

    // 0x14118b4c3: xor r13, r9
    r13 = t71;

    // 0x14118b4d0: xor rax, r13
    rax = t72;

    // 0x14118b4db: or rax, r10
    rax = t73;

    // 0x14118b4de: sete sil
    rsi = t74;

    // 0x14118b4f0: mov rcx, r11
    rcx = v3661;

    // 0x14118b4f3: or rcx, rax
    rcx = v3679;

    // 0x14118b4fd: mov rax, rcx
    rax = v3694;

    // 0x14118b500: or rax, rdi
    rax = v3318;

    // 0x14118b515: mov rcx, rax
    rcx = v3714;

    // 0x14118b518: or rcx, r11
    rcx = v3743;

    // 0x14118b52c: imul rax, rcx
    rax = v3770;

    // 0x14118b53d: imul rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14118b54d: mov rax, qword ptr [rbp - 0x48]
    rax = v2792;

    // 0x14118b551: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2921;

    // 0x14118b558: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14118b560: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14118b569: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14118b575: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x14118b584: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14118b590: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14118b59f: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14118b5ae: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14118b5c1: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x14118b5d7: mov r12, r8
    r12 = v2809;

    // 0x14118b5fa: mov r8, qword ptr [rbp - 0x28]
    r8 = v2858;

    // 0x14118b5fe: imul rcx, r8
    rcx = v3962;

    // 0x14118b605: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2794;

    // 0x14118b627: add rdi, rax
    rdi = v4020;

    // 0x14118b63a: sub rax, r9
    rax = v4049;

    // 0x14118b64a: imul rdx, r8
    rdx = v4067;

    // 0x14118b64e: add rdx, r9
    rdx = v4075;

    // 0x14118b65b: mov rbx, r9
    rbx = v3930;

    // 0x14118b65e: xor rbx, r8
    rbx = v4087;

    // 0x14118b665: mov rcx, rbx
    rcx = v4098;

    // 0x14118b66c: mov rax, rbx
    rax = v4098;

    // 0x14118b695: mov rdi, r9
    rdi = v3930;

    // 0x14118b698: xor rdi, rdx
    rdi = v4151;

    // 0x14118b69f: mov rcx, rdi
    rcx = v4162;

    // 0x14118b6a6: mov rsi, rdi
    rsi = v4162;

    // 0x14118b6ba: mov rbx, r9
    rbx = v3930;

    // 0x14118b6bd: xor rbx, r8
    rbx = v4191;

    // 0x14118b6c4: mov rcx, rbx
    rcx = v4202;

    // 0x14118b6cb: mov r15, rbx
    r15 = v4202;

    // 0x14118b6dc: mov r13, rsi
    r13 = v4238;

    // 0x14118b700: mov r8, r9
    r8 = v3930;

    // 0x14118b703: xor r8, rdi
    r8 = v4271;

    // 0x14118b70a: mov rcx, r8
    rcx = v4282;

    // 0x14118b711: mov rbx, r8
    rbx = v4282;

    // 0x14118b757: add r10, rdi
    r10 = t75;

    // 0x14118b78a: mov r15, r9
    r15 = v3930;

    // 0x14118b78d: xor r15, rdx
    r15 = v4442;

    // 0x14118b794: mov rcx, r15
    rcx = v4453;

    // 0x14118b79b: mov r8, r15
    r8 = v4453;

    // 0x14118b7a2: shr r8, cl
    r8 = v4468;

    // 0x14118b7c6: mov r14, rax
    r14 = v4514;

    // 0x14118b7d3: mov rax, qword ptr [rbp - 0x20]
    rax = v3865;

    // 0x14118b7d7: mov r8, rax
    r8 = v4525;

    // 0x14118b7da: xor r8, rdi
    r8 = v4523;

    // 0x14118b7e1: mov rcx, r8
    rcx = v4536;

    // 0x14118b7e8: mov rsi, r8
    rsi = v4536;

    // 0x14118b7f5: mov rbx, rax
    rbx = v4525;

    // 0x14118b802: xor rbx, rdx
    rbx = v4574;

    // 0x14118b809: mov rcx, rbx
    rcx = v4583;

    // 0x14118b810: mov r8, rbx
    r8 = v4583;

    // 0x14118b828: mov rdx, rax
    rdx = v4525;

    // 0x14118b82b: mov r15, rax
    r15 = v4525;

    // 0x14118b838: xor rdx, rdi
    rdx = v4638;

    // 0x14118b83f: mov rcx, rdx
    rcx = v4647;

    // 0x14118b846: mov rbx, rdx
    rbx = v4647;

    // 0x14118b878: mov r13, r14
    r13 = v4521;

    // 0x14118b87e: mov r14, qword ptr [rbp - 0x28]
    r14 = v2858;

    // 0x14118b893: sub rdx, r10
    rdx = v4740;

    // 0x14118b896: imul rdx, rax
    rdx = v4742;

    // 0x14118b8a0: mov rax, r15
    rax = v4636;

    // 0x14118b8ad: xor rax, r8
    rax = v4765;

    // 0x14118b8b4: mov rcx, rax
    rcx = v4774;

    // 0x14118b8bb: mov rdi, rax
    rdi = v4774;

    // 0x14118b8cc: mov rcx, r14
    rcx = v4720;

    // 0x14118b8eb: mov rdi, r15
    rdi = v4636;

    // 0x14118b8f8: xor rdi, rax
    rdi = v4853;

    // 0x14118b8ff: mov rcx, rdi
    rcx = v4862;

    // 0x14118b906: mov r14, rdi
    r14 = v4862;

    // 0x14118b921: add rdx, r10
    rdx = v4750;

    // 0x14118b924: mov rax, r14
    rax = v4909;

    // 0x14118b937: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2967;

    // 0x14118b942: add rdi, rdx
    rdi = v4927;

    // 0x14118b94f: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2982;

    // 0x14118b956: xor rdx, rax
    rdx = t76;

    // 0x14118b959: imul rdx, rax
    rdx = t77;

    // 0x14118b95d: mov rcx, rdx
    rcx = v4987;

    // 0x14118b960: shr rcx, 0x3c
    rcx = t78;

    // 0x14118b964: mov r14, rdx
    r14 = v4987;

    // 0x14118b967: shr r14, 0x20
    r14 = t79;

    // 0x14118b96b: shr r14, cl
    r14 = t80;

    // 0x14118b96e: xor r14, rdx
    r14 = t81;

    // 0x14118b971: imul r14, rax
    r14 = t82;

    // 0x14118b975: xor r14, qword ptr [rbp - 0x98]
    r14 = t83;

    // 0x14118b991: mov r12, rax
    r12 = v5034;

    // 0x14118b994: mov rcx, r14
    rcx = v5027;

    // 0x14118b997: sub rcx, rdi
    rcx = t84;

    // 0x14118b99a: sub rcx, rdx
    rcx = v5054;

    // 0x14118b9a7: add rsi, rcx
    rsi = t85;

    // 0x14118b9b4: mov r15, qword ptr [rbp - 0x60]
    r15 = v3355;

    // 0x14118b9b8: mov rax, r15
    rax = v5082;

    // 0x14118b9bb: xor rax, r10
    rax = t86;

    // 0x14118b9be: imul rax, r10
    rax = t87;

    // 0x14118b9c2: mov rcx, rax
    rcx = v5093;

    // 0x14118b9c5: shr rcx, 0x3c
    rcx = t88;

    // 0x14118b9c9: mov rbx, rax
    rbx = v5093;

    // 0x14118b9cc: shr rbx, 0x20
    rbx = t89;

    // 0x14118b9d0: shr rbx, cl
    rbx = t90;

    // 0x14118b9d3: xor rbx, rax
    rbx = t91;

    // 0x14118b9d6: imul rbx, r10
    rbx = t92;

    // 0x14118b9da: xor rbx, qword ptr [rbp - 0x58]
    rbx = t93;

    // 0x14118b9e7: add rax, rdi
    rax = v4968;

    // 0x14118b9ea: sub rbx, rdi
    rbx = t94;

    // 0x14118b9ed: sub rbx, rdx
    rbx = v5154;

    // 0x14118b9f0: sub rbx, rsi
    rbx = v5162;

    // 0x14118ba05: sub rbx, rcx
    rbx = v5170;

    // 0x14118ba12: add rdx, rbx
    rdx = t95;

    // 0x14118ba19: add rax, rcx
    rax = v5210;

    // 0x14118ba29: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3661;

    // 0x14118ba31: add r10, rdx
    r10 = v5228;

    // 0x14118ba42: mov rax, qword ptr [rbp - 0x68]
    rax = v3826;

    // 0x14118ba46: imul rdx, rax
    rdx = t96;

    // 0x14118ba4a: mov rdi, r15
    rdi = v5082;

    // 0x14118ba4d: sub rax, r15
    rax = t97;

    // 0x14118ba50: mov r15, r13
    r15 = v4716;

    // 0x14118ba53: mov rsi, r13
    rsi = v4716;

    // 0x14118ba5a: add rdi, rsi
    rdi = v5269;

    // 0x14118ba5d: sub r9, rdi
    r9 = t98;

    // 0x14118ba60: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4722;

    // 0x14118ba64: imul r9, rcx
    r9 = v5295;

    // 0x14118ba68: add rsi, r9
    rsi = v5305;

    // 0x14118ba6b: sub rax, rsi
    rax = t99;

    // 0x14118ba6e: sub rdx, rdi
    rdx = t100;

    // 0x14118ba71: sub rdx, r9
    rdx = t101;

    // 0x14118ba74: add r9, rdi
    r9 = t102;

    // 0x14118ba77: mov rsi, rax
    rsi = v5317;

    // 0x14118ba7a: mov r13, r8
    r13 = v4891;

    // 0x14118ba81: sub rdx, rsi
    rdx = v5333;

    // 0x14118ba84: sub rax, rsi
    rax = v5317;

    // 0x14118ba87: add r9, rsi
    r9 = v5341;

    // 0x14118ba8a: mov rsi, r12
    rsi = v5050;

    // 0x14118ba91: sub rax, rdx
    rax = v5365;

    // 0x14118ba94: add r9, rdx
    r9 = v5373;

    // 0x14118ba9c: add r9, rax
    r9 = v5395;

    // 0x14118ba9f: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x14118baac: mov rax, rcx
    rax = v5303;

    // 0x14118baaf: or rax, rsi
    rax = v5439;

    // 0x14118bab2: mov rdi, rsi
    rdi = v5381;

    // 0x14118bab5: or rax, r8
    rax = v5441;

    // 0x14118bab8: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3694;

    // 0x14118babf: or rax, rcx
    rax = v5450;

    // 0x14118bac2: mov r9, qword ptr [rbp - 0x40]
    r9 = v3318;

    // 0x14118bac6: or rax, r9
    rax = v5459;

    // 0x14118bac9: or rax, r15
    rax = v5468;

    // 0x14118bacc: mov r8, r15
    r8 = v5279;

    // 0x14118bacf: mov r10, qword ptr [rbp - 0x88]
    r10 = v3891;

    // 0x14118bad6: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3839;

    // 0x14118badd: sub rsi, r10
    rsi = t103;

    // 0x14118bae0: imul rax, rsi
    rax = v5488;

    // 0x14118bae4: add rax, r10
    rax = t104;

    // 0x14118baf3: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2828;

    // 0x14118bafa: or rsi, rax
    rsi = v5521;

    // 0x14118bafd: or rsi, rdi
    rsi = v5448;

    // 0x14118bb00: mov r15, rdi
    r15 = v5448;

    // 0x14118bb03: or rsi, r13
    rsi = v5351;

    // 0x14118bb06: or rsi, rcx
    rsi = v5457;

    // 0x14118bb0c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2792;

    // 0x14118bb10: sub rdx, rax
    rdx = v5562;

    // 0x14118bb13: or rsi, r9
    rsi = v5466;

    // 0x14118bb1a: add rsi, rax
    rsi = v5560;

    // 0x14118bb22: mov rax, qword ptr [rbp - 0xc8]
    rax = v3786;

    // 0x14118bb3f: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3878;

    // 0x14118bb46: imul rsi, rcx
    rsi = t105;

    // 0x14118bb4a: or r11, r9
    r11 = v3743;

    // 0x14118bb4d: imul r11, rcx
    r11 = v5619;

    // 0x14118bb5f: imul rax, r11
    rax = t106;

    // 0x14118bb63: add rax, rsi
    rax = t107;

    // 0x14118bb66: imul r11, rdx
    r11 = t108;

    // 0x14118bb6a: imul rdi, rcx
    rdi = t109;

    // 0x14118bb6e: add r11, rdi
    r11 = t110;

    // 0x14118bb71: mov edx, ecx
    rdx = t111;

    // 0x14118bb7d: imul rsi, rdx
    rsi = t112;

    // 0x14118bb81: add rsi, r11
    rsi = t113;

    // 0x14118bb84: add r11, rdx
    r11 = t114;

    // 0x14118bb8c: sub r11, rsi
    r11 = v5685;

    // 0x14118bb8f: add rsi, rax
    rsi = v5644;

    // 0x14118bb96: add rsi, r11
    rsi = v5705;

    // 0x14118bbab: imul rax, qword ptr [rbp - 0xd8]
    rax = v5736;

    // 0x14118bbc0: imul rdx, r10
    rdx = v5484;

    // 0x14118bbd6: mov rax, qword ptr [rbp - 0xe0]
    rax = v3904;

    // 0x14118bbdd: imul rdi, rax
    rdi = t115;

    // 0x14118bbe1: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4360;

    // 0x14118bbe5: lea r10, [rcx + rax]
    r10 = t116;

    // 0x14118bbe9: add rdi, rcx
    rdi = t117;

    // 0x14118bbf6: mov rax, r8
    rax = v5482;

    // 0x14118bc0f: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4379;

    // 0x14118bc16: sub rsi, rax
    rsi = v5805;

    // 0x14118bc19: mov r8, qword ptr [rbp - 0x18]
    r8 = v4722;

    // 0x14118bc1d: imul rsi, r8
    rsi = v5807;

    // 0x14118bc21: sub rdi, rax
    rdi = v5779;

    // 0x14118bc24: add rax, rsi
    rax = v5817;

    // 0x14118bc27: sub rdi, rsi
    rdi = t118;

    // 0x14118bc2a: sub r10, rax
    r10 = t119;

    // 0x14118bc2d: mov rsi, r10
    rsi = v5845;

    // 0x14118bc34: sub rdi, rsi
    rdi = v5837;

    // 0x14118bc3b: sub r10, rsi
    r10 = v5845;

    // 0x14118bc3e: sub r10, rdi
    r10 = v5871;

    // 0x14118bc46: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4340;

    // 0x14118bc4d: add rcx, rax
    rcx = t120;

    // 0x14118bc50: add rcx, rsi
    rcx = v5893;

    // 0x14118bc53: add rcx, rdi
    rcx = v5901;

    // 0x14118bc60: add rax, rcx
    rax = t121;

    // 0x14118bc63: add rax, r10
    rax = v5919;

    // 0x14118bc6e: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4398;

    // 0x14118bc75: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4909;

    // 0x14118bc8d: add rax, rcx
    rax = v5946;

    // 0x14118bca1: add rsi, rax
    rsi = v5972;

    // 0x14118bca4: sub r14, rsi
    r14 = t122;

    // 0x14118bcb1: add rax, r14
    rax = t123;

    // 0x14118bcb8: add rax, rsi
    rax = v5994;

    // 0x14118bcd9: mov r10, qword ptr [rbp - 0x38]
    r10 = v3679;

    // 0x14118bce1: add rdi, rsi
    rdi = v6052;

    // 0x14118bcf6: add rsi, r11
    rsi = v6085;

    // 0x14118bcf9: imul rsi, r8
    rsi = v6087;

    // 0x14118bd11: sub r11, rax
    r11 = v6099;

    // 0x14118bd25: sub r11, rdi
    r11 = v6121;

    // 0x14118bd39: sub r11, r8
    r11 = v6143;

    // 0x14118bd4d: sub r11, r9
    r11 = v6165;

    // 0x14118bd61: add rdx, qword ptr [rbp - 0xe8]
    rdx = v3852;

    // 0x14118bd6b: add rdx, rax
    rdx = v6217;

    // 0x14118bd6e: add rdx, rdi
    rdx = v6225;

    // 0x14118bd71: add rdx, r8
    rdx = v6233;

    // 0x14118bd74: add rdx, r9
    rdx = v6241;

    // 0x14118bd77: add rdx, r10
    rdx = v6249;

    // 0x14118bd92: pop rbp
    rbp = v2057;

    // 0x1403d640b: mov rsp, r12
    rsp = v5415;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5407;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5500;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5583;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v5602;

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
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v5717;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v5752;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5927;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14008fb5e: mov rax, rcx
    rax = v6309;

    // 0x14008fb61: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14008fb6b: mov r9, rcx
    r9 = v6309;

    // 0x14008fb6e: imul r9, r8
    r9 = t124;

    // 0x14008fb72: mov r10, r9
    r10 = v6425;

    // 0x14008fb75: shr r10, 0x20
    r10 = t125;

    // 0x14008fb79: mov rcx, r9
    rcx = v6425;

    // 0x14008fb7c: shr rcx, 0x3c
    rcx = t126;

    // 0x14008fb80: shr r10, cl
    r10 = t127;

    // 0x14008fb83: xor r10, r9
    r10 = t128;

    // 0x14008fb86: imul r10, r8
    r10 = t129;

    // 0x14008fb8a: xor r10, rax
    r10 = t130;

    // 0x14008fb8d: mov bl, byte ptr [rdx + 8]
    rbx = t131;

    // 0x14008fb90: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14008fba3: imul rdx, r10
    rdx = t132;

    // 0x14008fbb1: xor rcx, rax
    rcx = t133;

    // 0x14008fbb4: xor rcx, rdx
    rcx = t134;

    // 0x14008fbc1: imul rax, r10
    rax = t135;

    // 0x14008fbcc: sub rdx, rax
    rdx = t136;

    // 0x14008fbcf: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t137;
    *(uint8_t*)0x7fff001fee4e = t138;
    *(uint8_t*)0x7fff001fee4d = t139;
    *(uint8_t*)0x7fff001fee4c = t140;
    *(uint8_t*)0x7fff001fee4b = t141;
    *(uint8_t*)0x7fff001fee4a = t142;
    *(uint8_t*)0x7fff001fee49 = t143;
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
    *(uint8_t*)0x7fff001fee77 = t144;
    *(uint8_t*)0x7fff001fee76 = t145;
    *(uint8_t*)0x7fff001fee75 = t146;
    *(uint8_t*)0x7fff001fee74 = t147;
    *(uint8_t*)0x7fff001fee73 = t148;
    *(uint8_t*)0x7fff001fee72 = t149;
    *(uint8_t*)0x7fff001fee71 = t150;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t151;
    *(uint8_t*)0x7fff001fee96 = t152;
    *(uint8_t*)0x7fff001fee95 = t153;
    *(uint8_t*)0x7fff001fee94 = t154;
    *(uint8_t*)0x7fff001fee93 = t155;
    *(uint8_t*)0x7fff001fee92 = t156;
    *(uint8_t*)0x7fff001fee91 = t157;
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
    *(uint8_t*)0x7fff001feecf = t158;
    *(uint8_t*)0x7fff001feece = t159;
    *(uint8_t*)0x7fff001feecd = t160;
    *(uint8_t*)0x7fff001feecc = t161;
    *(uint8_t*)0x7fff001feecb = t162;
    *(uint8_t*)0x7fff001feeca = t163;
    *(uint8_t*)0x7fff001feec9 = t164;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t165;
    *(uint8_t*)0x7fff001fee26 = t166;
    *(uint8_t*)0x7fff001fee25 = t167;
    *(uint8_t*)0x7fff001fee24 = t168;
    *(uint8_t*)0x7fff001fee23 = t169;
    *(uint8_t*)0x7fff001fee22 = t170;
    *(uint8_t*)0x7fff001fee21 = t171;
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
    *(uint8_t*)0x7fff001fef2f = t172;
    *(uint8_t*)0x7fff001fef2e = t173;
    *(uint8_t*)0x7fff001fef2d = t174;
    *(uint8_t*)0x7fff001fef2c = t175;
    *(uint8_t*)0x7fff001fef2b = t176;
    *(uint8_t*)0x7fff001fef2a = t177;
    *(uint8_t*)0x7fff001fef29 = t178;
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
    *(uint8_t*)0x7fff001fef3f = t179;
    *(uint8_t*)0x7fff001fef3e = t180;
    *(uint8_t*)0x7fff001fef3d = t181;
    *(uint8_t*)0x7fff001fef3c = t182;
    *(uint8_t*)0x7fff001fef3b = t183;
    *(uint8_t*)0x7fff001fef3a = t184;
    *(uint8_t*)0x7fff001fef39 = t185;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t186;
    *(uint8_t*)0x7fff001fef46 = t187;
    *(uint8_t*)0x7fff001fef45 = t188;
    *(uint8_t*)0x7fff001fef44 = t189;
    *(uint8_t*)0x7fff001fef43 = t190;
    *(uint8_t*)0x7fff001fef42 = t191;
    *(uint8_t*)0x7fff001fef41 = t192;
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
    *(uint8_t*)0x7fff001fef67 = t193;
    *(uint8_t*)0x7fff001fef66 = t194;
    *(uint8_t*)0x7fff001fef65 = t195;
    *(uint8_t*)0x7fff001fef64 = t196;
    *(uint8_t*)0x7fff001fef63 = t197;
    *(uint8_t*)0x7fff001fef62 = t198;
    *(uint8_t*)0x7fff001fef61 = t199;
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
    *(uint8_t*)0x7fff001fef97 = t200;
    *(uint8_t*)0x7fff001fef96 = t201;
    *(uint8_t*)0x7fff001fef95 = t202;
    *(uint8_t*)0x7fff001fef94 = t203;
    *(uint8_t*)0x7fff001fef93 = t204;
    *(uint8_t*)0x7fff001fef92 = t205;
    *(uint8_t*)0x7fff001fef91 = t206;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t207;
    *(uint8_t*)0x7fff001fef9e = t208;
    *(uint8_t*)0x7fff001fef9d = t209;
    *(uint8_t*)0x7fff001fef9c = t210;
    *(uint8_t*)0x7fff001fef9b = t211;
    *(uint8_t*)0x7fff001fef9a = t212;
    *(uint8_t*)0x7fff001fef99 = t213;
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
    *(uint8_t*)0x7fff001fefb7 = t214;
    *(uint8_t*)0x7fff001fefb6 = t215;
    *(uint8_t*)0x7fff001fefb5 = t216;
    *(uint8_t*)0x7fff001fefb4 = t217;
    *(uint8_t*)0x7fff001fefb3 = t218;
    *(uint8_t*)0x7fff001fefb2 = t219;
    *(uint8_t*)0x7fff001fefb1 = t220;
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

    // 0x14043feb0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401d8341: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401d8352: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14118b1f2: push rbp
    *(uint8_t*)0x7fff001fee37 = t193;
    *(uint8_t*)0x7fff001fee36 = t194;
    *(uint8_t*)0x7fff001fee35 = t195;
    *(uint8_t*)0x7fff001fee34 = t196;
    *(uint8_t*)0x7fff001fee33 = t197;
    *(uint8_t*)0x7fff001fee32 = t198;
    *(uint8_t*)0x7fff001fee31 = t199;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14118b20a: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x14118b22a: cmp r8, rax
    *(bytes<0>*)<sym> = 0x2f72545941d8b88d;

    // 0x14118b230: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2828;

    // 0x14118b243: cmp r8, rax
    *(bytes<0>*)<sym> = 0x2f72545941d8b88e;

    // 0x14118b24c: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2858;

    // 0x14118b263: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x60;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x14118b27b: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2921;

    // 0x14118b289: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe07730b958d6cdb7;

    // 0x14118b29c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe07730b958d6cdb8;

    // 0x14118b2a2: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2967;

    // 0x14118b311: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t221;
    *(uint8_t*)0x7fff001fed96 = t222;
    *(uint8_t*)0x7fff001fed95 = t223;
    *(uint8_t*)0x7fff001fed94 = t224;
    *(uint8_t*)0x7fff001fed93 = t225;
    *(uint8_t*)0x7fff001fed92 = t226;
    *(uint8_t*)0x7fff001fed91 = t227;
    *(uint64_t*)0x7fff001fed90 = v2982;

    // 0x14118b347: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t228;
    *(uint8_t*)0x7fff001fed9e = t229;
    *(uint8_t*)0x7fff001fed9d = t230;
    *(uint8_t*)0x7fff001fed9c = t231;
    *(uint8_t*)0x7fff001fed9b = t232;
    *(uint8_t*)0x7fff001fed9a = t233;
    *(uint8_t*)0x7fff001fed99 = t234;
    *(uint64_t*)0x7fff001fed98 = v3069;

    // 0x14118b37b: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xc0;

    // 0x14118b3bd: cmp r11, rcx
    *(bytes<0>*)<sym> = t235;

    // 0x14118b3ce: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3318;

    // 0x14118b3df: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa3185db07e637bb6;

    // 0x14118b45d: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t236;
    *(uint8_t*)0x7fff001fedd6 = t237;
    *(uint8_t*)0x7fff001fedd5 = t238;
    *(uint8_t*)0x7fff001fedd4 = t239;
    *(uint8_t*)0x7fff001fedd3 = t240;
    *(uint8_t*)0x7fff001fedd2 = t241;
    *(uint8_t*)0x7fff001fedd1 = t242;
    *(uint64_t*)0x7fff001fedd0 = v3355;

    // 0x14118b486: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t243;
    *(uint8_t*)0x7fff001fedde = t244;
    *(uint8_t*)0x7fff001feddd = t245;
    *(uint8_t*)0x7fff001feddc = t246;
    *(uint8_t*)0x7fff001feddb = t247;
    *(uint8_t*)0x7fff001fedda = t248;
    *(uint8_t*)0x7fff001fedd9 = t249;
    *(uint64_t*)0x7fff001fedd8 = v3444;

    // 0x14118b4e5: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3661;

    // 0x14118b4ec: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3679;

    // 0x14118b4f6: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3694;

    // 0x14118b503: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3714;

    // 0x14118b51b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3752;

    // 0x14118b546: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t250;
    *(uint8_t*)0x7fff001fed6e = t251;
    *(uint8_t*)0x7fff001fed6d = t252;
    *(uint8_t*)0x7fff001fed6c = t253;
    *(uint8_t*)0x7fff001fed6b = t254;
    *(uint8_t*)0x7fff001fed6a = t255;
    *(uint8_t*)0x7fff001fed69 = t256;
    *(uint64_t*)0x7fff001fed68 = v3786;

    // 0x14118b55c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x61;
    *(uint8_t*)0x7fff001fee06 = 0xa;
    *(uint8_t*)0x7fff001fee05 = 0xa9;
    *(uint8_t*)0x7fff001fee04 = 0x33;
    *(uint8_t*)0x7fff001fee03 = 0x50;
    *(uint8_t*)0x7fff001fee02 = 0x3c;
    *(uint8_t*)0x7fff001fee01 = 0x1a;
    *(uint64_t*)0x7fff001fee00 = v3813;

    // 0x14118b565: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t257;
    *(uint8_t*)0x7fff001fedce = t258;
    *(uint8_t*)0x7fff001fedcd = t259;
    *(uint8_t*)0x7fff001fedcc = t260;
    *(uint8_t*)0x7fff001fedcb = t261;
    *(uint8_t*)0x7fff001fedca = t262;
    *(uint8_t*)0x7fff001fedc9 = t263;
    *(uint64_t*)0x7fff001fedc8 = v3826;

    // 0x14118b56e: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t264;
    *(uint8_t*)0x7fff001feda6 = t265;
    *(uint8_t*)0x7fff001feda5 = t266;
    *(uint8_t*)0x7fff001feda4 = t267;
    *(uint8_t*)0x7fff001feda3 = t268;
    *(uint8_t*)0x7fff001feda2 = t269;
    *(uint8_t*)0x7fff001feda1 = t270;
    *(uint64_t*)0x7fff001feda0 = v3839;

    // 0x14118b57d: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3852;

    // 0x14118b58c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3865;

    // 0x14118b598: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t271;
    *(uint8_t*)0x7fff001fed76 = t272;
    *(uint8_t*)0x7fff001fed75 = t273;
    *(uint8_t*)0x7fff001fed74 = t274;
    *(uint8_t*)0x7fff001fed73 = t275;
    *(uint8_t*)0x7fff001fed72 = t276;
    *(uint8_t*)0x7fff001fed71 = t277;
    *(uint64_t*)0x7fff001fed70 = v3878;

    // 0x14118b5a7: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t278;
    *(uint8_t*)0x7fff001fedae = t279;
    *(uint8_t*)0x7fff001fedad = t280;
    *(uint8_t*)0x7fff001fedac = t281;
    *(uint8_t*)0x7fff001fedab = t282;
    *(uint8_t*)0x7fff001fedaa = t283;
    *(uint8_t*)0x7fff001feda9 = t284;
    *(uint64_t*)0x7fff001feda8 = v3891;

    // 0x14118b5b6: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t285;
    *(uint8_t*)0x7fff001fed56 = t286;
    *(uint8_t*)0x7fff001fed55 = t287;
    *(uint8_t*)0x7fff001fed54 = t288;
    *(uint8_t*)0x7fff001fed53 = t289;
    *(uint8_t*)0x7fff001fed52 = t290;
    *(uint8_t*)0x7fff001fed51 = t291;
    *(uint64_t*)0x7fff001fed50 = v3904;

    // 0x14118b5bd: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x14118b680: mov qword ptr [rcx + rdi], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xfb;
    *(uint64_t*)0x7fff001ff008 = v4079;

    // 0x14118b73f: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x7e;
    *(uint8_t*)0x7fff001fed66 = 0x2;
    *(uint8_t*)0x7fff001fed65 = 0x1c;
    *(uint8_t*)0x7fff001fed64 = 0x7c;
    *(uint8_t*)0x7fff001fed63 = 0x88;
    *(uint8_t*)0x7fff001fed62 = 0xde;
    *(uint8_t*)0x7fff001fed61 = 0x93;
    *(uint64_t*)0x7fff001fed60 = v4340;

    // 0x14118b753: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0xa7;
    *(uint8_t*)0x7fff001fedbe = 0x82;
    *(uint8_t*)0x7fff001fedbd = 0xfd;
    *(uint8_t*)0x7fff001fedbc = 0xc6;
    *(uint8_t*)0x7fff001fedbb = 0xb9;
    *(uint8_t*)0x7fff001fedba = 0xd6;
    *(uint8_t*)0x7fff001fedb9 = 0x19;
    *(uint64_t*)0x7fff001fedb8 = v4360;

    // 0x14118b75a: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t292;
    *(uint8_t*)0x7fff001fed7e = t293;
    *(uint8_t*)0x7fff001fed7d = t294;
    *(uint8_t*)0x7fff001fed7c = t295;
    *(uint8_t*)0x7fff001fed7b = t296;
    *(uint8_t*)0x7fff001fed7a = t297;
    *(uint8_t*)0x7fff001fed79 = t298;
    *(uint64_t*)0x7fff001fed78 = v4379;

    // 0x14118b764: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x90;
    *(uint8_t*)0x7fff001fed8e = 0xc5;
    *(uint8_t*)0x7fff001fed8d = 0xd1;
    *(uint8_t*)0x7fff001fed8c = 0xd7;
    *(uint8_t*)0x7fff001fed8b = 0x6;
    *(uint8_t*)0x7fff001fed8a = 0xed;
    *(uint8_t*)0x7fff001fed89 = 0x69;
    *(uint64_t*)0x7fff001fed88 = v4398;

    // 0x14118b7b9: cmp r8, rax
    *(bytes<0>*)<sym> = 0x7c2e43bafce44eb0;

    // 0x14118b885: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4722;

    // 0x14118b8e1: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x4b0b5df74355108d;

    // 0x14118b91d: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0xa6;
    *(uint8_t*)0x7fff001fee0e = 0x6b;
    *(uint8_t*)0x7fff001fee0d = 0xd7;
    *(uint8_t*)0x7fff001fee0c = 0xe5;
    *(uint8_t*)0x7fff001fee0b = 0x7b;
    *(uint8_t*)0x7fff001fee0a = 0xa5;
    *(uint8_t*)0x7fff001fee09 = 0xea;
    *(uint64_t*)0x7fff001fee08 = v4909;

    // 0x14118ba34: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x1e;
    *(uint8_t*)0x7fff001fee26 = 0xe1;
    *(uint8_t*)0x7fff001fee25 = 0x92;
    *(uint8_t*)0x7fff001fee24 = 0x38;
    *(uint8_t*)0x7fff001fee23 = 0x7d;
    *(uint8_t*)0x7fff001fee22 = 0xc8;
    *(uint8_t*)0x7fff001fee21 = 0x5d;
    *(uint64_t*)0x7fff001fee20 = v5242;

    // 0x14118baa3: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = 0x1e;
    *(uint8_t*)0x7fff001fee46 = 0xe1;
    *(uint8_t*)0x7fff001fee45 = 0x92;
    *(uint8_t*)0x7fff001fee44 = 0x38;
    *(uint8_t*)0x7fff001fee43 = 0x7d;
    *(uint8_t*)0x7fff001fee42 = 0xc8;
    *(uint8_t*)0x7fff001fee41 = 0x5d;
    *(uint64_t*)0x7fff001fee40 = v5242;

    // 0x14118baa7: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t299;
    *(uint8_t*)0x7fff001fee4e = t300;
    *(uint8_t*)0x7fff001fee4d = t301;
    *(uint8_t*)0x7fff001fee4c = t302;
    *(uint8_t*)0x7fff001fee4b = t303;
    *(uint8_t*)0x7fff001fee4a = t304;
    *(uint8_t*)0x7fff001fee49 = t305;
    *(uint64_t*)0x7fff001fee48 = v5407;

    // 0x14118bae7: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t306;
    *(uint8_t*)0x7fff001fee76 = t307;
    *(uint8_t*)0x7fff001fee75 = t308;
    *(uint8_t*)0x7fff001fee74 = t309;
    *(uint8_t*)0x7fff001fee73 = t310;
    *(uint8_t*)0x7fff001fee72 = t311;
    *(uint8_t*)0x7fff001fee71 = t312;
    *(uint64_t*)0x7fff001fee70 = v5500;

    // 0x14118bb1d: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v5583;

    // 0x14118bb29: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t313;
    *(uint8_t*)0x7fff001feece = t314;
    *(uint8_t*)0x7fff001feecd = t315;
    *(uint8_t*)0x7fff001feecc = t316;
    *(uint8_t*)0x7fff001feecb = t317;
    *(uint8_t*)0x7fff001feeca = t318;
    *(uint8_t*)0x7fff001feec9 = t319;
    *(uint64_t*)0x7fff001feec8 = v5602;

    // 0x14118bb71: mov edx, ecx
    *(bytes<0>*)<sym> = t320;

    // 0x14118bb99: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t321;
    *(uint8_t*)0x7fff001fef66 = t322;
    *(uint8_t*)0x7fff001fef65 = t323;
    *(uint8_t*)0x7fff001fef64 = t324;
    *(uint8_t*)0x7fff001fef63 = t325;
    *(uint8_t*)0x7fff001fef62 = t326;
    *(uint8_t*)0x7fff001fef61 = t327;
    *(uint64_t*)0x7fff001fef60 = v5717;

    // 0x14118bbc4: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t328;
    *(uint8_t*)0x7fff001fef9e = t329;
    *(uint8_t*)0x7fff001fef9d = t330;
    *(uint8_t*)0x7fff001fef9c = t331;
    *(uint8_t*)0x7fff001fef9b = t332;
    *(uint8_t*)0x7fff001fef9a = t333;
    *(uint8_t*)0x7fff001fef99 = t334;
    *(uint64_t*)0x7fff001fef98 = v5752;

    // 0x14118bc66: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t335;
    *(uint8_t*)0x7fff001fefb6 = t336;
    *(uint8_t*)0x7fff001fefb5 = t337;
    *(uint8_t*)0x7fff001fefb4 = t338;
    *(uint8_t*)0x7fff001fefb3 = t339;
    *(uint8_t*)0x7fff001fefb2 = t340;
    *(uint8_t*)0x7fff001fefb1 = t341;
    *(uint64_t*)0x7fff001fefb0 = v5927;

    // 0x14118bce4: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0xe2;
    *(uint8_t*)0x7fff001fefde = 0xa5;
    *(uint8_t*)0x7fff001fefdd = 0x3d;
    *(uint8_t*)0x7fff001fefdc = 0xd;
    *(uint8_t*)0x7fff001fefdb = 0x8b;
    *(uint8_t*)0x7fff001fefda = 0xb;
    *(uint8_t*)0x7fff001fefd9 = 0x88;
    *(uint64_t*)0x7fff001fefd8 = v6066;

    // 0x1403d640e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x64;
    *(uint64_t*)0x7fff001fee38 = 0x1403d6413;

    // 0x1403d641b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x64;
    *(uint64_t*)0x7fff001feff8 = 0x1403d641f;

    // 0x14008fb58: push rsi
    *(uint8_t*)0x7fff001feff7 = t342;
    *(uint8_t*)0x7fff001feff6 = t343;
    *(uint8_t*)0x7fff001feff5 = t344;
    *(uint8_t*)0x7fff001feff4 = t345;
    *(uint8_t*)0x7fff001feff3 = t346;
    *(uint8_t*)0x7fff001feff2 = t347;
    *(uint8_t*)0x7fff001feff1 = t348;
    *(uint64_t*)0x7fff001feff0 = v6329;

    // 0x14008fb59: push rbx
    *(uint8_t*)0x7fff001fefef = t349;
    *(uint8_t*)0x7fff001fefee = t350;
    *(uint8_t*)0x7fff001fefed = t351;
    *(uint8_t*)0x7fff001fefec = t352;
    *(uint8_t*)0x7fff001fefeb = t353;
    *(uint8_t*)0x7fff001fefea = t354;
    *(uint8_t*)0x7fff001fefe9 = t355;
    *(uint64_t*)0x7fff001fefe8 = v6359;

    // 0x14008fbcf: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x8;
    *(uint8_t*)0x7fff001fefb9 = 0xfb;
    *(uint64_t*)0x7fff001fefb8 = 0x14008fbd1;

    // 0x3ac5c0532799ddc2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t356;
    *(uint8_t*)0x0 = t356;

    // 0x3ac5c0532799ddc4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0x3ac5c0532799ddc6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0x3ac5c0532799ddc8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;

    // 0x3ac5c0532799ddca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t360;
    *(uint8_t*)0x0 = t360;

    // 0x3ac5c0532799ddcc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t361;
    *(uint8_t*)0x0 = t361;

    // 0x3ac5c0532799ddce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0x3ac5c0532799ddd0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0x3ac5c0532799ddd2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0x3ac5c0532799ddd4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0x3ac5c0532799ddd6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0x3ac5c0532799ddd8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0x3ac5c0532799ddda: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0x3ac5c0532799dddc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0x3ac5c0532799ddde: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0x3ac5c0532799dde0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0x3ac5c0532799dde2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0x3ac5c0532799dde4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0x3ac5c0532799dde6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0x3ac5c0532799dde8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0x3ac5c0532799ddea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0x3ac5c0532799ddec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0x3ac5c0532799ddee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0x3ac5c0532799ddf0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0x3ac5c0532799ddf2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0x3ac5c0532799ddf4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0x3ac5c0532799ddf6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0x3ac5c0532799ddf8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0x3ac5c0532799ddfa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0x3ac5c0532799ddfc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0x3ac5c0532799ddfe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0x3ac5c0532799de00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0x3ac5c0532799de02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0x3ac5c0532799de04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0x3ac5c0532799de06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0x3ac5c0532799de08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0x3ac5c0532799de0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0x3ac5c0532799de0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0x3ac5c0532799de0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0x3ac5c0532799de10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0x3ac5c0532799de12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0x3ac5c0532799de14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0x3ac5c0532799de16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;
```
