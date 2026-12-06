# Devirtualized pseudocode — chain driver_1403b1abb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b1abb` |
| seed | `0x7415d670b07a25db` |
| insns_emulated | `2745` |
| expected_insns | `310` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x128a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 322 |
| raw mem_writes | 5395 |
| stmts after lifting | 1055 |
| constant-only writes before fold | 645 |
| constant-only writes after fold  | 645 |
| byte-stores coalesced | 57 |
| stmts killed by DCE | 233 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.74 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x128c
```

## CSE common sub-expressions

```
    t1 = (v2892 & v2807)
    t2 = (v2807 >> 0x23)
    t3 = (v3012 & v2997)
    t4 = (v3080 >> 0x29)
    t5 = (v3103 >> 0x2a)
    t6 = zext<?>(v3122)
    t7 = (v3049 & v2997)
    t8 = (v3146 << 0x2a)
    t9 = (v3154 | v3131)
   t10 = (v3516 ^ v3514)
   t11 = (v3518 * v3514)
   t12 = (v3529 >> 0x3c)
   t13 = (v3538 >> 0x20)
   t14 = (v3540 >> (zext<64>(extract<7:0>(v3531)) & 0x3f))
   t15 = (v3547 ^ v3525)
   t16 = (v3561 * v3514)
   t17 = (v3574 ^ v3572)
   t18 = (v3576 * v3572)
   t19 = (v3587 >> 0x3c)
   t20 = (v3596 >> 0x20)
   t21 = (v3598 >> (zext<64>(extract<7:0>(v3589)) & 0x3f))
   t22 = (v3605 ^ v3583)
   t23 = (v3612 * v3572)
   t24 = (v3568 ^ v3619)
   t25 = (v3630 ^ v3623)
   t26 = (v3641 ^ v3639)
   t27 = (v3643 * v3639)
   t28 = (v3654 >> 0x3c)
   t29 = (v3663 >> 0x20)
   t30 = (v3665 >> (zext<64>(extract<7:0>(v3656)) & 0x3f))
   t31 = (v3672 ^ v3650)
   t32 = (v3679 * v3639)
   t33 = (v3686 ^ v3619)
   t34 = (v3697 ^ v3690)
   t35 = (v3699 | v3632)
   t36 = concat(extract<63:8>(v3742), ((v3747 == 1) ? 0x1 : 0x0))
   t37 = (v3753 ^ v3751)
   t38 = (v3755 * v3751)
   t39 = (v3766 >> 0x3c)
   t40 = (v3775 >> 0x20)
   t41 = (v3777 >> (zext<64>(extract<7:0>(v3768)) & 0x3f))
   t42 = (v3784 ^ v3762)
   t43 = (v3791 * v3751)
   t44 = (v3798 ^ v3619)
   t45 = concat(0x0, ((v3831 == 1) ? 0x1 : 0x0))
   t46 = (v3837 ^ v3835)
   t47 = (v3839 * v3835)
   t48 = (v3850 >> 0x3c)
   t49 = (v3859 >> 0x20)
   t50 = (v3861 >> (zext<64>(extract<7:0>(v3852)) & 0x3f))
   t51 = (v3868 ^ v3846)
   t52 = (v3875 * v3835)
   t53 = (v3882 ^ v3619)
   t54 = (v3947 + v3939)
   t55 = (v3909 - v3482)
   t56 = -(v3201)
   t57 = (v3911 - v4084)
   t58 = extract<63:56>(v2048)
   t59 = extract<55:48>(v2048)
   t60 = extract<47:40>(v2048)
   t61 = extract<39:32>(v2048)
   t62 = extract<31:24>(v2048)
   t63 = extract<23:16>(v2048)
   t64 = extract<15:8>(v2048)
   t65 = extract<63:56>(v2050)
   t66 = extract<55:48>(v2050)
   t67 = extract<47:40>(v2050)
   t68 = extract<39:32>(v2050)
   t69 = extract<31:24>(v2050)
   t70 = extract<23:16>(v2050)
   t71 = extract<15:8>(v2050)
   t72 = extract<63:56>(v2054)
   t73 = extract<55:48>(v2054)
   t74 = extract<47:40>(v2054)
   t75 = extract<39:32>(v2054)
   t76 = extract<31:24>(v2054)
   t77 = extract<23:16>(v2054)
   t78 = extract<15:8>(v2054)
   t79 = extract<63:56>(v2058)
   t80 = extract<55:48>(v2058)
   t81 = extract<47:40>(v2058)
   t82 = extract<39:32>(v2058)
   t83 = extract<31:24>(v2058)
   t84 = extract<23:16>(v2058)
   t85 = extract<15:8>(v2058)
   t86 = extract<63:56>(v2056)
   t87 = extract<55:48>(v2056)
   t88 = extract<47:40>(v2056)
   t89 = extract<39:32>(v2056)
   t90 = extract<31:24>(v2056)
   t91 = extract<23:16>(v2056)
   t92 = extract<15:8>(v2056)
   t93 = extract<63:56>(v2051)
   t94 = extract<55:48>(v2051)
   t95 = extract<47:40>(v2051)
   t96 = extract<39:32>(v2051)
   t97 = extract<31:24>(v2051)
   t98 = extract<23:16>(v2051)
   t99 = extract<15:8>(v2051)
  t100 = extract<63:56>(v2053)
  t101 = extract<55:48>(v2053)
  t102 = extract<47:40>(v2053)
  t103 = extract<39:32>(v2053)
  t104 = extract<31:24>(v2053)
  t105 = extract<23:16>(v2053)
  t106 = extract<15:8>(v2053)
  t107 = extract<63:56>(v2055)
  t108 = extract<55:48>(v2055)
  t109 = extract<47:40>(v2055)
  t110 = extract<39:32>(v2055)
  t111 = extract<31:24>(v2055)
  t112 = extract<23:16>(v2055)
  t113 = extract<15:8>(v2055)
  t114 = extract<63:56>(v2057)
  t115 = extract<55:48>(v2057)
  t116 = extract<47:40>(v2057)
  t117 = extract<39:32>(v2057)
  t118 = extract<31:24>(v2057)
  t119 = extract<23:16>(v2057)
  t120 = extract<15:8>(v2057)
  t121 = extract<63:56>(v2403)
  t122 = extract<55:48>(v2403)
  t123 = extract<47:40>(v2403)
  t124 = extract<39:32>(v2403)
  t125 = extract<31:24>(v2403)
  t126 = extract<23:16>(v2403)
  t127 = extract<15:8>(v2403)
  t128 = extract<63:56>(v2059)
  t129 = extract<55:48>(v2059)
  t130 = extract<47:40>(v2059)
  t131 = extract<39:32>(v2059)
  t132 = extract<31:24>(v2059)
  t133 = extract<23:16>(v2059)
  t134 = extract<15:8>(v2059)
  t135 = extract<63:56>(v2049)
  t136 = extract<55:48>(v2049)
  t137 = extract<47:40>(v2049)
  t138 = extract<39:32>(v2049)
  t139 = extract<31:24>(v2049)
  t140 = extract<23:16>(v2049)
  t141 = extract<15:8>(v2049)
  t142 = extract<63:56>(v3008)
  t143 = extract<55:48>(v3008)
  t144 = extract<47:40>(v3008)
  t145 = extract<39:32>(v3008)
  t146 = extract<31:24>(v3008)
  t147 = extract<23:16>(v3008)
  t148 = extract<15:8>(v3008)
  t149 = (extract<31:0>(v3105) + zext<?>(v3114))
  t150 = (v3809 - v3816)
  t151 = extract<63:56>(v3201)
  t152 = extract<55:48>(v3201)
  t153 = extract<47:40>(v3201)
  t154 = extract<39:32>(v3201)
  t155 = extract<31:24>(v3201)
  t156 = extract<23:16>(v3201)
  t157 = extract<15:8>(v3201)
  t158 = extract<63:56>(v4032)
  t159 = extract<55:48>(v4032)
  t160 = extract<47:40>(v4032)
  t161 = extract<39:32>(v4032)
  t162 = extract<31:24>(v4032)
  t163 = extract<23:16>(v4032)
  t164 = extract<15:8>(v4032)
  t165 = extract<63:56>(v4065)
  t166 = extract<55:48>(v4065)
  t167 = extract<47:40>(v4065)
  t168 = extract<39:32>(v4065)
  t169 = extract<31:24>(v4065)
  t170 = extract<23:16>(v4065)
  t171 = extract<15:8>(v4065)
  t172 = extract<63:56>(v4098)
  t173 = extract<55:48>(v4098)
  t174 = extract<47:40>(v4098)
  t175 = extract<39:32>(v4098)
  t176 = extract<31:24>(v4098)
  t177 = extract<23:16>(v4098)
  t178 = extract<15:8>(v4098)
  t179 = extract<7:0>(v4199)
  t180 = (0x2 * extract<7:0>(v4199))
  t181 = (0x3 * extract<7:0>(v4199))
  t182 = (0x4 * extract<7:0>(v4199))
  t183 = (0x5 * extract<7:0>(v4199))
  t184 = (0x6 * extract<7:0>(v4199))
  t185 = (0x7 * extract<7:0>(v4199))
  t186 = (0x8 * extract<7:0>(v4199))
  t187 = (0x9 * extract<7:0>(v4199))
  t188 = (0xa * extract<7:0>(v4199))
  t189 = (0xb * extract<7:0>(v4199))
  t190 = (0xc * extract<7:0>(v4199))
  t191 = (0xd * extract<7:0>(v4199))
  t192 = (0xe * extract<7:0>(v4199))
  t193 = (0xf * extract<7:0>(v4199))
  t194 = (0x10 * extract<7:0>(v4199))
  t195 = (0x11 * extract<7:0>(v4199))
  t196 = (0x12 * extract<7:0>(v4199))
  t197 = (0x13 * extract<7:0>(v4199))
  t198 = (0x14 * extract<7:0>(v4199))
  t199 = (0x15 * extract<7:0>(v4199))
  t200 = (0x16 * extract<7:0>(v4199))
  t201 = (0x17 * extract<7:0>(v4199))
  t202 = (0x18 * extract<7:0>(v4199))
  t203 = (0x19 * extract<7:0>(v4199))
  t204 = (0x1a * extract<7:0>(v4199))
  t205 = (0x1b * extract<7:0>(v4199))
  t206 = (0x1c * extract<7:0>(v4199))
  t207 = (0x1d * extract<7:0>(v4199))
  t208 = (0x1e * extract<7:0>(v4199))
  t209 = (0x1f * extract<7:0>(v4199))
  t210 = (0x20 * extract<7:0>(v4199))
  t211 = (0x21 * extract<7:0>(v4199))
  t212 = (0x22 * extract<7:0>(v4199))
  t213 = (0x23 * extract<7:0>(v4199))
  t214 = (0x24 * extract<7:0>(v4199))
  t215 = (0x25 * extract<7:0>(v4199))
  t216 = (0x26 * extract<7:0>(v4199))
  t217 = (0x27 * extract<7:0>(v4199))
  t218 = (0x28 * extract<7:0>(v4199))
  t219 = (0x29 * extract<7:0>(v4199))
  t220 = (0x2a * extract<7:0>(v4199))
  t221 = (0x2b * extract<7:0>(v4199))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140012e45: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ca0877: mov rbp, rsp
    rbp = v2783;

    // 0x141ca087e: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x141ca0886: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x141ca088e: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x141ca08b7: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x141ca08df: add rsi, rax
    rsi = v2841;

    // 0x141ca08f4: mov rcx, r9
    rcx = v2805;

    // 0x141ca08fa: and rax, rdi
    rax = t1;

    // 0x141ca0900: mov rcx, r9
    rcx = v2805;

    // 0x141ca090b: shr rdi, 0x23
    rdi = t2;

    // 0x141ca0913: add rdi, rcx
    rdi = v2935;

    // 0x141ca0916: mov rcx, rdi
    rcx = v2950;

    // 0x141ca0921: add rcx, rax
    rcx = v2921;

    // 0x141ca0933: mov rdx, rcx
    rdx = v2974;

    // 0x141ca0939: mov r9, r8
    r9 = v2839;

    // 0x141ca093c: lea rax, [rcx + r8]
    rax = v2839;

    // 0x141ca0940: mov r8, rax
    r8 = v3010;

    // 0x141ca0943: and r8, rsi
    r8 = t3;

    // 0x141ca0946: mov rbx, rcx
    rbx = v2974;

    // 0x141ca0950: add rbx, rbx
    rbx = v3023;

    // 0x141ca0953: sub rax, rbx
    rax = v3010;

    // 0x141ca0956: mov rbx, rcx
    rbx = v2974;

    // 0x141ca0962: mov rbx, r9
    rbx = v3008;

    // 0x141ca0965: shr rbx, 0x29
    rbx = t4;

    // 0x141ca096f: mov rbx, r9
    rbx = v3008;

    // 0x141ca0972: shr rbx, 0x2a
    rbx = t5;

    // 0x141ca097e: adc edi, ebx
    rdi = t6;

    // 0x141ca0980: and rax, rsi
    rax = t7;

    // 0x141ca0986: sbb edi, ecx
    rdi = t6;

    // 0x141ca0988: shl rdi, 0x2a
    rdi = t8;

    // 0x141ca0996: mov rbx, rdx
    rbx = v3120;

    // 0x141ca09a0: mov rcx, rbx
    rcx = v3172;

    // 0x141ca09a7: mov r8, rbx
    r8 = v3172;

    // 0x141ca09b1: or rdi, rax
    rdi = t9;

    // 0x141ca09c5: mov rsi, rdx
    rsi = v3120;

    // 0x141ca09cf: mov rcx, rsi
    rcx = v3230;

    // 0x141ca09d6: mov rbx, rsi
    rbx = v3230;

    // 0x141ca0a01: mov r14, rdx
    r14 = v3120;

    // 0x141ca0a0b: mov rcx, r14
    rcx = v3298;

    // 0x141ca0a12: mov rax, r14
    rax = v3298;

    // 0x141ca0a30: mov r14, rdx
    r14 = v3120;

    // 0x141ca0a3a: mov rcx, r14
    rcx = v3356;

    // 0x141ca0a41: mov r15, r14
    r15 = v3356;

    // 0x141ca0a8a: mov rcx, rdx
    rcx = v3446;

    // 0x141ca0a91: mov r15, rdx
    r15 = v3446;

    // 0x141ca0a9e: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x141ca0ac9: mov r15, r9
    r15 = v3482;

    // 0x141ca0acc: xor r15, rdx
    r15 = t10;

    // 0x141ca0acf: imul r15, rdx
    r15 = t11;

    // 0x141ca0ad3: mov rcx, r15
    rcx = v3525;

    // 0x141ca0ad6: shr rcx, 0x3c
    rcx = t12;

    // 0x141ca0ada: mov rax, r15
    rax = v3525;

    // 0x141ca0add: shr rax, 0x20
    rax = t13;

    // 0x141ca0ae1: shr rax, cl
    rax = t14;

    // 0x141ca0ae7: xor rax, r15
    rax = t15;

    // 0x141ca0aea: imul rax, rdx
    rax = t16;

    // 0x141ca0af8: mov r15, r9
    r15 = v3482;

    // 0x141ca0afb: xor r15, rdx
    r15 = t17;

    // 0x141ca0afe: imul r15, rdx
    r15 = t18;

    // 0x141ca0b02: mov rcx, r15
    rcx = v3583;

    // 0x141ca0b05: shr rcx, 0x3c
    rcx = t19;

    // 0x141ca0b09: mov r14, r15
    r14 = v3583;

    // 0x141ca0b0c: shr r14, 0x20
    r14 = t20;

    // 0x141ca0b10: shr r14, cl
    r14 = t21;

    // 0x141ca0b13: xor r14, r15
    r14 = t22;

    // 0x141ca0b16: imul r14, rdx
    r14 = t23;

    // 0x141ca0b1a: xor rax, r14
    rax = t24;

    // 0x141ca0b27: xor rdx, rax
    rdx = t25;

    // 0x141ca0b34: mov r15, r9
    r15 = v3482;

    // 0x141ca0b37: xor r15, rax
    r15 = t26;

    // 0x141ca0b3a: imul r15, rax
    r15 = t27;

    // 0x141ca0b3e: mov rcx, r15
    rcx = v3650;

    // 0x141ca0b41: shr rcx, 0x3c
    rcx = t28;

    // 0x141ca0b45: mov r13, r15
    r13 = v3650;

    // 0x141ca0b48: shr r13, 0x20
    r13 = t29;

    // 0x141ca0b4c: shr r13, cl
    r13 = t30;

    // 0x141ca0b4f: xor r13, r15
    r13 = t31;

    // 0x141ca0b52: imul r13, rax
    r13 = t32;

    // 0x141ca0b56: xor r13, r14
    r13 = t33;

    // 0x141ca0b63: xor rax, r13
    rax = t34;

    // 0x141ca0b7b: sub r13, rsi
    r13 = v3728;

    // 0x141ca0b82: or rax, rdx
    rax = t35;

    // 0x141ca0b85: sete al
    rax = t36;

    // 0x141ca0b92: mov r8, r9
    r8 = v3482;

    // 0x141ca0b95: xor r8, rdx
    r8 = t37;

    // 0x141ca0b98: imul r8, rdx
    r8 = t38;

    // 0x141ca0b9c: mov rcx, r8
    rcx = v3762;

    // 0x141ca0b9f: shr rcx, 0x3c
    rcx = t39;

    // 0x141ca0ba3: mov r15, r8
    r15 = v3762;

    // 0x141ca0ba6: shr r15, 0x20
    r15 = t40;

    // 0x141ca0baa: shr r15, cl
    r15 = t41;

    // 0x141ca0bad: xor r15, r8
    r15 = t42;

    // 0x141ca0bb0: imul r15, rdx
    r15 = t43;

    // 0x141ca0bb7: xor r15, r14
    r15 = t44;

    // 0x141ca0bca: sete r8b
    r8 = t45;

    // 0x141ca0bd8: mov r15, r9
    r15 = v3482;

    // 0x141ca0bdb: xor r15, rdx
    r15 = t46;

    // 0x141ca0bde: imul r15, rdx
    r15 = t47;

    // 0x141ca0be2: mov rcx, r15
    rcx = v3846;

    // 0x141ca0be5: shr rcx, 0x3c
    rcx = t48;

    // 0x141ca0be9: mov rax, r15
    rax = v3846;

    // 0x141ca0bec: shr rax, 0x20
    rax = t49;

    // 0x141ca0bf0: shr rax, cl
    rax = t50;

    // 0x141ca0bf3: xor rax, r15
    rax = t51;

    // 0x141ca0bf6: imul rax, rdx
    rax = t52;

    // 0x141ca0bfa: xor rax, r14
    rax = t53;

    // 0x141ca0bfd: sub rax, rsi
    rax = v3886;

    // 0x141ca0c00: add rsi, qword ptr [r12]
    rsi = v2710;

    // 0x141ca0c04: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141ca0c09: mov r14, qword ptr [r12 + 0x198]
    r14 = v2729;

    // 0x141ca0c11: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141ca0c23: mov r10, qword ptr [rbp - 0x20]
    r10 = v2873;

    // 0x141ca0c32: sub rax, r13
    rax = v3893;

    // 0x141ca0c3f: add r11, rax
    r11 = t54;

    // 0x141ca0c42: add rsi, r13
    rsi = v3901;

    // 0x141ca0c56: add rax, r11
    rax = v3967;

    // 0x141ca0c60: or r8, qword ptr [rbp - 8]
    r8 = v3710;

    // 0x141ca0c64: sub rcx, r9
    rcx = t55;

    // 0x141ca0c67: or rbx, r8
    rbx = v4006;

    // 0x141ca0c6e: add rcx, r9
    rcx = v3482;

    // 0x141ca0c76: mov rax, qword ptr [rbp - 0x18]
    rax = v2805;

    // 0x141ca0c7a: sub rax, rdi
    rax = t56;

    // 0x141ca0c81: add rax, rdi
    rax = v3201;

    // 0x141ca0c8c: mov rax, qword ptr [rbp - 0x10]
    rax = v3008;

    // 0x141ca0c90: sub r14, rax
    r14 = t57;

    // 0x141ca0c97: add r14, rax
    r14 = v4084;

    // 0x141ca0cba: add rcx, rax
    rcx = v4123;

    // 0x141ca0cc4: pop rbp
    rbp = v2057;

    // 0x14044d0ec: mov rsp, r12
    rsp = v2673;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4032;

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
    rax = v4065;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v4098;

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

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14044d0fc: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t58;
    *(uint8_t*)0x7fff001fee4e = t59;
    *(uint8_t*)0x7fff001fee4d = t60;
    *(uint8_t*)0x7fff001fee4c = t61;
    *(uint8_t*)0x7fff001fee4b = t62;
    *(uint8_t*)0x7fff001fee4a = t63;
    *(uint8_t*)0x7fff001fee49 = t64;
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
    *(uint8_t*)0x7fff001fee77 = t65;
    *(uint8_t*)0x7fff001fee76 = t66;
    *(uint8_t*)0x7fff001fee75 = t67;
    *(uint8_t*)0x7fff001fee74 = t68;
    *(uint8_t*)0x7fff001fee73 = t69;
    *(uint8_t*)0x7fff001fee72 = t70;
    *(uint8_t*)0x7fff001fee71 = t71;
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
    *(uint8_t*)0x7fff001fee97 = t72;
    *(uint8_t*)0x7fff001fee96 = t73;
    *(uint8_t*)0x7fff001fee95 = t74;
    *(uint8_t*)0x7fff001fee94 = t75;
    *(uint8_t*)0x7fff001fee93 = t76;
    *(uint8_t*)0x7fff001fee92 = t77;
    *(uint8_t*)0x7fff001fee91 = t78;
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
    *(uint8_t*)0x7fff001feecf = t79;
    *(uint8_t*)0x7fff001feece = t80;
    *(uint8_t*)0x7fff001feecd = t81;
    *(uint8_t*)0x7fff001feecc = t82;
    *(uint8_t*)0x7fff001feecb = t83;
    *(uint8_t*)0x7fff001feeca = t84;
    *(uint8_t*)0x7fff001feec9 = t85;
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
    *(uint8_t*)0x7fff001fee27 = t86;
    *(uint8_t*)0x7fff001fee26 = t87;
    *(uint8_t*)0x7fff001fee25 = t88;
    *(uint8_t*)0x7fff001fee24 = t89;
    *(uint8_t*)0x7fff001fee23 = t90;
    *(uint8_t*)0x7fff001fee22 = t91;
    *(uint8_t*)0x7fff001fee21 = t92;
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
    *(uint8_t*)0x7fff001fef2f = t93;
    *(uint8_t*)0x7fff001fef2e = t94;
    *(uint8_t*)0x7fff001fef2d = t95;
    *(uint8_t*)0x7fff001fef2c = t96;
    *(uint8_t*)0x7fff001fef2b = t97;
    *(uint8_t*)0x7fff001fef2a = t98;
    *(uint8_t*)0x7fff001fef29 = t99;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t100;
    *(uint8_t*)0x7fff001fef3e = t101;
    *(uint8_t*)0x7fff001fef3d = t102;
    *(uint8_t*)0x7fff001fef3c = t103;
    *(uint8_t*)0x7fff001fef3b = t104;
    *(uint8_t*)0x7fff001fef3a = t105;
    *(uint8_t*)0x7fff001fef39 = t106;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t107;
    *(uint8_t*)0x7fff001fef46 = t108;
    *(uint8_t*)0x7fff001fef45 = t109;
    *(uint8_t*)0x7fff001fef44 = t110;
    *(uint8_t*)0x7fff001fef43 = t111;
    *(uint8_t*)0x7fff001fef42 = t112;
    *(uint8_t*)0x7fff001fef41 = t113;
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
    *(uint8_t*)0x7fff001fef67 = t114;
    *(uint8_t*)0x7fff001fef66 = t115;
    *(uint8_t*)0x7fff001fef65 = t116;
    *(uint8_t*)0x7fff001fef64 = t117;
    *(uint8_t*)0x7fff001fef63 = t118;
    *(uint8_t*)0x7fff001fef62 = t119;
    *(uint8_t*)0x7fff001fef61 = t120;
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
    *(uint8_t*)0x7fff001fef97 = t121;
    *(uint8_t*)0x7fff001fef96 = t122;
    *(uint8_t*)0x7fff001fef95 = t123;
    *(uint8_t*)0x7fff001fef94 = t124;
    *(uint8_t*)0x7fff001fef93 = t125;
    *(uint8_t*)0x7fff001fef92 = t126;
    *(uint8_t*)0x7fff001fef91 = t127;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t128;
    *(uint8_t*)0x7fff001fef9e = t129;
    *(uint8_t*)0x7fff001fef9d = t130;
    *(uint8_t*)0x7fff001fef9c = t131;
    *(uint8_t*)0x7fff001fef9b = t132;
    *(uint8_t*)0x7fff001fef9a = t133;
    *(uint8_t*)0x7fff001fef99 = t134;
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
    *(uint8_t*)0x7fff001fefb7 = t135;
    *(uint8_t*)0x7fff001fefb6 = t136;
    *(uint8_t*)0x7fff001fefb5 = t137;
    *(uint8_t*)0x7fff001fefb4 = t138;
    *(uint8_t*)0x7fff001fefb3 = t139;
    *(uint8_t*)0x7fff001fefb2 = t140;
    *(uint8_t*)0x7fff001fefb1 = t141;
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

    // 0x1403b1ad2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140012e56: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140012e64: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x21;
    *(uint8_t*)0x7fff001fefde = 0x9e;
    *(uint8_t*)0x7fff001fefdd = 0xba;
    *(uint8_t*)0x7fff001fefdc = 0xba;
    *(uint8_t*)0x7fff001fefdb = 0x8c;
    *(uint8_t*)0x7fff001fefda = 0xb6;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140012e79: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x4e;
    *(uint8_t*)0x7fff001fefe6 = 0x9a;
    *(uint8_t*)0x7fff001fefe5 = 0x6f;
    *(uint8_t*)0x7fff001fefe4 = 0x1f;
    *(uint8_t*)0x7fff001fefe3 = 0xf6;
    *(uint8_t*)0x7fff001fefe2 = 0x76;
    *(uint8_t*)0x7fff001fefe1 = 0xd1;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141ca0876: push rbp
    *(uint8_t*)0x7fff001fee37 = t114;
    *(uint8_t*)0x7fff001fee36 = t115;
    *(uint8_t*)0x7fff001fee35 = t116;
    *(uint8_t*)0x7fff001fee34 = t117;
    *(uint8_t*)0x7fff001fee33 = t118;
    *(uint8_t*)0x7fff001fee32 = t119;
    *(uint8_t*)0x7fff001fee31 = t120;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ca08b0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd07845de0a58589c;

    // 0x141ca08e2: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0xf7;
    *(uint8_t*)0x7fff001fee16 = 0xd0;
    *(uint8_t*)0x7fff001fee15 = 0x2;
    *(uint8_t*)0x7fff001fee14 = 0xc9;
    *(uint8_t*)0x7fff001fee13 = 0x25;
    *(uint8_t*)0x7fff001fee12 = 0x11;
    *(uint8_t*)0x7fff001fee11 = 0xbd;
    *(uint64_t*)0x7fff001fee10 = v2873;

    // 0x141ca08f0: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x141ca094c: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t142;
    *(uint8_t*)0x7fff001fee26 = t143;
    *(uint8_t*)0x7fff001fee25 = t144;
    *(uint8_t*)0x7fff001fee24 = t145;
    *(uint8_t*)0x7fff001fee23 = t146;
    *(uint8_t*)0x7fff001fee22 = t147;
    *(uint8_t*)0x7fff001fee21 = t148;
    *(uint64_t*)0x7fff001fee20 = v3008;

    // 0x141ca0976: cmp r8, rdx
    *(bytes<0>*)<sym> = v3014;

    // 0x141ca097e: adc edi, ebx
    *(bytes<0>*)<sym> = t149;

    // 0x141ca0983: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ca0ab9: cmp r15, rax
    *(bytes<0>*)<sym> = 0x179f7142687df3e6;

    // 0x141ca0b6d: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v3710;

    // 0x141ca0bc7: cmp r15, rax
    *(bytes<0>*)<sym> = t150;

    // 0x141ca0c27: mov qword ptr [r15 + r10], rdi
    *(uint8_t*)0x7fff001ff00f = t151;
    *(uint8_t*)0x7fff001ff00e = t152;
    *(uint8_t*)0x7fff001ff00d = t153;
    *(uint8_t*)0x7fff001ff00c = t154;
    *(uint8_t*)0x7fff001ff00b = t155;
    *(uint8_t*)0x7fff001ff00a = t156;
    *(uint8_t*)0x7fff001ff009 = t157;
    *(uint64_t*)0x7fff001ff008 = v3201;

    // 0x141ca0c5c: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0xc4;
    *(uint8_t*)0x7fff001fee46 = 0x58;
    *(uint8_t*)0x7fff001fee45 = 0xa1;
    *(uint8_t*)0x7fff001fee44 = 0x2;
    *(uint8_t*)0x7fff001fee43 = 0x5c;
    *(uint8_t*)0x7fff001fee42 = 0xb;
    *(uint8_t*)0x7fff001fee41 = 0xf1;
    *(uint64_t*)0x7fff001fee40 = v3979;

    // 0x141ca0c71: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t158;
    *(uint8_t*)0x7fff001fee4e = t159;
    *(uint8_t*)0x7fff001fee4d = t160;
    *(uint8_t*)0x7fff001fee4c = t161;
    *(uint8_t*)0x7fff001fee4b = t162;
    *(uint8_t*)0x7fff001fee4a = t163;
    *(uint8_t*)0x7fff001fee49 = t164;
    *(uint64_t*)0x7fff001fee48 = v4032;

    // 0x141ca0c84: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t165;
    *(uint8_t*)0x7fff001fef36 = t166;
    *(uint8_t*)0x7fff001fef35 = t167;
    *(uint8_t*)0x7fff001fef34 = t168;
    *(uint8_t*)0x7fff001fef33 = t169;
    *(uint8_t*)0x7fff001fef32 = t170;
    *(uint8_t*)0x7fff001fef31 = t171;
    *(uint64_t*)0x7fff001fef30 = v4065;

    // 0x141ca0c9a: mov qword ptr [r12 + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t172;
    *(uint8_t*)0x7fff001fef46 = t173;
    *(uint8_t*)0x7fff001fef45 = t174;
    *(uint8_t*)0x7fff001fef44 = t175;
    *(uint8_t*)0x7fff001fef43 = t176;
    *(uint8_t*)0x7fff001fef42 = t177;
    *(uint8_t*)0x7fff001fef41 = t178;
    *(uint64_t*)0x7fff001fef40 = v4098;

    // 0x14044d0ef: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xd0;
    *(uint64_t*)0x7fff001fee38 = 0x14044d0f4;

    // 0x14044d0fc: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xd1;
    *(uint64_t*)0x7fff001feff8 = 0x14044d100;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t179;
    *(uint8_t*)0x0 = t179;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t180;
    *(uint8_t*)0x0 = t180;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t181;
    *(uint8_t*)0x0 = t181;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t182;
    *(uint8_t*)0x0 = t182;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t183;
    *(uint8_t*)0x0 = t183;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t184;
    *(uint8_t*)0x0 = t184;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t185;
    *(uint8_t*)0x0 = t185;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t186;
    *(uint8_t*)0x0 = t186;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t187;
    *(uint8_t*)0x0 = t187;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t188;
    *(uint8_t*)0x0 = t188;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t189;
    *(uint8_t*)0x0 = t189;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t190;
    *(uint8_t*)0x0 = t190;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t191;
    *(uint8_t*)0x0 = t191;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t192;
    *(uint8_t*)0x0 = t192;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t193;
    *(uint8_t*)0x0 = t193;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t194;
    *(uint8_t*)0x0 = t194;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t195;
    *(uint8_t*)0x0 = t195;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t196;
    *(uint8_t*)0x0 = t196;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t197;
    *(uint8_t*)0x0 = t197;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t198;
    *(uint8_t*)0x0 = t198;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t199;
    *(uint8_t*)0x0 = t199;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t200;
    *(uint8_t*)0x0 = t200;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t201;
    *(uint8_t*)0x0 = t201;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t202;
    *(uint8_t*)0x0 = t202;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t203;
    *(uint8_t*)0x0 = t203;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t204;
    *(uint8_t*)0x0 = t204;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t205;
    *(uint8_t*)0x0 = t205;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t206;
    *(uint8_t*)0x0 = t206;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t207;
    *(uint8_t*)0x0 = t207;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t208;
    *(uint8_t*)0x0 = t208;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t209;
    *(uint8_t*)0x0 = t209;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t210;
    *(uint8_t*)0x0 = t210;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t211;
    *(uint8_t*)0x0 = t211;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t212;
    *(uint8_t*)0x0 = t212;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t213;
    *(uint8_t*)0x0 = t213;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t214;
    *(uint8_t*)0x0 = t214;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t215;
    *(uint8_t*)0x0 = t215;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t216;
    *(uint8_t*)0x0 = t216;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t217;
    *(uint8_t*)0x0 = t217;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t218;
    *(uint8_t*)0x0 = t218;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t219;
    *(uint8_t*)0x0 = t219;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t220;
    *(uint8_t*)0x0 = t220;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t221;
    *(uint8_t*)0x0 = t221;
```
