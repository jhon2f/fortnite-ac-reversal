# Devirtualized pseudocode — chain driver_1403aabf4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403aabf4` |
| seed | `0x42ea105b7754ee05` |
| insns_emulated | `4000` |
| expected_insns | `591` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1a26` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 570 |
| raw mem_writes | 7620 |
| stmts after lifting | 8190 |
| constant-only writes before fold | 7553 |
| constant-only writes after fold  | 7553 |
| byte-stores coalesced | 85 |
| stmts killed by DCE | 7044 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x2d0
   rdx = 0x4
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1a28
```

## CSE common sub-expressions

```
    t1 = (v3198 - v2881)
    t2 = (v3302 ^ v3300)
    t3 = (v3304 * v3300)
    t4 = (v3315 >> 0x3c)
    t5 = (v3341 >> 0x3e)
    t6 = zext<?>(v3352)
    t7 = (v3345 >> (zext<64>(extract<7:0>(v3317)) & 0x3f))
    t8 = (v3383 ^ v3381)
    t9 = (v3385 * v3381)
   t10 = (v3396 >> 0x3c)
   t11 = (v3405 >> 0x3e)
   t12 = zext<?>(v3416)
   t13 = (v3409 >> (zext<64>(extract<7:0>(v3398)) & 0x3f))
   t14 = (v3355 ^ v3311)
   t15 = (v3426 * v3300)
   t16 = (v3419 ^ v3392)
   t17 = (v3437 * v3381)
   t18 = (v3450 ^ v3448)
   t19 = (v3452 * v3448)
   t20 = (v3463 >> 0x3c)
   t21 = (v3472 >> 0x3e)
   t22 = zext<?>(v3483)
   t23 = (v3476 >> (zext<64>(extract<7:0>(v3465)) & 0x3f))
   t24 = (v3486 ^ v3459)
   t25 = (v3493 * v3448)
   t26 = (v3504 ^ v3433)
   t27 = (v3524 + v3506)
   t28 = (v3500 ^ v3433)
   t29 = (v3541 ^ v3534)
   t30 = concat(0x0, ((v3555 == 0) ? 0x1 : 0x0))
   t31 = (v3572 ^ v3570)
   t32 = (v3574 * v3570)
   t33 = (v3585 >> 0x3c)
   t34 = (v3594 >> 0x3e)
   t35 = zext<?>(v3605)
   t36 = (v3598 >> (zext<64>(extract<7:0>(v3587)) & 0x3f))
   t37 = (v3608 ^ v3581)
   t38 = (v3615 * v3570)
   t39 = (v3622 ^ v3433)
   t40 = (v3633 ^ v3626)
   t41 = concat(0x0, ((v3647 == 0) ? 0x1 : 0x0))
   t42 = (v3642 | v3550)
   t43 = concat(0x0, ((v3674 == 1) ? 0x1 : 0x0))
   t44 = (v3028 ^ v3678)
   t45 = (v3680 * v3678)
   t46 = (v3691 >> 0x3c)
   t47 = (v3700 >> 0x3e)
   t48 = zext<?>(v3711)
   t49 = (v3704 >> (zext<64>(extract<7:0>(v3693)) & 0x3f))
   t50 = (v3714 ^ v3687)
   t51 = (v3721 * v3678)
   t52 = (v3728 ^ v3433)
   t53 = concat(0x0, ((v3761 == 0) ? 0x1 : 0x0))
   t54 = concat(0x0, ((v3761 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v3850)
   t56 = (v3526 * v3851)
   t57 = (v4035 - v4011)
   t58 = (v4226 - v4011)
   t59 = (v4228 - v4045)
   t60 = (v4244 + v4236)
   t61 = (v4011 + v2792)
   t62 = (v4254 + v4045)
   t63 = (v4270 + v4262)
   t64 = (v4307 & v4303)
   t65 = (v4309 + v4309)
   t66 = (v4305 + v4303)
   t67 = (v4324 - v4316)
   t68 = (v4326 & v4336)
   t69 = (v4345 >> 0x26)
   t70 = (v4305 >> 0x25)
   t71 = zext<?>(v4361)
   t72 = (v4328 & v4336)
   t73 = concat(0x0, (((~(v4385) & ~(v4389)) == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v4393)
   t75 = zext<?>(v4409)
   t76 = zext<?>(v4418)
   t77 = zext<?>(v4427)
   t78 = (v4428 << 0x26)
   t79 = (v4436 | v4369)
   t80 = (v4450 * v4452)
   t81 = (v4454 - v4443)
   t82 = (v4458 * v3851)
   t83 = (v4466 + v4443)
   t84 = (v4499 - v4470)
   t85 = (v4491 + v4501)
   t86 = (v4521 - v4470)
   t87 = (v4523 - v4517)
   t88 = (v4517 + v4470)
   t89 = (v4844 * v4846)
   t90 = (v4848 - v4837)
   t91 = (v4852 * v3851)
   t92 = (v4860 + v4837)
   t93 = (v4895 + v4902)
   t94 = (v4902 - v4864)
   t95 = (v4883 + v4912)
   t96 = (v4934 - v4864)
   t97 = (v4864 + v4930)
   t98 = (v4936 - v4930)
   t99 = (v4983 * v4985)
  t100 = (v5025 - v5016)
  t101 = (v5035 + v5027)
  t102 = (v5114 | v3649)
  t103 = (v5123 | v4928)
  t104 = (v5116 | v5125)
  t105 = (v5148 * v5146)
  t106 = (v5154 + v5150)
  t107 = (v5179 - v4904)
  t108 = (v5189 * v5191)
  t109 = (v5193 + v5181)
  t110 = (v5197 * v3851)
  t111 = (v5209 * v3851)
  t112 = (v5215 * v3851)
  t113 = (v3851 | v4928)
  t114 = (v5181 + v5228)
  t115 = (v5221 * v5230)
  t116 = (v5236 * v5228)
  t117 = (v5238 + v5181)
  t118 = (v5242 - v5232)
  t119 = (v5262 + v4904)
  t120 = (v5232 + v5264)
  t121 = (v5299 * v5301)
  t122 = -(v5330)
  t123 = (v5344 * v5330)
  t124 = (v5330 + v5340)
  t125 = (v5346 - v5340)
  t126 = (v5047 - v4904)
  t127 = (v5389 - v5205)
  t128 = (v5405 + v5397)
  t129 = (v5415 * v5191)
  t130 = (v5417 + v5181)
  t131 = (v5421 - v5205)
  t132 = (v5205 + v5264)
  t133 = (v5429 - v5445)
  t134 = (v5437 + v5445)
  t135 = (v5548 + v3506)
  t136 = (v5575 + v5217)
  t137 = (v5217 - v5585)
  t138 = (v5597 + v5589)
  t139 = (v5211 + v2937)
  t140 = (v5611 + v5585)
  t141 = (v5627 + v4284)
  t142 = (v5643 + v5635)
  t143 = extract<63:56>(v2048)
  t144 = extract<55:48>(v2048)
  t145 = extract<47:40>(v2048)
  t146 = extract<39:32>(v2048)
  t147 = extract<31:24>(v2048)
  t148 = extract<23:16>(v2048)
  t149 = extract<15:8>(v2048)
  t150 = extract<63:56>(v2050)
  t151 = extract<55:48>(v2050)
  t152 = extract<47:40>(v2050)
  t153 = extract<39:32>(v2050)
  t154 = extract<31:24>(v2050)
  t155 = extract<23:16>(v2050)
  t156 = extract<15:8>(v2050)
  t157 = extract<63:56>(v2054)
  t158 = extract<55:48>(v2054)
  t159 = extract<47:40>(v2054)
  t160 = extract<39:32>(v2054)
  t161 = extract<31:24>(v2054)
  t162 = extract<23:16>(v2054)
  t163 = extract<15:8>(v2054)
  t164 = extract<63:56>(v2058)
  t165 = extract<55:48>(v2058)
  t166 = extract<47:40>(v2058)
  t167 = extract<39:32>(v2058)
  t168 = extract<31:24>(v2058)
  t169 = extract<23:16>(v2058)
  t170 = extract<15:8>(v2058)
  t171 = extract<63:56>(v2056)
  t172 = extract<55:48>(v2056)
  t173 = extract<47:40>(v2056)
  t174 = extract<39:32>(v2056)
  t175 = extract<31:24>(v2056)
  t176 = extract<23:16>(v2056)
  t177 = extract<15:8>(v2056)
  t178 = extract<63:56>(v2051)
  t179 = extract<55:48>(v2051)
  t180 = extract<47:40>(v2051)
  t181 = extract<39:32>(v2051)
  t182 = extract<31:24>(v2051)
  t183 = extract<23:16>(v2051)
  t184 = extract<15:8>(v2051)
  t185 = extract<63:56>(v2053)
  t186 = extract<55:48>(v2053)
  t187 = extract<47:40>(v2053)
  t188 = extract<39:32>(v2053)
  t189 = extract<31:24>(v2053)
  t190 = extract<23:16>(v2053)
  t191 = extract<15:8>(v2053)
  t192 = extract<63:56>(v2055)
  t193 = extract<55:48>(v2055)
  t194 = extract<47:40>(v2055)
  t195 = extract<39:32>(v2055)
  t196 = extract<31:24>(v2055)
  t197 = extract<23:16>(v2055)
  t198 = extract<15:8>(v2055)
  t199 = extract<63:56>(v2057)
  t200 = extract<55:48>(v2057)
  t201 = extract<47:40>(v2057)
  t202 = extract<39:32>(v2057)
  t203 = extract<31:24>(v2057)
  t204 = extract<23:16>(v2057)
  t205 = extract<15:8>(v2057)
  t206 = extract<63:56>(v2403)
  t207 = extract<55:48>(v2403)
  t208 = extract<47:40>(v2403)
  t209 = extract<39:32>(v2403)
  t210 = extract<31:24>(v2403)
  t211 = extract<23:16>(v2403)
  t212 = extract<15:8>(v2403)
  t213 = extract<63:56>(v2059)
  t214 = extract<55:48>(v2059)
  t215 = extract<47:40>(v2059)
  t216 = extract<39:32>(v2059)
  t217 = extract<31:24>(v2059)
  t218 = extract<23:16>(v2059)
  t219 = extract<15:8>(v2059)
  t220 = extract<63:56>(v2049)
  t221 = extract<55:48>(v2049)
  t222 = extract<47:40>(v2049)
  t223 = extract<39:32>(v2049)
  t224 = extract<31:24>(v2049)
  t225 = extract<23:16>(v2049)
  t226 = extract<15:8>(v2049)
  t227 = extract<63:56>(v2805)
  t228 = extract<55:48>(v2805)
  t229 = extract<47:40>(v2805)
  t230 = extract<39:32>(v2805)
  t231 = extract<31:24>(v2805)
  t232 = extract<23:16>(v2805)
  t233 = extract<15:8>(v2805)
  t234 = extract<63:56>(v2818)
  t235 = extract<55:48>(v2818)
  t236 = extract<47:40>(v2818)
  t237 = extract<39:32>(v2818)
  t238 = extract<31:24>(v2818)
  t239 = extract<23:16>(v2818)
  t240 = extract<15:8>(v2818)
  t241 = extract<63:56>(v2831)
  t242 = extract<55:48>(v2831)
  t243 = extract<47:40>(v2831)
  t244 = extract<39:32>(v2831)
  t245 = extract<31:24>(v2831)
  t246 = extract<23:16>(v2831)
  t247 = extract<15:8>(v2831)
  t248 = extract<63:56>(v2920)
  t249 = extract<55:48>(v2920)
  t250 = extract<47:40>(v2920)
  t251 = extract<39:32>(v2920)
  t252 = extract<31:24>(v2920)
  t253 = extract<23:16>(v2920)
  t254 = extract<15:8>(v2920)
  t255 = extract<63:56>(v2950)
  t256 = extract<55:48>(v2950)
  t257 = extract<47:40>(v2950)
  t258 = extract<39:32>(v2950)
  t259 = extract<31:24>(v2950)
  t260 = extract<23:16>(v2950)
  t261 = extract<15:8>(v2950)
  t262 = extract<63:56>(v2976)
  t263 = extract<55:48>(v2976)
  t264 = extract<47:40>(v2976)
  t265 = extract<39:32>(v2976)
  t266 = extract<31:24>(v2976)
  t267 = extract<23:16>(v2976)
  t268 = extract<15:8>(v2976)
  t269 = extract<63:56>(v2989)
  t270 = extract<55:48>(v2989)
  t271 = extract<47:40>(v2989)
  t272 = extract<39:32>(v2989)
  t273 = extract<31:24>(v2989)
  t274 = extract<23:16>(v2989)
  t275 = extract<15:8>(v2989)
  t276 = extract<63:56>(v3002)
  t277 = extract<55:48>(v3002)
  t278 = extract<47:40>(v3002)
  t279 = extract<39:32>(v3002)
  t280 = extract<31:24>(v3002)
  t281 = extract<23:16>(v3002)
  t282 = extract<15:8>(v3002)
  t283 = extract<63:56>(v3015)
  t284 = extract<55:48>(v3015)
  t285 = extract<47:40>(v3015)
  t286 = extract<39:32>(v3015)
  t287 = extract<31:24>(v3015)
  t288 = extract<23:16>(v3015)
  t289 = extract<15:8>(v3015)
  t290 = extract<63:56>(v3030)
  t291 = extract<55:48>(v3030)
  t292 = extract<47:40>(v3030)
  t293 = extract<39:32>(v3030)
  t294 = extract<31:24>(v3030)
  t295 = extract<23:16>(v3030)
  t296 = extract<15:8>(v3030)
  t297 = extract<31:0>(v3317)
  t298 = extract<31:0>(v3398)
  t299 = extract<31:0>(v3465)
  t300 = extract<63:56>(v3506)
  t301 = extract<55:48>(v3506)
  t302 = extract<47:40>(v3506)
  t303 = extract<39:32>(v3506)
  t304 = extract<31:24>(v3506)
  t305 = extract<23:16>(v3506)
  t306 = extract<15:8>(v3506)
  t307 = extract<31:0>(v3587)
  t308 = extract<31:0>(v3693)
  t309 = (v3732 - v3739)
  t310 = (extract<31:0>(v3776) & extract<31:0>(v3676))
  t311 = extract<63:56>(v4284)
  t312 = extract<55:48>(v4284)
  t313 = extract<47:40>(v4284)
  t314 = extract<39:32>(v4284)
  t315 = extract<31:24>(v4284)
  t316 = extract<23:16>(v4284)
  t317 = extract<15:8>(v4284)
  t318 = (extract<31:0>(v4354) & 0x265dea)
  t319 = (v4369 - v4338)
  t320 = (extract<31:0>(v4391) | v4361)
  t321 = (v4338 - v4303)
  t322 = (extract<31:0>(v4347) + zext<?>(v4403))
  t323 = (v4409 - v4393)
  t324 = (v4418 + 0x2132ef5)
  t325 = extract<63:56>(v4551)
  t326 = extract<55:48>(v4551)
  t327 = extract<47:40>(v4551)
  t328 = extract<39:32>(v4551)
  t329 = extract<31:24>(v4551)
  t330 = extract<23:16>(v4551)
  t331 = extract<15:8>(v4551)
  t332 = extract<63:56>(v4964)
  t333 = extract<55:48>(v4964)
  t334 = extract<47:40>(v4964)
  t335 = extract<39:32>(v4964)
  t336 = extract<31:24>(v4964)
  t337 = extract<23:16>(v4964)
  t338 = extract<15:8>(v4964)
  t339 = extract<63:56>(v4995)
  t340 = extract<55:48>(v4995)
  t341 = extract<47:40>(v4995)
  t342 = extract<39:32>(v4995)
  t343 = extract<31:24>(v4995)
  t344 = extract<23:16>(v4995)
  t345 = extract<15:8>(v4995)
  t346 = extract<63:56>(v5280)
  t347 = extract<55:48>(v5280)
  t348 = extract<47:40>(v5280)
  t349 = extract<39:32>(v5280)
  t350 = extract<31:24>(v5280)
  t351 = extract<23:16>(v5280)
  t352 = extract<15:8>(v5280)
  t353 = extract<63:56>(v5311)
  t354 = extract<55:48>(v5311)
  t355 = extract<47:40>(v5311)
  t356 = extract<39:32>(v5311)
  t357 = extract<31:24>(v5311)
  t358 = extract<23:16>(v5311)
  t359 = extract<15:8>(v5311)
  t360 = extract<63:56>(v5370)
  t361 = extract<55:48>(v5370)
  t362 = extract<47:40>(v5370)
  t363 = extract<39:32>(v5370)
  t364 = extract<31:24>(v5370)
  t365 = extract<23:16>(v5370)
  t366 = extract<15:8>(v5370)
  t367 = extract<63:56>(v5469)
  t368 = extract<55:48>(v5469)
  t369 = extract<47:40>(v5469)
  t370 = extract<39:32>(v5469)
  t371 = extract<31:24>(v5469)
  t372 = extract<23:16>(v5469)
  t373 = extract<15:8>(v5469)
  t374 = extract<63:56>(v5556)
  t375 = extract<55:48>(v5556)
  t376 = extract<47:40>(v5556)
  t377 = extract<39:32>(v5556)
  t378 = extract<31:24>(v5556)
  t379 = extract<23:16>(v5556)
  t380 = extract<15:8>(v5556)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1418c2913: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14214d46d: mov rbp, rsp
    rbp = v2770;

    // 0x14214d477: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14214d47f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14214d488: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14214d491: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2054;

    // 0x14214d49d: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14214d4a5: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x14214d4d9: mov rdx, rax
    rdx = v2844;

    // 0x14214d4fc: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x14214d508: imul r8, r14
    r8 = v2912;

    // 0x14214d50c: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x14214d51b: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14214d52a: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14214d536: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x14214d545: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x14214d554: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x14214d560: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x14214d56f: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x14214d577: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x14214d5a7: imul r8, r14
    r8 = v3073;

    // 0x14214d5db: imul rdx, r14
    rdx = v3128;

    // 0x14214d611: mov rax, rbx
    rax = v2831;

    // 0x14214d614: sub rax, rcx
    rax = t1;

    // 0x14214d617: imul rax, r14
    rax = v3200;

    // 0x14214d62c: imul rax, r14
    rax = v3216;

    // 0x14214d647: mov rcx, r15
    rcx = v3212;

    // 0x14214d667: mov r9, rcx
    r9 = v3286;

    // 0x14214d66a: imul rbx, r14
    rbx = v3276;

    // 0x14214d678: mov r11, rdi
    r11 = v3028;

    // 0x14214d67b: xor r11, r8
    r11 = t2;

    // 0x14214d67e: imul r11, r8
    r11 = t3;

    // 0x14214d682: mov rdx, r11
    rdx = v3311;

    // 0x14214d685: shr rdx, 0x3c
    rdx = t4;

    // 0x14214d690: mov rsi, r11
    rsi = v3311;

    // 0x14214d695: shr rsi, cl
    rsi = t5;

    // 0x14214d698: mov ecx, edx
    rcx = t6;

    // 0x14214d69a: shr rsi, cl
    rsi = t7;

    // 0x14214d6ae: mov r13, rdi
    r13 = v3028;

    // 0x14214d6b1: xor r13, rbx
    r13 = t8;

    // 0x14214d6b4: imul r13, rbx
    r13 = t9;

    // 0x14214d6b8: mov rdx, r13
    rdx = v3392;

    // 0x14214d6bb: shr rdx, 0x3c
    rdx = t10;

    // 0x14214d6bf: mov r9, r13
    r9 = v3392;

    // 0x14214d6c4: shr r9, cl
    r9 = t11;

    // 0x14214d6c7: mov ecx, edx
    rcx = t12;

    // 0x14214d6c9: shr r9, cl
    r9 = t13;

    // 0x14214d6cc: xor rsi, r11
    rsi = t14;

    // 0x14214d6cf: imul rsi, r8
    rsi = t15;

    // 0x14214d6d3: xor r9, r13
    r9 = t16;

    // 0x14214d6d6: imul r9, rbx
    r9 = t17;

    // 0x14214d6e4: mov r11, rdi
    r11 = v3028;

    // 0x14214d6e7: xor r11, r8
    r11 = t18;

    // 0x14214d6ea: imul r11, r8
    r11 = t19;

    // 0x14214d6ee: mov rdx, r11
    rdx = v3459;

    // 0x14214d6f1: shr rdx, 0x3c
    rdx = t20;

    // 0x14214d6f5: mov rbx, r11
    rbx = v3459;

    // 0x14214d6fa: shr rbx, cl
    rbx = t21;

    // 0x14214d6fd: mov ecx, edx
    rcx = t22;

    // 0x14214d6ff: shr rbx, cl
    rbx = t23;

    // 0x14214d702: xor rbx, r11
    rbx = t24;

    // 0x14214d705: imul rbx, r8
    rbx = t25;

    // 0x14214d709: mov rcx, r9
    rcx = v3444;

    // 0x14214d70c: xor rcx, rsi
    rcx = t26;

    // 0x14214d720: add r9, rcx
    r9 = t27;

    // 0x14214d723: xor rbx, rsi
    rbx = t28;

    // 0x14214d732: xor r8, rbx
    r8 = t29;

    // 0x14214d735: setne cl
    rcx = t30;

    // 0x14214d746: mov rdx, rdi
    rdx = v3028;

    // 0x14214d749: xor rdx, r11
    rdx = t31;

    // 0x14214d74c: imul rdx, r11
    rdx = t32;

    // 0x14214d750: mov r13, rdx
    r13 = v3581;

    // 0x14214d753: shr r13, 0x3c
    r13 = t33;

    // 0x14214d757: mov rbx, rdx
    rbx = v3581;

    // 0x14214d75c: shr rbx, cl
    rbx = t34;

    // 0x14214d75f: mov ecx, r13d
    rcx = t35;

    // 0x14214d762: shr rbx, cl
    rbx = t36;

    // 0x14214d765: xor rbx, rdx
    rbx = t37;

    // 0x14214d768: imul rbx, r11
    rbx = t38;

    // 0x14214d76c: xor rbx, rsi
    rbx = t39;

    // 0x14214d77b: xor rcx, rbx
    rcx = t40;

    // 0x14214d77e: setne dl
    rdx = t41;

    // 0x14214d787: or rcx, r8
    rcx = t42;

    // 0x14214d78a: sete bl
    rbx = t43;

    // 0x14214d797: xor rdi, r8
    rdi = t44;

    // 0x14214d79a: imul rdi, r8
    rdi = t45;

    // 0x14214d79e: mov rdx, rdi
    rdx = v3687;

    // 0x14214d7a1: shr rdx, 0x3c
    rdx = t46;

    // 0x14214d7a5: mov r13, rdi
    r13 = v3687;

    // 0x14214d7aa: shr r13, cl
    r13 = t47;

    // 0x14214d7ad: mov ecx, edx
    rcx = t48;

    // 0x14214d7af: shr r13, cl
    r13 = t49;

    // 0x14214d7b2: xor r13, rdi
    r13 = t50;

    // 0x14214d7b5: imul r13, r8
    r13 = t51;

    // 0x14214d7b9: xor r13, rsi
    r13 = t52;

    // 0x14214d7ce: setne cl
    rcx = t53;

    // 0x14214d7d5: sete r11b
    r11 = t54;

    // 0x14214d7e3: mov r8, r15
    r8 = v3212;

    // 0x14214d7e6: xor r8, rdi
    r8 = v3778;

    // 0x14214d7ed: mov rdx, r8
    rdx = v3789;

    // 0x14214d7ff: mov rsi, r8
    rsi = v3789;

    // 0x14214d80c: and r11d, ebx
    r11 = t55;

    // 0x14214d820: mov r8, r15
    r8 = v3212;

    // 0x14214d823: xor r8, rdi
    r8 = v3869;

    // 0x14214d82a: mov rdx, r8
    rdx = v3880;

    // 0x14214d831: mov rbx, r8
    rbx = v3880;

    // 0x14214d85f: mov rbx, r15
    rbx = v3212;

    // 0x14214d862: xor rbx, r8
    rbx = v3940;

    // 0x14214d869: mov rdx, rbx
    rdx = v3951;

    // 0x14214d870: mov r13, rbx
    r13 = v3951;

    // 0x14214d894: imul r9, r11
    r9 = t56;

    // 0x14214d8ac: sub r8, r9
    r8 = t57;

    // 0x14214d8af: imul r8, rdx
    r8 = v4037;

    // 0x14214d8c4: mov rdi, r15
    rdi = v3212;

    // 0x14214d8c7: xor rdi, r13
    rdi = v4058;

    // 0x14214d8ce: mov rbx, rdi
    rbx = v4069;

    // 0x14214d8d5: mov rdx, rdi
    rdx = v4069;

    // 0x14214d914: xor r15, rbx
    r15 = v4155;

    // 0x14214d91b: mov rdx, r15
    rdx = v4164;

    // 0x14214d922: mov rdi, r15
    rdi = v4164;

    // 0x14214d93d: mov rax, rdi
    rax = v4208;

    // 0x14214d940: sub rax, r9
    rax = t58;

    // 0x14214d943: sub rax, r8
    rax = t59;

    // 0x14214d950: add rcx, rax
    rcx = t60;

    // 0x14214d953: add r9, qword ptr [rbp - 0x20]
    r9 = t61;

    // 0x14214d957: add r9, r8
    r9 = t62;

    // 0x14214d964: add r14, r9
    r14 = t63;

    // 0x14214d96b: add r14, rcx
    r14 = v4272;

    // 0x14214d97c: mov r9, qword ptr [rbp - 0x38]
    r9 = v2920;

    // 0x14214d980: mov rax, r9
    rax = v4305;

    // 0x14214d983: and rax, rdx
    rax = t64;

    // 0x14214d986: add rax, rax
    rax = t65;

    // 0x14214d989: lea rcx, [r9 + rdx]
    rcx = t66;

    // 0x14214d98d: mov rsi, rcx
    rsi = v4324;

    // 0x14214d990: sub rcx, rax
    rcx = t67;

    // 0x14214d99d: and rsi, r8
    rsi = t68;

    // 0x14214d9a0: mov rax, r9
    rax = v4305;

    // 0x14214d9a3: shr rax, 0x26
    rax = t69;

    // 0x14214d9a7: shr r9, 0x25
    r9 = t70;

    // 0x14214d9ab: and r9d, 0x265dea
    r9 = t71;

    // 0x14214d9b2: and rcx, r8
    rcx = t72;

    // 0x14214d9ba: seta bl
    rbx = t73;

    // 0x14214d9bd: or ebx, r9d
    rbx = t74;

    // 0x14214d9c3: adc eax, 0
    rax = t75;

    // 0x14214d9c6: sub eax, ebx
    rax = t76;

    // 0x14214d9c8: add eax, 0x2132ef5
    rax = t77;

    // 0x14214d9cd: shl rax, 0x26
    rax = t78;

    // 0x14214d9d1: or rax, rcx
    rax = t79;

    // 0x14214d9de: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2805;

    // 0x14214d9e2: imul rcx, rdx
    rcx = t80;

    // 0x14214d9e6: sub rcx, rax
    rcx = t81;

    // 0x14214d9e9: imul rcx, r11
    rcx = t82;

    // 0x14214d9ed: add rcx, rax
    rcx = t83;

    // 0x14214d9fa: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2846;

    // 0x14214da0e: mov rax, qword ptr [rbp - 0x18]
    rax = v3002;

    // 0x14214da12: sub rax, rcx
    rax = t84;

    // 0x14214da15: add r9, rax
    r9 = t85;

    // 0x14214da18: imul r9, qword ptr [rbp - 0x10]
    r9 = v4509;

    // 0x14214da1d: mov rax, rdx
    rax = v4452;

    // 0x14214da20: sub rax, rcx
    rax = t86;

    // 0x14214da23: sub rax, r9
    rax = t87;

    // 0x14214da26: add r9, rcx
    r9 = t88;

    // 0x14214da2d: add r9, rax
    r9 = v4539;

    // 0x14214da30: mov r10, qword ptr [rbp - 0x50]
    r10 = v2963;

    // 0x14214da34: mov rcx, r10
    rcx = v4559;

    // 0x14214da45: mov rax, rcx
    rax = v4563;

    // 0x14214da4b: mov rsi, rax
    rsi = v4574;

    // 0x14214da70: add rax, rsi
    rax = v4579;

    // 0x14214da7f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3228;

    // 0x14214da83: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3362;

    // 0x14214da95: mov rsi, rax
    rsi = v4615;

    // 0x14214da9b: add rsi, rsi
    rsi = v4652;

    // 0x14214da9e: add rcx, rax
    rcx = v4648;

    // 0x14214daa1: mov r15, rcx
    r15 = v4667;

    // 0x14214daa4: sub rcx, rsi
    rcx = v4667;

    // 0x14214daad: mov rsi, rax
    rsi = v4615;

    // 0x14214dab6: mov rdx, rax
    rdx = v4615;

    // 0x14214dafd: mov r8, qword ptr [rbp - 0x80]
    r8 = v2818;

    // 0x14214db01: imul rcx, r8
    rcx = t89;

    // 0x14214db05: sub rcx, rsi
    rcx = t90;

    // 0x14214db08: imul rcx, r11
    rcx = t91;

    // 0x14214db0c: add rcx, rsi
    rcx = t92;

    // 0x14214db33: mov r9, rdi
    r9 = v4480;

    // 0x14214db39: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3002;

    // 0x14214db3d: add rax, rsi
    rax = t93;

    // 0x14214db40: sub rsi, rcx
    rsi = t94;

    // 0x14214db43: add rdx, rsi
    rdx = t95;

    // 0x14214db46: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4017;

    // 0x14214db4a: imul rdx, rdi
    rdx = v4920;

    // 0x14214db4e: mov rsi, r8
    rsi = v4846;

    // 0x14214db51: sub rsi, rcx
    rsi = t96;

    // 0x14214db54: add rcx, rdx
    rcx = t97;

    // 0x14214db57: sub rsi, rdx
    rsi = t98;

    // 0x14214db5e: add rsi, rcx
    rsi = v4944;

    // 0x14214db70: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2831;

    // 0x14214db77: imul rcx, rdx
    rcx = t99;

    // 0x14214db7f: add rcx, rdx
    rcx = v4985;

    // 0x14214db94: mov r8, r9
    r8 = v4893;

    // 0x14214db97: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2950;

    // 0x14214db9e: sub rcx, rdx
    rcx = t100;

    // 0x14214dbab: add rsi, rcx
    rsi = t101;

    // 0x14214dbcb: or r8, r13
    r8 = v4148;

    // 0x14214dbdf: add r8, rsi
    r8 = v5087;

    // 0x14214dbea: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3557;

    // 0x14214dbee: or rdx, qword ptr [rbp - 0x70]
    rdx = t102;

    // 0x14214dbf2: mov r8, qword ptr [rbp - 0x68]
    r8 = v3763;

    // 0x14214dbf6: or r8, rdi
    r8 = t103;

    // 0x14214dbf9: or rdx, r8
    rdx = t104;

    // 0x14214dbfc: or rdx, r13
    rdx = v5132;

    // 0x14214dbff: mov r8, rdx
    r8 = v5139;

    // 0x14214dc0c: imul rdx, r8
    rdx = t105;

    // 0x14214dc1a: add r8, rdx
    r8 = t106;

    // 0x14214dc33: sub r8, rax
    r8 = t107;

    // 0x14214dc40: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3030;

    // 0x14214dc47: imul rdx, r10
    rdx = t108;

    // 0x14214dc4b: add rdx, r8
    rdx = t109;

    // 0x14214dc4e: imul rdx, r11
    rdx = t110;

    // 0x14214dc5c: imul r9, r11
    r9 = t111;

    // 0x14214dc6a: imul r14, r11
    r14 = t112;

    // 0x14214dc6e: or r11, rdi
    r11 = t113;

    // 0x14214dc71: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2976;

    // 0x14214dc78: lea rbx, [r8 + r15]
    rbx = t114;

    // 0x14214dc7c: imul r11, rbx
    r11 = t115;

    // 0x14214dc8a: imul rbx, r15
    rbx = t116;

    // 0x14214dc8e: add rbx, r8
    rbx = t117;

    // 0x14214dc91: sub rbx, r11
    rbx = t118;

    // 0x14214dca2: add r15, rax
    r15 = t119;

    // 0x14214dca5: add r11, r15
    r11 = t120;

    // 0x14214dca8: add r11, rbx
    r11 = v5272;

    // 0x14214dcbd: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v2989;

    // 0x14214dcc4: imul r11, rbx
    r11 = t121;

    // 0x14214dccc: add r11, rbx
    r11 = v5301;

    // 0x14214dcd7: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3015;

    // 0x14214dcde: sub rsi, rbx
    rsi = t122;

    // 0x14214dce1: imul rsi, rdi
    rsi = v5332;

    // 0x14214dcef: imul r11, rbx
    r11 = t123;

    // 0x14214dcf3: add rbx, rsi
    rbx = t124;

    // 0x14214dcf6: sub r11, rsi
    r11 = t125;

    // 0x14214dcfd: add r11, rbx
    r11 = v5350;

    // 0x14214dd08: sub rcx, rax
    rcx = t126;

    // 0x14214dd0b: sub rcx, rdx
    rcx = t127;

    // 0x14214dd18: add rax, rcx
    rax = t128;

    // 0x14214dd25: imul rcx, r10
    rcx = t129;

    // 0x14214dd29: add rcx, r8
    rcx = t130;

    // 0x14214dd2c: sub rcx, rdx
    rcx = t131;

    // 0x14214dd2f: add rdx, r15
    rdx = t132;

    // 0x14214dd32: imul rax, rdi
    rax = v5407;

    // 0x14214dd36: sub rcx, rax
    rcx = t133;

    // 0x14214dd39: add rdx, rax
    rdx = t134;

    // 0x14214dd40: add rdx, rcx
    rdx = v5457;

    // 0x14214dd55: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2792;

    // 0x14214dd6e: add rcx, rax
    rcx = v5512;

    // 0x14214dd98: add rax, qword ptr [rbp - 0x98]
    rax = t135;

    // 0x14214ddb1: add rax, r14
    rax = t136;

    // 0x14214ddb4: imul rax, rdi
    rax = v5577;

    // 0x14214ddb8: sub r14, rax
    r14 = t137;

    // 0x14214ddc5: add rcx, r14
    rcx = t138;

    // 0x14214ddcc: add r9, qword ptr [rbp - 0xa8]
    r9 = t139;

    // 0x14214ddd3: add r9, rax
    r9 = t140;

    // 0x14214ddd6: add r9, rcx
    r9 = v5619;

    // 0x14214ddd9: add r9, qword ptr [rbp - 0x30]
    r9 = t141;

    // 0x14214dde7: add rax, r9
    rax = t142;

    // 0x14214ddf1: pop rbp
    rbp = v2057;

    // 0x140485ff7: mov rsp, r12
    rsp = v2673;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4551;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v4964;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v4995;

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
    r9 = v5095;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5164;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v5280;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5311;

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
    rbx = v5370;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5469;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140486007: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t143;
    *(uint8_t*)0x7fff001fee4e = t144;
    *(uint8_t*)0x7fff001fee4d = t145;
    *(uint8_t*)0x7fff001fee4c = t146;
    *(uint8_t*)0x7fff001fee4b = t147;
    *(uint8_t*)0x7fff001fee4a = t148;
    *(uint8_t*)0x7fff001fee49 = t149;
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
    *(uint8_t*)0x7fff001fee77 = t150;
    *(uint8_t*)0x7fff001fee76 = t151;
    *(uint8_t*)0x7fff001fee75 = t152;
    *(uint8_t*)0x7fff001fee74 = t153;
    *(uint8_t*)0x7fff001fee73 = t154;
    *(uint8_t*)0x7fff001fee72 = t155;
    *(uint8_t*)0x7fff001fee71 = t156;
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
    *(uint8_t*)0x7fff001fee97 = t157;
    *(uint8_t*)0x7fff001fee96 = t158;
    *(uint8_t*)0x7fff001fee95 = t159;
    *(uint8_t*)0x7fff001fee94 = t160;
    *(uint8_t*)0x7fff001fee93 = t161;
    *(uint8_t*)0x7fff001fee92 = t162;
    *(uint8_t*)0x7fff001fee91 = t163;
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
    *(uint8_t*)0x7fff001feecf = t164;
    *(uint8_t*)0x7fff001feece = t165;
    *(uint8_t*)0x7fff001feecd = t166;
    *(uint8_t*)0x7fff001feecc = t167;
    *(uint8_t*)0x7fff001feecb = t168;
    *(uint8_t*)0x7fff001feeca = t169;
    *(uint8_t*)0x7fff001feec9 = t170;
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
    *(uint8_t*)0x7fff001fee27 = t171;
    *(uint8_t*)0x7fff001fee26 = t172;
    *(uint8_t*)0x7fff001fee25 = t173;
    *(uint8_t*)0x7fff001fee24 = t174;
    *(uint8_t*)0x7fff001fee23 = t175;
    *(uint8_t*)0x7fff001fee22 = t176;
    *(uint8_t*)0x7fff001fee21 = t177;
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
    *(uint8_t*)0x7fff001fef2f = t178;
    *(uint8_t*)0x7fff001fef2e = t179;
    *(uint8_t*)0x7fff001fef2d = t180;
    *(uint8_t*)0x7fff001fef2c = t181;
    *(uint8_t*)0x7fff001fef2b = t182;
    *(uint8_t*)0x7fff001fef2a = t183;
    *(uint8_t*)0x7fff001fef29 = t184;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t185;
    *(uint8_t*)0x7fff001fef3e = t186;
    *(uint8_t*)0x7fff001fef3d = t187;
    *(uint8_t*)0x7fff001fef3c = t188;
    *(uint8_t*)0x7fff001fef3b = t189;
    *(uint8_t*)0x7fff001fef3a = t190;
    *(uint8_t*)0x7fff001fef39 = t191;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t192;
    *(uint8_t*)0x7fff001fef46 = t193;
    *(uint8_t*)0x7fff001fef45 = t194;
    *(uint8_t*)0x7fff001fef44 = t195;
    *(uint8_t*)0x7fff001fef43 = t196;
    *(uint8_t*)0x7fff001fef42 = t197;
    *(uint8_t*)0x7fff001fef41 = t198;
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
    *(uint8_t*)0x7fff001fef67 = t199;
    *(uint8_t*)0x7fff001fef66 = t200;
    *(uint8_t*)0x7fff001fef65 = t201;
    *(uint8_t*)0x7fff001fef64 = t202;
    *(uint8_t*)0x7fff001fef63 = t203;
    *(uint8_t*)0x7fff001fef62 = t204;
    *(uint8_t*)0x7fff001fef61 = t205;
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
    *(uint8_t*)0x7fff001fef97 = t206;
    *(uint8_t*)0x7fff001fef96 = t207;
    *(uint8_t*)0x7fff001fef95 = t208;
    *(uint8_t*)0x7fff001fef94 = t209;
    *(uint8_t*)0x7fff001fef93 = t210;
    *(uint8_t*)0x7fff001fef92 = t211;
    *(uint8_t*)0x7fff001fef91 = t212;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t213;
    *(uint8_t*)0x7fff001fef9e = t214;
    *(uint8_t*)0x7fff001fef9d = t215;
    *(uint8_t*)0x7fff001fef9c = t216;
    *(uint8_t*)0x7fff001fef9b = t217;
    *(uint8_t*)0x7fff001fef9a = t218;
    *(uint8_t*)0x7fff001fef99 = t219;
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
    *(uint8_t*)0x7fff001fefb7 = t220;
    *(uint8_t*)0x7fff001fefb6 = t221;
    *(uint8_t*)0x7fff001fefb5 = t222;
    *(uint8_t*)0x7fff001fefb4 = t223;
    *(uint8_t*)0x7fff001fefb3 = t224;
    *(uint8_t*)0x7fff001fefb2 = t225;
    *(uint8_t*)0x7fff001fefb1 = t226;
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

    // 0x1403aac0b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1418c2924: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1418c2935: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14214d46c: push rbp
    *(uint8_t*)0x7fff001fee37 = t199;
    *(uint8_t*)0x7fff001fee36 = t200;
    *(uint8_t*)0x7fff001fee35 = t201;
    *(uint8_t*)0x7fff001fee34 = t202;
    *(uint8_t*)0x7fff001fee33 = t203;
    *(uint8_t*)0x7fff001fee32 = t204;
    *(uint8_t*)0x7fff001fee31 = t205;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14214d47b: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xba;
    *(uint8_t*)0x7fff001fee16 = 0xfb;
    *(uint8_t*)0x7fff001fee15 = 0x87;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint8_t*)0x7fff001fee13 = 0x13;
    *(uint8_t*)0x7fff001fee12 = 0xef;
    *(uint8_t*)0x7fff001fee11 = 0x56;
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x14214d484: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t227;
    *(uint8_t*)0x7fff001fedde = t228;
    *(uint8_t*)0x7fff001feddd = t229;
    *(uint8_t*)0x7fff001feddc = t230;
    *(uint8_t*)0x7fff001feddb = t231;
    *(uint8_t*)0x7fff001fedda = t232;
    *(uint8_t*)0x7fff001fedd9 = t233;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x14214d48d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t234;
    *(uint8_t*)0x7fff001fedb6 = t235;
    *(uint8_t*)0x7fff001fedb5 = t236;
    *(uint8_t*)0x7fff001fedb4 = t237;
    *(uint8_t*)0x7fff001fedb3 = t238;
    *(uint8_t*)0x7fff001fedb2 = t239;
    *(uint8_t*)0x7fff001fedb1 = t240;
    *(uint64_t*)0x7fff001fedb0 = v2818;

    // 0x14214d496: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t241;
    *(uint8_t*)0x7fff001fedae = t242;
    *(uint8_t*)0x7fff001fedad = t243;
    *(uint8_t*)0x7fff001fedac = t244;
    *(uint8_t*)0x7fff001fedab = t245;
    *(uint8_t*)0x7fff001fedaa = t246;
    *(uint8_t*)0x7fff001feda9 = t247;
    *(uint64_t*)0x7fff001feda8 = v2831;

    // 0x14214d4b7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x49a29e0e8659e5d7;

    // 0x14214d4ba: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14214d4cb: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x49a29e0e8659e5d8;

    // 0x14214d504: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t248;
    *(uint8_t*)0x7fff001fedfe = t249;
    *(uint8_t*)0x7fff001fedfd = t250;
    *(uint8_t*)0x7fff001fedfc = t251;
    *(uint8_t*)0x7fff001fedfb = t252;
    *(uint8_t*)0x7fff001fedfa = t253;
    *(uint8_t*)0x7fff001fedf9 = t254;
    *(uint64_t*)0x7fff001fedf8 = v2920;

    // 0x14214d514: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2937;

    // 0x14214d523: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t255;
    *(uint8_t*)0x7fff001feda6 = t256;
    *(uint8_t*)0x7fff001feda5 = t257;
    *(uint8_t*)0x7fff001feda4 = t258;
    *(uint8_t*)0x7fff001feda3 = t259;
    *(uint8_t*)0x7fff001feda2 = t260;
    *(uint8_t*)0x7fff001feda1 = t261;
    *(uint64_t*)0x7fff001feda0 = v2950;

    // 0x14214d532: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2963;

    // 0x14214d53e: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t262;
    *(uint8_t*)0x7fff001fed86 = t263;
    *(uint8_t*)0x7fff001fed85 = t264;
    *(uint8_t*)0x7fff001fed84 = t265;
    *(uint8_t*)0x7fff001fed83 = t266;
    *(uint8_t*)0x7fff001fed82 = t267;
    *(uint8_t*)0x7fff001fed81 = t268;
    *(uint64_t*)0x7fff001fed80 = v2976;

    // 0x14214d54d: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t269;
    *(uint8_t*)0x7fff001fed76 = t270;
    *(uint8_t*)0x7fff001fed75 = t271;
    *(uint8_t*)0x7fff001fed74 = t272;
    *(uint8_t*)0x7fff001fed73 = t273;
    *(uint8_t*)0x7fff001fed72 = t274;
    *(uint8_t*)0x7fff001fed71 = t275;
    *(uint64_t*)0x7fff001fed70 = v2989;

    // 0x14214d55c: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t276;
    *(uint8_t*)0x7fff001fee1e = t277;
    *(uint8_t*)0x7fff001fee1d = t278;
    *(uint8_t*)0x7fff001fee1c = t279;
    *(uint8_t*)0x7fff001fee1b = t280;
    *(uint8_t*)0x7fff001fee1a = t281;
    *(uint8_t*)0x7fff001fee19 = t282;
    *(uint64_t*)0x7fff001fee18 = v3002;

    // 0x14214d568: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t283;
    *(uint8_t*)0x7fff001fed7e = t284;
    *(uint8_t*)0x7fff001fed7d = t285;
    *(uint8_t*)0x7fff001fed7c = t286;
    *(uint8_t*)0x7fff001fed7b = t287;
    *(uint8_t*)0x7fff001fed7a = t288;
    *(uint8_t*)0x7fff001fed79 = t289;
    *(uint64_t*)0x7fff001fed78 = v3015;

    // 0x14214d57f: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t290;
    *(uint8_t*)0x7fff001fed96 = t291;
    *(uint8_t*)0x7fff001fed95 = t292;
    *(uint8_t*)0x7fff001fed94 = t293;
    *(uint8_t*)0x7fff001fed93 = t294;
    *(uint8_t*)0x7fff001fed92 = t295;
    *(uint8_t*)0x7fff001fed91 = t296;
    *(uint64_t*)0x7fff001fed90 = v3030;

    // 0x14214d586: mov qword ptr [r8 + rcx], rsi
    *(uint8_t*)0x7fff001ff037 = t283;
    *(uint8_t*)0x7fff001ff036 = t284;
    *(uint8_t*)0x7fff001ff035 = t285;
    *(uint8_t*)0x7fff001ff034 = t286;
    *(uint8_t*)0x7fff001ff033 = t287;
    *(uint8_t*)0x7fff001ff032 = t288;
    *(uint8_t*)0x7fff001ff031 = t289;
    *(uint64_t*)0x7fff001ff030 = v3015;

    // 0x14214d5ba: mov dword ptr [r8 + rcx], esi
    *(uint8_t*)0x7fff001ff02b = 0x11;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x0;
    *(uint32_t*)0x7fff001ff028 = 0x11000000;

    // 0x14214d5ee: mov dword ptr [rdx + rcx], esi
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x2;
    *(uint32_t*)0x7fff001ff020 = 0x2;

    // 0x14214d633: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0xa3;
    *(uint8_t*)0x7fff001fedee = 0x3f;
    *(uint8_t*)0x7fff001feded = 0x3e;
    *(uint8_t*)0x7fff001fedec = 0x3d;
    *(uint8_t*)0x7fff001fedeb = 0x15;
    *(uint8_t*)0x7fff001fedea = 0x20;
    *(uint8_t*)0x7fff001fede9 = 0x12;
    *(uint64_t*)0x7fff001fede8 = v3228;

    // 0x14214d698: mov ecx, edx
    *(bytes<0>*)<sym> = t297;

    // 0x14214d6a0: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3362;

    // 0x14214d6c7: mov ecx, edx
    *(bytes<0>*)<sym> = t298;

    // 0x14214d6fd: mov ecx, edx
    *(bytes<0>*)<sym> = t299;

    // 0x14214d70f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t300;
    *(uint8_t*)0x7fff001fed9e = t301;
    *(uint8_t*)0x7fff001fed9d = t302;
    *(uint8_t*)0x7fff001fed9c = t303;
    *(uint8_t*)0x7fff001fed9b = t304;
    *(uint8_t*)0x7fff001fed9a = t305;
    *(uint8_t*)0x7fff001fed99 = t306;
    *(uint64_t*)0x7fff001fed98 = v3506;

    // 0x14214d738: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3557;

    // 0x14214d75f: mov ecx, r13d
    *(bytes<0>*)<sym> = t307;

    // 0x14214d781: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3649;

    // 0x14214d7ad: mov ecx, edx
    *(bytes<0>*)<sym> = t308;

    // 0x14214d7cb: cmp r13, rax
    *(bytes<0>*)<sym> = t309;

    // 0x14214d7d1: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3763;

    // 0x14214d7f4: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0xe1;
    *(uint8_t*)0x7fff001fee0e = 0x70;
    *(uint8_t*)0x7fff001fee0d = 0x36;
    *(uint8_t*)0x7fff001fee0c = 0xd7;
    *(uint8_t*)0x7fff001fee0b = 0x13;
    *(uint8_t*)0x7fff001fee0a = 0x14;
    *(uint8_t*)0x7fff001fee09 = 0x5c;
    *(uint64_t*)0x7fff001fee08 = v2846;

    // 0x14214d80c: and r11d, ebx
    *(bytes<0>*)<sym> = t310;

    // 0x14214d89e: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4017;

    // 0x14214d8fc: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x15928cdd08599ec;

    // 0x14214d939: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x55;
    *(uint8_t*)0x7fff001fedd6 = 0xed;
    *(uint8_t*)0x7fff001fedd5 = 0x58;
    *(uint8_t*)0x7fff001fedd4 = 0xb2;
    *(uint8_t*)0x7fff001fedd3 = 0x6;
    *(uint8_t*)0x7fff001fedd2 = 0xf1;
    *(uint8_t*)0x7fff001fedd1 = 0x43;
    *(uint64_t*)0x7fff001fedd0 = v4208;

    // 0x14214d96e: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t311;
    *(uint8_t*)0x7fff001fee06 = t312;
    *(uint8_t*)0x7fff001fee05 = t313;
    *(uint8_t*)0x7fff001fee04 = t314;
    *(uint8_t*)0x7fff001fee03 = t315;
    *(uint8_t*)0x7fff001fee02 = t316;
    *(uint8_t*)0x7fff001fee01 = t317;
    *(uint64_t*)0x7fff001fee00 = v4284;

    // 0x14214d9ab: and r9d, 0x265dea
    *(bytes<0>*)<sym> = t318;

    // 0x14214d9b7: cmp rcx, rsi
    *(bytes<0>*)<sym> = t319;

    // 0x14214d9bd: or ebx, r9d
    *(bytes<0>*)<sym> = t320;

    // 0x14214d9c0: cmp rsi, rdx
    *(bytes<0>*)<sym> = t321;

    // 0x14214d9c3: adc eax, 0
    *(bytes<0>*)<sym> = t322;

    // 0x14214d9c6: sub eax, ebx
    *(bytes<0>*)<sym> = t323;

    // 0x14214d9c8: add eax, 0x2132ef5
    *(bytes<0>*)<sym> = t324;

    // 0x14214da87: mov qword ptr [rcx + rsi], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v4635;

    // 0x14214dacd: cmp rcx, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x14214dad5: cmp r15, rdx
    *(bytes<0>*)<sym> = v4724;

    // 0x14214dad8: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t311;
    *(uint8_t*)0x7fff001fee46 = t312;
    *(uint8_t*)0x7fff001fee45 = t313;
    *(uint8_t*)0x7fff001fee44 = t314;
    *(uint8_t*)0x7fff001fee43 = t315;
    *(uint8_t*)0x7fff001fee42 = t316;
    *(uint8_t*)0x7fff001fee41 = t317;
    *(uint64_t*)0x7fff001fee40 = v4284;

    // 0x14214dadf: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t325;
    *(uint8_t*)0x7fff001fee4e = t326;
    *(uint8_t*)0x7fff001fee4d = t327;
    *(uint8_t*)0x7fff001fee4c = t328;
    *(uint8_t*)0x7fff001fee4b = t329;
    *(uint8_t*)0x7fff001fee4a = t330;
    *(uint8_t*)0x7fff001fee49 = t331;
    *(uint64_t*)0x7fff001fee48 = v4551;

    // 0x14214db61: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t332;
    *(uint8_t*)0x7fff001fee76 = t333;
    *(uint8_t*)0x7fff001fee75 = t334;
    *(uint8_t*)0x7fff001fee74 = t335;
    *(uint8_t*)0x7fff001fee73 = t336;
    *(uint8_t*)0x7fff001fee72 = t337;
    *(uint8_t*)0x7fff001fee71 = t338;
    *(uint64_t*)0x7fff001fee70 = v4964;

    // 0x14214db82: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t339;
    *(uint8_t*)0x7fff001fee96 = t340;
    *(uint8_t*)0x7fff001fee95 = t341;
    *(uint8_t*)0x7fff001fee94 = t342;
    *(uint8_t*)0x7fff001fee93 = t343;
    *(uint8_t*)0x7fff001fee92 = t344;
    *(uint8_t*)0x7fff001fee91 = t345;
    *(uint64_t*)0x7fff001fee90 = v4995;

    // 0x14214dbe2: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v5095;

    // 0x14214dc21: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5164;

    // 0x14214dcab: mov qword ptr [r12 + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t346;
    *(uint8_t*)0x7fff001fef3e = t347;
    *(uint8_t*)0x7fff001fef3d = t348;
    *(uint8_t*)0x7fff001fef3c = t349;
    *(uint8_t*)0x7fff001fef3b = t350;
    *(uint8_t*)0x7fff001fef3a = t351;
    *(uint8_t*)0x7fff001fef39 = t352;
    *(uint64_t*)0x7fff001fef38 = v5280;

    // 0x14214dccf: mov qword ptr [r12 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t353;
    *(uint8_t*)0x7fff001fef46 = t354;
    *(uint8_t*)0x7fff001fef45 = t355;
    *(uint8_t*)0x7fff001fef44 = t356;
    *(uint8_t*)0x7fff001fef43 = t357;
    *(uint8_t*)0x7fff001fef42 = t358;
    *(uint8_t*)0x7fff001fef41 = t359;
    *(uint64_t*)0x7fff001fef40 = v5311;

    // 0x14214dd00: mov qword ptr [r12 + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t360;
    *(uint8_t*)0x7fff001fef96 = t361;
    *(uint8_t*)0x7fff001fef95 = t362;
    *(uint8_t*)0x7fff001fef94 = t363;
    *(uint8_t*)0x7fff001fef93 = t364;
    *(uint8_t*)0x7fff001fef92 = t365;
    *(uint8_t*)0x7fff001fef91 = t366;
    *(uint64_t*)0x7fff001fef90 = v5370;

    // 0x14214dd43: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t367;
    *(uint8_t*)0x7fff001fefb6 = t368;
    *(uint8_t*)0x7fff001fefb5 = t369;
    *(uint8_t*)0x7fff001fefb4 = t370;
    *(uint8_t*)0x7fff001fefb3 = t371;
    *(uint8_t*)0x7fff001fefb2 = t372;
    *(uint8_t*)0x7fff001fefb1 = t373;
    *(uint64_t*)0x7fff001fefb0 = v5469;

    // 0x14214dd71: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xd5;
    *(uint8_t*)0x7fff001fefde = 0xd8;
    *(uint8_t*)0x7fff001fefdd = 0xce;
    *(uint8_t*)0x7fff001fefdc = 0xa8;
    *(uint8_t*)0x7fff001fefdb = 0x3;
    *(uint8_t*)0x7fff001fefda = 0x9b;
    *(uint8_t*)0x7fff001fefd9 = 0xeb;
    *(uint64_t*)0x7fff001fefd8 = v5514;

    // 0x14214dd83: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xa7;
    *(uint8_t*)0x7fff001fefe6 = 0xc7;
    *(uint8_t*)0x7fff001fefe5 = 0xb3;
    *(uint8_t*)0x7fff001fefe4 = 0xd1;
    *(uint8_t*)0x7fff001fefe3 = 0x61;
    *(uint8_t*)0x7fff001fefe2 = 0xe4;
    *(uint8_t*)0x7fff001fefe1 = 0xc0;
    *(uint64_t*)0x7fff001fefe0 = v5533;

    // 0x14214dd9f: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t374;
    *(uint8_t*)0x7fff001fefee = t375;
    *(uint8_t*)0x7fff001fefed = t376;
    *(uint8_t*)0x7fff001fefec = t377;
    *(uint8_t*)0x7fff001fefeb = t378;
    *(uint8_t*)0x7fff001fefea = t379;
    *(uint8_t*)0x7fff001fefe9 = t380;
    *(uint64_t*)0x7fff001fefe8 = v5556;

    // 0x140485ffa: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x5f;
    *(uint64_t*)0x7fff001fee38 = 0x140485fff;

    // 0x140486007: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x60;
    *(uint64_t*)0x7fff001feff8 = 0x14048600b;

    // 0x1a26: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
