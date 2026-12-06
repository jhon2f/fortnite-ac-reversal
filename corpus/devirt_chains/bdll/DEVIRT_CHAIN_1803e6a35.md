# Devirtualized pseudocode — chain bdll_1803e6a35

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e6a35` |
| seed | `0xab4229f0368e4186` |
| insns_emulated | `741` |
| expected_insns | `647` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 656 |
| raw mem_writes | 946 |
| stmts after lifting | 1602 |
| constant-only writes before fold | 923 |
| constant-only writes after fold  | 923 |
| byte-stores coalesced | 85 |
| stmts killed by DCE | 356 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0xa659bbe17504307c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v3046 - v3044)
    t2 = (v3090 + v2977)
    t3 = (v3094 + v3129)
    t4 = (v3246 ^ v3244)
    t5 = (v3250 * v3244)
    t6 = (v3261 >> 0x3c)
    t7 = (v3270 >> 0x20)
    t8 = (v3272 >> (zext<64>(extract<7:0>(v3263)) & 0x3f))
    t9 = (v3288 ^ v3286)
   t10 = (v3290 * v3286)
   t11 = (v3301 >> 0x3c)
   t12 = (v3310 >> 0x20)
   t13 = (v3312 >> (zext<64>(extract<7:0>(v3303)) & 0x3f))
   t14 = (v3279 ^ v3257)
   t15 = (v3326 * v3244)
   t16 = (v3319 ^ v3297)
   t17 = (v3337 * v3286)
   t18 = (v3333 ^ v3344)
   t19 = (v3355 + v3348)
   t20 = (v3367 ^ v3365)
   t21 = (v3369 * v3365)
   t22 = (v3380 >> 0x3c)
   t23 = (v3389 >> 0x20)
   t24 = (v3391 >> (zext<64>(extract<7:0>(v3382)) & 0x3f))
   t25 = (v3398 ^ v3376)
   t26 = (v3405 * v3365)
   t27 = (v3412 ^ v3344)
   t28 = (v3423 ^ v3416)
   t29 = (v3434 ^ v3432)
   t30 = (v3447 * v3432)
   t31 = (v3458 >> 0x3c)
   t32 = (v3467 >> 0x20)
   t33 = (v3469 >> (zext<64>(extract<7:0>(v3460)) & 0x3f))
   t34 = (v3476 ^ v3454)
   t35 = (v3483 * v3432)
   t36 = (v3490 ^ v3344)
   t37 = (v3501 ^ v3494)
   t38 = (v3503 | v3425)
   t39 = concat(0x0, ((v3522 == 1) ? 0x1 : 0x0))
   t40 = (v3528 ^ v3526)
   t41 = (v3530 * v3526)
   t42 = (v3541 >> 0x3c)
   t43 = (v3550 >> 0x20)
   t44 = (v3552 >> (zext<64>(extract<7:0>(v3543)) & 0x3f))
   t45 = (v3559 ^ v3537)
   t46 = (v3566 * v3526)
   t47 = (v3573 ^ v3344)
   t48 = concat(0x0, ((v3592 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3598)
   t50 = (v3630 * v3042)
   t51 = (v3638 + v3642)
   t52 = (v3665 ^ v3663)
   t53 = (v3667 * v3663)
   t54 = (v3678 >> 0x3c)
   t55 = (v3687 >> 0x20)
   t56 = (v3689 >> (zext<64>(extract<7:0>(v3680)) & 0x3f))
   t57 = (v3705 ^ v3703)
   t58 = (v3707 * v3703)
   t59 = (v3718 >> 0x3c)
   t60 = (v3727 >> 0x20)
   t61 = (v3729 >> (zext<64>(extract<7:0>(v3720)) & 0x3f))
   t62 = (v3696 ^ v3674)
   t63 = (v3743 * v3663)
   t64 = (v3736 ^ v3714)
   t65 = (v3754 * v3703)
   t66 = (v3761 ^ v3750)
   t67 = (v3772 ^ v3765)
   t68 = (v3783 ^ v3781)
   t69 = (v3785 * v3781)
   t70 = (v3796 >> 0x3c)
   t71 = (v3805 >> 0x20)
   t72 = (v3807 >> (zext<64>(extract<7:0>(v3798)) & 0x3f))
   t73 = (v3814 ^ v3792)
   t74 = (v3821 * v3781)
   t75 = (v3828 ^ v3750)
   t76 = (v3839 ^ v3832)
   t77 = (v3357 * v3606)
   t78 = (v3872 - v3848)
   t79 = (v3841 | v3774)
   t80 = concat(extract<63:8>(v3774), ((v3891 == 1) ? 0x1 : 0x0))
   t81 = (v3897 ^ v3895)
   t82 = (v3899 * v3895)
   t83 = (v3910 >> 0x3c)
   t84 = (v3919 >> 0x20)
   t85 = (v3921 >> (zext<64>(extract<7:0>(v3912)) & 0x3f))
   t86 = (v3928 ^ v3906)
   t87 = (v3935 * v3895)
   t88 = (v3942 ^ v3750)
   t89 = concat(0x0, ((v3975 == 1) ? 0x1 : 0x0))
   t90 = (v3655 ^ v3981)
   t91 = (v3983 * v3981)
   t92 = (v3994 >> 0x3c)
   t93 = (v4003 >> 0x20)
   t94 = (v4005 >> (zext<64>(extract<7:0>(v3996)) & 0x3f))
   t95 = (v4012 ^ v3990)
   t96 = (v4039 * v3981)
   t97 = (v4046 ^ v3750)
   t98 = (v4076 - v4068)
   t99 = (v4086 + v4078)
  t100 = (v4128 - v4100)
  t101 = (v4177 - v4175)
  t102 = (v4243 - v4191)
  t103 = (v4574 - v4100)
  t104 = (v4613 + v4605)
  t105 = (v4100 + v4625)
  t106 = (v4670 + v4662)
  t107 = (v4716 & v4718)
  t108 = (v4720 + v4720)
  t109 = (v4718 + v4735)
  t110 = (v4737 - v4727)
  t111 = (v4739 & v4749)
  t112 = (v4758 >> 0x26)
  t113 = (v4767 >> 0x25)
  t114 = zext<?>(v4776)
  t115 = zext<?>(v4792)
  t116 = (v4741 & v4749)
  t117 = zext<?>(v4816)
  t118 = zext<?>(v4861)
  t119 = (v4862 << 0x26)
  t120 = (v4870 | v4801)
  t121 = (v4836 - v4877)
  t122 = zext<?>(v5058)
  t123 = zext<?>(v5061)
  t124 = zext<?>(v5069)
  t125 = zext<?>(v5078)
  t126 = zext<?>(v5083)
  t127 = zext<?>(v5091)
  t128 = zext<?>(v5100)
  t129 = zext<?>(v5103)
  t130 = zext<?>(v5112)
  t131 = (v5120 >> 0x16)
  t132 = (v5129 >> 0x15)
  t133 = zext<?>(v5138)
  t134 = concat(0x0, ((v5155 == 1) ? 0x1 : 0x0))
  t135 = concat(0x0, (((~(v5172) & ~(v5176)) == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v5180)
  t137 = zext<?>(v5191)
  t138 = zext<?>(v5198)
  t139 = zext<?>(v5206)
  t140 = zext<?>(v5215)
  t141 = zext<?>(v5224)
  t142 = (v5216 << 0x16)
  t143 = (v5113 | v5232)
  t144 = (v5246 >> 0x2c)
  t145 = (v4718 >> 0x2b)
  t146 = zext<?>(v5262)
  t147 = concat(0x0, ((v5282 == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v5286)
  t149 = concat(0x0, ((v5303 == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v5311)
  t151 = concat(0x0, (((~(v5328) & ~(v5332)) == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v5374)
  t153 = zext<?>(v5382)
  t154 = concat(0x0, ((v5403 == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v5407)
  t156 = zext<?>(v5415)
  t157 = zext<?>(v5423)
  t158 = zext<?>(v5432)
  t159 = zext<?>(v5441)
  t160 = (v5450 & v5239)
  t161 = zext<?>(v5459)
  t162 = (v5460 << 0x2c)
  t163 = (v5485 + v5468)
  t164 = (v5619 * v5621)
  t165 = (v5635 + v5627)
  t166 = (v5760 + v4050)
  t167 = (v5825 * v5827)
  t168 = (v5833 * v5827)
  t169 = (v5839 + v5835)
  t170 = (v5861 + v5853)
  t171 = (v5883 + v5875)
  t172 = (v5905 + v5897)
  t173 = (v5927 + v5919)
  t174 = (v5829 + v2807)
  t175 = (v5989 + v5981)
  t176 = (v5991 + v4697)
  t177 = (v6155 * v6153)
  t178 = (v6161 >> 0x20)
  t179 = (v6170 >> 0x3c)
  t180 = (v6163 >> (zext<64>(extract<7:0>(v6172)) & 0x3f))
  t181 = (v6179 ^ v6157)
  t182 = (v6186 * v6153)
  t183 = (v6193 ^ v6041)
  t184 = (v6204 * v6197)
  t185 = (v6210 ^ v6206)
  t186 = (v6219 * v6197)
  t187 = (v6225 ^ v6221)
  t188 = (v6234 * v6197)
  t189 = (v6240 ^ v6236)
  t190 = extract<63:56>(v2059)
  t191 = extract<55:48>(v2059)
  t192 = extract<47:40>(v2059)
  t193 = extract<39:32>(v2059)
  t194 = extract<31:24>(v2059)
  t195 = extract<23:16>(v2059)
  t196 = extract<15:8>(v2059)
  t197 = extract<63:56>(v2050)
  t198 = extract<55:48>(v2050)
  t199 = extract<47:40>(v2050)
  t200 = extract<39:32>(v2050)
  t201 = extract<31:24>(v2050)
  t202 = extract<23:16>(v2050)
  t203 = extract<15:8>(v2050)
  t204 = extract<63:56>(v2056)
  t205 = extract<55:48>(v2056)
  t206 = extract<47:40>(v2056)
  t207 = extract<39:32>(v2056)
  t208 = extract<31:24>(v2056)
  t209 = extract<23:16>(v2056)
  t210 = extract<15:8>(v2056)
  t211 = extract<63:56>(v2048)
  t212 = extract<55:48>(v2048)
  t213 = extract<47:40>(v2048)
  t214 = extract<39:32>(v2048)
  t215 = extract<31:24>(v2048)
  t216 = extract<23:16>(v2048)
  t217 = extract<15:8>(v2048)
  t218 = extract<63:56>(v2049)
  t219 = extract<55:48>(v2049)
  t220 = extract<47:40>(v2049)
  t221 = extract<39:32>(v2049)
  t222 = extract<31:24>(v2049)
  t223 = extract<23:16>(v2049)
  t224 = extract<15:8>(v2049)
  t225 = extract<63:56>(v2055)
  t226 = extract<55:48>(v2055)
  t227 = extract<47:40>(v2055)
  t228 = extract<39:32>(v2055)
  t229 = extract<31:24>(v2055)
  t230 = extract<23:16>(v2055)
  t231 = extract<15:8>(v2055)
  t232 = extract<63:56>(v2054)
  t233 = extract<55:48>(v2054)
  t234 = extract<47:40>(v2054)
  t235 = extract<39:32>(v2054)
  t236 = extract<31:24>(v2054)
  t237 = extract<23:16>(v2054)
  t238 = extract<15:8>(v2054)
  t239 = extract<63:56>(v2051)
  t240 = extract<55:48>(v2051)
  t241 = extract<47:40>(v2051)
  t242 = extract<39:32>(v2051)
  t243 = extract<31:24>(v2051)
  t244 = extract<23:16>(v2051)
  t245 = extract<15:8>(v2051)
  t246 = extract<63:56>(v2247)
  t247 = extract<55:48>(v2247)
  t248 = extract<47:40>(v2247)
  t249 = extract<39:32>(v2247)
  t250 = extract<31:24>(v2247)
  t251 = extract<23:16>(v2247)
  t252 = extract<15:8>(v2247)
  t253 = extract<63:56>(v2058)
  t254 = extract<55:48>(v2058)
  t255 = extract<47:40>(v2058)
  t256 = extract<39:32>(v2058)
  t257 = extract<31:24>(v2058)
  t258 = extract<23:16>(v2058)
  t259 = extract<15:8>(v2058)
  t260 = extract<63:56>(v2053)
  t261 = extract<55:48>(v2053)
  t262 = extract<47:40>(v2053)
  t263 = extract<39:32>(v2053)
  t264 = extract<31:24>(v2053)
  t265 = extract<23:16>(v2053)
  t266 = extract<15:8>(v2053)
  t267 = extract<63:56>(v2057)
  t268 = extract<55:48>(v2057)
  t269 = extract<47:40>(v2057)
  t270 = extract<39:32>(v2057)
  t271 = extract<31:24>(v2057)
  t272 = extract<23:16>(v2057)
  t273 = extract<15:8>(v2057)
  t274 = extract<63:56>(v3042)
  t275 = extract<55:48>(v3042)
  t276 = extract<47:40>(v3042)
  t277 = extract<39:32>(v3042)
  t278 = extract<31:24>(v3042)
  t279 = extract<23:16>(v3042)
  t280 = extract<15:8>(v3042)
  t281 = extract<63:56>(v3248)
  t282 = extract<55:48>(v3248)
  t283 = extract<47:40>(v3248)
  t284 = extract<39:32>(v3248)
  t285 = extract<31:24>(v3248)
  t286 = extract<23:16>(v3248)
  t287 = extract<15:8>(v3248)
  t288 = (v3577 - v3584)
  t289 = (extract<31:0>(v3596) & extract<31:0>(v3524))
  t290 = extract<63:56>(v3599)
  t291 = extract<55:48>(v3599)
  t292 = extract<47:40>(v3599)
  t293 = extract<39:32>(v3599)
  t294 = extract<31:24>(v3598)
  t295 = extract<23:16>(v3598)
  t296 = extract<15:8>(v3598)
  t297 = extract<63:56>(v3642)
  t298 = extract<55:48>(v3642)
  t299 = extract<47:40>(v3642)
  t300 = extract<39:32>(v3642)
  t301 = extract<31:24>(v3642)
  t302 = extract<23:16>(v3642)
  t303 = extract<15:8>(v3642)
  t304 = (v3953 - v3960)
  t305 = extract<63:56>(v4050)
  t306 = extract<55:48>(v4050)
  t307 = extract<47:40>(v4050)
  t308 = extract<39:32>(v4050)
  t309 = extract<31:24>(v4050)
  t310 = extract<23:16>(v4050)
  t311 = extract<15:8>(v4050)
  t312 = extract<63:56>(v4697)
  t313 = extract<55:48>(v4697)
  t314 = extract<47:40>(v4697)
  t315 = extract<39:32>(v4697)
  t316 = extract<31:24>(v4697)
  t317 = extract<23:16>(v4697)
  t318 = extract<15:8>(v4697)
  t319 = (extract<31:0>(v4769) & 0x39f0249)
  t320 = (v4751 - v4735)
  t321 = (extract<31:0>(v4760) + zext<?>(v4786))
  t322 = (v4751 - v4801)
  t323 = (v4792 - (v4776 + zext<?>(v4810)))
  t324 = extract<63:56>(v4842)
  t325 = extract<55:48>(v4842)
  t326 = extract<47:40>(v4842)
  t327 = extract<39:32>(v4842)
  t328 = extract<31:24>(v4842)
  t329 = extract<23:16>(v4842)
  t330 = extract<15:8>(v4842)
  t331 = (v4816 + 0x3cf8124)
  t332 = extract<31:0>(v4718)
  t333 = (v5058 & 0x18626a)
  t334 = (v5061 + v5061)
  t335 = extract<31:0>((v4718 + v5056))
  t336 = (v5078 & 0x3fffff)
  t337 = -(v5069)
  t338 = extract<31:0>((v4718 + v5092))
  t339 = (v5100 + 0x18626a)
  t340 = (v5103 & 0x3fffff)
  t341 = (extract<31:0>(v5131) & 0x2fb314)
  t342 = (v5083 - 0x18626a)
  t343 = (v5112 - v5083)
  t344 = (extract<31:0>(v5122) + extract<31:0>(v5161))
  t345 = extract<31:0>((v5181 + v5189))
  t346 = (v5191 & 0x3fffff)
  t347 = (v5191 - v5138)
  t348 = (v5206 - extract<31:0>(v5178))
  t349 = (0x3fffff & v5215)
  t350 = (extract<31:0>(v5255) & 0xeee79)
  t351 = (v5180 & 0x3fffff)
  t352 = (extract<31:0>(v5284) & extract<31:0>(v5161))
  t353 = (v5198 - 0x37d98a)
  t354 = (extract<31:0>(v5309) | v5286)
  t355 = (v5224 - v5198)
  t356 = extract<63:56>(v5346)
  t357 = extract<55:48>(v5346)
  t358 = extract<47:40>(v5346)
  t359 = extract<39:32>(v5346)
  t360 = extract<31:24>(v5346)
  t361 = extract<23:16>(v5346)
  t362 = extract<15:8>(v5346)
  t363 = extract<63:56>(v4965)
  t364 = extract<55:48>(v4965)
  t365 = extract<47:40>(v4965)
  t366 = extract<39:32>(v4965)
  t367 = extract<31:24>(v4965)
  t368 = extract<23:16>(v4965)
  t369 = extract<15:8>(v4965)
  t370 = (v5138 | extract<31:0>(v5178))
  t371 = -(v5374)
  t372 = (v5382 & 0x3fffff)
  t373 = (extract<31:0>(v5405) & extract<31:0>(v5178))
  t374 = (v5407 | extract<31:0>(v5372))
  t375 = (v5415 + v5262)
  t376 = (v5311 + extract<31:0>(v5248))
  t377 = (v5432 - v5423)
  t378 = (v5441 + 0x7773c)
  t379 = extract<63:56>(v6035)
  t380 = extract<55:48>(v6035)
  t381 = extract<47:40>(v6035)
  t382 = extract<39:32>(v6035)
  t383 = extract<31:24>(v6035)
  t384 = extract<23:16>(v6035)
  t385 = extract<15:8>(v6035)
  t386 = extract<63:56>(v6069)
  t387 = extract<55:48>(v6069)
  t388 = extract<47:40>(v6069)
  t389 = extract<39:32>(v6069)
  t390 = extract<31:24>(v6069)
  t391 = extract<23:16>(v6069)
  t392 = extract<15:8>(v6069)
  t393 = (v6227 & v6212)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18104e2c6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180538f5f: mov rbp, rsp
    rbp = v2783;

    // 0x180538f69: mov r13, r12
    r13 = v2673;

    // 0x180538f6c: mov r14, qword ptr [r12 + 0x50]
    r14 = v2234;

    // 0x180538f71: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x180538fa4: mov rcx, rax
    rcx = v2841;

    // 0x180538fbe: add rdx, rdi
    rdx = v2873;

    // 0x180538fd2: mov rcx, rax
    rcx = v2841;

    // 0x180538fec: add r8, rdi
    r8 = v2933;

    // 0x180539013: mov rcx, rax
    rcx = v2979;

    // 0x180539048: mov r15, qword ptr [r12 + 0xb8]
    r15 = v2054;

    // 0x180539057: mov rbx, r15
    rbx = v3042;

    // 0x18053905e: sub rbx, r11
    rbx = t1;

    // 0x180539075: imul r8, rbx
    r8 = v3059;

    // 0x180539079: add r8, r9
    r8 = t2;

    // 0x18053907c: sub r11, rcx
    r11 = v3044;

    // 0x18053908c: add r8, r11
    r8 = t3;

    // 0x1805390ab: sub rax, rcx
    rax = v2979;

    // 0x1805390b1: add rdx, rcx
    rdx = v3187;

    // 0x1805390b4: sub rax, r8
    rax = v3179;

    // 0x1805390b7: add rdx, r8
    rdx = v3195;

    // 0x1805390be: add rdx, rax
    rdx = v3211;

    // 0x1805390c8: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1805390d7: mov r11, rcx
    r11 = v3242;

    // 0x1805390da: mov rdx, rcx
    rdx = v3242;

    // 0x1805390dd: xor r11, rax
    r11 = t4;

    // 0x1805390e0: imul r11, rax
    r11 = t5;

    // 0x1805390e4: mov rcx, r11
    rcx = v3257;

    // 0x1805390e7: shr rcx, 0x3c
    rcx = t6;

    // 0x1805390eb: mov r9, r11
    r9 = v3257;

    // 0x1805390ee: shr r9, 0x20
    r9 = t7;

    // 0x1805390f2: shr r9, cl
    r9 = t8;

    // 0x1805390ff: mov r14, rdx
    r14 = v3248;

    // 0x180539102: xor r14, rbx
    r14 = t9;

    // 0x180539105: imul r14, rbx
    r14 = t10;

    // 0x180539109: mov rcx, r14
    rcx = v3297;

    // 0x18053910c: shr rcx, 0x3c
    rcx = t11;

    // 0x180539110: mov r8, r14
    r8 = v3297;

    // 0x180539113: shr r8, 0x20
    r8 = t12;

    // 0x180539117: shr r8, cl
    r8 = t13;

    // 0x18053911a: xor r9, r11
    r9 = t14;

    // 0x18053911d: imul r9, rax
    r9 = t15;

    // 0x180539121: xor r8, r14
    r8 = t16;

    // 0x180539124: imul r8, rbx
    r8 = t17;

    // 0x180539128: xor r9, r8
    r9 = t18;

    // 0x180539135: add rax, r9
    rax = t19;

    // 0x180539142: mov r11, rdx
    r11 = v3248;

    // 0x180539145: xor r11, r9
    r11 = t20;

    // 0x180539148: imul r11, r9
    r11 = t21;

    // 0x18053914c: mov rcx, r11
    rcx = v3376;

    // 0x18053914f: shr rcx, 0x3c
    rcx = t22;

    // 0x180539153: mov rbx, r11
    rbx = v3376;

    // 0x180539156: shr rbx, 0x20
    rbx = t23;

    // 0x18053915a: shr rbx, cl
    rbx = t24;

    // 0x18053915d: xor rbx, r11
    rbx = t25;

    // 0x180539160: imul rbx, r9
    rbx = t26;

    // 0x180539164: xor rbx, r8
    rbx = t27;

    // 0x180539171: xor r9, rbx
    r9 = t28;

    // 0x18053917e: mov rbx, rdx
    rbx = v3248;

    // 0x180539185: xor rbx, r11
    rbx = t29;

    // 0x180539188: imul rbx, r11
    rbx = t30;

    // 0x18053918c: mov rcx, rbx
    rcx = v3454;

    // 0x18053918f: shr rcx, 0x3c
    rcx = t31;

    // 0x180539193: mov r14, rbx
    r14 = v3454;

    // 0x180539196: shr r14, 0x20
    r14 = t32;

    // 0x18053919a: shr r14, cl
    r14 = t33;

    // 0x18053919d: xor r14, rbx
    r14 = t34;

    // 0x1805391a0: imul r14, r11
    r14 = t35;

    // 0x1805391a4: xor r14, r8
    r14 = t36;

    // 0x1805391b1: xor rcx, r14
    rcx = t37;

    // 0x1805391b6: or rcx, r9
    rcx = t38;

    // 0x1805391b9: sete bl
    rbx = t39;

    // 0x1805391c6: mov r11, rdx
    r11 = v3248;

    // 0x1805391c9: xor r11, r9
    r11 = t40;

    // 0x1805391cc: imul r11, r9
    r11 = t41;

    // 0x1805391d0: mov rcx, r11
    rcx = v3537;

    // 0x1805391d3: shr rcx, 0x3c
    rcx = t42;

    // 0x1805391d7: mov r14, r11
    r14 = v3537;

    // 0x1805391da: shr r14, 0x20
    r14 = t43;

    // 0x1805391de: shr r14, cl
    r14 = t44;

    // 0x1805391e1: xor r14, r11
    r14 = t45;

    // 0x1805391e4: imul r14, r9
    r14 = t46;

    // 0x1805391e8: xor r14, r8
    r14 = t47;

    // 0x1805391fd: sete cl
    rcx = t48;

    // 0x180539200: and ecx, ebx
    rcx = t49;

    // 0x180539202: mov rdx, rcx
    rdx = v3599;

    // 0x180539226: imul r9, r15
    r9 = t50;

    // 0x18053922a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180539239: add r9, rcx
    r9 = t51;

    // 0x180539246: mov r11, r9
    r11 = v3655;

    // 0x180539249: xor r11, r8
    r11 = t52;

    // 0x18053924c: imul r11, r8
    r11 = t53;

    // 0x180539250: mov rcx, r11
    rcx = v3674;

    // 0x180539253: shr rcx, 0x3c
    rcx = t54;

    // 0x180539257: mov rbx, r11
    rbx = v3674;

    // 0x18053925a: shr rbx, 0x20
    rbx = t55;

    // 0x18053925e: shr rbx, cl
    rbx = t56;

    // 0x18053926b: mov r15, r9
    r15 = v3655;

    // 0x18053926e: xor r15, r14
    r15 = t57;

    // 0x180539271: imul r15, r14
    r15 = t58;

    // 0x180539275: mov rcx, r15
    rcx = v3714;

    // 0x180539278: shr rcx, 0x3c
    rcx = t59;

    // 0x18053927c: mov r12, r15
    r12 = v3714;

    // 0x18053927f: shr r12, 0x20
    r12 = t60;

    // 0x180539283: shr r12, cl
    r12 = t61;

    // 0x180539286: xor rbx, r11
    rbx = t62;

    // 0x180539289: imul rbx, r8
    rbx = t63;

    // 0x18053928d: xor r12, r15
    r12 = t64;

    // 0x180539290: imul r12, r14
    r12 = t65;

    // 0x180539294: xor r12, rbx
    r12 = t66;

    // 0x1805392a1: xor r11, r12
    r11 = t67;

    // 0x1805392ae: mov r14, r9
    r14 = v3655;

    // 0x1805392b1: xor r14, r8
    r14 = t68;

    // 0x1805392b4: imul r14, r8
    r14 = t69;

    // 0x1805392b8: mov rcx, r14
    rcx = v3792;

    // 0x1805392bb: shr rcx, 0x3c
    rcx = t70;

    // 0x1805392bf: mov r15, r14
    r15 = v3792;

    // 0x1805392c2: shr r15, 0x20
    r15 = t71;

    // 0x1805392c6: shr r15, cl
    r15 = t72;

    // 0x1805392c9: xor r15, r14
    r15 = t73;

    // 0x1805392cc: imul r15, r8
    r15 = t74;

    // 0x1805392d0: xor r15, rbx
    r15 = t75;

    // 0x1805392dd: xor rcx, r15
    rcx = t76;

    // 0x1805392e0: imul rax, rdx
    rax = t77;

    // 0x1805392f7: sub r8, rax
    r8 = t78;

    // 0x1805392fe: or rcx, r11
    rcx = t79;

    // 0x180539301: sete r11b
    r11 = t80;

    // 0x18053930f: mov r15, r9
    r15 = v3655;

    // 0x180539312: xor r15, r14
    r15 = t81;

    // 0x180539315: imul r15, r14
    r15 = t82;

    // 0x180539319: mov rcx, r15
    rcx = v3906;

    // 0x18053931c: shr rcx, 0x3c
    rcx = t83;

    // 0x180539320: mov r12, r15
    r12 = v3906;

    // 0x180539323: shr r12, 0x20
    r12 = t84;

    // 0x180539327: shr r12, cl
    r12 = t85;

    // 0x18053932a: xor r12, r15
    r12 = t86;

    // 0x18053932d: imul r12, r14
    r12 = t87;

    // 0x180539334: xor r12, rbx
    r12 = t88;

    // 0x180539346: sete dl
    rdx = t89;

    // 0x180539349: mov r14, rdx
    r14 = v3977;

    // 0x180539356: xor r9, r11
    r9 = t90;

    // 0x180539359: imul r9, r11
    r9 = t91;

    // 0x18053935d: mov rcx, r9
    rcx = v3990;

    // 0x180539360: shr rcx, 0x3c
    rcx = t92;

    // 0x180539364: mov rdx, r9
    rdx = v3990;

    // 0x180539367: shr rdx, 0x20
    rdx = t93;

    // 0x18053936b: shr rdx, cl
    rdx = t94;

    // 0x180539379: xor rdx, r9
    rdx = t95;

    // 0x18053937c: imul rdx, r11
    rdx = t96;

    // 0x180539380: xor rdx, rbx
    rdx = t97;

    // 0x18053938a: add r8, rax
    r8 = v3848;

    // 0x18053938d: mov rcx, rdx
    rcx = v4050;

    // 0x180539390: sub rcx, r8
    rcx = t98;

    // 0x18053939d: add rax, rcx
    rax = t99;

    // 0x1805393a4: add rax, r8
    rax = v4068;

    // 0x1805393a7: mov r15, qword ptr [rbp - 0x10]
    r15 = v3166;

    // 0x1805393c0: sub rdx, rax
    rdx = t100;

    // 0x1805393da: lea rdi, [rax + rdx]
    rdi = v4100;

    // 0x1805393e8: sub rsi, rdi
    rsi = t101;

    // 0x1805393ef: add rdi, rsi
    rdi = v4175;

    // 0x1805393f2: mov r10, qword ptr [r13 + 0x170]
    r10 = v2411;

    // 0x1805393f9: mov r12, r13
    r12 = v2805;

    // 0x180539406: mov r11, r10
    r11 = v4199;

    // 0x180539409: xor r11, r9
    r11 = v4203;

    // 0x180539410: mov rcx, r11
    rcx = v4214;

    // 0x180539417: mov r13, r11
    r13 = v4214;

    // 0x18053941e: shr r13, cl
    r13 = v4229;

    // 0x18053942b: sub rbx, rdi
    rbx = t102;

    // 0x18053943f: mov r11, r10
    r11 = v4199;

    // 0x180539442: xor r11, r9
    r11 = v4264;

    // 0x180539449: mov rcx, r11
    rcx = v4275;

    // 0x180539450: mov rdi, r11
    rdi = v4275;

    // 0x18053946e: mov r11, r10
    r11 = v4199;

    // 0x180539471: xor r11, r9
    r11 = v4322;

    // 0x180539478: mov rcx, r11
    rcx = v4333;

    // 0x18053947f: mov r14, r11
    r14 = v4333;

    // 0x1805394b5: mov r14, r8
    r14 = v4398;

    // 0x1805394d7: mov r9, r10
    r9 = v4199;

    // 0x1805394da: xor r9, r8
    r9 = v4433;

    // 0x1805394e1: mov rcx, r9
    rcx = v4455;

    // 0x1805394e8: mov r11, r9
    r11 = v4455;

    // 0x180539524: xor r10, rdi
    r10 = v4525;

    // 0x18053952b: mov rcx, r10
    rcx = v4534;

    // 0x180539532: mov r9, r10
    r9 = v4534;

    // 0x180539546: sub r9, rax
    r9 = t103;

    // 0x180539549: sub r9, rdx
    r9 = v4581;

    // 0x18053954c: sub r9, rsi
    r9 = v4589;

    // 0x18053954f: sub r9, rbx
    r9 = v4597;

    // 0x18053955c: add rcx, r9
    rcx = t104;

    // 0x18053955f: mov r15, r12
    r15 = v4201;

    // 0x180539562: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x18053956d: add rax, rdi
    rax = t105;

    // 0x180539570: add rax, rdx
    rax = v4638;

    // 0x180539573: add rax, rsi
    rax = v4646;

    // 0x180539576: add rax, rbx
    rax = v4654;

    // 0x180539583: add rdx, rax
    rdx = t106;

    // 0x180539586: mov r10, r8
    r10 = v4518;

    // 0x180539591: add rdx, rcx
    rdx = v4672;

    // 0x1805395a2: mov r12, qword ptr [rbp - 0x48]
    r12 = v3248;

    // 0x1805395a6: and rax, r12
    rax = t107;

    // 0x1805395a9: add rax, rax
    rax = t108;

    // 0x1805395b6: lea rcx, [r12 + rdx]
    rcx = t109;

    // 0x1805395ba: mov rsi, rcx
    rsi = v4737;

    // 0x1805395bd: sub rcx, rax
    rcx = t110;

    // 0x1805395ca: and rsi, rdi
    rsi = t111;

    // 0x1805395cd: mov rax, r12
    rax = v4718;

    // 0x1805395d0: shr rax, 0x26
    rax = t112;

    // 0x1805395d4: mov r8, r12
    r8 = v4718;

    // 0x1805395d7: shr r8, 0x25
    r8 = t113;

    // 0x1805395db: and r8d, 0x39f0249
    r8 = t114;

    // 0x1805395e5: adc eax, 0
    rax = t115;

    // 0x1805395e8: and rcx, rdi
    rcx = t116;

    // 0x1805395ee: sbb eax, r8d
    rax = t117;

    // 0x1805395f5: mov rdi, qword ptr [r15 + 0x38]
    rdi = v2050;

    // 0x1805395f9: mov rbx, qword ptr [r15 + 0x78]
    rbx = v2048;

    // 0x1805395fd: mov r11, qword ptr [r15 + 0x80]
    r11 = v2049;

    // 0x180539604: mov rsi, qword ptr [r15 + 0xf0]
    rsi = v2247;

    // 0x180539619: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2881;

    // 0x180539621: add eax, 0x3cf8124
    rax = t118;

    // 0x180539626: shl rax, 0x26
    rax = t119;

    // 0x18053962a: or rax, rcx
    rax = t120;

    // 0x18053962d: sub rdi, rax
    rdi = t121;

    // 0x180539630: mov rcx, r10
    rcx = v4680;

    // 0x180539633: or rcx, r14
    rcx = v4404;

    // 0x18053963a: mov r10, qword ptr [rbp - 0x28]
    r10 = v4162;

    // 0x18053963e: mov r8, r10
    r8 = v4912;

    // 0x180539641: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4138;

    // 0x180539645: or r8, rsi
    r8 = v4916;

    // 0x180539648: or r8, rcx
    r8 = v4894;

    // 0x18053964b: mov r14, qword ptr [rbp - 0x38]
    r14 = v4021;

    // 0x18053964f: or r8, r14
    r8 = v4932;

    // 0x180539656: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3854;

    // 0x18053965a: or r8, rcx
    r8 = v4952;

    // 0x180539661: add r8, rax
    r8 = v4877;

    // 0x180539664: sub rbx, rdx
    rbx = v4838;

    // 0x180539667: mov rax, r14
    rax = v4932;

    // 0x18053966a: or rax, rsi
    rax = v4916;

    // 0x180539671: or rax, rcx
    rax = v4952;

    // 0x18053967c: add rbx, rdx
    rbx = v4859;

    // 0x18053967f: mov rax, qword ptr [rbp - 0x20]
    rax = v3042;

    // 0x180539683: sub rax, rbx
    rax = v5031;

    // 0x180539693: mov eax, r12d
    rax = t122;

    // 0x180539696: and eax, ecx
    rax = t123;

    // 0x180539698: add eax, eax
    rax = t124;

    // 0x18053969a: lea r15d, [r12 + rcx]
    r15 = t125;

    // 0x1805396a4: and r15d, r9d
    r15 = t126;

    // 0x1805396a7: neg eax
    rax = t127;

    // 0x1805396a9: lea edi, [r12 + rax]
    rdi = t128;

    // 0x1805396ad: add edi, 0x18626a
    rdi = t129;

    // 0x1805396b3: and edi, r9d
    rdi = t130;

    // 0x1805396b6: mov rax, r12
    rax = v4718;

    // 0x1805396b9: shr rax, 0x16
    rax = t131;

    // 0x1805396bd: mov r10, r12
    r10 = v4718;

    // 0x1805396c0: shr r10, 0x15
    r10 = t132;

    // 0x1805396c4: and r10d, 0x2fb314
    r10 = t133;

    // 0x1805396d1: setb r14b
    r14 = t134;

    // 0x1805396da: seta sil
    rsi = t135;

    // 0x1805396de: add eax, r14d
    rax = t136;

    // 0x1805396e6: lea r15d, [rax + rcx]
    r15 = t137;

    // 0x1805396f0: mov edx, r15d
    rdx = t137;

    // 0x1805396f3: and edx, r9d
    rdx = t138;

    // 0x1805396f6: sub r15d, r10d
    r15 = t139;

    // 0x1805396f9: sub r15d, esi
    r15 = t140;

    // 0x1805396fc: and r9d, r15d
    r9 = t141;

    // 0x1805396ff: shl r15, 0x16
    r15 = t142;

    // 0x180539703: or rdi, r15
    rdi = t143;

    // 0x180539706: mov r15, r12
    r15 = v4718;

    // 0x180539709: shr r15, 0x2c
    r15 = t144;

    // 0x18053970d: shr r12, 0x2b
    r12 = t145;

    // 0x180539711: and r12d, 0xeee79
    r12 = t146;

    // 0x18053971f: sete cl
    rcx = t147;

    // 0x180539722: and ecx, r14d
    rcx = t148;

    // 0x18053972a: setb al
    rax = t149;

    // 0x18053972d: or eax, ecx
    rax = t150;

    // 0x18053973e: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2941;

    // 0x180539753: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3223;

    // 0x18053975e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4697;

    // 0x180539762: mov r13, qword ptr [rbp - 0x50]
    r13 = v4623;

    // 0x18053976e: seta cl
    rcx = t151;

    // 0x180539771: or r10d, esi
    r10 = t152;

    // 0x180539774: neg r10d
    r10 = t153;

    // 0x180539780: sete dl
    rdx = t154;

    // 0x180539783: and edx, esi
    rdx = t155;

    // 0x180539785: or edx, ecx
    rdx = t156;

    // 0x180539787: add edx, r12d
    rdx = t157;

    // 0x18053978a: add eax, r15d
    rax = t158;

    // 0x18053978d: sub eax, edx
    rax = t159;

    // 0x180539799: and rcx, rdi
    rcx = t160;

    // 0x18053979c: add eax, 0x7773c
    rax = t161;

    // 0x1805397a1: shl rax, 0x2c
    rax = t162;

    // 0x1805397a5: sub rcx, rbx
    rcx = v5452;

    // 0x1805397a8: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5041;

    // 0x1805397ac: sub rcx, rdx
    rcx = v5475;

    // 0x1805397af: add rcx, rax
    rcx = t163;

    // 0x1805397b2: add rdx, rbx
    rdx = v5023;

    // 0x1805397b5: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4894;

    // 0x1805397bd: add rdx, rcx
    rdx = v5511;

    // 0x1805397c4: sub r11, r9
    r11 = v4840;

    // 0x1805397cc: add r11, r9
    r11 = v5344;

    // 0x1805397cf: mov rax, qword ptr [rbp - 0x48]
    rax = v3248;

    // 0x1805397d3: sub rax, r11
    rax = v5554;

    // 0x1805397d6: mov r8, qword ptr [rbp - 0x28]
    r8 = v4162;

    // 0x1805397de: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4842;

    // 0x1805397e2: sub rcx, r11
    rcx = v5570;

    // 0x1805397e5: add r11, rax
    r11 = v5566;

    // 0x1805397e8: sub rcx, rax
    rcx = v5572;

    // 0x1805397ef: add rcx, r11
    rcx = v5580;

    // 0x180539803: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3642;

    // 0x18053980a: imul rax, rdx
    rax = t164;

    // 0x18053980e: sub rax, r14
    rax = v5623;

    // 0x18053981b: add rcx, rax
    rcx = t165;

    // 0x18053981e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3854;

    // 0x180539826: sub rdx, r14
    rdx = v5621;

    // 0x180539829: sub rdx, rcx
    rdx = v5651;

    // 0x180539831: add rdx, rcx
    rdx = v5647;

    // 0x180539834: add rdx, r14
    rdx = v5338;

    // 0x180539849: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3010;

    // 0x180539850: or rcx, rax
    rcx = v5711;

    // 0x180539853: or rcx, rdi
    rcx = v5713;

    // 0x180539856: mov rax, qword ptr [rbp - 0x90]
    rax = v4199;

    // 0x18053985d: sub rax, r9
    rax = v5727;

    // 0x180539864: add rcx, r9
    rcx = v5344;

    // 0x180539878: add rax, qword ptr [rbp - 0x98]
    rax = t166;

    // 0x18053988e: sub rcx, rax
    rcx = v5774;

    // 0x180539896: add rax, qword ptr [rbp - 0x88]
    rax = v4625;

    // 0x1805398aa: add rdx, rcx
    rdx = v5798;

    // 0x1805398be: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3599;

    // 0x1805398c5: imul rax, rcx
    rax = t167;

    // 0x1805398d3: imul rdx, rcx
    rdx = t168;

    // 0x1805398e1: add rcx, rdx
    rcx = t169;

    // 0x1805398e8: sub rdx, rcx
    rdx = v5835;

    // 0x1805398f5: add rsi, rdx
    rsi = t170;

    // 0x1805398fd: sub rdx, rsi
    rdx = v5853;

    // 0x18053990a: add rdi, rdx
    rdi = t171;

    // 0x180539911: sub rdx, rdi
    rdx = v5875;

    // 0x18053991e: add r8, rdx
    r8 = t172;

    // 0x180539926: sub rdx, r8
    rdx = v5897;

    // 0x180539933: add r9, rdx
    r9 = t173;

    // 0x18053993b: add rax, qword ptr [rbp - 0xc8]
    rax = t174;

    // 0x180539942: add rax, rcx
    rax = v5941;

    // 0x180539945: add rax, rsi
    rax = v5949;

    // 0x180539948: add rax, rdi
    rax = v5957;

    // 0x18053994b: add rax, r8
    rax = v5965;

    // 0x18053994e: add rax, r9
    rax = v5973;

    // 0x18053995b: add rcx, rax
    rcx = t175;

    // 0x18053995e: add rcx, qword ptr [rbp - 0x10]
    rcx = t176;

    // 0x180539962: mov r12, r13
    r12 = v5348;

    // 0x18053996c: pop rbp
    rbp = v2057;

    // 0x1803d6890: mov rsp, r12
    rsp = v6007;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v4965;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5515;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5600;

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
    rsi = v5679;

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
    rax = v5741;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v6051;

    // 0x18000fb7c: mov r9, rcx
    r9 = v6049;

    // 0x18000fb89: mov rdx, r8
    rdx = v6041;

    // 0x18000fb8c: imul rdx, rax
    rdx = t177;

    // 0x18000fb90: mov r10, rdx
    r10 = v6157;

    // 0x18000fb93: shr r10, 0x20
    r10 = t178;

    // 0x18000fb97: mov rcx, rdx
    rcx = v6157;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t179;

    // 0x18000fb9e: shr r10, cl
    r10 = t180;

    // 0x18000fba1: xor r10, rdx
    r10 = t181;

    // 0x18000fba4: imul r10, rax
    r10 = t182;

    // 0x18000fba8: xor r10, r8
    r10 = t183;

    // 0x18000fbb5: imul rax, r10
    rax = t184;

    // 0x18000fbc3: xor rcx, rax
    rcx = t185;

    // 0x18000fbd0: imul rax, r10
    rax = t186;

    // 0x18000fbde: xor r8, rax
    r8 = t187;

    // 0x18000fbeb: imul rax, r10
    rax = t188;

    // 0x18000fbf9: xor rsi, rax
    rsi = t189;

    // 0x18000fbfc: mov r10, rcx
    r10 = v6212;

    // 0x18000fc04: mov rax, r10
    rax = v6249;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t190;
    *(uint8_t*)0x7fff001fee4e = t191;
    *(uint8_t*)0x7fff001fee4d = t192;
    *(uint8_t*)0x7fff001fee4c = t193;
    *(uint8_t*)0x7fff001fee4b = t194;
    *(uint8_t*)0x7fff001fee4a = t195;
    *(uint8_t*)0x7fff001fee49 = t196;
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
    *(uint8_t*)0x7fff001fee7f = t197;
    *(uint8_t*)0x7fff001fee7e = t198;
    *(uint8_t*)0x7fff001fee7d = t199;
    *(uint8_t*)0x7fff001fee7c = t200;
    *(uint8_t*)0x7fff001fee7b = t201;
    *(uint8_t*)0x7fff001fee7a = t202;
    *(uint8_t*)0x7fff001fee79 = t203;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t204;
    *(uint8_t*)0x7fff001fee26 = t205;
    *(uint8_t*)0x7fff001fee25 = t206;
    *(uint8_t*)0x7fff001fee24 = t207;
    *(uint8_t*)0x7fff001fee23 = t208;
    *(uint8_t*)0x7fff001fee22 = t209;
    *(uint8_t*)0x7fff001fee21 = t210;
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
    *(uint8_t*)0x7fff001feebf = t211;
    *(uint8_t*)0x7fff001feebe = t212;
    *(uint8_t*)0x7fff001feebd = t213;
    *(uint8_t*)0x7fff001feebc = t214;
    *(uint8_t*)0x7fff001feebb = t215;
    *(uint8_t*)0x7fff001feeba = t216;
    *(uint8_t*)0x7fff001feeb9 = t217;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t218;
    *(uint8_t*)0x7fff001feec6 = t219;
    *(uint8_t*)0x7fff001feec5 = t220;
    *(uint8_t*)0x7fff001feec4 = t221;
    *(uint8_t*)0x7fff001feec3 = t222;
    *(uint8_t*)0x7fff001feec2 = t223;
    *(uint8_t*)0x7fff001feec1 = t224;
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
    *(uint8_t*)0x7fff001feee7 = t225;
    *(uint8_t*)0x7fff001feee6 = t226;
    *(uint8_t*)0x7fff001feee5 = t227;
    *(uint8_t*)0x7fff001feee4 = t228;
    *(uint8_t*)0x7fff001feee3 = t229;
    *(uint8_t*)0x7fff001feee2 = t230;
    *(uint8_t*)0x7fff001feee1 = t231;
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
    *(uint8_t*)0x7fff001feeff = t232;
    *(uint8_t*)0x7fff001feefe = t233;
    *(uint8_t*)0x7fff001feefd = t234;
    *(uint8_t*)0x7fff001feefc = t235;
    *(uint8_t*)0x7fff001feefb = t236;
    *(uint8_t*)0x7fff001feefa = t237;
    *(uint8_t*)0x7fff001feef9 = t238;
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
    *(uint8_t*)0x7fff001fef0f = t239;
    *(uint8_t*)0x7fff001fef0e = t240;
    *(uint8_t*)0x7fff001fef0d = t241;
    *(uint8_t*)0x7fff001fef0c = t242;
    *(uint8_t*)0x7fff001fef0b = t243;
    *(uint8_t*)0x7fff001fef0a = t244;
    *(uint8_t*)0x7fff001fef09 = t245;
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
    *(uint8_t*)0x7fff001fef37 = t246;
    *(uint8_t*)0x7fff001fef36 = t247;
    *(uint8_t*)0x7fff001fef35 = t248;
    *(uint8_t*)0x7fff001fef34 = t249;
    *(uint8_t*)0x7fff001fef33 = t250;
    *(uint8_t*)0x7fff001fef32 = t251;
    *(uint8_t*)0x7fff001fef31 = t252;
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
    *(uint8_t*)0x7fff001fef67 = t253;
    *(uint8_t*)0x7fff001fef66 = t254;
    *(uint8_t*)0x7fff001fef65 = t255;
    *(uint8_t*)0x7fff001fef64 = t256;
    *(uint8_t*)0x7fff001fef63 = t257;
    *(uint8_t*)0x7fff001fef62 = t258;
    *(uint8_t*)0x7fff001fef61 = t259;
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
    *(uint8_t*)0x7fff001fef7f = t260;
    *(uint8_t*)0x7fff001fef7e = t261;
    *(uint8_t*)0x7fff001fef7d = t262;
    *(uint8_t*)0x7fff001fef7c = t263;
    *(uint8_t*)0x7fff001fef7b = t264;
    *(uint8_t*)0x7fff001fef7a = t265;
    *(uint8_t*)0x7fff001fef79 = t266;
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
    *(uint8_t*)0x7fff001fefbf = t267;
    *(uint8_t*)0x7fff001fefbe = t268;
    *(uint8_t*)0x7fff001fefbd = t269;
    *(uint8_t*)0x7fff001fefbc = t270;
    *(uint8_t*)0x7fff001fefbb = t271;
    *(uint8_t*)0x7fff001fefba = t272;
    *(uint8_t*)0x7fff001fefb9 = t273;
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

    // 0x1803e6a4c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18104e2d7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18104e2e5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18104e2fa: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180538f5e: push rbp
    *(uint8_t*)0x7fff001fee37 = t267;
    *(uint8_t*)0x7fff001fee36 = t268;
    *(uint8_t*)0x7fff001fee35 = t269;
    *(uint8_t*)0x7fff001fee34 = t270;
    *(uint8_t*)0x7fff001fee33 = t271;
    *(uint8_t*)0x7fff001fee32 = t272;
    *(uint8_t*)0x7fff001fee31 = t273;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180538f93: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xfbae5fefc84c77f8;

    // 0x180538fc1: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2881;

    // 0x180538fef: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x2e;
    *(uint8_t*)0x7fff001fed7e = 0xe5;
    *(uint8_t*)0x7fff001fed7d = 0x9a;
    *(uint8_t*)0x7fff001fed7c = 0x94;
    *(uint8_t*)0x7fff001fed7b = 0xf7;
    *(uint8_t*)0x7fff001fed7a = 0x27;
    *(uint8_t*)0x7fff001fed79 = 0xc5;
    *(uint64_t*)0x7fff001fed78 = v2941;

    // 0x180539027: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0xd3085c8b9e1a3241;

    // 0x18053902e: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3010;

    // 0x180539041: cmp rsi, r8
    *(bytes<0>*)<sym> = 0xd3085c8b9e1a3242;

    // 0x18053905a: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t274;
    *(uint8_t*)0x7fff001fee16 = t275;
    *(uint8_t*)0x7fff001fee15 = t276;
    *(uint8_t*)0x7fff001fee14 = t277;
    *(uint8_t*)0x7fff001fee13 = t278;
    *(uint8_t*)0x7fff001fee12 = t279;
    *(uint8_t*)0x7fff001fee11 = t280;
    *(uint64_t*)0x7fff001fee10 = v3042;

    // 0x18053906d: mov dword ptr [rbp - 4], r8d
    *(uint8_t*)0x7fff001fee2f = 0x3;
    *(uint8_t*)0x7fff001fee2e = 0x71;
    *(uint8_t*)0x7fff001fee2d = 0x42;
    *(uint8_t*)0x7fff001fee2c = 0x33;
    *(uint32_t*)0x7fff001fee2c = 0x3714233;

    // 0x18053907f: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v2807;

    // 0x1805390a0: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x737e9d77a339b904;

    // 0x1805390a7: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3166;

    // 0x1805390c1: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x8a;
    *(uint8_t*)0x7fff001fed86 = 0xc8;
    *(uint8_t*)0x7fff001fed85 = 0xbf;
    *(uint8_t*)0x7fff001fed84 = 0xcc;
    *(uint8_t*)0x7fff001fed83 = 0xec;
    *(uint8_t*)0x7fff001fed82 = 0x44;
    *(uint8_t*)0x7fff001fed81 = 0xbd;
    *(uint64_t*)0x7fff001fed80 = v3223;

    // 0x180539181: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t281;
    *(uint8_t*)0x7fff001fedee = t282;
    *(uint8_t*)0x7fff001feded = t283;
    *(uint8_t*)0x7fff001fedec = t284;
    *(uint8_t*)0x7fff001fedeb = t285;
    *(uint8_t*)0x7fff001fedea = t286;
    *(uint8_t*)0x7fff001fede9 = t287;
    *(uint64_t*)0x7fff001fede8 = v3248;

    // 0x1805391f5: cmp r14, rcx
    *(bytes<0>*)<sym> = t288;

    // 0x180539200: and ecx, ebx
    *(bytes<0>*)<sym> = t289;

    // 0x180539205: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t290;
    *(uint8_t*)0x7fff001fed96 = t291;
    *(uint8_t*)0x7fff001fed95 = t292;
    *(uint8_t*)0x7fff001fed94 = t293;
    *(uint8_t*)0x7fff001fed93 = t294;
    *(uint8_t*)0x7fff001fed92 = t295;
    *(uint8_t*)0x7fff001fed91 = t296;
    *(uint64_t*)0x7fff001fed90 = v3599;

    // 0x180539232: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t297;
    *(uint8_t*)0x7fff001fed8e = t298;
    *(uint8_t*)0x7fff001fed8d = t299;
    *(uint8_t*)0x7fff001fed8c = t300;
    *(uint8_t*)0x7fff001fed8b = t301;
    *(uint8_t*)0x7fff001fed8a = t302;
    *(uint8_t*)0x7fff001fed89 = t303;
    *(uint64_t*)0x7fff001fed88 = v3642;

    // 0x1805392e9: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3854;

    // 0x180539343: cmp r12, rcx
    *(bytes<0>*)<sym> = t304;

    // 0x180539375: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4021;

    // 0x180539383: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t305;
    *(uint8_t*)0x7fff001fed9e = t306;
    *(uint8_t*)0x7fff001fed9d = t307;
    *(uint8_t*)0x7fff001fed9c = t308;
    *(uint8_t*)0x7fff001fed9b = t309;
    *(uint8_t*)0x7fff001fed9a = t310;
    *(uint8_t*)0x7fff001fed99 = t311;
    *(uint64_t*)0x7fff001fed98 = v4050;

    // 0x1805393c6: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4138;

    // 0x1805393d6: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4162;

    // 0x1805394b8: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4398;

    // 0x1805394d0: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4199;

    // 0x180539506: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbc4fc5b5208b06a;

    // 0x180539566: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x91;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x21;
    *(uint8_t*)0x7fff001fedac = 0x88;
    *(uint8_t*)0x7fff001fedab = 0x25;
    *(uint8_t*)0x7fff001fedaa = 0x70;
    *(uint8_t*)0x7fff001feda9 = 0xd5;
    *(uint64_t*)0x7fff001feda8 = v4625;

    // 0x180539589: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4518;

    // 0x180539594: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t312;
    *(uint8_t*)0x7fff001fee26 = t313;
    *(uint8_t*)0x7fff001fee25 = t314;
    *(uint8_t*)0x7fff001fee24 = t315;
    *(uint8_t*)0x7fff001fee23 = t316;
    *(uint8_t*)0x7fff001fee22 = t317;
    *(uint8_t*)0x7fff001fee21 = t318;
    *(uint64_t*)0x7fff001fee20 = v4697;

    // 0x1805395db: and r8d, 0x39f0249
    *(bytes<0>*)<sym> = t319;

    // 0x1805395e2: cmp rsi, rdx
    *(bytes<0>*)<sym> = t320;

    // 0x1805395e5: adc eax, 0
    *(bytes<0>*)<sym> = t321;

    // 0x1805395eb: cmp rsi, rcx
    *(bytes<0>*)<sym> = t322;

    // 0x1805395ee: sbb eax, r8d
    *(bytes<0>*)<sym> = t323;

    // 0x1805395f1: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v4623;

    // 0x18053960b: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t324;
    *(uint8_t*)0x7fff001fedce = t325;
    *(uint8_t*)0x7fff001fedcd = t326;
    *(uint8_t*)0x7fff001fedcc = t327;
    *(uint8_t*)0x7fff001fedcb = t328;
    *(uint8_t*)0x7fff001fedca = t329;
    *(uint8_t*)0x7fff001fedc9 = t330;
    *(uint64_t*)0x7fff001fedc8 = v4842;

    // 0x180539621: add eax, 0x3cf8124
    *(bytes<0>*)<sym> = t331;

    // 0x180539636: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4894;

    // 0x180539652: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4934;

    // 0x18053966d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4983;

    // 0x180539674: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5001;

    // 0x18053968a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5041;

    // 0x180539693: mov eax, r12d
    *(bytes<0>*)<sym> = t332;

    // 0x180539696: and eax, ecx
    *(bytes<0>*)<sym> = t333;

    // 0x180539698: add eax, eax
    *(bytes<0>*)<sym> = t334;

    // 0x18053969a: lea r15d, [r12 + rcx]
    *(bytes<0>*)<sym> = t335;

    // 0x1805396a4: and r15d, r9d
    *(bytes<0>*)<sym> = t336;

    // 0x1805396a7: neg eax
    *(bytes<0>*)<sym> = t337;

    // 0x1805396a9: lea edi, [r12 + rax]
    *(bytes<0>*)<sym> = t338;

    // 0x1805396ad: add edi, 0x18626a
    *(bytes<0>*)<sym> = t339;

    // 0x1805396b3: and edi, r9d
    *(bytes<0>*)<sym> = t340;

    // 0x1805396c4: and r10d, 0x2fb314
    *(bytes<0>*)<sym> = t341;

    // 0x1805396ce: cmp r15d, ecx
    *(bytes<0>*)<sym> = t342;

    // 0x1805396d7: cmp edi, r15d
    *(bytes<0>*)<sym> = t343;

    // 0x1805396de: add eax, r14d
    *(bytes<0>*)<sym> = t344;

    // 0x1805396e6: lea r15d, [rax + rcx]
    *(bytes<0>*)<sym> = t345;

    // 0x1805396f3: and edx, r9d
    *(bytes<0>*)<sym> = t346;

    // 0x1805396f6: sub r15d, r10d
    *(bytes<0>*)<sym> = t347;

    // 0x1805396f9: sub r15d, esi
    *(bytes<0>*)<sym> = t348;

    // 0x1805396fc: and r9d, r15d
    *(bytes<0>*)<sym> = t349;

    // 0x180539711: and r12d, 0xeee79
    *(bytes<0>*)<sym> = t350;

    // 0x18053971a: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t351;

    // 0x180539722: and ecx, r14d
    *(bytes<0>*)<sym> = t352;

    // 0x180539727: cmp edx, r13d
    *(bytes<0>*)<sym> = t353;

    // 0x18053972d: or eax, ecx
    *(bytes<0>*)<sym> = t354;

    // 0x180539731: cmp r9d, edx
    *(bytes<0>*)<sym> = t355;

    // 0x180539766: mov qword ptr [r13], rdx
    *(uint8_t*)0x7fff001fee47 = t356;
    *(uint8_t*)0x7fff001fee46 = t357;
    *(uint8_t*)0x7fff001fee45 = t358;
    *(uint8_t*)0x7fff001fee44 = t359;
    *(uint8_t*)0x7fff001fee43 = t360;
    *(uint8_t*)0x7fff001fee42 = t361;
    *(uint8_t*)0x7fff001fee41 = t362;
    *(uint64_t*)0x7fff001fee40 = v5346;

    // 0x18053976a: mov qword ptr [r13 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t363;
    *(uint8_t*)0x7fff001fee7e = t364;
    *(uint8_t*)0x7fff001fee7d = t365;
    *(uint8_t*)0x7fff001fee7c = t366;
    *(uint8_t*)0x7fff001fee7b = t367;
    *(uint8_t*)0x7fff001fee7a = t368;
    *(uint8_t*)0x7fff001fee79 = t369;
    *(uint64_t*)0x7fff001fee78 = v4965;

    // 0x180539771: or r10d, esi
    *(bytes<0>*)<sym> = t370;

    // 0x180539774: neg r10d
    *(bytes<0>*)<sym> = t371;

    // 0x180539779: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = t372;

    // 0x180539783: and edx, esi
    *(bytes<0>*)<sym> = t373;

    // 0x180539785: or edx, ecx
    *(bytes<0>*)<sym> = t374;

    // 0x180539787: add edx, r12d
    *(bytes<0>*)<sym> = t375;

    // 0x18053978a: add eax, r15d
    *(bytes<0>*)<sym> = t376;

    // 0x18053978d: sub eax, edx
    *(bytes<0>*)<sym> = t377;

    // 0x18053979c: add eax, 0x7773c
    *(bytes<0>*)<sym> = t378;

    // 0x1805397c0: mov qword ptr [r13 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v5515;

    // 0x1805397f2: mov qword ptr [r13 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v5600;

    // 0x180539837: mov qword ptr [r13 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v5679;

    // 0x180539867: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v5741;

    // 0x1805398ad: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x3b;
    *(uint8_t*)0x7fff001fefde = 0x74;
    *(uint8_t*)0x7fff001fefdd = 0x1d;
    *(uint8_t*)0x7fff001fefdc = 0x5f;
    *(uint8_t*)0x7fff001fefdb = 0x44;
    *(uint8_t*)0x7fff001fefda = 0x5a;
    *(uint8_t*)0x7fff001fefd9 = 0xc4;
    *(uint64_t*)0x7fff001fefd8 = v5806;

    // 0x1803d6893: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x68;
    *(uint64_t*)0x7fff001fee38 = 0x1803d6898;

    // 0x1803d68a0: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x68;
    *(uint64_t*)0x7fff001feff8 = 0x1803d68a5;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v6077;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = t379;
    *(uint8_t*)0x7fff001fefee = t380;
    *(uint8_t*)0x7fff001fefed = t381;
    *(uint8_t*)0x7fff001fefec = t382;
    *(uint8_t*)0x7fff001fefeb = t383;
    *(uint8_t*)0x7fff001fefea = t384;
    *(uint8_t*)0x7fff001fefe9 = t385;
    *(uint64_t*)0x7fff001fefe8 = v6035;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t386;
    *(uint8_t*)0x7fff001fefe6 = t387;
    *(uint8_t*)0x7fff001fefe5 = t388;
    *(uint8_t*)0x7fff001fefe4 = t389;
    *(uint8_t*)0x7fff001fefe3 = t390;
    *(uint8_t*)0x7fff001fefe2 = t391;
    *(uint8_t*)0x7fff001fefe1 = t392;
    *(uint64_t*)0x7fff001fefe0 = v6069;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t393;
```
