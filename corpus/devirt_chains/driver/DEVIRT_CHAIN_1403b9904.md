# Devirtualized pseudocode — chain driver_1403b9904

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b9904` |
| seed | `0x293db6e53c0aac2` |
| insns_emulated | `2052` |
| expected_insns | `318` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd7ffbe321590c2e0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 327 |
| raw mem_writes | 3998 |
| stmts after lifting | 1065 |
| constant-only writes before fold | 610 |
| constant-only writes after fold  | 610 |
| byte-stores coalesced | 57 |
| stmts killed by DCE | 183 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.31 |

## Final register state (meta.final_regs)

```
   rax = 0xd7ffbe321590b5d0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xd7ffbe321590c2e2
```

## CSE common sub-expressions

```
    t1 = (v3161 ^ v3159)
    t2 = (v3163 * v3159)
    t3 = (v3174 >> 0x3c)
    t4 = (v3183 >> 0x20)
    t5 = (v3185 >> (zext<64>(extract<7:0>(v3176)) & 0x3f))
    t6 = (v3201 ^ v3199)
    t7 = (v3203 * v3199)
    t8 = (v3214 >> 0x3c)
    t9 = (v3223 >> 0x20)
   t10 = (v3225 >> (zext<64>(extract<7:0>(v3216)) & 0x3f))
   t11 = (v3192 ^ v3170)
   t12 = (v3239 * v3159)
   t13 = (v3232 ^ v3210)
   t14 = (v3250 * v3199)
   t15 = (v3257 ^ v3246)
   t16 = (v3268 + v3261)
   t17 = (v3280 ^ v3278)
   t18 = (v3282 * v3278)
   t19 = (v3293 >> 0x3c)
   t20 = (v3302 >> 0x20)
   t21 = (v3304 >> (zext<64>(extract<7:0>(v3295)) & 0x3f))
   t22 = (v3311 ^ v3289)
   t23 = (v3318 * v3278)
   t24 = (v3325 ^ v3246)
   t25 = (v3336 ^ v3329)
   t26 = (v3347 ^ v3345)
   t27 = (v3349 * v3345)
   t28 = (v3360 >> 0x3c)
   t29 = (v3369 >> 0x20)
   t30 = (v3371 >> (zext<64>(extract<7:0>(v3362)) & 0x3f))
   t31 = (v3378 ^ v3356)
   t32 = (v3385 * v3345)
   t33 = (v3392 ^ v3246)
   t34 = (v3403 ^ v3396)
   t35 = (v3405 | v3338)
   t36 = concat(0x0, ((v3424 == 1) ? 0x1 : 0x0))
   t37 = (v3111 ^ v3428)
   t38 = (v3430 * v3428)
   t39 = (v3441 >> 0x3c)
   t40 = (v3450 >> 0x20)
   t41 = (v3452 >> (zext<64>(extract<7:0>(v3443)) & 0x3f))
   t42 = (v3459 ^ v3437)
   t43 = (v3466 * v3428)
   t44 = (v3473 ^ v3246)
   t45 = concat(0x0, ((v3499 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3505)
   t47 = (v3515 ^ v3513)
   t48 = (v3517 * v3513)
   t49 = (v3528 >> 0x3c)
   t50 = (v3537 >> 0x20)
   t51 = (v3539 >> (zext<64>(extract<7:0>(v3530)) & 0x3f))
   t52 = (v3506 * v3270)
   t53 = (v3546 ^ v3524)
   t54 = (v3557 * v3513)
   t55 = (v3570 ^ v3568)
   t56 = (v3572 * v3568)
   t57 = (v3583 >> 0x3c)
   t58 = (v3592 >> 0x20)
   t59 = (v3594 >> (zext<64>(extract<7:0>(v3585)) & 0x3f))
   t60 = (v3601 ^ v3579)
   t61 = (v3608 * v3568)
   t62 = (v3615 ^ v3564)
   t63 = (v3626 ^ v3619)
   t64 = (v3637 ^ v3635)
   t65 = (v3639 * v3635)
   t66 = (v3650 >> 0x3c)
   t67 = (v3659 >> 0x20)
   t68 = (v3661 >> (zext<64>(extract<7:0>(v3652)) & 0x3f))
   t69 = (v3668 ^ v3646)
   t70 = (v3675 * v3635)
   t71 = (v3682 ^ v3564)
   t72 = (v3693 ^ v3686)
   t73 = (v3711 - v3553)
   t74 = (v3695 | v3628)
   t75 = concat(extract<63:8>(v3628), ((v3730 == 1) ? 0x1 : 0x0))
   t76 = (v3736 ^ v3734)
   t77 = (v3738 * v3734)
   t78 = (v3749 >> 0x3c)
   t79 = (v3758 >> 0x20)
   t80 = (v3760 >> (zext<64>(extract<7:0>(v3751)) & 0x3f))
   t81 = (v3767 ^ v3745)
   t82 = (v3774 * v3734)
   t83 = concat(0x0, (0x1 & ((v3730 == 1) ? 0x1 : 0x0)))
   t84 = (v3781 ^ v3564)
   t85 = concat(0x0, ((v3825 == 1) ? 0x1 : 0x0))
   t86 = (v3501 ^ v3829)
   t87 = (v3831 * v3829)
   t88 = (v3842 >> 0x3c)
   t89 = (v3851 >> 0x20)
   t90 = (v3853 >> (zext<64>(extract<7:0>(v3844)) & 0x3f))
   t91 = (v3860 ^ v3838)
   t92 = (v3867 * v3829)
   t93 = (v3874 ^ v3564)
   t94 = (v3878 - v3553)
   t95 = (v3553 + v2710)
   t96 = zext<?>(v3926)
   t97 = zext<?>(v3929)
   t98 = (v3885 - v3721)
   t99 = (v3945 + v3937)
  t100 = (v3893 + v3721)
  t101 = (v3963 + v3955)
  t102 = (v3947 * v3930)
  t103 = (v3965 + v3973)
  t104 = (v3909 + v3977)
  t105 = (v3901 - v3903)
  t106 = (v4015 * v4032)
  t107 = (v4039 + v3903)
  t108 = (v4064 * v4032)
  t109 = (v4072 + v3152)
  t110 = (v3930 | v3704)
  t111 = (v3905 - v3907)
  t112 = (v4102 * v4095)
  t113 = (v4110 + v3907)
  t114 = (v4133 * v4095)
  t115 = (v4139 + v4135)
  t116 = (v4141 + v3985)
  t117 = extract<63:56>(v2048)
  t118 = extract<55:48>(v2048)
  t119 = extract<47:40>(v2048)
  t120 = extract<39:32>(v2048)
  t121 = extract<31:24>(v2048)
  t122 = extract<23:16>(v2048)
  t123 = extract<15:8>(v2048)
  t124 = extract<63:56>(v2050)
  t125 = extract<55:48>(v2050)
  t126 = extract<47:40>(v2050)
  t127 = extract<39:32>(v2050)
  t128 = extract<31:24>(v2050)
  t129 = extract<23:16>(v2050)
  t130 = extract<15:8>(v2050)
  t131 = extract<63:56>(v2054)
  t132 = extract<55:48>(v2054)
  t133 = extract<47:40>(v2054)
  t134 = extract<39:32>(v2054)
  t135 = extract<31:24>(v2054)
  t136 = extract<23:16>(v2054)
  t137 = extract<15:8>(v2054)
  t138 = extract<63:56>(v2058)
  t139 = extract<55:48>(v2058)
  t140 = extract<47:40>(v2058)
  t141 = extract<39:32>(v2058)
  t142 = extract<31:24>(v2058)
  t143 = extract<23:16>(v2058)
  t144 = extract<15:8>(v2058)
  t145 = extract<63:56>(v2056)
  t146 = extract<55:48>(v2056)
  t147 = extract<47:40>(v2056)
  t148 = extract<39:32>(v2056)
  t149 = extract<31:24>(v2056)
  t150 = extract<23:16>(v2056)
  t151 = extract<15:8>(v2056)
  t152 = extract<63:56>(v2051)
  t153 = extract<55:48>(v2051)
  t154 = extract<47:40>(v2051)
  t155 = extract<39:32>(v2051)
  t156 = extract<31:24>(v2051)
  t157 = extract<23:16>(v2051)
  t158 = extract<15:8>(v2051)
  t159 = extract<63:56>(v2053)
  t160 = extract<55:48>(v2053)
  t161 = extract<47:40>(v2053)
  t162 = extract<39:32>(v2053)
  t163 = extract<31:24>(v2053)
  t164 = extract<23:16>(v2053)
  t165 = extract<15:8>(v2053)
  t166 = extract<63:56>(v2055)
  t167 = extract<55:48>(v2055)
  t168 = extract<47:40>(v2055)
  t169 = extract<39:32>(v2055)
  t170 = extract<31:24>(v2055)
  t171 = extract<23:16>(v2055)
  t172 = extract<15:8>(v2055)
  t173 = extract<63:56>(v2057)
  t174 = extract<55:48>(v2057)
  t175 = extract<47:40>(v2057)
  t176 = extract<39:32>(v2057)
  t177 = extract<31:24>(v2057)
  t178 = extract<23:16>(v2057)
  t179 = extract<15:8>(v2057)
  t180 = extract<63:56>(v2403)
  t181 = extract<55:48>(v2403)
  t182 = extract<47:40>(v2403)
  t183 = extract<39:32>(v2403)
  t184 = extract<31:24>(v2403)
  t185 = extract<23:16>(v2403)
  t186 = extract<15:8>(v2403)
  t187 = extract<63:56>(v2059)
  t188 = extract<55:48>(v2059)
  t189 = extract<47:40>(v2059)
  t190 = extract<39:32>(v2059)
  t191 = extract<31:24>(v2059)
  t192 = extract<23:16>(v2059)
  t193 = extract<15:8>(v2059)
  t194 = extract<63:56>(v2049)
  t195 = extract<55:48>(v2049)
  t196 = extract<47:40>(v2049)
  t197 = extract<39:32>(v2049)
  t198 = extract<31:24>(v2049)
  t199 = extract<23:16>(v2049)
  t200 = extract<15:8>(v2049)
  t201 = (v3477 - v3484)
  t202 = (extract<31:0>(v3503) & extract<31:0>(v3426))
  t203 = (v3803 - v3810)
  t204 = zext<?>(v3800)
  t205 = (extract<31:0>(v3827) & v3926)
  t206 = extract<63:56>(v3977)
  t207 = extract<55:48>(v3977)
  t208 = extract<47:40>(v3977)
  t209 = extract<39:32>(v3977)
  t210 = extract<31:24>(v3977)
  t211 = extract<23:16>(v3977)
  t212 = extract<15:8>(v3977)
  t213 = extract<63:56>(v4043)
  t214 = extract<55:48>(v4043)
  t215 = extract<47:40>(v4043)
  t216 = extract<39:32>(v4043)
  t217 = extract<31:24>(v4043)
  t218 = extract<23:16>(v4043)
  t219 = extract<15:8>(v4043)
  t220 = extract<63:56>(v4076)
  t221 = extract<55:48>(v4076)
  t222 = extract<47:40>(v4076)
  t223 = extract<39:32>(v4076)
  t224 = extract<31:24>(v4076)
  t225 = extract<23:16>(v4076)
  t226 = extract<15:8>(v4076)
  t227 = extract<63:56>(v4114)
  t228 = extract<55:48>(v4114)
  t229 = extract<47:40>(v4114)
  t230 = extract<39:32>(v4114)
  t231 = extract<31:24>(v4114)
  t232 = extract<23:16>(v4114)
  t233 = extract<15:8>(v4114)
  t234 = extract<7:0>(v4215)
  t235 = (0x2 * extract<7:0>(v4215))
  t236 = (0x3 * extract<7:0>(v4215))
  t237 = (0x4 * extract<7:0>(v4215))
  t238 = (0x5 * extract<7:0>(v4215))
  t239 = (0x6 * extract<7:0>(v4215))
  t240 = (0x7 * extract<7:0>(v4215))
  t241 = (0x8 * extract<7:0>(v4215))
  t242 = (0x9 * extract<7:0>(v4215))
  t243 = (0xa * extract<7:0>(v4215))
  t244 = (0xb * extract<7:0>(v4215))
  t245 = (0xc * extract<7:0>(v4215))
  t246 = (0xd * extract<7:0>(v4215))
  t247 = (0xe * extract<7:0>(v4215))
  t248 = (0xf * extract<7:0>(v4215))
  t249 = (0x10 * extract<7:0>(v4215))
  t250 = (0x11 * extract<7:0>(v4215))
  t251 = (0x12 * extract<7:0>(v4215))
  t252 = (0x13 * extract<7:0>(v4215))
  t253 = (0x14 * extract<7:0>(v4215))
  t254 = (0x15 * extract<7:0>(v4215))
  t255 = (0x16 * extract<7:0>(v4215))
  t256 = (0x17 * extract<7:0>(v4215))
  t257 = (0x18 * extract<7:0>(v4215))
  t258 = (0x19 * extract<7:0>(v4215))
  t259 = (0x1a * extract<7:0>(v4215))
  t260 = (0x1b * extract<7:0>(v4215))
  t261 = (0x1c * extract<7:0>(v4215))
  t262 = (0x1d * extract<7:0>(v4215))
  t263 = (0x1e * extract<7:0>(v4215))
  t264 = (0x1f * extract<7:0>(v4215))
  t265 = (0x20 * extract<7:0>(v4215))
  t266 = (0x21 * extract<7:0>(v4215))
  t267 = (0x22 * extract<7:0>(v4215))
  t268 = (0x23 * extract<7:0>(v4215))
  t269 = (0x24 * extract<7:0>(v4215))
  t270 = (0x25 * extract<7:0>(v4215))
  t271 = (0x26 * extract<7:0>(v4215))
  t272 = (0x27 * extract<7:0>(v4215))
  t273 = (0x28 * extract<7:0>(v4215))
  t274 = (0x29 * extract<7:0>(v4215))
  t275 = (0x2a * extract<7:0>(v4215))
  t276 = (0x2b * extract<7:0>(v4215))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140089a99: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1400d2a6f: mov rbp, rsp
    rbp = v2783;

    // 0x1400d2a76: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1400d2a7e: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1400d2a86: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v2744;

    // 0x1400d2ab2: mov rdi, rsi
    rdi = v2842;

    // 0x1400d2ad9: mov r10, rcx
    r10 = v2875;

    // 0x1400d2ade: mov r9, rdx
    r9 = v2807;

    // 0x1400d2b05: imul r10, rdi
    r10 = v2883;

    // 0x1400d2b0d: mov rbx, rdi
    rbx = v2844;

    // 0x1400d2b10: mov rdi, rax
    rdi = v2885;

    // 0x1400d2b13: mov rax, r9
    rax = v2887;

    // 0x1400d2b24: add rsi, rdi
    rsi = v2982;

    // 0x1400d2b27: add rax, rsi
    rax = v2986;

    // 0x1400d2b34: mov rdx, rax
    rdx = v2994;

    // 0x1400d2b44: mov rdi, rax
    rdi = v2994;

    // 0x1400d2b4a: add rdi, rdi
    rdi = v3017;

    // 0x1400d2b4d: add rcx, rax
    rcx = v3013;

    // 0x1400d2b50: mov r11, rcx
    r11 = v3032;

    // 0x1400d2b56: sub rcx, rdi
    rcx = v3032;

    // 0x1400d2b59: mov r9, rax
    r9 = v2994;

    // 0x1400d2b77: mov r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x1400d2ba1: mov rdx, r10
    rdx = v3111;

    // 0x1400d2ba4: xor rdx, rax
    rdx = t1;

    // 0x1400d2ba7: imul rdx, rax
    rdx = t2;

    // 0x1400d2bab: mov rcx, rdx
    rcx = v3170;

    // 0x1400d2bae: shr rcx, 0x3c
    rcx = t3;

    // 0x1400d2bb2: mov r11, rdx
    r11 = v3170;

    // 0x1400d2bb5: shr r11, 0x20
    r11 = t4;

    // 0x1400d2bb9: shr r11, cl
    r11 = t5;

    // 0x1400d2bc6: mov rdi, r10
    rdi = v3111;

    // 0x1400d2bc9: xor rdi, rsi
    rdi = t6;

    // 0x1400d2bcc: imul rdi, rsi
    rdi = t7;

    // 0x1400d2bd0: mov rcx, rdi
    rcx = v3210;

    // 0x1400d2bd3: shr rcx, 0x3c
    rcx = t8;

    // 0x1400d2bd7: mov r15, rdi
    r15 = v3210;

    // 0x1400d2bda: shr r15, 0x20
    r15 = t9;

    // 0x1400d2bde: shr r15, cl
    r15 = t10;

    // 0x1400d2be1: xor r11, rdx
    r11 = t11;

    // 0x1400d2be4: imul r11, rax
    r11 = t12;

    // 0x1400d2be8: xor r15, rdi
    r15 = t13;

    // 0x1400d2beb: imul r15, rsi
    r15 = t14;

    // 0x1400d2bef: xor r15, r11
    r15 = t15;

    // 0x1400d2bfc: add r14, r15
    r14 = t16;

    // 0x1400d2c09: mov rdx, r10
    rdx = v3111;

    // 0x1400d2c0c: xor rdx, rax
    rdx = t17;

    // 0x1400d2c0f: imul rdx, rax
    rdx = t18;

    // 0x1400d2c13: mov rcx, rdx
    rcx = v3289;

    // 0x1400d2c16: shr rcx, 0x3c
    rcx = t19;

    // 0x1400d2c1a: mov rsi, rdx
    rsi = v3289;

    // 0x1400d2c1d: shr rsi, 0x20
    rsi = t20;

    // 0x1400d2c21: shr rsi, cl
    rsi = t21;

    // 0x1400d2c24: xor rsi, rdx
    rsi = t22;

    // 0x1400d2c27: imul rsi, rax
    rsi = t23;

    // 0x1400d2c2b: xor rsi, r11
    rsi = t24;

    // 0x1400d2c38: xor rax, rsi
    rax = t25;

    // 0x1400d2c45: mov rsi, r10
    rsi = v3111;

    // 0x1400d2c48: xor rsi, rdx
    rsi = t26;

    // 0x1400d2c4b: imul rsi, rdx
    rsi = t27;

    // 0x1400d2c4f: mov rcx, rsi
    rcx = v3356;

    // 0x1400d2c52: shr rcx, 0x3c
    rcx = t28;

    // 0x1400d2c56: mov rdi, rsi
    rdi = v3356;

    // 0x1400d2c59: shr rdi, 0x20
    rdi = t29;

    // 0x1400d2c5d: shr rdi, cl
    rdi = t30;

    // 0x1400d2c60: xor rdi, rsi
    rdi = t31;

    // 0x1400d2c63: imul rdi, rdx
    rdi = t32;

    // 0x1400d2c67: xor rdi, r11
    rdi = t33;

    // 0x1400d2c74: xor rcx, rdi
    rcx = t34;

    // 0x1400d2c79: or rcx, rax
    rcx = t35;

    // 0x1400d2c7c: sete dl
    rdx = t36;

    // 0x1400d2c89: xor r10, rax
    r10 = t37;

    // 0x1400d2c8c: imul r10, rax
    r10 = t38;

    // 0x1400d2c90: mov rcx, r10
    rcx = v3437;

    // 0x1400d2c93: shr rcx, 0x3c
    rcx = t39;

    // 0x1400d2c97: mov rsi, r10
    rsi = v3437;

    // 0x1400d2c9a: shr rsi, 0x20
    rsi = t40;

    // 0x1400d2c9e: shr rsi, cl
    rsi = t41;

    // 0x1400d2ca1: xor rsi, r10
    rsi = t42;

    // 0x1400d2ca4: imul rsi, rax
    rsi = t43;

    // 0x1400d2ca8: xor rsi, r11
    rsi = t44;

    // 0x1400d2cbb: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1400d2cc3: sete r10b
    r10 = t45;

    // 0x1400d2cc7: and r10d, edx
    r10 = t46;

    // 0x1400d2cd4: mov rsi, rax
    rsi = v3501;

    // 0x1400d2cd7: xor rsi, rdx
    rsi = t47;

    // 0x1400d2cda: imul rsi, rdx
    rsi = t48;

    // 0x1400d2cde: mov rcx, rsi
    rcx = v3524;

    // 0x1400d2ce1: shr rcx, 0x3c
    rcx = t49;

    // 0x1400d2ce5: mov r15, rsi
    r15 = v3524;

    // 0x1400d2ce8: shr r15, 0x20
    r15 = t50;

    // 0x1400d2cec: shr r15, cl
    r15 = t51;

    // 0x1400d2cef: imul r10, r14
    r10 = t52;

    // 0x1400d2cf3: xor r15, rsi
    r15 = t53;

    // 0x1400d2cf6: imul r15, rdx
    r15 = t54;

    // 0x1400d2d04: mov rsi, rax
    rsi = v3501;

    // 0x1400d2d07: xor rsi, rdx
    rsi = t55;

    // 0x1400d2d0a: imul rsi, rdx
    rsi = t56;

    // 0x1400d2d0e: mov rcx, rsi
    rcx = v3579;

    // 0x1400d2d11: shr rcx, 0x3c
    rcx = t57;

    // 0x1400d2d15: mov rdi, rsi
    rdi = v3579;

    // 0x1400d2d18: shr rdi, 0x20
    rdi = t58;

    // 0x1400d2d1c: shr rdi, cl
    rdi = t59;

    // 0x1400d2d1f: xor rdi, rsi
    rdi = t60;

    // 0x1400d2d22: imul rdi, rdx
    rdi = t61;

    // 0x1400d2d26: xor rdi, r15
    rdi = t62;

    // 0x1400d2d33: xor rsi, rdi
    rsi = t63;

    // 0x1400d2d40: mov rdi, rax
    rdi = v3501;

    // 0x1400d2d43: xor rdi, rdx
    rdi = t64;

    // 0x1400d2d46: imul rdi, rdx
    rdi = t65;

    // 0x1400d2d4a: mov rcx, rdi
    rcx = v3646;

    // 0x1400d2d4d: shr rcx, 0x3c
    rcx = t66;

    // 0x1400d2d51: mov r11, rdi
    r11 = v3646;

    // 0x1400d2d54: shr r11, 0x20
    r11 = t67;

    // 0x1400d2d58: shr r11, cl
    r11 = t68;

    // 0x1400d2d5b: xor r11, rdi
    r11 = t69;

    // 0x1400d2d5e: imul r11, rdx
    r11 = t70;

    // 0x1400d2d62: xor r11, r15
    r11 = t71;

    // 0x1400d2d6f: xor rcx, r11
    rcx = t72;

    // 0x1400d2d82: sub rdx, r10
    rdx = t73;

    // 0x1400d2d85: imul rdx, r14
    rdx = v3713;

    // 0x1400d2d89: or rcx, rsi
    rcx = t74;

    // 0x1400d2d8c: sete sil
    rsi = t75;

    // 0x1400d2d9a: mov r13, rax
    r13 = v3501;

    // 0x1400d2d9d: xor r13, rdi
    r13 = t76;

    // 0x1400d2da0: imul r13, rdi
    r13 = t77;

    // 0x1400d2da4: mov rcx, r13
    rcx = v3745;

    // 0x1400d2da7: shr rcx, 0x3c
    rcx = t78;

    // 0x1400d2dab: mov r11, r13
    r11 = v3745;

    // 0x1400d2dae: shr r11, 0x20
    r11 = t79;

    // 0x1400d2db2: shr r11, cl
    r11 = t80;

    // 0x1400d2db5: xor r11, r13
    r11 = t81;

    // 0x1400d2db8: imul r11, rdi
    r11 = t82;

    // 0x1400d2dbc: and bl, sil
    rbx = t83;

    // 0x1400d2dc3: xor r11, r15
    r11 = t84;

    // 0x1400d2dd6: sete r13b
    r13 = t85;

    // 0x1400d2de4: xor rax, rsi
    rax = t86;

    // 0x1400d2de7: imul rax, rsi
    rax = t87;

    // 0x1400d2deb: mov rcx, rax
    rcx = v3838;

    // 0x1400d2dee: shr rcx, 0x3c
    rcx = t88;

    // 0x1400d2df2: mov r11, rax
    r11 = v3838;

    // 0x1400d2df5: shr r11, 0x20
    r11 = t89;

    // 0x1400d2df9: shr r11, cl
    r11 = t90;

    // 0x1400d2dfc: xor r11, rax
    r11 = t91;

    // 0x1400d2dff: imul r11, rsi
    r11 = t92;

    // 0x1400d2e03: xor r11, r15
    r11 = t93;

    // 0x1400d2e06: sub r11, r10
    r11 = t94;

    // 0x1400d2e09: add r10, qword ptr [r12]
    r10 = t95;

    // 0x1400d2e0d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1400d2e12: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x1400d2e1a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1400d2e22: mov r15, qword ptr [r12 + 0x198]
    r15 = v2729;

    // 0x1400d2e2a: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1400d2e36: mov r8, qword ptr [rbp - 0x20]
    r8 = v2943;

    // 0x1400d2e3e: movzx ebx, byte ptr [rbp - 0x10]
    rbx = t96;

    // 0x1400d2e42: and r13d, ebx
    r13 = t97;

    // 0x1400d2e45: sub r11, rdx
    r11 = t98;

    // 0x1400d2e52: add rbx, r11
    rbx = t99;

    // 0x1400d2e55: add r10, rdx
    r10 = t100;

    // 0x1400d2e62: add rdx, r10
    rdx = t101;

    // 0x1400d2e65: imul rbx, r13
    rbx = t102;

    // 0x1400d2e69: add rdx, rbx
    rdx = t103;

    // 0x1400d2e6c: add rsi, rdx
    rsi = t104;

    // 0x1400d2e73: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2809;

    // 0x1400d2e7c: sub rax, rdi
    rax = t105;

    // 0x1400d2e85: or rdx, r13
    rdx = v3930;

    // 0x1400d2e88: imul rax, rdx
    rax = t106;

    // 0x1400d2e8c: add rax, rdi
    rax = t107;

    // 0x1400d2e94: mov rax, qword ptr [rbp - 0x28]
    rax = v2807;

    // 0x1400d2e9b: imul rax, rdx
    rax = t108;

    // 0x1400d2e9f: add rax, r9
    rax = t109;

    // 0x1400d2eaa: or r13, r14
    r13 = t110;

    // 0x1400d2ead: sub rcx, r15
    rcx = t111;

    // 0x1400d2eb0: imul rcx, r13
    rcx = t112;

    // 0x1400d2eb4: add rcx, r15
    rcx = t113;

    // 0x1400d2ec9: imul rax, r13
    rax = t114;

    // 0x1400d2ed7: add rcx, rax
    rcx = t115;

    // 0x1400d2eda: add rcx, rsi
    rcx = t116;

    // 0x1400d2ee1: pop rbp
    rbp = v2057;

    // 0x1403a23fe: mov rsp, r12
    rsp = v2673;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4043;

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
    rax = v4076;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v4114;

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

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a240e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t117;
    *(uint8_t*)0x7fff001fee4e = t118;
    *(uint8_t*)0x7fff001fee4d = t119;
    *(uint8_t*)0x7fff001fee4c = t120;
    *(uint8_t*)0x7fff001fee4b = t121;
    *(uint8_t*)0x7fff001fee4a = t122;
    *(uint8_t*)0x7fff001fee49 = t123;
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
    *(uint8_t*)0x7fff001fee77 = t124;
    *(uint8_t*)0x7fff001fee76 = t125;
    *(uint8_t*)0x7fff001fee75 = t126;
    *(uint8_t*)0x7fff001fee74 = t127;
    *(uint8_t*)0x7fff001fee73 = t128;
    *(uint8_t*)0x7fff001fee72 = t129;
    *(uint8_t*)0x7fff001fee71 = t130;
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
    *(uint8_t*)0x7fff001fee97 = t131;
    *(uint8_t*)0x7fff001fee96 = t132;
    *(uint8_t*)0x7fff001fee95 = t133;
    *(uint8_t*)0x7fff001fee94 = t134;
    *(uint8_t*)0x7fff001fee93 = t135;
    *(uint8_t*)0x7fff001fee92 = t136;
    *(uint8_t*)0x7fff001fee91 = t137;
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
    *(uint8_t*)0x7fff001feecf = t138;
    *(uint8_t*)0x7fff001feece = t139;
    *(uint8_t*)0x7fff001feecd = t140;
    *(uint8_t*)0x7fff001feecc = t141;
    *(uint8_t*)0x7fff001feecb = t142;
    *(uint8_t*)0x7fff001feeca = t143;
    *(uint8_t*)0x7fff001feec9 = t144;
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
    *(uint8_t*)0x7fff001fee27 = t145;
    *(uint8_t*)0x7fff001fee26 = t146;
    *(uint8_t*)0x7fff001fee25 = t147;
    *(uint8_t*)0x7fff001fee24 = t148;
    *(uint8_t*)0x7fff001fee23 = t149;
    *(uint8_t*)0x7fff001fee22 = t150;
    *(uint8_t*)0x7fff001fee21 = t151;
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
    *(uint8_t*)0x7fff001fef2f = t152;
    *(uint8_t*)0x7fff001fef2e = t153;
    *(uint8_t*)0x7fff001fef2d = t154;
    *(uint8_t*)0x7fff001fef2c = t155;
    *(uint8_t*)0x7fff001fef2b = t156;
    *(uint8_t*)0x7fff001fef2a = t157;
    *(uint8_t*)0x7fff001fef29 = t158;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t159;
    *(uint8_t*)0x7fff001fef3e = t160;
    *(uint8_t*)0x7fff001fef3d = t161;
    *(uint8_t*)0x7fff001fef3c = t162;
    *(uint8_t*)0x7fff001fef3b = t163;
    *(uint8_t*)0x7fff001fef3a = t164;
    *(uint8_t*)0x7fff001fef39 = t165;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t166;
    *(uint8_t*)0x7fff001fef46 = t167;
    *(uint8_t*)0x7fff001fef45 = t168;
    *(uint8_t*)0x7fff001fef44 = t169;
    *(uint8_t*)0x7fff001fef43 = t170;
    *(uint8_t*)0x7fff001fef42 = t171;
    *(uint8_t*)0x7fff001fef41 = t172;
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
    *(uint8_t*)0x7fff001fef67 = t173;
    *(uint8_t*)0x7fff001fef66 = t174;
    *(uint8_t*)0x7fff001fef65 = t175;
    *(uint8_t*)0x7fff001fef64 = t176;
    *(uint8_t*)0x7fff001fef63 = t177;
    *(uint8_t*)0x7fff001fef62 = t178;
    *(uint8_t*)0x7fff001fef61 = t179;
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
    *(uint8_t*)0x7fff001fef97 = t180;
    *(uint8_t*)0x7fff001fef96 = t181;
    *(uint8_t*)0x7fff001fef95 = t182;
    *(uint8_t*)0x7fff001fef94 = t183;
    *(uint8_t*)0x7fff001fef93 = t184;
    *(uint8_t*)0x7fff001fef92 = t185;
    *(uint8_t*)0x7fff001fef91 = t186;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t187;
    *(uint8_t*)0x7fff001fef9e = t188;
    *(uint8_t*)0x7fff001fef9d = t189;
    *(uint8_t*)0x7fff001fef9c = t190;
    *(uint8_t*)0x7fff001fef9b = t191;
    *(uint8_t*)0x7fff001fef9a = t192;
    *(uint8_t*)0x7fff001fef99 = t193;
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
    *(uint8_t*)0x7fff001fefb7 = t194;
    *(uint8_t*)0x7fff001fefb6 = t195;
    *(uint8_t*)0x7fff001fefb5 = t196;
    *(uint8_t*)0x7fff001fefb4 = t197;
    *(uint8_t*)0x7fff001fefb3 = t198;
    *(uint8_t*)0x7fff001fefb2 = t199;
    *(uint8_t*)0x7fff001fefb1 = t200;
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

    // 0x1403b991b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140089aaa: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140089ab8: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x7b;
    *(uint8_t*)0x7fff001fefde = 0xa8;
    *(uint8_t*)0x7fff001fefdd = 0x1c;
    *(uint8_t*)0x7fff001fefdc = 0x7;
    *(uint8_t*)0x7fff001fefdb = 0xd4;
    *(uint8_t*)0x7fff001fefda = 0x31;
    *(uint8_t*)0x7fff001fefd9 = 0x57;
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140089acd: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xc9;
    *(uint8_t*)0x7fff001fefe6 = 0x6c;
    *(uint8_t*)0x7fff001fefe5 = 0x71;
    *(uint8_t*)0x7fff001fefe4 = 0xa8;
    *(uint8_t*)0x7fff001fefe3 = 0xb3;
    *(uint8_t*)0x7fff001fefe2 = 0xd5;
    *(uint8_t*)0x7fff001fefe1 = 0xa3;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1400d2a6e: push rbp
    *(uint8_t*)0x7fff001fee37 = t173;
    *(uint8_t*)0x7fff001fee36 = t174;
    *(uint8_t*)0x7fff001fee35 = t175;
    *(uint8_t*)0x7fff001fee34 = t176;
    *(uint8_t*)0x7fff001fee33 = t177;
    *(uint8_t*)0x7fff001fee32 = t178;
    *(uint8_t*)0x7fff001fee31 = t179;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1400d2a98: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2cf40b4bfc38b2e5;

    // 0x1400d2a9b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1400d2aab: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2cf40b4bfc38b2e6;

    // 0x1400d2ae1: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v2807;

    // 0x1400d2af8: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0xc9;
    *(uint8_t*)0x7fff001fee1e = 0x6c;
    *(uint8_t*)0x7fff001fee1d = 0x71;
    *(uint8_t*)0x7fff001fee1c = 0xa8;
    *(uint8_t*)0x7fff001fee1b = 0xb3;
    *(uint8_t*)0x7fff001fee1a = 0xd5;
    *(uint8_t*)0x7fff001fee19 = 0xa3;
    *(uint64_t*)0x7fff001fee18 = v2809;

    // 0x1400d2b09: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x2;
    *(uint64_t*)0x7fff001fee10 = v2943;

    // 0x1400d2b6e: cmp rcx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400d2b7f: cmp r11, rdx
    *(bytes<0>*)<sym> = v3042;

    // 0x1400d2cb8: cmp rsi, rax
    *(bytes<0>*)<sym> = t201;

    // 0x1400d2cc7: and r10d, edx
    *(bytes<0>*)<sym> = t202;

    // 0x1400d2dbf: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v3785;

    // 0x1400d2dd3: cmp r11, rcx
    *(bytes<0>*)<sym> = t203;

    // 0x1400d2e3a: mov qword ptr [r8 + rbx], r9
    *(uint8_t*)0x7fff001ff00f = 0xd7;
    *(uint8_t*)0x7fff001ff00e = 0xff;
    *(uint8_t*)0x7fff001ff00d = 0xbe;
    *(uint8_t*)0x7fff001ff00c = 0x32;
    *(uint8_t*)0x7fff001ff00b = 0x15;
    *(uint8_t*)0x7fff001ff00a = 0x90;
    *(uint8_t*)0x7fff001ff009 = 0xb5;
    *(uint64_t*)0x7fff001ff008 = v3152;

    // 0x1400d2e3e: movzx ebx, byte ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t204;

    // 0x1400d2e42: and r13d, ebx
    *(bytes<0>*)<sym> = t205;

    // 0x1400d2e6f: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t206;
    *(uint8_t*)0x7fff001fee46 = t207;
    *(uint8_t*)0x7fff001fee45 = t208;
    *(uint8_t*)0x7fff001fee44 = t209;
    *(uint8_t*)0x7fff001fee43 = t210;
    *(uint8_t*)0x7fff001fee42 = t211;
    *(uint8_t*)0x7fff001fee41 = t212;
    *(uint64_t*)0x7fff001fee40 = v3977;

    // 0x1400d2e8f: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t213;
    *(uint8_t*)0x7fff001fee4e = t214;
    *(uint8_t*)0x7fff001fee4d = t215;
    *(uint8_t*)0x7fff001fee4c = t216;
    *(uint8_t*)0x7fff001fee4b = t217;
    *(uint8_t*)0x7fff001fee4a = t218;
    *(uint8_t*)0x7fff001fee49 = t219;
    *(uint64_t*)0x7fff001fee48 = v4043;

    // 0x1400d2ea2: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t220;
    *(uint8_t*)0x7fff001fef36 = t221;
    *(uint8_t*)0x7fff001fef35 = t222;
    *(uint8_t*)0x7fff001fef34 = t223;
    *(uint8_t*)0x7fff001fef33 = t224;
    *(uint8_t*)0x7fff001fef32 = t225;
    *(uint8_t*)0x7fff001fef31 = t226;
    *(uint64_t*)0x7fff001fef30 = v4076;

    // 0x1400d2eb7: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t227;
    *(uint8_t*)0x7fff001fef66 = t228;
    *(uint8_t*)0x7fff001fef65 = t229;
    *(uint8_t*)0x7fff001fef64 = t230;
    *(uint8_t*)0x7fff001fef63 = t231;
    *(uint8_t*)0x7fff001fef62 = t232;
    *(uint8_t*)0x7fff001fef61 = t233;
    *(uint64_t*)0x7fff001fef60 = v4114;

    // 0x1403a2401: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x24;
    *(uint64_t*)0x7fff001fee38 = 0x1403a2406;

    // 0x1403a240e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x24;
    *(uint64_t*)0x7fff001feff8 = 0x1403a2412;

    // 0xd7ffbe321590b5d0: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t234;
    *(uint8_t*)0xd7ffbe321590b5d0 = t234;

    // 0xd7ffbe321590b5d2: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t235;
    *(uint8_t*)0xd7ffbe321590b5d0 = t235;

    // 0xd7ffbe321590b5d4: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t236;
    *(uint8_t*)0xd7ffbe321590b5d0 = t236;

    // 0xd7ffbe321590b5d6: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t237;
    *(uint8_t*)0xd7ffbe321590b5d0 = t237;

    // 0xd7ffbe321590b5d8: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t238;
    *(uint8_t*)0xd7ffbe321590b5d0 = t238;

    // 0xd7ffbe321590b5da: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t239;
    *(uint8_t*)0xd7ffbe321590b5d0 = t239;

    // 0xd7ffbe321590b5dc: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t240;
    *(uint8_t*)0xd7ffbe321590b5d0 = t240;

    // 0xd7ffbe321590b5de: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t241;
    *(uint8_t*)0xd7ffbe321590b5d0 = t241;

    // 0xd7ffbe321590b5e0: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t242;
    *(uint8_t*)0xd7ffbe321590b5d0 = t242;

    // 0xd7ffbe321590b5e2: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t243;
    *(uint8_t*)0xd7ffbe321590b5d0 = t243;

    // 0xd7ffbe321590b5e4: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t244;
    *(uint8_t*)0xd7ffbe321590b5d0 = t244;

    // 0xd7ffbe321590b5e6: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t245;
    *(uint8_t*)0xd7ffbe321590b5d0 = t245;

    // 0xd7ffbe321590b5e8: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t246;
    *(uint8_t*)0xd7ffbe321590b5d0 = t246;

    // 0xd7ffbe321590b5ea: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t247;
    *(uint8_t*)0xd7ffbe321590b5d0 = t247;

    // 0xd7ffbe321590b5ec: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t248;
    *(uint8_t*)0xd7ffbe321590b5d0 = t248;

    // 0xd7ffbe321590b5ee: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t249;
    *(uint8_t*)0xd7ffbe321590b5d0 = t249;

    // 0xd7ffbe321590b5f0: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t250;
    *(uint8_t*)0xd7ffbe321590b5d0 = t250;

    // 0xd7ffbe321590b5f2: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t251;
    *(uint8_t*)0xd7ffbe321590b5d0 = t251;

    // 0xd7ffbe321590b5f4: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t252;
    *(uint8_t*)0xd7ffbe321590b5d0 = t252;

    // 0xd7ffbe321590b5f6: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t253;
    *(uint8_t*)0xd7ffbe321590b5d0 = t253;

    // 0xd7ffbe321590b5f8: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t254;
    *(uint8_t*)0xd7ffbe321590b5d0 = t254;

    // 0xd7ffbe321590b5fa: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t255;
    *(uint8_t*)0xd7ffbe321590b5d0 = t255;

    // 0xd7ffbe321590b5fc: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t256;
    *(uint8_t*)0xd7ffbe321590b5d0 = t256;

    // 0xd7ffbe321590b5fe: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t257;
    *(uint8_t*)0xd7ffbe321590b5d0 = t257;

    // 0xd7ffbe321590b600: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t258;
    *(uint8_t*)0xd7ffbe321590b5d0 = t258;

    // 0xd7ffbe321590b602: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t259;
    *(uint8_t*)0xd7ffbe321590b5d0 = t259;

    // 0xd7ffbe321590b604: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t260;
    *(uint8_t*)0xd7ffbe321590b5d0 = t260;

    // 0xd7ffbe321590b606: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t261;
    *(uint8_t*)0xd7ffbe321590b5d0 = t261;

    // 0xd7ffbe321590b608: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t262;
    *(uint8_t*)0xd7ffbe321590b5d0 = t262;

    // 0xd7ffbe321590b60a: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t263;
    *(uint8_t*)0xd7ffbe321590b5d0 = t263;

    // 0xd7ffbe321590b60c: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t264;
    *(uint8_t*)0xd7ffbe321590b5d0 = t264;

    // 0xd7ffbe321590b60e: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t265;
    *(uint8_t*)0xd7ffbe321590b5d0 = t265;

    // 0xd7ffbe321590b610: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t266;
    *(uint8_t*)0xd7ffbe321590b5d0 = t266;

    // 0xd7ffbe321590b612: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t267;
    *(uint8_t*)0xd7ffbe321590b5d0 = t267;

    // 0xd7ffbe321590b614: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t268;
    *(uint8_t*)0xd7ffbe321590b5d0 = t268;

    // 0xd7ffbe321590b616: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t269;
    *(uint8_t*)0xd7ffbe321590b5d0 = t269;

    // 0xd7ffbe321590b618: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t270;
    *(uint8_t*)0xd7ffbe321590b5d0 = t270;

    // 0xd7ffbe321590b61a: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t271;
    *(uint8_t*)0xd7ffbe321590b5d0 = t271;

    // 0xd7ffbe321590b61c: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t272;
    *(uint8_t*)0xd7ffbe321590b5d0 = t272;

    // 0xd7ffbe321590b61e: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t273;
    *(uint8_t*)0xd7ffbe321590b5d0 = t273;

    // 0xd7ffbe321590b620: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t274;
    *(uint8_t*)0xd7ffbe321590b5d0 = t274;

    // 0xd7ffbe321590b622: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t275;
    *(uint8_t*)0xd7ffbe321590b5d0 = t275;

    // 0xd7ffbe321590b624: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t276;
    *(uint8_t*)0xd7ffbe321590b5d0 = t276;
```
