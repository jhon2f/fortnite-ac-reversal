# Devirtualized pseudocode — chain bdll_1803a126a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a126a` |
| seed | `0x5c614098cc74b659` |
| insns_emulated | `3898` |
| expected_insns | `1481` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd4dc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1423 |
| raw mem_writes | 6089 |
| stmts after lifting | 2982 |
| constant-only writes before fold | 2068 |
| constant-only writes after fold  | 2068 |
| byte-stores coalesced | 153 |
| stmts killed by DCE | 1263 |
| CSE duplicate RHS avoided | 48 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.75 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd4de
```

## CSE common sub-expressions

```
    t1 = (v4448 - v4681)
    t2 = (v4731 - v4729)
    t3 = (v4747 + v4739)
    t4 = (v8612 - v8614)
    t5 = (v8605 - v8657)
    t6 = (v8722 - v8657)
    t7 = (v8753 + v8745)
    t8 = (v8883 - v8876)
    t9 = (v8885 + v8893)
   t10 = -(v9131)
   t11 = (v10414 * v10412)
   t12 = (v10420 >> 0x20)
   t13 = (v10429 >> 0x3c)
   t14 = (v10422 >> (zext<64>(extract<7:0>(v10431)) & 0x3f))
   t15 = (v10438 ^ v10416)
   t16 = (v10445 * v10412)
   t17 = (v10452 ^ v10410)
   t18 = (v10463 * v10456)
   t19 = -(v10465)
   t20 = (v10481 * v10456)
   t21 = -(v10483)
   t22 = (v10499 * v10456)
   t23 = -(v10501)
   t24 = (v10517 * v10456)
   t25 = -(v10519)
   t26 = (v10535 * v10456)
   t27 = (v10541 ^ v10410)
   t28 = (v10543 ^ v10537)
   t29 = (v10557 * v10456)
   t30 = (v10563 - v10559)
   t31 = extract<63:56>(v2059)
   t32 = extract<55:48>(v2059)
   t33 = extract<47:40>(v2059)
   t34 = extract<39:32>(v2059)
   t35 = extract<31:24>(v2059)
   t36 = extract<23:16>(v2059)
   t37 = extract<15:8>(v2059)
   t38 = extract<63:56>(v2050)
   t39 = extract<55:48>(v2050)
   t40 = extract<47:40>(v2050)
   t41 = extract<39:32>(v2050)
   t42 = extract<31:24>(v2050)
   t43 = extract<23:16>(v2050)
   t44 = extract<15:8>(v2050)
   t45 = extract<63:56>(v2056)
   t46 = extract<55:48>(v2056)
   t47 = extract<47:40>(v2056)
   t48 = extract<39:32>(v2056)
   t49 = extract<31:24>(v2056)
   t50 = extract<23:16>(v2056)
   t51 = extract<15:8>(v2056)
   t52 = extract<63:56>(v2048)
   t53 = extract<55:48>(v2048)
   t54 = extract<47:40>(v2048)
   t55 = extract<39:32>(v2048)
   t56 = extract<31:24>(v2048)
   t57 = extract<23:16>(v2048)
   t58 = extract<15:8>(v2048)
   t59 = extract<63:56>(v2049)
   t60 = extract<55:48>(v2049)
   t61 = extract<47:40>(v2049)
   t62 = extract<39:32>(v2049)
   t63 = extract<31:24>(v2049)
   t64 = extract<23:16>(v2049)
   t65 = extract<15:8>(v2049)
   t66 = extract<63:56>(v2055)
   t67 = extract<55:48>(v2055)
   t68 = extract<47:40>(v2055)
   t69 = extract<39:32>(v2055)
   t70 = extract<31:24>(v2055)
   t71 = extract<23:16>(v2055)
   t72 = extract<15:8>(v2055)
   t73 = extract<63:56>(v2054)
   t74 = extract<55:48>(v2054)
   t75 = extract<47:40>(v2054)
   t76 = extract<39:32>(v2054)
   t77 = extract<31:24>(v2054)
   t78 = extract<23:16>(v2054)
   t79 = extract<15:8>(v2054)
   t80 = extract<63:56>(v2051)
   t81 = extract<55:48>(v2051)
   t82 = extract<47:40>(v2051)
   t83 = extract<39:32>(v2051)
   t84 = extract<31:24>(v2051)
   t85 = extract<23:16>(v2051)
   t86 = extract<15:8>(v2051)
   t87 = extract<63:56>(v2247)
   t88 = extract<55:48>(v2247)
   t89 = extract<47:40>(v2247)
   t90 = extract<39:32>(v2247)
   t91 = extract<31:24>(v2247)
   t92 = extract<23:16>(v2247)
   t93 = extract<15:8>(v2247)
   t94 = extract<63:56>(v2058)
   t95 = extract<55:48>(v2058)
   t96 = extract<47:40>(v2058)
   t97 = extract<39:32>(v2058)
   t98 = extract<31:24>(v2058)
   t99 = extract<23:16>(v2058)
  t100 = extract<15:8>(v2058)
  t101 = extract<63:56>(v2053)
  t102 = extract<55:48>(v2053)
  t103 = extract<47:40>(v2053)
  t104 = extract<39:32>(v2053)
  t105 = extract<31:24>(v2053)
  t106 = extract<23:16>(v2053)
  t107 = extract<15:8>(v2053)
  t108 = extract<63:56>(v2057)
  t109 = extract<55:48>(v2057)
  t110 = extract<47:40>(v2057)
  t111 = extract<39:32>(v2057)
  t112 = extract<31:24>(v2057)
  t113 = extract<23:16>(v2057)
  t114 = extract<15:8>(v2057)
  t115 = extract<63:56>(v4370)
  t116 = extract<55:48>(v4370)
  t117 = extract<47:40>(v4370)
  t118 = extract<39:32>(v4370)
  t119 = extract<31:24>(v4370)
  t120 = extract<23:16>(v4370)
  t121 = extract<15:8>(v4370)
  t122 = extract<63:56>(v4383)
  t123 = extract<55:48>(v4383)
  t124 = extract<47:40>(v4383)
  t125 = extract<39:32>(v4383)
  t126 = extract<31:24>(v4383)
  t127 = extract<23:16>(v4383)
  t128 = extract<15:8>(v4383)
  t129 = extract<63:56>(v4396)
  t130 = extract<55:48>(v4396)
  t131 = extract<47:40>(v4396)
  t132 = extract<39:32>(v4396)
  t133 = extract<31:24>(v4396)
  t134 = extract<23:16>(v4396)
  t135 = extract<15:8>(v4396)
  t136 = extract<63:56>(v4409)
  t137 = extract<55:48>(v4409)
  t138 = extract<47:40>(v4409)
  t139 = extract<39:32>(v4409)
  t140 = extract<31:24>(v4409)
  t141 = extract<23:16>(v4409)
  t142 = extract<15:8>(v4409)
  t143 = extract<63:56>(v4448)
  t144 = extract<55:48>(v4448)
  t145 = extract<47:40>(v4448)
  t146 = extract<39:32>(v4448)
  t147 = extract<31:24>(v4448)
  t148 = extract<23:16>(v4448)
  t149 = extract<15:8>(v4448)
  t150 = extract<63:56>(v8842)
  t151 = extract<55:48>(v8842)
  t152 = extract<47:40>(v8842)
  t153 = extract<39:32>(v8842)
  t154 = extract<31:24>(v8842)
  t155 = extract<23:16>(v8842)
  t156 = extract<15:8>(v8842)
  t157 = extract<63:56>(v9175)
  t158 = extract<55:48>(v9175)
  t159 = extract<47:40>(v9175)
  t160 = extract<39:32>(v9175)
  t161 = extract<31:24>(v9175)
  t162 = extract<23:16>(v9175)
  t163 = extract<15:8>(v9175)
  t164 = extract<63:56>(v10272)
  t165 = extract<55:48>(v10272)
  t166 = extract<47:40>(v10272)
  t167 = extract<39:32>(v10272)
  t168 = extract<31:24>(v10272)
  t169 = extract<23:16>(v10272)
  t170 = extract<15:8>(v10272)
  t171 = extract<63:56>(v10276)
  t172 = extract<55:48>(v10276)
  t173 = extract<47:40>(v10276)
  t174 = extract<39:32>(v10276)
  t175 = extract<31:24>(v10276)
  t176 = extract<23:16>(v10276)
  t177 = extract<15:8>(v10276)
  t178 = extract<63:56>(v10292)
  t179 = extract<55:48>(v10292)
  t180 = extract<47:40>(v10292)
  t181 = extract<39:32>(v10292)
  t182 = extract<31:24>(v10292)
  t183 = extract<23:16>(v10292)
  t184 = extract<15:8>(v10292)
  t185 = extract<63:56>(v10250)
  t186 = extract<55:48>(v10250)
  t187 = extract<47:40>(v10250)
  t188 = extract<39:32>(v10250)
  t189 = extract<31:24>(v10250)
  t190 = extract<23:16>(v10250)
  t191 = extract<15:8>(v10250)
  t192 = extract<63:56>(v10284)
  t193 = extract<55:48>(v10284)
  t194 = extract<47:40>(v10284)
  t195 = extract<39:32>(v10284)
  t196 = extract<31:24>(v10284)
  t197 = extract<23:16>(v10284)
  t198 = extract<15:8>(v10284)
  t199 = extract<7:0>(v10559)
  t200 = (0x2 * extract<7:0>(v10559))
  t201 = (0x3 * extract<7:0>(v10559))
  t202 = (0x4 * extract<7:0>(v10559))
  t203 = (0x5 * extract<7:0>(v10559))
  t204 = (0x6 * extract<7:0>(v10559))
  t205 = (0x7 * extract<7:0>(v10559))
  t206 = (0x8 * extract<7:0>(v10559))
  t207 = (0x9 * extract<7:0>(v10559))
  t208 = (0xa * extract<7:0>(v10559))
  t209 = (0xb * extract<7:0>(v10559))
  t210 = (0xc * extract<7:0>(v10559))
  t211 = (0xd * extract<7:0>(v10559))
  t212 = (0xe * extract<7:0>(v10559))
  t213 = (0xf * extract<7:0>(v10559))
  t214 = (0x10 * extract<7:0>(v10559))
  t215 = (0x11 * extract<7:0>(v10559))
  t216 = (0x12 * extract<7:0>(v10559))
  t217 = (0x13 * extract<7:0>(v10559))
  t218 = (0x14 * extract<7:0>(v10559))
  t219 = (0x15 * extract<7:0>(v10559))
  t220 = (0x16 * extract<7:0>(v10559))
  t221 = (0x17 * extract<7:0>(v10559))
  t222 = (0x18 * extract<7:0>(v10559))
  t223 = (0x19 * extract<7:0>(v10559))
  t224 = (0x1a * extract<7:0>(v10559))
  t225 = (0x1b * extract<7:0>(v10559))
  t226 = (0x1c * extract<7:0>(v10559))
  t227 = (0x1d * extract<7:0>(v10559))
  t228 = (0x1e * extract<7:0>(v10559))
  t229 = (0x1f * extract<7:0>(v10559))
  t230 = (0x20 * extract<7:0>(v10559))
  t231 = (0x21 * extract<7:0>(v10559))
  t232 = (0x22 * extract<7:0>(v10559))
  t233 = (0x23 * extract<7:0>(v10559))
  t234 = (0x24 * extract<7:0>(v10559))
  t235 = (0x25 * extract<7:0>(v10559))
  t236 = (0x26 * extract<7:0>(v10559))
  t237 = (0x27 * extract<7:0>(v10559))
  t238 = (0x28 * extract<7:0>(v10559))
  t239 = (0x29 * extract<7:0>(v10559))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ee90aa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c667ba: mov rbp, rsp
    rbp = v2770;

    // 0x180c667c4: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x180c667e8: mov rcx, r8
    rcx = v2792;

    // 0x180c6680e: or rdi, rax
    rdi = v2827;

    // 0x180c66811: mov rax, r8
    rax = v2792;

    // 0x180c6683e: mov r10, r8
    r10 = v2792;

    // 0x180c66841: xor r10, r9
    r10 = v2967;

    // 0x180c66848: mov rax, r10
    rax = v2978;

    // 0x180c6684f: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180c66862: mov rsi, r10
    rsi = v2978;

    // 0x180c66870: or rdi, rdx
    rdi = v2960;

    // 0x180c6687d: mov rbx, r8
    rbx = v2792;

    // 0x180c66880: xor rbx, r11
    rbx = v3037;

    // 0x180c66887: mov rax, rbx
    rax = v3048;

    // 0x180c6688e: mov rdx, rbx
    rdx = v3048;

    // 0x180c668b7: mov r10, r8
    r10 = v2792;

    // 0x180c668ba: xor r10, r9
    r10 = v3110;

    // 0x180c668c1: mov rax, r10
    rax = v3121;

    // 0x180c668c8: mov r11, r10
    r11 = v3121;

    // 0x180c66907: or rcx, rax
    rcx = v3160;

    // 0x180c66917: mov r10, r8
    r10 = v2792;

    // 0x180c6691a: xor r10, r9
    r10 = v3220;

    // 0x180c66921: mov rax, r10
    rax = v3231;

    // 0x180c66928: mov r11, r10
    r11 = v3231;

    // 0x180c6695b: imul r12, rax
    r12 = v3196;

    // 0x180c66998: mov rcx, r8
    rcx = v2792;

    // 0x180c669a6: mov rdx, r14
    rdx = v3392;

    // 0x180c669ac: mov r11, r8
    r11 = v2792;

    // 0x180c669c8: mov r9, r8
    r9 = v2792;

    // 0x180c669cb: xor r9, rdi
    r9 = v3439;

    // 0x180c669d2: mov rax, r9
    rax = v3450;

    // 0x180c669e3: mov rsi, r9
    rsi = v3450;

    // 0x180c669f5: or r11, rdx
    r11 = v3396;

    // 0x180c66a09: mov rdi, r8
    rdi = v2792;

    // 0x180c66a0c: xor rdi, rdx
    rdi = v3524;

    // 0x180c66a13: mov rax, rdi
    rax = v3535;

    // 0x180c66a1a: mov r9, rdi
    r9 = v3535;

    // 0x180c66a28: xor r9, rdi
    r9 = v3535;

    // 0x180c66a49: mov r9, r8
    r9 = v2792;

    // 0x180c66a4c: xor r9, rdi
    r9 = v3595;

    // 0x180c66a53: mov rax, r9
    rax = v3606;

    // 0x180c66a5a: mov r10, r9
    r10 = v3606;

    // 0x180c66a6f: xor r10, r9
    r10 = v3606;

    // 0x180c66a79: mov rbx, rsi
    rbx = v3520;

    // 0x180c66ab1: mov r9, r8
    r9 = v2792;

    // 0x180c66ab4: xor r9, rdx
    r9 = v3718;

    // 0x180c66abb: mov rax, r9
    rax = v3729;

    // 0x180c66ac2: mov r10, r9
    r10 = v3729;

    // 0x180c66ad0: xor r10, r9
    r10 = v3729;

    // 0x180c66b03: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3318;

    // 0x180c66b0a: add r11, rdi
    r11 = v3827;

    // 0x180c66b35: sub r15, r11
    r15 = v3890;

    // 0x180c66b4d: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2673;

    // 0x180c66b66: sub rax, r8
    rax = v3951;

    // 0x180c66b70: mov rcx, qword ptr [rbp - 8]
    rcx = v3296;

    // 0x180c66b74: imul rcx, rax
    rcx = v3953;

    // 0x180c66b8a: lea rax, [rcx + r8]
    rax = v3974;

    // 0x180c66b8e: add rax, r10
    rax = v4005;

    // 0x180c66b98: mov rbx, r8
    rbx = v2792;

    // 0x180c66b9b: mov rsi, r8
    rsi = v2792;

    // 0x180c66bc7: mov rax, r8
    rax = v2792;

    // 0x180c66bca: xor rax, r9
    rax = v4073;

    // 0x180c66bd1: mov rdx, rax
    rdx = v4084;

    // 0x180c66be1: mov r8, rdi
    r8 = v3930;

    // 0x180c66be4: mov r12, rax
    r12 = v4084;

    // 0x180c66bf5: or rbx, r14
    rbx = v4050;

    // 0x180c66c09: mov r9, rsi
    r9 = v4028;

    // 0x180c66c0c: xor r9, rdx
    r9 = v4161;

    // 0x180c66c13: mov rax, r9
    rax = v4172;

    // 0x180c66c1a: mov r14, r9
    r14 = v4172;

    // 0x180c66c39: mov r13, rsi
    r13 = v4028;

    // 0x180c66c3c: sub rbx, rsi
    rbx = v4143;

    // 0x180c66c60: mov rax, rsi
    rax = v4028;

    // 0x180c66c6a: xor rax, rcx
    rax = v4273;

    // 0x180c66c71: mov rsi, rax
    rsi = v4295;

    // 0x180c66c78: mov rdx, rax
    rdx = v4295;

    // 0x180c66c8f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3318;

    // 0x180c66c93: add rcx, r11
    rcx = v4334;

    // 0x180c66c96: mov rsi, qword ptr [r8]
    rsi = v2710;

    // 0x180c66ca0: mov rsi, qword ptr [r8 + 0x50]
    rsi = v2234;

    // 0x180c66ca8: mov rsi, qword ptr [r8 + 0x78]
    rsi = v2048;

    // 0x180c66cb3: mov rsi, qword ptr [r8 + 0x80]
    rsi = v2049;

    // 0x180c66cc1: mov rsi, qword ptr [r8 + 0xb8]
    rsi = v2054;

    // 0x180c66ccf: mov rsi, qword ptr [r8 + 0x120]
    rsi = v2058;

    // 0x180c66cf9: mov rsi, qword ptr [r8 + 0x178]
    rsi = v2057;

    // 0x180c66d31: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4212;

    // 0x180c66d57: xor r13, rdx
    r13 = v4530;

    // 0x180c66d5e: mov rax, r13
    rax = v4539;

    // 0x180c66d65: mov r15, r13
    r15 = v4539;

    // 0x180c66db3: add r9, rbx
    r9 = v4239;

    // 0x180c66dbd: sub r9, r10
    r9 = v4661;

    // 0x180c66dca: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2991;

    // 0x180c66dee: mov r13, qword ptr [rbp - 0x50]
    r13 = v3368;

    // 0x180c66df6: sub rsi, rax
    rsi = t1;

    // 0x180c66df9: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4357;

    // 0x180c66dfd: sub rsi, rdx
    rsi = v4721;

    // 0x180c66e00: sub rsi, rdi
    rsi = t2;

    // 0x180c66e0d: add rcx, rsi
    rcx = t3;

    // 0x180c66e13: add rax, rdx
    rax = v4757;

    // 0x180c66e23: mov rax, qword ptr [rbp - 0x48]
    rax = v3875;

    // 0x180c66e2b: add rdx, rcx
    rdx = v4775;

    // 0x180c66e32: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4028;

    // 0x180c66e47: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2836;

    // 0x180c66e59: or rax, rcx
    rax = v4807;

    // 0x180c66e61: mov r14, qword ptr [rbp - 0x28]
    r14 = v2915;

    // 0x180c66e6b: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4007;

    // 0x180c66e8a: or rax, rcx
    rax = v4901;

    // 0x180c66e91: mov rcx, rdx
    rcx = v4915;

    // 0x180c66e97: mov r11, qword ptr [rbp - 8]
    r11 = v3296;

    // 0x180c66e9b: imul rcx, r11
    rcx = v4919;

    // 0x180c66eb7: mov r9, qword ptr [rbp - 0x40]
    r9 = v3405;

    // 0x180c66ec5: or rsi, rax
    rsi = v4945;

    // 0x180c66ec8: mov rax, rdx
    rax = v4915;

    // 0x180c66ece: mov r15, qword ptr [rbp - 0x58]
    r15 = v3803;

    // 0x180c66ed9: add rsi, rax
    rsi = v5002;

    // 0x180c66eea: add rcx, rsi
    rcx = v4933;

    // 0x180c66eed: sub rdx, rsi
    rdx = v5024;

    // 0x180c66ef0: mov r10, qword ptr [rbp - 0x20]
    r10 = v2991;

    // 0x180c66f05: mov rdi, r13
    rdi = v4715;

    // 0x180c66f0b: mov r12, qword ptr [rbp - 0x48]
    r12 = v3875;

    // 0x180c66f18: mov r13, r8
    r13 = v4801;

    // 0x180c66f31: mov rsi, rdx
    rsi = v5139;

    // 0x180c66f38: or rcx, rsi
    rcx = v5115;

    // 0x180c66f5d: or rcx, rax
    rcx = v5192;

    // 0x180c66f64: mov rax, rsi
    rax = v5206;

    // 0x180c66f6a: imul rax, r11
    rax = v5210;

    // 0x180c66f6e: mov r8, r11
    r8 = v4927;

    // 0x180c66f89: mov r11, r9
    r11 = v4960;

    // 0x180c66f96: or rdx, rcx
    rdx = v5236;

    // 0x180c66f99: mov rcx, rsi
    rcx = v5206;

    // 0x180c66fa3: mov r9, r15
    r9 = v4996;

    // 0x180c66fa9: add rdx, rcx
    rdx = v5293;

    // 0x180c66fba: add rax, rdx
    rax = v5224;

    // 0x180c66fbd: sub rcx, rdx
    rcx = v5315;

    // 0x180c66fcc: mov r15, r10
    r15 = v5048;

    // 0x180c67008: or rdx, rax
    rdx = v5410;

    // 0x180c67029: or rdx, rax
    rdx = v5487;

    // 0x180c67030: mov rax, r10
    rax = v5501;

    // 0x180c67036: mov rsi, rdx
    rsi = v5494;

    // 0x180c67039: imul rax, r8
    rax = v5505;

    // 0x180c67063: or rdx, rcx
    rdx = v5534;

    // 0x180c67066: mov rcx, r10
    rcx = v5501;

    // 0x180c67073: mov r11, r9
    r11 = v5291;

    // 0x180c67076: add rcx, rdx
    rcx = v5583;

    // 0x180c6707c: mov rdx, r13
    rdx = v5109;

    // 0x180c67090: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3953;

    // 0x180c6709f: add r8, rdx
    r8 = v5626;

    // 0x180c670a8: mov rbx, rdi
    rbx = v5081;

    // 0x180c670af: add rax, rcx
    rax = v5667;

    // 0x180c670b2: sub r8, rcx
    r8 = v5659;

    // 0x180c67101: sub rdx, rsi
    rdx = v5768;

    // 0x180c67115: add rcx, rsi
    rcx = v5794;

    // 0x180c67129: add rdx, rdi
    rdx = v5812;

    // 0x180c67130: mov r10, r12
    r10 = v5091;

    // 0x180c6714a: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2836;

    // 0x180c67153: mov rdx, rsi
    rdx = v5879;

    // 0x180c6715a: or rcx, rdx
    rcx = v5853;

    // 0x180c6717f: or rcx, rax
    rcx = v5929;

    // 0x180c67186: mov rax, rsi
    rax = v5952;

    // 0x180c6718c: imul rax, qword ptr [rbp - 8]
    rax = v5956;

    // 0x180c671a9: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3405;

    // 0x180c671b6: or rdx, rcx
    rdx = v5980;

    // 0x180c671b9: mov rcx, rsi
    rcx = v5952;

    // 0x180c671bc: mov r12, rsi
    r12 = v5952;

    // 0x180c671c9: add rdx, rcx
    rdx = v6037;

    // 0x180c671cc: mov r14, rbx
    r14 = v5675;

    // 0x180c671da: mov rcx, rbx
    rcx = v6059;

    // 0x180c671e0: add rax, rdx
    rax = v5968;

    // 0x180c671e3: sub rcx, rdx
    rcx = v6063;

    // 0x180c671f2: mov r9, r15
    r9 = v5350;

    // 0x180c6721e: mov r15, qword ptr [rbp - 0x60]
    r15 = v3374;

    // 0x180c67227: mov r14, rdi
    r14 = v5995;

    // 0x180c67231: or rcx, rax
    rcx = v6154;

    // 0x180c67234: mov rdi, r12
    rdi = v6023;

    // 0x180c67247: mov rax, rbx
    rax = v6059;

    // 0x180c6724d: sub rax, rdi
    rax = v6222;

    // 0x180c67253: imul rax, rsi
    rax = v6230;

    // 0x180c67293: mov r11, r14
    r11 = v6173;

    // 0x180c67299: add rcx, rdi
    rcx = v6190;

    // 0x180c672a4: or rdx, r9
    rdx = v6293;

    // 0x180c672ab: mov rdi, rcx
    rdi = v6353;

    // 0x180c672b1: mov r10, qword ptr [rbp - 0x58]
    r10 = v3803;

    // 0x180c672c4: mov r9, r14
    r9 = v6382;

    // 0x180c672ca: sub r9, rdi
    r9 = v6386;

    // 0x180c672cd: imul r9, rsi
    r9 = v6394;

    // 0x180c672e2: mov r15, r11
    r15 = v6310;

    // 0x180c672ec: or rdi, r9
    rdi = v6419;

    // 0x180c672f6: mov r12, r10
    r12 = v6365;

    // 0x180c67303: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3932;

    // 0x180c67310: add rdi, rcx
    rdi = v6486;

    // 0x180c67313: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3368;

    // 0x180c6731e: sub r10, rdi
    r10 = v6508;

    // 0x180c67321: add rdi, rsi
    rdi = v6476;

    // 0x180c67329: add rdi, r10
    rdi = v6524;

    // 0x180c67348: mov rsi, r8
    rsi = v6273;

    // 0x180c6734b: mov r11, qword ptr [rbp - 0x90]
    r11 = v5513;

    // 0x180c67355: sbb rbx, r13
    rbx = v6281;

    // 0x180c67360: add rsi, r11
    rsi = v6574;

    // 0x180c67374: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6320;

    // 0x180c6739a: or r15, rax
    r15 = v6663;

    // 0x180c673b6: sub r14, rax
    r14 = v6736;

    // 0x180c673c3: mov r11, r13
    r11 = v5109;

    // 0x180c673c6: xor r11, r9
    r11 = v6752;

    // 0x180c673cd: mov rax, r11
    rax = v6763;

    // 0x180c673d4: mov r10, r11
    r10 = v6763;

    // 0x180c673e6: imul r14, qword ptr [rbp - 0x10]
    r14 = v6744;

    // 0x180c673fc: mov r12, r13
    r12 = v5109;

    // 0x180c673ff: mov r15, r13
    r15 = v5109;

    // 0x180c67402: xor r12, rbx
    r12 = v6813;

    // 0x180c67409: mov rax, r12
    rax = v6826;

    // 0x180c67410: mov rsi, r12
    rsi = v6826;

    // 0x180c67436: mov r11, r13
    r11 = v5109;

    // 0x180c67439: xor r11, r9
    r11 = v6881;

    // 0x180c67440: mov rax, r11
    rax = v6892;

    // 0x180c67447: mov r12, r11
    r12 = v6892;

    // 0x180c67476: mov r11, r13
    r11 = v5109;

    // 0x180c67479: xor r11, r9
    r11 = v6952;

    // 0x180c67480: mov rax, r11
    rax = v6963;

    // 0x180c67487: mov r12, r11
    r12 = v6963;

    // 0x180c674ac: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2991;

    // 0x180c674ed: mov r12, r13
    r12 = v5109;

    // 0x180c674f0: xor r12, rbx
    r12 = v7091;

    // 0x180c674f7: mov rax, r12
    rax = v7102;

    // 0x180c674fe: mov r13, r12
    r13 = v7102;

    // 0x180c6750c: mov rax, qword ptr [rbp - 8]
    rax = v6367;

    // 0x180c67510: add rax, rdx
    rax = v6346;

    // 0x180c67513: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6402;

    // 0x180c67544: mov rsi, r15
    rsi = v6817;

    // 0x180c67547: xor rsi, rdx
    rsi = v7203;

    // 0x180c6754e: mov rax, rsi
    rax = v7214;

    // 0x180c67555: mov r8, rsi
    r8 = v7214;

    // 0x180c6756f: xor r8, rsi
    r8 = v7214;

    // 0x180c6757d: mov rsi, r8
    rsi = v7278;

    // 0x180c6758b: mov rax, qword ptr [rbp - 0x20]
    rax = v2991;

    // 0x180c6758f: mov r8, qword ptr [rbp - 0x50]
    r8 = v3368;

    // 0x180c675a4: sub rdx, r9
    rdx = v7324;

    // 0x180c675ab: add rdx, r9
    rdx = v7298;

    // 0x180c675ae: sub rsi, rdx
    rsi = v7285;

    // 0x180c675bb: mov r10, r15
    r10 = v6817;

    // 0x180c675be: xor r15, r11
    r15 = v7354;

    // 0x180c675c5: mov rax, r15
    rax = v7365;

    // 0x180c675cc: mov r9, r15
    r9 = v7365;

    // 0x180c675e6: xor r9, r15
    r9 = v7365;

    // 0x180c675f7: mov r15, r10
    r15 = v7356;

    // 0x180c675fa: xor r15, r11
    r15 = v7419;

    // 0x180c67601: mov rax, r15
    rax = v7430;

    // 0x180c67608: mov rsi, r15
    rsi = v7430;

    // 0x180c6761c: mov rax, qword ptr [rbp - 0x58]
    rax = v3803;

    // 0x180c67650: mov r11, r10
    r11 = v7356;

    // 0x180c67653: xor r11, r9
    r11 = v7533;

    // 0x180c6765a: mov rax, r11
    rax = v7544;

    // 0x180c67661: mov r15, r11
    r15 = v7544;

    // 0x180c6766e: xor r15, r11
    r15 = v7544;

    // 0x180c67690: mov r8, rcx
    r8 = v7621;

    // 0x180c676a4: mov r15, r10
    r15 = v7356;

    // 0x180c676a7: xor r15, r11
    r15 = v7636;

    // 0x180c676ae: mov rax, r15
    rax = v7647;

    // 0x180c676b5: mov r12, r15
    r12 = v7647;

    // 0x180c676c2: xor r12, r15
    r12 = v7647;

    // 0x180c676ef: mov r8, rax
    r8 = v7728;

    // 0x180c67700: mov r15, r10
    r15 = v7356;

    // 0x180c67703: xor r15, r11
    r15 = v7748;

    // 0x180c6770a: mov rax, r15
    rax = v7759;

    // 0x180c67711: mov r9, r15
    r9 = v7759;

    // 0x180c67728: add r14, rdx
    r14 = v7338;

    // 0x180c6772b: sub r9, r14
    r9 = v7803;

    // 0x180c6773f: mov rsi, r10
    rsi = v7356;

    // 0x180c67742: xor rsi, rdx
    rsi = v7837;

    // 0x180c67749: mov rax, rsi
    rax = v7848;

    // 0x180c67750: mov r12, rsi
    r12 = v7848;

    // 0x180c67783: mov rsi, r10
    rsi = v7356;

    // 0x180c67786: xor rsi, rdx
    rsi = v7904;

    // 0x180c6778d: mov rax, rsi
    rax = v7915;

    // 0x180c67794: mov r9, rsi
    r9 = v7915;

    // 0x180c6779f: shr r9, cl
    r9 = v7932;

    // 0x180c677ad: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3875;

    // 0x180c677c4: sub rbx, r8
    rbx = v7976;

    // 0x180c6780d: mov rsi, r10
    rsi = v7356;

    // 0x180c67810: mov rax, r10
    rax = v7356;

    // 0x180c67813: xor rax, r9
    rax = v8042;

    // 0x180c6781a: mov r10, rax
    r10 = v8055;

    // 0x180c67821: mov r11, rax
    r11 = v8055;

    // 0x180c6782d: shr r11, cl
    r11 = v8072;

    // 0x180c6785a: mov rdi, rcx
    rdi = v8144;

    // 0x180c6786e: mov r10, rsi
    r10 = v8044;

    // 0x180c67871: xor r10, r9
    r10 = v8159;

    // 0x180c67878: mov rax, r10
    rax = v8170;

    // 0x180c6787f: mov r11, r10
    r11 = v8170;

    // 0x180c6788d: mov rax, qword ptr [rbp - 0x28]
    rax = v6693;

    // 0x180c67891: mov rcx, qword ptr [rbp - 0x150]
    rcx = v6721;

    // 0x180c67898: add rax, rcx
    rax = v8203;

    // 0x180c6789b: mov rcx, qword ptr [rbp - 0x140]
    rcx = v6798;

    // 0x180c678e0: mov r14, qword ptr [rbp - 0xf0]
    r14 = v4028;

    // 0x180c678e7: mov rax, r14
    rax = v8288;

    // 0x180c678ea: xor rax, rsi
    rax = v8286;

    // 0x180c678f1: mov r11, rax
    r11 = v8299;

    // 0x180c678f8: mov rdi, rax
    rdi = v8299;

    // 0x180c6791b: mov rax, rdi
    rax = v8345;

    // 0x180c6791e: mov r15, qword ptr [rbp - 0x138]
    r15 = v7810;

    // 0x180c67925: sub rax, r15
    rax = v8363;

    // 0x180c67928: sub rax, r13
    rax = v8367;

    // 0x180c6792b: sub rax, rbx
    rax = v8375;

    // 0x180c67945: mov rax, r14
    rax = v8288;

    // 0x180c67948: xor rax, rdi
    rax = v8401;

    // 0x180c6794f: mov rsi, rax
    rsi = v8412;

    // 0x180c67956: mov r12, rax
    r12 = v8412;

    // 0x180c6796e: mov rax, r12
    rax = v8456;

    // 0x180c67971: sub rax, r15
    rax = v8463;

    // 0x180c67974: sub rax, r13
    rax = v8465;

    // 0x180c67982: mov r15, rcx
    r15 = v8483;

    // 0x180c67989: sub rax, rbx
    rax = v8473;

    // 0x180c6798c: sub rax, r11
    rax = v8507;

    // 0x180c6799c: add r8, qword ptr [rbp - 0x118]
    r8 = v4344;

    // 0x180c679a3: add r8, rbx
    r8 = v8533;

    // 0x180c679a6: add r8, r11
    r8 = v8541;

    // 0x180c679b6: mov r13, qword ptr [rbp - 0x98]
    r13 = v4631;

    // 0x180c679c5: add rsi, rcx
    rsi = v8559;

    // 0x180c679c8: mov r11, rsi
    r11 = v8580;

    // 0x180c679e3: mov r8, qword ptr [rbp - 0x170]
    r8 = v4370;

    // 0x180c679ea: mov r9, qword ptr [rbp - 0x168]
    r9 = v4409;

    // 0x180c679f1: sub r8, r9
    r8 = t4;

    // 0x180c679f4: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7249;

    // 0x180c679f8: mov rcx, rbx
    rcx = v8624;

    // 0x180c67a03: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3405;

    // 0x180c67a0e: add r9, rcx
    r9 = v8614;

    // 0x180c67a11: sub rax, r9
    rax = t5;

    // 0x180c67a14: add rax, rdx
    rax = v8665;

    // 0x180c67a17: mov r14, qword ptr [rbp - 8]
    r14 = v7306;

    // 0x180c67a1f: add rcx, rax
    rcx = v8683;

    // 0x180c67a22: sub r8, rcx
    r8 = v8616;

    // 0x180c67a25: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7476;

    // 0x180c67a29: or rcx, qword ptr [rbp - 0x60]
    rcx = v7728;

    // 0x180c67a2d: mov rdx, r8
    rdx = v8695;

    // 0x180c67a3e: mov r10, qword ptr [rbp - 0x20]
    r10 = v2991;

    // 0x180c67a45: sub rsi, r9
    rsi = t6;

    // 0x180c67a48: sub rsi, rax
    rsi = v8729;

    // 0x180c67a4b: sub rsi, rdx
    rsi = v8737;

    // 0x180c67a58: add rdi, rsi
    rdi = t7;

    // 0x180c67a5b: add rax, r9
    rax = v8657;

    // 0x180c67a5e: sub r8, rdx
    r8 = v8695;

    // 0x180c67a61: add rax, rdx
    rax = v8763;

    // 0x180c67a64: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7986;

    // 0x180c67a6c: sub r8, rdi
    r8 = v8771;

    // 0x180c67a6f: add rax, rdi
    rax = v8779;

    // 0x180c67a79: or r15, r13
    r15 = v8569;

    // 0x180c67a84: add rax, r8
    rax = v8801;

    // 0x180c67a87: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2673;

    // 0x180c67aa2: mov r11, qword ptr [rbp - 0x178]
    r11 = v4383;

    // 0x180c67aa9: sub r11, rax
    r11 = t8;

    // 0x180c67ab6: add r11, r15
    r11 = t9;

    // 0x180c67ab9: mov rdi, rbx
    rdi = v8624;

    // 0x180c67acd: add rax, rdi
    rax = v8876;

    // 0x180c67ae4: add rdi, rdx
    rdi = v8944;

    // 0x180c67ae7: sub r11, rdi
    r11 = v8895;

    // 0x180c67af4: mov r8, qword ptr [rbp - 0x158]
    r8 = v5519;

    // 0x180c67afe: mov r9, r11
    r9 = v8956;

    // 0x180c67b09: mov rdi, qword ptr [rbp - 0x198]
    rdi = v4030;

    // 0x180c67b1a: add r8, rdi
    r8 = v9006;

    // 0x180c67b1d: sub r8, rdx
    r8 = v9014;

    // 0x180c67b20: sub r8, r9
    r8 = v9022;

    // 0x180c67b26: add rdx, rax
    rdx = v8918;

    // 0x180c67b29: sub r11, r9
    r11 = v8956;

    // 0x180c67b2c: add rdx, r9
    rdx = v9046;

    // 0x180c67b2f: mov rdi, rsi
    rdi = v8787;

    // 0x180c67b36: sub r11, r8
    r11 = v9054;

    // 0x180c67b39: add rdx, r8
    rdx = v9062;

    // 0x180c67b4e: add rax, r11
    rax = v9094;

    // 0x180c67b51: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2673;

    // 0x180c67b5f: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4028;

    // 0x180c67b66: mov rax, r11
    rax = v9127;

    // 0x180c67b69: mov rsi, qword ptr [rbp - 0x180]
    rsi = v4396;

    // 0x180c67b70: sub rax, rsi
    rax = t10;

    // 0x180c67b73: mov rdx, rdi
    rdx = v9070;

    // 0x180c67b76: or rdx, r14
    rdx = v8681;

    // 0x180c67b79: or rdx, r13
    rdx = v8569;

    // 0x180c67b7c: or rdx, rcx
    rdx = v8705;

    // 0x180c67b7f: or rdx, qword ptr [rbp - 0x68]
    rdx = v8483;

    // 0x180c67b87: add rdx, rsi
    rdx = v9131;

    // 0x180c67b91: mov rdi, qword ptr [rbp - 0x188]
    rdi = v4435;

    // 0x180c67b98: mov r8, qword ptr [rbp - 0x90]
    r8 = v5513;

    // 0x180c67ba2: mov rsi, qword ptr [rbp - 0x190]
    rsi = v4422;

    // 0x180c67bac: mov r13, r11
    r13 = v9127;

    // 0x180c67baf: mov r15, qword ptr [rbp - 0xf8]
    r15 = v4616;

    // 0x180c67bb6: mov rax, qword ptr [rbp - 0x48]
    rax = v3875;

    // 0x180c67bdf: mov rax, qword ptr [rbp - 0x148]
    rax = v7621;

    // 0x180c67be9: mov r11, qword ptr [rbp - 0x50]
    r11 = v3368;

    // 0x180c67bf8: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v8144;

    // 0x180c67c05: or rbx, rax
    rbx = v9297;

    // 0x180c67c08: mov rdx, r10
    rdx = v9236;

    // 0x180c67c24: mov r9, qword ptr [rbp - 0x18]
    r9 = v7249;

    // 0x180c67c28: or rdx, r9
    rdx = v9372;

    // 0x180c67c2b: or rdx, r15
    rdx = v9259;

    // 0x180c67c2e: mov rax, rbx
    rax = v9320;

    // 0x180c67c31: or rax, r11
    rax = v9354;

    // 0x180c67c34: or rax, rdx
    rax = v9381;

    // 0x180c67c3e: mov r15, rax
    r15 = v9408;

    // 0x180c67c41: add rdx, rsi
    rdx = v9404;

    // 0x180c67c44: mov r10, r8
    r10 = v9196;

    // 0x180c67c47: add r15, r8
    r15 = v9196;

    // 0x180c67c4d: mov rdi, r9
    rdi = v9372;

    // 0x180c67c50: mov r11, r9
    r11 = v9372;

    // 0x180c67c53: mov r14, qword ptr [rbp - 0xe8]
    r14 = v5626;

    // 0x180c67c5e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4357;

    // 0x180c67c65: mov r8, qword ptr [rbp - 0x160]
    r8 = v5708;

    // 0x180c67c6f: sub r8, rdi
    r8 = v9463;

    // 0x180c67c72: mov r9, r8
    r9 = v9471;

    // 0x180c67c8b: add r10, r9
    r10 = v9423;

    // 0x180c67c8e: sub r14, r9
    r14 = v9445;

    // 0x180c67c98: sub rsi, rdi
    rsi = v9513;

    // 0x180c67c9b: sub rsi, r8
    rsi = v9521;

    // 0x180c67ca2: sub rsi, rcx
    rsi = v9529;

    // 0x180c67cb2: mov r8, r10
    r8 = v9497;

    // 0x180c67cb5: add r8, rcx
    r8 = v9559;

    // 0x180c67cb8: sub r14, rcx
    r14 = v9505;

    // 0x180c67cc0: add r8, rdi
    r8 = v9561;

    // 0x180c67cc3: sub r14, rdi
    r14 = v9569;

    // 0x180c67ccb: add r14, r8
    r14 = v9581;

    // 0x180c67cce: mov rsi, r13
    rsi = v9216;

    // 0x180c67cd1: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v4463;

    // 0x180c67cd8: sub r8, r13
    r8 = v9611;

    // 0x180c67cdb: mov r13, qword ptr [rbp - 0x1a8]
    r13 = v4450;

    // 0x180c67ce2: sbb r13, 0
    r13 = v9621;

    // 0x180c67ce6: mov r9, r11
    r9 = v9443;

    // 0x180c67cf1: mov rcx, r11
    rcx = v9637;

    // 0x180c67cf4: add rcx, rsi
    rcx = v9609;

    // 0x180c67cf7: mov rdi, rsi
    rdi = v9609;

    // 0x180c67cfa: mov rsi, r9
    rsi = v9633;

    // 0x180c67d01: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2673;

    // 0x180c67d0f: mov rax, qword ptr [rbp - 0xc0]
    rax = v6273;

    // 0x180c67d16: sub rax, rdi
    rax = v9676;

    // 0x180c67d19: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6281;

    // 0x180c67d20: sbb rdx, 0
    rdx = v9686;

    // 0x180c67d2b: sub rax, r11
    rax = v9678;

    // 0x180c67d2e: sbb rdx, r9
    rdx = v9688;

    // 0x180c67d38: mov rdi, qword ptr [rbp - 0x20]
    rdi = v9329;

    // 0x180c67d44: add rcx, rax
    rcx = v9740;

    // 0x180c67d47: mov rdi, rax
    rdi = v9740;

    // 0x180c67d4d: or rbx, qword ptr [rbp - 0xf8]
    rbx = v9259;

    // 0x180c67d54: or rbx, qword ptr [rbp - 0x50]
    rbx = v9354;

    // 0x180c67d58: sub r8, r11
    r8 = v9613;

    // 0x180c67d5b: mov rax, r13
    rax = v9623;

    // 0x180c67d5e: sbb rax, r9
    rax = v9784;

    // 0x180c67d61: sub r8, rdi
    r8 = v9776;

    // 0x180c67d64: sbb rax, rdx
    rax = v9786;

    // 0x180c67d6b: mov rdi, rax
    rdi = v9810;

    // 0x180c67d6e: mov rax, r8
    rax = v9794;

    // 0x180c67d74: add rdx, rdi
    rdx = v9814;

    // 0x180c67d77: add rax, rcx
    rax = v9744;

    // 0x180c67d8b: mov rbx, r10
    rbx = v9663;

    // 0x180c67d8e: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7047;

    // 0x180c67d95: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v7278;

    // 0x180c67dac: mov rdi, qword ptr [rbp - 0x58]
    rdi = v7476;

    // 0x180c67db4: add rax, rcx
    rax = v9871;

    // 0x180c67db7: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v8345;

    // 0x180c67dce: mov r10, qword ptr [rbp - 0x68]
    r10 = v8483;

    // 0x180c67dd9: sub r12, rcx
    r12 = v9933;

    // 0x180c67df0: add rax, rcx
    rax = v9959;

    // 0x180c67e00: mov r11, qword ptr [rbp - 0x98]
    r11 = v8569;

    // 0x180c67e0b: add rcx, rdx
    rcx = v9977;

    // 0x180c67e1f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7249;

    // 0x180c67e3f: add rcx, rdx
    rcx = v10024;

    // 0x180c67e47: sub rdx, rcx
    rdx = v10020;

    // 0x180c67e54: add rsi, rdx
    rsi = v10046;

    // 0x180c67e5b: sub rdx, rsi
    rdx = v10038;

    // 0x180c67e68: add rdi, rdx
    rdi = v10068;

    // 0x180c67e70: sub rdx, rdi
    rdx = v10060;

    // 0x180c67e7d: add r8, rdx
    r8 = v10090;

    // 0x180c67e85: sub rdx, r8
    rdx = v10082;

    // 0x180c67e92: add r9, rdx
    r9 = v10112;

    // 0x180c67e99: sub rdx, r9
    rdx = v10104;

    // 0x180c67ea6: add r10, rdx
    r10 = v10134;

    // 0x180c67ead: add rax, qword ptr [rbp - 0x30]
    rax = v4357;

    // 0x180c67eb1: add rax, rcx
    rax = v10148;

    // 0x180c67eb4: add rax, rsi
    rax = v10156;

    // 0x180c67eb7: add rax, rdi
    rax = v10164;

    // 0x180c67eba: add rax, r8
    rax = v10172;

    // 0x180c67ebd: add rax, r9
    rax = v10180;

    // 0x180c67ec0: add rax, r10
    rax = v10188;

    // 0x180c67ed7: mov r12, rbx
    r12 = v9869;

    // 0x180c67ee1: pop rbp
    rbp = v2057;

    // 0x180407225: mov rsp, r12
    rsp = v10222;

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
    rcx = v8842;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9106;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9175;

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
    zmm1 = 0x10;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9601;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v10266;

    // 0x180185aa0: mov rbx, rcx
    rbx = v10264;

    // 0x180185aad: mov rdx, rcx
    rdx = v10264;

    // 0x180185ab0: imul rdx, rax
    rdx = t11;

    // 0x180185ab4: mov r15, rdx
    r15 = v10416;

    // 0x180185ab7: shr r15, 0x20
    r15 = t12;

    // 0x180185abb: mov rcx, rdx
    rcx = v10416;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t13;

    // 0x180185ac2: shr r15, cl
    r15 = t14;

    // 0x180185ac5: xor r15, rdx
    r15 = t15;

    // 0x180185ac8: imul r15, rax
    r15 = t16;

    // 0x180185acc: xor r15, rbx
    r15 = t17;

    // 0x180185ad9: imul rax, r15
    rax = t18;

    // 0x180185ae4: neg rax
    rax = t19;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t20;

    // 0x180185b00: neg rax
    rax = t21;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t22;

    // 0x180185b1c: neg rax
    rax = t23;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t24;

    // 0x180185b38: neg rax
    rax = t25;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t26;

    // 0x180185b57: xor r8, rbx
    r8 = t27;

    // 0x180185b5a: xor r8, rax
    r8 = t28;

    // 0x180185b67: imul rax, r15
    rax = t29;

    // 0x180185b72: sub r9, rax
    r9 = t30;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t31;
    *(uint8_t*)0x7fff001fee4e = t32;
    *(uint8_t*)0x7fff001fee4d = t33;
    *(uint8_t*)0x7fff001fee4c = t34;
    *(uint8_t*)0x7fff001fee4b = t35;
    *(uint8_t*)0x7fff001fee4a = t36;
    *(uint8_t*)0x7fff001fee49 = t37;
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
    *(uint8_t*)0x7fff001fee7f = t38;
    *(uint8_t*)0x7fff001fee7e = t39;
    *(uint8_t*)0x7fff001fee7d = t40;
    *(uint8_t*)0x7fff001fee7c = t41;
    *(uint8_t*)0x7fff001fee7b = t42;
    *(uint8_t*)0x7fff001fee7a = t43;
    *(uint8_t*)0x7fff001fee79 = t44;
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
    *(uint8_t*)0x7fff001fee27 = t45;
    *(uint8_t*)0x7fff001fee26 = t46;
    *(uint8_t*)0x7fff001fee25 = t47;
    *(uint8_t*)0x7fff001fee24 = t48;
    *(uint8_t*)0x7fff001fee23 = t49;
    *(uint8_t*)0x7fff001fee22 = t50;
    *(uint8_t*)0x7fff001fee21 = t51;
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
    *(uint8_t*)0x7fff001feebf = t52;
    *(uint8_t*)0x7fff001feebe = t53;
    *(uint8_t*)0x7fff001feebd = t54;
    *(uint8_t*)0x7fff001feebc = t55;
    *(uint8_t*)0x7fff001feebb = t56;
    *(uint8_t*)0x7fff001feeba = t57;
    *(uint8_t*)0x7fff001feeb9 = t58;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t59;
    *(uint8_t*)0x7fff001feec6 = t60;
    *(uint8_t*)0x7fff001feec5 = t61;
    *(uint8_t*)0x7fff001feec4 = t62;
    *(uint8_t*)0x7fff001feec3 = t63;
    *(uint8_t*)0x7fff001feec2 = t64;
    *(uint8_t*)0x7fff001feec1 = t65;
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
    *(uint8_t*)0x7fff001feee7 = t66;
    *(uint8_t*)0x7fff001feee6 = t67;
    *(uint8_t*)0x7fff001feee5 = t68;
    *(uint8_t*)0x7fff001feee4 = t69;
    *(uint8_t*)0x7fff001feee3 = t70;
    *(uint8_t*)0x7fff001feee2 = t71;
    *(uint8_t*)0x7fff001feee1 = t72;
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
    *(uint8_t*)0x7fff001feeff = t73;
    *(uint8_t*)0x7fff001feefe = t74;
    *(uint8_t*)0x7fff001feefd = t75;
    *(uint8_t*)0x7fff001feefc = t76;
    *(uint8_t*)0x7fff001feefb = t77;
    *(uint8_t*)0x7fff001feefa = t78;
    *(uint8_t*)0x7fff001feef9 = t79;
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
    *(uint8_t*)0x7fff001fef0f = t80;
    *(uint8_t*)0x7fff001fef0e = t81;
    *(uint8_t*)0x7fff001fef0d = t82;
    *(uint8_t*)0x7fff001fef0c = t83;
    *(uint8_t*)0x7fff001fef0b = t84;
    *(uint8_t*)0x7fff001fef0a = t85;
    *(uint8_t*)0x7fff001fef09 = t86;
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
    *(uint8_t*)0x7fff001fef37 = t87;
    *(uint8_t*)0x7fff001fef36 = t88;
    *(uint8_t*)0x7fff001fef35 = t89;
    *(uint8_t*)0x7fff001fef34 = t90;
    *(uint8_t*)0x7fff001fef33 = t91;
    *(uint8_t*)0x7fff001fef32 = t92;
    *(uint8_t*)0x7fff001fef31 = t93;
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
    *(uint8_t*)0x7fff001fef67 = t94;
    *(uint8_t*)0x7fff001fef66 = t95;
    *(uint8_t*)0x7fff001fef65 = t96;
    *(uint8_t*)0x7fff001fef64 = t97;
    *(uint8_t*)0x7fff001fef63 = t98;
    *(uint8_t*)0x7fff001fef62 = t99;
    *(uint8_t*)0x7fff001fef61 = t100;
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
    *(uint8_t*)0x7fff001fef7f = t101;
    *(uint8_t*)0x7fff001fef7e = t102;
    *(uint8_t*)0x7fff001fef7d = t103;
    *(uint8_t*)0x7fff001fef7c = t104;
    *(uint8_t*)0x7fff001fef7b = t105;
    *(uint8_t*)0x7fff001fef7a = t106;
    *(uint8_t*)0x7fff001fef79 = t107;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t108;
    *(uint8_t*)0x7fff001fefbe = t109;
    *(uint8_t*)0x7fff001fefbd = t110;
    *(uint8_t*)0x7fff001fefbc = t111;
    *(uint8_t*)0x7fff001fefbb = t112;
    *(uint8_t*)0x7fff001fefba = t113;
    *(uint8_t*)0x7fff001fefb9 = t114;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a1281: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ee90bb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ee90cc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180c667b9: push rbp
    *(uint8_t*)0x7fff001fee37 = t108;
    *(uint8_t*)0x7fff001fee36 = t109;
    *(uint8_t*)0x7fff001fee35 = t110;
    *(uint8_t*)0x7fff001fee34 = t111;
    *(uint8_t*)0x7fff001fee33 = t112;
    *(uint8_t*)0x7fff001fee32 = t113;
    *(uint8_t*)0x7fff001fee31 = t114;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c667cc: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x180c667df: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x180c667ef: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v2836;

    // 0x180c667fc: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x180c667ff: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x8;

    // 0x180c66818: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2915;

    // 0x180c6681c: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6694a: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c66957: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3296;

    // 0x180c66962: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v3318;

    // 0x180c66970: cmp r13, rax
    *(bytes<0>*)<sym> = 0xcf75eebf4916dc65;

    // 0x180c66987: cmp r13, rax
    *(bytes<0>*)<sym> = 0xcf75eebf4916dc66;

    // 0x180c6699e: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3374;

    // 0x180c669b3: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3405;

    // 0x180c669b7: cmp rdx, rcx
    *(bytes<0>*)<sym> = v3396;

    // 0x180c66a7c: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v3520;

    // 0x180c66aa1: mov dword ptr [rbp - 0x10c], ecx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x180c66ae4: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7ea481b7c8b4ce39;

    // 0x180c66aef: mov dword ptr [rbp - 0x108], eax
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x180c66aff: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3803;

    // 0x180c66b0d: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v3368;

    // 0x180c66b21: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6dec5f83a2db4a68;

    // 0x180c66b27: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3875;

    // 0x180c66b49: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2991;

    // 0x180c66b5b: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3932;

    // 0x180c66b69: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v3953;

    // 0x180c66b78: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3974;

    // 0x180c66b91: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4007;

    // 0x180c66ba2: mov qword ptr [rbp - 0x198], rbx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4030;

    // 0x180c66bb6: cmp r14, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c66c2e: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v4212;

    // 0x180c66c4f: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4f5bfffc832bbba5;

    // 0x180c66c63: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4028;

    // 0x180c66c99: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x42;
    *(uint8_t*)0x7fff001fed1e = 0xa;
    *(uint8_t*)0x7fff001fed1d = 0x4d;
    *(uint8_t*)0x7fff001fed1c = 0xa0;
    *(uint8_t*)0x7fff001fed1b = 0xbc;
    *(uint8_t*)0x7fff001fed1a = 0x61;
    *(uint8_t*)0x7fff001fed19 = 0x4b;
    *(uint64_t*)0x7fff001fed18 = v4344;

    // 0x180c66ca4: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint8_t*)0x7fff001fee03 = 0x7f;
    *(uint8_t*)0x7fff001fee02 = 0xff;
    *(uint8_t*)0x7fff001fee01 = 0xb6;
    *(uint64_t*)0x7fff001fee00 = v4357;

    // 0x180c66cac: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t115;
    *(uint8_t*)0x7fff001fecc6 = t116;
    *(uint8_t*)0x7fff001fecc5 = t117;
    *(uint8_t*)0x7fff001fecc4 = t118;
    *(uint8_t*)0x7fff001fecc3 = t119;
    *(uint8_t*)0x7fff001fecc2 = t120;
    *(uint8_t*)0x7fff001fecc1 = t121;
    *(uint64_t*)0x7fff001fecc0 = v4370;

    // 0x180c66cba: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t122;
    *(uint8_t*)0x7fff001fecbe = t123;
    *(uint8_t*)0x7fff001fecbd = t124;
    *(uint8_t*)0x7fff001fecbc = t125;
    *(uint8_t*)0x7fff001fecbb = t126;
    *(uint8_t*)0x7fff001fecba = t127;
    *(uint8_t*)0x7fff001fecb9 = t128;
    *(uint64_t*)0x7fff001fecb8 = v4383;

    // 0x180c66cc8: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t129;
    *(uint8_t*)0x7fff001fecb6 = t130;
    *(uint8_t*)0x7fff001fecb5 = t131;
    *(uint8_t*)0x7fff001fecb4 = t132;
    *(uint8_t*)0x7fff001fecb3 = t133;
    *(uint8_t*)0x7fff001fecb2 = t134;
    *(uint8_t*)0x7fff001fecb1 = t135;
    *(uint64_t*)0x7fff001fecb0 = v4396;

    // 0x180c66cd6: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t136;
    *(uint8_t*)0x7fff001fecce = t137;
    *(uint8_t*)0x7fff001feccd = t138;
    *(uint8_t*)0x7fff001feccc = t139;
    *(uint8_t*)0x7fff001feccb = t140;
    *(uint8_t*)0x7fff001fecca = t141;
    *(uint8_t*)0x7fff001fecc9 = t142;
    *(uint64_t*)0x7fff001fecc8 = v4409;

    // 0x180c66ce4: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4422;

    // 0x180c66cf2: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4435;

    // 0x180c66d07: mov qword ptr [rbp - 0x1a8], r11
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4450;

    // 0x180c66d15: mov qword ptr [rbp - 0x1a0], r11
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4463;

    // 0x180c66d1c: mov qword ptr [r15 + rcx], rsi
    *(uint8_t*)0x7fff001fedb7 = t143;
    *(uint8_t*)0x7fff001fedb6 = t144;
    *(uint8_t*)0x7fff001fedb5 = t145;
    *(uint8_t*)0x7fff001fedb4 = t146;
    *(uint8_t*)0x7fff001fedb3 = t147;
    *(uint8_t*)0x7fff001fedb2 = t148;
    *(uint8_t*)0x7fff001fedb1 = t149;
    *(uint64_t*)0x7fff001fedb0 = v4448;

    // 0x180c66d44: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xbb1019c0b50596bd;

    // 0x180c66d76: mov dword ptr [rbp - 0x104], r8d
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x180c66d91: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb43188b17cfe1a7;

    // 0x180c66d9c: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v4616;

    // 0x180c66da8: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4631;

    // 0x180c66e44: cmp eax, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x18;

    // 0x180c66e5e: cmp esi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c66e72: mov qword ptr [r9 + rsi], rdx
    *(uint64_t*)0x7fff001fedb0 = v4789;

    // 0x180c66eb3: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c66f28: cmp ecx, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c66f3b: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c66f85: cmp rcx, qword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = v5236;

    // 0x180c66fec: mov dword ptr [rcx + rax], edx
    *(uint32_t*)0x7fff001fedb0 = 0x3e;

    // 0x180c66ffa: cmp edx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x10;

    // 0x180c6700d: cmp ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c67041: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5519;

    // 0x180c67055: cmp rcx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6707f: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5513;

    // 0x180c67089: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xff;
    *(uint8_t*)0x7fff001fed4e = 0xff;
    *(uint8_t*)0x7fff001fed4d = 0xff;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0xff;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xff;
    *(uint64_t*)0x7fff001fed48 = v5626;

    // 0x180c670cf: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x33;
    *(uint8_t*)0x7fff001fecd6 = 0x7e;
    *(uint8_t*)0x7fff001fecd5 = 0x59;
    *(uint8_t*)0x7fff001fecd4 = 0xc8;
    *(uint8_t*)0x7fff001fecd3 = 0xf7;
    *(uint8_t*)0x7fff001fecd2 = 0x5e;
    *(uint8_t*)0x7fff001fecd1 = 0xe4;
    *(uint64_t*)0x7fff001fecd0 = v5708;

    // 0x180c670f7: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x1f;
    *(uint8_t*)0x7fff001fed56 = 0x46;
    *(uint8_t*)0x7fff001fed55 = 0xc0;
    *(uint8_t*)0x7fff001fed54 = 0x77;
    *(uint8_t*)0x7fff001fed53 = 0x8c;
    *(uint8_t*)0x7fff001fed52 = 0xec;
    *(uint8_t*)0x7fff001fed51 = 0xc1;
    *(uint64_t*)0x7fff001fed50 = v5750;

    // 0x180c67133: mov qword ptr [r8 + rax], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x80;
    *(uint8_t*)0x7fff001fedb2 = 0x2e;
    *(uint64_t*)0x7fff001fedb0 = v5824;

    // 0x180c67144: cmp ecx, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6715d: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c671a5: cmp rcx, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c67213: mov word ptr [rcx + rax], dx
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint16_t*)0x7fff001fedb0 = 0x0;

    // 0x180c67222: cmp rax, r15
    *(bytes<0>*)<sym> = v6154;

    // 0x180c67257: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6238;

    // 0x180c6728c: cmp r9, 0x38
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6729c: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6320;

    // 0x180c672b9: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v6367;

    // 0x180c672d1: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v6402;

    // 0x180c672dc: cmp r9, r15
    *(bytes<0>*)<sym> = v6419;

    // 0x180c6732c: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x52;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x19;
    *(uint8_t*)0x7fff001fed74 = 0xea;
    *(uint8_t*)0x7fff001fed73 = 0xf3;
    *(uint8_t*)0x7fff001fed72 = 0x26;
    *(uint8_t*)0x7fff001fed71 = 0x32;
    *(uint64_t*)0x7fff001fed70 = v6273;

    // 0x180c67338: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6281;

    // 0x180c67363: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v6600;

    // 0x180c6736d: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6619;

    // 0x180c6738e: cmp rax, 0x58
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6739d: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6693;

    // 0x180c673ac: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6721;

    // 0x180c673eb: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xec;
    *(uint64_t*)0x7fff001fecf0 = v6798;

    // 0x180c674bc: mov dword ptr [rbp - 0xfc], ecx
    *(uint8_t*)0x7fff001fed37 = 0xeb;
    *(uint8_t*)0x7fff001fed36 = 0x19;
    *(uint8_t*)0x7fff001fed35 = 0xb6;
    *(uint8_t*)0x7fff001fed34 = 0x5e;
    *(uint32_t*)0x7fff001fed34 = 0xeb19b65e;

    // 0x180c674c5: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0xb3;
    *(uint8_t*)0x7fff001fed7e = 0xcb;
    *(uint8_t*)0x7fff001fed7d = 0x47;
    *(uint8_t*)0x7fff001fed7c = 0x39;
    *(uint8_t*)0x7fff001fed7b = 0x76;
    *(uint8_t*)0x7fff001fed7a = 0xa6;
    *(uint8_t*)0x7fff001fed79 = 0xe2;
    *(uint64_t*)0x7fff001fed78 = v7047;

    // 0x180c67517: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed08 = 0x0;
    *(uint8_t*)0x7fff001fed07 = 0x52;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x19;
    *(uint8_t*)0x7fff001fed04 = 0xea;
    *(uint128_t*)0x7fff001fed00 = 0x520019eaf326329e;

    // 0x180c67533: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6490765133e924c7;

    // 0x180c6756b: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7249;

    // 0x180c67580: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0xab;
    *(uint8_t*)0x7fff001fed66 = 0xdb;
    *(uint8_t*)0x7fff001fed65 = 0xe6;
    *(uint8_t*)0x7fff001fed64 = 0x9;
    *(uint8_t*)0x7fff001fed63 = 0xf8;
    *(uint8_t*)0x7fff001fed62 = 0x9f;
    *(uint8_t*)0x7fff001fed61 = 0x9c;
    *(uint64_t*)0x7fff001fed60 = v7278;

    // 0x180c67596: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7306;

    // 0x180c67623: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7476;

    // 0x180c6763a: cmp r9, rax
    *(bytes<0>*)<sym> = 0x32c1ae76dcedf8fe;

    // 0x180c67643: mov dword ptr [rbp - 0x34], ecx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x180c6768a: cmp r15, rax
    *(bytes<0>*)<sym> = 0x809041d048279568;

    // 0x180c67693: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v7621;

    // 0x180c676d6: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe6a21ee94e4a079a;

    // 0x180c676e1: mov dword ptr [rbp - 0x100], ecx
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint8_t*)0x7fff001fed30 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x180c676f2: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7728;

    // 0x180c6772e: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v7810;

    // 0x180c677ca: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7986;

    // 0x180c677e2: cmp r9, rax
    *(bytes<0>*)<sym> = 0x15a490e511ba030d;

    // 0x180c677fc: mov dword ptr [rbp - 0xa8], r14d
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x180c6783a: movups xmmword ptr [rcx + rdi], xmm0
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint8_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint128_t*)0x7fff001ff060 = 0x10;

    // 0x180c67854: cmp r11, rax
    *(bytes<0>*)<sym> = 0x9b82aac1fde6b461;

    // 0x180c6785d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8144;

    // 0x180c678a8: mov dword ptr [rcx + rax], esi
    *(uint8_t*)0x7fff001fed03 = 0xeb;
    *(uint8_t*)0x7fff001fed02 = 0x19;
    *(uint8_t*)0x7fff001fed01 = 0xb6;
    *(uint32_t*)0x7fff001fed00 = 0xeb19b65e;

    // 0x180c678cb: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf1f33c421e7e64f7;

    // 0x180c678d2: mov dword ptr [rbp - 0x28], r10d
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x180c67914: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x2f;
    *(uint8_t*)0x7fff001fed6e = 0x5a;
    *(uint8_t*)0x7fff001fed6d = 0x46;
    *(uint8_t*)0x7fff001fed6c = 0xbc;
    *(uint8_t*)0x7fff001fed6b = 0x12;
    *(uint8_t*)0x7fff001fed6a = 0x37;
    *(uint8_t*)0x7fff001fed69 = 0x8d;
    *(uint64_t*)0x7fff001fed68 = v8345;

    // 0x180c67985: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8483;

    // 0x180c679cb: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0xb0;
    *(uint8_t*)0x7fff001fed5e = 0xdd;
    *(uint8_t*)0x7fff001fed5d = 0x21;
    *(uint8_t*)0x7fff001fed5c = 0x19;
    *(uint8_t*)0x7fff001fed5b = 0xb2;
    *(uint8_t*)0x7fff001fed5a = 0x67;
    *(uint8_t*)0x7fff001fed59 = 0x4d;
    *(uint64_t*)0x7fff001fed58 = v8580;

    // 0x180c679ff: cmp rax, 0x60
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c67a72: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8569;

    // 0x180c67a7c: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8820;

    // 0x180c67a8e: mov qword ptr [rdx], r11
    *(uint8_t*)0x7fff001fee47 = 0xb0;
    *(uint8_t*)0x7fff001fee46 = 0xdd;
    *(uint8_t*)0x7fff001fee45 = 0x21;
    *(uint8_t*)0x7fff001fee44 = 0x19;
    *(uint8_t*)0x7fff001fee43 = 0xb2;
    *(uint8_t*)0x7fff001fee42 = 0x67;
    *(uint8_t*)0x7fff001fee41 = 0x4d;
    *(uint64_t*)0x7fff001fee40 = v8588;

    // 0x180c67a91: mov qword ptr [rdx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t150;
    *(uint8_t*)0x7fff001feebe = t151;
    *(uint8_t*)0x7fff001feebd = t152;
    *(uint8_t*)0x7fff001feebc = t153;
    *(uint8_t*)0x7fff001feebb = t154;
    *(uint8_t*)0x7fff001feeba = t155;
    *(uint8_t*)0x7fff001feeb9 = t156;
    *(uint64_t*)0x7fff001feeb8 = v8842;

    // 0x180c67b05: cmp r8, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c67b58: mov qword ptr [r8 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v9106;

    // 0x180c67b8a: mov qword ptr [r8 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t157;
    *(uint8_t*)0x7fff001feefe = t158;
    *(uint8_t*)0x7fff001feefd = t159;
    *(uint8_t*)0x7fff001feefc = t160;
    *(uint8_t*)0x7fff001feefb = t161;
    *(uint8_t*)0x7fff001feefa = t162;
    *(uint8_t*)0x7fff001feef9 = t163;
    *(uint64_t*)0x7fff001feef8 = v9175;

    // 0x180c67bd8: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9259;

    // 0x180c67c0e: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9329;

    // 0x180c67c20: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9354;

    // 0x180c67d08: mov qword ptr [r10 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v9433;

    // 0x180c67d24: mov qword ptr [r10 + 0x140], r15
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v9425;

    // 0x180c67d31: mov qword ptr [r10 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9601;

    // 0x180c67d7d: mov qword ptr [r10 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v9839;

    // 0x180c67d84: mov qword ptr [r10 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v9831;

    // 0x180c67e0e: mov qword ptr [rbx + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9991;

    // 0x180407228: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x72;
    *(uint64_t*)0x7fff001fee38 = 0x18040722d;

    // 0x180407235: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x72;
    *(uint64_t*)0x7fff001feff8 = 0x18040723a;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t164;
    *(uint8_t*)0x7fff001feff6 = t165;
    *(uint8_t*)0x7fff001feff5 = t166;
    *(uint8_t*)0x7fff001feff4 = t167;
    *(uint8_t*)0x7fff001feff3 = t168;
    *(uint8_t*)0x7fff001feff2 = t169;
    *(uint8_t*)0x7fff001feff1 = t170;
    *(uint64_t*)0x7fff001feff0 = v10272;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t171;
    *(uint8_t*)0x7fff001fefee = t172;
    *(uint8_t*)0x7fff001fefed = t173;
    *(uint8_t*)0x7fff001fefec = t174;
    *(uint8_t*)0x7fff001fefeb = t175;
    *(uint8_t*)0x7fff001fefea = t176;
    *(uint8_t*)0x7fff001fefe9 = t177;
    *(uint64_t*)0x7fff001fefe8 = v10276;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v10286;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t178;
    *(uint8_t*)0x7fff001fefde = t179;
    *(uint8_t*)0x7fff001fefdd = t180;
    *(uint8_t*)0x7fff001fefdc = t181;
    *(uint8_t*)0x7fff001fefdb = t182;
    *(uint8_t*)0x7fff001fefda = t183;
    *(uint8_t*)0x7fff001fefd9 = t184;
    *(uint64_t*)0x7fff001fefd8 = v10292;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t185;
    *(uint8_t*)0x7fff001fefd6 = t186;
    *(uint8_t*)0x7fff001fefd5 = t187;
    *(uint8_t*)0x7fff001fefd4 = t188;
    *(uint8_t*)0x7fff001fefd3 = t189;
    *(uint8_t*)0x7fff001fefd2 = t190;
    *(uint8_t*)0x7fff001fefd1 = t191;
    *(uint64_t*)0x7fff001fefd0 = v10250;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t192;
    *(uint8_t*)0x7fff001fefce = t193;
    *(uint8_t*)0x7fff001fefcd = t194;
    *(uint8_t*)0x7fff001fefcc = t195;
    *(uint8_t*)0x7fff001fefcb = t196;
    *(uint8_t*)0x7fff001fefca = t197;
    *(uint8_t*)0x7fff001fefc9 = t198;
    *(uint64_t*)0x7fff001fefc8 = v10284;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t199;
    *(uint8_t*)0x0 = t199;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t200;
    *(uint8_t*)0x0 = t200;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t201;
    *(uint8_t*)0x0 = t201;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t202;
    *(uint8_t*)0x0 = t202;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t203;
    *(uint8_t*)0x0 = t203;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t204;
    *(uint8_t*)0x0 = t204;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t205;
    *(uint8_t*)0x0 = t205;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t206;
    *(uint8_t*)0x0 = t206;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t207;
    *(uint8_t*)0x0 = t207;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t208;
    *(uint8_t*)0x0 = t208;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t209;
    *(uint8_t*)0x0 = t209;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t210;
    *(uint8_t*)0x0 = t210;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t211;
    *(uint8_t*)0x0 = t211;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t212;
    *(uint8_t*)0x0 = t212;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t213;
    *(uint8_t*)0x0 = t213;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t214;
    *(uint8_t*)0x0 = t214;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t215;
    *(uint8_t*)0x0 = t215;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t216;
    *(uint8_t*)0x0 = t216;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t217;
    *(uint8_t*)0x0 = t217;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t218;
    *(uint8_t*)0x0 = t218;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t219;
    *(uint8_t*)0x0 = t219;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t220;
    *(uint8_t*)0x0 = t220;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t221;
    *(uint8_t*)0x0 = t221;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t222;
    *(uint8_t*)0x0 = t222;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t223;
    *(uint8_t*)0x0 = t223;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t224;
    *(uint8_t*)0x0 = t224;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t225;
    *(uint8_t*)0x0 = t225;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t226;
    *(uint8_t*)0x0 = t226;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t227;
    *(uint8_t*)0x0 = t227;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t228;
    *(uint8_t*)0x0 = t228;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t229;
    *(uint8_t*)0x0 = t229;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t230;
    *(uint8_t*)0x0 = t230;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t231;
    *(uint8_t*)0x0 = t231;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t232;
    *(uint8_t*)0x0 = t232;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t233;
    *(uint8_t*)0x0 = t233;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t234;
    *(uint8_t*)0x0 = t234;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t235;
    *(uint8_t*)0x0 = t235;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t236;
    *(uint8_t*)0x0 = t236;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t237;
    *(uint8_t*)0x0 = t237;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t238;
    *(uint8_t*)0x0 = t238;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t239;
    *(uint8_t*)0x0 = t239;
```
