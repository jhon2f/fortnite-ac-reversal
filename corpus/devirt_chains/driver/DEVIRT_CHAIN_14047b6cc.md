# Devirtualized pseudocode — chain driver_14047b6cc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047b6cc` |
| seed | `0x34104828caff9709` |
| insns_emulated | `477` |
| expected_insns | `332` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 398 |
| raw mem_writes | 1034 |
| stmts after lifting | 1432 |
| constant-only writes before fold | 883 |
| constant-only writes after fold  | 883 |
| byte-stores coalesced | 102 |
| stmts killed by DCE | 392 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x284e605932263a14
   r13 = 0x0
   rsp = 0x7fff001fee00
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v3028 ^ v3026)
    t2 = (v3030 * v3026)
    t3 = (v3041 >> 0x3c)
    t4 = (v3050 >> 0x20)
    t5 = (v3052 >> (zext<64>(extract<7:0>(v3043)) & 0x3f))
    t6 = (v3068 ^ v3066)
    t7 = (v3070 * v3066)
    t8 = (v3081 >> 0x3c)
    t9 = (v3090 >> 0x20)
   t10 = (v3092 >> (zext<64>(extract<7:0>(v3083)) & 0x3f))
   t11 = (v3059 ^ v3037)
   t12 = (v3106 * v3026)
   t13 = (v3099 ^ v3077)
   t14 = (v3117 * v3066)
   t15 = (v3132 ^ v3130)
   t16 = (v3134 * v3130)
   t17 = (v3145 >> 0x3c)
   t18 = (v3154 >> 0x20)
   t19 = (v3156 >> (zext<64>(extract<7:0>(v3147)) & 0x3f))
   t20 = (v3163 ^ v3141)
   t21 = (v3170 * v3130)
   t22 = (v3177 ^ v3113)
   t23 = (v3190 ^ v3188)
   t24 = (v3205 * v3188)
   t25 = (v3216 >> 0x3c)
   t26 = (v3225 >> 0x20)
   t27 = (v3227 >> (zext<64>(extract<7:0>(v3218)) & 0x3f))
   t28 = (v3241 ^ v3181)
   t29 = (v3234 ^ v3212)
   t30 = (v3250 * v3188)
   t31 = (v3257 ^ v3113)
   t32 = (v3268 ^ v3261)
   t33 = (v3128 ^ v3113)
   t34 = (v3295 + v3277)
   t35 = (v3270 | v3243)
   t36 = concat(0x0, ((v3317 == 1) ? 0x1 : 0x0))
   t37 = (v3323 ^ v3321)
   t38 = (v3325 * v3321)
   t39 = (v3336 >> 0x3c)
   t40 = (v3345 >> 0x20)
   t41 = (v3347 >> (zext<64>(extract<7:0>(v3338)) & 0x3f))
   t42 = (v3354 ^ v3332)
   t43 = (v3361 * v3321)
   t44 = (v3368 ^ v3113)
   t45 = concat(0x0, ((v3394 == 1) ? 0x1 : 0x0))
   t46 = (v3404 ^ v3402)
   t47 = (v3406 * v3402)
   t48 = (v3417 >> 0x3c)
   t49 = (v3426 >> 0x20)
   t50 = (v3428 >> (zext<64>(extract<7:0>(v3419)) & 0x3f))
   t51 = zext<?>(v3442)
   t52 = (v3435 ^ v3413)
   t53 = (v3463 * v3402)
   t54 = (v3476 ^ v3474)
   t55 = (v3478 * v3474)
   t56 = (v3489 >> 0x3c)
   t57 = (v3498 >> 0x20)
   t58 = (v3500 >> (zext<64>(extract<7:0>(v3491)) & 0x3f))
   t59 = (v3507 ^ v3485)
   t60 = (v3514 * v3474)
   t61 = (v3521 ^ v3470)
   t62 = (v3532 ^ v3525)
   t63 = (v3543 ^ v3541)
   t64 = (v3545 * v3541)
   t65 = (v3556 >> 0x3c)
   t66 = (v3565 >> 0x20)
   t67 = (v3567 >> (zext<64>(extract<7:0>(v3558)) & 0x3f))
   t68 = (v3574 ^ v3552)
   t69 = (v3581 * v3541)
   t70 = (v3588 ^ v3470)
   t71 = (v3599 ^ v3592)
   t72 = (v3297 * v3450)
   t73 = (v3632 - v3608)
   t74 = (v3601 | v3534)
   t75 = (v3717 ^ v3715)
   t76 = (v3719 * v3715)
   t77 = (v3730 >> 0x3c)
   t78 = (v3739 >> 0x20)
   t79 = (v3741 >> (zext<64>(extract<7:0>(v3732)) & 0x3f))
   t80 = (v3748 ^ v3726)
   t81 = (v3772 * v3715)
   t82 = (v3779 ^ v3470)
   t83 = concat(0x0, ((v3812 == 1) ? 0x1 : 0x0))
   t84 = (v3827 ^ v3825)
   t85 = (v3829 * v3825)
   t86 = (v3840 >> 0x3c)
   t87 = (v3849 >> 0x20)
   t88 = (v3851 >> (zext<64>(extract<7:0>(v3842)) & 0x3f))
   t89 = (v3858 ^ v3836)
   t90 = (v3865 * v3825)
   t91 = (v3872 ^ v3470)
   t92 = (v3876 - v3608)
   t93 = (v3899 + v3891)
   t94 = (v3608 + v3909)
   t95 = (v3919 + v3931)
   t96 = (v3956 * v3958)
   t97 = (v3964 + v3960)
   t98 = (v3694 - v3984)
   t99 = (v3976 * v4002)
  t100 = (v3400 - v4043)
  t101 = (v4045 * v4002)
  t102 = (v4053 + v4043)
  t103 = (v4106 - v4104)
  t104 = (v4108 - v4097)
  t105 = (v4126 + v4124)
  t106 = (v4128 * v4002)
  t107 = (v4150 + v4136)
  t108 = (v4192 + v3277)
  t109 = (v4219 * v3958)
  t110 = (v4227 + v2807)
  t111 = (v4247 + v4239)
  t112 = (v4249 + v3941)
  t113 = (v4564 * v4562)
  t114 = (v4570 >> 0x20)
  t115 = (v4579 >> 0x3c)
  t116 = (v4572 >> (zext<64>(extract<7:0>(v4581)) & 0x3f))
  t117 = (v4588 ^ v4566)
  t118 = (v4597 * v4562)
  t119 = (v4604 ^ v4560)
  t120 = (v4615 * v4608)
  t121 = (v4621 ^ v4617)
  t122 = concat(extract<63:8>(v4623), 0x0)
  t123 = concat(extract<63:8>(v4623), 0x8)
  t124 = extract<63:56>(v2048)
  t125 = extract<55:48>(v2048)
  t126 = extract<47:40>(v2048)
  t127 = extract<39:32>(v2048)
  t128 = extract<31:24>(v2048)
  t129 = extract<23:16>(v2048)
  t130 = extract<15:8>(v2048)
  t131 = extract<63:56>(v2050)
  t132 = extract<55:48>(v2050)
  t133 = extract<47:40>(v2050)
  t134 = extract<39:32>(v2050)
  t135 = extract<31:24>(v2050)
  t136 = extract<23:16>(v2050)
  t137 = extract<15:8>(v2050)
  t138 = extract<63:56>(v2054)
  t139 = extract<55:48>(v2054)
  t140 = extract<47:40>(v2054)
  t141 = extract<39:32>(v2054)
  t142 = extract<31:24>(v2054)
  t143 = extract<23:16>(v2054)
  t144 = extract<15:8>(v2054)
  t145 = extract<63:56>(v2058)
  t146 = extract<55:48>(v2058)
  t147 = extract<47:40>(v2058)
  t148 = extract<39:32>(v2058)
  t149 = extract<31:24>(v2058)
  t150 = extract<23:16>(v2058)
  t151 = extract<15:8>(v2058)
  t152 = extract<63:56>(v2056)
  t153 = extract<55:48>(v2056)
  t154 = extract<47:40>(v2056)
  t155 = extract<39:32>(v2056)
  t156 = extract<31:24>(v2056)
  t157 = extract<23:16>(v2056)
  t158 = extract<15:8>(v2056)
  t159 = extract<63:56>(v2051)
  t160 = extract<55:48>(v2051)
  t161 = extract<47:40>(v2051)
  t162 = extract<39:32>(v2051)
  t163 = extract<31:24>(v2051)
  t164 = extract<23:16>(v2051)
  t165 = extract<15:8>(v2051)
  t166 = extract<63:56>(v2053)
  t167 = extract<55:48>(v2053)
  t168 = extract<47:40>(v2053)
  t169 = extract<39:32>(v2053)
  t170 = extract<31:24>(v2053)
  t171 = extract<23:16>(v2053)
  t172 = extract<15:8>(v2053)
  t173 = extract<63:56>(v2055)
  t174 = extract<55:48>(v2055)
  t175 = extract<47:40>(v2055)
  t176 = extract<39:32>(v2055)
  t177 = extract<31:24>(v2055)
  t178 = extract<23:16>(v2055)
  t179 = extract<15:8>(v2055)
  t180 = extract<63:56>(v2057)
  t181 = extract<55:48>(v2057)
  t182 = extract<47:40>(v2057)
  t183 = extract<39:32>(v2057)
  t184 = extract<31:24>(v2057)
  t185 = extract<23:16>(v2057)
  t186 = extract<15:8>(v2057)
  t187 = extract<63:56>(v2403)
  t188 = extract<55:48>(v2403)
  t189 = extract<47:40>(v2403)
  t190 = extract<39:32>(v2403)
  t191 = extract<31:24>(v2403)
  t192 = extract<23:16>(v2403)
  t193 = extract<15:8>(v2403)
  t194 = extract<63:56>(v2059)
  t195 = extract<55:48>(v2059)
  t196 = extract<47:40>(v2059)
  t197 = extract<39:32>(v2059)
  t198 = extract<31:24>(v2059)
  t199 = extract<23:16>(v2059)
  t200 = extract<15:8>(v2059)
  t201 = extract<63:56>(v2049)
  t202 = extract<55:48>(v2049)
  t203 = extract<47:40>(v2049)
  t204 = extract<39:32>(v2049)
  t205 = extract<31:24>(v2049)
  t206 = extract<23:16>(v2049)
  t207 = extract<15:8>(v2049)
  t208 = extract<63:56>(v2820)
  t209 = extract<55:48>(v2820)
  t210 = extract<47:40>(v2820)
  t211 = extract<39:32>(v2820)
  t212 = extract<31:24>(v2820)
  t213 = extract<23:16>(v2820)
  t214 = extract<15:8>(v2820)
  t215 = extract<63:56>(v3277)
  t216 = extract<55:48>(v3277)
  t217 = extract<47:40>(v3277)
  t218 = extract<39:32>(v3277)
  t219 = extract<31:24>(v3277)
  t220 = extract<23:16>(v3277)
  t221 = extract<15:8>(v3277)
  t222 = (v3372 - v3379)
  t223 = (extract<31:0>(v3398) & extract<31:0>(v3319))
  t224 = extract<63:56>(v3443)
  t225 = extract<55:48>(v3443)
  t226 = extract<47:40>(v3443)
  t227 = extract<39:32>(v3443)
  t228 = extract<31:24>(v3442)
  t229 = extract<23:16>(v3442)
  t230 = extract<15:8>(v3442)
  t231 = extract<63:56>(v3668)
  t232 = extract<55:48>(v3668)
  t233 = extract<47:40>(v3668)
  t234 = extract<39:32>(v3668)
  t235 = extract<31:24>(v3668)
  t236 = extract<23:16>(v3668)
  t237 = extract<15:8>(v3668)
  t238 = extract<63:56>(v3681)
  t239 = extract<55:48>(v3681)
  t240 = extract<47:40>(v3681)
  t241 = extract<39:32>(v3681)
  t242 = extract<31:24>(v3681)
  t243 = extract<23:16>(v3681)
  t244 = extract<15:8>(v3681)
  t245 = ((v3651 == 1) ? 0x1 : 0x0)
  t246 = (v3790 - v3797)
  t247 = extract<63:56>(v3941)
  t248 = extract<55:48>(v3941)
  t249 = extract<47:40>(v3941)
  t250 = extract<39:32>(v3941)
  t251 = extract<31:24>(v3941)
  t252 = extract<23:16>(v3941)
  t253 = extract<15:8>(v3941)
  t254 = extract<63:56>(v4013)
  t255 = extract<55:48>(v4013)
  t256 = extract<47:40>(v4013)
  t257 = extract<39:32>(v4013)
  t258 = extract<31:24>(v4013)
  t259 = extract<23:16>(v4013)
  t260 = extract<15:8>(v4013)
  t261 = extract<63:56>(v4057)
  t262 = extract<55:48>(v4057)
  t263 = extract<47:40>(v4057)
  t264 = extract<39:32>(v4057)
  t265 = extract<31:24>(v4057)
  t266 = extract<23:16>(v4057)
  t267 = extract<15:8>(v4057)
  t268 = extract<63:56>(v4076)
  t269 = extract<55:48>(v4076)
  t270 = extract<47:40>(v4076)
  t271 = extract<39:32>(v4076)
  t272 = extract<31:24>(v4076)
  t273 = extract<23:16>(v4076)
  t274 = extract<15:8>(v4076)
  t275 = extract<63:56>(v4158)
  t276 = extract<55:48>(v4158)
  t277 = extract<47:40>(v4158)
  t278 = extract<39:32>(v4158)
  t279 = extract<31:24>(v4158)
  t280 = extract<23:16>(v4158)
  t281 = extract<15:8>(v4158)
  t282 = extract<63:56>(v4200)
  t283 = extract<55:48>(v4200)
  t284 = extract<47:40>(v4200)
  t285 = extract<39:32>(v4200)
  t286 = extract<31:24>(v4200)
  t287 = extract<23:16>(v4200)
  t288 = extract<15:8>(v4200)
  t289 = extract<63:56>(v4327)
  t290 = extract<55:48>(v4327)
  t291 = extract<47:40>(v4327)
  t292 = extract<39:32>(v4327)
  t293 = extract<31:24>(v4327)
  t294 = extract<23:16>(v4327)
  t295 = extract<15:8>(v4327)
  t296 = extract<63:56>(v4303)
  t297 = extract<55:48>(v4303)
  t298 = extract<47:40>(v4303)
  t299 = extract<39:32>(v4303)
  t300 = extract<31:24>(v4303)
  t301 = extract<23:16>(v4303)
  t302 = extract<15:8>(v4303)
  t303 = extract<63:56>(v4325)
  t304 = extract<55:48>(v4325)
  t305 = extract<47:40>(v4325)
  t306 = extract<39:32>(v4325)
  t307 = extract<31:24>(v4325)
  t308 = extract<23:16>(v4325)
  t309 = extract<15:8>(v4325)
  t310 = extract<63:56>(v4311)
  t311 = extract<55:48>(v4311)
  t312 = extract<47:40>(v4311)
  t313 = extract<39:32>(v4311)
  t314 = extract<31:24>(v4311)
  t315 = extract<23:16>(v4311)
  t316 = extract<15:8>(v4311)
  t317 = extract<63:56>(v4343)
  t318 = extract<55:48>(v4343)
  t319 = extract<47:40>(v4343)
  t320 = extract<39:32>(v4343)
  t321 = extract<31:24>(v4343)
  t322 = extract<23:16>(v4343)
  t323 = extract<15:8>(v4343)
  t324 = extract<63:56>(v4341)
  t325 = extract<55:48>(v4341)
  t326 = extract<47:40>(v4341)
  t327 = extract<39:32>(v4341)
  t328 = extract<31:24>(v4341)
  t329 = extract<23:16>(v4341)
  t330 = extract<15:8>(v4341)
  t331 = (v4623 - 0x40)
  t332 = (v4623 - 0x320)
  t333 = extract<63:56>(v4558)
  t334 = extract<55:48>(v4558)
  t335 = extract<47:40>(v4558)
  t336 = extract<39:32>(v4558)
  t337 = extract<31:24>(v4558)
  t338 = extract<23:16>(v4558)
  t339 = extract<15:8>(v4558)
  t340 = extract<63:56>(v4623)
  t341 = extract<55:48>(v4623)
  t342 = extract<47:40>(v4623)
  t343 = extract<39:32>(v4623)
  t344 = extract<31:24>(v4623)
  t345 = extract<23:16>(v4623)
  t346 = extract<15:8>(v4623)
  t347 = extract<63:56>(v4560)
  t348 = extract<55:48>(v4560)
  t349 = extract<47:40>(v4560)
  t350 = extract<39:32>(v4560)
  t351 = extract<31:24>(v4560)
  t352 = extract<23:16>(v4560)
  t353 = extract<15:8>(v4560)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142ab0a36: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142160e9a: mov rbp, rsp
    rbp = v2783;

    // 0x142160ea1: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x142160ea9: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142160eb5: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x142160ebd: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v2744;

    // 0x142160ee4: mov r11, rdx
    r11 = v2850;

    // 0x142160eee: mov rcx, rax
    rcx = v2856;

    // 0x142160f0c: add r10, rdx
    r10 = v2888;

    // 0x142160f30: mov r15, r11
    r15 = v2852;

    // 0x142160f36: add rdx, rcx
    rdx = v2948;

    // 0x142160f4a: mov r14, r8
    r14 = v2822;

    // 0x142160f6f: mov rsi, r9
    rsi = v2820;

    // 0x142160f72: xor rsi, rdx
    rsi = t1;

    // 0x142160f75: imul rsi, rdx
    rsi = t2;

    // 0x142160f79: mov rcx, rsi
    rcx = v3037;

    // 0x142160f7c: shr rcx, 0x3c
    rcx = t3;

    // 0x142160f80: mov rax, rsi
    rax = v3037;

    // 0x142160f83: shr rax, 0x20
    rax = t4;

    // 0x142160f87: shr rax, cl
    rax = t5;

    // 0x142160f94: mov r8, r9
    r8 = v2820;

    // 0x142160f97: xor r8, rdi
    r8 = t6;

    // 0x142160f9a: imul r8, rdi
    r8 = t7;

    // 0x142160f9e: mov rcx, r8
    rcx = v3077;

    // 0x142160fa1: shr rcx, 0x3c
    rcx = t8;

    // 0x142160fa5: mov r11, r8
    r11 = v3077;

    // 0x142160fa8: shr r11, 0x20
    r11 = t9;

    // 0x142160fac: shr r11, cl
    r11 = t10;

    // 0x142160faf: xor rax, rsi
    rax = t11;

    // 0x142160fb2: imul rax, rdx
    rax = t12;

    // 0x142160fb6: xor r11, r8
    r11 = t13;

    // 0x142160fb9: imul r11, rdi
    r11 = t14;

    // 0x142160fbd: mov rbx, r11
    rbx = v3124;

    // 0x142160fca: mov rdi, r9
    rdi = v2820;

    // 0x142160fcd: xor rdi, rsi
    rdi = t15;

    // 0x142160fd0: imul rdi, rsi
    rdi = t16;

    // 0x142160fd4: mov rcx, rdi
    rcx = v3141;

    // 0x142160fd7: shr rcx, 0x3c
    rcx = t17;

    // 0x142160fdb: mov rdx, rdi
    rdx = v3141;

    // 0x142160fde: shr rdx, 0x20
    rdx = t18;

    // 0x142160fe2: shr rdx, cl
    rdx = t19;

    // 0x142160fe5: xor rdx, rdi
    rdx = t20;

    // 0x142160fe8: imul rdx, rsi
    rdx = t21;

    // 0x142160fec: xor rdx, rax
    rdx = t22;

    // 0x142160ff9: mov rdi, r9
    rdi = v2820;

    // 0x142160ffc: mov r11, r9
    r11 = v2820;

    // 0x142161003: xor rdi, rsi
    rdi = t23;

    // 0x142161006: imul rdi, rsi
    rdi = t24;

    // 0x14216100a: mov rcx, rdi
    rcx = v3212;

    // 0x14216100d: shr rcx, 0x3c
    rcx = t25;

    // 0x142161011: mov r8, rdi
    r8 = v3212;

    // 0x142161014: shr r8, 0x20
    r8 = t26;

    // 0x142161018: shr r8, cl
    r8 = t27;

    // 0x142161025: xor rcx, rdx
    rcx = t28;

    // 0x142161028: xor r8, rdi
    r8 = t29;

    // 0x14216102b: imul r8, rsi
    r8 = t30;

    // 0x14216102f: xor r8, rax
    r8 = t31;

    // 0x14216103c: xor rsi, r8
    rsi = t32;

    // 0x14216103f: xor rbx, rax
    rbx = t33;

    // 0x142161050: add r9, rbx
    r9 = t34;

    // 0x142161055: or rsi, rcx
    rsi = t35;

    // 0x142161058: sete dl
    rdx = t36;

    // 0x142161065: mov rdi, r11
    rdi = v3192;

    // 0x142161068: xor rdi, rsi
    rdi = t37;

    // 0x14216106b: imul rdi, rsi
    rdi = t38;

    // 0x14216106f: mov rcx, rdi
    rcx = v3332;

    // 0x142161072: shr rcx, 0x3c
    rcx = t39;

    // 0x142161076: mov r8, rdi
    r8 = v3332;

    // 0x142161079: shr r8, 0x20
    r8 = t40;

    // 0x14216107d: shr r8, cl
    r8 = t41;

    // 0x142161080: xor r8, rdi
    r8 = t42;

    // 0x142161083: imul r8, rsi
    r8 = t43;

    // 0x142161087: xor r8, rax
    r8 = t44;

    // 0x142161099: sete cl
    rcx = t45;

    // 0x14216109c: mov r8, rcx
    r8 = v3396;

    // 0x14216109f: mov r11, qword ptr [r12 + 0x30]
    r11 = v2050;

    // 0x1421610ae: mov rdi, r11
    rdi = v3400;

    // 0x1421610b1: xor rdi, rsi
    rdi = t46;

    // 0x1421610b4: imul rdi, rsi
    rdi = t47;

    // 0x1421610b8: mov rcx, rdi
    rcx = v3413;

    // 0x1421610bb: shr rcx, 0x3c
    rcx = t48;

    // 0x1421610bf: mov rax, rdi
    rax = v3413;

    // 0x1421610c2: shr rax, 0x20
    rax = t49;

    // 0x1421610c6: shr rax, cl
    rax = t50;

    // 0x1421610c9: and r8d, edx
    r8 = t51;

    // 0x1421610cc: mov rbx, r8
    rbx = v3443;

    // 0x1421610d3: xor rax, rdi
    rax = t52;

    // 0x1421610d6: imul rax, rsi
    rax = t53;

    // 0x1421610e4: mov rsi, r11
    rsi = v3400;

    // 0x1421610e7: xor rsi, rdx
    rsi = t54;

    // 0x1421610ea: imul rsi, rdx
    rsi = t55;

    // 0x1421610ee: mov rcx, rsi
    rcx = v3485;

    // 0x1421610f1: shr rcx, 0x3c
    rcx = t56;

    // 0x1421610f5: mov rdi, rsi
    rdi = v3485;

    // 0x1421610f8: shr rdi, 0x20
    rdi = t57;

    // 0x1421610fc: shr rdi, cl
    rdi = t58;

    // 0x1421610ff: xor rdi, rsi
    rdi = t59;

    // 0x142161102: imul rdi, rdx
    rdi = t60;

    // 0x142161106: xor rdi, rax
    rdi = t61;

    // 0x142161113: xor rsi, rdi
    rsi = t62;

    // 0x142161120: mov rdi, r11
    rdi = v3400;

    // 0x142161123: xor rdi, rdx
    rdi = t63;

    // 0x142161126: imul rdi, rdx
    rdi = t64;

    // 0x14216112a: mov rcx, rdi
    rcx = v3552;

    // 0x14216112d: shr rcx, 0x3c
    rcx = t65;

    // 0x142161131: mov r8, rdi
    r8 = v3552;

    // 0x142161134: shr r8, 0x20
    r8 = t66;

    // 0x142161138: shr r8, cl
    r8 = t67;

    // 0x14216113b: xor r8, rdi
    r8 = t68;

    // 0x14216113e: imul r8, rdx
    r8 = t69;

    // 0x142161142: xor r8, rax
    r8 = t70;

    // 0x14216114f: xor rcx, r8
    rcx = t71;

    // 0x142161152: imul r9, rbx
    r9 = t72;

    // 0x142161156: mov rdi, r15
    rdi = v2946;

    // 0x14216116a: sub rdx, r9
    rdx = t73;

    // 0x142161171: or rcx, rsi
    rcx = t74;

    // 0x142161174: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14216117c: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x142161181: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14216118d: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142161199: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2729;

    // 0x1421611c1: mov r10, r11
    r10 = v3400;

    // 0x1421611c4: xor r10, rsi
    r10 = t75;

    // 0x1421611c7: imul r10, rsi
    r10 = t76;

    // 0x1421611cb: mov rcx, r10
    rcx = v3726;

    // 0x1421611ce: shr rcx, 0x3c
    rcx = t77;

    // 0x1421611d2: mov r15, r10
    r15 = v3726;

    // 0x1421611d5: shr r15, 0x20
    r15 = t78;

    // 0x1421611d9: shr r15, cl
    r15 = t79;

    // 0x1421611e6: mov r13, qword ptr [rbp - 0x50]
    r13 = v2956;

    // 0x1421611ea: mov r14, qword ptr [rbp - 0x48]
    r14 = v3007;

    // 0x1421611f2: xor r15, r10
    r15 = t80;

    // 0x1421611f5: imul r15, rsi
    r15 = t81;

    // 0x1421611fd: xor r15, rax
    r15 = t82;

    // 0x142161210: sete r14b
    r14 = t83;

    // 0x142161225: mov r10, r11
    r10 = v3400;

    // 0x142161228: xor r10, rsi
    r10 = t84;

    // 0x14216122b: imul r10, rsi
    r10 = t85;

    // 0x14216122f: mov rcx, r10
    rcx = v3836;

    // 0x142161232: shr rcx, 0x3c
    rcx = t86;

    // 0x142161236: mov r15, r10
    r15 = v3836;

    // 0x142161239: shr r15, 0x20
    r15 = t87;

    // 0x14216123d: shr r15, cl
    r15 = t88;

    // 0x142161240: xor r15, r10
    r15 = t89;

    // 0x142161243: imul r15, rsi
    r15 = t90;

    // 0x142161247: xor r15, rax
    r15 = t91;

    // 0x14216124a: sub r15, r9
    r15 = t92;

    // 0x14216124d: sub r15, rdx
    r15 = v3883;

    // 0x14216125a: add rcx, r15
    rcx = t93;

    // 0x14216125d: mov r15, qword ptr [rbp - 0x10]
    r15 = v3653;

    // 0x142161261: add r9, r15
    r9 = t94;

    // 0x142161264: add r9, rdx
    r9 = v3911;

    // 0x142161275: add r9, rax
    r9 = t95;

    // 0x142161278: add r9, rcx
    r9 = v3933;

    // 0x14216127b: or r14, qword ptr [rbp - 0x18]
    r14 = v3614;

    // 0x142161289: mov r10, qword ptr [rbp - 0x30]
    r10 = v3443;

    // 0x14216128d: imul rdx, r10
    rdx = t96;

    // 0x14216129b: add rcx, rdx
    rcx = t97;

    // 0x14216129e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3698;

    // 0x1421612a2: sub r8, rdx
    r8 = v3666;

    // 0x1421612a5: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3668;

    // 0x1421612a9: sub rbx, rsi
    rbx = t98;

    // 0x1421612b4: or r14, r10
    r14 = v3958;

    // 0x1421612b7: imul r8, r14
    r8 = t99;

    // 0x1421612bb: add r8, rdx
    r8 = v4009;

    // 0x1421612c7: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2820;

    // 0x1421612cb: sub r11, rdx
    r11 = t100;

    // 0x1421612ce: imul r11, r14
    r11 = t101;

    // 0x1421612d2: add r11, rdx
    r11 = t102;

    // 0x1421612da: add rbx, rsi
    rbx = v3984;

    // 0x1421612f3: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2805;

    // 0x1421612f7: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3681;

    // 0x1421612fb: sub rsi, rdi
    rsi = t103;

    // 0x1421612fe: sub rsi, rdx
    rsi = t104;

    // 0x142161301: mov r8, rsi
    r8 = v4116;

    // 0x14216130e: add rsi, r8
    rsi = t105;

    // 0x142161311: imul rsi, r14
    rsi = t106;

    // 0x142161325: add rdi, rsi
    rdi = t107;

    // 0x14216134f: add rdx, qword ptr [rbp - 0x58]
    rdx = t108;

    // 0x142161361: imul rax, r10
    rax = t109;

    // 0x142161365: add rax, qword ptr [rbp - 0x70]
    rax = t110;

    // 0x142161369: add rax, rcx
    rax = v4231;

    // 0x142161376: add rcx, rax
    rcx = t111;

    // 0x142161379: add rcx, r9
    rcx = t112;

    // 0x142161380: pop rbp
    rbp = v2057;

    // 0x140453a3a: mov rsp, r12
    rsp = v2673;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4013;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v4057;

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
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v4076;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v4158;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140043b58: mov rsi, r8
    rsi = v4297;

    // 0x140043b5b: mov rdi, rdx
    rdi = v4347;

    // 0x140043b5e: mov rbx, rcx
    rbx = v4291;

    // 0x140043b6b: mov rdx, rcx
    rdx = v4291;

    // 0x140043b6e: imul rdx, rax
    rdx = t113;

    // 0x140043b72: mov r15, rdx
    r15 = v4566;

    // 0x140043b75: shr r15, 0x20
    r15 = t114;

    // 0x140043b79: mov rcx, rdx
    rcx = v4566;

    // 0x140043b7c: shr rcx, 0x3c
    rcx = t115;

    // 0x140043b80: shr r15, cl
    r15 = t116;

    // 0x140043b83: movabs r12, 0x284e605932263a14
    r12 = 0x284e605932263a14;

    // 0x140043b8d: xor r15, rdx
    r15 = t117;

    // 0x140043b90: imul r15, rax
    r15 = t118;

    // 0x140043b94: xor r15, rbx
    r15 = t119;

    // 0x140043ba1: imul rax, r15
    rax = t120;

    // 0x140043baf: xor r8, rax
    r8 = t121;

    // 0x140043bb2: xor r13d, r13d
    r13 = 0x0;

    // 0x140043bb5: lea r14, [rsp + 0x30]
    r14 = 0x7fff001feec0;

    // 0x140043bba: mov rcx, r14
    rcx = v4637;

    // 0x14027c200: mov rax, rcx
    rax = v4639;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee00;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t122;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t123;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t124;
    *(uint8_t*)0x7fff001fee4e = t125;
    *(uint8_t*)0x7fff001fee4d = t126;
    *(uint8_t*)0x7fff001fee4c = t127;
    *(uint8_t*)0x7fff001fee4b = t128;
    *(uint8_t*)0x7fff001fee4a = t129;
    *(uint8_t*)0x7fff001fee49 = t130;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t131;
    *(uint8_t*)0x7fff001fee76 = t132;
    *(uint8_t*)0x7fff001fee75 = t133;
    *(uint8_t*)0x7fff001fee74 = t134;
    *(uint8_t*)0x7fff001fee73 = t135;
    *(uint8_t*)0x7fff001fee72 = t136;
    *(uint8_t*)0x7fff001fee71 = t137;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t138;
    *(uint8_t*)0x7fff001fee96 = t139;
    *(uint8_t*)0x7fff001fee95 = t140;
    *(uint8_t*)0x7fff001fee94 = t141;
    *(uint8_t*)0x7fff001fee93 = t142;
    *(uint8_t*)0x7fff001fee92 = t143;
    *(uint8_t*)0x7fff001fee91 = t144;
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
    *(uint8_t*)0x7fff001feecf = t145;
    *(uint8_t*)0x7fff001feece = t146;
    *(uint8_t*)0x7fff001feecd = t147;
    *(uint8_t*)0x7fff001feecc = t148;
    *(uint8_t*)0x7fff001feecb = t149;
    *(uint8_t*)0x7fff001feeca = t150;
    *(uint8_t*)0x7fff001feec9 = t151;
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
    *(uint8_t*)0x7fff001fee27 = t152;
    *(uint8_t*)0x7fff001fee26 = t153;
    *(uint8_t*)0x7fff001fee25 = t154;
    *(uint8_t*)0x7fff001fee24 = t155;
    *(uint8_t*)0x7fff001fee23 = t156;
    *(uint8_t*)0x7fff001fee22 = t157;
    *(uint8_t*)0x7fff001fee21 = t158;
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
    *(uint8_t*)0x7fff001fef2f = t159;
    *(uint8_t*)0x7fff001fef2e = t160;
    *(uint8_t*)0x7fff001fef2d = t161;
    *(uint8_t*)0x7fff001fef2c = t162;
    *(uint8_t*)0x7fff001fef2b = t163;
    *(uint8_t*)0x7fff001fef2a = t164;
    *(uint8_t*)0x7fff001fef29 = t165;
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
    *(uint8_t*)0x7fff001fef3f = t166;
    *(uint8_t*)0x7fff001fef3e = t167;
    *(uint8_t*)0x7fff001fef3d = t168;
    *(uint8_t*)0x7fff001fef3c = t169;
    *(uint8_t*)0x7fff001fef3b = t170;
    *(uint8_t*)0x7fff001fef3a = t171;
    *(uint8_t*)0x7fff001fef39 = t172;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t173;
    *(uint8_t*)0x7fff001fef46 = t174;
    *(uint8_t*)0x7fff001fef45 = t175;
    *(uint8_t*)0x7fff001fef44 = t176;
    *(uint8_t*)0x7fff001fef43 = t177;
    *(uint8_t*)0x7fff001fef42 = t178;
    *(uint8_t*)0x7fff001fef41 = t179;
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
    *(uint8_t*)0x7fff001fef67 = t180;
    *(uint8_t*)0x7fff001fef66 = t181;
    *(uint8_t*)0x7fff001fef65 = t182;
    *(uint8_t*)0x7fff001fef64 = t183;
    *(uint8_t*)0x7fff001fef63 = t184;
    *(uint8_t*)0x7fff001fef62 = t185;
    *(uint8_t*)0x7fff001fef61 = t186;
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t187;
    *(uint8_t*)0x7fff001fef96 = t188;
    *(uint8_t*)0x7fff001fef95 = t189;
    *(uint8_t*)0x7fff001fef94 = t190;
    *(uint8_t*)0x7fff001fef93 = t191;
    *(uint8_t*)0x7fff001fef92 = t192;
    *(uint8_t*)0x7fff001fef91 = t193;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t194;
    *(uint8_t*)0x7fff001fef9e = t195;
    *(uint8_t*)0x7fff001fef9d = t196;
    *(uint8_t*)0x7fff001fef9c = t197;
    *(uint8_t*)0x7fff001fef9b = t198;
    *(uint8_t*)0x7fff001fef9a = t199;
    *(uint8_t*)0x7fff001fef99 = t200;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t201;
    *(uint8_t*)0x7fff001fefb6 = t202;
    *(uint8_t*)0x7fff001fefb5 = t203;
    *(uint8_t*)0x7fff001fefb4 = t204;
    *(uint8_t*)0x7fff001fefb3 = t205;
    *(uint8_t*)0x7fff001fefb2 = t206;
    *(uint8_t*)0x7fff001fefb1 = t207;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14047b6e3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142ab0a47: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142ab0a55: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142ab0a6a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142160e99: push rbp
    *(uint8_t*)0x7fff001fee37 = t180;
    *(uint8_t*)0x7fff001fee36 = t181;
    *(uint8_t*)0x7fff001fee35 = t182;
    *(uint8_t*)0x7fff001fee34 = t183;
    *(uint8_t*)0x7fff001fee33 = t184;
    *(uint8_t*)0x7fff001fee32 = t185;
    *(uint8_t*)0x7fff001fee31 = t186;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142160eb1: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v2807;

    // 0x142160ede: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb190ec3ae8641562;

    // 0x142160f08: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x142160f39: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0xc0;
    *(uint8_t*)0x7fff001fede6 = 0xc8;
    *(uint8_t*)0x7fff001fede5 = 0x8c;
    *(uint8_t*)0x7fff001fede4 = 0xaf;
    *(uint8_t*)0x7fff001fede3 = 0x6f;
    *(uint8_t*)0x7fff001fede2 = 0x36;
    *(uint8_t*)0x7fff001fede1 = 0xbc;
    *(uint64_t*)0x7fff001fede0 = v2956;

    // 0x142160f4d: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x58;
    *(uint8_t*)0x7fff001fedf6 = 0x55;
    *(uint8_t*)0x7fff001fedf5 = 0x18;
    *(uint8_t*)0x7fff001fedf4 = 0xc1;
    *(uint8_t*)0x7fff001fedf3 = 0x42;
    *(uint8_t*)0x7fff001fedf2 = 0xc0;
    *(uint8_t*)0x7fff001fedf1 = 0x79;
    *(uint64_t*)0x7fff001fedf0 = v2822;

    // 0x142160f61: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x4;
    *(uint8_t*)0x7fff001fede9 = 0x3b;
    *(uint64_t*)0x7fff001fede8 = v3007;

    // 0x142160fff: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t208;
    *(uint8_t*)0x7fff001fedd6 = t209;
    *(uint8_t*)0x7fff001fedd5 = t210;
    *(uint8_t*)0x7fff001fedd4 = t211;
    *(uint8_t*)0x7fff001fedd3 = t212;
    *(uint8_t*)0x7fff001fedd2 = t213;
    *(uint8_t*)0x7fff001fedd1 = t214;
    *(uint64_t*)0x7fff001fedd0 = v2820;

    // 0x142161042: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t215;
    *(uint8_t*)0x7fff001fedde = t216;
    *(uint8_t*)0x7fff001feddd = t217;
    *(uint8_t*)0x7fff001feddc = t218;
    *(uint8_t*)0x7fff001feddb = t219;
    *(uint8_t*)0x7fff001fedda = t220;
    *(uint8_t*)0x7fff001fedd9 = t221;
    *(uint64_t*)0x7fff001fedd8 = v3277;

    // 0x142161096: cmp r8, rax
    *(bytes<0>*)<sym> = t222;

    // 0x1421610c9: and r8d, edx
    *(bytes<0>*)<sym> = t223;

    // 0x1421610cf: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t224;
    *(uint8_t*)0x7fff001fee06 = t225;
    *(uint8_t*)0x7fff001fee05 = t226;
    *(uint8_t*)0x7fff001fee04 = t227;
    *(uint8_t*)0x7fff001fee03 = t228;
    *(uint8_t*)0x7fff001fee02 = t229;
    *(uint8_t*)0x7fff001fee01 = t230;
    *(uint64_t*)0x7fff001fee00 = v3443;

    // 0x14216115c: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3614;

    // 0x142161178: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x32;
    *(uint8_t*)0x7fff001fee26 = 0xdf;
    *(uint8_t*)0x7fff001fee25 = 0x4b;
    *(uint8_t*)0x7fff001fee24 = 0x60;
    *(uint8_t*)0x7fff001fee23 = 0x89;
    *(uint8_t*)0x7fff001fee22 = 0x8c;
    *(uint8_t*)0x7fff001fee21 = 0x98;
    *(uint64_t*)0x7fff001fee20 = v3653;

    // 0x142161189: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t231;
    *(uint8_t*)0x7fff001fee0e = t232;
    *(uint8_t*)0x7fff001fee0d = t233;
    *(uint8_t*)0x7fff001fee0c = t234;
    *(uint8_t*)0x7fff001fee0b = t235;
    *(uint8_t*)0x7fff001fee0a = t236;
    *(uint8_t*)0x7fff001fee09 = t237;
    *(uint64_t*)0x7fff001fee08 = v3668;

    // 0x142161195: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t238;
    *(uint8_t*)0x7fff001fedfe = t239;
    *(uint8_t*)0x7fff001fedfd = t240;
    *(uint8_t*)0x7fff001fedfc = t241;
    *(uint8_t*)0x7fff001fedfb = t242;
    *(uint8_t*)0x7fff001fedfa = t243;
    *(uint8_t*)0x7fff001fedf9 = t244;
    *(uint64_t*)0x7fff001fedf8 = v3681;

    // 0x1421611af: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3698;

    // 0x1421611b3: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t245;
    *(uint8_t*)0x7fff001fee2f = t245;

    // 0x1421611ee: mov qword ptr [rcx + r13], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x4;
    *(uint8_t*)0x7fff001ff009 = 0x3b;
    *(uint64_t*)0x7fff001ff008 = v3759;

    // 0x14216120d: cmp r15, rcx
    *(bytes<0>*)<sym> = t246;

    // 0x1421612be: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t247;
    *(uint8_t*)0x7fff001fee46 = t248;
    *(uint8_t*)0x7fff001fee45 = t249;
    *(uint8_t*)0x7fff001fee44 = t250;
    *(uint8_t*)0x7fff001fee43 = t251;
    *(uint8_t*)0x7fff001fee42 = t252;
    *(uint8_t*)0x7fff001fee41 = t253;
    *(uint64_t*)0x7fff001fee40 = v3941;

    // 0x1421612c2: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t254;
    *(uint8_t*)0x7fff001fee4e = t255;
    *(uint8_t*)0x7fff001fee4d = t256;
    *(uint8_t*)0x7fff001fee4c = t257;
    *(uint8_t*)0x7fff001fee4b = t258;
    *(uint8_t*)0x7fff001fee4a = t259;
    *(uint8_t*)0x7fff001fee49 = t260;
    *(uint64_t*)0x7fff001fee48 = v4013;

    // 0x1421612d5: mov qword ptr [r12 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t261;
    *(uint8_t*)0x7fff001fee76 = t262;
    *(uint8_t*)0x7fff001fee75 = t263;
    *(uint8_t*)0x7fff001fee74 = t264;
    *(uint8_t*)0x7fff001fee73 = t265;
    *(uint8_t*)0x7fff001fee72 = t266;
    *(uint8_t*)0x7fff001fee71 = t267;
    *(uint64_t*)0x7fff001fee70 = v4057;

    // 0x1421612dd: mov qword ptr [r12 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t268;
    *(uint8_t*)0x7fff001fef46 = t269;
    *(uint8_t*)0x7fff001fef45 = t270;
    *(uint8_t*)0x7fff001fef44 = t271;
    *(uint8_t*)0x7fff001fef43 = t272;
    *(uint8_t*)0x7fff001fef42 = t273;
    *(uint8_t*)0x7fff001fef41 = t274;
    *(uint64_t*)0x7fff001fef40 = v4076;

    // 0x142161328: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t275;
    *(uint8_t*)0x7fff001fefb6 = t276;
    *(uint8_t*)0x7fff001fefb5 = t277;
    *(uint8_t*)0x7fff001fefb4 = t278;
    *(uint8_t*)0x7fff001fefb3 = t279;
    *(uint8_t*)0x7fff001fefb2 = t280;
    *(uint8_t*)0x7fff001fefb1 = t281;
    *(uint64_t*)0x7fff001fefb0 = v4158;

    // 0x14216133a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v4177;

    // 0x142161353: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t282;
    *(uint8_t*)0x7fff001fefe6 = t283;
    *(uint8_t*)0x7fff001fefe5 = t284;
    *(uint8_t*)0x7fff001fefe4 = t285;
    *(uint8_t*)0x7fff001fefe3 = t286;
    *(uint8_t*)0x7fff001fefe2 = t287;
    *(uint8_t*)0x7fff001fefe1 = t288;
    *(uint64_t*)0x7fff001fefe0 = v4200;

    // 0x140453a3d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x3a;
    *(uint64_t*)0x7fff001fee38 = 0x140453a42;

    // 0x140453a4a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x3a;
    *(uint64_t*)0x7fff001feff8 = 0x140453a4e;

    // 0x140043b16: push r15
    *(uint8_t*)0x7fff001feff7 = t289;
    *(uint8_t*)0x7fff001feff6 = t290;
    *(uint8_t*)0x7fff001feff5 = t291;
    *(uint8_t*)0x7fff001feff4 = t292;
    *(uint8_t*)0x7fff001feff3 = t293;
    *(uint8_t*)0x7fff001feff2 = t294;
    *(uint8_t*)0x7fff001feff1 = t295;
    *(uint64_t*)0x7fff001feff0 = v4327;

    // 0x140043b18: push r14
    *(uint8_t*)0x7fff001fefef = t296;
    *(uint8_t*)0x7fff001fefee = t297;
    *(uint8_t*)0x7fff001fefed = t298;
    *(uint8_t*)0x7fff001fefec = t299;
    *(uint8_t*)0x7fff001fefeb = t300;
    *(uint8_t*)0x7fff001fefea = t301;
    *(uint8_t*)0x7fff001fefe9 = t302;
    *(uint64_t*)0x7fff001fefe8 = v4303;

    // 0x140043b1a: push r13
    *(uint8_t*)0x7fff001fefe7 = t303;
    *(uint8_t*)0x7fff001fefe6 = t304;
    *(uint8_t*)0x7fff001fefe5 = t305;
    *(uint8_t*)0x7fff001fefe4 = t306;
    *(uint8_t*)0x7fff001fefe3 = t307;
    *(uint8_t*)0x7fff001fefe2 = t308;
    *(uint8_t*)0x7fff001fefe1 = t309;
    *(uint64_t*)0x7fff001fefe0 = v4325;

    // 0x140043b1c: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v4301;

    // 0x140043b1e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t310;
    *(uint8_t*)0x7fff001fefd6 = t311;
    *(uint8_t*)0x7fff001fefd5 = t312;
    *(uint8_t*)0x7fff001fefd4 = t313;
    *(uint8_t*)0x7fff001fefd3 = t314;
    *(uint8_t*)0x7fff001fefd2 = t315;
    *(uint8_t*)0x7fff001fefd1 = t316;
    *(uint64_t*)0x7fff001fefd0 = v4311;

    // 0x140043b1f: push rdi
    *(uint8_t*)0x7fff001fefcf = t317;
    *(uint8_t*)0x7fff001fefce = t318;
    *(uint8_t*)0x7fff001fefcd = t319;
    *(uint8_t*)0x7fff001fefcc = t320;
    *(uint8_t*)0x7fff001fefcb = t321;
    *(uint8_t*)0x7fff001fefca = t322;
    *(uint8_t*)0x7fff001fefc9 = t323;
    *(uint64_t*)0x7fff001fefc8 = v4343;

    // 0x140043b20: push rbx
    *(uint8_t*)0x7fff001fefc7 = t324;
    *(uint8_t*)0x7fff001fefc6 = t325;
    *(uint8_t*)0x7fff001fefc5 = t326;
    *(uint8_t*)0x7fff001fefc4 = t327;
    *(uint8_t*)0x7fff001fefc3 = t328;
    *(uint8_t*)0x7fff001fefc2 = t329;
    *(uint8_t*)0x7fff001fefc1 = t330;
    *(uint64_t*)0x7fff001fefc0 = v4341;

    // 0x140043b28: movdqa xmmword ptr [rsp + 0x120], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x140043b32: movdqa xmmword ptr [rsp + 0x110], xmm9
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

    // 0x140043b3c: movdqa xmmword ptr [rsp + 0x100], xmm8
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

    // 0x140043b46: movdqa xmmword ptr [rsp + 0xf0], xmm7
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

    // 0x140043b4f: movdqa xmmword ptr [rsp + 0xe0], xmm6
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

    // 0x140043bbf: call 0x14027c200
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x4;
    *(uint8_t*)0x7fff001fee89 = 0x3b;
    *(uint64_t*)0x7fff001fee88 = 0x140043bc4;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t331;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t332;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee87 = t333;
    *(uint8_t*)0x7fff001fee86 = t334;
    *(uint8_t*)0x7fff001fee85 = t335;
    *(uint8_t*)0x7fff001fee84 = t336;
    *(uint8_t*)0x7fff001fee83 = t337;
    *(uint8_t*)0x7fff001fee82 = t338;
    *(uint8_t*)0x7fff001fee81 = t339;
    *(uint64_t*)0x7fff001fee80 = v4558;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x1;
    *(uint8_t*)0x7fff001fee7b = 0x40;
    *(uint8_t*)0x7fff001fee7a = 0x27;
    *(uint8_t*)0x7fff001fee79 = 0xc3;
    *(uint64_t*)0x7fff001fee78 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee77 = 0x1;
    *(uint8_t*)0x7fff001fee76 = 0x1;
    *(uint8_t*)0x7fff001fee75 = 0x1;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x1;
    *(uint8_t*)0x7fff001fee72 = 0x1;
    *(uint8_t*)0x7fff001fee71 = 0x1;
    *(uint64_t*)0x7fff001fee70 = v4664;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee6f = t340;
    *(uint8_t*)0x7fff001fee6e = t341;
    *(uint8_t*)0x7fff001fee6d = t342;
    *(uint8_t*)0x7fff001fee6c = t343;
    *(uint8_t*)0x7fff001fee6b = t344;
    *(uint8_t*)0x7fff001fee6a = t345;
    *(uint8_t*)0x7fff001fee69 = t346;
    *(uint64_t*)0x7fff001fee68 = v4623;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v4666;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x7f;
    *(uint8_t*)0x7fff001fee5c = 0xff;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x1f;
    *(uint8_t*)0x7fff001fee59 = 0xee;
    *(uint64_t*)0x7fff001fee58 = v4639;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x7f;
    *(uint8_t*)0x7fff001fee54 = 0xff;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x1f;
    *(uint8_t*)0x7fff001fee51 = 0xee;
    *(uint64_t*)0x7fff001fee50 = v4660;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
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

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x27;
    *(uint8_t*)0x7fff001fee19 = 0xc3;
    *(uint64_t*)0x7fff001fee18 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee17 = t347;
    *(uint8_t*)0x7fff001fee16 = t348;
    *(uint8_t*)0x7fff001fee15 = t349;
    *(uint8_t*)0x7fff001fee14 = t350;
    *(uint8_t*)0x7fff001fee13 = t351;
    *(uint8_t*)0x7fff001fee12 = t352;
    *(uint8_t*)0x7fff001fee11 = t353;
    *(uint64_t*)0x7fff001fee10 = v4560;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x3;
    *(uint8_t*)0x7fff001fee01 = 0x6;
    *(uint32_t*)0x7fff001fee00 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee07 = 0x2;
    *(uint8_t*)0x7fff001fee06 = 0x10;
    *(uint8_t*)0x7fff001fee05 = 0x8;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee0b = 0x7f;
    *(uint8_t*)0x7fff001fee0a = 0xba;
    *(uint8_t*)0x7fff001fee09 = 0xe3;
    *(uint32_t*)0x7fff001fee08 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee0f = 0xbf;
    *(uint8_t*)0x7fff001fee0e = 0xeb;
    *(uint8_t*)0x7fff001fee0d = 0xfb;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint32_t*)0x7fff001fee0c = 0xbfebfbff;
```
